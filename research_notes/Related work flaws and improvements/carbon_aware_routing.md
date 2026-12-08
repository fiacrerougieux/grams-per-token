# Carbon-aware routing of LLM requests (2025–2026): what related work says about our grams-per-token router

Our router, `grams-per-token router.py`, takes one open-weight model and ranks its live OpenRouter provider endpoints by attributed operational CO2e per request, computed as IT energy × PUE × average lifecycle grid intensity. Hardware and location are inferred. It compares against a grid-only baseline and a price baseline. When uncertainty bands overlap (P < 85%) it abstains with a tie-set, and it emits an OpenRouter `provider` filter. It does not model marginal emissions, rebound effects, latency SLOs, KV-cache locality, or forecasts.

## Q1. What does each relevant paper or system do (objective, carbon signal, decisions, constraints, evaluation, savings)?

### Takeaway
The 2026 literature has split into two families. **Model-selection routers** (GAR, GreenServ, Measured Joules, CAIR, edge-cloud function calling) choose which model answers a request, under an accuracy floor. **Placement routers** (Bernhard & Yardimci's MOER router, CarbonRouter/"Context Is Not Free", FairCarbon) choose a region or GPU, and some also choose the model. Our router is a pure placement router with the model held fixed, closest to the second family. Unlike our router, every serious placement paper adds one or more of the following: a marginal (MOER) signal, per-concurrency measured energy, settlement against realised intensity, session or KV-cache pinning, and latency or capacity constraints.

### Cited Findings

**GAR: Green-Aware Routing (arXiv 2605.11603, 12 May 2026; Sheshanarayana, Pal, Sinha, Dasgupta). Verified.**
- **Objective:** For each request, pick the model with the lowest predicted CO2 within a feasible set. A model is feasible if its predicted accuracy is at least a per-dataset floor τ_d and its safety-adjusted p95 latency is at most L. — [arXiv HTML](https://arxiv.org/html/2605.11603)
- **GAR-PD variant:** Adds a rolling carbon budget: mean emissions over the last W=100 requests must stay at or below B, set to 0.65 × the baseline average. It enforces this with a primal-dual multiplier λ (step η=0.05). Selection minimises α_q(1−p̂) + α_ℓ·ℓ̃/L + λ·c̃/B. Safety margins are γ_c=0.1 for carbon and γ_ℓ=0.05 for latency. If no model is feasible, it falls back to the one with the least constraint violation. — [arXiv HTML](https://arxiv.org/html/2605.11603)
- **Carbon signal:** Unspecified. The paper refers only to "time-varying grid intensity" from "publicly available grid data" and does not say whether it is average or marginal, or which dataset. The authors admit the data may lag real time by several hours. — [arXiv HTML](https://arxiv.org/html/2605.11603)
- **Energy:** GPU power divided by throughput, measured at batch size 1 on T4 GPUs, in Wh per 1k tokens: 2.2 for Mistral-7B, 2.5 for Llama-3.1-8B, 4.0 for Phi-3-14B, 4.5 for Qwen2.5-14B and 12.0 for Llama-3.3-70B. Yet responses came from Groq/HuggingFace APIs, so the energy model is not measured on the hardware that actually served the requests. — [arXiv HTML](https://arxiv.org/html/2605.11603)
- **Evaluation:** Six datasets (MMLU, HellaSwag, GSM8K, WinoGrande, SQuAD, ARC), each split 800 test / 200 validation / 200 calibration. Five models from 7B to 70B. — [arXiv HTML](https://arxiv.org/html/2605.11603)
- **Results:** GAR-PD reaches accuracy 0.737, 0.712 g CO2 per request and 703 ms. The Largest-LLM baseline reaches 0.741, 2.750 g and 426 ms. That is about 74% less CO2 for −0.4 points of accuracy, but about 65% more latency. Without the carbon estimator, CO2 rises to 1.794 g (+152%). — [arXiv HTML](https://arxiv.org/html/2605.11603)
- **Internal inconsistency:** The text claims GAR-PD reaches "≥97% of optimal". Yet the Oracle-Feasible baseline, defined as CO2-minimising, has *higher* CO2 (1.036 g) than GAR-PD. — [arXiv HTML](https://arxiv.org/html/2605.11603)

**CarbonRouter / "Context Is Not Free" (arXiv 2610.35230, 26 Oct 2026; Zhang, Yan, Zhang, Wen). Verified.**
- **Decisions:** For each query, jointly choose the model, the GPU type (A10, A100-40GB or H100) and the region. — [arXiv abs](https://arxiv.org/abs/2610.35230)
- **Carbon signal:** Electricity Maps 5-minute *lifecycle* carbon intensity for four regions (AT, GB, BE, US-CAL-CISO) in 2025. It is live, using the latest value at or before dispatch, not a forecast. Like ours, it is an average lifecycle signal, not a marginal one. — [arXiv HTML](https://arxiv.org/html/2610.35230)
- **Cost model:** Energy = uncached input × e_in + cached history × γ·e_in + output × κ·e_in. Carbon = CI × energy. Every candidate deployment is charged a recomputation penalty: the energy with the full history cached minus the energy with the amount actually cached. Moving a session pays off only if the cleaner-to-current intensity ratio is below the hit-to-miss energy ratio, and that ratio falls as history grows. — [arXiv HTML](https://arxiv.org/html/2610.35230)
- **Gate:** An XGBoost regressor predicts the carbon saved by staying put over the current and next turn. The session stays if the prediction exceeds δ, which stops move-and-move-back cycles. — [arXiv HTML](https://arxiv.org/html/2610.35230)
- **Constraints:** Predicted quality must be at least 85% of the best candidate's (via R2-Router). TTFT must be at most 5 s, relaxed best-effort when nothing is feasible. Network transit, queueing and KV transfer are not modelled. — [arXiv HTML](https://arxiv.org/html/2610.35230)
- **Energy model:** Analytical. Prefill uses 2·P FLOPs per token, utilisation and power at 85% of TDP. Decode is memory-bound at batch size 1. There are no hardware measurements. — [arXiv HTML](https://arxiv.org/html/2610.35230)
- **Results:** 16.1% less CO2 than FairCarbon (15.1% on ShareChat, 17.0% on ShareGPT), rising to 23.1% for sessions longer than 30 turns. A cache miss raises a turn's emissions by a median of 126% at 2K–4K history tokens and 632% above 8K. For FairCarbon, switches per session rise from 7.8 to 22.4, and recomputation energy per query rises from 129 to 205 mWh, as sessions lengthen. — [arXiv HTML](https://arxiv.org/html/2610.35230)

**FairCarbon: "Fair and Carbon-Aware LLM Routing for Web Services" (Li, Zhao, Li, Yue, Yu, WWW '26). Partly verified.**
- I know it only through 2610.35230, which describes it as a joint model/GPU/region carbon router with a regional fairness term that treats queries as independent. I could not find its own abstract or results. — [arXiv 2610.35230](https://arxiv.org/html/2610.35230)

**"Routing LLM Inference to the Cleanest Grid in Real Time" (arXiv 2608.06188, 6 Aug 2026; Bernhard & Yardimci). Verified.**
- **Decision:** The region for each request. The router is a soft overlay on a production pressure-based router. — [arXiv abs](https://arxiv.org/abs/2608.06188)
- **Carbon signal:** WattTime **marginal** MOER. Live dispatch uses the `/v3/forecast` endpoint, and settlement uses historical MOER at 5-minute resolution. The authors cite GHG Protocol guidance that interventions which change electricity use call for consequential methods and marginal rates. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Energy:** A DCGM concurrency sweep. J per output token falls from 3.37 to 0.104 on H100 (about 32×) and from 3.51 to 0.123 on A100 (about 28.5×) as concurrency rises. The replay uses a fixed 0.104 J per token. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Replay results:** A one-year hourly MOER replay over 19 US regions gives a 50.9% reduction versus round-robin (95% block-bootstrap CI 48.5–53.3%) and 51.0% versus a carbon-blind load balancer. The freely placeable reduction is 54.0%. About 31.6 pp of that comes from static annual-mean placement and about 22.4 pp from hourly dynamics. A soft-multiplier policy matching the live overlay gives only 22.7% (CI 21.9–23.5%). — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Pinning:** 40% of load is multi-turn and pinned (mean session 2 h), which costs about 3 pp. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Sensitivity:** Results are sensitive to how zero-MOER intervals are treated: about 51% falls to about 34% as zero-MOER credit is varied, and dropping zero-MOER timestamps gives about 24.5%. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Capacity cap:** Each region may take at most 50% of instantaneous demand, which the authors themselves call permissive. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Live run:** About 1.96M request-turns with 0 dispatch errors. On A100, p95 latency rose from 18.7 s to 20.9 s (+11.7%) and emissions fell only 1.45%. The live run has no statistical power for magnitude claims. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Percentile warning:** Rank regions by absolute MOER, not a within-region percentile. Dallas at 1253 lbs/MWh is cleaner than Atlanta at 1330, yet sits at a higher percentile of its own distribution. — [arXiv HTML](https://arxiv.org/html/2608.06188)
- **Exclusions:** PUE, embodied carbon and prefix-cache invalidation are excluded, and there is only one model (Llama-3.1-8B). — [arXiv HTML](https://arxiv.org/html/2608.06188)

**Carbon-Aware Routing for Function Calling in Edge-Cloud LLM Systems (arXiv 2609.13559, 11 Sep 2026; Panteleaki et al., IEEE ICECS 2026). Verified at abstract level.**
- A k-NN predictor in a semantic-lexical embedding space predicts accuracy, delay and power for each tier. Combined with real-time grid carbon intensity, each query goes to the lowest-emission tier that can still succeed. — [arXiv abs](https://arxiv.org/abs/2609.13559)
- The paper claims about 4× lower operational emissions on average while matching cloud-level accuracy. The abstract names neither the benchmarks nor the carbon data source. — [arXiv abs](https://arxiv.org/abs/2609.13559)

**GreenServ (arXiv 2601.17551, Jan 2026, revised Feb 2026; Ziller, Ilager, Tundo, Bartocci, Mariani, Brandic). Verified at abstract level.**
- A contextual multi-armed bandit picks a model from 16 open LLMs using task type, semantic cluster and complexity features. It learns online from observed accuracy and energy. — [arXiv abs](https://arxiv.org/abs/2601.17551)
- **Signal:** Energy only, with no grid-carbon signal. — [arXiv abs](https://arxiv.org/abs/2601.17551)
- **Results:** Versus random routing, about 22% higher accuracy and about 31% lower cumulative energy. On RouterBench, 71.7% average accuracy (75.7% peak). — [arXiv abs](https://arxiv.org/abs/2601.17551)

**Measured Joules, Learned Routes (arXiv 2609.23085, Sep 2026; Siddiqui et al.). Verified at abstract level.**
- An LM-based router trained with SFT then GRPO on an accuracy-energy reward. Energy comes from an offline "tournament" that measures per-query correctness, latency, power and GPU energy. — [arXiv abs](https://arxiv.org/abs/2609.23085)
- The authors report a sharp accuracy-energy phase transition. The abstract gives no numbers. — [arXiv abs](https://arxiv.org/abs/2609.23085)

**Toward Sustainability-Aware LLM Inference on Edge Clusters (arXiv 2512.04088, Nov 2025; Rajashekar et al.).**
- Compares carbon-aware and latency-aware routing across Jetson Orin NX and Ada 2000 devices. Batch size 4 balances throughput and energy. The abstract gives no savings figures. — [arXiv abs](https://arxiv.org/abs/2512.04088)

**Konvens 2025 environmentally aware router.**
- Trades response similarity against environmental cost. It reports 39% lower environmental cost with a 3.3% quality gain. This figure comes from a search-result summary; I did not open the paper. — [ACL Anthology](https://preview.aclanthology.org/corrections-2025-09/2025.konvens-2.20.pdf)

**CAIR (Zenodo preprint, 1 May 2026, independent researcher). Not peer reviewed; seen only in a search summary.**
- Sends each request to the smallest model that meets accuracy and latency targets, using a prompt-complexity score, live grid intensity and a daily or monthly carbon budget that restricts model tiers as it runs down. — [Zenodo](https://zenodo.org/records/19934621)
- Claims 45.5% less carbon than an always-large baseline on 50 labelled tasks, and a projected 62% at 1M prompts per day. The author says these numbers are not independently verified. — [Zenodo](https://zenodo.org/records/19934621)

**Earlier foundational systems (2024–early 2025), flagged as such:**
- **DynamoLLM** (arXiv 2408.00741, HPCA 2025, Microsoft) reconfigures instance count, model parallelism and GPU frequency under latency SLOs. It reports 53% energy savings, 38% less operational carbon and 61% lower customer cost. — [arXiv](https://arxiv.org/abs/2408.00741)
- **EcoServe** (arXiv 2502.05043) co-designs capacity planning, allocation and scheduling for operational *and embodied* carbon, reporting up to 47% reduction versus performance-, energy- and cost-optimised designs while meeting SLOs. I have this from a search summary only; I did not fetch the paper. — [arXiv](https://arxiv.org/html/2502.05043v2)
- **Sprout** (arXiv 2403.12900, 2024) changes generation directives (how verbose a response is) to cut carbon, reporting more than 40% reduction at high quality. Search summary only. — [arXiv](https://arxiv.org/html/2403.12900v1)
- **Sukprasert et al., EuroSys '24** (arXiv 2306.06502): Across 123 regions, practical spatiotemporal shifting gains are "far from ideal". Simple policies capture most of the benefit, and the benefit shrinks as grids decarbonise. — [arXiv](https://arxiv.org/abs/2306.06502)

### Inferences
- CarbonRouter is the closest published analogue to our router. It does joint placement with an average lifecycle Electricity Maps signal and live dispatch, which confirms our signal choice is defensible as *attributional* practice. Its main addition is that it prices state (the KV cache) and adds quality and latency gates.
- Bernhard & Yardimci is the strongest counter-model. Its marginal signal, measured energy as a function of concurrency, and forecast-then-settle cycle are each a design axis on which our router is weaker.
- The size of reported savings depends mostly on the baseline. "Versus the largest model" gives 74% (GAR) and about 4× (edge-cloud). "Versus round-robin over 19 regions" gives 51%. "Versus a strong carbon-aware router" gives 16% (CarbonRouter). The live run versus a production router gave 1.45%. Our grid-only and price baselines are closer to the strong-baseline end, so our headline savings should be expected to be modest. They should be presented against a carbon-blind default (OpenRouter's default load balancing) as well.

### Gaps
- "CarbonServe": I found no paper or system by that name. Search returned EcoServe instead. The name may be wrong or unpublished.
- "CAIR": I found only an independent Zenodo preprint, not a peer-reviewed system.
- FairCarbon (WWW '26): I could not access its primary text or numbers.
- RouteLLM-style routers with an explicit *carbon* objective: apart from GAR, CarbonRouter (via R2-Router), GreenServ and Measured Joules, I found no RouteLLM extension that adds carbon. RouteLLM itself, which optimises cost and quality, was not re-fetched.
- The full texts of 2609.13559, 2601.17551 and 2609.23085 were not read, so their carbon data sources and exact baselines are unconfirmed.

## Q2. Do carbon-aware load shifting and routing actually reduce emissions? Consequential vs attributional, marginal vs average

### Takeaway
Ranking by average intensity, which is what our router does, yields *attributional* savings: lower reported emissions for our requests. These do not necessarily lower *system* emissions. Several 2025–2026 analyses show that average-signal shifting can leave grid emissions flat or even raise them, and that clean-contract reshuffling produces only small real reductions. Marginal signals are better for decisions but are themselves contested: they are non-observable, non-verifiable, direction-dependent, and wrong for large ramps. The emerging consensus is to schedule on a consequential signal and report on an attributional one, and to say which is which.

### Cited Findings
- **Bernhard & Yardimci** use MOER because routing *moves load*, and average factors misprice that effect. They cite the GHG Protocol: interventions call for "consequential methods and marginal emissions rates". — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Directional carbon intensity on the PJM fossil fleet** (Shi & Yan, arXiv 2611.12056):
  - LME misstates a 1 GW ramp by more than 10% in 60–83% of hours.
  - Upward and downward ramps differ in 25–75% of hours, even though their monthly means match.
  - Location-based reporting assigns 47–59% of a ramp's emissions to *other* consumers.
  - Recommendation: "schedule on the signal for its ramp's size and direction and report the emission it causes."
  - — [arXiv abs](https://arxiv.org/abs/2611.12056)
- **Contract reshuffling** (Chen, Souza, Nematkhah, Liu, arXiv 2602.19310, 2026): Shifting LLM inference to less polluting modular DCs yields "limited system emission reductions", because contract allocations change while physical dispatch does not. Forward PPAs for conventional loads reduce the reshuffling. The abstract gives no figures. — [arXiv abs](https://arxiv.org/abs/2602.19310)
- **Wiesner & Kao** (arXiv 2507.11377, CarbonMetrics @ SIGMETRICS '25): Marginal carbon intensity is "neither reliable nor actionable". It cannot be observed, relies on opaque models, cannot be verified, misses curtailment caused by high-carbon sources, and gives no sense of scale. They propose direct reporting of excess power, storage modelling and granular certificates instead. — [arXiv abs](https://arxiv.org/abs/2507.11377)
- **Average signals can backfire (from a search summary; full papers not opened):**
  - A bilevel analysis finds a threshold beyond which further shifting causes a discontinuous rise in marginal costs and emissions, due to renewable saturation or congestion. — [arXiv 2510.20805](https://arxiv.org/html/2510.20805v1)
  - A Roald (PSERC 2025) webinar reports +3.72% "reduction" measured with post-shift average data but −0.90% (an *increase*) with post-shift marginal data. Context is limited. — [PSERC slides](https://documents.pserc.wisc.edu/documents/general_information/presentations/pserc_seminars/webinars_2025/spring_2025/Roald___Webinar_Slides_3_5_25.pdf)
- **Diminishing returns:** Benefits shrink as grids decarbonise, and simple policies get most of the gains. This is foundational, 2024. — [Sukprasert et al., EuroSys '24](https://arxiv.org/abs/2306.06502)
- **Sensitivity of marginal-signal claims:** Bernhard & Yardimci's own number falls from about 51% to about 24.5–34% depending on how zero-MOER (curtailment) hours are credited, which shows how sensitive marginal-signal headline claims are. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)

### Inferences
- Our router's "% CO2e saved versus grid-only or price" is an attributional reallocation claim. Inference-request volumes moved by one OpenRouter user are tiny next to the grid, so the marginal-vs-average and ramp-size issues matter less physically. The rebound issue matters more. Each provider's capacity is pre-provisioned and paid for, so steering our requests to the clean provider can displace other tenants onto the dirty one (backfill). Net physical change is near zero unless aggregate demand shifts *capacity planning*, meaning which providers expand where.
- Average lifecycle intensity, which we use, is the right basis for *reporting* (GHG Protocol location-based) but the wrong basis for *claiming avoided emissions*.

### Gaps
- I found no empirical study of backfill or rebound for *API-level* routing across third-party providers. All the critiques are about grid-level load shifting by data-centre operators.

## Q3. Concrete flaws in our router exposed by this work

### Takeaway
Our router's main weaknesses are these. (a) It presents attributional average-intensity reallocation as savings. (b) It models energy as a static, utilisation-blind per-token number, while measured energy varies about 30× with concurrency. (c) It is stateless across turns, which can increase emissions for long sessions. (d) It does no settlement or ex-post verification. (e) It has no latency or capacity feasibility constraint. (f) It is single-objective, with quality held fixed. Its abstention mechanism is unusual and well-motivated, because no surveyed paper exposes uncertainty this way.

### Cited Findings
- **Flaw 1: average signal as a decision signal.** Placement-decision papers use MOER, and the GHG Protocol guidance cited there prescribes consequential and marginal methods for interventions. Our "savings vs grid-only or price" should be labelled attributional. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188); [arXiv 2611.12056](https://arxiv.org/abs/2611.12056)
- **Flaw 2: utilisation-blind energy.** J per token falls about 32× from low to high concurrency on H100 (3.37 to 0.104). The provider's load, which is unobservable to us, can therefore dominate hardware and PUE differences. Inferring hardware from public sources and applying a fixed per-token energy ignores this. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Flaw 3: no KV-cache or session locality.** Switching providers mid-conversation forfeits the provider's prompt cache. A miss raises a turn's emissions by a median of 126% at 2K–4K tokens of history and 632% above 8K. A per-turn re-ranking router oscillates: FairCarbon's switches per session rose from 7.8 to 22.4. This applies directly to agentic or SWE-bench-style long contexts, which are our Pareto study's domain. — [arXiv 2610.35230](https://arxiv.org/html/2610.35230)
- **Flaw 4: no forecasting or settlement.** The best-practice loop is to dispatch on a forecast, then settle against historical intensity, and report only settled numbers. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Flaw 5: no capacity, latency or reliability constraint.** GAR shows that minimising carbon can raise latency about 65% versus the largest model (426 to 703 ms). The live MOER router saw p95 +11.7%. Our provider filter can concentrate traffic on a slow or rate-limited endpoint, and OpenRouter fallbacks then silently send traffic elsewhere, which breaks the attribution. — [arXiv 2605.11603](https://arxiv.org/html/2605.11603); [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Flaw 6: fixed model inside the router.** Model choice dominates placement:
  - GAR's routing between 7B and 70B models gives about 74%.
  - Edge-cloud function calling gives about 4×.
  - GreenServ gives 31% energy savings at +22% accuracy versus random.
  - CarbonRouter jointly chooses the model with the placement.
  - Keeping model choice in a separate offline Pareto study leaves most of the reduction lever outside the live router.
  - — [GAR](https://arxiv.org/html/2605.11603); [2609.13559](https://arxiv.org/abs/2609.13559); [GreenServ](https://arxiv.org/abs/2601.17551); [CarbonRouter](https://arxiv.org/html/2610.35230)
- **Flaw 7: benchmarking against weak baselines inflates claims.** The same MOER router reports 51% versus round-robin in replay but 1.45% live versus a production router. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Flaw 8: grid-zone ranking pitfalls.** If any part of our grid lookup uses relative or normalised indices, it can invert spatial rankings. Absolute intensity is required for cross-region comparison. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Flaw 9: shrinking benefit.** As grids decarbonise, spatial-shifting benefit shrinks. Our hardware and PUE terms may matter more than the grid term over time. — [Sukprasert et al.](https://arxiv.org/abs/2306.06502)

### Inferences
- **Abstention is a strength.** The P < 85% abstention tie-set addresses a weakness the other papers do not: none of them propagate uncertainty in provider hardware or location into the decision. CarbonRouter and GAR rely on point estimates or analytical models. This is worth keeping and highlighting as a contribution.
- **Scope of our PUE and lifecycle intensity.** Including PUE and lifecycle intensity makes our scope broader than Bernhard & Yardimci's, which excludes PUE and embodied carbon. That is defensible, but it makes absolute grams incomparable with MOER-based papers.

### Gaps
- No paper measures the energy of third-party API providers directly. All energy models are either self-hosted (DCGM) or analytical. The size of our hardware-inference error relative to the concurrency effect remains unquantified.

## Q4. Improvements we could adopt

### Takeaway
The highest-value changes are these: report two signals; add session stickiness priced by cache recomputation; widen energy bands for unknown concurrency; add feasibility gates for latency, throughput and uptime; add a settle-and-audit log; and optionally a joint model × provider mode with a GAR-style accuracy floor and a primal-dual carbon budget.

### Cited Findings
- **Dual signal.** Keep average lifecycle intensity for attributional reporting. Add a marginal or directional signal, such as WattTime MOER, for the decision or as a sensitivity column. Report both, with explicit consequential vs attributional labels. — [arXiv 2611.12056](https://arxiv.org/abs/2611.12056); [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Cache-aware stickiness.** Charge a candidate provider for recomputing the uncached history: ΔE = cached tokens × (1−γ) × e_in. Switch only when CI_new/CI_cur < E_hit/E_miss. Add a gate against move-and-move-back. Use OpenRouter's `cached_tokens` usage field as the cache-state input, which parallels CarbonRouter's use of backend cached-token counts. — [arXiv 2610.35230](https://arxiv.org/html/2610.35230)
- **Concurrency-aware energy bands.** Represent per-token energy as a range across plausible concurrency, about 0.1 to 3.4 J per token on H100 or A100. Alternatively, back out effective throughput from OpenRouter's reported tokens-per-second and latency per endpoint as a utilisation proxy. This feeds directly into our existing uncertainty bands and abstention. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Forecast then settle.** Log the decision-time intensity and later settle against realised intensity at 5-minute resolution. Publish only settled figures and quantify the forecast-vs-settled gap. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Feasibility gates.** Exclude endpoints whose p95 latency or TTFT exceeds an SLO, using CarbonRouter's 5 s TTFT bound or GAR's p95 gate with a safety margin of γ_ℓ=0.05. Fall back to the minimum-violation endpoint. Disable or record OpenRouter fallbacks so that attribution stays correct. — [arXiv 2605.11603](https://arxiv.org/html/2605.11603); [arXiv 2610.35230](https://arxiv.org/html/2610.35230)
- **Joint model × provider mode.** Expose an option that picks (model, provider) under an accuracy floor, for example quality at least 85% of the best, as in CarbonRouter, or a per-task τ_d as in GAR. Add a GAR-PD rolling carbon budget: λ updated with η=0.05 over W=100 requests. This would move the Pareto study's oracle cascades into a non-oracle, predictor-driven online router. — [arXiv 2605.11603](https://arxiv.org/html/2605.11603); [arXiv 2610.35230](https://arxiv.org/html/2610.35230)
- **Online learning of provider energy.** A bandit approach, like GreenServ's contextual MAB, could update provider estimates from observed latency and throughput feedback instead of static public-source inference. — [arXiv 2601.17551](https://arxiv.org/abs/2601.17551)
- **Honest baselines.** Report savings against OpenRouter's default (carbon-blind) routing and against a static annual-mean placement. Separate "static placement" gains from "dynamic" gains, as Bernhard & Yardimci do with their 31.6 pp static vs 22.4 pp dynamic split. Use block-bootstrap CIs. — [arXiv 2608.06188](https://arxiv.org/html/2608.06188)
- **Rebound caveat.** Treat provider steering as a demand signal, not a physical reduction. A meaningful consequential claim needs aggregate steering large enough to affect provider capacity decisions. Otherwise backfill and contract reshuffling dominate. — [arXiv 2602.19310](https://arxiv.org/abs/2602.19310)

### Inferences
- The cheapest high-impact changes are cache-aware stickiness and the dual signal with explicit labelling, since both use data we already have or can easily get. Concurrency-aware bands will likely increase abstentions, which is an honest outcome.
- Absolute-intensity ranking should be checked in our grid lookup code, in case any normalisation is applied.

### Gaps
- I found no published guidance on API-reseller-level (OpenRouter-style) carbon routing. Every paper assumes the router controls its own fleet. Our setting, a client-side filter over third-party providers with an opaque load, appears unaddressed in the literature. That is both a novelty claim and an unvalidated assumption.
