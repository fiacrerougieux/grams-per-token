# Carbon-aware router, baseline audit, minimum-disclosure study, and competitive positioning (grams-per-token)

Scope: `router.py`, `reports/Router baseline audit.md` + `scripts/audit_router_baselines.py`, `reports/Minimum provider disclosure.md` + `scripts/disclosure_study.py`, checked against the literature, standards and comparable tools as of December 2026. "Repo says" means a claim the repo makes. "Evidence says" means external sources or my own re-run of the repo code. Repo file:line references are to commit 04609fb.

## Q1. Does routing individual OpenRouter calls to a "lower-carbon" endpoint actually reduce emissions?

### Takeaway
The router reallocates **attributional** (location-based, annual-average) emissions to the user. Neither the repo nor the literature it cites shows that picking a different endpoint for one request changes physical grid emissions. Provider capacity is provisioned whether or not you use it, and the relevant literature says spatial-shifting benefits are bounded by capacity. It also says that shifting guided by average intensity can leave system emissions unchanged or raise them. The router is best framed as a disclosure-weighted procurement or accounting tool, not as an emissions-abatement tool. The "CO2e saved" figures in the audit should be renamed (e.g. "attributed CO2e difference") or carry a caveat.

### Cited Findings
**Repo says**
- `router.py:1-12` (docstring) presents the tool as "carbon-aware endpoint selection" that ranks by full per-request operational CO2e (IT energy × PUE × grid intensity) and "rewards pinned, verifiable endpoints". `router.py:482-483` labels estimator deltas `carbon_mid_saved_pct` / `carbon_high_saved_pct`, and `router.py:580,588` prints "% mid CO2e saved by full carbon". — local repo
- README:69 and README:94 say the router uses **average** carbon intensity, not marginal (MOER/SRMER). The stated reasons are no free marginal feed, alignment with location-based GHG Protocol Scope 2, and avoiding "noisy cross-region rankings", citing Sukprasert et al. 2024 and Wiesner & Kao 2025. — local repo
- The repo's own `reports/Inference carbon data gaps.md:101` already concedes that "Any claim of emissions avoided by routing should be reported separately from the inventory." The audit report and router output do not follow this; they print "saved". — local repo
- The baseline audit runs on **annual** grid averages from an offline snapshot (`Router baseline audit.md:4`; `audit_router_baselines.py:59-61` stubs out live grid lookups when `--offline`). Every ranking is therefore static and never reflects the hour of the request. — local repo

**Evidence says**
- Sukprasert et al. (EuroSys '24) analyse 123 regions. They find spatial shifting's ideal reduction (moving everything to Sweden, ~96% of the global average) falls to ~52% at 50% regional utilisation and ~31% with a 50 ms latency limit. A single move to the greenest region captures most of the benefit; a clairvoyant policy that migrates continually adds <10 g CO2eq. Benefits shrink as grids decarbonise. — [Sukprasert et al., arXiv 2306.06502](https://arxiv.org/html/2306.06502v2); [EuroSys PDF](https://lass.cs.umass.edu/papers/pdf/eurosys24-shiftinglimitations.pdf)
- Sukprasert et al. use **average** intensity because the GHG Protocol requires it for reporting and marginal intensity is hard to measure. They do not model consequential system effects, so their figures are upper bounds on *accounted* reductions, not demonstrated physical reductions. — [arXiv 2306.06502](https://arxiv.org/html/2306.06502v2)
- Attributional signals (regional average for location-based Scope 2) divide existing emissions among consumers. Consequential signals (marginal emission factors, locational marginal emissions) estimate how emissions change when demand changes. A PJM-focused preprint finds that only LME-guided shifting reduced system emissions, while average-guided shifting "left total emissions almost unchanged or slightly higher". It concludes a campus needs "a consequential one to schedule and an attributional one to report". — [Directional carbon intensity, PJM, arXiv 2611.12056](https://arxiv.org/pdf/2611.12056); [Locational Marginal Emissions for data centers, arXiv 2512.18819](https://arxiv.org/html/2512.18819v1); [ElectricityEmissions.jl, arXiv 2411.06560](https://arxiv.org/html/2411.06560v2) (preprints, not verified as peer-reviewed)
- WattTime argues that marginal rates are the right metric for the consequential impact of load shifting. This is an interested stakeholder's view. — [WattTime: Average vs. Marginal](https://watttime.org/?p=1737)
- Wiesner & Kao (CarbonMetrics @ SIGMETRICS '25) argue marginal carbon intensity is "neither reliable nor actionable" for accounting or flexibility. However, they **do not recommend average intensity as the alternative**. They call for direct excess-power reporting and granular certificate markets instead. The repo's README and `Accuracy deep research.md:168` cite them as supporting average intensity as the ranking default, which overstates the paper. — [Wiesner & Kao, arXiv 2507.11377](https://arxiv.org/abs/2507.11377)
- The GHG Protocol opened two consultations on 20 Oct 2025, extended to 31 Jan 2026. One covers Scope 2, with hourly matching and deliverability for the market-based method. The other covers **consequential** accounting for electricity-sector actions, i.e. avoided-emissions claims, as a separate track. A second Scope 2 consultation was expected in 2026 and the final standard in 2027. — [GHG Protocol release](https://ghgprotocol.org/index%2Ephp/blog/release-ghg-protocol-opens-public-consultations-scope-2-and-electricity-sector-consequential); [hourly matching blog](https://ghgprotocol.org/blog/upcoming-scope-2-public-consultation-hourly-matching-and-deliverability); [Consultation PDF](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)
- Recent carbon-aware LLM routing papers (2026) control the fleet, so they control capacity, and they mostly use marginal signals:
  - Bernhard & Yardimci (Aug 2026) route on a multi-region GPU testbed using **MOER** with DCGM telemetry. A one-year replay gives a 50.9% (95% CI 48.5–53.3%) cut in *modelled* GPU-attributable emissions versus round-robin. Hourly lowest-MOER routing contributes ~22.4 pp beyond a static annual-mean policy. The authors call this an upper bound for one fleet and one year ("not a universal estimate"), and session pinning erodes it. — [arXiv 2608.06188](https://arxiv.org/abs/2608.06188)
  - GAR (May 2026) does constrained per-request carbon-aware routing across LLM pools (7B–70B) under accuracy and p95-latency SLOs. The abstract gives no numbers and does not say whether the intensity signal is average or marginal. — [arXiv 2605.11603](https://arxiv.org/abs/2605.11603)
  - EcoServe reports 29–41% carbon savings from individual provisioning and scheduling strategies, again on operator-controlled infrastructure. — [EcoServe, arXiv 2502.05043](https://arxiv.org/html/2502.05043v2)
  - Other geo-distributed LLM schedulers: Moore et al. on carbon and water (arXiv 2505.23554) and Green-LLM (arXiv 2507.09942). — [arXiv 2505.23554](https://arxiv.org/abs/2505.23554); [arXiv 2507.09942](https://arxiv.org/html/2507.09942v2)
- By default, OpenRouter load-balances on effective price, throughput, TTFT, rate limits, reliability and tool-call quality. It has **no carbon, energy or datacenter-region sort or filter**. Users can only pin providers (`only`, `order`, `allow_fallbacks`), use `sort`/`:floor`/`:nitro`, or use regional endpoint slugs and EU/US in-region hosts on Business/Enterprise plans. Follow-up requests stick to the same provider while its prompt cache is warm. — [OpenRouter provider routing docs](https://openrouter.ai/docs/features/provider-routing)

### Inferences
- **Attributional vs consequential.** A single API customer moving a request from provider X to provider Y does not change either provider's provisioned GPUs, idle power or PUE overhead in the short run. The physical delta is roughly the marginal dynamic energy of one request on Y minus X, times the marginal (not average) emission rate at each site. The router's metric (`IT energy × PUE × annual average intensity`, `router.py:251-260`) allocates *average* idle and overhead power to the request (README:62, "GPU, host, idle, PUE"), which is correct for attribution but not for consequence. Calling the difference "CO2e saved" (`router.py:482`, audit table headers) conflates the two. This is the same distinction the GHG Protocol now keeps in separate consultation tracks.
- **Aggregate and rebound effects.** If many users pin the "greenest" endpoint, that provider's queue and latency rise. OpenRouter fallbacks then push traffic elsewhere, or the provider adds capacity, possibly on a different grid. Freed capacity at the "dirty" provider is resold, often at a lower price, which is a rebound effect. No repo artefact models demand response or fallback behaviour. `router.py:91` defaults `allow_fallbacks=False`, so the recommendation silently trades availability for attributed carbon. Neither the audit nor the router report this cost.
- **Session and cache stickiness.** OpenRouter keeps conversations on one provider while the prompt cache is warm. The 2026 MOER paper finds session pinning erodes hourly routing gains. Per-request re-routing across providers can also destroy cache hits, raising compute (prefill) for later turns. The router models `cached_tokens` per request (`router.py:198-205`) but never models the cost of cache loss from switching.
- **Where the router plausibly does real good.** (a) As a **procurement or market signal**: if pinned demand shifts revenue toward efficient-hardware, clean-grid, transparent providers, it may influence future capacity siting. That is a long-run consequential argument nobody in the repo has quantified. (b) As **attribution** for users who must report a location-based footprint. (c) Through **hardware/quantisation efficiency** (FP4 on Blackwell vs BF16 on Hopper). Lower energy per request is more defensible as a real reduction than grid arbitrage, because it plausibly reduces the energy the request causes, if utilisation is comparable. The audit's grid-only vs full-carbon disagreements are mostly hardware-driven (`Router baseline audit.md:21-33`).
- The README's average-intensity rationale is defensible for *reporting*. It does not by itself support the claim that routing causes reductions, and the repo should not cite Wiesner & Kao as endorsing average intensity.

### Gaps
- I found no study measuring the real (consequential) emissions effect of an *API customer* choosing among third-party inference providers, as opposed to an operator shifting its own fleet. All the 2024–2026 serving papers found assume operator control of placement.
- I did not verify the GHG Protocol's current (Dec 2026) status after the January 2026 consultation close. The repo cites a 2026-10 "S2 Market-Based Method Update" PDF and a "GHG Impact Statement" that I did not independently fetch.
- CarbonScaler, Clover, Sprout and DynamoLLM were not individually fetched within the tool budget. They are known to be operator-side (batch scaling, model-variant mixing, generation-length directives, energy-aware LLM serving) rather than customer-side routing. I have not verified their specific numbers here.

## Q2. When uncertainty bands overlap heavily, is ranking meaningful? Does the repo handle abstention?

### Takeaway
No, and the router does not abstain. I re-ran the router on the repo's own snapshot. **In 17 of 17 audited models, the recommended endpoint's [low, high] CO2e interval overlaps the interval of every alternative endpoint**, and the winner's own band spans 3.7× to 19×. The disclosure study itself recommends withholding a lower-carbon claim when 0.15 < P(A<B) < 0.85, but `router.py` never computes P(A<B) or overlap. It always returns `scores[0]` as "Recommended OpenRouter provider filter". The audit's headline "savings" are differences between point estimates inside these overlapping bands, and the `high` strategy's "high CO2e saved" is positive by construction.

### Cited Findings
**Repo says / repo does**
- `router.py:313-332`: carbon mode sorts by a single scalar (default the `high` bound), then tie-breakers (missing zones, mid, BTM, zone count, confidence, cost, tag). Interval overlap is never checked. — local repo
- `router.py:568,596`: `best = scores[0]` and the output always prints "Recommended OpenRouter provider filter: {only:[tag]}", even when bands overlap. — local repo
- `router.py:9-12` and `rank_endpoints` docstring (`router.py:396`): `high` "rewards pinned low-carbon, efficient deployments". Ranking on the upper bound penalises any endpoint with wide uncertainty, so it is partly a **transparency reward**, not a physical-carbon ranking. The disclosure study says so explicitly (`Minimum provider disclosure.md:83-87,105`). — local repo
- Disclosure study (`Minimum provider disclosure.md:105`): "Customer-facing tools should **withhold a physical lower-carbon claim** when `0.15 < P(A < B) < 0.85`… and explicitly label upper-bound rankings as a *disclosure-weighted policy*." **This is not implemented in `router.py`.** `grep` finds no abstain/withhold/overlap logic in `router.py`, `token_carbon.py` or the README. — local repo
- Under the default `high` strategy the router's pick has *higher* mid-estimate CO2e than the baseline in several cases:
  - gpt-oss-20b vs grid-only: −3.2% (`Router baseline audit.md:30`)
  - glm-5 vs grid-only: −9.5% (`:33`)
  - deepseek-r1-0528 vs cheapest: −6.2% (`:40`)

  The audit summary nonetheless reports "median … saved (when disagree)" as positive, because the medians are taken only over disagreeing cases (`audit_router_baselines.py:99-115`), with n = 2–8 models. — local repo
- **Tautology in the audit.** When the strategy is `high`, the full-carbon winner minimises `carbon_g_high` by definition. So "Median high CO2e saved" against any baseline (+42.7%, +38.9% in `Router baseline audit.md:12-13`) cannot be negative. It measures that the baseline differs, not that the router is right. — local repo (`router.py:448,483`)
- The audit has **no ground truth**. All "saved" percentages compare the estimator to itself under different selection rules (`router.py:480-483`). Sample: 17 models and 97 endpoints from one snapshot on one date (2026-12-05), with a fixed 1500/500-token workload (`Router baseline audit.md:4,8`). — local repo
- The audit summary reports a median cost premium of +102.5% (`high` vs `:floor`), and +337.5% (`mid` vs `:floor`) when they disagree (`Router baseline audit.md:13,16`). Per-model premiums reach +525% (gemma-3-12b) and +697% (mistral-nemo) (`:41,:46`). — local repo
- Throughput and latency telemetry was null for all 17 models, so the speed baseline was "0 applicable" (`Router baseline audit.md:14,17`). The router's speed trade-off is therefore untested. — local repo

**My re-run (evidence)**
- I ran `router.rank_endpoints(..., strategy="high", rank_by="carbon")` over `data/openrouter_endpoints_snapshot.json` with offline grid. For all 17 models, every alternative endpoint has `carbon_g_low` below the winner's `carbon_g_high`, i.e. every interval overlaps. The winner's high/low ratio ranges from 3.7× (gpt-oss-20b) to 19.1× (gpt-oss-120b), and is ≥11× for 9 of 17 models. — local re-run of repo code
- In the repo's own simulated same-model comparisons at L4 disclosure (region + PUE + GPU + precision), strict interval non-overlap occurs in only 22–46% of pairs. Midpoint ranking is right only 78–81% of the time, with 11–22% mean regret (`Minimum provider disclosure.md:21,33`). These are the conditions the live router operates in, or worse, since most OpenRouter endpoints are not pinned (pinned counts 0–3 per model, `Router baseline audit.md:39-55`). — local repo

### Inferences
- A ranking whose top choice is statistically indistinguishable from every alternative should be presented as a **tie set** with abstention ("no confident carbon difference; pick by price/latency"), not as a single recommendation. The repo's own study supplies the method (`_prob_a_lt_b`, `disclosure_study.py:71-94`) but the router does not use it.
- The bands are not independent across endpoints of the same model. Model-level energy constants are shared, so the *difference* between two endpoints is better known than the overlap of their marginal intervals suggests. The disclosure study models this with ρ = 0.25 (`disclosure_study.py:91-93`). That ρ is an assumption, not estimated from data. A proper paired analysis could make some calls confident, but the router does not do one.
- The `high` default is a policy that rewards disclosure, so "lower-carbon" claims made with it are partly "more transparent" claims. In the asymmetric test, the repo's study finds 29–38% "false disclosure rewards", with mean regret of 86–175% versus 63–110% for `mid` (`Minimum provider disclosure.md:86-87`). The default therefore picks the physically dirtier option a substantial fraction of the time in the very scenario (transparent vs opaque providers) that dominates OpenRouter.
- The audit's "disagreement rate" is a measure of how different the policies are, not of value. The audit should report: share of models where the router can make a confident call; savings on the *full* model set (including zeros), not just disagreeing ones (the script already computes `median_mid_saved_all_pct` at `audit_router_baselines.py:104-114` but the report omits it); bootstrap CIs over endpoints; and sensitivity to workload size and hourly grid.

### Gaps
- I found no external benchmark of uncertainty-aware ranking or abstention in carbon-aware routing. None of the routing papers above report confidence-gated decisions; they assume known intensities and energy.

## Q3. Is the disclosure study's ground truth independent of the estimator? Are its conclusions consistent with policy?

### Takeaway
Not fully independent. The "ground truth" uses **the same annual grid table** the estimator uses (`tc.FALLBACK_INTENSITY`, `disclosure_study.py:141,175`). It also uses **the same InferenceX and ML.ENERGY rows** the estimator is calibrated on and matches against (Tier 1/Tier 4). The PUE and zone distributions are author-chosen. Zone is therefore guaranteed to matter, PUE is guaranteed not to, L5 accuracy is built in, and GPU and precision are judged against the estimator's own priors. The study is a useful *sensitivity analysis of token_carbon.py*, not evidence about what real providers must disclose. On policy, its ask (zone, accelerator, precision, metered per-workload energy) goes well beyond the EU GPAI Code of Practice, which asks only for benchmarked inference FLOPs disclosed to regulators, not customers. It is broadly consistent in spirit with AFNOR Spec 2314, ISO/IEC TR 20226 and SCI for AI, but none of those specify a per-endpoint customer disclosure.

### Cited Findings
**Repo says / does: circularity and design issues**
- `disclosure_study.py:2-5` claims ground truth is built "directly from vendored empirical measurements" (InferenceX + ML.ENERGY) "paired with real grid zones". — local repo
- **Grid circularity.** True carbon is `it_wh × pue × tc.FALLBACK_INTENSITY[zone]` (`disclosure_study.py:141-142,175-176`). When the zone is "disclosed", the estimator looks up the identical table (`token_carbon.py:259-261`; live grid disabled at `disclosure_study.py:430-432`). Grid uncertainty is zero by construction whenever the zone is known. Real-world issues are excluded: hourly variation, average vs marginal, PPAs and behind-the-meter supply, and the gap between a provider's declared region and its actual zone. The headline result, "Execution grid zone is the single largest driver" (`Minimum provider disclosure.md:95`), is therefore partly an artefact. Hiding the zone is the *only* way the simulated estimator can be wrong about intensity.
- **Energy circularity.** Ground-truth IT energy is sampled from `data/inferencex_power.json` curves (`disclosure_study.py:115,131-138`) and `data/mlenergy_v3.json` rows (`:116,151-172`). These are the same files the estimator matches as Tier-1 empirical rows (`token_carbon.py:263-266`; `estimate_it_energy` matched rows at `token_carbon.py:899,925,974`), and the dense decode baseline is "fitted to ML.ENERGY v3" (`token_carbon.py:41`). With GPU and precision disclosed, the estimator returns essentially the p50 of the same row from which the truth was sampled. Ranking errors at L4 then come only from the authors' own injected noise: random curve point, host multiplier U(1.30, 1.50), idle multiplier U(1.02, 1.20) (`disclosure_study.py:135-137,170-171`). The README separately claims a "non-circular LOMO cross-validation" in `Model validation.md`, but this study does not use held-out data.
- **L5 is accurate by construction.** "Full telemetry" is truth × U(0.92, 1.08) with a ±10% band (`disclosure_study.py:208-216`). The 98–99% accuracy and ~0.1% regret at L5 (`Minimum provider disclosure.md:20,32`) restate the noise model, not an empirical finding. The recommendation that metered block energy is "Required for >85% accuracy" (`:99`) follows mechanically.
- **PUE unimportant by construction.** `PUE_POOL` = 1.09–1.45 (`disclosure_study.py:64`), a 1.33× range, while `ZONE_POOL` spans Sweden SE3 to China (`:40-55`), about a 10–30× intensity range per the report (`:98`). The finding that PUE is "Optional" follows from the chosen ranges. Real-world PUE outliers (on-site gas, edge colo, older enterprise DCs) are excluded.
- **Unrealistic independence.** Zone and PUE are drawn uniformly at random and independently of GPU and model (`disclosure_study.py:139-140,173-174`). In reality GPU generation, facility class, PUE and region are correlated: hyperscalers have new GPUs and low PUE; neoclouds and colo differ. Independence inflates the marginal value of any single field and misstates leave-one-out effects.
- **Small and single-seed samples.** InferenceX contributes 62 measured rows × 3 draws = 186 deployments across 6 models; ML.ENERGY gives 249 rows × 2 = 498 (`Minimum provider disclosure.md:9-10`). There are 1,200 pairs per experiment with one seed (42; `disclosure_study.py:429,620`), and no CIs or seed sweep are reported. Several key differences are sub-1 pp: PUE −0.8 pp, precision −1.0 pp, GPU +0.2 pp (`Minimum provider disclosure.md:74-76`). These are within likely Monte-Carlo noise. In 3a, *masking* GPU slightly *improves* mid accuracy (+0.9 pp) while raising mean regret 16.4 pp (`:65`), and precision masking raises accuracy (+0.5 pp) (`:64`).
- **Recommendations stronger than the evidence.** The spec marks accelerator SKU "Mandatory (where fleets differ)" (`:96`) on the strength of one universe's regret change, with no accuracy gain. Precision is "mandatory on non-FP4 GPUs" (`:97`), but the ablation shows ≤1 pp, and the 1.6× FP4-emulation penalty it cites is an estimator *assumption* from `provider_hardware.json` (README:105, "FP4-emulation penalty… 1.30–1.90×"), not measured within the study.
- **Probability calibration is inconsistent.** `_prob_a_lt_b` assumes ~90% bands (z = 1.645; `disclosure_study.py:74,82`). The report admits InferenceX bands are p25–p75 IQRs (`Minimum provider disclosure.md:104`). The P ≥ 0.85 thresholds therefore mean different things across universes. The report says so but still uses them in the spec.
- **Strengths.** The study separates same-model from cross-model decisions. It shows cross-model choice (8B vs 671B) is robust even when opaque (79% accuracy at L0a; `:52,103`). It measures regret, not just accuracy. It explicitly quantifies the false-disclosure-reward bias of the router's own default. These are useful, honest framings.

**Evidence says: policy landscape**
- **EU GPAI Code of Practice** (July 2025), Transparency chapter, Model Documentation Form, "Energy consumption (during training and inference)":
  - Training: "amount of energy used", with an estimate from compute allowed when unknown, and disclosure of missing information if the hardware provider lacks it.
  - **Inference: only "Benchmarked amount of computation used for inference, reported in floating point operations"**, plus a description of the computational task and hardware used.
  - A footnote says inference energy "depends on more than just the model itself" so the item "is limited to … computational resources used for inference."
  - These fields are ticked for the **AI Office and national competent authorities but not downstream providers**.

  — [GPAI Code of Practice, Transparency chapter (July 2025)](https://www.dirittobancario.it/wp-content/uploads/2025/07/Codice-di-condotta-per-luso-dellIA-per-finalita-generali-Commissione-UE-luglio-2025-Capitolo-2-Trasparenza.pdf) (text extracted locally from the PDF); [Bundesnetzagentur on Art. 53 energy documentation](https://bundesnetzagentur.de/EN/Areas/Digitalisation/AI/12_EnergyEfficiency/start.html); [Wilson Sonsini summary](https://www.wsgr.com/print/v2/content/49052383/EU-Releases-Final-Code-of-Practice-for-General-Purpose-AI-Models.pdf)
- **Green Software Foundation SCI for AI**, ratified and announced 17 Dec 2025:
  - It extends the ISO-standardised SCI with separate **provider** and **consumer** scores.
  - Functional units include "tokens for language models".
  - The announcement does not specify location-based vs market-based intensity or any shifting credit.

  — [GSF announcement](https://greensoftware.foundation/articles/sci-ai-specification-ratified-standard-for-measuring-ai-emissions-across-the/); [GSF SCI for AI standard page](https://greensoftware.foundation/standards/sci-ai/)
- **AFNOR Spec 2314** "Référentiel général pour l'IA frugale" (June 2024):
  - It provides a lifecycle assessment methodology, 31 best-practice sheets and guidance on communicating frugality.
  - It requires first demonstrating that AI is necessary versus less resource-intensive alternatives.
  - It is explicitly not a French standard.
  - Work toward a common European methodology continues at CEN JTC 21.

  — [AFNOR news](https://www.afnor.org/en/news/artificial-intelligence/reference-framework-reduce-environmental-impact-ai/); [AFNOR press release PDF](https://www.afnor.org/wp-content/uploads/2024/07/CP_AFNOR_IA_frugale.fr-en-1.pdf)
- **ISO/IEC TR 20226:2025** "Environmental sustainability aspects of AI systems" (JTC 1/SC 42, published mid-2025, 61 pp.) covers life-cycle resource use, carbon, pollution, waste and **location**. It is a technical report, not a requirements standard, and the full text is paywalled. — [ISO listing](https://www.iso.org/standard/86177.html)
- **Hugging Face AI Energy Score** measures GPU energy per task on fixed, standardised hardware (CodeCarbon-based). Star ratings are relative within size classes and recalibrated every ~6 months. It measures **model** efficiency, not deployment location. — [AI Energy Score docs](https://huggingface.github.io/AIEnergyScore); [launch blog](https://huggingface.co/blog/sasha/announcing-ai-energy-score)

### Inferences
- The study's core qualitative claims are directionally plausible and match independent reasoning: location dominates operational carbon and opaque global pools prevent same-model comparison. The repo has not shown their *magnitudes* to be independent of its own modelling choices. A non-circular design would:
  - draw truth from data the estimator never sees (hold out InferenceX/ML.ENERGY rows or whole GPUs);
  - use hourly intensities for truth while the estimator sees annual ones;
  - inject realistic declared-region vs actual-zone mismatch;
  - correlate zone, PUE and GPU per provider archetype;
  - report seed-sweep CIs.
- **Policy gap is real and the repo's spec fills it.** The EU Code deliberately excludes deployment-dependent inference energy and keeps it from customers. No standard found (SCI for AI, AFNOR, ISO TR 20226) mandates per-endpoint **execution zone + accelerator + precision + metered energy per workload** disclosure to customers. The repo's "Minimum Provider Disclosure Specification" is therefore *novel and more granular* than current policy, not inconsistent with it. It should be framed as a proposal that complements SCI for AI's consumer score, and justified by physical reasoning plus the (circular) simulation, not by the simulation alone.
- One tension remains. AFNOR's frugality framing and the study's own cross-model finding (`Minimum provider disclosure.md:103`) imply that **model choice** (8B vs 671B) matters far more than endpoint choice. The router optimises the smaller lever.

### Gaps
- Full-text access to ISO/IEC TR 20226 and the AFNOR spec was not possible (paywalled), so field-level comparison is not verified.
- I did not confirm whether the AI Office has issued (as of Dec 2026) any delegated act under Art. 53(5) or Annex XI changes that would add inference energy or location fields.
- I could not determine whether SCI for AI mandates location-based or market-based intensity from the announcement alone.

## Q4. Comparable tools: what this repo does that others don't, and where it is weaker

### Takeaway
grams-per-token appears to be the only open tool found that (a) ranks **individual OpenRouter endpoints** of the same open-weight model, (b) combines hardware/quantisation-specific empirical energy (InferenceX, ML.ENERGY, MLPerf) with provider-to-zone mapping and live grid operators, (c) emits an actionable OpenRouter `provider` filter, and (d) carries explicit low/mid/high uncertainty. Its weaknesses:
- It depends on unverifiable provider-location and fleet mappings.
- It has no measured ground truth for routing outcomes.
- It uses annual or average intensity in the audit.
- It does not abstain.
- It covers only open-weight models with known parameter counts.
- Unlike EcoLogits and Scope3, it lacks multi-criteria impacts (water, ADPe) and institutional adoption.

### Cited Findings
- **EcoLogits** (GenAI Impact, JOSS):
  - Bottom-up estimates of API-request impacts.
  - Electricity mix is **per country** ("the smallest supported zone is a country"), with PUE/WUE per provider.
  - Assumes **H100 80GB, vLLM, 16-bit, batch 64** for all models.
  - Uses OpenRouter TTFT/TPS for latency "when available".
  - Multi-criteria: GWP, ADPe, PE, water.
  - Embodied impacts via Boavizta, with "inaccuracies … not supported".

  — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/); [JOSS paper](https://www.theoj.org/joss-papers/joss.07471/10.21105.joss.07471.pdf). The repo uses EcoLogits' H100 decode regression as its Tier-4 baseline and extends it (`reports/Benchmark and estimator comparison.md:10`).
- Third-party use of EcoLogits ranges: for a 50-output-token prompt EcoLogits gave 1.83–6.95 Wh, criticised for unclear boundaries; another study takes EcoLogits' max as a conservative bound because hardware and regional mix are opaque. — [arXiv 2508.15734](https://arxiv.org/html/2508.15734v1); [Climate Finance Bench, arXiv 2505.22752](https://arxiv.org/pdf/2505.22752)
- **Scope3 AI API**: a commercial POST `/v1/impact` returning per-inference Wh, gCO2e and water, and including **embodied and training** emissions in the per-request total. Python SDK and Sheets integration. — [Scope3 AI docs](https://aidocs.scope3.com/); [Scope3 methodology FAQ](https://aidocs.scope3.com/docs/faq); [inference methodology](https://preview.methodology.scope3.com/inference)
- **Climatiq**: general emission-factor API. I found no dedicated LLM-inference product in search results. — [Climatiq connector docs](https://learn.microsoft.com/nl-be/connectors/climatiqip)
- **OpenRouter**: no carbon, energy or region sort. Price/throughput/latency sorting, provider pinning, quantisation filters and regional hosts only. — [OpenRouter provider routing](https://openrouter.ai/docs/features/provider-routing)
- **Hugging Face AI Energy Score**: standardised, measured GPU energy on fixed hardware with relative star ratings. Model-level, not deployment-level; no grid. — [AI Energy Score](https://huggingface.github.io/AIEnergyScore)
- **ML.ENERGY Benchmark/Leaderboard v3**: measured GPU J/token across models on H100/B200 (vLLM). The repo vendors 453 sweeps as calibration data (README:102). — [ML.ENERGY benchmark-v3 dataset](https://huggingface.co/datasets/ml-energy/benchmark-v3); [ml-energy/leaderboard](https://github.com/ml-energy/leaderboard)
- **llm-carbon-index**: the repo describes it as the "closest estimator peer". It is a live OpenRouter rankings dashboard with low/mid/high bands and live EIA/Electricity Maps data, using AI Energy Score Wh/token, and tracks aggregate traffic rather than per-request routing (`reports/Benchmark and estimator comparison.md:9`). The repo's link points only to `https://github.com/mlco2`, and my web search did not locate a repository by that name. — [search attempt context: mlco2 org](https://github.com/mlco2)
- **wattsup-open-router**: applies EcoLogits to OpenRouter rankings traffic, with no live grid or endpoint routing (per repo's comparison, `Benchmark and estimator comparison.md:11`). — [ucodia/wattsup-open-router](https://github.com/ucodia/wattsup-open-router)
- **CodeCarbon** (used by AI Energy Score) measures energy on hardware you run yourself. It cannot see inside third-party API endpoints. — [mlco2/codecarbon via AI Energy Score docs](https://huggingface.github.io/AIEnergyScore)
- Other per-token tools found: greenToken (NVML/RAPL local measurement with ElectricityMaps/WattTime grid) and llm-carbon-calculator (PyPI, GSF-aligned API-level estimates). — [greenToken](https://github.com/abidedavana/greenToken); [llm-carbon-calculator](https://pypi.org/project/llm-carbon-calculator/)
- **SEI (2026)** press release: "the same AI request emits ten times more CO2 in Texas than in Sweden". This supports the location-matters premise. I could not fetch the page (HTTP 403), so I did not verify the details. — [SEI press release](https://www.sei.org/about-sei/press-room/the-same-ai-request-emits-ten-times-more-co-in-texas-than-in-sweden/)

### Inferences
**Differentiators (repo strengths)**
1. Endpoint-level, same-model ranking with an executable OpenRouter `provider` preference. EcoLogits, Scope3 and AI Energy Score do not rank endpoints, and OpenRouter has no carbon sort.
2. Post-H100 hardware and quantisation tiers with empirical InferenceX/MLPerf anchors. EcoLogits assumes H100/16-bit/B = 64 for everything.
3. Sub-national grid zones and live grid-operator backends (ENTSO-E, EIA, NESO). EcoLogits works at country level.
4. Explicit uncertainty bands and provenance labels (`pinned`, `confidence`, `live_share`, BTM gas flags).
5. A transparent, reproducible audit of its own default's bias (false disclosure reward).

**Weaknesses relative to peers**
1. No consequential or marginal option, and "saved" framing despite attributional metrics.
2. No abstention, despite its own study recommending it.
3. Provider-to-zone and hardware mappings are inferred from public sources. Many endpoints are unpinned, and OpenRouter does not disclose execution location, so the precision may be false.
4. Operational carbon only by default. Embodied is optional; there is no water or ADPe and no training amortisation, whereas Scope3 includes training and EcoLogits is multi-criteria.
5. Covers open-weight models only; closed models need user-supplied sizes with ±50%.
6. The audit uses one snapshot and annual averages.
7. No external validation of routing outcomes; all "savings" are model-internal.
8. Single maintainer, research-grade project, versus EcoLogits (JOSS, community) and Scope3 (commercial). Adoption and credibility are lower.

**Best positioning:** a *transparency and procurement instrument*. It answers "which OpenRouter endpoint gives me the lowest **attributable** footprint I can defend, and what would providers need to disclose for that to be decisive?" It should not be positioned as an abatement router. Its most defensible original contribution is the disclosure-gap analysis, provided the circularity is fixed.

### Gaps
- I could not verify llm-carbon-index's repository or methodology independently.
- I did not verify Green Algorithms or Climatiq LLM-specific features beyond search snippets. Green Algorithms is a general compute-footprint calculator and I found no endpoint-routing feature, but I did not fetch its documentation.
- I did not check whether OpenRouter added any sustainability metadata after the docs fetched (current docs show none).
