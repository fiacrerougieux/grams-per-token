# Size, architecture and serving hardware of current Claude models (focus: Claude Opus 5.5)

Research date: 2026-12-11. Labels:
- **[disclosed]**: Anthropic or a vendor stated it.
- **[measured]**: a third party measured it, such as Artificial Analysis or OpenRouter.
- **[inferred]**: derived with a stated method.
- **[speculative]**: a guess with no reproducible method.

This builds on `research_notes/Recent arXiv approaches to learn from/closed_model_size.md`. IKP v2 and Nikolić v2 figures are summarised there and not repeated in full here.

Project baseline being narrowed: flagship tier = 600B–3T total, 30B–200B active. That is a 6.7× spread on active parameters.

## What sources say about Opus 5.5 / Opus 5 / Opus 4.x / Fable 5.x / Sonnet 5.x size

### Takeaway
Anthropic has disclosed no parameter count, architecture, expert count or hidden size for any Claude model, including Opus 5.5.

There is **no published estimate of any kind for Opus 5.5 or Opus 5**. That covers academic papers, Epoch, SemiAnalysis, Artificial Analysis and blogs. The closest anchors are three:
- IKP v2 total-parameter estimates for Opus 4.5–4.8, Sonnet 5 and Fable 5.
- Nikolić lower bounds for Opus 4.6 and Sonnet 4.6.
- One bandwidth-based blog estimate for Opus 4.5/4.6: about 93–112B active at FP8 and 1–3T total.

The only official size signal for Opus 5.5 is relative: Anthropic says it "requires less compute to serve than Opus 5".

### Cited Findings
**Anthropic statements on Opus 5.5 (released 22 Sep 2026)** — [Anthropic announcement](https://www.anthropic.com/news/claude-opus-5-5)
- No size or architecture details; no hardware named.
- "Opus 5.5 requires less compute to serve than Opus 5, and its pricing reflects that" **[disclosed, qualitative]**.
- Opus 5.5 "costs 40% less to run than Opus 5" at default settings on typical workloads **[disclosed]**.
- It "generates output more than 30% faster than Opus 5" **[disclosed]**.
- The platform docs list a 1M context window and 128K max output for Opus 5.5 — [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview). The news-page extraction found no context figure on that page.

**Academic black-box estimates (total parameters only; none cover Opus 5 or 5.5)**
- **IKP v2** (arXiv:2604.24827, v2 dated 5 Jul 2026, the latest version) **[inferred, total parameters, 90% PI about ±3.2×]** — [IKP v2](https://arxiv.org/html/2604.24827v2); version check at [arXiv abs](https://arxiv.org/abs/2604.24827)

  | Model | Point estimate | 90% interval |
  |---|---|---|
  | Opus 4.5 | ~892B | 279B–2.9T |
  | Opus 4.6 (think) | ~1.6T | 503B–5.1T |
  | Opus 4.7 (think) | ~738B | 231B–2.4T |
  | Opus 4.8 | ~236B | 74B–753B |
  | Sonnet 5 | ~584B | 183B–1.9T |
  | Fable 5 | ~3.5T | 1.1–11.2T |

  - In IKP's MoE-only refit, Fable 5 rises to about 4.0T.
  - IKP's own MoE fit on *active* parameters has R² of only 0.41, so IKP gives no active-parameter estimate.
- **Nikolić** (arXiv:2605.29223 v2) **[inferred lower bound]**:
  - claude-opus-4.6 ≥ 433B total.
  - claude-sonnet-4.6 ≥ 405B, though this may be capped by the baseline set.
  - Source: [arXiv](https://arxiv.org/html/2605.29223v2)
- **NightVision** (arXiv:2607.01313) reports no Claude results — [arXiv](https://arxiv.org/html/2607.01313v1)
- **LessWrong critique of IKP v1 (Sturb and LawrenceC):**
  - Corrected v1 figures put Opus 4.7 at about 1.1T.
  - Under other settings, the critique reports figures such as Opus 4.7 at 1.7T and GPT-5.5 at 7.6T. That shows how sensitive the result is to settings.
  - The critique calls IKP "an interesting idea and an early-stage study" **[inferred]** — [critique (archived)](https://gwern.net/doc/www/www.greaterwrong.com/ccc4495905f1cc2c878606a1ec05bf7bddd9a8b3.html)

**Bandwidth / throughput estimate (blog, 12 Mar 2026): "Estimating the Size of Claude Opus 4.5/4.6" (unexcitedneurons)** **[inferred]** — [Substack](https://unexcitedneurons.substack.com/p/estimating-the-size-of-claude-opus)
- **Method:** active bytes per token ≈ effective bandwidth ÷ tokens/s.
- **Calibration:** "effective bandwidth" was calibrated at **4.0–4.5 TB/s** from open MoE models served on Google Vertex:
  - DeepSeek V3.1: 37.55B active, 117 t/s, FP8 → 4.39 TB/s
  - GLM-4.7: 33.63B active, 132 t/s → 4.44 TB/s
  - Kimi K2 Thinking: 187 t/s → 4.17 TB/s
- **Speeds used (OpenRouter snapshot) [measured]:** Opus 4.6 43 t/s; Opus 4.5 40; Opus 4.1 24; Opus 4.0 23; Sonnet 4.6 51; Sonnet 4.5 41.
- **Active-parameter estimates:**

  | Model | FP8 | FP8 attention + FP4 experts |
  |---|---|---|
  | Opus 4.6 | **93–105B** | 127–154B |
  | Opus 4.5 | 100–112.5B | 137–165B |
  | Opus 4.0 / 4.1 | 167–196B | 228–288B |
  | Sonnet 4.6 | 78–88B | not extracted |
  | Sonnet 4.5 | 98–110B | not extracted |

- **Opus 4.6 total parameters, by assumed routing ratio:**
  - GLM-like 8:160: 1.05–1.38T
  - DeepSeek-like 8:256: **1.66–2.19T** (the author's most likely case)
  - Kimi-like 8:384: 2.47–3.27T
- **Author's view:** "I personally believe that Opus 4.5 is in the 1.5T to 2T range"; Opus 4/4.1 is about 5–6T.
- **Caveats the author gives:** possible speculative decoding or MTP, FP4, and unknown sparsity. Cross-provider speed comparisons are weaker.

**Community and press figures**
- **Hacker News, Opus 4.5 [speculative]:**
  - About 80 GB of active weights, from Bedrock decode speed.
  - Speculative decoding "might change [this] by maybe a factor of two".
  - Source: [HN 46038512](https://news.ycombinator.com/item?id=46038512) (via search snippet; thread not fetched)
- **Hacker News, Opus 4.6 [speculative]:**
  - "50–100B active, 800–1600B total" for Opus 4.6.
  - Another commenter said Opus 4.5 "aligns very well with 100B active".
  - Source: [HN 47319205](https://news.ycombinator.com/item?id=47319205) (via search snippet)
- **"~5T MoE" claim for Opus 4.6:**
  - Attributed to LifeArchitect.ai, with active parameters "undisclosed" **[speculative]** — [Buttondown](https://buttondown.com/dodatathings/archive/the-llm-parameter-lie-what-actually-matters-in/)
  - An evidence review treats the 5T figure as unconfirmed — [AIThinkerLab](https://aithinkerlab.com/claude-opus-5-trillion-parameters/)
- **Epoch AI:** I found no Epoch estimate for any Claude model's parameters.
  - Epoch's only comparable figure is GPT-5 at about 100B active, called comparable to "Claude Sonnet" **[speculative]** — [Epoch](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)

### Inferences
**Price history [inferred, consistent with the throughput estimates]**
- Opus 4/4.1 at $15/$75 → Opus 4.5–4.8 and Opus 5 at $5/$25 → Opus 5.5 at $4/$20.
- The 3× price cut at Opus 4.5 coincides with the blog's estimated drop in active parameters from about 170–196B to about 100–112B (FP8), and with OpenRouter speed rising from 23–24 to 40 t/s.
- So a large architecture change at Opus 4.5 to a smaller active count is the most coherent reading.
- Prices from the [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview).

**Opus 5.5 vs Opus 5 [inferred]**
- Anthropic's "less compute to serve" statement plus ">30% faster" plus a 20% price cut point to active parameters for Opus 5.5 that are **at most Opus 5's, and plausibly about 25–40% lower**.
- Other explanations are possible: better kernels, FP4, more speculative decoding, or newer hardware. The statement bounds compute per token, not parameters.

**Sonnet 5 [inferred]**
- IKP has Sonnet 5 at about 584B total. Sonnet 5/5.5 is priced at exactly half of Opus 5.5 ($2/$10 vs $4/$20).
- If price roughly tracks active compute within one vendor, Opus 5.5's active parameters are about 2× Sonnet 5.5's.
- This is a weak inference, because pricing is also strategic.

**Fable 5.x**
- Fable 5.x ($8–10/$40–50) and IKP's ~3.5–4T reading suggest Fable, not Opus, is Anthropic's largest served line.
- Opus 5.5 therefore sits below the top of the flagship range.

**Reading IKP's Opus series**
- IKP's non-monotone Opus series (4.6 at 1.6T, 4.7 at 738B, 4.8 at 236B) is most likely refusal or post-training noise.
- Its median across Opus 4.5–4.8 is about 0.8T, which is a reasonable "knowledge-equivalent" total for the Opus line.

### Gaps
- No source estimates Opus 5 or Opus 5.5 size directly, whether IKP v2, Nikolić v2, NightVision, Epoch, SemiAnalysis public material or AA.
- No hidden dimension, layer count or expert count is known for any Claude model.
- I did not fetch the HN threads in full; those figures come from search snippets.
- I did not obtain OpenRouter per-provider throughput for Opus 5.5: the providers page returned only prices.

## Observable constraints: speed, TTFT, price, fast mode

### Takeaway
Artificial Analysis measures Opus 5.5 at about **90–97 output tokens/s** (max/high effort) on the first-party API. That is roughly 2.2× the ~43 t/s OpenRouter recorded for Opus 4.6 in March 2026.

Anthropic itself says Opus 5.5 is >30% faster than Opus 5, and fast mode reaches up to 2.5× more.

Using the same calibrated "effective bandwidth" method as the Opus 4.6 estimate, 96 t/s gives:
- about **44B active at FP8**;
- about **60B active with FP4 experts**;
- about **90–130B** if speculative decoding inflates observed speed 1.5–2×.

TTFT figures (~330–360 s) are dominated by thinking and are useless for prefill-based sizing.

### Cited Findings
**Artificial Analysis output speed for Opus 5.5 [measured]**
- Max-effort model page: **96 t/s**, described as faster than the average of 84 for comparable models.
- Release pages: 96.6–97 t/s.
- Another max-effort page: 89.8 t/s.
- High effort: 90 t/s.
- Medium-effort provider page: 79 t/s.
- These figures come from the search-result summary of the AA pages, so snapshot dates are unknown — [AA Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5); [AA high](https://artificialanalysis.ai/models/claude-opus-5-5-high)

**AA provider comparison for Opus 5.5 (Intelligence Index tasks) [measured]** — [AA providers](https://artificialanalysis.ai/models/claude-opus-5-5/providers)

| Provider | Time per task (min) | First-answer-token (s) | Cost per task |
|---|---|---|---|
| Anthropic | 24.8 | 332.5 | $10.04 |
| Azure | 24.7 | 342.7 | $11.43 |
| Google Vertex | 25.1 | 362.2 | $11.79 |
| Amazon Bedrock | 25.4 | 358.1 | $10.04 |

- Per-provider tokens/s was not shown on the fetched page.
- The four providers are within about 3% of each other on time per task.

**AA leaderboard: first-answer-token and time per task (max effort) [measured]** — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)

| Model | First-answer-token (s) | Time per task (min) | Cost per task |
|---|---|---|---|
| Fable 5.2 | 247 | 41.8 | $26.54 |
| Opus 5.5 | 332 | 24.8 | $10.04 |
| Sonnet 5.5 | 247 | 32.5 | $10.02 |
| Haiku 5.5 | 168 | 14.7 | $0.41 |

**AA token use per Intelligence Index task (max effort) [measured]** — [AA article](https://artificialanalysis.ai/articles/claude-opus-5-5)
- Opus 5.5: about 119k output tokens, against about 73k for Opus 5 and about 78k for Fable 5.1.
- Cost per task is level with Opus 5's.
- AA does not give tokens/s in that article.

**Prices [disclosed]** — [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)

| Model | Input / output per MTok |
|---|---|
| Fable 5.2 | $8 / $40 |
| Fable 5 / 5.1 | $10 / $50 |
| Mythos 5.x | $8–10 / $40–50 |
| Opus 5.5 | $4 / $20 |
| Opus 5 | $5 / $25 |
| Opus 4.5–4.8 | $5 / $25 |
| Opus 4 / 4.1 | $15 / $75 |
| Sonnet 5 / 5.5 | $2 / $10 |
| Sonnet 4.x | $3 / $15 |
| Haiku 5.5 | from $0.10 / $0.50 |
| Haiku 4.5 | $1 / $5 |

- Opus 5.5 cache reads cost $0.20 (5% of input price).
- Third-party price check: on OpenRouter, Bedrock, Vertex and Azure charge $4/$20 globally and $4.40/$22 for in-region. A $8/$40 Anthropic row is probably fast mode — [OpenRouter](https://openrouter.ai/anthropic/claude-opus-5.5/providers)

**Fast mode [disclosed]**
- Opus 5.5 fast mode gives "up to 2.5x speed" at **$8 / $40** per MTok, 2× the base price — [Anthropic](https://www.anthropic.com/news/claude-opus-5-5)
- Docs say fast mode is the same model under a "faster inference configuration". It targets output tokens/s, not TTFT, and does not change capabilities — [Fast mode docs](https://platform.claude.com/docs/en/build-with-claude/fast-mode)
- Fast mode on Opus 4.8 cost "a third" of earlier models' fast mode — [changelog](https://claude.com/changelog/fast-mode-opus-4-8)
- I found no official statement of fast mode's hardware or of whether it uses speculative decoding. A dev.to post calls it "infrastructure-level prioritization" **[speculative]** — [dev.to](https://dev.to/sonim1/codex-fast-mode-vs-claude-fast-mode-whats-actually-different-2kf5)

### Inferences
**Bandwidth arithmetic for Opus 5.5 [inferred]**
- Effective bandwidth of 4.0–4.5 TB/s at 96 t/s gives 42–47 GB of active weights per token. That is:
  - about 42–47B active at FP8;
  - about 58–69B at 0.68–0.73 bytes per parameter (FP8 attention + FP4 experts).
- With speculative decoding or MTP raising observed speed by 1.5–2.5×, the implied active count rises to about **65–170B**.
- **Caveat:** the calibration came from open models on Vertex GPUs, while Anthropic's first-party stack runs largely on TPU and Trainium with a custom engine. Treat this as an order-of-magnitude anchor, not a measurement.

**Fast mode as a check [inferred]**
- Fast mode reaches up to 2.5× more tokens/s at 2× price, so an Opus 5.5 stream can run at about 240 t/s.
- Such speeds usually come from smaller batches, more chips per replica, or more aggressive speculative decoding.
- At 240 t/s, 200B FP8 active would need about 48 TB/s of effective per-stream bandwidth. That is feasible only with wide tensor or expert parallelism across many chips.
- So the 200B high end is not strictly ruled out by speed alone, but it is hard to square with Anthropic's "less compute to serve" claim and a $20/M price.

**Consistency with the Opus 4.6 estimate [inferred]**
- Same-method scaling from Opus 4.6 (43 t/s → 93–105B FP8) to Opus 5.5 at about 96 t/s gives about 42–47B FP8, if nothing but parameters changed.
- Two factors make 96 vs 43 an imperfect comparison:
  - The two numbers come from different measurement sources (AA vs OpenRouter).
  - Serving likely improved over 2026, for example Trainium3, TPU v7, FP4 and MTP.
- So the speed rise is best read as **"Opus 5.5 active ≤ Opus 4.6 active (~100B FP8)"** rather than a precise halving.

**Price per output token as an upper bound [inferred]**
- $20/M with Anthropic inference gross margins in the mid-60s (SemiAnalysis, see the hardware section) implies a serving cost of about $7 per M output tokens.
- That is consistent with roughly 50–150B active on modern accelerators.
- It is a weak bound, because the margin is a blend across models and input-heavy traffic.

**TTFT [inferred]**
- AA's first-answer-token values (~330 s) include adaptive thinking, so they cannot be used for NightVision-style prefill sizing.

### Gaps
- No tokens/s figures by provider (Bedrock vs Vertex vs first-party) for Opus 5.5. The AA providers page gives only time per task.
- No AA tokens/s figure was fetched for Opus 5, Sonnet 5.5 or Fable 5.2. The 404 on the AA comparison page prevented a same-source ratio.
- Whether AA's 96 t/s includes speculative-decoding gains is unknowable from outside.

## Serving hardware and implications for an active-parameter upper bound

### Takeaway
Anthropic serves Claude on three platforms (Trainium, Google TPU and NVIDIA GPUs) but publishes no inference split.

SemiAnalysis believes **most** Anthropic inference runs on Google Cloud TPUs. AWS says Trainium powers **>50% of all Bedrock token usage**, and 80–90%+ of Bedrock customers use Anthropic models.

Without a known per-replica chip count, hardware does not tighten the active-parameter upper bound beyond what speed and price already imply.

### Cited Findings
- **Anthropic's own position [disclosed]:**
  - Anthropic says it trains and serves Claude on AWS Trainium, Google TPUs and NVIDIA GPUs, matching workloads to the most suitable chips.
  - April 2026: an agreement for multiple GW of next-generation TPU capacity, coming online from 2027.
  - An earlier plan covered up to 1M TPUs and well over 1 GW in 2026.
  - Source: [Anthropic: Google/Broadcom compute](https://anthropic.com/news/google-broadcom-partnership-compute); [Anthropic: expanding Google Cloud TPUs](https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services?darkschemeovr=1)
- **Amazon commitment (20 Apr 2026) [disclosed]:** Anthropic will spend more than $100B over 10 years on AWS, with up to 5 GW of capacity and "significant Trainium3 capacity" coming online in 2026. This comes from a search summary quoting the announcement — [Futurum](https://futurumgroup.com/?p=89081)
- **SemiAnalysis, Nov 2025 [analyst estimate]:** "we believe that most of Anthropic's skyrocketing inference needs are served by Google Cloud". It also bought more than 1 GW of TPU capacity — [SemiAnalysis TPUv7](https://newsletter.semianalysis.com/p/tpuv7-google-takes-a-swing-at-the)
- **SemiAnalysis, Sep 2025 [analyst estimate]:** Trainium is attractive for inference and RL, and Anthropic runs a custom inference engine with custom kernels — [SemiAnalysis Trainium expansion](https://newsletter.semianalysis.com/p/amazons-ai-resurgence-aws-anthropics-multi-gigawatt-trainium-expansion)
- **SemiAnalysis, 27 May 2026 (free portion) [analyst estimate unless noted]:**
  - AWS CEO quote [disclosed]: "Trainium chips … now power more than 50% of Amazon Bedrock token usage" (Nov 2025).
  - Bedrock is about a $5.5B run-rate, with 80–90%+ of customers using Anthropic.
  - Anthropic inference gross margin is in the **mid-60s%**, up from 38% in 2025 and −94% in 2024.
  - Anthropic on Bedrock earns about $26M of revenue per MW (1Q26).
  - Source: [SemiAnalysis Bedrock mix](https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix)
- **SemiAnalysis Re:Invent, Dec 2026 (secondary summary):**
  - Covers Trainium3SR, a decode-focused inference chip.
  - Annapurna reportedly used Claude Opus to gain about 30% Trainium4 energy efficiency.
  - Source: [AI Weekly summary](https://aiweekly.co/alerts/annapurna-credits-claude-opus-for-30-trainium4-energy-gain)
- **Cross-platform speed:** AA shows Opus 5.5 time per task within about 3% across Anthropic, Azure, Vertex and Bedrock **[measured]** — [AA providers](https://artificialanalysis.ai/models/claude-opus-5-5/providers)

### Inferences
**Likely hardware mix for Opus 5.5 [inferred]**
- Most likely mostly TPU (v6e/v7 Ironwood) and Trainium2/3, with a GPU minority.
- For energy modelling, a TPU/Trainium-weighted mix is more defensible than Jegham's all-H100/H200 assumption.

**Why hardware does not bound active parameters [inferred]**
- Aggregate bandwidth scales with the number of chips per replica, which is unknown, so hardware alone cannot bound active parameters.
- A per-chip bound is possible only under an assumed replica size, and the speed-based inference above already folds that in through "effective bandwidth".
- The near-identical speeds across Bedrock (Trainium-heavy), Vertex (TPU) and Azure (GPU) suggest Anthropic tunes each platform to a common latency target. That fits deliberate SLO-matching rather than hardware-limited throughput, which further weakens hardware-based inversion.

### Gaps
- No public split of Anthropic inference by chip.
- No Anthropic statement on which hardware serves first-party API or fast-mode traffic.
- The SemiAnalysis detailed models are paywalled.
- HBM bandwidth and capacity specs for Trainium2/3, TPU v6e/v7 and B200/GB200 were not re-fetched this session. Take them from vendor spec sheets if they are needed for a per-chip roofline.

## Anthropic per-query / per-token energy disclosures

### Takeaway
Anthropic has published **no** per-query or per-token energy figure for any Claude model, and as of March 2026 no Scope 1–3 emissions either. Every Claude energy number in circulation is a third-party estimate.

### Cited Findings
- **No disclosure:** multiple sources report that Anthropic has not published per-query energy or water figures, and none appear in system cards. One notes no Scope 1, 2 or 3 reporting as of March 2026 — [search summary incl. Projet Celsius](https://projetcelsius.com/en/blog/claude-carbon-footprint/); [Simon Willison, AI energy tag](https://simonwillison.net/tags/ai-energy-usage)
- **Third-party estimates (not usable for validation) [inferred/speculative]:**
  - Jegham et al.: 0.95 Wh per short Claude 3.7 Sonnet query (see prior notes).
  - About 150 Wh (60–290 Wh) per heavy Claude Code prompt, attributed to Zeke Hausfather — [WindowsForum](https://windowsforum.com/windows-news.4/claude-code-heavy-use-estimated-at-150-wh-per-prompt.442045/)
  - About 76.2 Wh per agentic session on "Claude Fable 5" — [Tech-Insider](https://tech-insider.org/ie/chatgpt-vs-gemini-vs-claude-energy-use-2026/)
  - A dashboard estimating Claude, GPT and Gemini energy — [Computing](https://www.computing.co.uk/news/2026/ai/new-dashboard-estimates-energy-consumption-of-claude-gpt-and-gemini)
- **Relative serving-cost signals only [disclosed]:**
  - Opus 5.5 "requires less compute to serve than Opus 5".
  - Opus 5.5 "costs 40% less to run" — [Anthropic](https://www.anthropic.com/news/claude-opus-5-5)

### Inferences
- The only Anthropic-sourced quantity that constrains energy is the relative claim. Per-token serving compute for Opus 5.5 is below Opus 5's, plausibly by around 20–40% given the price cut and the speed-up.
- AA's 1.6× more output tokens per task for Opus 5.5 vs Opus 5 means energy *per task* may not fall even if energy per token does.

### Gaps
- No Anthropic Wh, gCO2e or PUE figure per model.
- No audited third-party measurement.

## Agreement across estimates and defensible low/mid/high for Opus 5.5

### Takeaway
On **active** parameters, the independent lines of evidence converge better than the current 30–200B prior implies:
- bandwidth from speed: about 45–65B before speculative-decoding correction, about 65–170B after;
- Opus 4.5/4.6 estimates: about 93–165B;
- Anthropic's statement that Opus 5.5 uses less compute than Opus 5;
- community guesses: 50–100B.

**Defensible active range: 40B / 80B / 150B (low / mid / high)**. That is a 3.75× spread instead of 6.7×.

On **total** parameters, the evidence is consistent with **0.8T / 1.6T / 3T**. The floor comes from the Opus-line Nikolić bound of about 433B, and IKP Opus-line points sit at about 0.7–1.6T. The ceiling of about 3T comes from the blog's high routing ratio; Fable at about 3.5–4T is likely the larger line.

### Cited Findings (evidence table)
| Line of evidence | Model | Active | Total | Label | Source |
|---|---|---|---|---|---|
| Bandwidth ÷ OpenRouter speed | Opus 4.6 | 93–105B (FP8); 127–154B (FP4 experts) | 1.05–3.27T (1.66–2.19T central) | inferred | [Substack](https://unexcitedneurons.substack.com/p/estimating-the-size-of-claude-opus) |
| Same | Opus 4.5 | 100–112.5B; 137–165B | 1.5–2T (author's belief) | inferred | same |
| Same | Opus 4/4.1 | 167–196B; 228–288B | ~5–6T | inferred | same |
| HN Bedrock speed | Opus 4.5 | ~80 GB of weights (±2× for speculative decoding) | — | speculative | [HN](https://news.ycombinator.com/item?id=46038512) |
| HN | Opus 4.6 | 50–100B | 0.8–1.6T | speculative | [HN](https://news.ycombinator.com/item?id=47319205) |
| IKP v2 | Opus 4.5 / 4.6 / 4.7 / 4.8 | — | 0.89T / 1.6T / 0.74T / 0.24T (each ±3.2×) | inferred | [IKP v2](https://arxiv.org/html/2604.24827v2) |
| IKP v2 | Sonnet 5; Fable 5 | — | 0.58T; 3.5T (4.0T MoE fit) | inferred | same |
| Nikolić v2 | Opus 4.6; Sonnet 4.6 | — | ≥433B; ≥405B | inferred lower bound | [arXiv](https://arxiv.org/html/2605.29223v2) |
| LifeArchitect via Buttondown | Opus 4.6 | undisclosed | ~5T | speculative | [Buttondown](https://buttondown.com/dodatathings/archive/the-llm-parameter-lie-what-actually-matters-in/) |
| AA speed (96 t/s) and the bandwidth method | Opus 5.5 | ~42–47B FP8; ~58–69B FP4 experts; ~65–170B with spec-decode correction | — | inferred (this note) | [AA](https://artificialanalysis.ai/models/claude-opus-5-5) |
| Anthropic | Opus 5.5 vs Opus 5 | less compute per token; >30% faster; 40% cheaper to run | — | disclosed (relative) | [Anthropic](https://www.anthropic.com/news/claude-opus-5-5) |
| Epoch (GPT-5, "comparable to Claude Sonnet") | — | ~100B | — | speculative | [Epoch](https://epochai.substack.com/p/notes-on-gpt-5-training-compute) |

### Inferences
**Proposed Opus 5.5 prior [inferred]**

| | Low | Mid | High |
|---|---|---|---|
| Active | 40B | 80B | 150B |
| Total | 0.8T | 1.6T | 3.0T |

- **Low active (40B):** matches the raw bandwidth arithmetic at FP8 with no speculative decoding. Going lower would need Opus 5.5 to be smaller than DeepSeek-V3-class active counts while topping AA's index, which is implausible.
- **Mid active (80B):** sits between the bandwidth result with modest speculative-decoding or FP4 correction (about 60–100B) and "≤ Opus 4.5/4.6's ~100B", reduced by Anthropic's "less compute than Opus 5" statement.
- **High active (150B):** covers the FP4-expert reading of Opus 4.5/4.6 (up to ~165B) and a 2× speculative-decoding inflation of the observed speed.
- **Dropping 200B is defensible:** it equals Opus 4/4.1's estimated active count at $75/M. That is hard to reconcile with $20/M, mid-60s% margins, 96 t/s and "less compute than Opus 5".
- **Total range:**
  - The 0.8T low sits above Nikolić's Opus 4.6 floor (433B) and near IKP's Opus 4.5/4.7 points.
  - 1.6T is the IKP Opus 4.6 point and the centre of the blog's DeepSeek-like routing case.
  - The 3T high is the blog's Kimi-like sparsity ceiling. Fable, not Opus, holds the IKP ~3.5–4T readings.
  - Raising the low from 600B to 800B is modest. Total parameters matter mainly for memory footprint and chip count, not decode FLOPs.

**Agreement between sources**
- **Active:** the active-parameter lines agree within about 2× (roughly 50–150B) once speculative decoding and FP4 are allowed for.
- **Total:** the total-parameter lines disagree by about 7× (0.24T IKP Opus 4.8 to 5T LifeArchitect). The IKP Opus 4.8 and LifeArchitect values are outliers, and without them the spread is about 0.7–3T.
- **Correlation:** every active estimate depends on assumptions about speculative decoding and quantisation, so the errors are correlated rather than independent. Do not treat their agreement as independent confirmation.

**Energy implication**
- Decode energy scales roughly linearly with active parameters, so 40–150B implies a 3.75× spread instead of 6.7×.
- Using 50–120B as the P10–P90 of a lognormal (median about 80B) would give a 2.4× central band. That is defensible only as a soft prior.

### Gaps
- No direct size measurement exists for Opus 5 or Opus 5.5.
- The key unknowns that could move the active estimate by 2× or more:
  - the speculative-decoding acceptance gain;
  - weight precision (FP8 vs FP4);
  - effective bandwidth per stream on TPU and Trainium vs the Vertex GPU calibration.
- A same-source (AA) tokens/s series for Opus 4.5 → 4.6 → 5 → 5.5 would allow a cleaner relative scaling than mixing OpenRouter March 2026 data with AA December 2026 data. Fetching AA's per-model pages for Opus 5 and 4.6 is the obvious next step.
