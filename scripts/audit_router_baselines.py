#!/usr/bin/env python3
"""Live & snapshot audit comparing full-carbon routing against grid-only, cheapest, and speed baselines.

Usage:
    python3 scripts/audit_router_baselines.py --write-report
    python3 scripts/audit_router_baselines.py --save-snapshot --write-report
    python3 scripts/audit_router_baselines.py --offline --write-report
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import statistics
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import router
import token_carbon as tc

DEFAULT_SNAPSHOT = ROOT / "data" / "openrouter_endpoints_snapshot.json"
DEFAULT_REPORT = ROOT / "reports" / "Router baseline audit.md"


def fetch_catalog_ids(host: str = "https://openrouter.ai", timeout: int = 30) -> set[str]:
    url = f"{host.rstrip('/')}/api/v1/models"
    req = urllib.request.Request(url, headers={"User-Agent": "grams-per-token/0.3"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read())
    return {m["id"] for m in data.get("data", []) if isinstance(m, dict) and m.get("id")}


def fetch_all_model_endpoints(models: list[str], host: str = "https://openrouter.ai") -> dict[str, list[dict]]:
    catalog = fetch_catalog_ids(host=host)
    out: dict[str, list[dict]] = {}
    for m in models:
        if catalog and m not in catalog:
            continue
        try:
            eps = router.fetch_endpoints(m, host=host, timeout=20)
        except (urllib.error.URLError, TimeoutError, ValueError):
            continue
        active = [e for e in eps if e.get("status") in (None, 0)]
        if active:
            out[m] = active
    return out


def run_audit(endpoints_by_model: dict[str, list[dict]], *,
              prompt_tokens: int = router.DEFAULT_PROMPT_TOKENS,
              output_tokens: int = router.DEFAULT_OUTPUT_TOKENS,
              offline_grid: bool = False) -> dict:
    orig_grid_intensity = router.tc.grid.intensity
    if offline_grid:
        router.tc.grid.intensity = lambda *_a, **_kw: None
    try:
        rows: list[dict] = []
        for model in sorted(endpoints_by_model):
            if model not in tc.MODELS:
                continue
            eps = endpoints_by_model[model]
            scored_hi = router.rank_endpoints(
                eps, model=model, strategy="high",
                prompt_tokens=prompt_tokens, output_tokens=output_tokens,
                rank_by="carbon",
            )
            if len(scored_hi) < 2:
                continue
            cmp_hi = router.compare_policies(scored_hi, strategy="high")
            cmp_mid = router.compare_policies(scored_hi, strategy="mid")
            rows.append({
                "model": model,
                "n_endpoints": len(scored_hi),
                "n_pinned": sum(1 for s in scored_hi if s.pinned),
                "n_priced": sum(1 for s in scored_hi if s.task_cost_usd is not None),
                "n_with_tps": sum(1 for s in scored_hi if s.throughput_p50_tps is not None),
                "high": cmp_hi,
                "mid": cmp_mid,
            })
    finally:
        if offline_grid:
            router.tc.grid.intensity = orig_grid_intensity

    def _summarize(strat_key: str) -> dict:
        n = len(rows)
        if not n:
            return {"n_models": 0}

        def _agg(policy: str) -> dict:
            applicable = [r for r in rows if r[strat_key].get(policy) is not None]
            if not applicable:
                return {"n_applicable": 0}
            dis = [r for r in applicable if r[strat_key][policy]["disagrees_with_carbon"]]
            saved_mid = [r[strat_key][policy]["attributed_carbon_mid_diff_pct"]
                         for r in dis if r[strat_key][policy].get("attributed_carbon_mid_diff_pct") is not None]
            saved_hi = [r[strat_key][policy]["attributed_carbon_high_diff_pct"]
                        for r in dis if r[strat_key][policy].get("attributed_carbon_high_diff_pct") is not None]
            saved_all_mid = [r[strat_key][policy].get("attributed_carbon_mid_diff_pct", 0.0)
                             for r in applicable if r[strat_key][policy].get("attributed_carbon_mid_diff_pct") is not None]
            cost_d = [r[strat_key][policy]["cost_delta_pct"]
                      for r in dis if r[strat_key][policy].get("cost_delta_pct") is not None]
            return {
                "n_applicable": len(applicable),
                "n_disagree": len(dis),
                "disagree_pct": round(len(dis) / len(applicable) * 100.0, 1),
                "median_mid_diff_when_disagree_pct": round(statistics.median(saved_mid), 1) if saved_mid else 0.0,
                "median_high_diff_when_disagree_pct": round(statistics.median(saved_hi), 1) if saved_hi else 0.0,
                "median_mid_diff_all_pct": round(statistics.median(saved_all_mid), 1) if saved_all_mid else 0.0,
                "median_cost_delta_when_disagree_pct": round(statistics.median(cost_d), 1) if cost_d else None,
            }

        abstain_n = sum(1 for r in rows if r[strat_key].get("abstention", {}).get("abstain"))
        overlap_all_n = sum(1 for r in rows if r[strat_key].get("abstention", {}).get("interval_overlaps_all"))
        return {
            "n_models": n,
            "total_endpoints": sum(r["n_endpoints"] for r in rows),
            "n_abstain": abstain_n,
            "abstain_pct": round(abstain_n / n * 100.0, 1),
            "n_interval_overlaps_all": overlap_all_n,
            "grid_only": _agg("grid_only"),
            "cheapest": _agg("cheapest"),
            "fastest": _agg("fastest"),
            "lowest_latency": _agg("lowest_latency"),
        }

    return {
        "generated": dt.date.today().isoformat(),
        "workload": {"prompt_tokens": prompt_tokens, "output_tokens": output_tokens},
        "summary_high": _summarize("high"),
        "summary_mid": _summarize("mid"),
        "models": rows,
    }


def render_markdown(audit: dict, source_note: str) -> str:
    sh = audit["summary_high"]
    sm = audit["summary_mid"]
    w = audit["workload"]
    lines = [
        "# Router baseline audit: full task carbon vs. grid-only, price, and speed",
        "",
        f"*Generated: {audit['generated']} (`grams-per-token v{tc.__version__}`) by `scripts/audit_router_baselines.py`.*",
        f"*Source: {source_note}. Representative workload: `{w['prompt_tokens']}` prompt / `{w['output_tokens']}` output tokens (operational CO2e).*",
        "",
        "## 1. Executive summary",
        "",
        f"Across **{sh['n_models']} live multi-endpoint open-weight models** ({sh['total_endpoints']} active endpoints on OpenRouter), we compare `router.py`'s full attributed task-carbon ranking (`IT energy x PUE x harmonised lifecycle grid intensity`) against three decision baselines: legacy grid-only ranking (`PUE x grid intensity`), cheapest endpoint (`:floor`), and fastest throughput (`:nitro`, when telemetry is exposed).",
        "",
        f"> **Disclosure uncertainty & abstention finding:** Under today's provider disclosure, the top-ranked endpoint's paired uncertainty band overlaps at least one alternative (`P < 85%`) on **{sh['n_abstain']}/{sh['n_models']} models ({sh['abstain_pct']:.1f}%)** (`high` strategy; full `[low, high]` intervals overlap every alternative on **{sh['n_interval_overlaps_all']}/{sh['n_models']}** models). All percentage differences below are **location-based attributed Scope 2 differences**, not guaranteed physical abatement.",
        "",
        "| Strategy | Baseline compared | Applicable models | Disagreement rate | Median attributed mid CO2e diff (when disagree) | Median attributed high CO2e diff (when disagree) | Median cost delta (when disagree) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]

    for label, summ in [("Conservative (`high`)", sh), ("Midpoint (`mid`)", sm)]:
        for p_label, p_key in [("Grid-only (`PUE x I`)", "grid_only"),
                               ("Cheapest (`:floor`)", "cheapest"),
                               ("Fastest (`:nitro`)", "fastest")]:
            d = summ.get(p_key, {})
            if not d.get("n_applicable"):
                lines.append(f"| {label} | {p_label} | 0 | - | - | - | - |")
                continue
            cd = d.get("median_cost_delta_when_disagree_pct")
            cd_s = f"{cd:+.1f}%" if cd is not None else "-"
            lines.append(
                f"| {label} | {p_label} | {d['n_applicable']} | "
                f"**{d['n_disagree']}/{d['n_applicable']} ({d['disagree_pct']:.1f}%)** | "
                f"{d['median_mid_diff_when_disagree_pct']:+.1f}% | "
                f"{d['median_high_diff_when_disagree_pct']:+.1f}% | {cd_s} |"
            )

    lines.extend([
        "",
        "## 2. Where full task carbon disagrees with grid-only (`PUE x I`)",
        "",
        "Cases where hardware efficiency (e.g. Blackwell/GB200/FP4 vs. Hopper/BF16) or tighter energy uncertainty overrides a cleaner nominal electricity grid:",
        "",
        "| Model | Strategy | Full-carbon pick (HW · grid·PUE · mid mg) | Grid-only pick (HW · grid·PUE · mid mg) | Attributed mid diff | Attributed high diff |",
        "|---|---|---|---|---:|---:|",
    ])
    dis_grid_rows = []
    for r in audit["models"]:
        for sk, sl in [("high", "high"), ("mid", "mid")]:
            g = r[sk]["grid_only"]
            fc = r[sk]["full_carbon"]
            if g and g["disagrees_with_carbon"]:
                dis_grid_rows.append((
                    r["model"], sl,
                    f"`{fc['tag']}` ({fc['hardware_class'] or '?'}, {fc['grid_pue_mid']:.0f} g/kWh, {fc['carbon_g_mid']*1000:.1f} mg)",
                    f"`{g['tag']}` ({g['hardware_class'] or '?'}, {g['grid_pue_mid']:.0f} g/kWh, {g['carbon_g_mid']*1000:.1f} mg)",
                    f"{g.get('attributed_carbon_mid_diff_pct', 0):+.1f}%",
                    f"{g.get('attributed_carbon_high_diff_pct', 0):+.1f}%",
                ))
    if dis_grid_rows:
        for row in dis_grid_rows:
            lines.append("| " + " | ".join(row) + " |")
    else:
        lines.append("| *(No disagreements in this snapshot)* | - | - | - | - | - |")

    lines.extend([
        "",
        "## 3. Full task carbon vs. cheapest (`:floor`) per model (`strategy='high'`)",
        "",
        "| Model | Endpoints (pinned) | Abstain (tie-set) | Full-carbon pick | Mid / High mg | $/1k reqs | Cheapest (`:floor`) | Mid / High mg | $/1k reqs | Attributed mid diff | Cost delta |",
        "|---|---:|---|---|---:|---:|---|---:|---:|---:|---:|",
    ])
    for r in audit["models"]:
        fc = r["high"]["full_carbon"]
        ch = r["high"]["cheapest"]
        ab = r["high"].get("abstention", {})
        ab_s = f"yes ({len(ab.get('tie_tags', []))}/{r['n_endpoints']})" if ab.get("abstain") else "no"
        fc_mg = f"{fc['carbon_g_mid']*1000:.1f} / {fc['carbon_g_high']*1000:.1f}"
        fc_c = f"${fc['task_cost_usd']*1000:.3f}" if fc["task_cost_usd"] is not None else "-"
        if ch:
            ch_mg = f"{ch['carbon_g_mid']*1000:.1f} / {ch['carbon_g_high']*1000:.1f}"
            ch_c = f"${ch['task_cost_usd']*1000:.3f}" if ch["task_cost_usd"] is not None else "-"
            saved = "0.0% (same)" if not ch["disagrees_with_carbon"] else f"**{ch.get('attributed_carbon_mid_diff_pct', 0):+.1f}%**"
            cd = ch.get("cost_delta_pct")
            cd_s = "0.0%" if not ch["disagrees_with_carbon"] else (f"{cd:+.0f}%" if cd is not None else "-")
            ch_tag = f"`{ch['tag']}`"
        else:
            ch_tag = ch_mg = ch_c = saved = cd_s = "-"
        lines.append(
            f"| `{r['model']}` | {r['n_endpoints']} ({r['n_pinned']}) | {ab_s} | `{fc['tag']}` | {fc_mg} | {fc_c} | "
            f"{ch_tag} | {ch_mg} | {ch_c} | {saved} | {cd_s} |"
        )

    lines.extend([
        "",
        "## 4. Key findings for carbon-aware routing",
        "",
        f"1. **Endpoint abstention dominates under today's disclosure ({sh['n_abstain']}/{sh['n_models']} models):** Because OpenRouter providers rarely pin a single region or report metered per-endpoint energy, uncertainty bands overlap across endpoints of the same model. Choosing a smaller/sparser model is currently a far more reliable lever than single-model endpoint routing, and this real-world abstention rate is the strongest empirical case for provider disclosure.",
        "2. **Attribution vs. physical abatement:** Ranking on average location-based grid intensity reallocates Scope 2 attribution; it does not guarantee physical system-wide emission reductions without marginal/consequential signals or operator capacity control. Furthermore, conservative `high` differences are positive by construction (since `high` minimises that bound) and can carry significant price markups.",
        "3. **Grid-only vs. full task carbon:** Where a model is served across heterogeneous hardware fleets or quantizations (e.g. FP4 on Blackwell/GB200 vs. BF16/FP8 on Hopper/MI300X), ranking on `PUE x grid intensity` alone misses 2-4x IT energy differences.",
        "4. **Telemetry gap (`:nitro` / latency):** OpenRouter's public `/endpoints` response frequently returns `null` for `throughput_last_30m` and `latency_last_30m`, meaning external customers cannot compare speed vs. carbon systematically without active probing or provider telemetry disclosure.",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit full-carbon routing vs. OpenRouter baselines")
    ap.add_argument("--offline", action="store_true", help="Read saved snapshot instead of querying OpenRouter")
    ap.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT, help="Snapshot JSON path")
    ap.add_argument("--save-snapshot", action="store_true", help="Save fetched live endpoints to snapshot JSON")
    ap.add_argument("--write-report", action="store_true", help="Write reports/Router baseline audit.md")
    ap.add_argument("--report", type=Path, default=DEFAULT_REPORT, help="Report output path")
    ap.add_argument("--in-tokens", type=int, default=router.DEFAULT_PROMPT_TOKENS)
    ap.add_argument("--out-tokens", type=int, default=router.DEFAULT_OUTPUT_TOKENS)
    args = ap.parse_args()

    if args.offline:
        snap = json.loads(args.snapshot.read_text())
        eps_by_model = snap["models"]
        src_note = f"saved snapshot `{args.snapshot.name}` (fetched {snap['_meta']['checked']}), annual grid averages"
    else:
        eps_by_model = fetch_all_model_endpoints(sorted(tc.MODELS))
        src_note = f"live OpenRouter `/api/v1/models/{{id}}/endpoints` ({dt.date.today().isoformat()})"
        if args.save_snapshot:
            payload = {
                "_meta": {
                    "checked": dt.date.today().isoformat(),
                    "description": "Public OpenRouter model endpoint catalog snapshot for offline baseline routing audits.",
                    "source": "https://openrouter.ai/api/v1/models/{model}/endpoints",
                },
                "models": eps_by_model,
            }
            args.snapshot.write_text(json.dumps(payload, indent=2) + "\n")
            print(f"Saved snapshot ({len(eps_by_model)} models) to {args.snapshot}")

    audit = run_audit(
        eps_by_model,
        prompt_tokens=args.in_tokens,
        output_tokens=args.out_tokens,
        offline_grid=args.offline,
    )
    md = render_markdown(audit, src_note)
    if args.write_report:
        args.report.write_text(md)
        print(f"Wrote {args.report}")
    else:
        print(md)


if __name__ == "__main__":
    main()
