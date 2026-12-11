"""Pin list prices for the usage report from OpenRouter's public model list (no key, no user data).

    python3 scripts/update_list_prices.py            # fetch and rewrite data/list_prices.json
    python3 scripts/update_list_prices.py FILE.json  # rebuild from a saved /api/v1/models response

Prices are list prices per million tokens as OpenRouter shows them; ":batch" variants and models
without a prompt or completion price are skipped. The report labels every cost figure as a
list-price estimate, and "API-equivalent" for subscription use.
"""
from __future__ import annotations

import json
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "list_prices.json"
URL = "https://openrouter.ai/api/v1/models"
MAKERS = ("anthropic/", "openai/", "google/", "x-ai/", "mistralai/", "deepseek/", "qwen/",
          "moonshotai/", "z-ai/", "meta-llama/", "minimax/")


def _per_mtok(v) -> float | None:
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return round(f * 1e6, 6) if f >= 0 else None


def build(models: list[dict]) -> dict:
    rows: dict[str, dict] = {}
    for m in models:
        mid = str(m.get("id", ""))
        if not mid.startswith(MAKERS) or ":" in mid:
            continue
        p = m.get("pricing") or {}
        prompt, completion = _per_mtok(p.get("prompt")), _per_mtok(p.get("completion"))
        if not prompt or not completion:
            continue
        rows[mid] = {"input": prompt, "output": completion,
                     "cache_read": _per_mtok(p.get("input_cache_read")),
                     "cache_write": _per_mtok(p.get("input_cache_write"))}
    return {"_meta": {"source": URL, "as_of": date.today().isoformat(), "unit": "USD per million tokens",
                      "note": "List prices as shown by OpenRouter; batch variants excluded. A missing cache_read "
                              "or cache_write price is charged at the input price."},
            "models": dict(sorted(rows.items()))}


def main(argv: list[str]) -> int:
    if argv:
        raw = json.loads(Path(argv[0]).read_text())
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "grams-per-token"})
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = json.loads(r.read())
    table = build(raw.get("data", []))
    OUT.write_text(json.dumps(table, indent=1) + "\n")
    print(f"wrote {len(table['models'])} models to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
