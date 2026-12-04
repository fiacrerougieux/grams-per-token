"""Offline non-circular calibration, freshness, and source-completeness checks.

Run: python3 -m unittest test_calibration -v
"""
import datetime as dt
import json
import unittest
import warnings
from pathlib import Path

import token_carbon as tc

DATA = Path(__file__).parent / "data"
MAX_DATA_AGE_DAYS = 180


class CalibrationTests(unittest.TestCase):
    def test_inferencex_single_gpu_schema_and_sources(self):
        """Every InferenceX row must be single-GPU, single-precision, single-scenario with valid basis, curve & source."""
        raw = json.loads((DATA / "inferencex_power.json").read_text())
        models = raw["models"]
        self.assertGreater(len(models), 0)
        for m, entry in models.items():
            with self.subTest(model=m):
                self.assertIn(m, tc.MODELS)
                self.assertTrue(entry.get("ix_model"))
                rows = entry.get("rows", [])
                self.assertGreater(len(rows), 0)
                seen_keys = set()
                for r in rows:
                    self.assertIsInstance(r.get("gpu_family"), str)
                    self.assertTrue(r["gpu_family"])
                    self.assertIn(r.get("scenario"), {"1k/1k", "8k/1k"})
                    self.assertIn(r.get("basis"), {"both", "it_modeled", "gpu_measured"})
                    self.assertGreater(r.get("n_points", 0), 0)
                    self.assertTrue(r.get("source"))
                    key = (r["gpu_family"], r["precision"], r["scenario"])
                    self.assertNotIn(key, seen_keys, f"duplicate row {key} in {m}")
                    seen_keys.add(key)
                    if r["basis"] in {"both", "it_modeled"}:
                        self.assertGreater(r["it_j_p10"], 0)
                        self.assertLessEqual(r["it_j_p10"], r["it_j_p50"])
                        self.assertLessEqual(r["it_j_p50"], r["it_j_p90"])
                    if r["basis"] in {"both", "gpu_measured"}:
                        self.assertGreater(r["gpu_j_p10"], 0)
                        self.assertLessEqual(r["gpu_j_p10"], r["gpu_j_p50"])
                        self.assertLessEqual(r["gpu_j_p50"], r["gpu_j_p90"])
                    for ck in ("curve_it", "curve_gpu"):
                        if ck in r:
                            pts = r[ck]
                            for i in range(len(pts) - 1):
                                self.assertLess(pts[i][0], pts[i + 1][0], f"non-increasing tok/s in {m} {key}")
                                self.assertLessEqual(pts[i][1], pts[i + 1][1] + 1e-6, f"non-monotonic Pareto curve in {m} {key}")

    def test_tier4_parametric_vs_inferencex_non_circular(self):
        """Non-circular test: evaluate the pure parametric Tier-4 formula (bypassing Tier 1/2/3)
        against single-GPU 8k/1k InferenceX rows at matched iso-interactivity operating points."""
        ix = json.loads((DATA / "inferencex_power.json").read_text())["models"]
        # Models where EcoLogits + FLOP prefill + HW multiplier tracks iso-interactivity within [0.65x, 1.55x]
        tight_checks = [
            ("deepseek/deepseek-r1", "b200", "fp4"),
            ("deepseek/deepseek-r1", "mi355x", "fp4"),
            ("deepseek/deepseek-r1", "h200", "fp8"),
            ("deepseek/deepseek-r1", "mi300x", "fp8"),
            ("deepseek/deepseek-r1", "mi325x", "fp8"),
            ("deepseek/deepseek-r1", "mi355x", "fp8"),
            ("moonshotai/kimi-k2.5", "b200", "fp4"),
            ("moonshotai/kimi-k2.5", "b300", "fp4"),
            ("moonshotai/kimi-k2.5", "mi355x", "fp4"),
            ("qwen/qwen3.5-397b-a17b", "b200", "fp8"),
            ("qwen/qwen3.5-397b-a17b", "b300", "fp8"),
            ("qwen/qwen3.5-397b-a17b", "mi355x", "fp8"),
            ("qwen/qwen3.5-397b-a17b", "b200", "fp4"),
            ("qwen/qwen3.5-397b-a17b", "b200", "bf16"),
            ("minimax/minimax-m2.5", "h100", "fp8"),
            ("minimax/minimax-m2.5", "h200", "fp8"),
            ("minimax/minimax-m2.5", "b200", "fp8"),
            ("minimax/minimax-m2.5", "mi325x", "fp8"),
            ("minimax/minimax-m2.5", "mi355x", "fp8"),
        ]
        for model, gpu, prec in tight_checks:
            with self.subTest(model=model, gpu=gpu, prec=prec):
                tot_b, act_b = tc.MODELS[model]
                ls, lk = tc.model_context_profile(model, tot_b, act_b)
                qb = tc.QUANT_TO_BITS[prec]
                gs = tc._pred_duration_s(act_b, 1000, 8000, 0, qb, ls)
                e_h100 = tc.energy(tot_b, act_b, 1000, gs, quant_bits=qb, uncached_in_tokens=8000,
                                   l_star=ls, l_kv=lk, idle_overhead=1.0)
                t4_j = e_h100.server_wh * tc._hw_mult(gpu, True)[1] * 3.6
                row = next(r for r in ix[model]["rows"]
                           if r["gpu_family"] == gpu and r["precision"] == prec and r["scenario"] == "8k/1k")
                _, op_j, _, _, _ = tc._row_it_j(row)
                ratio = t4_j / op_j
                self.assertGreaterEqual(ratio, 0.65, f"{model} {gpu} {prec}: T4={t4_j:.2f} vs IX_op={op_j:.2f} ({ratio:.2f}x)")
                self.assertLessEqual(ratio, 1.55, f"{model} {gpu} {prec}: T4={t4_j:.2f} vs IX_op={op_j:.2f} ({ratio:.2f}x)")

        # Documented parametric failure mode: extreme-sparsity MoE (gpt-oss-120b, 5.1B/117B on 1 GPU)
        # underpredicts in Tier 4 because EcoLogits uses active_b even when B=64 touches all 128 experts.
        tot_b, act_b = tc.MODELS["openai/gpt-oss-120b"]
        ls, lk = tc.model_context_profile("openai/gpt-oss-120b", tot_b, act_b)
        gs = tc._pred_duration_s(act_b, 1000, 8000, 0, 4, ls)
        e_h100 = tc.energy(tot_b, act_b, 1000, gs, quant_bits=4, uncached_in_tokens=8000, l_star=ls, l_kv=lk)
        t4_oss = e_h100.server_wh * tc._hw_mult("b200", True)[1] * 3.6
        row_oss = next(r for r in ix["openai/gpt-oss-120b"]["rows"]
                       if r["gpu_family"] == "b200" and r["scenario"] == "8k/1k")
        _, op_oss, _, _, _ = tc._row_it_j(row_oss)
        self.assertLess(t4_oss, 0.65 * op_oss, "gpt-oss-120b Tier-4 sparse-MoE gap should stay documented until fixed")

    def test_tier2_held_out_cross_gpu_accuracy(self):
        """Cross-GPU hardware multiplier scaling predicts held-out measured GPUs within [0.67x, 1.50x]."""
        ix = json.loads((DATA / "inferencex_power.json").read_text())["models"]
        pairs = [
            ("deepseek/deepseek-r1", "8k/1k", "fp8", "h200", "mi355x"),
            ("deepseek/deepseek-r1", "8k/1k", "fp8", "h200", "mi300x"),
            ("deepseek/deepseek-r1", "8k/1k", "fp8", "h200", "mi325x"),
            ("qwen/qwen3.5-397b-a17b", "8k/1k", "fp8", "b200", "mi355x"),
            ("qwen/qwen3.5-397b-a17b", "8k/1k", "fp8", "b200", "b300"),
            ("openai/gpt-oss-120b", "8k/1k", "fp4", "h200", "b200"),
            ("openai/gpt-oss-120b", "8k/1k", "fp4", "h200", "mi355x"),
            ("minimax/minimax-m2.5", "8k/1k", "fp8", "h100", "h200"),
            ("minimax/minimax-m2.5", "8k/1k", "fp8", "h100", "b200"),
            ("minimax/minimax-m2.5", "8k/1k", "fp8", "h100", "mi325x"),
            ("minimax/minimax-m2.5", "8k/1k", "fp8", "h100", "mi355x"),
        ]
        for model, scen, prec, src_gpu, tgt_gpu in pairs:
            with self.subTest(model=model, src=src_gpu, tgt=tgt_gpu):
                rows = ix[model]["rows"]
                r_src = next(r for r in rows if r["gpu_family"] == src_gpu and r["scenario"] == scen and r["precision"] == prec)
                r_tgt = next(r for r in rows if r["gpu_family"] == tgt_gpu and r["scenario"] == scen and r["precision"] == prec)
                src_p50 = float(r_src["it_j_p50"] if "it_j_p50" in r_src else r_src["gpu_j_p50"] * tc.IT_TO_GPU_RATIO)
                tgt_p50 = float(r_tgt["it_j_p50"] if "it_j_p50" in r_tgt else r_tgt["gpu_j_p50"] * tc.IT_TO_GPU_RATIO)
                src_m = tc._hw_mult(src_gpu, True)[1]
                tgt_m = tc._hw_mult(tgt_gpu, True)[1]
                pred = src_p50 * (tgt_m / src_m)
                ratio = pred / tgt_p50
                self.assertGreaterEqual(ratio, 0.67, f"{model} {src_gpu}->{tgt_gpu}: pred={pred:.2f} vs actual={tgt_p50:.2f}")
                self.assertLessEqual(ratio, 1.50, f"{model} {src_gpu}->{tgt_gpu}: pred={pred:.2f} vs actual={tgt_p50:.2f}")

    def test_out_of_sample_context_scaling(self):
        """Architecture-level L_kv (not tuned per model) predicts out-of-sample 8k/1k iso-interactivity
        ratios on held-out InferenceX models and TokenPowerBench dense 70B 2k->10k."""
        # Held-out InferenceX models checked against their iso-interactivity 8k/1k / 1k/1k ratios
        ix_held_out = [
            ("moonshotai/kimi-k2.5", 4, 1.30, 1.95),     # iso@102 tok/s: 1.36x (b200), 1.43x (mi355x)
            ("z-ai/glm-5", 8, 1.40, 2.20),               # iso@76 tok/s: 1.68-2.03x
            ("openai/gpt-oss-120b", 4, 1.35, 2.15),      # iso@160-230 tok/s: 1.57-2.02x
            ("minimax/minimax-m2.5", 8, 1.55, 2.45),     # iso@75 tok/s: 1.58-2.03x
        ]
        for model, q_bits, r_lo, r_hi in ix_held_out:
            with self.subTest(model=model):
                tot_b, act_b = tc.MODELS[model]
                l_star, l_kv = tc.model_context_profile(model, tot_b, act_b)
                g1 = tc._pred_duration_s(act_b, 1000, 1000, 0, q_bits, l_star)
                g8 = tc._pred_duration_s(act_b, 1000, 8000, 0, q_bits, l_star)
                e1 = tc.energy(tot_b, act_b, 1000, g1, quant_bits=q_bits, uncached_in_tokens=1000, l_star=l_star, l_kv=l_kv)
                e8 = tc.energy(tot_b, act_b, 1000, g8, quant_bits=q_bits, uncached_in_tokens=8000, l_star=l_star, l_kv=l_kv)
                ratio = e8.server_wh / e1.server_wh
                self.assertGreaterEqual(ratio, r_lo, f"{model}: 8k/1k ratio {ratio:.2f} < {r_lo}")
                self.assertLessEqual(ratio, r_hi, f"{model}: 8k/1k ratio {ratio:.2f} > {r_hi}")

        # TokenPowerBench dense 70B: 2k -> 10k context scales ~2.5-3.5x
        ls70, lk70 = tc.model_context_profile("meta-llama/llama-3.3-70b-instruct", 70, 70)
        e_70_2k = tc.energy(70, 70, out_tokens=500, gen_time_s=8.0, quant_bits=16,
                            uncached_in_tokens=2000, l_star=ls70, l_kv=lk70)
        e_70_10k = tc.energy(70, 70, out_tokens=500, gen_time_s=15.0, quant_bits=16,
                             uncached_in_tokens=10000, l_star=ls70, l_kv=lk70)
        ratio_70 = e_70_10k.server_wh / e_70_2k.server_wh
        self.assertGreaterEqual(ratio_70, 2.3)
        self.assertLessEqual(ratio_70, 3.8)

    def test_published_reference_envelopes(self):
        """Sanity check against published empirical anchors (ML.ENERGY, Google/Epoch/OpenAI, Jegham et al.)."""
        l_star, l_kv = tc.model_context_profile("meta-llama/llama-3.1-8b-instruct", 8, 8)
        e_8b = tc.energy(8, 8, out_tokens=500, gen_time_s=4.0, quant_bits=16,
                         uncached_in_tokens=500, l_star=l_star, l_kv=l_kv)
        j_8b_gpu = e_8b.gpu_wh * 3600 / 500
        self.assertGreaterEqual(j_8b_gpu, 0.06)
        self.assertLessEqual(j_8b_gpu, 0.40)

        ls70, lk70 = tc.model_context_profile("meta-llama/llama-3.3-70b-instruct", 70, 70)
        e_70b = tc.energy(70, 70, out_tokens=500, gen_time_s=8.0, quant_bits=16,
                          uncached_in_tokens=500, l_star=ls70, l_kv=lk70, idle_overhead=tc.IDLE_OVERHEAD_MID)
        wh_70b = e_70b.server_wh * tc.DEFAULT_PUE
        self.assertGreaterEqual(wh_70b, 0.10)
        self.assertLessEqual(wh_70b, 1.00)

        lsr, lkr = tc.model_context_profile("deepseek/deepseek-r1", 671, 37)
        e_r1 = tc.energy(671, 37, out_tokens=4000, gen_time_s=80.0, quant_bits=8,
                         uncached_in_tokens=2000, l_star=lsr, l_kv=lkr, idle_overhead=tc.IDLE_OVERHEAD_MID)
        wh_r1 = e_r1.server_wh * tc.DEFAULT_PUE
        self.assertGreater(wh_r1, 3.0)

    def test_data_freshness_dates_present(self):
        """Every reference JSON file must carry a valid ISO check date; warn when older than 180 days."""
        today = dt.date.today()
        files = [
            ("inferencex_power.json", "_meta", "checked"),
            ("provider_hardware.json", "_meta", "checked"),
            ("provider_zones.json", "_meta", "checked"),
            ("annual_intensity.json", "_meta", "fetched"),
        ]
        for fname, section, key in files:
            with self.subTest(file=fname):
                raw = json.loads((DATA / fname).read_text())
                date_str = raw.get(section, {}).get(key)
                self.assertTrue(date_str, f"{fname} missing {section}.{key}")
                checked = dt.date.fromisoformat(date_str)
                age_days = (today - checked).days
                if age_days > MAX_DATA_AGE_DAYS:
                    warnings.warn(
                        f"{fname} was last checked {age_days} days ago ({date_str}); refresh quarterly",
                        UserWarning,
                    )

    def test_annual_intensity_sources_complete(self):
        zones = json.loads((DATA / "annual_intensity.json").read_text())["zones"]
        self.assertGreater(len(zones), 0)
        self.assertIn("SE-SE2", zones)
        for z, entry in zones.items():
            with self.subTest(zone=z):
                self.assertTrue(entry.get("source"))
                self.assertTrue(entry.get("year"))
                self.assertTrue(entry.get("basis"))
                self.assertIsInstance(entry.get("intensity"), (int, float))
                self.assertGreaterEqual(entry["intensity"], 0)

    def test_provider_hardware_sources_complete(self):
        hw_db = json.loads((DATA / "provider_hardware.json").read_text())
        self.assertGreater(len(hw_db["hardware"]), 0)
        for g, spec in hw_db["hardware"].items():
            with self.subTest(gpu=g):
                self.assertTrue(spec.get("sources"), f"{g} missing sources")
                for k in ("mult_moe", "mult_dense"):
                    lo, mid, hi = spec[k]
                    self.assertGreater(lo, 0)
                    self.assertLessEqual(lo, mid)
                    self.assertLessEqual(mid, hi)
        for ov in hw_db.get("provider_model_overrides", []):
            with self.subTest(override=f"{ov['provider']}:{ov['hardware']}"):
                self.assertTrue(ov.get("sources"))
                self.assertIn(ov["hardware"], hw_db["hardware"])
        for prov, pdef in hw_db.get("provider_defaults", {}).items():
            with self.subTest(provider_default=prov):
                self.assertTrue(pdef.get("sources"))

    def test_provider_zones_sources_complete(self):
        providers = json.loads((DATA / "provider_zones.json").read_text())["providers"]
        for name, entry in providers.items():
            with self.subTest(provider=name):
                self.assertTrue(entry.get("basis"))
                if entry.get("confidence") in {"official", "reported"}:
                    self.assertTrue(entry.get("sources"), f"{name} ({entry['confidence']}) missing sources")
                if entry.get("btm"):
                    btm = entry["btm"]
                    self.assertTrue(entry.get("sources"), f"{name} with btm missing sources")
                    self.assertTrue(btm.get("zones"))
                    self.assertEqual(len(btm["f_btm"]), 2)
                    self.assertLessEqual(btm["f_btm"][0], btm["f_btm"][1])
                    for ek in ("ef_lifecycle", "ef_direct"):
                        self.assertEqual(len(btm[ek]), 3)
                        self.assertLessEqual(btm[ek][0], btm[ek][1])
                        self.assertLessEqual(btm[ek][1], btm[ek][2])
                if entry.get("pue") is not None:
                    self.assertTrue(entry.get("pue_source"), f"{name} with pue missing pue_source")
                if entry.get("pue_class") is not None:
                    self.assertIn(entry["pue_class"], tc.PUE_CLASS_BANDS)


if __name__ == "__main__":
    unittest.main()
