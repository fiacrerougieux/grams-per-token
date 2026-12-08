# Recent (2025–2026) LLM inference energy-modelling papers: flaws in and improvements to the grams-per-token estimator (v0.3.0)

Reference point used throughout (our estimator): decode IT energy on H100 = 0.203·P·bpp/B + 0.00566·P J/token (P in B params, B = 64 fixed band); prefill from FLOPs; KV context multiplier ≈ 1 + ctx/L_kv with constant L_kv per architecture class (dense ≥40B 4.5k, GQA MoE 5k, MLA MoE 9k, hybrid 12k); MoE expert coverage B_eff = 1.44·B^0.62, κ = 3.9; FP4-on-Hopper 1.60×; log-space RSS uncertainty. Our weight term is 0.203 J per GB of weights read per batch step (because P·bpp is in GB). Our compute term is 5.66 mJ per B-param per token, which is about 2.83 pJ/FLOP at 2 FLOPs/param.

All seven seed arXiv IDs were found on arXiv and match the titles given (details in Q7).

---

## Q1. Functional form of per-output-token decode energy (weights, compute, time)

### Takeaway
The strongest 2026 decode model, the Token-Energy Law (arXiv 2610.28576), fits an **affine sum**: a constant, plus weight bytes divided by the realised batch, plus **KV bytes as an additive private term**, plus a **watts × realised-time term**. Fitted on GH200/GB300 it predicts within 3.73% on held-out data. Its weight coefficient (about 0.12 J/GB) and KV coefficient (about 0.18–0.19 J/GB) are close to each other and to our 0.203 J/GB. It also shows that byte-only models (our form) err by 28–35%, and time-only models by 11–29%, on Blackwell. The main structural gap in our estimator is the missing P·τ (power × time) term.

### Cited Findings
- **Token-Energy Law, Eq. 1:** e = c + α·q_w + β·q_KV + P_τ·τ + u. Here q_w = M_w/(10⁹·B_eff), the shared weight GB per output token, with B_eff = T/S the realised mean useful outputs per iteration. q_KV = K_KV·(L̄+1)/10⁹, with K_KV = 2·N_layers·N_kv·d_head·bytes. τ = D/T is the realised decode seconds per output token. P_τ is a fitted wattage and explicitly *not* idle power. — [arXiv 2610.28576 (HTML)](https://arxiv.org/html/2610.28576v1)
- **Fitted coefficients** (c in J/token, α and β in J per decimal GB, P_τ in W). The paper says these are rounded for presentation and that predictions use full-precision values. — [arXiv 2610.28576](https://arxiv.org/html/2610.28576v1)

  | Setting | c | α | β | P_τ |
  |---|---|---|---|---|
  | GH200 Qwen2.5-7B | 0.0123 | 0.1194 | 0.1801 | 139.56 |
  | GH200 Qwen2.5-14B | 0.0179 | 0.1190 | 0.1837 | 139.07 |
  | GH200 Mistral-7B | 0.0095 | 0.1166 | 0.1825 | 138.43 |
  | GB300 Qwen2.5-7B | 0.0099 | 0.1173 | 0.1915 | 198.57 |
  | GB300 Qwen2.5-14B | 0.0173 | 0.1163 | 0.1927 | 199.33 |
  | GB300 Mistral-7B | 0.0108 | 0.1134 | 0.1888 | 200.95 |
  | GH200 TP=2 Qwen2.5-7B | 0.0144 | 0.1204 | 0.1806 | 314.10 |

- **Data:** Qwen2.5-7B/14B-Instruct and Mistral-7B-v0.3, all BF16 with FlashAttention, on vLLM V0. Prefix caching, speculative decoding, chunked prefill, offload and preemption were all disabled. Hardware was GH200 (700 W cap) and GB300 (1,300 W cap). Batches were B_eff 4–32 and histories 4k–16k tokens, with 1,024–2,048 outputs per request. Energy is board energy integrated from NVML, with no idle subtraction. — [arXiv 2610.28576](https://arxiv.org/html/2610.28576v1)
- **Accuracy:** all 270 held-out static-batch executions fall within 3.73% (condition mean). Per-configuration medians are 0.13–0.64%. A zero-refit transfer to another GPU of the same SKU gave a median of 2.62% and a maximum of 3.72%. — [arXiv 2610.28576](https://arxiv.org/html/2610.28576v1)
- **Ablation** on GB300 holdouts, maximum cell-mean error: bytes + time 0.9–2.1%; **bytes only 28.2–35.5%**; time only 11.0–29.4%; total bytes (weights and KV pooled) + time 4.4–5.7%. — [arXiv 2610.28576](https://arxiv.org/html/2610.28576v1)
- **Stated limits:** dense BF16 full-history decode only. MoE "needs routing-aware accounting". Multi-node and pipeline-parallel setups are not validated. Eager fallback occurred above 8,192 active tokens. Host CPU is excluded. Prospective use needs a separate duration model for τ. — [arXiv 2610.28576](https://arxiv.org/html/2610.28576v1)
- **SIMPLE law, per-token form (Eq. 21):** E_tok = θ₁·d²L·(τ_in/τ_out) + θ₂·d·L·R·(τ_in + τ_out/2) + (θ₀ + θ₃·d·L). Here d is the hidden size, L the layer count, and R = n_kv/n_q. Fitted values are θ₀ = −1.866e-3, θ₁ = 3.308e-11, θ₂ = 1.041e-9 and θ₃ = 2.020e-7; units are not stated in the excerpt read. — [arXiv 2611.03330 (HTML v2)](https://arxiv.org/html/2611.03330v2)
- **SIMPLE data:** 13 dense models, 1–9B (Llama 3.x, OPT, Qwen2, Gemma 2, Granite, Falcon-RW), on 1× H100 with TensorRT-LLM trtllm-bench in throughput mode. Settings were concurrency 1000, max batch 1024 and max tokens 8,192; inputs and outputs were each 64–4,096 tokens (49 combinations), sampled with pynvml every 500 ms. **Batch size is not modelled.** — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **SIMPLE accuracy, as MAPE:**
  - Main fits: 11.97% (R² 0.969) with no per-LLM fitting; 13.25% under leave-one-model-out.
  - Baselines: Vartziotis et al. 37.7%; FLOPs-MemOPs 39.4%; Zhan et al. 41.4%; per-LLM bilinear (Delavande/Wilkins) 20.5%; power-law (Oviedo) 63.2%.
  - The abstract says SIMPLE beats the state of the art by "3.1–3.5×", while the body says "2.8–3.4×". This is an internal inconsistency.
  — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **Analytical estimator (Vartziotis et al.):** E = α_TC·FLOPs + e_HBM·bits·η(N). Constants: α_TC = 0.52 pJ/FLOP on H100 (0.70 on A100); e_HBM = 11.68 pJ/bit on H100 (13.11 on A100); **K = 6 FLOPs/param/token**; γ(N) = 0.10·(N/24B)^0.8; η(N) = 1 + 0.8·(N/24B)^0.8. The paper assumes single-request execution, so batching is not modelled. — [arXiv 2607.26571 (HTML)](https://arxiv.org/html/2607.26571v1)
- **Vartziotis validation** against Caravaca et al. 2025: errors of 27.2% (8B), 23.4% (24B), 4.7% (70B) and 26.8% (72B). The 72B row reuses the 70B analytical value. The paper's own tables are internally inconsistent: GPT-OSS-120B gets a lower per-request energy than Llama-70B, and per-request totals do not follow from the per-token values. — [arXiv 2607.26571](https://arxiv.org/html/2607.26571v1)

### Inferences
- **Our weight coefficient is in the right range.** Token-Energy α ≈ 0.113–0.120 J/GB plus a time term. Ours is 0.203 J/GB with no time term, so we effectively fold P_τ·τ into α and into the compute term. That works at one batch and latency operating point (our fixed B = 64) but cannot respond to throughput. Their ablation (bytes-only ≥28% error) quantifies the risk.
- **Recommended form:**

  E_tok = c + α·(P·bpp)/B_eff + β·K_KV·L̄/10⁹ + P_τ·τ(B, P, ctx, hw)

  with τ taken from InferenceX/ML.ENERGY measured throughput where available (τ = 1/tokens-per-second-per-GPU) or from a roofline. Hopper starting values from the paper: α ≈ 0.12, β ≈ 0.18, P_τ ≈ 140 W per GPU, c ≈ 0.01 J. Treat these as dense, BF16, GH200-calibrated values.
- **Worked check against our form** (Qwen2.5-7B BF16, GH200, B = 16, 8k context; rough):
  - Weight term: about 0.12 × 14.2 GB / 16 ≈ 0.106 J.
  - KV term: K_KV ≈ 57 KB/token (2·28·4·128·2), so 0.18 × 0.47 GB ≈ 0.085 J.
  - Time term: 140 W × about 0.4 ms ≈ 0.05 J (τ is my assumption, not measured).
  - Total: about 0.25 J/token.
  - Our formula gives 0.203·15.2/16 + 0.00566·7.6 ≈ 0.236 J before any KV multiplier. That is in the same ballpark, but the components are allocated differently.
- **Compute-term cross-check:** SIMPLE's next-token term at near-saturated batching for Llama-3.1-8B is θ₃·d·L + θ₀ ≈ 2.02e-7·131,072 − 0.0019 ≈ 0.025 J/token, about 3.1 mJ per B-param. Our compute term is 5.66 mJ per B-param. Our compute floor may be about 1.8× high for small dense models at very large batch; this applies only at TRT-LLM throughput mode on a single H100 (inference).
  - Note that SIMPLE scales its per-token term with d·L, not with params (∝ d²L). That is a questionable functional choice for extrapolating to large models: it would under-predict large models' FLOP floor.
- **Vartziotis uses K = 6 FLOPs/param/token**, which is the training count; inference forward is about 2. It also assumes batch 1. Do not adopt its constants; its 0.52 pJ/FLOP is a device-level energy that excludes static power. It is useful only as a lower bound. SIMPLE's comparison shows it at 37.7% MAPE.

### Gaps
- Token-Energy Law does not publish numeric M_w or K_KV per model or a duration model for τ. To use it prospectively we need our own τ source.
- No paper in this set fits a Token-Energy-style law for MoE, FP8/FP4, or models above 14B. Our 70B+ and MoE behaviour remains unvalidated by these papers.
- SIMPLE θ units were not stated in the excerpt read.

---

## Q2. Context length, KV-cache scaling and input-token (prefill) cost

### Takeaway
Every 2026 decode law treats KV reads as an **additive term ∝ KV-bytes-per-token × attended history, independent of batch**. Our constant multiplicative L_kv per architecture class is therefore mis-specified. The context at which KV equals the weight cost is L* = α·M_w/(B·β·K_KV), so it scales with 1/B and with model-specific weight-to-KV byte ratios. SIMPLE adds that the decode-time KV term dominates agentic requests even after prefix caching.

### Cited Findings
- **KV term in Token-Energy Law:** β·K_KV·(L̄+1)/10⁹, with β ≈ 0.180–0.184 J/GB on GH200 and 0.189–0.193 J/GB on GB300. It is separate from the weight term; pooling weights and KV into one coefficient raised the maximum error from about 1–2% to 4.4–5.7%. — [arXiv 2610.28576](https://arxiv.org/html/2610.28576v1)
- **KV term in SIMPLE:** θ₂·d·L·R·(τ_in + τ_out/2), i.e. linear in the GQA ratio R. For Llama-3.1-8B at 512/512, per-token energy is about 60 mJ at R = 1/7 vs about 150 mJ under MHA. — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **SIMPLE prefill term:** θ₁·d²·L·τ_in, which the paper describes as growing quadratically with hidden dimension. — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **SIMPLE agentic case study** (Llama-3.1-8B, τ_out = 247):

  | Case | τ_in | Energy per request | Per-token energy | Each extra output token |
  |---|---|---|---|---|
  | Non-agentic | 5k | 138.1 J | 0.56 J/token | 0.20 J |
  | Agentic, no caching | 68k | 1,787.7 J (13.0×) | 7.24 J/token | 2.35 J |
  | Agentic, 63k cached (about 93% hit) | 68k | 668.7 J (4.8×) | 2.71 J/token | 2.35 J |

  In the cached case the KV term is about 86% of the remaining energy. — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **The Cost of Context (Ruf and Detyniecki):** Llama-3.1-8B and Qwen-2-7B, BF16, on an A100-80GB at batch 1 (no batching). Context was swept over 256 to 131k tokens.
  - Prefill energy per input token at about 112k: vLLM 0.0090 J/token (Llama) and 0.0069 J/token (Qwen); HF baseline 0.0678 and 0.0610 J/token.
  - Total prefill at 112k: vLLM 1,005 J vs HF 7,600 J (Llama), 7.6×; and 769.6 J vs 6,832 J (Qwen), 8.9×.
  - The decode-to-input per-token energy ratio is about 850× at 1k and about 750× at 112k on vLLM; the HF baseline is about 150–230×.
  - GPU power plateaus at about 280–310 W above 16k tokens. vLLM latency is nearly flat until 32k.
  - **No fitted scaling-law equations or coefficients are given**, despite the abstract.
  — [arXiv 2610.19819 (HTML)](https://arxiv.org/html/2610.19819v1)
- **Batching gain collapses with longer prompts** (Vellaisamy et al., HF eager, N = 10 outputs). Llama-3.2-1B's B1/B16 token-energy ratio falls from 6.31× (C = 512) to 3.19× (1k), 1.85× (2k) and 1.17× (4k). — [arXiv 2608.28044 (HTML)](https://arxiv.org/html/2608.28044v1)

### Inferences
- **Replace the multiplier 1 + ctx/L_kv with an additive KV term:** E_KV = β·K_KV(model)·L̄, with K_KV computed from config (layers, kv_heads, head_dim, KV dtype; MLA latent dim for DeepSeek-style; only the attention layers for hybrids).
  - Equivalent effective L* = α·P·bpp·10⁹/(B·β·K_KV). For Qwen2.5-7B, L* ≈ 10k at B = 16 but about 2.6k at B = 64 (calculation from the Token-Energy coefficients; my inference).
  - A class-level constant (4.5k for dense ≥40B) cannot capture the 4× swing from batch alone, nor the more than 2× K_KV/param differences between GQA designs. For example, Llama-3-70B with 8 KV heads × 80 layers has about 320 KB/token at BF16 vs Qwen2.5-72B at about 320 KB; but Qwen2.5-7B has 57 KB vs Llama-3.1-8B's 131 KB.
  - Our multiplier applied to the compute term would also wrongly inflate compute energy with context.
- **Use attended history L̄ (mean over the generation), not the final context.** Both laws use τ_in + τ_out/2 (SIMPLE) or the token-weighted mean history (Token-Energy).
- **Prefill on a production engine is cheap per input token** (about 7–9 mJ/token at 112k for 7–8B on A100 with vLLM, batch 1). That is roughly 1/750–1/850 of a batch-1 decode token. This gives a useful sanity check for our FLOPs-based prefill at long context. Do not calibrate on HF-eager numbers, which are 7–9× higher.
- **Implication for cached input:** SIMPLE shows prefix caching removes prefill but not decode-time KV reads. A cached-input discount should apply only to the prefill component. Our KV term should still use the full context.

### Gaps
- Ruf's decode J/token values are only in a figure, and no fitted context law is published. It is A100-only, batch 1.
- No paper here calibrates β for MLA (DeepSeek), FP8 KV, or hybrid/linear-attention models. Our MLA (9k) and hybrid (12k) constants have no direct 2026 validation in this set.

---

## Q3. Batching, fixed per-request costs, and dense vs MoE

### Takeaway
Measured MoE token energy at low batch is 2.5–9× that of a comparable dense model. At B = 16 the gap closes or reverses. MoE amortises much faster with batch (B1/B16 of up to 12.6× vs 3.9–6.3× for dense). This supports a coverage-style law, but it means our fixed B = 64 band hides large errors for low-concurrency (agentic and single-user) traffic. Per-request fixed costs (prefill plus setup) make "J per output token" misleading for short outputs.

### Cited Findings
- **Decomposed model (Vellaisamy et al.):** E_request(N) = E_fixed + N·E_decode,step, with E_fixed = E_prefill + E_decode,fixed; E_token = E_request/(B·N). The paper calls it a local affine approximation. — [arXiv 2608.28044](https://arxiv.org/html/2608.28044v1)
- **Output length:** Llama-3.2-1B on H200 at B = 16 and 4k context. Raising output length from 10 to 512 cuts token energy from 7.46 to 0.72 J/token, while window energy rises from 1.19 to 5.93 kJ. — [arXiv 2608.28044 abstract](https://arxiv.org/abs/2608.28044)
- **Token energy on H200, mJ/token at N = 10:**

  | Model | B = 1, C = 512 | B = 16, C = 2048 |
  |---|---|---|
  | Llama-3.2-1B | 2,431 | 2,198 |
  | Llama-3.2-3B | 4,093 | 4,216 |
  | Llama-3.1-8B | 6,011 | 7,588 |
  | OLMoE-1B-7B | 22,476 | 3,440 |
  | Qwen1.5-MoE-A2.7B | 10,277 | 3,781 |

  — [arXiv 2608.28044](https://arxiv.org/html/2608.28044v1)
- **B1/B16 ratio on H200 at N = 10:**

  | Model | C = 512 | C = 1k | C = 2k | C = 4k |
  |---|---|---|---|---|
  | Llama-3.2-1B | 6.31× | 3.19× | 1.85× | 1.17× |
  | Llama-3.1-8B | 3.85× | 2.15× | 1.47× | OOM |
  | OLMoE-1B-7B | 12.59× | 11.88× | 6.41× | 3.93× |
  | Qwen1.5-MoE-A2.7B | 6.60× | 4.75× | 3.18× | 1.90× |

  — [arXiv 2608.28044](https://arxiv.org/html/2608.28044v1)
- **H100 vs H200:** H200 token energy is 0.61–0.84× of H100 for matched dense configurations. — [arXiv 2608.28044](https://arxiv.org/html/2608.28044v1)
- **Stack and measurement:** PyTorch 2.9 with HF Transformers 4.57 in **BF16 eager mode**, not vLLM or SGLang, on an H100 SXM and an H200 NVL (600 W). Energy comes from the NVML cumulative counter. The paper notes that Hopper power readings are 1-second averages and unusable for short windows. — [arXiv 2608.28044](https://arxiv.org/html/2608.28044v1)
- **"Where Do the Joules Go?"** (Chung et al., the ML.ENERGY group): 46 models, 7 tasks and 1,858 configurations on H100 and B200. Task type alone varies energy by up to about 25×, and GPU utilisation by 3–5×. The ML.ENERGY Leaderboard v3.0 data is open. — [arXiv 2601.22076](https://arxiv.org/abs/2601.22076)

### Inferences
- **Treat Vellaisamy's absolute numbers as eager-mode upper bounds, not calibration targets.** 2.4 J/token for a 1B model is about 10–100× production-stack values. The relative patterns (MoE batch amortisation, context-dependent batching gain) are usable to test our MoE coverage law B_eff = 1.44·B^0.62 at B = 1 vs 16 for OLMoE and Qwen1.5-MoE.
- **Make batch a per-scenario input, not a fixed B = 64.** Chat at moderate load, agentic single-stream, and batch API traffic should differ. Sequential agents are measured at 32–105× the per-token system energy of batched serving (Q5).
- **Add an explicit per-request fixed term** (prefill plus setup). Report request energy alongside per-token energy, as Vellaisamy and SIMPLE both recommend.
- **Hardware multiplier check:** an H200/H100 ratio of 0.61–0.84 (memory-bound regime) is a direct test of our cross-GPU multipliers.

### Gaps
- No 2026 paper in this set measures large production MoE (DeepSeek-V3, Qwen3-235B, gpt-oss-120b) energy vs batch with expert parallelism. ML.ENERGY v3 / InferenceX remain our only sources for that. I did not read the full text of 2601.22076 for its MoE or batch results.

---

## Q4. Speculative decoding

### Takeaway
Speculative decoding is a large and **batch- and acceptance-dependent** energy effect. On SGLang/H100/H200 the best drafter saves a median 54% of J/token at B = 1 (range 15–77%) and 15–52% at B = 64. Weak drafters (n-gram) become a net energy *loss* at B = 64 on 10 of 11 models. Ignoring it biases our estimate upward for providers that use MTP or EAGLE, more so at low batch.

### Cited Findings
- **Setup:** 11 target models, dense and MoE (Qwen3-4B/8B/14B, Qwen3-Coder-30B-A3B, gemma-4-12B/26B-A4B/31B, GLM-4.7-Flash, JoyAI-LLM-Flash, Qwen3.6-27B/35B-A3B). Drafters: n-gram (4 tokens verified), MTP or assistant (4–6), EAGLE3 (4 or 8), DFlash (16), DSpark (7). Run on SGLang with CUDA graphs, B = 1–64, across 5 corpora, with energy from the NVML cumulative counter. — [arXiv 2610.40287 (HTML)](https://arxiv.org/html/2610.40287v1)
- **Largest saving at B = 1:** gemma-4-31B 77% (12.65 → 2.91 J/token, DFlash); gemma-4-12B 75% (4.92 → 1.23); Qwen3.6-27B 65%; Qwen3-8B 62%; MoE 15–39% (GLM-4.7-Flash 2.12 → 1.73). Median 54%. — [arXiv 2610.40287](https://arxiv.org/html/2610.40287v1)
- **At B = 64:** gemma-4-31B 52% (0.531 → 0.255 J/token, MTP); Qwen3-Coder-30B-A3B 51% (0.192 → 0.104); most others 15–36%. **n-gram costs energy on every model except Qwen3-Coder** at B = 64. — [arXiv 2610.40287](https://arxiv.org/html/2610.40287v1)
- **Acceptance** (tokens accepted per verification):
  - DFlash on Qwen3-Coder: 5.9 on code vs 2.0–3.0 on conversation.
  - Romansh vs English: co-trained MTP keeps 81–84% of its English accepted length; post-hoc drafters about 70%; third-party DFlash and the gemma assistant 66–69%.
  - DFlash-16 accepts fewer than 3 of 16 tokens past the compute balance point (about 316 FLOP/byte on H100, 163 on H200).
  — [arXiv 2610.40287](https://arxiv.org/html/2610.40287v1)
- **Where the energy goes:** no drafter exceeds 45% of decode energy, and block drafters stay at or below 23%. Verification dominates on dense models. — [arXiv 2610.40287](https://arxiv.org/html/2610.40287v1)
- **Latency and DVFS:**
  - Speculation cuts time between tokens by 1.3–4.3× at B = 1.
  - Under a 25 ms/token target it saves 18–69% J/token on 10 of 11 models.
  - A speculative B = 1 run matches baseline energy at B = 2–8.
  - Locking SM clocks at 1500 MHz (Qwen3-8B, H200) saves 4–11% at a 3–7% throughput cost, with little benefit once speculation is active.
  — [arXiv 2610.40287](https://arxiv.org/html/2610.40287v1)

### Inferences
- **Proposed mechanism,** consistent with the paper's statement that only accepted tokens divide the weight read; the exact form is my inference:

  E_tok,spec ≈ [α·M_w/B + (k+1)·e_compute + E_draft] / ā

  where k is drafted tokens per verification and ā is accepted tokens per verification (including the bonus token). Apply a regime switch when B·(k+1) exceeds the GPU's ops/byte ridge; then the compute term dominates and the saving turns negative for low ā.
- **Defaults:** for a provider assumed to use MTP/EAGLE at B ≈ 64, a 0.65–0.85× multiplier on dense decode, with domain-dependent ā (code higher than chat, and non-English lower). Add a log-space uncertainty factor of about 1.3× for the unknown spec config.
- **Validation data:** Table 2/3 J/token pairs at B = 1 and B = 64 in 2610.40287.

### Gaps
- No public J/token data for speculative decoding at B > 64 or with expert-parallel frontier MoE. Their acceptance tables per corpus were only partially extracted.

---

## Q5. Reasoning tokens, agentic workloads and time-based (non-token) energy

### Takeaway
Reasoning raises energy mainly through *more tokens*. Per-token energy also rises with length because of KV growth: SIMPLE measured 43.6 → 190.4 mJ/token as the AIME budget grew from 2k to 12k tokens for Qwen3-1.7B. This super-linear effect is missed if we multiply a fixed per-token energy by token counts. Agentic, single-stream workloads add large non-GPU and idle energy that per-token GPU models miss entirely.

### Cited Findings
- **SIMPLE Table 7, AIME-24, τ_in = 105:**

  | Model | Reasoning budget | Per-token energy | Total energy | Accuracy |
  |---|---|---|---|---|
  | Qwen3-1.7B | 2,048 → 11,896 | 43.6 → 190.4 mJ/token (4.4×) | 89 J → 2,265 J | 3% → 46% |
  | R1-Distill-Llama-8B | 2,048 → 8,145 | 64.0 → 167.3 mJ/token | not extracted | not extracted |

  Intelligence-per-joule peaks at about 4k (Qwen3-1.7B) and 3.5k (R1-Distill) and falls by up to 3.14×. The paper also gives an analytical energy-minimising output length, τ_out* = √(2·(θ₁/θ₂)·(n_q/n_kv)·d·τ_in). — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **Agent profiling on Blackwell** (2× RTX PRO 6000 Blackwell; Qwen3.8-27B and gpt-oss-20b; SWE-bench Verified and Terminal-Bench 2.1):
  - **GPU-only telemetry misses 48.4–80.1% of system energy.** Non-GPU components draw a nearly constant 574–602 W.
  - Thinking adds 76–200% energy per math problem, mostly via 76–184% more tokens.
  - Disabling thinking on SWE-bench cuts duration by 71% and energy by 74%.
  - **Sequential agents use 32–105× the system energy per output token** of serving at 16 req/s.
  - GPU power caps gave no measurable saving.
  — [arXiv 2609.29707](https://arxiv.org/abs/2609.29707)
- **Task type:** reasoning-style tasks cost about 25× per response vs chat in ML.ENERGY v3 data. A search snippet attributes this mostly to about 10× more output tokens plus per-token increases under memory pressure; I did not verify this in the full text. — [arXiv 2601.22076](https://arxiv.org/abs/2601.22076)
- **Energy-per-Token advocacy (Wilhelm, Wittkopp, Kao):** compares CoT and majority voting on SLMs vs LLMs on MMLU. It reports nonlinear energy curves from input-output token dynamics and proposes energy-aware routing with controlled reasoning depth. Numbers were not extracted (abstract only). — [arXiv 2603.20224](https://arxiv.org/abs/2603.20224)
- **Earlier related paper:** "The Energy Cost of Reasoning" measures test-time compute energy on Qwen2.5 models. — [arXiv 2505.14733](https://arxiv.org/html/2505.14733v2)

### Inferences
- **Charge reasoning tokens at their attended-history cost.** With an additive KV term (Q2), per-token cost should be evaluated at L̄ = τ_in + τ_out/2, not at the prompt length. For 10k+ thinking traces this makes per-token energy 2–4× higher than at short context, exactly as SIMPLE Table 7 shows.
- **Add a time-based term for latency-bound or agentic use:** E_time = (P_idle,GPU-share + P_host)·wall_time / concurrency. The Token-Energy Law's P_τ (about 140 W per GH200 GPU, about 200 W per GB300 GPU) is a GPU-board analogue. 2609.29707's 574–602 W of non-GPU power shows that host power is first-order at low concurrency. This matters for our SWE-bench Pareto study, which is agentic and sequential.
- **Our IT-only scope should state explicitly** that it excludes host CPU, idle and tool-wait energy. Alternatively, add a "single-stream agent" scenario with a system-power overhead multiplier. 48–80% missing energy implies a ×1.9–5 adjustment in that regime; this is single-server Blackwell workstation data and may not transfer to hyperscale.

### Gaps
- No 2026 paper measures reasoning-token energy for frontier MoE models at production batch. I did not open 2601.22076 or 2609.29707 full text, so per-token and prefill/decode breakdowns from those papers are not captured.

---

## Q6. Prefix/KV cache reuse, disaggregated prefill/decode, and quantisation (FP8/FP4)

### Takeaway
Direct energy evidence here is thin.
- **Prefix caching:** SIMPLE quantifies the energy effect (removes about 93% of prefill but leaves the KV-read cost).
- **Disaggregation:** evidence conflicts. One study finds it inherently higher-energy than colocated serving; another reports up to 39–48% savings vs a *disaggregated* baseline via DVFS.
- **Quantisation:** I found one measured Blackwell NVFP4 figure (−41% energy vs BF16 at 1.6× throughput, consumer GPUs). I found no 2026 measured FP8-vs-BF16 J/token study on H100/B200, and none supporting our 1.60× FP4-on-Hopper penalty.

### Cited Findings
- **Prefix caching:** a 93% median hit rate cut a 68k-token agentic request from 1,787.7 J to 668.7 J. The remaining KV term is 86% of cost, so a cached-input discount should apply to prefill only. — [arXiv 2611.03330](https://arxiv.org/html/2611.03330v2)
- **Other reuse evidence:** a literature review reports StoreLLM (KV pre-store/reuse) at up to 1.45× energy savings. — [arXiv 2611.18570](https://arxiv.org/pdf/2611.18570)
- **Disaggregation, counter-evidence:** "stage-wise independent frequency scaling enabled by disaggregation does not lead to energy saving due to inherently higher energy consumption of disaggregated serving". No numbers were extracted from the abstract. The paper was submitted 14 Nov 2025 under ID 2601.08833. — [arXiv 2601.08833](https://arxiv.org/abs/2601.08833)
- **Disaggregation, BiScale:** on 16× H100 with Llama-3.3-70B, it reduces energy by up to 39% in prefill and 48% in decode vs DistServe while meeting TTFT/TPOT SLOs; placement alone gives up to 29% and 45%. This is from search-result snippets; I did not fetch the full text. — [arXiv 2602.18755](https://arxiv.org/html/2602.18755v2)
- **Disaggregation, VoltanaLLM:** frequency scaling plus routing for P/D-disaggregated serving, using an energy-per-output-token metric. — [arXiv 2509.04827](https://arxiv.org/html/2509.04827v2)
- **Quantisation (NVFP4 on consumer Blackwell):** on RTX 5060 Ti/5070 Ti/5090 with Qwen3-8B, Gemma3-12B/27B and GPT-OSS-20B, NVFP4 gives **1.6× throughput vs BF16 with 41% energy reduction** and a 2–4% quality loss. The study spans 79 configurations and 8k–64k contexts. — [arXiv 2601.09527](https://arxiv.org/abs/2601.09527)
- **Blackwell microbenchmarks:** B200 FP4 throughput is about 2.5–2.7× FP16, with no energy measured. This is from a search snippet only. — [arXiv 2512.02189](https://arxiv.org/pdf/2512.02189)
- **Bitsandbytes int8/int4 on H100:** a separate quantisation, batching and serving energy study. Its precisions are not FP8/FP4. I did not read it. — [arXiv 2601.22362](https://arxiv.org/html/2601.22362v1)

### Inferences
- **Cached input:** implement as "prefill energy × (1 − hit rate)", keep the decode KV term at full context, and optionally add a small KV-load cost. Do not discount per-output-token energy.
- **Disaggregation:** do not assume savings. If modelled at all, use a ≥1.0× multiplier (KV transfer, duplicated idle pools) with wide uncertainty.
- **NVFP4 on Blackwell:** about 0.59× energy vs BF16 at matched workloads on consumer cards. This is less than the 2× byte-ratio our bytes_per_param term would imply for a 4-bit vs 16-bit weight read (4× fewer bytes). It suggests that the weight-byte term alone overstates quantisation savings, because the compute, time and KV terms don't shrink. That is consistent with Token-Energy's multi-term structure.

### Gaps
- No 2025–2026 primary measurement found for **FP4 on Hopper** (weight-only dequant). Our 1.60× penalty is not corroborated or refuted by sources in this set.
- No full-text numbers were extracted for 2601.08833, 2602.18755 or 2601.22362.

---

## Q7. Verification status and usable validation datasets

### Takeaway
All seven seed papers exist with matching titles and 2026 dates. The most usable validation data are:
- Token-Energy Law coefficients and holdouts (GH200/GB300);
- SIMPLE's 13-model × 49-shape H100 TRT-LLM traces and Table 7;
- the speculative-decoding J/token tables (11 models, B = 1–64);
- ML.ENERGY Leaderboard v3.0 (1,858 configurations).

### Cited Findings
- **2610.28576**, "The Token-Energy Law of LLM Decode: Active Bytes and Realized Time Account for Joules per Token". Niu, Sencer, Zhang and Chen; 20 Oct 2026. Verified. — [arXiv](https://arxiv.org/abs/2610.28576)
- **2611.03330**, "The SIMPLE Law for Energy Cost of LLM Inference". Cavagna, Proia, Cesarini, Kiziltan and Bartolini; v1 2 Nov 2026, v2 16 Nov 2026, under review. Verified; its abstract and body give inconsistent SOTA ratios (3.1–3.5× vs 2.8–3.4×). — [arXiv](https://arxiv.org/abs/2611.03330)
- **2607.26571**, "From Tokens to Watt-hours: Analytical Energy Estimation for LLM Inference on Modern GPUs". Vartziotis et al.; 29 Jul 2026; GREEN-AI workshop at ECML-PKDD 2026. Verified; it has internal numeric inconsistencies (see Q1). — [arXiv](https://arxiv.org/abs/2607.26571)
- **2608.28044**, "Characterization of Request and Token Energy Costs for LLM Inference Workloads on GPU Platforms". Vellaisamy, Lam, Blanton and Shen; 28 Aug 2026; IISWC 2026. Verified. — [arXiv](https://arxiv.org/abs/2608.28044)
- **2610.19819**, "The Cost of Context: Profiling the Energy Footprint of Input Tokens in Large Language Models". Ruf and Detyniecki; 14 Oct 2026. Verified. The abstract promises "context-scaling laws", but no fitted equations appear in the HTML. — [arXiv](https://arxiv.org/abs/2610.19819)
- **2610.40287**, "Only Accepted Tokens Count: An Energy Accounting of Speculative Decoding Under Latency Targets". Ma, Afzal, Eitzinger, Koestler and Wellein; 29 Oct 2026. Verified. The 5-digit suffix 40287 is unusually high for a monthly sequence, but the page resolved. — [arXiv](https://arxiv.org/abs/2610.40287)
- **2603.20224**, "Beyond Test-Time Compute Strategies: Advocating Energy-per-Token in LLM Inference". Wilhelm, Wittkopp and Kao; arXiv v1 4 Mar 2026 with journal reference EuroMLSys 2025. The arXiv posting is about a year after the venue. Only the abstract was verified; no numbers were extracted. — [arXiv](https://arxiv.org/abs/2603.20224)
- **2601.08833:** the listing shows submission 14 Nov 2025 despite a 2601 ID. — [arXiv](https://arxiv.org/abs/2601.08833)
- **Qwen3.8-27B:** a model name reported in 2609.29707 that I could not independently verify. — [arXiv 2609.29707](https://arxiv.org/abs/2609.29707)

### Inferences
- **Priority validation tests for v0.3.x:**
  1. Reproduce Token-Energy held-out cells (B_eff 12–28, 6k–14k history) for Qwen2.5-7B/14B using our H100→GH200 multiplier.
  2. Reproduce SIMPLE's Table 7 per-token growth with reasoning length; this tests the KV term.
  3. Reproduce the B = 1 vs B = 64 speculative pairs in 2610.40287.
  4. Check MoE B1/B16 ratios against Vellaisamy, relative values only.
  5. Check the H200/H100 ratio of 0.61–0.84.
- **Uncertainty:** the Token-Energy ablations (bytes-only 28–35% max error) and SIMPLE's cross-model 12–13% MAPE are reasonable empirical anchors. A well-specified law gives about 1.1–1.15× log-error in-distribution, and a missing-term model about 1.3–1.4×.
- **RSS caution:** combining factors by log-space RSS assumes independence, but batch, context and speculative-acceptance effects interact multiplicatively (e.g. the batching gain collapses at long context). Some correlation terms or a scenario-based Monte Carlo would be more faithful.

### Gaps
- I did not obtain GitHub repos or raw data links for the Token-Energy Law, SIMPLE or the speculative-decoding paper; it is unknown whether traces are released.
- I did not find 2025–2026 primary energy papers on MLA/DeepSeek-style KV energy, or on FP8 vs BF16 J/token on H100/B200 under vLLM/SGLang.
