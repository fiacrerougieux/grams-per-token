# Per-user accounting and communication methods for LLM inference footprints (2025–2026 arXiv)

Scope note: this file deliberately skips what `reports/Related work flaws and improvements.md` already covers: energy laws, routing papers, Jegham's copula Monte Carlo, Greenpixie's priors and price check, water as a scope gap, training uplift and validation hygiene. It focuses on uncertainty aggregation, grid framing, idle and embodied allocation, water method details, standards-style frameworks and user-facing communication. "Measured" means the numbers come from hardware telemetry or logged user behaviour. "Modelled" means they are estimates or scenarios.

## 1. Uncertainty propagation and aggregating per-request uncertainty over many calls

### Takeaway
No 2025–2026 inference paper found here solves the many-calls aggregation problem directly. Peers either run joint Monte Carlo and report percentiles (median/IQR, P05–P95), or carry interval sets per request and compare intervals instead of summing them. Our sum of per-call lows and highs is exact only if every per-call error is perfectly correlated. The fix is to split each parameter into a shared (systematic) factor, sampled once per report, and a per-call (independent) factor, then report percentiles of the summed distribution.

### Cited Findings
- **GreenPassport (Rui Lu, arXiv:2609.06784, v3 14 Sep 2026)** separates three uncertainty categories: (a) measurement uncertainty, from observed power traces and their allocation; (b) model-residual uncertainty, from frozen-predictor error on calibration data; (c) scenario or epistemic bounds, from unobserved batching, PUE, site and route carbon intensity, network electricity and disclosure gaps. The residual is a 90% absolute log-residual envelope, applied as a multiplicative factor of **1.918×**. On validation data the nominal 90% interval achieved only **84.0%** coverage (modelled/validated). — [GreenPassport HTML](https://arxiv.org/html/2609.06784)
- GreenPassport keeps public-data inputs as interval *sets* and does not collapse them to a point. A "robust lower-carbon" label requires sup(C_option) < inf(C_baseline), i.e. the intervals must not overlap. Global sensitivity uses **50,000 joint samples** drawn from the declared input ranges. The paper does not specify a correlation structure or any aggregation across requests. — [GreenPassport HTML](https://arxiv.org/html/2609.06784)
- GreenPassport defines reporting levels in order: reject → annual-estimate → scenario → lower-carbon-estimate → green-eligible. Annual average grid data support only the "annual-estimate" level. Stronger labels require hourly site and route data, plus certificate evidence with deliverability, residual-mix treatment and no double counting. Proxy allocations (output-token or GPU-time) drop a result to a lower level. — [GreenPassport HTML](https://arxiv.org/html/2609.06784)
- GreenPassport results vs EcoLogits under an aligned accelerator-energy boundary: median absolute percentage error fell **56.3%**, and the paper reports **zero rule overstatement** in deterministic conformance tests (modelled). — [arXiv:2609.06784 abstract](https://arxiv.org/abs/2609.06784)
- **Greenpixie (arXiv:2609.33965)** reports median and IQR per size bin, with whiskers at P1–P99. It argues for IQR over the full range because "there are more ways to reach central energies than extreme ones". It samples embodied emissions separately from energy. Training uplift (1.1–1.67×) is propagated as *systematic* uncertainty. Aggregation over many requests is not discussed. — [Greenpixie HTML](https://arxiv.org/html/2609.33965v1)
- **Garland & Heneghan, "Typical-query energy figures mislead institutional AI electricity demand" (arXiv:2611.31960, 24 Nov 2026)** use Monte Carlo through an open bottom-up model (SULLEE) to scale per-request energy up to institutional annual totals. Findings (modelled):
  - Multiplying a "typical" Wh/query by the visible prompt count underestimates total electricity by about **3.4×** today and about **15×** in a 2030 high-integration scenario.
  - The top **10%** of requests account for **over half** of energy.
  - A representative Australian university: **17.3 MWh** mean (P05–P95 **3.1–47.1 MWh**) in 2026, and up to **287.4 MWh** (41.5–830.7) in 2030.
  - The abstract's "P05–P95 scenario quartile ranges" wording is internally inconsistent.
  — [arXiv:2611.31960](https://arxiv.org/abs/2611.31960)
- The **Watershed/Stanford/Tsinghua corporate framework (Bistline et al., arXiv:2608.06733, 7 Aug 2026)** says energy per prompt is "likely to be skewed", and that whether an inventory should report a mean, median or percentile range "is itself an open question". — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- National GHG inventory practice (EMEP/EEA and UNFCCC guidance) reports a 95% confidence interval, computed by linear error propagation or by Monte Carlo. — [EEA Guidebook 2023 ch. A5](https://www.eea.europa.eu/publications/emep-eea-guidebook-2023/part-a-general-guidance-chapters/a-5-uncertainties-2023); [UNFCCC webinar](https://unfccc.int/sites/default/files/resource/UNFCCC%20webinar-Uncertainty%20analysis%20in%20GHG%20inventories.pdf)

### Inferences
- **Our low/high totals are a fully correlated bound, not a credible interval.** Summing per-call lows (or highs) assumes every call errs in the same direction simultaneously. This is roughly right for the *shared* parameters: model size prior, PUE, hardware generation, grid factor per region and embodied lifetime are all the same across a user's calls to one model and region. It is wrong for *per-call* noise such as batch occupancy at that moment and output-length effects, which average out over N calls, shrinking roughly as 1/√N. Recommended structure, derived from the papers above:
  1. Tag each parameter as *shared* (per model, per provider-region, or global) or *per-call*.
  2. Run Monte Carlo with K draws (e.g. 1–10k). Draw shared parameters once per draw for the whole report, keyed by model or region, and per-call parameters independently for each call.
  3. Report the median or mean plus P05–P95 of the *total*.
  4. Keep the current extreme-sum figures, but label them "worst-case/best-case envelope" rather than "low/high".

  The fully correlated sum is the upper limit of width. With mostly shared parameters, which is likely the case for us, the MC interval will be only modestly narrower. So the over-widening may be smaller than feared. It should be measured, not assumed.
- **Totals need the mean, not the median.** Garland & Heneghan's tail finding (top 10% of requests → >50% of energy) means a report should sum means, and should show which calls dominate. The usage report could list the top-k calls by footprint, which also makes the levers concrete.
- **Systematic vs statistical separation is portable.** Like Greenpixie's systematic training uplift and GreenPassport's epistemic bounds, keep scenario choices out of the Monte Carlo and present them as named scenarios. Examples are "include training" and "use a marginal grid factor". Monte Carlo is for parameters with defensible distributions; scenarios are for framing choices.
- **Coverage checks:** GreenPassport's 90%-nominal / 84%-actual result is a useful benchmark. Any calibration of our mid estimate against measured anchors (e.g. Google's Gemini median) should report empirical coverage of the band.
- **"What-if" savings should be computed as paired differences within each Monte Carlo draw.** Shared uncertainty then cancels. The saving from switching model or region is far tighter than the difference between two independent intervals. This matches GreenPassport's robust-comparison logic, but is less conservative than requiring non-overlap.

### Gaps
- No inference paper found that explicitly addresses aggregating per-request intervals across a user's history, or the correlation structure between requests. The Garland & Heneghan full text (beyond the abstract) was not read, so how they correlate draws across requests is unknown.
- The IPCC 2006 Vol. 1 Ch. 3 uncertainty chapter (Approach 1/2, correlation handling) could not be fetched (HTTP 403). Its specific wording is not cited here.

## 2. Marginal vs average grid, temporal matching, consequential vs attributional, idle capacity

### Takeaway
2026 standards-oriented work keeps **location-based average** as the default and recommends dual reporting (location + market). It treats a **long-run marginal** rate as an optional add-on, which supports our default. Short-run marginal signals appear only in routing papers that frame a decision consequentially. Idle and reserved capacity is *in scope* for corporate frameworks (following Google). Measured attribution papers subtract idle draw and allocate only dynamic energy. Both conventions exist, so a report must say which one it uses.

### Cited Findings
- **Bistline et al. (arXiv:2608.06733)**:
  - Most defensible near-term approach: follow GHG Protocol Scope 2 guidance and report **both location- and market-based** figures.
  - A **long-run marginal** rate "could be reported as an optional figure" for a forward-looking view.
  - Dual reporting is recommended even though AI use sits in **Scope 3** for most customers, where the GHG Protocol "does not yet formally endorse market-based accounting".
  - The pending Scope 2 revision may change EAC crediting rules, and hourly/geographic matching questions are open.
  — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- Bistline et al. Table 1 boundary:
  - **Idle/reserved capacity: in scope**, "required for accounting of reserved fleet (Google includes this)".
  - Host system (CPU, memory, NIC) is "typically **10–20%** of server power".
  - PUE: the provider's reported value, else the national average.
  - User-side devices are out of scope.
  - "Serving infrastructure is provisioned for peak demand… Google's methodology includes idle capacity, while many other studies do not, which accounts for part of the spread."
  - The *workload* boundary should include safety/moderation classifiers, routing and guardrails. Drawing it "only on the headline model call will understate the footprint, especially with… agentic orchestration."
  — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- Bistline et al. on behind-the-meter (often gas) generation at new data centres: it is "not reflected in grid-average location-based emissions factors", and its Scope 2 treatment is unsettled. — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- **Bernhard & Yardimci (arXiv:2608.06188)** settle each request against historical marginal emission rates (WattTime). They cite GHG Protocol guidance that interventions changing electricity use "should be accounted for using consequential methods and marginal emissions rates". Shared and idle GPU power is split by work share. Scope is GPU-only, excluding PUE, networking and embodied. — [arXiv:2608.06188 HTML](https://arxiv.org/html/2608.06188v1)
- **JouleShare (Luo et al., arXiv:2608.00026v2, Dec 2026; measured on A800, A40 and H100 with NVML at 100 ms)**:
  - Idle GPU draw "is independent of which requests run and should not be charged to any of them". It is subtracted before attribution.
  - Against exact Shapley attribution, token-proportional splitting has normalised L1 error of **0.440** under static batching and **0.458** under continuous batching. That means misallocating about a quarter of each batch's energy.
  - The ridge-regression estimator JCalib achieves 0.116 / 0.177.
  - Batching saves **77%** (static) and **69%** (continuous) of energy (measured).
  - The paper does not address client-side estimators that cannot see the batch.
  — [JouleShare HTML](https://arxiv.org/html/2608.00026)
- **GreenPassport's** default allocation rule subtracts an idle baseline, then splits window energy by a_{r,B} = (τ_pre + μ·τ_dec + ν·M_kv) / Σ(...), which charges KV-cache footprint explicitly. Token-proportional allocation "can overcharge long decodes under good batching". Marginal allocation "can be unstable at low load". The `attribution_rule` field is mandatory. Grid default: annual regional average (OWID/Ember, Google Cloud region CFE). Marginal signals are not used. — [GreenPassport HTML](https://arxiv.org/html/2609.06784)
- **Greenpixie** uses hourly regional grid intensity where available and falls back to global averages when the region is undeclared. — [Greenpixie HTML](https://arxiv.org/html/2609.33965v1)
- **"The Model Parking Tax" (arXiv:2605.23918)** treats idle power from models kept resident in GPU memory 24/7 as a fixed readiness cost. Only the search snippet was read. — [arXiv:2605.23918](https://arxiv.org/html/2605.23918)

### Inferences
- Our choice of a location-based average per provider region matches the 2026 corporate framework's primary figure and GreenPassport's "annual-estimate" level. To match peer practice, we should label it that way ("annual-average, location-based; attributional"), and not imply hourly precision.
- The what-if levers are consequential questions ("what changes if I switch?"). The framework literature allows an *optional* long-run-marginal figure for exactly this purpose. A defensible design: an attributional report total (average), with levers optionally shown under a marginal-factor scenario, clearly flagged as a different framing. Short-run marginal values should not be summed into the inventory.
- Idle capacity has two incompatible conventions. Inventory frameworks (Bistline, Google) charge it to users. Fairness/attribution papers (JouleShare, GreenPassport) exclude it from per-request shares. Because a client cannot see utilisation, idle capacity is best exposed as an explicit uplift scenario, for example a utilisation or overprovisioning factor in the low/mid/high spread, with the convention stated.
- Our energy model uses token-proportional pricing. JouleShare's 0.44 L1 gap is per-batch fairness *between co-batched requests*. Summed over many requests, those errors partly cancel, so the issue matters more for single-call receipts than for monthly totals (inference).

### Gaps
- No paper found that tests temporal matching (hourly vs annual average) specifically for per-user inference reports and quantifies the difference.
- Bistline et al.'s proposed default parameter table (Table 2, Activity Tier) exists, but its numeric rows were not extracted.

## 3. Embodied carbon amortisation and water per token

### Takeaway
Peers amortise embodied carbon linearly over **6 years** (Greenpixie, AWS racks) and allocate it by request wall-clock or time share. The 2026 corporate framework notes that time is only a proxy for a functional-output basis (accelerator-hours, tokens). For water, the consensus split is on-site WUE × IT energy plus off-site water-consumption intensity × facility (PUE-inflated) energy. Bistline et al. warn that off-site regional water factors are much less reliable than grid carbon factors.

### Cited Findings
- **Greenpixie:**
  - Embodied manufacturing emissions follow Boavizta formulas, amortised over an assumed **6-year** lifetime and scaled by inference wall-clock time attributed to each request (not utilisation-adjusted).
  - Water = (provider-region WUE × IT inference energy) + (inference energy × PUE × **WRI** regional water-consumption factor), reported as litres per 1,000 tokens.
  - It covers consumption only, with no withdrawal and no scarcity weighting. No numeric per-token water values were found in the text.
  — [Greenpixie HTML](https://arxiv.org/html/2609.33965v1)
- **Bistline et al.:**
  - Embodied hardware is in scope, amortised over useful life using the Open Compute Project *Embodied Carbon Disclosure Base Specification v1* as the reference.
  - AWS assumes linear depreciation, **6-year** server-rack life and **50-year** building life. Luccioni et al. use 6 years for BLOOM.
  - "Time is a proxy for the more fundamental allocation basis: the share of a hardware unit's functional output (e.g., accelerator-hours, energy throughput, tokens processed)… time-based depreciation is a reasonable fallback, but it can misallocate embodied emissions if utilization varies."
  - In their case study embodied hardware is **4–11%** of total, while training is **32–56%**. Training could range **5–83%** depending on assumed lifetime tokens served (10T to 1Q).
  - Training should be a **separate line item**, not folded into the per-token figure.
  — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- **Bistline et al. on water:**
  - On-site WUE is "a starting point". Off-site water is "less tractable than the carbon analogue", because withdrawal must be separated from consumption, and generation water intensity varies by cooling type, climate and water source even within one fuel.
  - "A regional water factor analogous to a grid emissions factor would therefore carry wider uncertainty". Such factors are not published at the spatial granularity of location-based grid factors.
  — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- **Llopis-Garcia (arXiv:2606.10660 v4, published in *Sustainable Production and Consumption* 70 (2026) 320–347)**:
  - Four-term per-token factor: serving electricity, embodied hardware, data-centre construction and disclosed final training runs, on an "effective-token" basis with a cradle-to-gate boundary.
  - Mid-class factor: **0.039 kg CO2e per million billed tokens** at the world-average grid.
  - Spend-based factors give **1.7–12.3×** the physical estimate.
  - Footprints vary **12×** across model classes and **9×** across regions.
  - Worked example: **2.1 t/yr** for 50 developers using agentic coding tools on a mid-class model, or **8.3 t/yr** on a frontier-class model.
  - "Accuracy against metered energy is untested" (modelled).
  — [arXiv:2606.10660](https://arxiv.org/abs/2606.10660)
- "Towards Sustainable LLM Serving" (arXiv:2501.01990) sweeps T4 lifetime from 4 to 8 years and finds longer lifetimes lower the embodied share. DumpsterCluster (arXiv:2608.14614) finds second-hand GPUs can emit more per token, mainly because their energy per token is worse. Both are from search snippets only. — [arXiv:2501.01990](https://arxiv.org/pdf/2501.01990); [arXiv:2608.14614](https://arxiv.org/html/2608.14614)

### Inferences
- Our separate embodied line matches peer and framework practice. To align:
  - Default to a 6-year lifetime, or present 3/6 years as a scenario.
  - Cite OCP's embodied specification.
  - Allocate by time-on-accelerator share, which is what a utilisation-aware per-token amortisation implies. Low utilisation then raises embodied per token, coherent with the idle-capacity scenario above.
- If we add water, use Greenpixie's split: WUE applies to IT energy only, and the off-site factor applies to PUE-inflated energy. Report consumption, not withdrawal. Give the off-site term a wider band than carbon, per Bistline et al.
- Bistline's split (training as a separate line, embodied inside the per-token figure but disclosed) maps directly onto a report layout: operational | embodied | optional training.

### Gaps
- No 2026 arXiv paper found with scarcity-weighted (e.g. AWARE) per-token water for inference.
- The numeric embodied value per million tokens in Llopis-Garcia was not extracted (full text not read).

## 4. Communicating footprints to end users, and evidence of behaviour change

### Takeaway
Evidence is thin: two very small field studies and one survey experiment. It suggests:
1. Per-response feedback **plus a choice at the point of decision** (a mode or model switch) changes behaviour, while awareness-only feedback does not.
2. Users badly misjudge magnitudes.
3. Familiar-unit equivalences are valued, but users desensitise.
4. Willingness to choose lower-carbon options falls as perceived latency rises, and rises when savings are made explicit.

None of the studies tested showing *ranges* or uncertainty to users.

### Cited Findings
- **Patkar et al., "From Perception to Action" (arXiv:2606.10861, 9 Jun 2026; FHNW/Mannheim)** — survey N=77 plus a 5-day field study, N=11.
  - **Survey:** 94.8% reported some awareness of AI energy use, yet **88.3%** misestimated it. For "how many prompts equal one iPhone 14 charge" (~30–40), answers ranged from 10 to 10,000 and none was correct. Only 39.0% would trade performance for lower energy, 29.9% supported usage limits and 31.2% supported offset payments.
  - **Interventions:** per-response Energy Note, a pre-send prediction, a dashboard, user-selected analogies (5 options, e.g. phone charges, fridge-minutes) and a 3-mode switch (~1.0× / 0.12× / 0.02× compute).
  - **Measured behaviour** (energy itself modelled): of 278 prompts, 55.8% used the Energy-Efficient mode, ~19% Balanced and ~25% Performance. Performance mode used ~89% of energy. Total was **164.72 Wh vs 309.44 Wh** under an all-Performance counterfactual (−46.8%). Prompt length did not fall, so mode choice was the mechanism. The dashboard got only 41 visits, mostly on day 1. Awareness rose from 3.27 to 4.44 out of 5.
  - **Recommendations:** inline feedback at the point of choice over standalone dashboards; persistent user-chosen units; reversible clearly labelled options; infrequent nudges and milestone messages; session summaries. The authors warn about rebound effects.
  - Small sample, no inferential tests.
  — [arXiv:2606.10861](https://arxiv.org/html/2606.10861)
- **GPTFootprint (Graves et al., arXiv:2505.24107, CHI EA '25; N=9, 7 days)**:
  - Displayed fixed averages (2.9 Wh, 16.9 mL per query) with escalating equivalences (lightbulb-hours → Tesla miles; cups → bathtubs), an Eco Score and limit pop-ups. No uncertainty was shown.
  - Learning rated 4.11/5, but **total queries rose 18.6%** (113 → 134). Usage fell for 4 participants and rose for 4.
  - Participants valued familiar units and reported guilt, and some became "desensitized".
  - The authors recommend personalised goals and social comparison, and avoiding individual blame framing.
  — [arXiv:2505.24107](https://arxiv.org/html/2505.24107)
- **Kim et al., "When LLMs Slow Down" (arXiv:2608.23968, ICT4S 2026; N=89 undergraduates)**: the probability of choosing an eco option fell as perceived latency rose (p<.001) and rose when users recognised the carbon savings (p<.01). The eco-mindedness effect weakened at high latency. Effect sizes were not on the abstract page. — [arXiv:2608.23968](https://arxiv.org/abs/2608.23968)
- Bistline et al. frame their framework as "built for action rather than disclosure alone". They recommend reporting **electricity alongside CO2e**, **input and output tokens separately**, and tying emissions to cost-reduction practices (shorter inputs, cheaper-model routing, caching) because "dollars saved through token reduction also reduce emissions". — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- GreenPassport's communication rules:
  - Every value carries its configuration and time basis.
  - Per-request carbon is the primary metric, because token-normalised values "can hide fixed prompt, routing, and service overheads".
  - Scenario results are labelled conditional.
  - Comparisons are reported against both a matched and a best-feasible baseline. In its case study the clean-region option was **88%** lower than the matched local service but only **35%** lower than the best local option (modelled).
  — [GreenPassport HTML](https://arxiv.org/html/2609.06784)
- Garland & Heneghan's work implies that typical-query equivalences ("one prompt = X") understate totals 3.4–15×, because of skew and agentic amplification. — [arXiv:2611.31960](https://arxiv.org/abs/2611.31960)

### Inferences
- For a personal coding-usage report, the lever section matters most. The only measured behaviour change came from offering a cheaper model or mode at decision time. Present levers as concrete actions with paired savings, and report each saving against the *best realistic alternative*, not only the worst baseline. This follows GreenPassport's 88% vs 35% lesson.
- Let the user pick a persistent equivalence unit, and show electricity (kWh) next to CO2e. Avoid escalating dramatic equivalences, which GPTFootprint suggests cause guilt and desensitisation without changing behaviour.
- Lead with the central estimate and show the range as secondary context ("likely between X and Y"). No study tested how users read ranges, so a short A/B on our own report would be original evidence.
- Agentic coding logs are exactly the case where per-visible-prompt figures mislead. The report should count every API call, which we already do from logs, and say so explicitly as a differentiator.

### Gaps
- No user study found that tests how uncertainty ranges or low/mid/high scenarios affect trust or behaviour for AI footprint feedback. General-LLM uncertainty-expression studies (e.g. arXiv:2405.00623) are not about carbon and were not reviewed.
- No study of developer-facing or coding-assistant footprint reports with measured behaviour. EcoAssist (arXiv:2604.04332; 20 developers) surfaced in search but was not read.
- No long-term (>1 week) or adequately powered study of eco-feedback for LLM use found.

## 5. Standards-oriented proposals relevant to a per-user report

### Takeaway
The clearest 2026 template is Bistline et al.:
- **Functional unit:** kgCO2e per million tokens, input and output separate, reported with electricity.
- **Three data tiers:** Spend → Activity → Provider.
- **Boundary:** comprehensive (idle, host, PUE, embodied), with training as a separate line.
- **Grid:** dual location/market reporting, with optional long-run marginal.

Llopis-Garcia places purchased inference in Scope 3 Category 1 with a peer-reviewed token factor. GreenPassport adds a machine-checkable schema and graded labels.

### Cited Findings
- **Bistline et al. (Watershed, Stanford, Tsinghua; arXiv:2608.06733)**:
  - Functional unit: **kgCO2e/MTok**, inputs and outputs tracked separately because prefill and decode differ. A blended factor is a fallback that "will misstate" non-standard mixes. Tokenizer differences are acknowledged but judged smaller than other uncertainties.
  - **Tiers:** the Spend Tier is a backstop; the Activity Tier uses token volumes × modelled intensity; the Provider Tier uses provider-reported per-token figures.
  - **Example:** a firm spending $100k/yr gets **13.4 t** (Spend), **3.7–5.4 t** (Activity) and **3.2–4.5 t** (Provider) — **4.5 t** location-based vs **3.2 t** market-based at the Provider Tier.
  - Consistent with ISO 14040/14044 allocation principles and the GHG Protocol Corporate Standard.
  - Proposes a standardised provider disclosure table: per-model electricity per token, grid factors, embodied and training emissions, PUE.
  — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)
- **Llopis-Garcia (arXiv:2606.10660)**: purchased inference belongs in **GHG Protocol Scope 3 Category 1**. Four tiers of activity data; cradle-to-gate boundary; dataset on Zenodo (v3.0.0, DOI 10.5281/zenodo.23371447). — [arXiv:2606.10660](https://arxiv.org/abs/2606.10660)
- **GreenPassport** requires schema fields (request, model, site, route, attribution rule, documentation, comparator, time basis and others). Missing fields cause rejection. — [GreenPassport HTML](https://arxiv.org/html/2609.06784)
- Bistline et al. cite the HF AI Energy Score finding that reasoning models use about **30×** more energy on average than standard inference, and up to **113×** on worst-case queries, while noting the limits of such benchmarks for frontier models. — [arXiv:2608.06733 PDF](https://arxiv.org/pdf/2608.06733)

### Inferences
- A per-user report could take Bistline's structure almost directly:
  - our tier label (measured, provider-disclosed or modelled) per model, equivalent to the Spend/Activity/Provider tiers;
  - kgCO2e/MTok with input, cached-input and output shown separately;
  - kWh alongside;
  - operational | embodied | optional training as separate lines;
  - location-based as primary, with market-based and long-run-marginal as optional labelled alternatives.
- A GreenPassport-style per-result "basis" stamp would make results auditable without extra prose: grid basis (annual average, location-based), attribution rule (token-proportional), boundary and methodology version.

### Gaps
- No primary-source detail gathered on ISO/IEC work items or the GSF SCI-for-AI functional-unit text beyond what the earlier report covers.
- Bistline's default Activity-Tier parameter values (Table 2) were not extracted.
