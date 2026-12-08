# SemiAnalysis data products, models and public datasets: usefulness for a per-request LLM inference carbon estimator (as of 8 Dec 2026)

Scope: the grams-per-token (token-trace) estimator computes CO2e = IT energy (J/token) x PUE x grid intensity + embodied. Its weakest inputs are:
- (A) which GPU SKU and data centre each inference provider uses
- (B) serving batch/concurrency and utilisation
- (C) facility PUE and on-site gas generation
- (D) closed-model size and active parameters
- (E) token volumes per provider and model
- (F) embodied emissions of accelerators and servers

Method note: all product facts come from SemiAnalysis product pages, the SemiAnalysis GitHub org (queried through the GitHub API on 2026-12-08), free newsletter sections and press coverage. No paywalled content was accessed. WebFetch summarises pages through a small model, so the exact wording of a product page should be checked before it is quoted in a publication.

---

## Q1. What does SemiAnalysis sell or publish, and what does each product contain (fields, granularity, coverage, cadence, access, licence)?

### Takeaway
SemiAnalysis has three tiers. (1) The open GitHub/benchmark layer (InferenceX, the AgentX harness, the ClusterMAX CLI) is free and mostly Apache-2.0. Its sub-component `power_model` is GPL-3.0-only, and the InferenceX dashboard app is GPL-3.0. (2) The Substack newsletter has free teaser sections and paid full posts. (3) About 15 institutional Excel/dashboard "models" (Tokenomics, Datacenter Industry, Energy, AI Cloud TCO, Accelerator & HBM, Memory and others) are sold only through sales, with unpublished prices, quarterly updates and no public licence terms. None of the institutional product pages states redistribution rights, so derived numbers from them should be treated as non-redistributable until a licence is negotiated.

### Cited Findings

**Catalogue (from the navigation on the Tokenomics page)**
- Models listed: Accelerator & HBM, Datacenter Industry, AI Cloud & TCO, AI Networking, Wafer Fab Equipment, Memory, Energy, Foundry Industry, China Datacenter, Industrials, ChipBook, Cache Up, Space DC TCO, Compute Capital & Markets, Tokenomics, plus Consulting and STEEL Lab. Tools listed: Die Yield Calculator, Fab Map, Inference Simulator. Benchmarks and indexes listed: InferenceX, GDPx, ClusterMAX, GPU Pricing Index. APIs listed: Model API, GPU Pricing API, Research API. — [SemiAnalysis Tokenomics Model page](https://semianalysis.com/tokenomics-model/)
- Search snippets also name a "Dark Output" monthly reference ("125+ datasets across the value chain") and ChipBook (monthly AI/semiconductor tracker). — [SemiAnalysis models page](https://semianalysis.com/models-research/); [dark output](https://semianalysis.com/institutional/dark-output/)
- Industry models are "separate institutional engagements", "not bundled with Core Research". Core Research (weekly reports and deep dives) is priced on request. — [Core Research](https://semianalysis.com/core-research/)

**Tokenomics Model (institutional)**
- Contents: a demand-side model linking hardware fleets to token usage and revenue.
  - Hardware: Nvidia, AMD, Google TPU and Trainium fleets.
  - Buyers: hyperscalers (MSFT, GOOG, AMZN, META, ORCL), labs (OpenAI, Anthropic, DeepSeek, Thinking Machines) and neoclouds (CoreWeave, Nebius, Crusoe), graded with ClusterMAX.
  - Systems: GB200 NVL72, VR144, CPX, TPU v7, Trainium 3.
  - Model architectures: GPT 5, Sonnet 4, DeepSeek V3, Kimi K2.
  - Workloads: four profiles (coding, chat, document analysis, agentic).
  - Token channels: in-app (AI Overviews, ChatGPT, Grok, Meta AI), API (ChatGPT, Claude, Qwen, DeepSeek, Llama) and token-native software (Cursor, Windsurf, Harvey, Perplexity).
  - Revenue lines: rental, model and software, with ROIC by deployer.
- Delivery: Excel plus dashboard, with one year of quarterly updates (a Q3 2026 release dated 4 Aug 2026). Price is on request. No licence terms are published and no free sample is offered. — [Tokenomics Model](https://semianalysis.com/tokenomics-model/)
- An "Enterprise AI Token Budget Tracker" has been added to the Tokenomics Model (institutional note, title only seen). — [SemiAnalysis institutional](https://semianalysis.com/institutional/the-enterprise-ai-token-budget-tracker-new-addition-to-the-tokenomics-model)
- A related institutional note title: "Inference gross margin framework – model providers dynamically control economics via interactivity". — [SemiAnalysis institutional](https://semianalysis.com/institutional/inference-gross-margin-framework-model-providers-dynamically-control-economics-via-interactivity-or-user-happiness/)

**Datacenter Industry Model ("AI Datacenter Model", institutional)**
- Coverage: site-level, "more than 6,000 colocation and hyperscale facilities and 200+ companies", 2017 to 2032 (history plus forecast).
- Fields:
  - critical IT MW per facility, site, cluster and region
  - operator (self-build, leased or GPU cloud) and end customer (e.g. OpenAI, Anthropic)
  - training vs inference split for AI-lab capacity at building level
  - accelerator shipments, installed base and all-in power per accelerator (50+ companies)
  - site timelines (land to live load), and capex for power, cooling and facilities
- Geography: US, Canada, Singapore, Malaysia, Australia, India, Europe and the Middle East. China is in a separate China Datacenter Model.
- Delivery: quarterly, Excel plus dashboard, price on request. PUE and on-site generation are not listed as fields. No licence terms are published. — [Datacenter Industry Model](https://semianalysis.com/datacenter-industry-model/)
- A search snippet gives an older figure of ">5,000 facilities". — [SemiAnalysis models page](https://semianalysis.com/models-research/)

**Energy Model (institutional, US only)**
- Fields:
  - "25,000+" US generating units
  - firm capacity translated from nameplate
  - "every disclosed onsite gas or fuel cell project at a US datacenter site", order by order, with OEM, MW and delivery timeline
  - 30+ OEMs and their manufacturing capacity
  - utility and ISO integrated resource plans across 60+ balancing authorities
  - datacenter load "adjusted for PUE and reserves", by market and service territory, "with named facilities behind every megawatt"
- Coverage: 2002 to 2040. Delivery: quarterly (a Q3 2026 release on 21 Jul 2026), Excel plus dashboard, price on request. Emissions are not listed. No licence terms are published. — [Energy Model](https://semianalysis.com/energy-model/)

**AI Cloud TCO Model (institutional)**
- Accelerators: Nvidia, AMD, TPU, Trainium and major custom silicon.
- Metrics: $/GPU-hr, inference $/M tokens and training $/PFLOP. Rental costs are "based on all-in system power, not just the GPU TDP".
- Cost stack: server capex (GPU, DRAM, NAND), networking, colocation or self-build, power and cost of capital, plus a three-statement finance model.
- Horizon: installed base by GPU to 2028 and shipments to 2034. Also includes forward rental scenarios and current rental tracking.
- Cadence is inconsistent on the page ("Monthly" in the header, "one year of quarterly updates" in the access section). Utilisation, PUE and embodied emissions are not stated as fields. — [AI Cloud TCO Model](https://semianalysis.com/ai-cloud-tco-model/)

**Accelerator & HBM Model (institutional)**
- Fields:
  - shipments and ASPs by SKU per quarter (chip, server and rack SKUs)
  - memory specs (HBM type, stacks, capacity, bandwidth)
  - foundry wafer counts by node, CoWoS/2.5D wafers, die per wafer and yields
  - L10 rack builds by ODM and customer
  - installed base by buyer, converted to peak and effective FLOPS
- Coverage: 22 vendors, 85+ SKUs and 60+ buyers. History from 2021 and forecast to 2030, released quarterly. API access is available for institutional subscribers. TDP and BOM are not listed. — [Accelerator & HBM Model](https://semianalysis.com/accelerator-hbm-model/)

**Memory Model, AI Networking, Wafer Fab, Foundry, Industrials, ChipBook, Dark Output, Space DC TCO, Compute Capital & Markets**
- Listed in the catalogue but not fetched in detail. They are all institutional and price-on-request per the catalogue framing. — [Tokenomics page nav](https://semianalysis.com/tokenomics-model/)

**Model API, GPU Pricing API, Research API**
- The Model API delivers institutional products (examples given: "datacenter capex, process node information, accelerator shipments") through "high-performance API endpoints" in "normalized data contract patterns". It sells through sales, and no endpoints, prices or licence are public. — [Model API](https://semianalysis.com/model-api/)

**Inference Simulator**
- Listed under Tools at /core-research/inference-simulator/. Neither fetched page described its inputs or outputs, and it appears to sit behind login. — [SemiAnalysis](https://semianalysis.com/core-research/inference-simulator/); [SemiAnalysis](https://semianalysis.com/institutional/inference-simulator/)

**InferenceX (formerly InferenceMAX) and PowerX: free, open**
- InferenceMAX v1 (9 Oct 2025):
  - nightly runs; metrics are tok/s/GPU, interactivity (tok/s/user), TCO $/M tokens (hyperscaler-owned 4-year and neocloud-rental) and tokens/s per all-in provisioned MW
  - J/token was not reported in v1
  - power was built from summed component TDPs plus facility overhead ("all-in" utility power); no PUE value is named
  - hardware: GB200 NVL72, B200, MI355X, H200, MI325X, H100, MI300X
  - models: Llama 3 70B, DeepSeek R1, gpt-oss 120B
  - workloads: 1K/1K, 1K/8K and 8K/1K, with random data (no prefix cache) and a concurrency sweep
  - example figures: B200 ~2.8M tok/s/MW vs H100 ~900K on gpt-oss 120B FP4; MI355X ~2.55M vs MI300X ~750K at 90 tok/s/user
  - source: [SemiAnalysis newsletter (free)](https://newsletter.semianalysis.com/p/inferencemax-open-source-inference)
- InferenceX (Dec 2026):
  - hardware: Trainium3 UltraServer, TPUv7 Ironwood, Vera Rubin NVL72, MI355X, GB300/GB200 NVL72, B200, H200, H100, RTX Pro and an "OpenAI Jalapeño" entry; TPUv8i, SambaNova SN50 and MI455X listed as coming
  - models: DeepSeek V4.1 Flash, GLM 5.2/5.3, Kimi K3.1 Pro, DeepSeek R1
  - "AgentX" long-context multi-turn mode; engines vLLM, SGLang, TokenSpeed
  - "1,000+ new benchmark datapoints added per week"; "Every data point … produced by a public GitHub Actions workflow run"
  - an /api reference exists
  - source: [InferenceX site](https://inferencex.semianalysis.com/)
- Caveat: the fetch of inferencex.semianalysis.com returned text saying it was an "unofficial deployment … not affiliated with or endorsed by SemiAnalysis" whose data "may be modified or out of date", plus a "© 2026 semianalysis.com. All rights reserved" footer. This may be a fetch or summariser artefact. Verify in a browser which host is canonical before citing. — [InferenceX site](https://inferencex.semianalysis.com/)
- Energy-per-token definition: reported "either from all-in provisioned power or from measured accelerator telemetry". Provisioned figures "divide a facility power budget" by token rate "including power delivery and cooling overhead". Measured figures "describe the chips alone". The two are "not interchangeable", and the gap between them is facility overhead. The site also reports average power as a percentage of TDP and measured energy per successful query. — [InferenceX glossary](https://inferencex.semianalysis.com/glossary/energy-per-token)
- InferenceX v2 write-up: Nvidia leads on "all-in provisioned picoJoules of energy per token across all workloads". — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs)

**GitHub licences (GitHub API, 2026-12-08)**

| Repo | Licence |
|---|---|
| SemiAnalysisAI/InferenceX | Apache-2.0 (2,160 stars, pushed 2026-12-08) |
| InferenceX-app (dashboard) | GPL-3.0 |
| agentx-harness ("1mil long context, multi turn agentic workload trace replayer, collected from over $3mil USD of traces") | Apache-2.0 |
| ClusterMAX (the `cmax` cluster-audit CLI, not the ratings) | Apache-2.0 |
| InferenceX-trace-storage (profiler results) | no licence stated |
| Old InferenceMAX repo | no licence stated (last push Feb 2026) |
| InferenceX-local, InferenceX-AcceleratorX | Apache-2.0 |

Source: [GitHub SemiAnalysisAI org](https://github.com/SemiAnalysisAI)

**InferenceX `power_model/` and PowerX**
- The README changelog says:
  - "[2026/11] PowerX: measured power is now collected by default on multi-node runs, including NVL72 Grace CPU, per-host GPU and AMD EPYC CPU package power"
  - "[2026/10] Open-source power model (beta) for estimating system power from measured GPU, CPU and memory telemetry"
  - source: [InferenceX README](https://github.com/SemiAnalysisAI/InferenceX)
- `power_model/` takes measured GPU watts per GPU, a system (h100, gb200, mi355 …), a workload (fixed-seq-len, agentic, agentic-cpu-offloading) and an optional scale-out flag.
- Outputs: a chassis/rack bill of materials with power for NICs, optics, NVMe, NVSwitch trays, fans, PSU/DC-DC loss, Grace/x86 CPU and DRAM, plus "facility power through PUE", and an `AllInPower_per_gpu` figure.
- Measured sensor caveats from the README:
  - Grace socket power is about 98 W in the GB200 example.
  - DCGM CPU rail misses about 50 W per socket on GB300.
  - AMD Zen RAPL is not validated against wall power.
- **Licence: `power_model` is "GPL-3.0-only … unlike the repository's Apache-2.0 root license."** — [InferenceX power_model README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)

**ClusterMAX (neocloud ratings)**
- Version 3.0 (Sept 2026). Earlier versions: 2.1 (Apr 2026), 2.0 (Nov 2025), 1.0 (Mar 2025). Ratings come from "audit, performance, reliability, and fault-tolerance testing".
- Rankings are published as an image on clustermax.ai/v3, free to view. The provider list could not be extracted as text.
- Legal: "content, methodology, and data … are the intellectual property of SemiAnalysis". Use in financial products needs written consent. No open licence covers the ratings.
- Source: [ClusterMAX](https://clustermax.ai/); [ClusterMAX v3](https://clustermax.ai/v3)

**GPU Pricing Index (GPU Spot-Contract Composite Index)**
- Covers H100, A100 and B200. Hourly USD/GPU-hr, computed and published hourly. It is a weighted mean over hyperscalers, neoclouds, marketplaces and aggregators, with hyperscalers weighted higher. Only H100 includes survey data.
- The H100 index is on Bloomberg as ticker SAH100SC. Full term structure requires sales. No licence or citation terms are stated.
- Values shown: H100 $2.82 (date unclear), B200 $3.68 (Apr 2026).
- Source: [GPU Index methodology](https://gpu-index.semianalysis.com/)
- An H100 1-year rental index was launched publicly (Apr 2026): $1.70/hr (Oct 2025) to $2.35/hr (Mar 2026), from monthly surveys of 100+ participants. Other GPU types go to AI Cloud TCO subscribers only. — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/the-great-gpu-shortage-rental-capacity)

**Newsletter**
- Over 341,000 subscribers per the subscribe page. Run on Substack (Substack terms apply). Neither the subscribe page nor the subscription policy shows a price or any terms on quoting or redistribution. — [Subscribe](https://newsletter.semianalysis.com/subscribe); [Subscription policy](https://semianalysis.com/newsletter-subscription-policy/)

### Inferences
- The open components with clear permissive licences are the InferenceX benchmark repo, its result data and the agentx-harness traces (all Apache-2.0). These can be redistributed with attribution and NOTICE.
- The GPL-3.0 `power_model` cannot be vendored into a non-GPL codebase. Using it as an external CLI, or citing its published per-component wattages as facts, is safer. Copying the code is not.
- All institutional models lack public licence terms. Expect standard analyst-data terms (internal use, no redistribution of raw data, limited quoting with attribution). Publishing derived per-provider numbers would need explicit written permission.
- The cadence of most products is quarterly. That fits a quarterly-refreshed static parameter table, but not per-request dynamic inputs.

### Gaps
- No price was found for any institutional model, the newsletter or the APIs. Pricing is on request only. Third-party chatter suggesting five- to six-figure annual institutional pricing could not be verified, so no figure is given.
- Terms of Service text (redistribution or quotation limits) was not retrieved.
- The Inference Simulator's inputs and outputs could not be verified, because its pages returned only navigation or Tokenomics text.
- ClusterMAX 3.0 provider tiers are published only as an image and were not extracted.
- The Memory, AI Networking, Space DC TCO and ChipBook pages were not fetched individually.

---

## Q2. Which of our weak inputs (A to F) could each product fill, and how useful is it?

### Takeaway
The highest-value free addition beyond what we already use is the InferenceX `power_model` and PowerX measured CPU/host power. They can turn single-GPU J/token into all-in server/rack J/token, but the GPL code should be used carefully. Among paid products, the Datacenter Industry Model (site to operator to end customer, plus training/inference split) and the Energy Model (named BTM gas projects per US site) are the most direct fills for inputs A and C. The Tokenomics Model is the only SemiAnalysis source for input E (token volumes) and partially for input D (closed-model architectures). Nothing SemiAnalysis publishes covers input F (embodied carbon) directly. The Accelerator model gives only the shipment and spec inputs (die/wafer counts, HBM stacks) that a bottom-up embodied model would need.

### Cited Findings (evidence for each rating)

**InferenceX data (already used)**
- (B) High: concurrency sweeps and interactivity frontiers are the batch/utilisation proxy. — [InferenceMAX v1](https://newsletter.semianalysis.com/p/inferencemax-open-source-inference)
- (A) Medium: it covers SKUs (TPUv7, Trainium3, GB300, MI355X) but does not map them to providers. — [InferenceX](https://inferencex.semianalysis.com/)
- (D) Low: DeepSeek R1 and gpt-oss are presented as proxies for "frontier closed" and "mini" models. — [InferenceMAX v1](https://newsletter.semianalysis.com/p/inferencemax-open-source-inference)

**InferenceX `power_model` / PowerX (free)**
- (B) Medium, and it improves the IT-energy numerator: it supplies measured CPU/DRAM socket power and modelled NIC, switch, fan and PSU overhead, which converts GPU-only telemetry to all-in IT power. — [power_model README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)
- (C) Low: it has a PUE term but no evidenced value. — [power_model README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)
- Licence: GPL-3.0-only.

**InferenceX glossary: provisioned vs measured**
- (C) Medium as a method: the gap between provisioned and measured energy per token is the facility overhead, which helps avoid double-counting PUE when mixing bases. — [InferenceX glossary](https://inferencex.semianalysis.com/glossary/energy-per-token)

**agentx-harness traces (Apache-2.0)**
- (B) Medium: realistic agentic multi-turn ISL/OSL and prefix-reuse distributions. — [GitHub](https://github.com/SemiAnalysisAI/agentx-harness)
- (E) Low: workload shape only, not volumes. — [GitHub](https://github.com/SemiAnalysisAI/agentx-harness)

**Datacenter Industry Model (paid)**
- (A) High: facility to operator to end-customer attribution, AI-lab training vs inference split at building level, and all-in power per accelerator.
- (C) Low: PUE is not a listed field.
- (B) Medium: the inference-capacity share and installed base support fleet-level utilisation estimates.
- Source: [Datacenter Industry Model](https://semianalysis.com/datacenter-industry-model/)

**Energy Model (paid, US only)**
- (C) High for on-site gas: every disclosed onsite gas or fuel-cell project at US datacenter sites, with OEM and MW, plus load "adjusted for PUE". The latter suggests embedded PUE assumptions per market. — [Energy Model](https://semianalysis.com/energy-model/)
- Emissions are not provided. Our own heat-rate and emission factors would still be needed.

**AI Cloud TCO Model (paid)**
- (B) Medium: the $/M token cost basis implies throughput and utilisation assumptions. The model is built on "all-in system power". — [AI Cloud TCO](https://semianalysis.com/ai-cloud-tco-model/)
- (A) Low.
- (F) Low: server capex split (GPU, DRAM, NAND, networking) could weight an embodied allocation, but no carbon data is included.

**Accelerator & HBM Model (paid)**
- (F) Medium: per-SKU foundry wafer counts by node, CoWoS wafers, HBM stacks and layers, and die per wafer are exactly the activity data needed for a bottom-up embodied (cradle-to-gate) estimate. — [Accelerator & HBM Model](https://semianalysis.com/accelerator-hbm-model/)
- (A) Medium: shipments by buyer (60+) show which hyperscalers and neoclouds hold which SKUs. — [Accelerator & HBM Model](https://semianalysis.com/accelerator-hbm-model/)

**Tokenomics Model (paid)**
- (E) High: the only SemiAnalysis product covering token consumption by channel (API endpoints for ChatGPT, Claude, Qwen, DeepSeek, Llama) and blended price and volume. — [Tokenomics Model](https://semianalysis.com/tokenomics-model/); [AI Value Capture](https://newsletter.semianalysis.com/p/ai-value-capture-the-shift-to-model)
- (D) Medium: it explicitly models "GPT 5, Sonnet 4" architectures on GB200, TPU v7 and Trainium 3, so it implies sizing assumptions for closed models. The parameter counts are SemiAnalysis estimates, not disclosures.
- (A) Medium: it maps lab to hardware fleet (e.g. which labs run TPU or Trainium).
- Source: [Tokenomics Model](https://semianalysis.com/tokenomics-model/)

**ClusterMAX (free view)**
- (A) Low to medium: it identifies neoclouds and audited cluster quality, but the published data has no SKU-to-region mapping per inference API provider. — [ClusterMAX](https://clustermax.ai/)
- Carbon relevance: none directly.

**GPU Pricing Index (free headline)**
- Low for carbon. It could serve as a utilisation or tightness proxy (rising rental prices suggest high utilisation), or as a routing cost signal. — [GPU Index](https://gpu-index.semianalysis.com/)

**Memory Model**
- Expected (F) Low to medium, for DRAM/HBM bit volumes. Contents were not verified.

### Inferences
Summary matrix (H = high, M = medium, L = low, blank = none):

| Product | Access | A SKU/DC | B batch/util | C PUE/gas | D model size | E token volume | F embodied | Redistribute derived? |
|---|---|---|---|---|---|---|---|---|
| InferenceX data (already used) | Free, Apache-2.0 | M | H | L | L | | | Yes, with attribution |
| InferenceX power_model / PowerX | Free, GPL-3.0 (model) / Apache (data) | | M | L | | | | Numbers yes; code GPL |
| agentx-harness traces | Free, Apache-2.0 | | M | | | L | | Yes |
| Datacenter Industry Model | Paid institutional | H | M | L | | | | Unclear, assume no |
| Energy Model (US) | Paid institutional | M | | H | | | | Unclear, assume no |
| AI Cloud TCO Model | Paid institutional | L | M | L | | | L | Unclear, assume no |
| Accelerator & HBM Model | Paid institutional (+API) | M | | | | | M | Unclear, assume no |
| Tokenomics Model | Paid institutional | M | M | | M | H | | Unclear, assume no |
| Memory Model | Paid institutional | | | | | | L-M | Unclear |
| ClusterMAX | Free view, IP reserved | L-M | | | | | | Cite only |
| GPU Pricing Index | Free headline, paid full | | L | | | | | Cite only |
| Newsletter (paid posts) | Paywall | M | M | M | L | M | | Quote only |

Notes on the matrix:
- Even the paid models give fleet- or site-level estimates. None ties a specific OpenRouter endpoint (e.g. "Together, Llama-3.3-70B") to a specific data centre. Input A would still need inference from provider disclosures plus these priors.
- For input C, SemiAnalysis's documented practice is to fold facility overhead into "all-in provisioned power". If we use provisioned InferenceX J/token, we must not multiply by PUE again. Measured (chip-only) J/token needs both the server overhead (`power_model`) and PUE.

### Gaps
- No SemiAnalysis product description mentions embodied or lifecycle carbon, Scope 3, or emission factors.
- Whether the Datacenter Industry Model's "all-in power per accelerator" includes facility overhead is unverified.
- Whether the Tokenomics Model exposes provider-level (e.g. OpenRouter-endpoint-level) token volumes, or only lab and channel totals, is unverified.
- Closed-model parameter counts in the Tokenomics Model are unconfirmed. Only architecture names are listed.

---

## Q3. What SemiAnalysis material is publicly quotable without subscribing, and which free numbers are relevant?

### Takeaway
Citable without a subscription:
- the InferenceX repo, results and glossary (Apache-2.0)
- the `power_model` README's sensor and overhead figures
- free sections of newsletter posts: InferenceMAX launch tokens/MW numbers; the onsite-gas article's turbine types, MW, heat rates and overbuild ratios
- the GPU index headline values
- the H100 1-year rental index launch

Free newsletter sections are copyrighted, so quote and cite them rather than ingesting them as datasets.

### Cited Findings

**InferenceMAX v1 free figures** — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/inferencemax-open-source-inference)
- Tokens per all-in MW: B200 ~2.8M tok/s/MW vs H100 ~900K (gpt-oss 120B FP4).
- GB200 NVL72 ~8x the tokens/MW of H200 on DeepSeek R1 at ~30 tok/s/user.
- Colocation plus electricity is "usually under 20% of TCO".

**"How AI Labs Are Solving the Power Crisis" (30 Dec 2025, free section)** — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/how-ai-labs-are-solving-the-power)
- Site deployments:
  - xAI Colossus: rented 16 MW Solar SMT130 mobile turbines plus VoltaGrid engines, >500 MW of turbines in total.
  - Crusoe/OpenAI Abilene: 10 turbines, 360 MW nameplate (5 GE LM2500XPRESS plus 5 Titan 350).
  - Meta/Williams Ohio: two 200 MW BTM plants. "Socrates South" is 306 MW nameplate (~260 MW turbines, 46 MW Cat 3520 engines).
  - OpenAI/Oracle: 2.3 GW onsite gas order in Texas (Oct 2025).
  - Vantage Shackelford: 1.4 GW IT with 2.3 GW VoltaGrid Jenbacher (64% overbuild).
- Equipment: Bloom SOFC heat rate 6,000 to 7,000 BTU/kWh. Turbine efficiency drops below ~50% load. H-class combined-cycle efficiency >60%.
- Texas grid sites are overprovisioned 1.4 to 1.5x (mostly cooling) plus 10 to 17% for redundancy.

**"What is so hard about behind-the-meter" (Sept 2026, partly paywalled)**
- About 3 GW of US datacenter IT running BTM by year-end 2026.
- Microsoft has signed >5 GW of BTM nameplate in 2026.
- Google: 930 MW of off-grid aeroderivatives at an Armstrong County campus.
- Seen via search snippet only; not fully verified. — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/what-is-so-hard-about-behind-the)

**US grid constraints report**
- US datacenter additions forecast at +21 GW (2026) to +84 GW by 2030. Turbine and GSU-transformer lead times are 3 to 4 years.
- Seen via snippet. — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/us-grid-constraints-towards-40gw)

**Independent cross-check on BTM gas**
- MIT Technology Review (Nov 2026), citing Cleanview: 4.9 GW of BTM gas tied to datacenters operating and 15.8 GW under construction. Few planned plants use combined cycle, so they are less efficient. — [MIT Technology Review](https://technologyreview.com/2026/11/24/1149622/data-centers-natural-gas)

**GPU rental**
- H100 1-year contract: $1.70/hr (Oct 2025) to $2.35/hr (Mar 2026). — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/the-great-gpu-shortage-rental-capacity)
- Composite index H100 ~$2.80 to $2.83 (Jan to Mar 2026); B200 $3.68 (Apr 2026). — [GPU Index](https://gpu-index.semianalysis.com/)

**DeepSeek Debrief (Jul 2025)**
- Uses OpenRouter data on DeepSeek token share and argues that per-token price reflects batching and hardware trade-offs. Mostly paid; preview only. — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/deepseek-debrief-128-days-later)

**AI Value Capture**
- Agentic workloads pushed inference gross margins from <40% to >70% while blended $/M token prices fell. This is a teaser; detailed volumes are in the Tokenomics Model. — [SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/ai-value-capture-the-shift-to-model)

### Inferences
- The onsite-gas free section gives us enough to build an evidenced "BTM gas share" scenario band for US frontier-lab sites. Examples are Abilene (simple-cycle aeroderivatives and Titan) and Colossus (mobile turbines). Simple-cycle heat rates (roughly 9,000 to 11,000 BTU/kWh, not from SemiAnalysis; needs a separate source) imply a much higher marginal intensity than the regional grid average. Multiplying a provisioned J/token by grid intensity alone would understate emissions at such sites.
- The 1.4 to 1.5x provisioning figure for Texas sites is a design capacity ratio, not an operational PUE. Do not use it as PUE.
- Vendor statements built on InferenceX (e.g. Nvidia's "25x perf/W") are secondary. Cite the InferenceX data instead. — [Nvidia blog](https://blogs.nvidia.com/blog/performance-per-watt-ai-infrastructure-efficiency/)

### Gaps
- I could not find a free SemiAnalysis article on gigawatt datacentre PUE values or measured on-site fuel use, and no SemiAnalysis emission figures for any site.
- The full text of the "behind-the-meter" Part 1 and "grid constraints" posts was not read (paywall or snippet only).
- I could not confirm whether InferenceX publishes a bulk data export licence statement separate from the repo licence. The site footer says "All rights reserved", while the repo is Apache-2.0. Treat the repo-hosted results as Apache-2.0, and confirm before redistributing data scraped from the dashboard API.
