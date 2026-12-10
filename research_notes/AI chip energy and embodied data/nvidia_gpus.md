# NVIDIA datacenter GPUs: inference energy, power and embodied carbon (gaps as of 10 Dec 2026)

Scope: what is new or missing beyond the estimator's current inputs (InferenceX sweeps, ML.ENERGY v3, MLPerf Power, HGX H100 PCF 1,312 kg = 164 kg/GPU, HGX B200 PCF 2,274 kg = 284 kg/GPU). Research done 10 Dec 2026 with about 20 search/fetch calls. Several primary pages (TechPowerUp Rubin deep dive, the full Tom's Hardware 2,300 W article, MLCommons results tables, the InferenceX dashboard) could not be fetched or returned no body. Those gaps are noted where they matter.

## Q1. Measured J/token (or tokens/MW) for B300, GB300 NVL72 and Rubin on LLMs

### Takeaway
I found no new absolute, independently measured J/token figure for B300, GB300 or Rubin. Everything published since mid-2026 is a relative multiple from NVIDIA built on InferenceX (now "AgentX") data. The Vera Rubin numbers are NVIDIA-measured "preview" results that SemiAnalysis has not yet reviewed. The absolute values exist only in the InferenceX dashboard and GitHub data, which the estimator would need to pull directly. MLPerf Inference v6.0 (about April 2026) has GB300 throughput claims, but I could not confirm any GB300 entries in the power division.

### Cited Findings
- NVIDIA blog "NVIDIA Vera Rubin and Blackwell Set a New Standard for Agentic AI Performance per Watt" (J. Li, E. Alvarez, **24 Aug 2026**). All figures are relative, with no absolute tokens/MW, tokens/s/GPU or kW given (vendor claims):
  - Vera Rubin NVL72 vs GB300 NVL72 on **DeepSeek V4-Pro (AgentX)**: up to **30x tokens per MW at 160 tok/s/user**. The advantage is 2x at 110 tok/s/user and 10x at 130 tok/s/user, so it depends heavily on the interactivity point.
  - GB300 NVL72 vs H200 NVL8 on DeepSeek V4 Pro 1.6T (AgentX): up to 15x tokens/MW and up to 10x lower cost per million tokens.
  - GB300 NVL72 vs H200 NVL8 on Kimi K3 2.8T (AgentX): about 80x tokens/MW at comparable interactivity. GB300 reaches about 215 tok/s/user.
  - GB300 NVL72 vs H200 on DeepSeek-R1-0528 FP8 with 8K in / 1K out (the legacy static InferenceX test, now "maintenance mode"): up to 40x tokens per "all-in utility MW".
  - Vera Rubin results are "measured by NVIDIA using the SemiAnalysis AgentX workload and are pending SemiAnalysis review". The post does not say whether the GB300 and H200 points are measured.
  - AgentX replays recorded Claude Code agentic sessions turn by turn with the AIPerf client and sweeps concurrency. Its metrics include tokens per *provisioned* MW, interactivity, E2E latency and TTFT.
  - The post does not define the MW boundary for AgentX (it says only "provisioned MW" or "AI-factory power budget"). It does not mention gpt-oss.
  — [NVIDIA Technical Blog](https://developer.nvidia.com/blog/nvidia-vera-rubin-and-blackwell-set-a-new-standard-for-agentic-ai-performance-per-watt/)
- Earlier NVIDIA claim (vendor), citing InferenceX: GB300 NVL72 plus its software stack gives up to **50x higher throughput per MW** and 35x lower token cost than Hopper on DeepSeek-R1. — [NVIDIA blog via search](https://blogs.nvidia.com/blog/performance-per-watt-ai-infrastructure-efficiency/)
- AMD's rebuttal says NVIDIA's GTC comparison used FP4 with MTP=3 on 7 March data for DeepSeek 1k/1k, all choices that favour NVIDIA. AMD says that at matched operating modes MI355X "often delivers comparable or better results than GB300 NVL72". — [AMD technical article, 2026](https://www.amd.com/en/developer/resources/technical-articles/2026/the-many-aspects-of-inference-performance.html)
- MLPerf Inference v6.0 (about April 2026), NVIDIA vendor claims on throughput only:
  - GB300 NVL72 on DeepSeek-R1 Server rose from 2,907 tok/s/GPU in v5.1 to 8,064 tok/s/GPU in v6.0, a 2.7x gain that NVIDIA says means "2.7x more tokens from the same ... power footprint".
  - The largest submission used 288 GPUs (4x GB300 NVL72) and reached 2.5M tok/s.
  — [NVIDIA dev blog](https://developer.nvidia.com/blog/nvidia-extreme-co-design-delivers-new-mlperf-inference-records/); [StorageReview](https://www.storagereview.com/news/nvidia-sets-mlperf-inference-v6-0-records-with-blackwell-ultra-platform)
- NVIDIA's benchmark page lists 137,067 tok/s on 16x B300 for an MLPerf DeepSeek-R1 run. This is throughput, not energy. — [NVIDIA AI hardware benchmarks](https://developer.nvidia.com/ai-hardware-benchmarks)
- The ML.ENERGY Leaderboard v3.0 (Feb 2026) covers **H100 and B200 only**. I found no B300 or GB300 entries. — [ML.ENERGY newsletter v3.0](https://buttondown.com/ml-energy/archive/release-the-mlenergy-leaderboard-v30)
- "Where Do the Joules Go?" (arXiv 2601.22076) measures B200 energy per response:
  - Problem Solving averages 4,625 J per response against 184 J for Text Conversation, about 25x more.
  - Long outputs cap batch size and raise J/token.
  — [arXiv 2601.22076](https://arxiv.org/html/2601.22076v2)
- NVIDIA press release (31 May 2026, vendor) claims "10x agent throughput at scale" vs Grace Blackwell. Trade press relays a claim of "up to 10x higher inference throughput per watt at one-tenth the cost per token" vs Blackwell. — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory); [GCN](https://gcn.com/nvidia-vera-rubin-chips-begin-shipping/20421/)

### Inferences
- The multipliers (30x, 40x, 50x) are frontier-point ratios at high interactivity, where the older platform is near its limit. They should not become average J/token ratios in the estimator. At moderate interactivity (110 tok/s/user) Rubin's lead over GB300 is only 2x.
- InferenceX's primary benchmark has moved from fixed-length 1k/1k and 8k/1k tests to agentic replay with long contexts (60k to 400k tokens). A J/token from AgentX is not comparable with the earlier InferenceX sweeps the estimator uses. It would need its own column, with the MW boundary pinned down ("all-in utility MW" in the legacy test vs "provisioned MW" in AgentX).
- For B300/GB300 absolute J/token, the practical route is the InferenceX GitHub raw data (SemiAnalysisAI/InferenceX), with power per GPU or per rack taken from the TDP figures in Q2.

### Gaps
- No absolute tokens/MW or J/token for GB300, B300 or Rubin in any fetched source. I did not reach the InferenceX dashboard or raw data.
- MLPerf Inference v5.1 and v6.0 power division: I could not confirm whether any GB300 or B300 systems submitted power results (mlcommons.org was not reached). I found no MLPerf v6.1 information (a round would be expected around Sept/Oct 2026).
- I found no third-party Rubin energy measurements. SemiAnalysis review of NVIDIA's Rubin AgentX numbers was still pending as of the August post.
- I did not check gpt-oss, Llama or Qwen energy data for Blackwell Ultra.

## Q2. Chip and rack power for GB300 NVL72 and Vera Rubin NVL72/NVL144; Rubin availability

### Takeaway
- **GB300 (Blackwell Ultra in NVL72):** up to 1,400 W per GPU. HGX B300 is about 1,100 to 1,200 W.
- **GB300 NVL72 rack:** about 132 to 142 kW nominal and about 155 kW peak.
- **Rubin GPU:** 1,800 W in the Max-Q profile and up to 2,300 W in the Max-P profile.
- **VR NVL72 rack:** 180 to 220 kW.

The VR NVL72 rack is the same product as "VR NVL144" (72 packages, 144 dies), so check which naming a source uses before comparing figures. Vera Rubin entered full production in May to July 2026. First customer shipments were reported in July and August 2026, with volume ramping from Q3 2026 into early 2027.

### Cited Findings
- **GB300 GPU TDP:** "1400 W maximum (from 1200W) for GB300". HGX B300 power is "similar to B200" (listed at 1,200 W).
  - Memory: 288 GB HBM3e (279 GB usable on GB300, 270 GB on B300), 8 TB/s.
  - GB300 NVL72 delivers 1.08 EF dense FP4.
  — [Glenn Lockwood's B300 notes](https://glennklockwood.com/garden/processors/b300) (secondary source, cites the NVIDIA Blackwell Ultra datasheet)
- **GB300 NVL72 rack power:**
  - HPE spec: 132 kW nominal TDP, about 155 kW electrical design power at peak, 192 kW busway provisioning recommended. — [HPE spec via flopper](https://flopper.io/system/hpe-nvidia-gb300-nvl72/spec-sheet.pdf)
  - Lenovo: "135 kW TDP; up to 155 kW peak". — [Lenovo Press LP2357](https://lenovopress.lenovo.com/lp2357.pdf)
  - Reference rack 142 kW. — [flopper.io](https://flopper.io/system/nvidia-gb300-nvl72); NVIDIA's own GB300 page did not show this figure.
- **Rubin GPU TDP (SemiAnalysis, 25 Feb 2026):**
  - Up to 2,300 W (Max-P) and 1,800 W (Max-Q). These are software power profiles, not separate SKUs.
  - Blackwell is about 1,000 to 1,400 W.
  — [SemiAnalysis "Vera Rubin – Extreme Co-design"](https://newsletter.semianalysis.com/p/vera-rubin-extreme-co-design-an-evolution)
- **Earlier guidance:** about 1.8 kW per GPU, raised to 2.3 kW per reporting that NVIDIA has not confirmed. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-boosts-vera-rubin-performance-to-ward-hyperscalers-off-amd-instinct-ai-accelerators-increased-boost-clocks-and-memory-bandwidth-pushes-power-demand-by-500-watts-to-2300-watts)
- **VR NVL72 rack power (SemiAnalysis):**
  - Rack: 180 to 220 kW (220 kW for the 2,300 W setting), against about 120 to 140 kW for GB200/GB300 NVL72. The reference design uses four 110 kW power shelves (N+1).
  - Strata compute board (2 Rubin GPUs + 1 Vera CPU): about 4,800 W shared dynamically, leaving about 200 W for the CPU under GPU-heavy load. The equivalent Blackwell board (Bianca) is about 3,000 W.
  - The full component breakdown is paywalled.
  — [SemiAnalysis](https://newsletter.semianalysis.com/p/vera-rubin-extreme-co-design-an-evolution)
- **600 kW Kyber racks** belong to Rubin Ultra NVL576 (2027), not VR NVL144. — [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-shows-off-rubin-ultra-with-600-000-watt-kyber-racks-and-infrastructure-coming-in-2027); [The Register, Mar 2025](https://www.theregister.com/2025/03/19/nvidia_charts_course_for_600kw)
- **Availability:**
  - NVIDIA announced "full production" on 31 May 2026 (GTC Taipei), with production shipments "starting this fall". — [NVIDIA newsroom](https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory)
  - GCN (4 Aug 2026), citing Ian Buck, reported systems already shipping, including to OpenAI. It names AWS, Google Cloud, Microsoft, OCI, CoreWeave, Lambda, Nebius and Nscale among the first deployers. — [GCN](https://gcn.com/nvidia-vera-rubin-chips-begin-shipping/20421/)
  - Reported early recipients: OpenAI (at scale in Q3), Anthropic, Perplexity, SpaceX and Oracle. — [TNW](https://thenextweb.com/news/nvidia-vera-rubin-full-production-customers)
- **Rubin CPX:**
  - Original design: GDDR7 (128 GB), about 800 W. The VR NVL144 CPX rack was estimated at about 370 to 400 kW.
  - SemiAnalysis (Feb 2026): CPX dropped from the VR NVL72 compute tray and will be offered only as a standalone rack.
  - Hashrateindex reported CPX shelved.
  - HWBusters (Ming-Chi Kuo) reports a revival as 168 GB HBM4 at about 2,300 W in a standalone MGX rack of 64 to 256 GPUs, with production in 1Q27. This is unconfirmed by NVIDIA.
  — [SemiAnalysis Rubin CPX](https://newsletter.semianalysis.com/p/another-giant-leap-the-rubin-cpx-specialized-accelerator-rack); [hashrateindex](https://hashrateindex.com/blog/nvidia-vera-rubin-reference-architecture/); [HWBusters](https://hwbusters.com/news/nvidia-revives-rubin-cpx-with-hbm4-ditching-the-cheap-gddr7-that-justified-it/)

### Inferences
- **Host and system power ratio for NVL72 (estimate).**
  - GB300 NVL72: 72 GPUs x 1.4 kW = 100.8 kW of GPU TDP against a 132 to 142 kW rack. Rack/GPU is about 1.31 to 1.41, so about 24 to 29% of rack nominal power is CPU, memory, NVSwitch, NICs, fans/pumps and conversion losses.
  - VR NVL72: 72 x 2.3 kW = 165.6 kW against 220 kW, a ratio of about 1.33. At Max-Q, 72 x 1.8 kW = 129.6 kW against about 180 kW, a ratio of about 1.39.
  - These are TDP-based ratios, not measured operating power. Facility overhead (PUE) is extra.
- **Per-GPU embodied and operational scaling:** Rubin's 2.3 kW is about 1.6x GB300's 1.4 kW per GPU. Any J/token derived from tokens/MW should use rack-level power (about 3.0 kW per GPU slot for VR NVL72, about 1.9 kW for GB300 NVL72).

### Gaps
- I found no official NVIDIA rack kW for VR NVL72. The figures come from SemiAnalysis or reports.
- I found no measured (as opposed to TDP) average power for GB300 NVL72 under inference.
- I could not fetch the TechPowerUp Rubin deep dive (21 Jul 2026, HTTP 403) for official die and TDP details.

## Q3. NVIDIA product carbon footprints after HGX H100/B200

### Takeaway
As of Dec 2026, NVIDIA's public PCF archive still lists only **HGX H100 and HGX B200**. I found no absolute PCF for GB200 or GB300 NVL72 racks, B300, or Rubin. NVIDIA has published only relative statements, for example that the GB300 board's primary-data footprint is 77% below a spend-based estimate, and that GB300 NVL72 cuts carbon per token by 17 to 65% vs GB200 NVL72.

### Cited Findings
- The PCF archive lists two summaries: HGX H100 and HGX B200. — [NVIDIA archives](https://www.nvidia.com/en-us/foundation/archives.md); [HGX B200 PCF](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf); [HGX H100 PCF](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-H100-PCF-Summary.pdf)
- HGX B200 is 2,274 kg CO2e cradle-to-gate per baseboard. NVIDIA states its published PCFs conform to ISO 14067:2018 and are third-party verified. — [NVIDIA dev blog](https://developer.nvidia.com/blog/nvidia-hgx-b200-reduces-embodied-carbon-emissions-intensity)
- NVIDIA case study "AI-assisted product carbon footprint" (2026, no exact date):
  - The GB300 GPU board's cradle-to-gate footprint, built on 91% primary data, came in 77% below a conventional spend-based estimate. No absolute kg is given.
  - GB300 NVL72 cuts carbon per token by 17 to 65% vs GB200 NVL72.
  - ICs and memory are 55 to 82% of cradle-to-gate footprints.
  - The program produced "several dozens" of cradle-to-grave footprints internally.
  - The page names no standard and no third-party verification.
  — [NVIDIA case study](https://www.nvidia.com/en-us/case-studies/ai-assisted-product-carbon-footprint/)
- The NVIDIA FY26 Sustainability Report gives company Scope 1+2 (market-based) of 10,390 tCO2e. It is corporate-level and not a product PCF. — [NVIDIA FY2026 Sustainability Report](https://images.nvidia.com/aem-dam/Solutions/documents/NVIDIA-Sustainability-Report-Fiscal-Year-2026.pdf)

### Inferences
- GB300 and Rubin embodied carbon must still be extrapolated, for example from the HGX B200 figure of 284 kg/GPU scaled by HBM stack count and height (B300/GB300 use 8x 12-high HBM3e against 8-high on B200). The rack-level NVL72 extras (Grace/Vera CPUs, NVSwitch trays, cold plates, busbar) are not covered by any published NVIDIA PCF.
- The "77% below spend-based" GB300 statement suggests spend-based EEIO estimates for GPUs badly overstate embodied carbon. It is a useful caution against EEIO methods, but it cannot be turned into an absolute value.

### Gaps
- I found no absolute kg CO2e for the GB300 board, GB300 NVL72 rack, B300 or Rubin. NVIDIA has not stated whether it will publish them.
- I did not open the full FY26 Sustainability Report to check for product-level tables.

## Q4. H20 and China-specific parts (H20, B30A)

### Takeaway
- **H20:** a 400 W cut-down Hopper with 96 GB HBM3 at 4.0 TB/s and about 148 TFLOPS dense FP16 (about 15% of H100 compute). The specs come from aggregators, not an NVIDIA datasheet.
- **B30A:** a reported single-die, cut-down Blackwell with about half of B300's compute. Specs, power and 2026 export approval remain unconfirmed in the sources I found.

### Cited Findings
- **H20:** 96 GB HBM3, 4.0 TB/s (above H100's 3.35 to 3.6 TB/s). — [TweakTown](https://www.tweaktown.com/news/95224/nvidia-tweaked-h20-ai-gpu-enters-mass-production-in-q2-2024-destined-for-china/index.html); [Guru3D](https://www.guru3d.com/story/nvidia-introduces-new-product-line-for-china-adhering-to-us-export-regulations/)
- **H20 power and compute:** TDP 400 W (max 460 W); FP16 148 TFLOPS, INT8 296 TOPS; NVLink 900 GB/s. A 141 GB HBM3e H20 variant is also listed at 400 W. — [flopper.io H20 96GB](https://flopper.io/gpu/nvidia-h20-96gb); [flopper.io H20 141GB](https://flopper.io/gpu/nvidia-h20-141gb); [getdeploying](https://getdeploying.com/gpus/nvidia-h20)
- **B30A:**
  - Reported as a single-die Blackwell with "roughly half the raw floating point performance" of B300.
  - Reported price about $20 to 24k against $10 to 12k for H20 (TechPowerUp, Sept 2025).
  - A TechYorker claim of about 150 W TDP is unreliable (it puts B300 at about 300 W, which is plainly wrong).
  - Export approval was unresolved in the sources found.
  — [The Register](https://www.theregister.com/2025/08/19/nvidia_cut_down_b300_for_china/); [TechPowerUp](https://www.techpowerup.com/340664/nvidias-export-compliant-b30a-for-china-priced-at-roughly-twice-the-h20); [IFP "The B30A decision"](https://ifp.org/the-b30a-decision/)

### Inferences
- For Chinese providers on H20, decode is memory-bandwidth-bound, so per-token decode energy may be near H100 or H200 levels: 4.0 TB/s at 400 W vs 3.35 TB/s at 700 W for H100. Prefill and compute-bound phases will be several times worse per token. This is an inference to test, not a measurement.
- If B30A is roughly half a B300 (one die), a working assumption of about 50 to 60% of B300 board power (about 600 to 700 W) is plausible. It is unsourced, so flag it as such.

### Gaps
- I found no NVIDIA H20 datasheet and no measured H20 energy per token (no ML.ENERGY, InferenceX or MLPerf Power entries found).
- B30A official specs, TDP and shipment status as of Dec 2026 are unknown. I also found no information on the "B30" (RTX Pro 6000D-based) or newer China SKUs in 2026, and searches did not surface 2026 export policy news.
