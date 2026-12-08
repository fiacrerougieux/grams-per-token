# Carbon-accounting methods for per-query AI inference (2025–2026): peer comparison, flaws and improvements for grams-per-token

Our layer for reference: operational CO2e = IT energy × facility PUE × harmonised lifecycle *average* grid intensity (live EIA/ENTSO-E/Electricity Maps; annual zone averages offline) + on-site gas blends; location uncertainty as a penalty; embodied amortised over 3 years; excludes marginal emissions, training, water, market-based instruments, networking and end-user devices; log-space RSS uncertainty; 0.65–1.55× size factor for closed models.

## 1. How do peer studies turn inference energy into per-query carbon, and how do our choices compare?

### Takeaway
Every major 2025–2026 peer study uses the same core formula as ours (energy × PUE × grid factor). They differ in four places: system boundary (idle capacity and host CPU/DRAM), grid-factor basis (location vs market-based), embodied lifetime (3 vs 6 years), and uncertainty method (Monte Carlo vs our RSS). Every peer also reports water, and most report other impacts as well. That makes our water exclusion the most obvious non-standard choice. Google's market-based factor is about 3.7× lower than its location-based factor, so comparisons with vendor figures need to state which basis is used.

### Cited Findings
**Google Gemini (Aug 2025, arXiv 2508.15734)**
- Median Gemini Apps text prompt: 0.24 Wh, 0.03 gCO2e and 0.26 mL water under the "comprehensive" boundary. The "narrow" boundary (active accelerators only, sampled from the top 10% most efficient data centres) gives 0.10 Wh, 0.02 gCO2e and 0.12 mL. — [Elsworth et al., arXiv 2508.15734](https://arxiv.org/html/2508.15734v1); [Google Cloud blog](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference)
- Breakdown of the 0.24 Wh: active accelerators 0.14 Wh (58%), host CPU and DRAM 0.06 Wh (25%), idle provisioned machines 0.02 Wh (10%), PUE overhead 0.02 Wh (8%). The implied accelerator-to-total factor is 1.72×, against the 2× used in earlier estimates. — [arXiv 2508.15734](https://arxiv.org/html/2508.15734v1)
- Fleet PUE is 1.09, applied as campus-level PUE per machine. — [arXiv 2508.15734](https://arxiv.org/html/2508.15734v1)
- Emissions use a **market-based** factor: 94 gCO2e/kWh in 2024, which is location-based 345 minus 251 for procured carbon-free energy. The 2023 factor was 135 (366 location-based minus 231). Per prompt, the total is 0.023 g Scope 2 MB plus 0.010 g Scope 1+3, so embodied and Scope 1 make up about 30% of the comprehensive figure. — [arXiv 2508.15734](https://arxiv.org/html/2508.15734v1)
- Water is (total energy − overhead) × WUE, with a consumptive WUE of 1.15 L/kWh. — [arXiv 2508.15734](https://arxiv.org/html/2508.15734v1)
- Google reports the **median** because the per-prompt distribution is heavily right-skewed. It excludes networking, end-user devices and training. It reports a 33× fall in energy and 44× fall in carbon per median prompt over 12 months. Neither figure has been independently verified. — [arXiv 2508.15734](https://arxiv.org/html/2508.15734v1); [CBS/Google blog coverage](https://www.cbsnews.com/news/ai-environment-impact-study-energy-usage-google-gemini-prompt)

**Jegham et al., "How Hungry is AI?" (arXiv 2505.09598, latest v6, 24 Nov 2025)**
- Energy formula: E = [(TTFT + out/TPS)/3600] × [P_GPU·U_GPU + P_nonGPU·U_nonGPU] × PUE. It uses batch size 8 and non-GPU utilisation 0.5, and takes E = 0.5·E_max + 0.5·E_min across utilisation bounds. **Idle power of unused GPUs is excluded.** — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Hardware is inferred statistically (two-way ANOVA with Tukey HSD on provider energy gaps). For example, GPT-4o mini is assigned to A100 and DeepSeek's own deployment to H800. GPU counts come from size classes (1/2/4/8 GPUs), and undisclosed flagships are classed as "Large". — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Multipliers by provider:

  | Provider | PUE | WUE on-site (L/kWh) | WUE off-site (L/kWh) | CIF (kgCO2e/kWh) |
  |---|---|---|---|---|
  | Azure/OpenAI | 1.12 | 0.30 | 4.35 | 0.35 |
  | AWS (Anthropic, Meta) | 1.14 | 0.18 | 5.11 | 0.287 |
  | DeepSeek | 1.27 | 1.20 | 6.016 | 0.6 |

  CIF is location-derived (eGRID, IEA, Electricity Maps), but the paper does not say whether it is average or market-based. — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Only Scope 2 is counted. **Scope 1 and Scope 3 (embodied) are excluded.** — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Uncertainty: 10,000 Monte Carlo draws with a Gaussian copula (ρ = −0.3) between latency and TPS. Results are reported as mean ± SD. — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- DEA cross-efficiency inputs are energy, PUE, WUE_source, WUE_site and CIF. The output is the AI Index (50% reasoning/knowledge, 25% maths, 25% coding). — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Headline figures: GPT-4o 0.423 Wh (short) and 2.875 Wh (long); o3 1.177 / 5.153 / 12.222 Wh (short / medium / long); Claude 3.7 Sonnet 0.950 / 5.671 Wh; DeepSeek-R1 on DeepSeek's own servers 29.078 Wh long (about 17 gCO2e, over 200 mL) against 7.410 Wh on Azure (about 2.5 g, about 34 mL). The most energy-hungry models exceed 29 Wh per long prompt, more than 65× the most efficient. — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6); [abstract](https://arxiv.org/abs/2505.09598)

**Greenpixie AI Token Methodology (arXiv 2609.33965). Verified: it exists, v1 posted 27 Sep 2026 by Horswill, Hunter, Clifford and Hall.**
- Energy comes from direct NVML measurement at 10 ms on H100 PCIe and B200 under vLLM 0.14. It sweeps batch 16–2048 and FP8/NVFP4, and splits prefill from decode per token. Decode costs roughly 10× more per token than prefill, and output energy per token decays as a power law with concurrency. — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)
- Non-GPU energy is wall time × reference server power at 50% vCPU (about 281 W per 8 GPUs for p5, about 486 W for p6-b200). — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)
- Closed models: size buckets come from naming conventions. N_active and N_total are drawn log-uniform, and hardware, quantisation and concurrency are categorical. P(dense) is 80% for very small, 60% small, 20% medium and 0% for large and very large models. Samples below 20 tok/s are rejected. About one billion configurations are sampled, and results are reported as **median + IQR** with 1st–99th percentile whiskers. — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1); [Greenpixie docs](https://greenpixie.com/docs/methodology/ai)
- Results are cross-checked against API prices: if implied energy cost exceeds the token price, the estimate is flagged. They are also compared with metered energy from enterprise on-premises clients. — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)
- Carbon is IT energy × regional PUE × grid intensity, **hourly where available** (EIA, eGRID, ENTSO-E, Ember, IEA), then **×1.01 for Scope 1**. The average/marginal/market basis is not stated. Embodied emissions are amortised over **6 years** and scaled by request wall time (Boavizta). — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)
- Training is included as an **uplift of 1.1× (90% inference share) to 1.67× (60%)**. — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)
- Water = WUE_cool × IT energy + IT energy × PUE × WRI regional water-consumption intensity. — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)

**EcoLogits (current docs)**
- Energy per output token is α·e^(βB)·P_active + γ, with B = 64, α = 1.17e-6, β = −1.12e-2 and γ = 4.05e-5. MoE models use active parameters. Server overhead is 1.2 kW per 8 GPUs. GPU count = 1.2 × P_total × 2 bytes / 80 GB, rounded up to a power of two. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- PUE by provider: Google 1.09, Anthropic 1.09–1.14, Mistral 1.16, OpenAI/Azure 1.20. On-site WUE: OpenAI 0.569, Google 0.99, Mistral 0.09 L/kWh. Off-site WUE comes from WRI country averages. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- Impact criteria: GWP, **ADPe, PE** and water (WCF) for usage, and GWP, ADPe and PE for embodied. The grid mix is a **country-level annual average** (GWP from Our World in Data, ADPe/PE from ADEME Base Empreinte), with a world default and a warning when the country is unknown. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- Embodied: 3-year server lifetime with time-based allocation ΔT/(B·ΔL). The non-GPU server (p5.48xlarge via Boavizta) is 5,700 kgCO2e, 0.37 kgSb and 70,000 MJ. An H100 80GB is 273 kgCO2e, 0.00895 kgSb and 3,721 MJ (citing Lees-Perasso et al., 2026). The docs are inconsistent about whether B is in the denominator. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)

**Mistral Large 2 LCA (Jul 2025; Carbone 4 + ADEME, peer-reviewed by Resilio and Hubblo)**
- One 400-token Le Chat response is 1.14 gCO2e, 45 mL water and 0.16 mg Sb eq, excluding user terminals. Training to Jan 2025 (18 months of use) is 20.4 ktCO2e, 281,000 m³ and 660 kg Sb eq. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- It follows AFNOR Frugal AI, the GHG Protocol Product Standard and ISO 14040/44. GPU embodied impacts are called "significant" but were approximated because no reliable GPU life-cycle inventory exists. Mistral **recommends location-based electricity accounting** and mandatory disclosure of absolute training impacts and marginal inference impacts. Here "marginal" means incremental per query, not marginal grid emissions. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- Mistral calls the result an initial, rough estimate. — [The Decoder](https://the-decoder.com/?p=25762)

**Epoch AI / OpenAI**
- Epoch AI (Feb 2025) estimates about 0.3 Wh for a typical GPT-4o query, from about 1 s of H100 time at 70% power utilisation (about 1,050 W·s). A 10k-token input could reach about 2.5 Wh. — [Epoch AI](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use); [Global Footprint Network PDF](https://footprintnetwork.org/content/uploads/2026/08/QUESTION-re-energy-consumption-of-AI-for-report.pdf)
- Altman's "~0.34 Wh average query" appears only in a secondary source, and I did not verify it against a primary statement. — [Global Footprint Network PDF](https://footprintnetwork.org/content/uploads/2026/08/QUESTION-re-energy-consumption-of-AI-for-report.pdf)

**Hugging Face AI Energy Score v2 (4 Dec 2025)**
- Reports **GPU-only** energy in Wh per 1,000 queries, measured with CodeCarbon on H100s. Models are grouped into classes A, B and C by hardware need. v2 added 39 models, 21 of them text generation, plus a reasoning task. — [HF blog v2](https://huggingface.co/blog/sasha/ai-energy-score-v2); [AIEnergyScore docs](https://huggingface.github.io/AIEnergyScore)
- Reasoning models use about 30× more energy on average, and 150–700× more for the same model with reasoning on versus off. For example, SmolLM3-3B goes from 18.35 to 12,791 Wh per 1k queries. GPT-OSS-20B uses 4.8× more energy on high than on low reasoning. Of 14 comparable new models, 8 used as much or more energy than February-2025 peers. — [HF blog v2](https://huggingface.co/blog/sasha/ai-energy-score-v2)
- The star rating is relative and recalibrated each release. The Wh value is stable for a fixed model, task and hardware. — [AIEnergyScore docs](https://huggingface.github.io/AIEnergyScore)

**Llopis-Garcia et al. (arXiv 2606.10660, v4 Nov 2026; Sustainable Production and Consumption 70)**
- A token-based Scope 3 Category 1 factor for purchased inference with four terms: serving electricity, embodied hardware, data-centre construction, and disclosed final training runs. The mid-class factor is 0.039 kgCO2e per million billed tokens at the world-average grid. Regional factors vary about 9×. Swapping the training term for full model development raises results 1.5–2.9×. Input bands give −18% to +29%, and a less efficient serving configuration is a 2.8× structural range. Spend-based factors are 1.7–12.3× the physical estimate. Accuracy against metered energy is untested. — [arXiv 2606.10660](https://arxiv.org/abs/2606.10660)

### Inferences
- **Boundary inconsistency risk.** Google shows that host CPU/DRAM (25%) and idle provisioned capacity (10%) are material. Jegham excludes idle power, and HF AI Energy Score is GPU-only. If our "IT energy" comes from GPU-centric benchmarks such as MLPerf or ML.ENERGY, it probably sits near Google's "narrow" boundary, which Google puts 2.4× below its comprehensive figure. Improvement: add an explicit host-overhead term and an **idle/provisioning factor** (Google implies about 1.1–1.15× on IT energy), and state which boundary each energy source uses.
- **PUE double-counting or under-counting.** Our PUE multiplies IT energy, which matches peers. However, Google computes water on (energy − overhead) and Jegham divides by PUE for on-site water. If water is added later, apply WUE_site to IT energy only.
- **Embodied lifetime is a methodological choice, not a fact.** EcoLogits uses 3 years and Greenpixie 6, so per-query embodied values differ about 2× from that choice alone. In Google's market-based figure embodied plus Scope 1 is about 30% of the total. Under location-based accounting at about 345 g/kWh it would be a much smaller share, so our 3-year choice matters most on clean grids. Improvement: run a 3–6 year sensitivity, scale by utilisation (wall time ÷ batch), and add a data-centre construction term as Llopis-Garcia does.
- **On-site gas.** Greenpixie applies a flat ×1.01 Scope 1 uplift. Our provider-specific gas blends are more granular, which is an advantage, as long as they are not also counted in the grid mix.
- **Training exclusion is now a minority position.** Greenpixie (1.1–1.67× uplift), Llopis-Garcia, Mistral (absolute training disclosure) and SCI for AI (lifecycle scope) all include or require training. Improvement: report an optional "lifecycle incl. training" figure with a 1.1–1.7× uplift band rather than dropping training silently.
- **Water and other impacts.** Google, Jegham, EcoLogits, Mistral and Greenpixie all report water, and EcoLogits and Mistral also report ADPe and PE. Excluding water makes our output less comparable and is the easiest gap to close, since WUE values are already tabulated above and WRI off-site factors are available.
- **Market-based vs location-based.** Google's own numbers show a 3.7× gap (345 vs 94 g/kWh). Location-based as our primary basis agrees with Mistral's recommendation. However, GHG Protocol Scope 2 requires dual reporting from reporting companies, so we should show a market-based column where vendors disclose one. Our figures should not be compared directly with Google's 0.03 g, which is market-based.
- **Median vs mean.** Google reports a median. For routing or aggregate inventories, means are the correct summary because totals add up, while medians understate skewed tails such as reasoning prompts at 150–700×. We should report both and be explicit about which one is used.

### Gaps
- I could not find Google's location-based per-prompt gCO2e. It can be approximated as about 0.24 Wh × 345 g/kWh ≈ 0.083 g plus embodied; this is my calculation, not a published figure.
- Greenpixie's numeric bucket parameter ranges, PUE/grid values and IQR widths are in figures and appendices I could not read (the fetch was truncated). The grid-intensity basis (average/marginal/market) is not stated.
- I found no 2026 Mistral follow-up LCA. Mistral says it will update and publish results to ADEME Base Empreinte.
- No primary source for Altman's 0.34 Wh. I also did not check whether OpenAI published a methodology.
- EcoLogits changelog dates for the ADPe/PE/embodied updates are not established. I saw only the current docs.

## 2. What do standards and regulators (SCI/ISO 21031, SCI for AI, GHG Protocol Scope 2, EU AI Act) require, and where do we deviate?

### Takeaway
SCI for AI is ratified, uses functional units such as "R = 1 request", and covers the full lifecycle. The GHG Protocol is moving market-based Scope 2 towards hourly, deliverable matching, with a final standard expected in 2027. The EU AI Act asks only for model energy (mainly training) disclosed to authorities. No standard requires per-query inference carbon, but SCI-style "(E·I + M) per R" with lifecycle scope is the closest norm.

### Cited Findings
- The GSF lists SCI for AI as ratified. It extends ISO-standardised SCI to AI across data preparation, training and inference. The first reference implementation (LLM inference) uses the functional unit R = 1 request. — [GSF SCI for AI](https://greensoftware.foundation/standards/sci-ai/); [GSF reference implementations](https://greensoftware.foundation/articles/introducing-gsf-reference-implementations/)
- GSF guidance says energy per inference may suit the platform layer, while a completed workflow may be the better unit for agentic applications. — [GSF "Beyond watts"](https://greensoftware.foundation/articles/beyond-watts-what-should-ai-efficiency-really-measure/)
- GHG Protocol Scope 2 public consultation opened on 20 Oct 2025, with the deadline extended to 31 Jan 2026. It proposes **hourly matching and deliverability** for market-based reporting, with load profiles, exemption thresholds, a legacy clause and phase-in. A second consultation follows in 2026 and the final standard is expected in 2027. A parallel consultation covers consequential (avoided-emissions) electricity methods. — [GHG Protocol blog](https://ghgprotocol.org/blog/upcoming-scope-2-public-consultation-hourly-matching-and-deliverability); [Consultation PDF](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf); [Release](https://ghgprotocol.org/index%2ephp/blog/release-ghg-protocol-opens-public-consultations-scope-2-and-electricity-sector-consequential)
- EU AI Act Annex XI §1 requires GPAI providers to document known or estimated model energy consumption, alongside training compute. If energy is unknown it may be estimated from compute. Inference energy is not explicit. — [AI Act Service Desk, Annex XI](https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-11); [arXiv 2409.07471](https://arxiv.org/html/2409.07471v1)
- The GPAI Code of Practice Transparency chapter includes a Model Documentation Form with an energy field. Detailed harmonised standards for energy and resource documentation have not yet been delivered. — [Bundesnetzagentur](https://bundesnetzagentur.de/EN/Areas/Digitalisation/AI/12_EnergyEfficiency/start.html); [White & Case](https://www.whitecase.com/insight-alert/energy-efficiency-requirements-under-eu-ai-act)

### Inferences
- **Consistency with SCI:** our formula maps onto SCI with E = IT×PUE, I = average lifecycle intensity, M = 3-year embodied and R = request/token. SCI is explicitly location-based and does not credit market instruments, which matches our exclusion of PPAs and RECs. Gaps relative to SCI for AI: training is out of scope, and there is no per-task or workflow functional unit for agentic SWE-bench runs. Improvement: publish results per resolved task, which the SWE-bench Pareto study already supports.
- **Hourly matching readiness:** if the Scope 2 revision passes, market-based claims will need hourly CFE. Our live hourly or 15-min location data could support a "24/7 CFE-adjusted" secondary view where providers publish hourly CFE scores. Annual RECs should never be netted.
- **Temporal mixing:** we use live hourly data online and annual averages offline, so the same query gets different values depending on mode. Greenpixie uses hourly "where available" and EcoLogits uses annual country averages. Improvement: label every estimate with its temporal basis, and store the annual-equivalent value alongside the live value for reproducibility.
- **EU AI Act:** this creates no per-query obligation, so it neither validates nor contradicts our method. Training energy disclosures under Annex XI may, if made public, become inputs for an optional training-amortisation term.

### Gaps
- Status of the GHG Protocol Scope 2 revision after Jan 2026: I found no source on the consultation outcome or the second consultation.
- ITU and IEA guidance on AI energy (e.g. IEA "Energy and AI" 2025, ITU L-series) was not researched within the tool budget.
- I could not confirm the SCI for AI ratification date or whether it prescribes an embodied lifetime or grid-factor basis.
- I could not confirm whether the GPAI Code's Model Documentation Form covers inference energy.

## 3. Average vs marginal emissions for routing decisions: what does 2025–2026 evidence say?

### Takeaway
Average and marginal signals are often negatively correlated across regions. Load-shifting on average intensity can lower attributed emissions while raising system emissions. However, 2025–2026 papers show that short-run marginal signals are also unreliable for large data-centre ramps. "Savings" from our average-based router should therefore be framed as attributional, not consequential, and ideally shown beside a marginal or long-run-marginal sensitivity.

### Cited Findings
- Sukprasert et al. (65 regions) find real-world marginal and average signals largely negatively correlated, which produces large differences in load-shifting outcomes. — via [search summary referencing arXiv 2411.06560 and related](https://arxiv.org/html/2411.06560v2)
- ElectricityEmissions.jl finds that shifting by average carbon emissions (ACE) can cut emissions allocated to the data centre while increasing total system emissions. It contrasts ACE with locational marginal carbon emissions (LMCE). — [arXiv 2411.06560](https://arxiv.org/html/2411.06560v2)
- "Moving Beyond Marginal Carbon Intensity" (CarbonMetrics 2025) argues that marginal intensity is a poor metric for both accounting and flexibility, because it needs grid observability that mostly does not yet exist. It cites the WattTime and Electricity Maps validation documents. — [arXiv 2507.11377](https://arxiv.org/pdf/2507.11377)
- "One number per hour is not enough" (PJM fleet) finds that the hourly marginal signal misstates the carbon of 1 GW data-centre ramps in 60–83% of hours, and argues for direction-specific intensity. This is a preprint and I have not checked its venue. — [arXiv 2611.12056](https://arxiv.org/pdf/2611.12056)
- Cote and Sun argue for locational marginal emissions in carbon-aware data-centre operation, reporting more than 85% accuracy relative to actual reductions in their setting. — [arXiv 2512.18819](https://arxiv.org/pdf/2512.18819)
- Mistral recommends location-based (average) accounting for reporting. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)

### Inferences
- For **inventory or attribution** (grams per token as a footprint), lifecycle average is standard and defensible, consistent with SCI, Mistral and EcoLogits.
- For **decisions** (routing between providers or regions), average-intensity deltas are not avoided emissions. Improvement: (a) relabel router "savings" as "attributed-emissions difference"; (b) add an optional marginal sensitivity using WattTime MOER, Electricity Maps marginal or Cambium LRMER for US zones, and report when the sign of the decision flips; (c) for per-query routing, whose load is tiny and does not trigger ramps, short-run marginal signals are arguably more appropriate than they are for GW-scale shifts, but the 2611.12056 critique shows they too are uncertain.
- The prior note in `Grams per token critique/grid_pue_location.md` §1 and §6 already covers this debate. This section adds the 2025–2026 papers.

### Gaps
- I found no direct 2025–2026 WattTime or Electricity Maps response to these critiques and did not read their methodology documents.
- I did not obtain a quantitative estimate of how often average-based and marginal-based routing choices disagree for the specific provider zones we use.

## 4. Is our uncertainty treatment (log-RSS, 0.65–1.55× size factor) adequate compared with peers?

### Takeaway
Peers have moved to Monte Carlo with correlated inputs and report median + IQR (Greenpixie) or mean ± SD (Jegham). Their structural ranges for closed models are wider than our 0.65–1.55× (about 2.4× span): Llopis-Garcia reports a 2.8× serving-configuration range, Greenpixie uses log-uniform parameter buckets with MoE/dense mixing, and reasoning effort alone varies energy 1.6–4.8×. Log-RSS assumes independent lognormal factors, which several of ours are not.

### Cited Findings
- Greenpixie: about 1e9 Monte Carlo configurations with log-uniform parameters, categorical hardware, quantisation and concurrency, MoE probability by bucket, a throughput floor, and a pricing plausibility check. Output is median, IQR and P1–P99. — [arXiv 2609.33965v1](https://arxiv.org/html/2609.33965v1)
- Jegham: 10k Monte Carlo draws, a Gaussian copula with ρ = −0.3 between latency and TPS, and min/max utilisation bounds averaged 50/50. — [arXiv 2505.09598v6](https://arxiv.org/html/2505.09598v6)
- Llopis-Garcia: input bands give −18%/+29%, and serving configuration is a separate 2.8× structural range. — [arXiv 2606.10660](https://arxiv.org/abs/2606.10660)
- HF AI Energy Score v2: GPT-OSS-20B high vs low reasoning differs 4.8×, GPT-OSS-120B about 1.6×, and reasoning on vs off differs 150–700× for the same model. — [HF blog v2](https://huggingface.co/blog/sasha/ai-energy-score-v2)
- EcoLogits gives ranges only for PUE and WUE on its inference page. Closed-model parameter estimation is documented elsewhere. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)

### Inferences
- **Correlation:** size, hardware generation, GPU count and batch size are correlated. Bigger models go on more or newer GPUs and are often batched more heavily. RSS over independent factors can either overstate the spread (when errors offset) or understate it (when they compound). Improvement: switch to Monte Carlo with a small correlation structure, or at least sample size → GPU count → hardware jointly, and report P5/P50/P95.
- **Closed-model size factor:** 0.65–1.55× is a symmetric-ish multiplicative band around a user-supplied size. Peers instead treat size as a log-uniform bucket and add an MoE/dense switch, which changes active parameters by several times. Improvement: replace the fixed band with bucket priors (Greenpixie-style), add a pricing-plausibility rejection step (implied $/kWh must not exceed API price), and widen or skew the band for reasoning-mode uncertainty.
- **Summary statistic:** Greenpixie and Google use medians. Jegham uses means. For additive totals in routing and SWE-bench task sums, the mean is required. For the lognormal outputs RSS produces, the mean = median × exp(σ²/2). With σ_log ≈ 0.5 this gap is about 13%, which is my calculation. We should state which statistic is shown.

### Gaps
- Numeric IQR widths from Greenpixie were not readable, so I could not directly compare their spread with our RSS spread.
- I found no peer that validates its uncertainty bands against metered production data. Greenpixie mentions enterprise on-premises comparisons without numbers, and Llopis-Garcia states that metered validation has not been done.
