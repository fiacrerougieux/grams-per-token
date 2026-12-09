# How ML/LLM carbon papers and tools treat renewable procurement (location-based vs market-based vs marginal)

Research date: 2026-12-09. Items marked **[verified this session]** were checked against the primary source during this research. Items marked **[from recall, not re-verified]** are well-known figures from the cited papers that were not re-fetched this session. The report writer should re-check them before quoting exact numbers.

## Q1. Papers: which emission factor each uses, why, and how much it matters

### Takeaway
Almost all academic estimates (Strubell, Lacoste, Luccioni BLOOM and Power Hungry Processing, LLMCarbon, Jegham, the 2026 hyperscale and token-method papers) use **location-based, average grid intensity**. That is the factor that is available, and it matches GHG Protocol location-based accounting. Dodge et al. 2022 is the main exception: it uses **hourly marginal** intensity. Corporate disclosures do the opposite. Google (Patterson 2021/22, Elsworth 2025) uses **market-based or CFE-adjusted** factors, and Meta's Llama cards report **both**, with market-based = 0. The 2026 literature (the Watershed/Stanford white paper, Zhang et al. WWW'26) recommends **dual reporting**, with long-run marginal as an optional third figure.

### Cited findings: catalogue

**Corporate / provider disclosures**

- **Elsworth et al. 2025 (Google), "Measuring the environmental impact of delivering AI at Google scale", arXiv 2508.15734** [verified this session]
  - Factor: **market-based only**. "We consider MB GHG emissions for all metrics presented in this paper." — [arXiv HTML](https://arxiv.org/html/2508.15734)
  - Justification: GHG Protocol Scope 2 market-based guidance. "MB emissions credit companies for carbon-free energy purchases." — [arXiv HTML](https://arxiv.org/html/2508.15734)
  - Results: the median Gemini Apps text prompt uses 0.24 Wh and emits 0.03 gCO2e (comprehensive boundary). That splits into Scope 2 MB 0.023 g and Scope 1+3 0.010 g. The narrower "existing approach" gives 0.02 g. — [arXiv HTML](https://arxiv.org/html/2508.15734)
  - Grid factors in the paper:
    - 2024: location-based (LB) 345 gCO2e/kWh, minus CFE reduction 251, gives market-based (MB) 94.
    - 2023: LB 366, MB 135.
    - The paper applies the previous calendar year's factors. — [arXiv HTML](https://arxiv.org/html/2508.15734)
  - **No location-based per-prompt figure is published.**
  - Inference: applying LB 345 instead of MB 94 is a 3.7x factor on the Scope 2 part. That would put Scope 2 at about 0.084 g and the total at about 0.09 g, roughly 3x the headline 0.03 g. This is our calculation, not Google's.
  - The 44x one-year reduction in emissions per prompt breaks down as follows. It is not driven mainly by procurement. — [arXiv HTML](https://arxiv.org/html/2508.15734)
    - 33x less energy per prompt (23x from model improvements, 1.4x from utilization).
    - 1.4x from MB emissions intensity (workload location plus clean-energy procurement).

- **Patterson et al. 2021, "Carbon Emissions and Large Neural Network Training", arXiv 2104.10350; Patterson et al. 2022, "The Carbon Footprint of ML Training Will Plateau, Then Shrink", IEEE Computer, arXiv 2204.05149** [from recall, not re-verified]
  - Factor: data-center-specific gross and net factors that use Google's hourly or annual **CFE%**, i.e. CFE-adjusted/market-like.
  - They argue that choosing datacenter, location and hardware can cut CO2e by about 100–1000x. They promote the "4Ms" (model, machine, mechanization, map).
  - The 2022 paper notes that Google matched 100% of annual electricity with renewables.
  - Meta's Llama cards cite 2204.05149 as their methodology. — [NVIDIA Llama 4 card mirror](https://docs.api.nvidia.com/nim/reference/meta-llama-4-scout-17b-16e-instruct); [HF discussion](https://huggingface.co/meta-llama/Llama-3.1-8B/discussions/34)
  - A Hugging Face user notes that the paper cited is Google's, not Meta's. — [HF discussion](https://huggingface.co/meta-llama/Llama-3.1-8B/discussions/34)

- **Meta Llama model cards (2023–2025)** [verified via mirrors this session]
  - Factor: **both reported**.
  - Llama 3.1: 8B is 420 t, 70B is 2,040 t, 405B is 8,930 t, for a total of **11,390 tCO2eq location-based and 0 market-based**. — [NVIDIA NIM mirror of model card](https://docs.api.nvidia.com/nim/reference/meta-llama-3_1-405b)
  - Justification quoted from the card: Meta "has maintained net zero greenhouse gas emissions in its global operations and matched 100% of its electricity use with renewable energy, therefore the total market-based greenhouse gas emissions for training were 0 tons CO2eq." — [HF discussion quoting README](https://huggingface.co/meta-llama/Llama-3.1-8B/discussions/34)
  - Llama 4: Scout is 1,354 t and Maverick is 645 t, for a total of **1,999 t location-based and 0 market-based**. — [NVIDIA Llama 4 Scout card](https://docs.api.nvidia.com/nim/reference/meta-llama-4-scout-17b-16e-instruct)
  - Llama 2 instead said 539 tCO2eq, "100% directly offset". — [HF discussion](https://huggingface.co/meta-llama/Llama-3.1-8B/discussions/34)
  - This is the canonical "infinite ratio" example: LB/MB is undefined because MB = 0.

- **Mistral Large 2 LCA (July 2025; Carbone 4 + ADEME; peer-reviewed by Resilio and Hubblo)** [partly verified]
  - Results: 20.4 ktCO2e for training plus 18 months of use. Marginal inference is 1.14 gCO2e per 400-token Le Chat response, excluding user terminals. Includes upstream (hardware) emissions. — [Mistral blog](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai); [Simon Willison summary](https://simonwillison.net/2025/Jul/22/mistral-environmental-standard/)
  - It follows ISO 14040/44 and the GHG Protocol Product Standard. — [MultiLingual](https://multilingual.com/mistral-ai-lifecycle-analysis/)
  - Mistral notes that computation often happens in carbon-intensive regions. — [Mistral blog](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
  - Gap: I could not confirm the grid factor (location- vs market-based) from public summaries. An LCA under ADEME/ISO norms would normally use a location/average mix, but this is not verified.

- **OpenAI / Sam Altman, "The Gentle Singularity" (June 2025)** [from recall]
  - Claims an average ChatGPT query uses about 0.34 Wh and about 0.000085 gallons of water.
  - **No carbon factor, no methodology, no boundary.** — [blog.samaltman.com](https://blog.samaltman.com/the-gentle-singularity)
  - Any CO2 derived from it depends entirely on the factor the user picks.

- **Wu et al. 2022 (Meta), "Sustainable AI: Environmental Implications, Challenges and Opportunities", MLSys, arXiv 2111.00364** [from recall]
  - Reports Meta's operational footprint both with and without renewable matching.
  - Argues that as operations are covered by renewables, **embodied carbon becomes dominant**.
  - Typical framing: location-based is gross and market-based is net of renewable purchases.

**Academic estimates**

- **Strubell, Ganesh, McCallum 2019 (ACL), arXiv 1906.02243** [from recall]
  - Factor: **location-based US average**, 0.954 lbCO2/kWh (about 433 g/kWh), from EPA, with PUE 1.58.
  - Shows US-average vs provider energy mixes (e.g. Google's reported renewable share), but uses the US average for all estimates.
  - Its famous "626,155 lb CO2e" NAS figure is location-based.
  - Patterson 2021 later argued this overstated the footprint of NAS by about 88x, partly because of factor and datacenter choice. — [arXiv](https://arxiv.org/abs/1906.02243)

- **Lacoste et al. 2019, "Quantifying the Carbon Emissions of Machine Learning" (ML CO2 Impact), arXiv 1910.09700** [from recall]
  - Factor: **location-based regional grid factors per cloud region**.
  - Shows per-region intensity spans of roughly 20 to 800+ gCO2e/kWh.
  - Mentions that offsets/RECs exist but warns these are not equivalent to low-carbon grid power.
  - Recommends choosing low-carbon regions. — [arXiv](https://arxiv.org/abs/1910.09700)

- **Luccioni, Viguier, Ligozat 2022/2023, "Estimating the Carbon Footprint of BLOOM" (JMLR 2023), arXiv 2211.02001** [from recall]
  - Factor: **location-based French grid**, about 57 gCO2e/kWh (Jean Zay, mostly nuclear).
  - Results: dynamic training about 24.7 t; including idle and embodied about 50.5 t.
  - Compares with GPT-3 (about 502 t at about 429 g/kWh) and OPT (about 70 t at about 231 g/kWh) to show grid intensity is the dominant driver.
  - Uses a six-year hardware life for embodied emissions. — [arXiv](https://arxiv.org/abs/2211.02001); the six-year detail is corroborated in [Watershed white paper](https://arxiv.org/pdf/2608.06733)

- **Luccioni, Jernite, Strubell 2024, "Power Hungry Processing" (ACM FAccT 2024), arXiv 2311.16863** [from recall]
  - Measures energy with CodeCarbon on its own hardware, so it inherits CodeCarbon's **location-based** grid factor.
  - Headline: image generation ≈ 2.9 kWh per 1,000 inferences, vs ~0.002 kWh for text classification.
  - The Watershed white paper uses this study as a direct-measurement anchor. — [Watershed white paper](https://arxiv.org/pdf/2608.06733)

- **Dodge et al. 2022, "Measuring the Carbon Intensity of AI in Cloud Instances" (FAccT '22), arXiv 2206.05229** [verified this session]
  - Factor: **location-based and time-specific marginal emissions** per kWh, on Azure. — [arXiv](https://arxiv.org/abs/2206.05229)
  - Finding: region is the biggest lever. Intensity ranges about 200–755 gCO2/kWh across regions. The most efficient regions produce about one-third of the emissions of the least efficient. — [Nature news](https://media.nature.com/original/magazine-assets/d41586-022-01983-7/d41586-022-01983-7.pdf)
  - Also tests time-of-day shifting and pausing jobs above a marginal-intensity threshold.
  - WattTime lists the paper and hosts a copy, but the marginal-data vendor was not confirmed in snippets. — [WattTime](https://watttime.org/wp-content/uploads/2023/11/2206.05229-arxiv-CS-ML-Measuring-Carbon-Intensity-AI.pdf)

- **Faiz et al., "LLMCarbon" (ICLR 2024), arXiv 2309.14393** [from recall]
  - Factor: user-supplied **location/datacenter carbon intensity** per kWh, plus an embodied model. No market-based attribution.
  - Zhang et al. (WWW'26) describe LLMCarbon as state of the art but location-based: "current methods all rely on location-based carbon attribution." — [WWW'26 PDF](https://wangdan.people.ust.hk/Publication/WWW26-PPA.pdf)

- **Jegham et al. 2025, "How Hungry is AI?", arXiv 2505.09598 (v1–v6, May–Nov 2025)** [verified this session]
  - Factor: grid carbon intensity factors (CIF) assigned "according to each cloud provider's data center locations", described as "largely driven by the regional electricity mix". In effect this is **location-based**, although the paper never uses the term.
  - CIF and PUE values:

    | Provider / host | CIF (kgCO2e/kWh) | PUE |
    |---|---|---|
    | Azure (OpenAI) | 0.35 | 1.12 |
    | AWS (Anthropic, Llama) | 0.287 | 1.14 |
    | DeepSeek in China | 0.6 | 1.27 |

  - Sources: eGRID, IEA, Electricity Maps.
  - **No discussion of RECs, PPAs or market-based accounting, and no CIF sensitivity analysis.** — [arXiv HTML v5](https://arxiv.org/html/2505.09598v5)
  - Headline: GPT-4o short query ≈ 0.42 Wh. The most intensive models exceed 29 Wh per long prompt (v3+; v1 said 33 Wh). — [arXiv](https://arxiv.org/abs/2505.09598v6)

- **Morrison et al. 2025, "Holistically Evaluating the Environmental Impact of Creating Language Models" (OLMo, ICLR 2025), arXiv 2503.05804**
  - Appeared in search results; it accounts for location-based grid intensity of the training cluster. — [arXiv](https://arxiv.org/pdf/2503.05804)
  - Detail not re-verified.

- **Guidi, Dominici, ... Bargagli-Stoffi 2026, "Assessing the Carbon Emissions and Energy Consumption of U.S. Hyperscale Data Centers", arXiv 2606.05420 (June 2026)** [verified this session]
  - Factor: **attributional, generation-weighted average** from eGRID2023.
  - Results: about 45 Mt CO2 (range 37–54) across 403 facilities. The data-center-weighted intensity is about 545 g/kWh, roughly 48% above the US average of about 370.
  - Does **not** evaluate market-based factors. For siting or new-load decisions it says "it will be important to use consequential methods". — [arXiv HTML](https://arxiv.org/html/2606.05420v1)

- **Llopis-Garcia 2026, "Accounting for Purchased AI Inference in Corporate GHG Inventories: A Token-Based Method" (Sustainable Production and Consumption; arXiv 2606.10660 v4, Nov 2026)** [verified this session]
  - Factor: **location-based, life-cycle** (combustion plus upstream) grid intensity of the serving region. Explicitly "not the combustion-only factor a provider uses for its own Scope 2."
  - Rows (kg/kWh): global 0.4832, EU-27 0.2360, US East 0.3038, Sweden 0.0384. Data from Ember and eGRID, 2023.
  - Recommendations:
    - Use the global row when routing is unknown.
    - A data-residency marketing statement does not count as a commitment.
    - Pin one dataset version per year.
  - Silent on market-based and marginal factors. — [arXiv HTML](https://arxiv.org/html/2606.10660)

**2025–2026 critiques and frameworks specific to market-based claims for AI**

- **Zhang, Deng, He, Wang, "Fairer AI Carbon Accounting: Incorporating Market-based Attribution and Uncertainty..." (PUMA), WWW '26 (ACM Web Conf, Apr 2026)** [verified this session]
  - Argues the *opposite* direction from the critics. Location-based methods overestimate the footprint of PPA holders and **underestimate the footprint of non-PPA consumers**, because they ignore the residual mix, which grows dirtier as PPAs grow. Germany is cited as having renewables "100% contracted out" in 2024 (AIB residual mix).
  - GPT-3 training numbers:
    - Non-PPA company, location vs residual-mix median: 307 vs 776 kg (Germany, +153%); 283 vs 411 kg (Netherlands, +45%).
    - At 90% PPA coverage in the Netherlands: **location-based median 282.51 kg vs market-based 41.09 kg, over 6x**.
  - Deviation vs LLMCarbon reaches about 201% for operational carbon. — [WWW'26 PDF](https://wangdan.people.ust.hk/Publication/WWW26-PPA.pdf)

- **Bistline (Watershed) with Davis (Stanford), Suh (Tsinghua) et al. 2026, "Estimating GHG Emissions from AI Use: Framework for Corporate-Level Measurement", arXiv 2608.06733** [verified this session]
  - "most academic studies use average grid intensity because it is the most available option and aligns with GHG Protocol location-based accounting, but some specifications also permit long-run marginal rates… Long-run marginal rates in particular may be more theoretically appropriate for large and growing loads… but they are rarely used in practice and methodologically contested."
  - PPAs and RECs "can reduce market-based emissions even when the local grid is carbon-intensive, which potentially produces a large gap."
  - Raises hourly and geographic matching, and load balancing across data centers.
  - About 30% of planned US data center capacity plans behind-the-meter generation, about 75% of it gas. This generation is invisible to grid-average factors.
  - **Recommendation:** "the most defensible near-term approach is to follow existing GHG Protocol Scope 2 guidance and report both location- and market-based figures. A long-run marginal rate could be reported as an optional figure." It recommends dual reporting even though the AI emissions sit in customers' Scope 3.
  - Notes that the proposed GHG Protocol Scope 2 revision may change rules on energy attribute certificate (EAC) crediting. — [arXiv PDF](https://arxiv.org/pdf/2608.06733)

- **Guardian analysis (Sept 2024)**
  - For 2020–2022, the real (location-based) in-house data-center emissions of Google, Microsoft, Meta and Apple are "probably" **662% higher (about 7.6x)** than reported market-based figures.
  - Meta 2022: **273 t market-based vs >3.8 Mt location-based**, roughly 14,000x.
  - Microsoft 2022: 280,782 t vs 6.1 Mt, about 22x.
  - Reported via secondary outlets; I did not access the original Guardian article. — [AOL/Guardian syndication](https://www.aol.com/finance/data-center-emissions-probably-662-150002099.html); [Computing](https://computing.co.uk/news/2024/cloud/big-techs-datacentre-emissions-officially-reported)

- **Google Cloud 2023:** market-based emissions were 63% below location-based, yet **Google's customer carbon allocation uses location-based** (per search snippet; not opened). — via search results citing [Carbon accounting in the Cloud, arXiv 2406.09645](https://arxiv.org/pdf/2406.09645)

- **IEA "Energy and AI" (April 2025)** [from recall, not verified this session]
  - Models data-center emissions using grid-average (location-based) generation mixes.
  - Discusses corporate PPAs as procurement, but does not net them out of physical emissions.
  - Needs verification before quoting.

### Inferences
- There is a clear sociological split. **Independent researchers use location-based (average) factors**: data availability, GHG Protocol LB, and Scope 2 "physical" reality. **Hyperscalers lead with market-based / CFE**. Meta's cards are the only common disclosure that prints both.
- For a calculator that estimates third-party API usage, the defensible default is **location-based for the serving region, with a global average when routing is unknown** (Llopis-Garcia). A **market-based figure can be shown alongside** where the provider publishes one (Watershed). Long-run marginal can be added as an optional "consequential" view.
- Zhang et al. supply the counter-argument to "market-based is greenwashing": location-based also misallocates, because it gives non-procurers a grid average that already includes renewables claimed by others. Only market-based with a **residual mix** for non-procurers avoids double counting.

### Gaps
- Google has not published a location-based per-prompt figure. My about 0.09 g estimate is derived, not reported.
- The Mistral LCA grid factor (location vs market) was not confirmed from the public summaries. The full report needs to be checked.
- The IEA *Energy and AI* treatment, and the exact factors and justifications in Strubell, Lacoste, Luccioni BLOOM, Power Hungry Processing, LLMCarbon and Patterson, were not re-fetched this session.
- I found no academic paper titled "the AI carbon accounting gap". The closest critiques are the Guardian analysis, the Watershed 2026 white paper and the WWW'26 PUMA paper.

## Q2. Tools: emission factor used, and whether users can adjust for renewables, PUE or provider

### Takeaway
Every mainstream open tool defaults to **location-based average grid intensity**, by country or cloud region. None implements GHG-Protocol market-based accounting with RECs/PPAs. The closest exceptions:
- Cloud Carbon Footprint has an optional GCP **CFE% adjustment**.
- Tools that take a user-supplied carbon intensity can be fed a market-based number manually.

PUE is usually adjustable. Carbontracker and CodeCarbon can pull **real-time** intensity, which is still average or location-based.

### Cited findings
- **EcoLogits (GenAI Impact)** [verified]
  - Electricity mix "averaged per country". GWP comes from Our World in Data; ADPe and PE come from ADEME Base Empreinte. The world default is used when the country is unknown.
  - Each provider has a default location and published PUE/WUE:
    - OpenAI: USA, PUE 1.20
    - Anthropic: USA, PUE 1.09–1.14
    - Google: USA, PUE 1.09
    - Mistral: Sweden, PUE 1.16
  - "We do not account for the local electricity generation (private power plants) specific to the data center."
  - No PPA or market-based handling. — [EcoLogits methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- **Cloud Carbon Footprint (Thoughtworks)** [verified]
  - "this application's focus is on providing a location-based cloud emissions estimate."
  - Grid factors:
    - US AWS/Azure regions: eGRID2023.
    - Non-US: carbonfootprint.com and EEA factors.
    - GCP: Google's published per-region factors.
    - Electricity Maps is optional.
  - Optional `GCP_USE_CARBON_FREE_ENERGY_PERCENTAGE` adjusts GCP factors by Google's CFE%, flagged as possibly inaccurate.
  - Market-based (RECs/PPAs) is welcomed as a contribution but not implemented.
  - Default PUE: AWS 1.135, GCP 1.1, Azure 1.185 (Appendix says 1.125). — [CCF methodology](https://www.cloudcarbonfootprint.org/docs/methodology/)
- **Green Algorithms (Lannelongue et al. 2021, Advanced Science; arXiv 2007.07610)** [partly verified]
  - Location-based carbon intensity per country or region, from 2020 Carbon Footprint data; range 19 g/kWh (Switzerland) to 880 g/kWh (Australia).
  - User-adjustable PUE, with a world-average default. — [arXiv](https://arxiv.org/pdf/2007.07610)
  - [from recall] The web calculator lets the user enter a custom carbon intensity and PUE, so a market-based value could be entered manually. There is no built-in REC/PPA logic.
- **CodeCarbon** [from recall; docs URL moved, page not retrieved]
  - Location-based: country energy-mix intensity, or cloud-provider region intensity.
  - Optional Electricity Maps API for real-time intensity.
  - Has a PUE parameter.
  - No market-based or REC option. Users could only override the intensity manually.
  - Docs: [docs.codecarbon.io](https://docs.codecarbon.io/)
- **ML CO2 Impact calculator (Lacoste et al.)** [from recall]
  - Location-based per cloud region and provider.
  - Its earlier version allowed a provider-specific offset note, but the calculation uses the grid factor. — [mlco2.github.io/impact](https://mlco2.github.io/impact/)
- **Carbontracker (Anthony et al. 2020)** [from recall]
  - Uses live intensity APIs (Electricity Maps / national grid APIs) where available, else a default average.
  - Location-based. No market-based option.
- **AI Energy Score (Hugging Face, 2025)** [from recall]
  - Reports **energy only** (Wh per 1,000 queries on standardized H100 hardware) as a star rating. It deliberately avoids carbon factors.
- **Boavizta (API / cloud-scanner)** [from recall]
  - Multi-criteria LCA. Usage impacts use an average electricity mix per country; the user can override the factor.
  - Location-based by default.
- **Electricity Maps-based tools**
  - Electricity Maps provides location-based (consumption-based, flow-traced) average and lifecycle intensities. Its data is used by CCF, Jegham et al. and the WWW'26 paper. — [CCF](https://www.cloudcarbonfootprint.org/docs/methodology/); [arXiv 2505.09598v5](https://arxiv.org/html/2505.09598v5)
  - Zhang et al. derive residual mixes from Electricity Maps and AIB data. — [WWW'26](https://wangdan.people.ust.hk/Publication/WWW26-PPA.pdf)
- **OUTSCALE and Scaleway** (European clouds following the ADEME datacenter category rules, which use the average mix per geographic area) explicitly adopt a location-based perspective. — [OUTSCALE methodology](https://fr.outscale.com/wp-content/uploads/2026/09/OUTSCALE_Carbon_Footprint_Methodology_v1.2-20261.pdf); [Scaleway](https://www.scaleway.com/en/docs/environmental-footprint/additional-content/environmental-footprint-calculator/)

### Inferences
- A token-trace calculator offering "location-based default plus optional provider market-based overlay" would be **more** flexible than any open tool reviewed.
- Defaulting to location-based is the field norm, so it is easy to defend in a related-work paragraph.

### Gaps
- The current CodeCarbon, Carbontracker, Boavizta and AI Energy Score docs were not fetched this session (the CodeCarbon docs URL returned 404). Their details are from recall.

## Q3. Marginal vs average factors for new data-center load (short-run vs long-run marginal)

### Takeaway
Attributional inventories use average (location-based) factors. Consequential questions ("what does adding this load or data center do?") call for marginal factors. For large, sustained new loads, **long-run marginal** rates are theoretically preferred: they include induced capacity changes and can be lower than short-run rates. They are rarely used and contested.

### Cited findings
- WattTime: for consequential LCAs of *new* loads, marginal factors are recommended; for attributional LCAs of existing loads, average factors are recommended. — [WattTime average vs marginal](https://watttime.org/data-science/data-signals/average-vs-marginal/)
- Gagnon et al. 2022 (PNAS), "Short-run marginal emission rates omit important impacts of electric-sector interventions."
  - Using NREL Cambium, long-run marginal rates for an EV-charging example were 286–336 kg/MWh, vs 591–631 kg/MWh short-run (2022).
  - In this case short-run rates roughly double the impact estimate. This is an EV example, not data centers.
  - — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9894150/)
- Long-run marginal factors assume the modeled load is the only new load. That assumption is problematic when many data centers arrive at once. — [ACEEE survey](https://www.aceee.org/sites/default/files/pdfs/u2401.pdf)
- A 2026 grid-headroom study: in the South Atlantic region, about 75% of energy served to new large loads comes from higher capacity factors at existing coal and gas units, plus about 29 TWh of extra imports. Region-level carbon accounting of data-center load "will systematically miss this leakage." — [arXiv 2611.00462](https://arxiv.org/pdf/2611.00462)
- Guidi et al. 2026: the marginal "responding" plants "generally do not have the same emissions rates" as the average. They call for consequential methods for siting decisions and hourly modeling. — [arXiv 2606.05420](https://arxiv.org/html/2606.05420v1)
- Watershed 2026: long-run marginal rates are "more theoretically appropriate for large and growing loads" but "rarely used in practice and methodologically contested". They are offered as an optional third figure. — [arXiv 2608.06733](https://arxiv.org/pdf/2608.06733)
- Dodge et al. 2022 is the main ML paper using (short-run, hourly) marginal intensity for workload shifting decisions. — [arXiv 2206.05229](https://arxiv.org/abs/2206.05229)

### Inferences
- For per-query attribution, use average/location-based factors. Marginal rates suit "should I shift or shed this load" advice, e.g. a Reduction Advisor feature.
- Short-run marginal rates in gas- or coal-on-the-margin grids are often **higher** than average. Long-run marginal rates can be lower or higher depending on the build-out.

### Gaps
- I found no peer-reviewed long-run marginal estimate specific to AI data centers (Cambium applied to data-center load).

## Q4. Examples where market-based and location-based differ by more than 10x for the same AI workload

### Takeaway
Yes. Meta's Llama training is the cleanest case: location-based is thousands of tonnes and market-based is 0, so the ratio is infinite. Company-level data center figures show about 22x (Microsoft) and about 14,000x (Meta). Google's Gemini factors give only about 3.7x. Modelled PPA scenarios give about 6–7x.

### Cited findings
- Llama 3.1: 11,390 t location-based vs 0 market-based (ratio infinite). — [NVIDIA mirror](https://docs.api.nvidia.com/nim/reference/meta-llama-3_1-405b)
- Llama 4: 1,999 t vs 0. — [NVIDIA mirror](https://docs.api.nvidia.com/nim/reference/meta-llama-4-scout-17b-16e-instruct)
- Meta data centers 2022: about 3.8 Mt location-based vs 273 t market-based, roughly 14,000x. — [AOL/Guardian](https://www.aol.com/finance/data-center-emissions-probably-662-150002099.html)
- Microsoft 2022: 6.1 Mt vs 280,782 t, about 22x. — [AOL/Guardian](https://www.aol.com/finance/data-center-emissions-probably-662-150002099.html)
- Four companies, 2020–22: location-based about 7.6x market-based (+662%). — same source
- Google 2024 grid factors: location-based 345 vs market-based 94 g/kWh, about 3.7x. — [Elsworth et al.](https://arxiv.org/html/2508.15734)
- Google Cloud 2023: market-based 63% below location-based, about 2.7x (search snippet via [arXiv 2406.09645](https://arxiv.org/pdf/2406.09645)).
- PUMA, GPT-3 training in the Netherlands with 90% PPA coverage: 282.5 vs 41.1 kg, about 6.9x. — [WWW'26](https://wangdan.people.ust.hk/Publication/WWW26-PPA.pdf)
- For comparison, grid location alone moves results about 3.7x across Azure regions (Dodge) and up to about 46x between Switzerland and Australia (Green Algorithms intensities, 19 vs 880 g/kWh). — [Nature](https://media.nature.com/original/magazine-assets/d41586-022-01983-7/d41586-022-01983-7.pdf); [arXiv 2007.07610](https://arxiv.org/pdf/2007.07610)

### Inferences
- Ratios above 10x arise when a company claims 100% annual matching with unbundled RECs or PPAs (Meta, Microsoft). Google's hourly-CFE-oriented market-based factor yields a much smaller (about 3–4x) gap.
- For a calculator, the factor choice can matter about as much as the energy estimate. This argues for showing both factors and labelling them explicitly.

### Gaps
- No provider discloses per-query location-based and market-based values side by side. Per-query >10x examples must be derived by applying a provider's market-based factor (e.g. Meta's 0) to an energy estimate.
