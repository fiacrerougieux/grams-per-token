# Software carbon intensity and ICT life-cycle / product-footprint standards for per-token LLM inference carbon (as of Dec 2026)

## ISO/IEC 21031:2024 Software Carbon Intensity (SCI): formula, boundary, carbon intensity, embodied allocation, conformance

### Takeaway
ISO/IEC 21031:2024 (the GSF SCI spec) is the closest thing to an IEC TS 63019-style standard for software. It defines a rate, SCI = ((E×I)+M) per R. I must be a location-based grid factor (marginal or average). Market-based instruments (PPAs, RECs, EACs, offsets) are explicitly excluded. Embodied M is allocated by time-share × resource-share. grams-per-token's physical estimate is structurally an SCI calculation: R = token, E includes host overhead and PUE, I is location-based, and M is amortised embodied. Its separate PPA/REC "market-based view" must not be labelled or summed as an SCI score.

### Cited Findings
- The SCI specification became an ISO standard as ISO/IEC 21031:2024 in March 2024 — [GSF: SCI specification achieves ISO standard status](https://greensoftware.foundation/articles/sci-specification-achieves-iso-standard-status/); [GSF SCI for AI bootcamp/search summary](https://greensoftware.foundation/standards/sci/)
- Formula (GSF public text of the SCI spec):
  - SCI = C per R; expanded, SCI = (O + M) per R with O = E × I.
  - Embodied: M = TE × TS × RS = TE × (TiR/EL) × (RR/ToR).
  - TE = total embodied emissions, TiR = time reserved, EL = expected lifespan, RR = resources reserved, ToR = total resources.
  - Source: [SCI spec (GSF)](https://sci.greensoftware.foundation/)
- E must include energy for all hardware reserved or provisioned, not just what is used. If the boundary includes data centres, E must account for facility efficiency (typically via PUE) — [SCI spec](https://sci.greensoftware.foundation/)
- I rules:
  - Region-specific, in gCO2e/kWh.
  - For grid electricity, short-run marginal, long-run marginal or average intensity are all allowed.
  - Location-based, not market-based.
  - Off-grid systems use an appropriate factor.
  - Source: [SCI spec](https://sci.greensoftware.foundation/)
- Market-based measures are excluded from both I and M. Listed: carbon offsets/credits, RMUs, ERUs, CERs, EACs, PPAs, RECs. "Market-based measures are financial instruments designed to neutralize or offset carbon emissions." — [SCI spec](https://sci.greensoftware.foundation/)
- Boundary: include all supporting infrastructure that significantly contributes, e.g.:
  - compute, storage, networking, monitoring, backup, testing
  - ML training
  - end-user / IoT / edge devices
  - Source: [SCI spec](https://sci.greensoftware.foundation/)
- R is the functional unit describing how the application scales, e.g. user, API call, or ML training run — [SCI spec](https://sci.greensoftware.foundation/)
- "Shall" requirements (there is no standalone conformance clause):
  - units: E in kWh, I in gCO2e/kWh, M in gCO2e
  - the same R across all components
  - disclose any unit conversion factors
  - baselines use an identical methodology
  - use the highest-granularity data available; annual is the minimum acceptable temporal granularity
  - Source: [SCI spec](https://sci.greensoftware.foundation/)
- The spec's worked embodied example is 1000 kg, 4-year life, 1 h reserved ≈ 28 g. It mixes kg input with g output, so check units when replicating — [SCI spec](https://sci.greensoftware.foundation/) (my reading of the page via fetch)

### Inferences
- grams-per-token maps onto SCI terms as follows:
  - GPU energy/token × host overhead × PUE = E
  - location-based grid intensity = I
  - amortised embodied = M (TiR/EL time-share × GPU-share resource-share)
  - R = token (or task)
- grams-per-token could describe its physical number as "SCI-aligned (ISO/IEC 21031) estimate". It should not claim a formally conformant "SCI score". E is modelled from outside rather than measured, and the "all reserved/provisioned hardware" rule (idle capacity) can only be approximated.
- Keep the PPA/REC panel explicitly outside the SCI figure. This is how the project already separates them, and it matches the spec.
- The project should disclose which grid factor type it uses (average vs marginal) and its temporal granularity (annual minimum).

### Gaps
- iso.org returned 403, so I could not confirm from ISO directly:
  - edition, committee (believed JTC 1, via PAS route) and any revision status
  - whether ISO/IEC 21031's normative text differs from the GSF public text
  - whether it contains a formal conformance clause
- The GSF page I fetched did not itself reference ISO/IEC 21031.

## Green Software Foundation SCI for AI (and related GSF specs): ratification, contents, ISO status, reference implementation

### Takeaway
SCI for AI was ratified by GSF on 17 Dec 2025. It splits AI into a Consumer SCI (Operation & Monitoring stage, inference; LLM functional unit "per token") and a Provider SCI (training etc.; per FLOP, per training token or per billion parameters). Training emissions are deliberately not amortised into the consumer per-token score. Market-based measures are excluded. ISO submission was planned for Q2 2026, but I found no confirmation that it was filed or accepted.

### Cited Findings
- Ratification and authorship:
  - Ratified 17 Dec 2025.
  - Led by Navveen Balani (Accenture) and Henry Richardson (WattTime), with experts from 20+ member orgs.
  - Builds on ISO/IEC 21031:2024.
  - Splits into a provider score (development, training, deployment) and a consumer score (inference, monitoring).
  - Example functional units: tokens for LLMs, inferences for classifiers, FLOPs for training.
  - Source: [GSF announcement](https://greensoftware.foundation/articles/sci-ai-specification-ratified-standard-for-measuring-ai-emissions-across-the/)
- Date conflict: some GSF pages mention a consensus paper ratified by the Steering Committee in Sept 2024, or "December 2024". The spec ratification itself is dated Dec 2025 — [GSF member story](https://greensoftware.foundation/stories/ai-accelerated-consensus/); [GSF announcement](https://greensoftware.foundation/articles/sci-ai-specification-ratified-standard-for-measuring-ai-emissions-across-the/)
- Roadmap on the project page:
  - Q4 2025: consistency review and Steering Committee ratification
  - Q1 2026: publication and ISO-readiness approval
  - Q2 2026: ISO submission
  - Source: [GSF SCI for AI page](https://greensoftware.foundation/standards/sci-ai/)
- The spec text (SPEC.md) is written in ISO style. Normative references: ISO/IEC 5338:2023, ISO/IEC 21031:2024, ISO/IEC 22989:2022. Defined terms include consumer, provider, token, and gross vs effective value. The repo was last pushed 3 Dec 2026 — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md); [repo](https://github.com/Green-Software-Foundation/sci-ai)
- Lifecycle stages follow ISO/IEC 5338: Inception; Design & development; Deployment; Operation & monitoring; Retirement — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Consumer boundary ("shall include" all Operation & Monitoring components):
  - API and inference, orchestration, scaling
  - observability, data/feature management, storage
  - UX/client-side, model tool/service connectors
  - Source: [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Provider boundary: Inception, Design & development, Deployment, Retirement. Training emissions must cover the entire duration, including:
  - all epochs
  - intermediate and test runs
  - failed or aborted runs
  - hyperparameter sweeps
  - discarded checkpoints
  - Source: [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Consumer functional units (Table 1, indicative):
  - LLM: "Per Token"
  - agentic AI: "Per Workflow Execution"
  - image generation: per image
  - video: per second
  - Units "should align with how the AI service is delivered, consumed, or billed". Multi-call services include model executions, tool usage, retrieval steps, and model-to-model exchanges.
  - Source: [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- The spec does not separate input from output tokens: "Per Token" only — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Provider functional units "shall" be one of per FLOP, per training token, or per billion parameters. Providers must state the unit choice and whether values are gross or effective (e.g. active parameters for MoE) — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- LLM Consumer SCI example method:
  1. Measure over a period (e.g. a week) the operational carbon of inference servers, API gateways and load balancers, monitoring, and caching/storage.
  2. Add the embodied carbon of hardware in the boundary.
  3. Divide C by the tokens processed.
  4. Example result: 6 500 kg ÷ 50 bn tokens = 130 kg CO2e per bn tokens (= 1.3e-4 g/token; illustrative only).
  - Source: [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Market-based exclusion: "An SCI for AI score shall not be reduced through carbon offsets, such as market-based measures." PPAs, RECs and EACs are listed, and the exclusion applies to both Consumer and Provider — [SPEC.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/SPEC.md)
- Training is not amortised to consumers. The FAQ ("Why aren't training emissions amortized to Consumers?") cites clear non-overlapping boundaries, consumers' lack of agency, measurement simplicity, and incentive clarity. Consumers should look at the Provider SCI alongside — [FAQ.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/FAQ.md)
- The FAQ contrasts SCI for AI with Green AI Index, which allows market-based reporting, and states the SCI family "explicitly does not allow for market-based reporting or offsets" — [FAQ.md](https://github.com/Green-Software-Foundation/sci-ai/blob/main/FAQ.md)
- No reference implementation for LLM inference is mentioned. GSF plans 2026 practical guidance, case studies and training — [GSF announcement](https://greensoftware.foundation/articles/sci-ai-specification-ratified-standard-for-measuring-ai-emissions-across-the/)
- Related GSF repos:
  - "SWI-guide" ("sci for AI guidelines"), updated Sept 2026
  - "course-sci-ai-fundamentals"
  - Source: [GitHub org search](https://github.com/Green-Software-Foundation)
- Related ISO work: ISO/IEC TR 20226:2025 (Environmental sustainability aspects of AI systems), published 2025. JTC 1/SC 42 has a joint advisory group with SC 39 on AI and sustainability — [iTeh catalogue: ISO/IEC TR 20226:2025](https://standards.iteh.ai/catalog/standards/iso/cd5b39bb-f73e-4ca9-9c41-c6ec8ecadcdc/iso-iec-tr-20226-2025)

### Inferences
- grams-per-token's per-token physical number is closest to a Consumer SCI for an LLM (R = token). There is a big caveat: SCI for AI assumes the consumer measures its own operation-stage systems. grams-per-token instead estimates the provider's serving fleet from outside. That is a reasonable proxy, but it is not "measurement".
- If grams-per-token adds amortised training per token, SCI for AI says it belongs outside the Consumer SCI. Report it as a separate line, like the corporate framework below.
- Per-task results are consistent with SCI for AI's "Per Workflow Execution" unit for agentic use.
- The input/output token split is more granular than SCI for AI requires. The spec allows it, since the unit should match billing.

### Gaps
- I could not confirm whether SCI for AI was actually submitted to ISO/IEC JTC 1 in 2026, or under what route (PAS or other). No public ISO project number was found.
- I found no GSF reference implementation or Impact Framework plugin specifically for LLM API per-token inference. Impact Framework and the Real Time Cloud spec were not researched in depth, for lack of budget.
- The SWI-guide contents were not reviewed.

## ICT LCA and product-footprint standards (ITU-T L.1410/L.1450/L.1420, ETSI ES 203 199, GHG Protocol ICT Sector Guidance, ISO 14067/14040/14044, PAS 2050, PEF, IEC 62430)

### Takeaway
No LLM-specific LCA standard exists. The generic hierarchy is:
- ISO 14040/14044 (LCA)
- ISO 14067 (product carbon footprint)
- ITU-T L.1410 = ETSI ES 203 199 (LCA of ICT goods, networks and services)
- GHG Protocol Product Standard with its ICT Sector Guidance

The ICT Sector Guidance's cloud and data-centre chapter is the most directly applicable "calculation recipe". It says to allocate all data-centre emissions (energy and embodied) to services via physical allocation, amortise embodied over the in-use lifetime (IT 18 months–5 years, aligned to financial depreciation), and report location- and market-based electricity both. Its functional units include API/web "transactions".

### Cited Findings
- ITU-T L.1410 (latest approval 2024-11-06) covers LCA of ICT goods, networks and services. It was developed jointly with ETSI TC EE and is technically aligned with ETSI ES 203 199 V1.4.1 (2024-11). Part I is the LCA method; Part II is comparative analysis against a reference product system. It includes allocation-procedure appendices — [ITU-T L.1410 (11/2024) ToC](https://www.itu.int/dms_pubrec/itu-t/rec/l/T-REC-L.1410-202411-I!!TOC-HTM-E.htm); [ETSI ES 203 199 V1.4.1](https://www.etsi.org/deliver/etsi_ES/203100_203199/203199/01.04.01_60/es_203199v010401p.pdf); [ITU work item](https://itu.int/ITU-T/workprog/wp_item.aspx?isn=18392)
- ITU-T L.1450 (09/2018) exists as a Recommendation. I could not retrieve its content — [L.1450 ToC](https://www.itu.int/dms_pubrec/itu-t/rec/l/T-REC-L.1450-201809-S!!TOC-HTM-E.htm)
- GHG Protocol ICT Sector Guidance (built on the Product Standard). Chapter 4 is "Guide for assessing GHG emissions of Cloud Computing and Data Center Services". Its sections include:
  - functional unit
  - boundary
  - 4.4.4 amortisation of embodied emissions
  - 4.6 allocation
  - 4.7.6 electricity emission factors
  - 4.7.7 embodied emissions
  - Source: [GHGP ICTSG all chapters PDF](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- Completeness principle: "all data center emissions should be allocated to the services that the data center delivers", including both utility energy and the embodied emissions in devices — [GHGP ICTSG §4.2.2](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- Allocation cascade: data centre → IT devices → VMs → services → users.
  - Fixed emissions are allocated by provisioned capacity; variable emissions by energy consumption.
  - At VM level, fixed emissions (idle power) go by capacity share, and variable emissions (actual minus idle) by a work proxy such as CPU load.
  - All methods are physical allocation (Product Standard ch. 9), typically on an annual period.
  - Source: [GHGP ICTSG §4.2.4](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- General ICT allocation rule: prorate usage of the shared component using its limiting or constraining factor. For data centres, use processing time, data processed, or number of servers. The guidance points to L.1410 for allocation guidance — [GHGP ICTSG §1.8.4](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- Functional unit = quantity, duration and quality of service. For cloud services, where use profiles vary, "transactions", i.e. the number of API and web requests processed over a period, may be the better key indicator — [GHGP ICTSG §4.3/4.3.1](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- Embodied amortisation:
  - Embodied emissions "should be amortized over the expected in-use lifetime" and divided by lifetime in years.
  - Example lifetimes: IT equipment 18 months–5 years; UPS 10–15 years; chillers 15–20 years; MV transformers 25 years.
  - "usual practice to align the amortization … with … amortization of capital costs for financial accounting"; assumptions must be stated.
  - Source: [GHGP ICTSG §4.4.4](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- Overhead energy is allocated via a PUE multiplier. For electricity, best practice is to report both location-based and market-based figures — [GHGP ICTSG §1 (ch.1 electricity section)](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf)
- Non-attributable (optional) processes for cloud services include energy for software development — [GHGP ICTSG §4.4.3](https://ghgprotocol.org/sites/default/files/GHGP-ICTSG%20-%20ALL%20Chapters.pdf). By analogy, this supports keeping model training as an optional or separate line.
- Critique: the ICT guidance targets data-centre operators and handles multi-tenant SaaS allocation poorly — [arXiv 2305.10439](https://arxiv.org/pdf/2305.10439)
- TNO (2025, SAG-DESI) builds on the GHG Protocol Product Standard and ICT guidance for allocating data-centre electricity and embodied emissions to digital services — [TNO 2025 R12900](https://publications.tno.nl/publication/34645393/NMNmfucO/TNO-2025-R12900.pdf)
- Google Cloud's Carbon Footprint follows GHG Protocol principles, allocating to products and then to customers by usage — [Google Cloud methodology](https://docs.cloud.google.com/carbon-footprint/docs/methodology)
- A search found no EU PEFCR for data centres or cloud services — [search: no PEFCR found; BEREC data-centre study Feb 2026](https://www.berec.europa.eu/system/files/2026-02/BoR%20%2826%29%2001_BEREC%20External%20Study%20on%20Data%20Centres_final.pdf)

### Inferences
- An outside estimator can align with the GHGP ICT guidance cloud chapter quite closely:
  - functional unit = token/request ("transactions")
  - PUE for overhead
  - embodied amortised linearly over a stated IT lifetime (18 months–5 years) and allocated by resource share
  - a location-based headline with market-based shown separately, matching the ICT guidance's "report both"
- The ICT guidance permits a market-based figure, but SCI forbids it in the score. grams-per-token's two views satisfy both, provided the labels are clear.
- Formal conformance to ISO 14067 / L.1410 needs primary inventory data, critical review, and the full set of LCA requirements. An outside estimator using modelled secondary data can at most claim to be "informed by" or "consistent with" these standards, a screening-level assessment. It cannot claim conformance.
- The PV analogy only partly holds. IEC TS 63019 is a measurement/KPI spec. The software analogue is ISO/IEC 21031 (a rate metric). ISO 14067 / L.1410 / ICT guidance are the LCA/PCF layer.

### Gaps
- Not retrieved or verified:
  - L.1450 content (sector-level methodology)
  - ITU-T L.1420 (organisation-level)
  - ISO 14067/14040/14044, PAS 2050 and IEC 62430 clause text (paywalled; not fetched)
- I found no evidence of a PEFCR for data centres or cloud. I could not confirm whether any EU PEF pilot covers ICT services.
- The functional-unit table (4.1) and §4.7.6–4.7.7 of the ICT guidance were not read in full.

## Embodied emissions of servers/GPUs: standardised PCF methods and amortisation rules

### Takeaway
Hardware PCFs follow ISO 14067 (cradle-to-gate). NVIDIA's HGX H100 PCF reports 1,312 kg CO2e per 8-GPU baseboard (≈164 kg per GPU), ISO 14067-conformant and third-party verified. The OCP/iMasons Embodied Carbon Disclosure Base Spec v1 (July 2025) standardises supplier disclosure. None of these prescribe how to amortise over a lifetime or across tokens. That rule comes from SCI (TiR/EL × RR/ToR) or the GHGP ICT guidance (linear over in-use lifetime, aligned to depreciation).

### Cited Findings
- NVIDIA HGX H100 PCF:
  - 1,312 kg CO2e cradle-to-gate per baseboard (≈91% materials, 8.6% assembly, 0.4% transport)
  - developed "in conformance with ISO 14067:2018", critically reviewed or third-party verified, and aligned with ISO 14040/14044
  - Source: [NVIDIA HGX H100 PCF Summary](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-H100-PCF-Summary.pdf); [Climatiq listing](https://www.climatiq.io/data/product/nvidia-corporation-hgx-h100-7c59c0ff-9826-464c-b440-5ba41fe9ac67)
- NVIDIA embodied-intensity metric: 0.66 gCO2e per exaflop (H100, FP16) and 0.50 for HGX B200, 24% lower. A B200 PCF summary also exists — [NVIDIA blog](https://developer.nvidia.com/blog/nvidia-hgx-b200-reduces-embodied-carbon-emissions-intensity); [HGX B200 PCF Summary](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf)
- OCP + iMasons Climate Accord Embodied Carbon Disclosure Base Specification v1:
  - effective July 2025, unveiled 7 Oct 2025
  - common supplier reporting of embodied carbon for data-centre IT and MEP equipment
  - planned "Carbon Disclosure Ready" marketplace icon
  - Source: [OCP spec PDF](https://www.opencompute.org/documents/carbon-disclosure-ocp-base-specification-20250730-pdf); [OCP news](https://www.opencompute.org/news/open-compute-project-foundation-and-imasons-develop-taxonomy-for-carbon-disclosure/)
- Per the Bistline et al. framework, vendors generally treat amortisation as a downstream customer issue, so allocating embodied carbon to workloads falls on the method. OCP's boundary excludes end-of-life — [arXiv 2608.06733](https://arxiv.org/pdf/2608.06733)
- AWS customer carbon footprint methodology, as cited by that framework:
  - linear depreciation
  - 6-year server-rack life
  - 50-year building life
  - cradle-to-gate racks
  - Source: [arXiv 2608.06733 fn 37](https://arxiv.org/pdf/2608.06733)
- On amortisation basis, the framework says "time is a proxy for the more fundamental allocation basis: the share of a hardware unit's functional output (e.g., accelerator-hours, energy throughput, tokens processed)". Time-based depreciation is the fallback, but it misallocates if utilisation varies — [arXiv 2608.06733 fn 22](https://arxiv.org/pdf/2608.06733)

### Inferences
- A defensible embodied rule for grams-per-token: start from per-GPU PCF (164 kg/H100 from NVIDIA ISO 14067 PCF ÷ 8) plus a host/rack/network/building uplift (OCP-based 25–40%, per Bistline et al.), then
  M per token = PCF_total / (lifetime_years × tokens per accelerator-year at assumed utilisation).
  This is the SCI TiR/EL × RR/ToR rule expressed per output.
- Citing NVIDIA's ISO 14067 PCF as the embodied source lets the project say its embodied input is ISO 14067-based, even though the amortisation itself is not standardised.

### Gaps
- I found no iNEMI or PAIA server/GPU PCF method documentation in this session.
- I could not confirm any ETSI server-specific PCF standard.
- The OCP spec PDF text did not extract, so its ISO 14067 mapping and boundary details are unverified beyond the press material.

## Corporate-level AI emissions frameworks (arXiv 2608.06733) and Scope 3 purchased AI services

### Takeaway
Bistline, Ulissi, Davis et al., "Estimating GHG Emissions from AI Use: Framework for Corporate-Level Measurement" (arXiv 2608.06733, 7 Aug 2026), classifies purchased AI as Scope 3 Category 1. It proposes three tiers (Spend → Activity → Provider) and kgCO2e/MTok with input and output tokens separated. Its Activity Tier formula is nearly identical to grams-per-token's method. It recommends dual location- and market-based reporting even in Scope 3, and reporting amortised training as a separate line. It is a proposal (white paper) with draft defaults "presented for feedback", not a ratified standard.

### Cited Findings
- Authors: John Bistline, Shaena Ulissi, Steven J. Davis, Jonathan Glidden, James Joyce, Mo Li, Jackson Mohsenin, Sangwon Suh. Submitted 7 Aug 2026. "No widely accepted methodology exists today" — [arXiv abs](https://arxiv.org/abs/2608.06733)
- Scope: contracted AI use is "primarily classified as Scope 3, Category 1 (Purchased Goods and Services)", whether bought directly or via a cloud intermediary. Training or self-hosting own models is out of scope — [arXiv PDF](https://arxiv.org/pdf/2608.06733)
- Three tiers — [arXiv PDF](https://arxiv.org/pdf/2608.06733):
  - Spend Tier: EEIO backstop.
  - Activity Tier: token volumes × modelled energy intensity.
  - Provider Tier: provider-reported per-token figures.
- Illustrative firm with $100k per year of frontier API spend:
  - Spend Tier: 13.4 t
  - Activity Tier: 3.7–5.4 t
  - Provider Tier: 3.2–4.5 t
  - Training is 32–56% of the footprint, depending on the lifetime-token assumption.
- Activity Tier equations — [arXiv PDF](https://arxiv.org/pdf/2608.06733):
  - Electricity (kWh) = (I × EI_in + O × EI_out) × PUE
  - Emissions (kgCO2e) = Electricity × GI / 10³ + E_emb × (I + O)
  - Amortised training (reported separately) = E_train × (I + O)
- Draft defaults (public data as of June 2026; "presented here for feedback"), hyperscaler / unknown provider — [arXiv PDF Table 2](https://arxiv.org/pdf/2608.06733):

  | Parameter | Hyperscaler | Unknown provider |
  |---|---|---|
  | EI_in (Wh per 1k tokens) | 0.32 | 0.70 |
  | EI_out (Wh per 1k tokens) | 0.96 | 2.1 (3:1 decode:prefill) |
  | PUE | 1.10 | 1.56 |
  | GI_loc | serving-region factor | 341 g/kWh (US eGRID) |
  | GI_mar | provider-disclosed | falls back to location |
  | E_emb (kg per MTok) | 0.017 | 0.025 |
  | E_train (kg per MTok) | 0.1 | 0.5 |

- Basis of the embodied default — [arXiv PDF fn 52](https://arxiv.org/pdf/2608.06733):
  - H100 at 164 kgCO2e (NVIDIA PCF 2025)
  - 4-year life (AWS linear depreciation)
  - 50% utilisation
  - 2.4 bn tokens per accelerator-year
  - plus 25–40% for hosts, racks, networking and DC construction (OCP method)
  - unknown provider: 6-year life, 35% utilisation
- Basis of the training default: 10,000 tCO2e (Llama 3.3 model card scale) over 10¹⁴ lifetime tokens. Mid-life deprecation raises per-token training intensity — [arXiv PDF](https://arxiv.org/pdf/2608.06733)
- Energy boundary table — [arXiv PDF](https://arxiv.org/pdf/2608.06733):
  - included: active accelerator power; host (CPU/memory/NIC, typically 10–20% of server power); idle and reserved capacity; PUE overhead; embodied (amortised); training (amortised, separate line)
  - out of scope: user devices
  - The workload boundary (safety classifiers, routing, guardrails, agentic orchestration) is "less settled", and drawing it only on the headline call understates the footprint.
- Functional unit: kgCO2e/MTok, with input and output tracked separately because prefill and decode are not energetically equivalent. Constant per-token factors undercount long-context and agentic work, and tokenizers differ across models — [arXiv PDF](https://arxiv.org/pdf/2608.06733)
- Electricity accounting:
  - "Most defensible near-term approach" is to follow GHG Protocol Scope 2 guidance and report both location- and market-based figures, even though GHGP does not formally endorse market-based accounting in Scope 3.
  - A long-run marginal rate is optional.
  - Grid factors should follow the Scope 2 quality hierarchy at the most granular serving-region level (eGRID, EEA).
  - Providers giving per-workload market-based factors must disclose the allocation basis, so that clean energy is not selectively assigned to products.
  - Source: [arXiv PDF](https://arxiv.org/pdf/2608.06733)
- Market vs location example: Meta's Llama 3.3 card reports training of 11,390 tCO2e (location) vs 0 tCO2e (market) on 7.0M GPU-hours — [arXiv PDF](https://arxiv.org/pdf/2608.06733)
- The framework calls itself consistent with the GHGP Corporate Standard principles and the ICT-sector guidance "all data center emissions should be allocated to the services" — [arXiv PDF fn 34](https://arxiv.org/pdf/2608.06733)

### Inferences
- grams-per-token already implements the Activity Tier almost term for term: per-token GPU energy × host × PUE × location GI + amortised embodied, with PPA/REC as a market-based view. Aligning names, units (kgCO2e/MTok alongside g/token) and the separate-training-line convention would let users drop its output straight into Scope 3 Cat 1 inventories.
- On market-based treatment, the standards diverge:
  - SCI / SCI for AI: forbidden in the score.
  - GHGP ICT guidance and Bistline et al.: dual reporting.
  - grams-per-token's design (location-based headline, market-based beside it) satisfies both if labelled.
- Bistline et al. provides cross-check ranges for grams-per-token's own parameters: PUE 1.10/1.56, and embodied 0.017–0.025 kg/MTok ≈ 1.7–2.5e-5 g/token.

### Gaps
- Tables 3–5 (disclosure template) were not reviewed in full.
- I could not confirm whether the framework has been adopted by GHG Protocol, ISO or any registry. Final defaults are "to be published alongside the next version".
- The GHG Protocol Scope 2 revision status as of Dec 2026, which may change EAC rules, was not researched here.
