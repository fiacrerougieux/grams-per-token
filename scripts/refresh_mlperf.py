#!/usr/bin/env python3
"""Refresh data/mlperf_power.json from MLCommons Inference Power summary_results.json (Apache-2.0).

Extracts audited whole-node AC wall-power LLM submissions (Llama-3.1-8B, Llama-2-70B, Llama-3.1-405B)
from MLPerf Inference v5.0 and v5.1 (v6.0 has zero power submissions).
Whole-node AC J/out-tok serves as an independent IT-basis throughput-saturation lower bound.

Run:
    python3 scripts/refresh_mlperf.py
"""
import datetime as dt
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "data" / "mlperf_power.json"

VERSIONS = ["v5.0", "v5.1"]
URL_TMPL = "https://raw.githubusercontent.com/mlcommons/inference_results_{ver}/main/summary_results.json"

MODEL_MAP = {
    "llama3.1-8b": ("meta-llama/llama-3.1-8b-instruct", 8.0),
    "llama2-70b-99": ("meta-llama/llama-3.1-70b-instruct", 70.0),
    "llama2-70b-99.9": ("meta-llama/llama-3.1-70b-instruct", 70.0),
    "llama3.1-405b": ("meta-llama/llama-3.1-405b-instruct", 405.0),
}


def _gpu_family(accel: str) -> str | None:
    a = (accel or "").lower()
    if "b200" in a:
        return "b200"
    if "gb200" in a:
        return "gb200"
    if "h200" in a:
        return "h200"
    if "h100" in a:
        return "h100"
    return None


def collect() -> dict:
    rows_out: list[dict] = []
    seen: set[tuple] = set()
    for ver in VERSIONS:
        url = URL_TMPL.format(ver=ver)
        req = urllib.request.Request(url, headers={"User-Agent": "grams-per-token/0.3"})
        with urllib.request.urlopen(req, timeout=25) as r:
            arr = json.loads(r.read())
        for rec in arr:
            if not rec.get("has_power"):
                continue
            m_raw = str(rec.get("Model") or "").lower().strip()
            if m_raw not in MODEL_MAP:
                continue
            or_id, params_b = MODEL_MAP[m_raw]
            watts = rec.get("Power_Result")
            perf = rec.get("Performance_Result") or rec.get("Result")
            units = str(rec.get("Units") or rec.get("Performance_Units") or "")
            if not watts or not perf or float(watts) <= 0 or float(perf) <= 0:
                continue
            # Only keep token-per-second throughput rows (Offline / Server)
            if "token" not in units.lower():
                continue
            gpu = _gpu_family(str(rec.get("Accelerator") or ""))
            if not gpu:
                continue
            j_per_tok = float(watts) / float(perf)
            scen = str(rec.get("Scenario") or "")
            sys_name = str(rec.get("System") or "")
            key = (ver, m_raw, sys_name, scen)
            if key in seen:
                continue
            seen.add(key)
            rows_out.append({
                "mlperf_version": ver,
                "mlperf_model": m_raw,
                "openrouter_id": or_id,
                "params_b": params_b,
                "gpu_family": gpu,
                "accelerator": str(rec.get("Accelerator") or ""),
                "system": sys_name,
                "scenario": scen,
                "category": str(rec.get("Category") or ""),
                "node_power_w": round(float(watts), 2),
                "tokens_per_sec": round(float(perf), 2),
                "node_ac_j_per_out_tok": round(j_per_tok, 4),
                "basis": "node_ac",
                "prefill_folded_in": True,
                "source": url,
            })
    rows_out.sort(key=lambda r: (r["params_b"], r["gpu_family"], r["mlperf_version"], r["scenario"], r["mlperf_model"]))
    return {
        "_meta": {
            "checked": dt.date.today().isoformat(),
            "source": "MLCommons MLPerf Inference Power v5.0 & v5.1 summary_results.json (v6.0 has 0 power rows)",
            "license": "Apache-2.0 (MLCommons inference_results_v5.0 / v5.1)",
            "basis": "node_ac",
            "prefill_folded_in": True,
            "caveat": (
                "Audited AC wall power for whole 8-GPU nodes under throughput-saturated Offline/Server runs "
                "(FP4/FP8 TensorRT-LLM). Serves as a lower-bound IT-basis sanity check on the 1.40x IT/GPU factor."
            ),
        },
        "rows": rows_out,
    }


def main() -> None:
    data = collect()
    if not data["rows"]:
        sys.exit("Refusing to overwrite output: 0 MLPerf Power LLM rows fetched.")
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n")
    print(f"Wrote {OUT_PATH} ({len(data['rows'])} rows)", file=sys.stderr)


if __name__ == "__main__":
    main()
