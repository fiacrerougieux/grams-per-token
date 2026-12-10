# Closed model makers: public disclosure of serving energy and emissions (as of 2026-12-10)

Scope: OpenAI, Google (Gemini), Anthropic, xAI, Mistral AI. Grades use only public documents the company itself published. Third-party estimates and press coverage are listed separately and do not count toward grades. Where I was unsure between two grades, I gave the lower one and said why.

Freshness flags: [>12 mo] means the document is older than 12 months (before 2025-12-10). [not re-fetched] means I cited the page from prior knowledge and did not open it during this session; check it before publishing.

## Google (Gemini)

### Takeaway
Google is the most complete discloser, but it has published no new per-prompt figure since the May 2025 measurement. Its 2026 Environmental Report (June 2026) repeats 0.24 Wh / 0.03 gCO2e / 0.26 mL. Google adds a fleet PUE of 1.09, per-campus PUE on its efficiency site, a 65% hourly carbon-free energy (CFE) share across 22 grid regions, location- and market-based scope 2, and EY limited assurance of fleet metrics. It does not disclose Gemini parameter counts.

### Cited Findings
- **Per-prompt (method paper, 21 Aug 2025) [>12 mo]:** "the median Gemini Apps text prompt uses 0.24 watt-hours (Wh) of energy, emits 0.03 grams of carbon dioxide equivalent (gCO2e), and consumes 0.26 milliliters" — [Google Cloud blog](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference); [arXiv 2508.15734](https://arxiv.org/abs/2508.15734)
  - The boundary covers active accelerators, host CPU/RAM, idle provisioned machines and data-centre overhead.
  - A narrower, accelerator-only figure is 0.10 Wh / 0.02 g / 0.12 mL — [Google Cloud blog](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference)
  - The unit is the "median prompt". No token count is given for that prompt.
  - Emissions are market-based (critique in [Towards Data Science](https://towardsdatascience.com/is-googles-reveal-of-geminis-impact-progress-or-greenwashing/)).
- **No 2026 per-prompt update:** The 2026 Environmental Report (PDF created 25 Jun 2026) still cites the May 2025 numbers: "measuring the energy, emissions, and water impact of Gemini prompts as of May 2025" — [Google 2026 Environmental Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
  - I found no Google figure for Gemini 3.x. A 2026 arXiv paper notes such data is "unavailable" for Gemini Pro models — [search result, arXiv 2608.20566](https://arxiv.org/html/2608.20566v1)
- **Efficiency trend:** "the energy and total carbon footprint of the median Gemini Apps text prompt dropped by factors of 33 and 44" (May 2024 to May 2025) — [2026 Env. Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
- **PUE:**
  - "operating with a 2025 fleet-wide average PUE of 1.09" — [2026 Env. Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
  - "This fleet-wide data, along with quarterly and trailing 12-month PUE, is publicly disclosed on our Data Centers: Efficiency site on a quarterly basis" — same report
  - The efficiency site carries per-campus PUE — [google.com/about/datacenters/efficiency](https://www.google.com/about/datacenters/efficiency/) [not re-fetched]
  - The report says PUE is measured per facility. I could not confirm that PUE is among the EY-assured metrics.
- **Hourly CFE:** "In 2025, we achieved a global average of approximately 65% CFE across our data centers and offices" and "at least 80% CFE across 9 out of 22 grid regions" — [2026 Env. Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
- **Both scope 2 methods:** Location- and market-based scope 2 are both reported. Scope 2 (market-based) is 2,815,000 tCO2e, 19% of the total. The report states: "The emission factors used to calculate scope 2 (location-based) emissions…" — [2026 Env. Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
- **Assurance:** "We obtain limited third-party assurance from an independent auditor for certain environmental metrics… Ernst & Young LLP reviewed these metrics" — [2026 Env. Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
  - The per-prompt figures are not stated as assured.
- **Hardware:**
  - TPUs are discussed at fleet level, including the Ironwood lifecycle study: "approximately 3.7x improvement in Compute Carbon Intensity compared to TPU v5p" — [2026 Env. Report](https://sustainability.google/files/google-2026-environmental-report.pdf)
  - No per-model or per-endpoint serving hardware is disclosed.
- **Location:** On Vertex AI, customers pick a regional endpoint (e.g. europe-west4), so requests run in a named cloud region — [Vertex AI locations](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations) [not re-fetched]
  - The Gemini app and consumer API give no location.
- **Model size:** Google does not disclose Gemini parameter counts. Open-weights Gemma models have published sizes, but these are not the served Gemini models — [Gemma](https://ai.google.dev/gemma) [not re-fetched]
- **Third-party context (not graded):**
  - [David Mytton](https://davidmytton.blog/the-environmental-impact-of-google-gemini-ai-text-prompts/) critiques Google's figures.
  - Greenly reports 14.6 Wh/prompt, which conflicts sharply with Google's figure and looks unreliable — [Greenly](https://greenly.earth/en-us/leaf-media/data-stories/ai-efficiency-a-gemini-reality-check-with-greenly)

### Inferences
- Google's per-prompt figure is 18+ months old. In that time Gemini 3, 3.5 and 3.7 have shipped, so the 0.24 Wh figure probably no longer represents current serving.
- On accounting, Google is the only one of the five that reaches grade 3 (hourly CFE by grid region).

### Gaps
- I did not open Google's per-campus PUE page to confirm current quarterly values or whether they are assured.
- No Google commitment to repeat the per-prompt study on a fixed schedule was found.

## OpenAI

### Takeaway
On 9 Dec 2026 (one day before the cut-off) OpenAI published its first method paper, "Inference Water and Energy Use". The July 2026 figures are a median of 0.33 Wh, a mean of 2.9 Wh and a 90th percentile of 2.7 Wh per ChatGPT/Codex query; 0.15 g CO2e median (location-based, hourly, US only); and 0.002 mL direct water median. A Watershed scientist reviewed the methodology but not the data. OpenAI publishes no sustainability report, no PUE values and no corporate emissions.

### Cited Findings
- **Paper and headline figures (9 Dec 2026):** "In July 2026, median electricity use was 0.33 watt-hours per query, and median onsite water consumption was 0.002 milliliters per query." — [OpenAI, Inference Water and Energy Use (PDF)](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
  - Authors: Chun, Donnelly, Mohammad, Gaubert.
- **Distribution:** "The 90th-percentile energy use for a query is 2.7 Wh… The mean query uses 2.9 Wh, of which 2.5 Wh is IT energy." — [same PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
  - Emissions: 0.15 g median, 1.5 g p90, 1.5 g mean CO2e.
  - Indirect water (US only): 0.91 mL median, 11 mL mean.
  - Direct water: 0.97 mL mean.
- **Boundary:** "we allocate all IT energy measured at an inference site across the requests that site served, then apply PUE" — the boundary therefore includes CPUs, memory, networking, spare capacity and idle machines — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
  - GPU energy is allocated to requests by active tokens. Context and generated tokens are defined, but the paper reports a distribution of queries rather than one fixed prompt length.
- **Coverage:**
  - The data cover "over 27% of our inference fleet capacity", from Google Cloud, Azure and CoreWeave sites.
  - The sample is 0.1% of ChatGPT and Codex queries in July 2026.
  - API traffic is excluded ("less than 10% of total token volume").
  - Embodied impacts are excluded — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
- **PUE:** "PUE factors are either site-specific or provider-specific regional averages" — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
  - PUE was used as an input, but no PUE values are published.
- **Accounting:** "These reflect hourly average, location-based emissions… we do not account for renewable energy purchases" — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
  - Market-based emissions are given only for the Google-hosted subset: "For our Google sites, we find that market-based emissions are 89% lower".
  - Emissions and indirect water cover US sites only. Sites are matched to the balancing authority, but the paper names no regions.
- **Training amortization:** "as of October 7th, 2026, the amortized per-query energy use is 2.43 Wh" for a recent flagship pretraining run. OpenAI advises against adding it to the inference figure — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
- **Trend:** Mean energy per query fell 27% from March to July 2026 — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
- **External review:** "His review focused on the methodology and did not include access to the underlying data or code, or independent verification of the results" (John Bistline, Watershed) — [PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
  - This is a methodology review, not assurance.
- **Earlier headline figure [>12 mo]:** "the average query uses about 0.34 watt-hours" — Sam Altman, "The Gentle Singularity", 10 Jun 2025 — [blog.samaltman.com](https://blog.samaltman.com/the-gentle-singularity) [not re-fetched]
  - This is a personal blog with no method.
- **Locations:**
  - Stargate sites are named: Abilene and Shackelford County TX, Doña Ana NM, Saline Township MI, Port Washington WI, Effingham County GA (Project Camellia), and Norway.
  - OpenAI also describes closed-loop cooling: "the one-time initial fill for each building is equal to roughly two Olympic-sized swimming pools" — [Stargate Community](https://openai.com/index/stargate-community/); [Five new Stargate sites](https://openai.com/index/five-new-stargate-sites/); [Stargate Norway](https://openai.com/index/introducing-stargate-norway/)
  - None of these pages say where a given request runs, and none give a PUE.
  - API data residency (Europe and others) is customer-selectable at continent/country level — [Data residency in Europe](https://openai.com/index/introducing-data-residency-in-europe/) [not re-fetched]
- **Future disclosure commitment:** The compute-campus page commits to publishing "information on noise, water, energy, sustainability and economic impacts" for sites — [openai.com/compute-campus](https://openai.com/compute-campus/)
  - This comes from the search-result summary. I did not confirm that any site report exists.
- **Model size:**
  - gpt-oss-120b has 117B total / 5.1B active parameters, and gpt-oss-20b has 21B / 3.6B (open weights, 5 Aug 2025) — [Introducing gpt-oss](https://openai.com/index/introducing-gpt-oss/) [not re-fetched] [>12 mo]
  - Closed GPT models (which serve ChatGPT) have no published size.
- **Hardware:** The paper mentions only "accelerators (e.g., GPU)" and "accelerator models". Fleet-level chip deals with NVIDIA, AMD, Broadcom and Cerebras are publicly announced by OpenAI [not re-fetched].
- **Press context:**
  - [France24/AFP, 10 Dec 2026](https://www.france24.com/en/live-news/20261210-openai-reveals-extent-of-chatgpt-s-water-electricity-consumption)
  - [Let's Data Science](https://letsdatascience.com/news/openai-publishes-per-query-chatgpt-and-codex-energy-and-wate-24687bf9)
  - Commentators note that the training and total-company footprint remain undisclosed.

### Inferences
- The mean (2.9 Wh) is about 9x the median (0.33 Wh), so OpenAI's earlier 0.34 Wh "average" from Altman's blog is not comparable with the paper's mean.
- OpenAI now matches Google on method transparency and goes further on location-based hourly emissions and indirect water. It lags Google on facility data (no PUE values, no corporate inventory).

### Gaps
- No OpenAI sustainability report or corporate GHG inventory was found.
- No PUE value for any site was found.
- The paper commits to no repeat schedule.

## Anthropic

### Takeaway
As of 10 Dec 2026, Anthropic has published no per-request energy, emissions or water figure, no PUE, no sustainability report and no emissions inventory. Its S-1 (Oct 2026) contains only risk-factor language, including reliance on on-site gas at some planned sites. What it does publish:
- an API field reporting the inference geography per request ("us" or "global");
- fleet-level chip platforms;
- electricity-cost and community commitments.

Secondary sources report a pledge on Anthropic's data-centre commitments page to publish site-level emissions and water figures with yearly third-party verification. I could not locate that primary page, and none of those figures had been published.

### Cited Findings
- **Per-request location field:** "The response `usage` object includes an `inference_geo` field indicating where inference ran" — [Claude Docs, Data residency](https://platform.claude.com/docs/en/manage-claude/data-residency) (live doc, current Dec 2026)
  - The only values are `"us"` and `"global"`: "Only `"us"` and `"global"` are available."
  - On Bedrock and Google-managed Vertex, "the inference region is determined by the endpoint URL or inference profile", meaning the partner sets the region.
- **Hardware (fleet):** Anthropic "efficiently uses three chip platforms–Google's TPUs, Amazon's Trainium, and NVIDIA's GPUs" — [Anthropic, Expanding our use of Google Cloud TPUs, 23 Oct 2025](https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services) [>12 mo, borderline]
  - A later post on the [Google/Broadcom compute deal](https://www.anthropic.com/news/google-broadcom-partnership-compute) says the same.
  - Neither post says which chip serves which model.
- **Electricity commitments (11 Feb 2026):**
  - "paying for 100% of the grid upgrades needed to interconnect them" and "deploying water-efficient cooling technologies"
  - The post gives no emissions, carbon, renewables or location figures. Its only reporting promise is to "share updates as this work develops" — [Anthropic, Covering electricity price increases](https://www.anthropic.com/news/covering-electricity-price-increases)
- **Transparency Hub (last updated 23 Jul 2026):** "We are committed to covering electricity price increases consumers may face from our data centers." — [Transparency Hub, Voluntary commitments](https://www.anthropic.com/transparency/voluntary-commitments)
  - The page has no content on emissions, carbon, water, sustainability or site-level metrics.
- **S-1 (filed 26 Oct 2026; final prospectus 18 Nov 2026):** The quotes below are as reproduced by secondary sources; I did not open EDGAR.
  - "Certain of our planned data center facilities rely on dedicated on-site natural gas-fired generation" (p. 35)
  - Renewables "may not be available in the quantities or on the timelines we require"
  - Cooling water "in some regions is scarce"
  - The filing gives no emissions, energy or water totals and no PUE.
  - Sources: [SEC S-1](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm); [Azvai analysis](https://azvai.com/en/is-claude-sustainable/); [GIST Impact, 13 Nov 2026](https://www.gistimpact.com/anthropic-ipo-the-climate-and-nature-risks-to-know/); [prospectus PDF](https://ipo.anthropic.com/documents/us/prospectus.pdf)
- **Energy policy report:** "Build AI in America" (Jul 2025) is an energy-policy document on US grid needs, not a disclosure of Anthropic's own footprint — [anthropic.com/news/build-ai-in-america](https://www.anthropic.com/news/build-ai-in-america) [>12 mo]
- **Public Benefit Report (Oct 2026):** Reportedly does not mention energy, emissions, water or climate (per Azvai) — [anthropic.com/public-benefit-report](https://www.anthropic.com/public-benefit-report) [not re-fetched]
- **Carbon removal:** Anthropic reportedly joined Frontier's advance market commitment in June 2026, with its share undisclosed — [Frontier](https://frontierclimate.com/writing/growth-amc) [not re-fetched]
  - This is a third-party page, and Anthropic makes no offset or neutrality claim.
- **Reported future-disclosure pledge (unverified at primary source):** Secondary sources say Anthropic's data-centre commitments page promises to publish emissions and local water use when it announces or expands a site, then yearly metrics verified by an independent third party. They say none had been published by 21 Nov / 8 Dec 2026 — [Azvai](https://azvai.com/en/is-claude-sustainable/); [aiimpactcalculator](https://aiimpactcalculator.com/blog/anthropic-carbon-footprint-how-green-is-claude)
  - My searches restricted to anthropic.com did not surface this page, so treat the pledge as reported, not confirmed.
- **Third-party estimates (not graded):** [Projet Celsius](https://projetcelsius.com/en/blog/claude-carbon-footprint/) and [Ethisphere](https://ethisphere.com/magazine/carbon-footprint-of-ai-tools/) both estimate per-request footprints.
  - [France24](https://www.france24.com/en/live-news/20261210-openai-reveals-extent-of-chatgpt-s-water-electricity-consumption) reports that Anthropic has published no comparable data.
  - The Ketan Joshi briefing (Nov 2026) criticises Anthropic's gas reliance — [ketanjoshi.co](https://ketanjoshi.co/2026/11/11/briefing-state-of-ai-climate-impact-2026/)

### Inferences
- `inference_geo` technically meets the "per request, in API response" mechanism. Its resolution, however, is country at best, and "global" tells you nothing. I therefore grade it at country level (1), not 3.
- Of the five, Anthropic is the only one with an S-1 that explicitly flags on-site gas generation and gives no emissions data.

### Gaps
- I could not locate the primary anthropic.com page containing the site-level emissions/water pledge.
- No system card I know of contains energy figures. I did not open the Claude 5.x system cards in this session.

## xAI

### Takeaway
xAI publishes no per-request energy figure, no emissions inventory, no PUE and no sustainability report. The only company-authored disclosures are in the SpaceX prospectus (12 Jun 2026; xAI is now part of SpaceX). It names the Colossus sites, puts their combined capacity at about 1 GW, and describes reliance on on-site gas turbines. Litigation and press report up to 59 unpermitted turbines.

### Cited Findings
- **Prospectus (12 Jun 2026):** The quotes below are as reproduced by Azvai; I did not open EDGAR.
  - "We currently rely significantly on natural gas and gas turbine technology to power our data center operations" (p. 37)
  - Colossus and Colossus II "collectively provide approximately 1.0 gigawatt of compute power" (p. 95)
  - Locations are given as Paul R. Lowry Rd, Memphis; Tulane Rd, Memphis; and Stateline Rd, Southaven MS (pp. iv, 210)
  - Turbine purchase "for approximately $2,000 million" (p. F-62)
  - The prospectus gives no GHG or water figures.
  - Sources: [SEC prospectus](https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm); [Azvai analysis](https://azvai.com/en/is-xai-sustainable/)
- **Anthropic on Colossus:** The same prospectus states that Anthropic has "access to compute capacity across COLOSSUS and COLOSSUS II" (pp. 13, F-62) — [Azvai](https://azvai.com/en/is-xai-sustainable/)
  - Anthropic's own post: [Higher usage limits and a SpaceX compute deal](https://www.anthropic.com/news/higher-limits-spacex)
- **Hardware (fleet):** xAI's Colossus page describes the GPU count (H100/H200/GB200 class) at fleet level — [x.ai/colossus](https://x.ai/colossus) [not re-fetched]
- **Model size:** Grok-1 was released as open weights: "314 billion parameter Mixture-of-Experts model with 25% of the weights active on a given token" — [x.ai/news/grok-os, 17 Mar 2024](https://x.ai/news/grok-os) [>12 mo] [not re-fetched]
  - Grok 2.5 weights were released Aug 2025 [not verified].
  - Current served Grok 4.x/5 models have no published size.
- **Third-party and legal context (not graded):**
  - Reuters, via [Technology.org, 15 Jul 2026](https://www.technology.org/2026/07/15/xai-59-unpermitted-gas-turbines-southaven-colossus-2/), reports 59 unpermitted turbines at Colossus 2, about double what xAI had acknowledged.
  - The NAACP/SELC/Earthjustice suit (14 Apr 2026) alleges 27 unpermitted turbines — [Earthjustice notice, 13 Feb 2026](https://earthjustice.org/wp-content/uploads/2026/02/2026.02.13-final-xai-southaven-noi-with-exhibit-a.pdf); [US News, 14 Jul 2026](https://www.usnews.com/news/top-news/articles/2026-07-14/pollution-from-musks-unpermitted-xai-power-project-hits-hardest-in-black-communities)
  - Per-query estimates for Grok are third-party only, range from about 0.17 g to 2–3 Wh, and conflict with each other — [Digit](https://www.digit.in/features/general/chatgpt-to-gemini-how-much-energy-do-your-ai-queries-cost.html)
  - A claim that Grok 4.1 cut energy from 0.55 to 0.34 Wh/query has no primary xAI source.

### Inferences
- The site addresses are disclosed through a securities filing, not tied to request serving, so the location grade stays at 1.

### Gaps
- I found no xAI sustainability page, no model card energy section and no commitment to future disclosure.

## Mistral AI

### Takeaway
Mistral's July 2025 lifecycle analysis remains its only quantitative disclosure. It gives 1.14 gCO2e, 45 mL water and 0.16 mg Sb eq per 400-token Le Chat response, with Mistral Large 2 training plus 18 months of use at 20.4 ktCO2e and 281,000 m3. The study was peer-reviewed but not assured. It reports no energy (Wh) figure, and the full study was not published. I found no 2026 update despite Mistral's promise to update. Location disclosure is improving: regional EU/US endpoints, a French (Bruyères-le-Châtel) cluster, and a Swedish build planned for 2027.

### Cited Findings
- **Lifecycle analysis (22 Jul 2025) [>12 mo]:** "1.14 gCO₂e", "45 mL of water", "0.16 mg of Sb eq." per 400-token response — [Mistral, Our contribution to a global environmental standard for AI](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
  - Aggregate figures: "20,4 ktCO₂e", "281 000 m3 of water consumed", "660 kg Sb eq" (as of Jan 2025).
  - The study was done with Carbone 4 and ADEME and peer-reviewed by Resilio and Hubblo.
  - It follows AFNOR Frugal AI, the GHG Protocol Product Standard and ISO 14040/44.
  - No kWh figure is given and no data centres are named.
  - It commits: "The results will later be available via ADEME's Base Empreinte database".
  - It also commits to updating its environmental reports.
- **No energy figure, no full study:**
  - The Hugging Face review notes Mistral "doesn't report energy" — [Hugging Face blog (Luccioni)](https://huggingface.co/blog/sasha/environmental-impact-disclosures)
  - The full analysis is unpublished — [David Mytton](https://www.devsustainability.com/p/mistrals-environmental-impact)
- **No 2026 update found:** Searches for a 2026 Mistral environmental update returned only secondary commentary — [the-decoder](https://the-decoder.com/mistral-ai-publishes-the-first-comprehensive-life-cycle-assessment-of-a-large-language-model/); [glia.ca](https://glia.ca/2026/ccai-2026/)
  - Wikipedia reports that Le Chat was rebranded Mistral Vibe (May 2026) — [Wikipedia](https://en.wikipedia.org/wiki/Le_Chat_(AI)). This is single-source and unverified.
- **Location:**
  - Mistral's regional endpoints let customers choose EU or US inference — [Mistral, regional inference post](https://mistral.ai/news/regional-inference-open-models-new-compute/) [not re-fetched]
  - The help centre says API servers are "in Europe (Sweden)" — [help.mistral.ai](https://help.mistral.ai/en/articles/156206-when-using-mistral-ai-s-api-where-is-my-data-stored) [snippet only]
  - The Swedish EcoDataCenter build (EUR 1.2bn, announced 11 Feb 2026) is reported to open in 2027 — [Bloomberg](https://www.bloomberg.com/news/articles/2026-02-11/mistral-invests-1-2-billion-in-swedish-ai-data-center-buildout); [DCD](https://www.datacenterdynamics.com/en/news/french-ai-firm-mistral-signs-12bn-deal-to-lease-ecodatacenter-facility-in-sweden/)
  - The Bruyères-le-Châtel (France) cluster is described by third parties as 40–60 MW, with GB300-class GPUs (figures conflict) — [globaldatacenters.net](https://globaldatacenters.net/project/mistral-bruyeres-le-chatel-ile-de-france/); [aidatacenterindex](https://aidatacenterindex.com/datacenters/mistral-ai-cluster-france.html)
  - A Hacker News claim that the default EU processing runs on Google Cloud in Ireland is unverified.
- **Model size:**
  - Open-weights models carry published sizes. For example, Mistral Large 3 (Dec 2025) is "41B active and 675B total parameters" — [Mistral 3 announcement](https://mistral.ai/news/mistral-3) [not re-fetched] [borderline >12 mo]
  - Mistral Large 2 is 123B (Jul 2024) [>12 mo].
  - Closed models such as Mistral Medium have no published size.

### Inferences
- Mistral is the only one of the five whose per-request figure includes embodied (manufacturing) impacts. It is also the only one whose figure is not an energy number.
- The promised update is now about 17 months overdue relative to the original publication.

### Gaps
- I could not confirm whether results ever appeared in ADEME Base Empreinte.
- Mistral publishes no PUE, no corporate inventory and no assurance.

## Cross-cutting: EU AI Act GPAI energy reporting

### Takeaway
The GPAI Code of Practice (Transparency chapter) asks signatories to document energy consumption in the Model Documentation Form, but this goes to the AI Office and downstream providers, not to the public. It therefore yields no public, linkable per-company figures and does not change any grade.

### Cited Findings
- No public energy figures from GPAI model documentation forms were found for any of the five companies in this session's searches. The AI Act text and Code of Practice were not re-fetched.

### Inferences
- If the Commission publishes summaries, this could become a public source in 2027.

### Gaps
- I did not verify which of the five signed the Code. My recollection is that xAI signed only the safety chapter and that OpenAI, Anthropic, Google and Mistral signed all chapters. This was not re-verified.

## Summary scorecard (grades 0–3; lower grade taken when unsure)

| Company | location | pue | hardware | model_size | per_request_energy | accounting | water_embodied |
|---|---|---|---|---|---|---|---|
| **Google** | **2** — Vertex regional endpoints ([locations](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)) | **2** — fleet 1.09 + per-campus quarterly; assurance of PUE not confirmed, so not 3 ([2026 ER](https://sustainability.google/files/google-2026-environmental-report.pdf)) | **1** — TPUs at fleet level ([2026 ER](https://sustainability.google/files/google-2026-environmental-report.pdf)) | **0** — Gemini undisclosed (Gemma open sizes not served Gemini) | **2** — method + boundary published; prompt length not stated in tokens, so a strict reading gives 1 ([arXiv 2508.15734](https://arxiv.org/abs/2508.15734)) [>12 mo] | **3** — 65% hourly CFE, 22 grid regions; location- and market-based ([2026 ER](https://sustainability.google/files/google-2026-environmental-report.pdf)) | **2** — 0.26 mL/prompt, embodied included in CO2e; per-prompt not assured ([blog](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference)) |
| **OpenAI** | **1** — API data residency at continent/country level; Stargate sites named but not tied to requests ([residency](https://openai.com/index/introducing-data-residency-in-europe/)) | **0** — PUE used as input, no values published ([PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)) | **1** — "accelerators (e.g., GPU)", fleet only ([PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)) | **0** for closed models / **3** for gpt-oss (117B/5.1B) ([gpt-oss](https://openai.com/index/introducing-gpt-oss/)) | **2** — full method, 9 Dec 2026; distribution, not fixed prompt length ([PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)) | **1** — hourly location-based per query (US only), market-based only for Google-hosted subset; does not meet 2 (both methods), so lower taken ([PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)) | **2** — 0.002 mL median direct water/query; embodied excluded; methodology review, not assurance ([PDF](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)) |
| **Anthropic** | **1** — `usage.inference_geo` per request, but only "us"/"global" ([docs](https://platform.claude.com/docs/en/manage-claude/data-residency)) | **0** | **1** — TPU/Trainium/NVIDIA fleet ([post](https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services)) | **0** | **0** | **0** — no renewable claim; S-1 cites gas ([S-1](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm)) | **0** — site-level pledge reported, unpublished |
| **xAI** | **1** — Colossus sites named in prospectus, not tied to requests ([prospectus](https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm)) | **0** | **1** — Colossus GPU fleet ([x.ai/colossus](https://x.ai/colossus)) | **0** for served Grok / **3** for Grok-1 2024 open weights ([grok-os](https://x.ai/news/grok-os)) | **0** | **0** | **0** |
| **Mistral** | **1** — EU/US regional endpoints, coarser than grid zone ([post](https://mistral.ai/news/regional-inference-open-models-new-compute/)) | **0** | **0** — no hardware named in the LCA; GB300 cluster known only from third parties | **0** for closed / **3** for open weights, e.g. Large 3 675B/41B ([Mistral 3](https://mistral.ai/news/mistral-3)) | **1** — per-response CO2e/water with a 400-token prompt but no energy (Wh) figure and full method unpublished ([LCA](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)) [>12 mo] | **0** | **2** — 45 mL and embodied per response, peer-reviewed, not assured ([LCA](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)) [>12 mo] |

### Assurance and future-disclosure commitments

| Company | Assurance | Commitments |
|---|---|---|
| Google | EY limited assurance (fleet metrics) | None found for per-prompt study |
| OpenAI | Watershed methodology review only | Site impact info on compute-campus page (unconfirmed) |
| Anthropic | None | Site emissions/water + yearly third-party verification (reported via secondary sources; primary page not located) |
| xAI | None | None found |
| Mistral | Peer review (Resilio, Hubblo), no assurance | Regular updates and ADEME Base Empreinte (not delivered as of Dec 2026) |
