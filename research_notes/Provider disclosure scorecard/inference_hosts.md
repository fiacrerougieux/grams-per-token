# Inference hosts: public energy and emissions disclosure scorecard (as of 2026-12-10)

Scope: Nebius, Crusoe, CoreWeave, Together AI, Fireworks AI, DeepInfra, Groq, Cerebras. Grades follow the rubric (location, pue, hardware, per_request_energy, accounting, water_embodied; model_size skipped). Only public documents written by the company itself, including SEC filings and company press releases, count toward a grade. Third-party sources appear only as context. Where I was torn between two grades I gave the lower one and say why. Hardware and location are graded on what the host discloses about its **shared/serverless** inference. Where a customer picks hardware or region for a dedicated endpoint, that is noted but does not raise the grade.

## Q1. Nebius and Crusoe sustainability reports (PUE per site, renewable claims, accounting, water)

### Takeaway
Nebius and Crusoe are the only two of the eight hosts that publish a sustainability report with GHG inventories. Both report **location-based and market-based Scope 2** (accounting = 2), and both disclose a fleet-level water or embodied total (water_embodied = 1). Nebius alone publishes **measured per-site PUE** (Finland-1 1.20, France-1 1.23), but it is **not externally assured**, so pue = 2, not 3. Crusoe publishes only **design** PUE (1.2–1.4, Abilene), so pue = 1. Neither discloses hourly CFE, a per-request energy figure, or per-request location.

### Cited Findings

**Nebius: 2025 Sustainability Report (PDF; published about July 2026: "The month we published this report, Nebius turned two"; PDF timestamp 2026-07-31)**
- PUE, fleet: "1.25 average PUE on 7 sites. 2025". Portfolio PUE is "the average of each site's annual PUE, weighted by IT load". — [Nebius 2025 Sustainability Report](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- PUE, per site: the per-site table lists "Finland-1 1.20" and "France-1 1.23". Iceland-1, UK-1, New Jersey-1 and Missouri-1 "are included in the portfolio weighted average only". The Finland-1 best month was 1.15. — [same](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- PUE assurance: "PUE figures for colocation sites are reported by the partner and have not been independently audited by Nebius. Site-reported PUE may reflect either metered facility performance or a contractual PUE parameter." A full-text search of the report found no external assurance statement. — [same](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- Accounting: "Scope 2 emissions are reported under both location-based and market-based methods, which produced materially different results in 2025." Scope 2 was **61,161 tCO2e market-based and 27,074 tCO2e location-based**. Scope 1+2 was 65,001 tCO2e MB and 30,914 tCO2e LB, and "Scope 3: N/A". Finland-1 had a "production mix factor… 33 gCO₂e/kWh" and a "residual mix factor… 406 gCO₂e/kWh". — [same](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- Renewable claims are annual and site-level, with no hourly figure: "the PPA for Finland-1 we signed in 1H 2026 is expected to cover 100% renewable electricity for the site". Also: "Other sites sourcing renewable electricity include France, Iceland, and the UK, where colocation partners cover Nebius's electricity use with renewable electricity sources." — [same](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- Water: "Total data center water withdrawal 23,909" m³ (2025), of which "Finland-1 1,459". Finland-1 WUE was 0.018 L/kWh. Scope 3, including embodied hardware, is not calculated: "we did not calculate Scope 3 emissions for 2025". — [same](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- Energy headline: "Nebius-designed servers… draw ~20% less electricity per unit of compute than the most popular off-the-shelf alternatives (empirical benchmarking)". This is a server claim, not a per-token or per-request figure. — [same](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)
- A Nebius blog post is titled "Nebius achieves up to 13× higher throughput per MW on NVIDIA Vera Rubin NVL72" (2026; page not read in full). — [Nebius blog](https://nebius.com/blog/posts/nebius-achieves-nvidia-vera-rubin)
- Location: Token Factory data centres are "located in Finland and France and US", with region base URLs for eu-north1 (default host), eu-west1 and us-central1. — [Nebius Token Factory](https://nebius.com/services/token-factory/enterprise-grade-inference); [Nebius docs](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane) (both from the existing repo report; the report names sites Finland-1, France-1, Iceland-1, UK-1, New Jersey-1 and Missouri-1)
- Hardware: the Token Factory model catalogue names serving hardware for only one of about 25 models: MiniMax-M3 is "served on B200 via vLLM with EAGLE3 speculative decoding". The docs list L40/H100/H200/B200 as endpoint GPU options. — [Nebius models page](https://nebius.com/token-factory/models) (undated, accessed 2026-12-10); [Token Factory docs overview](https://docs.tokenfactory.nebius.com/ai-models-inference/overview)

**Crusoe: 2025 Impact Report (PDF, covering calendar 2025; published 2026, with figures "as of March 2026"; previous notes date it May 2026)**
- PUE (design only): "data centers designed for annualized PUE 1.2–1.4 vs. industry average 1.54; 2026 Project Sustainability Requirements tighten target to 1.1–1.25". The highlights page shows "1.2-1.4 annualized design PUE" next to the Abilene Stargate campus. No measured or per-site operational PUE is published. — [Crusoe 2025 Impact Report](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf); [Crusoe blog](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report)
- Accounting (GRI 305-2): "Location-based: 18,600 mtCO2e (2025)" and "Market-based: 0 mtCO2e 100% of purchased electricity matched with renewable instruments (PPAs, RECs, GOs, i-RECs)". The text adds: "We continue to match 100% of purchased electricity with renewable energy instruments — such as VPPA and EACs". Matching is annual, with no hourly CFE. — [Crusoe 2025 Impact Report](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)
- Embodied / Scope 3: "579,400 mtCO2e (2025); vs. 60,400 mtCO2e (2024 restated)". "In 2025, our emissions include the embodied carbon of the first two buildings at our Abilene Stargate campus." — [same](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)
- Water (design, not a measured total): "Closed-loop, non-evaporative cooling as default — initial fill ~1,000,000 gallons per building; no additional water consumed during normal operations". The report also gives a "Near 0 annualized design cooling WUE". — [same](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)
- Inference efficiency (throughput, not energy): MemoryAlloy (Atero) in managed inference gives "9.9x Faster time-to-first-token", "5x Higher throughput" and "4x Gain in queries per second". The CEO quote links this only qualitatively to "more useful intelligence produced per kilowatt hour consumed". — [same](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)
- Location: the official locations list has seven data centres with region IDs, e.g. "Houston, TX | us-southcentral1-a" and "Norway | eu-norway1-a", plus Virginia, Ohio, Sparks NV and Iceland ×2. The page does not tie managed inference to any region. — [Crusoe docs: Locations](https://docs.crusoe.ai/locations/index.html) (undated, © 2026)

### Inferences
- The repo's `provider_zones.json` describes Nebius's 1.25 fleet PUE as "Audited". The report says the opposite for colocation sites, and I found no third-party assurance statement. **That label should be changed to "self-reported, not assured".**
- Nebius's Finland-1 gap (LB 33 vs residual mix 406 g/kWh) shows how much a carbon calculator's result depends on choosing LB or MB for Nordic sites.
- Crusoe's PUE is a design figure. Abilene serves Oracle/OpenAI, not Crusoe Cloud inference (repo report), so it should not be used as Crusoe Cloud's operating PUE.

### Gaps
- No measured Crusoe PUE, and no PUE for Crusoe's Iceland or Norway sites.
- I found no Nebius or Crusoe statement on which region serves which serverless model.

## Q2. CoreWeave 10-K / sustainability statements

### Takeaway
CoreWeave has no sustainability report. The FY2025 10-K says it is "evaluating and measuring" Scope 1 and 2 and is "collecting" PUE data, with no figures. The only renewable claims are qualitative or site-level (Stockholm). That gives pue = 0, per_request_energy = 0, water_embodied = 0 and accounting = 1 (on the strength of the site-level renewable claim). Location is graded 1, because the regions docs that earlier showed availability zones are now behind an access code.

### Cited Findings
- 10-K FY2025 (fiscal year ended 2025-12-31, filed 2026-03-02): "We are currently evaluating and measuring Scopes 1 and 2 GHG emissions from our facilities and data center operations and will soon begin to evaluate… Scope 3". — [CoreWeave FY25 10-K](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf)
- PUE: "We work with our data center partners to track Power Usage Effectiveness ("PUE")… We are collecting the necessary PUE data". No value is given. — [same](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf)
- Renewables: "several of the existing data centers in the United States and Europe in which we are a tenant are powered by non-emitting sources of energy". Also: "many of CoreWeave's data centers draw on renewable energy". — [same](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf)
- Scale and location: "As of December 31, 2025, we operated 43 data centers with over 850 MW of active power", "operating in six countries total". — [same](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf). The Q3 2026 10-Q has no sustainability metrics (full-text search for PUE, renewable and greenhouse found nothing). — [CoreWeave Q3 2026 10-Q](https://s205.q4cdn.com/133937190/files/doc_financials/2026/q3/CoreWeave-Inc-10-Q-Q3-2026.pdf)
- Site-level renewable claim (2026-06-24): "Both campuses will be powered by renewable energy sources" (Conapto, Stockholm; "initial capacity already online at Stockholm 4 South"). — [CoreWeave newsroom](https://coreweave.com/news/coreweave-partners-with-conapto-to-expand-ai-cloud-capacity-in-sweden-powered-by-renewable-energy)
- The regions docs page that the repo previously cited for eight US availability zones now returns "Access Restricted… provide your access code". — [CoreWeave docs: regions](https://docs.coreweave.com/docs/platform/regions) (checked 2026-12-10)
- Context (third party): Computing calls CoreWeave "very shy" on sustainability data and says "non-emitting" is not explained. — [Computing 2026](https://www.computing.co.uk/research/2026/sustainability-mirage-heart-of-neocloud)

### Inferences
- Accounting 1 is a generous reading: the claim covers one campus and gives no share of the fleet or matching basis. A stricter reading gives 0.
- The 10-K language ("evaluating and measuring", "collecting PUE data") suggests a first inventory may come in the FY2026 10-K or a CSRD-driven report. That is speculation.

### Gaps
- No CoreWeave PUE, emissions, water or hardware-per-endpoint disclosure found. The regions doc can no longer be checked publicly.

## Q3. Together / Fireworks / DeepInfra data-centre and hardware disclosures

### Takeaway
None of the three publishes PUE, emissions, renewable procurement or water data. That gives 0 on pue, per_request_energy, accounting and water_embodied. They differ only on location: Fireworks publishes a region catalogue (2), while Together (countries) and DeepInfra (one city of nine sites) get 1. All three get hardware = 1: fleet GPU types are public, but per-model serverless hardware is not. Hardware is chosen per endpoint only for dedicated deployments.

### Cited Findings
- **Together:** European expansion "in France, the UK, Italy, and Portugal" with "Nearly 100,000 NVIDIA Blackwell and future-generation GPUs". The only environmental language is "sustainable" and "reduced environmental impact", with no figures (2025-06-12). — [Together blog](https://www.together.ai/blog/together-ai-expands-in-europe)
- Together's 2023 "green zone" with Crusoe is described as compute that significantly reduces carbon emissions. It is qualitative, has no renewable share and is historical. — [Together blog](https://together.ai/blog/together-crusoe-reduce-carbon-impact-of-generative-ai)
- Together lists GB200 NVL72 only as a reserved cluster product. — [Together GB200 page](https://www.together.ai/gpu/nvidia-gb200-nvl72)
- **Fireworks:** the region docs say "Single regions are concrete locations (e.g. `US_IOWA_1`, `EU_FRANKFURT_1`)", with a table of regions across APAC, Europe and North America and the accelerators offered in each. The page does not mention serverless and has no date. — [Fireworks docs: Regions](https://docs.fireworks.ai/deployments/regions)
- Fireworks describes serverless as "US-only" (from the repo report). — [Fireworks for enterprise](https://fireworks.ai/solutions/for-enterprise)
- Fireworks AMD page: Llama 3.1 405B served on MI300X (from the repo's hardware notes). — [Fireworks x AMD](https://fireworks.ai/partners/amd)
- **DeepInfra:** the 2026-07-08 press release announces a 1.7 MW Toronto site with 1,000+ NVIDIA B300 GPUs, its ninth data centre and first outside the US. The release was blocked (403), so I have no verbatim quote. Reprints and DCD carry it; eStruxture was named only in an email to DCD. — [GlobeNewswire (DeepInfra release)](https://www.globenewswire.com/news-release/2026/07/08/3324125/0/en/deepinfra-expands-ai-inference-capacity-with-first-international-data-center-in-toronto.html); [StorageNewsletter reprint](https://www.storagenewsletter.com/2026/07/10/deepinfra-expands-ai-inference-capacity-with-first-international-data-center-in-toronto/); [DCD](https://www.datacenterdynamics.com/en/news/deepinfra-deploys-ai-inference-cloud-in-toronto-canada-data-center/)
- Searches for "sustainability", "renewable", "carbon" and "PUE" disclosures by Together, Fireworks or DeepInfra returned nothing first-party. — [search: Together](https://together.ai/blog/together-crusoe-reduce-carbon-impact-of-generative-ai) (the only hit), and the earlier repo note in `research_notes/Provider PPAs and renewable accounting/provider_procurement.md`

### Inferences
- These three rent colocation space or neocloud capacity (Together's subprocessors include Crusoe, Oracle, AWS, Applied Digital and IREN, per the repo report). Any emissions data would sit with their landlords, not with them, so location-based grid factors are the only defensible default.
- Fireworks' region catalogue covers dedicated deployments. For untagged serverless traffic the location is effectively only "US", which argues for 1. I kept 2 because the company does publish a region-level list of where it serves models.

### Gaps
- No verbatim DeepInfra quote (403). The locations of DeepInfra's eight US sites come from third parties, not DeepInfra.
- Per-model serverless hardware is unknown for all three.

## Q4. Groq and Cerebras energy-per-token claims and data-centre locations

### Takeaway
Both make relative energy headlines: Groq says "up to 10x" more efficient than GPUs, and Cerebras says "about one-third the power" (per_request_energy = 1). Neither publishes a J/token method. Both name live sites (location = 2). Cerebras claims renewable matching at its Oklahoma City site (accounting = 1). Groq has nothing on accounting. Neither discloses PUE, water or embodied carbon. The Cerebras S-1 has no energy, PUE, emissions or renewable disclosure.

### Cited Findings
- **Groq** energy claim: LPUs run models "up to 10x more efficiently from an energy perspective compared to GPUs", described as an architecture-level comparison (2025-03-07). — [Groq LPU page](https://groq.com/lpu/)
- The 2024 Groq power white papers that carried the 10x and "less than 1/10th the energy" claims now return 404 at groq.com. — [PowerPaper 2024 (404)](https://groq.com/wp-content/uploads/2024/07/GroqThoughts_PowerPaper_2024.pdf); [OnePager Power (404)](https://groq.com/wp-content/uploads/2024/05/GroqThoughts_OnePager-Power-VF.pdf)
- Third-party J/token figures (1–3 J/token for Groq, 10–30 J for GPUs) could not be traced to a live Groq source. — [arXiv survey](https://arxiv.org/pdf/2608.28048)
- Groq locations: "About 54 MW live across 13 data centers on four continents". The page lists only 11 named sites ("US-1 — Liberty Lake, USA" … "SA-1 — Riyadh, Saudi Arabia"). It makes no claims on energy, renewables, PUE or water (undated; mentions Q3 2026). — [Groq products](https://groq.com/products)
- The repo report updates the Saudi site to Dammam via a press release. The products page still says Riyadh, so the two first-party sources conflict.
- Groq hardware: LPU; the products page describes NVIDIA Groq 3 LPX racks ("256 LPU accelerators") as "When released". — [Groq products](https://groq.com/products)
- **Cerebras** energy claim: "our systems use about one-third the power of the fastest GPUs" for agentic and code workloads (2025-09-22). — [Cerebras OKC blog](https://www.cerebras.ai/blog/okc)
- Cerebras accounting (site-level, annual matching implied): "Every kilowatt-hour consumed here is matched with renewable energy added back to the grid." — [same](https://www.cerebras.ai/blog/okc)
- Cerebras water (qualitative): "Our closed-loop cooling minimizes water use, relying on outside air except on the hottest days." No PUE is given. — [same](https://www.cerebras.ai/blog/okc)
- Cerebras locations: Oklahoma City, plus Dallas, Minneapolis and California in the blog. The 2025 release lists six new sites. — [Cerebras OKC blog](https://www.cerebras.ai/blog/okc); [Cerebras press release](https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s)
- Cerebras S-1 (2026-04): full-text search found 0 hits for PUE, greenhouse, per token and per watt. "Renewable" appears only as "renewable software subscription". — [Cerebras S-1](https://www.sec.gov/Archives/edgar/data/2021728/000162828026025762/cerebras-sx1april2026.htm)
- Cerebras hardware: "our wafer-scale engine, our CS-system". — [Cerebras S-1](https://www.sec.gov/Archives/edgar/data/2021728/000162828026025762/cerebras-sx1april2026.htm). A CS-4 page claims "up to 10x more throughput per watt than CS-3" (seen in a search snippet, not read in full). — [Cerebras CS-4](https://cerebras.ai/cs4)

### Inferences
- Groq and Cerebras each run a single-architecture fleet, so the hardware behind any model is implicitly known (LPU, CS-3). I still graded hardware 1, because the rubric's "per model" needs an explicit per-model statement. Cerebras has also announced GB300 prefill plus CS-3 decode, which would break the uniform-fleet assumption.
- Groq's withdrawal of its power white papers leaves only one undated-method headline figure.

### Gaps
- No J/token methodology from either company. No PUE for any Groq or Cerebras site.

## Q5. Does any host return location or energy per request in its API?

### Takeaway
**No.** None of the eight returns data-centre location, region, energy or carbon in API responses. The closest are Groq's per-request timing fields and Fireworks' `perf_metrics`/headers, which include `backend-host` for dedicated deployments only. Nebius (regional base URLs) and Fireworks (`us.api.fireworks.ai`) let the caller **pin** a region, which fixes location by construction but is not reported back. Every host therefore gets location ≤ 2 and per_request_energy ≤ 1.

### Cited Findings
- Groq's response object has `usage` (queue_time, prompt_time, completion_time, total_time…), `system_fingerprint` and `x_groq`, described as "Groq-specific metadata for non-streaming chat completion responses". The example contains only `id`. There is no region or energy field. — [Groq API reference](https://console.groq.com/docs/api-reference)
- Fireworks returns `perf_metrics` (in headers for non-streaming, or in the body via `perf_metrics_in_response`). The metrics include timing, and for dedicated deployments only, `backend-host` ("Hostname of the backend server") and `deployment`. There are no region, hardware or energy fields. — [Fireworks API: chat completions](https://docs.fireworks.ai/api-reference/post-chatcompletions)
- Nebius Token Factory offers separate base URLs per region (eu-north1 default, eu-west1, us-central1). — [Nebius docs](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane)

### Inferences
- Region pinning (Nebius, Fireworks US host) is the nearest thing to per-request location. A calculator can treat a pinned request as zone-known. If the rubric counted pinning as "per request", Nebius location would be 3; I kept 2 because nothing is reported per request.

### Gaps
- I did not check Together, DeepInfra, Crusoe or Cerebras response schemas field by field. Their public API docs were not found to advertise any location or energy field.

## Summary table (grade, key URL)

| Host | location | pue | hardware | per_request_energy | accounting | water_embodied |
|---|---|---|---|---|---|---|
| Nebius | **2**: FI/FR/US regions, named sites ([docs](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane)) | **2**: FI-1 1.20, FR-1 1.23, not assured ([2025 SR](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)) | **1**: GPU fleet; only 1 model named on B200 ([models](https://nebius.com/token-factory/models)) | **1**: "~20% less electricity per unit of compute"; 13× per MW ([2025 SR](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)) | **2**: Scope 2 LB 27,074 / MB 61,161 t ([2025 SR](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)) | **1**: 23,909 m³ water withdrawal; no Scope 3 ([2025 SR](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z)) |
| Crusoe | **2**: 7 named sites/region IDs ([docs](https://docs.crusoe.ai/locations/index.html)) | **1**: design 1.2–1.4 only ([2025 IR](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)) | **1**: GPU fleet ([2025 IR](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)) | **0**: throughput claims only ([2025 IR](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)) | **2**: LB 18,600 / MB 0 t ([2025 IR](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)) | **1**: Scope 3 579,400 t incl. embodied ([2025 IR](https://media.ffycdn.net/us/crusoe/PL5TuZz5apXB9pVsd3H1.pdf)) |
| CoreWeave | **1**: "six countries"; AZ docs gated ([10-K](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf)) | **0**: "collecting… PUE data" ([10-K](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf)) | **1**: NVIDIA fleet ([10-K](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf)) | **0** | **1**: Stockholm "renewable energy sources" ([news](https://coreweave.com/news/coreweave-partners-with-conapto-to-expand-ai-cloud-capacity-in-sweden-powered-by-renewable-energy)) | **0** |
| Together AI | **1**: countries ([blog](https://www.together.ai/blog/together-ai-expands-in-europe)) | **0** | **1**: Blackwell fleet ([blog](https://www.together.ai/blog/together-ai-expands-in-europe)) | **0** | **0**: "sustainable" only | **0** |
| Fireworks AI | **2**: region catalogue (e.g. `US_IOWA_1`) ([docs](https://docs.fireworks.ai/deployments/regions)) | **0** | **1**: accelerators per region, not per model ([docs](https://docs.fireworks.ai/deployments/regions)) | **0** | **0** | **0** |
| DeepInfra | **1**: Toronto named; US sites not company-located ([release](https://www.globenewswire.com/news-release/2026/07/08/3324125/0/en/deepinfra-expands-ai-inference-capacity-with-first-international-data-center-in-toronto.html)) | **0** | **1**: B300 at Toronto ([release](https://www.globenewswire.com/news-release/2026/07/08/3324125/0/en/deepinfra-expands-ai-inference-capacity-with-first-international-data-center-in-toronto.html)) | **0** | **0** | **0** |
| Groq | **2**: 11 named sites ([products](https://groq.com/products)) | **0** | **1**: LPU fleet ([products](https://groq.com/products)) | **1**: "up to 10x" ([LPU](https://groq.com/lpu/)) | **0** | **0** |
| Cerebras | **2**: OKC and named sites ([OKC blog](https://www.cerebras.ai/blog/okc)) | **0** | **1**: CS-3 fleet ([S-1](https://www.sec.gov/Archives/edgar/data/2021728/000162828026025762/cerebras-sx1april2026.htm)) | **1**: "about one-third the power" ([OKC blog](https://www.cerebras.ai/blog/okc)) | **1**: OKC kWh "matched with renewable energy" ([OKC blog](https://www.cerebras.ai/blog/okc)) | **0** |

Totals (of 18): Nebius 9, Crusoe 7, Cerebras 6, Groq 4, CoreWeave 3, Fireworks 3, DeepInfra 2, Together 2.

Lower-grade calls (unsure between two):
- Crusoe per_request_energy: 0 rather than 1. Its figures are throughput multiples, not energy.
- CoreWeave location: 1 rather than 2. The AZ docs are now gated.
- DeepInfra location: 1 rather than 2. Only one of nine sites is located by the company.
- Nebius location: 2 rather than 3. Region pinning is not reported per request.
- Hardware: 1 for Groq and Cerebras despite their uniform fleets.
