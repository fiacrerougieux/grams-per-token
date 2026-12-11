# Inferring the size and serving footprint of closed LLMs from black-box signals (2024–2026)

Scope note: this file covers what is new relative to `reports/Related work flaws and improvements.md`, which already covers Scope3's price-on-size regression and Greenpixie's (arXiv:2609.33965) price plausibility check. Labels used throughout: **[measured]** = a figure the provider or the authors measured directly; **[inferred]** = a model-based estimate with a stated calibration; **[speculative]** = a best guess without a reproducible method.

Context for the project: today, closed models are put into tiers by list output price (flagship at $20/M output tokens or more, mid at $5/M or more). Each tier has low, mid and high (total, active) parameter pairs. For example, the flagship tier runs from 600B total / 30B active to 3000B total / 200B active.

## Methods to estimate parameter count, active parameters or hidden dimension from API access

### Takeaway
Since 2024 there are four families of black-box size estimators:
- **Logit or embedding-matrix extraction**, which gives an exact hidden dimension but needs logprob or logit-bias access that the labs have since restricted.
- **Logprob plus timing attacks (NightVision)**, which work under restrictive APIs. They have about 50% parameter error, have only been tested on open models, and cost 10^11–10^12 tokens per target.
- **Knowledge-capacity regression (IKP)**, which estimates *total* parameters within about 3× (90% interval) on open models.
- **Popular-text memorization (Nikolić)**, which gives *conservative lower bounds* only.

None of them estimates *active* parameters for closed MoE models. Active parameters are still inferred only from price and speed reasoning (Epoch), with no published method or interval.

### Cited Findings
**Logit and embedding extraction (2024 baseline)**
- Carlini et al., "Stealing Part of a Production Language Model", arXiv:2403.06634 (ICML 2024 best paper):
  - For under $20 of queries, the attack extracted the full embedding projection matrix of OpenAI ada and babbage and confirmed hidden dimensions of 1024 and 2048 **[measured, exact]**.
  - For gpt-3.5-turbo, it recovered the exact hidden dimension (not published), and the authors estimated that recovering the full matrix would cost under $2,000 — [arXiv](https://arxiv.org/abs/2403.06634); [MSR summary](https://www.microsoft.com/en-us/research/?p=1109907)
- Finlayson et al., "Logits of API-Protected LLMs Leak Proprietary Information", arXiv:2403.09539, estimated gpt-3.5-turbo's embedding size at about 4,096 **[inferred]** — [arXiv PDF](https://arxiv.org/pdf/2403.09539v1)

**NightVision: logprobs plus time to first token (TTFT) under restrictive APIs**
- Paper: Ellis, Chaudhari, Wang, Barnes, Fanti and Moura (CMU / PSC), arXiv:2607.01313, 1 Jul 2026 — [arXiv](https://arxiv.org/html/2607.01313v1)
- Method:
  - **Hidden dimension d.** Repeated single-token sampling at temperature 2 with "common-set prompting" builds a shared-token submatrix. A spectral change-point detector then estimates d, snapped to a 128-unit grid.
  - **Depth L.** End-to-end TTFT is modelled as ≈ β·L·ℓ²·d + α, with β and α fitted on reference open models. Solving with the estimated d gives L.
  - **Parameter count P.** P comes from a LLaMA-style formula.
- Accuracy, on 32 open models only:
  - d: about 23% mean relative error (about 9% on MoE models). d was recovered exactly for 4 of 32 models.
  - L and P: about 53% mean relative error for models of 3B parameters or more. Section 5.1 reports about 40% for d, 25% for L and 65% for P on a different subset. The paper is internally inconsistent here.
- Cost: about 10^11–10^12 tokens per target, which is 12–190× Carlini's attack.
- Limits:
  - It assumes a prefill-dominated regime and a calibrated serving stack, and was not tested across varied serving environments.
  - Timing and P estimates were **not tested on MoE deployments**.
  - **No results are reported for GPT, Claude or Gemini.**
  - Status: **[inferred, open models only]**.

**Incompressible Knowledge Probes (IKP): factual capacity regression**
- Paper: Bojie Li, arXiv:2604.24827 v2 — [arXiv v2](https://arxiv.org/html/2604.24827v2)
- Probe set: 1,400 factual probes in 7 difficulty tiers (1,311 after cleaning).
- Regression:
  - OLS fit: accuracy = α·log10(N) + β, slope 0.159 per decade.
  - Calibrated on 93 open-weight models (135M–1.6T parameters) from 19 vendors.
  - Fit: R² = 0.910 overall and 0.855–0.875 for dense models only. For MoE, R² = 0.67 using total parameters and **0.41 using active parameters**.
- Leave-one-out accuracy:
  - Median error 1.48×.
  - 72% of models within 2× and 86% within 3×.
  - 90% prediction-interval factor **3.20×**.
- Scope limits:
  - It estimates **total** parameters, on the argument that knowledge is stored across all experts. It gives no active-parameter estimate for closed models.
  - Estimates above about 1T rest on only two calibration anchors.
  - Safety-tuned models that refuse more are read as smaller, so their estimates are lower bounds.
  - Status: **[inferred]**.
- Weaknesses found in open-model checks (same paper, later sections):
  - GLM "over-knows" for its size by about 3×.
  - DeepSeek V4 Pro's non-thinking variant reads about 10× low.
  - gemma-2-27b reads 0.5× its true size, while gemma-3-27b and gpt-oss-120b read about 0.9× — [arXiv v2](https://arxiv.org/html/2604.24827v2)
- Version 1 had a scoring bug. A LessWrong critique (Sturb and LawrenceC, 1 May 2026) found that the code floored scores while the text said it did not:
  - v1's 9.7T for GPT-5.5 became about 1.5T once corrected.
  - The critique also found that about 8% of hard Wikidata probes and about 25% of hard researcher probes were ambiguous.
  - It called the core idea "largely sound but overstated", with open-model R² of 0.78–0.92.
  - v2 removes the penalty (λ = 0) — [LessWrong critique, archived](https://gwern.net/doc/www/www.greaterwrong.com/ccc4495905f1cc2c878606a1ec05bf7bddd9a8b3.html); [IKP v2](https://arxiv.org/html/2604.24827v2)

**Popular-text memorization: lower bounds**
- Paper: Ivica Nikolić (NUS), arXiv:2605.29223 v2 — [arXiv](https://arxiv.org/html/2605.29223v2)
- Method:
  - Measures next-word accuracy on 37 public-domain texts at prefixes of 4–24 tokens, giving a 444-dimensional profile per model.
  - PCA reduces the profile to a latent z, mapped to size by θ̂ = 41.18·e^(0.62z). The reported bound is 0.5·θ̂.
  - It is combined with a pairwise sign-permutation test (α = 0.05), and the larger of the two bounds is reported.
- Calibration on 19 dense open models: R² = 0.95, leave-one-out R² = 0.94, 100% of predictions within 2×.
- MoE: the bound held for all 16 open MoE models, but tightness varies widely:
  - WizardLM-2 8x22B: 151B of 176B (86%)
  - DeepSeek V3.1: 405B of 670B (60%)
  - MiMo-v2-pro: 111B of 1000B (11%)
- Status: **[inferred lower bound]**.

**Price and speed reasoning (Epoch)**
- Epoch's "best guess" is that GPT-5 has about 100B active parameters, a "mid-sized" frontier model comparable to Grok 2 (115B active), GPT-4o and Claude Sonnet. The guess is based on "price, speed, and prevailing industry trends".
- Epoch gives no range and no total-parameter figure. Status: **[speculative]** — [Epoch, 13 Oct 2025](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)

**Throughput as a proxy for active parameters**
- On open models, active parameters track decode throughput better than total parameters, because decode is memory-bandwidth-bound. This was shown on an AMD MI325X benchmark, not as a closed-model inference method — [arXiv:2603.10031](https://arxiv.org/html/2603.10031v1)

### Inferences
- The only signal that maps cleanly to **active** parameters is decode speed, and it is confounded by hardware, batch size, speculative decoding and quantisation. Knowledge and memorization probes map to **total** parameters, which drives memory footprint and GPU count per replica.
- The project needs both numbers, so the natural split is:
  - Take **total** parameters from IKP and memorization bounds.
  - Take **active** parameters from price and speed reasoning, with a wide band.
- Hidden-dimension attacks (Carlini, NightVision) give d precisely but say little about depth or MoE width. They are useful only as a consistency check.
- NightVision's TTFT model assumes the attacker knows the serving stack. On production APIs, routing, queueing and prefix caching would dominate TTFT, so its parameter estimates should not be expected to carry over.

### Gaps
- I found no published method with a validated error band for estimating **active** parameters of a closed MoE model.
- I did not find an arXiv paper that inverts OpenRouter or Artificial Analysis output tokens/s into active parameters with stated uncertainty. Epoch's method is not written up in detail.
- I did not re-verify Finlayson's derived parameter-count claim beyond the 4,096 embedding size.

## Published numeric estimates for current frontier closed models and their uncertainty

### Takeaway
Two 2026 black-box methods bracket closed-model **total** size, and their combined evidence spans over an order of magnitude:
- **IKP point estimates:** about 0.6–5T for flagships, with 90% intervals reaching from about 0.2T up to about 17T.
- **Memorization lower bounds:** about 100–430B for flagships, and as low as 2–12B for nano and mini tiers.

Estimates are noisy across versions; for example, the Claude Opus 4.6 → 4.7 → 4.8 estimates fall from 1.6T to 236B, likely because of refusals rather than real shrinkage. **No published estimate of active parameters exists for any named Claude or Gemini model.**

### Cited Findings
**IKP v2 (arXiv:2604.24827), Table 2: open-model-equivalent total parameters with 90% prediction interval [inferred]** — [arXiv v2](https://arxiv.org/html/2604.24827v2)

| Model | IKP accuracy | Point estimate | 90% interval |
|---|---|---|---|
| GPT-5.5 Pro (think) | 83.4% | ~5.3T | 1.7–17.1T |
| GPT-5.5 | 82.6% | ~4.7T | 1.5–15.1T |
| Claude Fable 5 | 80.5% | ~3.5T | 1.1–11.2T |
| Gemini 2.5 Pro | 79.5% | ~3.0T | 943B–9.6T |
| GPT-5 (think) | 76.5% | ~2.0T | 614B–6.3T |
| Grok-4 | 76.6% | ~2.0T | 619B–6.3T |
| Claude Opus 4.6 (think) | 75.1% | ~1.6T | 503B–5.1T |
| GPT-5.4 | 72.3% | ~1.1T | 334B–3.4T |
| Claude Opus 4.5 | 71.1% | ~892B | 279B–2.9T |
| Claude Sonnet 4.6 (think) | 70.0% | ~766B | 240B–2.5T |
| Claude Opus 4.7 (think) | 69.8% | ~738B | 231B–2.4T |
| GPT-5.1 | 68.7% | ~634B | 198B–2.0T |
| Claude Sonnet 5 | 68.2% | ~584B | 183B–1.9T |
| Claude Opus 4.8 | 61.9% | ~236B | 74B–753B |

- Refitting on MoE models only (using total parameters) moves the top models up by about 18%:
  - GPT-5.5: 4.7T → 5.5T
  - Claude Fable 5: 3.5T → 4.0T
  - Gemini 2.5 Pro: 3.0T → 3.4T
  - GPT-4.1: about 2.2T → 2.4T
  - Claude Opus 4.7: about 538B → 515B. This row conflicts with Table 2's 738B, probably because one is the "think" variant and the other is not.
  - Source: [IKP v2, Table 13](https://arxiv.org/html/2604.24827v2)
- IKP v2 gives no size for Haiku, Gemini Flash or GPT mini and nano models (their rows show "–"). The Gemini 3.x family is excluded because Gemini 3.1 Pro is a calibration landmark.
  - A search snippet attributed "Claude Haiku 4.5 ~65B [22B–194B]" and "Claude Opus 4.6 ~5.3T [1.8–15.6T]" to the paper. These appear to be **superseded v1 figures** and should not be used — [arXiv v1](https://arxiv.org/html/2604.24827v1)
- IKP v2 says the Haiku line "systematically read[s] smaller than [its] underlying weights" — [IKP v2](https://arxiv.org/html/2604.24827v2)
- The LessWrong correction of IKP v1 gives GPT-5.5 about 1.5T and Claude Opus 4.7 about 1.1T. The critics say even these "still reflect methodological problems" and that the error bars widen substantially **[inferred]** — [critique](https://gwern.net/doc/www/www.greaterwrong.com/ccc4495905f1cc2c878606a1ec05bf7bddd9a8b3.html)

**Nikolić memorization lower bounds (arXiv:2605.29223 v2), in B parameters [inferred lower bound]** — [arXiv](https://arxiv.org/html/2605.29223v2)

| Provider | Models (lower bound) |
|---|---|
| Anthropic | claude-opus-4.6 433; claude-sonnet-4.6 405; claude-sonnet-4 405; claude-haiku-4.5 49; claude-3.5-haiku 35 |
| Google | gemini-3-flash-preview 405; gemini-3.1-flash-lite 124; gemini-2.5-flash 104; gemini-2.5-flash-lite 27 |
| OpenAI | gpt-5.3-chat 217; gpt-5.4 111; gpt-4.1 111; gpt-4o 111; gpt-5.4-mini 12; gpt-4.1-mini 12; gpt-4.1-nano 3; gpt-5.4-nano 2 |

- The Sonnet bounds may be capped at 405B because no larger dense open baseline exists for the pairwise test. The author reads OpenAI flagships as staying "near 110B" while Anthropic and Google grew.
- The paper notes an order-of-magnitude disagreement with IKP: IKP v1 estimated a GPT mini at 137B against this paper's 12B bound. The two papers also disagree on whether Haiku 3.5 → 4.5 got bigger. Nikolić attributes the disagreement to IKP's refusal penalty.

**Other estimates**
- Epoch estimates GPT-5 at about 100B active and about 5e25 FLOP of training compute, including RL **[speculative]** — [Epoch](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)
- Jegham et al. bin all flagship OpenAI and Anthropic models as "Large (>70B)" on 8 GPUs, mini models as "Medium (40–70B)" on 4 GPUs, and GPT-4.1 nano as "Small (20–40B)" on 2 GPUs **[assumption]** — [arXiv:2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Greenpixie assigns size buckets from **model names**, not price. For example, "nano" is very small, "Haiku" is small, "Gemini Pro 3.x" is large, and "Grok 4.x Fast" is medium. Its dense-model probability is 80% for very small, 60% for small, 20% for medium and 0% for large and very large. The paper does not publish numeric bucket boundaries in parameters — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)

### Inferences
**Checking the project's flagship tier (600B–3000B total, 30–200B active)**
- The tier's **total** range sits within, but toward the low end of, IKP's flagship point estimates (about 0.6–5T).
- It sits well above the memorization lower bounds (111–433B), so it is consistent with both sources.
- IKP's point estimates for GPT-5.5 and 5.5 Pro (4.7–5.3T, or 5.5–6.3T on the MoE-only curve) exceed the tier's 3000B ceiling. The high end could be raised to about 5T total, or IKP's interval could be cited as the reason it is not.
- The 30–200B **active** band brackets Epoch's 100B guess for GPT-5. No source contradicts it.

**Checking the mid and small tiers**
- **Mid tier (Sonnet-class):** the evidence gives a lower bound of about 405B (Nikolić) and IKP points of 584–766B, with intervals of about 180B–2.5T. A mid-tier total range centred around 400B–1.5T looks defensible.
- **Small tier (Haiku, Flash, mini):** lower bounds run from 12–49B (Haiku 4.5, gpt-5.4-mini) to 104–405B (Gemini Flash). "Flash" models may be much larger than "mini" models in the same price band. That argues against assuming all small-tier models are alike.

**Reading the estimates**
- IKP's non-monotone Opus series (4.6 at 1.6T, 4.7 at 738B, 4.8 at 236B) is better read as an artefact of refusals and post-training than as evidence that the models shrank. Single-model IKP figures should not be used as point estimates.
- Combining evidence by taking IKP's interval and truncating it below at the memorization bound is a cheap and defensible move. For example, Claude Sonnet 4.6 would narrow from [240B–2.5T] to [405B–2.5T]. For Opus 4.6 (bound 433B against an interval floor of 503B) and GPT-5.4 (bound 111B against 334B) the bound adds nothing, so the truncation mainly helps mid-tier models.

### Gaps
- No estimates exist for Gemini 3.x Pro (excluded from IKP), or for current Haiku, Flash and mini models under IKP v2.
- Neither IKP nor Nikolić has been peer-reviewed as far as I could see. IKP v1 had a material bug.
- I found no source giving hidden dimension, depth or expert count for any current GPT-5.x, Claude or Gemini model.

## Methods for estimating per-query energy of closed models from latency and throughput, and their handling of uncertainty and hardware

### Takeaway
Jegham et al. (arXiv:2505.09598, v6) remain the reference latency-to-energy method. Energy is wall-clock time × node power × a per-request share (based on batch size and GPU count) × PUE, with time taken from Artificial Analysis TTFT and tokens/s. Uncertainty comes from correlated Monte Carlo over latency and throughput only, so the hardware, GPU-count and batch assumptions, which are much larger effects, are not part of the reported error bars.

### Cited Findings
**Jegham et al. (arXiv:2505.09598 v6)** — [arXiv v6](https://arxiv.org/html/2505.09598v6)
- **Formula:** E = [(TTFT + output tokens / tokens per second) / 3600] × [P_GPU·U_GPU + P_non-GPU·U_non-GPU] × PUE.
- **Per-request share:** U = G·D / (N·B), with G = GPU count, N = 8 GPUs per node and B = batch size, set to 8 in the main analysis.
- **Utilisation assumptions:**
  - H100 Large models are assumed to run at 45–60% of peak GPU power, giving U_GPU of 5.5–7.5%.
  - A100 models use D of 100–120%.
  - Non-GPU utilisation is fixed at 6.25%.
- **Hardware by provider:**
  - OpenAI on Azure and Anthropic on AWS are assumed to run on DGX H100/H200 (10.20 kW).
  - GPT-4o mini, GPT-4 Turbo and GPT-4 are assumed to run on DGX A100 (6.50 kW). This was inferred from throughput and latency gaps with ANOVA and Tukey tests.
  - Idle GPUs are excluded.
- **Sensitivity:** going from batch 4 to 8 cuts energy per prompt by about 45%, and from 8 to 16 by a further 43%. These sensitivities sit in an appendix and are not propagated into the error bars.
- **Uncertainty:** 10,000 draws of latency and tokens/s from a Gaussian copula (ρ = −0.3), with min and max utilisation weighted 0.5 each. Results are reported as mean ± standard deviation.
- **Example outputs [inferred]:**
  - GPT-5: 0.67 Wh for a short prompt at minimal reasoning; 2.33 Wh (minimal) to 17.15 Wh (high reasoning) for a medium prompt; 33.8 Wh for a long prompt at high reasoning.
  - Claude 3.7 Sonnet: 0.950 ± 0.040 Wh short, 2.989 ± 0.201 Wh medium, 5.671 ± 0.302 Wh long.

**Greenpixie (arXiv:2609.33965)** — [arXiv](https://arxiv.org/html/2609.33965v1)
- Samples parameter count and dense-or-MoE architecture log-uniformly within each bucket.
- **Rejects** configurations with decode throughput below 20 tokens/s.
- **Flags** for review, rather than rejecting, cases where implied energy cost exceeds the API price. The electricity rate used is not stated.
- Reports median and IQR, with P1–P99 whiskers.

**SULLEE (Garland & Heneghan, arXiv:2611.31960, 24 Nov 2026)** — [arXiv](https://arxiv.org/abs/2611.31960)
- A bottom-up surrogate with P05–P95 Monte Carlo ranges.
- Its point is about aggregation rather than model size: multiplying one "typical" Wh-per-query figure by prompt counts underestimates institutional inference electricity by about 3.4× today and about 15× in a 2030 scenario. The top 10% of requests account for over half of the energy.

### Inferences
- Jegham-style error bars (for example ±4% for Claude 3.7 short prompts) cover only latency jitter. The structural assumptions dominate:
  - GPU count: 8 for every flagship.
  - Batch size: B = 8. Production batch sizes are probably far higher; the earlier report cites a 32× per-token energy swing with load.
  - Hardware class.
- A time-times-power method also implicitly assumes the response's wall time reflects dedicated hardware. Speculative decoding and large batches break that link.
- The project's parameter-based roofline method and Jegham's time-based method are largely independent. Running both and reporting the spread between them would be a cheap structural-uncertainty signal.

### Gaps
- I found no 2026 successor paper that replaces Jegham's fixed batch and GPU-count assumptions with values inferred from observed throughput.
- Greenpixie does not state its electricity rate or GPU cost for the price check.

## Validation: estimates checked against disclosed figures

### Takeaway
Validation is thin and loose:
- **OpenAI:** Jegham's GPT-4o estimate is within 19% of Altman's 0.34 Wh, but Altman's figure is unaudited and not tied to a specific model or prompt.
- **Mistral:** the estimate is within one standard deviation of Mistral's LCA, but only after token rescaling.
- **Google:** I found no paper that checked a closed-model *estimate* against Google's Gemini per-prompt figures.
- **Model size:** no size estimate has been checked against a disclosed closed-model size, because none have been disclosed.

### Cited Findings
- **Jegham vs Altman:** the GPT-4o short prompt is estimated at 0.42 ± 0.13 Wh (0.37 Wh without datacenter overhead), "within 19%" of Altman's 0.34 Wh per average ChatGPT query **[inferred vs. unaudited statement]** — [arXiv v6](https://arxiv.org/html/2505.09598v6)
- **Jegham vs Mistral LCA:** Mistral's LCA gives about 1.14 gCO2e per 400-token query. Jegham estimates 0.82 ± 0.10 gCO2e for 300 tokens, which scales to about 1.09 gCO2e at 400 tokens — [arXiv v6](https://arxiv.org/html/2505.09598v6)
- **Google's Gemini disclosure (Elsworth et al., arXiv:2508.15734)** **[measured, self-reported, unaudited]** — [arXiv](https://arxiv.org/abs/2508.15734); [Google Cloud blog](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference)
  - The median Gemini Apps text prompt in May 2025 used 0.24 Wh under the comprehensive boundary, against 0.10 Wh counting active accelerators only.
  - Breakdown: accelerator 0.14 Wh, CPU and DRAM 0.06 Wh, idle machines 0.02 Wh, overhead 0.02 Wh.
  - Energy fell 33× over 12 months.
  - The paper does not disclose model size or prompt token counts.
- **Greenpixie:** cites Google's and Altman's disclosures only in related work and does not validate against them — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- **Size estimates against known sizes:** these exist only for open or formerly closed models. IKP lists GPT-4 at a reported 1.8T (MoE) but makes no prediction for it. Its open known-size checks include gpt-oss-120b at 0.9× and gemma-2-27b at 0.5× — [IKP v2](https://arxiv.org/html/2604.24827v2)

### Inferences
- Without prompt length or model identity, Google's 0.24 Wh median cannot validate per-token energy for a specific Gemini model. It can only act as a fleet-level sanity bound: a typical short prompt to a Gemini-class model should land at a few tenths of a Wh, and 0.10 Wh at the accelerators.
- Jegham's 2.3–17 Wh for medium GPT-5 prompts is one to two orders of magnitude above Google's median. Possible causes are reasoning tokens, longer prompts, the B = 8 assumption, or a different median. The gap cannot be attributed from public data.
- "Within 19%" and "within 1 SD" agreements with unaudited, undefined disclosures should be described as consistency checks, not validation.

### Gaps
- I found no paper that runs a black-box estimator on Gemini and compares the result with the 0.24 Wh or 0.10 Wh figures.
- No OpenAI, Anthropic or Google disclosure of model size exists to check the size estimators against.

## How to present wide-range priors honestly

### Takeaway
Peer practice has converged on four things:
- **Sampled priors:** log-uniform priors within a size bucket, plus an architecture probability (dense or MoE).
- **Correlated Monte Carlo:** draws in which inputs that move together, such as size, speed and hardware, are sampled together rather than independently.
- **Quantiles:** reporting the median with an IQR or P5–P95 instead of a mean ± SD.
- **Physical rejection rules:** discarding draws that are physically implausible, such as throughput below 20 tokens/s, and flagging draws whose implied energy cost exceeds the API price.

For size specifically, the 2026 papers show that a roughly 3× (90%) interval is the honest floor for a single model's total parameters, and that lower bounds are often the only defensible hard constraint.

### Cited Findings
- **IKP:**
  - Reports a 90% prediction-interval factor of 3.20× from leave-one-out on 93 open models.
  - Calls its outputs "order-of-magnitude sizing and relative ranking, not precise counts".
  - Says intervals above 1T are understated because only two calibration anchors exist there — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Nikolić:**
  - Deliberately reports 0.5 × the fitted estimate as a one-sided lower bound.
  - Treats every closed model as a potential MoE.
  - Shows that for MoE models the bound's tightness ranges from 11% to 86% of the true size — [arXiv:2605.29223](https://arxiv.org/html/2605.29223v2)
- **Greenpixie:** reports median with q25–q75 and P1–P99 whiskers, plus a 95% credible band on its regression line — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- **SULLEE:** reports P05–P95, and shows that heavy tails make "typical query" scaling understate totals by 3.4–15× — [arXiv:2611.31960](https://arxiv.org/abs/2611.31960)
- **Jegham:** reports mean ± SD from a copula Monte Carlo, but structural assumptions (batch, GPUs) sit outside the band — [arXiv v6](https://arxiv.org/html/2505.09598v6)

### Inferences
**Concrete changes suggested for the project's priors**
1. **Replace the three-point low/mid/high pairs** with a joint prior for each tier:
   - Total parameters: log-uniform, or lognormal with σ_log chosen so the 90% range is about 3× or more.
   - Active fraction: a separate draw.
   - Dense or MoE: a probability, as in Greenpixie.
   - Report the median with P5–P95, and the mean when summing over logs.
2. **Anchor the tier bounds to the published evidence**, citing each source with its label:
   - Use memorization lower bounds as hard floors per model family where they exist.
   - Use IKP intervals as soft ranges.
   - Use Epoch's GPT-5 figure of about 100B active as a single **[speculative]** anchor for flagship active parameters.
3. **Allow name-based overrides of the price tier:** Flash versus mini (lower bounds of 104–405B against 12B in similar price bands), and Haiku.
4. **Keep the price-plausibility check** as a one-sided flag.
5. **Show a sensitivity decomposition** of the energy spread by source: size, batch or load, hardware and PUE. On current evidence, load and batch probably exceed size. Jegham's B = 4 → 8 → 16 sensitivity is −45% and then −43%.
6. **Label each closed-model result** "size: inferred prior, not disclosed", and never present a single IKP number as a model's size.

### Gaps
- No paper gives an empirically calibrated joint prior over (total, active) for closed MoE models. Any active-fraction prior is still an assumption.
- No study measures how much of the final per-token energy uncertainty for closed models comes from size uncertainty versus serving uncertainty.
