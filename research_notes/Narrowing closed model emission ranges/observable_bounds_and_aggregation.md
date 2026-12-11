# Observable bounds on closed-model per-token energy, and aggregating uncertain per-call estimates

Date: 2026-12-11. Labels: **[measured]** = directly measured by the source; **[modelled]** = computed by the source from a model or assumptions; **[speculative]** = rumour, guess or podcast back-of-envelope; **[derived here]** = my own arithmetic on cited numbers (formula shown so it can be checked). This builds on `research_notes/Recent arXiv approaches to learn from/` (accounting_and_communication.md §1, closed_model_size.md, newest_energy_and_routing.md) and does not repeat what is already there, apart from short cross-references.

## (A1) Roofline-style bounds on active parameters and energy from observed decode speed

### Takeaway
Observed per-stream decode speed gives only an **upper** bound on active bytes per token, and only once the serving parallel width is assumed. That width is unknown and ranges from 8 GPUs (HGX) to 72 (NVL72) or more, so the bound runs from about 0.2T to about 8T active params at 50 tok/s and is too loose to narrow a flagship tier. Speed gives **no lower bound** on size or energy. Per-token energy then hinges on batch size, which speed does not reveal. Treat speed as a rejection rule (Greenpixie's <20 tok/s cut), not as a narrowing tool.

### Cited Findings
- **Forward roofline (kipply, "Transformer Inference Arithmetic") [modelled]:** at small batch, decode time per token ≈ 2·P bytes / (N · memory bandwidth). That is, every parameter is streamed once per step, at 2 bytes in 16-bit, split across N accelerators. On A100 the compute/bandwidth ratio is 312e12 / 1.5e12 ≈ **208** (≈231 at 90% bandwidth). Below ~208 tokens per batch, decode is memory-bound. Worked examples: 13B on 1 A100 predicted 16.8 ms/token vs **22.0 ms measured**; 13B on 2 GPUs predicted 8.4 ms (+~1 ms comms) vs **13.5 ms measured**; Gopher 260B on 16 GPUs ≈ 22 ms/token — [kipply](https://kipp.ly/transformer-inference-arithmetic/)
  - The measured/predicted gap (1.3–1.6×) is a ready empirical estimate of memory-bandwidth utilisation (MBU ≈ 0.6–0.75) for converting bandwidth to speed [derived here].
- **The balance point on current GPUs (Reiner Pope on Dwarkesh, 29 Apr 2026) [speculative/back-of-envelope]:** the FLOPs:bandwidth ratio is "somewhere around 300" with FP4 accounting. For an MoE, the "batch size needs to be bigger than approximately 300 times sparsity". DeepSeek (37B active of ~700B, sparsity 8) gives ~2,000 concurrent sequences, and practitioners go "maybe double or triple" that. One weight-refresh cycle takes about 20 ms per HBM pass (Rubin: 288 GB / 20 TB/s ≈ 15 ms). Fast modes are priced "6x" for "2.5x the speed", which he attributes mainly to smaller batch — [Dwarkesh Podcast](https://www.dwarkesh.com/p/reiner-pope)
- **No published inverse method found.** I found no paper or blog that inverts a closed model's observed tokens/s into active parameters with a stated interval. Epoch's GPT-5 "~100B active" guess rests on "price, speed, and prevailing industry trends" without a written method (see closed_model_size.md). Practitioner calculators use speed ≈ (bandwidth × MBU) / (active params × bytes/param) and warn that batching, speculative decoding, KV reads and kernel overhead shift observed speed — [AppScale calculator](https://appscale.blog/en/tools/llm-throughput-calculator); [DEV: MoE tokens/s](https://dev.to/alexfank/estimating-tokenss-for-mixture-of-experts-models-active-parameters-plus-a-routing-term-1oni)
- **Observed speeds for current closed flagships (Artificial Analysis, snapshot dates vary) [measured, API-side]:** Claude Opus 5 at 51 tok/s (xhigh) and 57 tok/s (medium); GPT-5.6 Sol at 54 tok/s (non-reasoning), 64 (medium) and 73 (max); Gemini 3.1 Pro Preview at 108 tok/s on one page and 132 in a leaderboard column of unclear meaning. Effort settings and dates are not matched across these figures — [AA Opus 5 vs GPT-5.6 Sol](https://artificialanalysis.ai/models/releases/comparisons/claude-opus-5-vs-gpt-5-6-sol); [AA GPT-5.6 Sol vs Gemini 3.1 Pro](https://artificialanalysis.ai/models/comparisons/gpt-5-6-sol-medium-vs-gemini-3-1-pro-preview)
- **Epoch latency study (Sep 2026) [measured]:** GPT-5.6 Terra and Sol show quadratic TTFT growth with context, while Claude Sonnet 5 and Opus 5 stay near-linear. This was surfaced via search and the report itself was not read — [Epoch latest](https://www.epoch.ai/blog)

### Inferences
- **Worked upper bound [derived here]:** active_params_max ≈ N · BW · MBU / (s · bytes_per_param). With s = 50 tok/s, MBU = 0.7 and FP8 (1 byte/param):
  - 8×H100 (3.35 TB/s each): ≤ **375B** active.
  - 8×B200 (8 TB/s): ≤ **~900B** active.
  - 72-GPU NVL72 domain at 8 TB/s: ≤ **~8T** active.
  - Doubling s to 100 tok/s halves each figure (8×H100 → ~190B).
  - Speculative decoding (typically 2–3 accepted tokens per step) multiplies every bound by that acceptance factor.
  - The constraint is therefore real only if one is willing to assume HGX-8-class serving, which is no longer safe for Blackwell/TPU/Trainium fleets. Assuming 8×H100, the bound (~190–375B active) does sit above Epoch's ~100B guess and inside the project's flagship tier (30–200B active), so it does not cut the tier either.
- **Why there is no lower bound:** a small model served at a large batch, or behind a busy queue, is also slow. Low observed speed is compatible with any size; only high speed constrains.
- **Energy per token from speed needs batch:** E/token ≈ (N · P_gpu · t_step) / B. Observed s fixes t_step (≈1/s, divided by the speculative acceptance factor), but B is unobserved and moves E by 3–5× (ML.ENERGY) to ~32× (earlier report). The more useful observable is interactivity-matched throughput: published **tok/s/MW at a given tok/s/user** (InferenceX, below) folds batch and parallelism into one measured curve. Reading off the open-model curve at the closed model's observed per-user speed is a better speed-based method than a roofline over unknown N and B.
- **Fast-mode pricing is a second observable:** if a provider's fast tier costs ~6× for ~2.5× speed (Pope's framing), the implied cost per token rises about 6× at lower batch. That is a rough empirical batch-sensitivity factor for energy as well.

### Gaps
- No published active-parameter inversion with an interval for any closed model; no confirmed TP/EP width for any closed model's serving.
- Bandwidth for TPU v7 (Ironwood) and Trainium 3 was not re-verified in this pass; use figures already in `research_notes/TPU energy and embodied data/` and `AI chip energy and embodied data/`.
- The Epoch long-context latency report was found via search only and not read.

## (A2) Price- and margin-based upper bounds on energy per token

### Takeaway
Anthropic's S-1/A makes a price bound computable for the first time: customer-serving cost of revenue was **14.5% of revenue** (9M to Sep 2026). Combined with an energy share of serving cost of about 8–9% (derived from InferenceX), the bound is ~15 J/output-token at a $25/M price. That is ~10–50× above measured large-MoE values, so it is useless for flagships. It becomes binding for cheap models (~0.6 J/token at $1/M). Keep it as a one-sided plausibility flag, as Greenpixie does, and apply it per model by price.

### Cited Findings
- **Anthropic S-1/A (Amendment No. 3, filed 17 Nov 2026), Note 8, as tabulated by a secondary source [reported financials; margins computed by the source]:** revenue / cost of revenue was:
  - 2023: $41M / $26M.
  - 2024: $386M / $752M (≈ −94.8%).
  - 2025: $4,585M / $2,773M (39.5%).
  - 9M 2025: $2,545M / $1,796M (29.4%).
  - **9M 2026: $33,242M / $4,812M (85.5% implied gross margin)**, unaudited.

  Cost of revenue includes "substantially all compute and infrastructure for customer-serving workloads" plus some personnel and overhead. It **excludes** R&D/internal compute ($19,240M, 9M 2026), **channel-partner fees** (in S&M, up $4.8B) and **free-access compute** (in S&M). Total compute and infrastructure expense was $18,808M (57% of revenue) in 9M 2026, against 172% in 9M 2025 — [wolf.financial](https://wolf.financial/blog/anthropic-gross-margin)
  - Other secondary readings: ~85% for H1 2026 ($2.38B / $16.29B); one analyst who loads channel fees and free-tier compute into COGS gets ~65%. Yahoo notes the S-1 warns the margin "won't last" because compute is contracted 12–18 months ahead — [search summary of S-1 coverage](https://finance.yahoo.com/technology/ai/articles/anthropics-gross-margin-rocketed-85-110500052.html); [DEV: "Serving $1 of Claude now costs 14.5 cents"](https://dev.to/tokely/anthropics-s-1-serving-1-of-claude-now-costs-145-cents-so-where-does-the-money-go-60o). I did not open the S-1 itself.
- **OpenAI (Epoch AI, "Can AI companies become profitable?", 28 Jan 2026, updated 6 Mar 2026) [modelled]:** for the GPT-5 bundle (7 Aug–11 Dec 2025), revenue was ~$6B against ~$4B of inference compute (paid and free users), a **~30% gross margin (90% CI 25–45%)**. Full-year 2025: ~$13.1B revenue at a reported 33% gross margin on inference, implying ~$8.8B inference spend. 2024: ~40% — [Epoch AI](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)
  - A conflicting press figure, The Information via SaaStr, gives an OpenAI "compute margin" of ~70% by Oct 2025, up from ~35% in Jan 2024. The definition differs, likely paid accounts only — [SaaStr](https://www.saastr.com/have-ai-gross-margins-really-turned-the-corner-the-real-math-behind-openais-70-compute-margin/)
- **InferenceX (SemiAnalysis), DeepSeek R1, FP8, 8k in / 1k out, "interpolated from real benchmark data" [measured-derived]:**

  | tok/s/user | GB200 NVL72 $/M tok | GB200 NVL72 tok/s/MW | H200 $/M tok | H200 tok/s/MW |
  |---|---|---|---|---|
  | 65 | $0.085 | 3,238,968 | $0.32 | 772,633 |
  | 99 | $0.11 | 2,544,727 | $0.48 | 519,628 |
  | 133 | $0.18 | 1,572,785 | $0.69 | 356,982 |

  The page does not state the date or the power basis. Earlier notes record SemiAnalysis's basis as "all-in provisioned" power — [InferenceX GB200 vs H200](https://inferencex.semianalysis.com/compare/deepseek-r1-gb200-vs-h200)
- **Greenpixie (arXiv:2609.33965)** flags, but does not reject, draws whose implied energy cost exceeds the API price. It does not state the electricity rate (see closed_model_size.md) — [arXiv](https://arxiv.org/html/2609.33965v1)

### Inferences
- **Energy share of serving cost [derived here]:** J/token = 10⁶ / (tok/s/MW). At 65 tok/s/user this gives GB200 **0.31 J/token** and H200 **1.29 J/token**. At an assumed $0.08/kWh, electricity per M tokens is $0.0069 (GB200) and $0.029 (H200), i.e. **~8% and ~9%** of InferenceX's $/M tok. The $0.08/kWh rate is my assumption; InferenceX's own rate is unknown.
- **Price bound formula [derived here]:** E_max (J/token) = price ($/token) × COGS share × energy share of COGS / electricity price ($/J). With COGS share 0.145 (Anthropic 9M 2026), energy share 0.09 and $0.08/kWh:
  - $25/M → ~14.7 J/token.
  - $15/M → ~8.8 J/token.
  - $5/M → ~2.9 J/token.
  - $1/M → ~0.59 J/token.
  - $0.40/M → ~0.24 J/token.
- **Caveats that loosen the bound:**
  - Revenue is blended (input and cached tokens, subscriptions), so the realised revenue per output token is below list price.
  - Free-tier and channel costs sit outside COGS.
  - The 85% margin may be temporary.
  - Using OpenAI's ~30–33% margin (COGS share ~0.7) instead of 0.145 raises every bound ~4.8×.
- **Caveat that tightens it:** COGS already contains idle and overprovisioned capacity, so the bound is on *all-in* energy including idle. That matches what the project wants to bound.
- **Practical use:** for flagships the bound (≥9–15 J/token, or ~4.8× that on OpenAI margins) sits far above any plausible value (0.3–2 J/token from open-MoE measurements). For budget models at ≤$1/M, it can cut the upper tail of a size prior. Implement it as a per-model cap on the energy draw, or as a flag rather than a rejection, given the margin uncertainty.

### Gaps
- No primary disclosure of cost per GPU-hour, electricity rate or energy share inside provider COGS. The 8–9% energy share rests on InferenceX's unstated rate and power basis.
- The S-1 was read only through secondary tabulations.
- No provider reports revenue per output token.

## (A3) Measured energy per token for the largest open MoE models (bracketing a closed frontier model)

### Takeaway
The best current brackets come from SemiAnalysis InferenceX for DeepSeek R1 (671B total / 37B active, FP8) at interactivities matching closed flagships' observed 50–130 tok/s: **≈0.31–0.64 J/token on GB200 NVL72 and ≈1.3–2.8 J/token on H200** (provisioned power, derived here). ML.ENERGY gives ~0.4 J/token GPU-only for Qwen3-235B-A22B on 4×B200 at large batch. No published absolute J/token was found for Kimi K2, GLM-5 or Qwen3.5-397B.

### Cited Findings
- **InferenceX DeepSeek R1** (table above). The J/token below are derived as 10⁶ / (tok/s/MW) [derived here]:
  - GB200 NVL72: **0.31 / 0.39 / 0.64 J/token** at 65 / 99 / 133 tok/s/user.
  - H200: **1.29 / 1.92 / 2.80 J/token** at the same interactivities.
  - Concurrency (GB200 / H200): ~975 / ~155 at 65 tok/s/user, falling to ~242 / ~4 at 133.
  - The page warns that disaggregated configs compute Joules per prefill or decode chip and are "not an apples-to-apples comparison" with aggregated configs — [InferenceX](https://inferencex.semianalysis.com/compare/deepseek-r1-gb200-vs-h200)
- **ML.ENERGY "Where Do the Joules Go?" (arXiv:2601.22076v2) [measured, GPU energy only via Zeus]:**
  - Qwen3-235B-A22B-Thinking FP8 on **4×B200** reaches **~0.4 J/token** at its minimum-energy point (problem solving, large batch).
  - DeepSeek-R1 on 8×B200 and DeepSeek-V3.1 appear only in normalised figures, with no absolute J/token in the text.
  - B200 cuts J/token by up to 82% vs H100 at matched latency for Qwen3-235B.
  - Qwen3-Coder-480B-A35B FP8 used more energy than BF16 at every batch.
  - Other numbers are in newest_energy_and_routing.md: Qwen3-32B on B200 at 0.151–0.312 J/token, and 4,625 J vs 184 J per response for problem solving vs chat — [arXiv](https://arxiv.org/html/2601.22076v2)
- **EcoLogits' open-model fit [modelled]:** f_E = α·e^(β·B)·P_active + γ, with α = 1.17e-6, β = −1.12e-2, γ = 4.05e-5, and B fixed at 64. It gives per-GPU Wh per output token, with P_active in billions — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)

### Inferences
- **A closed flagship decoding at 50–70 tok/s is in the same interactivity band** as InferenceX's 65 tok/s/user column. If it has 1–5× DeepSeek's active params, a plausible all-in decode range is **~0.3–1.5 J/token on Blackwell rack-scale** and **~1.3–6 J/token on H200-class**. This assumes roughly linear scaling with active params and is [speculative]: at large-batch MoE serving, weight reads scale with total params divided by batch, and compute with active params.
- The ~4× GB200-vs-H200 gap at fixed interactivity is larger than the hardware-generation gap ML.ENERGY reports on single nodes (median −35%). Rack-scale NVLink and wide expert parallelism, not the chip alone, drive it. So the hardware-mix prior matters as much as the size prior.
- Fleet mix is the key shared parameter. A provider-level hardware prior (Hopper / Blackwell / TPU / Trainium shares) would narrow ranges more than any speed inversion.

### Gaps
- No absolute measured J/token for Kimi K2, GLM-5, Qwen3.5-397B, or for DeepSeek on TPU/Trainium/MI355X.
- InferenceX's date and power basis are not shown on the page read.
- ML.ENERGY's DeepSeek-R1 absolute values would need the PDF tables or the leaderboard.

## (B1) How to aggregate ~66k uncertain per-call estimates into one total range

### Takeaway
Inventory guidance treats this exactly. Use error propagation (Approach/Tier 1) only for independent, roughly normal inputs with <~30–60% uncertainty; otherwise use Monte Carlo (Approach/Tier 2) with explicit correlation, and report the 95% interval (2.5–97.5 percentiles). IPCC GPG explicitly endorses "bounding or sensitivity cases (e.g. one case assuming independence and another assuming complete positive correlation)". For grams-per-token, per-call noise vanishes over 66k calls (1/√N ≈ 0.4%), so the total width comes entirely from **shared** parameters. The real over-widening in the current sum-of-extremes comes from pinning *several independent shared parameters* at their extremes at once (e.g. 243× vs ~12× for five ×3 factors), not from the per-call errors.

### Cited Findings
- **IPCC Good Practice Guidance (2000), Ch. 6 [guidance]:**
  - Rule A (addition): "the standard deviation of the sum will be the square root of the sum of the squares of the standard deviations… (this rule is exact for uncorrelated variables)". U_total = √Σ(U_i·x_i)² / |Σx_i|, with U defined as "half the 95% confidence interval divided by the total".
  - Tier 1 uses the error propagation equations. Tier 2 uses Monte Carlo, which "can combine uncertainties with any probability distribution, range, and correlation structure".
  - §6.5.5: dependencies "will matter only if the dependencies exist between two inputs to which the uncertainty in the inventory is sensitive and if the dependencies are sufficiently strong".
  - §6.5.6 methods: "(i) modelling the dependence explicitly; (ii) stratifying or aggregating the source categories to minimise the effect of the dependencies; (iii) … restricted pairing… (v) considering bounding or sensitivity cases (e.g. one case assuming independence and another case assuming complete positive correlation)".
  - §6.5.8: the CDF gives "the median, 95 percent confidence interval, or any other percentile".
  - On the UK inventory, Tier 2 gave an asymmetric 95% CI of **−7% / +20%** around the mean, against **±20%** from Tier 1.

  — [IPCC GPG Ch. 6](https://www.ipcc.ch/site/assets/uploads/2018/03/6_Uncertainty-1.pdf)
- **IPCC 2006 / 2019 Refinement Vol. 1 Ch. 3 [guidance, partially seen]:**
  - Same Approach 1 (propagation) / Approach 2 (Monte Carlo) split.
  - 2006 notes that "as the uncertainty in the total inventory becomes larger, the error propagation approach systematically underestimates the uncertainty unless the model is purely additive".
  - When the same emission factor is used across years and treated as fully correlated, "the percent error introduced by it is equal in both years".
  - The 2019 Refinement adds a section on "large and asymmetric uncertainties" in Approach 1. Its full text could not be downloaded (bot-blocked).

  — [IPCC 2006 V1 Ch3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/1_Volume1/V1_3_Ch3_Uncertainties.pdf); [2019R V1 Ch3](https://www.ipcc-nggip.iges.or.jp/public/2019rf/pdf/1_Volume1/19R_V1_Ch03_Uncertainties.pdf)
- **US EPA GHG Inventory Annex 7:** "the Approach 2 method is preferred if (i) the uncertainty associated with the input variables is large (i.e., >30 percent)" — [EPA Annex 7 (2023)](https://www.epa.gov/system/files/documents/2023-04/US-GHG-Inventory-2023-Annex-7-Uncertainty.pdf)
- **GHG Protocol uncertainty guidance (tool docs) [guidance]:**
  - First-order propagation needs four assumptions: errors "normally distributed", "no biases in the estimator", parameters "uncorrelated (i.e. all parameters are fully independent)" and "Individual uncertainties in each parameter must be less than 60% of the mean".
  - "for individual uncertainties greater than 60% the sum of squares procedure is not valid".
  - Monte Carlo "allows uncertainties with any probability distribution, range, and correlation structure to be combined".
  - "The IPCC suggests a confidence level of 95%".

  — [GHG Protocol uncertainty guidance](https://ghgprotocol.org/sites/default/files/2023-03/ghg-uncertainty.pdf)
- **GHG Protocol "Quantitative Uncertainty Guidance" [guidance]:**
  - Uses geometric SDs (lognormal), with total uncertainty "expressed as a 95% confidence interval".
  - Warns that if the independent-inputs equation "is applied to inputs that are correlated… the uncertainty results will be overestimated… this is more favorable than underestimation".
  - Note: this holds for *negative* or ratio-type correlation. For positively correlated *summed* terms, independence *under*states the sum's uncertainty, as IPCC Rule A implies. The statement should not be generalised.

  — [GHG Protocol Quantitative Uncertainty Guidance](https://ghgprotocol.org/sites/default/files/Quantitative%20Uncertainty%20Guidance.pdf)
- **Peer LLM tools (from earlier notes):**
  - GreenPassport (arXiv:2609.06784) keeps public-data inputs as interval *sets*, uses 50,000 joint samples for sensitivity, and requires non-overlap (sup < inf) for "robust lower-carbon" claims. It specifies no cross-request correlation structure.
  - Greenpixie reports median, IQR and P1–P99, and propagates training uplift as systematic.
  - SULLEE (arXiv:2611.31960) reports P05–P95, with the top 10% of requests carrying >50% of energy.

  — [GreenPassport](https://arxiv.org/abs/2609.06784); [Greenpixie](https://arxiv.org/html/2609.33965v1); [SULLEE](https://arxiv.org/abs/2611.31960)

### Inferences
- **Arithmetic of the 66k-call total [derived here]:**
  - Independent per-call noise with coefficient of variation c contributes ≈ c/√N to the total's relative SD. That is about 0.4% of c at N = 66,000, so it is negligible.
  - Fully shared parameters (one model's size, the provider's hardware mix and PUE, one region's grid factor) do not average out. The total's relative range equals that parameter's own range.
  - So "sum of per-call lows/highs" is **not** wrong for a single shared parameter. It is wrong when several *mutually independent* shared parameters are all set to their extremes together.
- **Size of that effect [derived here, lognormal]:** for k independent shared factors, each with a P5–P95 ratio r:
  - k = 5, r = 3: the product of extremes is 3⁵ = **243×**, while the P5–P95 of the product is **~11.7×**.
  - k = 3, r = 3: 27× vs 6.7×.
  - k = 4, r = 2: 16× vs 4.0×.
  - k = 2, r = 10: 100× vs 26×.

  This is where the narrowing comes from.
- **Recommended structure (consistent with IPCC §6.5.6):**
  1. Classify parameters: per-call (batch occupancy draw, output-length effects); per-model (total/active size, dense/MoE); per-provider (hardware mix, PUE, utilisation); per-region (grid factor); global (embodied lifetime, electricity-to-carbon method).
  2. Monte Carlo with K ≈ 10⁴ draws. Draw each shared parameter once per draw and apply it to every call it covers. Draw per-call parameters independently (or skip them and use their means, since they barely matter at N = 66k).
  3. Treat models from the same provider and size-estimation method as **partially correlated**, because a method bias (e.g. a price-to-size mapping) hits all of them. Either add a shared "method bias" factor or report both cases.
  4. Report the **mean** total (the correct estimator of a sum; Garland & Heneghan's tail finding) with **P5–P95** (or 2.5–97.5 to match IPCC/GHG Protocol 95%). Report the median separately if the distribution is skewed.
  5. Report the current all-extremes sum as a labelled "envelope (all shared parameters at extremes)".
  6. Following IPCC (v), also show the "independent shared parameters" and "fully correlated shared parameters" cases as bounding sensitivity.
- **P5–P95 vs min–max:** min–max of a Monte Carlo with unbounded (lognormal) inputs depends on K and is not a stable statistic. With bounded inputs (uniform, log-uniform) it reproduces the envelope only if every extreme coincides. Use P5–P95 (or P2.5–P97.5) as the headline, and keep the envelope as a secondary worst case.
- **Approach 1 is inappropriate here:** the per-factor uncertainties far exceed the 30% (EPA) and 60% (GHG Protocol) validity thresholds, and the model is multiplicative. Use lognormal propagation (sum of log-variances) as a fast analytic check, and Monte Carlo as the reported method.
- **Comparisons ("switch model X→Y saves Z")** should be computed as paired differences within each draw, so that shared region/PUE factors cancel. This repeats an inference from accounting_and_communication.md.

### Gaps
- The full text of IPCC 2006/2019 Vol. 1 Ch. 3 could not be retrieved (403/HTML block), so the 2019 wording on large or asymmetric Approach 1 uncertainties is not quoted. The UNFCCC 2025 uncertainty webinar PDF was also blocked (403).
- No LLM-footprint paper specifies a cross-request correlation structure. The shared/per-call split above is my synthesis of inventory guidance.
- No empirical data exists on how correlated size-estimation errors are across models from one provider.

## (B2) Tools that present a central estimate with an interval for LLM footprints, and how wide

### Takeaway
Few tools publish real credible intervals. EcoLogits propagates min–max ranges, with a fixed 3× active-param spread for closed MoE models. Greenpixie and SULLEE publish Monte Carlo percentiles. Jegham's ±SD covers only latency jitter. Published intervals run from a few percent (Jegham) through ~3× (EcoLogits params; IKP 90% size intervals) to ~15× (SULLEE P05–P95).

### Cited Findings
- **EcoLogits [modelled]:** closed-model total params are a single estimate per model. Active params for MoE are set at "an activation ratio between 10% and 30%", so max/min = 3×. Examples:
  - GPT-4: ~1.8T total, 176B–528B active.
  - Claude 3 Opus: ~2T, 200B–600B.
  - GPT-4-Turbo: 880B, 88B–264B ("pricing").

  The methodology page does not say whether ranges are combined as min/max or by Monte Carlo. The API exposes a `range_value` type, which suggests min/max interval arithmetic, but this is unconfirmed.

  — [EcoLogits proprietary models](https://ecologits.ai/latest/methodology/proprietary_models/)
- **EcoLogits PUE ranges:** Anthropic and HF Hub 1.09–1.14; OpenAI/Azure 1.20 (point); WUE 0.13–0.99 — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- **SULLEE (arXiv:2611.31960) [modelled]:** an Australian university at 17.3 MWh mean with **P05–P95 3.1–47.1 MWh** (≈15× ratio) in 2026, and 287.4 MWh (41.5–830.7) in 2030 — [arXiv](https://arxiv.org/abs/2611.31960) (from accounting_and_communication.md)
- **Jegham et al. (arXiv:2505.09598) [modelled]:** Claude 3.7 Sonnet at 0.950 ± 0.040 Wh for short prompts (~±4%), from copula Monte Carlo over latency only — [arXiv v6](https://arxiv.org/html/2505.09598v6) (from closed_model_size.md)
- **Epoch GPT-5 gross margin [modelled]:** 30%, 90% CI 25–45%. Not a footprint figure, but an example of an economic estimate with a stated interval — [Epoch](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)
- **GreenPassport [modelled]:** coverage of its 90%-nominal intervals was 84% actual (from accounting_and_communication.md) — [arXiv:2609.06784](https://arxiv.org/abs/2609.06784)

### Inferences
- A grams-per-token total reported as mean with P5–P95 spanning roughly 5–15× would sit within peer practice (SULLEE ~15×). A much narrower band would need a justification such as a provider disclosure anchor. A wider band (e.g. the 243×-style envelope) would be out of line with peers and inventory practice if presented as the headline.
- EcoLogits' fixed 3× active-param spread is narrower than the project's flagship tier (30–200B active, ~6.7×). It rests on a single total-param guess, so it understates size uncertainty, not overstates it.

### Gaps
- The EcoLogits propagation method (min/max vs sampling) was not confirmed from its docs.
- No published coverage test exists for any closed-model footprint tool apart from GreenPassport's.
