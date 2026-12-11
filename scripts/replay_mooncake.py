#!/usr/bin/env python3
"""External check: how much prompt input real traffic could serve from a prefix cache, by policy.

Source: Mooncake FAST'25 trace release (kvcache-ai/Mooncake @ bbaf4e4, Apache-2.0). Two one-hour
traces of one service's real traffic, conversation and tool/agent, with arrival times, token counts
and anonymized hashes of 512-token prefix blocks. Identical hash IDs mean a reusable KV block. No
prompt text, no API key and no GPU are needed.

Metric: the percentage of all input tokens that belong to a previously seen, contiguous run of full
blocks from the start of the prompt, at the cache the request is sent to.

Policies, both starting empty:
  * shared: one cache serves every request (staying with the incumbent provider);
  * split: requests alternate between two independent caches (switching providers every turn).

Assumptions: unlimited capacity; a request's full blocks are inserted at its arrival; requests are
replayed in timestamp order, ties in file order; each use refreshes a block's expiry, and a block
expires once more than the lifetime has passed since its last use; a final partial block is never
counted or cached. These are cache scenarios on one service's traffic. They measure reuse available,
not energy, and say nothing about any provider's actual cache.

Run:
    python3 scripts/replay_mooncake.py            # the published table and a lifetime sweep
    python3 scripts/replay_mooncake.py --json
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACE_DIR = ROOT / "data" / "mooncake"
COMMIT = "bbaf4e40c058f7e8f6db6ca1cbac8bc45d68e2ee"
SOURCE = f"https://github.com/kvcache-ai/Mooncake/tree/{COMMIT}/FAST25-release/traces"
BLOCK = 512

# SHA-256 of the uncompressed upstream files at COMMIT; the vendored copies are gzip of these bytes.
TRACES = {
    "conversation": ("conversation_trace.jsonl",
                     "b8cbb061a85206d729d91cdc2981f43c9e0d99209dce588d3af5f7934408b9df"),
    "toolagent": ("toolagent_trace.jsonl",
                  "48a2db1a13d3bc05e6330140c64f604ba366df20d3c9e128b5c35a01c1fa5f71"),
}
POLICIES = {"shared": 1, "split": 2}
LIFETIMES_S = (None, 600, 300, 60, 30, 10)


def load_trace(name: str) -> list[dict]:
    """Requests of one trace in replay order, after checking the bytes against the pinned hash."""
    fname, sha = TRACES[name]
    raw = gzip.decompress((TRACE_DIR / f"{fname}.gz").read_bytes())
    got = hashlib.sha256(raw).hexdigest()
    if got != sha:
        raise ValueError(f"{fname}: SHA-256 {got} does not match the pinned upstream {sha}")
    reqs = [json.loads(line) for line in raw.decode().splitlines() if line.strip()]
    return sorted(reqs, key=lambda r: r["timestamp"])  # stable: ties keep file order


def replay(reqs: list[dict], n_caches: int = 1, lifetime_s: float | None = None) -> dict:
    """Replay requests across n_caches caches (request i goes to cache i mod n)."""
    ttl_ms = None if lifetime_s is None else lifetime_s * 1000.0
    caches: list[dict[int, float]] = [{} for _ in range(n_caches)]
    hit = total = 0
    for i, r in enumerate(reqs):
        cache, now = caches[i % n_caches], r["timestamp"]
        total += r["input_length"]
        full = r["hash_ids"][: r["input_length"] // BLOCK]
        k = 0
        for h in full:
            seen = cache.get(h)
            if seen is None or (ttl_ms is not None and now - seen > ttl_ms):
                break
            k += 1
        hit += k * BLOCK
        for h in full:
            cache[h] = now
    return {"requests": len(reqs), "input_tokens": total, "reused_tokens": hit,
            "reused_pct": 100.0 * hit / total if total else 0.0}


def run(lifetimes=LIFETIMES_S) -> dict:
    out: dict = {"source": SOURCE, "commit": COMMIT, "block_tokens": BLOCK, "traces": {}}
    for name in TRACES:
        reqs = load_trace(name)
        rows = []
        for life in lifetimes:
            row = {"lifetime_s": life}
            for pol, n in POLICIES.items():
                row[pol] = round(replay(reqs, n, life)["reused_pct"], 4)
            row["gap_points"] = round(row["shared"] - row["split"], 4)
            rows.append(row)
        out["traces"][name] = {"requests": len(reqs), "by_lifetime": rows}
    return out


def format_table(res: dict) -> str:
    lines = [f"Mooncake FAST'25 traces @ {res['commit'][:7]}: % of input tokens in a reusable full-block prefix",
             "shared = one cache (stay with the incumbent); split = alternate between two caches",
             ""]
    for name, t in res["traces"].items():
        lines.append(f"{name} ({t['requests']:,} requests)")
        lines.append(f"  {'lifetime':>10} {'shared':>8} {'split':>8} {'gap (pts)':>10}")
        for r in t["by_lifetime"]:
            life = "no expiry" if r["lifetime_s"] is None else f"{r['lifetime_s']:g} s"
            lines.append(f"  {life:>10} {r['shared']:>7.2f}% {r['split']:>7.2f}% {r['gap_points']:>10.2f}")
        lines.append("")
    lines.append("Reuse available on one service's traffic, not energy and not any provider's actual cache.")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json", action="store_true", help="print the results as JSON")
    args = ap.parse_args()
    res = run()
    print(json.dumps(res, indent=2) if args.json else format_table(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
