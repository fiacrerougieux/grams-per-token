# Long-context prefill and decode energy scaling (context-length-dependent energy per token)

Scope: how GPU energy per input token (prefill) and per output token (decode) changes with context length L, and what functional form and coefficients `token_carbon.py` should use instead of the constant `prefill = 0.12 × decode` (now `PREFILL_RATIO_BAND = (0.10, 0.12, 0.30)` times the EcoLogits `f_e`, plus a warning above 16k uncached tokens).

Notation: L = context length in tokens. N_act = active parameters. n_layer = number of layers. d_attn = n_q_heads × d_head. U = uncached (new) input tokens. C = cached prefix tokens. O = output tokens. Energies are in J or Wh per token, GPU only unless stated.

---

## Q1. Measured prefill energy per token vs input length (1k → 1M)

### Takeaway
Only two sources in this session gave usable long-context numbers. The best one is Krupp et al. (Nov 2026): a measured energy GLM out to 200k tokens with fitted coefficients, `E = β0 + β1·I + β2·I² + β3·O + β4·I·O`. Its average prefill energy per input token reaches 2× its short-context value at about 35k tokens, and about 4.7× at 128k. The other is Ruf & Detyniecki (HotCarbon'26). Its optimised-engine (vLLM) numbers look physically implausible (see Inferences); its HF-baseline numbers are plausible. Most older studies stop at 2k–32k and conclude that prefill is negligible.

### Cited Findings
- **Krupp et al., "The Real Cost of Context" (arXiv 2610.39621v2, Nov 2026).**
  - Setup: Mistral-Small-2603 (119B total, 6B active, MoE), served with vLLM, FP16, chunked prefill (max_num_batched_tokens=16384), prefix caching defeated with a random nonce. Input 10k–200k (step 10k), output 500–2000. Configurations: H100×4 TP4, H200×2 TP2, H200×4 TP4, batch 1–16. Energy from nvidia-smi power integration (GPU only). — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
  - Fitted mean model is `ŷ(I,O) = β0 + β1·I + β2·I² + β3·O + β4·I·O`. The I²·O and O² terms were tested and found statistically insignificant. R² is 0.990–0.997 across all 15 configurations. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
  - Energy GLM for H200×2, TP=2, batch=1, in Wh: β0 = 7.66e-2, β1 = 3.47e-6 Wh/token, β2 = 9.97e-11 Wh/token², β3 = 5.67e-4 Wh/token, β4 = 8.59e-9 Wh/token². — [Krupp et al. 2026, Table 2](https://arxiv.org/abs/2610.39621)
  - Compute-time GLM for the same local config, in ms: β1 = 0.738e-2 ms/token, β2 = 2.65e-7 ms/token², β3 = 3.94 ms/token, β4 = 3.57e-5.
  - Compute-time GLM for Mistral's production API: β0 = 91.97 ms, β1 = 0.0181 ms/token, β2 = 2.70e-7 ms/token², β3 = 6.71 ms/token, β4 = 1.23e-5 ms/token². API deviance explained is 98.8%. — [Krupp et al. 2026, Table 2](https://arxiv.org/abs/2610.39621)
  - The local configurations showed a median GPU utilisation of 100%. A linear-only input fit "falls below our model beyond roughly 150,000 input tokens", and a model with no input term underestimates energy at long input. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
  - The authors argue that benchmarks rarely exceeding 4,000 input tokens have caused earlier work to underestimate prefill. Their Table 1 lists the input ranges of prior studies: Wilkins 8–2048; SweetSpot 64–4096; TokenPowerBench 0–10k, bucketed; Fernandez 50–32k; Caravaca 10–50k; EcoLogits/ML.ENERGY data median 44 tokens. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- **Ruf & Detyniecki, "The Cost of Context" (arXiv 2610.19819, HotCarbon'26).**
  - Setup: Llama-3.1-8B and Qwen-2-7B on an A100-80GB, bf16, batch 1, NVML sampling at 1 ms, context from 2^8 to 2^17 tokens. — [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)
  - Prefill at about 112k tokens, Llama-3.1-8B: HF Transformers SDPA took 25.54 s and 7,600 J (0.0678 J/token); vLLM took 3.54 s and 1,005 J (0.0090 J/token). Qwen-2-7B: HF took 6,832 J (0.0610 J/token); vLLM took 769.6 J (0.0069 J/token). — [Ruf & Detyniecki 2026, Table 1](https://arxiv.org/abs/2610.19819)
  - With vLLM, normalised prefill latency per token stays "nearly flat until L > 32k". A100 power plateaus at 280–310 W above 16,384 tokens. — [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)
  - At batch 1, the output:input energy ratio is about 850× at 1k and about 750× at 112k with vLLM, and 155–230× with HF eager. — [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)
- **SweetSpot (Pizzini Cavagna et al., arXiv 2602.05695).**
  - Setup: TensorRT-LLM on H100, 13 models from 1B to 9B, input and output 64–4096.
  - Fitted per-token model: `E_tok = θ0 + θ1·n_in²/n_out + θ2·n_in + θ3·n_in/n_out + θ4·n_out + θ5/n_out`, with mean MAPE 1.79%. Example (Llama-3.2-1B): θ1 = 1.08e-7, θ2 = 6.83e-6. — [SweetSpot](https://arxiv.org/html/2602.05695v2)
  - The worst configuration (long input, short output) is about 33× less energy-efficient per token than the best. — [SweetSpot](https://arxiv.org/html/2602.05695v2)
- **Fernandez et al., "Energy Considerations of LLM Inference" (arXiv 2504.17674).**
  - Setup: A6000 with vLLM, input up to 32k.
  - Prefill energy is roughly constant for very short inputs (the GPU is under-saturated). Above about 128 tokens it rises with input length "at the same rate regardless of batch sizes".
  - Decode energy scales with input context length only at larger input lengths.
  - This version of the paper gives no numeric per-token prefill/decode ratio. — [Fernandez et al.](https://arxiv.org/html/2504.17674v1)
- **Short-context studies that find input nearly free.**
  - An A100 characterisation found total net energy of about 440 J, nearly constant, as input grew from 16 to 2048 tokens with output fixed at 256. It concluded prefill contributes "negligibly". — [arXiv 2512.01644](https://arxiv.org/pdf/2512.01644)
  - MELODI found energy is weakly correlated with prompt length (0.075) and strongly correlated with response length (0.846). — cited in [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)
  - Caravaca reports about 11:1 output:input energy for output-heavy configurations. — cited in [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)
  - Solovyeva & Castor report that prefill overhead raises per-token decode energy by 1.3%–51.8%, depending on the model. — [arXiv 2602.05712](https://arxiv.org/html/2602.05712v1)
- **TokenPowerBench (Niu et al., AAAI'26, arXiv 2512.03024).**
  - Measures prefill and decode separately. Context is bucketed (0–2k, 2–5k, 5–10k), so it says nothing above 10k.
  - Reports that vLLM and TRT-LLM draw about 3× more power than DeepSpeed and HF in prefill.
  - Reports that Llama-3 energy per token rises 7.3× from 1B to 70B parameters. — [TokenPowerBench](https://arxiv.org/html/2512.03024); input range from [Krupp et al. Table 1](https://arxiv.org/abs/2610.39621)
- **InferenceX (SemiAnalysis).**
  - Publishes energy per token, both all-in provisioned and from measured accelerator telemetry, for scenarios including 1k/1k, 1k/8k and 8k/1k. A missing value means the measurement was not trusted. — [InferenceX glossary](https://inferencex.semianalysis.com/glossary/energy-per-token)
  - InferenceX v2 adds DeepSeek wide-EP disaggregated inference. — [SemiAnalysis InferenceX v2](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs)

### Inferences
- Values derived from the Krupp energy GLM (H200×2, batch 1), computed here:

  | L (input) | avg prefill J/input token | factor vs L→0 | decode J/output token at KV=L | decode factor |
  |---|---|---|---|---|
  | 1k | 0.0129 | 1.03 | 2.07 | 1.02 |
  | 8k | 0.0154 | 1.23 | 2.29 | 1.12 |
  | 32k | 0.0240 | 1.92 | 3.03 | 1.48 |
  | 128k | 0.0584 | 4.68 | 6.00 | 2.94 |
  | 200k (max measured) | 0.0843 | 6.75 | 8.23 | 4.03 |
  | 1M (extrapolated) | 0.371 | 29.7 | 33.0 | 16.2 |

  - Average prefill per token = `β1 + β2·L`. The quadratic term equals the linear term at `L* = β1/β2 ≈ 34.8k` tokens.
  - Decode per token = `β3 + β4·L`, which doubles at `L_kv = β3/β4 ≈ 66k` tokens at batch 1.
  - The 1M row is an extrapolation outside the measured range.
- **The Ruf vLLM numbers look physically implausible.** Llama-3.1-8B prefill at 112k needs about 112k × (1.5e10 linear + 2·32·112k·4096 ≈ 2.9e10 attention) ≈ 5e15 FLOPs. At A100 bf16 dense peak (312 TFLOP/s) that takes at least about 16 s.
  - The HF-baseline 25.5 s implies about 60% MFU, which is plausible.
  - The vLLM 3.54 s would require about 1.4 PFLOP/s, 4.5× peak. Possible causes include prefix caching on the repeated filler text, truncation, or timing artefacts.
  - Treat **0.068 J/token at 112k (8B, A100, unbatched)** as the credible point from that paper. Do not use its "inputs remain negligible even beyond 100k" conclusion.
- The "input tokens are negligible" literature is mostly an artefact of input lengths ≤ 4k, plus batch-1 decode, which inflates decode cost per token.

### Gaps
- Exact InferenceX J/token values for 1k/1k vs 8k/1k (same model, hardware, interactivity) were not retrieved. The dashboard is interactive and was not scraped. This comparison would give a clean production-stack (B200/MI355, FP8/FP4, disaggregated) estimate of how all-in energy per token shifts when input goes from 1k to 8k.
- ML.ENERGY leaderboard per-request prefill energy vs prompt length, Splitwise/DistServe/Mooncake phase power numbers, and Wilkins et al. fitted coefficients were not retrieved in this session.
- No measured data at 1M tokens was found for any model. All 1M figures are extrapolations.
- TokenPowerBench's per-context-bucket J/token values sit in figures that were not readable.

---

## Q2. Theory: FLOPs per token and where attention dominates

### Takeaway
For dense-attention models, average prefill FLOPs per token ≈ `2·N_act + 2·n_layer·L·d_attn`. Attention equals the linear (weights) term at `L* = N_act / (n_layer·d_attn)`. That is about 60k for Llama-3.1-8B, about 107k for 70B, about 196k for 405B, about 30k for DeepSeek-V3 (MLA, few active params relative to attention width), and about 69k for gpt-oss-120b's full-attention layers. Measured energy crossovers (Krupp: about 35k) are earlier than pure FLOP crossovers, because attention kernels run at lower MFU than GEMMs.

### Cited Findings
- Krupp et al. attribute the I² term to the O(N²) complexity of self-attention, and the I·O term to decode cost growing with context. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- SweetSpot: in prefill, compute cost is dominated by the quadratic attention term. In decode, the cost per token is linear in sequence length. — [SweetSpot](https://arxiv.org/html/2602.05695v2)
- DeepSeek Sparse Attention (V3.2) is described as reducing core attention from O(L²) to O(L·k), with k ≈ 2048 selected tokens. This is a secondary description; the lightning indexer itself remains O(L²) but lightweight. — [MarkTechPost](https://www.marktechpost.com/2025/09/30/deepseek-v3-2-exp-cuts-long-context-costs-with-deepseek-sparse-attention-dsa-while-maintaining-benchmark-parity/); [DeepSeek V3.2-Exp repo](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp)

### Inferences
- **Equations, derived here.** These are Kaplan-style accounting with causal masking. Attention FLOPs per (query, key) pair per layer = 2·d_qk·h + 2·d_v·h ≈ 4·d_attn. The average key count during prefill of length L is L/2.
  - Prefill, average FLOPs per input token: `F_pre(L) = 2·N_act + 2·n_layer·d_attn·L`, in FLOP/token.
  - Prefill, total FLOPs: `F_pre,tot(L) = 2·N_act·L + n_layer·d_attn·L²`, in FLOP.
  - Prefill, marginal FLOPs for the token at position t: `2·N_act + 4·n_layer·d_attn·t`.
  - Decode, FLOPs per output token at KV length L: `F_dec(L) = 2·N_act + 4·n_layer·d_attn·L`. Decode is bandwidth-bound, so energy follows bytes, not FLOPs (see Q3).
  - Crossover: `L* = N_act / (n_layer·d_attn)`, in tokens.
  - GQA does **not** reduce attention FLOPs, because query heads are unchanged. It only cuts KV bytes.
  - Sliding-window layers contribute a constant `4·d_attn·W` per token. For example, gpt-oss uses W = 128 on half its layers, which is negligible.
- **Crossover and average-prefill multiplier `1 + L/L*`, computed here.** Architecture constants are from public model configs and were not re-fetched in this session; treat them as approximate.

  | Model | N_act | n_layer × d_attn (full-attn layers) | L* | ×@8k | ×@32k | ×@128k | ×@1M |
  |---|---|---|---|---|---|---|---|
  | Llama-3.1-8B (GQA) | 8B | 32 × 4096 | ~61k | 1.13 | 1.52 | 3.1 | 17 |
  | Llama-3.1-70B (GQA) | 70B | 80 × 8192 | ~107k | 1.07 | 1.30 | 2.2 | 10 |
  | Llama-3.1-405B | 405B | 126 × 16384 | ~196k | 1.04 | 1.16 | 1.65 | 6.1 |
  | DeepSeek-V3/R1 (MLA, prefill un-absorbed, 128 heads, qk 192 / v 128) | 37B | 61 layers, 81,920 FLOP per pair | ~30k | 1.27 | 2.08 | 5.3 | 35 |
  | gpt-oss-120b (18 full + 18 SWA-128 layers, 64 × 64 q-dim) | 5.1B | 18 × 4096 | ~69k | 1.12 | 1.46 | 2.85 | 15 |
  | Krupp measured energy (Mistral-Small-2603, 6B active) | 6B | n/a | **34.8k** | 1.23 | 1.92 | 4.7 | 30 |

- **Sparse MoE models have small L*.** Few active params against wide attention make attention matter early: DeepSeek-V3 at about 30k, and Krupp's 6B-active MoE at about 35k measured. For frontier MoE models (closed models are likely sparse MoE), assume L* ≈ 30–60k unless the architecture is known.
- **Attention variants change the L-dependence, not just the constant.**
  - **MLA (DeepSeek V3/R1, Kimi K2):** no prefill FLOP saving; prefill attention is as wide as MHA. It gives a large KV-byte saving: about 576 latent elements per layer, about 35–70 KB/token for 61 layers in FP8/BF16. That is mainly a decode benefit.
  - **DSA (DeepSeek V3.2):** core attention per query is capped at k = 2048. Per-token prefill becomes about `2·N_act + c_idx·L + 4·n_layer·d_attn·min(L, k)`, where c_idx·L is the small indexer term. In effect, L* rises several-fold above about 8–16k.
  - **Sliding window (gpt-oss, Gemma 2/3, Mistral):** only the full-attention layers count in n_layer. Use n_layer_full.
  - **Linear-attention hybrids (Qwen3-Next 3:1 Gated DeltaNet:gated attention; Kimi Linear 3:1 KDA:MLA):** only about ¼ of layers carry the L term, so n_layer_eff ≈ n_layer/4 and L* is about 4× larger. The linear layers carry a constant per-token state cost.
  - These variant mechanics are from model reports or recollection and were not re-verified in this session; they are flagged in Gaps.
- **GPU energy vs compute time.** Prefill runs at or near max board power: A100 plateaus at 280–310 W above 16k ([Ruf](https://arxiv.org/abs/2610.19819)), and Krupp measured median utilisation of 100%. So prefill energy ≈ P_max × t_prefill, and energy scales like time. For decode, power is below max and depends on batch size, so energy grows slightly slower than time.
  - Krupp's ratios illustrate the difference. Energy: β2/β1 = 2.87e-5 per token. Time: 3.6e-5 per token (local) and 1.5e-5 per token (API).
  - So the energy crossover (about 35k) sits close to the local time crossover (about 28k). The production API's time crossover (about 67k, from 0.0181/2.70e-7) is later, likely because the API runs more parallel prefill hardware.

### Gaps
- No primary source fetched in this session confirms the MLA, DSA k, gpt-oss, Qwen3-Next or Kimi Linear architecture constants. Verify against the HF `config.json` files and tech reports before hard-coding.
- No measured data was found on attention-kernel MFU vs GEMM MFU at 128k–1M (FlashAttention-3 on H100/B200), which sets the gap between the FLOP L* and the energy L*.

---

## Q3. How decode energy per output token grows with KV-cache length

### Takeaway
Decode is memory-bandwidth-bound. Bytes read per generated token ≈ `W_bytes/B + L·kv_bytes_per_token`, so energy per output token is linear in L: `e_dec(L) = e_dec0·(1 + L/L_kv)`. Measured at batch 1, Krupp's L_kv ≈ 66k (I·O coefficient). At realistic batch sizes L_kv is far smaller, roughly 2–7k tokens for GQA Llama at B=64. Long contexts also force smaller batches because of KV memory, which raises per-token cost further.

### Cited Findings
- Krupp's energy GLM has the I·O interaction β4 = 8.59e-9 Wh/token² against β3 = 5.67e-4 Wh/token. The incremental energy per output token is `β3 + β4·I`. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- Their API time GLM gives incremental time per output token = 6.71 ms + 1.23e-5 ms × I. That is 7.94 ms at 100k vs 6.71 ms at 0, an 18% rise, which implies L_kv ≈ 545k for the production deployment's per-request TPOT. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- Fernandez et al.: decode energy intensity scales with input context only at larger input lengths. Long inputs limit the maximum batch size because of memory. — [Fernandez et al.](https://arxiv.org/html/2504.17674v1)
- Chung et al. ("Where Do the Joules Go?", 46 models, 1,858 configurations on H100/B200): longer outputs enlarge KV-cache memory per response and cap batch size. Longer inputs shrink batch size in memory-limited settings, which drives up energy per token. GPU utilisation differences alone produce 3–5× energy differences. — [Chung et al. 2026](https://arxiv.org/html/2601.22076v2)
- Ruf & Detyniecki: decode is memory-bound and attends to the full KV cache built during prefill. — [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)

### Inferences
- **Bandwidth model, derived here.** With `BW` = HBM bandwidth (bytes/s), `P_dec` = decode power (W), and B = concurrent sequences sharing a weight read:
  - Time per output token: `t_dec(L) ≈ (W_bytes/B + L·kv_B) / BW`, in s/token.
  - Energy per output token: `e_dec(L) ≈ P_dec · t_dec(L) = e_dec0 · (1 + L·kv_B·B/W_bytes)`, in J/token.
  - KV length at which decode cost doubles: `L_kv = W_bytes / (B · kv_B)`.
- **Worked numbers.** KV is in bf16. Llama-3.1-8B kv_B = 2·32·8·128·2 B = 131 KB/token. Llama-3.1-70B kv_B = 328 KB/token.
  - At B = 64, bf16 weights: 8B gives L_kv ≈ 16 GB / (64 × 131 KB) ≈ 1.9k. 70B gives L_kv ≈ 140 GB / (64 × 328 KB) ≈ 6.7k.
  - At B = 1: L_kv ≈ 120k for 8B and ≈ 430k for 70B. This is consistent in order of magnitude with Krupp's batch-1 MoE value of 66k.
  - FP8 KV halves kv_B. MLA cuts it about 4–7× relative to GQA-70B.
- **Memory-capacity regime.** When `B·L·kv_B` hits free HBM `M_kv`, then `B ≈ M_kv/(L·kv_B)` and `e_dec(L) ≈ (P/BW)·L·kv_B·(1 + W_bytes/M_kv)`. Decode energy per token becomes roughly **proportional** to L.
  - Example: 70B on 8×H100 with about 500 GB free KV at L = 32k gives B ≈ 47 and about 6× the B=64 short-context per-token cost.
  - This is the regime that EcoLogits' fixed B = 64 cannot represent.
- **Recommended practice.** Apply a decode multiplier `(1 + L_ctx/L_kv)`, where L_ctx = input tokens (cached and uncached) plus about half the output tokens. Use L_kv ≈ 8–16k as a central value for production GQA models with FP8 KV and paged batching, and about 30–60k for MLA, sliding-window or hybrid-linear models.
  - These central values are judgements, not measurements. They sit between the B=64 bandwidth bound (2–7k) and the measured batch-1 and production-API values (66k–545k).
- **Linear-attention hybrids** (Qwen3-Next, Kimi Linear): only the ¼ full-attention layers have growing KV, so L_kv is about 4× larger. **DSA** decode reads only k = 2048 selected KV entries plus the indexer keys, so the L-dependence is much flatter.
  - DeepSeek's published V3.2-Exp cost curves (H800, $2/GPU-h) show decode cost per million tokens at 128k position falling sharply relative to V3.1. A secondary report gives about $0.30 vs $2.30 per M tokens at 128k, and $0.10 vs $0.60 at 32k. It is unclear whether those figures are prefill or decode. — [The Batch / deeplearning.ai](https://www.deeplearning.ai/the-batch/deepseek-v3-2-exp-streamlines-processing-using-a-lightning-indexer-boosting-efficiency); [MarkTechPost](https://www.marktechpost.com/2025/09/30/deepseek-v3-2-exp-cuts-long-context-costs-with-deepseek-sparse-attention-dsa-while-maintaining-benchmark-parity/)

### Gaps
- No production-batch (B ≥ 32) measurement of decode J/token vs KV length was found. Krupp only fit β4 at batch 1 for the reported config.
- DeepSeek's primary V3.2 cost-curve figure values were not readable (the figure is an image). The $0.30 vs $2.30 figures are secondary.

---

## Q4. Is 0.12 × decode a defensible short-context prefill ratio?

### Takeaway
It depends on what "decode" means. Against the EcoLogits B=64 per-token decode energy for a **dense model fitting on 1–4 GPUs**, a first-principles prefill estimate gives about 0.14–0.17×, so 0.12 is defensible. For **large MoE models** (DeepSeek-V3, gpt-oss) the EcoLogits decode energy is inflated by GPU count, and the correct ratio is about 0.015–0.025, so 0.12 overstates prefill by 5–8×. Against batch-1 decode, measured ratios are about 0.001–0.01, which is why papers call input "negligible". Recommendation: compute prefill from active FLOPs directly rather than as a fraction of decode.

### Cited Findings
- Batch-1 output:input energy ratio is about 850× at 1k (input/output ≈ 0.0012, vLLM) and 155–230× with HF eager (≈ 0.005). — [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)
- Krupp batch-1 energy GLM: β1/β3 = 3.47e-6 / 5.67e-4 ≈ 0.006 at short context. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- Fernandez: decoding is more energy-intensive per token than prefill, and decode dominates energy except for the shortest generations. — [Fernandez et al.](https://arxiv.org/html/2504.17674v1)
- Caravaca reports about 11:1 output:input energy (≈ 0.09) for output-heavy configurations. — cited in [Ruf & Detyniecki 2026](https://arxiv.org/abs/2610.19819)

### Inferences
- **First-principles prefill energy (GPU), derived here:** `e_pre0 ≈ 2·N_act / (MFU · FLOPS_peak) · P_gpu`.
  - On H100 (989 TFLOP/s bf16 dense, 700 W) at MFU 0.5: `e_pre0 ≈ 2.83e-3 J per billion active params per token`, i.e. **≈ 7.9e-7 Wh/token/B_active**.
  - Halve it for FP8 prefill. Scale by the 1 + L/L* factor for context.
- **Comparison with the repo's decode term.** Repo f_e uses ALPHA = 1.17e-6, BETA = −1.12e-2, B = 64, times the repo's GPU count. Computed here:

  | Model | GPUs (repo rule) | EcoLogits decode J/token | 0.12× | FLOP-based prefill J/token | implied ratio |
  |---|---|---|---|---|---|
  | Llama-3.1-8B | 1 | 0.162 | 0.0195 | 0.0226 | 0.14 |
  | Llama-3.1-70B | 4 | 1.16 | 0.139 | 0.198 | 0.17 |
  | Llama-3.1-405B | 16 | 15.7 | 1.88 | 1.15 | 0.073 |
  | gpt-oss-120b | 4 | 0.625 | 0.075 | 0.0144 | 0.023 |
  | DeepSeek-V3 | 32 | 7.10 | 0.852 | 0.105 | 0.015 |

- **Cross-check against measurement.** Ruf's plausible HF number (Llama-8B, A100, 112k) is 0.068 J/token. The FLOP model with the 1 + L/L* ≈ 2.8 multiplier gives 0.0226 J/token on H100. A100 has about 3× fewer FLOP/s at about 0.43× the power, so about 1.4× the J/FLOP, giving about 0.09 J/token. That is the same order as the measurement.
- **Conclusion.** Keep about 0.1–0.17× as the short-context ratio **only for dense models**. Better, replace `prefill_ratio·f_e·gpus` with an active-parameter FLOP model that does not multiply by the serving GPU count. Prefill is compute-bound and parallelises across GPUs; the GPU count changes time, not energy.
- **Upper band.** The current upper value of 0.30 roughly covers dense models at 32–64k without a context term. It does not cover 128k+ (needs a 2–5× multiplier on top).

### Gaps
- No measured production-batch (B ≈ 64) prefill:decode J/token ratio was found for a large MoE at short context. The ratios above are derived, not measured.

---

## Q5. Recommended functional form, prompt caching, and coefficients

### Takeaway
Use a quadratic-in-position prefill term that also charges new tokens for attending over cached prefix tokens, plus a linear-in-KV decode multiplier. Default L* ≈ 35k (Krupp measured) for unknown or MoE models, or compute `L* = N_act/(n_layer_full·d_attn)` when the architecture is known. Cached-input energy is a small per-token read cost, not zero, and not the full prefill.

### Cited Findings
- Krupp's model form `β0 + β1·I + β2·I² + β3·O + β4·I·O` fits measured GPU energy with R² ≥ 0.991 over 10k–200k inputs. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- Krupp defeats prefix caching with a nonce so that "the computations required in the prefill phase have to be executed each time". Cached-prefix savings are therefore real and large in production. — [Krupp et al. 2026](https://arxiv.org/abs/2610.39621)
- Anthropic prices cache reads at 0.1× base input on most models, 0.05× on Opus/Sonnet 5.5, and 0.025× on Fable/Mythos 5.1–5.2. Cache writes cost 1.25× (5-minute) or 2× (1-hour). — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

### Inferences
- **Recommended equations, GPU energy per request, derived here.**
  - Linear prefill cost per token: `e_lin = κ · 2·N_act / (MFU·FLOPS_peak) · P_gpu`, in J/token. Equivalently, about 7.9e-7 Wh per billion active params per token on H100 bf16 at MFU 0.5; halve for FP8.
  - Prefill energy for U new tokens after C cached tokens: `E_pre(U, C) = e_lin · [ U + ((C+U)² − C²) / L* ]`. Integrating the marginal cost `1 + 2t/L*` over positions t ∈ [C, C+U) gives this, and with C = 0 it reduces to `U·(1 + U/L*)`.
    - New tokens appended after a long cached prefix still pay attention over that prefix: the cost is `≈ U·(1 + 2C/L*)` when U ≪ C. This matters for agentic multi-turn traffic, where most input is cached.
  - Cache-hit energy: `E_cache(C) = e_read · C`, with `e_read ≈ 0.02–0.1 × e_lin`. This is HBM/DRAM/SSD KV transfer and keep-alive, not recompute. Pricing (0.025–0.1×) is consistent with this, but it is an upper-bound proxy, not a measurement.
  - Cache-write tokens are prefilled anyway (count them as uncached), plus small storage overhead.
  - Decode energy: `E_dec(O, L0) = Σ_{j=1..O} e_dec0 · (1 + (L0 + j)/L_kv) ≈ O · e_dec0 · (1 + (L0 + O/2)/L_kv)`, where L0 = C + U.
- **Default coefficients, from this note's judgement.**

  | Parameter | Central | Low | High | Basis |
  |---|---|---|---|---|
  | L* (prefill attention crossover) | 35k | 120k (DSA / linear hybrid / big dense) | 25k (MoE, small N_act) | Krupp 34.8k measured; theory 30k–196k |
  | L_kv (decode doubling length) | 15k | 66k | 4k | B=64 bandwidth bound 2–7k; Krupp B=1 66k; API TPOT 545k |
  | e_read / e_lin (cache hit) | 0.05 | 0.02 | 0.10 | provider cache-read pricing |
  | short-context prefill / EcoLogits decode (dense, ≤ 4 GPUs) | 0.14 | 0.10 | 0.20 | FLOP model vs f_e |

- **Variant adjustments.**
  - Sliding-window or hybrid models: use n_layer_full for L*, so L* rises 2× for gpt-oss and about 4× for Qwen3-Next / Kimi Linear.
  - DSA: for L > 2048, replace the `L/L*` term with `2048/L* + c_idx·L`, with c_idx small, giving an effective L* of roughly 150–300k. That figure is a judgement and was not measured.
  - Replace the 16k warning with these multipliers. Under the central parameters, the effect at 16k is only about 1.46× prefill and 2× decode, but the effect at 128k is about 4.7× prefill (Krupp-calibrated).

### Gaps
- No measured cache-hit energy (J per cached token served from HBM, CPU DRAM or SSD tiers, as in Mooncake) was found. The 0.02–0.1 range is inferred from pricing.
- Calibration exists for only one model at batch 1 (Krupp). A batched long-context sweep on a frontier-scale MoE is still missing.

---

## Q6. How providers price long context, and does it track energy?

### Takeaway
Long-context surcharges are becoming less common. Anthropic now prices the full 1M window flat for Claude 4.6+ (except Haiku 5.5, where prompts above 100k cost 5× on both input **and** output). Google's Gemini 2.5 Pro charges 2× input above 200k (output surcharge reported as 1.5×, but sources conflict). A step at 200k is cruder than the continuous `1 + L/L*` energy curve; energy has already roughly doubled by about 35–60k. Surcharging output tokens as well matches the KV-length decode growth in Q3.

### Cited Findings
- Anthropic: "Claude 4.6 and later models (except Claude Haiku 5.5)… include the full 1M token context window at standard pricing. (A 900k-token request is billed at the same per-token rate as a 9k-token request.)" — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Anthropic Claude Haiku 5.5: input $0.10 → $0.50/MTok and output $0.50 → $2.50/MTok when the prompt exceeds 100,000 tokens. The prompt length includes cache reads and writes, and the higher price applies to the whole request. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Gemini 2.5 Pro: input $1.25 → $2.50/MTok above 200k. If the input exceeds 200k, all tokens are billed at long-context rates. The output surcharge to $15 is reported by some aggregators, while another says output stays at $10. — [Google Cloud Vertex pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing?hl=hi); [developersdigest](https://www.developersdigest.tech/models/gemini-2-5-pro); [geminipricing](https://geminipricing.pages.dev/gemini-2-5-pro-pricing)
- Gemini 3.1 Pro Preview is reported (by an aggregator) at 2× input and 1.5× output above 200k. — [hashnode](https://hashnode.com/blog/llm-api-pricing)
- DeepSeek cut V3.2-Exp API prices by about 50%, attributing it to DSA's long-context efficiency. — [DeepSeek API news](https://api-docs.deepseek.com/news/news250929); [VentureBeat](https://venturebeat.com/ai/deepseeks-new-v3-2-exp-model-cuts-api-pricing-in-half-to-less-than-3-cents)

### Inferences
- A 2× input / 1.5× output step above 200k is roughly consistent in magnitude with the energy model *averaged over* 200k–1M requests for dense-attention models. However, it underprices the 35k–200k region relative to energy, and the curve is continuous, not a step.
- Flat 1M pricing (Anthropic 4.6+) suggests either sub-quadratic or efficient long-context serving, or cross-subsidy. Price is therefore **not** a reliable energy proxy for long context. Do not infer energy from price steps.
- Cache-read multipliers (0.025–0.1×) are the best public hint of the cost of a cached token relative to an uncached one, but they include margin and strategic pricing.

### Gaps
- The historical Claude Sonnet 4/4.5 >200k surcharge (believed to be 2× input / 1.5× output) could not be verified on the current pricing page, which lists only current flat rates.
- OpenAI long-context pricing was not checked.
