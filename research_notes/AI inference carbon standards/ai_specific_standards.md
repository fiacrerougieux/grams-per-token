# AI-specific standards for energy use and carbon impact of AI systems (LLM inference focus), status as of December 2026

Research date: 2026-12-09. "Verified" means read in the primary text (the L.1801 PDF, IEEE PAR page, G7 PDF, coordination PDF, AI Act Annex XI text). "Secondary" means a search summary, a third-party catalogue or commentary only.

## 1. ITU-T L.1801 (02/2026) / ETSI ES 204 135: scope, functional units, boundary, inference vs training, data, allocation, external estimation, conformance; companion L-series work

### Takeaway
L.1801 is the closest AI analogue to an IEC TS 63019-style method document. It is an in-force ITU-T Recommendation (edition 1.0, approved 2026-02-06, SG5) and is technically equivalent to ETSI ES 204 135. It is a set of LCA guidelines layered on ITU-T L.1410 and L.1480, not a calculation formula. It explicitly allows token-based functional units ("X prompt tokens & Y generated tokens & Z thinking tokens"). It prefers primary measured kWh "when available" but accepts secondary data, literature and modelled data if they are documented. It also prefers **market-based** emission factors when known, with location-based as the fallback. That is the reverse of this project's default, where location-based is primary. Conformance means a compliance statement claiming "full or partial compliance", with justification for exceptions.

### Cited Findings
**Identity and status (verified in the PDF)**
- Title: "Guidelines for assessing the environmental impact of artificial intelligence systems". Series L.1800–L.1899 is a new block, "Environmental sustainability of artificial intelligence and emerging ICT systems". Edition 1.0, approved 2026-02-06 by Study Group 5, unique ID 11.1002/1000/16642 — [ITU-T L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- "Developed jointly by ETSI TC EE and ITU-T Study Group 5 ... published respectively by ITU as Recommendation ITU-T L.1801 and ETSI Standard [ETSI ES 204 135], which are equivalent in technical content". The bibliography lists ES 204 135 (2026) as "To be published" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- The ITU listing shows status "In force" and the equivalent "ES 204 135 (Twin)". ETSI's deliver directory holds "Final draft ETSI ES 204 135 V1.1.0 (2026-04)" (secondary, from a search snippet) — [ITU rec page](https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=16642); [ETSI final draft PDF](https://etsi.org/deliver/etsi_es/204100_204199/204135/01.01.00_50/es_204135v010100m.pdf)
- Compliance is voluntary. "shall" marks requirements needed to conform and "should" marks recommendations (clause 5) — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Scope**
- It is based on the L.1410 LCA method (equivalent to ETSI ES 203 199) and the L.1480 enabling-effects method (equivalent to ETSI ES 204 087). It excludes aggregation at worldwide or national level, which "may be covered in the future in another standard" (clause 1) — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- LCA applies to AI *product systems*, "not applicable for organizations' environmental impact assessment". Organisations should use L.1420 or the GHG Protocol instead (clause 7). It notes that "simplified LCA standard can potentially be considered instead as applicable" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- It defines three integration situations. Situation 1 is "a service designed fully to use AI (e.g., ... an LLM)". Situation 2 is AI embedded in ICT services or goods. Situation 3 is AI embedded in non-ICT products (clause 8.1.2.1) — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Life-cycle mapping, training vs inference (clause 8.1.1)**
- Raw material acquisition covers hardware materials. Production covers hardware production plus inception, design, development and V&V, and "initial training shall be calculated as part of the LCA production stage". The use stage covers deployment, operation, re-evaluation and continuous validation: "inference and continuous learning (as part of re-training) shall be calculated as part of the LCA use stage". EoLT covers hardware end-of-life plus AI retirement — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- "It is required that the training impact is also reported separately." Initial training (measurable) and continuous learning (estimated) "shall be reported separately" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Cooling, lighting and other site support during use shall be in the use stage. Data transmission and storage go in the stage where they occur. "In shared infrastructure use, full life cycle impact of the infrastructure shall be allocated to the users according to their usage." Multi-system and agentic set-ups must be declared (clause 8.1.1) — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Functional unit (clause 8.1.2.2, Appendix IV)**
- The functional unit "shall have a function and a quantifiable unit". It follows ILCD criteria: what, how much, how long, what quality. The text-generation example is "X prompt tokens & Y generated tokens & Z thinking tokens". Others: image generation "X bytes", ASR "X bytes of audio", video "X bytes" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- "Intensity metrics ... e.g., energy/prompt, GHG_emissions/prompt ... When including full life cycle impacts, such an intensity metric may qualify as a functional unit." Appendix IV concedes that the token functional unit does not capture duration or quality ("difficult to define what qualifies as a quality for text generation"). The reporting clause gives "per inference operation" or "per training cycle" as examples — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- System boundaries may be cradle-to-grave or partial, e.g. cradle-to-gate (clause 8.1.2.3). The L.1410 cut-off rules apply, and "For justifying a cut-off, modelled, secondary, or primary data can be used" (8.1.2.4) — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Data requirements, emission factors, PUE (clause 8.1.3.2)**
- "Full life cycle energy consumption impacts shall be covered, such as from training, inference, data handling (storage and transfer), cooling, etc." and "Primary data shall be collected by measuring energy usage (kWh), when available." Primary data from real deployments "is preferred when available" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Emission factors: "When market-based emission data is known, i.e., ... derived from contractual instruments, it should be used for the most accurate results. Location-based emission data ... can be used when market-based emission data is not available for the use stage. Global average emission data should be used only when nothing else is reasonably available." NOTE 4: market-based "should be prioritized over location-based" where energy use is significant. NOTE 2: full emission factors including T&D losses should be included "as possible" and reported — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Data to collect: hardware (server types, GPU models, memory), "data centre site specific auxiliary impact from power usage effectiveness (PUE)", storage, transmission, and end-user device if in scope. Listed sources include cloud provider APIs, hardware EPDs, DC energy monitoring, "LCI databases" and "Literature and reports". Appendix III lists, for deployment, "throughput (tokens/second), latency, tokens processed (input + output)" and, for operation, "Inference requests h⁻¹, accelerator utilization %, IT-kWh; PUE, ... WUE, renewable %" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Calculation: "all calculation procedures shall be explicitly documented and the assumptions made shall be clearly stated and explained" (8.1.3.3). "Uncertainty analysis and sensitivity analysis shall be conducted according to [ITU-T L.1410]" (8.1.5) — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Allocation (clause 8.1.3.4)**
- Shared infrastructure: allocate by usage, e.g. "energy or time-based allocation". Foundation models: "Allocate its embodied and pre-training impacts by estimated inference volumes and number of derived models where available. If widely deployed foundation model is used, best estimates for allocation should be sought from secondary data or literature and assumptions should be documented." Notes warn that growing inference volume changes the allocation and that further guidance is needed — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Impact categories and reporting (8.1.4, 8.1.6)**
- "The midpoint category climate change is mandatory." Water, resource use (minerals/metals, fossils) and biodiversity are recommended or optional — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- The report must cover: system description; functional unit; system boundaries; data sources and quality, with primary vs secondary data and justified assumptions, allocations and cut-offs; "specify the emission factors applied, including their sources"; "Report energy consumption specific to the AI system, reporting training and inference processes separately"; and a recommended breakdown by LCA stage. "The report shall contain a compliance statement indicating either full or partial compliance with this Recommendation, with transparent justification for any exceptions" — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Comparative analysis (8.2) covers AI vs non-AI and AI vs AI. It requires the same functional unit and equivalent boundary, data quality, allocation and cut-offs, with differences reported. Second- and higher-order effects (8.3) go through L.1480 consequence trees and are kept separate from the first-order footprint — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Appendix I lists the other initiatives: ISO/IEC TR 20226 (2025); CEN/CLC JTC 21 "Frugal AI" standard, with its work item approved in autumn 2025; IEEE P7100 ("ongoing in autumn 2025"); GSF SCI for AI; and the Coalition for Sustainable AI — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)

**Companion ITU-T / ETSI work items (secondary, tentative calendar in the coordination document)**
- 2026 (H1/H2): ITU-T L.Suppl.ExamplesAI, "Examples of Assessments of AI Systems"; L.S_AI (design of environmentally sustainable AI/XR systems); L.CFSP (carbon footprint of software products); L.MM_Computing_power / ETSI DES/EE-EEPS75 (computing-power efficiency measurement); L.MM&BP_DC; L.impact_simplified; L.FCC (cloud energy management) — [Coalition for Sustainable AI, "Standardization for AI Environmental Sustainability – updated version", 20 Feb 2026](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)
- 2027: ITU-T L.Score_AI, "Guidance for Scoring AI Systems from the Perspective of Environmental Impact"; L.AggregatedAI, "Guidelines for Assessing the Environmental Impact of AI Aggregated at Worldwide, Country, and City Levels" (fills L.1801's excluded scope); L.CU_AI (circular use of AI compute) — [same document](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)
- An arXiv paper (2612.11374, Dec 2026) presents an inference-energy estimator for unmeasured GPUs as "one inventory item of an L.1801 assessment" for when measured data is not available. This is from a search snippet only; the paper was not read — [arXiv 2612.11374](https://arxiv.org/html/2612.11374)

### Inferences
- External estimation without operator data is **not prohibited**. The measured-kWh requirement is conditional ("when available"), and secondary, literature and modelled data are expressly allowed. The cost is heavy documentation: every assumption stated, uncertainty and sensitivity analysis, data-quality reporting, and a compliance statement. An outside-in estimator can therefore credibly claim at most "partial compliance with L.1801". It would need to justify exceptions such as no measured kWh, no end-of-life stage, and possibly no data-transmission or end-user-device stage.
- What L.1801 would ask of grams-per-token:
  - **Functional unit:** state it as input, output and thinking tokens separately (it already maps to "X prompt & Y generated & Z thinking tokens"). Ideally attach a quality note.
  - **Training:** report it separately from inference. If amortised training is added, allocate it by estimated inference volume and document the assumption.
  - **Embodied hardware:** report it as raw-material, production and EoLT stages, not inside "use".
  - **Overheads:** show PUE and host overhead as use-stage auxiliary impacts.
  - **Emission factors:** name the source and vintage and say whether T&D losses are included.
  - **Uncertainty:** publish an uncertainty or sensitivity analysis; the existing ranges, e.g. for speculative decoding, are a start.
  - **Compliance:** add a compliance statement.
- **Key tension:** L.1801 (via L.1410) ranks market-based factors above location-based for the use stage. This project shows location-based as the headline physical estimate and market-based (PPAs/RECs) alongside it. To align, either present both with equal prominence and justify the location-based headline (it reflects physical grid impact, and provider contract data is not verifiable per token), or label the market-based view as the L.1801-preferred figure.
- There is no PV-style "rating condition" or test procedure. L.1801 is a methodology framework like ISO 14040/14044, not a measurement test standard like IEC TS 63019's availability calculation. The token functional unit is an example, not a mandated one.

### Gaps
- Whether ETSI has published the final ES 204 135 (V1.2.1 or similar) beyond the April 2026 final draft V1.1.0 is unconfirmed. Only the final-draft PDF was found.
- L.1410 (2024)'s own data-quality hierarchy and cut-off percentages were not retrieved. L.1801 defers to them.
- The secondary claim that "energy consumption is the only mandatory metric" (from a third-party explainer site) is not supported by the primary text. The text makes the climate-change midpoint category mandatory and requires energy reporting with training and inference separated.

## 2. IEEE P7100: status, draft content, metrics

### Takeaway
IEEE P7100, "Standard for Measurement of Environmental Impacts of Artificial Intelligence Systems", is still an **active PAR** (approved 2024-06-06). No published standard or public draft was found as of December 2026. The coordination calendar targeted completion in H1 2026, which has evidently slipped.

### Cited Findings
- Title "Standard for Measurement of Environmental Impacts of Artificial Intelligence Systems"; PAR approved 2024-06-06; status Active PAR; IEEE Computer Society / C/SABSC; working group EIAI, chair Arti Garg — [IEEE SA P7100 page](https://standards.ieee.org/ieee/7100/11671/)
- PAR scope: a framework for reporting environmental indicators from training and inference, covering compute intensity (energy) and related impacts (carbon, water). It also covers how to separate AI-specific compute from general-purpose compute in shared infrastructure — [IEEE SA P7100 page](https://standards.ieee.org/ieee/7100/11671/); [EIAI WG](https://sagroups.ieee.org/eiai)
- The G7 overview (29 May 2026) gives the indicator set as five domains: energy (kWh); water (L, L/kWh); GHG (gCO2eq, Scopes 1–3); material depletion and e-waste (kg, circularity %); and compute efficiency (FLOPs/job, FLOPs/kWh). It describes the scope as "training and inference; full AI system lifecycle" — [G7 French Presidency overview PDF](https://www.entreprises.gouv.fr/files/files/Actualites/2026/g7/overview-measurement-monitoring-energy-resource-ai-models.pdf)
- The coordination calendar listed P7100 under "2026 January–June", with the caveat that it is "tentative ... Standards are contribution-driven" — [Coalition for Sustainable AI update, Feb 2026](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)
- Related IEEE items: IEEE 1922.2-2019, "Method to Calculate Near Real-Time Emissions of ICT Infrastructure" (published); P3419, LLM evaluation (2027) — [same document](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)

### Inferences
- If P7100 follows the G7 description, it would require a per-workload energy figure with scope 1–3 GHG accounting. It would also require an explicit method for separating AI compute in shared data centres, which corresponds to this project's host-overhead and PUE multipliers. It cannot be cited as normative yet.

### Gaps
- No draft text, ballot date or PAR expiry was found. IEEE drafts are member-only.

## 3. ISO/IEC JTC 1/SC 42 (and SC 39) work: ISO/IEC TR 20226 and related projects

### Takeaway
ISO/IEC TR 20226:2025, "Information technology — Artificial intelligence — Environmental sustainability aspects of AI systems", is published (edition 1, 2025-07). It is a Technical Report: informative and descriptive, with no requirements, so no one can conform to it. No SC 42 International Standard specifying an AI energy or carbon calculation method was found. Related SC 42 work addresses efficiency practices, not accounting.

### Cited Findings
- ISO/IEC TR 20226:2025, edition 1, published 2025-07 by JTC 1/SC 42; price CHF 204. Scope: environmental factors across the AI life cycle, "workload, resource and asset utilization, carbon impact, pollution, waste, transportation, location" and related potential metrics. It does not cover AI-for-sustainability opportunities. The Canadian database (SCC) lists 2025-06-30 — [ISO catalogue 86177](https://www.iso.org/standard/86177.html); [SCC listing](https://scc-ccn.ca/standardsdb/standards/8190806)
- The G7 overview classes TR 20226 as a "Technical Report (supporting future standards)" focused on inference, with operational KPIs. Its indicators column lists mostly performance and monitoring KPIs (accuracy, drift, latency) rather than kWh or CO2 — [G7 overview PDF](https://www.entreprises.gouv.fr/files/files/Actualites/2026/g7/overview-measurement-monitoring-energy-resource-ai-models.pdf)
- Other ISO/IEC projects in the 2026 coordination map:
  - ISO/IEC AWI TS 42112, "Guidance on machine learning model training efficiency optimisation" (target 2026 H2)
  - ISO/IEC AWI TS 42111, "Guidance on lightweight AI systems" (2027)
  - ISO/IEC AWI TS 25258, "Hybrid AI inference framework for AI systems" (2027)
  - ISO/IEC TS 20125, "Digital Services Ecodesign – Ecopractices for Life Cycle Stages" (2026 H1)
  - ISO/IEC TR 21221:2025, "Beneficial AI systems"
  - ISO/IEC 21031:2024, the Software Carbon Intensity (SCI) specification
  - ISO/IEC 30134-1 to -9, data-centre KPIs including PUE (SC 39)
  - ISO/IEC TS 8236-1/-2, data-centre provisioning

  Source: [Coalition for Sustainable AI update, Feb 2026](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)
- ISO/IEC 22989:2022/DAmd 1 (Generative AI) defines "token" and "foundation model", and L.1801 uses those definitions — [L.1801 PDF](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- GSF "SCI for AI" was ratified by the Green Software Foundation (announced 17 Dec 2025). It sets a provider score (development, training) and a consumer score (inference, monitoring). Functional units are "tokens for language models, inferences for classifiers, FLOPs for training". It builds on ISO/IEC 21031:2024. The GSF timeline planned ISO submission in Q2 2026, but no ISO project number was found — [GSF ratification article](https://greensoftware.foundation/articles/sci-ai-specification-ratified-standard-for-measuring-ai-emissions-across-the/); [GSF SCI-AI page](https://greensoftware.foundation/standards/sci-ai/)

### Inferences
- For an estimator, TR 20226 supplies vocabulary and an aspects checklist, not a method. ISO/IEC 21031 (SCI), with its SCI-for-AI extension, is the only ISO-adjacent formula, a rate per functional unit. The base SCI is SCI = ((E × I) + M) per R: energy times location-based marginal intensity, plus embodied, per functional unit. Note that base SCI uses location-based intensity and excludes market instruments (from prior knowledge; not re-verified in this session). That would support this project's location-based headline, in contrast to L.1801.

### Gaps
- TR 20226's full contents (clause list, any formulae) are paywalled and were not read.
- Whether SCI for AI was submitted to ISO in 2026 is unconfirmed.
- No SC 39 AI-specific energy project was found beyond the generic data-centre KPIs.

## 4. CEN-CENELEC JTC 21 and the EU AI Act: Annex XI/XII energy documentation, Commission methodology or delegated act, harmonised standard, GPAI Code of Practice

### Takeaway
The AI Act requires GPAI providers to document the "known or estimated energy consumption of the model" (Annex XI §1 2(e)). It allows an estimate from compute, and does not mention inference. The Commission has power to fix a measurement and calculation method by delegated act (Art. 53(5)), but none had been adopted as of late 2026. The Commission ran a targeted consultation on an AI energy and carbon assessment framework from April 2026 (secondary). On standards: CEN/CLC/TR 18145:2025 is published (informative). JTC 21's normative **prEN 18287**, "AI – Requirements and guidance for the environmental impact evaluation of AI systems and services" (the European "Frugal AI" standard), was at CEN Enquiry in Q4 2026.

### Cited Findings
**AI Act text and delegated act**
- Annex XI Section 1, point 2(d): "the computational resources used to train the model (e.g. number of floating point operations)". Point 2(e): "known or estimated energy consumption of the model", adding that "the energy consumption may be based on information about computational resources used". Section 2 (systemic-risk) has no energy item. Inference is not mentioned — [AI Act Annex XI](https://artificialintelligenceact.eu/annex/11/)
- Art. 53(5) empowers delegated acts to "detail measurement and calculation methodologies ... in particular points 2(d) and (e)" for "comparable and verifiable documentation" — [Cambridge Commentary, Art. 53](https://cambridge-commentary.ai/article-53/)
- No delegated act had been adopted per secondary sources. Until one is, providers choose their own method and describe it, and the Model Documentation Form asks them to "describe the methodology used to measure or estimate the amount of energy used for training". One source reports that the Digital Omnibus on AI (cited as Regulation (EU) 2026/1744) amended neither Art. 53 nor Annexes XI/XII. This is secondary and unverified on EUR-Lex — [lawandtechnology.eu](https://lawandtechnology.eu/en/procuring-artificial-intelligence-energy-consumption-general-purpose-models/); [AI Act Service Desk FAQ](https://ai-act-service-desk.ec.europa.eu/en/taxonomy/term/69)
- The Commission opened a targeted consultation on 7 April 2026 "to develop a framework for assessing the energy consumption and carbon footprint of AI systems and models". It asked about data accessibility and AI performance indicators. One outlet framed it as possible groundwork for an EU energy and emissions label. Secondary; the source pages returned 403 on fetch — [IEU Monitoring](https://ieu-monitoring.com/editorial/eu-commission-launches-consultation-on-measuring-ai-energy-use-and-emissions/959070); [DigWatch](https://dig.watch/updates/ai-energy-consultation-eu)
- A separate 2026 proposed Commission Delegated Regulation under the Energy Efficiency Directive would create a **data-centre** label showing PUE and WUE classes. This is distinct from AI-model reporting — [arXiv 2607.22604](https://arxiv.org/pdf/2607.22604) (secondary summary)
- GPAI Code of Practice (final July 2025; adequacy confirmed by the Commission and AI Board on 1 Aug 2025). The Transparency Chapter's Model Documentation Form covers training compute and energy consumption, with per-item recipients (AI Office, national authorities, downstream providers). Public disclosure is only "encouraged". Whether the final form includes an inference-compute field was not confirmed; it was contested in drafts — [artificialintelligenceact.eu CoP transparency](https://www.artificialintelligenceact.eu/ai-act-explorer/cop-transparency); [DLA Piper](https://www.dlapiper.com/insights/publications/2025/07/european-union-published-code-of-practice); [Cambridge Commentary](https://cambridge-commentary.ai/article-53/)

**CEN-CENELEC JTC 21**
- CEN/CLC/TR 18145:2025, "Environmentally sustainable Artificial Intelligence": approved by CEN 2025-02-10, published around 2025-03-17. The UK edition is PD CEN/CLC TR 18145:2025 (BSI, March 2025), which "includes formulae to measure AI carbon footprints". It contains an inventory of impacts and techniques, AI benefits, and "quantification of methods of measuring" impacts — [EVS](https://www.evs.ee/en/cen-clc-tr-18145-2025); [iTeh sample](https://cdn.standards.iteh.ai/samples/77083/f50800f302214808b4f39142a235ebc0/SIST-TP-CEN-CLC-TR-18145-2025.pdf); [BSI press release](https://www.bsigroup.com/en-GB/insights-and-media/media-centre/press-releases/2025/march/guidance-on-ai-sustainability-published-by-bsi); [G7 overview](https://www.entreprises.gouv.fr/files/files/Actualites/2026/g7/overview-measurement-monitoring-energy-resource-ai-models.pdf)
- prEN 18287 has two titles in circulation. The earlier one was "Sustainable Artificial Intelligence – Guidelines and metrics for the environmental impact of AI systems and services"; the enquiry draft is "Artificial Intelligence – Requirements and guidance for the environmental impact evaluation of artificial intelligence systems and services". Status is CEN Enquiry, started around October/November 2026. End dates conflict: 03 Dec 2026 (NSAI) vs 23 Dec 2026 (SIST/iTeh); Genorma shows stage 40.20 from 8 Oct 2026. Scope: "principles and a framework for measuring environmental impact" plus guidelines to reduce it across the lifecycle. Its work item was approved in autumn 2025 — [StandICT](https://standict.eu/standards-repository/pren-18287-ai-requirements-and-guidance-environmental-impact-evaluation); [iTeh oSIST prEN 18287:2026](https://standards.iteh.ai/catalog/standards/sist/265b3d78-ea51-4114-a1c8-342edc39e39f/osist-pren-18287-2026); [NSAI](https://www.nsainep.ie/Home/Details/38554); [Genorma](https://genorma.com/en/standards/pren-18287-1); [L.1801 Appendix I](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- prEN 18287 "is part of the European Commission standardisation request in support of the AI Act" (ETUC newsletter, early 2026) — [ETUC AI standardisation newsletter 14](https://www.etuc.org/sites/default/files/page/file/2026-04/AI%20standardisation%20Inclusiveness_Newsletter14.pdf)

### Inferences
- The EU obligation sits on GPAI **providers** and concerns model energy, which in practice means training. It is not an end-user per-token figure. An outside estimator is not regulated by it. Still, the eventual Art. 53(5) delegated act and EN 18287 are the most likely future "official" EU method, and the delegated act could adopt or reference EN 18287 or L.1801.
- EN 18287 is unlikely to be published before mid/late 2027: enquiry ends Dec 2026, then comment resolution, formal vote and publication. Whether it becomes a harmonised standard cited in the OJ is not established. Environmental items are not among the high-risk essential requirements, so presumption of conformity may not apply.

### Gaps
- The text of the April 2026 consultation, its closing date and any summary report were not read (403). No draft delegated act was found.
- prEN 18287's content (functional units, emission factor rules, whether external estimation is allowed) was not accessible. The enquiry draft is sold or limited to national mirror bodies.
- The final Model Documentation Form fields for energy were not verified against the official PDF.

## 5. AFNOR Spec 2314 (Frugal AI) and its follow-on

### Takeaway
AFNOR Spec 2314, "Référentiel général pour l'IA frugale – mesurer et réduire l'impact environnemental de l'IA", was published 28 June 2024. It is a voluntary French pre-standard (AFNOR Spec, not an NF standard). It gives a life-cycle method, 31 good-practice sheets and rules for frugality claims. It fed into the CEN/CLC JTC 21 work, i.e. TR 18145 and the prEN 18287 "Frugal AI" standard.

### Cited Findings
- Published June 2024 by AFNOR, with a working group led by the French ecological-transition ministry. It sets out a lifecycle-based method, 31 best-practice sheets, and guidance on communicating frugality — [AFNOR news](https://afnor.org/en/news/referential-for-measuring-and-reducing-environmental-impact-of-ia); [AFNOR press release](https://afnor.org/wp-content/uploads/2024/06/CP_AFNOR_IA_frugale.pdf); [Ministry, 28 June 2024](https://www.ecologie.gouv.fr/presse/publication-du-referentiel-general-lia-frugale-sattaquer-limpact-environnemental-lia)
- The G7 overview lists it as a national "Methodology, Standard (General framework – pre-standard)", covering training and inference, "all flows and processes, full life cycle, raw materials and energy consumption" and LCA impact categories. It "sets out calculation methodologies and best practices ... and for communicating with accurate and verifiable claims" — [G7 overview](https://www.entreprises.gouv.fr/files/files/Actualites/2026/g7/overview-measurement-monitoring-energy-resource-ai-models.pdf)
- For a service to be called frugal, it must show that a less resource-intensive alternative was insufficient, apply good practices, and account for total consumption. Secondary — [Projet Celsius](https://projetcelsius.com/en/ai/analyses/what-is-frugal-ai/)
- CEN/CLC JTC 21's environmental standard carries the short name "Frugal AI". Work began autumn 2024 and the WI was approved autumn 2025 — [L.1801 Appendix I](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items)
- Mistral AI's published LCA of Mistral Large 2 is listed by the G7 overview with a 400-token response as the inference unit. Mistral titled it "our contribution to a global environmental standard for AI". EcoLogits, an open-source LLM-inference estimator by GenAI Impact, uses an outside-in method similar to this project and is listed as an "Assessment Tool" — [G7 overview](https://www.entreprises.gouv.fr/files/files/Actualites/2026/g7/overview-measurement-monitoring-energy-resource-ai-models.pdf); [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)

### Inferences
- For a public tool, AFNOR Spec 2314's most relevant parts are its rules on *communicating* environmental claims, i.e. avoiding unverifiable comparative claims.

### Gaps
- The full text of Spec 2314 (free download, French) was not read. Its exact formulae and functional-unit guidance are unverified. Mistral's statement that its LCA was done with Carbone 4/ADEME "following" Spec 2314 is from prior knowledge, not re-verified.

## 6. International coordination (Oct 2024) and G7 / OECD / IEA frameworks 2025–2026

### Takeaway
On 10 Oct 2024 at UNESCO, a French-ministry-led initiative brought together ISO, ITU and IEEE experts with the OECD and UNESCO. It produced a coordination paper, "Towards a coordinated global approach to AI environmental sustainability standardization", in Feb 2025, updated on 20 Feb 2026 for the India AI Impact Summit, under the Coalition for Sustainable AI. This is a coordination map, not a standard. Under the G7 Energy and AI Work Plan (Nov 2025, Canada), the French G7 presidency published a 29 May 2026 overview of voluntary measurement initiatives. It is an inventory, not a methodology, and is to be continued via the OECD AI Tools Catalogue.

### Cited Findings
- "This work stems from a global initiative launched on October 10, 2024, at UNESCO headquarters, bringing together experts from ISO, ITU and IEEE, in partnership with the OECD and UNESCO. Led by the French Ministry in charge of Environment". First version published for the Paris AI Action Summit (10–11 Feb 2025). Updated after a 4 Dec 2025 session and published 20 Feb 2026. Lead organisation: Coalition for Sustainable AI — [Coalition update PDF](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)
- It recommends indicators: GWP (kg CO2eq), energy (kWh/MJ), water (m³/L) and raw materials (kg), noting it is "essential to take into account the energy grid interconnection and national fuel mixes". It recommends two reporting scopes, aggregated corporate reporting and "per unit of work (per token in the context of LLMs ...)". Training and inference "should be reported". Equipment impacts should be allocated, e.g. "proportionally attributed based on the duration of the equipment's use". Shared-infrastructure impacts "shall be accounted for rather than excluded, and the assumptions and uncertainties involved shall be documented". Given data scarcity, "a direct environmental assessment first limited to GHG emissions could be considered" — [same PDF](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)
- G7 French Presidency, 29 May 2026, "Overview of voluntary industry-led, academic, or multistakeholder initiatives aimed at enhancing the measurement, monitoring and reporting on the energy and resource requirements of AI models". It was requested under the G7 Energy and AI Work Plan adopted Nov 2025 under Canada's presidency, and will be updated with initiatives added to the OECD AI Tools Catalogues. It tabulates:
  - ISO/IEC TR 20226
  - ITU-T L.1801 / ETSI ES 204 135
  - IEEE P7100
  - CEN/CLC/TR 18145
  - AFNOR Spec 2314
  - Google's "Measuring the environmental impact of delivering AI at Google scale" (Wh, gCO2e, mL per inference)
  - Mistral Large 2 LCA
  - EcoLogits (CodeCarbon/GenAI Impact)
  - AI Energy Score (Salesforce, Hugging Face, Cohere, CMU)
  - GSF SCI for AI
  - ML.ENERGY
  - Green Algorithms
  - Alumet

  Source: [G7 overview PDF](https://www.entreprises.gouv.fr/files/files/Actualites/2026/g7/overview-measurement-monitoring-energy-resource-ai-models.pdf)
- The G7 Ministerial Declaration on Digital & Technology (29 May 2026) acknowledges this overview — [G7 Information Centre](https://www.g7.utoronto.ca/ict/260529-declaration.html); [G7 Energy and AI Work Plan](https://g7.utoronto.ca/energy/2025-energy-ai.html)
- The IEA Energy and AI Observatory (launched June 2025) and the IEA "Energy and AI" (2025) report provide data context. L.1801 cites the IEA report — [L.1801 bibliography](https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1801-202602-I%21%21PDF-E&type=items); [Canada G7 backgrounder](https://g7.canada.ca/en/news-and-media/news/backgrounder-g7-energy-and-environment-ministers-meeting-energy-and-artificial-intelligence/)

### Inferences
- Neither the G7 nor the OECD has issued a measurement *methodology*. Their output is inventories that point to L.1801, P7100 and prEN 18287. The G7 table puts outside-in estimators (EcoLogits, AI Energy Score) in the same frame as standards, as "assessment tools", which is the category this project falls into.

### Gaps
- No standalone OECD methodology document for AI energy measurement in 2025–2026 was found beyond the catalogue. The IEA Observatory's methodology for per-query estimates was not examined.

## 7. Other national standards (China, Japan, US NIST)

### Takeaway
No national standard (GB/T, JIS, or a NIST SP) specifying AI or LLM inference energy or carbon calculation was found. China has a 2024 **group** (association) standard from the China Computer Federation for **training** carbon emissions only.

### Cited Findings
- T/CCF (China Computer Federation group standard, published around Nov 2024), "AI模型训练碳排放评估方法" (AI model training carbon emission assessment method). It is LCA-based, covers offline and online training, computes energy per GB 28380, and allows cut-off of minor items such as personnel activities. It is a group standard, not a GB/T — [CCF PDF](https://www.ccf.org.cn/upload/resources/file/2024/11/22/af479fd5831c9c0e3151a301caf26b2e.pdf)
- A June 2026 Guangming Daily commentary called for a "green yardstick" for computing power, i.e. carbon per unit of effective compute at intelligent-computing centres. It did not report an adopted national standard — [Guangming](https://guancha.gmw.cn/2026-06/23/content_38842885.htm)
- Japan: Mitsubishi Electric participates in the global coordination document. No Japanese national AI energy standard was identified — [Coalition update PDF](https://www.itu.int/en/ITU-T/studygroups/2025-2028/05/Documents/AI%20Impact%20Summit%20Logo_Global_Approach_AI_Summit_2026%20Update_FINAL.pdf)

### Inferences
- For a global estimator, the international documents (L.1801 / ES 204 135, SCI/ISO 21031) are the relevant references. China's CCF standard would only matter for the training-amortisation component.

### Gaps
- China (openstd.samr.gov.cn / TC28 / MIIT), Japan (JISC / METI) and US NIST were not searched exhaustively within the tool budget. No NIST AI energy measurement publication was found; this was not specifically searched, so absence is unconfirmed. Possible Chinese GB/T drafts on data-centre "computing-power carbon efficiency" were not checked.
