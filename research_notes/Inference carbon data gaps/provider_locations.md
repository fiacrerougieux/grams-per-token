# Serving locations of OpenRouter serverless inference providers: what is new beyond the 2026-12-04 report

Scope note: this pass started from `reports/OpenRouter provider data centre locations.md` and `data/provider_zones.json` (both checked 2026-12-04). Only findings that are **new** or that **change confidence** are listed here. Anything already in the report (Bedrock/Vertex/Azure defaults, Crusoe's 7 location IDs, DeepInfra's 9 colos, Groq's 11 sites, Fireworks' US region list, Alibaba/Z.ai/DeepSeek policies, OpenRouter `datacenters` declarations) is not repeated except where it is corrected. Research date: 2026-12-04. Mapping a city or region to an Electricity Maps zone is my inference unless stated otherwise. Budget limits meant that Hyperbolic, Friendli, Parasail, NCompass, Inference.net, SiliconFlow, Moonshot, Chutes and Lambda got no new evidence (see Gaps).

## Q1. Which specific regions or cities serve OpenRouter-style API traffic for each priority provider?

### Takeaway
There are three real upgrades. **Nebius**'s three Token Factory endpoints can now be pinned to sites from official docs: the default host is eu-north1 = Finland (Mäntsälä), eu-west1 = France (Equinix PA10, Saint-Denis, Paris), us-central1 = Kansas City, MO. **Together** has confirmed operational owned capacity in Sweden that serves its *serverless* API (since Sept 2025), plus reported owned sites in Maryland and Memphis. **Cerebras** Oklahoma City is confirmed operational (Sept 2025). Mistral's own sites (Bruyères-le-Châtel, Borlänge) are still not confirmed as serving the API. Fireworks' Europe capacity (UK Era4 and others) is planned for 2027 and does not change today's US-only serverless profile.

### Cited Findings

**Nebius AI Studio / Token Factory**: confidence upgrade from "reported" to "official" for the region-to-site mapping
- Token Factory data-plane base URLs: `eu-north1` → `https://api.tokenfactory.nebius.com` (the same host as the control plane, so effectively the default), `eu-west1` → `https://api.tokenfactory.eu-west1.nebius.com`, `us-central1` → `https://api.tokenfactory.us-central1.nebius.com`. The page does not say which region serverless/shared models use — [Nebius Token Factory docs: control/data plane](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane) (accessed 2026-12-04)
- Nebius's official region list: `eu-north1` = Finland, `eu-west1` = France, `us-central1` = Kansas City, Missouri, US — [Nebius docs: regions](https://docs.nebius.com/overview/regions) (accessed 2026-12-04, via search summary)
- The Paris data centre is a colocation in Equinix PA10, Saint-Denis — [Nebius hardware page](https://nebius.com/hardware)
- Token Factory runs "on dedicated NVIDIA GPU clusters in data centers we own and operate across Europe and the US", using region-specific data-plane endpoints — [Nebius blog: Dedicated endpoints](https://nebius.com/blog/posts/dedicated-endpoints-and-custom-weights-hub); zero-retention inference in "EU or US datacenters" — [Nebius newsroom, Token Factory launch, 2025-11-05](https://nebius.com/newsroom/nebius-launches-nebius-token-factory-to-deliver-production-ai-inference-at-scale)
- A third-party tracker lists a further France region `eu-west2`, possibly private. It is not confirmed in Nebius docs — [getdeploying Nebius, updated 2026-11-17](https://getdeploying.com/nebius)
- Zone mapping (inferred): eu-north1 → **FI**; eu-west1 → **FR**; us-central1 Kansas City, MO → **US-CENT-SWPP** (Evergy is in SPP). The existing JSON already has FI/FR/US-CENT-SWPP. Upgrade the KC site from "possibly" to "official region", and FI's status as the default host from "assumed" to "documented URL default".

**Together AI**: Sweden serverless confirmed; owned US sites reported
- Press release, 2025-09-04: Together's infrastructure in Sweden is "live and operational" and serves the **serverless inference API** (gpt-oss, DeepSeek, Llama, Qwen) plus GPU clusters and dedicated endpoints, for EU data-residency customers. No city or partner is named — [PR Newswire, 2025-09-04](https://www.prnewswire.com/news-releases/together-ai-continues-european-expansion-infrastructure-now-live-and-operational-in-sweden-302545683.html)
- Together's data-centre page lists US (2GW+ portfolio, 600MW "near-term"), Europe (France, Netherlands, Sweden, Romania; "150MW+ available") and Asia/Middle East "options", in "25+ cities". No cities and no dates are given — [Together data-center locations](https://www.together.ai/data-center-locations); [Together AI Factory](https://together.ai/ai-factory) (accessed 2026-12-04). The search-engine snippet of the AI-factory page instead listed "UK, Spain, France, Portugal, and Iceland". The two versions conflict, so the page has probably changed.
- Together's EU support article: EU data centres exist, but choosing the data centre for **dedicated** endpoints is only for Scale/Enterprise — [Together support](https://support.together.ai/articles/8079447813-eu-data-centers-and-dedicated-model-deployment)
- Reported owned capacity: dedicated data centres in **Maryland** plus Sweden, with ~200MW controlled across North America; Memphis is "planned" or "in progress", and sources conflict on which — [SupplyChainBrain](https://www.supplychainbrain.com/articles/44765-together-ai-looks-abroad-for-data-crunching-capacity); [Sacra summary](https://sacra.com/chat/h/2c152083-838f-4ca5-8b03-b096ca0db271/) (secondary, low quality)
- Other new partner and site signals: IBM Cloud capacity — [Together blog](https://together.ai/blog/expanding-our-enterprise-inference-capacity-with-ibm-cloud-and-nvidia); Equinix/NVIDIA "Inference Exchange", which sources say is either live or due Q1 2027 — [DCD](https://datacenterdynamics.com/en/news/equinix-together-ai-nvidia-partner-on-inference-exchange); Hypertec/5C plan for 2GW in Europe — [DCD ES](https://www.datacenterdynamics.com/es/noticias/hypertec-y-5c-ponen-foco-en-europa-y-planean-un-despliegue-de-2-gw-para-together-ai/); HUMAIN Saudi 250MW, first chips around Nov 2026 (announced, not operational for OpenRouter) — [Business Wire, 2026-08-31](https://www.businesswire.com/news/home/20260831746233/en/Together-AI-and-HUMAIN-Form-Strategic-Partnership-to-Accelerate-AI-Infrastructure-and-Cloud-Services-in-Saudi-Arabia)
- Zone mapping (inferred): Maryland → **US-MIDA-PJM**; Memphis → **US-TEN-TVA** (if live); Sweden → **SE-SE3** or SE-SE2 (site unknown). Together is *not* EU-eligible on `eu.openrouter.ai` (per the existing report), so OpenRouter's `together/us` traffic should stay a US mix. Adding US-MIDA-PJM as a named candidate to the current @US is justified at low–medium confidence.

**Fireworks AI**: still US-only for serverless; Europe is planned
- 2026-11-03: Fireworks will expand European capacity with Vera Rubin/Grace Blackwell. Deployments begin in **2027**, and no countries or partners are named — [Fireworks news, 2026-11-03](https://fireworks.ai/news/fireworks-expands-european-capacity-nvidia-rubin-blackwell)
- Fireworks contracted 5MW of B300 capacity at Era4, Chesterfield, Derbyshire, UK (GB) — [DCD](https://www.datacenterdynamics.com/en/news/fireworks-contracts-5mw-of-nvidia-blackwell-ultra-capacity-at-era4-data-center-in-uk/) (date not captured; treat as announced)
- Upstream partners confirmed: Oracle OCI (OKE; no region named) — [Oracle customer story](https://www.oracle.com/customers/fireworks-ai/); Crusoe supplies GPU clusters and managed Kubernetes with "shared capacity planning against Crusoe's roadmap of regions" — [Crusoe case study](https://www.crusoe.ai/resources/customers/fireworks)
- Inference: Crusoe's Virginia, Ohio and Texas IDs and OCI US regions are plausible underlying sites. These are consistent with Fireworks' published Virginia/Ohio entries (PJM), but not proven.

**Cerebras**: one site status upgraded
- Oklahoma City: the ribbon was cut on 2025-09-22, so the site is operational, with more than 44 exaflops. The post also mentions "early deployments in California" and "high-capacity builds in Dallas and Minneapolis". It does not say the site serves the public API — [Cerebras blog: OKC, 2025-09-22](https://www.cerebras.ai/blog/okc)
- Montreal (Enovum/Bit Digital) was expected to be fully operational in July 2025. No confirmation of launch was found — [Cerebras PR, 2025-03-11](https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s)
- Zone mapping (inferred): OKC → **US-CENT-SWPP** (OG&E is in SPP). Upgrade it from "planned" to "operational, serving unknown".

**Groq**: one correction
- The Saudi site that has served GroqCloud traffic since **Feb 2025** is in **Dammam** (with Aramco Digital), not Riyadh. The zone stays **SA** — [Groq: Saudi $1.5B expansion](https://groq.com/?p=5877); [UPI, 2025-07-07](https://www.upi.com/Top_News/US/2025/07/07/1751751898898/)
- Helsinki (Equinix, announced July 2025) — [Groq news](https://groq.com/news/groq-launches-european-data-center-footprint-in-helsinki-finland); Sydney 4.5MW in Equinix (2025-11-17) — [Groq newsroom](https://groq.com/newsroom/groq-expands-to-asia-pacific-with-sydney-data-center-to-power-the-next-generation-of-ai-inference). Both are already in the JSON. No 2026 site announcements were found.

**Mistral**: own sites still unconfirmed for serving
- Sweden: EcoDataCenter, **Borlänge**, €1.2B, Vera Rubin, announced 2026-02-11. The first facilities open in **2027**, and the site is "under construction" per Epoch (Oct 2026) — [DCD](https://www.datacenterdynamics.com/en/news/french-ai-firm-mistral-signs-12bn-deal-to-lease-ecodatacenter-facility-in-sweden/); [Bloomberg, 2026-02-11](https://www.bloomberg.com/news/articles/2026-02-11/mistral-invests-1-2-billion-in-swedish-ai-data-center-buildout); [Epoch AI directory](https://epoch.ai/data/ai-data-centers/directory/ecodatacenter-2). Borlänge is in Dalarna, which is **SE-SE2**, not SE-SE3 (inferred; verify). The existing JSON's SE-SE3 for Mistral is therefore likely wrong, and in any case the site is not operational yet.
- France: Bruyères-le-Châtel (Essonne), 44MW, ~13,800 GPUs, target mid-2026 or Q2 2026. No source confirms commissioning — [heise](https://heise.de/-11242019)
- Mistral's own sites are described as for "training and deploying" models. None is tied to `api.eu.mistral.ai`.

**Crusoe**: no serverless region disclosed
- Managed Inference went GA on 2025-11-20. Its serverless docs describe the engine and MemoryAlloy but name no region. One source says Managed Inference runs in Crusoe Spark modular DCs and "Edge Zones" — [Crusoe newsroom, 2025-11-20](https://www.crusoe.ai/resources/newsroom/crusoe-launches-managed-inference-delivering-breakthrough-speed-for-production-ai); [Crusoe serverless docs](https://docs.crusoecloud.com/serverless-inference/overview); [Data Center Knowledge](https://datacenterknowledge.com/next-gen-data-centers/crusoe-pushes-data-center-competition-beyond-gpus)

**SambaNova**: no change
- Still no published location for the cloud API. A third-party profile (verified 2026-09-02) says "not disclosed" — [StandardCompute](https://standardcompute.com/providers/sambanova). Partner sovereign sites are SoftBank Japan, Infercom in an Equinix DC in Germany, OVHcloud in the EU, the UK, and SouthernCrossAI in Australia — [SambaNova Infercom case study](https://sambanova.ai/case-study/infercom); [Business Wire, 2025-03-05](https://www.businesswire.com/news/home/20250305799834/en/SambaNova-Expands-Deployment-with-SoftBank-Corp.-to-Offer-Fast-AI-Inference-Across-APAC). These are partner clouds, probably not the OpenRouter path (inferred).

**Baseten**: profile confirmed as multi-cloud
- Multi-cloud management across 10+ providers; first to adopt Google Cloud A4 (B200) VMs; placement honours "enforced region and provider locks" — [NVIDIA customer story](https://www.nvidia.com/en-us/customer-stories/baseten-cloud-scaling-ai-inference/). As of June 2026 it reported 87 clusters across 18 clouds — [Latent Space wiki, as of 2026-09-15](https://latent.space/wiki/baseten/) (secondary). No regions are named, so leave it "unknown, US for `/us` tags".

**Cloudflare Workers AI**: count update only
- The product page says "200+ cities"; a Cloudflare flyer says 210 cities with GPUs — [Cloudflare Workers AI](https://cloudflare.com/products/workers-ai); [Cloudflare AI flyer](https://cfl.re/ai-flyer). A "300+ cities" claim comes from a dubious secondary blog — [dailyaiworld](https://dailyaiworld.com/blogs/cloudflare-brings-workers-ai-300-edge-cities-sub-25ms-cold-starts) — and probably conflates the whole network with GPU cities. Cloudflare's own blog describes routing inference to "the best place on Region: Earth", not strictly the nearest — [Cloudflare blog](https://blog.cloudflare.com/best-place-region-earth-inference/).

**Novita**: GPU-instance regions only
- The Novita blog lists GPU-instance zones (e.g. AS-SGP-01 Singapore, AS-IN-01 India, JP-TYO-01/02), with newer regions in the UAE, UK, India and Brazil — [Novita blog](https://blogs.novita.ai/gpu-regions-zones/). A tracker lists 16 locations in 12 countries — [getdeploying Novita, 2026-12-01](https://getdeploying.com/novita-ai). None of these is tied to the LLM API.

### Inferences
- For Nebius: if OpenRouter calls the default host (unverified), the serving site is Nebius's own Mäntsälä, Finland DC (FI). The `us-central1` alternative is Kansas City (US-CENT-SWPP). Nebius being absent from `eu.openrouter.ai` eligibility may reflect onboarding rather than location.
- Together's serverless API is multi-site across the US and Sweden. OpenRouter's `together/us` should be modelled as a US mix including US-MIDA-PJM (Maryland). Untagged Together traffic could in principle land in Sweden, but no source says so.
- Mistral's `eu` endpoint is most likely still served from third-party clouds or colo (Digital Realty Paris, GCP/Azure Europe) until Bruyères-le-Châtel's commissioning is confirmed. FR stays the best single zone, but the SE candidate should be SE-SE2 (Borlänge), and only from 2027.

### Gaps
- No new evidence for Hyperbolic, Friendli, Parasail, NCompass, Inference.net, SiliconFlow, Moonshot, Chutes, Lambda (API shut 2025-09-25 per the earlier report), Alibaba, Z.ai, DeepSeek, Bedrock, Vertex or Azure. The searches returned nothing usable or were not run, so the existing report's entries stand.
- Which Nebius region serves *serverless* Token Factory models, and therefore OpenRouter, is not documented.
- The Swedish city of Together's capacity (SE-SE2 vs SE-SE3 vs SE-SE1) is undisclosed. The status of Memphis is conflicting.
- Groq: an NVIDIA licensing/acqui-hire deal (reported Dec 2025) may affect GroqCloud's footprint. It was not verified in this pass.
- Live status of Cerebras Montreal, and whether Cerebras OKC serves the public API, are unconfirmed.

## Q2. Do providers publish region selection, data residency docs, status pages, subprocessor lists, SOC2/DPA disclosures, or job postings naming sites?

### Takeaway
Region *selection* for serverless APIs is published only by the hyperscalers, Nebius (three base URLs), Mistral (EU/US endpoints) and Alibaba. Together offers EU data centres, but data-centre choice is only for dedicated endpoints on enterprise tiers. Fireworks, Crusoe, SambaNova, Baseten, Groq and Cerebras expose no serverless region choice.

### Cited Findings
- Nebius: explicit per-region base URLs, and the docs say region affects "data locality and regulatory compliance" — [Nebius Token Factory docs](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane)
- Together: EU data centres are available; choosing a data centre for dedicated endpoints is Scale/Enterprise only — [Together support](https://support.together.ai/articles/8079447813-eu-data-centers-and-dedicated-model-deployment). Together's job postings exist on Greenhouse, but site names were not checked — [Greenhouse](https://job-boards.greenhouse.io/togetherai/jobs/5070981007)
- Baseten: region and provider locks exist for customers but are not published per region — [NVIDIA customer story](https://www.nvidia.com/en-us/customer-stories/baseten-cloud-scaling-ai-inference/)
- Crusoe Managed Inference docs name no regions — [Crusoe serverless docs](https://docs.crusoecloud.com/serverless-inference/overview)
- SambaNova: the cloud API location is "not disclosed" per a third party (2026-09-02) — [StandardCompute](https://standardcompute.com/providers/sambanova)

### Inferences
- Subprocessor lists (Together's 14 hosts, per the existing report) give partners but not sites. Combining them with partner site lists is the only route for Together, Fireworks and Baseten.

### Gaps
- Status pages (e.g. status.together.ai, status.fireworks.ai) and SOC2/DPA documents were not checked in this pass. They might expose region component names.

## Q3. Which providers are multi-region (and roughly what share) vs single-site?

### Takeaway
No provider publishes traffic shares. **Multi-region**: Groq (≥11 sites, four continents), Cerebras (CA/TX/OK/MN plus Canada and EU builds), Together (US multi-site plus Sweden, Europe expanding), Nebius (FI/FR/US-KC), Crusoe (7 IDs), DeepInfra (9 colos), Fireworks (10 US states), Baseten (87 clusters/18 clouds), Cloudflare (200+ cities). **Effectively single-region for OpenRouter traffic**: DeepSeek (CN), Z.ai/Alibaba-intl (SG), Mistral EU (FR-centred), Nebius if pinned to the default host (FI).

### Cited Findings
- Groq: "about 54 MW live across 13 data centers on four continents" (from the existing report) — [Groq products](https://groq.com/products)
- Together: US 600MW near-term vs Europe 150MW+, which implies a US-heavy split of roughly 80/20 by capacity (inferred from capacity, not traffic) — [Together data-center locations](https://www.together.ai/data-center-locations)
- Cerebras: 85% of 2025 planned capacity in the US — [Cerebras PR, 2025-03-11](https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s)
- Baseten: 87 clusters across 18 clouds (June 2026) — [Latent Space wiki](https://latent.space/wiki/baseten/)

### Inferences
- Capacity ratios are the only defensible basis for weights. Together's is roughly 80% US / 20% EU by capacity, but OpenRouter's US-eligibility of `together/us` suggests the US share of OpenRouter traffic is higher.

### Gaps
- No per-site traffic shares from any provider. All weights remain priors.
