# Model validation report

*Generated: 2026-12-05 (`grams-per-token v0.3.0`) by `scripts/validate_model.py`.*

Offline, non-circular validation across vendored ML.ENERGY v3 (453 rows), SemiAnalysis InferenceX (78 rows), and MLPerf Inference Power v5.0/v5.1 (12 rows).

## 1. Leave-One-Model-Out (LOMO) CV: dense two-term decode (ML.ENERGY v3 H100)

Fitting `(a_w, c)` by relative least squares on 8 models and predicting the held-out 9th across its full batch sweep (`n = 82` points) gives overall geometric mean **`0.97×`** (`log-SD = 0.184`), and at `B = 64` **`0.95×`** (`0.72×–1.23×`, `log-SD = 0.180`). Fitted coefficients stay tightly stable (`a_w ≈ 0.19–0.21`, `c ≈ 0.0055–0.0061`).

| Held-out model (H100 chat) | Fit `a_w` | Fit `c` | OOS `B=64` | OOS full-sweep geom (min–max) |
|---|---:|---:|---:|---|
| `Qwen/Qwen3-14B` | 0.2084 | 0.00583 | 1.03× | 1.03× (0.93×–1.15×) |
| `Qwen/Qwen3-32B` | 0.2086 | 0.00588 | 1.08× | 1.07× (0.96×–1.14×) |
| `Qwen/Qwen3-8B` | 0.2050 | 0.00567 | 0.81× | 0.80× (0.71×–1.03×) |
| `google/gemma-3-12b-it` | 0.2008 | 0.00585 | 0.72× | 0.78× (0.65×–0.96×) |
| `google/gemma-3-27b-it` | 0.2035 | 0.00582 | 0.85× | 0.87× (0.74×–1.01×) |
| `meta-llama/Llama-3.1-405B-Instruct-FP8` | 0.1998 | 0.00625 | 1.23× | 1.17× (0.91×–1.38×) |
| `meta-llama/Llama-3.1-70B-Instruct` | 0.2032 | 0.00616 | 1.10× | 1.13× (1.06×–1.23×) |
| `meta-llama/Llama-3.1-8B-Instruct` | 0.2055 | 0.00563 | 0.81× | 0.80× (0.69×–1.00×) |
| `meta-llama/Llama-3.3-70B-Instruct` | 0.2047 | 0.00599 | 1.05× | 1.07× (1.04×–1.12×) |

## 2. Leave-One-Family-Out (LOMO) CV: MoE routing-aware decode (InferenceX)

Fitting `kappa_moe` on 5 MoE families and predicting the 6th held-out family across `n = 60` non-CDNA3-FP4 rows gives OOS `p50` geometric mean **`1.02×`** (`log-SD = 0.348`) and matched-interactivity `@75 tok/s` **`0.81×`** (`log-SD = 0.502`).

| Held-out MoE family | Rows | Train `kappa` (`@60` / `p50`) | OOS `p50` geom (min–max) | OOS `@75 tok/s` geom |
|---|---:|---|---:|---:|
| `deepseek/deepseek-r1` | 9 | 3.35 / 4.90 | 1.02× (0.75×–1.20×) | 0.67× |
| `minimax/minimax-m2.5` | 16 | 3.55 / 5.15 | 1.16× (0.64×–1.72×) | 0.82× |
| `moonshotai/kimi-k2.5` | 6 | 3.40 / 4.70 | 0.73× (0.34×–1.17×) | 0.64× |
| `openai/gpt-oss-120b` | 6 | 3.55 / 4.65 | 0.69× (0.40×–0.97×) | 1.29× |
| `qwen/qwen3.5-397b-a17b` | 16 | 4.05 / 5.20 | 1.21× (0.76×–2.19×) | 1.21× |
| `z-ai/glm-5` | 7 | 3.25 / 4.85 | 0.92× (0.78×–1.66×) | 0.33× |

## 3. True out-of-sample Tier-3 transfer check (5 ML.ENERGY MoEs absent from InferenceX)

Evaluates `estimate_it_energy` (Tier 3 routing-aware transfer, no idle) on MoE models that have **no** rows in InferenceX (`ML.ENERGY GPU J/tok × 1.40` reference). Geometric mean `pred / meas`: **`1.94×`** (`log-SD = 0.581`), band coverage: **`5/10 (50%)`**.

| Unseen MoE model | Task · Prec · GPU | `B` | Tier | Measured IT (`×1.40`) | Pred `[low / mid / high]` | Ratio | In band? |
|---|---|---:|---:|---:|---|---:|---|
| `meta-llama/llama-4-maverick` | lm-arena-chat · fp8 · H100 | 64 | T3 | 1.322 | 1.132 / **1.843** / 4.362 | 1.39× | Yes |
| `meta-llama/llama-4-scout` | lm-arena-chat · bf16 · H100 | 64 | T3 | 1.483 | 2.108 / **3.432** / 6.020 | 2.31× | No |
| `openai/gpt-oss-20b` | gpqa · mxfp4 · B200 | 64 | T3 | 0.112 | 0.118 / **0.247** / 0.526 | 2.21× | No |
| `openai/gpt-oss-20b` | gpqa · mxfp4 · H100 | 64 | T3 | 0.143 | 0.528 / **0.931** / 1.654 | 6.50× | No |
| `qwen/qwen3-235b-a22b` | lm-arena-chat · bf16 · B200 | 64 | T3 | 2.860 | 1.105 / **4.204** / 10.577 | 1.47× | Yes |
| `qwen/qwen3-235b-a22b` | lm-arena-chat · bf16 · H100 | 64 | T3 | 3.352 | 4.300 / **7.000** / 12.502 | 2.09× | No |
| `qwen/qwen3-235b-a22b` | lm-arena-chat · fp8 · B200 | 64 | T3 | 2.061 | 0.557 / **1.419** / 3.597 | 0.69× | Yes |
| `qwen/qwen3-235b-a22b` | lm-arena-chat · fp8 · H100 | 64 | T3 | 2.438 | 2.372 / **3.861** / 6.816 | 1.58× | Yes |
| `qwen/qwen3-30b-a3b` | lm-arena-chat · bf16 · B200 | 64 | T3 | 0.349 | 0.150 / **0.570** / 1.430 | 1.63× | Yes |
| `qwen/qwen3-30b-a3b` | lm-arena-chat · bf16 · H100 | 64 | T3 | 0.311 | 0.575 / **0.937** / 1.665 | 3.02× | No |

## 4. Out-of-sample long-output context scaling (`GPQA` vs. `lm-arena-chat`)

Tests `L_kv` on models with both short chat (`~400–600` out) and long reasoning (`~5k–8k` out) at the same batch size in ML.ENERGY v3. Geometric mean `pred_ratio / meas_ratio`: **`1.06×`** (`log-SD = 0.433`).

| Model | Prec · GPU | `B` | Out (chat → GPQA) | `L_kv` | Measured `GPQA/chat` | Predicted `GPQA/chat` | Pred / Meas |
|---|---|---:|---|---:|---:|---:|---:|
| `qwen/qwen3-14b` | bf16 · B200 | 64 | 609 → 6990 | 12000 | 1.74× | 1.25× | **0.72×** |
| `qwen/qwen3-14b` | bf16 · H100 | 64 | 617 → 6711 | 12000 | 1.67× | 1.24× | **0.74×** |
| `qwen/qwen3-235b-a22b` | bf16 · B200 | 64 | 869 → 9434 | 5000 | 0.95× | 1.75× | **1.85×** |
| `qwen/qwen3-235b-a22b` | bf16 · H100 | 32 | 865 → 8955 | 5000 | 0.94× | 1.71× | **1.81×** |
| `qwen/qwen3-235b-a22b` | fp8 · B200 | 64 | 869 → 9158 | 5000 | 1.14× | 1.72× | **1.52×** |
| `qwen/qwen3-235b-a22b` | fp8 · H100 | 64 | 876 → 9020 | 5000 | 1.09× | 1.71× | **1.57×** |
| `qwen/qwen3-30b-a3b` | bf16 · B200 | 64 | 929 → 8298 | 5000 | 1.22× | 1.64× | **1.34×** |
| `qwen/qwen3-30b-a3b` | bf16 · H100 | 64 | 918 → 8116 | 5000 | 1.11× | 1.62× | **1.46×** |
| `qwen/qwen3-32b` | bf16 · B200 | 64 | 631 → 7088 | 12000 | 1.49× | 1.26× | **0.84×** |
| `qwen/qwen3-32b` | bf16 · H100 | 64 | 635 → 7058 | 12000 | 1.46× | 1.25× | **0.86×** |
| `qwen/qwen3-8b` | bf16 · B200 | 64 | 643 → 8368 | 12000 | 2.14× | 1.31× | **0.61×** |
| `qwen/qwen3-8b` | bf16 · H100 | 64 | 644 → 8367 | 12000 | 2.24× | 1.31× | **0.58×** |

## 5. Uncertainty band coverage, sharpness & IT/GPU bridge

| Validation bucket | `n` | Empirical coverage (`meas ∈ [lo, hi]`) | Geom `mid / meas` | Geom sharpness (`hi / lo`) | Center offset (`log`) |
|---|---:|---:|---:|---:|---:|
| ML.ENERGY dense H100 (`B ∈ [16, 256]`) | 64 | **85.9%** (55/64) | 1.25× | 7.12× | -0.18 |
| ML.ENERGY dense B200 (`B ∈ [16, 256]`) | 51 | **92.2%** (47/51) | 0.93× | 7.94× | -0.15 |
| InferenceX MoE `p50` via Tier-4 only (bypassing T1/T2) | 60 | **96.7%** (58/60) | 0.83× | 6.19× | -0.10 |

**Cross-dataset IT / GPU ratios (reference default `1.40×`, band `1.30–1.50×`):**

- Llama-3.1-8B B200 min (ML.ENERGY BF16 GPU vs MLPerf FP4 node_ac): GPU `0.0467` J vs IT `0.0642` J → **`1.37×`**
- openai/gpt-oss-120b B200 (ML.ENERGY GPQA B=64 GPU vs InferenceX 8k/1k p50 IT): GPU `0.181` J vs IT `0.664` J → **`3.68×`**
- deepseek/deepseek-r1 B200 (ML.ENERGY GPQA B=64 GPU vs InferenceX 8k/1k p50 IT): GPU `3.859` J vs IT `4.138` J → **`1.07×`**

## 6. Component shares & variance attribution (Tornado)

For a 500/500 dense 70B prompt at Google PUE `1.09` (`0.319 Wh` vs Google Aug 2025 median `0.24 Wh`):

| Component | `grams-per-token` (70B, PUE 1.09) | Google Aug 2025 median prompt |
|---|---:|---:|
| Accelerator (GPU / TPU) | 47.1% | 58.0% |
| Host (CPU / DRAM / network) | 35.6% | 25.0% |
| Provisioned idle | 9.1% | 10.0% |
| Facility PUE | 8.3% | 8.0% |

**Log-variance attribution across deployment types (1500 in / 500 out):**

| Deployment scenario | Total `hi / lo` | Grid + BTM variance share | IT energy variance share | PUE variance share |
|---|---:|---:|---:|---:|
| Pinned clean (Azure Sweden, DeepSeek-R1) | 3.8× | 0.0% | 100.0% | 0.0% |
| Multi-region neocloud (DeepInfra, DeepSeek-R1) | 11.6× | 63.8% | 35.4% | 0.8% |
| Unpinned + BTM (OpenAI, Llama-3.3-70B) | 4.7× | 4.7% | 93.7% | 1.6% |
| Unpinned + closed size (OpenAI, GPT-4o 200B est) | 5.7× | 3.7% | 95.1% | 1.3% |
