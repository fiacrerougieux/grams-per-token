# AI lab compute sites and the grids behind them (as of 2026-12-12)

Research date: 2026-12-12. This pass used 18 tool calls. Most site-level detail comes from **secondary trackers** (Epoch AI, Measured AI Substack, aggregator sites), not utility or ISO filings, and I flag this throughout. I fetched in full Epoch (2026-04-17/23), Measured AI's Anthropic piece (2026-08-31) and Fortune (2026-03-27). Everything else comes from search-result summaries, which are weaker.

Not repeated here (already in `Provider PPAs and renewable accounting/provider_procurement.md`): the xAI turbine permits (Shelby County 15 turbines in 2025; 59 unpermitted at Colossus 2; Mississippi permit for 41 turbines in Southaven, March 2026; EPA closing the loophole in January 2026), and OpenAI and Anthropic publishing no GHG inventory.

**Electricity Maps zone codes** below are my own mapping from the utility or ISO named by sources (see Inferences under Q1). I did not check them against the Electricity Maps zone list in this pass.

## Q1. Which grid zone and approximate carbon intensity applies to each site?

### Takeaway
Most named lab sites sit in **ERCOT (TX), MISO (LA/MS/IN-south/WI/MI/KY/ND), PJM (OH/PA/IN-north/WV), SPP (TX panhandle) and NYISO**. The notable exceptions are Doña Ana NM (WECC, El Paso Electric area), Fairwater Atlanta (Southern Co.) and Abu Dhabi (EWEC). Sources name the utility for about two-thirds of the sites. I found no sourced per-site carbon intensity, so intensity must come from the Electricity Maps zone averages.

### Cited Findings

**OpenAI / Stargate (US)** (Epoch, published 2026-04-17, updated 2026-04-23)
- **Abilene, TX** (Crusoe/Oracle): 0.3 GW running in April 2026, 1.2 GW planned. Power is "on-site gas and grid power, including local wind." About four of eight buildings were running. Epoch expected 0.6 GW by late May and 1.2 GW in Q4 2026. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)
  - Oracle implied about 200 MW operational as of 2026-04-22. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)
  - A Substack claims six buildings and 618 MW (75%) online by September 2026. It is uncorroborated. — [Measured AI](https://measuredai.substack.com/p/oracle-stargate-buildout)
  - The claimed "1.2 GW ERCOT-approved interconnection" is a developer statement with no confirming ERCOT or AEP Texas record. — [Grid Status blog](https://blog.gridstatus.io/hype-or-hyperscale/) (search snippet)
- **Shackelford County, TX** (Vantage Frontier): 2.0 GW planned on an "on-site natural gas microgrid." Under construction, first building expected late 2026. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)
- **Doña Ana County, NM**: 2.2 GW planned on "two natural gas microgrids." Foundation work was underway in April 2026. The NM air permit was reported undecided. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand); [Measured AI site-by-site](https://measuredai.substack.com/p/stargate-site-by-site-status) (snippet)
- **Milam County, TX** (SB Energy): 1.2 GW planned on "mostly new on-site generation and storage that SB Energy plans to build." First building was expected by October 2026. A November 2026 tracker says the 2026-10-15 TDLR completion date passed with no public confirmation that DC01 is in service. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand); [stargate.how (2026-11-18)](https://stargate.how/location) (snippet; low-reliability site)
- **Port Washington, WI** (Vantage "Lighthouse"): 1.3 GW. Grid power from We Energies, with "70% of power from solar, wind, and battery storage." Under construction. Partial power late 2027, full 2028–29. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand); [datacentercensus](https://datacentercensus.com/stargate) (snippet)
- **Saline Township, MI** (Related Digital): 1.4 GW. DTE Energy grid plus a project-financed battery system. Foundation work on the first building. Power contracts reported under appeal. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand); [llmpulse](https://llmpulse.ai/blog/stargate-data-centers/) (snippet)
- **Lordstown, OH** (SoftBank/Foxconn): under 0.3 GW. Grid via an existing Foxconn substation. Mainly a server-manufacturing site, with not much construction. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)

**Stargate international**
- **Norway** (Nscale/Aker): announced 2025-07-31 at 230 MW plus 290 MW. In April 2026 OpenAI stopped directly renting the capacity and **Microsoft took it over**, adding about 30,000 Vera Rubin GPUs. — [OpenAI](https://openai.com/index/introducing-stargate-norway); [TechRepublic](https://www.techrepublic.com/article/news-openai-stargate-pullback-microsoft-data-centers/); [ITPro](https://www.itpro.com/infrastructure/has-another-openai-stargate-project-hit-the-rocks)
- **UK** (Nscale): OpenAI **paused** it on about 2026-04-09, citing regulation and energy prices. — [ITPro](https://www.itpro.com/infrastructure/has-another-openai-stargate-project-hit-the-rocks)
- **UAE** (G42/Khazna, Abu Dhabi): a 1 GW cluster within a 5 GW campus, powered by "nuclear, solar, and natural gas" per G42. The first 200 MW was targeted for 2026. One trade newsletter says it switched on, but a tracker says Q3 2026 first power is unconfirmed. A May 2026 status report gives the EWEC grid as primary, with a renewable PPA in development and gas as backup. — [G42](https://www.g42.ai/resources/news/global-tech-alliance-launches-stargate-uae); [Vistergy](https://vistergy.com/p/stargate-uae-switches-on-its-first-200-mw); [ailoadmap](https://ailoadmap.com/project/openai-stargate-uae) (snippets)

**Anthropic** (Measured AI, 2026-08-31, secondary)
- **AWS Project Rainier, New Carlisle, IN**: Trainium2, about 1 GW serving load, operational. Utility is **Indiana Michigan Power (AEP)**. Expansion awaits transmission. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
  - Other trackers give about 910 MW, later about 1,037 MW IT, against a 2.2 GW / 30-building design. One tracker says the utility is "not disclosed." — [datacenterindex](https://datacenterindex.ai/projects/anthropic-amazon-new-carlisle); [BEP tracker](https://tracker.bepresearch.com/projects/project-rainier-new-carlisle) (snippets)
  - The separate NIPSCO 2.4 GW arrangement belongs to a different AWS northern-Indiana investment, **not Rainier**. — [aicomputetracker](https://aicomputetracker.com/buildout/aws-rainier/) (snippet)
- The **other AWS sites dedicated to Anthropic** (about 4.45 GW in total):
  - **Canton** and **Ridgeland**: the article gives no state, but they are Mississippi sites; Entergy Mississippi is named. Ridgeland is operational. Canton has more than 500 MW waiting for a 2027 substation.
  - **Susquehanna, PA** (PPL): operational.
  - Measured AI says Rainier is "operational in Indiana, Mississippi, and Pennsylvania." — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Lake Mariner, Barker, NY** (TeraWulf/Fluidstack): Google TPUs, 378 MW contracted. A former coal-plant site with 345 kV feeds and a 90 MW NYPA allocation (**NYISO**). CB-3 (42 MW) came online in early July 2026 (reported as 2026-07-05, Anthropic's first Fluidstack TPU capacity). CB-4 first hall late September 2026; CB-5 early January 2027. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers); [computeatlas](https://computeatlas.net/blog/deep-dive-google-tpu-anthropic) (snippet)
- **Barber Lake, Colorado City, TX** (Cipher/Fluidstack): TPUs, 207 MW, Oncor (**ERCOT**). 168 MW targeted 2026-09-30; 39 MW by 2027-01-31. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Abernathy, Hale Co., TX** (Fluidstack): TPUs, Xcel SPS (**SPP**, not ERCOT). Guided for H2 2026 delivery. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **River Bend, St. Francisville, LA** (Hut 8/Fluidstack): TPUs, 245 MW, Entergy Louisiana (**MISO**). First hall Q2 2027. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Meridian Arc, New Lebanon, Sullivan Co., IN** (Fluidstack/Coatue JV): TPUs, about 430 MW. Utility not named. First hall July 2027. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Justified Data Campus, Hawesville, KY** (TeraWulf): TPUs, 401 MW, Kenergy/Big Rivers (**MISO**). Nothing energized. H2 2027 to early 2028. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Rockdale, TX** (Riot): AMD MI450, 191 MW, Oncor (**ERCOT**). 96 MW in December 2027, full by June 2028. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Nexus Hubbard, Hill Co., TX**: TPUs, about 500 MW initially. **Off-grid**, with 1.6 GW of gas planned initially. Google guarantees the lease. First building Q4 2027. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers); [Measured AI Hubbard](https://measuredai.substack.com/p/anthropic-hubbard-texas-data-centers) (snippet)
- **Monarch, Point Pleasant, WV** (Nscale): Vera Rubin, 460 MW for Anthropic. "Fully grid-independent on-site microgrid." Delivery late 2027. Signed 2026-08-26. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Colossus 1 and 2** (now SpaceX-owned): about 500 MW rented by Anthropic on a merchant contract since 2026-05-03, terminable on 90 days' notice. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Azure** (about 1 GW), **CoreWeave** (from 2026-04-10) and **Akamai** (from 2026-05-07): sites undisclosed. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)

**Microsoft Fairwater**
- **Mount Pleasant, WI**: Microsoft announced on 2026-06-23 that the first Fairwater datacenter was fully operational. Epoch estimates about 369 MW IT. — [WindowsForum](https://windowsforum.com/news/microsoft-fairwater-ai-datacenter-goes-live-in-wisconsin-june-23-2026.436903/); [Epoch directory](https://epoch.ai/data/ai-data-centers/directory/microsoft-fairwater-wisconsin) (snippets)
  - Utility is **We Energies** (MISO). Wisconsin's PSC approved about 1,100 MW of gas at Oak Creek plus a 128 MW plant in Paris in May 2025, with the Microsoft campus a major driver. We Energies has repeatedly delayed retiring the Oak Creek coal units, now to 2027. — [Clean Wisconsin](https://www.cleanwisconsin.org/psc-approves-plan-to-power-ai-data-center-with-gas-plants-bringing-1200-mw-of-new-dirty-power-to-southeast-wisconsin/); [WPR](https://www.wpr.org/news/we-energies-delays-retirement-oak-creek-coal-units-2027-again) (snippets)
- **Atlanta, GA**: operating since October 2025, linked to Wisconsin by an AI WAN. Epoch estimates about 636 MW IT, with more buildings still commissioning in May 2026. — [Yahoo/Microsoft](https://tech.yahoo.com/ai/copilot/articles/microsoft-reveals-datacenter-atlanta-help-182309564.html); [insidedeeptech](https://www.insidedeeptech.com/microsoft-fairwater-ai-superfactory-wisconsin-atlanta-full-guide/) (snippets). The utility was not confirmed by any source found.

**Meta**
- **Hyperion, Richland Parish, LA** (Entergy Louisiana, MISO): three gas combined-cycle plants approved in 2025. Meta agreed on 2026-03-27 to fund seven more, for 10 plants and about 7.5 GW in total. Meta also agreed to help fund up to 2.5 GW of renewables and storage. Under construction. The LPSC fast-tracked the seven-plant review in April 2026, and an ALJ dispute over Meta's load evidence is ongoing. — [Fortune](https://fortune.com/2026/03/27/meta-hyperion-10-gas-power-plants-louisiana-entergy/); [UCS](https://www.ucs.org/about/news/louisiana-regulators-fast-track-7-gas-plant-proposal-meta-data-center) (snippet)
- **Prometheus, New Albany, OH** (AEP Ohio area, PJM): powered behind the meter by Williams' "Socrates" plants.
  - Socrates South (about 200 MW) reportedly began service around 2026-08-01.
  - Socrates North (about 200 MW) was expected around 2026-11-11 but is unconfirmed.
  - "Socrates the Younger" (250 MW) was approved by OPSB on 2026-06-26.
  - The NEO plant (500 MW, 27 simple-cycle turbines) is at hearing stage.
  - The full program is about 2.32 GW, of which about 1,486 MW is gas and 838 MW batteries.
  — [thedailyscout](https://thedailyscout.com/s/OyhVtSqtvg4); [Aterio](https://www.aterio.io/blog/socrates-williams-2gw-behind-the-meter-power-meta-new-albany-ohio); [Free Press](https://freepress.org/article/tell-ohio-power-siting-board-don-t-give-meta-another-polluting-gas-plant) (snippets; reports conflict on whether North is running)

**CoreWeave**
- **Denton, TX** (Core Scientific, ERCOT, Denton municipal utility): about 260 MW load, campus up to about 394 MW. Buildings 1–3 running. Denton council moved toward a moratorium in August 2026. — [Epoch directory](https://epoch.ai/data/ai-data-centers/directory/coreweave-denton-tx); [aigridwatch](https://aigridwatch.com/projects/coreweave-denton-tx) (snippets)
- **Ellendale, ND** (Applied Digital Polaris Forge 1): Montana-Dakota Utilities (MISO). 400 MW IT target, about 250 MW running. — [Epoch directory](https://epoch.ai/data/ai-data-centers/directory/coreweave-ellendale-nd) (snippet)
- **Lancaster, PA** (PJM): 100 MW initial phase. No power record found. — [Measured AI CoreWeave](https://measuredai.substack.com/p/coreweave-ai-data-centers) (snippet)

### Inferences
**Zone mapping.** My mapping from sourced utility/ISO to Electricity Maps zone. Codes are as I recall them and need checking against the Electricity Maps zone list.

| Zone | Sites |
|---|---|
| ERCOT → `US-TEX-ERCO` | Abilene, Shackelford*, Milam*, Barber Lake, Rockdale, Denton, Hubbard* |
| SPP → `US-CENT-SWPP` | Abernathy |
| MISO → `US-MIDW-MISO` | Hyperion*, River Bend, Hawesville, Canton/Ridgeland, Port Washington, Mount Pleasant, Saline Twp, Ellendale |
| PJM → `US-MIDA-PJM` | New Carlisle (I&M is in PJM), Susquehanna, Lancaster, Lordstown, New Albany*, Point Pleasant* |
| NYISO → `US-NY-NYIS` | Lake Mariner |
| Southern Co. → `US-SE-SOCO` | Fairwater Atlanta (utility unconfirmed) |
| WECC, El Paso Electric → `US-SW-EPE` | Doña Ana* |
| TVA → `US-TEN-TVA` | Colossus 1 (Memphis, MLGW) |
| UAE → `AE` | Stargate UAE |

\* marks sites where the grid zone is largely irrelevant because power is behind the meter (see Q2).

- **Approximate intensities.** These are not sourced in this pass; they are rough general-knowledge orders of magnitude and should be pulled from Electricity Maps annual averages before use.
  - NYISO upstate is low. The Niagara area is hydro-heavy, though NYISO as a whole is about 200–250 g/kWh.
  - ERCOT, PJM, SPP and SOCO are roughly 350–450 g/kWh.
  - MISO and TVA: MISO is about 450+ g/kWh; TVA is lower thanks to nuclear and hydro.
  - On-site open- or simple-cycle gas is about 450–650 g/kWh. Combined-cycle is about 350–420.
- **Susquehanna, PA.** AWS's Susquehanna campus is next to Talen's nuclear plant. It is widely reported to be backed by a Talen nuclear PPA, but that was not sourced in this pass. Map it to PJM grid average, plus a contractual nuclear claim if the estimator does market-based accounting.

### Gaps
- No ISO or utility filing was read directly. Utility names come from trackers, mostly Measured AI, a single Substack.
- Fairwater Atlanta's utility, Meridian Arc's utility, and Abilene's grid utility (AEP Texas vs Oncor) are unconfirmed.
- I found no per-site carbon intensity or hourly-matching disclosure for any site.
- Stargate India and other international sites (Argentina, Korea, Japan) were not covered.
- I could not confirm Google's own TPU fleet sites that serve Gemini or Anthropic. Google's per-region CFE% is in the existing `vertex_regions.md` notes.

## Q2. Which sites run on on-site fossil generation (behind the meter), making grid averages wrong?

### Takeaway
Behind-the-meter gas is now the norm for the largest new campuses, not the exception. Sites that are fully or mostly on-site gas: Colossus 2 (Southaven turbines), Prometheus (Williams Socrates), Shackelford, Doña Ana, Milam (planned), Nexus Hubbard (off-grid), and Monarch WV (microgrid). Hybrid grid-plus-gas: Abilene (about 360 MW turbines) and Colossus 1 (grid plus turbines plus Megapacks). Hyperion is grid-connected, but its grid is being built out with new Entergy gas plants dedicated to the load. Its marginal or attributional factor is gas-dominated even though it sits "on grid."

### Cited Findings
- **Abilene**:
  - Permit covers 10 gas turbines (about 360 MW) and 62 diesel backup generators. An application for 41 more turbines is pending.
  - The operator calls them backup, but they are permitted for continuous use.
  - TCEQ issued a draft permit on 2026-08-05, and it is contested.
  — [ecogpt](https://www.ecogpt.co/incidents/openai-stargate-abilene-gas); [Data Center Risk Atlas](https://datacenterriskatlas.org/facilities/crusoe-stargate-abilene) (snippets)
- **Colossus 2**: Mississippi permitted 41 permanent turbines (about 1.2 GW). Turbines are rented through a Solaris JV. One early-December 2026 item reports the temporary Southaven turbines falling from 45 (2026-11-30) to 21, then 12 by year-end, against a July 2027 removal deadline. That item is single-sourced. — [i10x](https://i10x.ai/news/xai-colossus-2-supercomputer-private-power-island); [GEM wiki](https://www.gem.wiki/Colossus_2_power_station); [SELC](https://www.selc.org/news/xai-built-an-illegal-power-plant-to-power-its-data-center/) (snippets)
- **Megapack counts**: reports conflict on whether the 168 Megapacks sit at Colossus 1 or Colossus 2. — [DCD](https://www.datacenterdynamics.com/en/news/xai-to-deploy-telsa-megapacks-at-colossus-ii-supercomputing-site-in-memphis-tennessee/) (snippet)
- **Colossus 1 and 2 combined**: "Colossus 1 combines utility power with behind-the-meter generation and batteries. Colossus 2 is designed around gigawatt-scale on-site gas." — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Shackelford** (on-site gas microgrid) and **Doña Ana** (two gas microgrids). — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)
- **Milam**: "mostly new on-site generation and storage" (SB Energy, a SoftBank affiliate that is mainly a solar developer; the mix is not stated). — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)
- **Nexus Hubbard**: off-grid, 1.6 GW of gas initially, 7.2 GW later. **Monarch WV**: fully grid-independent microgrid. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **Prometheus**: Socrates plants supply about 1.49 GW of gas plus 0.84 GW of batteries behind the meter. — [Aterio](https://www.aterio.io/blog/socrates-williams-2gw-behind-the-meter-power-meta-new-albany-ohio) (snippet)
- **Hyperion**: 10 Entergy gas plants (about 7.5 GW), plus up to 2.5 GW of renewables and storage. — [Fortune](https://fortune.com/2026/03/27/meta-hyperion-10-gas-power-plants-louisiana-entergy/)
- **Port Washington**: 70% solar, wind and storage, per Vantage via Epoch. This is the only Stargate site with a stated clean majority. — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)

### Inferences
- Treat Colossus 2, Prometheus, Hubbard, Monarch, Shackelford and Doña Ana as on-site gas, at about 450–650 g/kWh. The higher end applies to the simple-cycle aeroderivative and industrial turbines reported at Socrates and Colossus. This range is unsourced and needs a factor from EPA eGRID or IPCC.
- For Abilene, use a blend. While the turbines are only backup, the ERCOT average dominates. If they run continuously, roughly 30% of the 1.2 GW is gas. The actual run hours are unknown.
- Of these, only Colossus 1/2 and Prometheus (partly) are **operating** in December 2026. Abilene's turbines are built but contested. The rest are future.

### Gaps
- No site publishes turbine run hours or the energy split between on-site generation and the grid.
- Milam's generation mix and Doña Ana's air-permit outcome are unknown.
- The Colossus 1 turbine count in late 2026 is unknown.

## Q3. Which are operating vs under construction in late 2026?

### Takeaway
**Operating** (at least partly) by December 2026:
- Stargate Abilene, partial. Capacity estimates range from 0.2 to 0.6 GW+.
- AWS Rainier New Carlisle, about 1 GW, plus the Mississippi and Pennsylvania AWS sites.
- Colossus 1 and 2.
- Fairwater Wisconsin and Atlanta.
- Prometheus, at least partly.
- Lake Mariner CB-3, and probably CB-4.
- CoreWeave Denton and Ellendale, partial.
- Probably Barber Lake. Its 168 MW target was 2026-09-30 and is unconfirmed.

**Under construction**: Shackelford, Doña Ana, Milam (status unclear), Port Washington, Saline, Hyperion, Hubbard, River Bend, Meridian Arc, Hawesville, Rockdale, Monarch. Stargate UAE's 200 MW first phase is disputed. Stargate UK is paused, and Stargate Norway passed to Microsoft.

### Cited Findings
- All operating-status data points are given with their dates under Q1. The anchors are:
  - Epoch, 2026-04-23 (Abilene partial; the other six Stargate sites at 0 GW). — [Epoch](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)
  - Measured AI, 2026-08-31 (Anthropic sites). — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
  - Microsoft, 2026-06-23 (Fairwater Wisconsin). — [WindowsForum](https://windowsforum.com/news/microsoft-fairwater-ai-datacenter-goes-live-in-wisconsin-june-23-2026.436903/)
  - A November 2026 tracker naming only Abilene as operating among the Stargate sites. — [stargate.how](https://stargate.how/location) (snippet)
- A 1 GW Prometheus "live" report exists. — [thedailyscout](https://thedailyscout.com/s/OyhVtSqtvg4) (snippet; secondary)

### Inferences
- In late 2026, essentially every operating lab-dedicated site outside xAI and Prometheus draws mainly from the grid. The behind-the-meter wave (Hubbard, Monarch, Shackelford, Doña Ana, Hyperion's new plants) mostly lands in 2027–2028. Grid-average mapping is therefore more defensible for 2026 calls than it will be in 2027–28.

### Gaps
- I found no confirmed December 2026 capacity figures for Abilene, Barber Lake, Milam or Stargate UAE. Statuses after August 2026 rest on single trackers.

## Q4. Which labs' inference (rather than training) is known to run at which sites?

### Takeaway
Almost nothing is disclosed site by site. OpenAI has said Abilene both trains and serves frontier models. Stargate is shifting towards more inference capacity, while Azure remains a large serving partner. Nothing ties any specific Anthropic site to inference. Anthropic's rented capacity (Rainier, TPUs, Colossus, Azure) is described only as "build, train, and deploy."

### Cited Findings
- **OpenAI at Abilene**:
  - OpenAI's January 2026 community update said Abilene was "training and serving frontier AI systems" on OCI with GB200.
  - OpenAI's Heyde told DCD that Stargate plans "more inference-focused compute," alongside an "ongoing extensive relationship with Microsoft Azure."
  — [DCD](https://www.datacenterdynamics.com/en/analysis/openai-building-stargate-nvidia-oracle-chatgpt/) (snippet)
- **Unverified claims**:
  - GPT-6 "Astra" pretraining at Abilene comes only from low-reliability sites. — [stargate.how](https://stargate.how/news/gpt-6-astra-first-100000-gpu-training-run-stargate-abilene)
  - "Azure handles product traffic and overflow" is likewise unverified. — [aitooldiscovery](https://www.aitooldiscovery.com/ai-infra/openai-stargate-project-explained) (snippets)
- **Anthropic**: no site-level training/inference statement. The only general statement is Amazon's "build, train, and deploy" on Trainium and Inferentia. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)
- **xAI**: Colossus 1 and 2 are xAI's only disclosed sites. Anthropic also rents about 500 MW there since May 2026. — [Measured AI](https://measuredai.substack.com/p/anthropic-data-centers)

### Inferences
- **OpenAI**: API and ChatGPT inference is most plausibly spread across Azure regions (see `azure_regions.md`), Abilene (OCI) and CoreWeave. Assign OpenAI calls a blend of Azure US regions plus ERCOT rather than any single site. Low confidence.
- **Anthropic**: first-party API inference plausibly runs on AWS (Trainium; New Carlisle/PJM, Mississippi/MISO, Pennsylvania/PJM) and Google TPU capacity. That TPU capacity is Google Cloud regions plus Fluidstack Lake Mariner/NYISO and Barber Lake/ERCOT since mid-2026. Since May 2026, some Anthropic load may run on Colossus (gas/TVA). Use a weighted multi-zone mix. Low confidence.
- **xAI/Grok**: Memphis/Southaven, Colossus 1 on TVA plus turbines and Colossus 2 on gas. Medium-high confidence that serving and training both run there, since xAI has no other disclosed sites.

### Gaps
- No lab publishes a site-level inference footprint. Anthropic's share of capacity across AWS, Google, Fluidstack, Azure and Colossus is not public.
- Whether Colossus capacity rented by Anthropic serves inference or training is unknown.
