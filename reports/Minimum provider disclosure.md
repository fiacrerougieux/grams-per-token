# Minimum provider disclosure study: simulated information-hiding ablation

*Generated: 2026-12-05 (`grams-per-token v0.3.0`) by `scripts/disclosure_study.py` (seed=42).*

## Purpose & experimental design

> **Scope note:** This simulation is an **internal sensitivity analysis of `token_carbon.py`**, not independent proof of real-world provider error: its simulated ground truth draws from the same grid-intensity table and benchmark datasets (`InferenceX`, `ML.ENERGY v3`) used by the estimator, with independent zone/PUE/GPU draws and a single seed (`42`). The strongest empirical argument for the proposed disclosure spec below is the live 17-model OpenRouter abstention audit in [`reports/Router baseline audit.md`](Router%20baseline%20audit.md), where real-world provider opacity causes overlapping bands across endpoints.

To explore how missing infrastructure fields degrade `token_carbon.py`'s rankings, we construct simulated deployments from vendored physical measurements:

- **Frontier MoE universe (`InferenceX`, 186 deployments):** 62 measured whole-node IT rows across 6 frontier MoEs (`DeepSeek-R1`, `Kimi-K2.5`, `GLM-5`, `Qwen3.5-397B`, `MiniMax-M2.5`, `gpt-oss-120b`), 9 datacenter GPUs (`H100` to `GB300`, `MI300X/325X/355X`), and real speed-vs-energy operating points, paired with 14 real grid zones and realistic facility PUEs (`1.09–1.45`) + provisioned idle (`1.02–1.20×`).
- **Steady-state dense + MoE universe (`ML.ENERGY v3`, 498 deployments):** 249 GPU-measured sweeps (`B ∈ [16, 256]`) across 10 dense models (`8B–405B`) and 8 MoEs on `H100`/`B200` (`bf16`/`fp8`/`mxfp4`), converted to whole-node IT via sampled host multipliers (`1.30–1.50×`) and provisioned idle (`1.02–1.20×`), paired with the same grid and PUE distributions.

Each pair `(A, B)` is evaluated through `token_carbon.py` as provider fields are progressively masked from **L5 (full metered telemetry)** down to **L0a (provider name only)**. Regret is `(G_true(chosen) - G_true(best)) / G_true(best)`.

## 1. Provider selection (same model, two competing deployments)

### 1a. Frontier MoE deployments (InferenceX whole-node IT curves)

| Disclosure tier | Mid acc (all) | Mid acc (`>=1.25×` gap) | Mean regret | P95 regret | `P>=0.85` decisive rate | `P>=0.85` precision | `P>=0.85` regret | Strict non-overlap rate (prec) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **L5: Full telemetry** (zone + PUE + metered block J) | **98.8%** | 100.0% | 0.1% | 0.0% | 95.9% | 100.0% | 0.0% | 89.6% (100.0%) |
| **L4: Region + PUE + GPU + prec** (no batch/util) | **77.9%** | 83.5% | 21.7% | 144.3% | 74.7% | 84.4% | 12.4% | 46.2% (92.4%) |
| **L3: Region + GPU + prec** (no PUE) | **78.3%** | 83.4% | 22.9% | 163.4% | 73.8% | 84.1% | 13.0% | 43.3% (94.0%) |
| **L2: Region + GPU** (no prec, no PUE) | **78.6%** | 83.1% | 23.8% | 160.2% | 65.6% | 87.0% | 9.7% | 30.3% (98.1%) |
| **L1: Region only** (no GPU, prec, PUE) | **75.4%** | 78.9% | 44.3% | 237.2% | 56.6% | 90.4% | 7.0% | 31.9% (96.3%) |
| **L0b: Continent only** (US/EU pool) | **70.8%** | 74.4% | 85.1% | 484.4% | 33.0% | 87.4% | 10.4% | 0.0% (—) |
| **L0a: Opaque global** (provider name only) | **52.8%** | 53.4% | 249.8% | 1301.4% | 0.0% | — | — | 0.0% (—) |

### 1b. Dense & MoE deployments across real batch sizes `B ∈ [16, 256]` (ML.ENERGY v3)

| Disclosure tier | Mid acc (all) | Mid acc (`>=1.25×` gap) | Mean regret | P95 regret | `P>=0.85` decisive rate | `P>=0.85` precision | `P>=0.85` regret | Strict non-overlap rate (prec) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **L5: Full telemetry** (zone + PUE + metered block J) | **97.9%** | 100.0% | 0.1% | 0.0% | 95.1% | 99.6% | 0.0% | 88.8% (100.0%) |
| **L4: Region + PUE + GPU + prec** (no batch/util) | **81.1%** | 84.5% | 10.9% | 71.3% | 53.0% | 94.2% | 2.4% | 22.5% (98.9%) |
| **L3: Region + GPU + prec** (no PUE) | **80.3%** | 83.7% | 11.5% | 76.5% | 51.8% | 94.5% | 2.3% | 22.8% (99.3%) |
| **L2: Region + GPU** (no prec, no PUE) | **79.8%** | 83.1% | 12.1% | 81.2% | 50.0% | 95.0% | 1.8% | 19.8% (100.0%) |
| **L1: Region only** (no GPU, prec, PUE) | **80.0%** | 83.7% | 12.3% | 78.2% | 45.4% | 97.2% | 1.3% | 19.2% (100.0%) |
| **L0b: Continent only** (US/EU pool) | **65.9%** | 67.3% | 65.5% | 340.4% | 20.2% | 87.2% | 6.3% | 0.0% (—) |
| **L0a: Opaque global** (provider name only) | **45.8%** | 45.3% | 190.8% | 1056.4% | 0.0% | — | — | 0.0% (—) |

## 2. Model selection (cross-model comparisons across deployments)

Comparing two *different* models (e.g. `8B` vs. `70B`, or `gpt-oss-120b` vs. `DeepSeek-R1`) across realistic deployments:

| Disclosure tier | Mid acc (all) | Mid acc (`>=1.25×` gap) | Mean regret | P95 regret | `P>=0.85` decisive rate | `P>=0.85` precision | `P>=0.85` regret | Strict non-overlap rate (prec) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **L5: Full telemetry** (zone + PUE + metered block J) | **98.9%** | 100.0% | 0.0% | 0.0% | 96.7% | 99.8% | 0.0% | 93.1% (100.0%) |
| **L4: Region + PUE + GPU + prec** (no batch/util) | **87.5%** | 89.9% | 13.7% | 88.6% | 77.7% | 94.4% | 4.4% | 53.8% (97.8%) |
| **L3: Region + GPU + prec** (no PUE) | **87.3%** | 89.6% | 14.1% | 90.9% | 78.0% | 94.4% | 4.3% | 52.2% (98.2%) |
| **L2: Region + GPU** (no prec, no PUE) | **86.4%** | 88.6% | 18.2% | 107.0% | 77.2% | 93.3% | 5.3% | 49.4% (99.0%) |
| **L1: Region only** (no GPU, prec, PUE) | **85.8%** | 87.9% | 22.9% | 107.7% | 76.6% | 94.7% | 4.3% | 50.7% (99.3%) |
| **L0b: Continent only** (US/EU pool) | **81.4%** | 83.9% | 53.1% | 297.3% | 66.8% | 92.4% | 10.5% | 32.9% (100.0%) |
| **L0a: Opaque global** (provider name only) | **79.3%** | 81.5% | 88.5% | 441.6% | 49.4% | 92.4% | 14.6% | 16.5% (100.0%) |

## 3. Single-field ablation: which single missing variable hurts decisions most?

Starting from **L4 (Region + PUE + GPU + Precision)** and masking exactly one field at a time:

### 3a. Frontier MoE (InferenceX, 9 GPU SKUs + FP4/FP8)

| Masked variable (from L4 baseline) | Mid acc | Δ acc vs L4 | Mean regret | Δ regret vs L4 | `P>=0.85` decisive rate | `P>=0.85` precision |
|---|---:|---:|---:|---:|---:|---:|
| **L4: Region + PUE + GPU + prec** (no batch/util) | 77.9% | +0.0 pp | 21.7% | +0.0 pp | 74.7% | 84.4% |
| L4 minus **PUE** | 78.3% | +0.4 pp | 22.9% | +1.2 pp | 73.8% | 84.1% |
| L4 minus **precision** | 78.4% | +0.5 pp | 21.7% | +0.0 pp | 65.8% | 87.7% |
| L4 minus **GPU SKU** | 78.8% | +0.9 pp | 38.1% | +16.4 pp | 69.9% | 86.9% |
| L4 minus **exact zone** (→ continent) | 69.5% | -8.4 pp | 66.0% | +44.3 pp | 47.2% | 85.5% |
| L4 minus **region** (→ @GLOBAL) | 53.2% | -24.7 pp | 146.8% | +125.1 pp | 8.5% | 60.8% |

### 3b. Dense & MoE (ML.ENERGY v3, H100 vs. B200)

| Masked variable (from L4 baseline) | Mid acc | Δ acc vs L4 | Mean regret | Δ regret vs L4 | `P>=0.85` decisive rate | `P>=0.85` precision |
|---|---:|---:|---:|---:|---:|---:|
| **L4: Region + PUE + GPU + prec** (no batch/util) | 81.1% | +0.0 pp | 10.9% | +0.0 pp | 53.0% | 94.2% |
| L4 minus **PUE** | 80.3% | -0.8 pp | 11.5% | +0.6 pp | 51.8% | 94.5% |
| L4 minus **precision** | 80.1% | -1.0 pp | 11.8% | +0.9 pp | 51.5% | 94.7% |
| L4 minus **GPU SKU** | 81.3% | +0.2 pp | 11.1% | +0.2 pp | 48.4% | 96.9% |
| L4 minus **exact zone** (→ continent) | 68.9% | -12.2 pp | 59.7% | +48.8 pp | 36.8% | 83.5% |
| L4 minus **region** (→ @GLOBAL) | 55.2% | -25.9 pp | 166.2% | +155.3 pp | 4.8% | 66.7% |

## 4. Asymmetric transparency audit: transparent (L4) vs. opaque (L0a)

When Provider A discloses L4 (`region + PUE + GPU + precision`) and Provider B discloses only its name (`L0a`), conservative worst-case ranking (`strategy='high'`) systematically favors A. This table separates **disclosure-reward policy** from **physical accuracy**:

| Universe (same model, A=L4 vs. B=L0a) | `high` picks transparent A | `high` physically right | `high` false reward (B actually cleaner) | `high` mean regret | `mid` physically right | `mid` mean regret | `P>=0.85` decisive rate (prec) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frontier MoE (`InferenceX`) | 81.0% | 58.7% | **37.6%** | 174.5% | 69.1% | 110.4% | 34.8% (85.2%) |
| Dense & MoE (`ML.ENERGY v3`) | 71.2% | 64.4% | **28.9%** | 86.2% | 68.6% | 62.5% | 26.5% (88.1%) |

## 5. Draft Minimum Provider Disclosure Specification

Based on the ablation and abstention results above, the minimum evidence required for a trustworthy comparison depends on the decision type:

| Evidence field | Same-model provider comparison | Cross-model comparison | Empirical justification from ablation |
|---|---|---|---|
| **Execution grid zone** (pinned region, not continent) | **Mandatory** | **Strongly recommended** | Single largest driver: hiding region into `@GLOBAL` drops same-model accuracy by **25–26 pp** (to `53–55%`, near coin flip) and explodes mean regret to **`147–166%`** (`191–250%` when fully opaque L0a). Continent pools (`US`/`EU`) still lose **8–12 pp** accuracy, raise mean regret to **`60–85%`**, and reduce strict non-overlap to `0%`. |
| **Accelerator SKU / family** (e.g. `B200`, `H200`, `MI355X`) | **Mandatory** (where fleets differ) | **Recommended** | Second largest infrastructure driver on heterogeneous frontier fleets (`H100` to `GB300`, `MI300X` to `MI355X`): masking GPU SKU from L4 adds **+16.4 pp** mean regret (`21.7% → 38.1%`) on InferenceX. Smaller effect (`+0.2 pp`) where only `H100` vs. `B200` vary and batch is unobserved. |
| **Serving precision** (`fp4`, `fp8`, `bf16`) | **Recommended** (mandatory on non-FP4 GPUs) | **Optional** | Modest average impact when precision matches native defaults (`<= 1 pp` accuracy change from L4), but reduces `P>=0.85` decisive rate by **8.9 pp** on frontier MoEs and becomes decisive when FP4 is emulated on Hopper/CDNA3 (`1.6×` penalty) or BF16 vs. FP8 dense (`~1.7×`). |
| **Facility PUE** (site or verified fleet average) | **Optional** (useful for tie-breaking) | **Optional** | Smallest marginal impact across both universes (`< 1 pp` accuracy, `<= 1.2 pp` mean regret) because realistic PUEs span `1.09–1.45` (`1.3×`) vs. `10–30×` across grid zones and `2–3×` across GPUs. |
| **Representative workload-block IT energy / operating batch** | **Required for >85% accuracy & close calls** | **Optional** | Even with full L4 infrastructure disclosure, hidden serving batch/interactivity caps same-model accuracy at **`78–81%`** (`11–22%` mean regret). Adding metered block energy (**L4 → L5**) lifts accuracy by **+17 to +21 pp** (to **`98–99%`**), cuts regret to **`0.1%`**, and raises `P>=0.85` decisive coverage from `53–75%` to **`95–96%`**. |

### Key decision-uncertainty findings & recommended abstention policy

1. **Cross-model comparisons are much more robust than same-model provider comparisons:** Even with **region only (L1)**, cross-model accuracy reaches **`85.8%`** (`94.7%` precision at `P>=0.85` across `76.6%` of pairs). Even fully opaque **L0a** retains `79.3%` accuracy (`92.4%` precision on the `49.4%` decisive pairs) because `8B` vs. `70B` vs. `671B` energy ratios dwarf deployment noise.
2. **Mixed statistical meanings across tiers matter for calibration:** On ML.ENERGY (Tier 4, ~90% batch band), `P(A < B) >= 0.85` achieves **`94.2–97.2%` precision** (`1.3–2.4%` regret). On InferenceX (Tier 1, where `[lo, hi]` represents a `p25–p75` interquartile range rather than a 90% interval), the same nominal `P >= 0.85` threshold yields **`84.1–87.0%` precision**, while strict non-overlap achieves **`92.4–98.1%` precision**. Harmonizing all tiers onto a consistent quantile definition (e.g. `p10–p90`) is a concrete next step.
3. **Separate physical advantage from transparency incentives:** When a transparent provider (L4) competes against an opaque global provider (L0a), conservative upper-bound ranking (`strategy='high'`) picks the transparent provider **`71–81%`** of the time, but **`29–38%`** of all pairs are *false disclosure rewards* where the opaque provider was physically cleaner (driving `86–175%` mean regret vs. `63–110%` for `mid`). Customer-facing tools should **withhold a physical lower-carbon claim** when `0.15 < P(A < B) < 0.85` (`~65–74%` of asymmetric pairs) and explicitly label upper-bound rankings as a *disclosure-weighted policy*.
