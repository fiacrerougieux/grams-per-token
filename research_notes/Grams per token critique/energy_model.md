# Critique of the grams-per-token per-token LLM inference energy model

Scope: how `token_carbon.py` (v0.3.0) turns tokens into Joules, checked against external literature. "Repo says" points are taken from the code and reports. "Evidence says" points come from external sources. Items marked *derived* are this researcher's own arithmetic on cited figures, not numbers from the sources.

Repo anchors used throughout:
- **Dense decode.** `token_carbon.py:41-50` defines `J = 0.203·P·bpp/B + 0.00566·P` (H100 GPU J/out-tok), with `B=64`, band `B=16–256` (`:47`), and fit residual `0.75/1.00/1.35` (`:48`).
- **MoE decode.** `KAPPA_MOE_GPU = 3.9` (`:54`). The coverage function `moe_weight_gb` (`:673-686`) uses `B_eff = 1.44·B^0.62`.
- **Prefill.** `PREFILL_WH_PER_B_ACTIVE_BF16 = 7.9e-7` assumes 700 W at 50% MFU (`:57-61`). Cached tokens cost 2/5/10% of linear prefill (`:62`, `:747`). The quadratic multiplier is `(1+(2c+u)/L*)` (`:719`) and the KV decode multiplier is `(1+(c+u+0.5o)/L_kv)`, normalised to a 500-token reference (`:720-733`).
- **Host power.** `e_rest = gen_time·1200 W·(gpus/8)/B` (`:751`).
- **Idle overhead.** 1.00/1.11/1.25 (`:71-73`).
- **Uncertainty.** Log-space RSS (`:301-316`), applied to the IT band (`:984-999`) and then to IT × PUE (`:1197`).

---

## Q1. Are the two-term decode fit and FLOP prefill consistent with how inference energy actually scales?

### Takeaway
In functional form, the dense decode model is physically sensible and well supported: a weight-read cost amortised over the batch plus a per-token cost, fitted to ML.ENERGY v3. It is also a clear improvement over EcoLogits. Its weaknesses are elsewhere:
- It is calibrated to single-node vLLM steady-state benchmarks, which may not represent production.
- The ML.ENERGY measurement already folds prefill into "per output token", but the repo adds FLOP prefill on top, so short-prompt energy is probably double-counted.
- The MoE path is dominated by an empirical fudge factor (κ = 3.9), not by physics.
- Production-derived evidence suggests the FLOP prefill may be too low for MoE at scale, even though FLOP-based estimates are known to underestimate.

### Cited Findings
- **ML.ENERGY measures GPU energy only, in steady state.** The paper says "We focus on software-based GPU energy measurement" and measures over the period when the batch is saturated. Ramp-up and ramp-down phases "do not exhibit the same energy amortization benefits". Each configuration was run once ("not able to run the benchmark multiple times due to the high monetary cost"). Energy per request = steady-state energy per output token × output tokens. — [ML.ENERGY Benchmark, arXiv:2505.06371](https://arxiv.org/html/2505.06371v2)
- **Repo's own notes: prefill is already inside ML.ENERGY's numbers.** The repo's research notes say ML.ENERGY v3 uses vLLM 0.11.1 with chunked prefill, and requests admitted during the window put their prefill energy in the numerator, so "the estimator's FLOP prefill therefore must not be added on top when comparing, beyond a short-chat correction." — repo `reports/Dense model energy calibration data.md`, citing [ml-energy benchmark.py](https://github.com/ml-energy/benchmark/blob/master/mlenergy/benchmark/llm/benchmark.py). Yet `energy()` adds the full `e_pre_compute = e_lin·u·ctx_pre_mult` on top of the ML.ENERGY-fitted decode (`token_carbon.py:742-750`).
- **ML.ENERGY batch scaling.** Energy per generation falls steeply from max batch 4 to 64 (Qwen3-32B: 26,419.7 → 4,520.6) and then flattens (Phi-4: 7,634.9 at 32 → 7,595.4 at 64). KV-cache memory caps the reachable batch. — [arXiv:2505.06371](https://arxiv.org/html/2505.06371v2)
- **TokenPowerBench confirms the shape but not the parameters.** Energy per token falls with batch, most steeply between 32 and 256 (about −25% for 70B), and flattens beyond 256, for a total spread of about 2–3× from batch 32 to 1024. For Llama-3-70B, energy per token rises "roughly a factor of three" from 2K to 10K context. GPUs are ">60% of total energy". FP8 cuts 405B energy per token by about 30%. — [TokenPowerBench, arXiv:2512.03024](https://arxiv.org/html/2512.03024)
- **FLOP-based estimates run low.** Fernandez et al. say FLOP- or utilisation-based estimates "significantly underestimate real-world energy". Measured energy exceeds the theoretical ideal by 27–64% with optimised vLLM and by 103–507% with unoptimised PyTorch. "Decoding is more energy intensive per token than prefill" and dominates every setting except the shortest generations. — [Fernandez et al., arXiv:2504.17674](https://arxiv.org/html/2504.17674v1)
- **Epoch AI uses the same FLOP-time-power logic with a utilisation discount.** 2 FLOP per active parameter, 100B active (GPT-4o guess), 500 output tokens, H100 at 989 TFLOP/s, 10% utilisation, 70% of ~1,500 W per-GPU all-in power, giving ~0.3 Wh. Long-input scaling gives ~2.5 Wh at 10k input and ~40 Wh at 100k. Stated uncertainty runs from ~0.1 Wh to 1–4 Wh. — [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use)
- **EcoLogits, which the repo's Tier-5 inherits.** It models output tokens only (`f_E = α·e^{βB}·P_active + γ`, B=64), treats prefill as latency only, charges host power at 1.2 kW/8 GPUs over latency/B, and excludes idle time, networking and utilisation factors. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- **Context cost has a dedicated literature.** Krupp et al., cited by the repo for `L*`, and a separate input-token energy profiling paper both exist. — [arXiv:2610.39621](https://arxiv.org/pdf/2610.39621); [arXiv:2610.19819](https://arxiv.org/pdf/2610.19819). Neither was read in full here, so the repo's `L*` values could not be checked against them.

### Inferences
- **The dense form is sound.** `0.203·P·bpp/B` behaves like (GPU power × weight-read time)/B, so it is a time term, not a DRAM-energy term. 0.203 J/GB ≈ 700 W / 3.35 TB/s on H100 (*derived*). That is why the fit works on H100. It also means the coefficient should differ on B200 (higher bandwidth per watt), yet the comment says it is shared ("H100 & B200", `:44`). The repo's own research notes found that the per-token term `c` differs (0.00566 H100 vs 0.00337 B200), and hardware multipliers then absorb the difference.
- **Probable short-prompt double count.** ML.ENERGY's chat J/out-tok already includes the prefill of ~300-token prompts, but the repo adds FLOP prefill on top (`:742-750`). For 70B FP16 at 500/500, FLOP prefill is about 0.028 Wh against about 0.117 Wh of decode at B=64, so roughly 20% may be duplicated (*derived*). This fits the in-sample bias in the repo's own validation: dense H100 `mid/meas = 1.25×` (`reports/Model validation.md` §5).
- **The ML.ENERGY "B" may not be the realised batch.** The LOMO fit uses `max_num_seqs` as B (`scripts/validate_model.py:101-104`), while the dataset also stores `avg_batch_size`. If the realised batch is below the cap at some settings, the fitted `a_w` absorbs the gap.
- **MoE is mostly empirical.** κ = 3.9 means the "physics" (coverage-weighted weight read + per-token term) explains only about a quarter of measured InferenceX energy. The repo attributes the rest to multi-GPU static power, all-to-all communication and low HBM efficiency (`:52-54`). That is a calibration constant, not a mechanistic model.
- **FLOP prefill at 700 W and 50% MFU is mid-range.** It implies about 2× the theoretical-ideal energy, which is more conservative than Fernandez's optimised-vLLM gap of 27–64%. The direction of the main error therefore depends on the workload, not on the FLOP method itself.

### Gaps
- The full papers for Samsi et al. ("From Words to Watts", 2023), Luccioni et al. ("Power Hungry Processing", 2024) and Wilkins et al. (workload-based energy models with an input×output interaction term) were not fetched, so their specific findings are not cited here.
- The ML.ENERGY Appendix E limitations and Appendix B.3 (prefill/decode disaggregation) were truncated in the fetch.
- The quoted `L*` values (`MODEL_L_STAR`, `:154-174`) could not be checked against Krupp et al.

---

## Q2. Is the production batch band (B = 16–256) realistic? What is missing (idle, disaggregation, speculative decoding, prefix/KV caching)?

### Takeaway
B = 16–256 per weight copy represents single-node vLLM benchmarks, not large-scale production serving of frontier MoEs. DeepSeek's disclosed production system decodes on 144-GPU expert-parallel units. There, roughly 700 concurrent sequences run per 8-GPU node, so about 12,700 sequences share one copy of the weights (*derived*). The repo's provisioned-idle mid of 1.11× matches Google's disclosure. Speculative decoding, prefill/decode disaggregation, KV-cache storage, and demand-driven scale-down are not modelled.

### Cited Findings
- **Google's Gemini figure includes idle and host power.** The median Gemini Apps text prompt (May 2025) is 0.24 Wh: active accelerators 0.14 Wh (58%), host CPU and DRAM 0.06 (25%), idle machines 0.02 (10%), data-centre overhead 0.02 (8%), at fleet PUE 1.09. The "existing approach" (active accelerator only, top-10% most efficient data centres) gives 0.10 Wh, and the comprehensive figure is "2.4 times greater". A "scaling of 1.72 would need to be applied to active AI accelerator energy". — [Elsworth et al. (Google), arXiv:2508.15734](https://arxiv.org/html/2508.15734)
- **Google's serving optimisations.** Google's stack uses batching, speculative decoding ("successful speculation skips a significant amount of the full model decoding steps"), disaggregated serving ("prefill and decoding on separate accelerators"), and dynamic model placement to minimise idling. None is quantified individually. — [arXiv:2508.15734](https://arxiv.org/html/2508.15734)
- **DeepSeek V3/R1 production system.**
  - Prefill/decode are disaggregated: prefill uses EP32 over 4 nodes and decode uses EP144 over 18 nodes, with 8 H800 per node.
  - Throughput is about 73.7k input tok/s per node (prefill, including cache hits) and about 14.8k output tok/s per node (decode), at 20–22 tok/s per user.
  - Over 24 h: 608B input tokens, of which 342B (56.3%) hit the on-disk KV cache, and 168B output tokens. Average KV length per output token is 4,989.
  - Nodes: peak 278, average 226.75. Nodes are scaled down at night and reassigned to research and training.
  — [DeepSeek open-infra-index, Day 6](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)
- **Speculative decoding cuts both ways.** It reduces energy at batch ≤16 (about 29%) but needs 25.65% *more* energy at batch 128. Online continuous batching saves up to about 5% at large batches. Tensor parallelism at batch 1 across 2 and 4 GPUs raises energy by 29.3% and 55.2%. — [Fernandez et al., arXiv:2504.17674](https://arxiv.org/html/2504.17674v1)
- **Chunked prefill and MoE.** Chunked prefill causes redundant expert weight loads ("up to 39%" more memory traffic), and layered prefill cuts per-token energy by up to 22%. — [arXiv:2510.08055](https://arxiv.org/abs/2510.08055)
- **Epoch ignores idling.** Epoch AI explicitly ignores idling from demand fluctuations and speculative decoding, calling its 0.3 Wh "relatively pessimistic". — [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use)

### Inferences
- **The batch band misses large-EP MoE production by orders of magnitude.** DeepSeek: 14.8k output tok/s ÷ ~21 tok/s/user ≈ 700 concurrent sequences per node, or about 12,700 per 18-node decode unit holding one weight copy (*derived*). At that scale the weight-read term is negligible and expert coverage is ~1, so the repo's `B=16–256` band and `B_eff = 1.44·B^0.62` describe a different regime. The repo's MoE calibration (κ from InferenceX single-node sweeps) therefore embeds benchmark-scale inefficiency.
- **Idle overhead is reasonable but probably fleet-specific.** The mid of 1.11 (`:72`) matches Google's 0.02/(0.14+0.06+0.02) ≈ 1.10. Google's fleet is likely among the best-utilised. DeepSeek's peak-to-average of 278/226.75 ≈ 1.23 suggests about 1.23× if nodes were not repurposed (*derived*), so the repo's high bound of 1.25 is plausible.
- **The host share looks high.** The repo gives 35.6% host for 70B (`reports/Model validation.md` §6) against Google's 25%. `e_rest` (`:751`) charges 150 W/GPU over *observed wall time*/B. OpenRouter latency includes provider queueing, although `gen_s` is capped by `_pred_duration_s`. This makes host energy depend on how fast a provider responds rather than on the hardware.
- **Missing mechanisms:**
  1. Speculative decoding and multi-token prediction. These have opposite signs by batch, so a fixed factor would be wrong, but no band reflects them.
  2. Prefill/decode disaggregation, which changes prefill MFU and decode batch.
  3. KV-cache *storage* energy. DeepSeek serves 56% of input from an on-disk cache, and the repo charges cached tokens only 2–10% of prefill compute (`:62`, `:747`), with no storage or retention term.
  4. Cache-write tokens are read (`:1131`) but not used in the energy calculation. This is defensible because they are prefilled anyway.
  5. Network energy for multi-node expert parallelism (all-to-all) beyond what κ absorbs.

### Gaps
- No independent public data on per-replica batch sizes for OpenRouter neoclouds (DeepInfra, Together, Fireworks) was found.
- No published quantification of Google's speculative-decoding or disaggregation energy savings was found.
- The DeepSeek node power draw is not disclosed; the derived figures below assume 6–10.2 kW per H800 node.

---

## Q3. Is the routing-aware MoE "coverage" scaling supported by literature on MoE inference energy and expert load imbalance?

### Takeaway
The mechanism is real: in memory-bound decode, the weights read per step scale with the number of distinct experts the batch touches, and skewed routing touches fewer. The repo's specific `B_eff = 1.44·B^0.62` curve, however, rests on one model and one dataset, as cited in the repo. Out of sample, the MoE path performs poorly in the repo's own validation: geometric mean 1.94×, 50% band coverage, up to 6.5× error.

### Cited Findings
- **Repo's provenance for `B_eff`.** The repo's research notes cite coverage on Qwen3-30B-A3B with ShareGPT of 29% at B=8, 69% at B=64 and 93% at B=256, against uniform values of 40%, 98% and ~100%. `B_eff = 1.44·B^0.62` was obtained by inverting the uniform formula on those points (repo-derived). The cited arXiv:2510.08055 is actually titled "From Tokens to Layers: Redefining Stall-Free Scheduling for MoE Serving with Layered Prefill", and its abstract reports chunked prefill's redundant expert loads (+39% memory traffic). — [arXiv:2510.08055](https://arxiv.org/abs/2510.08055); repo `reports/Dense model energy calibration data.md`
- **Load imbalance at inference.** It persists even with balancing-trained routers and grows with inference batch size. — [arXiv:2602.19938](https://arxiv.org/pdf/2602.19938)
- **Hot experts.** In OLMoE, some experts receive more than 7× the average token count, which drives straggler latency. — [arXiv:2503.05066](https://arxiv.org/pdf/2503.05066)
- **Cold experts.** Skew leaves "cold" experts at small effective batch, where they are bottlenecked on HBM reads. — [arXiv:2505.08944](https://arxiv.org/html/2505.08944v2)
- **Small batches.** They push MoE feed-forward layers further into the bandwidth-bound regime. — [arXiv:2603.08960](https://arxiv.org/html/2603.08960v1)
- **MoE energy is not proportional to active parameters.** OLMoE uses "up to 54.24% more energy" than OLMo-1B despite similar active parameters. — [Fernandez et al., arXiv:2504.17674](https://arxiv.org/html/2504.17674v1). TokenPowerBench reports Mixtral-8×7B at roughly the energy per token of a dense 8B. — [arXiv:2512.03024](https://arxiv.org/html/2512.03024)
- **Expert FFN stays memory-bound.** The repo cites Epoch AI: the ridge needs B ≈ 300·E/k (~9,400 for gpt-oss-120b). — [Epoch AI MoE vs dense](https://epoch.ai/gradient-updates/moe-vs-dense-models-inference), as cited in repo notes (not independently fetched here).
- **Repo's own out-of-sample results** (`reports/Model validation.md`):
  - Unseen Tier-3 MoEs: geometric mean pred/meas **1.94×**, log-SD 0.58, band coverage **5/10**. gpt-oss-20b on H100 is **6.5×**.
  - Family-level LOMO for κ: per-family OOS ranges span 0.34×–2.19×, and the matched-interactivity log-SD is 0.50 (GLM-5 at 0.33×).
  - GPQA vs chat context scaling: MoE predictions are 1.34–1.85× high, dense predictions 0.58–0.86× low.

### Inferences
- **The mechanism fits the literature.** Expert-coverage weight reads are qualitatively supported, and imbalance papers confirm skew reduces distinct experts touched. In energy terms, though, coverage is a second-order effect next to κ = 3.9, and κ conflates static multi-GPU power, communication and kernel efficiency.
- **No cross-model validation of `B_eff`.** The literature describes skew as model-, dataset- and batch-dependent and shows it can grow with batch. A single power law from one Qwen3-30B/ShareGPT trace is not validated across models. The repo hedges with a "uniform" upper bound, added via RSS at `:963-965`/`:993`.
- **Coverage mainly matters at small per-replica batch.** At production expert-parallel scale (Q2), coverage → 1 and the skewed/uniform distinction disappears. The routing band therefore mostly matters for small neocloud deployments.
- **Repo framing undersells its own MoE failure.** The README's "all 6 measured MoE families in one unified envelope" claim (`reports/Benchmark and estimator comparison.md` §3) is in-sample to κ. The true held-out result (§3 of the validation report) is the one to cite.

### Gaps
- No primary measured study of joules per token versus expert-activation skew was found. The search surfaced latency and throughput papers only, and MoE-Inference-Bench ([arXiv:2508.17467](https://arxiv.org/html/2508.17467v1)) was not read in full for energy numbers.
- The 29/69/93% coverage figures could not be confirmed directly from arXiv:2510.08055, since only the abstract was read.

---

## Q4. Is log-space RSS justified, and is LOMO validation actually non-circular?

### Takeaway
RSS in log space is a standard way to combine *independent* multiplicative uncertainties. Several of the repo's factors are correlated, however: batch with idle, batch with routing coverage, batch with host time, and hardware with achievable batch. The bounds are also treated as equal-quantile limits without a stated probability. The "non-circular" claim holds only partly:
- Dense LOMO is a genuine hold-out, but within a small and redundant model set.
- The headline coverage audit (§5) is in-sample, with constants fitted on the same rows.
- The "measured IT" reference is the model's own 1.40× GPU-to-IT constant.
- The only fully out-of-sample MoE test performs poorly.

### Cited Findings
- **How the repo combines bounds.** `_combine_log_rss` (`token_carbon.py:301-316`) computes `lo = mid·exp(−√Σ ln²(m/lo_i))` and `hi = mid·exp(√Σ ln²(hi_i/m))`. The docstring says it "prevents multiplying every worst-case corner simultaneously". In Tier 4 it combines:
  - the operational spread (B=256/MFU 0.65/cache 2% against B=16/MFU 0.35/cache 10%, already one bundled corner),
  - the fit residual 0.75–1.35,
  - the routing-uniform factor,
  - the hardware band,
  - idle 1.00–1.25,
  - and an unlisted-size factor (`:984-999`).
  It then combines IT with PUE (`:1197`).
- **Dense LOMO pairs are not independent.** It holds out each of 9 H100 chat models and fits `(a_w, c)` on the other 8 (`scripts/validate_model.py:73-110`). The 9 models come from 3 families (Llama-3.1/3.3, Qwen3, Gemma-3), and Llama-3.1-70B and Llama-3.3-70B are architecturally identical. Result: OOS B=64 0.72×–1.23×, log-SD 0.18 (`reports/Model validation.md` §1).
- **The coverage audit is in-sample.** It runs `tc.estimate_it_energy` with the production constants (`a_w`, `c`, κ, fit residual), fitted on all ML.ENERGY dense rows and all InferenceX rows. It then scores against those same rows (`scripts/validate_model.py:388-430`). The dense "measured IT" is `GPU × tc.IT_TO_GPU_RATIO` (`:405`), so the IT/GPU uncertainty is assumed, not tested. Coverage is 85.9% (H100), 92.2% (B200) and 96.7% (MoE), with geometric `hi/lo` sharpness of 6.2–7.9×.
- **The batch-band coverage test is partly tautological.** It evaluates measurements at B∈[16,256] against a band whose low and high corners are themselves B=256 and B=16 (`token_carbon.py:812-813`).
- **The repo's own cross-dataset check contradicts the 1.30–1.50 IT/GPU band.** gpt-oss-120b B200 comes out at **3.68×** (`reports/Model validation.md` §5). For context, TokenPowerBench reports GPUs as ">60%" of node energy, which implies IT/GPU ≲ 1.67 — [arXiv:2512.03024](https://arxiv.org/html/2512.03024). Google's ratio of (accelerator + host)/accelerator is 0.20/0.14 ≈ 1.43 — [arXiv:2508.15734](https://arxiv.org/html/2508.15734) (*derived*).
- **External studies find much larger optimisation-driven spreads.** Optimisation choices alone change energy by up to 73% — [Fernandez et al.](https://arxiv.org/html/2504.17674v1). Epoch's assumptions span about 0.1 to 1–4 Wh per query, more than 10× — [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use).

### Inferences
- **Correlation is the main flaw in the RSS.** Low batch, more idle capacity, longer wall time (`e_rest`), lower expert coverage and worse MoE efficiency all co-occur under low load. They are physically positively correlated, and RSS assumes independence, so it understates the high tail exactly where errors compound. Example: five factors of 1.35× each give a product of 4.5× but an RSS of 1.96× (*derived*).
- **The bundling is inconsistent.** Batch, MFU and cache fraction are moved together into one worst-case corner (fully correlated), while correlated quantities across factors are treated as independent. Neither choice is justified with data.
- **RSS needs a stated quantile.** Bounds should be defined as the same quantile (e.g. 5/95%) of approximately lognormal factors. The repo never says what probability the bands represent, so the reported "coverage" has no target to be judged against.
- **Non-circularity is overstated.**
  - The dense LOMO (§1) is real, but the effective sample is about 6 independent architectures on one GPU type, one serving engine, one dataset and one benchmark family.
  - The MoE "LOMO" holds out families but keeps InferenceX scenarios and serving stacks, so it tests transfer between benchmarks, not to production.
  - Validation and calibration come from the same two benchmark families (ML.ENERGY, InferenceX). No validation uses provider-side metered production data. The closest available sources are Google's and DeepSeek's aggregates (see Q5).
  - Tier-3 coverage of 50% suggests the bands are too narrow out of sample, even though they are wide (6–8×) in sample.

### Gaps
- No formal (GUM-style) source was fetched to cite the independence requirement for RSS. That point rests on standard uncertainty-propagation practice.
- No public dataset was found that would allow an independent production-side validation of per-request J/token for open models.

---

## Q5. How do the repo's output magnitudes compare with published per-query numbers?

### Takeaway
For short dense-70B chat, the repo's ~0.28–0.32 Wh lands near the headline published values (Google 0.24 Wh, OpenAI 0.34 Wh, Epoch ~0.3 Wh). Those agreements are weak evidence: they compare against undisclosed models, and Epoch is itself a model with similar assumptions. For long-reasoning MoE, the repo's DeepSeek-R1 figures (12.1 Wh mid for 2k/4k on DeepSeek H800) are about 5–10× higher than what DeepSeek's own fleet throughput disclosure implies. That points to a systematic MoE overestimate anchored to single-node benchmarks.

### Cited Findings
- **Google:** 0.24 Wh median Gemini text prompt, comprehensive boundary, PUE 1.09; 0.10 Wh on the active-accelerator-only boundary. — [arXiv:2508.15734](https://arxiv.org/html/2508.15734)
- **OpenAI:** 0.34 Wh per "average query" (Altman, "The Gentle Singularity", June 2025). No methodology or boundary was published, and the figure is reported secondhand. — [Simon Willison](https://simonwillison.net/2025/Jun/10/sam-altman/); [DatacenterDynamics](https://www.datacenterdynamics.com/en/news/sam-altman-chatgpt-queries-consume-034-watt-hours-of-electricity-and-0000085-gallons-of-water/)
- **Epoch AI:** ~0.3 Wh per GPT-4o query (500 output tokens, 100B active assumed). Alternatives span ~0.1 to 1–4 Wh. — [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use)
- **Mistral:** Mistral Large 2 is reported at about 1.14 gCO₂e and 45 mL water per 400-token response, on a lifecycle boundary that includes training. Mistral calls it a first, rough estimate, and secondary coverage is the source for the per-query numbers. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai); [The Register](https://www.theregister.com/2025/07/24/mistral_environmental_report_ai_cost/)
- **Repo's own comparison table** (`reports/Benchmark and estimator comparison.md` §3, "published per-prompt" table):
  - 70B FP16 500/500 on H200: 0.24/0.28/0.58 Wh.
  - DeepSeek-R1 2k/4k on DeepSeek H800: **12.1 Wh (6.9–30.0)**.
  - gpt-oss-120b 500/500: 0.097 Wh.
  - The repo cites Jegham et al. (29–33+ Wh for R1 long CoT) as agreement. Jegham et al. is itself an API-latency × assumed-power model, not a measurement.
- **DeepSeek fleet disclosure:** 608B input and 168B output tokens per day on an average of 226.75 nodes of 8 H800s, plus the throughputs listed in Q2. — [DeepSeek Day 6](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)

### Inferences
- **DeepSeek check (*derived*, assumes node IT power of 6–10.2 kW, which DeepSeek does not disclose).**
  - Node-seconds per day: prefill 608e9/73.7e3 ≈ 8.25e6, decode 168e9/14.8e3 ≈ 11.35e6, total ≈ 19.6e6. That matches 226.75 nodes × 86,400 s, which validates the arithmetic.
  - Fleet IT energy per output token, including all prefill: ≈ 0.7–1.2 J.
  - A 2k-in/4k-out query is therefore ≈ 0.8–1.3 Wh IT, or ~1.0–1.7 Wh at PUE ~1.3.
  - The repo's mid of 12.1 Wh is ~7–12× higher, and its *low* bound of 6.9 Wh is still ~4–7× higher.
  - Caveats: the throughput figures are DeepSeek's own and unaudited; V3 and R1 traffic are mixed; per-request context differs from the fleet average (fleet KV length averages ~5k).
- **Prefill may be underestimated.** Charging all prefill-node time to *uncached* input tokens (~266B/day) gives ≈ 0.19–0.32 J per uncached token (*derived*). The repo's FP8 FLOP prefill for 37B active is ≈ 0.053 J/token before the context multiplier (*derived* from `:60`). Prefill may be underestimated several-fold for MoE in production, while decode is overestimated. The errors partly offset, but this is not a calibrated cancellation. It also fits Fernandez et al.'s finding that FLOP-based estimates run low.
- **The dense-70B agreements prove little.** Gemini's size, architecture and TPU hardware are undisclosed, and Google's median prompt length is unknown. OpenAI's 0.34 Wh has no stated boundary. Epoch's ~0.3 Wh uses nearly the same FLOP × power × utilisation logic as the repo. These are consistency checks, not validation.
- **Mistral is not comparable.** The repo correctly notes the boundary difference (training and full lifecycle included), so Mistral cannot validate inference energy.

### Gaps
- No metered per-request energy for any open-weight model served by an OpenRouter provider was found.
- DeepSeek node power is not disclosed, so the derived J/token is a range under an assumption.
- The Hugging Face AI Energy Score was not fetched. The repo's own notes say it runs batch-1 HF Transformers and is unsuitable as a J/token anchor (repo `reports/Dense model energy calibration data.md`), but that was not independently verified.
- The full Jegham et al. methodology was not fetched, so its exact basis was not checked.
