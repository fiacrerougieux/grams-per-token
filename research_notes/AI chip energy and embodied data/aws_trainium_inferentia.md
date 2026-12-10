# AWS custom AI chips (Inferentia2, Trainium2, Trainium3, Trainium3SR, Trainium4) for LLM inference energy, embodied carbon and deployment

Research date: 10 December 2026. Labels: **[AWS spec]** for official AWS or Neuron documentation, **[vendor claim]** for AWS or Amazon marketing or performance claims, **[analyst est.]** for SemiAnalysis or other third-party estimates, **[press]** for secondary press, **[derived]** for my own arithmetic.

## Chip specs: HBM, bandwidth, compute, power, chips per server, rack power, cooling

### Takeaway
AWS publishes compute, HBM and bandwidth figures for every chip, but no chip TDP or rack power for any Trainium or Inferentia part. Power figures come from analyst estimates. Trainium2 is roughly 500 W per chip and about 750 W per chip all-in at rack level (SemiAnalysis: 24 kW per 32-chip rack). For Trainium3, the only public power number is SemiAnalysis InferenceX's modelling assumption of 1.2 kW all-in per chip.

### Cited Findings
**Inferentia2 (Inf2, 2023)**
- [AWS spec] Per chip: 2 NeuronCore-v2, 190 TFLOPS FP16/BF16/cFP8/TF32, 380 INT8 TOPS, 47.5 FP32 TFLOPS, 32 GiB HBM at 820 GiB/s, NeuronLink-v2. Up to 12 chips per Inf2 instance. No power figure. — [Neuron docs: Inferentia2](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/inferentia2.html)

**Trainium2 (Trn2, GA Dec 2024)**
- [AWS spec] Per chip: 8 NeuronCore-v3. Dense compute is 1,299 TFLOPS FP8, 667 TFLOPS BF16/FP16/TF32 and 181 TFLOPS FP32. Sparse compute is 2,563 TFLOPS. 96 GiB HBM at 2.9 TB/s, NeuronLink-v3 at 1.28 TB/s. No power figure. — [Neuron docs: Trainium2](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium2.html)
- Configurations: 16 chips per Trn2 instance or server, and 64 chips per Trn2 UltraServer (83.2 PFLOPS FP8 per UltraServer per third-party spec aggregators). — [flopper.io Trn2 UltraServer](https://flopper.io/system/aws-trn2-ultraserver)
- [analyst est.] Chip power is about 500 W per Trainium2 (most sources). Another source says about 700 W TDP, so the estimates conflict. — [Glenn Klockwood: Trainium2](https://glennklockwood.com/garden/processors/trainium2); [mirrorfrog Trn2 card](https://mirrorfrog.com/en/docs/cards/aws/trainium-2/)
- [analyst est.] SemiAnalysis estimates 24 kW for each of the two racks in a Trn2-Ultra 64-chip server, so 48 kW per 64-chip UltraServer, which works out to about 750 W per chip all-in. Another analysis says two 16-chip servers fill a rack drawing about 27 kW. A spec listing gives 12 kW per 16-chip node. — [SemiAnalysis "Amazon's AI Self Sufficiency" (Dec 2024)](https://newsletter.semianalysis.com/p/amazons-ai-self-sufficiency-trainium2-architecture-networking); [measuredai: New Carlisle](https://measuredai.substack.com/p/aws-new-carlisle-data-center-campus)
- [AWS spec] flopper.io notes that AWS publishes no power figure for the Trn2 chip or UltraServer. — [flopper.io](https://flopper.io/system/aws-trn2-ultraserver/spec-sheet)

**Trainium3 (Trn3, GA 2 Dec 2025, TSMC 3 nm)**
- [AWS spec] Per chip: 144 GB HBM3e, 4.9 TB/s, NeuronLink-v4 at 2 TB/s. Supports FP32, BF16, MXFP8 and MXFP4. Per UltraServer: up to 144 chips, up to 362 MXFP8 PFLOPS, 20.7 TB HBM3e and 706 TB/s aggregate bandwidth, with a NeuronSwitch-v1 all-to-all fabric. The only instance size listed is u-trn3x64, with 64 chips, 9.2 TB of accelerator memory, 768 vCPU and 12.8 Tbps of network bandwidth. Power and cooling are not stated. — [AWS EC2 Trn3 page](https://aws.amazon.com/ec2/instance-types/trn3/)
- [derived] 362 PFLOPS / 144 chips = about 2.52 PFLOPS MXFP8 per chip, matching press figures. — [TechPowerUp](https://www.techpowerup.com/343581/aws-releases-trainium3-asic-to-ease-reliance-on-nvidia-hardware); [DCD GA article](https://www.datacenterdynamics.com/en/news/aws-makes-trainium3-ultraservers-generally-available/)
- [analyst est.] SemiAnalysis Trainium3 deep dive, 4 Dec 2025 (the visible portion):
  - HBM is 12-high HBM3E in 4 stacks, with pin speed of 9.6 Gbps against 5.7 Gbps on Trn2.
  - MXFP8 throughput is double Trn2's, MXFP4 equals MXFP8, and BF16/FP32 are unchanged from Trn2 (about 667 TFLOPS BF16).
  - Scale-up bandwidth is 1.2 TB/s unidirectional per chip.
  - There are two rack types. NL32x2 is air-cooled with 32 chips per rack. NL72x2 ("Teton3 Max") is liquid-cooled with cold plates on Trainium3 and Graviton4 and has 64 chips per rack, giving 144 chips across 2 racks.
  - Power per chip is similar in both. Chip TDP and rack kW are behind the paywall or in images.
  - [SemiAnalysis Trainium3 deep dive](https://newsletter.semianalysis.com/p/aws-trainium3-deep-dive-a-potential)
- [analyst est.] InferenceX's profit-per-MW view (PR opened 26 Nov 2026) assumes Trainium3 draws 1.2 kW all-in per chip, or 833.3 chips per MW, and TPU7x 1.5 kW. It names no source for these figures. — [InferenceX-app PR #1884](https://github.com/SemiAnalysisAI/InferenceX-app/pull/1884)
- [press/unverified] A GitHub analysis cites "over 100 kW per rack" as a cooling-capacity ceiling for Trn3 racks and derives 88–126 kW per 72-chip rack. These are not sourced and the dates are inconsistent. — [YinchenChang/Tokenomics PR #172](https://github.com/YinchenChang/Tokenomics/pull/172)
- [analyst] KGI (July 2025) listed Teton3 rack TDP as "TBA". — [KGI report](https://www.kgi.com.hk/en/-/media/files/kgishk/research-reports/tw-reports/it-hardware-07072025e.pdf)

**Trainium3SR and Trainium4 (re:Invent 2026, 1–4 Dec 2026)**
- [vendor claim via press] Trainium3SR is an SRAM-based, decode-only accelerator, with prefill staying on HBM Trainium3:
  - Per package: about 4 GB SRAM across 4 TSMC N5 dies, about 1 PF FP4, about 400 TB/s SRAM bandwidth.
  - Per system: 512 GB SRAM and 41 PB/s.
  - AWS claims 2,200 tok/s/user on the 1.1T-parameter "Ergo" model, 5x faster than Trn3 alone.
  - No power figure was found.
  - [TechTimes, 2 Dec 2026](https://www.techtimes.com/articles/331998/20261202/amazon-unveils-trainium3sr-inference-chip-512-gb-sram-per-system-falls-short-ergo-model-weights.htm); [SemiAnalysis "The Everything Store Now Sells Annapurna Silicon"](https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna); [ashutoshai](https://ashutoshai.com/ai-compass/2026/12/01/amazon-trainium3sr-sram-inference-chip-trainium4/)
- [vendor claim via press] Trainium4 against Trainium3:
  - 10x peak FP4 compute (up from 6x previewed at re:Invent 2025), 5x memory bandwidth, 2x memory capacity and 2x NeuronLink bandwidth (PCIe 7 PHY).
  - UltraServers are expected in production in H2 2027, and the chip is reportedly still pre-tape-out.
  - Reported per-chip estimates are about 25 PF dense FP4, 288 GB and 24.5 TB/s. These are press estimates, not AWS specs.
  - A scale-up domain of up to 1,152 chips was teased.
  - [wisevoter, 2 Dec 2026](https://wisevoter.com/world/2026/12/02/amazon-trainium4-ai-chip-specifications); [lavx news](https://news.lavx.hu/article/amazon-unveils-trainium3sr-trainium4-and-expanded-graviton5-lineup-at-re-invent-2026); [Investing.com transcript](https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-faster-ai-infrastructure-93CH-5065213)

### Inferences
- [derived] Trn2 all-in power per chip is about 0.75 kW (48 kW / 64). Trn3 is about 1.2 kW (InferenceX assumption). The Trn3 figure fits AWS's ">2x rack chip density" claim and a liquid-cooled NL72x2 rack of roughly 64 × 1.2 ≈ 77 kW, plus switch trays. This rack figure is my estimate and is not sourced.
- [derived] Trn3 bandwidth per chip-watt: 4.9 TB/s / 1.2 kW ≈ 4.1 TB/s per kW. Trn2: 2.9 / 0.75 ≈ 3.9 TB/s per kW. Decode is bandwidth-bound, so per-chip memory efficiency barely changes. Trn3's large per-token gains must come from the larger scale-up domain, MXFP8/MXFP4 and software, not raw bandwidth per watt.
- For a gram-per-token estimator, treat Inferentia2 as legacy. It is small (32 GB), and nothing found says frontier Bedrock models run on it.

### Gaps
- No AWS-published TDP or rack power for any Trainium or Inferentia chip. The SemiAnalysis Trn3 power budget is paywalled.
- Inferentia2 power: no reliable source found.
- Trainium3SR and Trainium4 power: none disclosed. The primary aboutamazon.com re:Invent 2026 posts could not be retrieved, so the Trn3SR and Trn4 numbers rest on secondary press.

## Measured or derivable energy per output token

### Takeaway
There is no public measured energy-per-token or MLPerf result for any Trainium or Inferentia chip. The only public throughput data is SemiAnalysis InferenceX's AgentX "official preview" for Trainium3 (25 Nov 2026), which has no run logs. Combined with InferenceX's 1.2 kW assumption, it gives a rough derived energy figure. AWS's efficiency claims are relative to Trn2 and have changed over time: "40% more efficient" in 2024, then "4x perf/W" and ">5x output tokens per MW" in 2025.

### Cited Findings
- [vendor claim] Trn3 against Trn2: up to 4.4x performance, 3.9x memory bandwidth, 4x perf/W, ">4x better energy efficiency" and ">5x higher output tokens per megawatt while maintaining similar latency per user". On Bedrock it is "up to 3x faster than Trainium2". GPT-OSS is cited as the workload example. — [AWS EC2 Trn3 page](https://aws.amazon.com/ec2/instance-types/trn3/)
- [vendor claim, earlier] The 2024 Amazon Sustainability Report (mid-2025) said Trainium3 was "designed to be up to 40% more energy efficient than Trainium2". The 2025 report says ">5x higher output tokens per MW". — [2024 Amazon Sustainability Report](https://sustainability.aboutamazon.com/2024-amazon-sustainability-report.pdf); [2025 Amazon Sustainability Report](https://sustainability.aboutamazon.com/2025-amazon-sustainability-report.pdf)
- [analyst, preview] InferenceX AgentX preview, published 25 Nov 2026:
  - The workload is an unnamed MoE model replaying agentic traces with a median of 142,000 input and 444 output tokens.
  - At about 246 tok/s/user (P90 interactivity), Trainium3 does about 9,266 total tokens per chip-second, against about 8,942 for GB300 NVL72. At peak, Trn3 does about 31,045 and GB300 about 63,647.
  - The test used 112 Trn3 chips, with decode across five 16-chip workers.
  - The headline is "2.28x perf per dollar vs GB300", which is mostly an artefact of the cost model ($1.05 against $2.31 per chip-hour on the External basis). On the Internal basis, Vera Rubin NVL72 gets 3.3x the tokens per dollar of Trn3.
  - The Trn3 rows have no run link, commit or logs, unlike the GB300 rows.
  - [dev.to analysis](https://dev.to/iiruchating/a-228x-speedup-that-wasnt-about-speed-how-to-read-an-inference-benchmark-in-2026-5hbo); [FourWeekMBA](https://fourweekmba.com/ai-amazons-trainium3-shows-2-28x-tokens-per-dollar-vs-nvidia/)
- [press] SemiAnalysis reports that Amazon raised Trainium3 tokens per dollar by up to 1.85x on one agentic benchmark between two runs 9 days apart, so the software is moving fast. — [FourWeekMBA](https://fourweekmba.com/ai-amazon-lifted-trainium3-up-to-1-8x-in-9-days-semianalysis/)
- [analyst assumption] InferenceX assumes 1.2 kW all-in per Trainium3 chip. — [InferenceX-app PR #1884](https://github.com/SemiAnalysisAI/InferenceX-app/pull/1884)
- MLPerf: no Trainium or Inferentia MLPerf Inference submissions were found. None appeared in the searches, and AWS has historically not submitted.

### Inferences
- [derived, crude] Using 1.2 kW per chip and 9,266 total tok/chip-s gives about 0.13 J per total token (input plus output) at 246 tok/s/user. At peak throughput (31,045) it is about 0.039 J per total token.
- [derived, crude] Output tokens are about 0.31% of tokens (444 / 142,444). If all energy is attributed to output, the figure is about 1,200 / (9,266 × 0.0031) ≈ 42 J per output token at the interactive point, or about 12 J at peak.
  - These figures are dominated by long-context prefill, much of it probably prefix-cached, so they should not be compared directly with chat-style per-output-token figures.
  - Compared like-for-like at the interactive point, Trn3 is roughly at GB300 parity per chip. Energy per token then depends on the 1.2 kW assumption against GB300's all-in power per GPU.
- [derived] AWS's vendor ratios can scale a Trn2 baseline. If Trn2 energy per output token is E, then Trn3 ≈ E/5 at similar per-user latency (the ">5x tokens per MW" claim). The older "40%" claim would imply only about E/1.4, a large discrepancy that should be flagged as vendor-claim uncertainty.

### Gaps
- No public Trainium2 or Inferentia2 tokens-per-second or energy-per-token benchmarks for a named LLM were found in this pass. AWS Neuron performance pages may list throughput per instance but were not fetched.
- InferenceX Trn3 data is a preview, names no model or precision and has no logs, so it is not reproducible.
- No measured wall power for any Trainium system.

## Embodied carbon and useful life

### Takeaway
Amazon has published no product carbon footprint (PCF) or LCA for any Trainium or Inferentia chip or server. The AWS Customer Carbon Footprint methodology (v3.0, Oct 2025) does model rack-level embodied carbon with component LCAs, but it publishes no numbers and amortises racks over 6 years. Amazon's financial useful life for a subset of servers fell from 6 to 5 years from 1 Jan 2025, so the carbon methodology and the financial accounts now disagree.

### Cited Findings
- [AWS methodology] AWS Customer Carbon Footprint Methodology, Model Version 3.0, October 2025:
  - Embodied carbon of IT hardware is cradle-to-gate for server racks: components such as CPUs, SSDs, motherboards, GPUs and RAM, plus assembly and transport.
  - Four calculation pathways, from most to least accurate:
    - process-based LCA (PLCA-Eng, using product BOMs);
    - extrapolation from LCA data points by key attributes (CPU, GPU, SSD, HDD, motherboard, RAM, dongle, chassis);
    - representative category average LCA;
    - EIO-LCA (kgCO2e per $ × unit cost).
  - GPU emissions are modelled from die specifications, plus memory (HBM or GDDR scaled by capacity), heatsink and substrate, multiplied by the number of GPUs.
  - Server rack service life "aligns with the financial-based service life of 6 years"; data center buildings use 50 years.
  - The methodology does not mention Trainium, Inferentia or custom accelerators by name, and publishes no kgCO2e values.
  - [AWS CCFT Methodology v3.0 PDF](https://sustainability.aboutamazon.com/aws-customer-carbon-footprint-methodology.pdf) (text extracted locally, lines 639–1150, 1556–1557)
- [financial] Effective 1 Jan 2025, Amazon cut the estimated useful life of a subset of servers and networking equipment from 6 to 5 years, citing the pace of AI/ML technology development. The change added $1.4B of depreciation and cut net income by $1.0B in FY2025. Amazon had extended server life from 5 to 6 years in 2024, and from 4 to 5 years in 2022. — [Amazon FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm); [Hudson Labs](https://www.hudson-labs.com/research/amazon-server-depreciation-amzn); [The Register, Feb 2025](https://www.theregister.com/2025/02/07/amazon_q4_fy_2024/)
- [vendor] The Amazon Sustainability Reports frame Trainium only on operational efficiency (tokens per MW), with no embodied figures. — [2025 Amazon Sustainability Report](https://sustainability.aboutamazon.com/2025-amazon-sustainability-report.pdf)

### Inferences
- For modelling, use a proxy. Apply a GPU-style accelerator embodied model (die area, HBM capacity, board) to Trainium:
  - Trn2: 96 GB HBM, about 500 W, 16 chips per server.
  - Trn3: 144 GB HBM3e, 3 nm.
- Amortise over 5 years, or treat 5 years and the AWS-methodology 6 years as the range. HBM capacity is the main embodied driver, so per chip Trn3 is about 1.5x Trn2 on memory.
- The 5-year figure is a financial life for "a subset" of servers. Amazon did not say whether Trainium racks are in that subset.

### Gaps
- No Trainium or Inferentia PCF, LCA or per-rack kgCO2e has been published. The CCFT tool gives customer totals, not per-hardware values.
- No die-area figures from AWS for Trn2 or Trn3.

## Deployment: Bedrock models, Project Rainier, Claude inference share

### Takeaway
Amazon says Bedrock "runs most of its inference on Trainium" (Q1 2026 call, 29 Apr 2026). Anthropic says it trains and serves Claude on more than 1 million Trainium2 chips (20 Apr 2026). Project Rainier (New Carlisle, Indiana) has nearly 500k Trainium2 chips and is used to train and serve Claude. No source gives the split of Claude inference across Trainium, TPU and GPU.

### Cited Findings
- [vendor claim] Andy Jassy, Q1 2026 earnings (29 Apr 2026): Bedrock, used by more than 125,000 customers, "runs most of its inference on Trainium". Q1 Bedrock customer spend rose 170% sequentially. — [aboutamazon Q1 2026 Jassy excerpt](https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-amazon-chips-business-q1-2026-earnings); [Motley Fool Q1 2026 transcript](https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/)
- [press] Amazon reported more than $225B of revenue commitments for Trainium. — [The Register, 29 Apr 2026](https://www.theregister.com/2026/04/29/amazon_chips_20b_business/)
- [Anthropic/Amazon] Expanded agreement of 20 Apr 2026:
  - Up to 5 GW of capacity to train and run Claude, with new Trainium2 capacity in H1 2026 and nearly 1 GW of Trainium2 and Trainium3 online by the end of 2026.
  - Anthropic "currently runs training and serving on more than one million Trainium2 chips".
  - More than $100B committed over 10 years, covering Graviton and Trainium2 through Trainium4.
  - Amazon invests $5B now, with up to $20B more, on top of $8B earlier.
  - Also covers expansion of inference in Asia and Europe, and a "Claude Platform on AWS".
  - [Anthropic: Anthropic–Amazon compute](https://www.anthropic.com/news/anthropic-amazon-compute); [aboutamazon: additional $5B](https://www.aboutamazon.com/md/news/company-news/amazon-invests-additional-5-billion-anthropic-ai)
- [press/AWS] Project Rainier is complete and operational with nearly half a million Trainium2 chips at AWS's New Carlisle, Indiana campus, and is used by Anthropic to train and serve Claude. — [cloudspress](https://www.cloudspress.com/aws-and-anthropic-complete-project-rainier-a-nearly-half-million-chip-ai-cluster/); [measuredai: New Carlisle](https://measuredai.substack.com/p/aws-new-carlisle-data-center-campus)
- [press] OpenAI holds a 2 GW AWS chip deal, per re:Invent 2026 coverage. — [TechTimes, 30 Nov 2026](https://www.techtimes.com/articles/331811/20261130/aws-reinvent-2026-starts-monday-sam-altman-joins-ceo-keynote-openai-holds-2-gw-aws-chip-deal.htm)
- [vendor] AWS calls Trainium3 the fastest accelerator on Bedrock, giving GPT-OSS as an example workload. — [AWS EC2 Trn3 page](https://aws.amazon.com/ec2/instance-types/trn3/)
- [press, unverified] One blog claims that all Claude traffic on Bedrock runs on Trainium. This could not be verified. — search result summaries, [thebriefscript](https://thebriefscript.com/trainium-news-2026/)

### Inferences
- For Bedrock-served Claude, assigning Trainium2 as the main hardware (with Trainium3 phasing in during H2 2026) is defensible on the Jassy and Anthropic statements. Anthropic also uses Google TPUs and Nvidia GPUs, so for first-party Claude API traffic a mixed fleet is more honest than all-Trainium.
- Rough Trn2 footprint: more than 1M chips × about 0.75 kW all-in ≈ 750+ MW of IT power. This fits Anthropic's "nearly 1 GW of Trn2+Trn3 by end 2026".

### Gaps
- No public split of Claude inference across Trainium, TPU and GPU.
- No official list of which Bedrock models (Nova, Llama, Mistral, Claude, GPT-OSS) run on which chip. Amazon Nova on Trainium/Inferentia is plausible but was not confirmed in this pass.
- No Amazon disclosure of Rainier's power (MW) or grid mix. The Indiana location implies the MISO grid, but no source was fetched for that.
