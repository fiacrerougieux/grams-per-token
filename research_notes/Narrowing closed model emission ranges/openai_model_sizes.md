# OpenAI current models: size, architecture and serving hardware (as of 2026-12-11)

Labels: **[disclosed]** = OpenAI or a partner states it; **[measured]** = third-party measurement (e.g. Artificial Analysis speed); **[inferred]** = derived from cited numbers by a stated method; **[speculative]** = best guess without a reproducible method. This builds on `research_notes/Recent arXiv approaches to learn from/closed_model_size.md`; IKP and Nikolić tables are not repeated in full here.

Short answer: **OpenAI has disclosed no parameter count, active-parameter count, expert count or serving accelerator for any GPT-5.x or GPT-6.x model.** The only hard architectural evidence is gpt-oss (open weights). The strongest new constraints in 2026 are: (a) OpenAI's statement that Cerebras serves *unmodified, full-precision* GPT-5.6 Sol at up to 750 tok/s; (b) Artificial Analysis speeds that put Astra about 2.3× slower than Sol; (c) a 5× (GPT-6) to 4× (GPT-6.2) Astra/Sol output-price ratio; (d) OpenAI's December 2026 measured energy report (0.33 Wh median, 0.25 Wh IT), which gives no tokens per query and so cannot pin down size on its own.

## 1. What OpenAI statements, leaks, analysts and academic black-box estimates say

### Takeaway
No official size figures exist. The published estimates cover only GPT-5, GPT-5.1, GPT-5.4 and GPT-5.5, and they disagree widely:
- **IKP total parameters:** 0.6–4.7T as point estimates, with 90% intervals of about 0.2–15T.
- **Nikolić lower bounds:** about 110–220B for flagships and about 2–12B for mini and nano.
- **Epoch:** about 100B active for GPT-5.

Nothing has been published for GPT-5.6, GPT-6.x or the Codex variants. I found no SemiAnalysis figure for any GPT-5.x or GPT-6.x model.

### Cited Findings
**OpenAI's own pages**
- **GPT-5.6:** the page states no size, parameters or architecture. The only GPU figure is about 700,000 A100-equivalent hours, which were spent on automated red-teaming, not serving **[disclosed]** — [OpenAI, GPT-5.6](https://openai.com/index/gpt-5-6/)
- **GPT-6 Sol and Luna:** "trained with similar methods as GPT‑6 Astra". Lower cost is attributed to "improvements in caching and inference". No size or hardware is given **[disclosed]** — [OpenAI, GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna)
- **GPT-6.2 Astra and Sol:** parameter count, architecture and training data are undisclosed. Context is 922k input and 128k output tokens. Knowledge cutoffs are 18 May 2026 (Astra) and 1 Jun 2026 (Sol) — [DeepLearning.AI The Batch, 4 Dec 2026](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- **GPT-6 Astra:** Artificial Analysis says "OpenAI has not published the model size" — [Artificial Analysis](https://artificialanalysis.ai/models/releases/gpt-6-astra)

**Academic estimates (from the earlier notes, re-cited)**
- **IKP v2 (arXiv:2604.24827), total parameters [inferred]:**
  - GPT-5.5 ≈ 4.7T (90% interval 1.5–15.1T)
  - GPT-5.5 Pro ≈ 5.3T
  - GPT-5 (think) ≈ 2.0T
  - GPT-5.4 ≈ 1.1T (334B–3.4T)
  - GPT-5.1 ≈ 634B
  - Source: [IKP v2](https://arxiv.org/html/2604.24827v2)
- **LessWrong correction of IKP v1:** GPT-5.5 ≈ 1.5T, with a 90% interval of 256B–8.3T. The authors say the point estimate "should not be read as a confident estimate" **[inferred]** — [LessWrong](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes)
- **Nikolić lower bounds (arXiv:2605.29223), total parameters [inferred lower bound]:**
  - gpt-5.3-chat ≥ 217B
  - gpt-5.4 ≥ 111B
  - gpt-5.4-mini ≥ 12B
  - gpt-5.4-nano ≥ 2B
  - The author reads OpenAI flagships as staying "near 110B" — [arXiv:2605.29223](https://arxiv.org/html/2605.29223v2)
- **NightVision (arXiv:2607.01313):** reports no results for any GPT model; it was tested on open models only — [arXiv](https://arxiv.org/html/2607.01313v1)
- **Carlini and Finlayson (2024):**
  - gpt-3.5-turbo's hidden dimension was extracted exactly, and Finlayson estimated about 4,096.
  - Since then, logit-bias and logprob access has been restricted, and I found no extraction for any GPT-5.x or GPT-6.x model.
  - Sources: [arXiv:2403.06634](https://arxiv.org/abs/2403.06634); [arXiv:2403.09539](https://arxiv.org/pdf/2403.09539v1)

**Analyst estimates**
- **Epoch AI:** GPT-5 is "mid-sized", with about 100B active parameters, based on "price, speed, and prevailing industry trends". No range is given **[speculative]** — [Epoch, Oct 2025](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)
- **SemiAnalysis:**
  - The only figures found are second-hand: the 2023 GPT-4 leak (about 1.8T MoE), and a Hacker News commenter claiming SemiAnalysis described GPT-4.5 as about 10T. Neither is verified **[speculative, unverified relay]**.
  - Sources: [aiwiki](https://aiwiki.ai/wiki/llm_parameter_comparison); [HN comment](https://news.ycombinator.com/item?id=47319224)
- **GPT-5.5 feature-flag leak (April 2026):** it exposed codenames ("arcanine", "glacier-alpha") but, as far as reported, no sizes — [Valtik Studios](https://www.valtikstudios.com/blog/openai-codex-gpt-5-5-feature-flag-leak-april-2026)

### Inferences
- For GPT-5.6, GPT-6, GPT-6.1 and GPT-6.2, every size number has to be inferred by **analogy and from serving constraints**. No direct estimator has been applied to them.
- The direct estimates for earlier models still anchor the families:
  - **Total parameters:** GPT-5.4 and GPT-5.5 sit in the about 0.1–15T envelope. The reasonable central region is about 1–5T.
  - **Active parameters:** GPT-5 is about 100B (speculative).

### Gaps
- No estimate of hidden dimension, layer count or expert count for any current OpenAI model.
- No IKP or Nikolić run on GPT-5.6, GPT-6.x, Codex or Luna/Terra models.
- No primary SemiAnalysis article found. It may be paywalled.

## 2. What the sol / terra / luna / astra tiers mean

### Takeaway
The tier names are **capability and price tiers within a generation**, not reasoning-effort settings. Effort is a separate parameter (low, medium, high, xhigh, max, and "ultra" for multi-agent). OpenAI never says the tiers are distinct size classes. Even so, the price and speed spreads, and the "trained with similar methods" wording, are consistent with separately sized models.

### Cited Findings
**What OpenAI says about the tiers [disclosed]**
- "The number identifies the generation, while Sol, Terra, and Luna are durable capability tiers that can advance on their own cadence." Sol is the flagship, Terra is for everyday work and Luna is the most cost-efficient — [OpenAI, GPT-5.6](https://openai.com/index/gpt-5-6/)
- Effort levels are separate. `max` gives more reasoning time than `xhigh`, and `ultra` runs four agents in parallel — [OpenAI, GPT-5.6](https://openai.com/index/gpt-5-6/)
- GPT-6 adds **Astra** above Sol as the "best model across the board". Sol is for difficult work at lower cost, and Luna is the cheapest. Effort is again separate: low, medium, high, xhigh, max — [OpenAI, GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna)

**Timeline**
- **GPT-5.6:** preview from late June 2026, general availability on 9 Jul 2026 [disclosed] — [OpenAI](https://openai.com/index/gpt-5-6/)
- **GPT-6 Astra:** 3 Sep 2026 — [Axios](https://www.axios.com/2026/09/03/openai-astra-gpt-6-agi-brockman?stream=top)
- **GPT-6 Sol and Luna:** about 22 Sep 2026 — [TechCrunch](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/)
- **GPT-6.1 Sol:** 29 Sep 2026. **GPT-6.1 Astra** was cancelled after weaker safety evaluations — [The Batch](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- **GPT-6.2 Astra and Sol:** 17 Nov 2026 — [OpenAI update note](https://openai.com/index/introducing-gpt-6-sol-and-luna)
- **No GPT-6 Terra** has been announced. TheNewStack's claim that there were "no Luna, Terra, Sol variants" predates the Sol and Luna launch — [The New Stack](https://thenewstack.io/?p=22835705)

### Inferences
- Treat **Astra, Sol, Terra and Luna as four size classes**, in decreasing order **[inferred]**. The evidence:
  - Same-provider output speeds rise as tier price falls (section 3).
  - Price spans 100× (Astra $50 against Luna $0.50 output).
- Treat **effort as a token-count multiplier, not a size change.** Artificial Analysis measures nearly the same output tok/s for each Astra and Sol effort setting (Astra 43–48 tok/s; Sol 97–110 tok/s), so the same weights serve every effort level **[inferred from measured]**.
- **Sol is not a fixed size across generations:**
  - GPT-5.6 Sol was the flagship at $30 output.
  - GPT-6 Sol is the second tier at $10 output and runs at about 1.5–1.9× GPT-5.6 Sol's measured speed (97–121 against 65 tok/s).
  - GPT-6 Sol may therefore be smaller than GPT-5.6 Sol, or served more efficiently **[inferred]**.

### Gaps
- OpenAI never states whether Terra and Luna are distilled, pruned or separately pretrained models, or whether "Sol" in GPT-6 is the same base as GPT-5.6 Sol.

## 3. Observable constraints: speed, latency, price ratios and hardware

### Takeaway
The cleanest signal is that **Cerebras serves GPT-5.6 Sol at up to 750 tok/s**, using the same weights and precision as the standard endpoint and split at layer boundaries across "multiple" CS-3 wafers. On the same Cerebras service, GLM-4.7 runs at 1,000 tok/s and gpt-oss-120b at 3,000 tok/s. That places GPT-5.6 Sol's active parameters plausibly in the tens of billions to about 100B, not hundreds of billions.

On OpenAI's GPU API:
- **Astra:** about 43–49 tok/s.
- **GPT-6 Sol:** about 97–121 tok/s.
- **GPT-5.6 Sol:** about 65 tok/s.
- **GPT-6 Luna:** about 151 tok/s.

This implies Astra has about 2–3× Sol's active parameters if serving is comparable.

### Cited Findings
**Prices, USD per million tokens, input / output [disclosed]**

| Model | Input / output | Notes |
|---|---|---|
| GPT-5.6 Sol (launch) | $5 / $30 | Cut by "over 20%" for three months from 21 Aug 2026 |
| GPT-5.6 Terra (launch) | $2.50 / $15 | Cut 20% on 30 Jul 2026 |
| GPT-5.6 Luna (launch) | $1 / $6 | Cut 80% on 30 Jul 2026 |
| GPT-5.6 Sol (promotional, before GPT-6) | $4 / $20 | As cited on the GPT-6 page |
| GPT-5.6 Luna (promotional, before GPT-6) | $0.20 / $1.20 | As cited on the GPT-6 page |
| GPT-6 Astra | $10 / $50 | |
| GPT-6 Sol | $2 / $10 | |
| GPT-6 Luna | $0.10 / $0.50 | |
| GPT-6.2 Astra | $8 / $40 | Cached input $0.40. Above 272k input, input doubles and output is ×1.5. Ultrafast is 3× until 28 Feb 2027, then 6× |
| GPT-6.2 Sol | $2 / $10 | Cached input $0.10 |

- Sources: [OpenAI GPT-5.6](https://openai.com/index/gpt-5-6/); [OpenAI GPT-6 Sol/Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna); [AA GPT-6 Astra](https://artificialanalysis.ai/models/releases/gpt-6-astra); [The Batch](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- **Multi-cloud resale:** OpenRouter lists GPT-6.2 Astra from OpenAI, Google Vertex, Azure and Amazon Bedrock at $8/$40 standard. Azure's EU in-region price is $9.60/$48. OpenAI also lists $16/$80 and $24/$120 tiers **[disclosed]** — [OpenRouter](https://openrouter.ai/openai/gpt-6.2-astra/providers)

**Output speed on OpenAI's API [measured, Artificial Analysis]**
- **GPT-6 Astra**, by effort:

| Effort | Output speed | Time to first answer token |
|---|---|---|
| low | 48 tok/s | 2.73 s |
| medium | 47 tok/s | 4.51 s |
| high | 43 tok/s | 35.26 s |
| xhigh | 44 tok/s | 99.59 s |
| max | 46 tok/s | 175.41 s |

  - The fastest provider page shows OpenAI at 62.9 tok/s (high).
  - Sources: [AA Astra](https://artificialanalysis.ai/models/releases/gpt-6-astra); [AA Astra high providers](https://artificialanalysis.ai/models/gpt-6-astra-high/providers)
- **GPT-6.2 Astra:** 49 tok/s — [The Batch](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- **GPT-6 Sol:**
  - 121 tok/s on the release page
  - 97.3 (xhigh), 103.9 (low) and 110.1 (non-reasoning) tok/s on the variant pages
  - Sources: [AA Sol](https://artificialanalysis.ai/models/releases/gpt-6-sol); [xhigh](https://artificialanalysis.ai/models/gpt-6-sol-xhigh); [low](https://artificialanalysis.ai/models/gpt-6-sol-low); [non-reasoning](https://artificialanalysis.ai/models/gpt-6-sol-non-reasoning)
- **GPT-6 Luna:** 151 tok/s — [AA Luna](https://artificialanalysis.ai/models/gpt-6-luna)
- **GPT-5.6 Sol (max), standard API:** 65 tok/s, as relayed from Artificial Analysis by DeepLearning.AI (via search summary) — [The Batch](https://www.deeplearning.ai/the-batch/deepseek-v4-pro-gets-refreshed)
- **Caveat:** the Artificial Analysis snapshots are about 60–80 days old, and the search tool noted that numbers depend on page date.

**Cerebras and "Ultrafast" [disclosed by Cerebras/OpenAI]**
- **GPT-5.6 Sol on Cerebras (blog of 27 Aug 2026):**
  - Up to 750 output tok/s.
  - The model is "not a smaller model, distilled, or quantized to lower precision". It uses the same "model architecture, weights, precision, context configuration, and reasoning settings" as the standard endpoint.
  - It is partitioned "at layer boundaries across multiple CS‑3 systems", and the weights are held in on-wafer SRAM.
  - Each WSE-3 has 44 GB of SRAM and 21 PB/s of memory bandwidth.
  - The number of wafers is not stated.
  - The same blog lists Cerebras public endpoints: gpt-oss-120b at 3,000 tok/s, GLM 4.7 at 1,000 tok/s and Gemma 4 31B at 1,850 tok/s.
  - Source: [Cerebras blog](https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second)
- **Ultrafast mode** is "up to 14×" Standard. The OpenAI developer docs say it is broadly available for GPT-6 Astra, with GPT-5.6 Sol in preview.
  - Source: [OpenAI docs](https://developers.openai.com/api/docs/guides/ultrafast-mode); [OpenAI preview](https://openai.com/index/previewing-ultrafast/)
  - A MindStudio post cites 300 tok/s on Cerebras for Ultrafast. This is an outlier, and it is unclear which model it refers to — [MindStudio](https://www.mindstudio.ai/blog/openai-ultrafast-mode-pricing)
- **GPT-5.3-Codex-Spark (12 Feb 2026):**
  - A "smaller" speed-focused Codex variant that runs only on Cerebras WSE-3.
  - Output is over 1,000 tok/s, about 15× standard GPT-5.3-Codex. That implies standard GPT-5.3-Codex runs at about 65–70 tok/s **[inferred]**.
  - Sources: [TechCrunch](https://techcrunch.com/2026/02/12/a-new-version-of-openais-codex-is-powered-by-a-new-dedicated-chip); [eWeek](https://www.eweek.com/news/openai-gpt-5-3-codex-spark-real-time-coding-cerebras/)
- **Cerebras deal size:** one low-quality source claims a "$10B+ deal for 750MW of Cerebras compute through 2028". This is unverified.
- **Cloud providers:** OpenAI's energy report names Google Cloud, Azure and CoreWeave as cloud providers, and says the sample's accelerator models match the fleet, without naming them **[disclosed]** — [OpenAI report PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
- **GPU generations:** I found no source naming the GPU generation (H100, H200, GB200 or GB300) that serves any specific GPT-6 model.

### Inferences
**Astra versus Sol on the same GPU API [inferred]**
- Astra decodes at about 45 tok/s and GPT-6 Sol at about 100–120 tok/s, a 2.2–2.7× gap.
- Decode is bandwidth-bound and scales roughly with active bytes per token at a given batch size, so Astra likely has about 2–3× Sol's active parameters.
- The 4–5× output-price ratio (GPT-6.2 $40 against $10; GPT-6 $50 against $10) is an upper bound on the compute ratio, since price includes margin and positioning.
- So **Astra active ≈ 2–4× Sol active**.

**Sol against open models on Cerebras [inferred]**
- On Cerebras, GPT-5.6 Sol at up to 750 tok/s compares with GLM-4.7 at 1,000 tok/s. GLM-4.7 is believed to be a 355B-total / about 32B-active MoE; that figure comes from GLM-4.5/4.6 public specs, not from a source cited here.
- gpt-oss-120b, with 5.1B active, runs at 3,000 tok/s on the same service.
- Cerebras per-token latency is not linear in active parameters: pipelining across wafers adds hop latency, and speculative decoding is not mentioned. Even so, a model with several hundred billion active parameters at full precision reaching 750 tok/s would be hard to reconcile with GLM-4.7's 1,000 tok/s.
- This points to **GPT-5.6 Sol active ≈ 30–120B**, centre about 50–80B. The speed claim is "up to", so this is a ceiling-type constraint.

**Sol's total size from wafer memory [speculative]**
- Weights must fit in aggregate SRAM at "the same precision" as the GPU endpoint.
- If that precision is about 4.25 bits per weight (MXFP4 for MoE weights, as in gpt-oss), then 1T total needs about 12 wafers, 2T needs about 24 and 4T needs about 48.
- At 8 bits, double those counts.
- Pipelines of dozens of wafers per replica are expensive but feasible. This mildly favours Sol totals of about 3T or less, but it is not a hard bound.

**Luna [inferred]**
- Luna's speed (151 tok/s) is only about 1.3–1.5× GPT-6 Sol's, despite a 20× price gap.
- Either Luna's per-user speed is capped by serving choices (large batches for cheapness), or Luna is not tiny.
- Speed cannot narrow Luna below "small-to-mid MoE". Price must do the work.

**GPT-5.6 Sol against GPT-6 Sol [inferred]**
- GPT-5.6 Sol runs at 65 tok/s on GPU against 97–121 tok/s for GPT-6 Sol.
- With the price halving, this is consistent with GPT-6 Sol being about 1.5–2× smaller in active parameters than GPT-5.6 Sol, or with better kernels and hardware such as a move to GB200 or GB300.

### Gaps
- No same-day Artificial Analysis or OpenRouter throughput was retrieved for GPT-5.5, GPT-5.4, GPT-5.4-mini, GPT-6.2 Sol, GPT-5.6 Terra or GPT-5.6 Luna.
- No verified GPT-5.5 or GPT-5.4 list prices were retrieved in this session.
- The wafer count for Cerebras Sol serving is not disclosed.
- The GPU generation per model is unknown.

## 4. OpenAI's energy disclosures and what they constrain

### Takeaway
OpenAI's report of 9 Dec 2026 is the first measured disclosure. It is based on GPU telemetry from more than 27% of the inference fleet across three cloud providers, for ChatGPT and Codex in July 2026. Per query:
- **Median:** 0.33 Wh total, 0.25 Wh IT.
- **P90:** 2.7 Wh total, 2.5 Wh IT.
- **Mean:** 2.9 Wh total, 2.5 Wh IT.

It replaces Altman's unexplained 0.34 Wh average from 2025. It gives **no tokens per query and no per-model split**, so it constrains size × utilisation only jointly with an assumed token count.

### Cited Findings
**Headline figures [disclosed, measured by OpenAI]**
- Median query: 0.33 Wh total, 0.25 Wh IT.
- P90: 2.7 Wh total (2.5 Wh IT). Mean: 2.9 Wh total (2.5 Wh IT).
- Median emissions: 0.15 g CO2e (US sites).
- Source: [OpenAI technical report](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf); [OpenAI post](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)

**Method [disclosed]**
- Hourly GPU energy per "engine" (a persistent set of GPUs serving one model) is allocated to requests in proportion to "active tokens", defined as uncached context tokens plus generated tokens.
- A regression of GPU energy on active tokens, controlling for model family and GPU count, explains 86% of the variance.
- IT energy is GPU energy × (site IT energy / GPU energy). Energy from idle engines and unavailable GPUs is amortised over the served queries. PUE is applied per site and month.
- API traffic, which is under 10% of token volume, is excluded.
- Source: [OpenAI report](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)

**Trends [disclosed]**
- From March to July 2026, mean energy per query fell 27% (IT energy also fell 27%) while mean tokens per query rose. OpenAI attributes this mainly to software efficiency.
- Amortised pretraining energy for "a recent flagship model" is 2.43 Wh per query as of 7 Oct 2026, falling 34% month over month.
- Source: [OpenAI report](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)

**Earlier statement**
- Altman (June 2025): 0.34 Wh for "the average query", with no method **[disclosed, unaudited]** — cited in [vlsi.kr summary](https://www.vlsi.kr/en/openai-chatgpt-query-energy-en/)

### Inferences
**Using the report to check the model**
- The report's 86% fit of GPU energy on active tokens supports the project's per-token approach.
- It also means the right validation target is **Wh per active (uncached input + output) token for each model family**, which OpenAI did not publish.

**Implied energy per token for an assumed token count [inferred, conditional]**
- A median query has 0.25 Wh IT, which is 900 J, fleet-amortised and including idle.
- If that query has N active tokens, IT energy per token is 900/N J:
  - N = 1,000 gives 0.9 J/token.
  - N = 3,000 gives 0.3 J/token.
- The model's per-token energy for the ChatGPT default model (Sol- or Luna-class in July 2026, which was the GPT-5.6 era) should land in this band, after adding back the idle and host overhead it models separately.
- Because N is unknown, this cannot by itself separate a 30B-active from a 150B-active model.

**Weight of power users [inferred]**
- The mean (2.9 Wh) is about 9× the median.
- Codex-heavy power users with long agentic contexts dominate the mean, so long-context prefill and KV cache costs matter more than parameter count for the mean.

**Upper sanity bound [inferred]**
- Implied energy per token should not push the median ChatGPT query much above 0.25 Wh IT.
- If the project's flagship high case (200B active) assigned to ChatGPT's default model produced over 1 Wh IT for a typical about-1k-token chat turn, that would contradict the disclosure.

### Gaps
- No tokens per query, no per-model split and no accelerator mix in the report.
- I could not determine which model dominated July 2026 traffic (likely GPT-5.6 Terra, Luna or Sol, with router mix unknown).

## 5. gpt-oss-120b/20b as evidence of OpenAI's MoE design ratios

### Takeaway
OpenAI's only disclosed modern architectures are very sparse MoEs:
- **gpt-oss-120b:** about 4% active, top-4 of 128 experts.
- **gpt-oss-20b:** about 17% active, top-4 of 32 experts.

Both use MXFP4 expert weights. Applying a 3–10% active fraction to frontier models is consistent with the evidence in sections 1 and 3.

### Cited Findings
**Architecture [disclosed]**
- **gpt-oss-120b:** 116.8B total, 5.1B active per token. 36 layers, 128 experts per MoE layer, top-4 routing, residual dimension 2,880.
- **gpt-oss-20b:** 20.9B total, 3.6B active. 24 layers, 32 experts, top-4.
- Both alternate dense and banded sliding-window attention and use grouped-query attention.
- MoE weights are quantised to MXFP4 (about 4.25 bits), so 120b fits on one 80 GB GPU.
- Sources: [OpenAI gpt-oss model card, arXiv:2508.10925](https://arxiv.org/abs/2508.10925); [OpenAI announcement](https://openai.com/index/introducing-gpt-oss/). These figures are from the model card as I know it; I did not re-fetch it this session, so verify the decimals before quoting.

**Measured checks**
- IKP reads gpt-oss-120b at about 0.9× its true size, so the knowledge probe works on OpenAI's MoE style **[measured by IKP authors]** — [IKP v2](https://arxiv.org/html/2604.24827v2)
- Cerebras serves gpt-oss-120b at 3,000 tok/s — [Cerebras](https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second)

### Inferences
- **Active fraction.** If frontier OpenAI models share gpt-oss's sparsity:
  - Active ≈ 3–6% of total for large models.
  - Active ≈ 10–20% for small ones.
  - So 2T total implies about 60–120B active. 4T implies about 120–240B active. 300B total (Luna-class) implies about 10–30B active.
- **Calibrated against Epoch:** Epoch's about 100B active for GPT-5 together with IKP's about 2T for GPT-5 (think) gives about 5% active, matching the gpt-oss ratio **[speculative]**.
- **Precision:** MXFP4 serving precision for MoE weights is plausible for the production models and would halve the memory, and hence the wafer and GPU count, relative to FP8 **[speculative]**.

### Gaps
- No disclosure that the GPT-5.x or GPT-6.x production models use the gpt-oss recipe. OpenAI said gpt-oss uses techniques "from our most advanced internal models", which is suggestive, not specific.

## 6. Defensible low / mid / high bounds per family

### Takeaway
Total and active parameters by family, in the form low / mid / high **[inferred unless noted; none disclosed]**:

| Family | Output price | Total | Active |
|---|---|---|---|
| **Astra** (GPT-6 and 6.2 Astra) | $40–50 | 2T / 4T / 8T | 100B / 170B / 300B |
| **Flagship-Sol** (GPT-5.5, GPT-5.6 Sol, Codex flagships) | $20–30 | 800B / 2T / 4T | 40B / 80B / 150B |
| **Sol-6** (GPT-6, 6.1 and 6.2 Sol) | $10 | 500B / 1.2T / 3T | 25B / 50B / 100B |
| **Terra** (GPT-5.6 Terra, GPT-5.4) | $12–15 | 300B / 1T / 2.5T | 15B / 40B / 90B |
| **Luna and mini** (GPT-6 Luna, GPT-5.6 Luna, GPT-5.4-mini, Codex-mini, Codex-Spark) | $0.50–6 | 40B / 200B / 600B | 4B / 12B / 35B |

Against the project's current tiers:
- The **flagship tier is too narrow at the top for Astra** and slightly too high at the bottom for active parameters.
- **GPT-6 Sol at $10 output falls into the price-based "mid" tier** even though it is architecturally a reduced flagship.

### Cited Findings (anchors used)
**Astra**
- Speed: 43–49 tok/s on the GPU API [measured] — [AA](https://artificialanalysis.ai/models/releases/gpt-6-astra); [The Batch](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- Price: 4–5× Sol per output token [disclosed]
- GPT-5.5, the predecessor flagship, has an IKP estimate of 4.7T (1.5–15T); the corrected figure is about 1.5T [inferred] — [IKP v2](https://arxiv.org/html/2604.24827v2); [LessWrong](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes)

**Flagship-Sol (GPT-5.5, GPT-5.6 Sol)**
- Up to 750 tok/s on Cerebras at full precision, against GLM-4.7 at 1,000 tok/s [disclosed] — [Cerebras](https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second)
- 65 tok/s on the GPU API (relayed) — [The Batch](https://www.deeplearning.ai/the-batch/deepseek-v4-pro-gets-refreshed)
- Epoch: about 100B active for GPT-5 [speculative] — [Epoch](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)
- Nikolić lower bounds: ≥111B (gpt-5.4) and ≥217B (gpt-5.3-chat) — [arXiv:2605.29223](https://arxiv.org/html/2605.29223v2)

**Terra and GPT-5.4**
- GPT-5.4 IKP: about 1.1T (334B–3.4T); Nikolić: ≥111B — [IKP v2](https://arxiv.org/html/2604.24827v2)
- Terra's launch price is 0.5× Sol's [disclosed] — [OpenAI](https://openai.com/index/gpt-5-6/)

**Luna and mini**
- Nikolić: gpt-5.4-mini ≥12B, gpt-5.4-nano ≥2B
- GPT-6 Luna: 151 tok/s [measured]; $0.50 output, 20× below GPT-6 Sol [disclosed]
- gpt-oss-20b (3.6B active) and gpt-oss-120b (5.1B active) are OpenAI's own small MoE reference points — [arXiv:2508.10925](https://arxiv.org/abs/2508.10925)
- Codex-Spark is described as "smaller" and runs at over 1,000 tok/s on Cerebras — [TechCrunch](https://techcrunch.com/2026/02/12/a-new-version-of-openais-codex-is-powered-by-a-new-dedicated-chip)

### Inferences
**How each row was set**
- **Astra:**
  - Active parameters are about 2–3× Sol's, from the same-API speed ratio, giving 100–300B.
  - Total parameters at 3–6% active give about 2–8T, overlapping IKP's flagship points.
  - The top end exceeds the project's 3T and 200B ceiling. **Raise the flagship high case to about 6–8T total and 300B active for Astra only.**
- **Flagship-Sol:**
  - The Cerebras 750 tok/s figure makes 200B active unlikely, so lower the high case to about 150B.
  - The Nikolić and IKP floors make totals below about 600B unlikely; keep 800B as the low case.
- **Sol-6:**
  - Half GPT-5.6 Sol's price and about 1.5–1.9× its GPU speed suggest about 0.5–0.7× the active parameters.
  - Recommend a **name-based override** so that GPT-6.x Sol is not treated as a generic mid-tier model (the project's mid tier is 12–90B active, 200B–2T total; Sol-6 sits at its upper half).
- **Terra and GPT-5.4:** this is the project's current mid tier, nudged up at the low end. The 200B-total low case is below IKP's 90% floor for GPT-5.4 (334B), although Nikolić's 111B floor allows it.
- **Luna and mini:**
  - The project's small tier (30B/3B to 400B/25B) is roughly right.
  - Raise the high case to about 600B/35B. Luna's modest speed advantage over Sol (about 1.4×) and Luna beating Opus 4.8 on OpenAI's claims argue against Luna being gpt-oss-20b-sized.
  - Codex-Spark sits at the low end.
- **Codex variants** (GPT-5.x-Codex): map to the same-generation general model. OpenAI presents them as fine-tunes, and the standard GPT-5.3-Codex speed of about 65–70 tok/s matches GPT-5.6 Sol's 65 tok/s **[speculative]**.

**What drives energy more than size**
- Effort levels (low → max) change tokens, not parameters. Astra's time to first answer token runs from 2.7 s at low to 175 s at max effort, at nearly the same tok/s.
- Effort should therefore enter the model as a reasoning-token multiplier, not a size shift.

**Labelling:** every row above is **[inferred]** at the mid value and **[speculative]** at the edges. None is disclosed.

### Gaps
- None of these bounds has a calibrated probability.
- The Astra/Sol speed ratio assumes the same hardware and batching policy on OpenAI's API, which is unverified. Astra might, for example, run on GB200 NVL72 and Sol on H200.
- No current direct size estimate exists for GPT-5.5 Pro, GPT-6.2 Sol, Terra or Luna.
- The GLM-4.7 architecture figure (355B/32B) used as a Cerebras comparator was not re-sourced in this session.
