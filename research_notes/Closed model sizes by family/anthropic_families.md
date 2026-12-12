# Parameter counts of Anthropic's closed model families (Fable 5.x, Opus 5 / 5.5, Sonnet 5.5, Haiku 5.5), as of December 2026

Research date: 2026-12-12. This note builds on `research_notes/Narrowing closed model emission ranges/claude_model_sizes.md` (the "prior note") and `data/closed_model_sizes.json`. It does not repeat the Opus 5.5 derivation from the prior note; it adds per-family evidence and the cross-family ordering.

Labels used throughout:
- **[disclosed]**: Anthropic stated it.
- **[measured]**: a third party measured it (Artificial Analysis, AA).
- **[inferred]**: derived here or in a paper with a stated method.
- **[speculative]**: no reproducible method.
- **[older gen]**: evidence about Claude 3 / 4.x, carried forward by extrapolation.

## What public evidence exists on each family's size?

### Takeaway
Anthropic has disclosed no parameter count, architecture, expert count or hidden size for any 5.x model. Per-family evidence is thin and uneven:
- **Fable 5.x** has the only direct 5.x estimate (IKP v2: about 3.5T total, 90% interval 1.1–11.2T). It also has one new structural fact: Fable 5 and Mythos 5 are the **same underlying model** with different safeguards. Mythos is positioned "above our Opus class".
- **Opus 5 / 5.5** has no direct estimate. Evidence comes from the Opus 4.x line plus Anthropic's relative serving-compute statement.
- **Sonnet 5.5** has no direct estimate. IKP has Sonnet 5 at about 584B total, and older-generation bounds exist.
- **Haiku 5.5** has no estimate of any kind. The only anchors are the Haiku 4.5 lower bound (≥49B total) and price and speed.

The widely repeated "Mythos 10T" and "Opus 5T / Sonnet 1T" figures trace back to a blogger and an Elon Musk social-media remark, with no method behind them.

### Cited Findings

**Fable 5.x / Mythos 5.x**
- **Fable 5 and Mythos 5 share weights [disclosed].** Mythos 5 is "the same underlying model as Fable 5, but with the safeguards lifted in some areas." — [Anthropic, Fable 5 / Mythos 5 announcement](https://anthropic.com/news/claude-fable-5-mythos-5)
- **Mythos-class sits above Opus [disclosed].** Mythos-class models "sit above our Opus class in capability." Flagged Fable 5 requests are "automatically handled by Claude Opus 4.8 instead." Released 9 Jun 2026, suspended 12 Jun, redeployed 1 Jul — [Anthropic](https://anthropic.com/news/claude-fable-5-mythos-5)
- **Fable pricing [disclosed]:**

  | Model | Input / output per MTok |
  |---|---|
  | Fable 5 / Mythos 5 | $10 / $50 ("less than half the price of Claude Mythos Preview") |
  | Fable 5.1 (1 Sep 2026) | $10 / $50 |
  | Fable 5.2 (9 Nov 2026) | $8 / $40 |
  | Fable 5.2 fast mode ("up to 2.5x faster") | $16 / $80 |

  Fable 5.2 and Mythos 5.2 share a system card. Sources: [Anthropic Fable page](https://anthropic.com/claude/fable); [Anthropic](https://anthropic.com/news/claude-fable-5-mythos-5)
- **Fable 5.2 vs 5.1 [disclosed, via press].** Fable 5.2 generates output "up to 30% faster than Claude Fable 5.1," and its list price fell 20%. I did not retrieve Anthropic's own launch post, and the press summaries I found contain no "less compute to serve" wording for Fable 5.2 (unlike Opus 5.5) — [VKTR](https://www.vktr.com/ai-platforms/claude-fable-52-and-mythos-52-arrive-faster-and-cheaper/); [DeepLearning.AI The Batch](https://www.deeplearning.ai/the-batch/claude-fable-gets-a-price-cut)
- **IKP v2 [inferred, total only].** Claude Fable 5 is about **3.5T** (90% PI 1.1T–11.2T) at 80.5% probe accuracy, the highest of any Claude model in the paper. The paper warns that estimates above about 1T rest on only two calibration anchors and are less certain than the global ±3.2× factor. Fable 5.1, 5.2 and Mythos are not estimated — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **"Mythos ≈ 10T total, 800B–1.2T active" [speculative].**
  - Brian Wang wrote "Claude Mythos is probably Mythos 10 trillion parameters," with no stated basis — [NextBigFuture, 9 Apr 2026](https://www.nextbigfuture.com/2026/04/anthropic-and-xai-model-parameter-counts.html)
  - Blog explainers repeat the 10T figure, and one attributes an 800B–1.2T active range to unnamed "independent researchers" — [Coderhouse](https://www.coderhouse.com/en/articles/claude-mythos-5-anthropic-10-trillion-parameters-developers); [dev.to](https://dev.to/harsimran_singh_bb18bfe55/claude-mythos-5-and-the-10t-parameter-ai-shift-12p2)
  - Treat both as unsourced.

**Opus 5 / Opus 5.5**
- **Anthropic on Opus 5.5 [disclosed].** Opus 5.5 "requires less compute to serve than Opus 5," costs 40% less to run, and is >30% faster. For the derivation, see the prior note — [Anthropic](https://www.anthropic.com/news/claude-opus-5-5)
- **IKP v2, Opus line [older gen, inferred, total].**

  | Model | Estimate | 90% PI |
  |---|---|---|
  | Opus 4.1 (think) | ~847B | 265B–2.7T |
  | Opus 4.5 | ~892B | 279B–2.9T |
  | Opus 4.6 (think) | ~1.6T | 503B–5.1T |
  | Opus 4.7 (think) | ~738B | 231B–2.4T |
  | Opus 4.8 | ~236B | 74B–753B |

  IKP attributes the falling 4.6→4.8 sequence to rising refusals rather than smaller models: "under a mild penalty, the ordering largely reverts." No Opus 5 or 5.5 estimate exists — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Nikolić v2 [older gen, inferred lower bound].** claude-opus-4.6 ≥433B total — [arXiv:2605.29223v2](https://arxiv.org/html/2605.29223v2)
- **Musk [speculative, older gen].** In April 2026 Musk wrote that Grok is "0.5T total. Current Grok is half the size of Sonnet and 1/10th the size of Opus," implying Opus ≈ 5T and Sonnet ≈ 1T. He gave no method — [NextBigFuture](https://www.nextbigfuture.com/2026/04/anthropic-and-xai-model-parameter-counts.html)

**Sonnet 5 / 5.5**
- **Anthropic on Sonnet 5.5 [disclosed].**
  - Released 28 Sep 2026.
  - "generates outputs 30%+ faster than Sonnet 5, making it our fastest Sonnet model to date."
  - Same $2 / $10 price as Sonnet 5, and "costs up to 30% less per task."
  - It is the first Sonnet to ship with anti-reasoning-extraction classifiers.
  - No size data.
  - Source: [Anthropic Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)
- **IKP v2 [inferred, total]:**
  - Sonnet 5: about 584B (183B–1.9T).
  - Sonnet 4.6 (think) [older gen]: about 766B (240B–2.5T).
  - Source: [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Nikolić v2 [older gen, lower bound]:**
  - claude-sonnet-4.6 ≥405B and claude-sonnet-4 ≥405B. Both are capped by the largest dense baseline in the paper (405B), so they are probably understated.
  - The absolute-method bounds are 281B and 286B.
  - Source: [Nikolić v2](https://arxiv.org/html/2605.29223v2)

**Haiku 5.5**
- **Anthropic on Haiku 5.5 [disclosed].**
  - Released 7 Oct 2026, described as "the cheapest, fastest, and most capable small model we've ever released."
  - "our fastest model to date at each model's standard speed," but "runs less quickly than our Opus models in Fast Mode."
  - $0.10 / $0.50 per MTok up to 100K-token requests and $0.50 / $2.50 above, against $1 / $5 for Haiku 4.5. That works out to "around 75% less to run" on average.
  - It uses an "updated tokenizer (similar to Sonnet 5.5's and Opus 5.5's)."
  - Source: [Anthropic Haiku 5.5](https://anthropic.com/claude-haiku-5-5)
- **Nikolić v2 [older gen, lower bound]:** claude-haiku-4.5 ≥49B total; claude-3.5-haiku ≥35B — [Nikolić v2](https://arxiv.org/html/2605.29223v2)
- **IKP v2:** no Haiku estimate — [IKP v2](https://arxiv.org/html/2604.24827v2)

**Not found**
- No Epoch AI, SemiAnalysis (public portion) or logit/embedding-dimension-attack result for any 5.x Claude model turned up in this session or the prior one.
- Third-party model directories list parameters as "Undisclosed" or "Unknown" — [ApX](https://apxml.com/models/claude-fable-5); [Roboflow](https://playground.roboflow.com/models/compare/claude-fable-5-vs-claude-opus-4-8)

### Inferences
- **Fable is Mythos.** Fable 5.x's size is Mythos 5.x's size, so a "Mythos" size claim applies to Fable too. Only IKP's 3.5T has a method behind it.
- **Haiku 5.5 may be a new pretrain.** The shared "5.5 tokenizer" (Haiku, Sonnet and Opus 5.5) suggests the 5.5 generation is a common new base or family, possibly distilled from a larger model. It also means 5.5 models emit slightly more tokens per unit of text than older ones, so tokens/s comparisons with Fable 5.x and older models are biased by a few percent. Anthropic says Haiku 5.5 "uses slightly more tokens per task."
- **Opus line in IKP.** IKP's refusal-biased Opus series means the most robust Opus-line "knowledge-equivalent" total is the median of about 0.85T, with 1.6T as the less-refusal-biased reading.

### Gaps
- There is no 5.x estimate for Opus, Sonnet 5.5 or Haiku 5.5 from IKP, Nikolić, NightVision, Epoch or SemiAnalysis.
- I did not retrieve Anthropic's Fable 5.2 launch post or the Fable 5.2 / Mythos 5.2 system card text. Either might contain an efficiency or serving-compute statement.
- Nothing public says whether Haiku 5.5 or Sonnet 5.5 are distilled from Opus or Fable.

## Where does Fable sit relative to Opus?

### Takeaway
On every non-speed signal, Fable is larger than Opus:
- **Capability:** Anthropic places it "above our Opus class". AA Intelligence Index is 65 against 59.
- **Price:** 2× Opus at every step (Fable 5.2 against Opus 5.5, and Fable 5 / 5.1 against Opus 5).
- **Knowledge probes:** IKP has Fable 5 at about 3.5T, against about 0.24–1.6T for the Opus 4.x line.

Speed does not show this. Fable 5.2 streams *faster* than Opus 5.5 on AA (≈109 against ≈96 t/s) and slightly slower in local logs (≈88 against ≈97). So Anthropic must serve Fable on wider, more expensive replicas, which the 2× price covers.

Best estimate: Fable total is about **2–4× Opus total**, and Fable active is about **1.3–2.5× Opus active**.

### Cited Findings
- **Positioning [disclosed].** "sit above our Opus class in capability." For everyday work, Anthropic recommends "starting with Claude Opus 5.5" — [Anthropic](https://anthropic.com/news/claude-fable-5-mythos-5); [Fable page](https://anthropic.com/claude/fable)
- **Benchmarks, Fable 5.2 vs Opus 5.5 [disclosed]:**

  | Benchmark | Fable 5.2 | Opus 5.5 |
  |---|---|---|
  | FrontierSWE v2 | 69.9% | 62.3% |
  | Remote Labor Index | 41.3% | 21.3% |
  | HLE with tools | 74.2% | 67.7% |

  Source: [Fable page](https://anthropic.com/claude/fable)
- **AA Intelligence Index [measured]:** Fable 5.2 65 (#1 of 111), Opus 5.5 59, Sonnet 5.5 55, Haiku 5.5 37 — [AA Fable 5.2](https://artificialanalysis.ai/models/claude-fable-5-2); [AA Haiku 5.5](https://artificialanalysis.ai/models/claude-haiku-5-5)
- **Price ratio [disclosed]:**
  - Fable 5.2 to Opus 5.5 is $40 / $20 = **2.0×**. Fable 5 / 5.1 to Opus 5 (and to Opus 4.8) is $50 / $25 = **2.0×**. The ratio has held at exactly 2× through every release.
  - Fast mode keeps the same 2× ($80 against $40).
  - Press reports that Fable 5.2 "costs 2x more per token than Opus 5.5 but can cost less per task," according to Anthropic.
  - Sources: [Fable page](https://anthropic.com/claude/fable); [VKTR](https://www.vktr.com/ai-platforms/claude-fable-52-and-mythos-52-arrive-faster-and-cheaper/)
- **Knowledge probe [inferred].** IKP gives Fable 5 about 3.5T against Opus 4.5 at about 892B and Opus 4.6 at about 1.6T, a ratio of roughly 2.2–4×. IKP's ±3.2× interval per model means the ratio itself is uncertain, but Fable 5 has the highest accuracy of every model in the paper — [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Speed [measured]:** see the next section. Fable 5 / 5.1 ran at 83 t/s against Opus 5 at 74–77, and Fable 5.2 at 106–109 against Opus 5.5 at 90–97.

### Inferences
- **Total parameters.** Fable 5 is about 2–4× Opus. The mid is about 3.5T against Opus 5.5's 1.6T mid, a ratio of about 2.2×.
- **Active parameters, upper end.** If Anthropic priced roughly by serving cost, Fable's per-token compute would be about 2× Opus's. Price is strategic, and Mythos-class is scarce and premium, so this is an upper-ish guide.
- **Active parameters, lower end.** Speed parity with a larger model is achievable through more chips per replica (more tensor or expert parallelism) at higher cost. That is consistent with the 2× price and with Fable's active parameters being about 1.3–2.5× Opus's.
- **Ruling out the extremes.** A Fable active count below Opus's would contradict IKP and the positioning. One above about 3× Opus's would be hard to serve at ≥85 t/s for 2× the price.
- **Fable 5.2 against 5.1.** The 30% speed gain and 20% price cut mirror the Opus 5 → 5.5 step, where Anthropic said "less compute to serve". Fable 5.2 may therefore be somewhat cheaper per token than 5.1, but there is no statement to that effect. Use one bracket for all Fable 5.x. If a split is wanted, Fable 5.2's active count could be set about 20% below 5 / 5.1.

### Gaps
- There is no direct Fable active-parameter evidence. The 800B–1.2T active "estimate" is unsourced.
- Fable 5.1 / 5.2 IKP readings do not exist.

## How do measured output speeds constrain active parameters?

### Takeaway
Same-source AA speeds give a clean cross-family series:

| Family | AA speed (t/s) |
|---|---|
| Haiku 5.5 | 213–256 |
| Sonnet 5.5 | 136–146 |
| Fable 5.2 | 106–109 |
| Opus 5.5 | 90–97 |
| Fable 5 / 5.1 | 83 |
| Opus 5 | 74–77 |

The local logs show the same order apart from Fable / Opus: Haiku 197, Sonnet 114, Opus 96–98, Fable 5.2 88.

Speed **does not** track size across tiers. Fable is the largest model yet about as fast as Opus. Speed therefore reflects per-tier latency targets and replica width more than parameters, and it gives only loose upper bounds:
- Haiku 5.5: ≲20–45B active.
- Sonnet 5.5: ≲30–80B.
- Opus 5.5: ≲45–170B (as in the prior note).

Speed is not useful for the Fable–Opus ratio.

### Cited Findings
**AA output speeds [measured], first-party API**

| Model | Speed by effort level (t/s) |
|---|---|
| Fable 5.2 | Max 109, Xhigh 109, High 106, Medium 106, Low 107 |
| Fable 5.1 | 83–84 at all levels |
| Fable 5 (Max, Opus 4.8 fallback) | 83 |
| Opus 5 | Max 74, Xhigh 77, High 75, Medium 77, Low 77 |
| Opus 5.5 | 90–97 (prior note) |
| Sonnet 5.5 | Max 146, Xhigh 140, High 138, Medium 140, Low 136 |
| Haiku 5.5 | Max 256, Xhigh 233, High 224, Medium 214, Low 213 |

Sources: [AA Fable 5.2](https://artificialanalysis.ai/models/claude-fable-5-2); [AA Fable 5.1](https://artificialanalysis.ai/models/claude-fable-5-1); [AA Fable 5](https://artificialanalysis.ai/models/claude-fable-5); [AA Opus 5](https://artificialanalysis.ai/models/claude-opus-5); [AA Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5); [AA Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5); [AA Haiku 5.5](https://artificialanalysis.ai/models/claude-haiku-5-5)

**Anthropic's relative speed claims [disclosed]:**
- Opus 5.5 is >30% faster than Opus 5; AA shows 76 → 96, or +26%.
- Sonnet 5.5 is "30%+ faster than Sonnet 5."
- Fable 5.2 is up to 30% faster than 5.1; AA shows 83 → 108, or +30%.
- Haiku 5.5 is the fastest at standard speed but slower than Opus fast mode, which is up to 2.5× Opus, about 240 t/s.

Sources: [Opus 5.5](https://www.anthropic.com/news/claude-opus-5-5); [Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5); [VKTR](https://www.vktr.com/ai-platforms/claude-fable-52-and-mythos-52-arrive-faster-and-cheaper/); [Haiku 5.5](https://anthropic.com/claude-haiku-5-5)

**Third-party Haiku 4.5 speed [measured, older gen]:** about 85 t/s, from a search summary of launch coverage (not fetched) — [Decrypt](https://decrypt.co/380351/anthropic-launches-haiku-5-5-cheapest-fastest-claude-model)

**Bandwidth calibration [inferred, older gen]:** an effective 4.0–4.5 TB/s per stream, from open MoEs on Vertex — [unexcitedneurons](https://unexcitedneurons.substack.com/p/estimating-the-size-of-claude-opus)

### Inferences
**Naive bandwidth arithmetic [inferred]**

Method: active GB per token = (4.0–4.5 TB/s) ÷ AA speed. The FP8 column gives raw billions of parameters; the last column assumes speculative decoding or MTP inflates observed speed 1.5–2.5×.

| Model | AA t/s | Active GB/token | FP8 active (B) | FP8 + FP4 experts (B) | With 1.5–2.5× spec-decode (B, FP8) |
|---|---|---|---|---|---|
| Opus 5 | 76 | 53–59 | 53–59 | 73–87 | 80–150 |
| Opus 5.5 | 96 | 42–47 | 42–47 | 58–69 | 63–117 |
| Fable 5 / 5.1 | 83 | 48–54 | 48–54 | 66–80 | 72–135 |
| Fable 5.2 | 108 | 37–42 | 37–42 | 51–62 | 56–105 |
| Sonnet 5.5 | 140 | 29–32 | 29–32 | 40–47 | 43–80 |
| Haiku 5.5 | 225 (Max 256) | 16–20 | 16–20 | 22–29 | 24–50 |

**Why speed under-reads Fable**
- Read literally, the table puts Fable 5.2 below Opus 5.5, which contradicts IKP, price and positioning.
- The calibration assumes one serving-width regime. Anthropic evidently runs Fable on wider replicas or faster hardware.
- So the table is a usable **upper-bound-ish guide within a tier family**, for example Opus 5 → 5.5 and Sonnet 5 → 5.5, but **not across tiers**.
- The same caveat makes Haiku's figures upper bounds. Small models are usually served at narrow widths, where per-stream bandwidth is lower and fixed per-token overheads dominate. Haiku's true active count could be well below 16B, and nothing in the speed data rules out about 5B.

**Local logs**
- Local speeds compress the spread relative to AA: Sonnet is 1.18× Opus locally against 1.46× on AA, and Haiku is 2.0× against 2.3–2.7×.
- Fable 5.2 is slower than Opus locally (0.9×) but faster on AA (1.13×).
- Likely causes include Claude Code workloads (long contexts, which make attention and KV reads a larger share of decode), different time windows, and the fact that timing in the logs includes per-call overhead.
- Local speeds should not be used for absolute sizing. The cross-tier ratios point the same way: Haiku is about 2× faster than Opus, and Sonnet about 1.2–1.5×.

**Context-length effect**
- At the long contexts typical of coding agents, KV-cache reads add to the bytes per token, so measured speed falls for all models.
- This biases the speed-implied active count low.

### Gaps
- No per-provider (Bedrock / Vertex / Azure) tokens/s figures exist for Fable, Sonnet or Haiku 5.5.
- It is unknown whether Anthropic uses speculative decoding or MTP, or at what acceptance rate.
- I did not fetch AA's Sonnet 5 speed, so the "30%+ faster" claim was not checked for Sonnet.

## What ratios between tiers do sources support? Proposed brackets

### Takeaway
Sources support a strict ordering **Fable > Opus > Sonnet > Haiku** on both total and active parameters. Approximate ratios, active and total:

| Pair | Active | Total |
|---|---|---|
| Fable : Opus 5.5 | ~1.3–2.5× (mid ~1.9×) | ~2–4× (mid ~2.2×) |
| Opus 5.5 : Sonnet 5.5 | ~1.3–2× (mid ~1.6×) | ~1.5–3× (mid ~2.3×) |
| Sonnet 5.5 : Haiku 5.5 | ~3–6× | ~3–6× |

List prices compress or exaggerate these ratios. Fable : Opus : Sonnet : Haiku output prices are 40 : 20 : 10 : 0.5, so Haiku's 1/40-of-Opus price is far below any plausible size ratio and Haiku is priced strategically.

### Cited Findings
- **Price ratios [disclosed]:**
  - Output $/MTok: Fable 5.2 $40, Opus 5.5 $20, Sonnet 5.5 $10, Haiku 5.5 $0.50 (up to 100K-token requests; $2.50 above).
  - Opus 5.5 to Sonnet 5.5 is exactly 2.0× on every rate.
  - Sources: [Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5); [Haiku 5.5](https://anthropic.com/claude-haiku-5-5); [Fable page](https://anthropic.com/claude/fable)
- **Speed ratios, AA [measured]:**
  - Opus 5.5 = 1.0.
  - Fable 5.2 ≈ 1.13.
  - Sonnet 5.5 ≈ 1.46.
  - Haiku 5.5 ≈ 2.3–2.7.
  - Sources: AA pages above.
- **Knowledge-probe ratios [inferred]:**
  - IKP Fable 5 / Sonnet 5 ≈ 3.5T / 584B ≈ 6.0×.
  - IKP Opus 4.6 / Sonnet 4.6 ≈ 1.6T / 766B ≈ 2.1× [older gen].
  - IKP Opus 4.5 / Sonnet 5 ≈ 1.5× [mixed gen].
  - Source: [IKP v2](https://arxiv.org/html/2604.24827v2)
- **Lower-bound ratio [older gen]:** Nikolić Sonnet 4.6 (≥405B, capped) against Haiku 4.5 (≥49B) is ≥8× in bound terms. Bounds are not sizes — [Nikolić v2](https://arxiv.org/html/2605.29223v2)
- **Musk ratio [speculative, older gen]:** Opus ≈ 5× Sonnet (5T against 1T) — [NextBigFuture](https://www.nextbigfuture.com/2026/04/anthropic-and-xai-model-parameter-counts.html)
- **AA Intelligence Index [measured]:** 65 / 59 / 55 / 37 for Fable / Opus / Sonnet / Haiku — [AA](https://artificialanalysis.ai/models/claude-haiku-5-5)

### Inferences
**Proposed brackets (B = billions)**

These replace the price-tier assignment for Anthropic models. All are [inferred].

| Family | Total low / mid / high | Active low / mid / high | Main basis |
|---|---|---|---|
| **Fable 5, 5.1, 5.2** (= Mythos 5.x) | **1200 / 3500 / 8000** | **60 / 150 / 300** | Total: IKP Fable 5 at 3.5T (1.1–11.2T). The low of 1.2T must exceed Opus's mid-to-low and sits at the IKP 90% low. The high of 8T sits below IKP's 11.2T upper and the unsourced 10T rumour. Active: 1.3–2.5× Opus 5.5 (from the 2× price and speed parity on wider replicas). The 300B high allows 2× Opus's high, and the 60B low is the speed-table ceiling for Fable 5.2 with FP4. |
| **Opus 5.5** | **800 / 1600 / 3000** | **40 / 80 / 150** | Unchanged from the prior note. |
| **Opus 5** | **800 / 1600 / 3000** | **50 / 100 / 170** | Anthropic: Opus 5.5 "requires less compute to serve than Opus 5", and AA speed rose 76 → 96 (+26%), so Opus 5's active count is about 1.2–1.3× Opus 5.5's. The total is assumed to be the same line. The high stays below Opus 4/4.1's estimated 170–196B active at $75 [older gen], since Opus 5 was priced at $25 like Opus 4.5 (~100–165B). |
| **Sonnet 5.5** | **350 / 700 / 1500** | **25 / 50 / 100** | Total: IKP Sonnet 5 at 584B and Sonnet 4.6 at 766B. The Nikolić Sonnet 4.6 floor of 405B is older gen and capped, so the low is set slightly below it because Sonnet 5.5 is 30% faster than Sonnet 5. The high of 1.5T is near the upper end of the IKP intervals and Musk's 1T claim. Active: Opus 5.5 ÷ 1.3–2 (speed ratio 1.2–1.5×, price ratio 2×). The speed table gives 29–80B. |
| **Haiku 5.5** | **50 / 150 / 400** | **4 / 12 / 30** | Total: floor at Nikolić Haiku 4.5 ≥49B [older gen]; mid and high at the current small tier. Active: the speed-table ceiling is about 16–50B, but small models' speed under-reads compute, and a 90% price cut against Haiku 4.5 points small. The 4B low is about the gpt-oss-20b class. |

**Ordering checks (mid against mid)**
- Fable : Opus 5.5 = 2.2× total, 1.9× active.
- Opus 5.5 : Sonnet 5.5 = 2.3× total, 1.6× active.
- Sonnet 5.5 : Haiku 5.5 = 4.7× total, 4.2× active.
- Each mid sits inside the adjacent family's range only at the extremes, which matches the evidence that the tiers are distinct but uncertain.

**How this differs from the current price-tier table** (`data/closed_model_sizes.json`)
- **Fable** is currently in the flagship tier (600–3000B total, 30–200B active). Fable's total is raised to 1.2–8T: IKP's Fable point estimate of 3.5T is above the tier's 3T ceiling, and Mythos-class is positioned above Opus.
- **Sonnet 5.5** is currently in the mid tier at $10 ([200, 12], [700, 35], [2000, 90]). The low moves up to respect the older-gen 281–405B bounds and IKP's 584B for Sonnet 5. The active mid moves to 50B because Sonnet is 1.2–1.5× Opus's speed and half its price.
- **Haiku 5.5** costs $0.50 and is in the small tier. The small tier's total is kept, but the low total is raised from 30B to 50B (the Haiku 4.5 floor) and the active pair is widened slightly (3→4, 8→12, 25→30). Haiku 5.5 beats Haiku 4.5 by a wide margin (AA index 37), which argues against the tiniest sizes.
- **Opus 5** gets its own pair with a higher active count than Opus 5.5, per Anthropic's statement.

**Correlation warning**
- The Fable–Opus and Opus–Sonnet ratios depend on the same two things: pricing and IKP.
- The active brackets for all families share the speculative-decoding and FP4 unknowns.
- Treat the family brackets as correlated: if Opus is at its high, Fable and Sonnet probably are too. The usage report's low/mid/high-run design already assumes this.

### Gaps
- Nothing measures Haiku 5.5 or Sonnet 5.5 size directly. Their brackets are anchored on older-generation bounds plus price and speed.
- The Fable active bracket has no direct measurement, and it is the widest in proportion (5×).
- A new IKP or Nikolić run on Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2 would be the single most useful update. Neither paper has a version newer than July 2026 covering them, as far as this session found.
