# Provider Inference Hardware (as of 2026-12-04)

Scope: which accelerators serve public LLM API traffic at each provider, the 2026 fleet-mix trend, and how an estimator should default hardware when unknown. Context: token-trace uses an EcoLogits-style H100 energy fit, which reads about 2x high against InferenceX measurements for large MoEs on Blackwell.

Labels used below:
- **ANNOUNCED** means a deal, rollout plan or product listing exists.
- **EVIDENCED** means a primary or near-primary source says a named model or API is served on that hardware.
- "Rentable" (a GPU SKU sold for dedicated deployments) is not the same as "serves the serverless API".

Research budget: about 20 searches and fetches. Many results were secondary aggregators. Confidence ratings reflect this.

---

## Q1: Per-provider hardware table, and which providers have announced Blackwell or AMD serving (and for which models)

### Takeaway
By late 2026, every large US open-model host (Together, Fireworks, DeepInfra, Baseten) has evidenced Blackwell serving for big MoEs (DeepSeek-V3, Kimi K2), usually alongside a still-large Hopper fleet. Fireworks is the only one of these with evidenced AMD (MI300X, later MI355X) serving. Closed-model labs serve on mixed fleets:
- Anthropic: Trainium, TPU and NVIDIA.
- OpenAI: NVIDIA via Azure and others, with Cerebras and AMD MI450 starting in H2 2026.
- Google: TPU.

Chinese labs are moving inference onto Huawei Ascend.

### Per-provider table

| Provider | Known accelerators serving public API | Share / evidence | Date | Source | Confidence |
|---|---|---|---|---|---|
| Together AI | H100/H200 (legacy fleet); **GB200 NVL72**, B200; GB300 adopter | EVIDENCED: DeepSeek-V3 served on GB200 NVL72 (NVIDIA). ANNOUNCED: 36K-GPU GB200 cluster with Hypertec. Named as GB300 NVL72 adopter. Share not disclosed. | Dec 2025 (NVIDIA blog); cluster announced Q1 2025 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [Together 36K GB200](https://www.together.ai/blog/nvidia-gb200-together-gpu-cluster-36k); [Together GB200 page](https://www.together.ai/gpu/nvidia-gb200-nvl72) | High (Blackwell present); Low (share) |
| Fireworks AI | H100/H200; **B200**; **AMD MI300X**; **MI355X** | EVIDENCED: Kimi K2 on B200. Llama 3.1 405B served on MI300X at launch (2024). ANNOUNCED: Aug 2025 joint effort to bring gpt-oss to MI355 ("coming soon"). B200 sold as a dedicated SKU. Named as GB300 adopter. | Dec 2025; Aug 2025; Jul 2024 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [Fireworks x AMD](https://fireworks.ai/partners/amd); [Fireworks tweet](https://x.com/FireworksAI_HQ/status/1953471201998979156) | High (B200, MI300X); Medium (MI355X in prod) |
| DeepInfra | H100/H200 → **Blackwell** (B200/B300); GB300 adopter | EVIDENCED: a large open MoE moved from Hopper to Blackwell, cutting cost from $0.20 to $0.10 per M tokens (NVIDIA). B200/B300 private deployments listed (secondary). | Dec 2025 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [rywalker comparison](https://rywalker.com/research/ai-inference-platforms) | High (Blackwell present) |
| Baseten | H100/B200; **GB200/GB300 NVL72** | EVIDENCED (secondary): a day-zero model API on GB300 NVL72, 8 GPUs per replica (Baseten blog, 27 Jul 2026, cited by an aggregator). NVIDIA lists Baseten as a GB200/GB300 adopter. | Jul 2026 | [NVIDIA GB300 story](https://datacenternews.asia/story/nvidia-touts-gb300-to-slash-ai-agent-inference-costs); [aggregator](https://www.taskade.com/blog/inference-as-a-service) | Medium |
| Nebius (Token Factory / AI Studio) | H100/H200, B200, B300, **GB200/GB300 NVL72**; adding Vera Rubin | ANNOUNCED: GB200 NVL72 deployer (NVIDIA list). Sells L40S through B300 as VMs. The hardware behind its serverless API per model is not disclosed. | Dec 2025; 2026 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [subconscious.dev](https://www.subconscious.dev/providers/nebius) | Medium |
| Crusoe (Managed Inference) | H100/H200, GB200 NVL72; **AMD MI355X** | ANNOUNCED: GB200 NVL72 deployer (NVIDIA list). Ran MLPerf Inference v6.1 on 512 MI355X (a benchmark, not proven API serving). | Dec 2025; late 2026 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [Crusoe MLPerf MI355X](https://www.crusoe.ai/resources/blog/serving-5-75-million-tokens-per-second-crusoes-mlperf-inference-v6-1-results-on-amd-mi355x) | Medium |
| Lambda (Inference API) | H100, B200; GB200 NVL72 deployer | ANNOUNCED: GB200 NVL72 (NVIDIA list). B200/H100 1-Click Clusters. Inference API hardware not disclosed. | Dec 2025; 2026 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [promermedia](https://promermedia.com/the-2026-gpu-neocloud-landscape-coreweave-nebius-lambda-crusoe-and-groq-compared/) | Low–Medium |
| Mistral (La Plateforme / Le Chat) | NVIDIA GPUs (Azure and own); **Cerebras WSE-3** for Le Chat "Flash Answers" | EVIDENCED: Cerebras serves Mistral Large 2 (Feb 2025) and Magistral (Jun 2025) in Le Chat at >1,100 tok/s. Mistral Compute (Grace Blackwell) was announced Jun 2025 but not verified this session. | Feb 2025; Jun 2025 | [Simon Willison](https://simonwillison.net/2025/Feb/10/cerebras-mistral/); [Cerebras tweet](https://x.com/cerebras/status/1933238795442249868) | High (Cerebras for Le Chat); Low (rest of API) |
| Groq | **Groq LPU** (GroqCloud) | Own LPU silicon, by definition. The reported NVIDIA–Groq licensing deal (late 2025) was not verified this session. | 2025–26 | [promermedia](https://promermedia.com/the-2026-gpu-neocloud-landscape-coreweave-nebius-lambda-crusoe-and-groq-compared/) | High (LPU) |
| Cerebras | **WSE-3 (CS-3)**; planned GB300 prefill + CS-3 decode; AMD + CS-3 combo | EVIDENCED: CS-3 serves Cerebras Cloud. ANNOUNCED: GB300 NVL72 for prefill plus CS-3 for decode in its own cloud by end of 2026. ANNOUNCED: an AMD + Cerebras disaggregated system in H2 2026. | 2026 | [Converge Digest](https://convergedigest.com/cerebras-nvidia-gb300-cs3-disaggregated-ai-inference/); [techi](https://www.techi.com/amd-cerebras-disaggregated-inference-5x-claim/) | High (WSE-3) |
| SambaNova Cloud | **SambaNova RDU (SN40L)** | Own silicon, by definition. Not re-verified this session. | — | (no fresh source this session) | Medium (well known; no 2026 source) |
| Novita AI | RTX 3090/4090 through H100/H200 | GPU cloud runs up to H200. No Blackwell found for the serverless API. | 2026 (secondary) | [subconscious.dev](https://www.subconscious.dev/providers/novita-ai); [ChatForest](https://chatforest.com/reviews/novita-ai-inference-image-gpu-cloud/) | Low |
| Parasail | Undisclosed (brokers GPU capacity from many clouds) | No fleet mix published. | 2026 | [subconscious.dev](https://www.subconscious.dev/compare/novita-ai-vs-parasail) | Low |
| Hyperbolic | H100, H200, B200 (rentable); inference API | Lists H100/H200/B200 on-demand. API hardware not specified. | 2026 | [hyperbolic.ai](https://www.hyperbolic.ai/) | Low–Medium |
| Chutes (Bittensor SN64) | **H200 (≈50%)**, **B200 (≈15%)**, RTX Pro 6000, B300, others | EVIDENCED (third-party tracker): 4,360 GPUs, including 2,202 H200 and 673 B200. Mining requires Hopper or Blackwell with Intel TDX (Aug 2026). | ~Oct 2026; Aug 2026 | [deaination dashboard](https://dashboard.deaination.com/network/bittensor-subnet-64); [subnetradar](https://subnetradar.com/subnet-news/64/2026-08-11) | Medium (best quantitative mix of any provider) |
| FriendliAI | A100, H100, H200, **B200**, **B300** | Dedicated SKUs published with prices: H100 $5/h, H200 $7/h, B200 $9/h. Serverless hardware not specified. | 2026 | [friendli.ai/pricing](https://friendli.ai/pricing) | Medium |
| SiliconFlow | H100/H200, AMD MI300 (per a review); domestic Chinese chips likely | Secondary review only. Ascend use not found. | ~Apr 2026 | [Fish Audio blog](https://fish.audio/blog/model-inference-providers-2026/) | Low |
| DeepSeek (API) | H800/H20 (historical); **Huawei Ascend** (moving production inference) | EVIDENCED (secondary): DeepSeek published "DeepInfer" production inference code for Ascend on 1 Dec 2026 to support live V4.1-Flash. Huawei Cloud has served DeepSeek on Ascend since early 2025. | Dec 2026 | [AIBase tracker](https://news.aibase.com/news/1000013598957585953); [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/huawei-led-team-claims-it-post-trained-deepseeks-1-6-trillion-parameter-models-on-ascend-910c-chips) | Medium |
| Moonshot (Kimi API) | NVIDIA Hopper-class (assumed); Ascend A3/950DT in validation; Alibaba Zhenwu PPU support | ANNOUNCED/validation only: Kimi K3.1 Pro completed experimental deployment on Ascend A3 and 950DT. | Dec 2026 | [AIBase tracker](https://news.aibase.com/news/1000013598957585953) | Low |
| Z.ai (Zhipu GLM) | NVIDIA (assumed); Ascend 910C via vLLM-Ascend | ANNOUNCED: GLM-5.2/5.3 have vLLM-Ascend support. Zhongke Leinao serves GLM-5.1 on 910C supernodes. Claims that GLM-5 was trained on Ascend are uncorroborated. | 2026 | [AIBase tracker](https://news.aibase.com/news/1000013598957585953); [AGI Hunt](https://agihunt.info/en/p/1a21c515ec059bc2046c79c3d2d) | Low |
| Alibaba (Model Studio / Qwen API) | NVIDIA (H20/H800 etc.), in-house **Zhenwu PPU**, others | Zhenwu PPU reportedly supports Kimi and GLM deployment. Qwen API hardware mix not found. | Dec 2026 | [AIBase tracker](https://news.aibase.com/news/1000013598957585953) | Low |
| Amazon Bedrock | NVIDIA H100/H200/GB200; **Trainium2/Trainium3**; Inferentia2 | EVIDENCED: Anthropic uses more than 1M Trainium2 chips to train and serve Claude. Secondary sources say Bedrock served production traffic on Trainium3 at launch. | Apr 2026 | [Anthropic–Amazon](https://www.anthropic.com/news/anthropic-amazon-compute); [Spheron](https://www.spheron.network/blog/hyperscaler-custom-ai-chips-2026-trainium-tpu-maia-mtia-vs-nvidia-gpu/) | Medium–High (Trainium for Claude) |
| Google Vertex AI / Gemini API | **TPU** (v5e/v6e Trillium/v7 Ironwood); NVIDIA for some partner models | Google's AI Hypercomputer underpins Vertex. Ironwood serves Gemini (secondary). No per-endpoint disclosure. | 2025–26 | [Google Cloud blog](https://cloud.google.com/blog/products/compute/whats-new-with-ai-hypercomputer); [Spheron](https://www.spheron.network/blog/hyperscaler-custom-ai-chips-2026-trainium-tpu-maia-mtia-vs-nvidia-gpu/) | Medium |
| Azure AI Foundry | NVIDIA H100/H200/GB200/GB300; Maia 200 (internal); AMD MI300X; MI450/Helios planned | ANNOUNCED: Microsoft plans to deploy AMD Helios in Azure for frontier-model inference and Azure AI services from H2 2026. A GB200/GB300 deployer per NVIDIA. No primary source found tying Foundry endpoints to GB300. | 2025–26 | [NVIDIA MoE blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/); [DCF Helios](https://www.datacenterfrontier.com/machine-learning/news/55399746/amd-helios-takes-ai-infrastructure-fight-to-rack-scale) | Low–Medium |
| OpenAI | NVIDIA (Azure, Oracle, CoreWeave: H100 → GB200/GB300); **Cerebras** (750 MW, staged from 2026); **AMD MI450** (first 1 GW from H2 2026) | ANNOUNCED for Cerebras and AMD. No source confirms either is live for ChatGPT or API traffic yet. | Jan 2026 (Cerebras); Oct 2025 (AMD) | [Cerebras–OpenAI](https://www.cerebras.ai/blog/openai-partners-with-cerebras-to-bring-high-speed-inference-to-the-mainstream); [DCF Helios](https://www.datacenterfrontier.com/machine-learning/news/55399746/amd-helios-takes-ai-infrastructure-fight-to-rack-scale) | Medium (NVIDIA majority); Low (shares) |
| Anthropic | **Trainium2/3**, **Google TPU**, **NVIDIA GPUs** | EVIDENCED (first party): "trains and runs Claude on AWS Trainium, Google TPUs, and NVIDIA GPUs". More than 1M Trainium2 in use. Up to 1M TPUs (more than 1 GW in 2026). Up to 5 GW with AWS. Multi-GW next-gen TPUs from 2027. Share per platform not disclosed. | Oct 2025; Apr 2026 | [Anthropic–Amazon](https://www.anthropic.com/news/anthropic-amazon-compute); [CNBC TPU deal](https://www.cnbc.com/2025/10/23/anthropic-google-cloud-deal-tpu.html); [Anthropic–Google–Broadcom](https://anthropic.com/news/google-broadcom-partnership-compute) | High (platform set); Low (shares) |
| Cloudflare Workers AI | NVIDIA H100 NVL, H200 (own GPUs, 180+ cities) | EVIDENCED: Infire engine runs Llama 4 Scout on 2x H200 and Kimi K2.5 on 8x H100. Fleet generation mix is not public. | May 2026 | [InfoQ](https://www.infoq.com/news/2026/05/cloudflare-llm-infrastructure/); [Cloudflare blog](https://blog.cloudflare.com/high-performance-llms/) | Medium–High (Hopper) |
| Other MI355X serving (for reference) | MI355X | HUMAIN cluster live 31 Aug 2026. Zyphra Cloud on MI355X (via TensorWave), May 2026. | 2026 | [tech-insider HUMAIN](https://tech-insider.org/amd-instinct-mi355x-saudi-arabia-humain-cisco-2026/); [Zyphra](https://www.stocktitan.net/news/AMD/zyphra-and-amd-partner-to-power-zyphra-cloud-on-amd-instinct-tm-szmg39yx13dh.html) | Medium |

### Cited Findings
- NVIDIA (3 Dec 2025) names AWS, Core42, CoreWeave, Crusoe, Google Cloud, Lambda, Azure, Nebius, Nscale, OCI and Together AI as GB200 NVL72 deployers. Together serves DeepSeek-V3 on GB200 NVL72. Fireworks "has currently deployed Kimi K2 on the NVIDIA B200 platform". DeepInfra cut cost per M tokens from $0.20 on Hopper to $0.10 on Blackwell for a large MoE — [NVIDIA blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/)
- NVIDIA names Baseten, DeepInfra, Fireworks and Together as GB300 NVL72 adopters — [datacenternews.asia](https://datacenternews.asia/story/nvidia-touts-gb300-to-slash-ai-agent-inference-costs)
- Fireworks has served on AMD MI300X (Llama 3.1 405B at launch) and announced gpt-oss on MI355 (Aug 2025) — [Fireworks AMD page](https://fireworks.ai/partners/amd); [Fireworks on X](https://x.com/FireworksAI_HQ/status/1953471201998979156)
- I found no AMD serving announcement for Together AI.
- Anthropic says it uses more than 1M Trainium2 chips and serves Claude on Trainium, TPU and NVIDIA. The Apr 2026 AWS deal is up to 5 GW — [Anthropic](https://www.anthropic.com/news/anthropic-amazon-compute)
- OpenAI–Cerebras: 750 MW, staged rollout from 2026 — [Cerebras](https://www.cerebras.ai/blog/openai-partners-with-cerebras-to-bring-high-speed-inference-to-the-mainstream)
- OpenAI–AMD: first 1 GW of MI450/Helios in H2 2026. Azure will deploy Helios for frontier-model inference — [Data Center Frontier](https://www.datacenterfrontier.com/machine-learning/news/55399746/amd-helios-takes-ai-infrastructure-fight-to-rack-scale)
- AMD (Jun 2026) says MI355X + ATOM matches or beats B200/B300 + Dynamo per-GPU on DeepSeek. AMD notes the InferenceX PR was not yet merged, so this is vendor-reported — [AMD](https://www.amd.com/en/developer/resources/technical-articles/2026/amd-instinct-mi355x-gpu-sets-a-new-bar-for-deepseek-inference.html)
- One aggregator claims Anthropic runs on MI355X. No primary source found, so this claim is excluded from the table.

### Inferences
- For US open-weight hosts, Blackwell is evidenced for the flagship large-MoE endpoints (DeepSeek, Kimi, GLM-class), which is exactly where the H100 fit over-estimates. Smaller dense models and long-tail endpoints are more likely still on H100/H200 (and on L40S or A100 for tiny models).
- AMD's share of public API serving is small, concentrated at Fireworks, HUMAIN, Zyphra/TensorWave and possibly SiliconFlow and Crusoe. It is not a sensible default anywhere.
- First-party closed-model APIs (Anthropic, Google) run largely on non-NVIDIA silicon (Trainium, TPU), so a GPU-based energy fit is structurally uncertain for them.

### Gaps
- No provider discloses the fleet share per accelerator, except the Chutes third-party tracker.
- Not verified this session: SambaNova 2026 hardware; Groq post-NVIDIA-deal status; Mistral Compute GB300 status; Azure Foundry per-model hardware; Qwen API hardware; Moonshot and Z.ai production hardware beyond Ascend validation reports.
- Parasail and Novita serverless hardware are unknown.

---

## Q2: Does any provider expose hardware per endpoint?

### Takeaway
Effectively no for serverless APIs. Hardware appears only as SKUs for dedicated deployments (Fireworks, Together, Baseten, FriendliAI, DeepInfra) or in occasional blog posts. OpenRouter's provider metadata does not include hardware fields, and no Artificial Analysis hardware-per-provider field was found.

### Cited Findings
- OpenRouter's provider comparison covers catalog, throughput, data policy, BYOK and ToS. No hardware field was found — [OpenRouter providers compare](https://openrouter.ai/providers/compare); [OpenRouter provider integration docs](https://openrouter.ai/docs/guides/providers/integration)
- FriendliAI publishes dedicated per-GPU SKUs (A100, H100, H200, B200, B300) with hourly prices — [FriendliAI pricing](https://friendli.ai/pricing)
- Fireworks, Baseten and DeepInfra list B200 dedicated SKUs. Reported prices: Fireworks about $13/h, Baseten about $9.98/h, DeepInfra $4.89/h (secondary, unverified) — [rywalker](https://rywalker.com/research/ai-inference-platforms)
- Together lists GB200 NVL72 as reserved-only clusters — [Together GB200](https://www.together.ai/gpu/nvidia-gb200-nvl72)
- SemiAnalysis InferenceX publishes per-chip, per-model energy per token, but by hardware rather than by provider — [InferenceX](https://inferencex.semianalysis.com/chips/mi355x-vs-b200)

### Inferences
- Dedicated-deployment SKUs give a lower bound on the hardware a provider has available. They do not show what serves a given serverless model.
- A practical proxy is to treat output throughput (tok/s on OpenRouter or Artificial Analysis) far above Hopper norms as evidence of Blackwell or a specialty chip (Groq, Cerebras, SambaNova).

### Gaps
- I did not fetch Artificial Analysis provider pages or the OpenRouter `/api/v1/models/{id}/endpoints` schema directly. Worth a direct check.

---

## Q3: Per-GPU power envelopes and typical inference draw

### Takeaway
Nameplate TDPs:

| Chip | TDP |
|---|---|
| H100 SXM | 700 W |
| H200 | 700 W |
| B200 | 1,000 W |
| MI355X | 1,400 W |

Fetched sources this session cover only B200, H200 and MI355X. The H100, GB200, GB300, MI300X and TPU v6e figures in the table below are widely published spec values, not re-fetched here, and need verifying before use as constants.

Blackwell's energy-per-token gain on large MoEs comes from throughput, not lower power. A B200 draws about 1.4x the power of an H100, but on NVL72 it delivers several times (up to about 10x, per NVIDIA) the tokens per GPU for MoE. That is consistent with the about 2x over-estimate seen in the H100 fit.

| Chip | Nameplate TDP | Source / status |
|---|---|---|
| H100 SXM | 700 W | Widely published NVIDIA spec; not re-fetched this session |
| H200 SXM | 700 W | [InferenceX B200 vs H200](https://inferencex.semianalysis.com/chips/b200-vs-h200); [vast.ai](https://vast.ai/article/nvidia-h200-vs-b200-comparing-datacenter-grade-accelerators) |
| B200 (HGX) | 1,000 W | [InferenceX](https://inferencex.semianalysis.com/chips/mi355x-vs-b200) |
| GB200 (per GPU in NVL72) | about 1,200 W GPU; about 120–132 kW per rack | Common spec; not re-fetched; see the rack figures at [enzu](https://enzu.com/nvidia-gb200-nvl72.php) |
| GB300 / B300 | about 1,400 W | Common spec; not re-fetched |
| MI300X | 750 W | Common AMD spec; not re-fetched |
| MI355X | 1,400 W (liquid-cooled; MI350X air-cooled is about 1,000 W) | [InferenceX](https://inferencex.semianalysis.com/chips/mi355x-vs-b200). One site says 750 W, which is likely a confusion with MI300X: [gpuperhour](https://gpuperhour.com/compare/h200-vs-mi355x) |
| TPU v6e (Trillium) | Not published as TDP by Google | Gap |

### Cited Findings
- B200 TDP is 1,000 W against 700 W for H200 — [vast.ai](https://vast.ai/article/nvidia-h200-vs-b200-comparing-datacenter-grade-accelerators)
- MI355X TDP is 1,400 W against B200 at 1,000 W. InferenceX measures energy per token continuously on its live dashboard. The static page lists TDP only — [InferenceX](https://inferencex.semianalysis.com/chips/mi355x-vs-b200)
- All-in system power per GPU (host, NIC and cooling): about 2.09 kW for MI355X and about 1.71 kW for B200 (vendor blog) — [NeevCloud](https://neevcloud.com/blogs/amd-mi355x-vs-nvidia-b200-which-wins-on-inference-cost)
- NVIDIA claims about 10x lower cost per token on GB200 NVL72 against Hopper for MoE — [NVIDIA blog](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/)
- InferenceX v2 compares Blackwell, AMD and Hopper — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs)

### Inferences
- Typical inference draw is usually 60–85% of TDP under load (consistent with the EcoLogits and ML.ENERGY observations). This was not measured this session, so treat it as an assumption. An estimator should prefer measured energy per token (InferenceX) over TDP × utilisation where available.
- Per-GPU host overhead on Blackwell and MI355X (about 0.7 kW per GPU, implied by the NeevCloud figures) is comparable in absolute terms to Hopper, so it is a smaller fraction of the total.

### Gaps
- No sourced TPU v6e or Ironwood per-chip power was found. Google publishes perf/W ratios, not watts.
- No sourced measured average draw under inference load was found for any chip. The InferenceX live dashboard would need a direct read.

---

## Q4: 2026 fleet-mix trend and default hardware when unknown

### Takeaway
There is no authoritative inference-only fleet split.

The best available signals:

**Installed NVIDIA base**
- A third-party model of the cumulative installed base is about 34% Hopper and 66% Blackwell by power in 2026 (IFP, using SemiAnalysis and Epoch data).
- At end-2025, Hopper was about a third of Hopper+Blackwell compute.
- In deployed, tracked clusters, Hopper was still dominant in mid-2026: 18 of the top 20 documented clusters were Hopper as of Dec 2025, and under 5% of the tracked GB pipeline was deployed (Air Street, Jun 2026).

**AMD**
- AMD is a low single-digit share of serving.

**Inference serving specifically**
- In late 2026, serving likely sits around 45–60% Hopper and 35–50% Blackwell by tokens for open-model hosts. This is my inference, not a sourced figure.
- Blackwell's share by tokens exceeds its share by GPU count, because Blackwell carries the high-volume MoE endpoints at several times Hopper throughput.

### Cited Findings
- IFP uses NVIDIA's cumulative installed-base mix of 34% Hopper and 66% Blackwell by power, with Epoch AI shipment data where a facility's chip mix is unknown — [IFP](https://ifp.org/should-the-us-sell-hopper-chips-to-china/)
- End-2025: Hoppers had about 54% as much installed compute as Blackwells (about one third of the combined total). 18 of the 20 most powerful documented clusters were primarily Hopper (Dec 2025) — [IFP](https://ifp.org/how-to-increase-americas-ai-lead-over-china/)
- Air Street State of AI Compute Index v6 (Jun 2026): 460,904 Hopper GPUs deployed in tracked systems. Just under 5% of the tracked Grace-Blackwell pipeline was deployed, and about 80% was still "announced" — [Air Street](https://press.airstreet.com/p/state-of-ai-compute-index-june-2026)
- These sources conflict: the shipments-based view (Blackwell-majority) and the tracked-deployed-cluster view (Hopper-majority) diverge. This is likely because many Blackwell shipments are in hyperscaler and private fleets that cluster trackers do not see, and because of the lag between shipment and deployment.
- Chutes tracker: about 50% H200 and about 15% B200, with the remainder mixed (Oct 2026) — [deaination](https://dashboard.deaination.com/network/bittensor-subnet-64)
- China: production inference is shifting to Ascend (DeepSeek DeepInfer, Dec 2026). The 910C has been reported at about 60% of H100 inference performance (an earlier single test) — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/huawei-led-team-claims-it-post-trained-deepseeks-1-6-trillion-parameter-models-on-ascend-910c-chips)

### Inferences: recommended estimator defaults
1. **Keep the hardware key explicit and per provider.** Resolve it in this order:
   - (a) explicit user or endpoint metadata;
   - (b) a provider-and-model override table built from the evidence above;
   - (c) a provider-class default;
   - (d) a global default.
2. **Provider-class defaults (late 2026):**
   - **US open-model hosts** (Together, Fireworks, DeepInfra, Baseten, Nebius, Crusoe), large MoE (≥100B total params; DeepSeek, Kimi, GLM, Qwen3-235B+): default to B200/GB200-class. Blackwell is evidenced for exactly these endpoints.
   - **The same hosts, dense or small models:** default to H100/H200.
   - **Marketplace or brokered providers** (Novita, Parasail, Hyperbolic, Chutes, SiliconFlow): default to H200 or H100. Chutes is about 50% H200.
   - **Specialty silicon** (Groq, Cerebras, SambaNova): use dedicated profiles. Do not map them to GPUs.
   - **Anthropic, Bedrock-Claude, Vertex-Gemini:** label as "non-GPU / mixed". Use an H100-equivalent with widened uncertainty rather than claiming precision.
   - **Chinese first-party APIs** (DeepSeek, Moonshot, Z.ai, Alibaba): use an H800/H20-class or Ascend-910C profile. Energy per token is likely worse than or similar to H100, not better.
3. **Global default when nothing is known:** use a token-weighted blend, not a single chip. For example, 50% H100/H200 and 50% B200 for a large MoE, and 80% H100/H200 and 20% Blackwell otherwise. Carry the spread into the uncertainty band; the repo already has uncertainty bands.
   - Continuing to default to pure H100 biases large-MoE estimates high by about 2x on Blackwell-served endpoints. That matches the reported InferenceX gap.
   - Defaulting to pure B200 would bias Hopper-served and Chinese endpoints low.
4. **Date-stamp the default mix and plan to shift it towards Blackwell or Rubin through 2027.** Blackwell's share by tokens is rising quickly. MI450/Helios (OpenAI, Azure) and Cerebras capacity (OpenAI) arrive from late 2026.

### Gaps
- No Epoch AI, SemiAnalysis or TrendForce figure was found that splits installed inference (as opposed to all compute) by architecture. The Epoch GPU-cluster dataset was not queried directly.
- No sourced AMD share of the installed AI accelerator base for 2026 was found in this session.
- The 45–60% Hopper and 35–50% Blackwell token split above is an inference from the conflicting sources, not a measured figure.
