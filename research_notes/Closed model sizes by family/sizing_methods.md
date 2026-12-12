# Methods for estimating closed-LLM size from outside, and how reliable each is (as of 12 Dec 2026)

Labels: **[measured]** = measured by the source; **[inferred]** = model-based estimate with a stated calibration; **[speculative]** = a guess without a reproducible method; **[derived here]** = my own arithmetic or fit for these notes (method stated so it can be checked).

Builds on, and does not repeat in full:
- `research_notes/Narrowing closed model emission ranges/peer_methods_for_closed_models.md` (EcoLogits, CLEER, Jegham, Greenpixie, Watershed)
- `research_notes/Narrowing closed model emission ranges/observable_bounds_and_aggregation.md` (speed roofline bound, price/margin bound, IPCC aggregation)
- `research_notes/Recent arXiv approaches to learn from/closed_model_size.md` (IKP, Nikolić, NightVision tables)

New in this pass:
- an OpenRouter price-vs-size fit on 48 open-weight models (§4)
- the current state of logprob access
- evidence that throughput varies across hosts of the same weights
- Epoch's speed-and-price method in its own words
- CLEER's proxy tables
- a worked combination recipe

---

## 1. Knowledge-probe / factual-recall capacity estimates

### Takeaway
There are two 2026 preprints and one critique.
- **IKP** (Li, arXiv:2604.24827 v2) estimates **total** parameters. Its leave-one-out **90% prediction interval is a factor of about 3.2× either way** on 93 open models. It is weak for MoE active parameters (R² 0.41) and for refusal-heavy models.
- **Nikolić** (arXiv:2605.29223) gives only **lower bounds**. They held for 100% of the open models tested, but sit 14–89% below the true size for MoE.

Neither paper is peer-reviewed. IKP v1 had a scoring bug that inflated closed-model estimates about 6×. Use probes for total parameters only, pooled across a family's versions, and never as a single-model point.

### Cited Findings
- **IKP v2 calibration** [inferred]:
  - 1,400 factual probes (1,311 after cleaning), fit as accuracy = 0.159·log10(N) + β on 93 open-weight models from 19 vendors (135M–1.6T).
  - R² = 0.910 overall and 0.855–0.875 for dense models. For MoE, R² is 0.67 with total parameters and **0.41 with active parameters**.
  - Leave-one-out: median error 1.48×; 72% of models within 2× and 86% within 3×; **90% PI factor 3.20×**.
  - Above about 1T there are only two calibration anchors, so intervals there are understated.

  — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **IKP known-size checks** [inferred]: gpt-oss-120b reads about 0.9× its true size, gemma-3-27b about 0.9×, and gemma-2-27b 0.5×. GLM "over-knows" by about 3×. DeepSeek V4 Pro non-thinking reads about 10× low — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **IKP closed-model outputs (v2, Table 2) are non-monotone within a family**: Claude Opus 4.6 (think) about 1.6T, Opus 4.7 (think) about 738B, Opus 4.8 about 236B. Point estimates for GPT-5.5 are about 4.7T (90% PI 1.5–15.1T) and for Claude Fable 5 about 3.5T (1.1–11.2T) — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **v1 bug**: the code floored scores while the text said it did not. v1's 9.7T for GPT-5.5 became about 1.5T once corrected, and about 8–25% of the hard probes were ambiguous. The critics judged the idea "largely sound but overstated" — [LessWrong critique (archived)](https://gwern.net/doc/www/www.greaterwrong.com/ccc4495905f1cc2c878606a1ec05bf7bddd9a8b3.html). A search summary says the IKP author's own LessWrong post concedes the method "cannot reliably estimate" closed-model parameter counts. This was a search snippet only and not read — [LessWrong](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/)
- **Nikolić memorization bounds** [inferred lower bound] — [arXiv:2605.29223 v2](https://arxiv.org/html/2605.29223v2):
  - Method: next-word accuracy on 37 public-domain texts, reduced by PCA to a latent z, with θ̂ = 41.18·e^(0.62z). The reported bound is 0.5·θ̂.
  - On 19 dense open models: R² = 0.95 (leave-one-out 0.94), and 100% of fits within 2×.
  - On 16 open MoE models the bound held in every case, but its tightness ranged from 11% to 86% of true total size. Examples: DeepSeek V3.1 405/670B; MiMo-v2-pro 111/1000B.
  - Closed-model bounds: claude-opus-4.6 433B; sonnet-4.6 405B (possibly capped); haiku-4.5 49B; gemini-3-flash-preview 405B; gpt-5.4 111B; gpt-5.4-mini 12B; gpt-5.4-nano 2B.
- **The two methods disagree by about 10× on some small models.** IKP v1 put a GPT mini at about 137B against Nikolić's 12B bound — [arXiv:2605.29223 v2](https://arxiv.org/html/2605.29223v2)

### Inferences
- An honest single-model total-size interval from probes is **at least about 3× either way (about 10× wide at 90%)**. It is wider above 1T and for safety-tuned models.
- Biases that matter for a family table:
  - Refusal-heavy and post-trained models read low.
  - "Over-knowing" families such as GLM read high.
  - Reasoning modes shift readings by up to about 10× (DeepSeek V4 Pro non-thinking).

  So pool across versions within a family (median or random-effects), and treat Nikolić as a floor, not a midpoint.
- Probes say almost nothing about **active** parameters (R² 0.41). Active needs another signal.

### Gaps
- No IKP v2 estimates for Haiku, Gemini Flash or GPT mini and nano models. Gemini 3.x Pro is excluded because it is a landmark.
- Neither paper has been independently replicated. No coverage test exists on held-out open models released after either paper.

---

## 2. API-based extraction of hidden dimension (Carlini 2024, Finlayson 2024, NightVision 2026)

### Takeaway
Logit-matrix extraction gave **exact hidden widths** in 2024: OpenAI ada 1,024 and babbage 2,048 published, plus gpt-3.5-turbo's width, recovered but withheld (about 4,096 per Finlayson). Providers then removed the access it needs. OpenAI reasoning models (o1 onward, the GPT-5.x line) return no logprobs and accept no logit_bias, and Anthropic has never exposed logprobs.

The 2026 restrictive-API successor, NightVision, has about 23% error on width and about 53% on parameter count, and only on open models. **For current closed families this route is effectively closed.** Even an exact width maps to a parameter count only within an order of magnitude for MoE.

### Cited Findings
- **Carlini et al.**, "Stealing Part of a Production Language Model" (arXiv:2403.06634; ICML 2024 best paper) [measured]:
  - Extracted the full embedding projection matrix of OpenAI ada and babbage for under $20, confirming widths of 1,024 and 2,048.
  - Recovered gpt-3.5-turbo's exact width without publishing it, and estimated the full matrix would cost under $2,000.
  - The attack is 10× cheaper with both logit_bias and logprobs. Recommended mitigations: forbid combining logit_bias with logprobs, rate-limit, or add noise.

  — [arXiv](https://arxiv.org/abs/2403.06634)
- **Finlayson et al.** (arXiv:2403.09539): the softmax bottleneck exposes the output-layer rank from logprobs, giving gpt-3.5-turbo an embedding size of about 4,096 [inferred] — [arXiv v3](https://arxiv.org/html/2403.09539v3)
- **Follow-on work:**
  - A 2026 preprint (arXiv:2606.06854) refines extraction one layer deeper: logits lie on an ellipsoid because of the final norm. Search snippet only — [arXiv:2606.06854](https://arxiv.org/html/2606.06854)
  - Structured logit-perturbation defences against rank extraction have been proposed (Boyle and Hajiaghayi; venue and date unverified) — [OpenReview PDF](https://openreview.net/pdf/558a18a7185c4cfcabc49d8d834b238e01a5d674.pdf)
- **Current access (community reports, not official docs):**
  - "Logprobs have not been available for any 'reasoning' models … since o1-preview". gpt-5-chat also omits them.
  - GPT-5.2 returns `unsupported_parameter` when logprobs are requested.
  - The Vercel AI SDK strips `logit_bias`, `logprobs` and `top_logprobs` for reasoning models.

  — [OpenAI forum](https://community.openai.com/t/logprobs-deprecated-for-gpt-5-models/1355427); [OpenAI forum, GPT-5.2](https://community.openai.com/t/gpt-5-2-logprobs-support-removed/1378114); [vercel/ai #10932](https://github.com/vercel/ai/issues/10932)
- **NightVision** (Ellis et al., CMU, arXiv:2607.01313, 1 Jul 2026) [inferred, open models only]:
  - Works from sampled tokens plus time to first token (TTFT), without logprobs.
  - On 32 open models: width error about 23% (about 9% on MoE, exact for 4/32); depth and parameter-count error about 53% above 3B parameters.
  - Cost is about 10^11–10^12 tokens per target. Not tested on MoE timing or on any GPT, Claude or Gemini model.

  — [arXiv](https://arxiv.org/html/2607.01313v1)

### Inferences
- **What a width implies** [derived here]: in a dense transformer, P ≈ 12·L·d². At d = 4,096 that is about 6–13B for L = 32–64. Width alone therefore gives an order-of-magnitude dense size only with an assumed depth.
  - For MoE, P_total ≈ L·d²·(4 + 3·E·k_ff), where E is the expert count and k_ff the expert FFN ratio. Neither is observable, so width constrains **attention and shared-parameter scale**, not total or active.
  - Example: DeepSeek V3 has d = 7,168 and 671B total, while a dense model at d = 7,168 and similar depth is about 50–70B.
- Practically, extraction is a **consistency check only for families that still return logprobs** (some non-reasoning OpenAI chat models and some Gemini endpoints). It cannot fill a per-family table for Claude or GPT-5.x.

### Gaps
- I found no official OpenAI or Google page that lists the current logprob and logit_bias support matrix. The status above rests on community reports.
- I found no published hidden width for any model released after 2024.

---

## 3. Speed-based inference (decode tok/s vs active parameters)

### Takeaway
Speed gives only an **upper bound on active bytes per token**, and only after assuming the serving parallel width, which runs from 8 GPUs to NVL72 or TPU pods. **I found no published fit that inverts observed tokens/s into active parameters on open models with a validation error.**

The same weights stream at roughly 1.7× (fastest vs median host) to about 10× (fastest vs slowest host) different speeds across providers, so serving choices swamp size. Speed is useful as:
- a rejection rule (configurations too large to reach the observed speed on plausible hardware);
- a conditioning variable for energy (CLEER picks the batch from the speed curve).

It is not a size estimator.

### Cited Findings
- **Epoch's method, in its own words** (Ege Erdil, "Frontier language models have become much smaller", 13 Dec 2024) [speculative/inferred]:
  - Inputs are per-user output speed and list price, run through "theoretical models of inference economics", with "an opportunity cost of $3 per hour for using an H200". No formulas are shown.
  - GPT-4o, at 100–150 tok/s and $10/M output, is estimated at about 1/8 of GPT-4, roughly 200B total, which "could easily be off by a factor of 2".
  - Claude 3.5 Sonnet, at about 60 tok/s and $15/M, is put at "around 400 billion parameters" after allowing for markups, with no range.

  — [Epoch Gradient Updates](https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller)
- **Epoch's GPT-5 "~100B active" guess** rests on "price, speed, and prevailing industry trends", with no written method [speculative] — [Epoch, 13 Oct 2025](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)
- **Spread across hosts of the same weights:**
  - Kimi K3 is quoted at about 422 tok/s on the fastest host against about 42 on Moonshot's own API, citing Artificial Analysis. This is secondary and not verified on Artificial Analysis — [Taskade wiki](https://www.taskade.com/wiki/ai/tokens-per-second)
  - The fastest DeepSeek V4.1 Flash endpoint runs at 1.7× the median (287 vs 166 tok/s) — [i10x Speed Index, Dec 2026](https://i10x.ai/news/ai-model-speed-index-december-2026-fastest-providers-uptime)
  - The AI Ping measurement study (Li et al., QingCheng.AI, arXiv:2605.02821, May 2026; Q4 2025 data) finds "listed prices are more anchored than latency, throughput…". Routing across providers raised DeepSeek-V3.2 average throughput by about 90% over the official API — [arXiv:2605.02821](https://arxiv.org/pdf/2605.02821)
- **Throughput tracks active parameters only qualitatively:**
  - On 8×MI325X, Llama-3.1-405B (dense) and DeepSeek V3.2 (37B active) reached similar peak text throughput (15,944 vs 15,343 tok/s).
  - The paper reports no fitted relation and warns that quantisation, tensor parallelism and kernel choices confound comparisons.

  — [arXiv:2603.10031](https://arxiv.org/html/2603.10031v1)
- **Roofline bound** (from earlier notes): active_max ≈ N·BW·MBU / (speed·bytes per parameter). At 50 tok/s, FP8 and MBU 0.7, this gives ≤375B active on 8×H100, about 900B on 8×B200 and about 8T on NVL72. It gives no lower bound — [kipply](https://kipp.ly/transformer-inference-arithmetic/); `observable_bounds_and_aggregation.md` §A1
- **Greenpixie** rejects sampled configurations under 20 tok/s decode — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- OpenRouter's public endpoints API returned `throughput_last_30m: null` for every open model queried on 12 Dec 2026, so I could not fit speed against size from it [measured, negative] — [OpenRouter endpoints API](https://openrouter.ai/api/v1/models/deepseek/deepseek-v3.2/endpoints)

### Inferences
- A speed-only active estimate should carry **at least about 3–10× uncertainty** from host and batch variation alone, judging by the same-weights spreads above. That is before adding hardware, speculative decoding (2–3× tokens per step) and MTP.
- Where speed helps:
  1. **Within a provider over time.** A new version served at about 2× the speed of its predecessor on the same fleet suggests smaller active parameters or a new fleet, which is at least a relative signal.
  2. **Fast tiers.** These reveal batch sensitivity.
  3. **As CLEER uses it.** Measure open proxies' power-vs-throughput curves and read the energy at the closed model's observed speed. This skips size inversion altogether.

### Gaps
- No published regression of Artificial Analysis or OpenRouter output tok/s on active parameters for open models, with or without validation error.
- No disclosed serving parallelism (tensor/expert-parallel width) for any closed model.

---

## 4. Price-based inference: does price per token track active parameters?

### Takeaway
On OpenRouter's third-party hosting of 48 open-weight models (12 Dec 2026), the median output price tracks **total** parameters (log-log r = 0.81, R² 0.65) much better than **active** parameters (r = 0.49, R² 0.24). Once total is in the model, active adds nothing (coefficient 0.02).

Inverting price gives total within **5.1×** and active within **4.6×** at the 90% leave-one-out level, about 1.8× median. Closed first-party prices also embed unknown margins: closed models are priced about 6× open on average, and Anthropic's reported gross margin is about 85%. So **absolute price-to-size mapping is unreliable for closed models**. Price ratios within one provider are the usable signal, and on open data a price ratio implies a larger total-size ratio (price ∝ total^0.52).

### Cited Findings
- **OpenRouter fit** [derived here]:
  - Inputs: per-endpoint output prices from `https://openrouter.ai/api/v1/models/{id}/endpoints`, pulled 12 Dec 2026, with the median across paid endpoints (1–20 per model). Total and active sizes come from model cards (not re-verified this session).
  - The 48 models cover DeepSeek V3.x/R1, Qwen3/3.5 families, gpt-oss-20b/120b, Llama 3.x/4, Kimi K2.5, GLM-4.5/4.6/4.7/5, Mistral Large 3/Small/Ministral/Nemo, Gemma 2/3/4 and Hermes-4-405B. 27 are MoE.
  - Results (log10):
    - price ~ active: slope 0.49, R² 0.24, Pearson r 0.49 (Spearman 0.51).
    - price ~ total: slope 0.52, R² 0.65, r 0.81.
    - price ~ active + total: active coefficient 0.02, total 0.51, R² 0.65.
  - Within subsets: MoE only, r is 0.62 with active and 0.73 with total; dense only, r = 0.73.
  - Leave-one-out prediction of size from price:
    - active: median factor 1.75×, 90th-percentile factor **4.6×**.
    - total: median 1.8×, 90th percentile **5.1×**.
  - Illustration: models with 31–41B active range from **$0.34/M (Gemma 4 31B dense) to $2.75/M (Kimi K2.5, 1T total)**, an 8× spread at equal active size.
- **Hosted prices are "anchored"** and vary less than latency or throughput across hosts — [arXiv:2605.02821](https://arxiv.org/pdf/2605.02821)
- **Closed vs open price gap:** "closed models at average 6x the price of open models" (SSRN 5767103, search snippet; not read) — [SSRN PDF](https://www.astrid-online.it/static/upload/ssrn/ssrn-5767103.pdf). OpenRouter's State of AI 2026 says closed models take "nearly three-quarters of every dollar" on the platform — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- **Margins:** Anthropic's 9M-2026 cost of revenue is about 14.5% of revenue (secondary tabulation of the S-1/A). Epoch puts OpenAI's GPT-5-era inference gross margin at about 30% (90% CI 25–45%). See `observable_bounds_and_aggregation.md` §A2 — [wolf.financial](https://wolf.financial/blog/anthropic-gross-margin); [Epoch](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)
- **Peers using price:**
  - EcoLogits sizes GPT-4-Turbo from its price ratio to GPT-4 (880B) — [EcoLogits](https://ecologits.ai/latest/methodology/proprietary_models/)
  - Epoch adjusts for "significant API markups" by hand — [Epoch](https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller)
  - CLEER **excludes pricing** from size estimation "because [it reflects] margins" — [CLEER Tech Report](https://reports.sustainableaigroup.com/CLEER-Tech-Report)
  - Greenpixie uses price only as a plausibility flag — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)

### Inferences
- Third-party hosts price on **memory footprint**, meaning GPUs per replica, which scales with total parameters. That is why total, not active, predicts price. Two consequences for a carbon estimator:
  - Price is a better proxy for **total** (replica size, idle and embodied share) than for **active** (marginal decode FLOPs).
  - Bucketing closed models by price and then assigning active parameters is the weakest link.
- **Within-provider ratios** [derived here]: on the open data, inverse-regression slope 1.25 means a 5× price ratio implies about 7.5× in total parameters. Example: Opus vs Haiku at $25 vs $5 output. A naive 1:1 reading (5×) understates it.
  - This assumes closed providers price like open hosts, which is untested.
  - Product positioning (Fable or Pro tiers priced for value) breaks it. Treat it as a soft prior with at least 5× uncertainty.
- Absolute mapping for closed models would need a markup factor of about 1.5–7× (Anthropic about 85% vs OpenAI about 30% gross margin, against open hosts near cost). That uncertainty alone matches the fit's own 90% error.

### Gaps
- Sizes for newer 2026 open models (DeepSeek V4, Kimi K3, Qwen 3.7/3.8, GLM-5.x, MiniMax M3) were not included because I could not verify their cards this session. Adding them would test whether the fit holds at frontier scale.
- No published study of this correlation was found. The fit above is a single-day snapshot of one marketplace.

---

## 5. Capability scaling (benchmark score vs compute or size) as a size signal

### Takeaway
Capability is a size signal only after conditioning on **release date**, because about 6× less compute is needed each year for the same capability. CLEER is the only peer that operationalises it:
- 5-nearest-neighbour regression on Artificial Analysis Omniscience accuracy (r = 0.87 with active parameters), context window and launch date;
- about 85% leave-one-out coverage of donors' true sizes within the 5-proxy range.

Epoch imputes **training compute**, not parameters, from benchmark curves. Converting compute to parameters needs a tokens-per-parameter assumption that spans 20 to several hundred, so a further 5–10×.

### Cited Findings
- **CLEER Stage 1** [inferred]:
  - Closed-model active and total size come from distance-weighted 5-NN on AA Omniscience accuracy (r = 0.87 with active parameters), context window and launch date.
  - Pricing and reasoning-sensitive benchmarks are excluded.
  - Leave-one-out: about 85% of donors' true sizes fall within the 5-proxy range.

  — [CLEER Tech Report](https://reports.sustainableaigroup.com/CLEER-Tech-Report)
- **CLEER's public CSV publishes the proxies and weights per closed model, not the implied sizes** (release CLEER-Text-0926, fetched 12 Dec 2026) — [cleer-dashboard-data.csv](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/cleer-dashboard-data.csv):

  | Closed model | Proxies (weights) |
  |---|---|
  | Claude Fable 5 | Kimi K3 0.635, DeepSeek V4 Pro 0.135, Kimi K2.6 0.103, DeepSeek V3 0324 0.065, MiMo-V2.5-Pro 0.061 |
  | Claude Opus 5, GPT-5.5, GPT-5.6 Sol | Kimi K3 0.567, DeepSeek V4 Pro 0.185, Kimi K2.6 0.121, DeepSeek V3 0324 0.066, MiMo-V2.5-Pro 0.061 |
  | Claude Opus 4.x, GPT-5, GPT-5.1–5.4 | DeepSeek V4 Pro 0.51–0.77, Kimi K2.6, Kimi K3, DeepSeek V3 0324, MiMo |
  | Claude Sonnet 4.6 / 5 | DeepSeek V4 Flash 0.61 / 0.59, Kimi K2.6, DeepSeek V3 0324, Qwen3.5 397B |
  | Claude Sonnet 4.5 | GLM-4.7 0.337, Qwen3 235B 0.329, Qwen3.5 397B, GLM-5.2, MiMo |
  | GPT-5.6 Terra | Kimi K2.6 0.586, DeepSeek V4 Pro 0.166, … |
  | GPT-5.6 Luna; GPT-5.4 mini | DeepSeek V4 Flash 0.80; 0.39 |
  | GPT-5 mini; GPT-5.4 nano | gpt-oss-120b 0.52; 0.88 |
  | Claude Haiku 4.5; GPT-5 nano | Qwen3 30B-A3B about 0.3, gpt-oss-20b about 0.3, Qwen3-Next-80B, Gemma 4 26B-A4B, gpt-oss-120b |
  | Gemini (all) | no proxies (TPU calibration path) |

  Note that **identical proxy sets are reused across versions** (Opus 5 = GPT-5.5 = GPT-5.6 Sol). The method resolves tiers, not versions.
- **Epoch's compute imputation:** "fit a curve that best matches the benchmark scores of each model as a function of their training compute, using sigmoid functions … then impute … training compute from the [scores]", which can be improved by aggregating benchmarks — [Epoch estimation docs](https://epoch.ai/data/ai-models-documentation/estimation)
- **Algorithmic progress:** "each year, we need around six times less training compute to reach the same capability" — [Epoch Capabilities Index](https://epoch.ai/blog/capabilities-index). Since January 2026, the best open models have trailed closed frontier models by about four months on ECI — [Epoch data insight](https://epoch.ai/data-insights/open-closed-eci-gap)
- The ECI itself (a benchmark-stitching latent model over about 40 benchmarks and about 200 models) does not use compute — [Rosetta Stone, arXiv:2512.00193](https://arxiv.org/html/2512.00193v1)

### Inferences
- Because open models trail closed ones by only about 4 months, nearest-open-neighbour by capability (CLEER-style) is well posed in 2026: there are open donors at nearly every capability level. It implicitly assumes closed labs are no more parameter-efficient than open labs, which is unverified and biased toward overestimating if closed labs are more efficient.
- IKP is the knowledge-specific version of capability scaling and carries the same date confound. Knowledge capacity is less sensitive to algorithmic progress than reasoning benchmarks, which is why both CLEER and IKP use knowledge-type measures.
- Implied CLEER sizes for a family table can be reconstructed as the weight-averaged log size of the proxies. That needs verified sizes for Kimi K3, DeepSeek V4 Pro/Flash and MiMo-V2.5-Pro, which I did not verify here.

### Gaps
- CLEER does not publish its Stage 1 size outputs or the leave-one-out error per model, only 85% range coverage.
- No study reports a capability→parameter prediction interval conditioned on date for 2026 models.

---

## 6. How peer carbon tools assign sizes to closed models

### Takeaway
Only **EcoLogits** publishes a per-model numeric size table for closed models: hand-set total, with active at 10–30% of total, from "leaked data, evaluation benchmarks, and pricing". The other peers handle size differently:
- **CLEER** publishes proxy models and weights per closed model, not sizes.
- **Greenpixie** bins by model name with log-uniform sampling.
- **Jegham** fixes every flagship in a ">70B, 8 GPUs" class.
- **Epoch** gives ad hoc point guesses.
- **AI Energy Score** and **ML.ENERGY** measure only models they can run, or closed models a developer submits voluntarily.

### Cited Findings
- **EcoLogits** (models.json, repo pushed 2026-12-07): every closed entry is flagged `model-arch-not-released` — [EcoLogits models.json](https://github.com/mlco2/ecologits/blob/main/ecologits/data/models.json); [method](https://ecologits.ai/latest/methodology/proprietary_models/)
  - Claude Opus 4.5–5.5: 670B total, 67–200B active.
  - Claude Sonnet 5/5.5: 293B total, 29–88B active.
  - Claude Haiku 4.5/5.5: dense 10–35B.
  - GPT-5/5.1: 300B total, 30–90B active.
  - GPT-5.5: 900B total, 90–300B active.
  - GPT-5.6 Sol / Terra / Luna: 900B / 450B / 180B total.
  - gpt-5-mini: dense 25–70B. gpt-5-nano: dense 5–18.5B.
  - Gemini 2.5 Pro: 2T total. Gemini 3.1 Pro: 1.2T total. Gemini 3.5 Flash: 900B total.
- **CLEER**: 5 weighted open proxies per closed model (table in §5); Gemini goes through TPU calibration — [CLEER data](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/cleer-dashboard-data.csv)
- **Greenpixie**: name-based bins (Haiku small, Sonnet medium, Opus large, Fable very large; Luna small, Terra medium, Sol large), with P(dense) of 80/60/20/0/0% and log-uniform active and total within each bin. Numeric bin edges are not published — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- **Jegham et al.**: all flagships are "Large >70B" on 8 GPUs, minis "Medium 40–70B" on 4 — [arXiv:2505.09598 v6](https://arxiv.org/html/2505.09598v6)
- **AI Energy Score**: open models are tested automatically. Closed models are rated only if the developer runs the benchmark in a Docker container and submits logs (Salesforce was the first). Stars are relative quintiles, recalibrated at each update — [Hugging Face blog](https://huggingface.co/blog/sasha/announcing-ai-energy-score); [Salesforce](https://www.salesforce.com/news/stories/ai-energy-score/). I found no 2026 sign that it rates GPT, Claude or Gemini.
- **Epoch**: point guesses with ad hoc error (GPT-4o about 200B "off by a factor of 2"; Claude 3.5 Sonnet about 400B; GPT-5 about 100B active). Epoch says closed-model parameter counts are "rather uncertain" — [Epoch 2024](https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller); [Epoch 2025](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)
- **Downstream reuse**: Berget, green-ai and tokstat reuse EcoLogits' closed-model sizes — [Berget](https://github.com/berget-ai/co2-calculator/blob/main/METHODOLOGY.md); [green-ai](https://github.com/georgiostsokas/green-ai/blob/main/docs/METHODOLOGY.md)

### Inferences
- **EcoLogits vs the probe evidence** [derived here]:
  - EcoLogits' Sonnet 5 total of 293B sits **below** Nikolić's Sonnet 4.6 floor of 405B and IKP's Sonnet 5 point of 584B.
  - EcoLogits' Haiku dense 10–35B sits below Nikolić's Haiku 4.5 floor of 49B.
  - EcoLogits' GPT-5 at 300B is above Nikolić's GPT-5.4 floor of 111B and below IKP's GPT-5 point of about 2T (90% PI 614B–6.3T).

  So the only public per-family table already **conflicts with lower bounds** for two Anthropic families.
- **Name-based families** (Greenpixie, CLEER proxy reuse) are the norm. A per-family table keyed by name, not price, matches peer practice.

### Gaps
- Scope3's and Climatiq's current closed-model sizing was not re-checked. Earlier project notes cover Scope3's price-on-size regression.
- ML.ENERGY covers open models only (not re-verified in this pass).

---

## 7. Best practice for combining independent estimates into a single bracket

### Takeaway
Work in **log-parameter space**:
1. Apply **hard bounds** first: the memorization floor on total, and the speed ceiling on active under an assumed maximum parallel width.
2. Combine soft estimates by **precision weighting of log estimates**: IKP or capability-kNN for total; price ratio within the provider; Epoch-style point guesses.
3. Widen for correlated method bias.
4. Pool across versions within a family.

With IKP (90% factor 3.2×) and price-to-total (90% 5.1×) as independent inputs, the combined 90% factor is about **2.6×**. If their errors are fully correlated, it stays about 3.2×. Report both, following IPCC's independence-vs-full-correlation bounding.

### Cited Findings
- **Bounding cases**: IPCC GPG §6.5.6 recommends "bounding or sensitivity cases (e.g. one case assuming independence and another case assuming complete positive correlation)". Monte Carlo (Approach 2) is preferred when uncertainties are large (>30% per EPA; >60% invalidates first-order propagation per the GHG Protocol) — [IPCC GPG Ch. 6](https://www.ipcc.ch/site/assets/uploads/2018/03/6_Uncertainty-1.pdf); [EPA Annex 7](https://www.epa.gov/system/files/documents/2023-04/US-GHG-Inventory-2023-Annex-7-Uncertainty.pdf); [GHG Protocol](https://ghgprotocol.org/sites/default/files/2023-03/ghg-uncertainty.pdf)
- **Lognormal (geometric SD) representation** for 95% intervals is the GHG Protocol's quantitative-guidance convention — [GHG Protocol Quantitative Uncertainty Guidance](https://ghgprotocol.org/sites/default/files/Quantitative%20Uncertainty%20Guidance.pdf)
- **Existing combination moves in the literature:**
  - Truncating IKP intervals at Nikolić floors (earlier notes; e.g. Sonnet 4.6 [240B–2.5T] → [405B–2.5T]) — `closed_model_size.md`
  - Nikolić itself reports the max of two bounds — [arXiv:2605.29223](https://arxiv.org/html/2605.29223v2)
  - CLEER combines capability, context and date in one kNN instead of combining separate estimates — [CLEER](https://reports.sustainableaigroup.com/CLEER-Tech-Report)
  - Greenpixie combines a name prior with a speed rejection rule and a price flag — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- **Measured interval coverage in the field is below nominal**: GreenPassport's 90% intervals achieved 84% — [arXiv:2609.06784](https://arxiv.org/abs/2609.06784)

### Inferences
**Recipe per family** [derived here]:
1. **Convert each method's 90% factor F to σ = log10(F)/1.645:**

   | Method (90% factor F) | σ (log10) |
   |---|---|
   | IKP (3.2×) | 0.31 |
   | Price→total, open fit (5.1×), plus markup uncertainty | ≥0.43 |
   | Price→active (4.6×) | 0.40 |
   | CLEER kNN (85% coverage of a 5-proxy range; about 3×) | ~0.3 |
   | Epoch guess ("factor of 2", treated as 1σ) | ~0.3 |

2. **Total parameters:**
   - Precision-weighted mean of the log estimates, using IKP pooled across the family's versions, CLEER-implied, and price-ratio-anchored.
   - Combined σ = (Σ 1/σᵢ²)^-½. For IKP plus price: (1/0.31² + 1/0.43²)^-½ ≈ 0.25, i.e. **90% factor ≈ 2.6×**.
   - Under full correlation, the band stays at the best single method (about 3.2×). Report the wider one as "high", following IPCC bounding.
   - Then **truncate at the Nikolić floor** (hard) and at any credible public ceiling.
3. **Active parameters:**
   - There is no direct estimator better than about 4–5× at 90%.
   - Use active = total × activation fraction, with the fraction drawn from the open-MoE empirical distribution. From the 27 open MoE models in §4: 3–6% (DeepSeek 5.5%, Kimi 3%, GLM-5 5.4%, Qwen3.5-397B 4.3%) to about 15% (Llama-4 Scout, GLM-4.5-Air 11%). EcoLogits' 10–30% sits above every modern open frontier MoE in this set.
   - Cap the draw with the speed roofline at the observed tok/s (under a stated maximum parallel width).
   - Cross-check against within-provider price ratios.
4. **Low/mid/high** = P5 / P50 / P95 of the resulting lognormal (or the Monte Carlo draws). Keep the envelope (all methods at extremes) as a secondary worst case.
5. **Family pooling:** where several versions have IKP readings (Opus 4.5 → 4.8: 892B, 1.6T, 738B, 236B), use the family median and treat version-to-version scatter as noise unless price or speed changed. This stops refusal artefacts (Opus 4.8 at 236B) driving one version's footprint.
6. **Shared method bias:** all Anthropic families sized with the same IKP or price mapping share its bias. In the Monte Carlo, draw a per-method bias factor once per draw and apply it to every family that uses that method, so footprint totals across families are not falsely narrowed.

Sanity check: applying the activation-fraction prior to EcoLogits' Opus total (670B) gives about 20–40B active. Applying it to IKP-pooled Opus (about 0.9–1.6T) gives about 30–90B. Both are at or below the project's current flagship active band (30–200B).

### Gaps
- No empirical estimate of the error correlation between IKP, capability-kNN and price methods exists. All three plausibly load on "how capable or premium the model is", so the independence case is likely optimistic.
- No closed-model size has been disclosed against which any combined bracket could be validated. Validation is possible only by leave-one-out on open models, which do not share closed labs' post-training, refusal or pricing behaviour.
