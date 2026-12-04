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
                        self.assertLessEqual(r["it_j_p10"], r["it_j_p25"])
                        self.assertLessEqual(r["it_j_p25"], r["it_j_p50"])
                        self.assertLessEqual(r["it_j_p50"], r["it_j_p75"])
                        self.assertLessEqual(r["it_j_p75"], r["it_j_p90"])
                    if r["basis"] in {"both", "gpu_measured"}:
                        self.assertGreater(r["gpu_j_p10"], 0)
                        self.assertLessEqual(r["gpu_j_p10"], r["gpu_j_p25"])
                        self.assertLessEqual(r["gpu_j_p25"], r["gpu_j_p50"])
                        self.assertLessEqual(r["gpu_j_p50"], r["gpu_j_p75"])
                        self.assertLessEqual(r["gpu_j_p75"], r["gpu_j_p90"])
                    for ck in ("curve_it", "curve_gpu"):
                        if ck in r:
                            pts = r[ck]
                            if r["n_points"] >= 5:
                                self.assertGreaterEqual(len(pts), 5, f"binned curve collapsed in {m} {key}")
                            for i in range(len(pts)):
                                self.assertGreater(pts[i][0], 0)
                                self.assertGreater(pts[i][1], 0)
                            for i in range(len(pts) - 1):
                                self.assertLessEqual(pts[i][0], pts[i + 1][0], f"decreasing tok/s in {m} {key}")

    def test_tier4_parametric_vs_inferencex_all_rows(self):
        """Evaluate the pure parametric Tier-4 formula against EVERY datacenter GPU row in
        inferencex_power.json (both 1k/1k and 8k/1k, including GLM-5 and gpt-oss-120b).

        EcoLogits is fitted at B=64 (high batching), whereas InferenceX raw p50 sweeps include
        low-batch interactive runs (especially at 1k/1k), so Tier-4/p50 sits below 1.0x on most
        rows. Documented failure modes are checked explicitly rather than omitted.
        """
        ix = json.loads((DATA / "inferencex_power.json").read_text())["models"]
        known_hw = set(json.loads((DATA / "provider_hardware.json").read_text())["hardware"].keys())
        # Known outlier outside [0.45, 1.55] on 8k/1k non-gpt-oss: MiniMax-M2.5 MI355X FP4 (0.36x)
        known_8k_low_outliers = {
            ("minimax/minimax-m2.5", "mi355x", "fp4", "8k/1k"): (0.30, 0.45),
        }
        checked = 0
        for model, entry in ix.items():
            tot_b, act_b = tc.MODELS[model]
            ls, lk = tc.model_context_profile(model, tot_b, act_b)
            for row in entry["rows"]:
                gpu = row["gpu_family"]
                if gpu not in known_hw:
                    continue
                checked += 1
                prec = row["precision"]
                scen = row["scenario"]
                qb = tc.QUANT_TO_BITS[prec]
                u = 1000 if scen == "1k/1k" else 8000
                with self.subTest(model=model, gpu=gpu, prec=prec, scen=scen):
                    gs = tc._pred_duration_s(act_b, 1000, u, 0, qb, ls)
                    e_h100 = tc.energy(
                        tot_b, act_b, 1000, gs, quant_bits=qb, uncached_in_tokens=u,
                        l_star=ls, l_kv=lk, idle_overhead=1.0,
                    )
                    t4_j = e_h100.server_wh * tc._hw_mult(gpu, True)[1] * 3.6
                    _, p50_j, _, _, _ = tc._row_it_j(row)
                    ratio = t4_j / p50_j
                    key = (model, gpu, prec, scen)
                    if model == "openai/gpt-oss-120b":
                        # Documented sparse-MoE gap (5.1B active / 117B total): Tier 4 underpredicts
                        # strongly; production lookups use Tier 1/2 measured InferenceX rows instead.
                        self.assertGreaterEqual(ratio, 0.10, f"{key}: ratio={ratio:.2f}x")
                        self.assertLess(ratio, 0.40, f"{key}: sparse-MoE gap changed ({ratio:.2f}x)")
                    elif key in known_8k_low_outliers:
                        lo_b, hi_b = known_8k_low_outliers[key]
                        self.assertGreaterEqual(ratio, lo_b, f"{key}: T4={t4_j:.2f} vs p50={p50_j:.2f} ({ratio:.2f}x)")
                        self.assertLessEqual(ratio, hi_b, f"{key}: T4={t4_j:.2f} vs p50={p50_j:.2f} ({ratio:.2f}x)")
                    elif scen == "8k/1k":
                        self.assertGreaterEqual(ratio, 0.45, f"{key}: T4={t4_j:.2f} vs p50={p50_j:.2f} ({ratio:.2f}x)")
                        self.assertLessEqual(ratio, 1.55, f"{key}: T4={t4_j:.2f} vs p50={p50_j:.2f} ({ratio:.2f}x)")
                    else:
                        # 1k/1k sweeps emphasize high-speed / low-batch points (80-160 tok/s) relative to B=64
                        self.assertGreaterEqual(ratio, 0.18, f"{key}: T4={t4_j:.2f} vs p50={p50_j:.2f} ({ratio:.2f}x)")
                        self.assertLessEqual(ratio, 1.20, f"{key}: T4={t4_j:.2f} vs p50={p50_j:.2f} ({ratio:.2f}x)")
        self.assertGreaterEqual(checked, 60, f"Expected >=60 datacenter rows checked, got {checked}")

    def test_tier2_held_out_cross_gpu_accuracy(self):
        """Cross-GPU hardware multiplier scaling predicts held-out measured GPUs within [0.67x, 1.50x],
        using the exact same _row_it_j reading function as the estimator."""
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
                _, src_j, _, _, _ = tc._row_it_j(r_src)
                _, tgt_j, _, _, _ = tc._row_it_j(r_tgt)
                src_m = tc._hw_mult(src_gpu, True)[1]
                tgt_m = tc._hw_mult(tgt_gpu, True)[1]
                pred = src_j * (tgt_m / src_m)
                ratio = pred / tgt_j
                self.assertGreaterEqual(ratio, 0.67, f"{model} {src_gpu}->{tgt_gpu}: pred={pred:.2f} vs actual={tgt_j:.2f}")
                self.assertLessEqual(ratio, 1.50, f"{model} {src_gpu}->{tgt_gpu}: pred={pred:.2f} vs actual={tgt_j:.2f}")

    def test_context_scaling_profiles(self):
        """Architecture-level L_kv priors (set by attention geometry: dense>=40B 4.5k from
        TokenPowerBench 70B, GQA MoE 5k, MLA MoE 9k, hybrid/small-dense 12k) stay consistent with
        TokenPowerBench 70B 2k->10k and InferenceX 8k/1k vs 1k/1k scaling."""
        # Note: MiniMax-M2.5 is the only gqa_moe model in InferenceX, so it is a consistency check
        # rather than an independent held-out test for that architecture class.
        ix_checks = [
            ("moonshotai/kimi-k2.5", 4, 1.30, 1.95),
            ("z-ai/glm-5", 8, 1.40, 2.20),
            ("openai/gpt-oss-120b", 4, 1.35, 2.15),
            ("minimax/minimax-m2.5", 8, 1.55, 2.45),
        ]
        for model, q_bits, r_lo, r_hi in ix_checks:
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
