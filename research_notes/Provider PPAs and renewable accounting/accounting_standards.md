# Accounting rules for renewable electricity claims in carbon footprints (Scope 2 and per-unit footprints)

Research date: 2026-12-09. "In force" means the 2015 GHG Protocol Scope 2 Guidance and the regulations listed below. "Proposed" means the GHG Protocol revision, which is not final. Primary GHG Protocol documents were read directly. The Scope 2 Guidance PDF, the October 2025 consultation PDF and the ISB minutes of 21 September 2026 were all converted to text and quoted. Where a fact comes only from a secondary source, that is flagged.

---

## 1. GHG Protocol Scope 2 Guidance (2015): dual reporting, Quality Criteria, residual mix and the emission-factor hierarchy

### Takeaway
The 2015 Scope 2 Guidance is still the rule in force (December 2026). It requires dual reporting: a location-based (LB) figure using grid-average factors and a market-based (MB) figure using contractual instruments that meet seven Quality Criteria, with a residual mix for unclaimed power. Instruments need only be matched "as close as possible" in time and sourced from the "same market", and the Guidance explicitly does not require additionality. As a result, annual, unbundled, distant RECs/GOs currently count in the MB figure.

### Cited Findings
- **Dual reporting.** "Companies shall account and report scope 2 emissions in two ways and label each result according to the method: one based on the location-based method, and one based on the market-based method." The obligation applies where a company has operations in markets that provide product, supplier-specific or other contractual instrument data. — [GHG Protocol Scope 2 Guidance (2015), §7.1](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf); see also [KPMG NZ](https://kpmg.com/nz/en/home/insights/2024/07/scope-2-emissions-are-you-dual-reporting.html)
- **Definitions.** The location-based method "reflects the average emissions intensity of grids on which energy consumption occurs". The market-based method reflects contractual instruments, which "can include energy attribute certificates (RECs, GOs, etc.), direct contracts (for both low-carbon, renewable, or fossil fuel generation), supplier-specific emission rates, and other default emission factors representing the untracked or unclaimed energy and emissions (termed the residual mix)". — [Scope 2 Guidance, Ch.1 / Box 1.1](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)
- **Scope 2 Quality Criteria (Table 7.1).** "All contractual instruments used in the market-based method for scope 2 accounting shall:
  1. Convey the direct GHG emission rate attribute associated with the unit of electricity produced.
  2. Be the only instruments that carry the GHG emission rate attribute claim associated with that quantity of electricity generation.
  3. Be tracked and redeemed, retired, or canceled by or on behalf of the reporting entity.
  4. Be issued and redeemed as close as possible to the period of energy consumption to which the instrument is applied.
  5. Be sourced from the same market in which the reporting entity's electricity-consuming operations are located and to which the instrument is applied."

  Criterion 6 covers utility-specific factors, which must be "calculated based on delivered electricity… Electricity from renewable facilities for which the attributes have been sold off… shall be characterized as having the GHG attributes of the residual mix". Criterion 7 covers direct-from-generator and on-site supply, which must "ensure all contractual instruments conveying emissions claims be transferred to the reporting entity only". — [Scope 2 Guidance, Table 7.1](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)
- **"Market" boundary under Criterion 5 is loose.** "The market for purchasing and selling electricity is typically a regional transmission organization, power pool, or balancing area… markets for unbundled certificates have often been less constrained than those for electricity itself. This larger market boundary for certificate use promotes broader areas of consumer choice." Companies "should follow" the boundaries set by certificate issuing bodies. — [Scope 2 Guidance, §7.5 Criteria 5](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)
- **No additionality.** "This guidance does not require that contractual instruments claimed in the market-based method fulfil criteria such as offset 'additionality' or prove the overall market impact of individual purchases". The Guidance itself acknowledges that one paper suggests "the voluntary REC market in the U.S.… has not itself driven new renewable energy projects". Instruments also need not be independent of subsidies or supplier quotas. — [Scope 2 Guidance, §11.3 and §8.2](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)
- **Market-based hierarchy (Table 6.3, highest to lowest precision):**
  1. Energy attribute certificates (RECs, GOs, UK REGOs/generator declarations, PPAs that convey RECs/GOs).
  2. Contracts for electricity such as PPAs where certificates do not exist.
  3. Supplier/utility emission rates, including green tariffs.
  4. Residual mix (subnational or national), which "factors out voluntary purchases".
  5. Other grid-average factors (eGRID, Defra, IEA).

  "Where contractual instruments do not meet the Scope 2 Quality Criteria… and no other market-based method data are available, the location-based data should be used." — [Scope 2 Guidance, Table 6.3 and §6](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)
- **Location-based hierarchy (Table 6.2).** Regional or subnational grid-distribution factors that "should reflect net physical energy imports/exports" (e.g., eGRID, Defra) rank first. National production factors (e.g., IEA) follow, with "no adjustment for physical energy imports or exports". — [Scope 2 Guidance, Table 6.2](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)
- **Avoided emissions are kept out of the inventory.** The Guidance "does not support an 'avoided emissions'" deduction from scope 2. Avoided-emissions estimates are optional and reported separately (§6.9). — [Scope 2 Guidance](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)

### Inferences
- Under the current rules, a provider's corporate MB Scope 2 may legitimately be near zero on annual, unbundled REC/GO purchases from anywhere in the same "market". In North America and Europe these markets are very broad. A near-zero MB figure therefore says nothing about the physical grid mix serving a given inference request.
- The rules are written for corporate inventories. Nothing in the Scope 2 Guidance lets a third party, such as a token-level estimator, apply a provider's certificates to its own estimate. The MB method attaches certificates to the entity that retired them (Criteria 2, 3 and 7).

### Gaps
- I did not verify the exact list of market boundaries in the Guidance's annex, such as the US plus Canada treated as one market or Europe as the AIB/EECS area. These are widely stated in secondary material but I did not extract them here.

---

## 2. The GHG Protocol Scope 2 revision: consultation, ISB direction, AMI and timeline (as of 2026-12-09)

### Takeaway
The Scope 2 revision has not been finalised and nothing in it is in force. The 2025–26 consultation proposed hourly matching (QC4), deliverability within market boundaries (QC5), a revised residual mix, a Standard Supply Service pro-rata rule, exemption thresholds and a legacy clause. Incrementality was not one of the consulted inventory requirements; it was handled on the AMI/consequential side. Feedback was split. In July–September 2026 the ISB moved toward two market-based methods:
- **Method 1:** hourly matching, deliverability and incrementality, described as the "preferred long-term direction".
- **Method 2:** the 2015 rules, allowed only until a cut-off date that has not been set.

A consolidated consultation is slated for Q2 2027 and the joint GHG Protocol–ISO Corporate Standard for Q4 2028. No effective dates exist yet.

### Cited Findings
- **Consultation dates and scope.** The public consultation ran 20 October 2025 to 31 January 2026. — [GHG Protocol blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status); [ESG News, 26 Oct 2026](https://esgnews.com/ghg-protocol-scope-2-market-based-methods/). An EY summary cites a 19 December 2025 feedback deadline, which conflicts with the 31 January 2026 close given by the GHG Protocol's own blog. — [EY](https://www.ey.com/en_pl/technical/ifrs-technical-resources/ghg-protocol-consults-on-amendments-to-scope-2-guidance)
- **Proposed market-based changes** (consultation document, §5.1), quoted:
  1. "Update the Scope 2 Quality Criteria 4 to require that all contractual instruments used in the market-based method be issued and redeemed for the same hour as the energy consumption to which the instrument is applied, except in certain cases of exemption."
  2. "Update Scope 2 Quality Criteria 5 to require that all contractual instruments… be sourced from the same market boundary in which the reporting entity's electricity-consuming operations are located… or otherwise meet criteria deemed to demonstrate deliverability".
  3. A new Standard Supply Service (SSS) rule: an entity "shall not claim more than its pro-rata share of SSS".
  4. A new residual mix definition reflecting intensity "within the relevant market boundary and time interval, that is not claimed through contractual instruments, including voluntary purchases or Standard Supply Service allocations".
  5. Fossil-based emission factors "where no residual mix emission factor is available".
  6. Feasibility measures: "load profiles, exemption thresholds, phased implementation and a legacy clause".

  — [GHG Protocol Scope 2 Public Consultation (Oct 2025)](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)
- **Hourly matching details.** The requirement "would apply only to contractual instruments not to totals reported using residual mix or other default factors". Load profiles, including a "flat-average option… universally available", may approximate hourly data. Proposed revised Criterion 4: "All contractual instruments… shall be issued and redeemed for the same hour as the energy consumption to which the instrument is applied." — [Consultation §5.1.1](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)
- **Exemption threshold options.** Companies under [X] GWh/yr per deliverable market boundary could be exempt; the consultation offered 5, 10 or 50 GWh as candidate values. Small and medium companies (using the SBTi draft categorisation) were a second option. The exemption covers hourly matching only: "organizations would still need to meet the deliverability rule". — [Consultation §6](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)
- **Legacy clause.** It could "allow organizations to count, within scope 2 market-based accounting, contractual instruments… from existing arrangements even when those instruments do not meet the proposed hourly matching and deliverability requirements." — [Consultation §7](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)
- **Proposed location-based changes:**
  - A new hierarchy that prioritises "the most precise location information (i.e., spatial boundary) first, followed by the most precise time matching". For example, a local annual factor beats a national hourly one.
  - Consumption-based factors (adjusted for imports/exports) are prioritised over production-based ones.
  - A "Requirement to use the most precise location-based emission factor accessible", where "accessible" means "publicly available, free to use, and from a credible source".
  - Load profiles can be used to reach hourly granularity.

  The consultation anticipated publication of the revised standard in "late 2027", with staged effective dates. That timeline has since been superseded (see below). — [Consultation §4.1](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)
- **Consequential/AMI split.** A separate consultation, "Consequential Electricity-Sector Emissions Impacts", covered "avoided-emissions methods that estimate the system-wide effects of clean-energy procurement… outside corporate inventories". Scope 2 and AMI effective dates "are intended to be coordinated". — [Consultation, intro](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf). The ISB had decided in 2025 "not to advance the Scope 2 subgroup's Marginal Impact Method to consultation" and directed cross-sector consequential methods to the AMI TWG. — [ISB minutes, 21 Sep 2026](https://ghgprotocol.org/sites/default/files/2026-11/ISB-Meeting24-Minutes-Day1-20260921.pdf)
- **Feedback split into two "theories of change".**
  - Theory 1: accounting for clean electricity "matched hourly, delivered on the same grid" makes corporate demand more likely to support new clean power.
  - Theory 2: annual matching and broad boundaries "minimizes barriers to market participation and supports a large, active market" for EACs.

  — [GHG Protocol blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status). The official blog gives no support percentages. Secondary sources report weak support for hourly matching: about 70% of 909 respondents gave little or no support in one analysis, and about 22% average support in another. These figures are unverified against a primary source. — [search summary of onestopesg / greenote](https://onestopesg.com/esg-resources/article/ghg-protocol-scope-2-revision)
- **ISB direction:**
  - April 2026: initial two-method direction.
  - July 2026: pulse check showing "majority support for the idea of developing two market-based methods with differentiated requirements and claims".
  - September 2026, proposed direction: Method 2 "may" be used until a TBD date, Method 1 "should" be used, and companies must disclose which method they use. After that date "companies shall report using Method 1 if data that meets the quality criteria is available." The shall/should/may wording is still to be determined.

  — [GHG Protocol blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status)
- **ISB minutes, 21 September 2026:**
  - "Members agreed that a market-based method incorporating hourly matching, deliverability and incrementality represented the preferred long-term direction for scope 2 market-based reporting."
  - Members also stressed "a transition approach that would allow continued use of the 2015 Scope 2 Guidance market-based method for a period of time".
  - They said reporting under a future MB method "should not be required if data meeting applicable quality criteria is unavailable".
  - Procurement not meeting future MB requirements could go in "the GHG impact statement (using consequential methods) or key indicators (using non-GHG metrics)".
  - "The ISB was not asked to make any decisions" on Scope 2.

  — [ISB Meeting 24 minutes, Day 1, 21 Sep 2026](https://ghgprotocol.org/sites/default/files/2026-11/ISB-Meeting24-Minutes-Day1-20260921.pdf)
- **Open issues (search summary of GHG Protocol documents).** An October 2026 pulse check showed support from all responding ISB members, though the Secretariat said a pulse check "is not a decision". The ISB meeting on TWG outcomes was moved to 15 December 2026, which is still in the future as of this note. Some ISB members argued incrementality should sit outside the inventory. — [S2 Market-Based Method Update, 6 Oct 2026](https://ghgprotocol.org/sites/default/files/2026-10/S2-Market-Based-Method-Update-20261006.pdf); [S2 TWG minutes, 6 Oct 2026](https://ghgprotocol.org/sites/default/files/2026-10/S2-Meeting23-Minutes-20261006.pdf) (these two were summarised by the search tool, not read in full)
- **AMI multi-statement framework.** The proposal adds three statements beyond the physical inventory: a "Market-based GHG Inventory Statement, a GHG Impact Statement, and a Non-GHG Indicators Statement". The AMI RFI "illustrated strong support". — [GHG Protocol blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status). The AMI RFI drew more than 400 responses. AMI draft standard text is due for ISB approval at the end of January 2027. — [ISB minutes, 21 Sep 2026](https://ghgprotocol.org/sites/default/files/2026-11/ISB-Meeting24-Minutes-Day1-20260921.pdf)
- **Timeline.** The consolidated public consultation covering Scopes 1, 2 and 3 and AMI is "slated for Q2 2027". The joint GHG Protocol–ISO Corporate Standard is "slated for publication in Q4 2028". The cut-off dates for Method 1 and Method 2 are "to-be-determined". — [GHG Protocol blog, 16 Oct 2026](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status); [ISB minutes](https://ghgprotocol.org/sites/default/files/2026-11/ISB-Meeting24-Minutes-Day1-20260921.pdf)

### Inferences
- The direction of travel is clear: a future "Method 1" MB figure will only credit hourly, deliverable and probably incremental clean power. Annual unbundled RECs are likely to be pushed into a separate GHG impact statement or non-GHG indicators. A token-level estimator that discounts annual RECs is therefore consistent with where the standard is heading, not just with the SCI.
- The earliest plausible effective date for any new requirement falls after the Q4 2028 publication, with phase-ins on top. For the next several reporting years, providers' published MB numbers will keep following the 2015 rules.

### Gaps
- I did not read primary consultation-results statistics (respondent counts and support levels). The secondary figures (909 respondents, about 70% little or no support; about 22% average support) are unverified.
- The outcome of the 15 December 2026 ISB meeting is unknown; it has not yet happened.
- The specific incrementality window (plant age in years) and market-boundary definitions for Method 1 have not been set.

---

## 3. Product-level standards: GHG Protocol Product Standard, ISO 14067, PAS 2050, SCI (ISO/IEC 21031) and GSF

### Takeaway
Product and LCA standards (ISO 14067, the GHG Protocol Product Standard, PAS 2050) generally let a product footprint use supplier-specific or contractual electricity data, such as GOs, RECs or PPAs, if double-counting criteria similar to the Scope 2 Quality Criteria are met. Offsets are always excluded. The Software Carbon Intensity (SCI) spec is the exception: it excludes all market-based measures (RECs, PPAs, offsets) from both the operational carbon intensity term I and the embodied term M, and requires grid average or marginal intensity. For a per-token software metric, SCI is the most directly relevant standard, and it forbids crediting provider PPAs or RECs.

### Cited Findings
- **SCI (Green Software Foundation).**
  - Market-based measures are defined as "financial instruments designed to neutralize or offset carbon emissions", and the list includes RECs and PPAs.
  - "Only actions that eliminate emissions reduce an SCI score."
  - On I: "the short run marginal, long run marginal, or average emissions grid intensity of that grid shall be used". The location-based view "excludes market-based measures and is distinct from 100% renewable energy claims".
  - On M: "M shall not include any market-based measures."

  — [SCI Specification, sci.greensoftware.foundation](https://sci.greensoftware.foundation/)
- **ISO 14067:2018.**
  - Electricity is handled in §6.4.9.4, with subclauses for internally generated electricity, electricity from a directly connected supplier, and electricity from the grid (§6.4.9.4.4).
  - For grid electricity, supplier-specific contractual instruments (GOs, RECs, green certificates) are to be used when they meet criteria. A review summarises these as attribute conveyance, tracking/cancellation on behalf of the reporting entity, issuance and cancellation "as close as possible to the time of electricity consumption", the same market, and no double counting. Otherwise a residual or grid mix is used.
  - "Offsetting shall not be included in the CFP result."

  — [ISO 14067:2018 text (copy hosted at ditan.com)](https://www.ditan.com/static/upload/file/20240522/1716345585128585.pdf); [Carbon Management review (T&F)](https://www.tandfonline.com/doi/pdf/10.1080/17583004.2025.2490562@10.1080/tfocoll.2025.0.issue-GHGprotocolrevisionprocess). The secondary source and the standard text conflict on subclause numbering, so treat the numbers as approximate.
- **Using GOs to reduce a product carbon footprint** under ISO 14067 is documented in the literature as a case study. — [Andrzejewski & Dunal, case study (Semantic Scholar)](https://www.semanticscholar.org/paper/Using-guarantees-of-origin-for-electricity-from-as-Andrzejewski-Dunal/26668ccc153ecb0c0ae662a06ac17dd499db3d25)
- **Industry PCF practice.** Chemical-sector PCF guidance ties product footprints to Scope 2 contractual instruments, as discussed in GPCA's July 2026 piece. — [GPCA, 28 Jul 2026](https://gpcachem.org/2026/07/28/emissions-disclosures-taking-control-of-scope-2-for-product-carbon-footprints/)
- **New GHG Protocol/ISO PCF standard in development.** A joint ISO–GHG Protocol Product Carbon Footprint standard is being drafted. About 1,800 comments were received on the working draft in 2026, and the Joint Working Group met in July 2026 with more meetings planned. — [ISB minutes, 21 Sep 2026](https://ghgprotocol.org/sites/default/files/2026-11/ISB-Meeting24-Minutes-Day1-20260921.pdf)

### Inferences
- Under ISO 14067 or the GHG Protocol Product Standard, a provider could compute a per-token footprint using its own retired GOs, RECs or PPAs. A third party cannot, because it holds no retired instruments, so double-counting rules bar transferring the claim.
- Under SCI, which is the only software-specific, ISO-standardised per-functional-unit metric, a per-token estimate must use location-based (average or marginal) grid intensity. Provider PPA or REC claims cannot lower the SCI score. This is the most defensible primary basis for a third-party per-token estimator. Market-based numbers can be shown only as a separately labelled "provider-claimed" figure.
- The forthcoming GHG Protocol/ISO PCF standard could change product-level electricity rules in line with the Scope 2 revision, but it has not been published.

### Gaps
- **ISO/IEC 21031:2024.** I could not confirm from a fetched source in this session that SCI was published as ISO/IEC 21031:2024. The GSF page fetched did not mention it. This is widely reported, but I have not re-verified the publication date or edition.
- **GHG Protocol Product Standard (2011).** I did not retrieve the exact text on electricity and contractual instruments. My understanding is that it allows supplier-specific electricity data subject to no double counting, and its later guidance points to the Scope 2 Guidance, but this is unverified here.
- **PAS 2050:2011.** I did not retrieve its renewable-electricity provision. My recollection is that it only allows a renewable claim if the electricity is not counted in the grid average used by others, with grid average as the default; this is unverified.
- **GSF positions beyond the SCI spec,** such as the SCI for AI work and any statements on 24/7 CFE, were not retrieved.

---

## 4. Regulatory context

### Takeaway
Most disclosure regimes require or prefer the location-based Scope 2 figure and treat market-based as additional:
- ESRS E1 requires both figures.
- IFRS S2 (as amended in December 2025) requires location-based plus information on contractual instruments, with market-based optional.
- Australia's ASRS follows IFRS S2, while NGER/Climate Active offer a market-based method with a high residual mix factor.

EU data-centre rules (EED delegated regulation 2024/1364) and Germany's EnEfG measure "renewable share" largely through annual Guarantees of Origin. A high reported renewable share for an EU data centre does not mean low location-based emissions.

### Cited Findings
- **IFRS S2 / ISSB.**
  - Amendments to Greenhouse Gas Emissions Disclosures were issued in December 2025 (11 December per one secondary source) and take effect from 1 January 2027, with early application permitted.
  - IFRS S2 requires location-based Scope 2 plus information on contractual instruments where they inform users' understanding. Market-based disclosure is optional.
  - I found no source saying the December 2025 amendments changed this Scope 2 requirement.

  — [IFRS – Amendments to IFRS S2 (project page)](https://www.ifrs.org/projects/completed-projects/2025/amendments-to-disclosure-of-greenhouse-gas-emissions-s2/); [UK SRS summary](https://uksrs.org.uk/ifrs-s2-cross-industry-metrics)
- **Australia (AASB S2 / NGER).**
  - The AASB staff paper notes that "IFRS S2 does not require an entity to measure its absolute gross Scope 2 GHG emissions using a market-based approach". — [AASB staff paper](https://aasb.gov.au/media/m0encb4y/05-7_sp_marketbasedscope2_m204_pp.pdf)
  - The Clean Energy Regulator's voluntary market-based Scope 2 guideline gives the residual mix factor for 2025–26 as 0.81 kg CO2-e/kWh. — [CER, Voluntary market-based scope 2 emissions guideline](https://cer.gov.au/document/voluntary-market-based-scope-2-emissions-guideline)
  - Each voluntarily surrendered LGC zero-rates 1 MWh. — [Carbonly (secondary)](https://carbonly.ai/blog/renewable-energy-certificates-lgcs-carbon-accounting)
- **California SB 253.** CARB's Initial Regulation took effect on 12 October 2026 and confirmed 10 November 2026 as the first-year deadline for Scope 1 and Scope 2 reporting. Scope 3 reporting starts in 2027. Litigation was pending, per secondary sources. — [Sullivan & Cromwell, Oct 2026](https://www.sullcrom.com/insights/memo/2026/October/CARB-Initial-Regulation-Confirms-November-10-Reporting-Deadline); [Vinson & Elkins](https://www.velaw.com/insights/oal-approves-carbs-initial-regulation-locking-in-november-10-2026-sb-253-reporting-deadline/). SB 253 references the GHG Protocol, but I did not verify whether it requires LB, MB or both.
- **EU EED data-centre reporting (Delegated Regulation (EU) 2024/1364).**
  - This is the first phase of an EU data-centre rating scheme. Its KPIs include renewable energy use, energy, water and waste heat.
  - Operators with installed IT power of at least 500 kW report annually to the European database.
  - A 2026 Commission draft would amend the regulation, including a water-efficiency label.

  — [European Commission, Energy performance of data centres](https://energy.ec.europa.eu/topics/energy-efficiency/energy-efficiency-targets-directive-and-rules/energy-efficiency-directive/energy-performance-data-centres_en); [Gov.ie](https://www.gov.ie/ga/an-roinn-aer%C3%A1ide-fuinnimh-agus-comhshaoil/foilseachain/data-centre-energy-and-sustainability-performance-reporting-obligations); [EUR-Lex 2024/1364](https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj/eng)
  - In the reported data, the renewable energy factor (REF) was very high, with even small providers reporting at least 85%. "Nearly three quarters" of renewable claims rest on annual Guarantees of Origin rather than PPAs. — [Green Web Foundation analysis](https://www.thegreenwebfoundation.org/?p=10308)
- **Germany EnEfG §11(5).**
  - Data-centre operators must cover electricity consumption *bilanziell* (on a balance-sheet basis) with renewables: 50% from 1 January 2024 and 100% from 1 January 2027. In practice this is evidenced with Herkunftsnachweise (GOs). — [EnEfG §11, gesetze-im-internet.de](https://www.gesetze-im-internet.de/enefg/__11.html)
  - A draft amendment adopted by the federal cabinet on 24 June 2026 would postpone the 100% step to 1 January 2030. Bitkom says postponement is unnecessary. Whether the amendment has passed the Bundestag is unconfirmed. — [CMS](https://cms.law/en/deu/legal-updates/enefg-novelle-bringt-entlastung-fuer-rechenzentren); [Bitkom statement, Sep 2026](https://www.bitkom.org/sites/main/files/2026-09/bitkom-stellungnahme-kabinettsentwurf-energieeffizienzgesetz-enefg-novelle.pdf)
  - The Umweltbundesamt (UBA) reports that 80% of data centres in the public register cover 100% of consumption *bilanziell* with renewables. GO prices were low despite demand. — [UBA, Rechenzentrumsregister](https://www.umweltbundesamt.de/themen/rechenzentrumsregister-daten-widerlegen-hohe); [Bundestag statement, AlgorithmWatch](https://www.bundestag.de/resource/blob/1222062/Stellungnahme_Dr-_Julian_Bothe_Algorith_Watch.pdf)

### Inferences
- Regulators converge on location-based as the mandatory or comparable figure (ISSB, ASRS). Where market-based is required (ESRS), it sits alongside LB. A per-token estimator that leads with location-based numbers matches what regulators treat as comparable.
- The renewable share reported under the EED and EnEfG is a certificate-based (GO) annual metric. An estimator should not read it as a physical or hourly clean-energy fraction.

### Gaps
- **ESRS E1:** I did not retrieve text in this session. It is widely understood that ESRS E1-6 requires both location-based and market-based gross Scope 2 figures, but the 2025–26 Omnibus/"simplified ESRS" changes and current in-force status were not verified.
- **EED REF definition:** the precise text in Annex II of 2024/1364 (how REF counts GOs, PPAs, on-site generation and grid renewable share) could not be fetched because EUR-Lex returned an empty page. The reporting deadlines (15 September 2024, then 15 May annually) are also unverified.
- **UK SECR:** not researched in this session. My understanding is that it requires location-based reporting, with market-based optional, but this is unverified.
- **California SB 253:** whether CARB requires LB, MB or both was not verified.

---

## 5. Residual-mix data and typical values versus location-based

### Takeaway
Residual mixes are the "leftover" grid after certificate claims are removed, so they are systematically more carbon-intensive than location-based grid averages. Anyone who does not hold certificates, including a third party estimating someone else's usage, would in principle face the residual mix under a market-based approach, not the grid average.
- AIB's average European residual mix was about 452 gCO2/kWh for 2024, falling to about 435 for 2025.
- Australia's 2025–26 residual mix factor is 0.81 kg/kWh, against a national location-based factor of about 0.62 kg/kWh.

### Cited Findings
- **AIB European Residual Mixes.**
  - The average residual-mix CO2 intensity was about 452 gCO2/kWh for 2024, down 42 g/kWh year on year. 2024 was the sixth year of the Shifted Issuing-Based methodology. — [AIB 2024 page](https://www.aib-net.org/facts/european-residual-mix/2024); [AIB 2024 results PDF](https://www.aib-net.org/sites/default/files/assets/facts/residual-mix/2024/2024_Final%20_Residual%20mix%20calculation%20results_30052025.pdf)
  - An AIB page reports 435 gCO2/kWh on average for 2025, a fall of 17 g. One secondary source says the 2025 mixes were published on 28 May 2026; I did not verify this against the primary PDF. — [AIB European Residual Mix](https://www.aib-net.org/facts/european-residual-mix)
  - AIB notes that "almost all" EECS countries show a large difference between production mix and residual mix, because most renewable attributes are tracked explicitly. No residual mix was calculated for Austria, the Netherlands or Switzerland because they have full-disclosure regimes. — [AIB](https://www.aib-net.org/facts/european-residual-mix/2024)
- **Ireland (All-Island) 2024:** the residual emissions factor is 341 gCO2/kWh. — [CRU FMD and CO2 report 2024](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU__FMD_and_CO2_Emissions_Report_2024_Update_.pdf); [SEM Committee](https://www.semcommittee.com/files/semcommittee/2025-11/sem-fuel-mix-disclosure-and-co2-emissions-report-2024.pdf)
- **Australia.**
  - The 2025–26 residual mix factor is 0.81 kg CO2-e/kWh. — [CER](https://cer.gov.au/document/voluntary-market-based-scope-2-emissions-guideline)
  - National location-based factors for 2025 are about 0.62 kg/kWh (national), 0.64 for NSW/ACT, 0.67 for Queensland and 0.50 for WA SWIS. These come from a secondary aggregator of DCCEEW National Greenhouse Accounts Factors. — [NetNada national](https://www.netnada.com/emission-factors/australia/electricity-national); [NetNada NSW](https://www.netnada.com/emission-factors/australia/electricity-nsw-act); [NetNada RMF](https://www.netnada.com/emission-factors/australia/electricity-market-based-residual-mix)
- **The 2015 Scope 2 Guidance's own definition:** a residual mix "uses energy production data and factors out voluntary purchases". — [Scope 2 Guidance, Table 6.3](https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf)

### Inferences
- In Australia, the residual mix factor is about 30% above the national location-based average (0.81 vs about 0.62). In Europe the gap is often much larger for countries with high certificate exports, such as Nordic countries and France, though I did not retrieve country-level pairs.
- For a third-party estimator without access to provider certificates, a market-based framing would mean applying the residual mix, which gives higher grams per token than location-based. Location-based is therefore not a "pessimistic" choice relative to a correct market-based treatment for non-holders.

### Gaps
- **Green-e US residual mix:** no current figures retrieved (Green-e publishes annual residual mix by NERC/eGRID region).
- **Country-level AIB pairs** (production mix vs residual mix, e.g., Germany, Norway, France, Ireland, Netherlands) were not extracted. The AIB 2024 PDF holds them.

---

## 6. 24/7 CFE and hourly matching methodology, and evidence on the impact of annual RECs

### Takeaway
Peer-reviewed evidence finds that annual, unbundled REC purchases have little effect on emissions and inflate reported corporate reductions. Bjørn et al. (2022) found that two-thirds of a 31% reported reduction across 115 companies came from RECs, leaving about 10% real reduction. System modelling from Princeton ZERO Lab (Xu et al.) and TU Berlin (Riepin & Brown) finds that hourly-matched procurement of new, local clean power produces real system-level reductions. WattTime and others argue that hourly matching without additionality has little effect, and a published response disputes the strength of the Langer et al. review conclusions.

### Cited Findings
- **Bjørn, Lloyd, Brander & Matthews (2022)**, "Renewable energy certificates threaten the integrity of corporate science-based targets", *Nature Climate Change* 12(6):
  - Prior analyses suggest REC purchases are "unlikely to lead to additional renewable energy production".
  - In 115 companies with science-based targets, reported 2015–2019 emissions fell 31%, but about two-thirds of that came from RECs. Excluding RECs, the real reduction is about 10%.
  - The authors recommend that companies report only real reductions, by removing RECs or adding an additionality test.

  — [Nature Climate Change](https://www.nature.com/articles/s41558-022-01379-5); [University of Edinburgh news](https://www.ed.ac.uk/news/2022/firms-inflate-green-energy-claims-study-finds); [EurekAlert](https://www.eurekalert.org/news-releases/955996)
- **Langer, Brander, Lloyd, Keles, Matthews & Bjørn (review, Journal of Cleaner Production, 2024).** Annual matching of certificates does not significantly reduce emissions. Hourly matching through new, local renewable PPAs does. — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0959652624032402?via=ihub); [SSRN](https://dx.doi.org/10.2139/ssrn.4636218). A published response argues the conclusions depend on modelling assumptions and that annual matching can reduce emissions under some conditions. — [Response, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0959652625016038)
- **Temporal matching as an accounting principle (Nature Communications, 2025).** This paper cites Xu et al. (Princeton ZERO Lab) and Riepin & Brown (TU Berlin) for system-level benefits of hourly matching, including "greater CO2 reductions and more diversified clean energy deployment". — [Nature Communications](https://www.nature.com/articles/s41467-025-65125-z); [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12537979/)
- **Riepin & Brown (2024)**, "On the means, costs, and system-level impacts of 24/7 carbon-free energy procurement", *Energy Strategy Reviews* 54, 101488, https://doi.org/10.1016/j.esr.2024.101488. Read from the preprint [arXiv:2403.07876v1](https://arxiv.org/abs/2403.07876) (Dec 2023), 11 Dec 2026; the published version may differ.
  - Setup: PyPSA-Eur model of the European grid (37 bidding zones), 2025 and 2030. Buyers make up 10% of commercial and industrial demand in Ireland, Denmark (DK1), Germany or Poland. Contracted generators **must be new and in the same bidding zone**. Three technology sets: wind/solar/batteries; plus long-duration storage; plus clean firm power. Flat baseload demand, a single weather year (2013), perfect foresight, electricity sector only.
  - Buyer's emissions, Ireland 2025: grid only 177 g/kWh; **annual 100% renewable matching 60 g/kWh**; 100% hourly CFE 0 (s. 3.1).
  - System emissions: annual matching with new local PPAs *does* cut system emissions, but "24/7 CFE attains superior emissions reductions when the CFE target surpasses 85%" (s. 3.1). Ireland 2030: hourly up to 0.4 MtCO₂/a vs 0.2 for annual (s. 3.4). Across zones the cut at 100% CFE ranges from **571.6 kgCO₂/a per MWh of participating demand (Poland 2025) to 3.7 (Denmark 2030)** (s. 3.5). The absolute effect shrinks as grids get cleaner, but grows relative to annual matching.
  - Cost: 90–95% CFE has "only a small cost premium" over annual matching. **98% costs 54% more**, and "the last 2% of hourly matching more than doubles the costs". 100% CFE costs 42% more with long-duration storage and 15% more with clean firm power (s. 3.1–3.2).
  - The paper does **not** say annual matching does nothing. The "zero or near-zero long-run impact" quote in its discussion is about *emissions* matching, citing Xu et al. Its annual-matching case is additional and local, so it does not test unbundled RECs.
  - Ireland 2025 grid intensity is 177 g/kWh in s. 3.1 but 240 g/kWh in s. 3.4 (240 is the Germany figure in s. 3.3), so the preprint seems internally inconsistent.
- **WattTime:** "Hourly matching without additionality has little to no impact on emissions reductions". Without a new-build requirement, hourly matching showed no emissions benefit up to 90% matching. — [WattTime](https://watttime.org/news-and-insights/hourly-matching-without-additionality-has-little-to-no-impact-on-emissions-reductions/); [WattTime meta-study synthesis (Dec 2025)](https://watttime.org/wp-content/uploads/2025/12/Impact-Metastudy-Synthesis-2.pdf). WattTime is a marginal-emissions data vendor with a stake in consequential/impact accounting.
- **Zero Carbon Analytics** argues hourly matching of scope 2 can further incentivise decarbonisation. — [Zero Carbon Analytics](https://zerocarbon-analytics.org/policy/hourly-matching-of-scope-2-emissions-can-further-incentivise-decarbonisation/)

### Inferences
- The research and the GHG Protocol's Method 1 direction agree that only hourly, deliverable and incremental clean electricity plausibly reduces physical emissions attributable to a load. An estimator that credits provider annual REC/GO claims would overstate cleanliness. Crediting hourly-matched CFE percentages, such as Google's per-region CFE%, for the region and time where inference runs is more defensible. It still does not fit SCI and still depends on provider disclosures.

### Gaps
- **Primary Princeton ZERO Lab paper** (Xu, Jenkins et al., Joule 2024) was not retrieved. Riepin & Brown 2024 has now been read (see Cited Findings).
- **Google CFE score definition** was not retrieved this session. My understanding is that it is the hourly share of consumption matched by carbon-free generation on the same grid, counting both grid CFE and contracted CFE, aggregated annually per grid region; this is unverified.
- **EnergyTag Granular Certificate Scheme Standard** details (hourly-or-finer issuance, versions, adoption) were not retrieved.
