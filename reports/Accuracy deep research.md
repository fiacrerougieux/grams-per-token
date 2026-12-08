# Combined Deep Research: Closing `token-trace`'s Three Biggest Estimator Blind Spots

*Source attributions in the long-context section were reviewed and revised with AI assistance.*

*Consolidated: 2026-12-04. Merges two independent primary-source research passes for `grams-per-token` (`token_carbon.py`, `router.py`, `grid.py`, `data/`, `test_calibration.py`), explicitly distinguishing **Sourced** values from **Derived / Judgement** figures and reconciling all discrepancies between the two passes.*

---

## Executive Diagnosis

The largest systematic error in `grams-per-token` today is **not** location, PUE, or grid intensity — it is **three hidden assumptions inside the energy model** that were masked by a loose calibration test:

1. **Every call is modeled as H100**, even though major US open-model hosts now serve flagship MoEs on **Blackwell (B200/GB200/GB300)** at roughly **0.45× H100** `J/out-tok` (and H200 at ~0.67×).
2. **Prefill energy is multiplied by GPU count** (`prefill_ratio × f_e × gpus`), inflating MoE prefill by **5–8×** (~49% of our `8k/1k` mid estimate on 16-GPU models like DeepSeek-R1 and Kimi-K2.5), even though prefill is compute-bound and parallelizes across GPUs without multiplying energy.
3. **Context length is treated as zero** (EcoLogits' calibration dataset has a median input of **44 tokens**), omitting both quadratic prefill attention ($L^* \approx 30\text{k}–35\text{k}$ on MLA / dense small models) and KV-cache decode batch collapse ($1/\mathcal{W}$ scaling on dense GQA).

Because `data/inferencex_power.json` **mixed GPU-only and whole-node IT bases** and **pooled H200, MI300X/325X, B200, GB200, and MI355X into one median**, the inflated MoE prefill (+5–8×) and the outdated H100 baseline (~2× above Blackwell) **partially cancelled inside a generous `[0.5×p10, 2×p90]` test envelope**.

---

## 1. Why the Earlier InferenceX "Agreement" Was Coincidental

Two structural flaws in `data/inferencex_power.json` hid the errors:
- **Mixed bases:** `gpt-oss-120b` and `GLM-5` store GPU-only energy (`measuredGpuWatts / outputTputPerGpu`), whereas `DeepSeek-R1`, `Kimi-K2.5`, and `Qwen3.5-397B` store InferenceX whole-node IT energy (`itModeledJPerOutputToken`, excl. PUE). Where rows report both, the **IT / GPU ratio is 1.29–1.51×** (H200 DeepSeek-R1 `1.51`, B200 Kimi `1.40`, MI355X Qwen `1.35`), consistent with TokenPowerBench ("GPUs > 60% of node energy", [arXiv:2512.03024](https://arxiv.org/abs/2512.03024)) and Google's split (58% accelerator / 24–25% host, [Google Cloud](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference)).
- **Pooled hardware:** `DeepSeek-R1` pools H200 with MI300X/MI325X (`~14.7 IT`) and MI355X, dragging the pooled median up to `9.93` when the **H200-only IT median is `7.75`**. `Kimi`, `GLM`, and `Qwen` pool B200, B300, GB200/GB300, and MI355X. None of the rows is an H100 measurement.

Re-evaluating on **single-GPU, matching-basis, idle-removed** terms (converting measured medians to H100-equivalent using derived multipliers `H200 = 0.67`, `B200 = 0.45`):

| Model (`8k/1k`) | Our current mid (no idle) | Prefill share | Mid w/ `0.02` prefill | Single-GPU measured | Derived H100-eq | Current mid ÷ H100-eq |
|---|---|---|---|---|---|---|
| **DeepSeek-R1** | `9.4 IT` | 49% | `6.5 IT` | H200 IT med `7.75` | `≈11.6 IT` | `≈0.8×` |
| **Kimi-K2.5** | `8.9 IT` | 49% | `6.2 IT` | B200 IT med `4.40` | `≈9.8 IT` | `≈0.9×` |
| **Qwen3.5-397B** | `3.8 IT` | 49% | `2.6 IT` | B200 IT med `1.88` | `≈4.2 IT` | `≈0.9×` |
| **GLM-5** | `7.15 GPU` | 49% | `4.2 GPU` | B200+MI355X GPU `5.15` | `≈11.4 GPU` | `≈0.6×` |
| **`gpt-oss-120b`** | `0.31 GPU` | 49% | `0.18 GPU` | H200 GPU p50 `0.87` | `≈1.3 GPU` | `≈0.24×` |

**Takeaway:** On an H100 basis, EcoLogits is **roughly right to 1.6× low** on big MoEs (and `~4×` low on `gpt-oss-120b`). Fixing prefill *alone* without adding the hardware dimension would pull MoE estimates down to `0.55–0.65×` H100-equivalent — accidentally landing near Blackwell for the wrong reason. **Therefore, InferenceX restructuring, prefill FLOP fix, hardware dimension, and tightened calibration tests must ship together.**

Also noted: **`MODEL_NATIVE_QUANT` inconsistency** — `token_carbon.py` lists `kimi-k2.5` as `fp8` while InferenceX runs `fp4`. Quantization sizing and FP4-vs-FP8 hardware multipliers must not double-count precision.

---

## 2. Post-H100 Hardware, Open Empirical Datasets & 5-Tier Fallback Chain

### 2.1 Openly Licensed Benchmark Datasets (Reconciled)

| Dataset | License | Hardware | Basis & Coverage | Role in `grams-per-token` |
|---|---|---|---|---|
| **SemiAnalysis InferenceX / PowerX** ([API](https://inferencex.semianalysis.com/), [Core Repo](https://github.com/SemiAnalysisAI/InferenceX)) | **Core/data: Apache-2.0**; `InferenceX-app` frontend: **GPL-3.0** (never copy frontend code) | H100, H200, B200, B300, GB200, GB300, MI300X, MI325X, MI355X | Both `measuredGpuWatts` and `itModeledJPerOutputToken` (no PUE) across `1k/1k`, `8k/1k`, `1k/8k` | **Primary Tier 1 anchor** for MoEs & multi-GPU sweeps; store one row set per `(model, gpu_family, precision, scenario)` with `run_id`/`date` and interactivity-matched frontier `(p10, p50, p90)`. |
| **ML.ENERGY Benchmark v3** ([arXiv:2601.22076](https://arxiv.org/abs/2601.22076), [HF dataset](https://huggingface.co/datasets/ml-energy/benchmark-v3)) | **Apache-2.0** *(HF auto-gated; bulk download confirmed via HF dataset)* | H100, B200 | GPU-only (Zeus/NVML, vLLM 0.11.1), 46 models, 7 tasks, 1,858 configs | **Co-primary Tier 1 / multiplier anchor** (esp. dense Llama/Qwen/Gemma models absent from InferenceX). Normalize GPU → IT via `1.40× (1.30–1.50)`. |
| **MLPerf Inference v4.1–v5.1** ([MLCommons](https://mlcommons.org/benchmarks/inference-datacenter/)) | **Apache-2.0** | H100, H200, B200, GB200, MI300X/325X/355X | Full-system AC wall power (Power division sparse for ≥70B; Offline throughput + AC node power gives clean cross-check) | Generational ratio cross-check. |
| **TokenPowerBench** ([arXiv:2512.03024](https://arxiv.org/abs/2512.03024)) | **Apache-2.0** | A100, H100 (1B–405B) | Phase-aligned NVML + RAPL + IPMI ratios (batch 32→256: `-25%`; 2k→10k context: `~3×`; 1B→70B: `7.3×`) | Ratio/scaling calibration only. |
| **HF AI Energy Score v2** ([HF blog](https://huggingface.co/blog/sasha/ai-energy-score-v2)) | Data **CC-BY-4.0**, code **MIT** | H100 | `Wh / 1,000 queries` (no output lengths; shows reasoning-mode multipliers up to `154×`) | Reasoning-overhead sanity check only (not `J/tok`). |

### 2.2 Evidenced Provider Hardware Fleets & Custom ASIC Guardrails

- **Evidenced Blackwell serving on US open-model hosts:** Together serves DeepSeek-V3 on **GB200 NVL72**; Fireworks serves Kimi K2 on **B200** (and AMD **MI300X** for Llama 3.1 405B, **MI355** announced for `gpt-oss`); DeepInfra moved large MoEs from Hopper to **Blackwell** (halving token price `$0.20 → $0.10/M`); Baseten, DeepInfra, Fireworks, and Together are named **GB300 NVL72** adopters; Nebius, Crusoe, and CoreWeave deploy **B200/GB200** ([NVIDIA](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/), [Fireworks](https://fireworks.ai/partners/amd)).
- **Quantitative fleet evidence:** Chutes (Bittensor SN64) runs **~50% H200 and ~15% B200** (`2,202 H200 / 673 B200` of `4,360` GPUs, [deaination](https://dashboard.deaination.com/network/bittensor-subnet-64)). Industry macro estimates span IFP (`34% Hopper / 66% Blackwell` by power) vs. Air Street (`<5%` Grace-Blackwell deployed by June 2026). **Judgement for late-2026 open-host blend:** `50/50 Hopper/Blackwell` for large MoEs (`≥100B`), `80/20` otherwise.
- **Hopper / domestic constrained first-party labs:** DeepSeek (H800 / Ascend production code Dec 2026), Alibaba (H800 / H20 / Hopper international) → treat as `≤ H100` efficiency (`1.00×`).
- **Closed-model & custom-ASIC providers (keep flagged, no fake GPU multiplier):**
  - **Anthropic:** >1M **AWS Trainium2** + Google **TPU** + NVIDIA GPUs (`0.8–1.1×` H100-class with high uncertainty).
  - **Google:** **TPU v5p/v6e/v7 Ironwood** (`0.24 Wh` median Gemini prompt full-stack, [arXiv:2508.15734](https://arxiv.org/abs/2508.15734)).
  - **Groq LPU, Cerebras WSE-3, SambaNova SN40L, Tenstorrent:** SRAM-first chips optimize **single-user latency**, not audited batched datacenter `J/tok` (derived `B=1` physics: Cerebras CS-3 `23 kW / 2,100 tok/s ≈ 10.95 J/tok`; SambaNova SN40L `~21.7 J/tok`; Groq 70B requires 8 racks / ~150–200 kW and needs 50k–150k+ aggregate `tok/s` to hit vendor's `1–3 J/tok` claim). Keep in `NON_GPU_PROVIDERS` with widened bands.
- **Observed `tok/s` Pareto inversion guardrail:** On any fixed GPU, faster `tok/s/user` implies a **smaller batch `B` and higher `J/tok`** (e.g., InferenceX H100 Llama 3.3 70B rises from `0.74 J/out-tok` at `38 tok/s` to `1.56 J/out-tok` at `78 tok/s`, `+111%`). Never apply a naive "faster = greener" discount.

### 2.3 Reconciled Hardware Multipliers (`J/out-tok` vs. H100 = 1.00)

*Reconciliation of both passes:* ML.ENERGY v3 (uniform vLLM, FP8/BF16) gives a median B200 reduction of `-35% to -39%` (`0.61–0.65×`), whereas InferenceX (tuned TRT/SGLang + FP4 + MTP on MiniMax-M2.5 / `gpt-oss-120b`) gives `~0.42–0.48×` for B200 and `~0.67×` for H200 (where 141 GB HBM3e fits large MoEs on fewer GPUs than 80 GB H100). Both are captured cleanly by keeping the band wide and separating FP8/vLLM from FP4/tuned MoE where precision is known:

| Hardware Class | Central (MoE / FP4–tuned) | Central (Dense / FP8) | Band | Evidence |
|---|---|---|---|---|
| **H100 / H800** | `1.00` | `1.00` | `1.00` | Baseline (EcoLogits / ML.ENERGY / InferenceX) |
| **H200** | `0.67` | `0.85` | `0.65–0.90` | InferenceX MiniMax (`0.67` MoE HBM win); MLPerf Llama-70B (`0.85–0.90` dense) |
| **B200** | `0.45` | `0.62` | `0.30–0.65` | InferenceX MiniMax/`gpt-oss` (`0.33–0.48`); ML.ENERGY v3 (`0.61–0.65`) |
| **B300** | `0.43` | `0.58` | `0.24–0.60` | InferenceX Kimi/Qwen (`B200 × 0.53–1.0`) |
| **GB200 / GB300 NVL72** | `0.45` | `0.55` | `0.15–0.65` | Down to `~0.3× B200` only for disaggregated wide-EP at low interactivity |
| **MI355X** | `0.60` | `0.65` | `0.45–0.85` | InferenceX MiniMax/`gpt-oss` & MLPerf v5.1 (`B200 × 1.0–1.7`) |
| **MI300X / MI325X** | `1.20` | `1.05` | `0.90–1.50` | Parity on Llama 3.3 70B; `2–4×` worse than H200 on DeepSeek-R1 |

### 2.4 Unified Single-Basis Normalization & 5-Tier Fallback Chain

Normalize **every** measurement to **IT `J/out-tok` (no PUE, no idle)**: multiply GPU-only measurements (ML.ENERGY, InferenceX `measuredGpuWatts`) by **`1.40×` (band `1.30–1.50`)** for HGX nodes, then apply idle (`1.00 / 1.11 / 1.25`) and PUE **once at the end** (never stack Google's `2.4×` active-to-comprehensive factor on top).

1. **Tier 1:** Exact InferenceX `(model, gpu_family, scenario)` row set (`p10`, interactivity-matched frontier `p50`, `p90`), plus Apache-2.0 ML.ENERGY v3 rows for dense models (`Llama 3.1/3.3`, `Qwen3`, `Gemma`) converted via `1.40×`.
2. **Tier 2:** Same model measured on another GPU, scaled by the ratio of hardware multipliers above.
3. **Tier 3:** Architecture-class interpolation (`dense`, `mla_moe`, `gqa_moe`, `hybrid_moe`) by `active_b` (sublinear scaling, cross-checked against TokenPowerBench `7.3×` for `70×` params).
4. **Tier 4:** EcoLogits decode + FLOP prefill, scaled by hardware multiplier (and optional learned per-class residual).
5. **Tier 5:** Plain EcoLogits H100 with widest band (`NON_GPU_PROVIDERS` / unknown models).

Hardware resolution priority: **user override → `data/provider_hardware.json` `(provider, model)` override → provider-class default** (e.g., B200-class for US open hosts on `≥100B` MoEs, Hopper for dense/Chinese 1P) **→ dated global blend** (`50/50` Hopper/Blackwell for large MoE, `80/20` otherwise).

---

## 3. Long-Context Scaling: FLOP Prefill, Cache Reads & KV-Length Decode

### 3.1 Fixing the `× gpus` MoE Prefill Bug
Prefill is compute-bound; parallelizing across 16 GPUs reduces latency rather than multiplying energy. First-principles H100 linear prefill energy per token is:

$$e_{\text{lin}} = \frac{2\, N_{\text{active}}}{\text{MFU} \cdot \text{FLOPS}_{\text{peak}}} \cdot P_{\text{gpu}} \approx 7.9 \times 10^{-7}\ \text{Wh / B}_{\text{active}}\text{ / token}\quad (\text{H100 BF16, 989 TFLOP/s, 700 W, MFU } 0.5)$$

Halved for FP8 (`~3.95e-7 Wh/B_active/tok`, with an MFU uncertainty band `0.35–0.65`). Relative to EcoLogits decode, this yields `0.14–0.17×` for 1–4 GPU dense models (confirming why `0.12` looked plausible on dense 8B/70B) but **`0.015–0.023×` for 8–16 GPU MoEs** (DeepSeek-V3/R1, `gpt-oss-120b`), eliminating the **5–8× MoE prefill inflation**. Cross-checked against Ruf & Detyniecki's credible HF-baseline point (`0.068 J/tok` at 112k, Llama-3.1-8B A100, [arXiv:2610.19819](https://arxiv.org/abs/2610.19819); their vLLM numbers are physically implausible at ~4.5× A100 peak FLOP/s and rejected).

### 3.2 Empirical + Analytical Long-Context Scaling (`16k`–`128k+`)
Both independent research tracks converged on the **exact same prefill geometry** and **complementary decode evidence**:
- **Krupp et al. (Nov 2026)** measured Mistral-Small-2603 (6B active) at input lengths of `10k–200k` on H100 and H200. From the local H200 workload-equivalent coefficients in Table 2, we calculate a prefill crossover of $L^* = \beta_1/\beta_2 \approx 34.8\text{k}$ tokens. The fitted linear-plus-quadratic prefill term implies about `4.7×` energy per input token at 128k relative to its linear baseline. The fitted decode term implies a doubling at about `66k` input tokens at batch 1. [Krupp et al., arXiv:2610.39621v2](https://arxiv.org/html/2610.39621v2)
- **Chen et al. (2026)** derive the $1/\mathcal{W}$ law analytically using published H100 power measurements and a throughput model. Their example projects a drop from 256 concurrent sequences at 4k context to 16 at 64k on H100. [The 1/W Law, arXiv:2603.17280](https://arxiv.org/abs/2603.17280)
- **TokenPowerBench (AAAI 2026, [arXiv:2512.03024](https://arxiv.org/abs/2512.03024)):** Scaling dense Llama-3-70B from `2k → 10k` raises total `J/tok` **~3×**.
- **InferenceX `8k/1k ÷ 1k/1k` check (same B200):** Measured `J/out-tok` jumps **1.8–2.7×** (`gpt-oss` 1.8×, `Kimi` 2.0×, `GLM-5` 2.7×), constraining batched `L_kv` empirically (below batch-1 `66k`, around `4k–15k` once prefill is subtracted).

**Architecture-specific crossover $L^*$ (verified analytically for causal prefill):**
- DeepSeek-R1/V3 (MoE + MLA): **$L^* \approx 29.6\text{k}$** (tiny FP8 KV `34 KB/tok` → **quadratic prefill dominates**)
- Repository default for unknown dense models, rounded from the Mistral-Small fit: **$L^* \approx 35\text{k}$** (`25k–120k` band)
- Llama-3.1-8B (Dense GQA): **$L^* \approx 61.3\text{k}$** (`128 KB/tok` BF16 KV → **KV decode batch collapse dominates**)
- `gpt-oss-120b` (1:1 SWA+GQA): **$L^* \approx 69.2\text{k}$** (`18 KB/tok` FP8 KV)
- Llama-3.1/3.3-70B (Dense GQA): **$L^* \approx 107.7\text{k}$** (`320 KB/tok` BF16 KV → **KV decode batch collapse dominates**)
- Qwen3.5-397B-A17B (3:1 DeltaNet): **$L^* \approx 138.3\text{k}$** (`15 KB/tok` FP8 KV → mild on both)
- Gemma-3-27B (5:1 SWA+GQA): **$L^* \approx 668.9\text{k}$** (linear prefill; moderate KV decode)

**Unified long-context equations (for $U$ uncached input tokens after $C$ cached prefix tokens and $O$ output tokens):**
$$E_{\text{pre}} = e_{\text{lin}} \cdot \left[U + \frac{(C+U)^2 - C^2}{L^*}\right] + e_{\text{read}} \cdot C \qquad \left(e_{\text{read}} \approx 0.05\,e_{\text{lin}},\ \text{band } 0.02\text{–}0.10\right)$$
$$E_{\text{dec}} = O \cdot e_{\text{dec},0} \cdot \left(1 + \frac{C + U + O/2}{L_{\text{kv}}}\right)$$
where `L_kv` is fitted against the InferenceX `8k/1k ÷ 1k/1k` pairs (and varies by architecture KV density: tighter for dense BF16 GQA, wider for MLA/hybrid FP8 KV). This replaces the static `>= 16000` warning with explicit computed multipliers in provenance.

---

## 4. Provider Locations, PUE Classes & Behind-the-Meter Gas Blend (Reconciled)

### 4.1 Reconciling Specific Discrepancies Between the Two Passes
1. **Nebius PUE:** Use the audited **Nebius 2025 Sustainability Report (`1.25` portfolio-wide, `1.20` Finland-1, `1.23` Paris)** ([PDF](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf)) rather than the greenfield full-capacity marketing page (`1.13`).
2. **Fireworks default serverless:** Official docs (`https://docs.fireworks.ai/serverless/us-only-serverless`) now explicitly separate global `api.fireworks.ai` from US-only `us.api.fireworks.ai` (`-us` routers), while Fireworks' new UK Era4 B300 build opens in 2027. Keep the 6 US grid zones under `tags["us"]` and `data_region["us"]`; for untagged `fireworks`, note global routing capability in `basis` and include `DE`/`IS` dedicated regions (or `@GLOBAL`) if unpinned, keeping US zones pinned on `fireworks/us` and `us.openrouter.ai`.
3. **Mistral Sweden:** **Remove `SE-SE3`** completely. Borlänge EcoDataCenter opens in **2027** and lies in Dalarna (**`SE-SE2`**, not `SE-SE3`). Add an `SE-SE2` row to `data/annual_intensity.json` for 2027 readiness, keep `FR` as Mistral's verified current EU site, and reflect that untagged `api.mistral.ai` is global while `mistral/eu` pins to `FR`.

### 4.2 Consolidated PUE Updates & Class Bands
- **Published fleet PUEs (updated/added):**
  - `Amazon Bedrock`, `Claude Platform on AWS`, **`Amazon Nova` (NEW + upgrade to `official`)**: **`1.14`** (AWS 2025 Sustainability Report; down from `1.15`).
  - `Azure`: **`1.17`** (Microsoft 2026 Environmental Report, FY25; down from `1.18`).
  - `Google`, `Google AI Studio`: **`1.09`** (Google 2026 Environmental Report; campus TTM values `1.06–1.11` noted for future zone-level refinement).
  - **`Nebius` (NEW)**: **`1.25`** portfolio-wide (`FI: 1.20`, `FR: 1.23`, 2025 Sustainability Report).
  - **`Baidu` (NEW)**: **`1.20`** self-built China DCs (2025 ESG Report, matches `CN` backend).
- **New `pue_class` bands for unpublished providers** (replacing one-size-fits-all `1.10–1.56`, anchored to Equinix `1.37`, Digital Realty `1.38`, Alibaba `1.19/1.253`, Tencent `1.246`, Uptime `1.54`):
  - `hyperscaler`: `1.06 / 1.12 / 1.20`
  - `ai_factory` (purpose-built liquid-cooled): `1.10 / 1.18 / 1.30` (e.g., Crusoe, CoreWeave, xAI)
  - `neocloud_colo` (GPU cloud in leased colo): `1.15 / 1.25 / 1.40` (e.g., Together, Fireworks, DeepInfra, BaseTen, Groq [Equinix Helsinki/Sydney], Cerebras)
  - `chinese_hyperscale`: `1.18 / 1.22 / 1.26` (Alibaba `1.187–1.253` & Tencent `1.246` where SG gateways may mix leased colo)
  - `retail_colo` / legacy small provider: `1.30 / 1.45 / 1.60`
  - `default_band` (truly unknown / decentralized): keep `1.10 / 1.25 / 1.56`

### 4.3 Consolidated Location Upgrades
- **Nebius:** upgrade `reported → official` (`eu-north1` Mäntsälä `FI` documented default Token Factory host; `eu-west1` Equinix PA10 `FR`; `us-central1` Kansas City `US-CENT-SWPP`; plus Vineland NJ `US-MIDA-PJM`, Iceland `IS`, UK `GB` cloud regions).
- **CoreWeave:** upgrade `declared → official` US AZs (`US-NY-NYIS`, `US-MIDA-PJM`, `US-SE-SOCO`, `US-MIDW-MISO`, `US-TEX-ERCO`, `US-CENT-SWPP`, `US-NW-NEVP`, `US-NW-BPAT`).
- **Cerebras:** upgrade to `official` (OKC live Sept 2025, Minneapolis & Montreal live; Finland Mikkeli still under construction).
- **Groq:** correct Saudi city in `basis` from Riyadh → **Dammam** (zone stays `SA`).
- **Together:** add Sweden (live Sept 2025) and Maryland (`US-MIDA-PJM`) citations; keep `together/us` US-pinned.
- **Tencent:** cite official Singapore endpoint `hunyuan.ap-singapore.tencentcloudapi.com`.

### 4.4 Zone-Scoped Behind-the-Meter (BTM) Gas Blend
Replace boolean `btm_power` with a structured zone-scoped blend `I_eff = f_btm * EF_gas + (1 - f_btm) * I_grid` applied **only** to affected candidate zones, while preserving a backward-compatible `btm_power` flag:
- **Emission factor (`EF_gas`):** IPCC CCGT lifecycle `490 (410–650) gCO2e/kWh`; simple-cycle aeroderivative turbines / reciprocating engines derived **`550 (450–700)` lifecycle** / **`~500 (450–550)` direct** *(note: verify heat rates against EPA/NETL before locking final constants)*.
- **xAI:** `zones: ["US-TEN-TVA", "US-MIDW-MISO"]`, `f_btm: [0.30, 1.00]` (Colossus 1 Memphis + Colossus 2 Southaven MS permitted 41 turbines ~1.2 GW, Mar 2026).
- **OpenAI:** `zones: ["US-TEX-ERCO"]`, `f_btm: [0.00, 0.50]` (Abilene GE LM2500XPRESS bridge/backup + Shackelford 700 MW VoltaGrid off-grid; Azure East US zones unaffected).
- **Mara:** `zones: ["US-TEX-ERCO"]`, `f_btm: [0.50, 1.00]` (Granbury TX ~300 MW directly behind-the-meter off Wolf Hollow II CCGT — `EF_gas = 490` CCGT lifecycle / `~400` direct).
- **Watchlist only (no blend yet):** **Nebius** (Vineland NJ 328 MW Bloom gas fuel cells — Microsoft-anchored, EU sites clean grid), **Anthropic** ($3.4B / 1.7 GW Caterpillar gas deal rolling out 2026–2028; Project Rainier IN is grid-connected PJM).
- **Explicitly unflagged:** **Crusoe** (Abilene belongs to Oracle/OpenAI; Sparks NV is solar+battery), **Cohere** (Oracle cloud), **Meta Hyperion** (grid-connected Entergy).

---

## 5. Marginal Grid Policy (Full Consensus Across Both Passes)

- **No free, real-time, cross-region, commercially usable marginal API exists:** WattTime free tier gives full `co2_moer` only for `CAISO_NORTH` and non-commercial within-region `0–100` percentile elsewhere; Electricity Maps discontinued marginal emissions; UK NESO & ENTSO-E are average-only; free live US ISO marginal feeds (PJM Data Miner 2, NYISO `P-72`, MISO LME) cover only 3 US ISOs and carry redistribution/import caveats.
- **Keep live Average Carbon Intensity (ACI) as the ranking default** in `router.py` (aligned with GHG Protocol Scope 2, Wiesner & Kao SIGMETRICS 2025, Sukprasert et al. e-Energy/EuroSys 2024, and immune to the hydro/nuclear peaker paradox).
- **Optional non-inventory "marginal sensitivity" column:** **NREL Cambium 2024** hourly SRMER/LRMER for US zones (public domain) + optional stdlib ENTSO-E merit-order proxy for EU zones, flagged wherever rankings disagree and kept strictly separate from Scope 2 inventory totals.
