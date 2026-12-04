# PUE values and behind-the-meter (BTM) fossil generation at LLM-inference data centres

Research date: 2026-12-04. Context: `data/provider_zones.json` has a published `pue` for only Amazon Bedrock (1.15), Google / Google AI Studio (1.09), Azure (1.18) and Claude Platform on AWS (1.15). Every other provider uses a default 1.10–1.56 band (mid 1.25). `btm_power: true` is set only for xAI. Several values in the repo are now out of date. See the summary table at the end of Q1.

## Q1. Published PUE by operator (hyperscalers, neoclouds, colos, Chinese clouds)

### Takeaway
Hyperscalers publish measured annual fleet PUE in the 1.08–1.17 range: Google 1.09, Meta 1.08, AWS 1.14, Microsoft 1.17. Google also publishes per-campus trailing-twelve-month (TTM) values (1.04–1.15), and AWS publishes per-country values. Colos report 1.24–1.39. Chinese clouds report 1.19–1.25. Most GPU neoclouds and inference-chip companies publish nothing. The exceptions are Nebius (measured 1.25 portfolio, 1.20 Finland, 1.23 France), Crusoe (design 1.2–1.4 at Abilene) and Applied Digital (design 1.18). The repo's AWS (1.15) and Azure (1.18) values should be updated to 1.14 and 1.17.

### Cited Findings

**Hyperscalers**
- Google: 2025 fleet-wide average PUE was 1.09. The Google page says Google uses "83% less overhead energy than the industry average." — [Google Data Centers: operating sustainably](https://www.datacenters.google/operating-sustainably); [Google 2026 Environmental Report blog](https://blog.google/company-news/outreach-and-initiatives/sustainability/2026-environmental-report/)
- Google per-campus TTM PUE for Q2 2026 (measured, only for campuses with ≥12 months of data). Fleet TTM 1.09. Campus values:
  - US: Berkeley County SC 1.10; Bristow VA 1.09; Columbus OH 1.06; Lancaster OH 1.04; New Albany OH 1.07; Council Bluffs IA 1.11 / 1.08; Douglas County GA 1.09; Henderson NV 1.09; Jackson County AL 1.11; Lenoir NC 1.10; Loudoun County VA 1.08 / 1.08; Mayes County (Pryor) OK 1.11; Midlothian TX 1.11; Montgomery County TN 1.09; Omaha NE 1.05; Papillion NE 1.09; Storey County NV 1.15; The Dalles OR 1.10 / 1.06 / 1.08.
  - Europe: Dublin 1.08; Eemshaven NL 1.07; Fredericia DK 1.06; Hamina FI 1.09; St Ghislain BE 1.08.
  - Asia / LatAm: Changhua TW 1.13; Inzai JP 1.10; Quilicura CL 1.08; Singapore 1.12 / 1.15.
  - No TTM value yet for Fort Wayne IN, Mesa AZ or Red Oak TX.
  - Source: [Google Data Centers: efficiency](https://datacenters.google/efficiency/)
- Microsoft: global PUE 1.16 in FY24 (Jul 2023–Jun 2024) and 1.17 in FY25. By region: Americas 1.16 / 1.16; EMEA 1.16 / 1.16; APAC 1.25 / 1.28. These cover data centres "operational for 12 months at the time of calculation", i.e. measured annual. No design PUE and no per-country figures are given. — [Microsoft datacenter efficiency](https://datacenters.microsoft.com/sustainability/efficiency/)
- AWS: "In 2025, our data centers reported an average global PUE of 1.14 which is an improvement compared to 1.15 reported in 2024." The same summary compares this with a "public cloud industry average of 1.25" — [AWS data centers sustainability](https://aws.amazon.com/sustainability/data-centers/); [2025 AWS summary](https://sustainability.aboutamazon.com/2025-aws-summary.pdf)
- AWS per-country 2025 averages: Spain 1.06 (2024: 1.07); Stockholm 1.09 (2023 1.12, 2024 1.10); London 1.23; Frankfurt 1.24 (2023 1.33, 2024 1.35); Paris 1.35. The best European site was 1.04 in 2023/2024, with no 2025 value given. — [AWS fact sheet Spain](https://sustainability.aboutamazon.com/aws-sustainability-fact-sheets/aws-fact-sheet-spain.pdf); [Sweden](https://sustainability.aboutamazon.com/aws-sustainability-fact-sheets/aws-fact-sheet-sweden.pdf); [UK](https://sustainability.aboutamazon.com/aws-sustainability-fact-sheets/aws-fact-sheet-united-kingdom.pdf); [Germany](https://sustainability.aboutamazon.com/aws-sustainability-fact-sheets/aws-fact-sheet-germany.pdf); [France](https://sustainability.aboutamazon.com/aws-sustainability-fact-sheets/aws-fact-sheet-france.pdf). Other fact sheets (Ireland, Italy, Switzerland, Georgia) exist in the same folder but were not read.
- Meta: fleet PUE was 1.10, 1.09, 1.08, 1.08 and 1.08 for 2020–2024, so FY2024 = 1.08 (measured annual) — [Meta 2025 Environmental Data Index](https://sustainability.atmeta.com/asset/2025-environmental-data-index). A newer Meta report covering 2025 reportedly says electricity use rose 35%. Its PUE was not verified. — [TNW](https://thenextweb.com/news/meta-net-zero-2030-emissions-45-percent-ai-data-centres)
- Oracle OCI: no published fleet or site PUE was found. A search of Oracle-related sources returned only capacity trackers. — [AI Data Center Operators List](https://aidatacenterindex.com/operators/) (no PUE)

**GPU neoclouds and AI-factory builders**
- Nebius, 2025, measured annual (commissioning months excluded):
  - Portfolio weighted-average PUE 1.25 across 7 sites, weighted by IT load.
  - Finland-1 (Mäntsälä, own site) annual average 1.20; best month 1.15.
  - France-1 (Paris, colocation) 1.23.
  - Iceland-1, UK-1, New Jersey-1 and Missouri-1 are included in the average but not disclosed individually.
  - Colocation PUE "is reported by the partner… may reflect either metered facility performance or a contractual PUE parameter."
  - The report cites a "global average PUE of 1.54 (Uptime Institute 2025)" and says hyperscalers report "global portfolio averages in the range of 1.09–1.16."
  - Source: [Nebius 2025 Sustainability Report (PDF)](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- Nebius also reported a 2024 average PUE of 1.3, per secondary coverage. — [Computing: sustainability mirage at the heart of neocloud](https://www.computing.co.uk/research/2026/sustainability-mirage-heart-of-neocloud) (secondary; it also disputes how plausible Nebius's emissions claims are)
- Crusoe: the Abilene (Stargate) campus "was built to an annualized design PUE of 1.2 to 1.4". The 2026 Project Sustainability Requirements tighten this to 1.1–1.25 (design). No measured PUE is published. — [Crusoe 2025 impact report blog](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report); [Crusoe 2025 Impact Report PDF](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)
- Applied Digital: Polaris Forge 2 (Harwood ND) is "engineered for a projected PUE of 1.18" (design). Polaris Forge 1 (Ellendale ND) is also listed at a projected 1.18 and is leased to CoreWeave. — [Applied Digital 8-K Oct 2025](https://ir.applieddigital.com/sec-filings/all-sec-filings/content/0001144879-25-000076/0001144879-25-000076.pdf); [Compute Atlas: Polaris Forge 1](https://www.compute-atlas.com/facilities/applied-digital-polaris-forge-1-ellendale-nd)
- CoreWeave: no standalone ESG report. The 2025 annual report has only a small sustainability section, and no PUE was found. One analysis says neither CoreWeave nor Nscale publishes ESG data. — [Computing](https://www.computing.co.uk/research/2026/sustainability-mirage-heart-of-neocloud); [DCD: the neocloud approach to sustainability](https://www.datacenterdynamics.com/en/analysis/the-neocloud-approach-to-sustainability/) (403, not read)

**Colocation and regional clouds**
- Equinix: annual average global PUE 1.37 in 2025, 1.39 in 2024, target 1.33 by 2030 (measured annual). — [Equinix sustainability annual report](https://www.equinix.com/about/sustainability/annual-report); [Equinix 2025 Sustainability Report PDF](https://d1io3yog0oux5.cloudfront.net/_dd4537fcab139e43b5bb871d20079fe3/equinix/db/2197/27037/file/Equinix-Inc_2025_Sustainability-Report.pdf)
- Digital Realty: 2025 PUE 1.38 globally and 1.31 in EMEA (measured). The six data centres delivered in 2025 had an average design PUE of 1.20. — [Digital Realty 2025 Impact Report press release (27 May 2026)](https://www.digitalrealty.com/about/newsroom/press-releases/30251/digital-realty-publishes-2025-impact-report-highlighting-sustainability-progress)
- OVHcloud: group PUE 1.24 for FY2025, 1.26 for FY2024 and 1.29 for FY2023. The PDF table is hard to parse, so verify per-site rows in the file. — [OVHcloud KPIs FY25](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf)
- Hetzner: a PUE of 1.13 is cited only by third-party sites. No Hetzner primary source was found. — [sustysubs: Hetzner](https://www.sustysubs.net/alternatives/hetzner/) (unverified)

**Chinese clouds**
- Alibaba: self-built data centres averaged PUE 1.190 in FY2025 (year to Mar 2025). The series for FY2022–FY2025 is 1.247, 1.215, 1.200, 1.190. Leased data centres averaged 1.253 in FY2025. — [Alibaba Form 6-K FY2025 ESG](https://www.sec.gov/Archives/edgar/data/1577552/000110465925062815/tm2519164d1_ex99-2.pdf)
- Tencent: owned data centres averaged PUE 1.246 in CY2025 (1.257 in 2024), under a target of 1.250. — [Tencent ESG Report 2025](https://static.www.tencent.com/uploads/2026/04/09/34cdfa7393ee49cd5677b28f38c68d74.pdf)

**Industry baseline**
- Uptime Institute 2025 global survey average PUE: 1.54 — cited in the [Nebius 2025 report](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z) and [Datacenter Knowledge](https://datacenterknowledge.com/sustainability/google-says-ai-is-outrunning-grid-decarbonization)

**Summary table**

| Operator | Site | PUE | Year | Type | Power source / BTM | Source |
|---|---|---|---|---|---|---|
| Google | Fleet | 1.09 | 2025 | measured annual (TTM) | grid + PPAs | [link](https://datacenters.google/efficiency/) |
| Google | Council Bluffs IA | 1.11 / 1.08 | TTM Q2 2026 | measured | grid | [link](https://datacenters.google/efficiency/) |
| Google | Hamina FI / St Ghislain BE / Eemshaven NL | 1.09 / 1.08 / 1.07 | TTM Q2 2026 | measured | grid | [link](https://datacenters.google/efficiency/) |
| Google | Columbus / Lancaster / New Albany OH | 1.06 / 1.04 / 1.07 | TTM Q2 2026 | measured | grid (PJM) | [link](https://datacenters.google/efficiency/) |
| Google | Singapore (2 sites) | 1.12 / 1.15 | TTM Q2 2026 | measured | grid | [link](https://datacenters.google/efficiency/) |
| Microsoft | Global | 1.17 (FY24 1.16) | FY25 | measured annual | grid + PPAs | [link](https://datacenters.microsoft.com/sustainability/efficiency/) |
| Microsoft | Americas / EMEA / APAC | 1.16 / 1.16 / 1.28 | FY25 | measured annual | grid | [link](https://datacenters.microsoft.com/sustainability/efficiency/) |
| AWS | Global | 1.14 (2024 1.15) | 2025 | measured annual | grid + PPAs | [link](https://aws.amazon.com/sustainability/data-centers/) |
| AWS | Spain / Stockholm / London / Frankfurt / Paris | 1.06 / 1.09 / 1.23 / 1.24 / 1.35 | 2025 | measured annual | grid | AWS fact sheets (above) |
| Meta | Fleet | 1.08 | 2024 | measured annual | grid; Hyperion LA is supplied by dedicated utility gas plants (see Q2) | [link](https://sustainability.atmeta.com/asset/2025-environmental-data-index) |
| Oracle OCI | — | not published | — | — | VoltaGrid 2.3 GW gas deal; trucked gas at Shackelford (Q2) | — |
| Nebius | Portfolio (7 sites) | 1.25 (2024 ~1.3) | 2025 | measured annual, colo partly contractual | 80% low-carbon; limited on-site gas from late 2025 (site not named); 328 MW Bloom fuel cells (gas) contracted 2026 for its first US deployment | [link](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z) |
| Nebius | Finland-1 Mäntsälä | 1.20 (best month 1.15) | 2025 | measured annual | FI grid (95% low-carbon), 100% PPA from mid-2026 | same |
| Nebius | France-1 Paris (colo) | 1.23 | 2025 | partner-reported | FR grid | same |
| Crusoe | Abilene TX (Stargate / OpenAI-Oracle) | 1.2–1.4 | 2025 | design | ERCOT plus on-site GE LM2500XPRESS and Titan 350 gas turbines (bridge, then backup) | [link](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report) |
| Applied Digital | Polaris Forge 1 & 2, ND (CoreWeave tenant at PF1) | 1.18 | 2025 | design | grid (ND) | [link](https://ir.applieddigital.com/sec-filings/all-sec-filings/content/0001144879-25-000076/0001144879-25-000076.pdf) |
| CoreWeave | — | not published | — | — | none found | — |
| xAI | Colossus 1 Memphis / Colossus 2 Southaven | not published | — | — | on-site gas turbines (see Q2) | Q2 |
| Equinix | Global | 1.37 (2024 1.39) | 2025 | measured annual | grid; 96% renewable coverage | [link](https://www.equinix.com/about/sustainability/annual-report) |
| Digital Realty | Global / EMEA / new builds | 1.38 / 1.31 / 1.20 | 2025 | measured / measured / design | grid | [link](https://www.digitalrealty.com/about/newsroom/press-releases/30251/digital-realty-publishes-2025-impact-report-highlighting-sustainability-progress) |
| OVHcloud | Group | 1.24 | FY2025 | measured annual | grid | [link](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf) |
| Hetzner | — | 1.13 (unverified) | ? | ? | grid | [link](https://www.sustysubs.net/alternatives/hetzner/) |
| Alibaba Cloud | Self-built / leased | 1.190 / 1.253 | FY2025 (to Mar 2025) | measured annual | CN grid; 64% clean electricity | [link](https://www.sec.gov/Archives/edgar/data/1577552/000110465925062815/tm2519164d1_ex99-2.pdf) |
| Tencent | Owned DCs | 1.246 | 2025 | measured annual | CN grid; 82.9% renewable in owned DCs | [link](https://static.www.tencent.com/uploads/2026/04/09/34cdfa7393ee49cd5677b28f38c68d74.pdf) |
| Industry avg | Uptime survey | 1.54 | 2025 | survey | — | [link](https://datacenterknowledge.com/sustainability/google-says-ai-is-outrunning-grid-decarbonization) |

### Inferences
- **Update the repo's hyperscaler values:**
  - AWS: 1.15 → 1.14 (2025).
  - Azure: 1.18 → 1.17 (FY25). 1.18 does not match either recent year (FY24 was 1.16).
  - Google: 1.09 unchanged.
  - Meta 1.08 could be added if any OpenRouter provider maps to Meta.
  - Google's per-campus table lets the `gcp:` zones be refined. For example, us-central1 (Council Bluffs) 1.08–1.11; europe-west1 (St Ghislain) 1.08; us-east5 (Columbus) 1.04–1.07.
- **Recommended default PUE bands by operator class** (min / mid / max, for a range estimator):
  - **Hyperscaler, own facility:** 1.06 / 1.12 / 1.20. Fleets are 1.08–1.17 measured; Google campuses go down to 1.04; MS APAC 1.28 and AWS Paris 1.35 are outliers.
  - **Hyperscaler capacity in leased colo, or an unknown region:** widen the max to 1.30.
  - **GPU neocloud on leased colo:** 1.15 / 1.25 / 1.40. Nebius measured 1.25 portfolio and 1.23 colo; Crusoe design 1.2–1.4; Digital Realty and Equinix fleets 1.37–1.38. New AI halls are better than legacy fleets: DLR new builds 1.20 design, Applied Digital 1.18 design.
  - **Liquid-cooled purpose-built AI factory:** 1.10 / 1.18 / 1.30. This rests on design values (1.18, 1.1–1.25) plus a measured-versus-design uplift. Design PUE is usually reached only at full load, and Nebius notes ramp-up months inflate PUE.
  - **Retail colo / legacy enterprise / unknown small provider:** 1.30 / 1.45 / 1.60. This is anchored on Uptime 1.54 and EU small-site data (>1.60 for ≤1 MW).
  - **Chinese hyperscale clouds:** 1.18 / 1.22 / 1.26 (Alibaba 1.19–1.25, Tencent 1.25).
- **The current repo default (1.10–1.56, mid 1.25) is reasonable for an unknown neocloud.** Classing providers would narrow it. Examples: Together, Fireworks, DeepInfra, BaseTen → neocloud; Groq, Cerebras → AI factory / colo; Alibaba, Tencent → Chinese hyperscale.

### Gaps
- **No primary PUE found for:**
  - Oracle OCI, CoreWeave, Lambda, Together, Cerebras, Groq, Scaleway, Iron Mountain, QTS, Core Scientific.
  - Volcengine/ByteDance, Huawei Cloud, Mistral/Fluidstack/Eclairion, G42/Core42/Khazna.
  - The searches returned only capacity trackers. Scaleway and Iron Mountain publish sustainability reports that may contain PUE but were not reached in this session.
- **Hetzner's 1.13 is unverified.**
- **The Meta 2025 PUE (report published Nov 2026) was not checked.**
- **Google's page does not name the metering boundary in the fetched text.** Google has historically described these as TTM measured values, including all overheads.

## Q2. Which AI data centres run substantially on behind-the-meter gas, and whose inference lands there?

### Takeaway
Confirmed sites with large on-site gas generation:
- xAI Colossus 1 (Memphis, TN) and Colossus 2 (Southaven, MS): turbines are the primary or bridge supply.
- Crusoe / OpenAI–Oracle Stargate Abilene, TX: GE aeroderivative turbines, a bridge to grid, then backup.
- OpenAI / Oracle / Vantage, Shackelford County, TX: a 700 MW VoltaGrid gas microgrid, off-grid.
- Oracle's wider 2.3 GW VoltaGrid fleet in Texas.
- Nebius: small on-site gas from late 2025; 328 MW of Bloom fuel cells (gas-fed) contracted in 2026.

Meta Hyperion (Louisiana) is different. It is supplied by dedicated utility gas plants (Entergy) through the grid, not behind the meter, but its marginal supply is effectively gas.

Inference traffic that plausibly lands at these sites: xAI Grok (Colossus); OpenAI, via Stargate Abilene, which OpenAI and Oracle said serves training and inference. Other OpenRouter providers in the repo have no documented link to BTM-gas sites.

### Cited Findings
- **xAI Colossus 2, Southaven MS:** the Mississippi Environmental Quality Permit Board approved 41 permanent gas turbines (~1.2 GW) on 10 Mar 2026. About 20, or reportedly up to 27, turbines ran before the permit under a 12-month temporary authorisation. The NAACP threatened to sue. — [DCD](https://www.datacenterdynamics.com/en/news/musks-xai-gets-go-ahead-for-41-natural-gas-turbines-in-mississippi-to-power-colossus-data-centers/); [E&E News](https://www.eenews.net/articles/xai-gets-air-permit-for-unauthorized-gas-turbines/)
- **xAI Colossus 1, Memphis TN:** powered by more than 30 gas turbines for over a year before a permit was issued in July 2025. Tom's Hardware says the permit covered 15 turbines, so sources conflict on the count. — [Tom's Hardware](https://tomshardware.com/tech-industry/xai-pushes-power-strategy-towards-1gw-ai-factory); [NBC](https://www.nbcsandiego.com/news/business/money-report/musks-xai-scores-permit-for-gas-burning-turbines-to-power-grok-supercomputer-in-memphis/3861835); [Inside Climate News](https://insideclimatenews.org/?p=97138)
- **Crusoe / Stargate Abilene TX:**
  - GE Vernova booked 10 LM2500XPRESS units in Dec 2024 and 19 more in Q2 2025, giving 29 units and "nearly 1GW". At the Texas site the units sit "behind the meter".
  - Cleanview's permit-based count is 5 LM2500XPRESS plus Titan 350 turbines, 360 MW initial, and a further 360 MW (10 turbines) completed Jan 2026. Once the grid connection is live, the turbines shift to backup.
  - Counts conflict across sources.
  - Sources: [GE Vernova press release](https://www.gevernova.com/news/press-releases/ge-vernova-crusoe-announce-major-29-unit-aeroderivative-gas-turbine-deliver-ai-data-centers); [GE Vernova article](https://www.gevernova.com/news/articles/going-big-support-data-center-growth-rising-renewables-crusoe-ordering-flexible-gas); [Cleanview: Stargate Abilene](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene); [Tom's Hardware on SemiAnalysis](https://www.tomshardware.com/tech-industry/artificial-intelligence/openai-follows-elon-musks-lead-gas-turbines-to-be-deployed-at-its-first-stargate-site-for-additional-power)
- **Crusoe / Engine No. 1:** a separate 4.5 GW gas arrangement (GE turbines bought by Engine No. 1 and Chevron) is possibly for Stargate customers. No site is confirmed. — [DCD](https://www.datacenterdynamics.com/en/news/crusoe-secures-45gw-of-natural-gas-for-ai-data-centers-report); [Data Center Frontier](https://www.datacenterfrontier.com/hyperscale/article/55276169/crusoe-adds-45-gw-natural-gas-to-fuel-ai-expands-abilene-data-center-to-1-2-gw)
- **Oracle / VoltaGrid:**
  - About 2.3 GW of modular reciprocating-engine gas generation (up to 20 MW per node) for OCI AI data centres in Texas.
  - The OpenAI site in Shackelford County, developed by Vantage, will run on a ~700 MW VoltaGrid gas microgrid off the grid.
  - In Oct 2026 Oracle was trucking compressed gas to sites before pipelines connected.
  - Sources: [DCD](https://www.datacenterdynamics.com/en/news/voltagrid-to-supply-oracle-with-23gw-of-natural-gas-power-for-ai-data-centers/); [POWER](https://www.powermag.com/oracle-taps-voltagrid-for-2-3-gw-modular-gas-fleet-to-power-ai-data-centers-across-texas/); [Construction Owners](https://www.constructionowners.com/news/oracle-and-openai-to-power-new-texas-data-center-off-the-grid); [BigGo Finance (trucked gas)](https://finance.biggo.com/news/087cbea2-7455-4e74-99d9-dc7559dc9ca2)
- **Meta Hyperion, Richland Parish LA:**
  - Entergy had 3 gas plants approved in 2025.
  - In Mar 2026 Meta agreed to fund 7 more, giving 10 plants and more than 7 GW. Meta pays the full revenue requirement for 15 years.
  - The 7 new plants still need Louisiana PSC approval (filing Dec 2026).
  - These are utility plants on the grid, not BTM.
  - Sources: [Fortune](https://fortune.com/2026/03/27/meta-hyperion-10-gas-power-plants-louisiana-entergy/); [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-will-fund-seven-new-gas-plants-to-power-its-7gw-louisiana-data-center); [WWNO](https://www.wwno.org/investigations/2026-11-19/entergys-meta-gas-plant-costs-soar-as-utility-seeks-approval-for-seven-more); [IEEFA Nov 2026](https://ieefa.org/sites/default/files/2026-11/Entergy%27s%20Natural%20Gas%20Buildout_November%202026.pdf)
- **Nebius:**
  - 2025 Scope 1 includes "limited natural gas generation that came online toward the end of the reporting period". The site is not named; New Jersey-1 came online in 2025, which is our inference.
  - In 2026 Nebius signed with Bloom Energy for 328 MW of on-site solid-oxide fuel cells (natural-gas-fed) for "its first deployment in the US".
  - 2025 location-based intensity was 0.12 tCO2e/MWh; 80% low-carbon, 62% renewable.
  - Source: [Nebius 2025 Sustainability Report](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- **Industry scale:** Cleanview tracks 59 behind-the-meter US data centres with ~90 GW of planned self-generation capacity. The site-level list is paywalled. — [Cleanview BTM report](https://cleanview.co/reports/behind-the-meter-data-centers/full-report)
- **Microsoft:** reportedly took Crusoe's new 900 MW campus. The power source was not confirmed here. — [The Register](https://theregister.com/on-prem/2026/03/27/microsoft-lays-claim-to-crusoes-new-900-mw-dc-campus/5222886)

### Inferences
- **Keep `btm_power: true` for xAI.** Turbine counts and their share of load are uncertain, but on-site gas was the primary supply for months at both Colossus sites.
- **OpenAI:** the repo already lists US-TEX-ERCO (Abilene). Flag `btm_power: true` with a note: Abilene runs on the ERCOT grid with BTM turbines as bridge or backup; Shackelford is off-grid gas from 2027. The fraction of OpenAI inference landing in Texas is unknown.
- **Crusoe (as an OpenRouter provider):** its listed sites are Houston, Virginia, Ohio, Sparks NV, Iceland and Norway, not Abilene. Abilene is Oracle/OpenAI capacity, so Crusoe's serverless inference probably does not land on Abilene turbines. Don't flag BTM for Crusoe without evidence.
- **Cohere** runs on Oracle cloud. Oracle's gas-microgrid sites are mostly dedicated to OpenAI, so a BTM flag for Cohere is unjustified on current evidence.
- **Nebius:** consider a soft flag or note. On-site gas is small in 2025 and grows in 2026 with fuel cells at an unnamed US site.
- **Meta Hyperion:** not BTM. If Meta-hosted models are ever modelled, use MISO / Entergy-Louisiana marginal gas rather than the zone average.
- **Chinese sites:** no reports were found of BTM gas at Chinese AI data centres. The CN grid is coal-heavy, so grid intensity already dominates.

### Gaps
- No source states what share of OpenAI or xAI inference runs at BTM-powered sites, or the share of each site's annual energy that came from turbines versus grid.
- Cleanview's per-site list (59 sites) is paywalled.
- CoreWeave on-site gas: none found.
- Meta's Ohio "Prometheus" on-site gas was not searched successfully.
- No evidence was found on BTM fossil at Chinese sites.

## Q3. How should a carbon estimator treat BTM gas generation?

### Takeaway
Use a plant-type emission factor instead of the grid-zone factor for the BTM share:
- Combustion-only (stack) CO2 is about 330–370 gCO2/kWh for modern CCGT and about 470–550 gCO2/kWh for simple-cycle aeroderivative turbines and reciprocating engines.
- Lifecycle factors add roughly 25–35% for upstream gas supply and methane. The IPCC median for CCGT is 490 gCO2e/kWh (range 410–650).
- BTM sites are almost always simple-cycle or recip, so 450–650 gCO2e/kWh lifecycle is a defensible band.

### Cited Findings
- **IPCC AR5 (2014) lifecycle, gas combined cycle:** min 410, median 490, max 650 gCO2e/kWh — [Wikipedia: life-cycle GHG emissions of energy sources (IPCC AR5 Annex III table)](https://en.wikipedia.org/wiki/Life-cycle_greenhouse_gas_emissions_of_energy_sources); [LowCarbonPower](https://lowcarbonpower.org/blog/emissions)
- **Direct stack emissions:** state-of-the-art CCGTs emit about 334 kgCO2/MWh — [PMC: best practices in natural gas production… carbon footprint of electricity](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11603766/)
- **Older NREL LCA split for a gas CC plant:** plant operation 372.2 gCO2e/kWh (74.6%) and natural-gas production and distribution 124.5 gCO2e/kWh (24.9%) — [NREL (archived)](https://webarchive.library.unt.edu/eot2008/20081108103538/http://www.nrel.gov/docs/fy00osti/27715.pdf)
- **Simple cycle vs combined cycle:** simple cycle is less efficient and burns more gas per kWh. Wärtsilä uses upstream GHG of 10 gCO2e/MJ for pipeline gas and 25 gCO2e/MJ for LNG (vendor assumption). — [Wärtsilä technology comparison](https://www.wartsila.com/energy/learn-more/technology-comparison-engine-vs-aero/greenhouse-gas-emissions)
- **NETL 2014 LCA** has dedicated NGCC and gas-turbine simple-cycle (GTSC) sections. The values were not extracted in this session. — [NETL LCA of natural gas extraction and power generation](https://www.energy.gov/sites/prod/files/2019/09/f66/Life%20Cycle%20Analysis%20of%20Natural%20Gas%20Extraction%20and%20Power%20Generation%2005_29_14%20NETL.pdf)
- **Location-based vs plant factors:** Nebius reports location-based Scope 2 from grid production-mix factors. Its on-site gas is reported in Scope 1, so a grid-only estimator would miss it. — [Nebius 2025 report](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- **Lifecycle vs operational factors:** the gap between them widens when multiple life-cycle stages are included — [RSC supplementary data](https://www.rsc.org/suppdata/d3/ee/d3ee04394k/d3ee04394k1.pdf)

### Inferences
- **Derivation, to verify before use.** The EPA standard natural-gas factor is about 53.06 kgCO2/MMBtu (HHV); this was not fetched this session.
  - Aeroderivative simple-cycle (LM2500-class) heat rates are about 9,000–10,000 Btu/kWh HHV. That gives ~480–530 gCO2/kWh at the stack.
  - Modern CCGT at ~6,300–6,800 Btu/kWh gives ~335–360 g/kWh, consistent with the 334 g/kWh cited above.
  - Add ~100–150 g/kWh for upstream gas (NREL split, Wärtsilä factor) to get lifecycle values: CCGT ~450–500 (matches IPCC 490); simple-cycle and recip ~580–680.
- **Recommended BTM factor for the repo:** central 550 gCO2e/kWh lifecycle, range 450–700, for unspecified BTM turbines or engines. Use 490 (410–650) if a site is known to be combined-cycle. For Bloom SOFC on natural gas, use roughly 350–450 lifecycle. That is an inference: the electrical efficiency is higher than turbines, but it is still fossil gas.
- **Blending method:** effective intensity = f_BTM × EF_gas + (1 − f_BTM) × grid_EF, where f_BTM is unknown. Use a range of f_BTM:
  - Grid-connected sites with backup or bridge turbines (Abilene now): 0–0.5.
  - Off-grid microgrids (Shackelford; Colossus during pre-grid periods): 1.0.
- PUE multiplies whichever supply mix applies. For tracing, note that Scope 1 (on-site combustion) does not appear in location-based Scope 2 grid accounting.

### Gaps
- The NETL simple-cycle lifecycle value and the EPA/EIA heat rates for LM2500XPRESS and VoltaGrid Jenbacher engines were not retrieved. The numbers above are a derivation that needs checking against primary sources.
- Methane GWP choice (GWP100 vs GWP20) changes upstream values significantly. This was not resolved.

## Q4. Is per-site PUE now public via the EU EED data-centre database?

### Takeaway
No. Under Delegated Regulation (EU) 2024/1364, operators of data centres of 500 kW or more report PUE and other KPIs annually to the European database (first report Sep 2024, then every 15 May). The Commission publishes only aggregated data through a monthly-updated dashboard. Operators are separately required to publish their own information, but no central per-site PUE table is publicly retrievable. A Commission rating scheme with PUE classes (A ≤ 1.15 … G > 1.9) was proposed on 21 Sep 2026.

### Cited Findings
- **Delegated Regulation 2024/1364:** operators must publish their information and KPIs and send them to the European database. Reports were due 15 Sep 2024, 15 May 2025, then annually. PUE is defined in Annex III(a). — [EUR-Lex 2024/1364](https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj)
- **Commission dashboard:** presents "the aggregated data foreseen in the directive and in the annex of the delegated regulation", "updated monthly". The Commission "proposed a common rating scheme for data centres" on 21 Sep 2026. A consultation on minimum performance standards runs to 14 Dec, with a proposal planned for Q2 2027. — [European Commission: energy performance of data centres](https://energy.ec.europa.eu/topics/energy-efficiency/energy-efficiency-targets-directive-and-rules/energy-efficiency-directive/energy-performance-data-centres_en?prefLang=en)
- **Council document on the 2026 amendment:** maps PUE to efficiency classes, from A (≤ 1.15) to G (> 1.9), and amends Annexes I–IV of 2024/1364 — [Council ST-13443-2026](https://data.consilium.europa.eu/doc/document/ST-13443-2026-INIT/en/pdf)
- **Commission report (Sep 2026):** 681 data centres reported PUE values deemed reliable in the first reporting period — [Council/Parliament copy](https://www.parlament.gv.at/dokument/XXVIII/EU/92678/imfname_11674096.pdf)
- **Secondary figures:** weighted EU average PUE 1.36 across 776 facilities in 18 member states; sites of 10 MW or more average 1.21, sites of 1 MW or less above 1.60. These come from secondary sources and could not be reconciled with the 681 count. — [Moduledge](https://www.moduledge.com/blog/eu-data-center-regulations-2026); [Axis Intelligence](https://axis-intelligence.com/europe-data-center-statistics/)

### Inferences
- **Per-site EU PUE must come from operators' own publications** (AWS country fact sheets, Google campus table, OVHcloud KPI PDF, Nebius per-site table). The EED requires operators to publish, so EU sites of smaller neoclouds may have per-site PUE on their websites.
- **The aggregated EU figures can serve as class defaults for EU colo:** ≥10 MW ≈ 1.21, average ≈ 1.36.

### Gaps
- The official EU-wide average PUE in the Commission report was not confirmed from the primary text; the secondary sources conflict.
- The dashboard itself was not queried.
- It was not confirmed whether the 2026 rating scheme will publish per-site ratings.
