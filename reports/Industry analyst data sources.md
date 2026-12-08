# Open trackers outrank paid analyst models

The best data for improving grams-per-token is mostly free and openly licensed. SemiAnalysis's paid institutional models are not. Six sources can go into the estimator now and be published under clear terms: **OpenRouter's Data API** (daily token volumes for the top 50 models, CC BY 4.0) ([OpenRouter Data API](https://openrouter.ai/docs/cookbook/administration/data-api.md)); **Epoch AI's data-centre, GPU-cluster and hardware CSVs** (CC BY) ([Epoch documentation](https://epoch.ai/data/data-centers-documentation)); **SemiAnalysis's open InferenceX layer** (Apache-2.0 data, but a GPL-3.0 `power_model`) ([InferenceX power_model README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)); **NVIDIA's ISO 14067 HGX B200 footprint** and **Google's TPU life-cycle analysis** for embodied carbon ([NVIDIA HGX B200 PCF](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf); [arXiv 2502.01671](https://arxiv.org/html/2502.01671v1)); and **Uptime and LBNL** PUE priors ([Uptime 2025 survey](https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025)). The single most valuable paid purchase is **Cleanview's Behind-the-Meter tracker**, which lists equipment make, model, count and tenant for each site of on-site gas ([Cleanview BTM tracker](https://cleanview.co/products/behind-the-meter-tracker)). SemiAnalysis's Datacenter Industry, Energy and Tokenomics models are the only products that fill our provider-site, on-site gas and token-volume inputs directly. But they are priced on request and publish no licence terms, so any numbers derived from them should be treated as unpublishable until a contract says otherwise ([Tokenomics Model](https://semianalysis.com/tokenomics-model/); [Datacenter Industry Model](https://semianalysis.com/datacenter-industry-model/)). No source, free or paid, maps an individual OpenRouter endpoint to a specific data centre or batch size. Analyst data can tighten the priors but cannot replace a curated, evidence-linked provider registry. On the code question: **PUE is not double-counted today**. Every InferenceX row with `basis: "gpu_tdp_provisioned"` is filtered out before it can enter an estimate, and PUE is applied once to chip-only or node-IT energy ([token_carbon.py](../token_carbon.py)).

## Provisioned InferenceX rows never reach the estimator, so PUE is applied once

SemiAnalysis defines two InferenceX energy bases. "Provisioned" J/token divides a facility power budget by token rate, *including* power delivery and cooling overhead. "Measured" J/token describes the chips alone. The site warns the two are "not interchangeable" ([InferenceX glossary](https://inferencex.semianalysis.com/glossary/energy-per-token)). Multiplying a provisioned figure by PUE would therefore count facility overhead twice.

The code shows that this does not happen. `data/inferencex_power.json` holds **79 rows across all models: 49 `gpu_measured`, 14 `both`, and 16 `gpu_tdp_provisioned`** ([inferencex_power.json](../data/inferencex_power.json)). The refresh script builds each basis differently ([refresh_inferencex.py](../scripts/refresh_inferencex.py)):

- **`gpu_measured` rows** compute J/token locally as `measuredGpuWatts / outputTputPerGpu`, which is chip-only.
- **`both` rows** add InferenceX's `itModeledJPerOutputToken`.
- **`gpu_tdp_provisioned` rows** come from the separate metric `y_gpuProvisionedJPerOutputToken`. They exist only for the dense Llama 3.3 70B "bridge" target, and the script's own comment describes them as "measured throughput + GPU TDP".

The single row picker `_pick_ix_row` starts with `cands = [r for r in rows if r.get("basis") != "gpu_tdp_provisioned"]`. All three empirical tiers call this function (same-model exact, scaled transfer, and architecture interpolation), so provisioned rows can never be selected ([token_carbon.py](../token_carbon.py)). The web constants export, the validation script and the disclosure study skip the same basis ([sync_web_constants.py](../scripts/sync_web_constants.py); [validate_model.py](../scripts/validate_model.py); [disclosure_study.py](../scripts/disclosure_study.py)). The rows that do get through are converted to IT energy in `_row_it_j`:

- `gpu_measured` rows are multiplied by `IT_TO_GPU_RATIO` (1.40, band 1.30–1.50).
- `both` rows use the modelled IT figure directly.

The function's docstring labels the result "IT J/out-tok (no PUE, no idle)". `footprint()` then multiplies by the provider's PUE band exactly once ([token_carbon.py](../token_carbon.py)).

Two residual risks remain, and the code cannot settle either:

- **The definition of `itModeledJPerOutputToken`.** SemiAnalysis's `power_model` can output "facility power through PUE" as well as all-in power per GPU ([power_model README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)). If the IT metric ever folded in facility overhead, the 14 `both` rows would double-count. The stored data argues against this: the per-row `it_to_gpu_ratio` runs **1.29 to 1.51**, which matches the 1.30–1.50 host-overhead band rather than host times PUE ([inferencex_power.json](../data/inferencex_power.json)). That is consistent with node IT only, but it does not prove it.
- **The `measured_to_tdp` band on provisioned rows (0.70/0.80/0.95).** Only the tests reference it ([test_calibration.py](../test_calibration.py)). If someone re-enables these rows, it is still unknown whether `y_gpuProvisioned…` is GPU-TDP-only or all-in provisioned, and so whether PUE must be divided out.

A one-line regression test should assert that no `gpu_tdp_provisioned` row reaches `footprint()`. The `_meta` block should also record each metric's facility-overhead status.

## SemiAnalysis sells the right fields under the wrong terms

SemiAnalysis has three tiers. The **open layer** includes the InferenceX benchmark repo and the agentx-harness traces (both Apache-2.0), the ClusterMAX audit CLI (Apache-2.0), the GPL-3.0 dashboard app, and the **GPL-3.0-only `power_model`** ([GitHub SemiAnalysisAI org](https://github.com/SemiAnalysisAI); [power_model README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)). The **newsletter** has free teaser sections and more than 341,000 subscribers ([Subscribe](https://newsletter.semianalysis.com/subscribe)). About **15 institutional models** are sold as "separate institutional engagements", priced on request, updated quarterly, and published with no licence terms ([Core Research](https://semianalysis.com/core-research/); [Tokenomics Model](https://semianalysis.com/tokenomics-model/)).

The open layer helps immediately:

- **InferenceX** already supplies our concurrency sweeps. It now covers TPUv7 Ironwood, Trainium3, Vera Rubin NVL72 and GB300, and adds more than 1,000 datapoints a week, each produced by a public GitHub Actions run ([InferenceX](https://inferencex.semianalysis.com/)). The site fetch returned an "unofficial deployment" disclaimer and an "All rights reserved" footer that conflict with the Apache-2.0 repo, so derived numbers should cite the repo-hosted results.
- **PowerX** measures CPU and host power by default on multi-node runs, including NVL72 Grace and AMD EPYC package power, since November 2026 ([InferenceX README](https://github.com/SemiAnalysisAI/InferenceX)). The `power_model` turns measured GPU watts into a chassis bill of materials that covers NICs, NVSwitch trays, fans, PSU loss, CPU and DRAM. That is exactly the evidence needed to replace our flat 1.40× IT-to-GPU ratio with a per-system figure. Because the code is GPL, run it as an external CLI or cite its published per-component wattages. Do not vendor it.
- **The agentx-harness** is a long-context, multi-turn agentic trace replayer "collected from over $3mil USD of traces" ([agentx-harness](https://github.com/SemiAnalysisAI/agentx-harness)). It gives Apache-licensed input/output length and prefix-reuse distributions for agentic workloads.

The paid models line up closely with our weak inputs:

| Model | What it covers | Weak inputs it fills | Notable gaps | Source |
|---|---|---|---|---|
| **Datacenter Industry Model** | More than 6,000 facilities, 2017–2032. Critical IT MW, operator and end customer (for example OpenAI, Anthropic), building-level training vs inference split, all-in power per accelerator | Provider hardware and data-centre site | No PUE field. No on-site generation field | [Datacenter Industry Model](https://semianalysis.com/datacenter-industry-model/) |
| **Energy Model** (US only) | "every disclosed onsite gas or fuel cell project at a US datacenter site", with OEM, MW and delivery timeline. Load "adjusted for PUE" across 60+ balancing authorities | On-site gas | Lists no emissions | [Energy Model](https://semianalysis.com/energy-model/) |
| **Tokenomics Model** | Token consumption by channel: in-app, API (ChatGPT, Claude, Qwen, DeepSeek, Llama) and token-native apps. Explicitly models GPT 5 and Sonnet 4 architectures on GB200, TPU v7 and Trainium 3 | Token volumes; closed-model size; lab-to-hardware mapping | Unknown whether volumes resolve to individual inference providers. Unconfirmed whether closed-model parameter counts are exposed | [Tokenomics Model](https://semianalysis.com/tokenomics-model/) |
| **Accelerator & HBM Model** | Foundry wafers by node, CoWoS wafers, HBM stacks, and shipments by 60+ buyers | Bottom-up embodied carbon; hardware by owner | No carbon data | [Accelerator & HBM Model](https://semianalysis.com/accelerator-hbm-model/) |
| **AI Cloud TCO Model** | $/M-token costs built on "all-in system power" | Implied utilisation assumptions (indirect) | No utilisation or PUE fields | [AI Cloud TCO](https://semianalysis.com/ai-cloud-tco-model/) |

None of these models states redistribution rights. Even the best of them gives fleet- or site-level estimates and never ties a specific OpenRouter endpoint to a building.

Some free SemiAnalysis sections are worth quoting directly. "How AI Labs Are Solving the Power Crisis" names several on-site gas deployments ([SemiAnalysis newsletter](https://newsletter.semianalysis.com/p/how-ai-labs-are-solving-the-power)):

- **Crusoe/OpenAI Abilene:** 360 MW nameplate of turbines.
- **xAI Colossus:** more than 500 MW of turbines.
- **Vantage Shackelford:** 2.3 GW of engines for 1.4 GW of IT.

The same article gives Bloom SOFC heat rates of 6,000–7,000 BTU/kWh. It also reports that Texas sites are overprovisioned **1.4–1.5×**. That is a design-capacity ratio, not an operational PUE, and must not be used as one. The GPU Pricing Index is published hourly, and its H100 composite is on Bloomberg as SAH100SC ([GPU Index](https://gpu-index.semianalysis.com/)). It is at best a utilisation-tightness proxy. ClusterMAX 3.0 tracks 323 GPU clouds and rates 77 ([ClusterMAX 3.0](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)), but SemiAnalysis reserves all rights to its ratings ([ClusterMAX](https://clustermax.ai/)) and its free material lists no per-provider GPU generations.

## CC-BY trackers and primary disclosures fill more gaps than any analyst

**Token volumes.** OpenRouter's `rankings-daily` endpoint publishes `date`, `model_permaslug` and `total_tokens` for the top 50 models each day, back to 1 January 2025, under CC BY 4.0. The required citation is "Source: OpenRouter (openrouter.ai/rankings), as of <meta.as_of>" ([OpenRouter Data API](https://openrouter.ai/docs/cookbook/administration/data-api.md)). It has three limits:

- No provider field.
- No split between prompt and completion tokens.
- Token counts use each upstream provider's tokenizer, so rows are not strictly comparable ([rankings-daily reference](https://openrouter.ai/docs/api/api-reference/datasets/get-rankings-daily)).

**Throughput and latency as a load proxy.** OpenRouter's live per-endpoint p50–p99 throughput and latency, measured on routed traffic, is the only production load signal we can observe ([OpenRouter latency docs](https://openrouter.ai/docs/features/latency-and-performance)). The Data API's CC BY grant does not explicitly cover it.

Artificial Analysis tests every endpoint every 6 hours from a single us-central1 region and does not disclose the concurrency it uses ([AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)). Its tiers differ:

- The free tier gives model-level medians only.
- Provider-level and raw measurements require a Commercial contract.
- Attribution is mandatory on every tier ([AA Data API docs](https://artificialanalysis.ai/data-api/docs)).
- The old `performance`, `series` and `measurements` fields return null from **10 December 2026**. No code in this repo calls AA yet, so nothing breaks.

**AA-AgentPerf** is the first independent benchmark that pairs measured power with concurrency at fixed per-agent speed tiers (20, 60 and 180 tok/s) on GB300, B300, H200 and MI355X ([AA-AgentPerf](https://artificialanalysis.ai/articles/aa-agentperf)). It has three caveats for us:

- Power covers GPU die plus HBM only, so host overhead and PUE must be added. Treat it like our `gpu_measured` rows.
- The agents-per-MW values appear only in charts.
- AA does not state a licence.

**Sites and hardware.** Epoch AI's Frontier Data Centers hub verifies campus capacity from satellite imagery and permits, and ships `data_centers.csv` under CC BY ([Epoch hub](https://epoch.ai/blog/introducing-the-frontier-data-centers-hub/); [Epoch documentation](https://epoch.ai/data/data-centers-documentation)). Its GPU-cluster dataset (500+ clusters) and ML-hardware dataset (power draw and GFLOP/J per accelerator) are also CC BY ([Epoch GPU clusters](https://epoch.ai/data/gpu-clusters); [Epoch ML hardware](https://epoch.ai/data/machine-learning-hardware)). Epoch's **AI Chip Owners** dataset gives installed base by owner and quarter ([Epoch AI Chip Owners methodology](https://epoch.ai/data/ai-chip-owners-documentation/methodology)), for example:

- **CoreWeave:** about 497k GPUs (about 781k H100-equivalents) at end-2025.
- **xAI:** about 550k H100e.

Its licence is not stated on the methodology page. It counts owned chips, which excludes the rented capacity that many OpenRouter hosts run on. TrendForce's free press releases put GPU servers at 69.7% and ASIC servers at 27.8% of 2026 AI-server shipments, with GB300 driving most of them ([TrendForce](https://www.trendforce.com/presscenter/news/20260120-12887.html)). That is enough to set a dated prior on the hardware mix of new capacity.

**On-site gas.** Cleanview's tracker lists 108 plants, about 116 GW, and 18,127 machines, with per-project fields for:

- tenant;
- nameplate MW;
- equipment make, model and count;
- status and expected online year.

Example: Williams's 521.4 MW Project Aquila for Meta. Pricing is "contact sales" and no licence is stated ([Cleanview BTM tracker](https://cleanview.co/products/behind-the-meter-tracker)). Its free Abilene page shows why the gas share must be dated. The turbines may serve as primary power until the grid connection is live and as backup afterwards ([Cleanview Stargate Abilene](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene)). MIT Technology Review, citing Cleanview, counts **4.9 GW** of behind-the-meter gas operating and **15.8 GW** under construction. It notes that few of these plants use efficient combined cycle ([MIT Technology Review](https://technologyreview.com/2026/11/24/1149622/data-centers-natural-gas)). EIA-860/860M generator inventories are the free, public-domain way to cross-check registered on-site turbines and engines of 1 MW or more ([EIA-860](https://www.eia.gov/electricity/data/eia860/)). This session did not re-verify their coverage of behind-the-meter plants.

**PUE.** Uptime's 2025 survey reports a weighted-average PUE of **1.54**, flat for six years, from 681 respondents ([Uptime 2025 survey](https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025)). A size-weighted figure of 1.36 and a 2026 figure of 1.52 appear only in snippets and need checking ([Uptime update 518](https://intelligence.uptimeinstitute.com/pdf-download/node/156402)). LBNL's 2025 Update (LBNL-2001758, June 2026) gives free US priors by data-centre class ([LBNL publication](https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025?stream=top)). IEA's Energy and AI datafile gives regional PUE under IEA terms, not CC BY ([IEA data product](https://www.iea.org/data-and-statistics/data-product/energy-and-ai)). The proposed mandatory **Form EIA-872** would collect facility-level energy from every US data centre of 1 MW or more. Comments close on 26 January 2027, and it is not yet known whether facility-level results will be published ([McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/12/eia-proposes-annual-survey-of-u-s-data-center-energy-consumption/)). Company disclosures fill in a few providers:

- **Crusoe** publishes a design PUE of 1.2–1.4 for Abilene ([Crusoe 2025 impact report](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report)).
- **CoreWeave** discloses more than 1 GW across 49 sites but no PUE ([CoreWeave 10-Q](https://s205.q4cdn.com/133937190/files/doc_financials/2026/q1/CoreWeave-1Q26-10-Q.pdf)).

**Embodied carbon.** NVIDIA's HGX B200 baseboard footprint is **2,274 kg CO2e**, of which HBM3E is **1,123 kg (49%)**. That implies about 0.78 kg per GB of HBM3E (1,123 kg over 1.44 TB) ([NVIDIA HGX B200 PCF](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf)). Google's TPU life-cycle analysis gives per-chip embodied values of **386–1,101 kg** that already include a host share and data-centre construction ([arXiv 2502.01671](https://arxiv.org/html/2502.01671v1)). Our table already carries B200 at 284 kg and extrapolated values for H200 through GB300 and the MI300-series. It has no TPU entry, and the Groq, Cerebras, SambaNova and Tenstorrent profiles have no embodied fields at all ([provider_hardware.json](../data/provider_hardware.json)). No AMD, Trainium, Groq or Cerebras product carbon footprint exists publicly ([AMD sustainability](https://www.amd.com/en/corporate/corporate-responsibility/data-center-sustainability.html)).

**Closed-model size.** Estimates disagree too much to use as point values. After methodological corrections, the top proprietary estimate from knowledge-probe methods fell from about 10T to about 1.5T parameters ([LessWrong critique](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes); [arXiv 2604.24827](https://arxiv.org/abs/2604.24827)). The most-cited range table sits in a repository with no licence ([lhl/frontier-llm-token-unit-economics](https://github.com/lhl/frontier-llm-token-unit-economics)).

**Utilisation.** Alibaba's 155,410-GPU trace finds a **median SM utilisation of 6% for online inference** ([OSDI'26 paper](https://cse.hkust.edu.hk/%7Eweiwa/papers/asi-osdi26.pdf)). That is a kernel-level metric. It justifies a wide idle-overhead upper bound but does not translate into a per-request allocation factor.

**Grid intensity.** Ember (CC BY) is the right offline fallback for countries outside EIA and ENTSO-E coverage ([Ember data](https://ember-energy.org/data/)). WattTime changed its default North America model on 18 March 2026, so requests should pin `model=` ([WattTime news](https://watttime.org/news-and-insights/author/admin/)).

## Ranked catalogue

The ranking weighs four things: how much uncertainty a source removes from the six weakest inputs, whether derived numbers can be published, cost, and integration effort. "Redistribute?" refers to numbers we derive, not raw data.

| Rank | Source | Contents | Access and cost | Licence / redistribute? | Weak inputs filled | Concrete integration step |
|---|---|---|---|---|---|---|
| 1 | OpenRouter Data API `rankings-daily` ([docs](https://openrouter.ai/docs/cookbook/administration/data-api.md)) | Daily `total_tokens`, top 50 models, from 2025-01-01 | Free with any API key; 500 requests/day | **CC BY 4.0, yes** with "as of" citation | Token volumes (model level) | Nightly CI job writes `data/openrouter_token_volumes.json` with `meta.as_of`. Weight the Pareto scenario mix and a "gCO2e per 1M OpenRouter tokens" fleet figure by it |
| 2 | InferenceX `power_model` + PowerX + agentx-harness ([README](https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model)) | Measured CPU/host power; per-component server BOM watts; agentic traces | Free | Data and traces Apache-2.0, yes. `power_model` code GPL-3.0, run externally only | Batch/concurrency; IT numerator (host overhead) | Replace the flat `IT_TO_GPU_RATIO` 1.40 with per-system ratios from PowerX multi-node rows. Add an agentic scenario from agentx length distributions. Record each metric's facility-overhead status in `_meta` |
| 3 | Epoch AI data centres, GPU clusters, ML hardware, AI Chip Owners ([docs](https://epoch.ai/data/data-centers-documentation)) | Site MW, owner/tenant, coordinates; chip power and efficiency; installed base by owner and quarter | Free CSV | **CC BY, yes** (Chip Owners licence unverified) | Provider hardware and site; embodied cross-check | Vendor the CSVs in `data/epoch/`. Join sites to grid zones by coordinate. Build `fleet_vintage_prior.json` by owner class and quarter for providers with unknown hardware |
| 4 | NVIDIA HGX B200 PCF + Google TPU LCA ([PCF](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf); [LCA](https://arxiv.org/html/2502.01671v1)) | Component-level kg CO2e; per-TPU cradle-to-grave | Free | Published facts, cite | Embodied emissions | Add a component model (`ic + hbm_kg_per_GB × HBM_GB + other`) behind the extrapolated H200/GB300/MI-series values. Add TPU entries that set `server_embodied_kg = 0`, because Google's figures already include the host |
| 5 | Cleanview BTM tracker ([tracker](https://cleanview.co/products/behind-the-meter-tracker)) | 108 plants with tenant, MW, equipment and status | Paid, contact sales; free per-site report pages | Unstated, assume no without contract | On-site gas | Request a quote with a publication clause. Meanwhile transcribe the free site pages into a dated `onsite_gen` table (MW by prime mover, online date) that drives the existing gas blend |
| 6 | Uptime survey + LBNL 2025 Update ([Uptime](https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025); [LBNL](https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025?stream=top)) | Global/regional PUE; US class-level PUE | Free (Uptime headline needs registration) | Cite; numbers are facts | PUE | Re-anchor `DEFAULT_PUE_BAND` high edge (1.56) to Uptime's 1.54 and `retail_colo` to LBNL class values, with source URLs in comments |
| 7 | AA-AgentPerf + AA Data API ([AgentPerf](https://artificialanalysis.ai/articles/aa-agentperf); [API](https://artificialanalysis.ai/data-api/docs)) | Agents/MW at fixed speed tiers; 6-hourly per-endpoint speed and TTFT | Free/Pro model level; Commercial for provider level | Attribution required; redistribution by contract | Batch/concurrency; hardware | Digitise or license the agents/MW chart as an agentic calibration band (×1.30–1.50 host, then PUE). Use free-tier median speed as a baseline for endpoint-relative load ratios |
| 8 | OpenRouter live endpoint percentiles ([docs](https://openrouter.ai/docs/features/latency-and-performance)) | p50–p99 throughput and latency per endpoint | Free | Not explicitly licensed; publish derived ratios only | Utilisation proxy | Log hourly p50 tok/s per endpoint. Feed the router a "load state" feature, not an energy multiplier, until it is validated |
| 9 | SemiAnalysis Datacenter Industry Model ([page](https://semianalysis.com/datacenter-industry-model/)) | 6,000+ facilities with operator, end customer and inference split | Paid, price on request | No terms published; assume internal only | Provider site; hardware | Use internally to set zone weights in `provider_zones.json`. Publish only the resulting zone distribution if the contract allows |
| 10 | SemiAnalysis Energy Model ([page](https://semianalysis.com/energy-model/)) | Every disclosed US on-site gas project with OEM and MW | Paid, price on request | No terms published | On-site gas (US) | Alternative to Cleanview. Buy one, not both |
| 11 | SemiAnalysis Tokenomics Model ([page](https://semianalysis.com/tokenomics-model/)) | Tokens by channel and lab; closed-model architectures on fleets | Paid, price on request | No terms published | Token volumes (lab level); closed-model size | Only worth buying if a contract permits publishing derived volume shares. Otherwise OpenRouter plus size bands suffice |
| 12 | Company disclosures: Crusoe, CoreWeave, Groq, Cerebras ([Crusoe](https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report); [Cerebras](https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s)) | Sites, design PUE, power strategy | Free | Facts, cite | Site; PUE | Add evidence URL, date and confidence tier per entry in `provider_zones.json` and `provider_hardware.json` |
| 13 | EIA-860M ([EIA](https://www.eia.gov/electricity/data/eia860/)) and proposed EIA-872 ([alert](https://www.mcguirewoods.com/client-resources/alerts/2026/12/eia-proposes-annual-survey-of-u-s-data-center-energy-consumption/)) | Registered generators; future facility energy | Free, public domain | Yes | On-site gas; future PUE | Monthly CI spatial join of gas-turbine, internal-combustion and fuel-cell generators to Epoch site coordinates within about 2 km. Track the EIA-872 docket |
| 14 | Ember / Electricity Maps / WattTime ([WattTime](https://www.watttime.org/marginal-emissions-methodology/); [Ember](https://ember-energy.org/data/)) | Grid intensity, average and marginal | Ember free; others free tier plus paid | Ember CC BY; others by contract | Grid intensity | Pin the WattTime model version in provenance. Use Ember for Saudi, Australian and Canadian zones |
| 15 | TrendForce, Omdia, DIGITIMES, Accelerator & HBM Model ([TrendForce](https://www.trendforce.com/presscenter/news/20260828-13204.html); [Accelerator model](https://semianalysis.com/accelerator-hbm-model/)) | Shipments and generation mix; wafer and HBM activity data | Press free; reports paid, prices not public | Cite press only | Hardware mix of new capacity; embodied activity data | Use TrendForce's 2026 GPU/ASIC split to weight the vintage prior for capacity added in 2026 |
| 16 | Closed-model size estimates ([IKP](https://arxiv.org/abs/2604.24827); [lhl](https://github.com/lhl/frontier-llm-token-unit-economics)) | Parameter estimates | Free | arXiv cite; lhl unlicensed, do not redistribute | Closed-model size | Keep size as a low/central/high band triangulated from at least two methods |
| 17 | GPU rental indices, ClusterMAX ([GPU Index](https://gpu-index.semianalysis.com/); [Ornn](https://data.ornn.com/)) | $/GPU-h; neocloud ratings | Headline free | Cite only | Utilisation context; lifetime sanity check | Context only. Rising 2026 H100 rents support keeping the 4–6-year lifetime band |

## Integration plan in four steps, free sources first

**Step one, this sprint: protect correctness and add zero-cost data.**

- Add the regression test that no `gpu_tdp_provisioned` row reaches `footprint()`, and annotate each InferenceX metric's facility-overhead status in `data/inferencex_power.json`. That closes the only PUE double-counting path the glossary implies ([InferenceX glossary](https://inferencex.semianalysis.com/glossary/energy-per-token)).
- Start the nightly OpenRouter `rankings-daily` pull. It is CC BY 4.0 and needs only an API key ([OpenRouter Data API](https://openrouter.ai/docs/cookbook/administration/data-api.md)).
- Add TPU embodied entries from Google's life-cycle analysis with no separate server term ([arXiv 2502.01671](https://arxiv.org/html/2502.01671v1)).

**Step two, next month: replace flat ratios and point priors.**

- Derive per-system IT-to-GPU ratios from PowerX multi-node rows ([InferenceX README](https://github.com/SemiAnalysisAI/InferenceX)).
- Vendor Epoch's CSVs and build the fleet-vintage prior ([Epoch documentation](https://epoch.ai/data/data-centers-documentation)).
- Re-source the PUE class bands to Uptime and LBNL ([Uptime 2025 survey](https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025)).
- Transcribe Cleanview's free site pages into a dated on-site generation table ([Cleanview Stargate Abilene](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene)).

**Step three: give the router a load signal.**

- Log OpenRouter endpoint percentiles hourly ([OpenRouter latency docs](https://openrouter.ai/docs/features/latency-and-performance)).
- Digitise AgentPerf's agents-per-MW tiers as an agentic band ([AA-AgentPerf](https://artificialanalysis.ai/articles/aa-agentperf)).

This step targets the blind spot the earlier critique ranked highest: the router cannot observe serving load.

**Step four: decide on paid sources one at a time, and only with a publication clause.**

- **Cleanview or the SemiAnalysis Energy Model** for on-site gas. Buy one, not both.
- **SemiAnalysis Datacenter Industry Model** for site attribution.
- **AA Commercial** for provider-level speed data.

None of these vendors publishes prices or redistribution terms ([Cleanview BTM tracker](https://cleanview.co/products/behind-the-meter-tracker); [Datacenter Industry Model](https://semianalysis.com/datacenter-industry-model/); [AA Data API docs](https://artificialanalysis.ai/data-api/docs)). For an open estimator, a dataset whose derived numbers cannot be published is worth little beyond internal calibration. Write "may publish derived per-provider factors with attribution" into the request for quote.

## Conclusion

The research changes where effort should go. The expensive analyst products are strongest on fleet- and site-level questions: which lab runs where, and how many megawatts of gas sit behind the meter. Even they stop one step short of what a per-request estimator needs, which is the mapping from an OpenRouter endpoint to a building and a batch size. Meanwhile two things that once required analyst access now arrive free under CC BY: token-weighted traffic and site-level capacity. The highest-return move is to make the provenance of every input explicit — basis, facility-overhead status, licence and "as of" date. That lets free and paid sources be mixed without silent double-counting or licence violations.

The provisioned-versus-measured distinction also has a positive use beyond the double-counting risk. If SemiAnalysis publishes both bases for the same run, the ratio between them is an implied facility overhead for that rack design. That could become a hardware-specific PUE prior, independent of any operator's self-reported number. Wiring it in requires confirming the exact definitions of `itModeledJPerOutputToken` and `y_gpuProvisionedJPerOutputToken` with SemiAnalysis first.

## Sources

- OpenRouter Data API: https://openrouter.ai/docs/cookbook/administration/data-api.md
- OpenRouter rankings-daily reference: https://openrouter.ai/docs/api/api-reference/datasets/get-rankings-daily
- OpenRouter latency and performance: https://openrouter.ai/docs/features/latency-and-performance
- SemiAnalysis Tokenomics Model: https://semianalysis.com/tokenomics-model/
- SemiAnalysis Datacenter Industry Model: https://semianalysis.com/datacenter-industry-model/
- SemiAnalysis Energy Model: https://semianalysis.com/energy-model/
- SemiAnalysis AI Cloud TCO Model: https://semianalysis.com/ai-cloud-tco-model/
- SemiAnalysis Accelerator & HBM Model: https://semianalysis.com/accelerator-hbm-model/
- SemiAnalysis Core Research: https://semianalysis.com/core-research/
- SemiAnalysis newsletter subscribe page: https://newsletter.semianalysis.com/subscribe
- SemiAnalysis, How AI Labs Are Solving the Power Crisis: https://newsletter.semianalysis.com/p/how-ai-labs-are-solving-the-power
- SemiAnalysis ClusterMAX 3.0: https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard
- ClusterMAX: https://clustermax.ai/
- SemiAnalysis GPU Index: https://gpu-index.semianalysis.com/
- InferenceX site: https://inferencex.semianalysis.com/
- InferenceX glossary (energy per token): https://inferencex.semianalysis.com/glossary/energy-per-token
- InferenceX GitHub README: https://github.com/SemiAnalysisAI/InferenceX
- InferenceX power_model README: https://github.com/SemiAnalysisAI/InferenceX/tree/main/power_model
- SemiAnalysisAI GitHub org: https://github.com/SemiAnalysisAI
- agentx-harness: https://github.com/SemiAnalysisAI/agentx-harness
- Artificial Analysis methodology: https://artificialanalysis.ai/methodology/performance-benchmarking
- Artificial Analysis Data API docs: https://artificialanalysis.ai/data-api/docs
- AA-AgentPerf: https://artificialanalysis.ai/articles/aa-agentperf
- Epoch AI Frontier Data Centers hub: https://epoch.ai/blog/introducing-the-frontier-data-centers-hub/
- Epoch AI data-centres documentation: https://epoch.ai/data/data-centers-documentation
- Epoch AI GPU clusters: https://epoch.ai/data/gpu-clusters
- Epoch AI ML hardware: https://epoch.ai/data/machine-learning-hardware
- Epoch AI Chip Owners methodology: https://epoch.ai/data/ai-chip-owners-documentation/methodology
- TrendForce (Jan 2026): https://www.trendforce.com/presscenter/news/20260120-12887.html
- TrendForce (Aug 2026): https://www.trendforce.com/presscenter/news/20260828-13204.html
- Cleanview BTM tracker: https://cleanview.co/products/behind-the-meter-tracker
- Cleanview Stargate Abilene: https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene
- MIT Technology Review on data-centre gas: https://technologyreview.com/2026/11/24/1149622/data-centers-natural-gas
- EIA-860: https://www.eia.gov/electricity/data/eia860/
- McGuireWoods on EIA-872: https://www.mcguirewoods.com/client-resources/alerts/2026/12/eia-proposes-annual-survey-of-u-s-data-center-energy-consumption/
- Uptime Institute Global Data Center Survey 2025: https://intelligence.uptimeinstitute.com/resource/uptime-institute-global-data-center-survey-2025
- Uptime Institute update 518: https://intelligence.uptimeinstitute.com/pdf-download/node/156402
- LBNL 2025 Update: https://eta-publications.lbl.gov/publications/united-states-data-center-energy-2025?stream=top
- IEA Energy and AI data product: https://www.iea.org/data-and-statistics/data-product/energy-and-ai
- Crusoe 2025 impact report: https://www.crusoe.ai/resources/blog/crusoes-2025-impact-report
- CoreWeave Q1 2026 10-Q: https://s205.q4cdn.com/133937190/files/doc_financials/2026/q1/CoreWeave-1Q26-10-Q.pdf
- Cerebras six new data centres: https://www.cerebras.ai/press-release/cerebras-announces-six-new-ai-datacenters-across-north-america-and-europe-to-deliver-industry-s
- NVIDIA HGX B200 PCF Summary: https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf
- Google TPU LCA (arXiv 2502.01671): https://arxiv.org/html/2502.01671v1
- AMD data-centre sustainability: https://www.amd.com/en/corporate/corporate-responsibility/data-center-sustainability.html
- Incompressible Knowledge Probes (arXiv 2604.24827): https://arxiv.org/abs/2604.24827
- LessWrong critique of IKP: https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes
- lhl/frontier-llm-token-unit-economics: https://github.com/lhl/frontier-llm-token-unit-economics
- Alibaba ASI trace (OSDI'26): https://cse.hkust.edu.hk/%7Eweiwa/papers/asi-osdi26.pdf
- Ember data: https://ember-energy.org/data/
- WattTime marginal emissions methodology: https://www.watttime.org/marginal-emissions-methodology/
- WattTime news: https://watttime.org/news-and-insights/author/admin/
- Ornn Compute Price Index: https://data.ornn.com/
- Code: token_carbon.py (`_pick_ix_row`, `_row_it_j`, `footprint`, `PUE_CLASS_BANDS`): ../token_carbon.py
- Code: data/inferencex_power.json: ../data/inferencex_power.json
- Code: scripts/refresh_inferencex.py: ../scripts/refresh_inferencex.py
- Code: scripts/sync_web_constants.py: ../scripts/sync_web_constants.py
- Code: scripts/validate_model.py: ../scripts/validate_model.py
- Code: scripts/disclosure_study.py: ../scripts/disclosure_study.py
- Code: test_calibration.py: ../test_calibration.py
- Code: data/provider_hardware.json: ../data/provider_hardware.json
