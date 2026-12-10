# Lifetime tokens served per LLM: the denominator for amortising training emissions

Research date: 11 Dec 2026. Every figure has a date and is marked as a **rate** (per minute, day, week or month) or **cumulative**. Unit conversions use 1 day = 1,440 min and 1 month = 30 days. 1T = 10^12, 1 quadrillion (Q) = 10^15.

## 1. Aggregate token volumes disclosed by providers (to Dec 2026)

### Takeaway
By late 2026 the largest providers each served about 10^15 to 5×10^15 tokens **per month**. Google (all surfaces) disclosed 3.2 Q/month in May 2026, ByteDance about 180T/day (about 5.4 Q/month) in June 2026, and China nationally 140T/day in March 2026. OpenRouter alone routed 3.13 Q over the 12 months to Nov 2026, and its weekly volume rose about 46× in a year. Volumes are still growing 4× to 40× a year, so any lifetime figure depends heavily on the year a model is deployed.

### Cited Findings
**Google / Alphabet**
- Q3 2026 earnings call (28 Oct 2026), rate: "Our first-party model APIs are now processing nearly 32 billion tokens per minute … 40% more than last quarter and more than four times what we processed a year ago." The Gemini app had 1B+ MAU. — [Alphabet Q3 2026 CEO remarks](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/)
  - Arithmetic: 32e9 × 1,440 × 30 = **1.38×10^15 tokens/month (API only)**, or about 4.6×10^13 per day.
- Q2 2026 call (22 Jul 2026), rate: model APIs at about 22B tokens/min, up from 16B a quarter earlier (Q1 2026). Nearly 500 Cloud customers each processed more than 1T tokens in the prior 12 months (cumulative per customer). Gemma had been downloaded over 900M times in total, and Gemma 4 over 300M times since its April 2026 launch. — [Alphabet Q2 2026 CEO remarks](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/)
- Google I/O (19–20 May 2026), rate across all Google AI surfaces: **3.2 quadrillion tokens/month**, up from about 480T/month at I/O 2025 (about 7×). — [Digit, I/O 2026](https://www.digit.in/features/general/google-io-2026-sundar-pichai-gave-numbers-to-explain-rapid-ai-adoption); [Gigazine](https://gigazine.net/gsc_news/en/20260520-google-monthly-tokens-processed/)
- Oct 2025, rate: over 1.3 quadrillion/month across surfaces. The Decoder argued that much of this volume comes from AI Overviews and similar surfaces ("mostly window dressing"), not chat or API use. — [The Decoder](https://the-decoder.com/google-boasts-1-3-quadrillion-tokens-each-month-but-the-figure-is-mostly-window-dressing/)
- Series (all-surfaces monthly rate): about 480T (May 2025) → 980T (Jul 2025) → 1.3Q (Oct 2025) → 3.2Q (May 2026). The 980T point comes from the task brief and was not re-verified here. API-only rate: 16B/min (Q1 2026) → 22B/min (Q2) → 32B/min (Q3).

**OpenAI**
- DevDay 2025 (6 Oct 2025), rate: 6B tokens/min on the API platform. Arithmetic: 6e9 × 1,440 = 8.6×10^12/day, or about **2.6×10^14/month (API only)**. — [OpenAI DevDay 2025](https://openai.com/devday/2025/)
- I found no OpenAI figure for 2026 tokens per minute or tokens per day, and no ChatGPT (consumer) token total. Weekly-user figures in the search results (400M in Feb 2025, 910M in Jan 2026) came from a secondary blog and were not verified. — [Robonomics token tracker (secondary)](https://robonomics.substack.com/p/token-tracker-and-implications)

**Microsoft / Azure Foundry**
- FY25 Q3 (Jan–Mar 2025), cumulative for the quarter: "over 100 trillion tokens this quarter, up 5X", including 50T in the last month of the quarter (a monthly rate). FY25 (Jul 2024–Jun 2025), cumulative for the year: Foundry APIs processed over 500T. Since then Microsoft has published only customer counts: 250+ customers on track for more than 1T tokens/yr (Jan 2026), 300+ (Apr 2026), and 120,000 Foundry customers (FY27 Q1, Oct 2026). — [Microsoft FY25 Q3 transcript](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptFY25Q3); [FY25 Q4 transcript](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptQandAFY25q4); [FY26 Q2 transcript](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptQandAFY26q2) (figures taken from search summaries of these transcripts, not re-read in full)

**ByteDance / Volcano Engine (Doubao)**
- Rate: about 100B tokens/day (May 2024) → over 50T/day (late 2025) → over 100T/day (Mar 2026) → over 120T/day (2 Apr 2026, "doubled in three months") → **over 180T/day (Force conference, Jun 2026, internal plus external use, including the Doubao app)**. Arithmetic: 180e12 × 30 = 5.4×10^15/month. An aibase report gives "18 trillion" for the same event, which looks like a unit error. — [TechNode, Apr 2026](https://technode.com/2026/04/07/doubao-surpasses-120-trillion-daily-tokens-as-usage-doubles-in-three-months/); [KuCoin flash, Jun 2026](https://www.kucoin.com/news/flash/volcanic-engine-launches-doubao-2-1-with-daily-token-usage-exceeding-180-trillion); [CnTechPost, Mar 2026](https://cntechpost.com/2026/03/25/bytedance-daily-token-usage-tops-100-trillion-ai-race-heats-up)

**China, national**
- Rate: "daily average token consumption reached 140 trillion in March 2026", up from about 100B/day in early 2024 (more than 1,000×), attributed to the National Data Bureau. — [CGTN, 18 Jun 2026](https://news.cgtn.com/news/2026-06-18/China-builds-computing-network-as-AI-token-usage-skyrockets-1O4tgBLAnxS/p.html)
- Note: ByteDance's 180T/day (June) exceeds the national 140T/day (March). The two figures are three months apart and may define tokens differently.

**Alibaba / Qwen, DeepSeek, Anthropic, AWS Bedrock**
- I found no provider-level token totals for Alibaba Cloud, DeepSeek's first-party API, Anthropic or AWS Bedrock. The only visible volumes are on OpenRouter (see section 2). On OpenRouter, Qwen3.6-Plus passed **1.4T tokens/day** in Apr 2026, a single-model daily record at the time. — [People's Daily, 8 Apr 2026](https://en.people.cn/n3/2026/0408/c90000-20444562.html); [Towards AI (secondary)](https://pub.towardsai.net/qwen-3-6-plus-just-hit-1-trillion-daily-tokens-heres-why-developers-are-ditching-5-m-claude-for-530c2a2fa9f1)

**OpenRouter (aggregator, public data)**
- Cumulative: **Dec 2025–Nov 2026 total of 3.13 quadrillion tokens** and 209B requests, 25× the prior year's 127T (Dec 2024–Nov 2025).
- Weekly rate: 5.4T (week of 1 Dec 2025) → 182T (week of 9 Nov 2026, 39× year on year) → 250T (last full week of Nov 2026). Nearly half the year's tokens came in the last eight weeks.
- Agentic API keys sent 19% of tokens in Dec 2025 and 79% in Nov 2026. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)

### Inferences
- In 2026 the big platforms serve 10^14 tokens in about a day. Google all-surfaces: 3.2e15/30 = 1.07×10^14/day. ByteDance: 1.8×10^14/day. A model that holds even a few percent of a hyperscaler's traffic for a year serves well over 10^15 tokens.
- Growth of 4× (Google API, year on year) to 39× (OpenRouter, year on year) means a model's lifetime total is dominated by the traffic level at the time it is deployed. A denominator calibrated on 2024 usage (for example the Watershed 10^14 figure, derived from about 2024–25 ChatGPT usage) is likely 1–2 orders of magnitude too low for a 2026 frontier flagship.
- Headline totals mix surfaces with very different token economics: AI Overviews, agentic coding loops with heavy cached input, and chat. Cached and prefix tokens inflate token counts relative to compute. Watershed flags enterprise, KV and prompt caching as pushing the effective denominator down (see section 5).

### Gaps
- No 2026 OpenAI tokens-per-minute figure. The DevDay 2026 (29 Sep 2026) recap was not found with a token number.
- No 2026 Microsoft token totals, and no Anthropic, AWS Bedrock, Alibaba or DeepSeek first-party totals.
- The Google 980T (Jul 2025) point was not re-verified. No Google all-surfaces monthly figure after May 2026 was found; the Q3 call gave only the API-only per-minute rate.

## 2. Per-model token volumes (where visible)

### Takeaway
Per-model volumes are public only on OpenRouter, and there a hit model can take 20–50% of a 180–250T/week platform for a few weeks. Even on this single aggregator, a 2026 popular open-weight model serves 10^14 to 10^15 tokens. Usage shares decay within weeks of the next release. No first-party provider discloses tokens for a specific model.

### Cited Findings
- **DeepSeek** (4 weeks, 5 Oct–1 Nov 2026, cumulative): 230T tokens on OpenRouter, of which its two cheapest Flash releases took 84%. Arithmetic: 0.84 × 230T = **about 193T in 4 weeks** for two Flash variants. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- **DeepSeek V4.1 Flash 1017**, week of 9 Nov 2026: "nearly half of open-weight tokens", when open-weight was 73% of 182T. Arithmetic: 182T × 0.73 × about 0.5 ≈ **66T in one week** on OpenRouter alone. A daily snapshot shows V4.1 Flash 1017 at 35.4T for one day (date unclear). — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md); [OpenRouter rankings](https://openrouter.ai/rankings?view=day)
- **DeepSeek V4.1 Flash** (original): 28% of all tokens in the week of 5 Oct 2026, falling to about 10% two weeks later as the 1017 revision rose to about 20%. **DeepSeek V4 Flash 0731** still had about 2% of all OpenRouter tokens in mid-Nov 2026, even though DeepSeek retired V4 Flash from its own API in Sep 2026. Arithmetic: 0.02 × about 182–250T ≈ **4–5T/week of tail use after first-party retirement**. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- **GPT-5.6 Luna** (closed): peaked at 18% of all OpenRouter tokens in the week of 7 Sep 2026 and lost more than half that share by 21 Sep. Its trailing-30-day total was 35.5T in one leaderboard snapshot (date unclear). Four weeks after launch, 34% of launch-week users were still active, versus 11% of later cohorts. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- Trailing-30-day leaderboard snapshot (date unclear, about Aug–Sep 2026): DeepSeek V4 Flash 0731 at 50.7T, GPT-5.6 Luna at 35.5T, Hy3 at 29.9T. — [OpenRouter rankings](https://openrouter.ai/rankings?view=month)
- Week of 1 Dec 2025: the leader, Grok 4.1 Fast, had 652B tokens/week out of 5.4T. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- **Frontier closed models on OpenRouter are small:** among the top-10 Artificial Analysis models, only Claude Opus 5.5 and Sonnet 5.5 had more than 1% of tokens in Nov 2026. Opus 5.5 had 3.5% of software-implementation tokens, against 33% for DeepSeek V4.1 Flash 1017. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- **Small and older open-weight models:** Meta's Llama family had about one-third of OpenRouter open-weight tokens in Jan 2025 and below 0.1% by Nov 2026. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- **Concentration on new models:** the share of tokens going to models under 3 months old rose from 52% (Nov 2025) to 82% (Oct 2026). Models under 1 month old took 43% in Oct 2026. Models over 6 months old fell from 19% to 6%. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- Qwen3.6-Plus: more than 1.4T tokens/day on OpenRouter (Apr 2026). — [People's Daily](https://en.people.cn/n3/2026/0408/c90000-20444562.html)

### Inferences (illustrative lifetime arithmetic)
- **Popular open-weight model on OpenRouter alone (2026):** assume about 50T/week for 4 peak weeks, 15T/week for 8 weeks and 3T/week for 26 tail weeks. Then 200 + 120 + 78 ≈ **4×10^14 tokens**. Hosting on first-party APIs, other clouds and self-hosting comes on top and is unobserved. A plausible all-channel lifetime for a 2026 hit open-weight model is therefore about 10^15 (OpenRouter is one channel among many). This scenario is an illustration, not a disclosed number.
- **Frontier closed flagship (hyperscaler-served):** Google's API alone ran at 1.38×10^15/month in Oct 2026. If one model family tier held 20–50% of that for 12 months, it would serve 0.2–0.5 × 1.38e15 × 12 ≈ **3×10^15 to 8×10^15** API tokens. With consumer surfaces (3.2e15/month all surfaces in May 2026) the total is higher still. Model-level shares are not disclosed, so the 20–50% is an assumption.
- **Small open-weight (for example a Gemma or small Llama variant):** OpenRouter shows such models fall to negligible share, and Llama was below 0.1% of open-weight tokens by Nov 2026. Most use is local or self-hosted and invisible. Downloads (Gemma 4: 300M in about 3 months) are the only volume proxy, and no tokens-per-download conversion exists. Use about 10^12 to 10^14 as a wide, weakly grounded range.

### Gaps
- No first-party per-model token disclosure from any lab or cloud. The OpenRouter rankings snapshot dates in search results were unclear.
- OpenRouter's share of total market tokens is unknown, so its per-model numbers are lower bounds.

## 3. Model service lifetimes (deprecation and retirement schedules)

### Takeaway
Closed frontier API snapshots now typically live **about 12–16 months** from release to first-party retirement. The range runs from 4.5 months (GPT-4.5 preview) to about 3.5 years (GPT-4-0613). Cloud partners (Bedrock, Vertex) and the open-weight ecosystem keep serving models after the lab retires them. Traffic, however, concentrates heavily in a model's first 1–3 months, so effective lifetime is shorter than nominal availability.

### Cited Findings
**Anthropic** (release date taken from the date in each model ID; retirement dates from the deprecations page)
- Lifecycle stages are Active → Legacy → Deprecated → Retired. Anthropic gives at least 60 days' notice for public models and has committed to long-term preservation of weights. Retirement dates apply to Anthropic-operated platforms only; Bedrock and Google-managed Vertex "set their own retirement schedules". Sonnet 4.5 was retired on Anthropic's platforms on 30 Nov 2026 but is "available as a deprecated model on Amazon Bedrock". — [Anthropic model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- Release → retirement on Anthropic-operated platforms, from the same page:
  - Claude 3 Haiku: 7 Mar 2024 → 20 Apr 2026, about **25 months**
  - Claude 3 Opus: 29 Feb 2024 → 5 Jan 2026, about **22 months**
  - Claude 3.5 Sonnet: 20 Jun 2024 → 28 Oct 2025, about **16 months**
  - Claude 3.5 Haiku: 22 Oct 2024 → 19 Feb 2026, about **16 months**
  - Claude 3.7 Sonnet: 19 Feb 2025 → 19 Feb 2026, **12 months**
  - Claude Sonnet 4 and Opus 4: 14 May 2025 → 15 Jun 2026, about **13 months**
  - Claude Opus 4.1: 5 Aug 2025 → 5 Aug 2026, **12 months**
  - Claude Sonnet 4.5: 29 Sep 2025 → 30 Nov 2026, about **14 months**
  - Claude Opus 4.5: 1 Nov 2025 → 22 Jan 2027 (scheduled), about **14.5 months**
  - Current models carry "not sooner than" dates about 12 months after release, for example Opus 5.5 "not sooner than 22 Sep 2027" and Haiku 5.5 "not sooner than 7 Oct 2027".

**OpenAI** (release from the snapshot ID or known launch date; shutdown from the deprecations page)
- From [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations):
  - gpt-4-0314: Mar 2023 → 26 Mar 2026, about **36 months**
  - gpt-4 / gpt-4-0613: Jun 2023 → 23 Oct 2026, about **40 months**
  - gpt-3.5-turbo-0125: Jan 2024 → 23 Oct 2026, about **33 months**
  - gpt-4o-2024-05-13: May 2024 → 23 Oct 2026, about **29 months**
  - gpt-4o-2024-08-06: Aug 2024 → 14 Jan 2027, about **29 months**
  - gpt-4.5-preview: launched 27 Feb 2025, shut down 14 Jul 2025, about **4.5 months**
  - o1-preview: Sep 2024 → 28 Jul 2025, about **10.5 months**
  - o1-2024-12-17: → 23 Oct 2026, about **22 months**
  - gpt-5-2025-08-07 (and mini and nano): → 11 Dec 2026, about **16 months**
  - gpt-5.1-2025-11-13: → 1 Apr 2027, about **16.5 months**
  - gpt-5.4-nano-2026-03-17: → 1 Apr 2027, about **12.5 months**
  - "chat-latest" and codex aliases were retired faster: for example gpt-5.2- and 5.3-chat-latest on 10 Aug 2026, and gpt-5.4-cyber on 1 Oct 2026.
- The release dates above are taken from snapshot IDs and are approximate to the month. The gpt-4.5-preview launch date (27 Feb 2025) is general knowledge and was not cited on the page.

**Google Vertex AI**
- Stable GA models are available "for at least 12 months after release". Retirement dates may be extended but not brought forward. "Shorter-term" models get at least 45 days' notice. From [Vertex AI model versions](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions):
  - gemini-1.5-pro and flash -001: 24 May 2024 → 24 May 2025, **12 months**
  - -002 versions: 24 Sep 2024 → 24 Sep 2025, **12 months**
  - gemini-2.0-flash: 5 Feb 2025 → 1 Jun 2026, about **16 months**
  - gemini-2.5-pro and flash: 17 Jun 2025 → 20 Oct 2026, about **16 months**
  - gemini-3.6- and 3.7-flash (shorter-term): Jul and Aug 2026 → 28 Jan 2027, about **5–6 months**

**Academic summary**
- Bashir et al. (AWS/Amazon, ACM SIGENERGY Energy Informatics Review, Vol 6 Issue 2, July 2026), Table 2, release to deprecation or successor: GPT-3.5 Turbo about 16 months, Claude 2 about 13, Llama 2 about 14, GPT-4 about 25, Llama 3 13+ (ongoing). They recommend that an initial estimate assume **"13–25 months for frontier language models"**, with periodic true-ups. — [Bashir et al. 2026, Amortizing AI Training Carbon Footprint](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)

**Open-weight persistence**
- DeepSeek V4 Flash 0731 kept about 2% of all OpenRouter tokens in mid-Nov 2026, two months after DeepSeek retired it from its own API. — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- Open-weight usage overall still moves fast: the share of tokens on models over 6 months old fell from 19% to 6% between Nov 2025 and Oct 2026. — [same](https://openrouter.ai/state-of-ai-2026.md)
- Bashir et al. note that for open-source releases "total global usage may never be measurable". — [Bashir et al. 2026](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)

### Inferences
- **Nominal availability:** about 12–16 months is the modal first-party lifetime for 2025–26 frontier snapshots, with a floor of about 12 months set by Google's and Anthropic's minimum-life policies. OpenAI's 2023–24 models lasted 2–3.5 years, but those served legacy tails.
- **Effective (traffic-weighted) lifetime is much shorter.** On OpenRouter, 82% of tokens go to models under 3 months old, and peak shares halve within about 2 weeks of a competitor or successor release. For the estimator, a model's lifetime tokens are roughly its peak monthly volume × about 3–6 "peak-equivalent months", not its peak rate × 12–16 months. This is an inference from OpenRouter shares. First-party enterprise traffic may be stickier, but this is unmeasured.
- Partner clouds (Bedrock) and open-weight re-hosting extend the tail. That tail is small in token terms but nonzero: about 2% of OpenRouter for one retired DeepSeek model.

### Gaps
- The AWS Bedrock model lifecycle page was not fetched. Bedrock is known to keep models longer than Anthropic's first-party API (for example Sonnet 4.5), but specific Bedrock end-of-life dates were not collected.
- No data on how first-party traffic decays after a successor launches (outside OpenRouter).

## 4. Distillation and base-model reuse: allocating training across derivatives

### Takeaway
No convention exists yet. The two 2026 frameworks converge on these rules:
- The teacher's training emissions stay with the teacher.
- The student inherits only the teacher inference compute used to generate its distillation data.
- Base-model training should be reported once, by the trainer, with downstream fine-tuners adding only their own fine-tune and inference compute, or else allocated by declared share.

### Cited Findings
- Watershed (Bistline et al., 2026) treats distillation as an LCA co-product or open-loop recycling problem. "The teacher's inference compute during distillation is a measurable input to the student's training … However, the teacher's training emissions remain attributed to the teacher alone", by analogy with recycled aluminium. The authors note this rewards distillation as an emissions-reduction lever. Interim advice: "report training emissions as a separate line item rather than rolling them into a per-token operational figure." — [Bistline et al. 2026, Estimating GHG Emissions from AI Use (arXiv 2608.06733)](https://arxiv.org/pdf/2608.06733)
- Watershed also argues that the training numerator should go beyond the final run. Epoch AI's analysis of IPO filings finds that "final training runs account for a minority of total R&D compute". — [Bistline et al. 2026](https://arxiv.org/pdf/2608.06733)
- Bashir et al. (AWS, July 2026) on fine-tunes: "If every deployer of Llama 3 reports the full training cost, the same emissions are counted thousands of times." ISO 14044 allocation (physical, economic or system expansion) "none … map cleanly". The candidate approaches are:
  - (a) only the trainer reports training, and deployers report fine-tune plus inference
  - (b) the trainer publishes a per-download or per-API-call allocation factor
  - (c) each deployer reports a declared fraction
  
  None has been adopted. — [Bashir et al. 2026](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- Bashir et al. on continuous updates (RLHF refreshes): either treat each update as a new model, which gives discontinuities, or add update compute to the numerator and amortise it over the remaining lifetime, which requires recalculation. "No standard addresses this question." — [same](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)

### Inferences
- For a per-token estimator, option (a) is the most practical. Amortise the base model's training over the tokens of all derivatives where volume is known, or over the base model's own lifetime tokens as a conservative fallback that double-counts. Add the fine-tune or distillation compute (including teacher inference) only to the derivative.

### Gaps
- No paper found that quantifies how training should be split across a family (for example Flash, Pro and Lite variants distilled from one teacher), and no empirical data on teacher inference compute spent on distillation.

## 5. Published estimates of lifetime tokens or queries, and inference vs training shares

### Takeaway
The only explicit published lifetime-token assumption found is Watershed's **10^14 tokens (central), with 10^13–10^15 as the sensitivity range**. It is derived from about 100M DAU × about 500 tokens/query × about 2 years. Under that range, training is 5–83% of total emissions. Measured against 2026 disclosed volumes, 10^14 is about one day of Google's or ByteDance's total traffic. It suits mid-tier or short-lived models; 2026 frontier flagships plausibly reach 10^15–10^16.

### Cited Findings
- **Watershed white paper** (lead author John Bistline, with S. Ulissi, S. J. Davis (Stanford), S. Suh (Tsinghua) and others; about July 2026; arXiv 2608.06733). "Estimated model lifetime token volume: 10^14 tokens. Central estimate: 100 trillion tokens served over model lifetime. Highly uncertain; range of 10^13 to 10^15 explored below. Based on reported usage patterns for major frontier models (e.g., ~100M daily active ChatGPT users, ~500 tokens/query, ~2-year deployment)."
  - The numerator is 10,000 tCO2e, based on the Llama 3.3 model card's 11,390 tCO2e location-based figure.
  - This gives a training factor of **0.1 kgCO2e per million tokens** (hyperscaler default) and 0.5 kgCO2e/MTok for an "unknown provider", which reflects a smaller assumed lifetime token base.
  - "Training can be as little as 5% or as much as 83% of total emissions" across 10^13 to 10^15 tokens. In the case study, training is 32–56%, "an assumed lifetime token volume at the lower end".
  - Caching pushes the token estimate down, and agentic use pushes it up. — [Bistline et al. 2026](https://arxiv.org/pdf/2608.06733); [Trellis coverage](https://trellis.net/article/new-suggested-way-estimate-ai-emissions/)
  - Arithmetic check of their basis: 1e8 users × 500 tokens × 730 days = 3.65×10^13 at one query/user/day. Reaching 10^14 implies about 2.7 queries/user/day. The derivation is internally consistent with the stated inputs.
  - Check of the factor: 10,000 t / 1e14 tokens = 1e10 g / 1e14 = 1e-4 g/token = **0.1 kg per million tokens**, which matches.
- **Bashir et al. (AWS/Amazon, July 2026):** "boundary definition, functional unit selection, and lifetime forecasting can alter reported per-request emissions by an order of magnitude." Citing Scope3, traffic to ChatGPT rose 55% after the GPT-4o release, "retroactively shifting per-request training attribution by 40%". At billions of requests per day, forecasting error dominates; at millions, boundary choice dominates. Their worked table spans 10M–10B requests/day. They recommend token-based units for LLM-only deployments, plus an initial forecast, quarterly or annual true-ups and a final reconciliation at retirement. — [Bashir et al. 2026](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- **Mistral Large 2 LCA** (Jul 2025, with Carbone 4 and ADEME): "after 18 months of usage, Large 2 generated" 20.4 ktCO2e, 281,000 m³ of water and 660 kg Sb eq, as of Jan 2025. Training and inference are not split. The marginal figure is 1.14 gCO2e per 400-token Le Chat response. Outlets disagree on whether 20.4 kt is training-only or training plus 18 months of use. Mistral's page wording ("the footprint of training … after 18 months of usage") is ambiguous. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai); [Simon Willison](https://simonwillison.net/2025/Jul/22/mistral-environmental-standard/)
  - Implied inference tokens cannot be derived without the split. 18 months is the only explicit service-period figure in the LCA.
- **Google inference share:** Patterson (Google), 2022 slides: ML was under 15% of Google's energy use, split about **3/5 inference and 2/5 training** (2019–2021). — [Patterson, SLAC slides](https://ees2.slac.stanford.edu/sites/default/files/2023-12/10%20-%20Patterson.pdf). This is consistent with Patterson et al. 2022, "The Carbon Footprint of ML Training Will Plateau, Then Shrink" ([arXiv 2204.05149](https://arxiv.org/abs/2204.05149)).
- **Meta:** Wu et al., "Sustainable AI" (2022) report trillions of inferences per day at Meta and a 2.5× increase in inference infrastructure capacity. The search did not confirm the commonly quoted Meta power split (about 10:20:70 for data, experimentation/training and inference). — [Wu et al. arXiv 2111.00364](https://arxiv.org/pdf/2111.00364v1)
- Watershed's "emerging consensus" is that "Inference can dominate lifetime emissions for many models, especially as reasoning and agentic models become more prevalent." It also cites GPT-3.5 being superseded by GPT-4 as a case where "mid-life deprecation raises the per-token training intensity". — [Bistline et al. 2026](https://arxiv.org/pdf/2608.06733)

### Inferences: recommended ranges for the estimator
Central values are geometric-ish midpoints. All ranges are inferred and assume 2026 deployment conditions.

| Model class | Effective service life | Lifetime tokens (all channels) | Basis |
|---|---|---|---|
| Frontier closed flagship (hyperscaler or first-party, consumer plus API) | 12–16 months nominal; about 3–6 peak-equivalent months | **10^15–10^16, central about 3×10^15** | Google API 1.38e15/month (Oct 2026), all surfaces 3.2e15/month (May 2026); assumed 20–50% tier share. Watershed 10^14 is the low end. |
| Frontier closed, niche or premium tier (for example Opus-class, preview models) | 4–16 months | **10^13–10^15, central about 10^14** | Watershed central; Opus 5.5 had about 1–3.5% of OpenRouter in Nov 2026; GPT-4.5 preview lasted 4.5 months |
| Popular open-weight (2026 hit, for example DeepSeek V4.x Flash, Qwen, Kimi) | Peak 1–3 months, tail 6–12+ months | **10^14–10^15+, central about 5×10^14** | about 4×10^14 on OpenRouter alone (scenario arithmetic in section 2) plus unobserved hosting |
| Small open-weight (under about 10B, mostly local or self-hosted) | Years of tail; low volume | **10^12–10^14, central about 10^13** | Llama below 0.1% of OpenRouter open-weight tokens by Nov 2026; downloads are the only proxy; weakly grounded |

- Example sensitivity, using the Watershed numerator of 10,000 tCO2e:
  - 10^14 tokens gives 0.1 kgCO2e/MTok
  - 10^15 gives 0.01 kgCO2e/MTok
  - 10^16 gives 0.001 kgCO2e/MTok
- Year-of-deployment matters: a 2024-vintage frontier model at 2024 volumes (Google all surfaces about 0.48–1.3e15/month in 2025; OpenAI API 2.6e14/month in Oct 2025) sits about 3–10× lower than a 2026 model.
- Watershed's numerator (Llama 3.3 final run) understates frontier R&D compute, per their own Epoch AI citation. A larger numerator partly offsets a larger denominator.

### Gaps
- No Luccioni or de Vries crossover estimate was retrieved in this pass. For example, Luccioni et al. 2024, "Power Hungry Processing", report that inference overtakes training after about 10^8–10^9 queries for BLOOM-class models; this is from memory and was **not verified here**. The Mistral 18-month study gives no inference/training split.
- No lab has disclosed actual lifetime tokens for any model. Watershed: "a parameter no frontier model currently discloses".
- The Bistline et al. arXiv date and identifier (2608.06733) come from the PDF fetched. The Trellis article gives the release as mid-July 2026.
