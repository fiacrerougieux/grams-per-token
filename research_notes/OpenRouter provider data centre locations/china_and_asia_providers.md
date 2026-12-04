# Where Chinese and Asian model labs and inference providers on OpenRouter run inference

Research date: 2026-12-04. Confidence levels used: **official** (the provider's own docs or policy), **reported** (reputable press or a third-party summary of a policy), **inferred** (DNS/IP/hostname evidence or reasoning; lower confidence).

Method note for the DNS/IP evidence: DNS lookups (`dig`) and ipinfo.io geolocation were run on 2026-12-04 from a vantage point in **Sydney, AU**. No API requests and no credentials were sent. Many endpoints use geo-DNS, anycast or a CDN (Cloudflare, CloudFront, Akamai, Alibaba Global Accelerator), so the IPs show the **edge or front door nearest Sydney**, not the GPU location. Results from a US or EU vantage point (where OpenRouter's servers probably sit) may differ. Hostnames that contain a cloud region id (for example `ap-southeast-1.nlb.aliyuncs.com`) are stronger evidence than IP geolocation.

## 1. Do the international APIs run in mainland China or abroad? (per-provider findings)

### Takeaway
Most "international" endpoints are run by Singapore-registered entities and are fronted from outside mainland China. Only Alibaba Cloud states officially that international inference is excluded from mainland China. Z.ai officially says it processes data "generally in Singapore". DeepSeek's policy says data is processed and stored in the PRC. For Moonshot, MiniMax, SiliconFlow, AtlasCloud and Novita, the inference location is **not disclosed**. BytePlus names Malaysia, Indonesia and EU data centres, and its main region is Johor.

### Cited Findings

**Alibaba Cloud Model Studio (Qwen; DashScope international)**
- The Singapore region (`ap-southeast-1`) uses the DashScope endpoint `dashscope-intl.aliyuncs.com`. Other regions are Beijing `cn-beijing` (`dashscope.aliyuncs.com`), Frankfurt `eu-central-1`, Tokyo `ap-northeast-1`, Hong Kong `cn-hongkong` and Virginia `us-east-1`. The region sets the access point and data storage location, and the "deployment scope" sets where computation runs. "Your static data always remains in the selected region." Official. — [Alibaba Cloud Model Studio: Regions](https://www.alibabacloud.com/help/en/model-studio/regions.md)
- The Singapore region "uses the International deployment scope, which includes global nodes outside the Chinese mainland". The scope table reads "International (global nodes excluding Chinese mainland)". The page names no specific countries. Updated Nov 30, 2026. Official. — [Alibaba Cloud: Singapore regional access information](https://www.alibabacloud.com/help/en/model-studio/singapore-regional-access-information)
- Dedicated inference resources apply only to the China (Beijing) region. Official. — [Alibaba Cloud: model deployment introduction](https://www.alibabacloud.com/help/en/model-studio/model-deployment-introduction)
- DNS (inferred): `dashscope-intl.aliyuncs.com` is a CNAME to `nlb-...ap-southeast-1.nlb.aliyuncs.com`, with IPs 47.245.114.142 and 47.236.175.160 geolocated to Singapore (AS45102 Alibaba). `dashscope.aliyuncs.com` (the mainland endpoint) resolves to Beijing IPs on AS37963. So the front door is Singapore, but inference may be spread across "global nodes outside mainland".

**DeepSeek (api.deepseek.com)**
- The privacy policy (Last Update Feb 10, 2026) says: "To provide you with our services, we directly collect, process and store your Personal Data in People's Republic of China." It covers the open platform's own paid services. Official. — [DeepSeek Privacy Policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)
- The earlier version (2025-02-14) said data is stored "in secure servers located in the People's Republic of China". This is older wording. — [DeepSeek Privacy Policy 2025-02-14](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy-2025-02-14.html)
- DNS (inferred): `api.deepseek.com` is a CNAME to `d3bbv8sr76az5s.cloudfront.net` (AWS CloudFront anycast edge). This shows only a CDN edge, not the origin.

**Moonshot AI / Kimi (api.moonshot.ai)**
- The Kimi Open Platform privacy policy (Last Updated Nov 25, 2026) names **Novascent Private Limited** as the GDPR controller. It says data "may be transferred to and stored on servers located outside of your country of residence". It names no country and no cloud provider, listing only "hosting and cloud infrastructure providers". Official, but it does not state a location. — [Kimi Platform privacy policy](https://platform.kimi.ai/docs/agreement/userprivacy.md)
- Third-party summaries say an earlier OpenPlatform policy (MOONSHOT AI PTE. LTD.) stored data on servers in Singapore. This is reported and **older**, and the current policy no longer seems to say it. The Kimi Help Center says data is stored "within mainland China", which appears to refer to the China product. — [standardcompute: Moonshot](https://standardcompute.com/providers/moonshotai); [Kimi Help: data usage](https://www.kimi.com/en-cn/help/others/data-usage)
- Kimi K3 (with Qwen3.8-Max) is "already providing services" on Alibaba Cloud's M890 supernode instance in China, with "Ulanqab as its first deployment region". Reported, Aug 2026. This likely refers to China-side serving. — [TechNode, 2026-08-12](https://technode.com/2026/08/12/alibaba-cloud-makes-its-m890-ai-supernode-available-in-china/)
- DNS (inferred): `api.moonshot.ai` uses a Cloudflare proxy (104.18.28/29.136), so the origin is hidden. `api.moonshot.cn` is a CNAME to `aliyunddos1022.com` (Alibaba anti-DDoS), with IP 8.147.223.37 in Beijing (AS37963). So the China API is on Alibaba Cloud in Beijing.

**Z.AI / Zhipu (api.z.ai)**
- The privacy policy (updated Sep 29, 2025) names JINGSHENG HENGXING TECHNOLOGY PTE. LTD (Singapore) as controller. It says: "We generally provide the Services from Singapore … your personal data is generally processed in Singapore." Section 3(a) of the API Data Processing Addendum says: "Customer Data is generally processed in Singapore." Section 4(b) says API content "is not saved on our servers." Official. — [Z.ai Privacy Policy + API DPA](https://docs.z.ai/legal-agreement/privacy-policy)
- A third party notes that transfers to group affiliates mean handling by the Beijing parent "is not excluded". Reported. — [standardcompute: Z.ai](https://standardcompute.com/providers/z-ai)
- DNS (inferred): `api.z.ai` is a CNAME to `ga-…aliyunga0017.com` (Alibaba Cloud **Global Accelerator**), with IPs 8.217.233.95 and 8.217.100.151 geolocated to Hong Kong. `open.bigmodel.cn` also goes through Alibaba GA (Hong Kong edge IPs). GA is an anycast acceleration layer, so the origin could be Singapore or mainland China. This is consistent with Alibaba Cloud hosting but does not settle the location.

**MiniMax (api.minimax.io)**
- A third-party summary of the international API privacy policy (Singapore operating entity, Shanghai parent) says it "discloses personal data is stored in a US datacenter" and that the "inference compute location is not disclosed". Reported, compiled 2026-09-02. The primary policy page ([platform.minimax.io/protocol/privacy-policy](https://platform.minimax.io/protocol/privacy-policy)) did not render for fetching, so this is **unverified**. — [standardcompute: MiniMax](https://standardcompute.com/providers/minimax)
- The consumer app policy is issued by Nanonoble Pte. Ltd. (Singapore). Official. — [MiniMax App and Web Privacy Policy](https://www.minimax.io/audio/doc/privacy-policy.html)
- DNS (inferred): `api.minimax.io` uses the Akamai CDN (`edgesuite.net`, Sydney edge), so the origin is hidden. `api.minimaxi.com` (the China-platform domain) resolved from Sydney to 47.79.2.234, an Alibaba Singapore IP (AS45102). That hints at an Alibaba Cloud Singapore presence, but it may be geo-DNS.

**StepFun (api.stepfun.ai international; api.stepfun.com China)**
- No official statement of data location was found.
- DNS (inferred, relatively strong because a region id appears in the hostname): `api.stepfun.ai` is a CNAME to `alb-….us-east-1.alb.aliyuncsslbintl.com`, an Alibaba Cloud ALB in **US (Virginia) us-east-1**, with IPs geolocated to Virginia. `api.stepfun.com` is a CNAME to `alb-….cn-shanghai.volcenginealb.com`, a ByteDance Volcano Engine ALB in **cn-shanghai**. The front door is not necessarily where the GPUs are, but an ALB normally sits in the same region as its backends.

**ByteDance Seed / BytePlus ModelArk**
- ModelArk regions: **Johor, Asia Pacific = `ap-southeast-1`**, base URL `ark.ap-southeast.bytepluses.com/api/v3`, and Dublin `eu-west-1`. AP requests prefer AP but can spill over to EU, and EU requests can spill over to AP. The routing table labels AP as "Singapore", which is inconsistent with "Johor" elsewhere. Official. — [BytePlus ModelArk region docs](https://docs.byteplus.com/ko/docs/ModelArk/2191806); [BytePlus region table](https://docs.byteplus.com/docs/ModelArk/1302013)
- The ModelArk data-processing page reportedly says ModelArk may use data centres in **Malaysia, Indonesia and/or EU/EEA**. This is based on a search snippet; the fetched page body did not render. — [BytePlus ModelArk Data Processing](https://docs.byteplus.com/id/docs/ModelArk/BytePlus_ModelArk_Data_Processing)
- DNS (inferred): `ark.ap-southeast.bytepluses.com` resolves to 101.47.10.109, AS150436 BytePlus Pte. Ltd., geolocated to Singapore. Geolocation often labels Johor capacity as SG.

**SiliconFlow (api.siliconflow.com international; api.siliconflow.cn China)**
- A SiliconFlow Chinese-language doc reportedly says `api.siliconflow.com` uses global load balancing and routes requests to nodes based on where they come from. The international entity is reportedly SILICONFLOW TECHNOLOGY PTE. LTD. (Singapore), and no data-centre locations are disclosed. Reported. — [standardcompute: SiliconFlow](https://standardcompute.com/providers/siliconflow); [SiliconFlow privacy policy (intl)](https://docs.siliconflow.com/en/legals/privacy-policy)
- DNS (inferred): `api.siliconflow.com` uses a Cloudflare proxy, so the origin is hidden. `api.siliconflow.cn` is a CNAME to `alb-….cn-hongkong.alb.aliyuncsslbintl.com`, an Alibaba ALB in **Hong Kong** (from the Sydney vantage, which suggests a Hong Kong node in its global load balancing).

**AtlasCloud**
- The official site claims "global multi-AZ regions" on NVIDIA H100/H200 clusters but names no cities. — [Atlas Cloud](https://www.atlascloud.ai/cloud)
- An EdgeUno partnership puts AtlasCloud GPU clusters in Santiago (Chile), Buenos Aires (Argentina) and Mexico City (Mexico). Press release, Nov 2025, so possibly **older**. — [EdgeIR](https://www.edgeir.com/edgeuno-and-atlascloud-launch-gpu-push-to-accelerate-latin-americas-ai-buildout-20251128)
- DNS: `api.atlascloud.ai` uses a Cloudflare proxy, so the origin is hidden.

**Novita AI**
- Novita's GPU zones include India, Tokyo (JP-TYO-01/02), Singapore (AS-SGP-01/02), Hong Kong (CN-HK-01), the US (including California), the UK, Germany, the UAE, Brazil, Australia and South Africa. This is from a blog post dated June 4, 2025 (**older**), and it describes GPU-cloud zones, not necessarily the serverless LLM API OpenRouter calls. — [Novita blog: GPU regions/zones](https://blogs.novita.ai/gpu-regions-zones/)
- DNS: `api.novita.ai` uses a Cloudflare proxy, so the origin is hidden.

**Tencent Hunyuan (Hy3)**
- The international endpoint `hunyuan.intl.tencentcloudapi.com` routes to the "nearby region". Region-specific domains exist, for example `ap-guangzhou`, Silicon Valley, São Paulo and Frankfurt. Newer access goes through TokenHub at `tokenhub-intl.tencentcloudmaas.com`. Official. — [Tencent Cloud Hunyuan API doc](https://www.tencentcloud.com/document/api/1284/75533); [Tencent TokenHub](https://www.tencentcloud.com/products/tokenhub)
- DNS (inferred): from Sydney, `hunyuan.intl.tencentcloudapi.com` resolves through `common.ap-singapore.tencentcloudapi.com`, so the **Singapore** API gateway is nearest. `api.hunyuan.cloud.tencent.com` resolves to 43.129.x.x in Hong Kong (AS132203 Tencent). This is the API gateway; where the model actually runs is not stated.

**Baidu (ERNIE / Qianfan)**
- No official international-region documentation was found. DNS (inferred): `qianfan.baidubce.com` is a CNAME to `qianfan.n.shifen.com`, with IPs 45.113.194.x in **Hong Kong** (AS55967 Baidu). This is likely a Baidu edge, and the backend is probably mainland China (a guess).

**Sakana AI (Japan)**
- `api.sakana.ai` resolves to a Google Cloud anycast IP (8.233.232.167, AS396982), so the origin is hidden. No evidence was found that Sakana is a current OpenRouter inference provider. No Korean providers were checked.

### Inferences
- Candidate locations for each provider (Electricity Maps zone or cloud region; confidence):
  - **Alibaba (dashscope-intl)**: `SG` / ali `ap-southeast-1` (official for endpoint and data storage). Inference runs on "global nodes outside mainland", which are probably among Alibaba's international regions, for example `SG`, `JP-TK` (ap-northeast-1), `HK`, `US-MIDA-PJM` (us-east-1) and `DE` (eu-central-1). That list is inferred. `CN` is excluded (official).
  - **DeepSeek**: `CN` (official: "process and store … in PRC"). The province is unknown. DeepSeek's Ulanqab, Inner Mongolia 1 GW data centre is planned with partial startup around 2028 (reported, Bloomberg), so it is not yet a current serving site.
  - **Z.AI**: `SG` (official: "generally processed in Singapore"). Secondary candidates are `HK` (GA edge, inferred) and `CN` (affiliate transfers, inferred).
  - **Moonshot (api.moonshot.ai)**: undisclosed. Candidates are `SG` (older reported policy; Singapore entity) and `CN` (Alibaba Beijing/Ulanqab serving of Kimi K3; inferred). Treat both as low confidence.
  - **MiniMax**: candidates are US (data storage per a third-party reading; region unknown), `SG` (Singapore entity and Alibaba SG IP; inferred) and `CN` (Shanghai parent). Low confidence.
  - **StepFun intl**: `US-MIDA-PJM` / ali `us-east-1` (inferred from the ALB hostname, medium confidence). StepFun China: Volcano Engine cn-shanghai, which maps to `CN`.
  - **BytePlus ModelArk**: `MY-WM` (Johor, Peninsular Malaysia; official region name), with spill-over to `IE` (Dublin eu-west-1; official). Indonesia (`ID`) is also listed as possible.
  - **SiliconFlow intl**: undisclosed, global load balancing. Candidates are `HK` (inferred) and `SG` (entity; inferred).
  - **AtlasCloud**: undisclosed. LatAm sites (`CL-SEN`, `AR`, `MX`) are reported for GPU capacity, and US sites are likely but unconfirmed.
  - **Novita**: many GPU zones (`SG`, `JP-TK`, `HK`, US-CA = `US-CAL-CISO`, `DE`, `GB`, and others) as of 2025. Which zones serve the LLM API is unknown.
  - **Tencent**: `SG` (Singapore gateway) and `HK`. The model location is undisclosed, so `CN` (Guangzhou) is possible.
  - **Baidu**: `HK` edge and `CN` backend (guess).
- Electricity Maps zone for mainland China: the only zone key is `CN`, a national aggregate with estimated rather than live data. There are no provincial zones, so knowing the province (Ulanqab, Beijing, Shanghai) only matters for a custom emission factor outside Electricity Maps.

### Gaps
- The official inference locations for Moonshot, MiniMax, SiliconFlow, AtlasCloud, Novita (serverless API), Tencent and Baidu are not published. The primary MiniMax API privacy policy could not be fetched, so the "US datacenter" claim is unverified.
- Alibaba does not list which countries make up "International" scope nodes.
- The BytePlus data-processing page body did not render. The Malaysia/Indonesia/EU claim rests on a search snippet.
- DNS evidence comes from a single Sydney vantage point. Geo-DNS results from US or EU vantage points (where OpenRouter calls from) were not tested.

## 2. Which mainland China provinces or data-centre clusters are involved, and which Electricity Maps zone applies?

### Takeaway
There is little hard evidence about which provinces serve each provider. The specific evidence found is: Alibaba's M890 supernode deploys first in **Ulanqab (Inner Mongolia)** and serves Kimi K3 and Qwen3.8-Max; DeepSeek plans a 1 GW **Ulanqab** site; the Moonshot and Alibaba China API front doors are in **Beijing**; StepFun China fronts through Volcano Engine **cn-shanghai**. All of these map to Electricity Maps zone `CN`.

### Cited Findings
- The Alibaba Cloud M890 AI supernode is available in China "with Ulanqab as its first deployment region". Kimi K3 and Qwen3.8-Max are "already providing services through the instance". Reported, Aug 2026. — [TechNode](https://technode.com/2026/08/12/alibaba-cloud-makes-its-m890-ai-supernode-available-in-china/)
- DeepSeek is planning a 1 GW data centre in Ulanqab, Inner Mongolia, after advertising data-centre jobs there in April 2026, its first public disclosure of a data-centre location. Reported. — [Bloomberg 2026-04-10](https://bloomberg.com/news/articles/2026-04-10/deepseek-looks-for-data-center-engineers-in-inner-mongolia); [DCD](https://datacenterdynamics.com/en/news/deepseek-planning-1gw-data-center-in-inner-mongolia-china-report)
- DeepSeek reportedly ordered about 160,000 Huawei Ascend 950DT chips for inference. Reported, Sep 2026. The site of these chips is not stated. — [Channel Insider](https://www.channelinsider.com/ai/news-deepseek-huawei-ai-chips-data-center-apac-china/)
- DNS (inferred): `api.moonshot.cn` and `dashscope.aliyuncs.com` front doors are in Beijing (Alibaba AS37963). `api.stepfun.com` and `ark.cn-beijing.volces.com` resolve to Volcano Engine (AS137718), with hostname region cn-shanghai and IPs geolocated to Beijing respectively.

### Inferences
- Alibaba's `cn-beijing` region capacity is believed to include the Zhangbei (Hebei) and Ulanqab (Inner Mongolia) campuses. This is not confirmed by the sources found here; the TechNode Ulanqab report is the only explicit source. Use `CN`.
- Before Ulanqab comes online (around 2028), DeepSeek's current serving location is unknown: own or leased capacity somewhere in mainland China. Use `CN` with province unknown.

### Gaps
- No source found ties DeepSeek's, Zhipu's, MiniMax's or StepFun's current production inference to a named province. No reliable public mapping of Alibaba `cn-beijing` to physical campuses was found in this pass.
