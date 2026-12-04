# OpenRouter provider data centre locations: custom-silicon and decentralized/crypto-network providers

Research date: 2026-12-04. Evidence labels: **official** = provider's own site, filing or press release; **reported** = trade press or third-party; **inferred** = my mapping or reasoning, not stated by any source. Grid-zone keys are my own mapping of city to Electricity Maps zone (always **inferred**). Zone keys marked "(verify key)" may not exist in Electricity Maps under that name.

## 0. Which of these providers are actually on OpenRouter (Dec 2026)?

### Takeaway
OpenRouter's live provider API (126 providers, pulled 2026-12-04) lists Groq, Cerebras, SambaNova, Inception, Tenstorrent, MARA, Chutes, Phala, Venice, io.net, Near AI, AkashML, Ambient and InferenceNet. It does **not** list Targon, Atoma, Nineteen, Morpheus or Etched. For every in-scope provider except Venice (["US"]) and Tenstorrent/MARA (["US"]), OpenRouter's own `datacenters` field is null or empty.

### Cited Findings
- `GET https://openrouter.ai/api/v1/providers` returns fields `headquarters` and `datacenters`. Values for in-scope providers: groq HQ US, datacenters null; cerebras US/null; sambanova US/null; inception null/null; tenstorrent US/["US"]; mara US/["US"]; chutes US/null; phala US/null; venice US/["US"]; io-net US/[]; near-ai US/[]; akashml US/[]; ambient US/[]; inference-net US/null — [OpenRouter providers API](https://openrouter.ai/api/v1/providers)
- Targon, Atoma, Nineteen and Morpheus do not appear among the 126 providers in the same response. Etched is also absent — [OpenRouter providers API](https://openrouter.ai/api/v1/providers)
- Targon was earlier reported as one of several Bittensor subnets running on OpenRouter. Bittensor's "confidential routing" integration with OpenRouter was also reported — [CryptoBriefing](https://cryptobriefing.com/bittensor-confidential-routing-openrouter/); [KuCoin news](https://www.kucoin.com/news/flash/bittensor-integrates-confidential-routing-layer-with-openrouter-processes-up-to-120-billion-tokens-daily)
- Tenstorrent's OpenRouter provider page showed 0 models available when searched — [OpenRouter Tenstorrent](https://openrouter.ai/provider/tenstorrent)

### Inferences
- Bittensor-subnet traffic on OpenRouter now appears to come mainly through **Chutes** (SN64). Targon, Nineteen and the others are probably not separately routable today. Treat them as historical or inactive for the database.
- **Inception is not a custom-silicon provider.** Mercury runs on NVIDIA GPUs via Baseten (see section 4), so it belongs with the GPU providers.
- **Tenstorrent** (custom silicon, RISC-V Blackhole) is on OpenRouter but has no live models. It can be added with low priority.

### Gaps
- OpenRouter's `datacenters` field is null for most in-scope providers, so it cannot be used as a source for them.
- I could not confirm when Targon, Nineteen and Atoma were delisted, or whether they ever served OpenRouter traffic directly.

## 1. Groq: which LPU data centres serve GroqCloud, and is there region selection?

### Takeaway
Groq's products page lists 11 named sites, all under the heading "Globally online", and says "About 54 MW live across 13 data centers on four continents". Every site is in colocation (Equinix, DataBank, Bell, HUMAIN). I found no public region selection for the GroqCloud API. OpenRouter traffic should be treated as globally load-balanced across these sites, probably weighted to North America.

### Cited Findings
- Groq products page, "Globally online" (official, undated, fetched 2026-12-04): US-1 Liberty Lake, USA; US-2 St Paul, USA; US-3 Dallas, USA; US-4 Houston, USA; CA-1 Kamloops, Canada; CA-2 Vaudreuil-Dorion, Canada; CA-3 Calgary, Canada; EU-1 Vantaa, Finland; AU-1 Sydney, Australia; EU-2 London, UK; SA-1 Riyadh, Saudi Arabia. Headline: "About 54 MW live across 13 data centers on four continents". Only 11 sites are named, so 2 are unnamed — [Groq products](https://groq.com/products)
- Groq brought Houston (DataBank) and Dallas (Equinix) online in May 2025 and passed 20M tokens/s. The Bell Canada partnership's first site was a 7 MW facility in Kamloops, BC, due online in June 2025, the start of a six-site Bell AI Fabric — [Groq blog / Bell Canada](https://groq.com/blog/groq-becomes-exclusive-inference-provider-for-bell-canadas-sovereign-ai-network); [Newswire.ca](https://www.newswire.ca/news-releases/groq-becomes-exclusive-inference-provider-for-bell-canada-s-sovereign-ai-network-859310408.html); [insideHPC](https://insidehpc.com/2025/05/groq-named-inference-provider-for-bell-canadas-sovereign-ai-network)
- Helsinki-area site: Groq leased space at an Equinix data centre in Helsinki (its first European site, July 2025). Groq lists it as Vantaa, which matches Equinix's Helsinki-area campus — [DCD](https://www.datacenterdynamics.com/en/news/groq-leases-space-at-equinix-data-center-in-helsinki-finland/); [Intelligent Data Centres, 2025-07-09](https://www.intelligentdatacentres.com/2025/07/09/groq-launches-european-data-centre-in-helsinki/)
- Sydney: an Equinix facility, about 4.5 MW, Groq's first APAC deployment (Nov 2025) — [DCD](https://www.datacenterdynamics.com/en/news/groq-deploys-ai-infrastructure-in-data-center-in-sydney-australia/); [BeBeez](https://bebeez.eu/2025/11/17/groq-deploys-ai-infrastructure-in-data-center-in-sydney-australia/)
- UK: a GroqCloud UK data centre with Equinix went live around Feb 2026 (single secondary source). It matches EU-2 London on Groq's page — [AdwaitX](https://www.adwaitx.com/groqcloud-expansion-uk-data-center/)
- Saudi Arabia: a $1.5B Saudi commitment (Feb 2025) for GroqCloud capacity in **Dammam**, reported operational since Dec 2024. The HUMAIN deployment reportedly uses about 19,000 Groq chips. Groq's own page now labels the site **SA-1 Riyadh** — [Wikipedia](https://en.wikipedia.org/wiki/Groq); [Groq products](https://groq.com/products). The AI Data Center Index tracks a separate 500 MW "Aramco Digital & Groq" site as pipeline, not operational — [AIDatacenterIndex](https://aidatacenterindex.com/operators/groq/)
- Scale and plans: the CEO said in Oct 2025 that Groq had 12 data centres and aimed for about 12 more in 2026 — [DCD](https://www.datacenterdynamics.com/en/news/ai-startup-groq-plans-to-establish-more-than-a-dozen-data-centers-next-year/)
- Corporate context: in Dec 2025 Nvidia signed a reported ~$20B non-exclusive licence for Groq's technology, and founder Jonathan Ross and others moved to Nvidia. Groq says it continues independently, and in June 2026 it raised $650M to grow the cloud — [Wikipedia](https://en.wikipedia.org/wiki/Groq); [SiliconANGLE 2026-06-22](https://siliconangle.com/2026/06/22/inference-chip-startup-groq-raises-650m-grow-cloud-platform/)
- One aggregator mentions TierPoint as an additional US colocation partner (unconfirmed) — WebSearch summary, no primary source found

### Candidate locations (for DB)
| Site | Operator | Zone key (inferred) | Status | Confidence | Source |
|---|---|---|---|---|---|
| US-1 Liberty Lake, WA | unknown (likely colo) | US-NW-AVA (Avista BA) | operational | official site / inferred zone | groq.com/products |
| US-2 St Paul, MN | unknown | US-MIDW-MISO | operational | official / inferred zone | groq.com/products |
| US-3 Dallas, TX | Equinix | US-TEX-ERCO | operational since May 2025 | official | groq.com blog + products |
| US-4 Houston, TX | DataBank | US-TEX-ERCO | operational since May 2025 | official | groq.com blog + products |
| CA-1 Kamloops, BC | Bell AI Fabric | CA-BC | operational | official | groq.com/products |
| CA-2 Vaudreuil-Dorion, QC | Bell (inferred) | CA-QC | operational | official site / inferred operator | groq.com/products |
| CA-3 Calgary, AB | Bell (inferred) | CA-AB | operational | official site / inferred operator | groq.com/products |
| EU-1 Vantaa (Helsinki), FI | Equinix | FI | operational since Jul 2025 | official | groq.com/products; DCD |
| EU-2 London, UK | Equinix (reported) | GB | operational (~2026) | official site / reported operator | groq.com/products; AdwaitX |
| AU-1 Sydney, NSW | Equinix | AU-NSW | operational (Nov 2025) | official | groq.com/products; DCD |
| SA-1 Riyadh (earlier reported as Dammam) | HUMAIN | SA | operational | official site / conflicting city | groq.com/products; Wikipedia |

### Inferences
- I found no public GroqCloud region selection or region-pinned endpoint in the sources (only enterprise/sovereign deployments such as Bell and HUMAIN). OpenRouter calls go to `api.groq.com` and are probably routed by Groq to any site. Sovereign sites (Bell Canada, HUMAIN) may be partly reserved for local customers, so a reasonable weighting is mostly the US sites plus FI and CA.
- Electricity Maps is a sub-national grid for KSA only as "SA". Note the Dammam (Eastern Province) vs Riyadh conflict. It does not change the zone.

### Gaps
- No per-site MW for most sites. Total is about 54 MW (official).
- The two unnamed sites (13 minus 11) are unknown.
- No traffic-share data by site. No public statement on whether OpenRouter or global API traffic can land on SA-1 or AU-1.

## 2. Cerebras: which inference data centres are live and serve the public API?

### Takeaway
Since 2025 the public Cerebras Inference API has been served from US sites (Santa Clara, Stockton, Dallas, then Oklahoma City and Minneapolis), Montreal, and later France and Nordic sites. Since 2026 capacity has been growing fast for OpenAI (250 MW by end 2026). New announced sites include Mikkeli FI (165 MW, under construction), Columbiana AL (40 MW lease), a Bell site in Saskatchewan, and Manitoba. I found **no evidence of a Guyana site**. The France site is reported as Lyon, but only from a transcript summary.

### Cited Findings
- March 2025 (official): Santa Clara CA, Stockton CA and Dallas TX were online. Planned were Minneapolis (Q2 2025), Oklahoma City (Q3 2025, Scale Datacenter, 300+ CS-3), Montreal (Q3 2025, Enovum/Bit Digital), Midwest/Eastern US (Atlanta, and New York in some versions, Q4 2025) and France (Q4 2025). 85% of capacity was in the US. OKC and Montreal hardware is owned and operated by Cerebras, and the remaining sites are jointly operated with G42. The release said locations may change — [Cerebras press release](https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s); [Data Center Frontier, 2025-03-18](https://www.datacenterfrontier.com/hyperscale/article/55273769/cerebras-unveils-six-data-centers-to-meet-accelerating-demand-for-ai-inference-at-scale)
- Stockton is reported to be the Nautilus Data Technologies floating barge facility — WebSearch summary of [aiwiki](https://aiwiki.ai/wiki/cerebras) (wiki, low reliability)
- On the Q1 2026 call, Cerebras said it had added sites in the US, Canada and Europe "including France and the Nordic region". Early discussions covered Israel, UAE, Australia, Singapore, India and Indonesia — [RCR Tech, 2026-06-28](https://rcrtech.com/ai-infrastructure-news/cerebras-dc-ai-demand/)
- A Supernova 2026 transcript describes a Lyon, France site and Mikkeli, Finland as "going up" — [Investing.com transcript](https://m.investing.com/news/transcripts/cerebras-at-supernova-2026-speed-becomes-the-new-ai-edge-93CH-4866314?ampMode=1)
- Mikkeli, Finland: 165 MW with Compute Nordic, announced 2026-08-31/09-01. Construction on the first 50 MW has started — [Cerebras IR](https://investors.cerebras.ai/news-releases/news-release-details/cerebras-and-compute-nordic-finland-announce-new-165-mw-ai-data); [DCD](https://www.datacenterdynamics.com/en/news/cerebras-starts-construction-on-165mw-data-center-in-mikkeli-finland/)
- Columbiana, Alabama: 40 MW lease at the Digi Power X data centre. Saskatchewan: a tenant in a 300 MW Bell Canada facility (Mar 2026). Manitoba: planned — [Archyde](https://www.archyde.com/cerebras-expands-ai-infrastructure-with-new-finland-data-center-and-alabama-lease/); [DCD Manitoba](https://www.datacenterdynamics.com/en/news/cerebras-plans-data-center-in-manitoba-canada/)
- S-1 (Apr 2026): OpenAI is buying 750 MW in tranches of 250 MW by end 2026, 250 MW by end 2027 and 250 MW by end 2028. AWS signed a term sheet to deploy Cerebras in AWS's own data centres. Contracted capacity is in "multiple data centers across North America" (S-1/A May 2026). G42 was 24% of revenue in the latest period — [Cerebras S-1](https://www.sec.gov/Archives/edgar/data/2021728/000162828026025762/cerebras-sx1april2026.htm); [S-1/A](https://www.sec.gov/Archives/edgar/data/2021728/000162828026029503/cerebras-sx1amay2026.htm)
- Q2 2026: capacity live plus under contract to end-2027 is more than 600 MW — [RCR Tech](https://rcrtech.com/ai-infrastructure-news/cerebras-dc-ai-demand/); [Cerebras IR PDF](https://investors.cerebras.ai/node/7286/pdf)

### Candidate locations (for DB)
| Site | Operator | Zone key (inferred) | Status | Confidence | Source |
|---|---|---|---|---|---|
| Santa Clara, CA | unknown colo | US-CAL-CISO | operational (since ≤2024) | official | Cerebras PR 2025-03 |
| Stockton, CA | Nautilus (reported) | US-CAL-CISO (US-CAL-BANC possible) | operational | official site / reported operator | Cerebras PR; aiwiki |
| Dallas, TX | G42-partnered (reported) | US-TEX-ERCO | operational | official | Cerebras PR |
| Minneapolis, MN | unknown | US-MIDW-MISO | planned Q2 2025, probably live | official plan; live status inferred | Cerebras PR |
| Oklahoma City, OK | Scale Datacenter | US-CENT-SWPP | planned Jun–Q3 2025, probably live | official plan; live status inferred | Cerebras PR |
| Montreal, QC | Enovum (Bit Digital) | CA-QC | planned Jul 2025, probably live | official plan; live status inferred | Cerebras PR |
| Atlanta, GA / "Eastern US" (NY in some versions) | unknown | US-SE-SOCO / US-NY-NYIS | planned Q4 2025, status unknown | official plan (city varies) | DCF; Cerebras PR |
| France (Lyon reported) | unknown | FR | "added" 2026 | reported | RCR; Investing transcript |
| Nordic (unspecified, pre-Mikkeli) | unknown | FI / SE / NO (unknown) | "added" 2026 | reported | RCR |
| Mikkeli, FI | Compute Nordic | FI | under construction (first 50 MW) | official | Cerebras IR |
| Columbiana, AL | Digi Power X | US-SE-SOCO | leased | reported | Archyde |
| Saskatchewan (Bell) | Bell Canada | CA-SK (verify key) | announced Mar 2026 | reported | Archyde/WebSearch |
| Manitoba | unknown | CA-MB (verify key) | planned | reported | DCD |
| AWS data centres | AWS | aws:* (unknown regions) | term sheet | official (S-1) | S-1 |

### Inferences
- OpenRouter traffic is the public Cerebras Cloud API. Its historical base was Santa Clara, Stockton and Dallas, adding OKC, Montreal and Minneapolis from mid-2025. New 2026–27 MW is largely contracted to OpenAI, so it may not serve OpenRouter. A reasonable prior: US (CAISO, ERCOT, SPP, MISO) dominant, Quebec secondary, small EU share.
- I found nothing on Guyana. Treat it as unsupported.

### Gaps
- No post-launch confirmation that OKC, Montreal, Minneapolis or Atlanta went live. The S-1 Properties section was not reached in the fetch (page truncated).
- No per-site share of public API traffic.
- I could not tell which sites are G42-operated.

## 3. SambaNova: where does SambaNova Cloud (SambaCloud) run?

### Takeaway
SambaNova does not disclose the inference location for its public cloud API, and there is no region control. Hosted deployments run "in a SambaNova data center". The only US facility evidence points to the Santa Clara, CA area. Partner-hosted sovereign clouds exist in Japan (SoftBank), Germany (Infercom at Equinix), the UK (Argyll) and Australia (SCX). Those serve local customers, not necessarily the global API. I found no Saudi Arabia evidence.

### Cited Findings
- No inference or data-centre regions are disclosed for the cloud API, and there are no region controls. The privacy policy allows corporate processing in the US, UK, EEA, Middle East and APAC, but that does not cover API inference locations (verified 2026-09-02) — [StandardCompute](https://standardcompute.com/providers/sambanova)
- SambaStack docs: "hosted deployments are located in a SambaNova data center", and on-prem deployments sit in the customer's data centre — [SambaNova docs](https://docs.sambanova.ai/docs/en/sambastack/getting-started/introduction)
- Job listings place data-centre technician roles "on-site at our data center locations in and around Santa Clara, CA" — WebSearch summary of [ZipRecruiter](https://www.ziprecruiter.com/co/SambaNova/Jobs?radius=100&lk=CrjmvZo2OOFZJGR499u5uw) (weak evidence)
- SoftBank is adding SambaNova racks to a new AI data centre in Japan and is reported to host SambaCloud for APAC — [DCD](https://www.datacenterdynamics.com/en/news/sambanova-partners-with-softbank-to-expand-its-ai-cloud-throughout-apac/)
- Infercom (Germany) runs on SambaNova in an Equinix data centre in Germany — [SambaNova case study](https://sambanova.ai/case-study/infercom)
- Argyll runs a UK sovereign cloud in undisclosed UK data centres. An earlier plan named the Killellan AI Growth Zone, Scotland — [DCD](https://www.datacenterdynamics.com/en/news/argyll-and-sambanova-launch-sovereign-ai-cloud-in-the-uk/)
- An Oct 2026 industry listing found no named site commitment on record for SambaNova — [Savrn](https://savrn.com/ai-index/companies/sambanova)

### Candidate locations (for DB)
| Site | Zone key | Confidence | Source |
|---|---|---|---|
| Santa Clara / Silicon Valley, CA (SambaNova-run DC) | US-CAL-CISO | inferred (job ad + "SambaNova data center") | docs.sambanova.ai; ZipRecruiter |
| Japan (SoftBank DC, location undisclosed) | JP-TK (guess) | reported; probably not used for OpenRouter | DCD |
| Germany, Equinix (Infercom) | DE | official partner; sovereign, probably not OpenRouter | sambanova.ai |
| UK (Argyll) | GB | reported; sovereign | DCD |

### Inferences
- Best guess for OpenRouter traffic: US, California (CAISO). This is a guess.

### Gaps
- No official region for SambaCloud.
- No confirmation of Saudi (Aramco/HUMAIN) hosting.
- No address for the US facility.

## 4. Other custom-silicon and near-custom providers on OpenRouter (Inception, Tenstorrent, MARA, Etched)

### Takeaway
Inception (Mercury diffusion LLMs) runs on NVIDIA GPUs hosted by Baseten, not on custom silicon. Tenstorrent has no live models on OpenRouter. MARA (US) runs inference racks at its Granbury, Texas site. Etched is not on OpenRouter.

### Cited Findings
- "Baseten is the infrastructure layer powering Inception's Mercury API", running on NVIDIA Hopper and Blackwell GPUs — [Baseten blog](https://baseten.co/blog/mercury-2-is-now-available-on-baseten)
- Tenstorrent Galaxy Blackhole is available via Cirrascale's AI Innovation Cloud (San Diego company, May 2026). The OpenRouter page shows 0 models — [BusinessWire](https://www.businesswire.com/news/home/20260504509508/en/Cirrascale-Cloud-Services-Adds-Tenstorrent-Galaxy-Blackhole-to-Its-AI-Innovation-Cloud); [OpenRouter](https://openrouter.ai/provider/tenstorrent)
- MARA deployed AI inference racks at its Granbury, Texas site. It is acquiring a majority of Exaion (EU private-cloud inference). OpenRouter lists MARA datacenters as ["US"] — [MARA blog](https://www.mara.com/posts/powering-the-inference-era-of-ai); [MARA Exaion](https://www.mara.com/posts/what-exaion-means-for-mara-the-future-of-ai-in-europe); [OpenRouter API](https://openrouter.ai/api/v1/providers)

### Inferences
- Inception: map to Baseten's locations (US multi-cloud, unknown region) and handle it with the GPU-provider research.
- MARA: US-TEX-ERCO (Granbury, Hood County), inferred, medium confidence.

### Gaps
- Baseten region for Inception traffic is unknown.
- Which hardware MARA uses at Granbury is not established.

## 5. Decentralized / crypto-network providers: is location knowable, and what is the best available distribution?

### Takeaway
For Chutes (Bittensor SN64), io.net and similar permissionless networks, the physical location of any given request is **unknowable from public data**. Miners are anonymous, globally distributed GPU operators, and no public per-country distribution was found. Chutes runs about 4,350 GPUs (about half H200), all in Intel TDX/TEE VMs, which points to professional data centres rather than home rigs. Phala and Venice are thinner layers: they route to identifiable TEE GPU hosts and US partners. Phala's GPU TEE marketplace exposes US-East, US-West and India regions.

### Cited Findings
**Chutes (Bittensor SN64)**
- "GPU operators around the world register their hardware", and traffic routes to another miner if a data centre goes down — [Chutes on X](https://x.com/chutes_ai/status/2040056984024518804)
- Any data centre or individual GPU operator can join if the hardware meets requirements. Chutes does not operate its own data centres — [TAO Media](https://www.tao.media/the-investors-guide-to-chutes-bittensors-inference-layer/); [AI Softing](https://aisofting.com/chutes-api-guide/)
- About 4,350 GPUs (about half H200). Every node must run inside an Intel TDX confidential VM. Miner configurations are 8×H200, B200 or RTX Pro 6000 — [Blockworks Advisory](https://x.com/BlockworksAdv/article/2110415412580020472); [bittensor.ai SN64](https://bittensor.ai/subnets/64)
- Chutes miner docs describe a Kubernetes setup with no geography requirement — [Chutes miner docs](https://chutes.ai/docs/miner-resources/overview)

**Targon (Bittensor SN4, Manifold Labs)**
- Permissionless, with TargonOS turning "any machine" into a node. Uses Intel TDX for untrusted hardware. No location data published — [Manifold Intel whitepaper](https://www.manifold.inc/releases/intel-whitepaper); [GitHub](https://github.com/manifold-inc/targon). Not currently in OpenRouter's provider list (section 0).

**io.net**
- Claims GPUs in 130+ countries (earlier "50+ countries, six continents"). Customers can choose GPU country for cluster rentals, but the inference API has no residency controls. An independent mid-2026 analysis counted about 6,720 verified active devices against marketing claims of 30k to 320k — [io.net](https://io.net/); [io.net on X](https://x.com/ionet/status/1891774312429781250); [StandardCompute io.net](https://standardcompute.com/providers/io-net); [OwnYourMind review](https://ownyourmind.ai/projects/io-net/)

**Phala**
- The GPU TEE marketplace lists H200 in India and US-West, and H100/B200 in US-East and US-West. Region is selectable — [Phala Cloud GPU TEE](https://cloud.phala.network/gpu-tee); [Phala docs](https://docs.phala.network/phala-cloud/confidential-ai/confidential-gpu/overview)
- Capacity partners: Exabits (TEE H200 clusters, Feb 2025) and io.net (H100/H200, Sept 2024), locations undisclosed — [NatLawReview/Exabits](https://natlawreview.com/press-releases/exabits-partners-phala-network-offer-robust-ai-security-tee-enabled); [Invezz](https://invezz.com/news/2024/09/26/io-net-partners-with-phala-network-to-enhance-secure-computation-and-ai/)
- An unverified third-party allegation says some Phala-routed models are proxied to upstream providers, which Venice disputes — WebSearch summary of [kendell.dev](https://kendell.dev/blog/venicewrapper/) (low reliability)

**Venice**
- OpenRouter lists Venice datacenters as ["US"] — [OpenRouter API](https://openrouter.ai/api/v1/providers)
- Founder: private models run "on GPUs we control" and on GPUs of "specific US partners" with zero-data-retention agreements (named Baseten, DeepInfra) — [Erik Voorhees on X](https://x.com/ErikVoorhees/status/2125823429370941902)
- TEE models run in enclaves operated by NEAR AI Cloud and Phala Network — [Venice privacy](https://venice.ai/privacy); [NEAR AI blog](https://near.ai/blog/venice-is-now-verifiably-private-with-near-ai)

**Inference.net (formerly Kuzco), AkashML, Ambient, Near AI**
- Inference.net has pivoted from the Kuzco Solana GPU network to selling AI infrastructure. No node geography was found — [SolanaCompass](https://solanacompass.com/projects/inference)
- AkashML, Ambient and Near AI are on OpenRouter with empty `datacenters`. I found no location data in this pass — [OpenRouter API](https://openrouter.ai/api/v1/providers)

### Candidate locations (for DB)
| Provider | Candidate | Zone key | Confidence |
|---|---|---|---|
| Chutes | Global, unknown; TDX-capable H200/B200 DC hosts | none (use a global or US-weighted average) | unknowable; inferred that most are US/EU professional DCs |
| io.net | 130+ countries | none (global average) | official claim; distribution unknown |
| Phala | US-East, US-West, India | e.g. US-MIDA-PJM / US-NW-* / IN (all guesses) | official regions; exact DCs unknown |
| Venice | US (own GPUs + Baseten, DeepInfra, NEAR AI, Phala) | US average | official country; DCs unknown |
| Targon, Atoma, Nineteen, Morpheus | not on OpenRouter now | n/a | n/a |

### Inferences
- The TDX/TEE requirement (Chutes, Targon) narrows hardware to recent server-grade CPUs with H100/H200/B200 confidential computing. Those mostly sit in rented bare-metal at GPU clouds and colos, which are US-heavy, rather than consumer rigs. This is an inference, not documented.
- For carbon modelling, use a global or US-weighted average grid intensity for Chutes and io.net, with "unknowable" flagged.

### Gaps
- No public miner/node country distribution for Chutes, Targon or io.net. Validator metagraphs expose IPs/axons, but I did not geolocate them; that could be done from on-chain axon IP data.
- No data-centre location for NEAR AI Cloud, AkashML, Ambient or Inference.net.
- I could not confirm whether Atoma, Nineteen or Morpheus were ever OpenRouter providers.
