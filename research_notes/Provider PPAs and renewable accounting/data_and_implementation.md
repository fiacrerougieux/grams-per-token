# Data sources and implementation options for market-based / CFE adjustments in a per-token LLM carbon calculator

Research date: 2026-12-09. Scope: US, EU, Australia and Canada (Quebec). I used about 16 web tool calls, so some datasets were only partly verified. Anything I could not confirm against a primary page is listed under Gaps rather than stated as fact.

## Datasets: licence, coverage, granularity, cadence

### Takeaway
Google's region-carbon-info is the only provider dataset that can be used directly. It gives CFE% and grid intensity per region, per year, in CSV form, under Apache-2.0, with 2025 the latest year. Residual-mix factors come from three sources: the AIB in Europe (2025 mix published 28 May 2026), Green-e in the US (2025 release using 2023 data, per eGRID subregion) and the NGA Factors in Australia (one national factor, 0.81 kg/kWh for 2025). Electricity Maps and WattTime are mostly commercial for anything beyond limited free or academic use.

### Cited Findings
**Google Cloud region-carbon-info**
- The repository publishes "sustainability characteristics of Google Cloud regions in a machine readable format". It has one CSV per year at `data/yearly/<YEAR>.csv`, covering 2019 to 2025, so 2025 is the latest. The licence is Apache-2.0. — [GitHub: GoogleCloudPlatform/region-carbon-info](https://github.com/GoogleCloudPlatform/region-carbon-info)
- Google defines its metric as follows. "Google CFE%: average percentage of carbon free energy consumed in a particular location on an hourly basis, while taking into account the investments we have made in carbon-free energy in that location." It is computed every hour from (1) the generation feeding the grid at that time and (2) "Google-attributed clean energy produced onto that grid during that time", then averaged over the year. — [Google Cloud: Carbon free energy for Google Cloud regions](https://cloud.google.com/sustainability/region-carbon)
- "Grid carbon intensity (gCO2eq/kWh): average operational gross emissions per unit of energy from the grid... For regions that are similar in CFE%, this will indicate the relative emissions for when your workload is not running on carbon free energy." — [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon)
- "The hourly grid mix and carbon intensity data used to calculate these metrics is from Electricity Maps. This data has not been assured." The same data is published as a BigQuery public dataset (`regional-cfe`). — [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon)
- Note on dates: the HTML page still says "provided the 2024 data below", while GitHub already has 2025.csv. The page lags the repository. — [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon); [GitHub](https://github.com/GoogleCloudPlatform/region-carbon-info)
- Google labels a region "Low CO2" if its Google CFE% is at least 75%, or, where CFE% is unavailable, if its grid intensity is at most 200 gCO2eq/kWh. This threshold could be reused as a calculator badge. — [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon)

**Electricity Maps**
- Free access is split by use:
  - Academic users get free real-time and historical data under a "Free Use license" set out in the Terms of Service.
  - "Scope 2 Accounting: Access up to 5 free datasets per year for internal carbon accounting", requested through a form.
  - Using data "in a product, for trading, or for reporting beyond the free datasets" means "Talk to sales".
  - The product lists carbon-free energy % and renewable energy % among its signals.
  — [Electricity Maps: Free access](https://www.electricitymaps.com/free); [Electricity Maps pricing](https://www.electricitymaps.com/pricing)

**WattTime**
- I could not read the docs page; it rendered only its title. Nothing was verified (see Gaps). — [WattTime Data API docs](https://docs.watttime.org/)

**AIB European Residual Mix**
- The Association of Issuing Bodies published the 2025 European Residual Mix and European Attribute Mix on 28 May 2026 (results document v1.0, dated 26 May 2026). It covers 34 countries and 1,530 TWh of tracked energy origin in 2025, up 13%. The AIB notes that the official residual mix for each country is published by its national authority. — [AIB press release, 28 May 2026](https://www.aib-net.org/sites/default/files/assets/press/AIB%20publishes%20Residual%20Mix%20for%202025_Press%20Release_May%2028%2C%202026.pdf); [AIB 2025 Residual Mix Final Results (PDF)](https://www.aib-net.org/sites/default/files/assets/eecs/Residual%20Mix/AIB_2025_Residual_Mix_Final%20Results_%2026052026.pdf)
- In the 2024 calculation, the average renewable share of the residual mixes was 18.3%, 4.8 percentage points more than in 2023. This figure comes from the search summary and was not confirmed on the AIB 2024 page. — [AIB European Residual Mix 2024](https://www.aib-net.org/facts/european-residual-mix/2024)
- Cadence is annual, with publication in late May for the previous year.

**Green-e Residual Mix (US)**
- The latest release is "2025 Residual Mix Emissions Rates (2023 Data)". It uses Green-e sales data "from two calendar years prior" plus the most recent US generation data. The unit is lb CO2/MWh ("adjusted emissions rate"), and rates are given "for each eGRID subregion". Releases are "published every Spring". No open licence is stated; the page shows only "Copyright © 2026 Center for Resource Solutions". — [Resource Solutions: Residual Mix Emissions Rate Tables](https://resource-solutions.org/residual-mix/)
- Example values from the 2024 release (2022 data, 12-month vintage): CAMX about 503 lb CO2/MWh and AZNM about 777 lb CO2/MWh. These came from a search summary of the Resource Solutions page and were not re-verified. — [2024 Residual Mix (2022 data)](https://resource-solutions.org/2024-residual-mix/)
- Green-e advises using the residual mix rate for the eGRID subregion where the electricity is consumed. — [Resource Solutions](https://resource-solutions.org/residual-mix/)

**Australia: NGA Factors residual mix factor**
- The 2025 national residual mix factor for market-based Scope 2 is 0.81 kg CO2-e/kWh, as cited by ASIC's educational module from the 2025 NGA Factors. — [ASIC sustainability reporting module 6 unit 3](https://download.asic.gov.au/media/xyzjc1f0/sustainability-reporting-educational-modules-module-6-unit-3.pdf)
- A third-party site says the NGA Factors 2026 were published in August 2026 with a national residual mix of 0.79. This is unverified against DCCEEW. — [greencalculus.com NGA Factors 2026](https://greencalculus.com/data/nga-emission-factors/)
- The department decided against state and territory residual mix factors and deferred that proposal, so there is only one national RMF. — [AEC submission to NGER consultation, Apr 2025](https://energycouncil.com.au/media/0zxdkx3n/20250411-aec-submission-to-nger-scheme-consultation.pdf)
- NGER amendments introduced a voluntary market-based method for Scope 2. — [CER: amendments](https://cer.gov.au/schemes/national-greenhouse-and-energy-reporting-scheme/report-emissions-and-energy/amendments)
- DCCEEW guidance on Scope 2 and Scope 3 methods. — [DCCEEW methodological guidance ch.14-15](https://www.dcceew.gov.au/sites/default/files/documents/methodological-guidance-chapters-14-15-scope-2-scope-3.pdf)

**Cloud Carbon Footprint (CCF) coefficients**
- CCF uses these grid-factor sources:
  - EPA eGRID2023 at NERC-region level for US AWS and Azure.
  - carbonfootprint.com / Carbon Data Intelligence country factors outside the US.
  - EEA factors for most of Europe.
  - Google's published regional intensity for GCP.
  - Electricity Maps as an optional API ("CCF will default to using the EPA eGRID2023 data if no token is provided").
  — [CCF methodology](https://www.cloudcarbonfootprint.org/docs/methodology/)
- The licence is Apache-2.0, and the project is sponsored by Thoughtworks. — [CCF methodology](https://www.cloudcarbonfootprint.org/docs/methodology/)

**AWS / Azure**
- AWS says 100% of the electricity consumed by 22 AWS data center regions is matched by renewable sources. A 2023-era source describes those regions as all of the Canada, China, Europe, India, Japan and US regions. Amazon says it matched 100% of its electricity with renewables in 2025. — [AWS Architecture Blog: selecting a region](https://aws.amazon.com/blogs/architecture/how-to-select-a-region-for-your-workload-based-on-sustainability-goals); [Amazon: The Cloud](https://sustainability.aboutamazon.com/products-services/the-cloud)
- AWS uses the market-based method: emissions "calculated based on the electricity that businesses have chosen to purchase". — [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-to-select-a-region-for-your-workload-based-on-sustainability-goals)
- AWS's methodology is third-party verified. Full methodology documents are on the Amazon Sustainability "Reports" page, and history is recalculated when the method changes. — [AWS Sustainability: Calculation methodology](https://docs.aws.amazon.com/sustainability/latest/userguide/methodology.html)

### Inferences
- **Ingestable as-is:**
  - Google (Apache-2.0 CSV, annual).
  - AIB (annual PDF/xlsx; licence terms not checked, but widely redistributed).
  - NGA (a single national number, Australian government publication).
  - CCF coefficient tables (Apache-2.0).
- **Ingestable with care:** Green-e. It has no explicit open licence, so cite it and store the derived numbers. Contact CRS before republishing the full tables.
- **Not freely redistributable in a public product without a contract:** Electricity Maps hourly data, and probably WattTime beyond its free tier.
- **Quebec:** Hydro-Québec's supply is about 99% hydro/renewable, so location-based and market-based are near-identical there. No residual-mix product exists for Canada. Use the grid factor (e.g. Canada's National Inventory Report factor for Quebec, or Google's northamerica-northeast1 intensity) for both. This is not verified in this session; see Gaps.
- **Data lag:** AIB covers the prior year and arrives in May. Green-e uses data two years old. Google covers the prior year. The calculator should label every factor with its data year.

### Gaps
- WattTime free tier: I could not render the docs. From memory, unverified: free accounts get `co2_moer` for CAISO_NORTH only, plus a relative 0–100 "index" for all regions. Verify at docs.watttime.org before using.
- Electricity Maps open data licence: from memory, the yearly/monthly/hourly "Data Portal" datasets were historically ODbL. This is not verified here, and the current Free Use licence wording was not read.
- Ember: not fetched in this session. From memory, its monthly and yearly country electricity data is CC-BY-4.0. Verify at ember-energy.org/data.
- EPA eGRID: the latest edition was not checked (eGRID2023 is referenced by CCF). It is a public-domain US government product.
- Open Electricity (Australia): its renewables-share API and licence were not checked in this session. The project already uses it, per the git log.
- Microsoft Azure Emissions Impact Dashboard: methodology and per-region renewable % not found. I found no evidence Microsoft publishes per-region renewable % in machine-readable form.
- AIB 2025 country values (gCO2/kWh): the PDF exceeded the fetch size limit, so no per-country numbers were extracted.
- Google's 2025 CSV column names and per-region values were not read.

## Provider-published share figures a calculator could ingest

### Takeaway
Among the three providers checked, only Google publishes an hourly-matched clean share per region in machine-readable form. AWS publishes a binary "100% renewable-matched" list of regions, based on annual matching and RECs/PPAs. No machine-readable Microsoft per-region figure was found.

### Cited Findings
- Google publishes CFE% per GCP region per year (2019–2025) in CSV and BigQuery. — [GitHub](https://github.com/GoogleCloudPlatform/region-carbon-info); [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon)
- AWS claims 22 regions are 100% renewable-matched, and its emissions reporting is market-based. — [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-to-select-a-region-for-your-workload-based-on-sustainability-goals)
- Climatiq warns that using RECs means "the market-based method assesses zero carbon but this may not be the whole truth". — [Climatiq blog](https://climatiq.io/blog/cloud-computing-amazon-google-microsoft-helping-companies-go-green)

### Inferences
- **AWS regions:** for regions on AWS's list, a market-based figure is about 0 gCO2/kWh for electricity (Scope 2 MBM). The calculator should flag this as annual, REC-based matching, not hourly.
- **Anthropic / OpenAI models:** these run across several clouds and owned capacity, and the region per request is unknown. Market-based figures for them must be scenario-based ("if served from a Google region with X% CFE"), not asserted.

### Gaps
- I did not find a current machine-readable AWS region list or a Microsoft per-region renewable %.

## Design patterns for showing dual or triple figures and communicating honestly

### Takeaway
The GHG Protocol requires dual Scope 2 reporting today, and its revision under way would create two market-based methods: hourly-matched and the legacy annual one. A calculator can mirror this with three labelled figures:
- location-based (the default, physical);
- market-based annual (contract claims);
- hourly-matched CFE (Google-style).

Location-based should stay the headline, with the other two shown as conditional on contracts.

### Cited Findings
- **GHG Protocol Scope 2 revision status:**
  - The public consultation ran from 20 Oct 2025 to 31 Jan 2026, and the hourly-matching and deliverability proposals had low levels of support from respondents.
  - Afterwards the Secretariat proposed two market-based methods. Method 1 adds hourly matching, deliverability and incrementality. Method 2 keeps the 2015 requirements. Both are measured in tCO2e, with a phased transition from Method 2 to Method 1 on dates still to be set.
  - As of the October 2026 update, a Technical Working Group workshop was pending. I found no final standard.
  — [GHG Protocol S2 Market-Based Method Update, 6 Oct 2026](https://ghgprotocol.org/sites/default/files/2026-10/S2-Market-Based-Method-Update-20261006.pdf); [Summary of Feedback, Aug 2026](https://ghgprotocol.org/sites/default/files/2026-08/S2-PublicConsultationSummaryofFeedback-2026.08.25.pdf); [GHG Protocol blog: current status](https://ghgprotocol.org/blog/scope-2-market-based-method-update-2025-2026-public-consultation-current-status)
- CCF positions itself as giving "a location-based cloud emissions estimate" and offers the CFE adjustment as an opt-in flag that "may lead to some inaccuracies". This is an opt-in toggle pattern. — [CCF methodology](https://www.cloudcarbonfootprint.org/docs/methodology/)
- Google distinguishes CFE% ("percentage of time your application will be running on carbon-free energy") from grid intensity (for comparing regions). It presents two numbers side by side rather than one blended figure. — [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon)

### Inferences (design recommendations)
1. **Headline stays location-based.** Below it, show a three-row table:
   - Location-based (grid average; source and year)
   - Market-based, annual (residual mix × uncovered share; "assumes provider's renewable contracts, annual matching")
   - Hourly-matched CFE ("assumes Google-reported CFE% for region X, year Y")
2. **Toggle labels.** Use "Include provider renewable claims" (off by default), not "green mode". Add a tooltip saying contractual instruments do not change the physical electrons or the grid's emissions.
3. **Show a range when the serving region is unknown.** For example, min (best CFE region) to max (residual-mix worst case).
4. **Footnote both standards.** GHG Protocol Scope 2 (2015) requires dual reporting, and the revision is moving toward hourly matching. The hourly figure is the more credible claim of the two market-based ones.
5. **Show the data year and the source licence** next to every factor.

### Gaps
- I did not find a public LLM or cloud calculator that already shows all three figures. Websites such as Green Web Foundation's were not reviewed in depth.

## Formula for CFE-adjusted and market-based intensity

### Takeaway
Two inputs are needed for a defensible hourly-matched figure:
- **(a)** the uncovered share, (1 − CFE_google);
- **(b)** the emissions intensity of the non-clean energy that fills that gap.

The simple form I_grid × (1 − CFE%), which CCF uses, mixes a whole-grid average with a non-clean share. That is an approximation and it understates emissions. For market-based (annual), multiply the residual mix by the uncovered share.

### Cited Findings
- CCF's implementation multiplies grid intensity by (1 − Google CFE%). Its example has us-central1 falling from 413 to 53.69 gCO2eq/kWh, which implies CFE = 87%. — [CCF methodology](https://www.cloudcarbonfootprint.org/docs/methodology/)
- Google computes CFE% hourly from grid generation plus Google-attributed clean energy, and says grid intensity indicates emissions "for when your workload is not running on carbon free energy". — [Google Cloud region-carbon](https://cloud.google.com/sustainability/region-carbon)
- Green-e and AIB residual mixes remove claimed or certified renewable attributes from the grid mix, so that contracted renewables are not double counted. — [Resource Solutions](https://resource-solutions.org/residual-mix/); [AIB press release](https://www.aib-net.org/sites/default/files/assets/press/AIB%20publishes%20Residual%20Mix%20for%202025_Press%20Release_May%2028%2C%202026.pdf)

### Inferences (proposed formulas; my derivation, not quoted from a source)
- **Definitions:**
  - I_grid: average location-based intensity.
  - g: the grid's own carbon-free share (from Electricity Maps or Ember).
  - c: Google CFE%, or the provider's matched share.
  - I_res: residual mix intensity.
- **Fossil-only intensity of grid power:** I_fossil ≈ I_grid / (1 − g). Dividing by (1 − g) strips the clean share out of the average.
- **Hourly-matched / CFE-adjusted, better form:** I_cfe ≈ (1 − c) × I_fossil = (1 − c) × I_grid / (1 − g).
  - The (1 − c) uncovered share is served by non-clean generation, so it should carry fossil intensity, not the grid average.
  - Caveat: hourly averaging makes this inexact. The accurate method is Σ_h E_h × (1 − c_h) × I_fossil,h, which needs hourly data (Electricity Maps).
- **CCF simple form:** I_grid × (1 − c) is a lower bound. It double counts the grid's clean share, because c already includes grid CFE.
  - Example for a 400 g grid with g = 50% and c = 87%: CCF gives 52 g, the better form gives 104 g.
- **Market-based, annual (GHG Scope 2 2015):** I_mb = (1 − r) × I_res + r × 0.
  - r is the share of consumption covered by contractual instruments (RECs, GOs, PPAs, LGCs) retired for that load.
  - If r = 1 (the AWS "100% renewable" regions), I_mb = 0.
  - Where there is no residual mix (e.g. Quebec), use I_grid.
- **Default residual mix by region:**

  | Region | Residual mix source |
  |---|---|
  | US | Green-e by eGRID subregion |
  | EU | AIB country residual mix |
  | AU | NGA national RMF (0.81 for 2025) |
  | CA-QC | Grid factor |

- **Per-token emissions:** g_per_token = E_per_token(kWh) × PUE × I_selected. Keep PUE separate from the intensity choice.

### Gaps
- I found no published Google formula for converting CFE% into a gCO2/kWh "hourly market-based" factor. Google publishes the two metrics separately, and the formula has to be derived.
- I did not find whether Google's grid intensity column is lifecycle or direct (operational) intensity. The page says "operational gross emissions".

## Open-source code implementing market-based adjustments

### Takeaway
Among the projects checked, only Cloud Carbon Footprint has any renewable adjustment: an opt-in GCP CFE% multiplier. It explicitly does not do market-based accounting. EcoLogits, Kepler and Scaphandre were not verified this session; my understanding is that all three are location-based only.

### Cited Findings
- CCF (Apache-2.0) has a `GCP_USE_CARBON_FREE_ENERGY_PERCENTAGE` flag that adjusts GCP factors by Google CFE%. It has no REC, PPA or renewable-region adjustments for AWS or Azure. It "welcomes contributions" for market-based reporting but does not implement it. — [CCF methodology](https://www.cloudcarbonfootprint.org/docs/methodology/)

### Inferences
- The calculator would be breaking new ground in offering residual-mix-based market figures for LLM inference. Reusing CCF's flag semantics, with the improved formula above, is a reasonable starting point.

### Gaps
- EcoLogits (uses ADEME / Electricity Maps-derived country mixes), Kepler (power measurement only) and Scaphandre (power measurement only) were not fetched. These descriptions are from memory and need checking against their repos before being cited.
