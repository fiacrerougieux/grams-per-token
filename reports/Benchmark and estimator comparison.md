# Benchmark and estimator comparison

*Snapshot: 2026-12-04 (`v0.2.0`). Compares `grams-per-token` (non-circular Tier-4 parametric formula, Tier-2 held-out cross-GPU scaling, and full 5-tier log-RSS estimates) against open-source estimators, hardware-measured benchmarks, published lab disclosures, and carbon-aware routing projects.*

## 1. Related projects

| Project | What it does | Closest overlap with `grams-per-token` |
|---|---|---|
| **[llm-carbon-index](https://github.com/mlco2)** *(live OpenRouter dashboard)* | Estimates CO₂ for public OpenRouter rankings traffic; reports low/mid/high bands with live EIA / Electricity Maps data | Closest estimator peer; uses AI Energy Score (small-batch) Wh/tok rather than hardware-tiered empirical/EcoLogits estimates and tracks aggregate rankings rather than per-request routing |
| **[EcoLogits](https://github.com/mlco2/ecologits)** | Standard parametric LLM inference library (JOSS 2025) | We use its H100 decode regression (`α=1.17e-6`, `β=-1.12e-2`, `γ=4.05e-5`, `B=64`) as our Tier-4 dense baseline and extend it with FLOP quadratic prefill, architecture-level KV scaling, post-H100 hardware tiers, log-RSS uncertainty, facility PUE classes, BTM gas blends, and live grid operators |
| **[wattsup-open-router](https://github.com/ucodia/wattsup-open-router)** / **eco-impact-openwebui** | Applies EcoLogits to OpenRouter rankings or per-message Open WebUI chats | Wraps OpenRouter traffic like `token_carbon.py`, without live grid-operator lookups or endpoint routing |
| **[ML.ENERGY Benchmark v3](https://huggingface.co/datasets/ml-energy/benchmark-v3)** (`ml-energy/zeus`, Apache-2.0) | Measured GPU `J/token` across 46 models on H100 & B200 (vLLM) | Ground-truth dense-model hardware benchmark; confirms B200/H100 dense ratios and serving-stack variance |
| **[TokenPowerBench](https://github.com/chenxuniu/TokenPowerBench)** (AAAI 2026) | Phase-aligned NVML + RAPL + IPMI power attribution up to Llama-3-405B | Anchors our dense `≥40B` KV scaling (`L_kv = 4.5k`, `2k → 10k ≈ 3×`) |
| **[SemiAnalysis InferenceX / PowerX](https://inferencex.semianalysis.com/)** (Apache-2.0 data) | Public read-only API of single-GPU `J/out-tok` speed-vs-energy curves across H100, H200, B200, B300, GB200/GB300, MI300X–MI355X (`1k/1k` & `8k/1k`) | Stored as strictly single-GPU rows + Pareto curves in `data/inferencex_power.json`; powers Tiers 1–3 and non-circular Tier-4 validation in `test_calibration.py` |
| **[LowRouter](https://lowrouter.ai/)** | Commercial EU sovereign OpenAI-compatible gateway with EcoLogits carbon receipts and Ember annual routing | Closest routing peer, but closed-source SaaS using annual averages rather than live grid operators |
| **CarbonServe, CarbonRouter, GAR, CAIR** | Research carbon-aware routers across geo-distributed clusters | CarbonServe's conservative switching rule mirrors `router.py`'s worst-case ranking; CarbonRouter highlights multi-turn KV-cache locality |

---

## 2. Single-GPU comparison: Tier-4 parametric formula vs. InferenceX (`p50`)

To avoid circular validation (comparing Tier-1 InferenceX lookup back to InferenceX), the table below compares the **pure parametric Tier-4 formula** (EcoLogits H100 `B=64` decode + FLOP quadratic prefill + architecture-level `L_kv`, scaled by `data/provider_hardware.json` multipliers, active IT energy, no idle, no PUE) directly against single-GPU InferenceX row medians (`p50`, GPU-only rows normalized via `1.40×`). `test_calibration.py` checks **all 62 datacenter GPU rows** across both `1k/1k` and `8k/1k` (including `GLM-5` and `gpt-oss-120b`).

### Representative `8k/1k` rows (32 non-`gpt-oss` rows + `gpt-oss-120b`)

| Model | GPU · Prec | Basis | Tier-4 Parametric (IT J/out-tok) | InferenceX `p50` (`p25–p75`) | Ratio `T4 / p50` |
|---|---|---|---:|---:|---:|
| `deepseek/deepseek-r1` | `b200` · `fp4` | native IT | 2.35 | 4.14 (2.25–7.32) | **0.57×** |
| `deepseek/deepseek-r1` | `h200` · `fp8` | native IT | 6.63 | 7.75 (5.57–11.18) | **0.86×** |
| `deepseek/deepseek-r1` | `mi355x` · `fp8` | native IT | 5.94 | 7.20 (5.18–11.63) | **0.83×** |
| `deepseek/deepseek-r1` | `mi300x` · `fp8` | native IT | 11.87 | 14.76 (11.99–19.87) | **0.80×** |
| `moonshotai/kimi-k2.5` | `b200` · `fp4` | native IT | 2.21 | 4.40 (2.73–11.15) | **0.50×** |
| `moonshotai/kimi-k2.5` | `b300` · `fp4` | native IT | 2.11 | 3.15 (1.81–7.61) | **0.67×** |
| `moonshotai/kimi-k2.5` | `mi355x` · `fp4` | `gpu × 1.40` | 2.95 | 4.47 (3.56–6.39) | **0.66×** |
| `qwen/qwen3.5-397b-a17b` | `b200` · `fp8` | native IT | 1.64 | 1.88 (1.07–3.86) | **0.87×** |
| `qwen/qwen3.5-397b-a17b` | `b200` · `fp4` | native IT | 0.86 | 1.16 (0.92–1.65) | **0.74×** |
| `qwen/qwen3.5-397b-a17b` | `b200` · `bf16` | `gpu × 1.40` | 3.28 | 4.76 (3.47–6.63) | **0.69×** |
| `qwen/qwen3.5-397b-a17b` | `mi355x` · `fp8` | native IT | 2.18 | 2.64 (1.79–4.05) | **0.83×** |
| `z-ai/glm-5` | `b200` · `fp8` | `gpu × 1.40` | 4.59 | 8.56 (5.92–12.86) | **0.54×** |
| `z-ai/glm-5` | `b200` · `fp4` | `gpu × 1.40` | 2.43 | 4.73 (3.18–7.88) | **0.51×** |
| `minimax/minimax-m2.5` | `h100` · `fp8` | `gpu × 1.40` | 2.37 | 3.83 (2.96–5.16) | **0.62×** |
| `minimax/minimax-m2.5` | `b200` · `fp8` | `gpu × 1.40` | 1.06 | 1.61 (1.20–2.60) | **0.66×** |
| `minimax/minimax-m2.5` | `mi355x` · `fp4` | `gpu × 1.40` | 0.75 | 2.11 (1.65–2.84) | **0.36×** *(low outlier)* |
| `openai/gpt-oss-120b` | `b200` · `fp4` | `gpu × 1.40` | 0.19 | 0.66 (0.45–0.99) | **0.29×** *(sparse-MoE gap)* |
| `openai/gpt-oss-120b` | `h200` · `fp4` | `gpu × 1.40` | 0.29 | 1.25 (1.05–1.66) | **0.23×** *(sparse-MoE gap)* |

**Full 62-row summary (`test_tier4_parametric_vs_inferencex_all_rows`):**
- **32 non-`gpt-oss` `8k/1k` rows:** 31 of 32 sit within **`0.47×–1.45×`** of raw `p50` (typically `0.50–0.87×`, because EcoLogits is calibrated at `B=64` high batching whereas InferenceX sweeps include low-batch runs); `minimax/minimax-m2.5` `mi355x` `fp4` is `0.36×`.
- **22 non-`gpt-oss` `1k/1k` rows:** `T4 / p50` ranges **`0.20×–0.84×`** because `1k/1k` sweeps target much higher per-user speeds (`80–160 tok/s`, lower batch) than `B=64`.
- **8 `openai/gpt-oss-120b` rows:** `T4 / p50` ranges **`0.12×–0.29×`** because `5.1B` active / `117B` total on 1 GPU still reads ~all experts at `B=64`. Production lookups use **Tier-1/2 measured `p50` rows** for all 6 measured model families.

### Held-out cross-GPU validation (Tier-2 multiplier accuracy)

Holding out measured GPUs and predicting them via `data/provider_hardware.json` multipliers using the exact same `_row_it_j` (`p50`) reader as the estimator lands **all 11 held-out pairs within `0.78×–1.27×`** (guarded by `test_calibration.py`):
- `DeepSeek-R1` (`h200 → mi355x`: `0.96×`, `mi300x`: `0.94×`, `mi325x`: `0.94×`)
- `Qwen-3.5-397B` (`b200 → mi355x`: `0.95×`, `b300`: `0.94×`)
- `gpt-oss-120b` (`h200 → b200`: `1.27×`, `mi355x`: `1.26×`)
- `MiniMax-M2.5` (`h100 → h200`: `0.95×`, `b200`: `1.07×`, `mi325x`: `1.03×`, `mi355x`: `0.78×`)

### Context scaling profiles (`L_kv`)

Four architecture-level `L_kv` constants (dense `≥40B` `4.5k` anchored to TokenPowerBench dense 70B `2k → 10k ≈ 3×`, GQA MoE `5k`, MLA MoE `9k`, hybrid/small-dense `12k`) are checked for consistency against InferenceX `8k/1k` vs `1k/1k` scaling and TokenPowerBench dense 70B (`test_context_scaling_profiles`). Note that `MiniMax-M2.5` is the sole `gqa_moe` model in InferenceX, so it serves as a consistency check rather than an independent held-out test for that class.

---

## 3. Published per-prompt and per-token comparisons (with log-RSS bands)

Figures below come from `token_carbon.footprint()` using log-RSS uncertainty bands, provider default hardware, facility-class or published PUE, and `US-MIDA-PJM` (`415.5 g/kWh`), `IE` (`256.5 g/kWh`), `FR` (`41.4 g/kWh`), or `CN` (`525.3 g/kWh`):

| External source | Workload / Scope | Their figure | Comparable `grams-per-token` figure (`low / mid / high`) | Why they agree or differ |
|---|---|---|---|---|
| **ML.ENERGY Benchmark v3** | Llama 3.1 8B (H100, GPU-only) | `0.12–0.20 J/tok` (down to `~0.05` on B200) | **`0.18 J/out-tok`** GPU (`0.036 / 0.041 / 0.072 Wh` meter for 500/500 on H100) | Tight match on H100; `--hardware b200` scales dense models to `0.62×` |
| **Google (Aug 2025 paper)** | Median Gemini text prompt (58% TPU, 25% host, 10% idle, 8% PUE) | **`0.24 Wh`**, `0.03 g CO₂e` (market-based) | 70B FP16 (500/500, H200): **`0.24 / 0.28 / 0.58 Wh`** (`2.4×` band) | Matches closely; our CO₂ uses location-based grid intensity |
| **Epoch AI (Feb 2025)** / **OpenAI** | Typical ChatGPT / GPT-4o prompt (~500 out) | **`0.30–0.34 Wh`** | 70B FP16 H200: **`0.28 Wh`** (H100: `0.33 Wh`); GPT-4o user-est (200B, ERCOT BTM): `0.69 / 1.08 / 2.43 Wh` (`[estimated size]`) | Open-weight 70B matches closely; closed models carry explicit `[estimated size]` widening |
| **Jegham et al. (2025)** (*"How Hungry is AI?"*) | GPT-4o short (`0.42 Wh`); DeepSeek R1 long reasoning (`29–33+ Wh`) | `0.42 Wh` short; `29–33+ Wh` long CoT | DeepSeek R1 (2k/4k): **`12.1 Wh`** (`6.9–30.0 Wh`) on DeepSeek H800; **`5.3 Wh`** (`3.2–12.0 Wh`) on DeepInfra B200/H200; **`4.0 Wh`** (`1.1–12.0 Wh`) on Together GB200 | Hardware-aware: H800 reaches `~30 Wh` on long reasoning chains while Blackwell cuts energy ~2–3× |
| **Mistral AI LCA (2025)** | Mistral Large 2 (123B, 400 tokens, cradle-to-grave) | **`1.14 g CO₂e`**, `~1.8 Wh`, `45 mL` water | 123B FP16 (100/400, FR): **`0.22 / 0.28 / 0.62 Wh`**, **`0.009–0.026 g`** usage | **Boundary difference:** Mistral amortizes training, DC construction, and full hardware lifecycle; we cover inference operational + amortized inference server only |
| **HuggingFace `gpt-oss` blog** | `gpt-oss-120b` single-GPU low-batch long reasoning | `1.84 Wh/query` | `gpt-oss-120b` (500/500, Bedrock H200/B200): **`0.097 Wh`** (`0.055–0.261 Wh`) | Tier-1 InferenceX fixed the old 4× EcoLogits undercount; HF blog ran longer low-batch reasoning |
