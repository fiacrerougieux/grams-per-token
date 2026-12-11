# Newest arXiv work on per-token LLM energy and energy/carbon-aware routing (to 2026-12-11)

Scope note: excludes papers already cited in `reports/Related work flaws and improvements.md` (2610.28576, 2611.03330, 2610.35230, 2608.06188, 2609.29707, 2610.40287, 2608.28044, 2609.33965, 2605.11603, 2601.17551, 2606.10660, 2601.09527, 2601.08833, 2602.18755, 2508.15734, 2505.09598, HF AI Energy Score v2 blog). Only abstracts or HTML full text were read, as marked against each item. Labels: **[M]** = measured on hardware, **[Mod]** = modelled or simulated.

## New per-token energy datasets and benchmarks on current hardware

### Takeaway
The two largest new measured datasets are ML.ENERGY's "Where Do the Joules Go?" (46 models, H100 and B200) and Yang & Armour (86 checkpoints, 6 platforms incl. GH200, GB10 and RTX PRO 6000 Blackwell). Both show that hardware rescales energy without reordering models. Both also show that batch size and memory capacity, not the GPU generation, dominate J/token. I found no arXiv paper with measured J/token on GB200/GB300 NVL72 racks, MI355X or TPU v6/v7. The only rack-scale numbers come from SemiAnalysis InferenceX, which is not peer-reviewed.

### Cited Findings
- **arXiv:2601.22076v2, "Where Do the Joules Go?" (Chung, Wu, Ma, Chowdhury; ML.ENERGY; v2 30 Jan 2026) [M]:** 46 models, 7 tasks, 1,858 configurations on H100 and B200 — [arXiv](https://arxiv.org/html/2601.22076v2)
  - Under matched latency constraints, B200 uses less energy than H100 in 63 of 72 LLM comparisons. The median saving is 35% (range +53% to −82%), and the best case is Qwen3-235B-A22B-Thinking at −82%/token. H100 wins at tight ITL (50 ms): Qwen3-30B-A3B-Thinking uses 53% less energy on 2×H100 than on 1×B200 — [arXiv](https://arxiv.org/html/2601.22076v2)
  - Raising batch size cuts J/token 3–5×, then plateaus at saturation — [arXiv](https://arxiv.org/html/2601.22076v2)
  - Qwen3-32B on B200 uses **0.151 J/token at its max batch of 512 (chat)** and **0.312 J/token at its max batch of 128 (problem solving)**. That 2.1× rise is driven by KV-cache memory pressure capping the batch — [arXiv](https://arxiv.org/html/2601.22076v2)
  - Multi-GPU effects: GPT-OSS-120B on 1×H100 is capped at batch 64; on 2×H100 it reaches batch 2,048 and uses 68% less minimum energy. On 1×B200 it already fits batch 3,072. At equal batch, adding GPUs raises J/token in 81% (B200) and 93% (H100) of cases — [arXiv](https://arxiv.org/html/2601.22076v2)
  - FP8 vs BF16: at batch 8–16, FP8 uses up to 56% *more* energy (median +30%). At batch 65–256, FP8 saves energy in 11/12 cases (median −11%) — [arXiv](https://arxiv.org/html/2601.22076v2)
  - Multimodal input costs 1.1–5.2× text J/token for images and 1.3–15.0× for video — [arXiv](https://arxiv.org/html/2601.22076v2)
  - ML.ENERGY Leaderboard v3.0 was released on 4 Feb 2026. It adds GPT-OSS, Qwen3 and DeepSeek-R1, a reasoning "problem solving" task, B200 and H100, and a rewritten driver — [ML.ENERGY newsletter](https://buttondown.com/ml-energy/archive/release-the-mlenergy-leaderboard-v30)
- **arXiv:2610.14389, "Measuring the Inference Energy Efficiency of Open-Weight LLMs across Benchmarks, Reasoning Modes, and Hardware" (Zeyu Yang, Wes Armour; 9 Oct 2026) [M]:** 86 checkpoints and 134 serving configurations on RTX 5090, 2×A6000, GH200, GB10 (DGX Spark), RTX PRO 6000 Blackwell and 8×H100. Serving uses pinned vLLM with continuous batching, chunked prefill and prefix caching. Client concurrency is 1.5× the engine admission limit (256 to 1,024). Energy is board-sensor GPU only, excluding host, PSU and cooling, and the first 10% and last 15% of each run are trimmed — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - Energy rankings correlate at ρ = 0.99 across platforms. Relative to the RTX PRO 6000, energy is 0.61–0.77× on GH200, 0.53–0.62× on GB10 and 1.9–2.2× on 2×A6000 — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - **Boundary multipliers:** GB10 package energy is 1.69× GPU-rail energy, and GH200 module energy is 1.125× GPU+HBM. The paper also quotes Google's ~1.7× total-serving/active-accelerator ratio — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - FP8 in 28 matched pairs gives a geometric mean of 0.73× BF16 energy (95% CI 0.69–0.77) at a median −0.15 score. By platform: 0.69× on the PRO 6000, 0.79× on 8×H100 and 0.84× on the RTX 5090 — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - Generated-token count misorders energy for 18–24% of configuration pairs. Spearman ρ with energy is 0.70–0.79 for generated tokens and only 0.28–0.52 for active parameters. Gemma-3-12B and Gemma-4-E2B have similar token counts on the RTX 5090 but differ 23× in energy — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - **Late tokens cost 2.0–4.9× more energy per token than early ones**, a direct measurement of context-growth cost in decode — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - Energy per correct AIME answer (configurations scoring ≥80%) ranges from 1.5 Wh (gpt-oss-120b medium, PRO 6000) to 50 Wh (GLM-4.7 thinking, 8×H100), a 33× spread. The median Wh per correct answer runs from 0.12 (IFEval) to 5.9 (LiveCodeBench) — [arXiv HTML](https://arxiv.org/html/2610.14389)
  - Internal inconsistency: configuration counts of 134, 136 and 82 appear in different sections — [arXiv HTML](https://arxiv.org/html/2610.14389)
- **arXiv:2606.21869, "The Language-Energy Divide" [M]:** per-token energy varies by up to 8.3× across languages on a single model. Only the search snippet was read, not the full text — [arXiv](https://arxiv.org/pdf/2606.21869)
- **SemiAnalysis InferenceX v2 (industry, not arXiv) [M, provisioned-power basis]:** compares GB200 NVL72, MI355X and Hopper as "all-in provisioned picojoules per token". It warns that disaggregated configs compute Joules per prefill chip or per decode chip, so they are "not an apples-to-apples comparison" with aggregated configs — [SemiAnalysis](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs); [InferenceX compare](https://inferencex.semianalysis.com/compare/qwen-3-5-gb200-vs-mi355x)
- **arXiv:2610.07094 (enterprise inference compute framework) [Mod]:** lists GB200/GB300 NVL72, MI355X and TPU v7 Ironwood from vendor specs, without measurement. Only the snippet was read — [arXiv](https://arxiv.org/pdf/2610.07094)
- **arXiv:2603.17280 [Mod]:** an analytical planning estimate of roughly 1.5–1.8× tokens-per-watt for B200 over H100-SXM5. Only the snippet was read — [arXiv](https://arxiv.org/pdf/2603.17280)

### Inferences
- Qwen3-32B on B200 at 0.151–0.312 J/token, with the 2.1× gap explained by the KV-limited batch, gives a ready validation pair for grams-per-token's B200 dense band. It also supports making the batch band depend on context length and output length (long reasoning → lower feasible B).
- The "late tokens cost 2.0–4.9×" result independently supports replacing the class-level KV multiplier with an additive attended-history term, as the earlier report recommended.
- Two FP8 findings conflict on the surface: +30% at low batch (2601.22076) versus 0.73× at saturating concurrency (2610.14389). Together they imply the FP8 discount should depend on batch, not be a flat byte ratio.
- The GB10 and GH200 boundary multipliers (1.125–1.69×) are a reminder that "GPU-only" J/token from these datasets needs a host/module uplift before comparison with our wall-level figures.

### Gaps
- No arXiv paper found with **measured** J/token on GB200/GB300 NVL72, MI300X/MI355X or TPU v6e/v7. Rack-level data remains SemiAnalysis-only, on a provisioned-power basis.
- AI Energy Score has no v3 or late-2026 update beyond v2 (Dec 2025), which is already cited. I could not confirm which hardware the v2 runs used.
- Absolute per-model J/token tables from 2610.14389 were not extracted, since that would need the PDF tables.

## New analytical/regression energy models and inferring load from observables

### Takeaway
WattGPU+ (2612.11374, 7 Dec 2026) is the most relevant new model. It predicts power, ITL and serving capacity on unmeasured GPUs from public specs and adjusts analytically for request rate and batch. Its headline finding is that idle power dominates energy for sporadic traffic. A PerCom 2026 paper (2603.15699) tries the exact client-side move of inferring GPU class from API time per token. It works only coarsely (Ampere vs Hopper clusters), and its time-based energy estimate is about 38–39% below its reference. No paper found infers server batch or utilisation from client-observed throughput and latency.

### Cited Findings
- **arXiv:2612.11374, "Estimating the Energy of LLM Inference Services on Unmeasured GPUs" (WattGPU+; Fadel Argerich, Fürst, Patiño-Martínez; 7 Dec 2026) [Mod, validated against M]:** covers 60 LLMs and 8 GPUs. Median error on unseen GPUs is **15.4% for mean power** and **7.9% for ITL**. Weekly service energy has an **11.0% median error** when replaying a week of Azure production request rates, about 3× lower than any baseline — [arXiv](https://arxiv.org/abs/2612.11374)
  - It picks the most energy-efficient GPU under an ITL limit in 78% of cases, and exceeds the ITL limit 0.5% of the time against 5.7% for the best analytical baseline — [arXiv](https://arxiv.org/abs/2612.11374)
  - When requests are sporadic, idle GPU power dominates total energy. Outputs are aligned with ITU-T L.1801 — [arXiv](https://arxiv.org/abs/2612.11374)
  - Predecessor: WattGPU (arXiv:2607.02391; also CEUR-WS Vol-4275) — [arXiv](https://arxiv.org/html/2607.02391); [CEUR](https://ceur-ws.org/Vol-4275/paper7.pdf)
- **arXiv:2603.15699, "This Is Taking Too Long — Investigating Time as a Proxy for Energy Consumption of LLMs" (Krupp et al.; PerCom 2026; 16 Mar 2026) [M local + Mod API]:** the authors benchmarked six local NVIDIA GPUs (A100-40/80, A100-PCIe, H100, H100-PCIe, H200). Time per token falls into two clusters, Ampere and Hopper. Mistral API time per token sat near the Hopper cluster, so H100-PCIe was taken as representative — [arXiv HTML](https://arxiv.org/html/2603.15699)
  - Energy is estimated as local mean power × API run time. In Table IV, "measured" vs "calculated" Wh are 100.6 vs 62.3 (Mistral-7B) and 203.3 vs 123.4 (NeMo), about 38–39% lower by my arithmetic. The paper does not clearly explain how "M" was obtained for the API — [arXiv HTML](https://arxiv.org/html/2603.15699)
  - API runs were 43–54% faster than the best local setup. TDP-based estimates (0.9×TDP) undershoot measured local energy by 16–43%. The authors acknowledge that unknown API batching and time-of-day load are uncontrolled — [arXiv HTML](https://arxiv.org/html/2603.15699)
- **arXiv:2601.22076 explanatory framing [M]:** energy ≈ power × time, and static power wastes energy at low utilisation. The latent factors named are memory capacity, utilisation, arithmetic intensity and CPU bottlenecks — [arXiv](https://arxiv.org/html/2601.22076v2)
- **arXiv:2611.31960, "Typical-query energy figures mislead institutional AI electricity demand" (Garland, Heneghan; 24 Nov 2026) [Mod]:** SULLEE, a bottom-up token-length × hardware × workflow model with Monte Carlo. Multiplying a typical per-query figure by query count underestimates electricity ~3.4× today and ~15× in a 2030 high-integration scenario. The top 10% of requests account for more than half of energy — [arXiv](https://arxiv.org/abs/2611.31960)

### Inferences
- WattGPU+ is a close methodological peer for grams-per-token's hardware-transfer step, and its request-rate adjustment is what our router lacks. Its 11% weekly error is at the service level. It says nothing about per-call error under unknown third-party load.
- 2603.15699 is weak evidence for the "infer load from throughput" idea. Time per token separates GPU generations, but API runs were 43–54% faster than local, so batching or optimisations differ. A throughput-derived concurrency proxy would therefore need a band, not a point value.
- 2611.31960 bears directly on our usage-report output. Per-call summation with heavy-tailed request sizes is the right approach, and reported totals should be means, not medians (consistent with the earlier report's lognormal point).

### Gaps
- No paper found that inverts OpenRouter-style throughput/latency into server batch size or utilisation. This remains open and novel.
- The WattGPU+ adjustment equations and GPU list were not available from the abstract page.

## Reasoning tokens, long context, MoE, KV offload, provider prompt caching

### Takeaway
New measurements put the cost of thinking at about 3.7× suite energy on average for hybrid models (2610.14389). Reasoning tasks cost about 25× more energy per response than chat, driven by ~10× more tokens plus 2.1× higher J/token from KV-limited batch (2601.22076). MoE efficiency at scale is confirmed (3.56× less J/token for 30B-A3B than dense 32B) but is offset when weights force more GPUs. I found no new energy measurements of KV offload, MoE expert offload or provider-side prompt caching beyond the papers already cited.

### Cited Findings
- Thinking on vs off in 44 paired hybrid configurations costs **~3.7× suite energy on average**, for a median +4.5 score points; 8/44 pairs lose score. By lineage: Nemotron +20.6 points, GLM +12.0, Qwen −0.7. Truncation at the output cap rises from 3% to 17%. Raising the cap above 32K costs 1.1–6.1× energy — [arXiv:2610.14389](https://arxiv.org/html/2610.14389)
- On B200, problem solving vs chat averages 6,988 vs 717 output tokens and **4,625 J vs 184 J per response (~25×)**. For Qwen3-32B the figures are 2,192 J vs 95 J (23×) — [arXiv:2601.22076](https://arxiv.org/html/2601.22076v2)
- Contrast: AI Energy Score v2 reports reasoning on average ~30× (some models 150–700×) vs reasoning-off. Its gpt-oss-120b run totals are 5.31/6.59/8.50 kWh (low/medium/high) per 1,000 prompts, which I infer to be about 5.3–8.5 Wh/prompt — [Fortune](https://fortune.com/2025/12/05/ai-reasoning-energy-problem-data-centers-30-times-more-power/); [HF leaderboard commit](https://huggingface.co/spaces/AIEnergyScore/Leaderboard/commit/85fc42f31e4cc463669986beefde80c633ce1ccc). The 3.7× (2610.14389) vs 30× (AI Energy Score) gap likely reflects output-cap and concurrency differences; neither source reconciles them.
- On B200, MoE Qwen3-30B-A3B uses 3.56× less J/token than dense Qwen3-32B. Qwen3-235B-A22B uses more than the 32B because it needs more GPUs — [arXiv:2601.22076](https://arxiv.org/html/2601.22076v2)
- MoE offload systems in late 2026 (AdaOffload 2611.10219, MoE-CORE 2610.01950, OLED-MoE 2609.33385) report latency and throughput only, with no energy. AdaOffload's example: full expert residency leaves 5.5 GiB for KV (124K tokens), against 49 GiB (1.1M tokens) with expert offload — [arXiv:2611.10219](https://arxiv.org/pdf/2611.10219); [arXiv:2610.01950](https://arxiv.org/pdf/2610.01950)

### Inferences
- For a reasoning model, the per-call multiplier is (output-token ratio) × (J/token rise from lower batch and longer attended context). Grams-per-token gets the first factor from usage logs. The second factor (~2.1× in ML.ENERGY, 2.0–4.9× late vs early tokens in Yang & Armour) argues for the additive attended-history KV term plus a context-aware batch band.
- The MoE "more GPUs" penalty supports keeping total-parameter memory footprint, not only active parameters, as an input to the batch and parallelism assumption.

### Gaps
- No new 2026 measurement of energy for provider-side prompt caching or KV offload (CPU/SSD tiers) found. CarbonRouter and SIMPLE (already cited) remain the only sources.
- No expert-parallel (wide-EP, e.g. DeepSeek-style) J/token measurement on arXiv found.

## Energy- and carbon-aware routing and cascades

### Takeaway
New routing papers in Sep–Oct 2026 are all operator-side: the routing system controls the hardware, whether geo-distributed datacentres or edge-cloud tiers. Client-side selection among third-party providers remains unstudied. The useful methodological addition is 2610.14571's finding that carbon savings shrink as load rises and depend on how fresh load information is. This aligns with the earlier report's "unobserved load" concern.

### Cited Findings
- **arXiv:2610.14571, "Dissecting the Carbon-SLO Tension in Geo-Distributed LLM Serving" (Topcu, Cim, Ozturk, Kandemir; 10 Oct 2026) [Mod: simulator calibrated with hardware latency/power measurements]:** compares greedy, batch-ILP, iterative-ILP and facility-level MILP schedulers. The MILP cuts carbon by up to 60% vs round-robin at 3% average SLO violation. Savings grow with the spread in carbon intensity across sites and **shrink as load increases**, and SLO attainment depends on how often load updates arrive. The setting is an operator fleet (inferred) — [arXiv](https://arxiv.org/abs/2610.14571)
- **arXiv:2609.13559, "Carbon-Aware Routing for Function Calling in Edge-Cloud LLM Systems":** matches cloud-level accuracy with ~4× lower operational carbon on average (authors' evaluation). Only the abstract snippet was read — [arXiv](https://arxiv.org/abs/2609.13559)
- **arXiv:2609.05565, "Toward Sustainable Distributed LLM Inference: … Energy-, Carbon-, and Cache-Aware llm-d Control Plane":** a synthesis and agenda paper with no new measurements. Only the snippet was read — [arXiv](https://arxiv.org/pdf/2609.05565)
- **Model-selection evaluation evidence:** in 2610.14389, the median dominated configuration uses 2.6–4.8× (up to 27×) the energy of one that scores at least as well. Only 21/82 configurations are on the Pareto front. The paper recommends always reporting score with measured energy under a stated serving regime and output budget — [arXiv:2610.14389](https://arxiv.org/html/2610.14389)
- WattGPU+ evaluates GPU selection as "picks the most energy-efficient option under an ITL constraint", reporting a hit rate (78%) and a constraint-violation rate (0.5%). This is a reusable evaluation template for a feasibility-gated selector — [arXiv:2612.11374](https://arxiv.org/abs/2612.11374)

### Inferences
- The finding that savings shrink with load (2610.14571) implies that a client-side router's apparent grid-difference gains are largest exactly when its load assumption is weakest. That supports keeping abstention on same-hardware comparisons.
- The Pareto-dominance figures (2.6–4.8× median) are larger than typical grid differences between provider regions. This reinforces the earlier report's point that model choice matters more than endpoint choice.
- WattGPU+'s pairing of hit rate and violation rate fits our router audit: report "correct winner" alongside "abstained" and "constraint-violated".

### Gaps
- No paper (arXiv or otherwise) found evaluating client-side carbon-aware selection among third-party API resellers such as OpenRouter. The novelty claim stands as of 2026-12-11.
- Full text of 2609.13559 was not read, so its baseline and carbon accounting boundary are unverified.

## Critiques and replication of commonly cited per-prompt numbers

### Takeaway
No independent replication of Google's 0.24 Wh median Gemini prompt or OpenAI's 0.34 Wh ChatGPT average found. The one new academic critique (2611.31960) argues typical-query figures understate aggregate demand ~3.4× because of heavy-tailed request sizes. It does not dispute the figures as medians. Epoch's independent ~0.3 Wh GPT-4o estimate remains the main consistency check.

### Cited Findings
- **arXiv:2611.31960 [Mod]:** using a single typical-query figure × query count underestimates institutional electricity by ~3.4× (present) and ~15× (2030). The top 10% of requests account for more than half of energy. A secondary summary reports a modelled median of 0.297 Wh and a mean near 0.8 Wh, and places 0.34 Wh within the central range. **These per-query values were not visible on the abstract page and are unverified** — [arXiv](https://arxiv.org/abs/2611.31960); [arXiv PDF](https://arxiv.org/pdf/2611.31960)
- Google's figure has not been independently verified (by Google's own statement) and covers text prompts only. The narrower active-accelerator-only boundary gives 0.10 Wh. The market-based CO₂e of 0.03 g would be about 0.09 g location-based — [MIT Technology Review](https://www.technologyreview.com/2025/08/21/1122288/google.gemini.ai.energy/); [Towards Data Science](https://towardsdatascience.com/is-googles-reveal-of-geminis-impact-progress-or-greenwashing/); [arXiv:2508.15734](https://arxiv.org/html/2508.15734v1)
- Gemini's figure is a median and ChatGPT's an average, so direct comparison misleads; OpenAI published no methodology for 0.34 Wh — [Towards Data Science](https://towardsdatascience.com/lets-analyze-openais-claims-about-chatgpt-energy-use/); [IEEE Spectrum](https://spectrum.ieee.org/ai-energy-use)
- The 2.6–4.8× median dominance gap and the 33× spread in Wh per correct AIME answer (2610.14389) show how much a single per-prompt figure hides across models and tasks — [arXiv:2610.14389](https://arxiv.org/html/2610.14389)

### Inferences
- When grams-per-token compares its per-call estimates with 0.24 or 0.34 Wh, it should compare medians to medians, put boundaries on the same basis (0.10 Wh accelerator-only vs 0.24 Wh comprehensive), and state that these are point-in-time, text-only, provider-reported figures.

### Gaps
- No replication failure or independent measurement contradicting either figure found. Both remain unverifiable from outside.
