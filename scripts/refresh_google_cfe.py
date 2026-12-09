#!/usr/bin/env python3
"""Refresh data/google_cfe.json from Google's region-carbon-info yearly CSV (Apache-2.0).

Only the "Google CFE" column is kept: the hourly carbon-free energy share Google reports for its
own load in each Cloud region (grid clean share plus Google's contracted clean energy on that grid).
Google's grid-intensity column is operational/consumption-based Electricity Maps data and is NOT
used; the calculator keeps its own lifecycle grid factors.

Usage:
    python3 scripts/refresh_google_cfe.py              # latest year found, writes data/google_cfe.json
    python3 scripts/refresh_google_cfe.py --year 2025
    python3 scripts/refresh_google_cfe.py --csv path/to/2025.csv --year 2025   # offline
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "google_cfe.json"
REPO = "https://github.com/GoogleCloudPlatform/region-carbon-info"
RAW = "https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/{year}.csv"


def parse(text: str) -> dict[str, float]:
    """Region id -> CFE share (0..1). Rows without a CFE value are skipped."""
    out: dict[str, float] = {}
    for row in csv.DictReader(io.StringIO(text)):
        region = (row.get("Google Cloud Region") or "").strip()
        raw = (row.get("Google CFE") or "").strip().rstrip("%")
        if not region or not raw:
            continue
        c = float(raw)
        if c > 1.0:  # tolerate a percentage column
            c /= 100.0
        if not 0.0 <= c <= 1.0:
            raise ValueError(f"CFE share out of range for {region}: {raw}")
        out[region] = round(c, 4)
    if not out:
        raise ValueError("no CFE rows parsed")
    return out


def fetch(year: int) -> str:
    with urllib.request.urlopen(RAW.format(year=year), timeout=30) as r:
        return r.read().decode()


def build(text: str, year: int) -> dict:
    return {
        "_meta": {
            "description": "Google hourly carbon-free energy (CFE) share per Google Cloud region. Used only for the "
                           "optional 'provider contracts' view; never changes the physical headline.",
            "source": REPO,
            "licence": "Apache-2.0",
            "year": year,
            "column": "Google CFE",
            "sha256": hashlib.sha256(text.encode()).hexdigest(),
            "fetched": date.today().isoformat(),
            "note": "CFE already includes the grid's own clean share. Google's grid-intensity column is not used "
                    "(operational basis, not the project's lifecycle basis).",
        },
        "regions": parse(text),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--year", type=int)
    ap.add_argument("--csv", type=Path, help="read a local CSV instead of fetching")
    a = ap.parse_args()
    if a.csv:
        if not a.year:
            ap.error("--csv needs --year")
        text, year = a.csv.read_text(), a.year
    else:
        years = [a.year] if a.year else range(date.today().year, date.today().year - 4, -1)
        text = year = None
        for y in years:
            try:
                text, year = fetch(y), y
                break
            except urllib.error.HTTPError:
                continue
        if text is None:
            print("no yearly CSV found", file=sys.stderr)
            return 1
    data = build(text, year)
    OUT.write_text(json.dumps(data, indent=1, sort_keys=False) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(data['regions'])} regions, {year}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
