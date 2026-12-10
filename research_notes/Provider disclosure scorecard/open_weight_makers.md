# Provider disclosure scorecard: DeepSeek, Moonshot AI (Kimi), Z.AI (Zhipu), MiniMax, Alibaba (Qwen / Model Studio)

Research date: 2026-12-10. Grades count only public, linkable documents published by the company itself. Where I was unsure between two grades, I gave the lower one and say why. Location research was not redone. I only confirmed the grades against `research_notes/Direct cloud regions and named hosts/named_hosts.md` (the "prior notes"). **[OLD]** marks any source more than 12 months old (before 2025-12-10).

Overall: none of the five publishes a per-request energy figure, a per-request energy method, per-site PUE or hourly carbon-free energy. Alibaba is the only one with a real energy and emissions disclosure for data centres. Zhipu and MiniMax publish the ESG reports HKEX requires, but these cover offices only and leave out rented compute. DeepSeek and Moonshot publish nothing on energy.

## Q1. DeepSeek: does the 2025 inference-system disclosure (Open Source Week Day 6) amount to a hardware or energy method? Where do requests run?

### Takeaway
Day 6 is a real hardware disclosure for the V3/R1 API. It names H800 GPUs, EP32 for prefill, EP144 for decode and throughput per node. It is not an energy method: it never mentions power, energy, PUE or location. It is also **[OLD]** (statistics from 2025-02-27/28) and predates the V4 models the API serves now. The only location statement is "People's Republic of China" in the privacy policy (country level). Grades: location 1, pue 0, hardware 1 (it would be 2 for V3/R1 in 2025, lowered because it is stale for the current models), model_size 3, per_request_energy 0, accounting 0, water_embodied 0.

### Cited Findings
- Hardware: "All DeepSeek-V3/R1 inference services are served on H800 GPUs with precision consistent with training." Prefill uses "Routed Expert EP32, MLA/Shared Expert DP32" and decode uses "Routed Expert EP144, MLA/Shared Expert DP144". Statistics window: 2025-02-27 12:00 to 2025-02-28 12:00 UTC+8. **[OLD]** — [DeepSeek open-infra-index, Day 6 "Inference System Overview"](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)
- Throughput: "Each H800 node delivers an average throughput of ~73.7k tokens/s input" in prefill and ~14.8k tokens/s output in decode, with 8 GPUs per node. Cost assumption: "the leasing cost of one H800 GPU is $2 per hour", giving a daily cost of $87,072. The page has no energy, power, data-centre or location content. **[OLD]** — [same](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)
- Location: "we directly collect, process and store your Personal Data in People's Republic of China." Last updated 2026-02-10. The policy excludes data from developers' downstream end users, and its coverage of the API platform is only partial (it mentions "paid services in our open platform"). — [DeepSeek privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)
- Model size: the DeepSeek-V4.1-Flash card says "552B backbone parameters". Its comparison table lists backbone and activated parameters: V4-Flash 284B/13B, V4-Pro 1.6T/49B, V4.1-Flash 552B/"8B / 16B". Card created 2026-09-10. — [HF deepseek-ai/DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- Caveat on the "backbone" wording: the card also says "Engram conditional memory (196B parameters, sparsely accessed…)". The "total" therefore depends on whether Engram is counted. Total and active are both given, so this is still a 3. — [same](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- The V4-Pro-0813 card points only to vLLM/SGLang recipes for "other hardware configurations" (for example GB300) and says nothing about DeepSeek's own serving hardware. Created 2026-08-13. — [HF deepseek-ai/DeepSeek-V4-Pro-0813](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- DeepSeek publishes no ESG or sustainability report. I searched and found none. DeepSeek is private and has no HKEX filing.
- Third-party estimates (they do not count toward grades): an InferenceMAX-based analysis puts DeepSeek-R1-0528 at about 15 Wh/query for decode-heavy (1k/8k) workloads at fp8 and under about 4 Wh for 8k/1k, as summarised in search results — [muxup.com, 2026Q1](https://muxup.com/2026q1/per-query-energy-consumption-of-llms). Statista cites about 23 Wh per medium-length prompt for DeepSeek V3.2 — [Statista](https://www.statista.com/statistics/1661140/ai-model-medium-length-prompt-energy-consumption/). Both are search snippets, not read in full.

### Inferences
- With throughput per node, a node count and the H800 TDP (about 700 W per GPU, public NVIDIA spec), a third party could estimate energy per token for the V3/R1 fleet as it was in February 2025. That makes it an input to a method, not a published method. No boundary, utilisation-to-power mapping or prompt-length energy is stated, so per_request_energy stays 0.
- Hardware is graded 1, not 2. The per-model statement covers V3/R1 only. The API now serves V4-generation models (cards from 2026-07 to 2026-10), and nothing published says what they run on.

### Gaps
- I found no DeepSeek statement on V4 serving hardware (H800, H20, Ascend or other), on data-centre location below country level, or on cloud provider.

## Q2. Alibaba: ESG report (PUE, renewables, Alibaba Cloud data centres) and Model Studio regions

### Takeaway
Alibaba is the strongest of the five. The FY2026 ESG report (filed 2026-06-18) gives fleet-average PUE (self-built 1.187, domestic leased 1.224), clean-electricity shares and WUE. It also reports **both location-based and market-based Scope 2** for the Group. Model Studio lets customers pick a region and deployment scope: Singapore, Virginia, Frankfurt, Tokyo, Hong Kong and Beijing. Grades: location 2, pue 1, hardware 1, model_size 3 (open-weight models; the closed Max flagship is undisclosed), per_request_energy 0, accounting 2, water_embodied 1.

### Cited Findings
- PUE: "阿里雲自建數據中心年均 PUE 從 1.190 進一步下降至 1.187" (annual average PUE of self-built DCs fell from 1.190 to 1.187). The five-year table gives self-built 1.247 → 1.187 and leased 1.269 → 1.224. "2026 財年，阿里雲國內租賃數據中心年均 PUE 降至 1.224". These are fleet averages only, with no per-site or per-region PUE. Report dated June 2026 (FY ended 2026-03-31). — [Alibaba Group FY2026 ESG Report (HKEX filing mirror)](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf); English summary: "The annual average PUE across Alibaba Cloud's self-built data centers dropped to 1.187." — [Alibaba Group: Green cloud computing](https://www.alibabagroup.com/esg-carbon-neutrality-low-carbon-cloud)
- Clean electricity: "Clean electricity accounted for 73.6% of the electricity mix at Alibaba Cloud's self-built data centers"; "The share of clean electricity was 40.8% at Alibaba Cloud's leased data centers worldwide." Group-wide: "阿里巴巴潔淨電力使用比例達 62.2%". Provincial claim: self-built DCs in "廣東省、江蘇省和四川省…已率先實現 100% 潔淨電力覆蓋" (Guangdong, Jiangsu and Sichuan at 100% clean electricity). — [Alibaba page](https://www.alibabagroup.com/esg-carbon-neutrality-low-carbon-cloud); [FY2026 ESG Report](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)
- Dual Scope 2 reporting (Group level, which includes Alibaba Cloud): FY2026 "範圍 2 排放量 — 基於市場 1,985,216; 基於位置 5,146,169" tCO2e (market-based and location-based). Location-based figures for FY2023–FY2026 are 2,940,588, 3,733,673, 3,935,579 and 5,146,169. — [FY2026 ESG Report, GHG data table](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)
- No hourly or 24/7 carbon-free-energy metric appears. Procurement is described as "年度電力交易和長期購電協議（PPA）" (annual power trading and PPAs), which is annual matching. — [same](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)
- Water: "阿里雲自建數據中心的年均 WUE 為 1.198 升 / 度" (1.198 L/kWh). Split by cooling type: air-cooled 0.205 and evaporative 1.799. Group total water use is 17,464,161 m³ (FY2026 column). There is nothing per request. — [same](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)
- Hardware (fleet only): "平頭哥自主研發的 GPU 已實現規模化量產，支持從訓練、微調到推理的端到端 AI 工作負載" (T-Head's in-house GPU is in volume production and supports training through inference). The report does not map hardware to models. — [same](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)
- Possible per-model hardware signal, not verified: the prior notes cite an Aliyun note announcing M890 supernode beta serving of Kimi K3.1 Pro in Zhongwei (Ningxia). That was a search snippet only, so it is not graded. — [Aliyun doc 3173926](https://help.aliyun.com/en/document_detail/3173926.html)
- Model Studio regions (last updated 2026-12-10): Singapore (ap-southeast-1), US Virginia (us-east-1), Germany Frankfurt (eu-central-1), Japan Tokyo (ap-northeast-1), Hong Kong (cn-hongkong) and China Beijing (cn-beijing). Scopes include Global, United States, European Union, Japan and Hong Kong. "user static data always remains in the selected region". The Global scope does not confine inference to one region. — [Alibaba Cloud Model Studio: Regions](https://www.alibabacloud.com/help/en/model-studio/regions/)
- Model size: "Number of Parameters: 35B with 3B activated, plus 20B n-gram embedding and 2B MTP" (Qwen4-35B-A3B, created 2026-12-03). The API flagship Qwen3.7-Max is closed-weight, and I found no parameter count for it. — [HF Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B); flagship named in [FY2026 ESG Report](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)
- No per-request or per-token energy for Qwen or Model Studio appears in the ESG report or on the green-cloud page. — [Alibaba page](https://www.alibabagroup.com/esg-carbon-neutrality-low-carbon-cloud)
- Assurance: the report mentions "第三方鑑證" (third-party verification) as a climate capability. I did not find a statement that PUE specifically is assured, and PUE is fleet-level anyway, so this does not affect the grade. — [same report](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)

### Inferences
- Location gets 2: the customer picks the region (for example Frankfurt with EU scope). It is not 3, because I found no per-request location field in API responses, and the Global scope can route anywhere.
- PUE gets 1. There are two fleet averages (self-built and leased) but no per-region or per-site figures, so it does not reach 2.
- Accounting gets 2 for having both location- and market-based figures. The provincial 100% clean claims are still annual.
- Model_size gets 3, with a caveat. Open-weight Qwen served on Model Studio has total and active counts, but the closed Max/Plus API models are effectively 0. If the scorecard grades the flagship API model, lower this to 0.

### Gaps
- I found no per-site PUE, no hourly CFE, no per-request water and no data-centre-to-region mapping (for example which facility serves ap-southeast-1).
- I did not read the full English version of the FY2026 report. Quotes come from the Traditional Chinese HKEX version.

## Q3. Moonshot, Z.AI, MiniMax: processing location, ESG or energy statements, IPO or HKEX disclosures

### Takeaway
- **Z.AI (Zhipu, 2513.HK).** The DPA says Singapore (country level). The FY2025 ESG report (2026-04-19) covers office electricity only: 1,124,032 kWh, with Scope 2 of 596.41 t on a location-based national grid factor. It makes no renewable claim and gives no compute energy.
- **MiniMax (HKEX-listed January 2026).** The FY2025 annual report's sustainability section (2026-04-22) gives 1,020,224 kWh and 567.36 t Scope 2. It names data centres as an energy source and claims "high PUE levels" but gives no figures. The official privacy policy could not be read.
- **Moonshot (private).** No location, ESG or energy disclosure. All three publish total and active parameter counts.

### Cited Findings
**Z.AI / Zhipu**
- "Business User Data is generally processed in Singapore." / "We generally provide the Services from Singapore". Last updated 2026-12-05. — [Z.ai privacy policy + DPA](https://docs.z.ai/legal-agreement/privacy-policy) (from the prior notes)
- ESG FY2025 (HKEX, 2026-04-19): total electricity "1,124,032" kWh; "間接溫室氣體排放量（範圍二）596.41" tCO2. Method: the "全國電力平均二氧化碳排放因子 0.5306（kgCO2 /kWh）" (national-average factor), which is location-based only. "現階段僅披露範圍二排放相關數據" (only Scope 2 is disclosed for now; Scope 3 is future work). — [Zhipu 2025 ESG Report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0419/2026041900088_c.pdf)
- Boundary: "能源消耗主要集中於日常水電耗用" (energy use is mainly daily office water and electricity), so rented compute is excluded. Water is 20,035.5 t total, office-level. — [same](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0419/2026041900088_c.pdf)
- Procurement statement, not a quantified claim: "將環保表現作爲挑選算力供應商的重要評估維度，優先採用可再生能源供電" (environmental performance is a criterion for choosing compute suppliers, preferring renewable-powered ones). — [same](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0419/2026041900088_c.pdf)
- Model size: "GLM-5 scales from 355B parameters (32B active) to 744B parameters (40B active)". The GitHub README date was not checked, and GLM-5 launched in early 2026. The GLM-5.3 HF card (2026-08-25) gives no count of its own. It points to Ascend NPU deployment for self-hosters ("For deployment on the Ascend NPU platform…"), which says nothing about Z.AI's own serving. — [zai-org/GLM-5 GitHub](https://github.com/zai-org/GLM-5); [HF zai-org/GLM-5.3](https://huggingface.co/zai-org/GLM-5.3)
- IPO context: Zhipu listed in Hong Kong on 2026-01-08. ChinaTalk's reading of the prospectus says all five of Zhipu's top suppliers in 2025 were Chinese cloud providers. — [ChinaTalk, 2026-01-19](https://www.chinatalk.media/p/zhipu-and-minimax-ipo) (third-party summary of the prospectus)

**MiniMax**
- FY2025 sustainability report (inside Annual Report 2025, HKEX, 2026-04-22): "Scope 2 GHG Emissions … 567.36" tCO2e; "Total Energy Consumption kWh 1,020,224.38"; total water 960.64 t. The Scope 2 method (location- or market-based) is not stated. — [MiniMax Annual Report 2025](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042202118.pdf)
- "The Company's main sources of energy consumption are data centres, lighting, and air conditioning electricity in office operating premises". "…we maintain high Power Usage Effectiveness ("PUE") levels." No PUE number is given. The report also says it is "actively encouraging and collaborating with data centre suppliers to advance carbon-neutral operations". — [same](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042202118.pdf)
- Asset-light model: "obtaining cloud infrastructure and computing resources through an asset-light model, avoiding holding hardware assets". An Alibaba Cloud Services Agreement was signed on 2025-12-29, and Alibaba Cloud services have been used "since 2022". — [same](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042202118.pdf)
- Target: "By 2030, Scope 1 plus Scope 2 GHG emissions per unit of operating revenue will be reduced by 55% compared to 2024." — [same](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042202118.pdf)
- Location: the official privacy policy returned no text. The prior notes recorded HTTP 503, and today WebFetch returned only the page title. A secondary site reports the API Privacy Policy (effective 2026-03-30) says data is "stored in a data center located in the United States". — [MiniMax privacy policy (unreadable)](https://platform.minimax.io/protocol/privacy-policy); [minimax-ai.chat (secondary)](https://minimax-ai.chat/?p=1051)
- Model size: "It has ~428B parameters and ~23B activated parameters" (MiniMax-M3, 2026-06-02). M3.1-Flash: "Approximately 428B total; 23B activated per token" (2026-10-17). — [HF MiniMaxAI/MiniMax-M3](https://huggingface.co/MiniMaxAI/MiniMax-M3); [HF MiniMaxAI/MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)

**Moonshot AI (Kimi)**
- The privacy policy (last updated 2026-11-25) names no location. It says only "servers located outside of your country of residence", and it excludes Open Platform API data where Moonshot is the processor. — [Kimi privacy policy](https://platform.kimi.ai/docs/agreement/userprivacy) (from the prior notes)
- Model size: Kimi K3 is "Mixture-of-Experts (MoE) … Total Parameters 2.8T … Activated Parameters 104B" (2026-06-13). The K3.1 Pro card (2026-11-02) also lists 104B activated. — [HF moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3); [HF moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
- The cards mention H20 GPUs only for **benchmark evaluation** ("averaged over three runs on H20 GPUs"), not for API serving. — [HF Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)
- Moonshot is private, with no HKEX filing or ESG report found. Third-party reporting (not graded) says K3 was **trained** on about 20,000 Nvidia chips leased from Alibaba Cloud. — [TNW, 2026-07-31](https://thenextweb.com/news/moonshot-kimi-20000-nvidia-chips-alibaba-cluster)

### Inferences
- Zhipu's and MiniMax's ESG figures, about 1 GWh each, are clearly office-scale. Compute is rented from clouds (MiniMax says so outright, and Zhipu's top suppliers are clouds), so serving energy would fall in Scope 3, which neither discloses. Their Scope 2 numbers are useless for per-request accounting.
- Zhipu's "prefer renewable-powered compute suppliers" is a procurement policy, not an annual renewable claim, so accounting stays 0. MiniMax's "high PUE levels" has no number, so pue stays 0.
- Z.AI location gets 1. Singapore is one grid zone, so the country is in effect the grid zone, which could justify a 2. I gave the lower grade because the DPA says "generally", which allows exceptions, and names no facility.
- MiniMax location gets 0, because no official text could be verified. It becomes 1 (US) if the reported API Privacy Policy wording is confirmed on minimax.io.

### Gaps
- I could not read MiniMax's official privacy text. I also did not check the Zhipu or MiniMax prospectuses themselves for compute-supplier regions. The ChinaTalk summary says MiniMax's suppliers are Chinese and Singaporean.
- I found no Moonshot ESG, energy or location document.

## Q4. Any per-request energy figures, or CAICT / China green computing labels?

### Takeaway
None of the five companies publishes a per-request energy figure or method. All the per-query numbers in circulation are third-party estimates. I found no evidence that any of the five (or their serving facilities) is named on MIIT's National Green Computing Facilities list. The list exists (60 data centres for 2025, published in January 2026), but I did not obtain the facility names.

### Cited Findings
- A search for company-disclosed per-query energy for Qwen, DeepSeek, Kimi or GLM returned only third-party work, such as Microsoft Research's median of 0.31 Wh/query for optimised frontier inference (not model-specific). — [Microsoft Research](https://microsoft.com/en-us/research/publication/energy-use-of-ai-inference-efficiency-pathways-and-test-time-compute); [Where Do the Joules Go? (arXiv 2601.22076)](https://arxiv.org/html/2601.22076) (benchmarks Qwen3-32B on B200; third-party)
- MIIT and others published the 2025 National Green Computing Facilities list in January 2026, with 60 data centres. The 2026 evaluation framework adds energy efficiency per unit of compute and carbon-use efficiency. — [10jqka, 2026-01-23](https://news.10jqka.com.cn/20260123/c674244248.shtml); [Sina, 2026 recommendation notice](https://cj.sina.com.cn/articles/view/5182171545/134e1a99902002jseu)
- CAICT reports that more than 160 data centres nationally hold 4A-or-higher green data-centre ratings, but names none here. — [Xinhua, 2026-08-22](https://www.news.cn/tech/20260822/c2ed1d77f03a421d85c064f39536fa88/c.html)
- Alibaba calls itself an early advocate of green data centres ("國內最早的綠色數據中心倡議者"), but the ESG text I searched shows no CAICT or MIIT label. — [FY2026 ESG Report](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)

### Inferences
- Even if an Alibaba facility is on the national list, that would be a facility label, not a per-model or per-request disclosure. None of the five ties API traffic to a labelled facility.

### Gaps
- I did not read the list of the 60 facilities, so I cannot rule out that Alibaba Cloud (Zhangbei, Ulanqab, Heyuan, etc.) sites are on it.

## Summary scorecard (company × criterion → grade, URL)

| Company | location | pue | hardware | model_size | per_request_energy | accounting | water_embodied |
|---|---|---|---|---|---|---|---|
| DeepSeek | **1**: PRC ([privacy, 2026-02-10](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)) | **0** | **1**: H800 for V3/R1, stale for V4 ([Day 6, 2025-03, OLD](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)) | **3**: V4-Pro 1.6T/49B, V4.1-Flash 552B/8–16B ([HF, 2026-09-10](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)) | **0**: throughput only, no energy ([Day 6](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)) | **0** | **0** |
| Moonshot (Kimi) | **0**: no location named ([policy, 2026-11-25](https://platform.kimi.ai/docs/agreement/userprivacy)) | **0** | **0**: H20 only for evals | **3**: K3 2.8T/104B ([HF, 2026-06-13](https://huggingface.co/moonshotai/Kimi-K3)) | **0** | **0** | **0** |
| Z.AI (Zhipu) | **1**: Singapore, "generally" ([DPA, 2026-12-05](https://docs.z.ai/legal-agreement/privacy-policy)) | **0** | **0** | **3**: GLM-5 744B/40B ([GitHub](https://github.com/zai-org/GLM-5)) | **0** | **0**: office-only location-based Scope 2, no renewable claim ([ESG, 2026-04-19](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0419/2026041900088_c.pdf)) | **0**: office water only ([same](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0419/2026041900088_c.pdf)) |
| MiniMax | **0**: official policy unreadable; US per secondary source ([policy](https://platform.minimax.io/protocol/privacy-policy)) | **0**: "high PUE levels", no number ([AR 2025, 2026-04-22](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042202118.pdf)) | **0** | **3**: M3 ~428B/~23B ([HF, 2026-06-02](https://huggingface.co/MiniMaxAI/MiniMax-M3)) | **0** | **0**: Scope 2 567 t, method unstated, no renewable claim ([AR 2025](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042202118.pdf)) | **0**: office water only |
| Alibaba (Qwen / Model Studio) | **2**: selectable regions and scopes ([Regions, 2026-12-10](https://www.alibabacloud.com/help/en/model-studio/regions/)) | **1**: fleet 1.187 self-built / 1.224 leased ([ESG FY2026, 2026-06-18](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)) | **1**: in-house T-Head GPU, fleet-level ([same](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)) | **3\***: Qwen4-35B-A3B 35B/3B ([HF, 2026-12-03](https://huggingface.co/Qwen/Qwen4-35B-A3B)); \*closed Max flagship undisclosed (0) | **0** | **2**: Scope 2 market 1,985,216 t and location 5,146,169 t ([ESG FY2026](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)) | **1**: fleet WUE 1.198 L/kWh, group water 17.46 Mm³ ([same](https://pdf.dfcfw.com/pdf/H2_AN202606181823669640_1.pdf)) |

### Takeaway
Totals out of 21: Alibaba 10, DeepSeek 5, Z.AI 4, Moonshot 3, MiniMax 3. Model-size disclosure, which comes from open-weight cards, is the only criterion where all five score well. On energy, only Alibaba scores above zero.

### Cited Findings
- See the per-question sections above. Every cell links to its source.

### Inferences
- Borderline cells where I gave the lower grade:
  - DeepSeek hardware: 2 → 1, because the disclosure is stale.
  - Z.AI location: 2 → 1, because of "generally".
  - MiniMax location: 1 → 0, because the official policy is unverifiable.
  - Alibaba model_size: the 3 depends on grading the open-weight models rather than the closed flagship.

### Gaps
- The MiniMax official privacy text, Alibaba per-site PUE or facility-to-region mapping, any DeepSeek V4 serving-hardware statement, and the MIIT green-facility list contents all remain unverified.
