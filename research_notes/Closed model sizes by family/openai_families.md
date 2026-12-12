# OpenAI closed-model sizes by family (as of 2026-12-12)

Labels: **[disclosed]** = OpenAI or a serving partner states it; **[measured]** = third-party measurement; **[inferred]** = derived from cited numbers by a stated method; **[speculative]** = a guess, a rumour, or one person's unpublished model. This note builds on `research_notes/Narrowing closed model emission ranges/openai_model_sizes.md` (called "the earlier note" below). It does not repeat that note's price table, its Cerebras analysis or the energy report; it adds per-family evidence, new findings (Astra estimates, codex-auto-review routing, GPT-5.x speeds and prices) and the final brackets.

**Headline:** OpenAI has still disclosed no parameter count for any GPT-5.x or GPT-6.x model. Every bracket below is inferred from four things:
- knowledge-probe and memorisation estimates, which exist only for GPT-5 through GPT-5.5;
- one community estimate of Astra's size, plus a rumour;
- same-provider output speeds;
- price ratios.

## 1. What public evidence exists per family, and how strong is it?

### Takeaway
- **Direct size estimates** exist only for GPT-5, GPT-5.1, GPT-5.4, GPT-5.4 mini and GPT-5.5 (IKP knowledge probe and Nikolić lower bounds), plus one community estimate for GPT-6 Astra: 4.2T total "@120B", with a plausible range of 3–6T.
- **The "10T" Astra or "Bel" figure** is a social-media rumour with no named source.
- **GPT-5.6, GPT-6 Sol/Luna, GPT-6.2 and GPT-5.2-codex:** there is no direct estimate of any kind. Their sizes come only from speed and price analogies to the models that do have estimates.

### Cited Findings

**Official statements (all families)**
- OpenAI gives no parameter count, architecture or expert count for any current model. Its pages describe tiers only by capability and price **[disclosed absence]** — [OpenAI GPT-5.6](https://openai.com/index/gpt-5-6/); [OpenAI GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna); [The Batch on GPT-6.2](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- The GPT-5.4 mini model page says only "a faster, more efficient model designed for high-volume workloads". Its specs **[disclosed]**:
  - $0.75 / $4.50 per million input / output tokens
  - 400k context, 272k maximum input, 128k maximum output
  - knowledge cutoff 31 Aug 2025
  - Source: [OpenAI model docs](https://developers.openai.com/api/docs/models/gpt-5.4-mini)

**GPT-6 Astra (and GPT-6.2 Astra)**
- **Community estimate:** 4.2T total parameters "@120B" (read as 120B active; the page does not define it), with about 112 layers and "about 50% of them looped once".
  - The author's simulation most often returned 4.5–4.6T. They lowered the central figure because they "have a habit of overestimating model sizes", and they say it is "unlikely to be smaller than 3T and larger than 6T".
  - The method is not published. The poster is "Lisan al Gaib" (@scaling01 on X), and the post appeared about 74 days before capture, so roughly late September 2026.
  - The same poster says Sol, Luna and Opus 5.5 are *not* looped models.
  - **Strength:** weak to moderate. It is one person's unpublished model **[speculative]** — [Digg relay of the @scaling01 post](https://digg.com/ai/p7tapexy)
- **Looped transformer claim:** a quote attributed to SemiAnalysis, relayed on Digg, says Astra uses loop transformers to add depth without adding parameters. I could not find the primary SemiAnalysis article (it may be paywalled) **[speculative, second-hand]** — [Digg search result summary](https://digg.com/ai/p7tapexy)
- **"Bel" rumour:** a ">10T total parameters" base model that would underlie Astra and later GPT-6 models.
  - The only source is the social-media account @synthwavedd. Wccftech itself calls it a rumour (25 Aug 2026), and no active-parameter count is given **[speculative, rumour]** — [Wccftech](https://wccftech.com/openais-bel-has-over-10-trillion-parameters-and-it-might-just-be-the-worlds-first-agi-threshold-base-model/)
  - A router blog likewise calls "~10T MoE" an "unconfirmed rumor" from "leaks/industry reporting, not a model card", and notes that 10T could be "off by a factor" **[speculative]** — [teamorouter](https://teamorouter.com/blogs/gpt-6-astra-model-size)
  - Chinese outlets repeated the 10T figure in August 2026 **[unverified relay]** — [ifeng](https://tech.ifeng.com/c/8vT71PhsCZb); [36Kr](https://eu.36kr.com/en/p/3932942117682567)
- **Epoch AI training compute:** about 9.4e26 FLOP for GPT-6 Astra, the largest compute figure in Epoch's database **[inferred by Epoch]**.
  - One relay gives the method as at least 100,000 GB200s for about 90 days at 25% utilisation, and says BF16 rather than FP8 would mean about 5–7.5e26 — [Our World in Data](https://ourworldindata.org/how-much-computation-data-and-parameters-go-into-todays-ai-models); [FutureSearch relay](https://futuresearch.ai/app/p/a/rsi-largest-training-compute?idx=0)
  - Epoch reportedly also published GPT-6 parameter estimates and a pre-training-to-RL compute ratio of 5.35×. I could not retrieve the parameter figures; only a user critique of them was found — [Digg](https://digg.com/ai/fp9kc0vg)
  - Jensen Huang said 100,000 NVIDIA GPUs were used to train Astra — [PC Gamer](https://pcgamer.com/software/ai/jensen-huang-says-100-000-nvidia-gpus-were-used-to-train-openais-latest-model-gpt-6-astra-and-theres-already-plans-to-bring-quadruple-that-amount-of-hardware-online)
- **Speed:** 43–48 tok/s across effort levels; GPT-6.2 Astra 49 tok/s **[measured, Artificial Analysis]** — [AA](https://artificialanalysis.ai/models/releases/gpt-6-astra); [The Batch](https://www.deeplearning.ai/the-batch/astra-returns-after-safety-concerns/)
- **Price:** GPT-6 Astra $10 / $50; GPT-6.2 Astra $8 / $40 **[disclosed]**, as in the earlier note.

**GPT-6 / 6.1 / 6.2 Sol and GPT-6 Luna**
- OpenAI says only that Sol and Luna were "trained with similar methods as GPT‑6 Astra" **[disclosed]** — [OpenAI](https://openai.com/index/introducing-gpt-6-sol-and-luna)
- No size estimate of any kind was found.
- **Speeds [measured, AA]:**
  - GPT-6 Sol: 97–121 tok/s, about 110 typical.
  - GPT-6 Luna: 151 tok/s.
  - Sources: [AA Sol](https://artificialanalysis.ai/models/releases/gpt-6-sol); [AA Luna](https://artificialanalysis.ai/models/gpt-6-luna)
- **Prices [disclosed]:**
  - GPT-6 Sol and GPT-6.2 Sol: $2 / $10.
  - GPT-6 Luna: $0.10 / $0.50.
- No GPT-6.2 Sol speed was retrieved.

**GPT-5.6 Sol, Terra and Luna**
- No size estimate was found.
- **Sol:**
  - 65 tok/s on OpenAI's GPU API **[measured, relayed]**.
  - Up to 750 tok/s on Cerebras at the same weights and precision, against GLM-4.7 at 1,000 tok/s and gpt-oss-120b at 3,000 tok/s on the same service **[disclosed]** — [Cerebras](https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second)
- **Terra [measured, AA]:**
  - max effort: OpenAI 127.2 tok/s, Amazon 169.9 tok/s
  - medium: OpenAI 112–118 tok/s
  - non-reasoning: OpenAI 111.8 tok/s, Amazon 132.9 tok/s
  - Sources: [AA Terra max](https://artificialanalysis.ai/ja/models/gpt-5-6-terra/providers); [AA Terra medium](https://artificialanalysis.ai/ja/models/gpt-5-6-terra-medium/providers); [AA Terra non-reasoning](https://artificialanalysis.ai/models/gpt-5-6-terra-non-reasoning/providers)
- **Luna [measured, AA]:**
  - non-reasoning: OpenAI 159–179 tok/s, Amazon 150–214 tok/s
  - max: OpenAI 184–195 tok/s, Amazon 227–263 tok/s
  - high: OpenAI 163–189 tok/s
  - The release page shows 132 tok/s for high, which conflicts with the provider pages.
  - Sources: [AA Luna non-reasoning](https://artificialanalysis.ai/models/gpt-5-6-luna-non-reasoning/providers); [AA Luna max](https://artificialanalysis.ai/models/gpt-5-6-luna/providers); [AA Luna high](https://artificialanalysis.ai/models/gpt-5-6-luna-high/providers); [AA release](https://artificialanalysis.ai/models/releases/gpt-5-6-luna)
- **Terra as a successor to GPT-5.4 [disclosed or vendor]:**
  - Terra launched at $2.50 / $15, which is exactly GPT-5.4's price; it was cut to $2 / $12 after 30 July.
  - Vercel describes Terra as "comparable to the previous generation at half the cost".
  - A Codex doc says GPT-5.4 and GPT-5.4 mini leave Codex on 31 Aug 2026, and recommends replacing gpt-5.4 with gpt-5.6-terra and gpt-5.4-mini with gpt-5.6-luna.
  - Sources: [Bifrost price list](https://www.getmaxim.ai/bifrost/model-library/compare/openai/codex-auto-review); [Vercel](https://vercel.com/ai-gateway/models/gpt-5.6-terra-fast); [Codex models doc, German](https://learn.chatgpt.com/de-DE/docs/models)

**GPT-5.5**
- **IKP v2:** about 4.7T total (90% interval 1.5–15.1T). The original v1 claim was 9.7T **[inferred]** — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Reproduction by Sturb and LawrenceC (1 May 2026):** the method is "largely sound but overstated". Among the problems they found:
  - an undocumented floor on scores;
  - about 8% of the hard Wikidata questions and 25% of the researcher questions are ambiguous or wrong.
  - After corrections, the linear fit gives about 1.5T for GPT-5.5 and 1.1T for Claude Opus 4.7. The authors say these "should not be taken as true parameter counts" **[inferred]**.
  - Sources: [critique, gwern mirror](https://gwern.net/doc/www/www.greaterwrong.com/ccc4495905f1cc2c878606a1ec05bf7bddd9a8b3.html); [LessWrong](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes)
- **Speed [measured, AA]:** 66 tok/s (medium) and 71–72 tok/s (xhigh), against 179–189 tok/s for GPT-5.4 mini on the same comparison pages — [AA comparison](https://artificialanalysis.ai/models/comparisons/gpt-5-5-vs-gpt-5-4-mini); [AA medium](https://artificialanalysis.ai/de/models/comparisons/gpt-5-5-medium-vs-gpt-5-4-mini-medium)
- **Price:** $5 / $30, the same as GPT-5.6 Sol at launch **[disclosed, via a price aggregator]** — [Bifrost](https://www.getmaxim.ai/bifrost/model-library/compare/openai/codex-auto-review)

**GPT-5.4 and GPT-5.4 mini**
- **IKP v2:** GPT-5.4 is about 1.1T total (90% interval 334B–3.4T) **[inferred]** — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Nikolić memorisation lower bounds [inferred lower bound]:** gpt-5.4 ≥ 111B; gpt-5.4-mini ≥ 12B — [arXiv:2605.29223](https://arxiv.org/html/2605.29223v2)
- **GPT-5.4 (xhigh) speed [measured, AA]:**
  - OpenAI 125–137 tok/s, Azure 120–124 tok/s, Amazon 153–171 tok/s
  - summary figure about 133 tok/s
  - low effort about 97 tok/s against xhigh about 141 tok/s in one comparison
  - Sources: [AA providers](https://artificialanalysis.ai/models/gpt-5-4/providers); [AA es](https://artificialanalysis.ai/es/models/gpt-5-4/providers); [AA low vs xhigh](https://artificialanalysis.ai/models/comparisons/gpt-5-4-low-vs-gpt-5-4)
- **GPT-5.4 mini speed:** 179–189 tok/s [measured, AA] (see GPT-5.5).
- **Prices:** GPT-5.4 $2.50 / $15; GPT-5.4 mini $0.75 / $4.50 **[disclosed]**.

**GPT-5.2 and GPT-5.2-codex**
- **Price:** $1.75 / $14; batch $0.875 / $7. The snapshot is now deprecated in favour of GPT-5.6 **[disclosed]** — [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-5.2); [OpenRouter](https://openrouter.ai/models/openai/gpt-5.2-20251211)
- **Speed [measured, AA]:**
  - non-reasoning: 72.9 tok/s
  - medium: OpenAI 64.3 tok/s, Azure 75.6 tok/s
  - xhigh: OpenAI 74.7–87.5 tok/s, Azure 76.5–80 tok/s, Databricks 77.3 tok/s
  - Sources: [AA non-reasoning](https://artificialanalysis.ai/models/gpt-5-2-non-reasoning); [AA medium providers](https://artificialanalysis.ai/models/gpt-5-2-medium/providers); [AA ja](https://artificialanalysis.ai/ja/models/gpt-5-2/providers)
- **GPT-5.2-codex:** no speed, price or size data were found.
- **Adjacent anchors [inferred or speculative]:**
  - GPT-5.1: IKP about 634B.
  - GPT-5 (thinking): IKP about 2.0T.
  - GPT-5: Epoch about 100B active, from "price, speed, and prevailing industry trends" — [Epoch](https://epochai.substack.com/p/notes-on-gpt-5-training-compute)

**gpt-oss anchor (the only disclosed OpenAI MoE)**
- **gpt-oss-120b:** 116.8B total, 5.1B active (about 4%), top-4 of 128 experts.
- **gpt-oss-20b:** 20.9B total, 3.6B active (about 17%).
- Both use MXFP4 expert weights.
- IKP reads gpt-oss-120b at about 0.9× its true size **[disclosed; measured]**.
- Sources: [OpenAI gpt-oss](https://openai.com/index/introducing-gpt-oss/); [IKP v2](https://arxiv.org/html/2604.24827v2)

**Hidden-dimension extraction via the API**
- None exists for GPT-5.x or GPT-6.x. The last extractions were for the gpt-3.5 era (2024), and logprob and logit-bias access has since been restricted — [Carlini et al.](https://arxiv.org/abs/2403.06634)
- Treat this as **[absent]** evidence.

### Inferences

**How strong each type of evidence is**
- **Strongest (moderate):** the IKP reproduction and Nikolić bounds for GPT-5.4 and GPT-5.5, and the Cerebras "same weights, 750 tok/s" statement for GPT-5.6 Sol.
- **Weak:** the single community estimate for Astra (4.2T, range 3–6T).
- **Very weak:** the 10T "Bel" rumour. Even if true, it describes a base model whose relation to the served Astra checkpoint is unknown.
- **Cross-check against Epoch's compute figure [inferred]:** if pre-training is about 80% of 9.4e26 FLOP, then C ≈ 6·N_active·D gives:
  - D ≈ 1.0e15 tokens at 120B active;
  - D ≈ 4e14 tokens at 300B active.
  - The 120B case would mean about 1,000T tokens, which is implausibly many unless the training data is heavily repeated or synthetic. This mildly favours Astra active parameters **at or above 120B**, or looped compute that counts extra FLOPs per active parameter.
  - It is a weak constraint, because the compute figure is itself a hardware-based guess.
- **Effect of looping on energy:** if Astra loops about half its layers once, its FLOPs and weight reads per token are about 1.5× what its active parameter count suggests.
  - For energy modelling, an "effective active" figure of about 1.5× the active count would apply.
  - This also means Astra's slower decode overstates its parameter gap relative to Sol **[inferred from speculative premise]**.

**Which family each model belongs to**
- **GPT-5.6 Terra is GPT-5.4-class:** it launched at the same price as GPT-5.4, runs at the same speed (112–127 against 125–137 tok/s on OpenAI), and is the official Codex replacement for gpt-5.4. It most likely has a similar active size **[inferred]**.
- **GPT-5.6 Sol and GPT-5.5 are one size class:** same price ($5 / $30) and the same speed (64–65 against 66–72 tok/s) **[inferred]**.

### Gaps
- Epoch's GPT-6 parameter estimate was not retrievable.
- The primary SemiAnalysis article on looped Astra was not found.
- No IKP or Nikolić run exists for GPT-5.6, GPT-6.x or the Codex models.
- No GPT-6.2 Sol speed or GPT-5.2-codex data were retrieved.
- The Artificial Analysis figures differ between language versions of the same page, a sign of different snapshots; treat each as ±15%.

## 2. How do public output speeds constrain active parameters?

### Takeaway
Within OpenAI's own API, decode speed roughly tracks inverse active-weight bytes, but only loosely across tiers. Cheap tiers are batched harder, and Amazon and Azure serve the same weights 10–40% faster than OpenAI does.

Using the Cerebras-anchored GPT-5.6 Sol at about 60–80B active as the reference:

| Model | Active parameters |
|---|---|
| GPT-5.5 | about 50–100B |
| GPT-5.2 | about 50–100B |
| GPT-5.4 and GPT-5.6 Terra | about 25–50B |
| GPT-6 Sol | about 30–60B |
| GPT-6 Astra | about 90–200B |
| mini and Luna | about 10–30B, if serving were comparable |

The real mini and Luna figures are probably lower, because small models are batched harder.

### Cited Findings
- **Speeds on OpenAI's API (typical) [measured]:**

| Model | Speed (tok/s) |
|---|---|
| GPT-6 Astra | 43–49 |
| GPT-5.6 Sol | ≈65 |
| GPT-5.5 | 66–72 |
| GPT-5.2 | 64–87 |
| GPT-6 Sol | 97–121 |
| GPT-5.6 Terra | 112–127 |
| GPT-5.4 | 125–141 |
| GPT-6 Luna | 151 |
| GPT-5.6 Luna | 160–195 |
| GPT-5.4 mini | 179–189 |

  Sources are cited in section 1.
- **Same weights, different providers:** Amazon serves GPT-5.4 at 153–171 tok/s against OpenAI's 125–137, Terra at 170 against 127, and Luna at 214–263 against 179–195. Speed therefore carries a ±30% serving factor unrelated to size **[measured]** — [AA GPT-5.4 providers](https://artificialanalysis.ai/models/gpt-5-4/providers); [AA Luna max](https://artificialanalysis.ai/models/gpt-5-6-luna/providers)
- **Effort level barely changes tok/s:** Astra runs at 43–48 tok/s from low to max effort. GPT-5.4's low-versus-xhigh gap (97 against 141) is the exception, and probably reflects snapshot differences **[measured]** — [AA Astra](https://artificialanalysis.ai/models/releases/gpt-6-astra)
- **Cerebras anchor:** GPT-5.6 Sol reaches up to 750 tok/s against GLM-4.7 (355B total / 32B active) at 1,000 tok/s and gpt-oss-120b at 3,000 tok/s — [Cerebras](https://cerebras.ai/blog/how-cerebras-serves-gpt-5-6-sol-at-up-to-750-tokens-per-second)

### Inferences
**Speed ratios against GPT-5.6 Sol on OpenAI's API, inverted into active-parameter ratios [inferred]**

The method assumes decode is bandwidth-bound at similar batch size and hardware. The ratio is reliable only to about ±50%, given the ±30% provider spread.

| Model | Speed ratio vs GPT-5.6 Sol | Active vs GPT-5.6 Sol | Active (if Sol ≈ 70B) |
|---|---|---|---|
| Astra | 45/65 ≈ 0.7 | ≈1.4× | ≈100B |
| GPT-6 Sol | 110/65 ≈ 1.7 | ≈0.6× | ≈40B |
| GPT-5.4 and Terra | 125/65 ≈ 1.9 | ≈0.5× | ≈35B |
| GPT-5.4 mini and 5.6 Luna | 180/65 ≈ 2.8 | ≈0.35× | ≈25B |
| GPT-6 Luna | 151/65 ≈ 2.3 | ≈0.45× | ≈30B |

- **Speed is only an upper bound for mini and Luna.** The 2.8× speed gap understates the size gap, because OpenAI batches cheap models aggressively; the Astra/Sol-6 page shows Luna-6 only 1.4× faster than Sol-6 despite a 20× price gap. Treat 25–30B active as the *high* case, and use price and the gpt-oss analogy for the mid case.
- **Astra might be read even larger, or smaller.**
  - Hardware: if Astra runs on newer GB300 or NVL72 racks with wider tensor parallelism, its 45 tok/s understates its size.
  - Looping: if Astra loops layers, the same speed corresponds to fewer parameters.
  - These two effects push in opposite directions. Keep Astra's active-parameter bracket wide, at 80–300B.

## 3. Is Astra the largest tier, and where do Luna and Terra sit?

### Takeaway
**Yes. Astra is the largest tier.** OpenAI calls it "best model across the board" and prices it 4–5× Sol-6. It is the slowest OpenAI model measured.

The ordering within a generation is **Astra > Sol > Terra > Luna**. The four names are only partly comparable across generations:

| Name | What it is |
|---|---|
| GPT-5.6 Sol | the GPT-5.6 flagship, about GPT-5.5-sized |
| GPT-6 Sol | a second tier, smaller and faster than GPT-5.6 Sol |
| Terra | GPT-5.4-sized, about half of GPT-5.6 Sol in active parameters |
| Luna | the mini or small tier (replaces gpt-5.4-mini) |

No GPT-6 Terra exists.

### Cited Findings
- **OpenAI's descriptions [disclosed]:**
  - Sol, Terra and Luna are "durable capability tiers"; Sol is the flagship, Terra is for everyday work and Luna is the most cost-efficient — [OpenAI GPT-5.6](https://openai.com/index/gpt-5-6/)
  - In GPT-6, Astra is "best model across the board", above Sol, and Luna is the cheapest — [OpenAI GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna)
- **gpt-5.6 alias:** the developer docs say the `gpt-5.6` alias routes to gpt-5.6-sol, and recommend gpt-5.6-luna "for efficient, high-volume workloads" **[disclosed]** — [OpenAI GPT-5.6 guide](https://developers.openai.com/api/docs/guides/gpt-5.6)
- **Codex replacements:** gpt-5.4 → gpt-5.6-terra and gpt-5.4-mini → gpt-5.6-luna **[disclosed]** — [Codex models doc](https://learn.chatgpt.com/de-DE/docs/models)
- **Launch output prices [disclosed]:**

| Generation | Tier | Output price ($/M) | Ratio to Luna |
|---|---|---|---|
| GPT-5.6 | Sol | $30 | 5 |
| GPT-5.6 | Terra | $15 | 2.5 |
| GPT-5.6 | Luna | $6 | 1 |
| GPT-6 | Astra | $50 | 100 |
| GPT-6 | Sol | $10 | 20 |
| GPT-6 | Luna | $0.50 | 1 |

- **Luna price cut:** GPT-5.6 Luna was cut 80% on 30 July to $0.20 / $1.20 **[disclosed]** — [Scalevise](https://scalevise.com/resources/openai-gpt-5-6-luna-auto-review-pricing/)
- **Looping applies only to Astra:** the @scaling01 estimate claims Sol and Luna are not looped and Astra is **[speculative]** — [Digg](https://digg.com/ai/p7tapexy)

### Inferences

**Size ratios between tiers (active parameters) [inferred]**

| Comparison | Price ratio (upper bound on cost ratio) | Speed ratio | Recommended |
|---|---|---|---|
| Astra : GPT-6 Sol | 4–5 | 2.2–2.7 | ≈2.5–3× |
| GPT-5.6 Sol : Terra | 2 | ≈1.9 | ≈2× |
| GPT-5.6 Sol : GPT-5.6 Luna | 5 at launch | ≈2.8 | ≈4–6× |
| GPT-6 Sol : GPT-6 Luna | 20 | ≈1.4 | ≈3–5× |

The Sol : Luna recommendations lean towards price rather than speed, because of batching. The GPT-6 Sol : Luna price ratio mostly reflects margin and positioning.

**Totals:** assume each tier keeps a similar active fraction, about 3–6% for flagships and 5–15% for small models (from gpt-oss). Total parameters then scale roughly with active parameters, though small tiers are relatively denser.

**Cross-generation [inferred]:**
- GPT-6 Sol is about 0.6× GPT-5.6 Sol in active parameters. It is half the price and 1.7× the speed.
- GPT-6 Luna and GPT-5.6 Luna are similar. GPT-6 Luna is slightly slower and is priced below GPT-5.6 Luna's promotional price.

## 4. What is codex-auto-review?

### Takeaway
`codex-auto-review` is a **routing alias, not a distinct model**:
- **April 2026 (official):** the Auto-review reviewer was **GPT-5.4 Thinking at low effort**.
- **From about 5 August 2026 (Codex CLI rust-v0.146.1):** the hard-coded gpt-5.4 slug was replaced by `codex-auto-review`, which resolves through a server-side feature flag to **GPT-5.6 Luna**.
- **December 2026:** a third-party price list prices codex-auto-review exactly at GPT-5.6 Luna's price.
- OpenAI can re-point the alias at any time; a move to GPT-6 Luna was not found but is possible.

### Cited Findings
- **OpenAI's alignment blog (30 Apr 2026):** "Auto-review uses GPT-5.4 Thinking (low reasoning)". OpenAI says more capable models are better at detecting risk and discerning user intent **[disclosed]** — [OpenAI](https://openai.com/safety-alignment/auto-review/); confirmed by [PyTorch KR summary](https://discuss.pytorch.kr/t/openai-codex-auto-review-feat-gpt-5-4-thinking/10180)
- **Codex docs:** they describe only "a separate reviewer agent" and "the reviewer model's default policy", and expose no model setting **[disclosed]** — [Codex docs](https://learn.chatgpt.com/codex/sandboxing/auto-review)
- **Upgrade to GPT-5.6 Luna (secondary coverage):**
  - Auto-review was upgraded from GPT-5.4 to GPT-5.6 Luna; one source cites the CLI change replacing the hard-coded gpt-5.4 slug with codex-auto-review, resolved through feature flags, in rust-v0.146.1 on 5 August.
  - I did not find an OpenAI announcement **[credible secondary]**.
  - Sources: [DEV Community](https://dev.to/alifar/openai-upgrades-auto-review-to-gpt-56-luna-as-it-pushes-lower-cost-ai-workflows-3fh5); [byteiota](https://byteiota.com/?p=19983); [Scalevise](https://scalevise.com/resources/openai-gpt-5-6-luna-auto-review-pricing/)
- **Bifrost model library, prices as of 11 Dec 2026:**
  - codex-auto-review: $0.20 / $1.20, cached input $0.02, 1.05M context, 128k output. That is identical to GPT-5.6 Luna's listed price.
  - An earlier search snippet of the same page showed $2.50 / $15, which is GPT-5.4's price. This is consistent with the alias having moved **[third-party]** — [Bifrost](https://www.getmaxim.ai/bifrost/model-library/compare/openai/codex-auto-review)
- **Free for ChatGPT accounts:** since 6 Oct 2026, Auto-review is free for ChatGPT-account users and does not draw from plan usage — [search summary of OpenAI rep statement](https://www.neoteo.com/en/openai-makes-codex-auto-review-free-for-chatgpt-account-users)
- **Usage share:** most of OpenAI's internal Codex Desktop token usage runs in Auto-review mode — [LessWrong / OpenAI post](https://www.lesswrong.com/s/JEFk6ZAmriogNqvKJ/p/Zh7C8LupqScAPyxau)
- **User reports:** users report high codex-auto-review usage — [OpenAI community](https://community.openai.com/t/what-triggers-codex-auto-review-why-is-its-usage-so-high-and-can-it-be-disabled/1390124)

### Inferences
- **Map by log date:**
  - Before about 5 Aug 2026: GPT-5.4 bracket.
  - From about 5 Aug 2026: GPT-5.6 Luna bracket.
- **If only one bracket can be used:** use the Luna bracket, with its high case widened to GPT-5.4's mid case to cover routing uncertainty. This replaces the current `"unknown"` assignment, which spans 30B to 3T.

### Gaps
- No OpenAI primary source confirms the Luna routing.
- It is unknown whether the alias moved to GPT-6 Luna after September 2026.

## 5. Recommended low / mid / high brackets per family

### Takeaway
Total and active parameters, in billions, as low / mid / high. None of these are disclosed; mids are **[inferred]** and edges are **[speculative]**.

| Family | Total (B) | Active (B) | Main evidence |
|---|---|---|---|
| **GPT-6 / 6.2 Astra** | 2,500 / 4,500 / 10,000 | 80 / 150 / 300 | @scaling01 4.2T@120B (3–6T); 10T rumour as the high case; 0.7× GPT-5.6 Sol speed; 4–5× Sol-6 price; Epoch compute favours ≥120B active; possible looping (multiply FLOPs by about 1.5 for energy) |
| **GPT-5.6 Sol** | 800 / 2,000 / 4,500 | 35 / 70 / 140 | Cerebras 750 tok/s at full precision against GLM-4.7 at 1,000; 65 tok/s GPU; same price and speed as GPT-5.5 |
| **GPT-5.5** | 800 / 2,000 / 5,000 | 35 / 70 / 150 | IKP 4.7T (1.5–15.1T), corrected to about 1.5T (0.26–8.3T); 66–72 tok/s; $30 output |
| **GPT-5.2 / 5.2-codex** | 600 / 1,500 / 3,500 | 30 / 70 / 150 | IKP GPT-5.1 about 634B and GPT-5 about 2T; Epoch GPT-5 about 100B active; 64–87 tok/s; $14 output (older evidence, extrapolated) |
| **GPT-6 / 6.1 / 6.2 Sol** | 500 / 1,200 / 3,000 | 20 / 45 / 90 | 1.7× GPT-5.6 Sol speed; half its price; "similar methods as Astra"; no direct estimate |
| **GPT-5.4** | 350 / 1,000 / 2,500 | 15 / 35 / 70 | IKP 1.1T (334B–3.4T); Nikolić ≥111B; 125–141 tok/s; $15 output |
| **GPT-5.6 Terra** | 350 / 1,000 / 2,500 | 15 / 35 / 70 | Same launch price and speed as GPT-5.4, and its official replacement |
| **GPT-5.4 mini** | 30 / 150 / 450 | 3 / 10 / 25 | Nikolić ≥12B; 179–189 tok/s; $4.50 output; gpt-oss-120b (117B/5.1B) as the mid anchor |
| **GPT-5.6 Luna** | 40 / 200 / 600 | 4 / 12 / 30 | Replaces gpt-5.4-mini; 160–195 tok/s; $6 at launch, $1.20 after the cut |
| **GPT-6 Luna** | 40 / 200 / 600 | 4 / 12 / 30 | 151 tok/s; $0.50 output; "similar methods as Astra" |
| **codex-auto-review** | 40 / 200 / 1,000 | 4 / 12 / 35 | Alias: GPT-5.4 low effort until about Aug 2026, GPT-5.6 Luna after; the high case covers the GPT-5.4 period |

### Inferences
**Comparison with the current price-based tiers in `data/closed_model_sizes.json`**
- **Astra:** its high case exceeds the flagship ceiling (3T / 200B). It needs its own override.
- **GPT-6 Sol:** at $10 output it falls into the "mid" price tier (200–2,000B total, 12–90B active), which roughly matches the bracket above. A family override is still advisable so that it does not drift with price promotions.
- **GPT-5.4 and Terra:** these fit the mid tier. Raise the low total to about 350B, so that it does not sit far below IKP's 334B 90% floor.
- **Luna:** GPT-5.6 Luna after the price cut, and GPT-6 Luna, price into "small" correctly. GPT-5.6 Luna at its launch price of $6 would price into "mid", which is wrong. Use a name pattern (`luna`) to force the small-plus tier.
- **GPT-5.5 and GPT-5.6 Sol:** these fit the flagship tier. The flagship high case could rise to about 4.5–5T total, given IKP. Lower the active high case to about 150B, given Cerebras.

**Suggested name patterns, in order:**
- `gpt-6(\.\d)?-astra` → Astra
- `gpt-6(\.\d)?-sol` → Sol-6
- `-luna` or `-mini` → Luna
- `-terra` → Terra
- `gpt-5.6-sol` and `gpt-5.5` → flagship
- `gpt-5.2` → GPT-5.2
- `codex-auto-review` → the codex-auto-review row

### Gaps
- Without per-request hardware data, the speed-based ratios carry about ±50% error.
- No calibrated probabilities exist.
- **Extrapolation warning for GPT-5.2:** the GPT-5.2 row extrapolates from GPT-5 and GPT-5.1 evidence (2025) and assumes GPT-5.2 is a post-trained continuation of that base. This is not confirmed.
