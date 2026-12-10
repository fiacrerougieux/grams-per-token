# Allocating LLM training emissions to inference requests and tokens: standards, papers, tools

Scope note: `reports/AI inference carbon standards.md` and `research_notes/AI inference carbon standards/*.md` already cover SCI, SCI for AI, L.1801 and the GHGP ICT guidance in general. This file covers only training allocation. Where a clause was verified in an earlier note and not re-read here, it is marked "(repo note)" with the original source link.

## 1. Standards: what each says about training allocation

### Takeaway
No standard gives a normative formula for amortising training into a per-token figure. Two positions exist. SCI for AI keeps training out of the consumer per-token score by design, and puts it in a separate Provider SCI measured per FLOP, per training token or per billion parameters. The LCA-family documents (ITU-T L.1801, AFNOR Spec 2314) do include training in the product footprint, but they require it to be *reported separately* (L.1801) or keep it as a separate fixed term b in "ax + b + cy" (AFNOR). Their allocation key is "estimated inference volumes" or "prorata the number of inferences", with the lifetime chosen a priori and documented. The GHG Protocol corporate standard does not amortise at all. The ICT guidance treats software development as an optional, non-attributable process. All of these converge on the same practical answer: a separately labelled line, allocated by usage volume, with assumptions stated.

### Cited Findings
**GSF SCI for AI (ratified 17 Dec 2025)**
- FAQ: the authors "decided not to include training emissions in the Consumer SCI calculation for several reasons" — [FAQ.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/FAQ.md):
  - "Clear boundaries: Keeping training emissions solely within the Provider boundary maintains clean, non-overlapping responsibility areas"
  - "Agency alignment: Consumers typically have no control over how models are trained"
  - "Measurement simplicity: Separating training from inference creates more straightforward measurement methodologies"
  - "Incentive clarity: It focuses Consumer attention on what they can control - the efficiency of runtime operations"
- FAQ: "This doesn't mean training emissions are ignored - they're captured in the Provider SCI score, which Consumers can consider when selecting AI systems" alongside the Consumer SCI. "Training emissions are included in the Provider SCI calculation only." — [FAQ.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/FAQ.md)
- FAQ on transfer learning: "By attributing training emissions to providers", the specification "encourages reuse of existing models rather than training from scratch." Provider functional units "align with neural scaling laws (parameters, training tokens, FLOPs)". The FAQ does not discuss fine-tuning or foundation-model allocation to deployers — [FAQ.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/FAQ.md)
- SPEC (repo note): Provider functional units "shall" be per FLOP, per training token or per billion parameters, stating gross vs effective (MoE active) parameters. The Provider boundary must include all epochs, intermediate and test runs, failed or aborted runs, hyperparameter sweeps and discarded checkpoints. Market-based measures shall not reduce the score — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Critique: SCI for AI "define[s] a formula structure (emissions per functional unit per unit time) but leave[s] boundary definition and lifetime estimation to the implementer" — [Bashir et al. 2026 (AWS), ACM SIGENERGY EIR 6(2)](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)

**ITU-T L.1801 (02/2026) = ETSI ES 204 135** (repo note, [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items))
- Clause 8.1.1: "initial training shall be calculated as part of the LCA production stage"; "inference and continuous learning (as part of re-training) shall be calculated as part of the LCA use stage"; "It is required that the training impact is also reported separately."
- Clause 8.1.3.4 (allocation), for foundation models: "Allocate its embodied and pre-training impacts by estimated inference volumes and number of derived models where available. If widely deployed foundation model is used, best estimates for allocation should be sought from secondary data or literature and assumptions should be documented." Notes warn that growing inference volume changes the allocation and that further guidance is needed.
- Reporting (8.1.6): "Report energy consumption specific to the AI system, reporting training and inference processes separately." Shared infrastructure is allocated by usage, e.g. "energy or time-based allocation".

**AFNOR Spec 2314, "Référentiel général pour l'IA frugale" (June 2024)** — read from the full text ([PDF via les-enovateurs](https://les-enovateurs.com/association/contribution/refentiel_general_IA_frugale_AFNOR.pdf); [AFNOR announcement](https://www.afnor.org/en/news/artificial-intelligence/reference-framework-reduce-environmental-impact-ai/)). Mistral's Large 2 LCA followed it ([Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)).
- §2.1.1, functional unit of an AI system: « Mettre à disposition le système sur une année pour x requêtes » ("make the system available for one year for x requests"). The year must be a stabilised inference period. The output takes the form **a·x + b + c·y**, where:
  - a = environmental cost of one inference
  - x = number of requests in a year
  - b = « coût environnemental des entraînements et autres coûts fixes » (cost of the training runs and other fixed costs)
  - c = cost of one retraining
  - y = number of retrainings in a year (may be zero)
- The service-level unit is « Fournir le service sur une année à l'ensemble des utilisateurs », adding web servers, network and user terminals.
- §2.1.2: « Il faudra veiller à bien compter chaque entraînement (y compris ceux n'ayant pas abouti) » ("take care to count every training run, including those that did not succeed"). The whole lifecycle (inception, design and development, V&V, deployment, operation, re-evaluation, retirement) is in scope.
- §2.1.3, reused sub-models (e.g. a pre-trained model inside the service): « L'intégration des sous-modèles se fera via une clé d'allocation au prorata du nombre d'inférences (avec la meilleure estimation possible du nombre total d'inférences sur la durée de vie du modèle, sur le mode de choix a priori de la durée de vie en ACV) » ("integrate sub-models via an allocation key prorated on the number of inferences, using the best estimate of total inferences over the model's lifetime, choosing the lifetime a priori as in LCA"). Reused datasets are allocated pro rata to estimated lifetime downloads.
- Reporting (Annex) requires stating the « méthode d'allocation (par volume, par temps d'exécution, par nombre de requêtes...) ».

**GHG Protocol**
- The corporate standard "reports annual emissions without amortization; the product-level standard and ISO 14067 are the relevant frameworks for per-unit lifecycle allocation". The GHG Protocol "does not prescribe amortization ... and does not allocate one-time training cost across future use" — [Bashir et al. 2026](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- ICT Sector Guidance (repo note): energy for software development is listed among *non-attributable (optional)* processes for cloud services (§4.4.3). Embodied emissions "should be amortized over the expected in-use lifetime" (§4.4.4). Shared components are allocated by a "limiting or constraining factor" (§1.8.4) — [GHGP ICTSG](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- ISO 14044 offers three procedures for a shared upstream process: physical causality, economic allocation and system expansion. For foundation models, physical allocation needs each deployer's inference share, which is unobservable for open weights. Economic allocation needs revenue data that will not be disclosed. System expansion is "ill-defined" because downstream products are not substitutes — [Bashir et al. 2026](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)

**IEEE P7100, ISO/IEC, prEN 18287, EU AI Act**
- IEEE P7100 is an active PAR (June 2024) with no published text. No training-allocation clause was found — [IEEE SA](https://standards.ieee.org/ieee/7100/11671/) (repo note)
- ISO/IEC TR 20226:2025 is an informative technical report. No allocation formula was found (repo note) — [iTeh](https://standards.iteh.ai/catalog/standards/iso/cd5b39bb-f73e-4ca9-9c41-c6ec8ecadcdc/iso-iec-tr-20226-2025)
- EU AI Act Annex XI asks GPAI providers for model (training) energy in absolute terms, with no per-query allocation (repo note) — [Annex XI](https://artificialintelligenceact.eu/annex/11/)

### Inferences
- SCI for AI and L.1801 do not actually conflict for an estimator. SCI forbids training *inside* the consumer score but does not forbid a separate line. L.1801 *requires* training to be reported separately. One optional line, never summed into the headline and labelled "outside SCI Consumer score; L.1801 production-stage, allocated by estimated inference volume", satisfies both.
- AFNOR's a·x + b + c·y is per year of service, not per token. Dividing by x gives a + (b + c·y)/x per request, which is the same structure as T/N with the lifetime set to one year. Per-token allocation is a refinement neither L.1801 nor AFNOR forbids. L.1801's own functional-unit example is tokens.

### Gaps
- No access to the L.1801 text beyond the earlier note. The exact wording of the notes under 8.1.3.4 (on growing inference volume) was not re-quoted here.
- AFNOR Spec 2314 does not say how to handle a third-party API model whose b is unknown. It also gives no default lifetime.
- No ISO/IEC or IEEE text with a training-amortisation clause exists publicly as of December 2026. GHGP Product Standard chapter 9 allocation clauses were not re-read here.

## 2. Papers: formulas, defaults and training shares

### Takeaway
The recent literature has a simple core, amortised carbon per unit = T / N. The disagreement is about the numerator boundary (final run vs full development, a 2–25× multiplier) and the denominator (lifetime units, 10¹³–10¹⁵ tokens for a frontier model). Bistline et al. (2026) give the only proposed per-token defaults: E_train = 0.1 kg/MTok (hyperscaler) and 0.5 kg/MTok (unknown provider). Bashir et al. (AWS, 2026) is the most rigorous treatment of the method. It recommends tokens as the LLM unit, a conservative lifetime with periodic true-up, and full disclosure of boundary and lifetime. It shows that training's share of lifecycle emissions runs from 2% to 99% depending on volume and boundary.

### Cited Findings
**Bistline, Ulissi, Davis et al., arXiv 2608.06733 (7 Aug 2026), "Estimating GHG Emissions from AI Use"** — [PDF](https://arxiv.org/pdf/2608.06733)
- Formula (Activity Tier): "Amortized training emissions (kgCO2e, reported separately) = E_train * (I + O)", applied to input plus output tokens with no prefill/decode weighting. "Amortized training emissions are reported as a distinct line item, so that the term (which carries the highest uncertainty) does not obscure the rest."
- Defaults in Table 2: E_train = "0.1 kgCO2e per million tokens" (hyperscaler) and "0.5 kgCO2e per million tokens" (unknown provider), "presented here for feedback". Footnote 53: "Frontier-model training assumed to be 10,000 tCO2e (based on Llama 3.3 model card) amortized over a central estimate of 10^14 lifetime tokens. The unknown provider value reflects a smaller assumed lifetime token base." (Check: 10⁷ kg / 10⁸ MTok = 0.1 kg/MTok.)
- Lifetime-token basis (Table 4): "Central estimate: 100 trillion tokens served over model lifetime. Highly uncertain; range of 10^13 to 10^15 explored below. Based on reported usage patterns for major frontier models (e.g., ~100M daily active ChatGPT users, ~500 tokens/query, ~2-year deployment)."
- Rationale for inclusion: "From a Life Cycle Assessment (LCA) perspective, a trained model is a form of capital good ... Capital goods are included in the inventory boundary unless proven to be negligible" (citing ISO 14040/44). Footnote 19: the aim is "spreading emissions across the output the model serves over its deployed life, not to attribute them to a single query, customer, or reporting period."
- Numerator boundary: "the final training run is only one component of a model's broader development compute", which also includes ablations, hyperparameter searches, smaller-scale experiments, synthetic data generation, fine-tuning, undeployed runs and RLHF reward-model training. Epoch AI finds "final training runs account for a minority of total R&D compute." Footnote 25: near-term estimates "will likely undercount training emissions from frontier models, because the upstream multiplier from failed runs and experiments is omitted."
- Deprecation (fn 22): "when GPT-3.5 was superseded by GPT-4, GPT-3.5's training emissions should be amortized over its actual deployed life, however brief ... Mid-life deprecation raises the per-token training intensity of the superseded model."
- Distillation is treated as open-loop recycling. "The teacher's inference compute during distillation is a measurable input to the student's training ... However, the teacher's training emissions remain attributed to the teacher alone", by analogy with recycled aluminium (ISO 14044/14067).
- Why a separate line: "an interim approach is to report training emissions as a separate line item rather than rolling them into a per-token operational figure. This approach preserves transparency and avoids locking in an amortization or scope convention before the field has reached consensus." Inference is prioritised because it connects with levers "which are unavailable for sunk training costs".
- Share results: "Amortized training adds 1.8 tCO2e, which is roughly 32% of the location-based operational total and about 47% of the market-based one." Elsewhere: "Training is highly uncertain and contributes 32-56% of the total AI emissions footprint." Over lifetimes of 10¹³ to 10¹⁵ tokens, "Training can be as little as 5% or as much as 83% of total emissions."
- Provider disclosure options: GPU-hours plus hardware plus tCO2e (Meta style), or "embeds training as an amortized per-token contribution, a ratio that plugs into customer calculations without providing the numerator or denominator explicitly."

**Bashir, Grimaldi, Raihanian Mashhadi, Taptich, Weldemariam, Srinivasan, Bradley, Bateman (AWS/Amazon), "Amortizing AI Training Carbon Footprint: Challenges, Limitations, and a Path Forward", ACM SIGENERGY Energy Informatics Review 6(2), July 2026 (HotCarbon)** — [PDF](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- Base formula: "Amortized carbon per request = Total training emissions / Total lifetime requests served". Training share (Eq. 1): **f = a/(a + c_op) = T/(T + N·c_op)**, with a = T/N and c_op = operational carbon per request.
- Numerator boundary: "The final run accounted for 37% of total project emissions for BLOOM, 50% for OLMo, and 4% for the Moshi speech model." BLOOM is 24.7 t (dynamic GPU, final run), 39.3 t (+ idle and infrastructure), 50.5 t (+ embodied) and 123.8 t (full project). "the boundary alone moves the numerator fivefold." The R&D multiplier (total project ÷ final-run GPU-hours) is "2–3× for well-understood architectures and up to 25× for novel model types".
- Tiered boundary. Tier 1 (reportable now): final run, full-system power including idle and PUE, public embodied, annual average location-based grid. Tier 2: R&D multiplier, primary embodied, hourly grid. Tier 3 (needs consensus): base-model attribution to fine-tuners, average vs marginal and location vs market.
- Functional unit: "For LLM-only deployments, token-based accounting (per output token or per I/O token pair) provides the best balance", with a secondary compute-weighted unit (device-seconds) reported for comparison. Per-request units vary "6× within a single model and over 25× across task types".
- Lifetime: observed deployment of 13–25 months for frontier LLMs (GPT-3.5 Turbo ~16, Claude 2 ~13, Llama 2 ~14, GPT-4 ~25, Llama 3 13+). "Traffic to ChatGPT increased 55% following the release of GPT-4o, retroactively shifting per-request training attribution by 40%."
- Recommended procedure: a conservative initial lifetime, then "Periodic true-up" (quarterly or annual, applied prospectively), then "Final reconciliation" at retirement. "If lifetime was overestimated ... the residual must be assigned rather than discarded." For open-weight models, use proxies (downloads, API sampling) giving "order-of-magnitude bounds".
- Fine-tunes and model families: "If every deployer of Llama 3 reports the full training cost, the same emissions are counted thousands of times". Options: (a) only the trainer reports; (b) the trainer publishes a per-download or per-API-call factor; (c) each deployer reports a declared fraction. "None of these has been adopted." Updates (RLHF, refreshes) can be treated either as a new model or as an addition to the numerator amortised over the remaining lifetime. "No standard addresses this question."
- Sunk cost and decision context: for "real-time operational scheduling, embodied emissions are sunk costs: routing decisions cannot influence them, and including them in optimization metrics conflates avoidable with unavoidable costs" (citing Bashir et al., "The Sunk Carbon Fallacy", ACM SoCC 2024). "In this paper, training amortization is an accounting exercise".
- Compounded divergence: boundary ≈5× × functional unit 6–25× × lifetime ≈2× puts "two methodologically defensible reports of the same model more than two orders of magnitude apart". Training share (Table 3) for a frontier model with ~45,000 MWh training energy:

  | Requests/day | Tier 1 (narrow) | Tier 2 (wide) |
  |---|---|---|
  | 10 million | 94% | 99% |
  | 100 million | 63% | 89% |
  | 2.5 billion | 6% | 25% |
  | 10 billion | 2% | 8% |

  Conclusion: omitting training excludes "6% to 94% of lifecycle emissions depending on volume and boundary."

**Llopis-Garcia et al., arXiv 2606.10660 (v4 Nov 2026), four-tier Scope 3 Cat 1 method** — [HTML v4](https://arxiv.org/html/2606.10660v4); [abs](https://arxiv.org/abs/2606.10660)
- Training term: EF_tr = 10⁶ × E_train / ((S/12) × 365 × V), in kg CO2e per million billed tokens. S is service life in months and V is tokens per day.
- Final-run E_train by class: 420 / 2,040 / 8,930 tCO2e (small / mid / frontier), proxied from Meta's Llama 3.1 disclosures. Lifetime N = 6.95 × 10¹⁴ tokens (S = 12 months, V = 1.905 × 10¹² tokens per day, from an OpenAI disclosure), with S ranging 6–18 months from AWS and Microsoft retirement policies.
- Mid-class training term ≈ 0.00293 kg/MTok against a total factor of 0.0388 kg/MTok at the world grid, so training is ≈ 7.5% of the factor. This is WebFetch arithmetic from Tables 5–6 and should be re-checked.
- Full development instead of the final run: factor ×1.46 (d = 0.67) to ×2.94 (d = 2.5), with d = 1.5 central. Final runs are 9.6–22.6% of R&D compute (Denain and Wu, Epoch AI, 2026). Customer fine-tuning is out of scope.

**Greenpixie, Horswill et al., arXiv 2609.33965 (Sep 2026)** — [HTML](https://arxiv.org/html/2609.33965v1)
- §3.2.1: "The factor is the ratio of the total energy cost (training + inference) divided by the total inference energy cost", i.e. uplift = 1/inference share. "Multiple sources estimate that around 80-90% of total energy costs is inference for widely-used models"; "we consider a range of uplifts between 1.1× (90% inference; widely-served) to 1.67× (60% inference; lightly-served)." Sources [52]–[55] are Patterson 2022, an AWS Inferentia talk, HPCwire and MIT Tech Review.
- The uplift multiplies operational energy (not a separate line) and "is propagated into the systematic uncertainty". For proprietary models it is sampled from a uniform prior. Training's implied share of the total is 9–40%.

**Mistral Large 2 LCA (Jul 2025, Carbone 4 + ADEME, AFNOR 2314 method)** — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- 20.4 ktCO2e for training plus 18 months of use. Per 400-token Le Chat response: 1.14 gCO2e, labelled "the marginal impacts of inference", so it excludes training.
- Proposed indicators: (1) absolute training impacts; (2) marginal inference impacts; (3) the ratio of total inference to total lifecycle impacts. 1 and 2 "could be mandatory", 3 is internal or optional.
- 85.5% of GHG comes from "model training and inference" combined, with no split published. Hardware manufacturing, transport and end-of-life are 11% — [Simon Willison](https://simonwillison.net/2025/Jul/22/mistral-environmental-standard/); [The Batch](https://www.deeplearning.ai/the-batch/french-ai-startup-discloses-full-lifecycle-consumption-and-emissions-for-mistral-large-2)

**Luccioni, Jernite, Strubell, "Power Hungry Processing" (FAccT 2024)** — [arXiv HTML](https://arxiv.org/html/2311.16863)
- §4.3 cost parity, where inference energy equals training plus fine-tuning energy, ranges "from around 200 million inferences for the smallest model, BLOOMz-560M to over 590 million inferences for the biggest model, BLOOMz-7B." Table 5:

  | Model | Training (kWh) | Fine-tuning (kWh) | Inference (kWh/query) | Parity (queries) |
  |---|---|---|---|---|
  | BLOOMz-7B | 51,686 | 7,571 | 1.0e-4 | 592,570,000 |
  | BLOOMz-3B | 25,634 | 3,242 | 7.3e-5 | 395,602,740 |
  | BLOOMz-1B | 17,052 | 1,081 | 6.2e-5 | 292,467,741 |
  | BLOOMz-560M | 10,505 | 543 | 5.4e-5 | 204,592,592 |

- Fleet shares cited there: Google 2022 "attributed 60% of its ML energy use to inference, compared to 40% for training". Meta 2021 "attributed approximately one-third of their internal end-to-end ML carbon footprint to model inference". AWS: inference is "80 to 90% of total ML cloud computing demand".
- BLOOM numerator ladder (Luccioni et al. 2023, via Bashir): 24.7 → 50.5 t, full project 123.8 t.

**Scope3 training methodology (preview)** — [preview.methodology.scope3.com/training](https://preview.methodology.scope3.com/training.md)
- Training total = embodied (cluster embodied per hour × training time) + usage (energy per GPU-hour × GPU-hours × average grid intensity). Normalisation fallbacks: most common GPU for the training year, US location, average PUE, and OpenCarbonEval for GPU-hours.
- Amortisation: training per inference = TPI = TCR/PCR (training cost ÷ projected inferences). It is billed monthly as TC/N × TPI over use life N (the ChatGPT example uses 14 months, ~7T inferences per month). Remaining cost is tracked and re-forecast from actual inferences, a running true-up. The developer "could publish the percent of amortized training cost remaining".

**Other**
- Patterson et al. 2022 (IEEE Computer, arXiv 2204.05149): the 60% inference / 40% training ML-energy split at Google for 2019–2021. Cited above via Luccioni; the original was not re-read.
- Wu et al. 2022 (Meta, MLSys, arXiv 2111.00364): the one-third inference share (via Luccioni). A frequently quoted per-phase split (data / experimentation+training / inference) was not verified.

### Inferences
- Defaults diverge by about 34× for nominally the same quantity:
  - Bistline: 10,000 t / 10¹⁴ tokens = 0.1 kg/MTok (1e-4 g/token).
  - Llopis-Garcia (mid): 2,040 t / 6.95 × 10¹⁴ tokens ≈ 0.003 kg/MTok.
  
  The difference is almost entirely the numerator and denominator choice. This confirms Bashir's point that per-token training figures are artefacts of declared assumptions.
- Converting Bistline to grams per typical exchange (1,000 input + 500 output tokens): 1,500 × 1e-4 g ≈ 0.15 g training at hyperscaler defaults and 0.75 g at unknown-provider defaults. Bistline's own operational defaults for the same exchange (hyperscaler, 341 g/kWh, PUE 1.1) give (0.32 + 0.48) Wh × 1.1 × 0.341 ≈ 0.30 g. Training would then be about a third of the total, in line with their 32% figure.
- Bistline's "32%" is training ÷ *operational* (1.8/5.4), not ÷ total. As a share of operational plus training it is ≈ 25% location-based and ≈ 33% market-based (1.8/5.5). The "32–56%" headline and the statement that this sits "at the lower end of the Figure 7 range" of lifetimes (10¹⁴ is described as central) are internally inconsistent. Quote with care.
- Bashir's Eq. 1 is the cleanest formula for a "share of total" readout, and it makes the dependency explicit. Training share falls as N·c_op grows, so it rises on clean grids and efficient serving. Bistline states the same: "This fraction rises as the operational footprint shrinks."

### Gaps
- Bistline Figure 7 values (per-lifetime-token totals) are in a chart only; only the 5% and 83% endpoints are in the text.
- Llopis-Garcia §S9.5 (derivation of d) was not read, and the 7.5% share is derived, not stated.
- No 2025–2026 paper was found that formally argues *consequential/marginal* per-token training allocation, e.g. "the marginal query causes zero training emissions" or "demand signals cause future training". The closest are Bashir's sunk-cost remark (citing "The Sunk Carbon Fallacy", SoCC 2024) and Bistline's "sunk training costs". A dedicated search was not run, given the tool-call budget.
- Patterson 2022 and Wu 2022 were not re-read at source.

## 3. Tools: who includes training, and how lifetime is chosen

### Takeaway
Most per-request tools exclude training. EcoLogits models only usage plus embodied. HF AI Energy Score, ML.ENERGY and CodeCarbon measure runtime energy. Mistral's per-response figure is "marginal". Three tools include training:
- Berget co2-calculator: optional, off by default, T / 100M default lifetime queries.
- Greenpixie: a 1.1–1.67× multiplier inside the operational number.
- Scope3: TPI = training ÷ projected inferences, with monthly true-up.

None publishes a defensible lifetime-token default, and Berget's request-count default makes training dominate by about 1,000×.

### Cited Findings
- **EcoLogits**: the LLM inference methodology has two terms, usage and embodied, and does not mention training — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- **Berget co2-calculator** (MIT, GSF SCI-AI-based) — [METHODOLOGY.md](https://github.com/berget-ai/co2-calculator/blob/main/METHODOLOGY.md); [README](https://github.com/berget-ai/co2-calculator):
  - "Model training is excluded by default (the option exists in the API but is off in the app)."
  - Formula: "C_training_per_query = CO₂_training_grams / estimatedLifetimeQueries"; §6.1 "C_training = total training CO₂ / expected lifetime queries". When enabled it is a component of C_total, not a separate line.
  - Default "estimatedLifetimeQueries = 100,000,000 (100M queries)", "intentionally conservative (lower than typical) to avoid undercounting per-query training cost". It is justified by "models are typically deployed for 12-24 months" and by OpenRouter stats ("GPT-4o Mini has >10B lifetime requests as of 2025"). "For models with available usage data (OpenRouter API), we use actual lifetime query counts instead of the default".
  - Training CO₂ is from disclosures where available. Otherwise: "CO₂_training (tonnes) ≈ P_params × 0.15 × T_hours × CI_training / 1e6", "±50% uncertainty", with 348 g/kWh US eGRID as the default grid.
  - Using its listed Gemma 4 31B training figure (≈4,100 t, per the fetch summary, not independently checked), 100M queries gives ≈41 g/query against 43.4 mg operational plus embodied, about 1,000×.
- **Greenpixie**: a 1.1–1.67× uplift on operational energy, propagated as systematic uncertainty — [arXiv 2609.33965](https://arxiv.org/html/2609.33965v1)
- **Scope3**: TPI = TCR/PCR, use-life N per model (ChatGPT example 14 months), monthly true-up of the remaining training cost — [Scope3 preview](https://preview.methodology.scope3.com/training.md)
- **HF AI Energy Score v2**: GPU-only measured inference energy per 1,000 queries, no training (repo note) — [HF blog](https://huggingface.co/blog/sasha/ai-energy-score-v2)
- **CodeCarbon / ML.ENERGY**: runtime energy trackers and benchmarks that measure whatever job they wrap. Neither amortises training into inference. No amortisation feature was found in this pass (not re-verified at source).

### Inferences
- Berget's choice shows why a request-count denominator is dangerous for a frontier-scale numerator. 100M requests is roughly 2–3 orders of magnitude below observed frontier volumes (Bashir's Table 3 uses 10M–10B per *day*). For grams-per-token, tokens with a lifetime in the 10¹³–10¹⁵ range (Bistline) are the defensible scale.
- Greenpixie's multiplier and Bistline's per-token addend are mathematically related. Multiplier = 1 + E_train/E_op_per_token. A multiplier silently couples training to the grid and efficiency of *serving*, which is physically wrong because training happened elsewhere. A per-token addend in kg/MTok keeps them independent.

### Gaps
- The Berget API option name was not found. Its per-model OpenRouter lifetime counts were not inspected.
- CodeCarbon, ML.ENERGY and AI Energy Score were not re-read for any 2026 training-amortisation feature.

## 4. Allocation choices: tokens vs requests vs time; fine-tunes, distillation, families, development vs final run; uncertainty

### Takeaway
The consensus key for LLMs is usage volume: tokens (Bashir, Bistline, Llopis-Garcia, L.1801 "inference volumes") or requests/inferences (AFNOR, Scope3, Berget, Bashir's general form). Tokens are preferred for LLMs. Time-based allocation is reserved for hardware embodied. On boundary, Tier 1 is the final run with full-system power. A development multiplier of ×1.5–3 (well-understood architectures) up to ×25 (novel) is a documented sensitivity. Fine-tunes inherit nothing by convention unless the trainer publishes a factor. Distillation students do not inherit the teacher's training. Deprecation shortens the lifetime. Uncertainty should be handled with scenarios and periodic true-up, not point estimates.

### Cited Findings
- Unit choice: requests are "High" on measurability and "Weak" on compute correlation, with a "6–25× complexity variation". Per output token is high on measurability, moderate on compute correlation, and fails on "Reasoning-heavy short outputs". Per input/output token has the same failure mode, and "input adds noise". Device-seconds correlate strongly but are "Opaque; hard to forecast". Value-based is "Subjective; incomparable" — [Bashir et al. 2026, Table 1](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- Fairness–tractability trade-off: requests are the easiest to forecast. Tokens additionally need average length. Device-seconds need the complexity distribution — [Bashir et al. 2026 §3.2](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- Bistline applies E_train to (I + O) unweighted, i.e. all tokens equal for training, while operational energy weights decode at ~3× prefill — [arXiv 2608.06733](https://arxiv.org/pdf/2608.06733)
- Time vs output for hardware: "time is a proxy for the more fundamental allocation basis: the share of a hardware unit's functional output (e.g., accelerator-hours, energy throughput, tokens processed) consumed by a given workload" — [Bistline fn 22](https://arxiv.org/pdf/2608.06733)
- Development vs final run:
  - Final run share of the project: BLOOM 37%, OLMo ~50%, Moshi 4% — [Bashir](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
  - Final runs are 9.6–22.6% of R&D compute, and a development-inclusive factor is ×1.46–2.94 — [Llopis-Garcia](https://arxiv.org/html/2606.10660v4)
  - SCI for AI Provider and AFNOR both require failed runs to be counted — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md); [AFNOR 2314 §2.1.2](https://les-enovateurs.com/association/contribution/refentiel_general_IA_frugale_AFNOR.pdf)
- Fine-tunes and families:
  - L.1801 allocates pre-training "by estimated inference volumes and number of derived models" — [L.1801](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
  - AFNOR allocates sub-models pro rata to lifetime inferences — [AFNOR 2314 §2.1.3](https://les-enovateurs.com/association/contribution/refentiel_general_IA_frugale_AFNOR.pdf)
  - Bashir lists three unadopted options (trainer-only; trainer-published per-download or per-call factor; declared fraction) — [Bashir](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
  - SCI for AI attributes training to providers to "encourage reuse" — [FAQ](https://github.com/Green-Software-Foundation/sci-ai/blob/main/FAQ.md)
  - Power Hungry reports fine-tuning as 4.5–15% of pre-training energy for BLOOMz (e.g. 7,571 vs 51,686 kWh for 7B) — [arXiv 2311.16863](https://arxiv.org/html/2311.16863)
- Distillation: the student counts the teacher's distillation *inference* compute, and the teacher's training stays with the teacher — [Bistline](https://arxiv.org/pdf/2608.06733)
- Updates and continual learning:
  - L.1801 puts continuous learning in the use stage, reported separately — [L.1801](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
  - AFNOR adds c·y per year for retrainings — [AFNOR 2314](https://les-enovateurs.com/association/contribution/refentiel_general_IA_frugale_AFNOR.pdf)
  - Bashir: either a new model, or added to the numerator and amortised over the remaining life — [Bashir](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- Uncertainty:
  - Bashir: prospective-LCA "scenario analysis and sensitivity testing, not point estimation"; conservative initial lifetime, then periodic true-up, then final reconciliation — [Bashir §4](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
  - Bistline explores 10¹³–10¹⁵ tokens — [arXiv 2608.06733](https://arxiv.org/pdf/2608.06733)
  - Greenpixie samples a uniform prior on 1.1–1.67× — [arXiv 2609.33965](https://arxiv.org/html/2609.33965v1)
  - Berget: ±50% on parameter-scaled training CO₂ — [METHODOLOGY](https://github.com/berget-ai/co2-calculator/blob/main/METHODOLOGY.md)
- Market vs location for training: Llama 3.3 is 11,390 tCO2e location-based vs 0 market-based — [Bistline](https://arxiv.org/pdf/2608.06733)

### Inferences
- A defensible estimator design follows from these sources:
  - **Formula**: training_g = (T_train / N_lifetime_tokens) × (input + output tokens), per Bistline. Reasoning tokens count as output tokens.
  - **Reporting**: a separate line, never summed into `usage_g_*`, labelled outside the SCI Consumer score, per SCI for AI, L.1801 and Bistline.
  - **Basis**: location-based T, consistent with the headline. Training grid is the training site, not the serving region.
  - **Numerator tiers**: final-run disclosed figure (Tier 1). Development multiplier ×1.5–3 as the high band (Llopis-Garcia d, Bashir).
  - **Denominator band**: 10¹³ to 10¹⁵ tokens for frontier, 10¹⁴ central (Bistline). Smaller for niche or open-weight hosts.
  - **Low/high per token**: about 0.003 kg/MTok (Llopis-Garcia mid) to 0.5 kg/MTok (Bistline unknown provider), central 0.1 kg/MTok. That is two orders of magnitude, which should be shown, not hidden.
- Per-token allocation that is unweighted across input and output (Bistline) is simpler and defensible, since training cost is not caused by the prefill/decode split. Weighting by inference compute would make long-output queries carry more training. That has no physical basis, but it matches the "compute-weighted" fairness argument (Bashir).
- For open-weight models served by third parties (OpenRouter hosts), the deployer's share of N is unobservable. Bashir's option (a), where only the trainer reports, implies the line should be per-model and provider-agnostic: T / global lifetime tokens, with hosts not each claiming the full T.

### Gaps
- No source gives empirical lifetime-token figures for specific frontier models. Only OpenAI's ~1.9 × 10¹² tokens per day (via Llopis-Garcia) and Berget's OpenRouter request counts exist.
- No standard settles fine-tune inheritance or MoE vs dense numerator treatment for allocation.

## 5. Resulting share of per-query footprint attributed to training

### Takeaway
Reported shares span 2% to 99%. Using central assumptions for a widely served frontier model, most sources land around 10–40%:
- Bistline: 25–33% of total (32% of operational) at 10¹⁴ tokens.
- Greenpixie: 9–40%.
- Google fleet: ~40% of ML energy.
- Llopis-Garcia mid-class: ~7.5%.

Shares exceed 50% only for lightly used models, long-tail open models or wide development boundaries.

### Cited Findings
| Source | Training share | Basis |
|---|---|---|
| Bistline et al. 2026 | 32% of location-based operational, 47% of market-based; headline "32–56%"; 5–83% across 10¹³–10¹⁵ tokens | 10,000 t / 10¹⁴ tokens, hypothetical $100k firm — [arXiv 2608.06733](https://arxiv.org/pdf/2608.06733) |
| Bashir et al. 2026 (AWS) | 2–8% at 10B req/day; 6–25% at 2.5B; 63–89% at 100M; 94–99% at 10M | ~45,000 MWh training; narrow vs wide boundary — [PDF](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf) |
| Greenpixie 2026 | 1.1×–1.67× uplift, i.e. 9–40% of total | 60–90% inference share — [arXiv 2609.33965](https://arxiv.org/html/2609.33965v1) |
| Llopis-Garcia 2026 | ≈7.5% of mid-class factor (derived); full development ×1.46–2.94 on the whole factor | Llama 3.1 final runs / 6.95 × 10¹⁴ tokens — [arXiv 2606.10660v4](https://arxiv.org/html/2606.10660v4) |
| Google (Patterson 2022) | 40% training / 60% inference of ML energy, 2019–2021 | Fleet energy, not per query — via [Luccioni et al.](https://arxiv.org/html/2311.16863) |
| Meta (Wu 2021/22) | inference ≈ one-third of end-to-end ML carbon (rest is data, storage, training) | via [Luccioni et al.](https://arxiv.org/html/2311.16863) |
| AWS | inference 80–90% of ML cloud demand (training 10–20%) | via [Luccioni et al.](https://arxiv.org/html/2311.16863) |
| BLOOMz (Luccioni 2024) | training = inference after 2.0–5.9 × 10⁸ queries | Measured kWh — [arXiv 2311.16863](https://arxiv.org/html/2311.16863) |
| Mistral Large 2 | not split; training plus inference 85.5% of lifecycle GHG | [Simon Willison](https://simonwillison.net/2025/Jul/22/mistral-environmental-standard/) |
| Berget co2-calculator | ≈99.9% if enabled at default 100M queries (my derivation) | [METHODOLOGY](https://github.com/berget-ai/co2-calculator/blob/main/METHODOLOGY.md) |

### Inferences
- The share is not a property of a model. It is T/(T + N·c_op) (Bashir Eq. 1), so it depends on the estimator's own c_op and grid. On a low-carbon serving grid (e.g. Sweden), the same E_train gives a much higher share than on a coal-heavy grid. That is another reason to show training as an absolute g/token line rather than as a percentage or multiplier.
- For a grams-per-token estimator, the defensible statement is: "Amortised training, if included, would add roughly 0.003–0.5 g per 1,000 tokens (central 0.1 g), typically 10–40% of a widely used frontier model's footprint and more for niche models. This is reported separately and not in the SCI Consumer score."

### Gaps
- No frontier provider discloses lifetime tokens, so every share above rests on an assumed denominator.
- Patterson 2022's 60/40 and Meta's one-third figures are fleet ratios over years, not per-query allocations. They were not re-read at source.
