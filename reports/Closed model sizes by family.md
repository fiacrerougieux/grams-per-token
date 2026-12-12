# Family rows fix what price tiers misplace

No closed-model maker has disclosed a parameter count for any model in use, so every number below is an inference. Even so, the evidence supports a per-family table that is narrower and better ordered than today's three list-price tiers. The best-supported mid points, as total / active parameters, are:

| Group | Family: total / active mid |
|---|---|
| Anthropic | Fable 5.x **3.5T / 150B**; Opus 5.5 **1.6T / 80B**; Opus 5 **1.6T / 100B**; Sonnet 5.5 **700B / 50B**; Haiku 5.5 **150B / 12B** |
| OpenAI | GPT-6 Astra **4.5T / 150B**; GPT-5.5 and GPT-5.6 Sol **2T / 70B**; GPT-5.2 **1.5T / 70B**; GPT-6 Sol **1.2T / 45B**; GPT-5.4 and GPT-5.6 Terra **1T / 35B**; both Lunas **200B / 12B**; GPT-5.4 mini **150B / 10B** |
| Google | Gemini 3 and 3.1 Pro **2T / 90B**; Gemini 4 Neon **2T / 100B**; Gemini 3 Flash **900B / 30B** |

`codex-auto-review` turns out to be a routing alias, not a model of its own. It ran GPT-5.4 until about 5 August 2026 and GPT-5.6 Luna after that.

The methods behind these figures are individually weak:
- Knowledge probes estimate **total** parameters within about 3.2× either way at 90%.
- Memorisation tests give only floors.
- Decode speed and price constrain **active** parameters only to about 4–5×, and only as ratios within one provider.

So the low-to-high spread in active parameters stays at 3.75–8× per family. The gain comes from where the brackets sit, not from narrowness. Price tiers misplace most of these families:
- Fable and Astra need a total ceiling well above the 3T flagship cap.
- Gemini Pro and Neon land in the "mid" tier at about a third of their evidenced size, and Gemini 3 Pro preview has no list price at all, so it falls into "unknown".
- Haiku 5.5 and the Lunas are priced 40–100× below their flagships, far beyond any plausible size ratio.
- `codex-auto-review` sits in a 30B-to-3T "unknown" bracket.

The fix is small. Add one named size row per family, point name patterns at those rows, and keep the price rule only as a fallback for unmatched models.

## No lab discloses a size, so four weak methods carry the table

Every vendor is silent. Anthropic has given no parameter count, architecture or expert count for any 5.x model ([Anthropic](https://anthropic.com/news/claude-fable-5-mythos-5)). OpenAI describes Sol, Terra and Luna only as "durable capability tiers" ([OpenAI GPT-5.6](https://openai.com/index/gpt-5-6/)). Google's model cards confirm only that each Gemini base is a **sparse mixture-of-experts** ([Gemini 3 Pro model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)). Aggregator spec pages list the parameters as undisclosed ([ApX](https://apxml.com/models/claude-fable-5); [APXML Neon](https://apxml.com/models/gemini-4-neon)). The table therefore rests on four outside-in methods, each with a known failure mode.

**Knowledge probes (IKP) are the only method that estimates a closed model's total size directly, and they are loose.** IKP fits factual-recall accuracy against log size on 93 open models. Its leave-one-out **90% prediction interval is 3.2× either way**, and it has only two calibration anchors above about 1T. For MoE, R² is 0.67 against total parameters but **0.41 against active**, so probes say almost nothing about active size ([IKP v2](https://arxiv.org/html/2604.24827v2)). Its readings are also non-monotone within a family: Opus 4.6 about 1.6T, Opus 4.7 about 738B and Opus 4.8 about 236B. The paper attributes this to refusals, not shrinkage. Version 1 had a scoring bug that inflated GPT-5.5 to 9.7T. An independent reproduction found the method "largely sound but overstated" and got about 1.5T for GPT-5.5 after fixing it ([LessWrong critique](https://gwern.net/doc/www/www.greaterwrong.com/ccc4495905f1cc2c878606a1ec05bf7bddd9a8b3.html)). The right use is a pooled family median for total parameters, never a single-version point.

**Memorisation bounds (Nikolić) are the only hard constraints, and they are floors.** The bound held for every one of 16 open MoE models tested, but it sat anywhere from **11% to 86% of true total size**. Bounds near 405B look capped by the largest dense baseline in the paper ([Nikolić v2](https://arxiv.org/html/2605.29223v2)). Floors relevant here are Opus 4.6 ≥433B, Sonnet 4.6 ≥405B, Haiku 4.5 ≥49B, Gemini 3 Flash ≥405B, GPT-5.4 ≥111B and GPT-5.4 mini ≥12B. They fix low ends and nothing else.

**Speed gives upper bounds on active parameters, and only within one provider.** No published fit inverts tokens per second into active parameters with a validated error. The same weights run about 1.7× faster on the fastest DeepSeek V4.1 Flash host than on the median one ([i10x](https://i10x.ai/news/ai-model-speed-index-december-2026-fastest-providers-uptime)). Amazon serves GPT-5.4 at 153–171 tok/s against OpenAI's 125–137 ([AA GPT-5.4 providers](https://artificialanalysis.ai/models/gpt-5-4/providers)). Speed also fails across tiers. Fable 5.2 streams faster than Opus 5.5 (106–109 against 90–97 tok/s), even though every other signal says it is larger ([AA Fable 5.2](https://artificialanalysis.ai/models/claude-fable-5-2)). Speed is therefore good for steps within a line, such as Opus 5 to 5.5, and as a rejection rule. It cannot set absolute sizes.

**Price tracks total parameters better than active, and closed-model markups blur both.** A fit for this project on 48 open-weight models, using OpenRouter endpoint prices from 12 December, found output price correlates with total parameters at r = 0.81 and with active parameters at only r = 0.49. Once total is in the model, active adds nothing ([OpenRouter endpoints API](https://openrouter.ai/api/v1/models/deepseek/deepseek-v3.2/endpoints)). Inverting price recovers total within 5.1× and active within 4.6× at the 90% level. Margins also differ widely: Anthropic's is reported at about 85% ([wolf.financial](https://wolf.financial/blog/anthropic-gross-margin)), while Epoch puts OpenAI's at about 30% ([Epoch](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)). That gap alone spans the fit's error, which is why CLEER excludes price from sizing altogether ([CLEER](https://reports.sustainableaigroup.com/CLEER-Tech-Report)). Price ratios *within* one vendor remain usable. Absolute price buckets, which is what the current table uses, are the weakest link.

**Everything else is weaker.** CLEER's capability nearest-neighbour method reaches about 85% coverage, but it reuses identical proxy sets for Opus 5, GPT-5.5 and GPT-5.6 Sol, so it resolves tiers, not versions ([CLEER data](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/cleer-dashboard-data.csv)). Logit-matrix extraction gave exact hidden widths in 2024 ([Carlini et al.](https://arxiv.org/abs/2403.06634)). Reasoning models no longer return logprobs ([OpenAI forum](https://community.openai.com/t/gpt-5-2-logprobs-support-removed/1378114)), so that route is closed. The only public per-model peer table, EcoLogits, conflicts with the floors: it puts Sonnet 5 at 293B total and Haiku at a dense 10–35B, below the 405B and 49B bounds ([EcoLogits models.json](https://github.com/mlco2/ecologits/blob/main/ecologits/data/models.json)).

Rumours such as "Mythos 10T" and "Opus 5T / Sonnet 1T" trace back to a blogger and a Musk post, with no method behind them ([NextBigFuture](https://www.nextbigfuture.com/2026/04/anthropic-and-xai-model-parameter-counts.html)). They are excluded from the mids.

| Method | What it constrains | Honest 90% error | Role in the table |
|---|---|---|---|
| IKP knowledge probes | Total | ~3.2× each way; worse above 1T and for refusal-heavy models | Mid of total, pooled per family |
| Nikolić memorisation | Total, lower bound only | Bound held 100%, but 11–86% of true size | Hard floor on low totals |
| Decode speed | Active, upper bound only | 1.7–10× host spread; ±30% for the same weights | Within-line ratios; reject implausible highs |
| List price | Total better than active | 5.1× (total), 4.6× (active), plus margin | Within-vendor ratios only |
| Capability kNN (CLEER) | Tier | ~85% coverage of a 5-proxy range | Cross-check |
| Rumours, single posts | Nothing reproducible | Unknown | Excluded from mids |

The way to combine these is in log space. Take precision-weighted log estimates and truncate them at the floors. IKP plus price gives a combined 90% factor of about **2.6×** if their errors are independent, and about 3.2× if they are fully correlated ([IPCC GPG Ch. 6](https://www.ipcc.ch/site/assets/uploads/2018/03/6_Uncertainty-1.pdf) recommends reporting both). For active parameters, no direct method beats about 4–5×. Active is therefore best set as total times an activation fraction from open MoEs (about 3–6% for frontier MoEs, up to about 15% for small ones), capped by speed and checked against within-vendor price ratios. The low and high in the table should be read as P5 and P95 of a lognormal, with total and active drawn at the same quantile.

## Anthropic's ladder runs Fable, Opus, Sonnet, Haiku in steps of about 2×, 2× and 4.5×

**Fable is the only Anthropic family with a direct 5.x estimate, and it breaks the flagship ceiling.** IKP reads Fable 5 at about **3.5T total (90% interval 1.1–11.2T)**, the highest probe accuracy of any model in the paper ([IKP v2](https://arxiv.org/html/2604.24827v2)). Anthropic says Mythos 5 is "the same underlying model as Fable 5" and that Mythos-class models "sit above our Opus class in capability" ([Anthropic](https://anthropic.com/news/claude-fable-5-mythos-5)). So Fable and Mythos share one row.

Fable's output price has been exactly 2× Opus's at every release: $50 against $25, then $40 against $20 ([Fable page](https://anthropic.com/claude/fable)). Its speed parity with Opus means Anthropic serves it on wider, costlier replicas, so speed does not bound it. The row is **1.2 / 3.5 / 8T total and 60 / 150 / 300B active**. The low total sits at IKP's 90% floor. The high stays below IKP's 11.2T upper bound and ignores the unsourced 10T figure. The active mid is about 1.9× Opus 5.5's, inside the 1.3–2.5× range that a 2× price and speed parity allow. Today's flagship tier (600 / 1,800 / 3,000B, 30 / 70 / 200B) caps Fable below its own probe point estimate.

**Opus 5.5 rests on the most independent lines of any Anthropic family, and its high active should fall from 200B to 150B.** Anthropic says Opus 5.5 "requires less compute to serve than Opus 5" and costs 40% less to run ([Anthropic](https://www.anthropic.com/news/claude-opus-5-5)). Artificial Analysis measures it at 90–97 tok/s ([AA Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5)). A bandwidth calibration from open MoEs on Vertex, applied to that speed, gives about 42–47B active at FP8, or 58–69B with FP4 experts. Allowing for speculative decoding raises that to about 65–170B ([unexcitedneurons](https://unexcitedneurons.substack.com/p/estimating-the-size-of-claude-opus)). For total size, the Opus 4.x probe series has a median of about 0.85T, with 1.6T as the reading least biased by refusals. Together these support **0.8 / 1.6 / 3T total and 40 / 80 / 150B active**.

**Opus 5 gets its own, heavier pair.** On the same service, Opus 5 runs at 74–77 tok/s against Opus 5.5's 96, a 26% gain close to Anthropic's ">30% faster" claim ([AA Opus 5](https://artificialanalysis.ai/models/claude-opus-5)). That implies Opus 5's active count is about 1.2–1.3× Opus 5.5's, giving **50 / 100 / 170B** on the same totals. This row should also cover Opus 4.5–4.8, which were priced identically. The project's `model_speeds.json` still records Opus 5 at 54 tok/s, from a comparison page with unmatched effort settings. It should move to about 76. A 54→96 jump would also be hard to square with Anthropic's own wording.

**Sonnet 5.5 is bigger than the mid tier's low end allows.** IKP puts Sonnet 5 at about **584B (183B–1.9T)** and Sonnet 4.6 at about 766B ([IKP v2](https://arxiv.org/html/2604.24827v2)). Nikolić floors Sonnet 4.6 at 405B, a bound that is probably capped ([Nikolić v2](https://arxiv.org/html/2605.29223v2)). Sonnet 5.5 is exactly half Opus 5.5's price, and Anthropic calls it "30%+ faster than Sonnet 5" ([Anthropic Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)). Artificial Analysis measures it at 136–146 tok/s, about 1.46× Opus 5.5 ([AA Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5)). The row is **350 / 700 / 1,500B total and 25 / 50 / 100B active**. The current mid tier's 200B and 12B lows are below every probe reading.

**Haiku 5.5 is the least evidenced Anthropic family, and its price is strategic, not a size signal.** There is no estimate of any kind for Haiku 5.5. The anchors are the Haiku 4.5 floor of ≥49B ([Nikolić v2](https://arxiv.org/html/2605.29223v2)), a measured 213–256 tok/s ([AA Haiku 5.5](https://artificialanalysis.ai/models/claude-haiku-5-5)), and a price of $0.50 per million output tokens up to 100K-token requests, against $5 for Haiku 4.5 ([Anthropic Haiku 5.5](https://anthropic.com/claude-haiku-5-5)). Haiku costs 1/40 of Opus's output price, a ratio no plausible size gap explains. Its AA Intelligence Index of 37 sits well above Haiku 4.5's level, which argues against the tiniest sizes. The row is **50 / 150 / 400B total and 4 / 12 / 30B active**. The 4B low is the gpt-oss-20b class.

Mid-to-mid ratios come out at Fable : Opus 2.2× total and 1.9× active, Opus : Sonnet 2.3× and 1.6×, and Sonnet : Haiku 4.7× and 4.2×. Those match the ordering every signal except speed supports.

## OpenAI's names map to five size classes, and the review alias is a Luna

**GPT-6 Astra is OpenAI's largest model and needs its own row.** OpenAI calls it "best model across the board" ([OpenAI GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna)). It is the slowest OpenAI model measured, at 43–48 tok/s, and GPT-6.2 Astra runs at 49 ([AA Astra](https://artificialanalysis.ai/models/releases/gpt-6-astra)). Its price is 4–5× GPT-6 Sol's. The only size estimate with any method behind it is a community post by @scaling01: **4.2T total "@120B"**, judged "unlikely to be smaller than 3T and larger than 6T", with about half of the layers claimed to be looped ([Digg relay](https://digg.com/ai/p7tapexy)). The method is unpublished.

Epoch puts Astra's training compute at about 9.4e26 FLOP ([Our World in Data](https://ourworldindata.org/how-much-computation-data-and-parameters-go-into-todays-ai-models)). At 120B active, that compute would imply about 1,000T training tokens. This mildly favours active parameters at or above 120B, or extra compute from looping. The ">10T Bel" figure is a social-media rumour that Wccftech itself labels as one ([Wccftech](https://wccftech.com/openais-bel-has-over-10-trillion-parameters-and-it-might-just-be-the-worlds-first-agi-threshold-base-model/)).

The research notes proposed a 10T high on the strength of that rumour. This report sets the high at **8T** instead, for two reasons: the rumour has no method, and the same treatment caps Fable, which has the same $40–50 price. The row is **2.5 / 4.5 / 8T total and 80 / 150 / 300B active**. If Astra really loops half its layers, its compute per token is about 1.5× what its active count implies. The mid-to-high span already covers that, so no separate multiplier should be added until the looping claim has a primary source.

**GPT-5.5 and GPT-5.6 Sol are one size class.** They launched at the same $5 / $30 price and run at the same speed: 66–72 tok/s for GPT-5.5 ([AA comparison](https://artificialanalysis.ai/models/comparisons/gpt-5-5-vs-gpt-5-4-mini)) and about 65 tok/s for GPT-5.6 Sol. The cleanest single constraint is Cerebras. It serves GPT-5.6 Sol at "up to 750 tok/s" with the same weights and precision as the standard endpoint, against GLM-4.7 (about 32B active) at 1,000 tok/s and gpt-oss-120b at 3,000 on the same service ([Cerebras](https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second)). That rules out several hundred billion active parameters. IKP reads GPT-5.5 at about 4.7T (1.5–15.1T), and the corrected reproduction gives about 1.5T ([IKP v2](https://arxiv.org/html/2604.24827v2); [LessWrong](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes)). The shared row is **0.8 / 2 / 5T total and 35 / 70 / 150B active**.

**GPT-6 Sol is a smaller second tier, not a successor flagship.** It runs at 97–121 tok/s, about 1.7× GPT-5.6 Sol, at a third of its price ([AA GPT-6 Sol](https://artificialanalysis.ai/models/releases/gpt-6-sol)). OpenAI says only that it was "trained with similar methods as GPT-6 Astra". There is no direct estimate, so the row is **0.5 / 1.2 / 3T total and 20 / 45 / 90B active**, derived from speed and price relative to GPT-5.6 Sol. The Astra : GPT-6 Sol mid ratio comes out at 3.3× in active parameters. That is slightly above the 2.5–3× that speed and price suggest, and consistent with the possible looping.

**GPT-5.4 and GPT-5.6 Terra share a row.** Terra launched at exactly GPT-5.4's $2.50 / $15 price. It runs at the same speed on OpenAI's API (112–127 against 125–137 tok/s), and OpenAI's Codex docs name it as GPT-5.4's replacement ([AA Terra](https://artificialanalysis.ai/ja/models/gpt-5-6-terra/providers); [Codex models doc](https://learn.chatgpt.com/de-DE/docs/models)). IKP gives GPT-5.4 about **1.1T (334B–3.4T)**, and Nikolić floors it at 111B. The row is **350 / 1,000 / 2,500B total and 15 / 35 / 70B active**.

**GPT-5.2 is the one OpenAI row built entirely by extrapolation.** Its price ($14 output) is near GPT-5.4's ([OpenAI model page](https://developers.openai.com/api/docs/models/gpt-5.2)), but it runs at roughly half the speed, 64–87 tok/s, which is flagship-like ([AA GPT-5.2](https://artificialanalysis.ai/models/gpt-5-2-medium/providers)). Its anchors are older: IKP puts GPT-5.1 at about 634B and GPT-5 at about 2T, and Epoch guesses GPT-5 at about 100B active ([Epoch](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)). The row is **0.6 / 1.5 / 3.5T total and 30 / 70 / 150B active**. It assumes GPT-5.2 continues the GPT-5 base, which no source confirms.

**The small tier splits into two near-identical rows.** GPT-5.4 mini has a floor of only ≥12B, runs at 179–189 tok/s, and lists at $4.50 output ([OpenAI docs](https://developers.openai.com/api/docs/models/gpt-5.4-mini)). Its row is **30 / 150 / 450B total and 3 / 10 / 25B active**, anchored at mid on gpt-oss-120b (117B total, 5.1B active) ([OpenAI gpt-oss](https://openai.com/index/introducing-gpt-oss/)). GPT-5.6 Luna replaced it in Codex. GPT-6 Luna runs at 151 tok/s at $0.50 output ([AA GPT-6 Luna](https://artificialanalysis.ai/models/gpt-6-luna)). Both Lunas take **40 / 200 / 600B total and 4 / 12 / 30B active**.

A name pattern matters here. GPT-5.6 Luna launched at $6 output, which would price it into "mid", before an 80% cut ([Scalevise](https://scalevise.com/resources/openai-gpt-5-6-luna-auto-review-pricing/)). Speed only caps these models, because OpenAI batches cheap tiers hard. GPT-6 Luna is just 1.4× faster than GPT-6 Sol despite a 20× price gap.

**`codex-auto-review` is a routing alias, and it is currently a Luna.** OpenAI stated in April 2026 that "Auto-review uses GPT-5.4 Thinking (low reasoning)" ([OpenAI](https://openai.com/safety-alignment/auto-review/)). From Codex CLI rust-v0.146.1, around 5 August, the hard-coded slug became `codex-auto-review`, which resolves to GPT-5.6 Luna through a server-side flag. That comes from secondary coverage, and no OpenAI announcement was found ([DEV Community](https://dev.to/alifar/openai-upgrades-auto-review-to-gpt-56-luna-as-it-pushes-lower-cost-ai-workflows-3fh5)). A December price list prices the alias exactly at Luna's $0.20 / $1.20, while an earlier snapshot showed GPT-5.4's price ([Bifrost](https://www.getmaxim.ai/bifrost/model-library/compare/openai/codex-auto-review)). This matters for footprints, because most of OpenAI's internal Codex Desktop tokens run in Auto-review mode ([LessWrong / OpenAI](https://www.lesswrong.com/s/JEFk6ZAmriogNqvKJ/p/Zh7C8LupqScAPyxau)).

The best mapping is by log date: use the GPT-5.4 row before 5 August 2026 and the Luna row after it. If the table must hold one row, use **40 / 200 / 1,000B total and 4 / 12 / 35B active**. Its high is widened to cover the GPT-5.4 period. That replaces today's "unknown" span of 30B to 3T, and it drops the mid active from 35B to 12B.

## Gemini models are larger than their prices say

**Google's lineage statements are firm, and its sizes are the most speculative in the table.** Gemini 3 Flash and 3.1 Pro are both "based on Gemini 3 Pro", a sparse MoE ([Gemini 3 Flash model card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Flash-Model-Card.pdf)). Gemini 4 Neon is "adapted from" Carbon, which is "based on" Argon, "a large scale sparse mixture-of-experts" ([Neon card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf); [Argon card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf)). IKP excludes Gemini 3.x because 3.1 Pro is one of its calibration landmarks, so no probe estimate exists for any current Gemini.

The numeric anchors are sparse:
- the Nikolić floor of **≥405B for Gemini 3 Flash**;
- Bloomberg's report of a **custom 1.2T-parameter Gemini** built for Siri, not tied to any API model ([MacRumors](https://www.macrumors.com/2025/11/05/apple-siri-google-gemini-partnership/));
- IKP's older-generation reading of **Gemini 2.5 Pro at about 3.0T (0.94–9.6T)** ([IKP v2](https://arxiv.org/html/2604.24827v2));
- LifeArchitect's speculative "around 3T" for 3 Pro ([LifeArchitect](https://lifearchitect.substack.com/p/the-memo-special-edition-gemini-3)).

**Gemini 3 and 3.1 Pro should get a flagship-scale row, not the mid tier.** The low total of about 1T matches the 1.2T report and must clear Flash's 405B floor. The mid of 2T sits between 1.2T and the ~3T readings. The high of 4T keeps IKP's 2.5 Pro MoE refit of 3.4T inside. Active parameters come from a 3–6% activation fraction, since speed cannot cap them on TPUs: 101–108 tok/s is consistent with anything from about 20B to several hundred billion active, depending on how many chips each token is sharded across. The row is **1 / 2 / 4T total and 40 / 90 / 200B active**, shared by 3 Pro and 3.1 Pro, which have the same price and speed.

One cross-check cuts the other way. Gemini 3.1 Pro streams at about the speed of GPT-6 Sol and Opus 5.5 ([AA comparison](https://artificialanalysis.ai/models/comparisons/gpt-5-6-sol-medium-vs-gemini-3-1-pro-preview)). Its 90B active mid therefore sits slightly above the speed-anchored rows for models at similar prices, and it is the softest active number in the table. Today the 3.1 Pro preview prices into the mid tier, and **3 Pro preview has no list price, so it falls into "unknown"**.

**Gemini 4 Neon is a middle tier but Pro-class or larger in compute.** Google places Neon between Carbon ("hardest, long-horizon projects") and Hydrogen ("fast everyday execution"). It prices Neon at $3 / $15, three-quarters of Carbon's output price ([Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)). That gap is much smaller than the 2× Opus–Sonnet step, so Neon may be close to Carbon in size. Its 101 tok/s matches 3.1 Pro's on what are probably newer TPUs. The row is **1 / 2 / 4.5T total and 40 / 100 / 250B active**, with the high raised in case "adapted from" means Neon shares Carbon's weights.

**Gemini 3 Flash is a large-total, low-active model.** The 405B floor rules out a small model. The 1.7× speed advantage over Pro (185 against 108 tok/s) implies about 0.3–0.7× Pro's active parameters. The row is **405 / 900 / 1,500B total and 10 / 30 / 60B active**. Against today's family override (the mid tier, floored at 405B), this lowers the active high from 90B to 60B. It should apply to `gemini-3-flash` only. Gemini 3.5 Flash costs 3× more and is probably larger, so later Flash versions should stay on the existing mid-tier fallback.

## Conclusion

The question the price tiers answer, "what does the vendor charge?", turns out to be a poor proxy for "how much compute runs per token". It fails in both directions. Strategic pricing makes Haiku, the Lunas and Gemini Flash look tiny. Premium positioning puts Fable and Astra under a ceiling their own estimates exceed. Where the evidence agrees across vendors, the family rows reproduce what price tiers were trying to capture: at about $40–50 output, Fable and Astra both land at about 150B active; at $20–33, Opus 5.5 and GPT-5.6 Sol land at 70–80B; at $10, Sonnet 5.5 and GPT-6 Sol land at 45–50B. Google is the exception, sized higher than its prices. That cross-vendor coherence is the best available sign that the rows are not just reshuffled guesses.

Width is a different matter. Per-family active spreads of about 4–8× are close to the floor that public methods allow. Because Fable, Opus and Sonnet are all sized from the same probe and price arithmetic, their errors move together. The Monte Carlo should therefore draw one shared size quantile per vendor, not independent quantiles per family. The single most useful new evidence would be a probe or memorisation run on the 5.5-generation Claude models, Fable 5.2, GPT-6 and Gemini 4. None was found.

## Proposed per-family table

Values are total / active parameters in billions. Low and high are P5 and P95, and total and active are drawn at the same quantile. Evidence grades are relative, not calibrated:
- **Moderate:** a probe estimate plus same-line speed and price.
- **Weak:** speed and price analogy only.
- **Speculative:** lineage and rumour.

Patterns match the OpenRouter-style ids produced by `usage_import.py`, in this order. The first match wins.

| # | Row (class) | Pattern | Low | Mid | High | Speed tok/s | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | codex-auto-review (small) | `^openai/codex-auto-review$` | 40 / 4 | 200 / 12 | 1,000 / 35 | Luna's | Weak; alias |
| 2 | gpt-astra (flagship) | `^openai/gpt-6(\.\d)?-astra` | 2,500 / 80 | 4,500 / 150 | 8,000 / 300 | 45 | Weak to speculative |
| 3 | gpt-6-sol (mid) | `^openai/gpt-6(\.\d)?-sol` | 500 / 20 | 1,200 / 45 | 3,000 / 90 | 110 | Weak |
| 4 | gpt-luna (small) | `^openai/gpt-(5\.6\|6(\.\d)?)-luna` | 40 / 4 | 200 / 12 | 600 / 30 | 151–175 | Weak |
| 5 | gpt-5.4-mini (small) | `^openai/gpt-5\.4-mini$` | 30 / 3 | 150 / 10 | 450 / 25 | 170 | Weak; floor 12 |
| 6 | gpt-terra (mid) | `^openai/gpt-(5\.6-terra(-pro)?\|5\.4)$` | 350 / 15 | 1,000 / 35 | 2,500 / 70 | 120–130 | Moderate |
| 7 | gpt-sol-5 (flagship) | `^openai/gpt-(5\.5\|5\.6-sol(-pro)?)$` | 800 / 35 | 2,000 / 70 | 5,000 / 150 | 64–70 | Moderate |
| 8 | gpt-5.2 (flagship) | `^openai/gpt-5\.2(-codex\|-chat)?$` | 600 / 30 | 1,500 / 70 | 3,500 / 150 | ~75 | Weak; extrapolated |
| 9 | claude-fable (flagship) | `^anthropic/claude-(fable\|mythos)-5` | 1,200 / 60 | 3,500 / 150 | 8,000 / 300 | 83 (5, 5.1); 108 (5.2) | Moderate total, weak active |
| 10 | claude-opus-5.5 (flagship) | `^anthropic/claude-opus-5\.5$` | 800 / 40 | 1,600 / 80 | 3,000 / 150 | 96 | Moderate |
| 11 | claude-opus-5 (flagship) | `^anthropic/claude-opus-(5\|4\.[5-8])$` | 800 / 50 | 1,600 / 100 | 3,000 / 170 | ~76 | Moderate; floor 433 (4.6) |
| 12 | claude-sonnet-5 (mid) | `^anthropic/claude-sonnet-5(\.5)?$` | 350 / 25 | 700 / 50 | 1,500 / 100 | 140 | Weak to moderate |
| 13 | claude-haiku (small) | `^anthropic/claude-(?:[0-9.]+-)?haiku` | 50 / 4 | 150 / 12 | 400 / 30 | 225 | Weak; floor 49 (4.5) |
| 14 | gemini-4-neon (flagship) | `^google/gemini-4-neon` | 1,000 / 40 | 2,000 / 100 | 4,500 / 250 | 101 | Speculative |
| 15 | gemini-3-pro (flagship) | `^google/gemini-3(\.1)?-pro-preview(-customtools)?$` | 1,000 / 40 | 2,000 / 90 | 4,000 / 200 | 108 | Speculative |
| 16 | gemini-3-flash (mid) | `^google/gemini-3-flash(-preview)?$` | 405 / 10 | 900 / 30 | 1,500 / 60 | 185 | Weak; floor 405 |
| 17 | (keep) flash-lite → `small` | existing | | | | | |
| 18 | (keep) other Flash → `mid` | existing | | | | | |

The least invasive implementation needs no change to `tier_pairs()`:
- Add each row as a named entry under `tiers`, with its `low`, `mid` and `high` pairs, a `class` field, a `basis` string and an `evidence` label.
- Point each `families` pattern at its row.
- Move `openai/codex-auto-review` from `models: "unknown"` to its row.
- Keep `flagship`, `mid`, `small` and `unknown` as fallbacks for unmatched models, together with `price_rule` and all existing `floors`.

Three code points then need updating:
1. **The subagent lever** in `report.py` tests `size_tier(...) == "flagship"` and swaps in the generic `"mid"` tier. It should test the row's `class` and swap in the same vendor's mid-class row (Sonnet for Claude, GPT-6 Sol for OpenAI).
2. **`test_report.py`** asserts the old tier names (lines 52–68 and 196) and needs new expectations.
3. **The `codex-auto-review` row** should switch to the GPT-5.4 row (#6) for calls dated before 5 August 2026, if the call date is passed to `size_tier()`.

Rows 1–3 and 9–11 depend on order, because the Astra and GPT-6 Sol patterns must match before the generic ones and Opus 5.5 must match before Opus 5.

`model_speeds.json` needs these additions, all from the Artificial Analysis pages cited above:
- Fable 5.2 at 108 and Fable 5 / 5.1 at 83;
- Sonnet 5.5 at 140 and Haiku 5.5 at 225;
- GPT-6 Luna at 151 and GPT-5.6 Luna at about 175;
- GPT-5.2 at about 75;
- Opus 5 corrected from 54 to about 76.

### What this changes in the current table

| Model(s) | Today (tier: low / mid / high, total / active) | Proposed | Effect on mid active |
|---|---|---|---|
| Fable 5, 5.1, 5.2; Mythos | flagship: 600/30, 1,800/70, 3,000/200 | 1,200/60, 3,500/150, 8,000/300 | 70 → 150 (×2.1) |
| Opus 5.5 | flagship | 800/40, 1,600/80, 3,000/150 | 70 → 80; high 200 → 150 |
| Opus 5, 4.5–4.8 | flagship | 800/50, 1,600/100, 3,000/170 | 70 → 100 |
| Sonnet 5, 5.5 | mid: 200/12, 700/35, 2,000/90 | 350/25, 700/50, 1,500/100 | 35 → 50 |
| Haiku 5.5, 4.5 | small: 30/3, 100/8, 400/25 | 50/4, 150/12, 400/30 | 8 → 12 |
| GPT-6, 6.2 Astra | flagship | 2,500/80, 4,500/150, 8,000/300 | 70 → 150 (×2.1) |
| GPT-5.5, GPT-5.6 Sol | flagship | 800/35, 2,000/70, 5,000/150 | 70 unchanged; high 200 → 150 |
| GPT-5.2, 5.2-codex | mid | 600/30, 1,500/70, 3,500/150 | 35 → 70 (×2) |
| GPT-6, 6.1, 6.2 Sol | mid | 500/20, 1,200/45, 3,000/90 | 35 → 45 |
| GPT-5.4, GPT-5.6 Terra | mid (5.4 floor 111) | 350/15, 1,000/35, 2,500/70 | 35 unchanged; high 90 → 70 |
| GPT-5.4 mini | small (floor 12) | 30/3, 150/10, 450/25 | 8 → 10 |
| GPT-5.6 Luna, GPT-6 Luna | small | 40/4, 200/12, 600/30 | 8 → 12 |
| codex-auto-review | unknown: 30/3, 700/35, 3,000/200 | 40/4, 200/12, 1,000/35 | 35 → 12 (×0.34) |
| Gemini 3.1 Pro preview | mid | 1,000/40, 2,000/90, 4,000/200 | 35 → 90 (×2.6) |
| Gemini 3 Pro preview | unknown (no list price) | 1,000/40, 2,000/90, 4,000/200 | 35 → 90 |
| Gemini 4 Neon | mid | 1,000/40, 2,000/100, 4,500/250 | 35 → 100 (×2.9) |
| Gemini 3 Flash preview | mid, floored: 405/12, 700/35, 2,000/90 | 405/10, 900/30, 1,500/60 | 35 → 30; high 90 → 60 |

The changes also have structural consequences:
- **The flagship ceiling lifts.** Fable and Astra exceed today's 3T / 200B cap. That cap stays only as the fallback for unmatched flagship-priced models such as Gemini 4 Carbon and Argon. Those two were not researched, and on the fallback they would sit below Neon's high, an ordering to fix when evidence arrives.
- **Unresearched models stay on the price fallback.** These are `gpt-6.1-terra`, which is listed in `list_prices.json` although the notes found no GPT-6 Terra; the high-priced `-pro` variants of GPT-5.4 and 5.5; Sonnet 4.x; and Gemini 3.5+ Flash.
- **The headline barely moves for Opus-heavy ledgers.** Opus 5.5 changes least (mid active +14%, high −25%), so a ledger dominated by it, like the year quoted earlier, should shift only modestly. Ledgers with Fable, Astra or Gemini Pro and Neon will rise. Ledgers heavy in Codex Auto-review will fall.
