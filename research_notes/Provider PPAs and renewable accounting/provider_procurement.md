# Provider PPAs and renewable accounting: how AI inference providers and host clouds buy and claim renewable electricity

Research date: 2026-12-09. Each figure is tagged with its data year and report edition. Search budget was limited to about 18 tool calls, so some primary PDFs (Amazon 2025 report, Microsoft 2026 fact sheet, Meta 2025 data index) were seen only through search snippets or secondary coverage. Those cases are flagged.

## Summary table (per provider)

| Provider | Instruments | Matching | Scope 2 MB vs LB (latest year) | CFE% by region | Regions covered | Usable as provider-specific MB factor? | Source |
|---|---|---|---|---|---|---|---|
| Google / Alphabet (GCP, Gemini, DeepMind) | PPAs (12+ GW "net-new" signed in 2025); stopped buying unbundled RECs several years ago; Scope 3 uses some EACs | **Hourly (24/7 CFE)** goal for 2030; also claims 100% annual renewable | **FY2025: MB 2,815,000 tCO2e; LB 15,148,700 tCO2e** (LB is about 5.4x MB). Annual "electricity procured from renewable sources" = 100% | **Yes.** Global hourly CFE was 66% (2024) and about 65% (2025). Per-region CFE plus grid gCO2/kWh are in a public CSV (2025 data) | Global, about 46 GCP regions incl. Sydney and Melbourne | **Yes, best candidate.** Per-region hourly CFE% x grid intensity gives a defensible residual factor | [Assurance letter FY2025](https://sustainability.google/files/6b09a7cbecbf228f4d30ad089301578eb599425e/alphabet-fy2025-environmental-indicators-assurance-letter.pdf); [region-carbon-info](https://github.com/GoogleCloudPlatform/region-carbon-info); [ESG Dive](https://esgdive.com/news/googles-emissions-continue-to-climb-due-to-ai-buildout/824373) |
| Microsoft / Azure (host for OpenAI) | PPAs (up to 40 GW contracted across 26 countries); **stopped buying non-additional unbundled RECs** in FY25 | Annual 100% match claimed; "100/100/0" hourly goal for 2030 (no hourly % found) | **FY2025: MB about 2.71M tCO2e; LB about 12.03M tCO2e.** FY2024: MB 259,090 and LB 9,955,368 (LB about 38x MB) | No per-region CFE% found | Global; first per-location electricity data published with the 2025 report | Partly. The FY25 MB factor is now more meaningful because unbundled RECs are gone, but there is no per-region breakdown | [2025 fact sheet](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2025-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf); [2026 fact sheet](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf); [ESG Dive](https://www.esgdive.com/news/microsofts-data-center-expansion-drove-25-emissions-spike-2025-environmental-sustainability-report/825082/) |
| Amazon / AWS (Bedrock; Anthropic host) | PPAs (712+ CFE projects, 42 GW, 30 countries); **heavy unbundled REC use** (52% of renewables in 2022 per Bloomberg; 68% per AECJ) | **Annual** 100% match claimed for 2023, 2024 and 2025 | 2025 Scope 2 up about 34% YoY, 5% of total 80.9 MtCO2e (tonnage not verified). **2023: MB 2.79 Mt vs LB 15.67 Mt** (LB about 5.6x) | None from Amazon. AECJ estimates 22% from local grid renewables at US data centres | Global | **No** at region level. The CCFT has shown LBM alongside MBM since June 2025; the CCFT was deprecated 30 June 2026 in favour of a new AWS Sustainability service | [ESG Dive](https://www.esgdive.com/news/amazon-2025-emissions-jump-as-ai-brings-momentum-and-complexity-report/825667/); [Amazon carbon methodology](https://sustainability.aboutamazon.com/carbon-methodology); [AWS what's new](https://aws.amazon.com/about-aws/whats-new/2025/06/customer-carbon-footprint-tool-location-based-emissions) |
| Meta (Llama; own DCs) | PPAs (30+ GW contracted; 10+ GW signed in 2025 incl. solar, nuclear, geothermal) plus EACs | **Annual** 100% match since 2020 | **2025 MB Scope 2: 10,861 tCO2e** (2024: 7,876). LB Scope 2 reported in secondary coverage as about 7.84 Mt (unverified). Total footprint: LB about 21.7 Mt vs MB about 11.8 Mt | No | US plus 7 countries | No. The MB figure is near-zero and driven by certificates | [ESG Dive](https://www.esgdive.com/news/meta-rethinks-2030-net-zero-goal-as-data-center-carbon-footprint-climbs/876305/); [Meta data index](https://sustainability.atmeta.com/asset/2025-environmental-data-index) |
| Oracle OCI | Renewable procurement (instrument mix not found) | Annual. 100% claim for public cloud; 100% clean for AI clusters targeted by 2035 | FY2025 global MB Scope 2 about 237,251 tCO2e (one datasheet version; LB not found globally). UK FY25: LB 35,885 vs MB 4,349 | No. OCI renewable coverage reported as 86%, 88% or 92% depending on document | Global | No (inconsistent figures) | [Oracle social impact datasheet](https://oracle.com/a/ocom/docs/social-impact-datasheet.pdf); [UK CRP 2025](https://www.oracle.com/uk/a/ocom/docs/uk-carbon-reduction-plan-2025.pdf); [Oracle blog](https://blogs.oracle.com/sustainability/oracles-sustainability-journey-celebrating-our-progress-and-charting-the-course-for-responsible-growth) |
| OpenAI | None disclosed; relies on Azure, Oracle/Stargate and other partners | n/a | No GHG inventory published (as of Aug 2026) | No | n/a | No. Use the host cloud's factor | [Fortune, Aug 2026](https://fortune.com/2026/08/12/ai-giants-are-quiet-on-climate-in-sign-of-post-esg-wall-street/) |
| Anthropic | None disclosed; working with Watershed; member of Frontier (carbon removal) | n/a | No GHG inventory published (as of Aug 2026) | No | n/a | No. Use host factors (AWS, GCP, SpaceX/xAI compute) | [Fortune, Aug 2026](https://fortune.com/2026/08/12/ai-giants-are-quiet-on-climate-in-sign-of-post-esg-wall-street/); [Fortune, May 2026](https://fortune.com/2026/05/14/anthropics-spacex-compute-deal-comes-as-ai-data-center-backlash-grows-fueled-by-both-real-grievances-and-conspiracy-theories/) |
| Mistral | No PPA/REC disclosure found; published a model LCA (July 2025) | n/a | No Scope 2 split found | No | France/EU | No (a per-query LCA exists instead: 1.14 gCO2e per 400-token reply) | [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai) |
| xAI / SpaceXAI (Grok, Colossus) | **On-site gas turbines**; no renewable procurement disclosed | n/a | None. The S-1 does not address emissions | No | Memphis, TN and Southaven, MS | No. Treat as gas-fired or local grid | [Fortune](https://fortune.com/2026/08/12/ai-giants-are-quiet-on-climate-in-sign-of-post-esg-wall-street/); [TechCrunch](https://techcrunch.com/2025/07/03/xai-gets-permits-for-15-natural-gas-generators-at-memphis-data-center); [SELC](https://www.selc.org/press-releases/mississippi-regulators-rubber-stamp-air-permit-for-xai-power-plant-ignoring-overwhelming-public-pushback/) |
| Nebius | Renewables in Iceland, France and UK (100%); Finland moving from 95% low-carbon to 100% renewable | Annual (implied) | **2025 MB Scope 1+2: 65,001 tCO2e** (2024: 2,036) | Per-site renewable % (above) | Finland, France, Iceland, UK, US | Possibly, per site | [Nebius newsroom](https://nebius.com/newsroom/nebius-publishes-2025-sustainability-report-outlining-blueprint-for-scaling-responsibly); [DCD](https://datacenterdynamics.com/en/news/nebius-reports-32x-emissions-jump-in-a-year-on-back-of-data-center-growth/) |
| Crusoe | VPPAs, EACs, and direct renewable supply (Iceland, Norway) | Annual 100% match claimed for Crusoe Cloud | Not found in this pass | Per-site (Iceland, Norway direct) | US, Iceland, Norway | No (annual, EAC-based) | [Crusoe 2025 Impact Report](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report) |
| CoreWeave | Uses the vague term "non-emitting"; no PPA details found | Unknown | Not found | No | US, EU | No | [Computing, 2026](https://www.computing.co.uk/research/2026/sustainability-mirage-heart-of-neocloud) |
| Lambda, Together AI, Fireworks, DeepInfra, Groq, Cerebras, SambaNova, Novita, Hyperbolic | **No sustainability report, PPA or REC disclosure found** | n/a | n/a | n/a | n/a | No. Fall back to the location-based grid factor for the host region or colo | [Search results; see Gaps] |

## Hyperscalers: procurement instruments, matching and latest Scope 2 figures

### Takeaway
Google is the only hyperscaler that publishes hourly CFE by region (66% global in 2024, about 65% in 2025) and has stopped buying unbundled RECs. Microsoft dropped unbundled RECs in FY25, so its market-based Scope 2 rose about tenfold to about 2.7 Mt. Amazon and Meta still claim annual 100% matching with large certificate components. Location-based Scope 2 is 4x to more than 700x the market-based figure, depending on the company.

### Cited Findings
- **Google FY2025 (calendar 2025, 2026 report):** Scope 2 location-based 15,148,700 tCO2e; Scope 2 market-based 2,815,000 tCO2e. "Electricity procured from renewable sources" is 100%, calculated **annually** as contractual instruments plus on-site generation plus grid renewables, divided by consumption. The market-based method "incorporates Alphabet's procurement choices, primarily renewable energy purchases via contractual instruments." — [Alphabet FY2025 assurance letter](https://sustainability.google/files/6b09a7cbecbf228f4d30ad089301578eb599425e/alphabet-fy2025-environmental-indicators-assurance-letter.pdf)
- Google's hourly CFE rose from 64% to 66% in 2024 (2025 report). Nine grid regions exceeded 80% CFE. — [Google blog 2025](https://blog.google/outreach-initiatives/sustainability/environmental-report-2025/); [eWeek](https://www.eweek.com/news/google-environmental-report-emissions-ai-clean-energy/)
- Google 2025: CFE about 65% (from 66%). Scope 2 down 3% while electricity use rose 37%. 12+ GW of "net-new" clean energy signed in 2025. No carbon credits in the inventory since a 2023 methodology change. Scope 3 uses EACs for part of supply-chain electricity. — [ESG Dive](https://esgdive.com/news/googles-emissions-continue-to-climb-due-to-ai-buildout/824373); [Google 2026 report blog](https://blog.google/company-news/outreach-and-initiatives/sustainability/2026-environmental-report/)
- One GreenTech Lead article states 64% for 2025, which conflicts with the 65% above. — [GreenTech Lead](https://greentechlead.com/uncategorized/google-2025-environmental-report-ai-driven-growth-raises-emissions-as-company-accelerates-clean-energy-and-net-zero-strategy-52687)
- Google "phased out its use of unbundled RECs several years ago". — [Trellis on state AG letters](https://trellis.net/article/state-ags-challenge-amazon-google-meta-microsoft-renewable-claims)
- **Microsoft FY2024 (2025 report):** Scope 2 location-based 9,955,368 tCO2e; market-based 259,090 tCO2e. The series FY20 to FY24 for LB is 4.33M, 5.01M, 6.38M, 8.08M, 9.96M; for MB it is 456k, 429k, 288k, 393k, 259k. — [2025 Microsoft Environmental Data Fact Sheet](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2025-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf)
- **Microsoft FY2025 (2026 report):** location-based about 12,030,556 tCO2e; market-based about 2.71M tCO2e (figures from a search snippet of the fact sheet). — [2026 Microsoft Environmental Data Fact Sheet](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf)
- Microsoft's FY25 market-based Scope 2 was "nearly 2.7 million" t, up from 258,217 t, because Microsoft stopped using "non-additional" unbundled RECs. Scope 2 rose from 2% to 13% of the total. Total emissions were 20.29 Mt (+25%). Microsoft has up to 40 GW of renewables contracted across 26 countries and still claims an annual 100% renewable match. — [ESG Dive](https://www.esgdive.com/news/microsofts-data-center-expansion-drove-25-emissions-spike-2025-environmental-sustainability-report/825082/)
- The 2025 Microsoft report said it was shifting "away from procuring non-additional environmental attribute certificates". Microsoft also disclosed electricity consumption by location for the first time in its 2025 data tables. — [Microsoft 2025 ESR](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2025-Microsoft-Environmental-Sustainability-Report.pdf)
- **Amazon 2025 (report released 1 July 2026):** claims 100% of global electricity matched with renewables for the third consecutive year. Scope 2 rose about 34% YoY. Scope 2 is 5% of total emissions of 80.9 MtCO2e (+16%). 712+ CFE projects, 42 GW, 30 countries. — [ESG Dive](https://www.esgdive.com/news/amazon-2025-emissions-jump-as-ai-brings-momentum-and-complexity-report/825667/); [Supply Chain Dive](https://supplychaindive.com/news/amazon-2025-emissions-jump-as-ai-brings-momentum-and-complexity-report/826171)
- Amazon reports Scope 2 as market-based. **2023:** market-based Scope 2 was 2.79 MtCO2e versus 15.67 MtCO2e location-based. — [Amazon carbon methodology](https://sustainability.aboutamazon.com/carbon-methodology)
- **Meta 2025 (report published 19 Nov 2026):** Scope 2 of 10,861 tCO2e (+37% from 7,876 in 2024). Meta matches 100% with clean and renewable EACs and has done so since 2020. 30+ GW contracted, including 10+ GW of PPAs signed in 2025 (solar, nuclear, geothermal). Data centres are 42% of Scope 1+2 (19,073 of 44,416 t). Meta is reconsidering its 2030 net-zero goal. — [ESG Dive](https://www.esgdive.com/news/meta-rethinks-2030-net-zero-goal-as-data-center-carbon-footprint-climbs/876305/)
- Meta's total footprint is about 21.7 Mt location-based versus about 11.8 Mt market-based for 2025. Secondary coverage gives a location-based Scope 2 of about 7.84 Mt. Meta's data index lists a 2024 MB Scope 2 of 1,358 t, which conflicts with the 7,876 t above. — [Meta 2025 data index](https://sustainability.atmeta.com/asset/2025-environmental-data-index); [ESG Today](https://www.esgtoday.com/meta-reconsiders-net-zero-goal-as-ai-buildout-drives-45-spike-in-emissions/)
- **Oracle:** says it keeps 100% carbon-free electricity for public cloud and offices, and targets 100% clean energy for AI clusters by 2035. Datasheets put OCI renewable coverage at 86%, 88% or 92% depending on version. FY2025 UK Scope 2 is LB 35,885 vs MB 4,349 tCO2e. A global FY25 MB Scope 2 of 237,251 tCO2e appears in one datasheet. — [Oracle blog](https://blogs.oracle.com/sustainability/oracles-sustainability-journey-celebrating-our-progress-and-charting-the-course-for-responsible-growth); [UK CRP 2025](https://www.oracle.com/uk/a/ocom/docs/uk-carbon-reduction-plan-2025.pdf); [datasheet](https://oracle.com/a/ocom/docs/social-impact-datasheet.pdf)

### Inferences
- Computed LB/MB ratios: Google 2025 about 5.4x; Microsoft FY24 about 38x and FY25 about 4.4x (after dropping unbundled RECs); Amazon 2023 about 5.6x; Meta 2025 about 720x if the 7.84 Mt LB figure is right (unverified); Oracle UK FY25 about 8.3x.
- Microsoft's FY25 jump shows that unbundled RECs, not PPAs, made up most of the earlier gap between MB and LB. A calculator that uses an MB factor from a REC-heavy company (Amazon, Meta) understates physical emissions much more than one using Google's or Microsoft's post-2025 MB.

### Gaps
- Amazon 2025 absolute Scope 2 (MB and LB) and the AWS-only split were not retrieved. The 2025 report PDF was not parsed.
- Microsoft's hourly CFE % toward 100/100/0 was not found. Microsoft's FY25 MB/LB came from a search snippet and should be checked against the PDF.
- Meta's 2025 LB Scope 2 is unverified, and its 2024 baseline conflicts across sources.
- Oracle's global LB Scope 2 was not found, and its datasheets are inconsistent.

## AI labs and model hosts: energy sourcing disclosures

### Takeaway
No frontier lab except Google (via Alphabet) and Meta publishes a GHG inventory or PPA/REC data. OpenAI and Anthropic had published none as of August 2026, and their compute emissions will likely be reported as Scope 3 through their hosts. xAI runs Colossus on on-site gas turbines, some of them unpermitted. Mistral published a per-query LCA but no procurement data.

### Cited Findings
- OpenAI and Anthropic have published no GHG figures, net-zero pledges or sustainability reports. Anthropic works with Watershed to meet California reporting rules and joined the Frontier carbon-removal coalition. OpenAI cites a sustainability steering committee and the Stargate Community commitment. Both are hiring ESG and energy-accounting staff. Because they rent compute (Microsoft, Amazon, SpaceX), most emissions may fall under Scope 3, whose California requirements are expected in 2027. — [Fortune, 12 Aug 2026](https://fortune.com/2026/08/12/ai-giants-are-quiet-on-climate-in-sign-of-post-esg-wall-street/)
- xAI (now part of SpaceX) runs its Colossus data centres in the Memphis area on gas turbines, some without clean-air permits. Its S-1 does not address emissions. — [Fortune](https://fortune.com/2026/08/12/ai-giants-are-quiet-on-climate-in-sign-of-post-esg-wall-street/)
- Shelby County permitted 15 turbines at Colossus 1 in July 2025. — [TechCrunch](https://techcrunch.com/2025/07/03/xai-gets-permits-for-15-natural-gas-generators-at-memphis-data-center)
- Reuters-based reporting says 59 turbines were installed for Colossus 2 without federal permits. — [The Next Web](https://thenextweb.com/news/xai-59-unpermitted-gas-turbines-memphis-southaven)
- Mississippi issued a permit for 41 turbines in Southaven in March 2026, which is being challenged. — [SELC](https://www.selc.org/press-releases/mississippi-regulators-rubber-stamp-air-permit-for-xai-power-plant-ignoring-overwhelming-public-pushback/); [Earthjustice NOI](https://earthjustice.org/document/60-day-notice-of-intent-to-sue-xai-southaven-mississippi)
- EPA closed the "temporary/off-grid turbine" permitting loophole in January 2026. — [TechSpot](https://www.techspot.com/news/110971-epa-shuts-down-xai-off-grid-turbine-loophole.html)
- Mistral's July 2025 LCA gives 1.14 gCO2e and 45 mL of water per 400-token reply. It does not disclose total energy or procurement. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- Sam Altman stated 0.34 Wh per average ChatGPT query, with no sourcing disclosure. — [Science News](https://sciencenews.org/article/ai-energy-carbon-emissions-chatgpt)
- Gemini and DeepMind are covered by Alphabet's inventory and GCP region CFE (see above). Meta's Llama is covered by Meta's inventory.

### Inferences
- For OpenAI and Anthropic, a calculator should inherit the host-cloud region factor (Azure, AWS, GCP, Oracle). There is no lab-specific MB factor to apply.
- For xAI, a gas-turbine factor (open-cycle gas is roughly 450 to 600+ gCO2/kWh; not sourced here) or the local TVA/MISO grid factor is more defensible than any renewable claim.
- A blog post claims "Anthropic's 2028 energy mix: 87% gas, 11% coal". It is unverified and not primary, so it is excluded.

### Gaps
- No primary Mistral, OpenAI or Anthropic PPA or REC disclosures were found.
- No total xAI CO2 estimate from a permit or an emissions inventory was retrieved.

## Neoclouds and inference platforms

### Takeaway
Only Nebius and Crusoe publish sustainability reports with procurement detail, and both claim annual renewable matching via PPAs, VPPAs and EACs plus Nordic hydro or geothermal sites. CoreWeave uses vague "non-emitting" language. No disclosures were found for Lambda, Together AI, Fireworks, DeepInfra, Groq, Cerebras, SambaNova, Novita or Hyperbolic.

### Cited Findings
- **Nebius 2025 Sustainability Report:** 100% renewable electricity in Iceland, France and the UK; Finland moving from 95% low-carbon to 100% renewable. Market-based Scope 1+2 was 65,001 tCO2e in 2025, up from 2,036 in 2024 (32x). Scope 3 is not disclosed. — [Nebius](https://nebius.com/newsroom/nebius-publishes-2025-sustainability-report-outlining-blueprint-for-scaling-responsibly); [DCD](https://datacenterdynamics.com/en/news/nebius-reports-32x-emissions-jump-in-a-year-on-back-of-data-center-growth/)
- **Crusoe 2025 Impact Report (May 2026):** Crusoe Cloud electricity is 100% matched with renewables through VPPAs, EACs and direct supply in Iceland and Norway. Scope 3 reporting is limited. — [Crusoe](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report); [Computing](https://www.computing.co.uk/research/2026/sustainability-mirage-heart-of-neocloud)
- **CoreWeave** is "very shy" about sustainability data and uses "non-emitting" without saying whether it means renewable or nuclear. — [Computing, 2026](https://www.computing.co.uk/research/2026/sustainability-mirage-heart-of-neocloud)
- Groq has no procurement disclosure. Analyst commentary suggests siting LPUs near stranded renewables. Groq's DOE partnership (Dec 2025) mentions power efficiency only. — [Sacra](https://sacra.com/chat/h/673f10e9-e1e0-46fb-ba03-d9be31f4f62b/); [Groq](https://groq.com/newsroom/groq-partners-with-us-department-of-energy-to-advance-ai-inference-and-next-generation-computing-infrastructure)
- SambaNova claims 5 to 10x efficiency over GPUs, but this is a vendor claim with no procurement data. — [Sustainable Atlas](https://sustainableatlas.org/post/deep-dive-generative-ai-environmental-footprint-the-fastest-moving-subsegments-t-3486)

### Inferences
- Most inference platforms (Together, Fireworks, DeepInfra, Novita, Hyperbolic) rent capacity from neoclouds, colos or hyperscalers. A calculator should default to the location-based factor of the inferred host region.
- Nebius's per-site renewable claims could support a site-level MB factor, but they are annual and certificate-based.

### Gaps
- The DCD "neocloud approach to sustainability" analysis returned HTTP 403. Lambda, Cerebras (e.g. Oklahoma City and Montreal DCs), Together and Fireworks were not individually checked on their own sites.

## Size of the market vs location-based gap, and critiques of REC quality

### Takeaway
The Guardian (Sept 2024) estimated in-house data-centre emissions for Google, Microsoft, Meta and Apple at about 662% (7.62x) of official figures for 2020 to 2022. Bloomberg, Amazon employees and US state attorneys general (Sept 2025) have challenged unbundled REC-based "100% renewable" claims. Amazon is the most REC-dependent.

### Cited Findings
- Guardian 2024: 662% (7.62x) higher on a location basis for 2020 to 2022. Meta 2022 reported 273 tCO2 versus more than 3.8 Mt LB; Microsoft 280,782 t versus 6.1 Mt LB. Amazon was excluded because its DC emissions could not be isolated. — [TechInformed](https://techinformed.com/data-centre-emissions-over-660-more-than-meta-microsoft-google-and-apple-report/); [Computing](https://computing.co.uk/news/2024/cloud/big-techs-datacentre-emissions-officially-reported)
- Bloomberg Green: Amazon relied on unbundled RECs for 52% of its renewable energy in 2022, the most of the four companies. — [Bloomberg 2024](https://www.bloomberg.com/news/articles/2024-08-21/ai-tech-giants-hide-dirty-energy-with-outdated-carbon-accounting-rules)
- Amazon Employees for Climate Justice (July 2024): Amazon gets only about 22% renewable from local utilities where its US DCs operate. 68% of its RECs are unbundled and are not tied to the same grid or time. Amazon says unbundled REC volume will "decrease over time". — [AECJ report](https://static1.squarespace.com/static/65681f099d7c3d48feb86a5f/t/668ebf702516716ca72bbf98/1720631157044/unsustainability-report.pdf); [DCD](https://datacenterdynamics.com/en/news/amazon-staff-say-company-is-distorting-the-truth-on-renewable-energy-progress)
- Sept 2025: state attorneys general (e.g. Pennsylvania-led letter, Alabama) wrote to Amazon, Google, Meta and Microsoft arguing that REC-based "100% renewable" claims "appear to be deceptive or misleading". — [PA AG letter](https://www.attorneygeneral.gov/wp-content/uploads/2025/09/2025-09-24-AG-Letter-to-Tech-Companies-on-REC_MO.pdf); [Trellis](https://trellis.net/article/state-ags-challenge-amazon-google-meta-microsoft-renewable-claims)
- Google and Microsoft have advocated time- and location-based matching in the GHG Protocol Scope 2 revision. Amazon and Meta defended certificates. — [TechInformed summary](https://techinformed.com/data-centre-emissions-over-660-more-than-meta-microsoft-google-and-apple-report/)
- Microsoft's dropping of unbundled RECs raised its MB Scope 2 about tenfold in one year (259k to about 2.7M t). — [ESG Dive](https://www.esgdive.com/news/microsofts-data-center-expansion-drove-25-emissions-spike-2025-environmental-sustainability-report/825082/)

### Inferences
- Unbundled RECs explain most of the "662%"-type gap. Even with PPA-only market-based accounting (Google 2025, Microsoft FY25), location-based Scope 2 remains about 4.4x to 5.4x market-based.

### Gaps
- The NewClimate Institute Corporate Climate Responsibility Monitor 2025/2026 ratings for tech firms were not retrieved.
- No updated (2025-data) Guardian-style recalculation was found.

## Per-region or hourly emission factors usable by customers

### Takeaway
Google's region-carbon-info CSV is the only open, per-region dataset that pairs a provider-specific hourly CFE% with grid intensity (latest data year 2025). AWS added location-based emissions to the CCFT in June 2025 but deprecated the CCFT on 30 June 2026 in favour of a new AWS Sustainability service. No per-region Azure or Microsoft data was verified in this pass.

### Cited Findings
- The Google region-carbon-info repo provides "Google CFE" (average hourly CFE % including Google's local renewable investments) and grid carbon intensity (gCO2eq/kWh) per GCP region. The latest file is `data/yearly/2025.csv` (46 regions). — [GitHub](https://github.com/GoogleCloudPlatform/region-carbon-info)
- 2025 values (CFE share, grid gCO2eq/kWh), from [2025.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2025.csv):

| Region | Location | CFE | Grid gCO2eq/kWh |
|---|---|---|---|
| europe-north1 | Finland | 0.98 | 29.84 |
| us-central1 | Iowa | 0.88 | 431.95 |
| us-west1 | Oregon | 0.83 | 97.85 |
| europe-west4 | Eemshaven | 0.82 | 194.35 |
| europe-west1 | Belgium | 0.79 | 126.43 |
| europe-west3 | Frankfurt | 0.70 | 275.81 |
| us-east4 | N. Virginia | 0.57 | 343.48 |
| australia-southeast2 | Melbourne | 0.44 | 415.89 |
| australia-southeast1 | Sydney | 0.37 | 468.34 |
| us-east1 | South Carolina | 0.31 | 579.44 |
| asia-south1 | Mumbai | 0.20 | 598.45 |
| asia-east1 | Taiwan | 0.15 | 427.95 |
| africa-south1 | Johannesburg | 0.15 | 641.42 |
| me-central2 | Dammam | 0.01 | 381.29 |
| me-central1 | Doha | 0 | 370 |

- **AWS CCFT:** location-based emissions were added in June 2025 alongside market-based figures (market-based is the default view). Methodology v2.0 (assured by Apex) applies from January 2025 data. Market-based values were revised for several regions in 2025. AWS says the CCFT "will be deprecated on June 30th, 2026" in favour of the AWS Sustainability service. — [AWS what's new](https://aws.amazon.com/about-aws/whats-new/2025/06/customer-carbon-footprint-tool-location-based-emissions); [CCFT release notes](https://docs.aws.amazon.com/ccft/latest/releasenotes/what-is-ccftrn.html); [AWS methodology blog](https://aws.amazon.com/blogs/aws-cloud-financial-management/updated-carbon-methodology-for-the-aws-customer-carbon-footprint-tool)
- **Microsoft:** the first per-location electricity consumption data was published in the 2025 report data tables. — [Microsoft 2025 ESR](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2025-Microsoft-Environmental-Sustainability-Report.pdf)

### Inferences
- **Recommendation for a calculator:** for GCP or Gemini, a provider-specific factor of `grid_intensity × (1 − CFE)` per region is defensible and transparent. This is an approximation; Google does not publish it as an official MB factor. Examples: Sydney about 295 g/kWh, Melbourne about 233, Iowa about 52, Finland about 0.6.
- For AWS, Azure, Meta and Oracle, only annual, certificate-based MB claims are available. Prefer location-based grid factors and show MB as a secondary "claimed" figure.
- For neoclouds and inference platforms, use location-based factors. Nebius and Crusoe site-level renewable claims could be noted.
- For xAI, use a gas or local grid factor.

### Gaps
- The Azure Emissions Impact Dashboard (Microsoft Cloud for Sustainability API) methodology, and whether it exposes per-region MB/LB factors, were not verified in this pass.
- GCP's Carbon Footprint tool (LB and MB reporting per project) was not verified in this pass.
- The successor "AWS Sustainability" service and its method are not documented here.
- No provider publishes hourly per-region factors via API except Google's annual hourly-CFE averages. Electricity Maps and WattTime remain third-party options.
