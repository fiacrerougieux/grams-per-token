# Google Gemini closed-model sizes by family (as of December 2026)

Labels: **[disclosed]** = Google states it; **[reported]** = credible press citing sources; **[measured]** = third-party measurement; **[inferred]** = derived from cited numbers by a stated method; **[inferred lower bound]** = one-sided bound; **[speculative]** = guess without a reproducible method; **[my calc]** = my arithmetic on cited numbers. Older evidence (Gemini 1.5 / 2.x) is marked **[older generation]**.

Scope: Gemini 4 Neon, Gemini 3.1 Pro preview, Gemini 3 Pro preview, Gemini 3 Flash preview. Project context read first: `data/closed_model_sizes.json` (tiers by list price, plus `families` regexes that already move Flash to the mid tier and Nikolić floors: gemini-3-flash-preview ≥405B, 3.1-flash-lite ≥124B, 2.5-flash ≥104B, 2.5-flash-lite ≥27B). Also read: `research_notes/Narrowing closed model emission ranges/*.md` and `research_notes/Recent arXiv approaches to learn from/closed_model_size.md`.

Project data used: list prices per million output tokens are Neon $15, 3.1 Pro preview $12, 3 Flash preview $3, 3.1 Flash-Lite $1.50 (`data/list_prices.json`). Output speeds are Neon 101 tok/s (high effort; 110 at xhigh), 3.1 Pro preview 108, and 3 Flash preview 185 (218 at launch) (`data/model_speeds.json`; all from Artificial Analysis, mostly via snippets). Under the price rule alone, Neon and 3.1 Pro land in "mid" and 3 Flash in "small".

---

## 1. What public evidence exists on Gemini sizes, and how strong is it?

### Takeaway
Google has never published a total or active parameter count for any Gemini 2.x, 3.x or 4 model. The only hard architectural fact is that every family base is a **sparse MoE** [disclosed]. Every size number below is inferred, reported second-hand, or speculative. The strongest numeric anchors are three: Nikolić's memorisation lower bound (Gemini 3 Flash ≥405B total), Bloomberg's report of a custom **1.2T** Gemini for Siri, and IKP's knowledge-probe estimate for the older Gemini 2.5 Pro (~3.0T, 90% interval 0.94–9.6T).

### Cited Findings

**Model cards (architecture and lineage) [disclosed]**
- Gemini 3 Pro card (Nov 2025, revised May 2026): "Gemini 3 Pro is a sparse mixture-of-experts (MoE) … transformer-based model … Sparse MoE models activate a subset of model parameters per input token … this allows them to decouple total model capacity from computation and serving cost per token." No parameter count is given. — [Gemini 3 Pro Model Card (PDF)](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)
- The same card: "Gemini 3 Pro is not a modification or a fine-tune of a prior model. Each subsequent model in the Gemini 3 Pro family is based on Gemini 3 Pro." It lists that family as Gemini 3 Pro Image, **Gemini 3 Flash, Gemini 3.1 Pro**, 3.1 Flash Image, **3.1 Flash-Lite**, 3.1 Flash Live and **Gemini 3.5 Flash**. — [Gemini 3 Pro Model Card (PDF)](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)
- Gemini 3 Flash card: "Gemini 3 Flash is based on Gemini 3 Pro." For architecture it points back to the 3 Pro card. — [Gemini 3 Flash Model Card (PDF)](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Flash-Model-Card.pdf)
- The Gemini 3.1 Pro card says it is based on Gemini 3 Pro and defers architecture to the 3 Pro card (this comes from a search summary of the card; I did not open the card itself). — [Gemini 3.1 Pro model card](https://deepmind.google/models/model-cards/gemini-3-1-pro/)
- Gemini 4 Argon card (Oct 2026): "Gemini 4 Argon is a **large scale** sparse mixture-of-experts (MoE) … transformer-based model". It is "a new frontier model, … not a modification or a fine-tune of a prior model." Its hardware section covers TPU training only. — [Gemini 4 Argon Model Card (PDF)](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf)
- Gemini 4 Carbon card: "Gemini 4 Carbon is based on Gemini 4 Argon." It defers architecture, data and hardware to the Argon card. — [Gemini 4 Carbon Model Card (PDF)](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
- Gemini 4 Neon card (18 Nov 2026): "Gemini 4 Neon is **adapted from** Gemini 4 Carbon." It defers architecture and hardware to the Carbon card. The card does not say whether "adapted" means distilled or smaller. — [Gemini 4 Neon Model Card (PDF)](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf); [web card](https://deepmind.google/models/model-cards/gemini-4-neon/)
- Lineage therefore runs Argon (new sparse MoE base) → Carbon → Neon for Gemini 4, and 3 Pro (sparse MoE base) → 3 Flash / 3.1 Pro / 3.x Flash(-Lite) for Gemini 3. Note the wording: Flash and Carbon are "based on" a parent, while Neon is "adapted from" Carbon.
- **[older generation]** The Gemini 1.5 technical report describes 1.5 Pro as a sparse MoE transformer. It describes 1.5 Flash as a dense transformer online-distilled from 1.5 Pro, and discloses one size, **Gemini 1.5 Flash-8B (8B)**. That is the only Gemini parameter count Google has ever published. (This comes from my prior knowledge of the report and was not re-fetched in this session.) — [Gemini 1.5 report, arXiv:2403.05530](https://arxiv.org/abs/2403.05530)
- **[older generation]** The Gemini 2.5 technical report describes the 2.5 models as sparse MoE transformers and gives no counts (prior knowledge, not re-fetched). — [Gemini 2.5 report, arXiv:2507.06261](https://arxiv.org/abs/2507.06261)

**Memorisation lower bounds (Nikolić, arXiv:2605.29223 v2) [inferred lower bound]**
- Total-parameter floors: gemini-3-flash-preview **≥405B**; gemini-3.1-flash-lite ≥124B; gemini-2.5-flash ≥104B; gemini-2.5-flash-lite ≥27B. The 405B figure is the same value that caps the Sonnet bounds, which is probably because no larger dense open baseline exists to test against. 3 Flash may therefore be well above 405B. The author reads Google's models as having grown between generations. The paper gives no Gemini Pro or Gemini 4 bound. — [arXiv:2605.29223 v2](https://arxiv.org/html/2605.29223v2) (via the project note `Recent arXiv approaches to learn from/closed_model_size.md`)

**Knowledge-probe estimates (IKP, Li, arXiv:2604.24827 v2) [inferred]**
- **[older generation]** Gemini 2.5 Pro: about **3.0T** "open-model-equivalent" total, with a 90% interval of 943B–9.6T. A MoE-only refit gives about 3.4T. — [IKP v2](https://arxiv.org/html/2604.24827v2)
- IKP gives no estimate for any Gemini Flash. It excludes the Gemini 3.x family because Gemini 3.1 Pro is one of its calibration landmarks, so IKP gives no 3.x Pro number either. — [IKP v2](https://arxiv.org/html/2604.24827v2)
- On calibration, IKP reads gemma-2-27b at 0.5× its true size and gemma-3-27b at about 0.9×, so Google models can read small on this method. — [IKP v2](https://arxiv.org/html/2604.24827v2)

**Credible reporting [reported]**
- Bloomberg (Nov 2025, as relayed by MacRumors, PhoneArena and Wccftech) reported that Apple will pay about $1B a year for a **custom 1.2-trillion-parameter Gemini model** to run Siri's summariser and planner, against Apple's ~150B cloud model at the time. Apple and Google declined to comment. This is a custom model, and the report does not tie it to any API SKU. — [MacRumors](https://www.macrumors.com/2025/11/05/apple-siri-google-gemini-partnership/); [PhoneArena](https://www.phonearena.com/news/report-reveals--apple-will-pay-google-to-use-custom-gemini-model_id175503); [Wccftech](https://wccftech.com/apple-will-use-a-1-2-trillion-parameter-very-expensive-ai-model-from-google-as-a-crutch-for-siri/amp/)
- Khaleej Times headlined Gemini 4 as Google's "flagship AI model after months of delays". That refers to the Gemini 4 family, not to Neon specifically. — [Khaleej Times](https://www.khaleejtimes.com/business/google-announces-gemini-4-flagship-ai-model-after-months-of-delays-2)

**Speculation and modelled peer values [speculative / modelled]**
- LifeArchitect (Alan Thompson) puts Gemini 3 Pro at a "centrepoint of around **3T** parameters MoE", trained on about 100T tokens. He concedes that with details confidential it is "more challenging than ever" to estimate. — [LifeArchitect memo](https://lifearchitect.substack.com/p/the-memo-special-edition-gemini-3)
- A Japanese technical write-up says the circulating "1 trillion" and "7 trillion" figures for Gemini 3 have no primary-source backing. — [issoh.co.jp](https://www.issoh.co.jp/md/tech/9937)
- Decrypt wrote at launch that Gemini 3 avoids activating "all 1 trillion-plus parameters" per query. This is a press characterisation with no source. — [Decrypt](https://decrypt.co/349087/google-releases-most-powerful-ai-model-gemini-3)
- For Gemini 3 Flash, an X post by @scaling01 (17 Dec 2025) guessed "Gemini 3 Flash is really the leaked 1.2T params, ultra sparse". BDTechTalks repeats this and adds an unsourced "5 to 30 billion" active range. It also says Google confirms Flash "relies on the Gemini 3 Pro foundation" (consistent with the model card). — [BDTechTalks](https://bdtechtalks.com/2025/12/20/gemini-3-flash/)
- For Gemini 3.5 Flash (a different model, about 3× the 3 Flash price), Hacker News user easygenes did "napkin math". The assumptions were TPU 8i serving with 288 GB HBM, a single chip with no tensor parallelism, a speed floor of about 280 tok/s, mostly FP4 weights, and DeepSeek-V4-level serving efficiency. The result was "~250–300B total, and 10–16B active", up to about 400B with TurboQuant KV compression. **This conflicts with the Nikolić ≥405B floor for the earlier 3 Flash.** — [HN comment](https://news.ycombinator.com/item?id=48202262); [GIGAZINE summary](https://gigazine.net/gsc_news/en/20260520-gemini-3-5-flash-parameter)
- EcoLogits `models.json` (modelled from leaks, benchmarks and price, with a 10–30% activation ratio) gives these values. gemini-2.5-pro: 2T total, 200–600B active. gemini-3.1-pro-preview: 1.2T, 120–360B. gemini-3.5-flash: 900B, 90–240B. No Gemini 4 entry was seen. — [EcoLogits models.json](https://github.com/mlco2/ecologits/blob/main/ecologits/data/models.json) (via `Narrowing closed model emission ranges/peer_methods_for_closed_models.md`)
- Aggregator spec pages (APXML, Convly, BenchLM) all list Gemini 4 Neon's parameters as undisclosed or "not sourced". — [APXML](https://apxml.com/models/gemini-4-neon); [Convly](https://convly.ai/model/gemini-4-neon/); [BenchLM](https://benchlm.ai/models/gemini-4-neon)

**Gemma open-weight anchors [disclosed, Google open models]**
- Gemma 4 (Apr 2026) comes in E2B, E4B, 12B, **26B A4B MoE (~3.8–4B active)** and **31B dense** sizes. Google calls the 31B "#3 open model" on Arena text. — [Gemma 4 blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/); [Gemma 4 model card](https://ai.google.dev/gemma/docs/core/model_card_4)
- A Hacker News commenter claimed Gemini 3.5 Flash is "inferior to the Gemma4 26B-A4B in every respect". This is an anecdote and not evidence. — [GIGAZINE](https://gigazine.net/gsc_news/en/20260520-gemini-3-5-flash-parameter)

**Google's per-prompt energy disclosure [disclosed, self-reported]**
- The median Gemini Apps text prompt in May 2025 used **0.24 Wh** comprehensive, split as 0.14 accelerators, 0.06 host CPU and DRAM, 0.02 idle and 0.02 PUE overhead. The narrow boundary is 0.10 Wh. No token count, model mix or interval is given. — [Elsworth et al., arXiv:2508.15734](https://arxiv.org/html/2508.15734v1); [Google Cloud blog](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference)
- Jegham et al. estimate "roughly 1.6–2.2 Wh for a medium Gemini prompt", an order of magnitude above Google's figure (as cited by Watershed). — [Watershed framework, fn 16](https://arxiv.org/pdf/2608.06733)
- SAIG's CLEER calibrates TPU and Gemini energy to the 0.14 Wh accelerator figure. It treats Gemini 2.0 Flash at 30–60% TDP, and its Gemini band is very wide (SD/mean ≈ 0.77). — (via `Narrowing closed model emission ranges/peer_methods_for_closed_models.md`)

### Inferences
- **Strength ranking of the evidence:**
  1. Model-card MoE and lineage statements: strong, but they carry no numbers.
  2. Nikolić floor of ≥405B for 3 Flash: moderate. It is one-sided and possibly capped at 405B.
  3. Bloomberg's 1.2T custom Gemini: moderate. It is credible reporting, but the model is not identified with any API SKU. The Nov 2025 timing coincides with Gemini 3 Pro and 3 Flash, so a 1.2T total fits either a 3 Flash-class model (as @scaling01 guesses) or a Pro-class model.
  4. IKP 2.5 Pro ~3T: moderate-weak. It is an older generation with a 10× interval.
  5. LifeArchitect 3T: weak and speculative.
  6. EcoLogits values: weak. They are price-modelled with an assumed 10–30% activation ratio, and that ratio is far denser than modern open MoEs (DeepSeek V3 at 5.5%, Kimi K2 at 3.2%, Gemma 4 26B-A4B at about 15%).
  7. HN 3.5 Flash napkin math: weak. It rests on a single-chip assumption.
  8. Aggregators: none.
- **0.24 Wh implies little about size [my calc]:**
  - 0.14 Wh of accelerator energy is 504 J per median prompt. If the median prompt were 300–1,000 total tokens, that is about 0.5–1.7 J per token at the accelerators. Batched MoE serving gives that whether active parameters are about 10B or about 100B.
  - The figure is a fleet median for Gemini Apps in May 2025, which was likely Flash-heavy and pre-Gemini 3. It cannot separate Pro from Flash, and it cannot be extrapolated to Gemini 4.
  - It is a sanity ceiling against wildly dense assumptions, not a size estimate.
- **Gemma is a floor, not a scale:** Gemma 4 31B dense and 26B-A4B are distilled small models. A paid Flash with a ≥405B floor is at least about 15× Gemma 4's largest total. Gemma therefore anchors only the bottom of the Flash-Lite range.
- **Lineage implication:** Every 3.x Gemini, including 3.5 Flash, is "based on" 3 Pro. If "based on" includes distillation into smaller MoEs (as with 1.5 Flash, which was online-distilled), then Flash totals sit below Pro, but not necessarily far below. The 405B floor and the 1.2T rumour both put Flash in the high hundreds of billions to low trillions.

### Gaps
- No Google statement of total or active parameters, expert count, depth or width for any Gemini 2.x, 3.x or 4 model.
- No Nikolić or IKP figure for Gemini 3 Pro, 3.1 Pro or any Gemini 4 model.
- Which API model, if any, the 1.2T Siri model corresponds to.
- I did not re-fetch the Gemini 1.5 and 2.5 reports in this session. The MoE, dense-Flash and Flash-8B statements come from prior knowledge of those reports.

---

## 2. What is Gemini 4 Neon's position in the lineup, and what size signals exist?

### Takeaway
Neon is the **middle tier of the Gemini 4 generation**: Carbon (hardest, long-horizon work) above it, Hydrogen (fast everyday execution) below it. It is "adapted from" Carbon, which is "based on" the large-scale sparse MoE Argon. Neon is priced at 75% of Carbon's standard output price and claimed to be much faster and cheaper per task. That points to a smaller or sparser derivative of a frontier MoE. Its observed speed matches Gemini 3.1 Pro's, so it is plausibly Pro-class in active compute.

### Cited Findings
- Google's blog (18 Nov 2026): "While Carbon tackles your hardest, long-horizon projects and Hydrogen handles fast everyday execution", Neon "balances depth and efficiency". It can orchestrate parallel Hydrogen sub-agents in Antigravity. — [Google blog: Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- Neon prices are $3 input, $15 output and $0.15 cached input per million tokens, with a 1M context and four thinking levels. At the default high level it has "a 32% lower cost per task than Carbon". At xhigh it is "costing 36%+ less per task than competing models at their highest setting". It ranks #3 on the Artificial Analysis Intelligence Index (61) and #1 on AA's Coding Agent Index (58.6). — [Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- Secondary coverage (search summary) reports two claims. Neon completes most tasks "roughly three times faster than Gemini 4 Carbon at approximately 60% lower cost". Neon costs twice as much as Hydrogen. Neon also replaced Argon in the model picker. I did not see these claims on Google's page. — [9to5Google](https://9to5google.com/2026/11/18/gemini-4-neon-announcement/); [Android Headlines](https://androidheadlines.com/2026/11/google-gemini-4-neon-release-pricing-features.html); [Root-Nation: "Carbon quality at Flash speeds"](https://root-nation.com/en/news-en/it-news-en/en-google-launches-gemini-4-neon-with-carbon-quality-at-flash-speeds/)
- VKTR calls Neon Google's "middle child". It repeats the 32% cost-per-task figure and gives no speed or size information. — [VKTR](https://www.vktr.com/ai-platforms/meet-gemini-4-neon-googles-middle-child-built-for-long-running-agents/)
- Carbon pricing: several aggregators report an introductory $2 / $10 per million tokens that ended on 30 Nov 2026, followed by **$4 / $20 from 1 Dec 2026**. One listing shows $1 / $5. These are not verified on Google's pricing page. — [Braindetox](https://braindetox.kr/en/posts/gemini_4_carbon_general_availability.html); [Orbilontech](https://orbilontech.com/gemini-4-carbon-pricing-explained/); [MetricNexus](https://metricnexus.ai/blog/gemini-4-carbon-benchmarks-pricing)
- Lineage: Argon is "a large scale sparse MoE" and a new frontier base. Carbon is "based on" Argon. Neon is "adapted from" Carbon. — [Argon card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf); [Carbon card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf); [Neon card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)
- No source gives Neon's parameter count. — [APXML](https://apxml.com/models/gemini-4-neon); [BenchLM](https://benchlm.ai/models/gemini-4-neon)

### Inferences
- **Neon is not the Gemini 4 flagship.** It is the efficient-frontier tier, the analogue of "Sonnet" to Carbon's "Opus", with Hydrogen as the Flash analogue.
- At $15 per million output, Neon sits just below the project's $20 flagship cut-off and above 3.1 Pro's $12.
- **Size signals:**
  1. Neon is a derivative of a "large scale" MoE.
  2. It is priced at 0.75× Carbon per token, yet claimed to be about 3× faster per task. Much of that gap is likely fewer thinking tokens, not a smaller model.
  3. Its observed speed of about 101 tok/s is nearly identical to 3.1 Pro's 108.
  4. Its AA intelligence score sits at the frontier.
  - Together these suggest **active parameters similar to or somewhat above 3.x Pro** on newer TPUs, and a total at least Pro-class.
- "Adapted from" may be a lighter change than distillation into a new architecture, for example post-training for speed and efficiency on the same or a pruned MoE. If Neon shared Carbon's weights, its size would equal Carbon's. The pricing gap (0.75×) is smaller than typical Opus/Sonnet-style gaps (about 1.7–5×), which is mildly consistent with Neon being close to Carbon in size.

### Gaps
- Carbon's and Hydrogen's AA output speeds, which would show whether Neon's speed advantage is per token or only per task.
- Google's official Carbon and Hydrogen prices, which were not opened directly.
- What "adapted from" means technically.
- No TPU generation is named for Gemini 4 serving.

---

## 3. How do public output speeds constrain active parameters on TPUs?

### Takeaway
Speeds give a **relative** signal but only a weak **absolute** one. Neon (101 tok/s) and 3.1 Pro (108) likely have similar active compute per token. 3 Flash (185) likely has about 0.4–0.7× Pro's active parameters. Single-stream speed cannot cap active parameters, because Google can shard each token's computation across many TPU chips with tensor or expert parallelism, and speculative decoding multiplies apparent speed.

### Cited Findings
- AA speeds as recorded by the project: Neon 101 tok/s (high) and 110 (xhigh); 3.1 Pro preview 108 (one AA page; a leaderboard column shows 132 with unclear meaning); 3 Flash preview 185 (218 at launch). Most of these come from search snippets or secondary reports, not AA pages opened directly. — `data/model_speeds.json`; [AA GPT-5.6 Sol vs Gemini 3.1 Pro](https://artificialanalysis.ai/models/comparisons/gpt-5-6-sol-medium-vs-gemini-3-1-pro-preview)
- Later Flash models are faster still on AA: Gemini 3.5 Flash (medium) about 191 tok/s, and Gemini 3.6 Flash about 304 tok/s in pre-launch testing. — [AA Gemini 3.5 Flash](https://artificialanalysis.ai/models/gemini-3-5-flash-medium); [AA Gemini 3.6 Flash article](https://artificialanalysis.ai/de/articles/gemini-3-6-flash-3-5-flash-lite-halving-time)
- The standard practitioner relation is decode speed ≈ (HBM bandwidth × MBU) / (active params × bytes per param). Batching, speculative decoding, KV-cache reads and kernel overheads all shift observed speed. — [AppScale calculator](https://appscale.blog/en/tools/llm-throughput-calculator); [DEV: MoE tokens/s](https://dev.to/alexfank/estimating-tokenss-for-mixture-of-experts-models-active-parameters-plus-a-routing-term-1oni)
- No published inverse method turns a closed model's tok/s into active parameters with an interval. — (project note `Narrowing closed model emission ranges/observable_bounds_and_aggregation.md`)
- TPU 8i has 288 GB of HBM per chip (per the HN estimate). Ironwood (TPU v7) has 192 GB HBM and about 7.4 TB/s per chip according to Google's April 2025 announcement. That bandwidth figure comes from prior knowledge and was not fetched in this session. — [HN comment](https://news.ycombinator.com/item?id=48202262); [Google Ironwood blog](https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/)

### Inferences
- **Per-chip calculation [my calc]:** On one Ironwood chip at FP8 (1 byte per param) with MBU 0.5–0.7, 101–108 tok/s needs active weights read per chip of about 7.4e12 × (0.5–0.7) / 105 ≈ **35–50B params' worth of bytes**, ignoring the KV cache.
  - With FP4 weights that becomes about 70–100B.
  - With tensor parallelism over N chips, the model's active parameters can be about N× larger at the same speed.
  - With speculative decoding (2–3 accepted tokens per step), the bound is multiplied again.
  - So ~100 tok/s is consistent with anything from about 20B to several hundred billion active parameters. **Speed does not usefully cap Pro or Neon active size.**
- **Relative ratios (same vendor, similar stack) [my calc]:**
  - Flash/Pro speed is 185/108 ≈ 1.7×. That is consistent with Flash having about 0.6× Pro's active parameters if both are memory-bound in the same configuration. Allowing for different shard counts and Flash's batch policy, I use about 0.3–0.7×.
  - Neon/3.1 Pro speed is 101/108 ≈ 0.94×. Neon is a year newer and probably runs on newer TPUs with more HBM bandwidth. Its active parameters are therefore plausibly **equal to or up to about 1.5–2× those of 3.1 Pro**, not smaller.
- **No strong lower bound from speed:** Very fast speeds (3.6 Flash at 304 tok/s) show that Google tunes Flash models for latency. 3 Flash's 185 tok/s does not imply a tiny model, given the ≥405B total floor and MoE sparsity.
- Caveats: AA medians mix effort levels and dates. Google's API is a single provider, so no cross-provider check is possible. Thinking tokens do not affect tok/s but do dominate per-task cost.

### Gaps
- Gemini 4 serving hardware and precision.
- Speculative-decoding use and acceptance rates for Gemini.
- Directly opened AA pages for Neon, 3 Pro preview and Carbon. The 3 Pro preview speed was not found in this session.

---

## Proposed brackets and size ordering (synthesis)

### Takeaway
All four models should get MoE brackets well above what list price implies. Totals are in the hundreds of billions to trillions, and active parameters are in the tens of billions to low hundreds of billions. The ordering is **Neon ≳ 3.1 Pro ≈ 3 Pro > 3 Flash** in active parameters. In total parameters, Flash may come close to Pro, because ultra-sparse MoE and the ≥405B floor make Flash a large-total, low-active model, not a "small" model.

### Cited Findings (inputs to the brackets; all cited above)
- Floor of ≥405B for 3 Flash total — [Nikolić v2](https://arxiv.org/html/2605.29223v2)
- 1.2T custom Gemini (Nov 2025) — [MacRumors / Bloomberg](https://www.macrumors.com/2025/11/05/apple-siri-google-gemini-partnership/)
- **[older generation]** Gemini 2.5 Pro IKP estimate of ~3.0T (0.94–9.6T) — [IKP v2](https://arxiv.org/html/2604.24827v2)
- Gemini 3 Pro ~3T — [LifeArchitect, speculative](https://lifearchitect.substack.com/p/the-memo-special-edition-gemini-3)
- EcoLogits values: 3.1 Pro 1.2T with 120–360B active, and 3.5 Flash 900B with 90–240B active — [EcoLogits](https://github.com/mlco2/ecologits/blob/main/ecologits/data/models.json)
- Speculative 3 Flash range of 1.2T total and 5–30B active — [BDTechTalks](https://bdtechtalks.com/2025/12/20/gemini-3-flash/)
- Speculative 3.5 Flash estimate of 250–300B (≤400B) total and 10–16B active — [HN](https://news.ycombinator.com/item?id=48202262)

### Inferences: proposed (total_b, active_b) brackets [inferred; not estimates of any one model]

| Model | Low | Mid | High | Main basis |
|---|---|---|---|---|
| Gemini 3 Pro preview | 1000 / 40 | 2000 / 90 | 4000 / 200 | MoE base of the 3.x family. It must be at least as large as 3 Flash (≥405B), so the low is set at about 1T, matching the Bloomberg 1.2T and the EcoLogits 1.2T. The mid sits between 1.2T and the ~3T values (IKP for 2.5 Pro, LifeArchitect for 3 Pro). The high keeps IKP's 2.5 Pro MoE refit (3.4T) inside. For active parameters, assuming 3–6% activation as in modern open MoEs gives about 40–200B; the mid of 90B is near Epoch's ~100B-active assumption for GPT-class flagships. |
| Gemini 3.1 Pro preview | 1000 / 40 | 2000 / 90 | 4000 / 200 | "Based on Gemini 3 Pro", with the same list price ($12) and a similar speed (108 tok/s). There is no evidence that it differs in size. |
| Gemini 3 Flash preview | 405 / 10 | 900 / 30 | 1500 / 60 | The low equals the Nikolić floor. The mid allows the 1.2T rumour and the EcoLogits 3.5 Flash value of 900B. The high is about 1.2T plus headroom. Active parameters are set at about 0.3–0.7× Pro from the 1.7× speed ratio, and the speculative 5–30B range is folded in. A low of 10B matches the HN 3.5 Flash range of 10–16B. |
| Gemini 4 Neon | 1000 / 40 | 2000 / 100 | 4500 / 250 | Neon is the middle tier of the newer Gemini 4 generation, adapted from Carbon, which is a derivative of a "large scale" MoE. Its price is above 3.1 Pro's ($15 against $12), and its speed matches 3.1 Pro on probably newer TPUs, which suggests active parameters equal to or above Pro's. If "adapted" means it shares Carbon's weights, it could be flagship-sized, so the high is raised. No direct evidence exists for any of this. |

- **Ordering (active):** Neon ≳ 3.1 Pro ≈ 3 Pro > 3 Flash (about 0.3–0.7× Pro). **Ordering (total):** Neon ≳ 3.x Pro ≥ 3 Flash, and Flash may be within about 2× of Pro. Neither Pro nor Flash is evidenced as smaller than its price tier implies. Flash is the model that list price misplaces most badly.
- **Compared with the current project table:**
  - The flagship tier (600/30, 1800/70, 3000/200) is close to the Pro and Neon brackets above. Using it for Pro and Neon (instead of the mid tier their price puts them in) would be a reasonable simplification.
  - The current Flash override to the mid tier (200/12, 700/35, 2000/90) has a low total below the 405B floor (the floor rule already raises it), active parameters that run high, and a slightly generous high total.
  - The Flash bracket above narrows active parameters toward 10–60B.
- Confidence: totals ±2× at best. Active parameters are less certain than totals for Neon and Pro. For Flash, active parameters are better constrained by its speed relative to Pro.

### Gaps
- None of the brackets rests on a direct measurement of the model itself, except the Flash floor and the speeds.
- 3.1 Flash-Lite, 3.5/3.6 Flash, Carbon, Hydrogen and Argon were not bracketed (out of scope). The data suggests 3.5 Flash is pricier than 3 Flash ($9 against $3 output) and may be larger in active parameters.
- 3 Pro preview's AA speed was not found in this session, so its bracket is copied from 3.1 Pro.
