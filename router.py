"""router: carbon-aware endpoint selection for OpenRouter models.

Fetches the live endpoints for an OpenRouter model (requires network access to
openrouter.ai; no API key required for the public catalogue), maps each
endpoint's provider + regional tag to grid zones and hardware fleet, estimates
full per-request attributed operational CO2e (IT energy x PUE x grid intensity)
via token_carbon.py, and ranks them alongside price, grid-only, and speed
baselines.

Accounting & abstention note: rankings use location-based average grid intensity
(Scope 2 attribution, not guaranteed physical/consequential abatement). When the
top-ranked endpoint's paired uncertainty band overlaps alternatives (P < 0.85),
the router flags an abstention tie-set rather than claiming a confident winner.
"""
from __future__ import annotations

import json
import math
import statistics
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field

import token_carbon as tc

CONFIDENCE_RANK = {
    "official": 4,
    "declared": 3,
    "reported": 2,
    "inferred": 1,
    "unknown": 0,
}

HOST_DATA_REGION = {
    "eu.openrouter.ai": "europe",
    "us.openrouter.ai": "us",
}

DEFAULT_PROMPT_TOKENS = 1500
DEFAULT_OUTPUT_TOKENS = 500
VALID_RANK_BY = {"auto", "carbon", "grid", "price", "throughput", "latency"}


@dataclass
class EndpointScore:
    provider_name: str
    tag: str
    quantization: str | None
    zones: list[dict] = field(default_factory=list)
    intensity_low: float = 0.0
    intensity_mid: float = 0.0
    intensity_high: float = 0.0
    confidence: str = "unknown"
    confidence_base: str = "unknown"
    pinned: bool = False
    live_zones: int = 0
    total_zones: int = 0
    missing_zones: int = 0       # candidate zones with no data (excluded from the range)
    prompt_price: float | None = None
    completion_price: float | None = None
    pue: float = tc.DEFAULT_PUE
    pue_low: float = tc.DEFAULT_PUE_BAND[0]
    pue_high: float = tc.DEFAULT_PUE_BAND[2]
    pue_source: str = "default_band"
    live_share: float = 0.0
    btm_power: bool = False
    btm_blended: bool = False
    # Full task footprint fields (populated when model parameters are known)
    model: str | None = None
    hardware_class: str | None = None
    hardware_source: str | None = None
    energy_tier: int | None = None
    energy_source: str | None = None
    it_wh_low: float | None = None
    it_wh_mid: float | None = None
    it_wh_high: float | None = None
    energy_wh_low: float | None = None
    energy_wh_mid: float | None = None
    energy_wh_high: float | None = None
    carbon_g_low: float | None = None
    carbon_g_mid: float | None = None
    carbon_g_high: float | None = None
    embodied_g: float | None = None
    # OpenRouter cost & performance baseline fields
    cache_read_price: float | None = None
    task_cost_usd: float | None = None
    latency_p50_ms: float | None = None
    throughput_p50_tps: float | None = None
    uptime_30m: float | None = None

    def provider_preference(self, allow_fallbacks: bool = False) -> dict:
        """OpenRouter `provider` request dict pinning this endpoint."""
        return {"only": [self.tag], "allow_fallbacks": allow_fallbacks}


def fetch_endpoints(model: str, host: str = "https://openrouter.ai", timeout: int = 30) -> list[dict]:
    """Fetch public endpoint list for a model from OpenRouter."""
    host = host.rstrip("/")
    url = f"{host}/api/v1/models/{model}/endpoints"
    req = urllib.request.Request(url, headers={"User-Agent": "grams-per-token/0.3"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read())
    return data.get("data", {}).get("endpoints", [])


def _base_confidence(conf: str) -> str:
    head = conf.split()[0].strip()
    return head if head in CONFIDENCE_RANK else "unknown"


def _parse_price(val) -> float | None:
    if val is None or val == "":
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _parse_stat_p50(val) -> float | None:
    if val is None or val == "":
        return None
    if isinstance(val, dict):
        for k in ("p50", "median", "mean", "avg"):
            if val.get(k) is not None:
                try:
                    return float(val[k])
                except (TypeError, ValueError):
                    return None
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def score_endpoint(ep: dict, at_iso: str | None = None,
                   data_region: str | None = None, *,
                   model: str | None = None,
                   prompt_tokens: int = DEFAULT_PROMPT_TOKENS,
                   output_tokens: int = DEFAULT_OUTPUT_TOKENS,
                   cached_tokens: int = 0,
                   total_b: float | None = None,
                   active_b: float | None = None,
                   include_embodied: bool = False) -> EndpointScore | None:
    """Resolve an OpenRouter endpoint object into a scored carbon candidate."""
    provider = ep.get("provider_name") or ""
    tag = ep.get("tag") or provider.lower().replace(" ", "-")
    raw_q = ep.get("quantization")
    ep_q = None if (not raw_q or str(raw_q).lower() == "unknown") else str(raw_q).lower()
    tag_q = tc._quant_from_tag(tag)
    quant = ep_q or tag_q

    resolved_model = model or ep.get("model_id")

    hit = tc.provider_zones(provider, tag, data_region)
    if hit:
        cand_zones, conf = hit
    else:
        cand_zones, conf = tc.DEFAULT_CANDIDATES, "unknown"

    grid_vals = [tc.grid_intensity(z, at_iso) for z in cand_zones]
    valid = [g for g in grid_vals if g["carbonIntensity"] is not None]
    if not valid:
        return None

    btm_spec = tc.provider_btm_spec(provider)
    btm_zones_set = set((btm_spec or {}).get("zones") or [])
    blended_lows: list[float] = []
    blended_mids: list[float] = []
    blended_highs: list[float] = []
    btm_blended = False
    seen_resolved: set[str] = set()
    for g in valid:
        if g["zone"] in seen_resolved:
            continue
        seen_resolved.add(g["zone"])
        z_lo, z_mid, z_hi = tc.blend_zone_intensity(g, btm_spec)
        blended_lows.append(z_lo)
        blended_mids.append(z_mid)
        blended_highs.append(z_hi)
        if g["zone"] in btm_zones_set:
            btm_blended = True

    # Pinned only if every candidate resolves to one zone *and* has data; otherwise a
    # multi-region provider with gaps would masquerade as a single verified location.
    all_zones = {g["zone"] for g in grid_vals}
    missing_n = len(grid_vals) - len(valid)
    live_n = sum(1 for g in valid if not g["source"].startswith("fallback"))
    pricing = ep.get("pricing") or {}
    prompt_price = _parse_price(pricing.get("prompt"))
    completion_price = _parse_price(pricing.get("completion"))
    cache_read_price = _parse_price(pricing.get("input_cache_read"))
    (pue_lo, pue_mid, pue_hi), pue_src = tc.provider_pue_band(provider, zones=cand_zones)

    i_lo = min(blended_lows)
    i_mid = statistics.median(blended_mids)
    i_hi = max(blended_highs)

    u_tok = max(0, int(prompt_tokens) - max(0, int(cached_tokens)))
    c_tok = max(0, int(cached_tokens))
    o_tok = max(0, int(output_tokens))

    task_cost_usd: float | None = None
    if prompt_price is not None and completion_price is not None:
        eff_cache_price = cache_read_price if cache_read_price is not None else prompt_price
        task_cost_usd = u_tok * prompt_price + c_tok * eff_cache_price + o_tok * completion_price

    # Full task IT energy & carbon when model parameters are known
    m_tot = total_b
    m_act = active_b
    user_sized = (total_b is not None) or (active_b is not None)
    is_unlisted = bool(resolved_model and resolved_model not in tc.MODELS)
    if m_tot is None and resolved_model in tc.MODELS:
        m_tot, def_act = tc.MODELS[resolved_model]
        m_act = m_act or def_act
    if m_tot is not None:
        m_act = m_act or m_tot

    hw_class = hw_src = e_src = None
    e_tier = None
    it_lo = it_mid = it_hi = None
    en_lo = en_mid = en_hi = None
    cg_lo = cg_mid = cg_hi = None
    emb_mid = None

    if m_tot is not None and (u_tok > 0 or c_tok > 0 or o_tok > 0):
        nat_q = tc.MODEL_NATIVE_QUANT.get(resolved_model or "")
        if ep_q:
            q_str, quant_source = ep_q, "openrouter"
        elif tag_q:
            q_str, quant_source = tag_q, "endpoint_tag"
        elif nat_q:
            q_str, quant_source = nat_q, "model_native"
        else:
            q_str, quant_source = None, "default_16bit"
        q_bits = tc.QUANT_TO_BITS.get((q_str or "").lower(), tc.QUANT_BITS)
        widen_quant = quant_source == "model_native" and q_bits < tc.QUANT_BITS

        l_star, _ = tc.model_context_profile(resolved_model or "", m_tot, m_act)
        gen_s = tc._pred_duration_s(m_act, o_tok, u_tok, c_tok, q_bits, l_star)
        est = tc.estimate_it_energy(
            resolved_model or "", provider, m_tot, m_act, o_tok, u_tok, c_tok, gen_s,
            q_bits, quant_source, widen_quant, user_sized=user_sized,
            is_unlisted_model=is_unlisted,
        )
        hw_class = est["hardware_class"]
        hw_src = est["hardware_source"]
        e_tier = est["energy_tier"]
        e_src = est["energy_source"]
        it_lo, it_mid, it_hi = est["it_wh_low"], est["it_wh_mid"], est["it_wh_high"]

        en_mid = pue_mid * it_mid
        en_lo, en_hi = tc._combine_log_rss(en_mid, [
            (it_lo, it_mid, it_hi),
            (pue_lo, pue_mid, pue_hi),
        ])
        cg_mid = i_mid * en_mid / 1000.0
        cg_lo, cg_hi = tc._combine_log_rss(cg_mid, [
            (en_lo, en_mid, en_hi),
            (i_lo, i_mid, i_hi),
        ])
        emb_mid = est["embodied_g_mid"]
        if include_embodied:
            cg_lo += est["embodied_g_low"]
            cg_mid += est["embodied_g_mid"]
            cg_hi += est["embodied_g_high"]

    return EndpointScore(
        provider_name=provider,
        tag=tag,
        quantization=quant,
        zones=valid,
        intensity_low=i_lo,
        intensity_mid=i_mid,
        intensity_high=i_hi,
        confidence=conf,
        confidence_base=_base_confidence(conf),
        pinned=len(all_zones) == 1 and missing_n == 0,
        missing_zones=missing_n,
        live_zones=live_n,
        total_zones=len(valid),
        prompt_price=prompt_price,
        completion_price=completion_price,
        pue=pue_mid,
        pue_low=pue_lo,
        pue_high=pue_hi,
        pue_source=pue_src,
        live_share=round(live_n / len(valid), 3),
        btm_power=tc.provider_btm(provider),
        btm_blended=btm_blended,
        model=resolved_model,
        hardware_class=hw_class,
        hardware_source=hw_src,
        energy_tier=e_tier,
        energy_source=e_src,
        it_wh_low=it_lo,
        it_wh_mid=it_mid,
        it_wh_high=it_hi,
        energy_wh_low=en_lo,
        energy_wh_mid=en_mid,
        energy_wh_high=en_hi,
        carbon_g_low=cg_lo,
        carbon_g_mid=cg_mid,
        carbon_g_high=cg_hi,
        embodied_g=emb_mid,
        cache_read_price=cache_read_price,
        task_cost_usd=task_cost_usd,
        latency_p50_ms=_parse_stat_p50(ep.get("latency_last_30m")),
        throughput_p50_tps=_parse_stat_p50(ep.get("throughput_last_30m")),
        uptime_30m=_parse_price(ep.get("uptime_last_30m")),
    )


def _sort_key_for(mode: str, strategy: str):
    if mode == "carbon":
        def key(s: EndpointScore):
            primary = {
                "high": s.carbon_g_high,
                "mid": s.carbon_g_mid,
                "low": s.carbon_g_low,
            }[strategy]
            return (
                primary is None,
                round(primary, 9) if primary is not None else float("inf"),
                s.missing_zones > 0,
                round(s.carbon_g_mid, 9) if s.carbon_g_mid is not None else float("inf"),
                s.btm_power,
                s.total_zones,
                -CONFIDENCE_RANK[s.confidence_base],
                s.task_cost_usd is None,
                s.task_cost_usd if s.task_cost_usd is not None else float("inf"),
                s.tag,
            )
        return key
    if mode == "grid":
        def key(s: EndpointScore):
            primary = {
                "high": s.intensity_high * s.pue_high,
                "mid": s.intensity_mid * s.pue,
                "low": s.intensity_low * s.pue_low,
            }[strategy]
            return (
                round(primary, 9),
                s.missing_zones > 0,
                round(s.intensity_mid * s.pue, 9),
                s.btm_power,
                s.total_zones,
                -CONFIDENCE_RANK[s.confidence_base],
                s.task_cost_usd is None,
                s.task_cost_usd if s.task_cost_usd is not None else float("inf"),
                s.tag,
            )
        return key
    if mode == "price":
        def key(s: EndpointScore):
            c_tie = s.carbon_g_mid if s.carbon_g_mid is not None else (s.intensity_mid * s.pue)
            return (
                s.task_cost_usd is None,
                s.task_cost_usd if s.task_cost_usd is not None else float("inf"),
                c_tie,
                s.tag,
            )
        return key
    if mode == "throughput":
        def key(s: EndpointScore):
            return (
                s.throughput_p50_tps is None,
                -(s.throughput_p50_tps or 0.0),
                s.tag,
            )
        return key
    if mode == "latency":
        def key(s: EndpointScore):
            return (
                s.latency_p50_ms is None,
                s.latency_p50_ms if s.latency_p50_ms is not None else float("inf"),
                s.tag,
            )
        return key
    raise ValueError(f"Unknown rank_by {mode!r}; expected one of {sorted(VALID_RANK_BY)}")


def rank_endpoints(endpoints: list[dict], *, at_iso: str | None = None,
                   data_region: str | None = None, strategy: str = "high",
                   pinned_only: bool = False, min_confidence: str | None = None,
                   model: str | None = None,
                   prompt_tokens: int = DEFAULT_PROMPT_TOKENS,
                   output_tokens: int = DEFAULT_OUTPUT_TOKENS,
                   cached_tokens: int = 0,
                   total_b: float | None = None,
                   active_b: float | None = None,
                   include_embodied: bool = False,
                   rank_by: str = "auto") -> list[EndpointScore]:
    """Score and rank endpoints by full task carbon (default when model known) or another policy.

    strategy (applies to 'carbon' and 'grid'):
      - 'high' (default): conservative upper bound; rewards pinned low-carbon, efficient deployments.
      - 'mid': midpoint estimate.
      - 'low': optimistic lower bound.

    rank_by:
      - 'auto' (default): full task carbon ('carbon') if model energy is available, else 'grid'.
      - 'carbon': full operational (or +embodied) gCO2e per task.
      - 'grid': PUE-adjusted grid intensity (gCO2e / IT kWh) only.
      - 'price': task USD cost (OpenRouter :floor baseline).
      - 'throughput': highest 30m median tok/s (OpenRouter :nitro baseline).
      - 'latency': lowest 30m median latency ms.
    """
    if strategy not in {"high", "mid", "low"}:
        raise ValueError(f"Unknown strategy {strategy!r}; expected 'high', 'mid', or 'low'")
    if rank_by not in VALID_RANK_BY:
        raise ValueError(f"Unknown rank_by {rank_by!r}; expected one of {sorted(VALID_RANK_BY)}")
    min_rank = CONFIDENCE_RANK.get(min_confidence or "", -1)

    scored: list[EndpointScore] = []
    for ep in endpoints:
        # Skip explicitly offline/error endpoints when OpenRouter reports status != 0.
        if ep.get("status") not in (None, 0):
            continue
        s = score_endpoint(
            ep, at_iso=at_iso, data_region=data_region, model=model,
            prompt_tokens=prompt_tokens, output_tokens=output_tokens,
            cached_tokens=cached_tokens, total_b=total_b, active_b=active_b,
            include_embodied=include_embodied,
        )
        if s is None:
            continue
        if pinned_only and not s.pinned:
            continue
        if CONFIDENCE_RANK[s.confidence_base] < min_rank:
            continue
        scored.append(s)

    if not scored:
        return scored

    eff_mode = rank_by
    if eff_mode == "auto":
        eff_mode = "carbon" if all(s.carbon_g_mid is not None for s in scored) else "grid"
    scored.sort(key=_sort_key_for(eff_mode, strategy))
    return scored


def _paired_log_sigma(a: EndpointScore, b: EndpointScore, use_carbon: bool) -> tuple[float, float, float]:
    """Return (mid_a, mid_b, combined_log_sigma) cancelling shared model-energy terms when identical."""
    same_it = (
        use_carbon
        and a.model == b.model
        and a.hardware_class == b.hardware_class
        and a.energy_tier == b.energy_tier
        and a.quantization == b.quantization
        and a.it_wh_mid == b.it_wh_mid
    )
    if use_carbon and not same_it:
        lo_a, mid_a, hi_a = a.carbon_g_low, a.carbon_g_mid, a.carbon_g_high
        lo_b, mid_b, hi_b = b.carbon_g_low, b.carbon_g_mid, b.carbon_g_high
    else:
        # Either grid-only mode or identical IT energy path: compare PUE x grid intensity directly.
        lo_a, mid_a, hi_a = a.intensity_low * a.pue_low, a.intensity_mid * a.pue, a.intensity_high * a.pue_high
        lo_b, mid_b, hi_b = b.intensity_low * b.pue_low, b.intensity_mid * b.pue, b.intensity_high * b.pue_high
    sig_a = math.log(hi_a / lo_a) / (2.0 * 1.645) if (lo_a and hi_a and hi_a > lo_a > 0) else 0.0
    sig_b = math.log(hi_b / lo_b) / (2.0 * 1.645) if (lo_b and hi_b and hi_b > lo_b > 0) else 0.0
    return float(mid_a or 0.0), float(mid_b or 0.0), math.hypot(sig_a, sig_b)


def paired_prob_lower(a: EndpointScore, b: EndpointScore) -> float:
    """Approximate P(attributed CO2e(a) < attributed CO2e(b)), cancelling identical model/HW terms."""
    use_carbon = a.carbon_g_mid is not None and b.carbon_g_mid is not None
    mid_a, mid_b, sigma = _paired_log_sigma(a, b, use_carbon)
    if mid_a <= 0 or mid_b <= 0:
        return 0.5
    diff = math.log(mid_b / mid_a)
    if sigma < 1e-9:
        return 1.0 if diff > 1e-9 else (0.0 if diff < -1e-9 else 0.5)
    return 0.5 * (1.0 + math.erf(diff / (sigma * math.sqrt(2.0))))


def confidence_tie_set(scores: list[EndpointScore], *, threshold: float = 0.85) -> dict:
    """Assess whether scores[0] is confidently lower-carbon than all alternatives.

    Returns a dict with:
      - abstain: True when at least one alternative has P(best < alt) < threshold
      - threshold: probability cutoff (default 0.85)
      - best_tag: scores[0].tag
      - min_prob_lower: lowest P(best < alt) across alternatives (1.0 if single endpoint)
      - tie_tags: list of tags in the indistinguishable tie-set (always includes best_tag)
      - interval_overlaps_all: True if scores[0]'s full [low, high] band overlaps every alternative
    """
    if not scores:
        return {"abstain": False, "threshold": threshold, "best_tag": None,
                "min_prob_lower": 1.0, "tie_tags": [], "interval_overlaps_all": False}
    best = scores[0]
    if len(scores) == 1:
        return {"abstain": False, "threshold": threshold, "best_tag": best.tag,
                "min_prob_lower": 1.0, "tie_tags": [best.tag], "interval_overlaps_all": False}
    use_carbon = all(s.carbon_g_mid is not None for s in scores)
    tie_tags = [best.tag]
    min_p = 1.0
    overlaps_all = True
    for alt in scores[1:]:
        p = paired_prob_lower(best, alt)
        if p < min_p:
            min_p = p
        if p < threshold:
            tie_tags.append(alt.tag)
        if use_carbon:
            ov = (best.carbon_g_high >= alt.carbon_g_low) and (alt.carbon_g_high >= best.carbon_g_low)
        else:
            ov = ((best.intensity_high * best.pue_high) >= (alt.intensity_low * alt.pue_low)
                  and (alt.intensity_high * alt.pue_high) >= (best.intensity_low * best.pue_low))
        if not ov:
            overlaps_all = False
    return {
        "abstain": len(tie_tags) > 1,
        "threshold": threshold,
        "best_tag": best.tag,
        "min_prob_lower": round(min_p, 3),
        "tie_tags": tie_tags,
        "interval_overlaps_all": overlaps_all,
    }


def compare_policies(scores: list[EndpointScore], *, strategy: str = "high") -> dict:
    """Compare the winning endpoint under full-carbon, grid-only, price, and speed baselines.

    Differences are location-based attributed Scope 2 CO2e deltas, not physical abatement claims.
    """
    if not scores:
        return {}
    has_carbon = all(s.carbon_g_mid is not None for s in scores)
    fc_ranked = sorted(scores, key=_sort_key_for("carbon" if has_carbon else "grid", strategy))
    fc_win = fc_ranked[0]
    fc_mid_win = min(scores, key=_sort_key_for("carbon" if has_carbon else "grid", "mid"))
    grid_win = min(scores, key=_sort_key_for("grid", strategy))

    priced = [s for s in scores if s.task_cost_usd is not None]
    cheap_win = min(priced, key=_sort_key_for("price", strategy)) if priced else None

    with_tps = [s for s in scores if s.throughput_p50_tps is not None]
    fast_win = min(with_tps, key=_sort_key_for("throughput", strategy)) if with_tps else None

    with_lat = [s for s in scores if s.latency_p50_ms is not None]
    lat_win = min(with_lat, key=_sort_key_for("latency", strategy)) if with_lat else None

    def _entry(ep: EndpointScore | None, ref: EndpointScore) -> dict | None:
        if ep is None:
            return None
        out = {
            "tag": ep.tag,
            "provider_name": ep.provider_name,
            "hardware_class": ep.hardware_class,
            "quantization": ep.quantization,
            "pinned": ep.pinned,
            "disagrees_with_carbon": ep.tag != ref.tag,
            "carbon_g_mid": ep.carbon_g_mid,
            "carbon_g_high": ep.carbon_g_high,
            "it_wh_mid": ep.it_wh_mid,
            "grid_pue_high": ep.intensity_high * ep.pue_high,
            "grid_pue_mid": ep.intensity_mid * ep.pue,
            "task_cost_usd": ep.task_cost_usd,
            "throughput_p50_tps": ep.throughput_p50_tps,
            "latency_p50_ms": ep.latency_p50_ms,
        }
        if has_carbon and ep.carbon_g_mid and ref.carbon_g_mid:
            # Positive value means the full-carbon pick has lower attributed CO2e than this baseline.
            out["attributed_carbon_mid_diff_pct"] = round((ep.carbon_g_mid - ref.carbon_g_mid) / ep.carbon_g_mid * 100.0, 2)
            out["attributed_carbon_high_diff_pct"] = round((ep.carbon_g_high - ref.carbon_g_high) / ep.carbon_g_high * 100.0, 2)
        if ep.task_cost_usd is not None and ref.task_cost_usd is not None and ep.task_cost_usd > 0:
            out["cost_delta_pct"] = round((ref.task_cost_usd - ep.task_cost_usd) / ep.task_cost_usd * 100.0, 2)
        return out

    return {
        "strategy": strategy,
        "n_endpoints": len(scores),
        "has_carbon": has_carbon,
        "abstention": confidence_tie_set(fc_ranked),
        "full_carbon": _entry(fc_win, fc_win),
        "full_carbon_mid": _entry(fc_mid_win, fc_win),
        "grid_only": _entry(grid_win, fc_win),
        "cheapest": _entry(cheap_win, fc_win),
        "fastest": _entry(fast_win, fc_win),
        "lowest_latency": _entry(lat_win, fc_win),
    }


def rank_model(model: str, *, host: str = "https://openrouter.ai", at_iso: str | None = None,
               strategy: str = "high", pinned_only: bool = False,
               min_confidence: str | None = None,
               prompt_tokens: int = DEFAULT_PROMPT_TOKENS,
               output_tokens: int = DEFAULT_OUTPUT_TOKENS,
               cached_tokens: int = 0,
               total_b: float | None = None,
               active_b: float | None = None,
               include_embodied: bool = False,
               rank_by: str = "auto") -> list[EndpointScore]:
    """Fetch a model's live endpoints from OpenRouter and rank them."""
    hostname = urllib.parse.urlparse(host).hostname or ""
    data_region = HOST_DATA_REGION.get(hostname)
    eps = fetch_endpoints(model, host=host)
    return rank_endpoints(
        eps, at_iso=at_iso, data_region=data_region, strategy=strategy,
        pinned_only=pinned_only, min_confidence=min_confidence, model=model,
        prompt_tokens=prompt_tokens, output_tokens=output_tokens,
        cached_tokens=cached_tokens, total_b=total_b, active_b=active_b,
        include_embodied=include_embodied, rank_by=rank_by,
    )


def format_table(scores: list[EndpointScore], *, show_baselines: bool = True,
                 strategy: str = "high") -> str:
    if not scores:
        return "No matching endpoints."
    has_carbon = all(s.carbon_g_mid is not None for s in scores)
    if has_carbon:
        lines = [
            f"{'TAG':28s} {'mgCO2e (lo–hi, mid)':24s} {'IT mWh':8s} {'GRID':12s} {'PUE':9s} {'HW':16s} {'$/1k':8s} {'PIN':3s} {'Q'}",
            "-" * 124,
        ]
        for s in scores:
            c_rng = f"{s.carbon_g_low*1000:.1f}–{s.carbon_g_high*1000:.1f} ({s.carbon_g_mid*1000:.1f})"
            g_s = (f"{s.intensity_mid:.0f}" if (s.pinned and abs(s.intensity_high - s.intensity_low) < 0.5)
                   else f"{s.intensity_low:.0f}–{s.intensity_high:.0f}")
            pue_s = f"{s.pue:.2f}" if s.pue_low == s.pue_high else f"{s.pue_low:.2f}–{s.pue_high:.2f}"
            hw_s = f"{(s.hardware_class or '-')[:12]} T{s.energy_tier or '?'}"
            cost_s = f"${s.task_cost_usd*1000:.3f}" if s.task_cost_usd is not None else "-"
            btm = " [BTM!]" if s.btm_blended else (" [BTM-site]" if s.btm_power else "")
            gap = f" [{s.missing_zones} gap]" if s.missing_zones else ""
            lines.append(
                f"{s.tag:28s} {c_rng:24s} {s.it_wh_mid*1000:7.1f}  {g_s:12s} {pue_s:9s} {hw_s:16s} "
                f"{cost_s:8s} {'yes' if s.pinned else 'no':3s} {s.quantization or '-'}{btm}{gap}"
            )
    else:
        lines = [
            f"{'TAG':30s} {'gCO2e/kWh (lo–hi, mid)':24s} {'PUE':10s} {'ZONES':5s} {'LIVE':5s} {'CONF':10s} {'PIN':4s} {'QUANT'}",
            "-" * 103,
        ]
        for s in scores:
            rng = (f"{s.intensity_mid:.0f}" if (s.pinned and abs(s.intensity_high - s.intensity_low) < 0.5)
                   else f"{s.intensity_low:.0f}–{s.intensity_high:.0f} (mid {s.intensity_mid:.0f})")
            pue_s = f"{s.pue:.2f}" if s.pue_low == s.pue_high else f"{s.pue_low:.2f}–{s.pue_high:.2f}"
            btm = " [BTM!]" if s.btm_blended else (" [BTM-site]" if s.btm_power else "")
            gap = f" [{s.missing_zones} zone(s) no data]" if s.missing_zones else ""
            lines.append(
                f"{s.tag:30s} {rng:24s} {pue_s:10s} {s.total_zones:<5d} {s.live_zones}/{s.total_zones:<3d} "
                f"{s.confidence_base:10s} {'yes' if s.pinned else 'no':4s} {s.quantization or '-'}{btm}{gap}"
            )

    tot_z = sum(s.total_zones for s in scores)
    live_z = sum(s.live_zones for s in scores)
    pct = round(live_z / tot_z * 100) if tot_z else 0
    pub_pue = sum(1 for s in scores if s.pue_source == "published")
    cls_pue = sum(1 for s in scores if s.pue_source.startswith("class:"))
    best = scores[0]
    lines.append("")
    lines.append(
        f"Provenance: {live_z}/{tot_z} candidate zone lookups live ({pct}%); "
        f"{pub_pue}/{len(scores)} published PUE, {cls_pue}/{len(scores)} facility-class PUE band."
    )
    if show_baselines and has_carbon and len(scores) > 1:
        cmp = compare_policies(scores, strategy=strategy)
        b_parts: list[str] = []
        g = cmp.get("grid_only")
        if g:
            if g["disagrees_with_carbon"]:
                b_parts.append(f"grid-only={g['tag']} ({g.get('attributed_carbon_mid_diff_pct', 0):+.0f}% attributed mid CO2e diff)")
            else:
                b_parts.append(f"grid-only={g['tag']} (agrees)")
        ch = cmp.get("cheapest")
        if ch:
            if ch["disagrees_with_carbon"]:
                cd = ch.get("cost_delta_pct")
                cd_s = f", {cd:+.0f}% cost" if cd is not None else ""
                b_parts.append(f"cheapest={ch['tag']} ({ch.get('attributed_carbon_mid_diff_pct', 0):+.0f}% attributed mid CO2e diff{cd_s})")
            else:
                b_parts.append(f"cheapest={ch['tag']} (agrees)")
        fa = cmp.get("fastest")
        if fa:
            b_parts.append(f"fastest={fa['tag']} ({fa['throughput_p50_tps']:.0f} tok/s)")
        if b_parts:
            lines.append("Baselines (location-based attribution, not guaranteed abatement): " + " | ".join(b_parts))
    tie = confidence_tie_set(scores)
    if tie["abstain"]:
        shown = ", ".join(tie["tie_tags"][:4]) + (f", +{len(tie['tie_tags']) - 4} more" if len(tie["tie_tags"]) > 4 else "")
        lines.append(
            f"Abstention: no confident carbon winner under current provider disclosure "
            f"({len(tie['tie_tags'])}/{len(scores)} endpoints overlap at P>=85%; min P={tie['min_prob_lower']:.2f}; tie-set: {shown})."
        )
        tie_pref = {"order": tie["tie_tags"], "allow_fallbacks": True}
        lines.append(f"Tie-set OpenRouter provider filter (or pick cheapest in tie-set): {json.dumps(tie_pref)}")
        lines.append(f"Conservative upper-bound pick only (allow_fallbacks=False disables failover): {json.dumps(best.provider_preference())}")
    else:
        lines.append(f"Recommended OpenRouter provider filter (P>=85% lower attributed CO2e): {json.dumps(best.provider_preference())}")
    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Rank OpenRouter endpoints for a model by full task carbon or baseline policy")
    p.add_argument("model", help="OpenRouter model id, e.g. openai/gpt-oss-120b")
    p.add_argument("--host", default="https://openrouter.ai",
                   help="OpenRouter host (https://openrouter.ai, https://eu.openrouter.ai, https://us.openrouter.ai)")
    p.add_argument("--strategy", choices=["high", "mid", "low"], default="high",
                   help="Sort by worst-case ('high', default), 'mid', or 'low' bound")
    p.add_argument("--rank-by", choices=sorted(VALID_RANK_BY), default="auto",
                   help="Ranking policy: auto (full task carbon when model known), carbon, grid, price, throughput, latency")
    p.add_argument("--in-tokens", type=int, default=DEFAULT_PROMPT_TOKENS, help="Representative prompt tokens (default 1500)")
    p.add_argument("--out-tokens", type=int, default=DEFAULT_OUTPUT_TOKENS, help="Representative output tokens (default 500)")
    p.add_argument("--cached-tokens", type=int, default=0, help="Representative cached prompt tokens (default 0)")
    p.add_argument("--total-b", type=float, default=None, help="Total params (B) for models outside MODELS")
    p.add_argument("--active-b", type=float, default=None, help="Active params (B) for models outside MODELS")
    p.add_argument("--include-embodied", action="store_true", help="Include amortized embodied hardware CO2e in task carbon")
    p.add_argument("--pinned-only", action="store_true", help="Only include single-zone endpoints")
    p.add_argument("--min-confidence", choices=list(CONFIDENCE_RANK), help="Minimum location confidence")
    p.add_argument("--compare-baselines", action="store_true", help="Output policy baseline comparison JSON (with --json)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    ranked = rank_model(
        a.model, host=a.host, strategy=a.strategy, pinned_only=a.pinned_only,
        min_confidence=a.min_confidence, prompt_tokens=a.in_tokens,
        output_tokens=a.out_tokens, cached_tokens=a.cached_tokens,
        total_b=a.total_b, active_b=a.active_b,
        include_embodied=a.include_embodied, rank_by=a.rank_by,
    )
    if a.json:
        if a.compare_baselines:
            print(json.dumps({"baselines": compare_policies(ranked, strategy=a.strategy),
                              "endpoints": [asdict(s) for s in ranked]}, indent=2))
        else:
            print(json.dumps([asdict(s) for s in ranked], indent=2))
    else:
        print(format_table(ranked, strategy=a.strategy))
