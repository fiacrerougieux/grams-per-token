# Named hosts: Moonshot AI, Z.AI, MiniMax, Novita, AtlasCloud — where their serving runs

Research date: 2026-12-10. I checked OpenRouter metadata and DNS live on that date. "Live check" items were run from a single US vantage point. IP geolocation shows where the entry or edge node is, not where the GPUs are.

## Q1. Which country, grid and cloud does each host's international API run on, and what does OpenRouter say?

### Takeaway
The prior report's mapping mostly holds: Z.AI is SG (official, reconfirmed by the policy updated 2026-12-05), Moonshot is SG (declared only), and MiniMax is US (declared, now backed by a reported policy statement). Two corrections are needed. First, Moonshot's privacy policy no longer names any location, so Moonshot's SG rests only on the OpenRouter declaration. Second, neither Novita nor AtlasCloud serves any of the 475 current OpenRouter models, and both have `datacenters: null`, so they matter only for historical logs. DNS shows Z.AI on Alibaba Cloud (Global Accelerator, Hong Kong entry) for both the .ai and .cn endpoints. Moonshot .ai and MiniMax .io sit behind Cloudflare and Akamai, which hides their origin.

### Cited Findings
**OpenRouter metadata (live check, 2026-12-10)**
- `moonshotai`: headquarters SG, datacenters `["SG"]`. Privacy policy URL is platform.moonshot.ai, which now 301-redirects to platform.kimi.ai. — [OpenRouter /api/v1/providers](https://openrouter.ai/api/v1/providers)
- `z-ai`: HQ SG, datacenters `["SG"]`. — [OpenRouter /api/v1/providers](https://openrouter.ai/api/v1/providers)
- `minimax`: HQ SG, datacenters `["US"]`. — [OpenRouter /api/v1/providers](https://openrouter.ai/api/v1/providers)
- `novita`: HQ **CN**, datacenters **null**. — [OpenRouter /api/v1/providers](https://openrouter.ai/api/v1/providers)
- `atlas-cloud` (name "AtlasCloud"): HQ US, datacenters **null**, privacy https://www.atlascloud.ai/privacy, no ToS URL. — [OpenRouter /api/v1/providers](https://openrouter.ai/api/v1/providers)
- Live endpoints: Moonshot AI serves kimi-k3, kimi-k3.1-pro and kimi-k2.6 (quantization "unknown"). Z.AI serves glm-5.3 (tag `z-ai/fp8`) and glm-4.6 (tag `z-ai/fp4`). Minimax serves minimax-m3 and m4 (quantization "unknown"). None of these endpoints carries a region tag. — [OpenRouter model endpoints API, e.g. /api/v1/models/z-ai/glm-5.3/endpoints](https://openrouter.ai/api/v1/models/z-ai/glm-5.3/endpoints)
- I scanned the endpoints of all 475 models in /api/v1/models and found **zero** Novita or AtlasCloud endpoints. — [OpenRouter /api/v1/models](https://openrouter.ai/api/v1/models) (live check)

**Moonshot AI (Kimi)**
- The current privacy policy (operator NOVASCENT PRIVATE LIMITED, last updated 2026-11-25) names no country, no cloud and no Singapore location. It says only "Your information may be transferred to and stored on servers located outside of your country of residence" and refers to "Hosting and cloud infrastructure providers." It covers users outside mainland China and excludes data processed on behalf of enterprise customers, including Open Platform API data where Moonshot acts as a processor. — [Kimi privacy policy](https://platform.kimi.ai/docs/agreement/userprivacy)
- Live DNS: `api.moonshot.ai` resolves through `api.moonshot.ai.cdn.cloudflare.net` to Cloudflare anycast (104.18.28/29.136), so the origin is hidden. `api.moonshot.cn` resolves to `*.aliyunddos1022.com` (Alibaba Anti-DDoS), IP 8.147.223.37, which ipinfo places in Beijing on AS37963 (Hangzhou Alibaba Advertising). — [ipinfo 8.147.223.37](https://ipinfo.io/8.147.223.37) (live check)
- Bloomberg, via TNW (2026-07-31), reported that Moonshot **trained** Kimi K3 on a roughly 20,000-chip Nvidia cluster supplied by Alibaba Cloud. Sources say the chips are H200s, which Alibaba denies. "The physical location of that compute is unclear." The report says nothing about inference. — [TNW](https://thenextweb.com/news/moonshot-kimi-20000-nvidia-chips-alibaba-cluster); also [DCD](https://www.datacenterdynamics.com/en/news/ai-lab-moonshot-leases-20000-nvidia-gpus-from-alibaba-cloud-report/) (403, not read in full)
- A White House official (Kratsios) alleged that Moonshot accessed Blackwell chips through Southeast Asia. The TNW summary says Thailand. This is an unverified allegation. — [TNW](https://thenextweb.com/news/moonshot-kimi-20000-nvidia-chips-alibaba-cluster)
- TechTimes speculates that the Alibaba-supplied chips may sit in Singapore, Malaysia or elsewhere outside China. This is an inference by the outlet. — [TechTimes](https://www.techtimes.com/articles/322699/20260802/alibaba-bankrolled-kimi-k3-20000-nvidia-chips-now-qwen-losing-its-own-compute.htm)
- Alibaba Cloud Model Studio also resells Kimi. The Singapore international region is one channel. The Kimi K3 page lists only China (Beijing). Alibaba also announced M890 supernode beta serving of Kimi K3.1 Pro in Zhongwei (Ningxia). — [Alibaba Kimi API](https://help.aliyun.com/en/model-studio/kimi-api); [Alibaba Kimi K3](https://www.alibabacloud.com/help/en/model-studio/kimi-k3); [Aliyun Zhongwei M890 note](https://help.aliyun.com/en/document_detail/3173926.html) (search snippet only, not fetched)
- The prior report's TechNode citation (Ulanqab serving of K3 on the China side) was not re-verified in this pass. — [TechNode](https://technode.com/2026/08/12/alibaba-cloud-makes-its-m890-ai-supernode-available-in-china/)

**Z.AI / Zhipu**
- Privacy policy and API DPA, last updated **2026-12-05**: "We generally provide the Services from Singapore… your personal data is generally processed in Singapore." The DPA adds: "Business User Data is generally processed in Singapore." No cloud provider is named. The contracting entity is JINGSHENG HENGXING TECHNOLOGY PTE. LTD., 10 Anson Road, Singapore. — [Z.ai privacy policy + DPA](https://docs.z.ai/legal-agreement/privacy-policy)
- Live DNS: `api.z.ai` resolves to `ga-bp19xpcxwu77sm2gcpqo3.aliyunga0017.com`, an **Alibaba Cloud Global Accelerator** domain, with IPs 8.217.233.95 and 8.217.100.151 geolocated to Hong Kong on AS45102 (Alibaba). `open.bigmodel.cn` also uses Alibaba Global Accelerator (`aliyunga0018.com`, 47.86.x, Hong Kong). The `bp1` prefix in both GA IDs is Alibaba's naming for instances created in cn-hangzhou, which is my inference. — [ipinfo 8.217.233.95](https://ipinfo.io/8.217.233.95); [ipinfo 47.86.227.136](https://ipinfo.io/47.86.227.136) (live check)
- DealStreetAsia headline: "Ahead of IPO, Zhipu AI partners Alibaba Cloud for overseas expansion" (date not checked; seen as a search snippet only). — [DealStreetAsia](https://media.dealstreetasia.com/stories/zhipu-ai-overseas-expansion-439417)
- Z.ai has completed a 1 GW-class data centre that runs only on Chinese-made chips and is partly operating. Its location is undisclosed, and nothing ties it to the international API. — [TechNode 2026-07-21](https://technode.com/2026/07/21/z-ai-completes-construction-of-a-1gw-class-ai-data-center-using-chinese-chips/); [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/z-ai-powers-up-1gw-ai-data-center-built-entirely-on-chinese-chips) (search snippets)
- Zhipu has offices in Singapore, Malaysia, the Middle East and the UK, and sells sovereign-AI stacks, often on Huawei hardware, to Malaysia, the UAE and others. These are not the OpenRouter API. — [AOL/Reuters-syndicated](https://www.aol.com/zhipu-ai-ramps-overseas-expansion-061348737.html) (search snippet)

**MiniMax**
- International accounts use `api.minimax.io`; mainland accounts use `api.minimaxi.com`. — [OpenClaw MiniMax docs](https://docs.openclaw.ai/providers/minimax); [MiniMax API overview](https://platform.minimax.io/docs/api-reference/api-overview)
- The official privacy policy page returned HTTP 503 to both WebFetch and curl, so I could not read it. An independent unofficial site reports that the MiniMax **API Privacy Policy** (effective 2026-03-30, checked 2026-07-25) says covered personal data is "stored in a data center located in the United States." It also reports that the EEA/UK/CH supplement refers to "an unnamed cloud provider's US data center" under the EU-US Data Privacy Framework. — [minimax-ai.chat](https://minimax-ai.chat/?p=1051) (secondary; official [MiniMax privacy policy](https://www.minimax.io/platform/protocol/privacy-policy) unreachable)
- Live DNS: `api.minimax.io` resolves through `edgesuite.net` to Akamai edge (23.46.10.x), so the origin is hidden. `api.minimaxi.com` resolves to 47.79.2.234, which ipinfo places in Singapore on AS45102 (Alibaba). That is unexpected for the mainland endpoint. A US resolver may have received a geo-steered answer. — [ipinfo 47.79.2.234](https://ipinfo.io/47.79.2.234) (live check)
- MiniMax models are also available on AWS Bedrock and through Tencent Cloud's international TokenHub. These are alternative hosts and not the OpenRouter "Minimax" endpoint. — [AWS Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-minimax-minimax-m2-1.md); [Tencent Cloud](https://intl.cloud.tencent.com/pt/document/product/1300/80636)

### Inferences
- **Z.AI → SG, official.** The international API is fronted by Alibaba Global Accelerator with a Hong Kong entry, so the backend is very likely on Alibaba Cloud, probably in the ap-southeast-1 (Singapore) region given the DPA. The cloud attribution is inferred, at medium confidence. HK remains a plausible secondary location.
- **Moonshot → SG, declared only.** The current policy gives no location, so there is no longer any official evidence. Alibaba Cloud is the most likely cloud, given the .cn endpoint, Alibaba's investment and the cluster lease, but that is inferred at low-to-medium confidence. Cloudflare hides the .ai origin. Grade: declared.
- **MiniMax → US, declared plus reported policy text.** The cloud is unknown. Akamai fronting rules out any DNS inference. A US-average mix is still right. Grade: declared (reported).
- The prior report's table row "Z.AI | SG (HK, CN low) | Official" stands. It should add "Alibaba Cloud (inferred from DNS)".

### Gaps
- No host discloses which of its own clouds or regions serves OpenRouter traffic. Moonshot and MiniMax origins are hidden behind CDNs.
- I could not read MiniMax's official privacy text (HTTP 503).
- I did not test DNS from Asian or EU vantage points, so I cannot tell whether DNS steers traffic to different backends by region.

## Q2. Does Novita run its own GPUs or resell, and in which regions?

### Takeaway
Novita publishes 18 GPU zones on six continents, but I found no evidence that it owns any facilities. A third-party compilation says Novita "partners with datacenters around the world." OpenRouter now lists Novita with HQ CN and datacenters null, and it has no live endpoints.

### Cited Findings
- The zone list (blog, **2025-06-04**, older evidence) covers India AS-IN-01; Tokyo JP-TYO-01/02; Singapore AS-SGP-01/02; Hong Kong CN-HK-01; US-01/02 (no city given); California US-CA-02/03/06; UK EU-GB-01; Germany EU-GER-01/02; UAE AS-AE-01; Brazil SA-BR-01; Australia OC-AU-01; and South Africa AF-ZA-01. The post says nothing about ownership, colocation partners, PUE or renewables. — [Novita blog: GPU regions & zones](https://blogs.novita.ai/gpu-regions-zones/)
- The prior report cited this same blog and also said "US (Michigan …)". The current version of the post lists California and unnamed US zones, not Michigan. This looks like a correction to the prior report, though the post may have been edited.
- Third-party summary (verified 2026-09-02): HQ and controlling entity are not disclosed, the terms are under Delaware law, and listings variously cite San Francisco, Hong Kong or Singapore. Novita "partners with datacenters around the world" and names no countries. There is no region pinning, and transfers to the US are allowed. — [standardcompute.com/providers/novita](https://standardcompute.com/providers/novita)
- Novita's own privacy page rendered no policy text. Its footer shows a SOC 2 badge. — [Novita privacy policy](https://novita.ai/legal/privacy-policy)
- getdeploying.com lists Novita as founded in 2023, US-headquartered, with 16 locations. — [getdeploying](https://getdeploying.com/novita-ai) (search snippet)
- Live DNS: `api.novita.ai` resolves to Cloudflare (104.18.0/1.121), so the origin is hidden. (live check)

### Inferences
- The "partner datacenters" wording, the large global zone count for a 2023 startup and the absence of any facility announcement together suggest Novita aggregates leased or partner GPU capacity, much like a marketplace. Novita's serverless LLM API location is unknown. US (California) is a reasonable primary guess, at low confidence. Grade: inferred or unknown.
- OpenRouter's HQ "CN" for Novita conflicts with third-party listings that say US or SG.

### Gaps
- Whether Novita owns any hardware, who its colocation partners are, which zones serve the LLM API, and what hardware it uses. I found no reliable source for any of these.

## Q3. Who is AtlasCloud, where are its GPUs, and does it resell?

### Takeaway
Atlas Cloud AI Inc. is a New York neocloud founded in 2024, with Jerry Tang as CEO. Its terms say "the Services are hosted in the United States." Trade press reports Atlas-owned H100 clusters, and Atlas also acts as a multi-model API aggregator that "provides access" to third-party models. It has no live OpenRouter endpoints.

### Cited Findings
- Terms (updated **2026-10-08**): ATLAS CLOUD AI INC., "registered in New York, United States at 1540 Broadway, New York, NY 10036". "Please be advised the Services are hosted in the United States." No cloud or GPU suppliers are named beyond "cloud infrastructure and hosting providers." — [Atlas Cloud terms/privacy page](https://www.atlascloud.ai/privacy)
- PitchBook: founded 2024, HQ New York City, about 26 employees, VC-backed. — [PitchBook](https://tour.pitchbook.com/answers/atlas-cloud-new-york-company-profile) (search snippet)
- SiliconANGLE (2025-05-28, older): Jerry Tang is CEO. Atlas Inference, built on SGLang, launched and runs on Atlas cloud servers or on customer premises. — [SiliconANGLE](https://siliconangle.com/2025/05/28/atlas-cloud-optimizes-ai-inference-service-boost-gpu-throughput/)
- Fierce Sensors (2025) reported clusters of up to 5,000 Nvidia H100s owned by Atlas. I read this through a search summary; the page returned 403. Atlas's blog says Atlas Inference runs on H100 clusters. — [Fierce Sensors](https://www.fiercesensors.com/ai/atlas-cloud-touts-optimized-approach-ai-inference); [Atlas blog](https://www.atlascloud.ai/it/blog/guides/atlas-inference)
- The provider pages present Atlas as an aggregator. "Atlas Cloud (operated by Atlas Cloud AI LLC) provides access to these models and does not own them", and it unifies model families "behind one OpenAI-compatible key." The pages do not say whether the models run on Atlas GPUs or are proxied to the original labs. Note the entity mismatch: LLC here, Inc. in the terms. — [Atlas Cloud MiniMax provider page](https://www.atlascloud.ai/id/providers/minimax)
- Dealroom classifies Atlas Cloud as a GPU cloud "neocloud." — [Dealroom](https://app.dealroom.co/companies/atlas_cloud_2) (search snippet)
- Live DNS: `api.atlascloud.ai` resolves to Cloudflare (104.18.28/29.187). (live check)

### Inferences
- For OpenRouter history, map AtlasCloud to a US-average mix. Grade: official for the country (the terms say US-hosted). The US state or grid is unknown.
- Atlas is probably a hybrid: its own or leased H100s for open-weight LLMs, plus pass-through for proprietary models such as Seedance video. On OpenRouter it would have served open-weight models, most likely on its own H100s. This is inferred.

### Gaps
- Data-centre sites or colocation partners for Atlas's GPUs, and whether its H100s are owned or leased. Neither is disclosed.
- AtlasCloud's model-serving history on OpenRouter. It has no current endpoints, and I did not query historical data.

## Q4. Published PUE, energy or sustainability statements?

### Takeaway
I found no PUE, renewable-energy or sustainability statement for the API serving of any of the five hosts.

### Cited Findings
- The Novita zones post makes no PUE or renewable claim. — [Novita blog](https://blogs.novita.ai/gpu-regions-zones/)
- The Z.ai, Kimi and AtlasCloud policies name no energy source or facility. — [Z.ai policy](https://docs.z.ai/legal-agreement/privacy-policy); [Kimi policy](https://platform.kimi.ai/docs/agreement/userprivacy); [Atlas terms](https://www.atlascloud.ai/privacy)
- Z.ai's 1 GW domestic data centre is reported without any energy-mix or PUE detail. — [TechNode](https://technode.com/2026/07/21/z-ai-completes-construction-of-a-1gw-class-ai-data-center-using-chinese-chips/)

### Inferences
- Where serving is inferred to run on Alibaba Cloud (Z.AI, and possibly Moonshot), Alibaba Cloud's own regional PUE and renewable disclosures would be the nearest proxy. Those disclosures are outside this pass.

### Gaps
- No host-level energy data exists, so these hosts should be modelled with grid-average intensity and a default PUE.

## Summary grading table (for data/provider_zones.json)

| Host (OpenRouter slug) | Zone | Cloud | Hardware | Grade | Change vs prior report |
|---|---|---|---|---|---|
| Z.AI (`z-ai`) | SG (HK secondary) | Alibaba Cloud (inferred from GA DNS) | undisclosed; fp8/fp4 quantization tags | Official (DPA 2026-12-05) | Adds the cloud; confirms the row |
| Moonshot AI (`moonshotai`) | SG | Alibaba likely (inferred, low) | undisclosed (Alibaba H200 cluster was for training, reported) | Declared | The policy no longer names a location |
| Minimax (`minimax`) | US average | unknown (Akamai-fronted) | undisclosed | Declared + reported policy ("US data center") | Stronger evidence |
| Novita (`novita`) | US (CA) low / unknown | partner data centres (third-party) | undisclosed | Inferred / unknown | OpenRouter HQ is now CN; no live endpoints; the zone list shows CA, not Michigan |
| AtlasCloud (`atlas-cloud`) | US average | unknown; own H100s reported | H100 (reported) | Official country (ToS) | New entry; no live endpoints |
