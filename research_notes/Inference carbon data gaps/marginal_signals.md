# Free and public marginal grid carbon intensity signals for a carbon-aware LLM router (as of Dec 2026)

Context: `grid.py` (repo root) computes **average, production-based** intensity, `sum(gen_by_fuel * EF) / sum(gen)`, with lifecycle or direct factors. Backends are tried in this order: Electricity Maps (paid key), UK NESO, ENTSO-E and EIA. There is no import flow-tracing and no forecast. The router ranks providers by PUE × gCO2e/kWh. Nothing in `grid.py` is marginal today.

Searches and fetches were run on 2026-12-04. Some vendor pages (docs.watttime.org, app.electricitymaps.com/docs, nrel.gov) returned only a title, a 403 or a DNS error, so some details come from secondary pages. Each such case is flagged below.

## 1. WattTime free tier in 2026: what is actually free?

### Takeaway
The free "Basic" plan gives full MOER (marginal), AOER, health-damage, forecast and historical data for **CAISO_NORTH only**. It also gives a **"CO2 percentile" (0–100 relative) signal for all regions**, but only for non-commercial use. For a commercial router, the free tier offers in practice only the relative percentile signal, and the licence terms of even that are restrictive.

### Cited Findings
- WattTime Data Plans page, Basic (free) plan: "All signals & endpoints for one region: CAISO_NORTH" and "CO2 percentile, all regions". It lists global coverage of 200+ countries/territories, CO2 and Human Health signals, 2+ years of history, and 72-hour forecasts updated every 5 minutes. Analyst and Pro are "Let's talk" with no published prices. The fetched page did not render the feature checkmarks, so the per-plan feature split is uncertain. — [WattTime Data Plans](https://watttime.org/docs-dev/data-plans/)
- Newly registered users get basic scoping that "will only allow data for CAISO_NORTH", and the `/my-access` endpoint reports which regions an account can use. — [WattTime docs](https://docs.watttime.org) (via search snippet; the page body did not render in fetch); [legacy docs](https://legacy-docs.watttime.org/)
- WattTime's signal types are `co2_moer` (marginal operating emissions rate, lbs/MWh), `co2_aoer` (average, lbs/MWh) and `health_damage` (USD/MWh). WattTime positions MOER for load shifting (forecast to optimise, historical to measure reductions) and AOER for Scope 2 inventory totals. — [WattTime Data Signals](https://watttime.org/data-science/data-signals)
- Free-tier limits per a third-party review (vendor figures checked 2026-09-08): 3,000 requests per 5 minutes, one region for most endpoints. Commercial use is prohibited under the Noncommercial Agreement ("may not use the WattTime Data for any commercial application such as to develop competing products or generate profit"). Eligibility covers individuals, research, academia, education and non-profits. No price is published for paid tiers. — [GreenCalculus free carbon APIs guide](https://greencalculus.com/guides/free-carbon-apis/). This is a secondary source that promotes its own API, so verify against WattTime's terms.

### Inferences
- The "CO2 percentile, all regions" signal is a **within-region relative index** (where now sits in the region's recent or forecast distribution). It is fine for *temporal* shifting within one region. It is **not comparable across regions**, so it cannot directly feed a router that ranks providers by PUE × gCO2e/kWh. A 20th-percentile hour in a coal-heavy region can still be dirtier in absolute terms than an 80th-percentile hour in a hydro region.
- A commercial deployment of token-trace would need a paid WattTime licence, or must stay a non-commercial or research tool, to use any WattTime data legally.

### Gaps
- I could not read the live docs.watttime.org text, because the page rendered only its title. So the exact endpoint name for the percentile signal (historically `/v3/signal-index`) and its 2026 availability are unconfirmed.
- No 2026 list prices for Analyst or Pro.

## 2. Electricity Maps: marginal signal and free tier in 2026

### Takeaway
Electricity Maps **discontinued its marginal emissions product (stated as 2024 in one place, 2025 in another)** and now argues against marginal signals. Its free access has narrowed to academics and Home Assistant users, with a 14-day trial for everyone else. There is no free or paid Electricity Maps marginal signal in 2026.

### Cited Findings
- An editor's note on the May 2024 marginal-signals research post says "we no longer offer marginal signals due to their major limitations", citing "incompatibility with regulation". The page was last updated 14/01/2025. — [Electricity Maps: Our latest research on marginal emission factors](https://www.electricitymaps.com/blog/innovations-marginal-signals)
- The "About marginal emissions" API guide says the company decided to discontinue the marginal offering in 2025, and argues that verifiable location-based flow-traced factors are superior. The guide's body was not fetched (403), so this comes from a search snippet. A blog snippet says 2024, so the two dates conflict. — [EM guide: About marginal emissions](https://app.electricitymaps.com/docs/guides/about-marginal-emissions)
- The former methodology used two ML models (marginal mix, then marginal emissions) plus flow tracing. — [EM blog: ML marginal carbon intensity](https://electricitymaps.com/blog/marginal-carbon-intensity-of-electricity-with-machine-learning) (search snippet)
- EM's arguments against marginal signals for real-time decisions:
  - The marginal unit is usually fossil, so the signal "doesn't change when the wind blows or the sun shines" unless renewables are curtailed.
  - There is no ground truth, so it is "difficult to assess the extent to which a marginal signal is correct".
  - Short-run optimisation "might lead to less renewables ... being installed".
  - The average signal is "a better proxy for long-term impact" in most situations.
  - Exceptions it concedes: marginal is useful when renewables are curtailed.

  The post was published 2022-06-06 and updated 2025-01-14. — [EM: Marginal vs average for real-time decision making](https://www.electricitymaps.com/blog/marginal-vs-average-real-time-decision-making)
- Free tier, 2026: `electricitymaps.com/free-tier` now 308-redirects to a Home Assistant signup page (observed 2026-12-04). — [electricitymaps.com/free-tier](https://electricitymaps.com/free-tier)
- A third-party review (checked 2026-09-08) says free access is "now restricted to academics and Home Assistant users rather than open to all", the 14-day trial is the only commercial option, carbon intensity is priced at €6,000 per country per year, and co2signal.com now redirects to Electricity Maps. — [GreenCalculus guide](https://greencalculus.com/guides/free-carbon-apis/)
- Search snippets mention a free "Carbon Intensity Level" API that returns high/moderate/low rather than gCO2/kWh, and Home Assistant keys limited to 50 requests per hour for one zone. These were not verified on a primary page. — [Green Web Foundation](https://www.thegreenwebfoundation.org/?p=11091); [Home Assistant co2signal](https://www.home-assistant.io/components/sensor.co2signal/)

### Inferences
- `grid.py`'s first backend (EM with a paid key) can only ever return average (flow-traced, consumption-based) intensity. That is actually a step up from `grid.py`'s own production-based reconstruction, but it is not marginal.

### Gaps
- Exact 2026 free-tier quotas from a primary EM page (the portal docs returned 403).
- Whether EM still sells historical marginal data to legacy customers.

## 3. UK NESO Carbon Intensity API: is there a marginal signal?

### Takeaway
No. The NESO Carbon Intensity API (carbonintensity.org.uk) publishes **average** national and regional intensity at 30-minute resolution, with a 96h+ forecast. It has no marginal endpoint. GB marginal factors exist only in academic work.

### Cited Findings
- The API provides an "indicative trend of regional carbon intensity" for GB 96+ hours ahead, covering CO2 from generation only. The regional method uses a reduced network model to estimate CO2 transfers between regions, and embedded generators without metering are not yet covered. — [carbonintensity.org.uk](https://carbonintensity.org.uk/); [NESO regional methodology](https://www.neso.energy/data-portal/regional-carbon-intensity-forecast/regional_carbon_intensity_forecast_methodology); [NESO national methodology](https://www.neso.energy/data-portal/national-carbon-intensity-forecast/national_carbon_intensity_forecast_methodology)
- NESO publishes a separate "carbon intensity of balancing actions" dataset, with its own methodology. Balancing actions are re-dispatch, which is arguably closer to a short-run marginal concept, but it is not marketed as a MEF. — [NESO: carbon intensity balancing actions methodology](https://www.neso.energy/data-portal/carbon-intensity-balancing-actions/carbon_intensity_balancing_actions_methodology)
- A NESO innovation project acknowledges that its fossil-plant intensity uses "a simplistic calculation" that misses inter- and intra-generator variability. — [NESO Carbon Intensity Modelling](https://www.neso.energy/about/innovation/our-innovation-projects/carbon-intensity-modelling)
- Academic GB MEFs: an Imperial College paper estimates MEFs by identifying the stations that change output in response to changes in wind. — [Imperial (Spiral) PDF](https://spiral.imperial.ac.uk/bitstream/10044/1/63482/2/08469873.pdf)

### Inferences
- The balancing-actions dataset might serve as a free GB "consequential-ish" research signal. It would need evaluation before use, because it describes system-operator actions rather than load response.

### Gaps
- Whether the balancing-actions dataset is real-time and how it is licensed (methodology page only seen via search).

## 4. Other marginal / consequential sources: catalogue

### Takeaway
No source offers **free, real-time, multi-region, commercially usable** short-run marginal intensity in 2026. The free marginal options are:
- **NREL Cambium:** modelled, hourly, US, projected SRMER and LRMER, open data.
- **EPA AVERT:** US, annual avoided-emission rates by region, plus a downloadable hourly model.
- **Open-source merit-order tools** for Europe, such as `elmada` over ENTSO-E.
- **WattTime percentile:** relative only, non-commercial.

Real-time absolute MOER is paid: WattTime, and Singularity's API (pricing not found).

### Catalogue table

| Source | Signal type / methodology | Coverage | Resolution | RT / forecast / historical | Access | Licence / cost (date) | (a) Real-time routing | (b) Accounting |
|---|---|---|---|---|---|---|---|---|
| WattTime MOER | Short-run marginal, empirical/statistical MOER (`co2_moer`) | 200+ countries/territories; free = CAISO_NORTH only | 5-min; 72h forecast | All three | REST API | Free Basic: CAISO_NORTH + percentile everywhere, non-commercial; paid tiers unpriced (2026) | Best-in-class signal, but paid outside CAISO_NORTH | Supports GHGP Project Protocol / impact claims, not Scope 2 inventory |
| WattTime CO2 percentile | Relative 0–100 index of MOER within a region | All regions | 5-min | RT + forecast | REST API | Free, non-commercial (2026) | Temporal shifting only; not cross-region comparable | No |
| Electricity Maps marginal | ML-estimated marginal + flow tracing | Formerly global | Hourly | Discontinued | n/a | Discontinued 2024/2025 | n/a | n/a |
| UK NESO API | Average (not marginal) | GB national + 14 regions | 30-min, 96h+ forecast | RT + forecast + historical | REST, no key | Free | Average only | Location-based |
| NREL Cambium (2024 release, 5th annual) | Modelled (ReEDS capacity expansion + PLEXOS-type dispatch); hourly AER, SRMER, LRMER; scenarios through 2050 | US (contiguous), GEA regions / states / BAs | Hourly | Projections only (not real-time) | Scenario Viewer download; Zenodo archive (~6.6 GB); workbooks DOI 10.7799/2560791 | Free public data | Not real-time. Could serve as a static hour-of-day × month marginal lookup for US regions | Strong for consequential / long-run decisions (e.g. siting) |
| EPA AVERT | Statistical dispatch model, marginal avoided-emission rates | US, 14 AVERT regions | Annual rates by technology; hourly in model | Historical (2007–2023; v4.3 data 2017–2023) | Excel / web edition download | Free, US government | No | Avoided-emissions estimates (EE/RE projects) |
| Singularity Energy Grid Carbon API | Generated, consumed and **marginal** intensity; 48h forecast | US + Canadian ISOs / BAs | Hourly | RT + forecast + historical | REST API | Pricing / free tier not found | Possible (US/CA) if affordable | Yes (consumed / flow-traced) |
| Singularity Open Grid Emissions (OGE) | Average (generated + consumed), plant-level | US BAs | Hourly | Historical (2005–2022 in v0.5.0) | Zenodo / GitHub, MIT code | Free | No (historical) | Yes, location-based |
| `elmada` (Python) | Merit-order simulation MEFs + grid-mix EFs from ENTSO-E + prices | European countries | Hourly | Historical (2017–present); needs ENTSO-E key | PyPI package | Open source | Could compute a near-RT MEF proxy from the ENTSO-E data `grid.py` already pulls | Research-grade only |
| Academic EU MEF methods (e.g. arXiv 2412.17379) | Energy-system model + statistical MEF | Europe | Hourly | Historical | Papers | — | No | Research |
| Carbon Aware SDK (GSF) | Aggregator, not a data source | Depends on backend | — | — | WattTime, ElectricityMaps, ElectricityMapsFree, JSON | Open source | Marginal only via WattTime | — |
| OpenElectricity (AU, ex-OpenNEM) | Average; facility-specific factors incl. AEMO, Scope 1 operational | Australian NEM + WEM | 5-min (NEM) | RT + historical | API + Python client | Licence not confirmed | Average only | Location-based |

### Cited Findings
- Cambium: hourly modelled data for "forward-looking analysis and decision support", projections through 2050, 2024 edition = fifth annual release, downloadable via the Scenario Viewer. NREL now also uses the nlr.gov domain. — [NLR Cambium](https://www.nlr.gov/analysis/cambium)
- Cambium 2024 full datasets are archived on Zenodo (v1.0.0, 2025-01-06, ~6.6 GB). Workbooks are at DOI 10.7799/2560791. The 2024 documentation (NREL/TP-6A40-93005, April 2025) defines SRMER. — [Zenodo 18036226](https://zenodo.org/records/18036226); [Cambium 2024 workbooks](https://data.nrel.gov/submissions/289); [Cambium 2024 documentation PDF](https://www.nrel.gov/docs/fy25osti/93005.pdf)
- LRMER definition: "emissions per unit change in consumption while accounting for how the change in demand affects both the operation and the structure of the grid". SRMER holds grid assets fixed. Gagnon & Cole (iScience, March 2022) find that LRMER predicts the emissions induced by interventions better than SRMER or average rates. — [Gagnon & Cole 2022 (NREL PDF)](https://nrel.gov/docs/fy22osti/80472.pdf); [DOAJ record](https://doaj.org/article/bbeb4d08a00642b3b7f6f0d9d0ab38d6)
- AVERT: marginal emission rates for each AVERT region and a national weighted average, for 2007–2023. The latest update found is April 2024. AVERT v4.3 data covers 2017–2023, rates are by technology (wind, PV, PV+storage, EE), and the model itself produces hourly marginal emissions for CO2, NOx, SO2, PM2.5, VOCs and NH3. — [EPA AVERT avoided emission rates (Jan 2025 snapshot)](https://19january2025snapshot.epa.gov/avert/avoided-emission-rates-generated-avert/index.html); [AVERT user manual v4.3](https://www.epa.gov/system/files/documents/2024-04/avert-user-manual-v4.3.pdf)
- Singularity Grid Carbon API: hourly, location-specific generated, consumed and marginal intensity, fuel mix and 48h forecasts across US and Canadian ISOs/BAs. OGE is free and open, with MIT-licensed code and Zenodo releases. — [apis.io Singularity](https://apis.io/providers/singularity-energy/); [OGE GitHub](https://www.github.com/singularity-energy/open-grid-emissions); [OGE Zenodo v0.5.0](https://zenodo.org/records/10909484)
- `elmada`: "grid mix emission factors and approximations using merit order based simulations which allow also for the calculation of marginal emission factors", using ENTSO-E data from 2017 to present. — [elmada on PyPI](https://pypi.org/project/elmada)
- Carbon Aware SDK sources: WattTime, ElectricityMaps, ElectricityMapsFree (emissions only, no forecast; "only two of the seven endpoints" supported) and JSON. — [GSF Carbon Aware SDK: data sources](https://carbon-aware-sdk.greensoftware.foundation/docs/architecture/data-sources); [Selecting a data source](https://carbon-aware-sdk.greensoftware.foundation/docs/tutorial-extras/selecting-a-data-source)
- OpenElectricity computes emissions with facility-specific intensity factors (sources include AEMO), covering operational / Scope 1 only, exposed via API. — [OpenElectricity: Understanding emissions data](https://docs.openelectricity.org.au/guides/emissions)
- The IEA "Real-Time Emissions Factors" product page says "This product can no longer be purchased/renewed". — [IEA RTEF](https://www.iea.org/data-and-statistics/data-product/real-time-emissions-factors)

### Inferences
- **The cheapest credible marginal upgrade for `grid.py`** has two parts:
  - For US zones, load Cambium hourly SRMER and LRMER for the current year (mid-case scenario) as a static lookup keyed by (region, month, hour). It is free, documented and peer-reviewed, but projected rather than observed.
  - For EU zones, compute a merit-order MEF proxy from the ENTSO-E generation-by-type data `grid.py` already fetches. One option is to regress Δemissions on Δload across consecutive intervals per zone, following the Hawkes / Siler-Evans approach, or to use `elmada`.

  Label both as "modelled marginal" and keep average as the default.
- For the router's **cross-region ranking**, the relevant question is which region's grid absorbs the marginal load. Only absolute marginal values (Cambium, WattTime MOER, Singularity) support that. Percentile indices do not.

### Gaps
- Singularity API pricing or free tier: not found.
- REsurety Locational Marginal Emissions (LME): I did not reach a primary source in this pass. It is believed to be a nodal, commercial product built on ISO LMP data (not free), but this is unverified.
- Grid Status: I found no source confirming any emissions or marginal-emissions product or its pricing.
- Google CFE%: hourly carbon-free-energy percentages per Google Cloud region are published, but I did not fetch the source in this pass. CFE% is an average / attributional measure, not marginal.
- AEMO: I found no evidence of an AEMO-published marginal emissions signal.
- Whether a newer AVERT release (2024 data) exists. The snapshot only showed data through 2023.

## 5. Academic and standards debate: average vs marginal for load shifting

### Takeaway
The debate is unresolved and has moved **against short-run MOER** since 2024:
- Electricity Maps dropped its marginal product.
- Wiesner & Kao (SIGMETRICS CarbonMetrics '25) call MCI "neither reliable nor actionable".
- NREL argues LRMER beats SRMER for structural decisions.
- The GHG Protocol is putting real-world-impact (consequential) claims into a **separate "GHG Impact Statement"** rather than the Scope 2 inventory. The final standard is slated for Q4 2028.

Most carbon-aware computing systems papers use **average** intensity, mainly because the data is available.

### Cited Findings
- **GHG Protocol Scope 2 (status 2026-10-16):**
  - The consultation ran 2025-10-20 to 2026-01-31 and proposed hourly matching plus deliverability for the market-based method.
  - In September 2026 the ISB set a direction for a **dual market-based method**: Method 1 (hourly matching, deliverability, incrementality) and Method 2 (the 2015 rules, allowed until a TBD date, after which Method 1 is required where quality data exist).
  - The Actions and Market Instruments (AMI) workstream proposes a multi-statement framework, including a **"GHG Impact Statement – for reporting the real-world emissions impacts of a company's actions"**.
  - A consolidated public consultation is slated for **Q2 2027**, and the joint GHG Protocol–ISO Corporate Standard for **Q4 2028**.

  — [GHGP Scope 2 Market-based Method Update, 16 Oct 2026 (PDF)](https://ghgprotocol.org/sites/default/files/2026-10/S2-Market-Based-Method-Update-20261006.pdf)
- A separate GHGP consultation on electricity-sector consequential (avoided-emissions) accounting ran alongside Scope 2. Its outcome was not found. — [GHGP release: public consultations on Scope 2 and electricity-sector consequential](https://ghgprotocol.org/index%2ephp/blog/release-ghg-protocol-opens-public-consultations-scope-2-and-electricity-sector-consequential); [Feedback summary 2026-08-25](https://ghgprotocol.org/sites/default/files/2026-08/S2-PublicConsultationSummaryofFeedback-2026.08.25.pdf)
- **Wiesner & Kao (2025)**, "Moving Beyond Marginal Carbon Intensity: A Poor Metric for Both Carbon Accounting and Grid Flexibility" (CarbonMetrics @ ACM SIGMETRICS '25):
  - MCI suffers from non-observability, "reliance on opaque predictive models" and lack of verifiability.
  - It misses curtailment caused by high-carbon sources and "offers no insight into the quantity of available excess power".
  - The authors propose excess-power reporting, storage / stability modelling and granular certificates instead.

  — [arXiv 2507.11377](https://arxiv.org/abs/2507.11377)
- **Wiesner et al. (2021), "Let's Wait Awhile"** (temporal shifting) notes that Google's CICS had demonstrated the approach but that no public insight into its potential existed. — [arXiv 2110.13234](https://arxiv.org/abs/2110.13234)
- **Sukprasert et al. (EuroSys '24), "On the Limitations of Carbon-Aware Temporal and Spatial Workload Shifting in the Cloud":**
  - 123 regions, using Electricity Maps (average) data.
  - Simple policies capture most of the gains.
  - Spatial shifting gains are limited when regional rankings rarely change.
  - Benefits shrink as grids decarbonise.
  - It defines average = attributional and marginal = consequential.

  — [arXiv 2306.06502](https://arxiv.org/abs/2306.06502); [EuroSys PDF](https://lass.cs.umass.edu/papers/pdf/eurosys24-shiftinglimitations.pdf)
- **Google, "Carbon-Aware Computing for Datacenters"** (Radovanovic et al., 2021) uses next-day carbon intensity forecasts. The abstract does not state average vs marginal or the provider. — [arXiv 2106.11750](https://arxiv.org/abs/2106.11750)
- Electricity Maps cites a PNAS study showing that US marginal emissions have *increased* even as the grid got cleaner. It uses this to argue that short-run marginal signals can diverge from decarbonisation trends. — [EM blog](https://www.electricitymaps.com/blog/marginal-vs-average-real-time-decision-making)
- Gagnon & Cole: SRMER ignores structural (build-out) effects. LRMER is preferred for long-lived decisions such as siting. — [NREL PDF](https://nrel.gov/docs/fy22osti/80472.pdf)

### Inferences
- For token-trace:
  - (a) **Real-time routing**, a short-run operational decision: short-run marginal is theoretically the "right" signal for the instantaneous consequence of moving a request, but it is unverifiable, paid, and in many hours flat (fossil on the margin everywhere). Average intensity remains the defensible free default and matches what most systems papers use.
  - (b) **Accounting / reporting**: use location-based average (Scope 2 inventory). Any "avoided emissions from routing" claim belongs in a consequential "impact statement" style disclosure, using a documented marginal factor (Cambium LRMER/SRMER for the US, WattTime MOER if licensed), and should be reported separately from the inventory.
- A defensible design is to report both:
  - rank on average (current behaviour)
  - optionally show a "marginal sensitivity" column (Cambium SRMER/LRMER for US zones; ENTSO-E-derived MEF proxy for the EU)
  - flag disagreement between the two rankings

  This mirrors the GHGP direction of separating inventory from impact.
- LLM inference routing is *spatial* shifting of mostly latency-sensitive work. Per Sukprasert et al., gains depend on rankings changing over time. If regional rankings are stable, the average-vs-marginal choice matters more than real-time freshness.

### Gaps
- Signal choices of CarbonScaler (Hanafy et al., 2023) and CarbonServe / other LLM-serving carbon papers were not verified in this pass. My recollection is that CarbonScaler used Electricity Maps average data, but this is unconfirmed.
- The final GHGP decisions on consequential / avoided-emissions methodology (the AMI "GHG Impact Statement" details) are not yet published. The next milestone is the consolidated consultation in Q2 2027.
- No peer-reviewed head-to-head validation of WattTime MOER accuracy was found in this pass.
