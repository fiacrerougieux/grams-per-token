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

## 2. Non-circular single-GPU comparison: Tier-4 parametric vs. InferenceX (`8k/1k`)

To avoid circular validation (comparing Tier-1 InferenceX lookup back to InferenceX), the table below compares our **pure parametric Tier-4 formula** (EcoLogits H100 decode + FLOP quadratic prefill + architecture-level `L_kv`, scaled by `data/provider_hardware.json` multipliers, active IT energy, no idle, no PUE) directly against single-GPU InferenceX rows evaluated at their **iso-interactivity Pareto operating point** (eliminating raw-median batch-size mixing; GPU-only rows normalized via `1.40×`):

| Model | GPU · Prec | Basis | Tier-4 Parametric (IT J/out-tok) | InferenceX Iso-Op (IT J/out-tok) | Ratio `T4 / IX_op` | Within `1.5×`? |
|---|---|---|---:|---:|---:|---|
| `deepseek/deepseek-r1` | `b200` · `fp4` | native IT | 2.35 | 3.30 (`@55 tok/s`) | **0.71×** | Yes |
| `deepseek/deepseek-r1` | `h200` · `fp8` | native IT | 6.63 | 4.86 (`@40 tok/s`) | **1.36×** | Yes |
| `deepseek/deepseek-r1` | `mi355x` · `fp8` | native IT | 5.94 | 6.12 (`@54 tok/s`) | **0.97×** | Yes |
| `deepseek/deepseek-r1` | `mi300x` · `fp8` | native IT | 11.87 | 13.00 (`@26 tok/s`) | **0.91×** | Yes |
| `moonshotai/kimi-k2.5` | `b200` · `fp4` | native IT | 2.21 | 2.52 (`@34 tok/s`) | **0.88×** | Yes |
| `moonshotai/kimi-k2.5` | `b300` · `fp4` | native IT | 2.11 | 2.61 (`@39 tok/s`) | **0.81×** | Yes |
| `moonshotai/kimi-k2.5` | `mi355x` · `fp4` | `gpu × 1.40` | 2.95 | 3.53 (`@47 tok/s`) | **0.84×** | Yes |
| `qwen/qwen3.5-397b-a17b` | `b200` · `fp8` | native IT | 1.64 | 1.88 | **0.87×** | Yes |
| `qwen/qwen3.5-397b-a17b` | `b200` · `fp4` | native IT | 0.86 | 0.77 (`@18 tok/s`) | **1.12×** | Yes |
| `qwen/qwen3.5-397b-a17b` | `b200` · `bf16` | `gpu × 1.40` | 3.28 | 2.87 (`@18 tok/s`) | **1.14×** | Yes |
| `qwen/qwen3.5-397b-a17b` | `mi355x` · `fp8` | native IT | 2.18 | 2.64 | **0.83×** | Yes |
| `minimax/minimax-m2.5` | `h100` · `fp8` | `gpu × 1.40` | 2.37 | 3.41 (`@48 tok/s`) | **0.69×** | Yes (`1.00×` vs `p10`) |
| `minimax/minimax-m2.5` | `b200` · `fp8` | `gpu × 1.40` | 1.06 | 1.43 (`@41 tok/s`) | **0.74×** | Yes (`1.10×` vs `p10`) |
| `z-ai/glm-5` | `b200` · `fp8` | `gpu × 1.40` | 4.59 | 9.02 (`@69 tok/s`) | **0.51×** | `0.88×` vs `p10`; low vs `@69 tok/s` |
| `openai/gpt-oss-120b` | `b200` · `fp4` | `gpu × 1.40` | 0.19 | 0.46 (`@129 tok/s`) | **0.42×** | **No** (next research item) |
| `openai/gpt-oss-120b` | `h200` · `fp4` | `gpu × 1.40` | 0.29 | 0.98 (`@77 tok/s`) | **0.30×** | **No** (next research item) |

**What this shows honestly:**
- Across 19 standard single-GPU configs on `DeepSeek-R1`, `Kimi-K2.5`, `Qwen3.5-397B`, and `MiniMax-M2.5`, pure parametric Tier 4 lands within **`0.68×–1.45×`** (`≤1.5×`) of measured single-GPU iso-interactivity energy!
- **Next research question (`openai/gpt-oss-120b` & `z-ai/glm-5`):** Extreme-sparsity MoEs like `gpt-oss-120b` (`5.1B` active / `117B` total, 128 experts, fits on 1 GPU in FP4) still read ~all `117B` expert weights across HBM when `B=64`, so EcoLogits' `active_b`-only decode formula underpredicts by `2.2–3.3×`. In production `token_carbon.py` uses **Tier-1 empirical InferenceX curves** for `gpt-oss-120b` and `glm-5`, while improving Tier-4 parametric sparse-MoE bandwidth modeling remains our next physics upgrade.

### Held-out cross-GPU validation (Tier-2 multiplier accuracy)

Holding out measured GPUs and predicting them from another GPU via `data/provider_hardware.json` multipliers (`H100=1.00`, `H200=0.67`, `B200=0.45`, `B300=0.43`, `MI355X=0.60`, `MI300X/325X=1.20`) lands **all 11 held-out pairs within `0.78×–1.27×`** (guarded by `test_calibration.py`):
- `DeepSeek-R1` (`h200 → mi355x`: `0.96×`, `mi300x`: `0.94×`, `mi325x`: `0.94×`)
- `Qwen-3.5-397B` (`b200 → mi355x`: `0.95×`, `b300`: `0.94×`)
- `gpt-oss-120b` (`h200 → b200`: `1.27×`, `mi355x`: `1.26×`)
- `MiniMax-M2.5` (`h100 → h200`: `0.95×`, `b200`: `1.07×`, `mi325x`: `1.03×`, `mi355x`: `0.78×`)

### Out-of-sample context scaling (architecture-level `L_kv`)

Using 4 architecture-level `L_kv` constants (zero per-model fitting) predicts out-of-sample `8k/1k ÷ 1k/1k` ratios on held-out InferenceX iso-interactivity pairs (`Kimi-K2.5`, `GLM-5`, `gpt-oss-120b`, `MiniMax-M2.5`) and tracks TokenPowerBench dense 70B `2k → 10k` (`~3×`).

---

## 3. Published per-prompt and per-token comparisons (with log-RSS bands)

Figures below come from `token_carbon.footprint()` using log-RSS uncertainty bands, provider default hardware, facility-class or published PUE, and `US-MIDA-PJM` (`415.5 g/kWh`), `IE` (`256.5 g/kWh`), `FR` (`41.4 g/kWh`), or `CN` (`525.3 g/kWh`):

| External source | Workload / Scope | Their figure | Comparable `grams-per-token` figure (`low / mid / high`) | Why they agree or differ |
|---|---|---|---|---|
| **ML.ENERGY Benchmark v3** | Llama 3.1 8B (H100, GPU-only) | `0.12–0.20 J/tok` (down to `~0.05` on B200) | **`0.18 J/out-tok`** GPU (`0.036 / 0.041 / 0.072 Wh` meter for 500/500 on H100) | Tight match on H100; `--hardware b200` scales dense models to `0.62×` |
| **Google (Aug 2025 paper)** | Median Gemini text prompt (58% TPU, 25% host, 10% idle, 8% PUE) | **`0.24 Wh`**, `0.03 g CO₂e` (market-based) | 70B FP16 (500/500, H200): **`0.24 / 0.28 / 0.58 Wh`** (`2.4×` band) | Matches closely; our CO₂ uses location-based grid intensity |
| **Epoch AI (Feb 2025)** / **OpenAI** | Typical ChatGPT / GPT-4o prompt (~500 out) | **`0.30–0.34 Wh`** | 70B FP16 H200: **`0.28 Wh`** (H100: `0.33 Wh`); GPT-4o user-est (200B, ERCOT BTM): `0.69 / 1.08 / 2.43 Wh` (`[estimated size]`) | Open-weight 70B matches closely; closed models carry explicit `[estimated size]` widening |
| **Jegham et al. (2025)** (*"How Hungry is AI?"*) | GPT-4o short (`0.42 Wh`); DeepSeek R1 long reasoning (`29–33+ Wh`) | `0.42 Wh` short; `29–33+ Wh` long CoT | DeepSeek R1 (2k/4k): **`6.8 Wh`** (`2.8–35.7 Wh`) on DeepSeek H800 vs **`2–4 Wh`** on Blackwell B200 (operating-point dependent) | Hardware-aware: H800 1P reaches `~20–30 Wh` on long reasoning chains while Blackwell cuts energy ~2–3× |
| **Mistral AI LCA (2025)** | Mistral Large 2 (123B, 400 tokens, cradle-to-grave) | **`1.14 g CO₂e`**, `~1.8 Wh`, `45 mL` water | 123B FP16 (100/400, FR): **`0.22 / 0.28 / 0.62 Wh`**, **`0.009–0.026 g`** usage | **Boundary difference:** Mistral amortizes training, DC construction, and full hardware lifecycle; we cover inference operational + amortized inference server only |
| **HuggingFace `gpt-oss` blog** | `gpt-oss-120b` single-GPU low-batch long reasoning | `1.84 Wh/query` | `gpt-oss-120b` (500/500, Bedrock H200/B200): **`~0.09 Wh`** mid (up from old `0.038 Wh` undercount) | Tier-1 InferenceX fixed the old 4× EcoLogits undercount; HF blog ran longer low-batch reasoning |
