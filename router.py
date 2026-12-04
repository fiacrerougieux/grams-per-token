"""router: carbon-aware endpoint selection for OpenRouter models.

Fetches the live endpoints for an OpenRouter model (no API key required for the
public catalogue), maps each endpoint's provider + regional tag to grid zones,
looks up carbon intensity via grid.py / annual_intensity.json, and ranks them.

Default ranking uses the *upper bound* (worst-case gCO2e/kWh across candidate
zones). That naturally rewards pinned, verifiable low-carbon endpoints (such as
azure/swedencentral or amazon-bedrock/eu-west-1) over opaque global pools whose
actual location could be anywhere.
"""
from __future__ import annotations

import json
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

    def provider_preference(self, allow_fallbacks: bool = False) -> dict:
        """OpenRouter `provider` request dict pinning this endpoint."""
        return {"only": [self.tag], "allow_fallbacks": allow_fallbacks}


def fetch_endpoints(model: str, host: str = "https://openrouter.ai", timeout: int = 30) -> list[dict]:
    """Fetch public endpoint list for a model from OpenRouter."""
    host = host.rstrip("/")
    url = f"{host}/api/v1/models/{model}/endpoints"
    req = urllib.request.Request(url, headers={"User-Agent": "grams-per-token/0.1"})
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


def score_endpoint(ep: dict, at_iso: str | None = None,
                   data_region: str | None = None) -> EndpointScore | None:
    """Resolve an OpenRouter endpoint object into a scored carbon candidate."""
    provider = ep.get("provider_name") or ""
    tag = ep.get("tag") or provider.lower().replace(" ", "-")
    raw_q = ep.get("quantization")
    quant = (None if not raw_q or str(raw_q).lower() == "unknown" else str(raw_q)) or tc._quant_from_tag(tag)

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
    (pue_lo, pue_mid, pue_hi), pue_src = tc.provider_pue_band(provider)

    return EndpointScore(
        provider_name=provider,
        tag=tag,
        quantization=quant,
        zones=valid,
        intensity_low=min(blended_lows),
        intensity_mid=statistics.median(blended_mids),
        intensity_high=max(blended_highs),
        confidence=conf,
        confidence_base=_base_confidence(conf),
        pinned=len(all_zones) == 1 and missing_n == 0,
        missing_zones=missing_n,
        live_zones=live_n,
        total_zones=len(valid),
        prompt_price=_parse_price(pricing.get("prompt")),
        completion_price=_parse_price(pricing.get("completion")),
        pue=pue_mid,
        pue_low=pue_lo,
        pue_high=pue_hi,
        pue_source=pue_src,
        live_share=round(live_n / len(valid), 3),
        btm_power=tc.provider_btm(provider),
        btm_blended=btm_blended,
    )


def rank_endpoints(endpoints: list[dict], *, at_iso: str | None = None,
                   data_region: str | None = None, strategy: str = "high",
                   pinned_only: bool = False, min_confidence: str | None = None) -> list[EndpointScore]:
    """Score and rank endpoints from lowest to highest carbon intensity.

    strategy:
      - 'high' (default): conservative upper bound across candidate zones; rewards pinned clean regions.
      - 'mid': median across candidate zones.
      - 'low': optimistic lower bound.
    """
    if strategy not in {"high", "mid", "low"}:
        raise ValueError(f"Unknown strategy {strategy!r}; expected 'high', 'mid', or 'low'")
    min_rank = CONFIDENCE_RANK.get(min_confidence or "", -1)

    scored: list[EndpointScore] = []
    for ep in endpoints:
        # Skip explicitly offline/error endpoints when OpenRouter reports status != 0.
        if ep.get("status") not in (None, 0):
            continue
        s = score_endpoint(ep, at_iso=at_iso, data_region=data_region)
        if s is None:
            continue
        if pinned_only and not s.pinned:
            continue
        if CONFIDENCE_RANK[s.confidence_base] < min_rank:
            continue
        scored.append(s)

    def key(s: EndpointScore):
        # Rank by PUE-adjusted intensity (gCO2e per IT kWh); high strategy uses pue_high so published fleet PUEs beat unpublished 1.56 upper bounds.
        primary = {
            "high": s.intensity_high * s.pue_high,
            "mid": s.intensity_mid * s.pue,
            "low": s.intensity_low * s.pue_low,
        }[strategy]
        return (primary, s.missing_zones > 0, s.intensity_mid * s.pue, s.btm_power, s.total_zones, -CONFIDENCE_RANK[s.confidence_base], s.tag)

    scored.sort(key=key)
    return scored


def rank_model(model: str, *, host: str = "https://openrouter.ai", at_iso: str | None = None,
               strategy: str = "high", pinned_only: bool = False,
               min_confidence: str | None = None) -> list[EndpointScore]:
    """Fetch a model's live endpoints from OpenRouter and rank them by carbon intensity."""
    hostname = urllib.parse.urlparse(host).hostname or ""
    data_region = HOST_DATA_REGION.get(hostname)
    eps = fetch_endpoints(model, host=host)
    return rank_endpoints(eps, at_iso=at_iso, data_region=data_region, strategy=strategy,
                          pinned_only=pinned_only, min_confidence=min_confidence)


def format_table(scores: list[EndpointScore]) -> str:
    if not scores:
        return "No matching endpoints."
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
    lines.append(f"Recommended OpenRouter provider filter: {json.dumps(best.provider_preference())}")
    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Rank OpenRouter endpoints for a model by grid carbon intensity")
    p.add_argument("model", help="OpenRouter model id, e.g. openai/gpt-oss-120b")
    p.add_argument("--host", default="https://openrouter.ai",
                   help="OpenRouter host (https://openrouter.ai, https://eu.openrouter.ai, https://us.openrouter.ai)")
    p.add_argument("--strategy", choices=["high", "mid", "low"], default="high",
                   help="Sort by worst-case ('high', default), 'mid', or 'low' candidate intensity")
    p.add_argument("--pinned-only", action="store_true", help="Only include single-zone endpoints")
    p.add_argument("--min-confidence", choices=list(CONFIDENCE_RANK), help="Minimum location confidence")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    ranked = rank_model(a.model, host=a.host, strategy=a.strategy,
                        pinned_only=a.pinned_only, min_confidence=a.min_confidence)
    if a.json:
        print(json.dumps([asdict(s) for s in ranked], indent=2))
    else:
        print(format_table(ranked))
