# How peers estimate per-token energy and emissions for closed LLMs, and how wide their ranges are

Research date: 2026-12-11. Labels used: **[disclosed]** = provider-published; **[measured]** = metered on hardware; **[modelled]** = estimated by a third party; **[my calc]** = arithmetic done for these notes from the cited inputs, not published by the source.

Context for comparison: our usage report shows 47 kg low, 170 kg mid and 2,300 kg high for one user-year of Claude Code/Codex. That is about 49× low-to-high, and it is asymmetric (mid/low 3.6×, high/mid 13.5×).

## 1. EcoLogits (GenAI Impact): closed-model parameter ranges and min–max width

### Takeaway
EcoLogits gives every closed model a hand-set total parameter count and turns it into an active-parameter range with a fixed 10–30% MoE activation ratio. That is the only source of its min–max. Pushed through its own energy formula, Claude Opus 5.5 comes out at about **4.8–9.8 kWh per million output tokens**, a band only about **2×** wide. The band is narrow because it ignores batch, hardware, utilisation and the total-size guess, not because the estimate is accurate.

### Cited Findings
- Method [modelled]: closed-model architectures are estimated by hand from "leaked data, evaluation benchmarks, and pricing information". For MoE models, "an activation ratio between 10% and 30%" gives min and max active parameters. Only min and max are published, with no midpoint. Examples: GPT-4 at ~1.8T gives 176–528B active; Claude 3 Opus is assumed to be ~2T (benchmark parity with GPT-4) at 200–600B active; GPT-4-Turbo, sized by price (~2× cheaper output), is 880B total with 88–264B active — [EcoLogits proprietary models](https://ecologits.ai/latest/methodology/proprietary_models/)
- Current `models.json` (repo pushed 2026-12-07) values for closed models. All carry the warning `model-arch-not-released` — [EcoLogits models.json](https://github.com/mlco2/ecologits/blob/main/ecologits/data/models.json):
  - claude-opus-4-5 / 4-6 / 4-7 / 4-8 / opus-5: MoE, 670B total, 67–200B active. **claude-opus-5-5: 670B total, 70–200B active**
  - claude-sonnet-4-5 / 4-6: MoE, 440B total, 44–132B active. **claude-sonnet-5 / 5-5: 293B total, 29–88B active**
  - claude-haiku-4-5 / haiku-5-5: dense, 10–35B
  - gpt-5 / 5.1: 300B total, 30–90B active. gpt-5.2 and **gpt-5.3-codex: 420B, 42–126B**. gpt-5.4: 450B, 45–150B. **gpt-5.5: 900B, 90–300B**. gpt-5.6-sol: 900B, 90–300B; gpt-5.6-terra: 450B, 45–150B; gpt-5.6-luna: 180B, 18–60B. gpt-5.x-pro: 3.6–5.4T total
  - gpt-5-mini: dense 25–70B; gpt-5-nano: dense 5–18.5B
  - gemini-2.5-pro: 2T, 200–600B; gemini-3.1-pro-preview: 1.2T, 120–360B; gemini-3.5-flash: 900B, 90–240B
- Energy formula [modelled]: GPU energy per output token is f_E = 1.17e-6·e^(−0.0112·B)·P_active + 4.05e-5 Wh, with B fixed at 64. GPU count is ceil(1.2·P_total·16/8 / 80 GB), rounded up to a power of two. Server non-GPU power is 1.2 kW per 8 GPUs, divided by B, times latency f_L = 6.78e-4·P_active + 3.12e-4·B + 1.94e-2 s/token (fallback path; the primary path uses OpenRouter TTFT and TPS). PUE is 1.09–1.14 for Anthropic, 1.09 for Google and 1.20 for OpenAI/Azure. **Only output tokens enter energy** — [EcoLogits LLM inference methodology](https://ecologits.ai/latest/methodology/llm_inference/); PR #284 states "Input tokens and caching do not affect estimates yet" — [EcoLogits PR #284](https://github.com/mlco2/ecologits/pull/284)
- [my calc] Applying that formula (fallback latency path, B = 64, PUE min/max) to the models.json values gives Wh per million **output** tokens (facility, excluding embodied):

  | Model (EcoLogits params) | GPUs | Min Wh/Mtok_out | Max Wh/Mtok_out | Max/min |
  |---|---|---|---|---|
  | claude-opus-5-5 (670B, 70–200B act.) | 32 | 4,779 | 9,801 | 2.05× |
  | claude-sonnet-5-5 (293B, 29–88B) | 16 | 1,666 | 2,832 | 1.70× |
  | claude-haiku-5-5 (dense 10–35B) | 1–2 | 83 | 232 | 2.79× |
  | gpt-5.5 (900B, 90–300B) | 32 | 6,039 | 14,206 | 2.35× |
  | gpt-5.3-codex (420B, 42–126B) | 16 | 2,086 | 3,720 | 1.78× |
  | gpt-5.6-luna (180B, 18–60B) | 8 | 810 | 1,218 | 1.50× |

  These are the highest per-token values among the peers surveyed here. About 40% of each comes from the server-overhead term, which scales with whole-node GPU count (32 GPUs for a 670B model at FP16).
- Earlier-report note: EcoLogits fuzzy matching once gave `gpt-oss-120b` the impacts of `gpt-4o` — [EcoLogits PR #289](https://github.com/mlco2/ecologits/pull/289)
- Downstream users: Berget uses EcoLogits parameter estimates for the closed frontier models it does not run (Claude, GPT-5, Gemini) — [Berget METHODOLOGY](https://github.com/berget-ai/co2-calculator/blob/main/METHODOLOGY.md). tokstat estimates Claude Code CO2e with EcoLogits — [tokstat on PyPI](https://pypi.org/project/tokstat)

### Inferences
- EcoLogits shows that **a parameter-only range is about 1.5–2.8× wide** once batch, hardware and PUE are fixed. Our 49× range must come mostly from other dimensions (batch/utilisation band, hardware, grid, size guesses compounding at the extremes). Those would need to be priced explicitly or collapsed.
- EcoLogits assumes FP16, all weights replicated per request and B = 64. That makes it a high-side estimate for frontier serving (see CLEER and Watershed below, which are 10–30× lower per token). Calibrating to EcoLogits would anchor near our high end, not our mid.

### Gaps
- I did not run the EcoLogits package itself. The OpenRouter-latency primary path would change the server term, so the table is a reproduction of the documented fallback path only.
- No published EcoLogits midpoint convention. Downstream tools such as green-ai report the midpoint of the interval ([green-ai METHODOLOGY](https://github.com/georgiostsokas/green-ai/blob/main/docs/METHODOLOGY.md)).

## 2. Jegham et al. "How Hungry is AI?" (arXiv:2505.09598): Wh per query and Monte Carlo spread

### Takeaway
Jegham's spread is reported as mean ± SD and is narrow (SD 4–40% of mean). It samples only latency and throughput percentiles and two utilisation bounds. Model size is not sampled: every closed flagship is fixed into the "Large, 8 GPUs" class. Its narrowness therefore comes from **fixing the GPU count by class and measuring speed** (from Artificial Analysis), not from knowing the model.

### Cited Findings
- Version: v6, 24 Nov 2025. It covers 30 models — [arXiv abs](https://arxiv.org/abs/2505.09598)
- Method [modelled] — [arXiv HTML v6](https://arxiv.org/html/2505.09598v6):
  - Energy = (latency + output tokens / TPS) × node power × GPU and non-GPU utilisation shares × PUE. TTFT and TPS come from Artificial Analysis percentiles (P5, P25, P50, P75, P95)
  - 10,000 correlated draws of (latency, TPS) per model and prompt, using a Gaussian copula with ρ = −0.3. Energy is computed at min and max utilisation and averaged 50/50
  - Size classes and GPU counts: Nano <7B (1 GPU), Micro 7–20B (1), Small 20–40B (2), Medium 40–70B (4), Large >70B (8). GPT-4o and Claude 3.7 Sonnet are classed as Large (8 GPUs); OpenAI "mini" is Medium
  - Large-class GPU utilisation 45–60%; non-GPU utilisation fixed at 0.5. Node power for DGX H100/H200 is 10.2 kW
  - Anthropic on AWS: PUE 1.14, CIF 0.287 kgCO2e/kWh. OpenAI on Azure: PUE 1.12, CIF 0.35
  - Prompts: short 100 in / 300 out; medium 1k / 1k; long 10k / 1.5k
- Results [modelled], Wh per query, mean ± SD — [arXiv HTML v6](https://arxiv.org/html/2505.09598v6):
  - Claude 3.7 Sonnet: 0.950 ± 0.040 / 2.989 ± 0.201 / 5.671 ± 0.302
  - Claude 3.5 Sonnet: 0.973 ± 0.066 / 3.638 ± 0.256 / 7.772 ± 0.345
  - Claude 3.5 Haiku: 0.975 ± 0.063 / 4.464 ± 0.283 / 8.010 ± 0.338
  - GPT-4o (Mar '25): 0.423 ± 0.085 / 1.215 ± 0.241 / 2.875 ± 0.421
  - GPT-4.1: 0.871 ± 0.302 / 3.161 ± 0.515 (printed "0515") / 4.833 ± 0.650
  - o3: 1.177 ± 0.224 / 5.153 ± 2.107 / 12.222 ± 1.082
  - GPT-5 (text only, no SD): short minimal 0.67 Wh; medium minimal 2.33; medium high reasoning 17.15; long high 33.8
  - Claude 4.x and Gemini are not in v6
- Watershed observes that Jegham estimates "roughly 1.6–2.2 Wh for a medium Gemini prompt, an order of magnitude above the 0.24 Wh median" Google disclosed — [Watershed AI Emissions Framework, fn 16](https://arxiv.org/pdf/2608.06733)
- No live per-model dashboard from the Jegham group was found for 2026. The "new dashboard" covered in the 2026 press is SAIG's CLEER (section 3) — [Computing](https://www.computing.co.uk/news/2026/ai/new-dashboard-estimates-energy-consumption-of-claude-gpt-and-gemini)

### Inferences
- [my calc] For Claude 3.7 Sonnet, 0.95 Wh per 300-token reply is ≈3,170 Wh/Mtok if all of it is attributed to output. claude-carbon's 3-point fit gives ≈2,880 Wh/Mtok output (section 4).
- Jegham's ±SD covers only speed variance. Adopting a Jegham-style SD would understate our structural uncertainty; it is not a model for honest width.

### Gaps
- The figure-only GPT-5 values (all lengths × reasoning levels) were not extractable from text.

## 3. CLEER (Sustainable AI Group): the most directly relevant 2026 closed-model peer

### Takeaway
CLEER ("Closed-model Latent Energy Estimation Range", SAIG: Luccioni and Gamazaychikov, launched 2026-09-29) **matches each closed model to five weighted open-model proxies measured on B200/B300/H200**. It then projects the proxies onto measured power-vs-throughput curves at the closed model's observed speed. It publishes per-session mean ± SD with **SD/mean ≈ 0.15–0.22 for GPU-served closed models** (≈0.77 for TPU/Gemini). It deliberately does **not** publish per-token intensities, but it does publish **energy per dollar**.

### Cited Findings
- Method [modelled + measured proxies] — [CLEER Tech Report](https://reports.sustainableaigroup.com/CLEER-Tech-Report); [CLEER dashboard](https://cleerdash.sustainableaigroup.com/):
  - Stage 1 estimates closed-model active and total size by distance-weighted 5-NN regression on Artificial Analysis Omniscience accuracy (r = 0.87 with active params), context window and launch date. **Pricing and reasoning-sensitive benchmarks are excluded because they reflect margins.** Leave-one-out: ~85% of donors' true sizes fall within the 5-proxy range
  - Stage 2 picks the five nearest open donors in (log active, log total, Omniscience) space, with weights summing to 1, and computes a "confidence" distance score in 0–1
  - Batch is "a high, sustained batch size". Measured sweeps cover B = 32–512, and the batch is found by inverting the measured TPS curve at the closed model's Artificial Analysis speed
  - Computed at 5 Artificial Analysis percentiles with normal-weighted means; SDs are pooled as √(mean of variances). The report does not state whether proxy spread enters the SD
  - Gemini (TPU) is calibrated to Google's **0.14 Wh accelerator-only** median, treating Gemini 2.0 Flash at 30–60% TDP. This solves for 4–32 concurrent requests on v6e, scaled 4.5× to 18–144 for Ironwood
  - Boundary: accelerator + host + idle + cooling/PDU + embodied hardware + construction. Default scenario is 640 gCO2e/kWh (behind-the-meter gas) with PUE 1.45. Development (training/R&D) is optional at 1.6× serving accelerator energy
- Data (release CLEER-Text-0926, 51 models: 35 closed, 16 open; repo pushed 2026-12-09). The schema states: "**Per-token energy intensities are not published** … Token counts behind each workload are not published" — [cleer-public schema](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/schema.md); [meta.json](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/meta.json)
- Per-session values [modelled], from [cleer-dashboard-data.csv](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/cleer-dashboard-data.csv):

  | Model | Typical chat Wh (SD/mean) | Typical agentic session Wh (SD/mean) | Agentic $ | Agentic Wh/$ | Chat Wh/$ | Confidence | Top proxy |
  |---|---|---|---|---|---|---|---|
  | Claude Fable 5 | 2.80 (0.17) | 76.15 (0.17) | 19.46 | 3.91 | 10.91 | 0.133 | Kimi K3 (0.635) |
  | Claude Opus 4.8 | 1.88 (0.18) | 53.39 (0.18) | 9.73 | 5.49 | 14.64 | 0.6 | DeepSeek V4 Pro |
  | Claude Opus 5 | 1.61 (0.19) | 43.14 (0.19) | 9.73 | 4.43 | 12.55 | 0.467 | Kimi K3 |
  | Claude Opus 4.5 | 1.48 (0.18) | 39.51 (0.18) | 9.73 | 4.06 | 11.57 | 0.733 | DeepSeek V4 Pro |
  | Claude Sonnet 5 | 0.83 (0.20) | 31.69 (0.21) | 3.89 | 8.14 | 16.20 | 0.75 | DeepSeek V4 Flash |
  | Claude Sonnet 4.5 | 1.20 (0.15) | 34.16 (0.15) | 5.84 | 5.85 | 15.62 | 0.917 | GLM-4.7 |
  | Claude Haiku 4.5 | 0.08 (0.20) | 5.29 (0.21) | 1.95 | 2.72 | 3.08 | 0.679 | Qwen3 30B |
  | GPT-5 | 1.55 (0.16) | 34.93 (0.16) | 2.74 | 12.75 | 31.27 | 0.667 | DeepSeek V4 Pro |
  | GPT-5.5 | 1.79 (0.18) | 51.56 (0.18) | 10.14 | 5.08 | 11.77 | 0.467 | Kimi K3 |
  | GPT-5.6 Sol | 1.36 (0.22) | 42.70 (0.22) | 10.14 | 4.21 | 8.94 | 0.467 | Kimi K3 |
  | GPT-5.6 Luna | 0.17 (0.16) | 8.80 (0.16) | 0.41 | 21.70 | 28.61 | 0.179 | DeepSeek V4 Flash |
  | Gemini 3.6 Flash (TPU) | 0.72 (0.77) | 20.78 (0.78) | 2.06 | 10.08 | 37.34 | n/a | TPU calibration |

  Opus 5.5 and Sonnet 5.5 are not in the 0926 release; the next release is due as "1226".
- The Computing article reports Claude Fable 5 at >30× GPT-5 nano energy per token and 76.2 Wh per typical agentic session — [Computing](https://www.computing.co.uk/news/2026/ai/new-dashboard-estimates-energy-consumption-of-claude-gpt-and-gemini)
- A French blog's "Opus 5 = 1.61 Wh (range 1.37–1.88 across 7 Opus versions)" matches CLEER's typical-chat values, so it is a CLEER re-publication rather than an independent estimate — [Projet Celsius](https://projetcelsius.com/en/blog/claude-carbon-footprint/) (search snippet only; page not fetched)

### Inferences
- **Energy per dollar is CLEER's de facto bridge from usage to energy.** For Claude Opus-class agentic sessions it is **≈4–5.5 Wh per API-list-price dollar**; Sonnet 5.85–8.1; GPT-5.x 4.2–12.8. A Claude Code/Codex user whose ccusage API-equivalent spend is $X/year would get ≈4.4·X Wh under CLEER (Opus 5). Example [my calc]: $5,000/yr → ~22 kWh → ~15 kg at CLEER's 640 g/kWh (CLEER's carbon/energy ratio is ~0.685 g/Wh including embodied).
- [my calc] Implied **ceiling** on Opus output energy: chat Wh/$ × output price = 12.55 × $25/Mtok ≈ **310 Wh/Mtok output**. It is an upper bound because part of each session's cost is input. That is **15–30× lower than EcoLogits** for the same class (4,800–9,800). The gap is the batch/hardware/precision assumption (B200/B300, high sustained batch, FP8/MoE donors vs FP16 at B = 64 on H100).
- CLEER's ±1 SD is about ±18%, so a ±2 SD band is ≈0.64–1.36× (≈2.1× span) for GPU-served Claude/GPT. The Gemini TPU band is much wider (SD/mean 0.77). CLEER narrows its range by measuring proxies at a known high batch and conditioning on observed speed; it does not shrink model-size uncertainty.

### Gaps
- Per-token intensities are paid ("CLEER Factors"). The public sample CSV holds **synthetic** values only (e.g. "example-large" 7.39e-5 Wh per output token), which must not be cited as real — [factors sample](https://github.com/sustainableaigroup/cleer-public/tree/main/app/factors-sample)
- Token counts per workload are unpublished, so Wh/Mtok cannot be recovered exactly. Only the price-bounded ceiling above is possible.

## 4. Other tools, calculators and Claude Code/Copilot carbon trackers

### Takeaway
Most Claude Code trackers publish **single points**. They derive them from Jegham or Epoch per-query figures plus price ratios (Opus = 2× Sonnet; output = 5× input; cache read = 0.08–0.1× input). Their output-token intensities for Opus cluster around **1,000–5,800 Wh/Mtok**, and their input intensities around **200–400 Wh/Mtok**. Ranges, where given, come from sensitivity toggles rather than distributions.

### Cited Findings
- **claude-carbon** (gwittebolle; repo pushed 2026-12-10) [modelled; single point]. Factors are in gCO2e per Mtok: Fable 156 in / 3,304 out; Opus 78 / 1,652; Sonnet 39 / 826; Haiku 2 / 42. Sonnet is "a 3-point OLS fit" to Jegham's Claude 3.7 Sonnet 0.950 / 2.989 / 5.671 Wh (marginal output:input ≈21:1). Opus = 2× Sonnet ("EcoLogits Opus 4.5+ params and the Anthropic price ratio both imply ~1.7–2x; band 2x–5x"), and Fable = 2× Opus by list price. Haiku comes from the EcoLogits 0.12.0 upper bound (129 Wh/Mtok). Inputs are PUE 1.14 and CIF 0.287. Cache read = 0.08 × input (published range 0.05–0.20) — [claude-carbon factors.json](https://github.com/gwittebolle/claude-carbon/blob/main/data/factors.json)
  - The author's own year: 215 kg (Jan–early Apr 2026, 367 sessions), then **1,190 kgCO2e Jan–late Sep 2026**. Cache-read factor 0→0.20 moves totals 0.65–1.5×. The author says the figure is "more likely low than high" — [dev.to article](https://dev.to/gwittebolle/how-i-measured-1-tonne-of-co2-from-my-ai-coding-sessions-3b3d)
  - [my calc] In energy: Opus ≈ 272 Wh/Mtok input and ≈ 5,760 Wh/Mtok output; Sonnet ≈ 136 / 2,880 (facility, PUE included).
- **Simon Couch, "Electricity use of AI coding agents"** (20 Jan 2026) [modelled; single "pessimistic" point]. Anchored on Epoch's GPT-4o (~2.5 Wh for 10k in / 530 out) with output = 5× input from Anthropic's price ratio: input ≈198 / output ≈990 Wh/Mtok. The pessimistic values actually used (from Epoch's 100k-context 40 Wh case) are input ≈390, output ≈1,950, cache read ≈39 and cache write ≈490 Wh/Mtok. Median Claude Code session ≈41 Wh, median day ≈1,300 Wh. Cross-check: ≈75.5 Wh per dollar. "Napkin math", no range — [simonpcouch.com](https://simonpcouch.com/blog/2026-01-20-cc-impact/)
- **ccwatt** ("Watt Did AI Cost?") [modelled; single class values]. Huge ~175B+ (GPT-4, Claude Opus) 1,000 Wh/Mtok; Large ~70B (Claude Sonnet, GPT-4o) 300; Medium (Haiku) 100; Small 30. Cache creation 100%, cache read 1%. No input/output split, no ranges. Cites Jegham, TokenPowerBench and Epoch — [ccwatt](https://nyanko3141592.github.io/ccwatt/)
- **llm-carbon-index** (wyl2607; pushed 2026-12-11) [modelled; conservative endpoint band]. Every quantity is {low, mid, high}, explicitly "a CONSERVATIVE ENDPOINT BAND, not a" confidence interval; "a bare point number … is a bug". Closed Claude-class energy is **0.0025–0.006–0.015 Wh/token (2,500–6,000–15,000 Wh/Mtok; 6× span; "widest")**. PUE band is 1.1 / 1.25 / 1.56. Closed providers are pinned to an assumed cloud and region (Anthropic: AWS us-east, H100, PUE 1.15) — [llm-carbon-index methodology](https://github.com/wyl2607/llm-carbon-index/blob/main/docs/methodology.md); [closed_models.yaml](https://github.com/wyl2607/llm-carbon-index/blob/main/data/assumptions/closed_models.yaml)
  - Literature anchors: Gemini 0.20/0.24/0.28 Wh (verified; 120 output tokens assumed); OpenAI 0.30/0.34/0.40 (verified: false, "blog claim … report-only"); Jegham short 0.35/0.42/0.50. The test asserts that the project band contains the anchor mid, and an out-of-band result is surfaced, not hidden. Its Gemini rows run *above* Google's figure, which is "expected" given "conservative closed opacity" — [literature_anchors.yaml](https://github.com/wyl2607/llm-carbon-index/blob/main/data/validation/literature_anchors.yaml)
- **green-ai** (georgiostsokas) carries undisclosed sizes, PUE and WUE as intervals and reports "a range with its midpoint". It notes "Closed model sizes are estimates. They drive most of the base model range." It ships EcoLogits' models.json — [green-ai METHODOLOGY](https://github.com/georgiostsokas/green-ai/blob/main/docs/METHODOLOGY.md)
- **Berget co2-calculator**: closed frontier models have no metered data, so "their parameters remain EcoLogits estimates and their concurrency falls back to a generic default". Utilisation is a fixed midpoint of 25% of a 10–40% range (±15 pp) — [Berget METHODOLOGY](https://github.com/berget-ai/co2-calculator/blob/main/METHODOLOGY.md)
- **Carl Boettiger carbon dashboard** [modelled]: "No empirical per-token energy measurement exists for GPT-4, Claude 3/3.5/3.7, or Gemini 1.5/2." Its hypothetical frontier MoE (~1.5T total / ~300B active, FP8, 24× H100) uses prefill 0.5 J/token (≈139 Wh/Mtok) and decode 6 J/token (≈1,667 Wh/Mtok; ~11 J at B = 1, ~4 J at B = 4), GPU-only — [methodology](https://carbon.carlboettiger.info/methodology)
- **Greenpixie** (arXiv:2609.33965) [modelled]: closed models are binned by name (Anthropic: Haiku small, Sonnet medium, Opus large, Fable very large; OpenAI GPT-5.x standard very large; Luna small, Terra medium, Sol large). Hardware and quantisation are sampled uniformly from H100/FP8, B200/FP8 and B200/NVFP4; P(dense) is 80/60/20/0/0% by bin; active and total params are sampled log-uniformly. **Configurations under 20 tok/s decode are rejected.** Output is median + IQR with whiskers at P1–P99. **Price is used only as a plausibility check**: a sample is flagged if implied electricity cost exceeds the API price, with the caveat "not currently definitive" because providers may run at a loss. No per-model numeric results and no calibration to Google/OpenAI/Mistral figures — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- Earlier report: Llopis-Garcia (arXiv:2606.10660) gives a ~2.8× serving range for closed models — [Related work report](https://arxiv.org/abs/2606.10660)

### Inferences
- Peer output-token intensities for Opus-class models span ≈310 (CLEER ceiling) → 1,000 (ccwatt) → 1,650–1,950 (Boettiger, Couch) → 5,760 (claude-carbon) → 4,800–9,800 (EcoLogits) → 2,500–15,000 (llm-carbon-index) Wh/Mtok. That is ~30× across peers, comparable to our own spread. **No peer resolves this with data.** Each narrows its published band by *choosing* a serving regime (high batch on Blackwell for CLEER; B = 64 FP16 for EcoLogits; Jegham per-query for claude-carbon).
- The two Claude Code trackers with real-user totals bracket our range. claude-carbon's ~1.2 t for 9 months is near our high end, and CLEER-style Wh/$ would land near or below our low end.

### Gaps
- Scope3, Climatiq, CodeCarbon, ML CO2 Impact and "AI Wattch" were not checked in this pass. CodeCarbon and ML CO2 Impact measure or estimate local hardware and do not model closed APIs (not re-verified here). No Scope3 or Climatiq closed-model methodology page surfaced in search.
- Copilot-specific trackers: none found.

## 5. Provider-disclosed anchors and how tools calibrate to them

### Takeaway
Google's 0.24 Wh median Gemini Apps prompt (0.10 Wh narrow, 0.14 Wh accelerator-only) is the only frontier-provider disclosure with a method. Peers use it in three ways: **Watershed** to set its per-token hyperscaler default (assuming ~500 tokens per prompt); **CLEER** to solve for TPU batch size; **llm-carbon-index** as a band-containment test. OpenAI's 0.34 Wh is treated as unverifiable. Anthropic has disclosed nothing.

### Cited Findings
- Google [disclosed]: the median Gemini Apps text prompt (May 2025) is 0.24 Wh, 0.03 gCO2e (market-based) and 0.26 mL. Split: accelerators 0.14, host CPU/DRAM 0.06, idle 0.02, PUE overhead 0.02. The narrow boundary is 0.10 Wh. No token count and no interval — [Elsworth et al., arXiv:2508.15734](https://arxiv.org/html/2508.15734v1)
- OpenAI [disclosed, no method]: Altman's "~0.34 Wh per average ChatGPT query" (10 Jun 2025) — [Simon Willison](https://simonwillison.net/2025/Jun/10/sam-altman/). llm-carbon-index keeps it report-only ("blog claim … 'average query' undefined") — [anchors](https://github.com/wyl2607/llm-carbon-index/blob/main/data/validation/literature_anchors.yaml). Greenpixie says it offers "no basis for scrutiny or reproduction" — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- Microsoft Research [modelled, bottom-up]: frontier-scale (>200B) model on H100 gives a median of 0.34 Wh/query, **IQR 0.18–0.67** (≈3.7× IQR span) — [arXiv:2509.20241 via Boettiger](https://carbon.carlboettiger.info/methodology); [Microsoft Research](https://microsoft.com/en-us/research/publication/energy-use-of-ai-inference-efficiency-pathways-and-test-time-compute)
- Mistral Large 2 LCA [disclosed, LCA with ADEME/Carbone 4]: per 400-token Le Chat response, ≈1.14 gCO2e and ≈45 mL water (lifecycle, training included). Mistral calls it "a first approximation" — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai) (figures from prior project notes; not re-fetched this session). Watershed uses its 400-token length to justify a 500-token prompt assumption — [Watershed fn 54](https://arxiv.org/pdf/2608.06733)
- Anthropic: no per-query or per-token energy disclosure found. claude-carbon notes "Anthropic publishes no per-model energy data" — [dev.to](https://dev.to/gwittebolle/how-i-measured-1-tonne-of-co2-from-my-ai-coding-sessions-3b3d). Watershed: "Today, Google is the only frontier-model provider to publish per-prompt figures at this granularity" — [Watershed](https://arxiv.org/pdf/2608.06733)
- Calibration uses:
  - **Watershed**: EI_in = 0.32 Wh/ktok is "derived from Elsworth … 0.24 Wh, combined with an assumed prompt length of roughly 500 tokens and a 3:1 decode-to-prefill electricity ratio". The unknown-provider value of 0.70 Wh/ktok assumes "older accelerators, lower batch sizes" — [Watershed](https://arxiv.org/pdf/2608.06733)
  - **CLEER**: anchors TPU energy to Google's 0.14 Wh accelerator-only figure, solving for batch 4–32 on v6e. Google's figure is used "for calibration, not as an independent validation". DeepSeek V3's disclosed ~1,850 tok/s/GPU is checked against a modelled ~1,822 (<2% off) — [CLEER Tech Report](https://reports.sustainableaigroup.com/CLEER-Tech-Report)
  - **llm-carbon-index**: containment test; the project band must contain the anchor mid — [anchors](https://github.com/wyl2607/llm-carbon-index/blob/main/data/validation/literature_anchors.yaml)
  - **Simon Couch** sanity-checks against "typical query" 0.24 / 0.3 / 0.34 Wh (Google / Epoch / Altman) — [simonpcouch.com](https://simonpcouch.com/blog/2026-01-20-cc-impact/)

### Inferences
- [my calc] Google's 0.24 Wh at an assumed 500 tokens ≈ 480 Wh/Mtok blended, all-in. That is Gemini Apps (likely Flash-heavy), not a Pro/Opus-class model, so it is a floor-ish anchor for frontier closed models.
- A calibration route that narrows ranges legitimately: fix the serving regime from the one disclosure (Google implies high-utilisation TPU fleet serving) and from speed observations (Jegham, CLEER), then let model size be the main residual uncertainty.

### Gaps
- Microsoft and Anthropic have no product-level per-token disclosures. The OpenAI figure has no published method.

## 6. Single number vs range; price- or spend-based conversions

### Takeaway
Single points dominate consumer tools (claude-carbon, ccwatt, Couch, Google). Research tools publish ranges of very different widths: EcoLogits ~1.5–2.8× min–max; CLEER ±18% SD; Jegham ±4–40% SD; Microsoft IQR 3.7×; llm-carbon-index 6× endpoint band; Watershed's tiers give 1.4–1.7× within a tier. **Price is used three ways**: for size inference (EcoLogits GPT-4-Turbo; claude-carbon Opus/Fable multipliers), as a rejection or plausibility filter (Greenpixie), and as an energy-per-dollar conversion (CLEER publishes Wh/$; Watershed's Spend Tier uses 0.134 kgCO2e/USD but calls it an overestimate for frontier APIs).

### Cited Findings
- Watershed AI Emissions Framework (white paper, July 2026; lead author John Bistline, Watershed, with Stanford and Tsinghua contributors; posted as arXiv:2608.06733) — [PDF](https://arxiv.org/pdf/2608.06733); [Trellis coverage](https://trellis.net/article/new-suggested-way-estimate-ai-emissions/):
  - Functional unit is kgCO2e per million tokens plus electricity. Three tiers: Spend → Activity → Provider
  - **Default factors (pre-PUE), hyperscaler / unknown provider**: input 0.32 / 0.70 Wh per 1k tokens (**320 / 700 Wh/Mtok**); output 0.96 / 2.1 Wh per 1k (**960 / 2,100 Wh/Mtok**, a 3:1 decode:prefill ratio). PUE 1.10 / 1.56; grid 341 g/kWh US fallback. Embodied 0.017 / 0.025 kgCO2e/Mtok; training 0.1 / 0.5 kgCO2e/Mtok (10,000 tCO2e over 10^14 lifetime tokens)
  - Caveat: constant per-token factors "will tend to undercount long-context and agentic workloads", while MoE means dense-derived factors "may overstate"; cached input can be disaggregated where hit counts exist
  - Case study ($100k/yr frontier API, ~Claude Sonnet pricing, 13,200 Mtok input + 4,400 Mtok output): Spend Tier 13.4 t (0.134 kgCO2e/USD, Open CEDA BEA 518200); simplified Activity Tier 9.1 t (0.80 Wh/ktok blended, PUE 1.45, 341 g); detailed Activity Tier **5.4 t location / 3.7 t market**; Provider Tier (Google-style) **4.5 / 3.2 t**. "A four-fold range" across tiers. Training adds 1.8 t (32–56% of total), and 5–83% across 10^13–10^15 lifetime tokens
  - On price: "frontier LLM providers charge a premium per token relative to their energy use, which means that the kWh-per-dollar of AI spend is lower than the sector average"
- CLEER publishes `energy_wh_per_usd` per model and workload (table in section 3) — [CLEER data](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/cleer-dashboard-data.csv)
- Simon Couch's infrastructure cross-check is ≈75.5 Wh per dollar — [simonpcouch.com](https://simonpcouch.com/blog/2026-01-20-cc-impact/)
- Greenpixie uses API price only as an upper-bound sanity check, not as an estimator — [arXiv:2609.33965](https://arxiv.org/html/2609.33965v1)
- Google, ML.ENERGY and Mistral publish points with no interval; EcoLogits publishes min/max from parameter counts only (prior project notes) — [Elsworth](https://arxiv.org/html/2508.15734v1); [EcoLogits](https://ecologits.ai/latest/methodology/proprietary_models/)

### Inferences
- Implied Wh per list-price dollar differs about 17× across peers: CLEER 4–6 Wh/$ for Opus agentic vs Couch ~75 Wh/$. [my calc] Watershed's detailed case gives (13,200×320 + 4,400×960) Wh × 1.45 ≈ 12.3 MWh per $100k ≈ 123 Wh/$. A price-bounded cross-check (Greenpixie-style: electricity cost ≤ some fraction of list price) would cut only the extreme high tail. At $0.08/kWh, even 75 Wh/$ is 0.6% of revenue, so price rejects almost nothing unless tied to a margin or capex model.
- The cleanest narrowing levers peers actually use: (a) fix serving regime (batch/hardware) by measurement on open proxies at observed speed (CLEER); (b) report a central estimate with a *stated-scenario* band rather than compounding endpoints (Watershed tiers, CLEER SD); (c) separate the location vs market and training choices into labelled variants instead of folding them into the range (Watershed).

### Gaps
- Watershed's Figure 2 per-model points (e.g. the Opus 3 → Sonnet 4.5 "two-fold per-prompt efficiency gain" and GPT-5 nano→full "three- to four-fold") are only in figures, so the values were not extracted.

## 7. Typical Wh/Mtok and gCO2e/Mtok for frontier closed models vs our mid

### Takeaway
Published per-Mtok values for Opus/GPT-5-class output tokens run from **~300 Wh/Mtok (CLEER-implied ceiling)** through **~1,000–2,100 (Watershed, Couch, ccwatt, Boettiger)** to **~5,000–15,000 (claude-carbon, EcoLogits, llm-carbon-index)**. Input tokens run **~140–700 Wh/Mtok**, and cache reads ~1–10% of input. The consensus middle, if any, is the Watershed/Couch cluster (~1–2 kWh/Mtok output, ~0.2–0.7 kWh/Mtok input, pre-cache).

### Cited Findings
| Source | Label | Input Wh/Mtok | Output Wh/Mtok | Cache read | Boundary |
|---|---|---|---|---|---|
| CLEER Opus 5 (implied ceiling, [my calc] 12.55 Wh/$ × $25) | modelled | — | ≤ ~310 | priced in | facility + embodied, PUE 1.45 |
| Google Gemini Apps (0.24 Wh / ~500 tok, [my calc]) | disclosed + assumption | ~480 blended | — | — | facility |
| Watershed hyperscaler / unknown | modelled | 320 / 700 (pre-PUE) | 960 / 2,100 (pre-PUE) | can be split | facility via PUE |
| Simon Couch (Epoch-based / pessimistic) | modelled | 198 / 390 | 990 / 1,950 | 39 | not stated |
| ccwatt Opus / Sonnet | modelled | 1,000 / 300 (no split) | same | 1% | not stated |
| Boettiger hypothetical frontier MoE | modelled | ~139 | ~1,667 | none | GPU-only marginal |
| claude-carbon Opus / Sonnet ([my calc] g ÷ 0.287) | modelled | 272 / 136 | 5,760 / 2,880 | 0.08× input | facility (PUE 1.14) |
| EcoLogits Opus 5.5 / GPT-5.5 ([my calc]) | modelled | 0 | 4,779–9,801 / 6,039–14,206 | 0 | facility |
| llm-carbon-index closed Claude-class | modelled | — | 2,500 / 6,000 / 15,000 | — | IT, PUE band separate |

Sources: [CLEER data](https://github.com/sustainableaigroup/cleer-public/blob/main/data/v1/cleer-dashboard-data.csv); [Elsworth](https://arxiv.org/html/2508.15734v1); [Watershed](https://arxiv.org/pdf/2608.06733); [Couch](https://simonpcouch.com/blog/2026-01-20-cc-impact/); [ccwatt](https://nyanko3141592.github.io/ccwatt/); [Boettiger](https://carbon.carlboettiger.info/methodology); [claude-carbon](https://github.com/gwittebolle/claude-carbon/blob/main/data/factors.json); [EcoLogits](https://github.com/mlco2/ecologits/blob/main/ecologits/data/models.json); [llm-carbon-index](https://github.com/wyl2607/llm-carbon-index/blob/main/docs/methodology.md)

- gCO2e/Mtok published directly: claude-carbon Opus 78 in / 1,652 out; Sonnet 39 / 826; Fable 156 / 3,304 (at 0.287 kg/kWh) — [claude-carbon](https://github.com/gwittebolle/claude-carbon/blob/main/data/factors.json). Watershed embodied 17–25 g/Mtok and training 100–500 g/Mtok — [Watershed](https://arxiv.org/pdf/2608.06733)
- User-year comparators: claude-carbon author 1,190 kg for Jan–Sep 2026 of Claude Code — [dev.to](https://dev.to/gwittebolle/how-i-measured-1-tonne-of-co2-from-my-ai-coding-sessions-3b3d). Couch: median Claude Code day ≈1.3 kWh, i.e. ~475 kWh/yr if every day were median [my calc] — [Couch](https://simonpcouch.com/blog/2026-01-20-cc-impact/)

### Inferences
- Our 170 kg mid would sit between CLEER-style (low) and claude-carbon-style (high) user-year totals. Without the user's token mix I cannot place it exactly. A useful check is to recompute the same year under (i) CLEER Wh/$ × ccusage spend, (ii) Watershed hyperscaler factors with cache split, and (iii) claude-carbon factors. If our mid falls inside the (i)–(iii) span, that span (likely ~5–10×) is a defensible, peer-anchored replacement for the 49× band.
- Cache treatment dominates Claude Code totals. Peers use 0.01× (ccwatt), 0.08× (claude-carbon) and 0.1× (Couch, price-based) of input energy, and EcoLogits ignores input entirely, so the cache factor should be a named, separately reported sensitivity.

### Gaps
- No peer publishes measured per-token energy for any Claude or GPT-5.x model. All values above are modelled, and the spread across peers (~30× for Opus output tokens) is itself evidence that the literature cannot yet justify a range much narrower than ~3–5× without choosing a serving-regime scenario.
