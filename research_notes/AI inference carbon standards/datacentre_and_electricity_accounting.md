# Standards for data-centre efficiency metrics and electricity emissions accounting relevant to LLM-inference carbon estimates (as of 9 Dec 2026)

Scope note: about 17 tool calls. Several ISO and IEC pages and previews (iso.org, ANSI webstore previews) returned HTTP 403, so the exact clause text of ISO/IEC 30134-2/-3/-8/-9 could not be read. Items taken from prior knowledge and not re-verified are marked "[unverified]" and listed under Gaps rather than Cited Findings.

## 1. ISO/IEC 30134 series and EN 50600-4-x (PUE, REF, CUE, WUE, server metrics)

### Takeaway
ISO/IEC 30134 (JTC 1/SC 39) is the closest analogue to IEC TS 63019 for the data-centre multipliers. PUE (Part 2) was republished as a second edition in January 2026. That edition has PUE measurement categories, rules for on-site generation and unmeasured energy, and an mPUE variant for mixed-use buildings. CUE (Part 8, 2022) is the facility-level carbon KPI. Parts 4 and 5 define server-level IT-equipment metrics (ITEEsv, ITEUsv). None of these parts is a per-workload or per-token method: they are facility KPIs that a calculator borrows as multipliers.

### Cited Findings
- ISO's package page describes Part 1 as the overview and general concepts, Part 2 as PUE, and Part 3 as the Renewable Energy Factor (REF) — [ISO publication PUB200301](https://www.iso.org/publication/PUB200301.html)
- ISO/IEC 30134-2 second edition is dated 2026-01 and withdraws the 2016 edition and its 2018 amendment. Committee: ISO/IEC JTC 1/SC 39 — [ISO 30134-2 page](https://www.iso.org/standard/85172.html) (found through search; the direct fetch was blocked); adopted identically as DS/ISO/IEC 30134-2:2026 — [ANSI/DS preview](https://webstore.ansi.org/preview-pages/DS/preview_M393656CURES.pdf)
- ISO says the 2026 edition "introduces multiple PUE measurement categories", gives guidance on on-site energy generation and on handling unmeasured energy, adds guidance for mixed-use buildings (mPUE), and updates the measurement requirements. Its preview table of contents lists "Category 2 (PUE2)", described as "intermediate resolution", under clause 6.2 — [ISO 30134-2 page](https://www.iso.org/standard/30134-2); [ANSI preview](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+IEC+30134-2-2026.pdf)
- The foreword of the 2016 first edition of Part 2 listed Part 4 as "IT equipment energy efficiency for servers (ITEEsv)" and Part 5 as "IT equipment utilization for servers (ITEUsv)" — [VDE preview of 30134-2 ed1](https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiec30134-2{ed1.0}en.pdf)
- ISO/IEC 30134-8:2022 "Part 8: Carbon usage effectiveness (CUE)" is Edition 1, March 2022, from JTC 1/SC 39. It is a KPI for a data centre's CO2 emissions in the use phase. It defines CUE, sets measurement categories, and specifies how CUE is measured, calculated and reported — [ISO 77691](https://www.iso.org/standard/77691.html); [SCC record](https://scc-ccn.ca/standardsdb/standards/8177845)
- A secondary source lists Part 6 as ERF (energy reuse factor), Part 7 as CER (cooling efficiency ratio), Part 8 as CUE and Part 9 as WUE. It splits the KPIs into infrastructure metrics (PUE, REF, ERF, CER, CUE, WUE) and IT-equipment metrics (ITEEsv, ITEUsv) — [greencalculus (secondary)](https://greencalculus.com/standards/iso-iec-30134-data-centre-kpis/)

### Inferences
- What this means for the calculator: the "PUE" multiplier should state which ISO/IEC 30134-2 category it corresponds to and its measurement period. Providers' published PUEs are usually annual, fleet-wide, trailing-twelve-month figures. Citing them as "PUE per ISO/IEC 30134-2" is only correct if the provider claims conformance, which most do not state explicitly.
- CUE (Part 8) is a facility KPI (carbon per unit of IT energy). The calculator's PUE × grid intensity product is in effect a location-based CUE, applied per token. Calling the intermediate value "CUE-equivalent" would align the terminology.
- No part of 30134 covers per-workload or per-request allocation. The "server overhead" multiplier (non-GPU server power) has no standard. The closest standards are ITEEsv and ISO/IEC 21836 (section 6), which rate whole servers under SERT workloads, not accelerators running LLM inference.

### Verified against the full texts (9 Dec 2026)
- 30134-2:2026: PUE = EDC/EIT over a continuous 12-month period (5.1, 6.1.3; shorter periods are interim PUE, 9.2). Category 1 measures IT energy at the UPS output, category 2 at the secondary distribution output, category 3 at the IT equipment (6.2, Table 1). Reports must give the data centre, value, category and period end date (8.1.1). PUE of 1.15 or lower should be measured at category 2 or 3 (8.2.1).
- 30134-8:2022: CUE = CDC/EIT, annual, minimum 12 months (formula 1; 6.2.1). Category 1 counts CO2 from electricity only, category 2 CO2e from all sources (6.2.2). Emission factors come from the energy provider and government-approved conversion standards, with the source reported (Annex C, normative).
- ISO/TS 14064-4:2025 (guidance on ISO 14064-1): location-based uses grid-average factors from the reporting year where available (6.5.2.1.3). Category 2.1 excludes upstream fuel, plant construction and T&D-loss emissions, which go to subcategory 4.1 (5.2.3.2.2). Services used by the organisation are Category 4, cradle to supplier gate (5.2.3.4). Contractual instruments may be used only under quality criteria and are reported separately (6.5.2.1.3).

### Gaps (from the original pass; PUE, CUE and ISO 14064 items now verified above)
- Exact PUE category definitions in the 2026 edition (from prior knowledge, the 2016 edition defined Category 1 as measured at the UPS output, Category 2 at the PDU output and Category 3 at the IT equipment input) [unverified for 2026]. Also unconfirmed: whether the 2026 edition still requires a 12-month measurement period for the reported PUE, and whether the old "partial PUE" (pPUE) and "dPUE" terms survive. The full text is paywalled and the previews were blocked.
- CUE formula: from prior knowledge, CUE = total CO2 emissions caused by data-centre energy ÷ IT equipment energy, which equals CEF × PUE [unverified this session]. Also not confirmed: whether Part 8 lets the CEF be location-based or market-based.
- REF (Part 3): from prior knowledge, REF = renewable energy (owned, or bought as certificates or PPAs) ÷ total data-centre energy [unverified]. Not confirmed whether Part 3 counts unbundled certificates.
- WUE (Part 9, from prior knowledge published 2022): not verified.
- Publication status of Parts 4 and 5 (ITEEsv, ITEUsv) and any newer parts: not verified.
- EN 50600-4-x (CENELEC adoption of the same KPIs as EN 50600-4-2 PUE, -4-3 REF, -4-6 ERF, -4-7 CER, -4-8 CUE, -4-9 WUE) [unverified this session; no cenelec page fetched].

## 2. EU Energy Efficiency Directive: data-centre reporting (Delegated Regulation 2024/1364) and the rating scheme

### Takeaway
Data centres of 500 kW or more in the EU report KPIs every year to a European database under Delegated Regulation (EU) 2024/1364. On 21 Sept 2026 the Commission adopted a delegated regulation, C(2026) 3472, that creates an EU data-centre rating label (A–G grades for PUE and WUE, plus a renewable-energy display) and amends 2024/1364. The co-legislators' scrutiny was extended to 21 Jan 2027, so the act was probably not yet in force as of Dec 2026. The first labels are due by 15 Aug 2027. Minimum performance standards are a separate track, with a proposal due Q2 2027.

### Cited Findings
- 2024/1364 applies to operators of data centres with IT power demand of at least 500 kW. Reporting deadlines were 15 Sept 2024, then 15 May 2025 and every year after. The reported data are used to calculate PUE, WUE, ERF and REF — [EUR-Lex 2024/1364](https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj); [DLA Piper](https://www.dlapiper.com/en-cl/insights/publications/2024/09/new-data-centre-sustainability-reporting-obligations-introduced-through-eu-20241364-regulation)
- The regulation covers the data centre's operation, energy and sustainability indicators (energy consumption, water consumption, waste heat reused, renewable energy consumption), ICT capacity indicators and data-traffic indicators — Commission report on the database, [Council ST-13443-2026](https://data.consilium.europa.eu/doc/document/ST-13443-2026-INIT/en/pdf)
- The regulation itself sets no sanctions for failing to report — [CMS](https://cms.law/en/int/blogs/law-now-blog/specification-of-the-european-publication-obligations-for-data-centres)
- The Commission adopted the delegated regulation establishing a common Union rating scheme on 21 Sept 2026 — C(2026) 3472 — [Commission act PDF](https://energy.ec.europa.eu/document/download/b073ba9b-82a8-45cb-b8ba-78dad149e941_en?filename=C_2026_3472_1_EN_ACT_part1_v9.pdf); [Council ST-13444-2026](https://data.consilium.europa.eu/doc/document/ST-13444-2026-INIT/en/pdf); [Freshfields](https://www.freshfields.com/en/our-thinking/blogs/sustainability/from-reporting-to-rating-the-eus-next-steps-for-data-centres-102o345)
- What the label shows: an energy grade based on PUE and a water grade based on WUE. Grade A is PUE ≤ 1.15 and WUE ≤ 0.1; grade G is PUE > 1.9 and WUE > 1.0. It also shows energy sourcing (on-site, PPAs, guarantees of origin), grid flexibility, "waste heat reuse ready" status and cooling degree days. Labels are generated automatically from the reported data, first by 15 Aug 2027 and then every year — [Freshfields](https://www.freshfields.com/en/our-thinking/blogs/sustainability/from-reporting-to-rating-the-eus-next-steps-for-data-centres-102o345); [Interact](https://interactdc.com/insights/inside-the-eu-data-centre-rating-scheme)
- Parliament requested an extension of the scrutiny period on 6 Oct 2026, which moves the objection deadline to 21 Jan 2027. Freshfields still says entry into force is expected "by the end of the year". That is inconsistent with the extended deadline — [Freshfields](https://www.freshfields.com/en/our-thinking/blogs/sustainability/from-reporting-to-rating-the-eus-next-steps-for-data-centres-102o345)
- Moduledge described the labels as still in a draft delegated regulation as of 20 Sept 2026, the day before adoption — [Moduledge](https://www.moduledge.com/blog/eu-data-center-rating-scheme-2026)
- The act amends 2024/1364 with new definitions and amended indicators. The Commission will use the ratings under the proposed Cloud and AI Development Act — [EUR-Lex PI_COM C(2026)3472](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=PI_COM%3AC%282026%293472)
- Minimum performance standards: a 12-week consultation closes 14 Dec 2026, an impact assessment is due Q4 2026 and a legislative proposal is expected Q2 2027 — [Freshfields](https://www.freshfields.com/en/our-thinking/blogs/sustainability/from-reporting-to-rating-the-eus-next-steps-for-data-centres-102o345)

### Inferences
- Once labels are published (from Aug 2027), the calculator could take per-facility PUE and renewable-share figures for EU sites from the European database or the labels, instead of fleet averages. This applies only where providers' EU inference regions map to identifiable facilities, which is often not the case for hyperscale regions with several sites.
- The label's renewable-energy display includes PPAs and guarantees of origin. It is therefore a contractual (market-based) figure and belongs in the calculator's separate "renewable contracts" view, not the physical estimate.

### Gaps
- Whether C(2026) 3472 has been published in the Official Journal or entered into force as of 9 Dec 2026: unconfirmed. The objection deadline of 21 Jan 2027 suggests not.
- Grade thresholds for B–F, and whether REF or ERF is graded: not retrieved.
- Whether aggregated database data are public, and the headline figures of the Commission's 2026 database report (ST-13443-2026): not extracted.

## 3. GHG Protocol Scope 2 (2015) and the 2025–2028 revision; consequential and AMI work

### Takeaway
The 2015 Scope 2 Guidance (dual reporting: location-based and market-based, with Quality Criteria for contractual instruments) remains the operative standard in Dec 2026. The revision proposed hourly matching and deliverability for the market-based method, and a new hierarchy of location-based emission factors (most granular spatial boundary first, then hourly, then consumption-based). The consultation drew about 1,100 responses with low support for hourly matching. During 2026 the Independent Standards Board (ISB) moved to a dual market-based framework: "Method 1" (hourly, deliverable, incremental) and "Method 2" (2015 rules). No decisions are final. A consolidated draft of the joint GHG Protocol–ISO corporate standard goes to consultation in Q2 2027, with publication targeted for Q4 2028. Effective dates are to be determined.

### Cited Findings
- The consultation ran from 20 Oct 2025 to 31 Jan 2026 (after an extension) — [GHGP blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status)
- Proposed location-based definition: emissions should reflect "generation physically delivered at the times and locations where consumption occurs", and imports should be included in location-based factors — [GHGP Scope 2 consultation document](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), §3.1
- Proposed location-based hierarchy: start with the most precise spatial boundary (local or balancing-area subregion, then grid balancing area/ISO/LFC area, then grid-wide or national). Within that, use the finest temporal granularity (hourly, then monthly, then annual). Within that, prefer consumption-based factors (which include imports and exports) over production-based ones. A local annual factor ranks above a national hourly factor. National factors "should not be used" in countries with several synchronous grids, including the US, Canada, China, Australia, Japan, NZ, UK and Indonesia — [consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), §4.1.1
- "Accessible" emission factors means publicly available, free to use and from a credible source. Reporters "shall use the most precise location-based emission factor accessible", matched to the precision of their activity data. Where resolutions differ, "the lowest (i.e. least precise) resolution granularity shall dictate the accounting interval". Load profiles, including data-centre profiles, may be used to turn annual consumption into hourly consumption — [consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), §4.1.2–4.1.3
- Proposed market-based changes:
  - Quality Criterion 4: instruments must be "issued and redeemed for the same hour as the energy consumption", with exemptions.
  - Quality Criterion 5: instruments must come from the same deliverable market boundary.
  - New Criterion 6, Standard Supply Service: a reporter may claim no more than its pro-rata share.
  - Residual mix redefined by market boundary and time interval.
  - Where no residual mix exists, a fossil-based factor must be used. "Generic location-based average grid emission factors shall not be used."
  — [consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), §5.1
- Exemption-threshold options for hourly matching are based on GWh/year per deliverable market boundary or on company size. A legacy clause, or alternatively a single effective date with lead time and separate disclosure, was put out for consultation — [consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), §6–7
- The consultation document expected publication of the revised Scope 2 standard in "late 2027" with phased implementation. It said effective dates would be coordinated with the Actions and Market Instruments (AMI) work and with the Corporate Standard and Scope 3 updates — [consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), §4.1.4, §5.1.6. Later superseded by the Q4 2028 joint-standard target (below).
- A separate consultation, "Consequential Electricity-Sector Emissions Impacts", feeds the AMI work. AMI covers avoided-emissions or system-wide effects of clean-energy procurement outside the inventory — [consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), p.4
- Feedback: about 1,100 responses from 56 countries; summary published 29 July 2026 — [GHGP Summary of Feedback](https://ghgprotocol.org/sites/default/files/2026-07/S2-PublicConsultationSummaryofFeedback-2026.07.29.pdf). Secondary sources report 70% little or no support for hourly matching and 59% opposition to deliverability — [onestopesg](https://onestopesg.com/esg-resources/article/ghg-protocol-scope-2-revision). EnergyTag disputes that reading, arguing that support was higher among civil society, experts and named corporates — [EnergyTag](https://energytag.org/ghgp-webinar-questions/)
- ISB direction in April, July and September 2026: two market-based methods. Method 1 adds hourly matching, deliverability and incrementality; Method 2 keeps the 2015 requirements. Under the proposed transition, companies "may" use Method 2 until a date still to be set, must disclose which method they use, and after that date "shall" use Method 1 if quality data are available. Whether reporting is mandatory is still "[shall/should/may, language still to be determined]". No final decisions have been made — [GHGP blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status)
- Procurement not reported in the market-based inventory may appear in an AMI "GHG impact statement" or as key indicators — [GHGP blog](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status)
- Timeline: a TWG in-person workshop in Oct 2026 — [presentation 2026-10-20](https://ghgprotocol.org/sites/default/files/2026-11/Scope2-InPersonMeeting-Presentation-2026.10.20.pdf). A consolidated public consultation on Scopes 1, 2 and 3 plus AMI, as a joint GHG Protocol–ISO corporate standard, is "slated for Q2 2027", with publication "slated for Q4 2028". The ISB will decide whether Scope 2 needs a second consultation — [GHGP blog](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status); [GHGP FAQ](https://ghgprotocol.org/blog/ghg-protocol-announces-key-standard-development-updates-faq-resource)
- One secondary source said a second Scope 2 consultation would happen in 2026 with a final standard in 2027. This conflicts with the official Q2 2027 and Q4 2028 timeline and is probably outdated — [energy-solutions.co](https://energy-solutions.co/articles/sub/ghg-protocol-updates-2026-scope2-scope3-accounting)

### Inferences
- The calculator's split of a physical (location-based) estimate from a separate renewable-contracts view matches the dual-reporting structure exactly. The proposed revision supports making hourly, consumption-based, sub-national factors the preferred location-based default, and it explicitly recognises data-centre load profiles (a flat profile is a reasonable approximation for data centres).
- Under both the 2015 guidance and the proposals, a market-based claim of zero needs instruments that meet the Quality Criteria. Under "Method 1" those would be hourly and deliverable. A provider's "100% renewable" (annual REC/PPA matching) claim would pass Method 2 but not Method 1. A "24/7 CFE %" figure is closer to Method 1. The calculator should label which convention each provider claim follows.
- Uncovered consumption under the market-based view should use a residual-mix factor, not the location-based average. The proposal would forbid the average and require a fossil default.
- Nothing will be binding before the 2028 publication plus a phase-in. Until then the 2015 guidance governs, and the calculator should describe the hourly hierarchy as "aligned with the proposed revision".

### Gaps
- The content of the Sept 2026 implementation options, and the outcome of the Oct 2026 TWG workshop: not extracted.
- Whether the location-based hierarchy proposal survived consultation: the 16 Oct blog covers only the market-based method.
- The 2015 Scope 2 Quality Criteria text was not re-fetched. From prior knowledge there are eight criteria (convey a direct emission rate, unique claim, retired by or for the consumer, vintage close to the consumption period, same market, and so on) [unverified this session].

## 4. ISO 14064-1 and purchased cloud/AI services (Scope 3 Category 1)

### Takeaway
ISO 14064-1 is being merged with the GHG Protocol corporate standards into a joint standard targeted for Q4 2028. No source was found that sets a specific method for allocating cloud or AI inference emissions to customers.

### Cited Findings
- The joint standard will combine the GHG Protocol corporate standards with ISO 14064-1. ISO's working group will review the Q2 2027 draft at committee-draft stage — [GHGP FAQ](https://ghgprotocol.org/blog/ghg-protocol-announces-key-standard-development-updates-faq-resource); [greenote (secondary)](https://greenote.jp/en-ghg-protocol-revision/)

### Inferences
- For an API customer, inference emissions are indirect value-chain emissions. Under the GHG Protocol Scope 3 Standard they fall in Category 1 (purchased goods and services). Under ISO 14064-1:2018 they fall in Category 4 (indirect emissions from products used by the organisation). The provider's own Scope 2 (location-based or market-based) is what a supplier-specific Scope 3 figure would be built from. A per-token calculator therefore acts as a "supplier-specific / hybrid method" estimator for Category 1. Its output should state which of the provider's Scope 2 bases (location-based or market-based) it carries through.

### Gaps
- No primary source was fetched on ISO 14064-1:2018 categories or the Scope 3 Category 1 calculation methods (spend-based, average-data, supplier-specific, hybrid). The statements above are from prior knowledge [unverified this session].
- No standard was found for allocating cloud or AI service emissions per unit of service (per token, per request). Adjacent work (the Green Software Foundation SCI for AI, ITU-T L.1801, ISO/IEC 21031 SCI) is outside this note's scope and was not verified here.

## 5. Grid emission factor standards: average vs marginal, lifecycle vs direct, IFI, EnergyTag, EN 16325

### Takeaway
No ISO or IEC standard defines hourly grid emission factors. The governing references are:
- for inventories (attributional, average factors): the GHG Protocol hierarchy above;
- for avoided emissions (consequential, marginal factors): the UNFCCC CDM TOOL07 (operating, build and combined margin) and the IFI harmonised dataset built on it;
- for certificates: CEN EN 16325 (guarantees of origin, revised 2025) and EnergyTag's Granular Certificate Scheme Standard V2 (2024).

### Cited Findings
- The IFI Technical Working Group's common dataset gives default grid emission factors built as a Combined Margin (CM) of Operating Margin (OM) and Build Margin (BM), following the CDM. Values are in gCO2/kWh by country — [IFITWG methodological approach](https://unfccc.int/sites/default/files/resource/IFITWG_Methodological_approach_to_common_dataset.pdf); [Harmonized dataset](https://unfccc.int/sites/default/files/resource/Harmonized_Grid_Emission_factor_data_set.pdf)
- CDM TOOL07 computes the grid emission factor as a weighted average of OM and BM — [TOOL07 v7.0](https://cdm.unfccc.int/methodologies/PAmethodologies/tools/am-tool-07-v7.0.pdf). The Article 6.4 successor tool, A6.4-AMT-007 v02.0, covers generation and consumption emission factors and includes a conservative default — [A6.4-AMT-007](https://unfccc.int/sites/default/files/resource/A6.4-AMT-007-v02.0.pdf)
- The GHG Protocol is handling consequential or marginal electricity impacts in the separate AMI workstream, outside the Scope 2 inventory — [Scope 2 consultation doc](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf), p.4
- EN 16325:2025 (Guarantees of origin related to energy) replaces EN 16325:2013+A1:2015 — [iTeh](https://standards.iteh.ai/catalog/standards/cen/30e4de78-365e-4794-8005-128142394af0/en-16325-2025); [AFNOR](https://www.boutique.afnor.org/en-gb/standard/nf-en-16325/guarantees-of-origin-related-to-energy/fa205467/447775)
- EnergyTag has published three documents:
  - Granular Certificate Scheme Standard V2 (5 Mar 2024). Issuers must be EnergyTag-accredited.
  - GC Registry API Specification V2 (4 Mar 2024).
  - Granular Certificate Matching Standard V1 (3 Mar 2024). This is "informational", not for accredited claims, and is meant to be used with other norms (for example the Climate Group 24/7 CFE criteria) for hourly matching and deliverability.
  — [EnergyTag standards](https://energytag.org/standards/)
- Granular certificates (hourly or finer) are distinct from standard GOs. GO format rules come from EN 16325 — [Project-Origin](https://project-origin.github.io/docs/concept/overview.html). Eurelectric called in 2024 for rapid roll-out of granular GOs — [Eurelectric](https://www.eurelectric.org/wp-content/uploads/2024/07/20240718-a-call-for-granular-guarantees-of-origin_july-2024-h-178CECB2.pdf)

### Inferences
- For "grams per token" as an attributional footprint, average (location-based) factors are the standards-aligned choice. Marginal factors answer a different question ("what does one more request change?"). They have their own method lineage (CDM OM/BM, AMI) and should not be mixed into the inventory-style figure. If shown at all, they belong in a separate labelled view.
- Lifecycle factors (which include upstream fuel and plant construction) versus direct combustion-only factors: the GHG Protocol Scope 2 covers combustion at generation, and upstream emissions belong in Scope 3 Category 3. The calculator should state which basis its grid data source uses. For example, some commercial data providers publish lifecycle factors by default. [This is reasoning, not a sourced claim in this session.]

### Gaps
- No ISO or IEC standard on hourly grid emission factors was found. One may exist in early drafting; not confirmed.
- IPCC 2006/2019 guidelines on electricity emission factors were not fetched.
- Whether EN 16325:2025 formally allows hourly-timestamped GOs (from prior knowledge, the revision enabled finer time granularity) [unverified]. A 2026-03 DIN draft suggests a further amendment is in progress; not confirmed.
- The current IFI dataset version and which TOOL07 version is current: not confirmed.

## 6. Server and IT efficiency measurement standards (relevant to the server-overhead multiplier)

### Takeaway
Server energy-efficiency standards (ISO/IEC 21836 SEEM with SPEC SERT 2, EU Ecodesign Regulation 2019/424, ETSI EN 303 470) rate whole general-purpose servers under CPU, memory and storage worklets. None defines accelerator or GPU inference efficiency, or a split between non-GPU overhead and GPU power. They give no standard value for the calculator's server-overhead multiplier.

### Cited Findings
- ISO/IEC 21836:2020 (first edition, Aug 2020) defines a measurement method for server energy effectiveness (SEEM) with no pass/fail criteria. It was reviewed and confirmed in 2025. It is built on SERT 2 and allows "implementer-specified" metrics — [ISO 71926](https://www.iso.org/standard/71926.html); [iTeh sample](https://cdn.standards.iteh.ai/samples/71926/7517832aa85e446d8dda654e5a749421/ISO-IEC-21836-2020.pdf)
- SPEC released an ISO-compliant SERT suite in June 2021. EU Ecodesign Regulation 2019/424 (adopted March 2019, in effect 1 Mar 2020) uses SERT 2 for active-state and idle-state server efficiency — [SPEC SERT](https://www.spec.org/sert)
- ETSI EN 303 470 specifies server energy-efficiency measurement with an active-state metric and an idle-state metric — [ETSI EN 303 470 final draft v1.1.0](https://www.etsi.org/deliver/etsi_en/303400_303499/303470/01.01.00_30/en_303470v010100v.pdf)

### Inferences
- The calculator's overhead multiplier (CPU, memory, NICs, fans and so on on top of GPU power) is best sourced from measured studies of AI servers, not from these standards. The standards can be cited as the context showing that no accelerator-inclusive server metric is standardised.

### Gaps
- Status of the Ecodesign 2019/424 revision (a review was due; any coverage of accelerators or AI servers): not found.
- Whether ETSI EN 303 470 was published in final form or revised after v1.1.0: not confirmed.
- ENERGY STAR Computer Servers (v4.0) and SPECpower_ssj2008: not fetched in this session.
- ISO/IEC 30134-4 (ITEEsv) and -5 (ITEUsv) status: see section 1 Gaps.
