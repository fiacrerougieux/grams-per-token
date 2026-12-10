# Other custom AI inference silicon: Maia, MTIA, OpenAI–Broadcom, Huawei Ascend, Cambricon, Alibaba T-Head (as of 10 Dec 2026)

Scope note: Groq, Cerebras, SambaNova, Tenstorrent and Google TPU are covered elsewhere. Labels used below: **[official]** = vendor or company publication; **[paper]** = peer-reviewed or arXiv paper by the vendor or users; **[3rd-party est.]** = analyst or database estimate; **[press]** = news report, often citing anonymous sources. Derived numbers are marked **[derived]** and are my own arithmetic, not from any source.

## Microsoft Maia 100 / 200 / 300: specs, power, and deployment for Azure OpenAI / Copilot

### Takeaway
Maia 200 (announced 26 Jan 2026) is a 750 W, TSMC 3 nm inference chip with 216 GB HBM3e. Microsoft says it serves GPT-5.2, Microsoft Foundry and M365 Copilot from US Central (Iowa), with US West 3 (Arizona) next. Microsoft has published no energy-per-token figure, rack power or fleet size for Maia 200. Maia 300 was announced around Oct 2026: a 167 kW, 96-accelerator rack that Microsoft claims gives more than 2.5x the performance per watt of Maia 200. Maia 100 was mostly an internal first generation, provisioned at 500 W.

### Cited Findings
**Maia 100 (Hot Chips, Aug 2024)**
- [official] TSMC N5 with CoWoS-S, die about 820 mm², 64 GB HBM2E at 1.8 TB/s, roughly 500 MB of L1/L2 SRAM, and 12x400GbE backend (600 GB/s). Design TDP is 700 W; provisioned TDP is 500 W. — [Hot Chips 2024 slides, Microsoft (Xu & Ramakrishnan)](https://www.hc2024.hotchips.org/assets/program/conference/day2/81_HC2024.Microsoft.Xu.Ramakrishnan.final.v2.pdf); [ServeTheHome](https://servethehome.com/microsoft-maia-100-ai-accelerator-for-azure)
- [press/3rd-party] ServeTheHome reports that Microsoft runs each accelerator at 500 W in production for inference. — [ServeTheHome](https://servethehome.com/microsoft-maia-100-ai-accelerator-for-azure)

**Maia 200 (announced 26 Jan 2026)**
- [official] TSMC 3 nm, more than 140 billion transistors, >10 PFLOPS FP4, >5 PFLOPS FP8, 216 GB HBM3e at 7 TB/s, 272 MB on-die SRAM, **750 W SoC TDP envelope**. Scale-up bandwidth is 2.8 TB/s bidirectional per accelerator. Each tray holds 4 accelerators on direct links, and clusters reach up to 6,144 accelerators. Cooling uses a second-generation closed-loop liquid-cooling Heat Exchanger Unit. — [Microsoft blog, 26 Jan 2026](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/)
- [official] Microsoft claims "30% better performance per dollar than the latest generation hardware in our fleet". It mentions per-watt improvements but gives no number. — [Microsoft blog](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/)
- [official] Maia 200 "will serve multiple models, including the latest GPT-5.2 models from OpenAI", plus Microsoft Foundry, Microsoft 365 Copilot, and the Microsoft Superintelligence team (synthetic data and RL). It is deployed in **US Central (near Des Moines, Iowa)**, with **US West 3 (near Phoenix, Arizona)** next. — [Microsoft blog](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/)
- [press] Heise gives power as "under 900 W", which conflicts with Microsoft's stated 750 W SoC TDP. The 900 W figure may include board or module power. — [heise](https://heise.de/-11152641)
- [official] There is a deeper architecture write-up on the Azure Infrastructure blog. — [Microsoft Tech Community](https://techcommunity.microsoft.com/blog/azureinfrastructureblog/deep-dive-into-the-maia-200-architecture/4489312)

**Maia 300 (blog dated 12 Oct; it references Ignite 2026 as "next month", so the year is 2026)**
- [official] Compute die on TSMC N2P. 8 HBM4 stacks give 288 GB at 18 TB/s. A rack holds **96 accelerators (24 trays of 4) in a 167 kW rack**, and liquid cooling removes more than 80% of the heat. Up to 128 racks form a 12,288-accelerator superpod. — [Azure blog, Maia 300 deep dive](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/)
- [official] Claims against Maia 200: up to 7x rack-scale token throughput, **more than 2.5x performance per watt**, about 2x HBM bandwidth per watt, and 36% more system FLOPs. No deployment date is given. — [Azure blog](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/)
- [press] StorageReview reports a Maia 300 TDP of **950 W**. The Azure blog text I fetched did not state a TDP. — [StorageReview](https://www.storagereview.com/news/microsoft-maia-300-hbm4-n2p-chiplet-96-accelerator-rack)

### Inferences
- [derived] Maia 300 all-in rack power per accelerator is 167 kW / 96 = **about 1.74 kW per accelerator**. Against the reported 950 W TDP, that implies a rack overhead multiplier of about 1.8x (host CPUs, NICs, switches, cooling pumps). That ratio could serve as a proxy for Maia 200 rack overhead (750 W x about 1.8 = about 1.35 kW per accelerator all-in), but this is unverified.
- For the estimator, Maia 200 is plausibly part of the serving fleet for Azure OpenAI GPT-5.2 and Copilot in two US regions. Microsoft calls the infrastructure "heterogeneous", so the share of tokens served on Maia versus NVIDIA cannot be determined. Assuming NVIDIA-class J/token for Azure is defensible. Microsoft's FP4-class efficiency claims suggest Maia 200 is not worse per token, but there is no evidence either way.

### Gaps
- Microsoft has published no tokens/s, J/token or perf/W figure for Maia 200, and no Maia 200 rack power or fleet size.
- I found no December 2026 update on how many regions run Maia 200, or what share of Azure OpenAI traffic it serves.
- I found no embodied-carbon data for any Maia generation.

## Meta MTIA (v2 / 2i, 300 / 400 / 450 / 500): inference role, specs, power, external serving

### Takeaway
Meta says "hundreds of thousands" of MTIA chips are in production. Historically they ran mainly ranking and recommendation, though MTIA 2i was tested on Llama. GenAI-inference-first parts (MTIA 450 and 500) are not due for mass deployment until 2027, so MTIA is very unlikely to be serving Llama-API tokens at meaningful scale in 2026. Module TDPs are reported at 800–1,700 W for MTIA 300–500. There is no external API serving on MTIA.

### Cited Findings
- [official] Meta's March 2026 roadmap blog says "hundreds of thousands of MTIA chips in production" across the family. It lists:
  - MTIA 300: in production for R&R training.
  - MTIA 400: lab testing done, "on the path to deploying", R&R plus GenAI, 72-device scale-up.
  - MTIA 450: "mass deployment in early 2027", GenAI inference first, 2x the HBM bandwidth of MTIA 400.
  - MTIA 500: mass deployment in 2027, GenAI inference.
  - MTIA 300→500 overall: HBM bandwidth 4.5x, FLOPS 25x (MX8 vs MX4).
  - The blog gives no TDP or perf/W numbers; MTIA 200 (2i) was tested with Llama.
  — [Meta AI blog](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/); [Meta newsroom, Mar 2026](https://about.fb.com/news/2026/03/expanding-metas-custom-silicon-to-power-our-ai-workloads/)
- [press, reproducing Meta specs] **Module TDP: MTIA 300 = 800 W, MTIA 400 = 1,200 W, MTIA 450 = 1,400 W, MTIA 500 = 1,700 W.** MTIA 450 has 288 GB HBM at 18.4 TB/s and 21 PFLOPS MX4. MTIA 500 has 384–512 GB HBM at 27.6 TB/s and 30 PFLOPS MX4. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/meta-reveals-four-new-mtia-chips-built-for-ai-inference); [HPCwire, 11 Mar 2026](https://www.hpcwire.com/2026-03-11/meta-packs-gobs-of-hbm-into-homegrown-ai-accelerators/); [TechRadar](https://www.techradar.com/pro/no-nvidia-no-amd-no-intel-no-arm-meta-plans-inference-led-risc-y-future-without-friends-as-1700w-superchip-emerges-with-30-pflops-performance-and-half-terabyte-yes-512gb-hbm). I could not fetch these spec tables myself (403 or truncated page); the figures come from search-result summaries of those articles.
- [official] An earlier MTIA v2 generation (2024) was described as targeting ranking and recommendation inference. — [Meta blog, next-gen MTIA](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/)

### Inferences
- For a grams-per-token estimator, MTIA is relevant only to Meta's first-party Meta AI assistant, and probably not before 2027. The Llama API and third-party Llama hosts run on GPUs or other vendors' hardware. Do not model MTIA for 2026 API traffic.
- [derived] MTIA 500 at 1,700 W and 30 PFLOPS MX4 gives about 17.6 TFLOPS/W at MX4. That is in the same range as Maia 200 (10 PFLOPS FP4 / 750 W ≈ 13.3 TFLOPS/W). Both are peak-spec ratios, not measured efficiency.

### Gaps
- There is no official TDP for MTIA 2i or 300 in Meta's own blog text, no rack power, no tokens/s, and no J/token.
- I found no evidence of any external or API serving on MTIA, and no embodied-carbon data.

## OpenAI–Broadcom in-house chip ("Jalapeño"): status and deployment

### Takeaway
OpenAI and Broadcom announced a 10 GW co-development deal in Oct 2025. The first chip, "Jalapeño" (an inference "Intelligence Processor"), was revealed on 24 Jun 2026 with a first sample delivered that day. As of Dec 2026, only "small prototype" deployment is planned for late 2026, with a ramp in 2027 and full-scale production in H1 2028. No specs or power figures are public. Treat it as **not serving production tokens in 2026**.

### Cited Findings
- [official] Oct 2025: a multi-year deal to deploy 10 GW of OpenAI-designed accelerators and Broadcom Ethernet rack systems. Racks are targeted to start in H2 2026 and complete by end-2029. — [Tom's Hardware](https://www.tomshardware.com/openai-broadcom-to-co-develop-10gw-of-custom-ai-chips); [SiliconANGLE](https://siliconangle.com/2025/10/13/openai-partners-broadcom-deploy-10-gigawatts-ai-hardware/)
- [press, quoting company] 24 Jun 2026: OpenAI unveiled "Jalapeño", its first chip. It is intended for inference (serving ChatGPT and other apps), and OpenAI says it designed the chip end to end in about 9 months. A physical sample was delivered on 24 Jun 2026, and initial deployment is targeted for end-2026. Broadcom CEO Hock Tan described "small prototype development" in late 2026, a ramp in 2027, and full-scale production in H1 2028. No process, HBM, power or FLOPS figures were disclosed. — [CNBC, 24 Jun 2026](https://www.cnbc.com/2026/06/24/openai-and-broadcom-reveal-jalapeno-first-ai-chip-in-partnership.html)
- [press] The Information (via Tom's Hardware) reported that the project "hit snags", with an internal Q2 2026 rollout target slipping to Q3 at the earliest. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/open-ai-building-its-own-chip-still-dependent-on-nvidia)
- [press, low confidence] A 27 Nov 2026 article says production is expected to begin "next year" (2027). — [technicalways.com](https://www.technicalways.com/tech/openai-first-ai-chip-broadcom-2026/)
- I found no source using the codename "Titan".

### Inferences
- For 2026 OpenAI API traffic, Jalapeño's share is approximately zero. OpenAI serving runs on NVIDIA (Azure, Oracle, CoreWeave and others), on Maia 200 for some GPT-5.2 traffic via Azure, and potentially on Cerebras, AMD or Trainium under other deals.

### Gaps
- There are no specs, TDP, rack power or embodied data for Jalapeño, and no confirmation of any production rack running as of 10 Dec 2026.

## Huawei Ascend 910B / 910C / 950 and CloudMatrix 384: power, efficiency vs NVIDIA, and who serves on Ascend

### Takeaway
SemiAnalysis estimates CloudMatrix 384 (384 x Ascend 910C) at about 559 kW all-in, 4.1x a GB200 NVL72 (about 145 kW), with about 2.3–2.6x worse FLOP/W. Huawei's own paper reports DeepSeek-R1 on CM384 at 1,943 decode tokens/s per NPU (TPOT < 50 ms). Combining the two gives roughly 0.75 J per decode token at full-system power ([derived]). DeepSeek, Zhipu/Z.ai and MiniMax have all adapted inference to Ascend. DeepSeek V4 (Apr 2026) is explicitly served on Ascend, but capacity was constrained until 950PR supernodes shipped in H2 2026.

### Cited Findings
**Ascend 910B / 910C chip specs**
- [3rd-party est.] Ascend 910B: 400 W TDP, 64 GB HBM2e, 1.6 TB/s, about 400 TFLOPS FP16. Ascend 910C: **600 W TDP**, 128 GB HBM2e, 3.2 TB/s, about 800 TFLOPS FP16 dense. Flopper notes the 910B figures come from Huawei marketing, not a datasheet. — [Flopper 910B vs 910C](https://flopper.io/compare/huawei-ascend-910b-vs-huawei-ascend-910c); [The Register](https://www.theregister.com/2025/07/29/huawei_rackscale_boogeyman/) (8 HBM stacks, 128 GB)
- Conflict: AwesomeAgents lists the 910C at 96 GB HBM2e and 600 W. — [AwesomeAgents](https://awesomeagents.ai/hardware/huawei-ascend-910c/)
- [3rd-party est.] SemiAnalysis says the 910B and 910C examined used **TSMC 7 nm dies** (bought via Sophgo, about 2.9 million dies in 2024–25), not mainly SMIC. HBM is largely stockpiled Samsung HBM2E (about 13 million stacks). — [SemiAnalysis](https://newsletter.semianalysis.com/p/huawei-ai-cloudmatrix-384-chinas-answer-to-nvidia-gb200-nvl72)

**CloudMatrix 384 power and efficiency**
- [3rd-party est.] CM384 has 384 x 910C across 16 racks (12 compute racks of 32 NPUs plus 4 scale-up switch racks) and 6,912 x 400G LPO optical transceivers. It delivers 300 PFLOPS dense BF16, about 1.7x a GB200 NVL72 (the article also says "almost double"). Against the NVL72 it has 3.6x the HBM capacity, 2.1x the memory bandwidth and **4.1x the total power**. Power per FLOP is 2.5x worse (the headline says 2.6x lower FLOP/W), power per TB/s is 1.9x worse, and power per TB of HBM is 1.2x worse. — [SemiAnalysis, Apr 2025](https://newsletter.semianalysis.com/p/huawei-ai-cloudmatrix-384-chinas-answer-to-nvidia-gb200-nvl72)
- [press citing SemiAnalysis] **About 559 kW all-in system power (incl. networking and storage) vs 145 kW for GB200 NVL72**, and NVIDIA "2.3x higher power efficiency". — [Tom's Hardware](https://tomshardware.com/tech-industry/artificial-intelligence/huaweis-new-ai-cloudmatrix-cluster-beats-nvidias-gb200-by-brute-force-uses-4x-the-power)
- Attribution conflict: The Register says Huawei's official power ratings are hard to pin down and cites SemiAnalysis at "~600 kW all in". SiliconANGLE attributes 559 kW to Huawei. — [The Register](https://www.theregister.com/2025/07/29/huawei_rackscale_boogeyman/); [SiliconANGLE](https://siliconangle.com/2025/07/27/huawei-launches-cloudmatrix-384-server-alternative-nvidias-ai-infrastructure-stack/)
- [official] Huawei lists the Atlas 900 A3 SuperPoD (the CM384 product) at up to 384 x 910C and up to 300 PFLOPS, released Mar 2025, with no power figure. — [Huawei Connect 2025 keynote](https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech)

**Measured serving throughput on CM384 (DeepSeek-R1)**
- [paper, Huawei/Huawei Cloud] CloudMatrix-Infer serves DeepSeek-R1 with INT8 quantization and EP320 expert parallelism. Results:
  - Prefill: **6,688 tokens/s per NPU**.
  - Decode: **1,943 tokens/s per NPU at TPOT < 50 ms**.
  - Decode under a 15 ms TPOT limit: **538 tokens/s per NPU**.
  - The v3 abstract restates these as 4.45 tokens/s/TFLOPS (prefill) and 1.29 tokens/s/TFLOPS (decode).
  - v1 is dated 15 Jun 2025 and v3 is dated 19 Jun 2025.
  — [arXiv 2506.12708](https://arxiv.org/abs/2506.12708v3)
- [paper, Huawei Cloud] xDeepServe reports **2,400 tokens/s per Ascend 910C chip** in peak decode at about 50 ms TPOT. — [arXiv 2508.02520](https://arxiv.org/html/2508.02520v6)

**Ascend 950 / 960 / 970 roadmap (Huawei Connect, Sep 2025)**
- [official] Roadmap:
  - Ascend 950PR (prefill/recommendation, in-house HiBL 1.0 HBM): 1 PFLOPS FP8, 2 PFLOPS FP4, 2 TB/s interconnect, **Q1 2026**.
  - Ascend 950DT (decode/training): 144 GB HiZQ 2.0 HBM at 4 TB/s, **Q4 2026**.
  - Ascend 960: 2/4 PFLOPS FP8/FP4, Q4 2027.
  - Ascend 970: 4/8 PFLOPS, Q4 2028.
  - Atlas 950 SuperPoD: 8,192 x 950DT in 160 cabinets (128 compute plus 32 comms) on 1,000 m², 8 EFLOPS FP8 / 16 EFLOPS FP4, 1,152 TB memory, Q4 2026. Huawei claims 19.6 million inference tokens/s.
  - **The keynote gives no power figures for any chip or SuperPoD.**
  — [Huawei keynote](https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech)
- [press] At WAIC (Jul 2026), Huawei showed a real Atlas 950 SuperPoD with 1,024 accelerator cards, well below the maximum configuration. Adoption reportedly "does not seem to be proceeding rapidly". — [Tom's Hardware roadmap](https://www.tomshardware.com/tech-industry/artificial-intelligence/huawei-details-ai-accelerator-roadmap-pulls-in-next-generation-ascend-npus-by-quarters-fp4-performance-of-the-ascend-960pr-doubles-expectations); [TrendForce, Mar 2026](https://www.trendforce.com/news/2026/03/02/news-huawei-to-showcase-atlas-950-superpod-overseas-for-first-time-challenges-nvidia-on-cluster-scale/)

**Which Chinese providers serve on Ascend or other domestic chips**
- [press/official] DeepSeek V3.2-Exp (Sep 2025) shipped with day-zero Ascend/CANN inference support, published by Huawei's CANN team. Cambricon and Hygon also added day-zero support. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/deepseek-new-model-supports-huawei-cann)
- [press, quoting DeepSeek/Huawei] DeepSeek V4 (Apr 2026, 1.6T params) "completed inference adaptation on Huawei's Ascend platform". Huawei says the full Ascend SuperNode line is "fully adapted" for V4 inference, with **Ascend 950PR as the primary inference chip**. DeepSeek warned V4 would have throughput limits until 950PR supernodes ship at scale in H2 2026. Reuters, via SCMP, reported about 750,000 950PR units planned for 2026, with mass production starting in April. — [SCMP](https://www.scmp.com/tech/big-tech/article/3351349/huawei-deepseek-strengthen-chinas-ai-self-reliance-collaboration-v4-model); [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/deepseek-launches-1-6-trillion-parameter-v4-on-huawei-chips-as-us-escalates-ai-theft-accusations); [The Register](https://www.theregister.com/2026/04/24/deepseek_v4?td=rt-3a)
- [press] Whether V4 was trained on Ascend is contested. Huawei chips were reportedly used for V4-Pro post-training on a cluster of 1,000 or more chips. The Register notes an earlier Ascend training attempt was derailed, and that the V4 paper mentions Ascend only in passing. — [SCMP](https://www.scmp.com/tech/article/3356117/huawei-chips-refine-deepseek-model-major-leap-chinas-ai-self-reliance); [The Register](https://www.theregister.com/2026/04/24/deepseek_v4?td=rt-3a)
- [press] DeepSeek open-sourced its DeepInfer inference code for Ascend. SCMP names the model "V4.1 Flash", which I could not verify. — [SCMP](https://scmp.com/tech/tech-trends/article/3376558/deepseek-open-sources-code-run-ai-models-huawei-chips-amid-us-nvidia-scrutiny)
- [press] Zhipu/Z.ai adapted GLM models to Ascend (2025) and trained GLM-Image entirely on Ascend Atlas 800T A2. A Bloomberg report says Z.ai switched on part of a 1 GW data centre built entirely on Chinese chips. — [SCMP](https://www.scmp.com/tech/big-tech/article/3321314/unicorn-zai-adapts-models-huawei-chips-drive-broaden-chinas-ai-ecosystem); [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/z-ai-powers-up-1gw-ai-data-center-built-entirely-on-chinese-chips); [InfoWorld](https://www.infoworld.com/article/4116787/chinese-ai-firm-trains-state-of-the-art-model-entirely-on-huawei-chips.html)
- [press, unverified primary] MiniMax M4 is reported as optimized for inference on Ascend 950DT and Alibaba Zhenwu M890. Its technical report reportedly gives **1,589 tokens/s per chip on Ascend 950DT at 100 tokens/s per user**. I saw this only in a search summary of SCMP or Global Times (Dec 2026) and did not read the primary text. — [Global Times](https://globaltimes.cn/page/202612/1375619.shtml); [SCMP](https://scmp.com/tech/tech-trends/article/3364700/chinese-ai-chips-fall-short-coding-forcing-firms-stretch-scarce-nvidia-supply)
- [press] Moonshot's Kimi K3 has shown inference on domestic chips, and Moonshot paused new subscriptions for lack of compute. An SCMP analyst argues domestic chips can handle only lower tiers of inference; high-end tasks such as coding still lean on scarce NVIDIA supply. — [SCMP](https://scmp.com/tech/tech-trends/article/3364700/chinese-ai-chips-fall-short-coding-forcing-firms-stretch-scarce-nvidia-supply)
- [3rd-party] Hugging Face's overview of the shifting compute landscape notes Moore Threads day-zero support for DeepSeek, MiniMax, Moonshot and Qwen models. — [Hugging Face blog](https://huggingface.co/blog/huggingface/shifting-compute-landscape)
- I found no source confirming SiliconFlow's specific hardware for its DeepSeek API. The CloudMatrix-Infer arXiv abstract page did not list SiliconFlow.

### Inferences
- [derived] **Energy per token on CM384 for DeepSeek-R1, decode at TPOT < 50 ms:** 559 kW / 384 NPUs ≈ 1.46 kW per NPU all-in. At 1,943 tok/s per NPU that is **≈ 0.75 J/output token**, or about 0.21 Wh per 1,000 tokens, before PUE.
  - At the 15 ms TPOT operating point (538 tok/s): ≈ 2.7 J/token.
  - Prefill (6,688 tok/s): ≈ 0.22 J/input token.
  - Using chip TDP only (600 W): ≈ 0.31 J/token decode.
  - Caveats: these assume nameplate power at peak benchmark throughput, INT8, and large-batch EP320 serving in a vendor-optimised lab setting. Real fleet utilisation would raise J/token, perhaps by 2–5x. That multiplier is a judgement, not sourced.
- [derived] The xDeepServe figure of 2,400 tok/s per 910C gives ≈ 0.61 J/token with the same 1.46 kW all-in assumption.
- For DeepSeek's first-party API in 2026, a reasonable modelling assumption is a mixed fleet: NVIDIA H800/H20-class plus growing Ascend 910C/950PR. Per FLOP, Ascend would be about 2.3–2.6x more energy-intensive than GB200 at system level (SemiAnalysis), though the comparison against the H800/H20 actually in use in China is closer. No disclosure states the split.
- Ascend 950 has no published power. Ascend chips also run on grids in China (high carbon intensity), which likely matters more than chip efficiency for grams per token.

### Gaps
- There is no official Huawei TDP for 910C, 950PR or 950DT, and no official CM384 or Atlas 950 power. The 559 kW figure is a SemiAnalysis estimate whose attribution is muddled in the press.
- There is no measured wall-power J/token for any Ascend system.
- DeepSeek, Qwen, Moonshot, Zhipu and MiniMax publish no fleet split between NVIDIA and domestic chips for API serving.
- I could not verify the MiniMax M4 figure of 1,589 tok/s per chip on 950DT against its primary source.

## Cambricon, Alibaba T-Head (PPU / Zhenwu) and other Chinese accelerators

### Takeaway
Alibaba's T-Head Zhenwu line includes the 810E PPU (96 GB HBM2e, **400 W board power**, Jan 2026), the M890 (144 GB HBM, 2026) and the V900 (216 GB, Q1 2027). T-Head reportedly shipped more than 560k chips by May 2026, so these chips plausibly serve part of Alibaba Cloud / Qwen inference, but Alibaba discloses no split. Cambricon's Siyuan 590/690 has no reliable power figure. ByteDance is its largest customer, and DeepSeek-on-Cambricon serving is unverified beyond day-zero software support.

### Cited Findings
- [press, on-screen specs] Zhenwu 810E (PPU): 96 GB HBM2e, 700 GB/s chip-to-chip, PCIe, **400 W board power**. It reportedly uses domestic 7 nm and 2.5D packaging, and is said to match the NVIDIA H20 (state-media demo). — [SCMP](https://www.scmp.com/tech/big-tech/article/3341703/alibabas-t-head-unit-unveils-details-ai-chip-designed-rival-nvidias-gpus); [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/alibaba-ai-chip-goes-head-to-head-with-nvidia-h20); [TrendForce, 29 Jan 2026](https://www.trendforce.com/news/2026/01/29/news-alibaba-t-head-unveils-new-ai-chip-said-to-match-nvidia-h20-as-ipo-speculation-builds/)
- [press] Zhenwu M890 (May 2026): 144 GB HBM (reported variously as HBM3 or HBM3E 12-Hi x4 citing SemiAnalysis), up to 800 GB/s interconnect, about 3x the 810E. It was unveiled alongside Qwen3.7-Max. No power figure was given. — [TrendForce, 21 May 2026](https://www.trendforce.com/news/2026/05/21/news-alibaba-t-head-unveils-zhenwu-m890-with-3x-performance-vs-prior-gen-new-ai-chips-planned-for-3q273q28/); [wccftech](https://wccftech.com/alibaba-targets-nvidia-hopper-with-zhenwu-m890-ai-chip-claiming-3x-h20-performance/)
- [press] Zhenwu V900: 216 GB, Q1 2027, clusters of up to 500,000 chips. No FLOPS, node or power figures. A TechRadar estimate of about 700 W per card is speculative. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/alibaba-unveils-zhenwu-v900-ai-accelerator-claims-its-the-most-powerful-ai-chip-in-china-accelerator-supports-500-000-chip-supercluster-with-a-10t-parameter-qwen-model-on-the-roadmap); [TechRadar](https://techradar.com/pro/alibaba-wants-to-expand-data-center-capacity-past-20-gw-by-2032-says-its-new-v900-ai-chip-can-scale-to-500-000-card-clusters-but-will-chinas-most-powerful-ai-chip-be-enough-to-displace-nvidia-gpus)
- [press] T-Head had shipped more than 560,000 Zhenwu chips to over 400 external customers by May 2026. Reuters reported China Unicom deploying 16,384 PPU cards. — [TrendForce](https://www.trendforce.com/news/2026/05/21/news-alibaba-t-head-unveils-zhenwu-m890-with-3x-performance-vs-prior-gen-new-ai-chips-planned-for-3q273q28/); [Jon Peddie Research](https://www.jonpeddie.com/news/alibaba-builds-its-own-ai-stack/)
- [press] Cambricon targets about 500,000 accelerators in 2026, of which up to 300,000 are Siyuan 590/690 (Bloomberg). Yields are reportedly about 20%. ByteDance is its largest customer, reportedly pre-ordering about 200,000 Siyuan 590 (Caixin). The 690 was still in testing in late 2025, with mass production possibly slipping into H2 2026. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/cambricon-targets-500000-ai-chips-in-2026-as-china-accelerates-domestic-hardware-push); [Tom's Hardware Q1 revenue](https://www.tomshardware.com/tech-industry/cambricons-q1-revenue-hits-423-million-as-chinas-domestic-ai-chip-market-accelerates); [TrendForce, 15 Dec 2025](https://www.trendforce.com/news/2025/12/15/insights-cambricon-remains-chinas-top-ai-chip-startup-rumored-2026-triple-output-faces-smic-limits/); [Bloomberg](https://www.bloomberg.com/news/articles/2025-12-04/cambricon-aims-to-triple-chip-output-to-replace-nvidia-in-china)
- [3rd-party, low reliability] Siyuan 590: 192 GB HBM2e, about 2.4 TB/s, about 780 TFLOPS FP8 (estimate), no power figure. The same source claims DeepSeek wrote V4 inference kernels for Cambricon, which is unverified. — [AwesomeAgents](https://awesomeagents.ai/hardware/cambricon-mlu590/)
- [press] TechRadar describes the Siyuan 590 as roughly A100-class on domestic 7 nm, with the 690 targeting H100-class. — [TechRadar](https://www.techradar.com/pro/could-cambricon-create-a-deepseek-moment-in-ai-hardware-the-rise-of-chinas-answer-to-nvidia-has-been-nothing-short-of-meteoric-but-is-it-too-good-to-be-true)

### Inferences
- [derived] The 810E at 400 W, if truly H20-class (H20 TDP is 400 W per NVIDIA), would be roughly energy-parity with H20 per token. This rests on unverified state-media benchmark parity.
- For Qwen first-party API (Alibaba Cloud Model Studio), a mixed NVIDIA (H20/H800) plus Zhenwu fleet is plausible but undisclosed. For ByteDance Doubao, Cambricon is likely part of the fleet.

### Gaps
- There is no official TDP for M890, V900 or Cambricon Siyuan 590/690, and no J/token data for any of these chips.
- I did not research other Chinese accelerators (Hygon DCU, Moore Threads, MetaX, Biren, Kunlunxin) in depth. Kunlunxin (Baidu) in particular is likely relevant to Baidu ERNIE serving.

## Embodied-carbon / LCA data for any of these chips

### Takeaway
I found **no published embodied-carbon or LCA data** for Maia, MTIA, the OpenAI/Broadcom chip, Ascend, Cambricon or T-Head. The only accelerator-specific cradle-to-grave LCA remains Google's TPU study (covered elsewhere). Proxies have to be built from die area, process node, HBM stack count and fab grid.

### Cited Findings
- [paper, Google] Google's TPU LCA is described as "the first publication of manufacturing emissions of an AI accelerator". Life-cycle embodied emissions over 6 years range from 386 to 1,101 kgCO2e per TPU across five generations, of which manufacturing plus transport is 208–585 kgCO2e. — [arXiv 2502.01671](https://arxiv.org/abs/2502.01671)
- [3rd-party] SemiAnalysis inputs useful for building proxies:
  - Ascend 910B/910C use TSMC 7 nm dies.
  - The 910C is a dual-die package with 8 HBM2E stacks (The Register).
  - CM384 adds 6,912 optical transceivers plus 4 switch racks of networking. This is an embodied-carbon overhead of the CM384 architecture that NVL72's copper backplane largely avoids.
  — [SemiAnalysis](https://newsletter.semianalysis.com/p/huawei-ai-cloudmatrix-384-chinas-answer-to-nvidia-gb200-nvl72); [The Register](https://www.theregister.com/2025/07/29/huawei_rackscale_boogeyman/)
- [official] Proxy inputs for Microsoft parts: Maia 100 die is about 820 mm² on N5 with 4 HBM2E stacks ([Hot Chips 2024](https://www.hc2024.hotchips.org/assets/program/conference/day2/81_HC2024.Microsoft.Xu.Ramakrishnan.final.v2.pdf)). Maia 200 is on TSMC 3 nm with 216 GB HBM3e ([Microsoft](https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/)). Maia 300 is on N2P with 8 HBM4 stacks ([Azure](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/)).

### Inferences
- A defensible approach is to reuse a TPU- or GPU-class embodied figure (several hundred to about 1,100 kgCO2e per accelerator over 6 years, per Google's LCA), scaled by HBM stack count and die area.
- For Ascend CM384, embodied carbon per token is likely higher than for NVL72-class systems, for three reasons: about 2x the chips per unit of compute, the large optical-transceiver count, and possibly shorter useful life. This is a qualitative inference, not quantified.

### Gaps
- No vendor in this group has published a product carbon footprint or LCA. Microsoft's and Meta's sustainability reports, which I did not check in depth here, may contain aggregate Scope 3 hardware figures but nothing chip-specific.
