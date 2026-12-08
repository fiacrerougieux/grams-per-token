#!/usr/bin/env python3
"""Build dated accelerator fleet vintage priors from Epoch AI CC BY 4.0 CSVs + TrendForce 2026 press prior.

Fetches Epoch AI's explicitly CC BY 4.0 datasets (`data_centers.csv`, `gpu_clusters.csv`,
`ml_hardware.csv`) — explicitly EXCLUDING Epoch's `AI Chip Owners` dataset until its
licence is verified — and builds a compact, attributed `data/fleet_vintage_prior.json`
plus a hardware TDP/HBM cross-check against `data/provider_hardware.json`.

Zero third-party dependencies (Python stdlib only).

Usage:
    python3 scripts/refresh_epoch_priors.py                         # live download from epoch.ai
    python3 scripts/refresh_epoch_priors.py --fixtures-dir ./tmp/   # offline build from local CSVs
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_PATH = ROOT / "data" / "fleet_vintage_prior.json"

EPOCH_CSV_URLS: dict[str, str] = {
    "data_centers": "https://epoch.ai/data/data_centers/data_centers.csv",
    "gpu_clusters": "https://epoch.ai/data/gpu_clusters.csv",
    "ml_hardware": "https://epoch.ai/data/ml_hardware.csv",
}

# TrendForce Jan 2026 press release prior for 2026 new AI-server capacity additions.
TRENDFORCE_2026_SHIPMENT_PRIOR: dict[str, Any] = {
    "gpu_server_share": 0.697,
    "asic_server_share": 0.278,
    "other_share": 0.025,
    "gb300_rack_share_range": [0.70, 0.80],
    "source": "https://www.trendforce.com/presscenter/news/20260120-12887.html",
    "as_of": "2026-01-20",
}


def _download_text(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "grams-per-token/0.4"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def _parse_csv(text: str) -> list[dict[str, str]]:
    return [dict(row) for row in csv.DictReader(io.StringIO(text))]


def _normalize_chip_family(raw: str) -> str | None:
    s = (raw or "").lower()
    for token, canon in (
        ("gb300", "gb300"),
        ("gb200", "gb200"),
        ("b300", "b300"),
        ("b200", "b200"),
        ("h200", "h200"),
        ("h800", "h800"),
        ("h100", "h100"),
        ("mi355", "mi355x"),
        ("mi325", "mi325x"),
        ("mi300", "mi300x"),
        ("tpu v6", "tpu_v6e"),
        ("trillium", "tpu_v6e"),
        ("tpu v5p", "tpu_v5p"),
        ("tpu v5e", "tpu_v5e"),
        ("tpu v4", "tpu_v4"),
    ):
        if token in s:
            return canon
    return None


def _to_float(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        return float(str(val).replace(",", "").strip())
    except ValueError:
        return None


def build_epoch_prior(
    *,
    gpu_clusters_rows: list[dict[str, str]],
    ml_hardware_rows: list[dict[str, str]],
    data_centers_rows: list[dict[str, str]],
    provider_hw: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Derive vintage fleet mix, campus index, and hardware spec cross-check from Epoch CSVs."""
    by_year_chip: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    total_by_chip: dict[str, float] = defaultdict(float)

    for row in gpu_clusters_rows:
        date_s = str(row.get("First Operational Date") or row.get("Date") or row.get("Year") or "")
        yr = date_s[:4] if len(date_s) >= 4 and date_s[:4].isdigit() else "unknown"
        chips = (
            (row.get("Chip type (primary)") or row.get("Chip type") or row.get("Hardware"),
             row.get("Chip quantity (primary)") or row.get("Chip quantity") or row.get("Number of chips")),
            (row.get("Chip type (secondary)"), row.get("Chip quantity (secondary)")),
        )
        for chip, count in chips:
            fam = _normalize_chip_family(chip or "")
            qty = _to_float(count)
            if fam and qty is not None and qty > 0:
                by_year_chip[yr][fam] += qty
                total_by_chip[fam] += qty

    vintage_shares: dict[str, dict[str, float]] = {}
    for yr, counts in sorted(by_year_chip.items()):
        tot = sum(counts.values())
        if tot > 0:
            vintage_shares[yr] = {k: round(v / tot, 4) for k, v in sorted(counts.items(), key=lambda x: -x[1])}

    overall_tot = sum(total_by_chip.values())
    overall_shares = (
        {k: round(v / overall_tot, 4) for k, v in sorted(total_by_chip.items(), key=lambda x: -x[1])}
        if overall_tot > 0 else {}
    )

    # Cross-check TDP & memory specs against our provider_hardware.json table.
    hw_table = (provider_hw or {}).get("hardware", {})
    hw_crosscheck: dict[str, dict[str, Any]] = {}
    for row in ml_hardware_rows:
        name = row.get("Hardware name") or row.get("Name") or ""
        fam = _normalize_chip_family(name)
        if not fam or fam not in hw_table:
            continue
        ep_tdp = _to_float(row.get("TDP (W)") or row.get("TDP"))
        ep_mem_bytes = _to_float(row.get("Memory (bytes)") or row.get("Memory size per board (Byte)"))
        ep_mem = round(ep_mem_bytes / 1e9, 1) if ep_mem_bytes is not None else _to_float(row.get("Memory (GB)"))
        ours = hw_table[fam]
        hw_crosscheck[fam] = {
            "epoch_name": name,
            "epoch_tdp_w": ep_tdp,
            "our_tdp_w": ours.get("tdp_w"),
            "tdp_match": (abs(ep_tdp - ours["tdp_w"]) <= 50) if (ep_tdp and ours.get("tdp_w")) else None,
            "epoch_mem_gb": ep_mem,
            "our_mem_gb": ours.get("mem_gb"),
        }

    # Preserve coordinates when provided. The public campus export lists addresses.
    campuses: list[dict[str, Any]] = []
    for row in data_centers_rows:
        lat = _to_float(row.get("Latitude") or row.get("lat"))
        lon = _to_float(row.get("Longitude") or row.get("lon"))
        title = (row.get("Title") or row.get("Name") or row.get("Campus") or "").strip()
        if not title:
            continue
        campuses.append({
            "name": title,
            "owner": (row.get("Owner") or row.get("Operator") or "").strip() or None,
            "tenant": (row.get("Tenant") or row.get("Users") or "").strip() or None,
            "address": (row.get("Address") or "").strip() or None,
            "power_mw": _to_float(row.get("Power capacity (MW)") or row.get("Current power (MW)") or row.get("Power (MW)")),
            "lat": lat,
            "lon": lon,
        })

    return {
        "_meta": {
            "checked": dt.date.today().isoformat(),
            "source": "Epoch AI Frontier Data Centers, GPU Clusters, and ML Hardware datasets (CC BY 4.0) + TrendForce Jan 2026 press prior",
            "license": "CC BY 4.0 (Epoch AI; https://epoch.ai/data/data-centers-documentation). AI Chip Owners excluded pending explicit licence verification.",
            "sources": list(EPOCH_CSV_URLS.values()) + [TRENDFORCE_2026_SHIPMENT_PRIOR["source"]],
            "n_clusters_parsed": len(gpu_clusters_rows),
            "n_hardware_rows_parsed": len(ml_hardware_rows),
            "n_campuses_parsed": len(campuses),
            "n_campuses_with_coordinates": sum(c["lat"] is not None and c["lon"] is not None for c in campuses),
        },
        "overall_chip_shares": overall_shares,
        "vintage_shares_by_year": vintage_shares,
        "trendforce_2026_new_capacity_prior": TRENDFORCE_2026_SHIPMENT_PRIOR,
        "hardware_spec_crosscheck": hw_crosscheck,
        "campuses": campuses,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Build fleet vintage priors from Epoch AI CC BY 4.0 CSVs")
    p.add_argument("--fixtures-dir", type=Path, default=None, help="Directory with local data_centers.csv, gpu_clusters.csv, ml_hardware.csv")
    p.add_argument("--out", type=Path, default=OUT_PATH)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)

    texts: dict[str, str] = {}
    for key, url in EPOCH_CSV_URLS.items():
        if args.fixtures_dir:
            fp = args.fixtures_dir / f"{key}.csv"
            texts[key] = fp.read_text(encoding="utf-8") if fp.exists() else ""
        else:
            texts[key] = _download_text(url)

    hw_path = ROOT / "data" / "provider_hardware.json"
    provider_hw = json.loads(hw_path.read_text(encoding="utf-8")) if hw_path.exists() else {}
    out = build_epoch_prior(
        gpu_clusters_rows=_parse_csv(texts["gpu_clusters"]),
        ml_hardware_rows=_parse_csv(texts["ml_hardware"]),
        data_centers_rows=_parse_csv(texts["data_centers"]),
        provider_hw=provider_hw,
    )
    txt = json.dumps(out, indent=2) + "\n"
    if args.dry_run:
        print(txt)
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(txt, encoding="utf-8")
        print(f"Wrote {args.out} ({out['_meta']['n_clusters_parsed']} clusters, {out['_meta']['n_campuses_parsed']} campuses).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
