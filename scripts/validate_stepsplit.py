#!/usr/bin/env python3
"""External validation: how the estimator splits a measured batch's GPU energy among its requests.

Source: JouleShare StepSplit (rocky-lq/LLM-Energy-Attribution @ 70cf904, MIT). One NVIDIA H100
running Qwen2.5-7B-Instruct under vLLM: 16 groups of 8 requests, each group run under static and
continuous batching, and the measured busy GPU energy of all 255 nonempty subsets of each group.

The reference split is the exact Shapley value of each request over those measured subsets: its
average marginal energy over every admission order. The sensor measures the group; the Shapley split
is a declared accounting choice, not a measurement of any single request.

Two metrics per batching regime, groups weighted equally:
  * share error: normalize the 8 predicted and the 8 reference values separately and take the
    L1 distance (0 = exact, 2 = disjoint). Half of it is the fraction of the batch's energy that
    would have to move between requests to match the reference.
  * total ratio: sum of the 8 predicted GPU energies over the measured energy of the full group.
    Reported as evidence only. The measured value is busy energy (idle power subtracted), so it is
    not the same boundary as the estimator's GPU term.

This is a single-model, single-GPU stress test. It does not justify a fleet-wide correction and
must not be used to retune the production batch default.

Run:
    python3 scripts/validate_stepsplit.py            # score from the vendored data (offline)
    python3 scripts/validate_stepsplit.py --json
    python3 scripts/validate_stepsplit.py --refresh  # re-download the pinned files and re-vendor
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import statistics
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import token_carbon as tc  # noqa: E402

DATA_PATH = ROOT / "data" / "stepsplit_h100_qwen2.5-7b.json"
REPO = "rocky-lq/LLM-Energy-Attribution"
COMMIT = "70cf9043bd57daef76b59c47148a5e8fd584e09b"
RAW = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/stepsplit/data/groups/h100_qwen2.5-7b"
REGIMES = ("static", "continuous")
TRACES = ("azure_code", "azure_conv", "burstgpt_conv", "mooncake_tool")
GROUPS_PER_TRACE = 4
N = 8

# Qwen2.5-7B-Instruct: 7.61B parameters (dense), BF16 weights; KV bytes per token from config.json
# (28 layers x 4 KV heads x 128 head dim x 2 (K, V) x 2 bytes).
QWEN_TOTAL_B = 7.61
QWEN_KV_BYTES_PER_TOK = 28 * 4 * 128 * 2 * 2  # 57,344

# The upstream token baseline: energy proportional to input + 5 x output tokens.
TOKEN_BASELINE_OUTPUT_WEIGHT = 5


# --- data -----------------------------------------------------------------------------------------

def refresh(path: Path = DATA_PATH) -> dict:
    """Download the 32 pinned group files and write the reduced, hashed copy this check reads."""
    groups, files = [], {}
    for regime in REGIMES:
        for trace in TRACES:
            for g in range(GROUPS_PER_TRACE):
                name = f"{regime}/{trace}_g{g:02d}.json"
                with urllib.request.urlopen(f"{RAW}/{name}", timeout=60) as r:
                    raw = r.read()
                files[name] = hashlib.sha256(raw).hexdigest()
                d = json.loads(raw)
                if d.get("regime") != regime or d.get("trace") != trace:
                    raise ValueError(f"{name}: regime/trace mismatch")
                sub = d["subset_busy_energy_j"]
                if len(d["requests"]) != N or len(sub) != 2 ** N - 1:
                    raise ValueError(f"{name}: expected {N} requests and {2 ** N - 1} subsets")
                groups.append({
                    "regime": regime,
                    "trace": trace,
                    "group": g,
                    "requests": [[q["input_tokens"], q["output_tokens"], q["arrival_s"]]
                                 for q in d["requests"]],
                    # index i holds the subset whose bit mask is i + 1 (bit k = request k)
                    "subset_busy_energy_j": [sub[str(m)] for m in range(1, 2 ** N)],
                })
    out = {
        "_meta": {
            "source": f"https://github.com/{REPO}/tree/{COMMIT}/stepsplit/data",
            "commit": COMMIT,
            "license": "MIT",
            "gpu": "NVIDIA H100",
            "model": "Qwen/Qwen2.5-7B-Instruct",
            "engine": "vLLM",
            "retrieved": dt.date.today().isoformat(),
            "fields": {
                "requests": "[input_tokens, output_tokens, arrival_s] per request",
                "subset_busy_energy_j": "measured busy GPU energy (J) of subset mask i+1, bit k = request k",
            },
            "upstream_sha256": files,
        },
        "groups": groups,
    }
    path.write_text(json.dumps(out, separators=(",", ":")) + "\n")
    return out


def load(path: Path = DATA_PATH) -> dict:
    return json.loads(path.read_text())


# --- reference split ------------------------------------------------------------------------------

def shapley(subset_energy: list[float], n: int = N) -> list[float]:
    """Exact Shapley value of each of n players; subset_energy[m-1] is the value of bit mask m."""
    def v(mask: int) -> float:
        return subset_energy[mask - 1] if mask else 0.0
    w = [math.factorial(k) * math.factorial(n - k - 1) / math.factorial(n) for k in range(n)]
    phi = [0.0] * n
    for i in range(n):
        bit = 1 << i
        for mask in range(2 ** n):
            if mask & bit:
                continue
            phi[i] += w[bin(mask).count("1")] * (v(mask | bit) - v(mask))
    return phi


def share_error(pred: list[float], ref: list[float]) -> float:
    """L1 distance between the two vectors after each is normalized to sum to one."""
    sp, sr = sum(pred), sum(ref)
    return sum(abs(p / sp - r / sr) for p, r in zip(pred, ref))


# --- candidate rules ------------------------------------------------------------------------------

def token_baseline(requests: list[list[float]]) -> list[float]:
    return [i + TOKEN_BASELINE_OUTPUT_WEIGHT * o for i, o, _ in requests]


def local_dense_j(requests: list[list[float]], batch: int) -> list[float]:
    """This project's GPU term for each request, in joules, at an assumed batch size."""
    return [3600.0 * tc.energy(QWEN_TOTAL_B, QWEN_TOTAL_B, int(o), 0.0, quant_bits=16,
                               uncached_in_tokens=int(i), batch=batch,
                               kv_bytes_per_tok=QWEN_KV_BYTES_PER_TOK).gpu_wh
            for i, o, _ in requests]


def rules() -> dict:
    return {
        "token_baseline": ("Upstream token baseline, input + 5 x output", token_baseline),
        "local_b1": ("Local dense GPU estimate, assumed batch 1", lambda r: local_dense_j(r, 1)),
        "local_b8": ("Local dense GPU estimate, assumed batch 8", lambda r: local_dense_j(r, 8)),
        "local_b64": ("Local dense GPU estimate, assumed batch 64", lambda r: local_dense_j(r, 64)),
    }


# --- scoring --------------------------------------------------------------------------------------

def score(data: dict | None = None) -> dict:
    data = data or load()
    out: dict = {"commit": data["_meta"]["commit"], "regimes": {}}
    for regime in REGIMES:
        groups = [g for g in data["groups"] if g["regime"] == regime]
        per_rule = {}
        for key, (label, fn) in rules().items():
            errs, ratios, by_trace = [], [], {}
            for g in groups:
                ref = shapley(g["subset_busy_energy_j"])
                pred = fn(g["requests"])
                e = share_error(pred, ref)
                errs.append(e)
                by_trace.setdefault(g["trace"], []).append(e)
                if key != "token_baseline":
                    ratios.append(sum(pred) / g["subset_busy_energy_j"][-1])
            per_rule[key] = {
                "label": label,
                "share_error": statistics.fmean(errs),
                "energy_moved": statistics.fmean(errs) / 2,
                "share_error_by_trace": {t: statistics.fmean(v) for t, v in sorted(by_trace.items())},
                "total_ratio_median": statistics.median(ratios) if ratios else None,
                "total_ratio_range": [min(ratios), max(ratios)] if ratios else None,
            }
        out["regimes"][regime] = {"n_groups": len(groups), "rules": per_rule}
    return out


def format_table(res: dict) -> str:
    lines = [f"StepSplit H100 Qwen2.5-7B-Instruct @ {res['commit'][:7]}: per-request split of measured batch energy",
             "share error = mean normalized L1 vs exact Shapley reference (0 exact; half = share of energy moved)",
             "",
             f"{'Rule':<46} {'static':>8} {'contin.':>8}   total/measured (median, static | contin.)"]
    for key in rules():
        s = res["regimes"]["static"]["rules"][key]
        c = res["regimes"]["continuous"]["rules"][key]
        tot = ("" if s["total_ratio_median"] is None else
               f"   {s['total_ratio_median']:.2f}x | {c['total_ratio_median']:.2f}x")
        lines.append(f"{s['label']:<46} {s['share_error']:>8.3f} {c['share_error']:>8.3f}{tot}")
    lines.append("")
    lines.append("Single model, single GPU: a stress test, not a calibration. Do not retune the batch default from it.")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--refresh", action="store_true", help="re-download the pinned upstream files")
    ap.add_argument("--json", action="store_true", help="print the scores as JSON")
    args = ap.parse_args()
    data = refresh() if args.refresh else load()
    res = score(data)
    print(json.dumps(res, indent=2) if args.json else format_table(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
