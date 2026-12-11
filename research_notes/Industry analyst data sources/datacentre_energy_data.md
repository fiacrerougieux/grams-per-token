# Data-centre energy, location, PUE, power-source and grid data sources for attributing CO2e to LLM inference providers (as of Dec 2026)

Scope note: this covers agencies, analysts and trackers useful to grams-per-token's weak inputs: (W1) which site/region each inference provider serves from; (W2) site PUE/WUE; (W3) on-site / behind-the-meter (BTM) generation (gas turbines, recip engines, fuel cells); (W4) PPAs / contractual energy. Research budget was about 18 searches/fetches, so several sources are described from search snippets rather than full reads. Those are marked "[snippet only]" and anything I could not check is marked "[UNVERIFIED]".

## Q1. Macro agencies and surveys (IEA, LBNL, EPRI, Uptime, EIA): what they give and whether they fill provider-level gaps

### Takeaway
These sources give regional or national averages: PUE by region and operator type, and total data-centre load. None names neocloud or inference-provider sites. They are useful as calibrated fallback priors for PUE (W2), not for site attribution (W1, W3, W4). The most consequential new source is EIA's proposed mandatory facility-level survey (Form EIA-872), but it is not yet collecting data and it is unclear whether facility-level results will be published.

### Cited Findings
**IEA Energy and AI report + Energy and AI Observatory**
- The Observatory was launched to "closely monitor and analyse" AI–energy interconnections, with interactive tools on data-centre electricity and digital infrastructure by region — [IEA news](https://www.iea.org/news/as-energy-and-ai-links-grow-new-iea-observatory-provides-latest-data-and-analysis)
- The "Energy and AI" datafile has world and regional installed capacity, **PUE**, load factor and electricity consumption. The product page lists a latest download dated 16/06/2025 — [IEA data product](https://www.iea.org/data-and-statistics/data-product/energy-and-ai) [snippet only; a newer 2026 revision may exist, unconfirmed]
- Headline: about 415 TWh of data-centre electricity in 2024 (about 1.5% of global), about 945 TWh by 2030 in the Base Case — [IEA Energy and AI exec summary](https://www.iea.org/reports/energy-and-ai/executive-summary)
- Licence: third-party republications (Our World in Data) carry an © OECD/IEA notice. IEA data is generally under IEA terms, not CC-BY — [OWID metadata](https://api.ourworldindata.org/v1/indicators/1295514.metadata.json) [snippet only; check IEA terms before redistributing]
- Granularity: world/region only (US, China, Europe, etc.). It does not cover neocloud sites.

**LBNL US Data Center Energy Usage Report (2024) and 2025 Update (published June 2026)**
- The 2024 report (Dec 19, 2024), mandated by the Energy Act of 2020, gives US data-centre use of 58 TWh (2014) → 176 TWh (2023), projected 325–580 TWh by 2028 — [DOE release](https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers); [LBNL PDF](https://eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf)
- **2025 Update, LBNL-2001758, dated 06/2026** (Smith, Hubbard, Newkirk, Ganeshalingam, Holecek, Sartor, Mills & Shehabi), a bottom-up model built from equipment shipments and per-device energy — [LBNL publication record](https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025?stream=top); [DOE PDF](https://www.energy.gov/documents/united-states-data-center-energy-usage-report-2025-update); DOI https://doi.org/10.71468/P1RP4F. PDF read 11 Dec 2026; page numbers are the report's own.
  - 2024 use: **192 TWh, 4.7% of US electricity**, "at the low end of the estimated range in the 2024 Report". The downward revision comes from fewer GPU shipments in 2023–24 and revised power assumptions for AI inference servers (p. 7).
  - 2030: Reference Case **649 TWh (11.8%)**; compounded range **521–843 TWh (9.5–15.3%)**. The 2024 report gave 6.7–12.0% by 2028 (abstract).
  - **PUE:** "an average national PUE of **1.145 in 2024 for facilities serving AI equipment**, declining modestly to 1.136 in 2030" (s. 3.5). The national average across all data centres went from **1.55 (2018) to 1.45 (2024)**, reaching **1.36 in 2030** in the Reference Case, "primarily" because more server energy runs in liquid-cooled AI facilities (s. 3.6, p. 23–24). PUE is held fixed across scenarios. The text gives no PUE split by class beyond this; the class assumptions stay as in the 2024 report.
  - **Inference utilisation (Table 1, s. 3.4.3):** AI inference servers average **20% utilisation by 2030** (High Inference Energy scenario: 30%), down from **40%** in the 2024 report, because "inference workloads are largely user-facing … requiring systems to be provisioned for peak usage". Training: 80% (75–85%). LBNL says there is still "a lack of verifiable data" on inference utilisation.
  - **Idle power (s. 3.4.2):** AI servers at **20% of rated power** when idle (sensitivity 30%). Industry experts suggested up to 50% for latency-sensitive inference; a chip-maker architect confirmed 20%.
  - Accelerator lifetime: 5 years (sensitivity 4, range 4–5.5).
  - **No WUE figures** appear in the text.
- Free, US-government work. Granularity is national, split by data-centre class (hyperscale, colo, enterprise, etc.) and by GPU vs CPU servers. The 2024 report's PUE/WUE-by-class assumptions are the most defensible public US priors (from prior knowledge of the 2024 report, not re-verified this session).

**EPRI**
- EPRI's "Powering Intelligence" (2024) gives state-level US data-centre load shares and 2030 scenarios. EPRI also runs the DCFlex load-flexibility initiative. [UNVERIFIED this session; from prior knowledge. No 2025–26 EPRI dataset with site or company data was found.] Main report URL to check: https://www.epri.com/research/products/3002028905
- Granularity: state. Its value to us is low: it could weight US-unknown-site traffic by state.

**Uptime Institute Global Data Center Survey**
- 2025 survey: weighted-average annual PUE of **1.54**, flat for the sixth year, from 681 PUE respondents (over 800 total) surveyed April–May 2025 — [Uptime 2025 keynote report](https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025); [2025 PDF](https://datacenter.uptimeinstitute.com/rs/711-RIA-145/images/2025.Annual.Survey.Report.pdf?version=0)
- Regional: China about 1.4 (n=55). Europe and North America are lowest. In Latin America and MEA, 73% of sites are above 1.5 — [Uptime regional field report 183](https://intelligence.uptimeinstitute.com/sites/default/files/2025-08/UI%20Field%20report%20183_Annual%20survey%20-%20regional%20view%202025.pdf) [snippet only]
- Weighting PUE by facility size gives **1.36** instead of 1.54. A 2026 survey figure of **1.52** is cited in UII Update 518 (Aug 2026) — [Uptime update 518](https://intelligence.uptimeinstitute.com/pdf-download/node/156402); [Uptime update 420, PUE by region/age/size](https://intelligence.uptimeinstitute.com/resource/mapping-pue-trends-data-center-region-age-and-size) [snippet only. The 1.52 and 1.36 figures came from a search summary and need confirming in the PDF.]
- A search summary reported hyperscalers at 1.10–1.15 and colo/enterprise at 1.58–1.80, citing Uptime. I could not trace this split to the Uptime text [UNVERIFIED attribution].
- Access: the headline survey is free with registration. Full UII research needs a paid membership (price not public).

**EIA (new data-centre surveys)**
- An EIA pilot was announced March 25, 2026: web surveys in Texas and Washington state, plus interviews in Northern Virginia/DC. It covers energy sources, electricity use, site characteristics, server metrics and cooling. It was voluntary and asked for at least one site per company, finishing by Sept 30, 2026 — [EIA press release](https://www.eia.gov/pressroom/releases/press585.php); [Public Power](https://www.publicpower.org/periodical/article/eia-launches-pilot-survey-energy-use-data-centers)
- **Proposed mandatory Form EIA-872, the "Data Center Energy Consumption Survey"**: facility-level energy use and physical/operational characteristics for all US data centres with a design capacity of at least 1 MW. Public comments are open until Jan 26, 2027 — [McGuireWoods alert, Dec 2026](https://www.mcguirewoods.com/client-resources/alerts/2026/12/eia-proposes-annual-survey-of-u-s-data-center-energy-consumption/)
- No pilot results have been published as of the search.

### Inferences
- Use Uptime by region (and size-weighted 1.36 vs simple 1.54) and LBNL by class as the default PUE bands when a provider's site PUE is unknown. Use them as the band edges in our existing PUE bands, not as point values.
- EIA-872 is the only public route likely to produce facility-level PUE-like data (total facility energy vs IT) for US neocloud sites. If EIA publishes facility-level data (doubtful, given confidentiality rules), it would fill W2 for US sites from about 2028. Usefulness: low now, potentially high later.

### Gaps
- Whether IEA released a 2026 Observatory data refresh. Not confirmed.
- LBNL 2025 Update: PDF read (see Q1). It gives no WUE and no class-level PUE table; those remain the 2024 report's, which has not been re-read.
- EPRI 2025–26 products were not verified.
- Whether EIA-872 microdata will be published per facility or only aggregated. Not stated in sources found.

## Q2. Grid-intensity and electricity-data providers (Ember, Electricity Maps, WattTime)

### Takeaway
These are already our grid-intensity backbone. None maps data centres to providers, so all of them depend on us solving W1. WattTime pins model versions, and that matters for reproducibility.

### Cited Findings
- **Electricity Maps**: average and flow-traced (consumption-based) intensity, with history up to 10 years, real-time data, and forecasts up to 72 h. Hourly is the default; 5/15-minute options exist. Historical marginal data is available. It markets explicitly to data centres for carbon-aware scheduling — [EM API docs](https://portal.electricitymaps.com/docs); [EM data-centre solution](https://electricitymaps.com/solutions/data-centers-and-enterprises). Pricing was not confirmed in search; there is a free tier with limited zones (from prior knowledge) [UNVERIFIED].
- **WattTime**: marginal (MOER) signals, with coverage expanded to 210 countries/territories (Oct 2024). The free simplified signal is available via API; the full dataset is licensed to partners — [WattTime global expansion](https://watttime.org/news-and-insights/watttime-expands-marginal-emissions-dataset-globally-to-cover-nearly-100-of-worlds-electricity-consumption/); [WattTime methodology](https://www.watttime.org/marginal-emissions-methodology/)
- WattTime's North America CO2 MOER model "2026-03-01" became the default on March 18, 2026. Requests that omit `model` get the new data — [WattTime news](https://watttime.org/news-and-insights/author/admin/) [snippet only]
- WattTime has published a "routing LLM inference to the cleanest grid" use case — [WattTime AER](https://watttime.org/news-and-insights/solution_matches/automated-emissions-reduction-aer/)
- **Ember**: free yearly and monthly generation, emissions and intensity data by country (and US state), CC-BY-4.0. [Not fetched this session; from prior knowledge, see https://ember-energy.org/data/]. It gives country-level averages, not lifecycle values, so it needs our lifecycle harmonisation.

### Inferences
- Pin WattTime `model=` in any request, and record the version in our provenance fields.
- Ember is the best free CC-BY offline fallback for countries outside EIA and ENTSO-E coverage, such as Saudi Arabia (Groq Dammam), Australia (Groq Sydney) and Canada (Cerebras Montreal). Usefulness: medium (W-grid only).

### Gaps
- Current Electricity Maps and WattTime commercial prices were not found.

## Q3. Site-level trackers and location databases (Epoch, Cleanview, Baxtel, DC Byte, datacentermap and others)

### Takeaway
**Cleanview's Behind-the-Meter tracker** is the single best fit for W3: equipment make, model and count, MW and status per site, with tenant where known. **Epoch's Frontier Data Centers hub** is the best free, CC-BY source for frontier-scale sites (power, location, owner/tenant), but it covers only the largest campuses. Commercial location databases (DC Byte, Baxtel, datacentermap, DCHawk, Cloudscene) cover thousands of colo sites but rarely say which tenant runs inference where. None of them publishes prices.

### Cited Findings
**Epoch AI Frontier Data Centers hub**
- It uses satellite imagery and permits to independently verify capacity and construction. At launch it tracked 13 of the largest US AI data centres, with plans to expand globally — [Epoch hub intro](https://epoch.ai/blog/introducing-the-frontier-data-centers-hub/); [hub](https://epoch.ai/data/frontier-data-centers)
- Download: `data_centers.csv` or a ZIP of all datasets. Licence: Creative Commons Attribution, "free to use, distribute, and reproduce provided the source and authors are credited" — [Epoch documentation](https://epoch.ai/data/data-centers-documentation). Epoch's llms.txt states CC BY 4.0 — [epoch.ai/llms.txt](https://epoch.ai/llms.txt)
- A GlobeSt article (Jan 2026) covers its expansion as a map of AI mega-campuses — [GlobeSt](https://www.globest.com/amp/2026/01/08/a-new-map-tracks-the-race-to-build-massive-ai-data-centers/)
- Epoch also has a separate "GPU clusters" dataset listing clusters by owner/user — [Epoch GPU clusters](https://epoch.ai/data/gpu-clusters)
- The field list and current site count were not visible on the documentation overview page. Whether rows include on-site generation or utility fields is unconfirmed [GAP].

**Cleanview Behind-the-Meter tracker** (cleanview.co)
- Live dashboard: 108 plants, about 116 GW (announced through operating), and 18,127 machines from 19 makers / 49 models. Fields visible per project: name/location, developer, data-centre tenant, nameplate MW, equipment make/model/count, and status (announced/permitted/under construction/operating) with expected online year. Example: Project Aquila, Eagle Mountain UT, Williams for Meta, 521.4 MW — [Cleanview BTM tracker](https://cleanview.co/products/behind-the-meter-tracker)
- It has an API, data samples and a data dictionary (linked but not shown). Pricing is "contact sales"; licence is not stated beyond © 2026 Cleanview — same source
- The earlier full report covered 59 projects, about 90 GW announced, with only about 2 GW (2.5%) operating — [Cleanview report](https://www.cleanview.co/reports/behind-the-meter-data-centers)
- Per MIT Technology Review citing Cleanview: as of Oct 2026, over 100 announced BTM gas plants, with 4.9 GW operating and 15.8 GW under construction — [Technology Review, Nov 24 2026](https://technologyreview.com/2026/11/24/1149622/data-centers-natural-gas)
- It has a per-site page for **Stargate Abilene (Crusoe)**: grid-connected to ERCOT with large on-site gas. Permits show 5 GE LM2500XPRESS plus Solar Titan 350 units (about 360 MW initial; equipment list totals about 1,180 MW). The turbines may be primary power initially and shift to backup once the grid connection is live — [Cleanview Stargate Abilene](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene) [snippet only]
- The tracker page itself does not name CoreWeave, Crusoe, Lambda, Nebius or Together (the Abilene page does name Crusoe/OpenAI) — [Cleanview BTM tracker](https://cleanview.co/products/behind-the-meter-tracker)
- Earthjustice's Oct 2026 report "The AI Gas Rush: Risks of BYOP" is another compilation of BTM projects — [Earthjustice PDF](https://earthjustice.org/wp-content/uploads/2026/10/the-ai-gas-rush-risks-of-byop_full-report-with-cover.pdf) [not read]

**Commercial location databases**
- **DC Byte**: claims more than 8,000 data centres worldwide, analyst-briefing based. No public price or API docs — [DC Byte](https://www.dcbyte.com/us/)
- **Baxtel**: an 8,000+ facility database plus procurement services. No official public developer API; an unofficial third-party scraper API exists (per-call billing; scraping likely conflicts with Baxtel's ToS) — [Baxtel datasets](https://baxtel.com/services/datasets); [parse.bot listing](https://parse.bot/marketplace/783b8419-bcfb-4e6d-ae64-c6763e843d7c/baxtel-com-api)
- **datacentermap.com**: maintains a public directory and a blog comparing data-centre databases. No pricing or API terms were found — [datacentermap blog](https://www.datacentermap.com/blog/datacenter-databases)
- **DC Hub**: claims a REST API and agent integrations (vendor self-description) — [DC Hub about](https://dchub.cloud/about)
- **TeleGeography Data Center Research Service** is another paid option — [tear sheet](https://www2.telegeography.com/hubfs/assets/product-tear-sheets/Data-Center-Research-Service.pdf) [not read]
- **Aterio, Data Center Hawk, Cloudscene**: no results in this session's searches [UNVERIFIED: coverage, price and licence unknown].
- **Interconnection-queue aggregators**: a "Parcel & Grid" newsletter publishes monthly ERCOT queue briefs (e.g., Oct 2026) — [Parcel and Grid](https://buttondown.com/Parcelandgrid/archive/ercot-queue-brief-october-2026-report-updated/) [not read]. Interconnection.fyi was not checked.

### Inferences
- For W3, a Cleanview subscription (or manual transcription of its public per-site report pages) is the highest-leverage source. It would let us replace guessed "gas share" constants with equipment-derived heat rates for named sites: aeroderivatives such as the LM2500XPRESS and recip engines have different efficiencies, and the sources say turbine shortages are pushing developers toward less-efficient options — [Technology Review](https://technologyreview.com/2026/11/24/1149622/data-centers-natural-gas).
- The Abilene evidence shows a gas share that depends on time (primary before grid energisation, backup after). Our gas blend should therefore be dated per site, not a constant per provider.
- Colo databases mainly help after we know a provider uses a given colo operator (e.g., Groq uses Equinix Helsinki and Sydney). They then narrow the location to a metro and the PUE to that operator's disclosed metro or regional PUE.

### Gaps
- Cleanview's licence and pricing, and whether its API terms allow derived open publication.
- Epoch's field schema (on-site generation, utility) and its current site count. A full table read is needed.
- Prices for DC Byte, Baxtel, DCHawk, Cloudscene and Aterio. None were public.

## Q4. Utility, ISO, state and federal filings (ERCOT, EIA-860, air permits, Virginia/Georgia)

### Takeaway
Filings are free and authoritative but mostly anonymised (ERCOT large-load queue) or keyed to the generator owner rather than the tenant (EIA-860, air permits). They work best as verification for sites already identified via Cleanview, Epoch or company press. EIA-860 is the free route to identify grid-registered on-site generators. BTM plants not registered with EIA (or below 1 MW) and air permits need state-by-state work.

### Cited Findings
- **ERCOT large-load queue**: about 474 GW of large loads seeking interconnection, about 90% data centres (July 29 2026 Senate briefing) — [ERCOT Senate panel PDF](https://www.ercot.com/files/docs/2026/07/29/ERCOT-Senate-July-29-Panel-1-Assessing-The-Grid.pdf). Earlier figures: about 410 GW in Q1 2026 (198 new requests) — [ERCOT April 2026 update](https://www.ercot.com/files/docs/2026/04/01/ERCOT_LargeLoad_Update_April2026_B-C_-Hearing.pdf); about 226 GW in Nov 2025 vs 63 GW at end-2024 — [Latitude Media](https://www.latitudemedia.com/news/ercots-large-load-queue-has-nearly-quadrupled-in-a-single-year/)
- These are requests, not forecasts. Of 445.8 GW of applications through 2033, 321 GW had no studies submitted — [Utility Dive](https://www.utilitydive.com/news/ercots-large-load-queue-jumped-almost-300-last-year/808820/) [snippet only]
- ERCOT is moving to batch studies. About 205 GW is eligible for "Batch Zero" (data as of July 28, 2026) — [ERCOT Sept 2026 interconnection update](https://www.ercot.com/files/docs/2026/09/17/10-Interconnection-and-Grid-Analysis-Update-REVISED.pdf)
- ERCOT's monthly reports are free. They are aggregated by zone and status; customer names are generally not disclosed (from prior knowledge) [UNVERIFIED for 2026 format].
- **EIA-860 / 860M**: free, public-domain, annual (860) and monthly (860M) plant- and generator-level inventory of generators of 1 MW or more, with owner, location, prime mover, fuel and status. Data-centre-owned on-site generators appear if they meet the threshold and are registered [from prior knowledge; not fetched this session: https://www.eia.gov/electricity/data/eia860/].
- **Air permits**: Cleanview's Abilene figures derive from permit documents (turbine model counts), which shows that state air-permit records (TCEQ in Texas, etc.) are the primary evidence for BTM equipment — [Cleanview Stargate Abilene](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene). I did not survey state permit portals individually [GAP].
- **Virginia / Georgia**: not researched in depth this session [GAP]. Dominion and Georgia Power IRP/large-load filings are known to quantify data-centre pipeline load but not to name tenants (prior knowledge, unverified).

### Inferences
- An integration idea: join EIA-860M generators (prime mover = GT/IC/FC, with plant coordinates) to Epoch and Cleanview site coordinates within about 2 km. Flag any provider site with registered on-site generation and use its nameplate and prime-mover heat rate for the gas-blend emission factor. This is free, monthly and automatable in CI.
- ERCOT queue data tells us little about specific inference providers. Its value is low, limited to context on Texas grid marginal-mix direction.

### Gaps
- Whether ERCOT ever publishes named large-load customers.
- Virginia (Dominion/SCC), Georgia (PSC) and Oklahoma filings for Cerebras OKC were not reviewed.
- Coverage of BTM plants in EIA-860, particularly the share that is unregistered or behind the meter, was not quantified.

## Q5. Company disclosures for neoclouds and inference providers (sustainability reports, 10-K, press, CDP)

### Takeaway
Disclosure is very uneven. Crusoe publishes impact reports with design PUE and power strategy. CoreWeave (public company) discloses site counts and MW but no PUE, and has only started Scope 1/2 measurement. Groq and Cerebras disclose metro-level sites via press releases, but neither publishes PUE. For Together, Fireworks, DeepInfra, Novita, Parasail, Baseten, Nebius, Lambda and SambaNova, no site-level energy data was found in this session's searches. CDP responses were not checked.

### Cited Findings
**Crusoe**
- 2024 impact report: data centres target PUE 1.2–1.3, with a "100% renewable" claim for its AI cloud — [Crusoe 2024 impact report](https://crusoe.ai/blog/crusoe-2024-impact-report); [PDF](https://blog.crusoecloud.com/pdfs/Crusoe_Impact_Report_2024.pdf)
- 2025 impact report: Abilene was designed to an annualised PUE of 1.2–1.4. The 2026 Project Sustainability Requirements target 1.1–1.25 for new projects — [Crusoe 2025 impact report](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report) [snippet only]
- Abilene uses GE Vernova gas turbines. Crusoe claims 90% lower emissions than recip engines, "little to no methane slip" (company claim, not independently verified). The 2024 report mentions a 350 MW gas plant at the site — [Crusoe Abilene blog](https://www.crusoe.ai/blog/an-inside-look-at-the-abilene-ai-data-center); [GE Vernova](https://www.gevernova.com/news/articles/going-big-support-data-center-growth-rising-renewables-crusoe-ordering-flexible-gas)
- Conflict: 350 MW (Crusoe 2024) vs about 360 MW initial / about 1,180 MW equipment list (Cleanview). The difference likely reflects phases.

**CoreWeave** (also the host for many inference providers)
- More than 850 MW active power across 43 data centres (2025 shareholder letter). 49 data centres and over 1 GW active by Mar 31, 2026 — [CoreWeave shareholder letter](https://coreweave.com/blog/coreweave-2025-annual-report-shareholder-letter); [Q1 2026 10-Q](https://s205.q4cdn.com/133937190/files/doc_financials/2026/q1/CoreWeave-1Q26-10-Q.pdf)
- Sustainability is a "small section" in the annual report. CoreWeave is measuring Scope 1/2, with Scope 3 not yet started. No PUE was found — [Computing.co.uk](https://www.computing.co.uk/research/2026/ai-native-clouds-borrowed-time-and-money); [2025 Annual Report](https://s205.q4cdn.com/133937190/files/doc_financials/2025/ar/2025-Annual-Report.pdf)
- CoreWeave says it will publish site-specific information on its AI data-centre development page — [CoreWeave Responsible by Design](https://coreweave.com/blog/coreweave-ai-data-centers-responsible-by-design)
- European sites use renewable energy (UK). The Sweden (Conapto) site claims 100% renewable plus heat recovery to Stockholm district heating — [CoreWeave UK](https://wf.coreweave.com/news/coreweave-announces-significant-commitment-to-power-uk-ai-innovation-and-growth); [CoreWeave/Conapto](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Partners-With-Conapto-to-Expand-AI-Cloud-Capacity-in-Sweden-Powered-by-Renewable-Energy/default.aspx)

**Groq**
- Helsinki (July 2025, with Equinix; the specific facility among Equinix's five Helsinki sites was not disclosed) — [Groq news](https://groq.com/news/groq-launches-european-data-center-footprint-in-helsinki-finland); [Digitimes](https://www.digitimes.com/news/a20250708PD237.html); [Equinix blog](https://blog.equinix.com/blog/2025/08/20/groq-and-equinix-partner-for-low-latency-ai-infrastructure-in-europe/)
- Sydney: a 4.5 MW facility inside an Equinix Sydney data centre (Nov 2025) — [Groq newsroom](https://groq.com/newsroom/groq-expands-to-asia-pacific-with-sydney-data-center-to-power-the-next-generation-of-ai-inference)
- Dammam, Saudi Arabia: a US$1.5bn expansion is reported — [Digitimes](https://www.digitimes.com/news/a20250708PD237.html) [snippet only]. US/Canada sites are not individually named in primary sources. Dallas/Houston come from a less-authoritative aggregator — [unanswered.io](https://unanswered.io/guide/where-are-groq-servers-and-data-centers-located) [UNVERIFIED]

**Cerebras**
- March 2025 plan: six new sites (Oklahoma City, Montreal, Stockton, Dallas, Minneapolis, Atlanta, plus an unnamed European site). OKC (Scale Datacenter) has 300+ CS-3s from June 2025, triple-redundant power and custom water cooling. OKC and Montreal are Cerebras-owned; the others are jointly operated with G42. Final locations were "subject to change" — [Cerebras press release](https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s); [DCD](https://datacenterdynamics.com/en/news/cerebras-plans-six-new-ai-data-centers-in-north-america-and-europe); [Cerebras OKC blog](https://www.cerebras.ai/blog/okc)

**Others (Together, Fireworks, DeepInfra, Nebius, Lambda, Novita, Parasail, Baseten, SambaNova)**
- No site-level energy, PUE or PPA data was found in this session [GAP]. Nebius (Nasdaq-listed) publishes sustainability material with Finland (Mäntsälä) PUE figures, from prior knowledge [UNVERIFIED this session].

### Inferences
- For CoreWeave-hosted inference providers, the best route is CoreWeave's site list and development page plus Cleanview and Epoch. Use the US-colo PUE prior (Uptime/LBNL) until CoreWeave publishes PUE.
- Groq's Equinix colocation means Equinix's published sustainability and metro PUE data (not checked this session) is a candidate source for Groq Helsinki and Sydney PUE.
- Treat Crusoe's renewable and low-emission claims as company claims. Model Abilene with the Cleanview equipment list and a dated gas-share schedule.

### Gaps
- CDP responses for neoclouds. I did not check CDP's public response search.
- The mapping of OpenRouter inference providers (Together, Fireworks, DeepInfra, etc.) to host data centres. No public source maps them, and this remains the hardest gap.
- PPAs: no PPA trackers (e.g., BloombergNEF, LevelTen) were assessed this session.

## Q6. Usefulness ratings and concrete integration ideas (summary)

### Takeaway
Highest-leverage additions: (1) Cleanview BTM tracker → equipment-level gas blends (W3, high). (2) Epoch Frontier Data Centers CSV (CC BY) → free site and power registry for frontier campuses (W1/W3, medium-high). (3) EIA-860M generator join → free automated check for on-site generation (W3, medium). (4) Uptime regional and size-weighted PUE plus LBNL by-class assumptions → PUE prior bands (W2, medium). (5) Company press and 10-Q → per-provider metro registry (W1, medium). Everything else is low or context-only.

### Cited Findings
| Source | Granularity | Neocloud/inference coverage | Cadence | Access / licence | Fills | Usefulness | Integration idea |
|---|---|---|---|---|---|---|---|
| Cleanview BTM tracker | Site, equipment-level | Some (Crusoe/Abilene, hyperscalers, AI labs); neocloud names not on product page | Live dashboard (cadence not stated) | Paid, "contact sales"; © Cleanview, licence unstated — [src](https://cleanview.co/products/behind-the-meter-tracker) | W3 | **High** | Per-site `onsite_gen` table: MW by prime mover, status and online date. Derive a dated gas share and heat-rate EF. |
| Epoch Frontier Data Centers | Site (largest campuses) | Frontier campuses (incl. Stargate/Crusoe-type); smaller inference colos absent | Ongoing (unstated) | Free CSV, CC BY — [src](https://epoch.ai/data/data-centers-documentation) | W1, W3 (partial), capacity | **Medium-high** | Vendor the CSV in `data/` with attribution. Join on coordinates to grid zones (EM/ENTSO-E/EIA BA). |
| EIA-860/860M | Generator/plant | Only if registered at 1 MW or more | Annual / monthly | Free, public domain | W3 | **Medium** | CI job: spatial join of GT/IC/FC generators to provider sites; flag on-site gas. |
| Uptime survey | Region, operator size | None | Annual (Jul–Aug) | Headline free; UII paid — [src](https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025) | W2 prior | **Medium** | Regional PUE band edges (1.36 size-weighted to 1.54 simple; 2026 figure 1.52 to verify). |
| LBNL 2024 + 2025 Update | US, by DC class | None | Irregular (2016, 2024, 2026) | Free | W2/WUE prior | **Medium** | Use class-level PUE/WUE as US defaults for colo vs hyperscale-hosted. |
| IEA Energy & AI datafile | World/region | None | Roughly annual | Free download, IEA terms (not CC-BY) | W2 regional prior | **Low-medium** | Non-US regional PUE priors (e.g., Middle East for Groq Dammam). |
| EIA-872 (proposed) | Facility (≥1 MW) | Would cover all US sites | Annual (if adopted) | Free (publication format TBD) | W2, energy | **Low now / high potential** | Watch the docket. Plan a schema for facility PUE if released. |
| ERCOT large-load queue | Zone/aggregate | None named | Monthly/quarterly | Free | Context | **Low** | Context only. |
| Electricity Maps / WattTime / Ember | Grid zone / country | n/a | Real-time / monthly-annual | EM paid+free tier; WattTime free signal + paid; Ember CC-BY | Grid EF (already used) | **High (existing)** | Pin WattTime model version; use Ember as CC-BY offline fallback for non-EIA/ENTSO-E zones. |
| DC Byte / Baxtel / datacentermap / DCHawk / Cloudscene / Aterio | Site (colo) | Tenant mapping rare | Continuous | Paid, no public prices; Baxtel has no official API | W1 (metro), operator | **Low-medium** | Only to resolve a known colo operator plus metro to a facility, then use the operator's PUE. |
| Company reports (Crusoe, CoreWeave 10-K/10-Q, Groq/Cerebras press) | Site/metro/company | Direct | Annual / quarterly / ad hoc | Free | W1, W2 (Crusoe), W4 claims | **Medium** | `provider_sites.yaml` with evidence URL, date, confidence; Crusoe design PUE 1.2–1.4 as a band. |
| EPRI | State | None | Irregular | Free summary | State load weights | **Low** | Optional weighting for "US-unknown" traffic. |

### Inferences
- The binding constraint is not energy data but mapping inference providers to sites (W1). No third-party dataset solves it. A curated, evidence-linked registry (press releases, 10-Qs, colo partner announcements) with confidence tiers, and fallbacks to regional PUE and grid priors, is the realistic path.
- For W4 (PPAs), none of the assessed sources gives provider-level contracted energy. Treat company "100% renewable" claims as market-based only and keep location-based lifecycle intensity as the primary method.

### Gaps
- Pricing for every commercial source (Cleanview, DC Byte, Baxtel, DCHawk, Cloudscene, Aterio, UII membership). None were public.
- WUE data: no source found gives site WUE for neoclouds. Crusoe and CoreWeave Sweden mention cooling and heat recovery but give no WUE figure.
- CDP, PPA trackers, Virginia/Georgia filings, state air-permit portals and interconnection.fyi were not assessed within this session's budget.
