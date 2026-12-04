# GPU-cloud open-model inference providers on OpenRouter: physical inference locations

Research date: 2026-12-04. Scope: Together, Fireworks, DeepInfra, Lambda, Hyperbolic, Baseten, Parasail, Crusoe, Nebius Token Factory, Lepton, Friendli, Cloudflare Workers AI, NovitaAI, GMI Cloud, Nineteen, inference.net, Featherless, Infermatic, Mancer, kluster.ai, Avian, NextBit, Enfer, W&B Inference (CoreWeave).
Confidence labels: **official** = provider's own docs/press release; **reported** = trade press or third-party tracker; **inferred** = my mapping or reasoning, not stated by any source.
Zone keys are Electricity Maps zone keys. Mapping a US state or city to a balancing authority is always **inferred** unless a utility is named.
Coverage limit: about 18 tool calls were used, so the smaller providers (Mancer, Infermatic, Featherless, Avian, NextBit, Enfer, Nineteen, inference.net, Lepton) were not researched with sources. They are listed under Gaps.

## Q1: Which providers own or lease GPUs, and in which data centres?

### Takeaway
Crusoe, Nebius, DeepInfra, GMI Cloud and Lambda run their own or leased GPU fleets, and their sites are publicly named, so they can be mapped with reasonable confidence. Lambda shut down its serverless Inference API on 2025-09-25, so it probably no longer serves on OpenRouter. Together AI owns clusters but also rents capacity from about 14 hosting subprocessors, so its candidate list is wide.

### Cited Findings

**Crusoe (official location list from docs.crusoe.ai)**
- Crusoe Cloud lists seven location IDs. None is tied to its serverless inference ("Intelligence Foundry") product — [Crusoe docs: Locations](https://docs.crusoe.ai/locations/index.html):
  - `us-southcentral1-a`: Houston, TX. 100% renewable via RECs. Zone US-TEX-ERCO (inferred).
  - `eu-iceland1-a` and `eu-iceland2-a`: Iceland, no city given. Grid is about 68% hydro and 32% geothermal. Zone IS.
  - `eu-norway1-a`: Norway, no city given. 100% hydro. Zone NO-NO? (the bidding zone is unknown).
  - `us-east2-a`: Ohio. Zone US-MIDA-PJM (inferred; Ohio is mostly PJM).
  - `us-west1-a`: Sparks, NV, with Redwood Materials battery storage. Zone US-NW-NEVP (inferred).
  - `us-east1-a`: Virginia. Zone US-MIDA-PJM (inferred).
- Crusoe's Iceland capacity is reported at the ICE02 data centre run by atNorth (Reykjanesbær area) — reported via [search summary of Crusoe/atNorth coverage, e.g. Contrary Research](https://research.contrary.com/company/crusoe).
- The Abilene, TX campus (1.2 GW) is reported to be used mainly by Oracle OCI for OpenAI. It is not a Crusoe Cloud public region — reported, [Contrary Research](https://research.contrary.com/company/crusoe). It does not appear on the official locations page, which supports this.
- Sources disagree on the region list. Some trackers list 4 or 5 public regions, and one lists Alberta, Canada — [Spheron](https://www.spheron.network/blog/crusoe-cloud-pricing-2026/), [Hokai](https://hokai.io/hub/services/crusoe). Treat the official docs list as authoritative.

**Nebius Token Factory (formerly AI Studio)**
- Token Factory data-plane regions are `eu-north1` (the default endpoint `api.tokenfactory.nebius.com`), `eu-west1` and `us-central1`, each with its own base URL — official, [Nebius docs: Control & Data Plane](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane).
- Nebius says its Token Factory data centres are "located in Finland and France and US" — official, [Nebius enterprise-grade inference](https://nebius.com/services/token-factory/enterprise-grade-inference).
- A third-party tracker (19 Oct 2026) counted 11 of 28 public Token Factory models in an EU region (10 in Finland, 1 in France). The other 17 ran in the UK or the US. It listed public regions as us-central1, eu-north1, eu-west2 and uk-south1 — reported, [Optinest](https://optinest.de/ai-infrastructure/providers/inference-apis/nebius-token-factory-models-prices-and-data-processing). This conflicts with the official list (eu-west1 vs eu-west2, and the UK is not in the official list).
- Mapping (inferred): eu-north1 is Mäntsälä, Finland (zone FI), Nebius's own data centre. eu-west1 is Paris colocation (zone FR). us-central1 is probably Kansas City, MO (zone US-CENT-SWPP, inferred, because Evergy is in SPP). No source in this session confirms the Kansas City = us-central1 link, and none names a New Jersey inference region.

**DeepInfra**
- DeepInfra runs 9 data-centre locations: 8 in the US plus Toronto, opened July 2026. US sites are in Washington, Utah, Georgia, Oregon and California. Colocation partners include EdgeConneX, DataBank and CoreSite. DeepInfra owns its GPUs and leases the space — reported, [DCD](https://www.datacenterdynamics.com/en/news/deepinfra-deploys-ai-inference-cloud-in-toronto-canada-data-center/).
- Toronto: 1.7 MW, 1,000+ NVIDIA B300 GPUs, in an eStruxture facility — official press release, [GlobeNewswire 2026-07-08](https://www.globenewswire.com/news-release/2026/07/08/3324125/0/en/deepinfra-expands-ai-inference-capacity-with-first-international-data-center-in-toronto.html); operator per [DCD](https://www.datacenterdynamics.com/en/news/deepinfra-deploys-ai-inference-cloud-in-toronto-canada-data-center/).
- Candidate zones (state-to-zone mapping inferred):
  - Toronto: CA-ON.
  - California: US-CAL-CISO.
  - Washington: US-NW-SCL, US-NW-BPAT or US-NW-PSEI, depending on city.
  - Oregon: US-NW-PGE, US-NW-PACW or US-NW-BPAT.
  - Utah: US-NW-PACE.
  - Georgia: US-SE-SOCO.

**Lambda**
- Lambda sunset its Inference API (and Lambda Chat) on 25 September 2025 — official, [Lambda docs](https://docs.lambda.ai/public-cloud/lambda-inference-api); [Lambda forum](https://deeptalk.lambda.ai/t/sunsetting-chat-sunsetting-inference/4744). A third-party API profile says the shutdown came in 2026 — [API Evangelist](https://apis.apievangelist.com/store/inference-api-2/). That is probably stale. Either way, Lambda probably no longer serves on OpenRouter (inferred).
- For historical attribution, Lambda's sites include Kansas City, MO (11155 N Airworld Dr, 24 MW initial, launched early 2026) — official, [Business Wire 2025-10-28](https://www.businesswire.com/news/home/20251028473000/en/Lambda-Doubles-Down-on-Midwest-Expansion-To-Build-AI-Factory-in-Kansas-City-MO), [DCD](https://www.datacenterdynamics.com/en/news/ai-cloud-firm-lambda-targets-data-center-deployment-in-kansas-city-missouri/). Other reported sites: Chicago (EdgeConneX), Dallas and Allen TX, Santa Clara and Los Angeles — reported, [datacenters.com](https://www.datacenters.com/providers/lambda-inc/data-center-locations). The Kansas City site started after the inference API was retired, so pre-sunset inference most likely ran in the California and Texas sites (inferred).

**GMI Cloud**
- GMI is building a $500M, about 7,000-GB300 AI factory in Taiwan, due online around March 2026. Sources disagree on the site (Tainan vs Taoyuan). A directory puts it at a Vantage facility in Guishan, Taoyuan (16 MW) — reported, [DCD](https://www.datacenterdynamics.com/en/news/gmi-cloud-to-establish-500m-data-center-in-taiwan/), [RTI](https://www.rti.org.tw/en/news?uid=3&pid=176090), [datacenters.com](https://www.datacenters.com/gmi-cloud-taiwan-ai-factory).
- Other GMI locations: Silicon Valley, Colorado, Taiwan, Thailand and Malaysia — reported, [datacenters.com](https://www.datacenters.com/providers/gmi-cloud). Candidate zones: US-CAL-CISO; US-NW-PSCO or US-NW-WACM for Colorado (inferred); TW.

**Together AI**
- Together's declared subprocessors include 14 compute or hosting providers: 5C, Applied Digital, AWS, ClusterPower, Crusoe, Hypertec, IBM, IREN, Massed Compute, Northern Data, Ori, Oracle, Voltage Park and Vultr. Cloudflare is listed for CDN and security — reported (tracker mirroring Together's list, no countries given), [Venpo](https://venpo.com/vendors/together.ai/subprocessors); consistent with [Sub-Processors.com](https://sub-processors.com/company/trust.together.ai).
- Together is bringing about 100,000 GPUs to Europe with Hypertec and 5C, prioritising France, the UK, Italy and Portugal — official, [Together blog](https://www.together.ai/blog/together-ai-expands-in-europe).
- Together and HUMAIN plan a 250 MW data centre in Saudi Arabia (announced 2026-08-31) — official, [Business Wire](https://www.businesswire.com/news/home/20260831746233/en/Together-AI-and-HUMAIN-Form-Strategic-Partnership-to-Accelerate-AI-Infrastructure-and-Cloud-Services-in-Saudi-Arabia).
- Together's privacy policy makes no regional commitment ("global processing reserved") — reported, [Terms Observatory](https://www.termsobservatory.org/provider-together.html).

### Inferences
- **Together candidates:** these come from my own knowledge of where each subprocessor operates, not from sources in this session, so all are low confidence.
  - Applied Digital: Ellendale, ND. Zone US-MIDW-MISO.
  - IREN: Childress, TX (US-TEX-ERCO) and British Columbia (CA-BC).
  - Crusoe: sites as listed above.
  - ClusterPower: Romania. Zone RO.
  - Northern Data: Nordics/EU, for example NO or SE zones.
  - Oracle and AWS: unknown regions.
- For an aggregate default, the US clusters are most likely, with Texas and the Midwest weighted.

## Q2: Which providers run on a hyperscaler or neocloud, or are multi-cloud?

### Takeaway
Fireworks, Baseten, FriendliAI and W&B Inference run on rented capacity: multi-cloud for the first three, CoreWeave for W&B. They publish region catalogues for dedicated deployments but not where shared serverless traffic runs. Fireworks says its serverless is US-only.

### Cited Findings
- **Fireworks:** the enterprise page says serverless endpoints are "US-only" and data residency can pin an account to one region — official, [Fireworks for enterprise](https://fireworks.ai/solutions/for-enterprise).
  - The deployment-regions doc lists 27 region IDs: US_ARIZONA_1/3, US_CALIFORNIA_1/2, US_GEORGIA_2/3, US_ILLINOIS_1/2, US_IOWA_1, US_MINNESOTA_1, US_NEWYORK_1, US_OHIO_1, US_VIRGINIA_1 and US_WASHINGTON_3/4/5, plus BC Canada, Frankfurt, Iceland, Tokyo, Taiwan, NSW and Malaysia — official, [Fireworks docs: Regions](https://docs.fireworks.ai/deployments/regions). The page names no clouds.
  - A compliance registry says Fireworks runs on AWS, GCP and Oracle — reported, [AI Provider Trust Registry](https://aiprovidertrust.com/offerings/deepseek-fireworks/).
  - US_IOWA_1 is likely GCP us-central1 (Council Bluffs). US_VIRGINIA_1 is likely aws:us-east-1 or Oracle Ashburn. These are inferred.
- **Baseten:** uses multiple public clouds including AWS and Google Cloud, plus owned hardware, GPU clouds and colocation — official, [Baseten security practices](https://www.baseten.co/security-practices/).
  - Its Multi-cloud Capacity Management pools GPUs across 20+ clouds and regions into one fungible pool — official, [Baseten blog](https://www.baseten.co/blog/how-we-built-multi-cloud-capacity-management/).
  - Baseten Cloud claims 50+ regions and 20+ providers, and region restriction is available to customers — official, [Baseten Cloud](https://www.baseten.co/deployments/baseten-cloud/).
- **FriendliAI:** describes a "multi-cloud, multi-region" architecture with failover and names no regions — official, [Friendli Model APIs](https://friendli.ai/product/serverless-endpoints).
  - A partnership reportedly runs serverless endpoints on Samsung Cloud Platform B300 GPUs (APAC/Korea) — reported, unverified, [Miraheze AI wiki](https://ai.miraheze.org/wiki/FriendliAI).
- **W&B Inference:** described as "Serverless Inference in Weights & Biases" built on CoreWeave infrastructure. CoreWeave acquired W&B in May 2025 — official, [CoreWeave docs](https://docs.coreweave.com/products/wandb/weave/guides/integrations/inference), [CoreWeave](https://www.coreweave.com/companies/weights-and-biases). No serving region is published.
- **Cloudflare Workers AI:** GPUs in 180+ cities as of September 2024. Inference runs on Cloudflare's edge network near the requester — official, [Cloudflare press release 2024-09-26](https://www.cloudflare.com/press/press-releases/2024/cloudflare-enhances-ai-inference-platform-with-powerful-gpu-upgrade/). The current product page says "200+ cities", which may count network sites rather than GPU sites — [Cloudflare Workers AI](https://cloudflare.com/product/workers-ai).

### Inferences
- **Fireworks:** use a US-weighted mix. Candidates include gcp:us-central1 (Iowa, zone US-MIDW-MISO), US-MIDA-PJM (Virginia and Ohio), US-CAL-CISO, Washington (US-NW-*), US-SE-SOCO (Georgia), Arizona (US-SW-AZPS or SRP) and Illinois (US-MIDA-PJM or US-MIDW-MISO, depending on the site). Confidence is low for any single site.
- **W&B / CoreWeave:** CoreWeave's largest US sites are in the PJM area (NJ, VA, PA) and Texas, which suggests US-MIDA-PJM or US-TEX-ERCO. This is inferred from general knowledge and not sourced in this session.
- **Cloudflare:** OpenRouter's requests probably land in a GPU-equipped Cloudflare city near OpenRouter's egress, most likely the US (inferred). Treat the location as unknown, proximity-routed.
- **Baseten:** treat as unknown multi-cloud with a US default (inferred).

## Q3: Do public docs (subprocessor lists, region APIs) reveal serving regions?

### Takeaway
Only Nebius exposes region-specific serverless endpoints, and its default endpoint is eu-north1 (Finland). Crusoe, Fireworks and DeepInfra publish site or region lists. Together's subprocessor list names hosts but not countries.

### Cited Findings
- **Nebius:** the default API host serves eu-north1, with separate us-central1 and eu-west1 URLs — official, [Nebius docs](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane). OpenRouter most likely calls the default host, but this is inferred and unverified.
- **Fireworks:** default serverless has "no per-request geography disclosed" — reported, [Standard Compute](https://standardcompute.com/providers/fireworks).
- **Together:** a third-party guide claims inference regions us-west, eu-west and ap-southeast with no geo-routing — reported, unverified, [theneuralbase](https://theneuralbase.com/together-ai/learn/advanced/geographic-availability/).

### Inferences
- When a model is served by Nebius on OpenRouter, FI is a plausible primary candidate, with US-CENT-SWPP as secondary (both inferred).

## Q4: Which providers are marketplaces or brokers routing to third-party GPU hosts?

### Takeaway
Parasail, Hyperbolic and kluster.ai aggregate third-party GPU supply, so their location is effectively unknown. Use a country-mix or global or US default.

### Cited Findings
- **Parasail:** an "AI Supercloud" aggregating capacity across about 40 data centres in 15 countries — reported, [Let's Data Science](https://letsdatascience.com/news/parasail-raises-32m-to-build-ai-supercloud-890f0582); described as a broker in [The Next Platform (2025-04)](https://www.nextplatform.com/ai/2025/04/03/parasail-brokers-between-ai-compute-demand-and-supply/1661866).
- **Hyperbolic:** a GPU marketplace reselling spare capacity from data centres and individuals, alongside an inference service — reported, [SiliconANGLE (2024-12)](https://siliconangle.com/2024/12/10/hyperbolic-launches-cloud-hosted-gpu-marketplace-raising-12m-funding/), [Seedtable](https://seedtable.com/products/hyperbolic-gpu-marketplace).
- **kluster.ai:** scales inference on Aethir's decentralised GPU network (bare-metal H100 and H200). The source is about 1.5 years old — reported, [Aethir blog](https://aethir.com/blog-posts/kluster-ai-scales-enterprise-llm-inference-with-aethirs-decentralized-gpu-infrastructure), [Moonsong](https://moonsong.ventures/blog/kluster-ai-the-distributed-platform-for-large-ai-models/).
- **NovitaAI:** claims 14 global regions. Listings name Japan, Singapore, Hong Kong, Germany, Australia, South Africa and a US-01 zone in Michigan. Newer regions are in the UAE, UK, India and Brazil — reported or official blog, [Novita blog](https://blogs.novita.ai/gpu-regions-zones/), [datacenters.com Novita US-01](https://www.datacenters.com/novita-ai-novita-ai-us-01). The serverless LLM API serving region is not published.

### Inferences
- **NovitaAI:** the US-01 Michigan zone is the most plausible US serving site, zone US-MIDW-MISO (inferred).
- **Parasail, Hyperbolic, kluster:** assign "unknown / global mix". If forced to choose, use a US average (inferred).

## Gaps
- **Not researched with sources (tool budget):**
  - Mancer, Infermatic, Featherless, Avian, NextBit and Enfer: no sources gathered.
  - Lepton: from background knowledge only, it was acquired by NVIDIA in 2025 and became DGX Cloud Lepton, a marketplace across partner neoclouds.
  - Nineteen: from background knowledge only, a Bittensor subnet 19 decentralised network.
  - inference.net: from background knowledge only, formerly Kuzco, a decentralised GPU network.
  - Treat the last three as location-unknown, decentralised or marketplace. Verify before use.
- **Together:** the official subprocessor countries were not retrieved. The trust page (trust.together.ai) should be checked for each host's country.
- **Nebius:** no source in this session confirms which physical site backs us-central1 (Kansas City vs New Jersey), or the exact eu-west1 site. Which Nebius region OpenRouter uses is not documented.
- **Crusoe:** the city in Norway and the region(s) serving Crusoe's managed or serverless inference are not documented.
- **Fireworks:** the cloud provider behind each region ID, and which regions carry serverless traffic, are not published.
- **DeepInfra:** the exact cities, colocation sites and capacity split across its 8 US sites were not found.
- **CoreWeave / W&B:** the serving region is not published.
- **Cloudflare:** no post-2024 GPU-city count was found.
- **Lambda:** it is unclear whether OpenRouter still lists Lambda after the 2025-09-25 sunset.
