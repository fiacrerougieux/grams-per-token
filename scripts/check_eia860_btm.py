#!/usr/bin/env python3
"""Spatial cross-check of public-domain EIA-860/860M on-site generators against AI data-centre campuses.

Joins US EIA-860/860M generator CSV records (prime movers GT=combustion gas turbine,
IC=internal combustion engine, FC=fuel cell, >= 1 MW nameplate) against Epoch AI or
provider campus coordinates within a configurable radius (default 2.0 km) using pure
stdlib haversine distance.

Licence: EIA-860/860M data is US federal public domain (https://www.eia.gov/electricity/data/eia860/).
Zero third-party dependencies.

Usage:
    python3 scripts/check_eia860_btm.py --eia eia860m.csv --sites sites.json --radius-km 2.0
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

# Prime movers relevant to behind-the-meter data-centre fossil/fuel-cell generation.
BTM_PRIME_MOVERS: frozenset[str] = frozenset({"GT", "IC", "FC", "CT", "CA", "CS"})

# Representative lifecycle emission factor bands (gCO2e/kWh) by prime mover.
PRIME_MOVER_EF_LIFECYCLE: dict[str, tuple[int, int, int]] = {
    "GT": (490, 560, 700),  # Simple-cycle aeroderivative / industrial gas turbine
    "IC": (520, 600, 740),  # Reciprocating gas / diesel internal combustion engine
    "FC": (380, 440, 520),  # Solid-oxide fuel cell (e.g. Bloom 6,000-7,000 BTU/kWh natural gas)
    "CT": (410, 460, 520),  # Combined-cycle combustion turbine
    "CA": (410, 460, 520),
    "CS": (410, 460, 520),
}


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * r * math.asin(min(1.0, math.sqrt(a)))


def _to_float(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        return float(str(val).replace(",", "").strip())
    except ValueError:
        return None


def load_eia860_generators(path: Path, *, min_mw: float = 1.0) -> list[dict[str, Any]]:
    """Parse an EIA-860/860M generator CSV export and keep >= min_mw GT/IC/FC/CCGT rows with coordinates."""
    out: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f):
            pm = (row.get("Prime Mover Code") or row.get("Prime Mover") or row.get("prime_mover") or "").strip().upper()
            if pm not in BTM_PRIME_MOVERS:
                continue
            mw = _to_float(
                row.get("Nameplate Capacity (MW)") or row.get("Nameplate MW") or row.get("nameplate_mw")
            )
            if mw is None or mw < min_mw:
                continue
            lat = _to_float(row.get("Latitude") or row.get("lat"))
            lon = _to_float(row.get("Longitude") or row.get("lon"))
            if lat is None or lon is None:
                continue
            out.append({
                "plant_id": (row.get("Plant ID") or row.get("Plant Code") or row.get("plant_id") or "").strip(),
                "plant_name": (row.get("Plant Name") or row.get("plant_name") or "").strip(),
                "entity_name": (row.get("Entity Name") or row.get("Utility Name") or row.get("entity_name") or "").strip(),
                "prime_mover": pm,
                "energy_source": (row.get("Energy Source Code") or row.get("Fuel") or row.get("energy_source") or "").strip().upper(),
                "nameplate_mw": round(mw, 2),
                "status": (row.get("Status") or row.get("status") or "").strip(),
                "lat": lat,
                "lon": lon,
                "ef_lifecycle_band": list(PRIME_MOVER_EF_LIFECYCLE.get(pm, (490, 560, 700))),
            })
    return out


def spatial_join_btm(
    sites: list[dict[str, Any]],
    generators: list[dict[str, Any]],
    *,
    radius_km: float = 2.0,
) -> list[dict[str, Any]]:
    """Return sites with one or more EIA-860 generators within radius_km."""
    matches: list[dict[str, Any]] = []
    for site in sites:
        slat, slon = _to_float(site.get("lat")), _to_float(site.get("lon"))
        if slat is None or slon is None:
            continue
        hits: list[dict[str, Any]] = []
        for g in generators:
            dist = haversine_km(slat, slon, g["lat"], g["lon"])
            if dist <= radius_km:
                hits.append({**g, "distance_km": round(dist, 3)})
        if hits:
            hits.sort(key=lambda h: h["distance_km"])
            matches.append({
                "site": site.get("name"),
                "owner": site.get("owner"),
                "tenant": site.get("tenant"),
                "site_mw": site.get("power_mw"),
                "matched_generator_count": len(hits),
                "matched_total_mw": round(sum(h["nameplate_mw"] for h in hits), 2),
                "generators": hits,
            })
    return matches


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Spatially join public-domain EIA-860M generators to data-centre coordinates")
    p.add_argument("--eia", type=Path, required=True, help="Path to EIA-860/860M generator CSV joined with plant coordinates")
    p.add_argument("--sites", type=Path, required=True, help="Path to campus JSON with lat and lon for each site to check")
    p.add_argument("--radius-km", type=float, default=2.0, help="Match radius in km (default 2.0)")
    p.add_argument("--min-mw", type=float, default=1.0, help="Minimum generator nameplate MW (default 1.0)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)

    raw_sites = json.loads(args.sites.read_text(encoding="utf-8"))
    sites = raw_sites.get("campuses", raw_sites) if isinstance(raw_sites, dict) else raw_sites
    if not isinstance(sites, list) or not any(
        _to_float(site.get("lat")) is not None and _to_float(site.get("lon")) is not None
        for site in sites
    ):
        p.error("--sites must contain at least one campus with latitude and longitude")
    gens = load_eia860_generators(args.eia, min_mw=args.min_mw)
    hits = spatial_join_btm(sites, gens, radius_km=args.radius_km)
    if args.json:
        print(json.dumps({"radius_km": args.radius_km, "n_generators_checked": len(gens), "matches": hits}, indent=2))
    else:
        print(f"EIA-860M BTM check: {len(hits)} site(s) matched within {args.radius_km:.1f} km across {len(gens)} generators.")
        for m in hits:
            pms = ", ".join(sorted({g["prime_mover"] for g in m["generators"]}))
            print(f"  - {m['site']} ({m.get('tenant') or m.get('owner') or '?'}): {m['matched_total_mw']:.1f} MW ({pms}, n={m['matched_generator_count']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
