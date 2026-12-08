# Non-SemiAnalysis data sources for LLM serving performance, pricing, token volumes, model size and hardware (as of 8 Dec 2026)

Scope: sources that could feed grams-per-token, which estimates per-request CO2e as J/token × PUE × grid intensity plus embodied carbon. Our weak inputs are (W1) serving concurrency, batch and utilisation per provider; (W2) the GPU or accelerator each provider uses; (W3) parameter counts for closed models; (W4) token volumes by model and provider; (W5) per-provider throughput and latency as a load proxy. These sources sit alongside the ones we already use: SemiAnalysis InferenceX, ML.ENERGY v3, MLPerf Power, TokenPowerBench and the OpenRouter models/endpoints API.

Research budget: about 15 searches and fetches. Items marked "unverified" are reported in search snippets or secondary sources but were not confirmed on a primary page.

## Q1. Provider-level performance and price benchmarks (Artificial Analysis, OpenRouter, Hugging Face, LLMPerf, Martian, Unify, Vellum)

### Takeaway
Artificial Analysis is the strongest independent source for per-provider throughput and latency (W5) and now publishes measured-power hardware benchmarks (AA-AgentPerf). However, provider-level data is only on the paid Commercial tier, and redistribution rights need a contract. OpenRouter's own live per-endpoint throughput and latency percentiles are the cheapest W5 signal we can redistribute. LLMPerf is effectively dead. I found no usable current data from Martian, Unify or Vellum.

### Cited Findings
**Artificial Analysis (AA): serverless API performance benchmarks**
- Metrics: output speed (tokens/s, including reasoning tokens, over the full request including TTFT), time to first token (TTFT), time to first answer token, end-to-end time, endpoint error rate and cache hit rate. — [AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)
- Cadence and method: each endpoint is tested every 6 hours (every 18 hours for deprecated models). Each run reports the median of its samples, and the headline figure averages those run medians over the past 5 days. — [AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)
- Workloads: about 1k, 10k and 100k input tokens, plus a multi-turn agentic workload. All are run under concurrent load, but the concurrency level is not disclosed. — [AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)
- All tests run from a single region, Google Cloud Run us-central1, which may bias results by provider location. — [AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)
- Integrity terms: providers must serve AA traffic on the same public configuration as ordinary developers. AA can delist providers that do not, or publicly disclose non-representative performance. — [AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)
- The page does not cover energy. — [AA methodology](https://artificialanalysis.ai/methodology/performance-benchmarking)

**Artificial Analysis Data API: access and licence**
| Tier | What you get | Requests per 24 h |
|---|---|---|
| Free | Language-model list with headline indices, median performance and input/output prices | 100 |
| Pro | Model detail, full pricing, percentiles | 500 |
| Commercial (by contract) | Provider-level data, performance over time, raw measurements | Custom |

- Attribution is required on every tier ("a visible byline or footer link is sufficient"). Use is governed by the Terms of Use and Data Platform Terms. For redistribution rights you must contact AA. — [AA Data API docs](https://artificialanalysis.ai/data-api/docs)
- Free tier is internal use only, with attribution. Commercial redistribution requires the Commercial package. This is per a search snippet of the Data API page and was not re-confirmed on fetch. — [AA Data API](https://artificialanalysis.ai/data-api)
- **Time-sensitive:** the `performance`, `series` and `measurements` fields are being replaced by `performance_v3`, `series_v3` and `measurements_v3`. The old fields return null from **10 December 2026**. — [AA Data API docs](https://artificialanalysis.ai/data-api/docs)
- AA benchmark scores and pricing are also re-served through OpenRouter's `/api/v1/benchmarks`, with the citation "Source: Artificial Analysis (artificialanalysis.ai) via OpenRouter". — [OpenRouter Data API](https://openrouter.ai/docs/cookbook/administration/data-api.md)

**Artificial Analysis: hardware benchmarks (AA-AgentPerf, and the earlier AA-SLT)**
- AA-AgentPerf launched 12 June 2026. It replays real coding-agent trajectories of up to 200 turns: input 5k–131k tokens (mean about 27k), output median about 150 tokens (P95 about 2k). The headline metric is **agents per megawatt of measured power**. It also reports maximum concurrent agents per accelerator and per system, P25 per-agent output speed and P95 TTFT. — [AA-AgentPerf](https://artificialanalysis.ai/articles/aa-agentperf)
- Power measured: GPU die plus HBM only. It excludes CPU, networking and cooling, and is measured rather than taken from TDP. — [AA-AgentPerf](https://artificialanalysis.ai/articles/aa-agentperf)
- Launch coverage: DeepSeek V4 Pro on GB300 NVL72, B300 x8, H200 x8 and MI355X x8. gpt-oss-120b is listed as "coming soon".
  - Speed tiers for DeepSeek V4 Pro: 20, 60 and 180 tok/s per agent, with P95 TTFT of at most 10 s, 5 s and 3 s.
  - NVIDIA submitted the B300 and GB300 configurations. AA built the H200 and MI355X configurations, which may therefore have headroom left.
  - Text gives no numeric agents/MW values (they appear only in charts) and no licence statement.
  — [AA-AgentPerf](https://artificialanalysis.ai/articles/aa-agentperf)
- Vendor claim, not checked on AA's own page: Vera Rubin NVL72 delivers up to about 5.7x the throughput per MW of GB300 NVL72 on AgentPerf (October 2026). — [NVIDIA blog](https://blogs.nvidia.com/blog/nvidia-blackwell-agentperf-artificial-analysis)
- Earlier AA-SLT (System Load Test, 2025) measured 8xH100, 8xH200 and 8xMI300X on DeepSeek R1 and Llama 4 Maverick. — [AA article, June 2025](https://artificialanalysis.ai/ja/articles/independent-analysis-of-leading-gpus-amd-nvidia) (via search snippet)

**OpenRouter: live per-endpoint performance**
- OpenRouter tracks latency and throughput per model and provider as p50, p75, p90 and p99 over a rolling 5-minute window, measured on real routed traffic. Results appear on each model page's Performance tab. — [OpenRouter latency & performance](https://openrouter.ai/docs/features/latency-and-performance); [for providers](https://openrouter.ai/docs/guides/community/for-providers.md)
- Uptime = successful requests ÷ total requests, excluding user errors. — [for providers](https://openrouter.ai/docs/guides/community/for-providers.md)
- The SDK exposes an endpoint-performance object for the last 30 minutes, keyed by workload type. — [OpenRouter SDK docs](https://openrouter.ai/docs/client-sdks/python/components/perflast30mbyworkload.md)
- The provider-wide stats endpoint `/api/v1/providers/{slug}/endpoints` is restricted to the provider's owners and admins, so we cannot use it. — [OpenRouter API ref](https://openrouter.ai/docs/api/api-reference/providers/list-a-providers-endpoints-with-provider-wide-stats)

**Hugging Face Inference Providers**
- The `inferenceProviderMapping` field on model info lists which providers serve a Hub model, with status and the provider-specific model ID.
- Default routing picks the "fastest" provider, meaning highest tokens/s.
- Billing is at provider rates with no markup.
- No official per-provider latency or throughput figures were found. A community Space lists such numbers, which are unverified.
— [HF Inference Providers docs](https://huggingface.co/docs/inference-providers); [Hub API](https://huggingface.co/docs/inference-providers/hub-api)

**LLMPerf (Anyscale)**
- Launched December 2023 as a weekly provider leaderboard. — [Anyscale blog](https://www.anyscale.com/blog/comparing-llm-performance-introducing-the-open-source-leaderboard-for-llm)
- The tooling is reported as archived, with aiperf, vllm-bench and GuideLLM suggested as replacements. This comes from a secondary source; I found no Anyscale notice. — [DEV post](https://dev.to/wheynelau/llmperf-is-archived-alternatives-for-llm-benchmarking-2hae)

### Inferences
- **W5, high (AA):** AA's 6-hourly, multi-length speed and TTFT per provider endpoint is the best independent load proxy. Free and Pro give model-level medians only, so per-provider data probably needs a Commercial contract.
  - Integration idea: get a Commercial quote. Failing that, use the free tier's median output speed per model as a fleet baseline. Then compute each OpenRouter endpoint's speed relative to the AA median as a utilisation or batching signal. Slower than median suggests a larger batch, so lower J/token but higher latency.
  - Publish only derived ratios, with AA attribution, unless the contract allows raw redistribution.
  - Migrate any AA client code to the `_v3` fields before 10 Dec 2026.
- **W1 and W2, high (AgentPerf):** AgentPerf is the first independent benchmark pairing measured accelerator power with concurrency at fixed per-user speed tiers, for GB300, B300, H200 and MI355X.
  - Concurrent agents per MW at a given tok/s tier converts directly to J/output-token: P_MW ÷ (agents × tok/s).
  - Integration idea: digitise or license the agents/MW chart. Use it as an agentic-workload calibration band next to InferenceX, mapping each provider's observed OpenRouter tok/s to the nearest tier.
  - Caveat: power is GPU+HBM only, so host, network and cooling overhead must be added. This is like MLPerf's system-level vs. TokenPowerBench's GPU-level split.
- **W5, high (OpenRouter live percentiles):** these are the only per-provider throughput and latency numbers measured on actual production traffic. We already call the endpoints API, so the gap is in mining the throughput and latency percentiles over time.
  - Integration idea: log p50 throughput per endpoint hourly. Sustained drops in tok/s at constant model and provider indicate rising load, which means larger batches and lower J/token per request.
- **W2, low (Hugging Face):** HF only maps which providers serve which open models, which is useful for cross-checking OpenRouter's provider lists. It gives no hardware or performance data.

### Gaps
- Martian, Unify and Vellum: searches returned nothing on current benchmark data or status, so I could not assess them. Unify's public benchmark dashboard (2024) may no longer exist (unverified).
- I could not fetch AA's Terms of Use or Data Platform Terms text, so the exact rights to redistribute derived numbers such as ratios and fitted coefficients are unconfirmed.
- No source discloses which GPU each provider uses (W2), except AA hardware results where the vendor is named. W2 remains largely unfilled by these sources.
- AA's concurrency level for serverless tests is undisclosed.

## Q2. Token volumes by model and provider (OpenRouter rankings, a16z/OpenRouter study)

### Takeaway
OpenRouter's Data API now publishes daily token totals for the top 50 models under **CC BY 4.0**. This makes it the cleanest redistributable source for W4 at model level, but there is no provider breakdown and no prompt vs. completion split. The a16z/OpenRouter "State of AI" study gives 2025 context only, not a live feed.

### Cited Findings
**OpenRouter Data API**
| Endpoint | Contents | Notes |
|---|---|---|
| `/api/v1/datasets/rankings-daily` | Top 50 public models per day by `total_tokens` (prompt + completion combined), plus an aggregated `other` row | Fields: `date`, `model_permaslug`, `total_tokens`. History from 2025-01-01, max 366-day span per query |
| `/api/v1/datasets/app-rankings` | Top apps by tokens and requests | |
| `/api/v1/benchmarks` | Benchmark scores from AA, Design Arena and OpenRouter | |
| `/api/v1/classifications/task` | Token and usage share by task | Trailing 7 days, shares only, no absolute volumes |

- No provider field and no reasoning-token split. — [OpenRouter Data API](https://openrouter.ai/docs/cookbook/administration/data-api.md)
- Licence: "Data returned by the Data API is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0)." Citation: "Source: OpenRouter (openrouter.ai/rankings), as of <meta.as_of>". Add "Licensed under CC BY 4.0" when republishing data, and keep the `meta` block because snapshots can be restated. Per-user and per-customer data are excluded. — [OpenRouter Data API](https://openrouter.ai/docs/cookbook/administration/data-api.md)
- Access needs any valid API key. Rate limits are 30 requests/min and 500/day. — [OpenRouter rankings-daily ref](https://openrouter.ai/docs/api/api-reference/datasets/get-rankings-daily)
- Caveat: token counts use each upstream provider's tokenizer, so tokens are not comparable across rows. — [OpenRouter rankings-daily ref](https://openrouter.ai/docs/api/api-reference/datasets/get-rankings-daily) (via search snippet)

**a16z/OpenRouter "State of AI" study**
- Published December 2025, arXiv 2601.10088. It analyses more than 100 trillion tokens of OpenRouter usage. — [a16z](https://a16z.com/state-of-ai/); [arXiv](https://arxiv.org/abs/2601.10088)
- OpenRouter grew from about 10T tokens/year to over 100T by mid-2025. — [a16z](https://a16z.com/state-of-ai/)
- Categorisation used about a 0.25% sample of traffic, and the authors had no prompt access. — [OpenRouter PDF](https://openrouter.ai/assets/State-of-AI.pdf)
- Reported finding: Chinese open-weight models rose from about 1.2% to nearly 30% share. This is from a secondary source and was not verified in the PDF. — [CryptoBriefing](https://cryptobriefing.com/openrouter-100-trillion-token-study/)
- I found no 2026 edition (unverified either way).

### Inferences
- **W4, high (model level), CC BY 4.0, redistributable:**
  - Integration idea 1: pull rankings-daily nightly and compute traffic-weighted fleet averages, giving "gCO2e per 1M OpenRouter tokens" for the top 50 models.
  - Integration idea 2: weight the embodied-carbon amortisation by model popularity.
  - Integration idea 3: drive the scenario mix in the Pareto study.
  - Store `meta.as_of` alongside every derived figure.
- **W4 at provider level:** not filled. One option is to approximate the provider split from OpenRouter routing defaults (price, throughput and uptime weighting) combined with per-endpoint uptime. This would be a modelled assumption, not data.
- **Low:** the task-classification shares give a coarse workload mix (for example, coding is agentic and long-input). This can choose between AgentPerf-type and chat-type energy bands.

### Gaps
- No public per-provider token volumes from OpenRouter or anyone else.
- No prompt vs. completion split. Because prefill and decode energy differ, we must assume a ratio. The State of AI report may contain aggregate prompt:completion ratios; not checked.

## Q3. Model sizes, hardware fleets and energy-per-query estimates (Epoch AI, plus 2026 closed-model size estimates)

### Takeaway
Epoch AI publishes hardware, GPU-cluster, data-centre and model datasets under **CC BY 4.0** as downloadable CSVs. These are excellent for embodied carbon, accelerator specs and fleet context. However, Epoch publishes no per-provider serving data and no up-to-date closed-model parameter counts. 2026 closed-model size estimates exist (from knowledge probes and price/throughput economics), but they are contested, with roughly 2x to 7x disagreement, so treat them as wide bands only.

### Cited Findings
**Epoch AI datasets**
- Licence: CC BY 4.0 ("free to use, distribute, and reproduce provided the source and authors are credited"). — [Epoch GPU clusters](https://epoch.ai/data/gpu-clusters); [Epoch AI energy overview](https://epoch.ai/publications/ai-energy)
- GPU clusters: 500+ clusters. Chinese entries are anonymised and rounded to one significant figure. CSV at epoch.ai/data/gpu_clusters.csv, reportedly refreshed daily (unverified). — [Epoch GPU clusters](https://epoch.ai/data/gpu-clusters); [Epoch llms.txt](https://epoch.ai/llms.txt)
- ML hardware: 170–180+ accelerators with power draw and GFLOP/J efficiency (sources differ on the count). CSV at epoch.ai/data/ml_hardware.csv. — [Epoch ML hardware](https://epoch.ai/data/machine-learning-hardware); [Epoch AI energy overview](https://epoch.ai/publications/ai-energy)
- AI data centres: CSV or ZIP bundle, CC BY. Examples: Meta Hyperion phase 1 at 1.7 GW by early 2028; xAI Colossus 1 at 140 MW. — [Epoch AI data centers](https://epoch.ai/data/ai-data-centers); [Epoch AI energy overview](https://epoch.ai/publications/ai-energy)

**Epoch energy-per-query estimates**
- Original estimate (February 2025): about 0.3 Wh per typical GPT-4o ChatGPT query. — [Epoch Gradient Update](https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use)
- Updated estimate (overview page updated 14 July 2026): about 0.6 Wh per free-chatbot response to a 100-word prompt, *including a share of model development*. Agent workloads such as Claude Code use "substantially more" energy, but no figure is given. Some numbers on this page come from non-Epoch sources (IEA, EIA, LBNL), which the CC BY licence may not cover. — [Epoch AI energy overview](https://epoch.ai/publications/ai-energy)
- Epoch's agent-population piece gives hourly agent costs for named 2026 frontier models from a TraceLab dataset, with Claude prices dated August 2026. I saw this only in a snippet and did not verify it. Some model names in the snippet could not be verified. — [Epoch](https://epoch.ai/publications/estimating-the-agent-population)

**Closed-model size estimates (2026)**
- "Incompressible Knowledge Probes" (arXiv 2604.24827, April 2026) fits factual-recall accuracy against parameter count on open models, then inverts the fit for closed models. — [arXiv](https://arxiv.org/abs/2604.24827)
  - The same paper describes Epoch's price/throughput inference-economics approach as carrying roughly 2x or more uncertainty. — [arXiv](https://arxiv.org/html/2604.24827v1) (via search snippet)
  - A LessWrong critique reports that after methodological corrections, the top proprietary estimate fell from about 10T to about 1.5T parameters, and concludes the method is not yet reliable. — [LessWrong](https://www.lesswrong.com/posts/veFMEzDDyWaer2Sms/sanity-checking-incompressible-knowledge-probes)
- lhl/frontier-llm-token-unit-economics (GitHub, January 2026 with an April 2026 update queue) gives "informed estimates", not confirmed specs. The repo shows no licence. — [GitHub](https://github.com/lhl/frontier-llm-token-unit-economics)

| Model | Total params | Active params |
|---|---|---|
| GPT-5.2 | 1.5–2.5T | 200–400B |
| Claude Opus 4.5 | 200–400B | 150–400B |
| Claude Sonnet 4.5 | 70–150B | 50–150B |
| Gemini 2.5 Pro | 1–2T | 100–300B |

  - The repo also cites knowledge-probe estimates of about 1.0T for GPT-5.4 and about 2.2T for GPT-5.4 Pro.
- A Baidu Cloud article gives a throughput-calibrated estimate of 1.5–2.5T total parameters for one closed model, explicitly not vendor figures. — [Baidu Cloud](https://intl.cloud.baidu.com/en/article/11531574)

### Inferences
- **W2 and embodied carbon, high (Epoch ML hardware CSV):** integration idea is to use its power draw and efficiency fields as an independent cross-check for our accelerator TDP and embodied tables. It is CC BY, so derived numbers can be redistributed with credit.
- **W2 context, medium (GPU clusters and data-centre CSVs):** these give operator → site → chip type and MW. Integration idea: where a provider is the operator (for example, hyperscalers, xAI), use them as a prior for accelerator mix and location, and so for grid region. They do not map serverless API providers to hardware.
- **W3, medium-low (closed-model sizes):** integration idea is to keep closed-model size as a *band* (low/central/high) and propagate it as uncertainty rather than as a point value.
  - Source the band from at least two independent methods: knowledge probes, and price/throughput economics using AA speeds and our InferenceX J/token curves.
  - Disagreements of 2x to 7x between methods (for example, 10T vs. 1.5T after correction) argue against any single estimate.
- **Validation, medium (Epoch Wh/query):** Epoch's 0.3–0.6 Wh/query (the 0.6 includes amortised development) is a sanity anchor for our per-request outputs on short chat prompts. Compare like for like: inference-only vs. including development.

### Gaps
- I found no Epoch dataset of closed-model parameter counts or of serving hardware per API provider.
- I did not obtain primary text for the IKP paper's final closed-model numbers.
- The lhl repo has no licence, so do not redistribute its numbers; cite them as context only.

## Q4. MLCommons (MLPerf Inference v6.x, Power, Client), Hugging Face AI Energy Score, LMArena

### Takeaway
MLPerf Inference ran v6.0 (April 2026) and v6.1 (September 2026) with record participation. Press coverage reported no power results for either round, so whether any v6.x Power submissions exist must be checked on the MLCommons results site. AI Energy Score is open but updates only about every 6 months and covers self-hosted open models, not providers. LMArena offers quality, not serving data.

### Cited Findings
**MLPerf Inference**
- v6.0, released 1 April 2026: 24 submitters. Added Qwen3-VL-235B-A22B, gpt-oss-120b and Wan2.2. Multi-node submissions rose 30%. — [HPCwire](https://www.hpcwire.com/?p=189905); [AMD ROCm](https://rocm.blogs.amd.com/artificial-intelligence/mlperf-inference-v6.0/README.html)
- v6.1, released 16 September 2026: 30 organisations and 486 results. Added end-to-end RAG and edge agentic tests. Largest system was 512 accelerators. First Vera Rubin NVL72 results (preview). — [HPCwire](https://www.hpcwire.com/off-the-wire/mlcommons-sets-participation-record-with-new-mlperf-inference-v6-1-benchmark-results/); [StorageReview](https://www.storagereview.com/news/mlperf-inference-v6-1-5-7x-per-accelerator-gains-a-512-gpu-run-and-vera-rubins-first-peer-reviewed-numbers)
- Coverage of both rounds mentioned no measured-power results. — [StorageReview](https://www.storagereview.com/news/mlperf-inference-v6-1-5-7x-per-accelerator-gains-a-512-gpu-run-and-vera-rubins-first-peer-reviewed-numbers)

**Hugging Face AI Energy Score**
- v2 added reasoning models, with Neuralwatt as partner. It uses CodeCarbon and is hosted as an HF Space with a data folder. — [HF blog: AI Energy Score v2 (via aggregator)](https://www.plushcap.com/content/huggingface/blog/huggingface-ai-energy-score-v2-refreshed-leaderboard-now-with-reasoning); [HF Space data](https://huggingface.co/spaces/AIEnergyScore/Leaderboard/tree/main/data/energy)
- The leaderboard updates about every 6 months, and star ratings are recalibrated at each update. — [HF blog: AI Energy Score v2 (via aggregator)](https://www.plushcap.com/content/huggingface/blog/huggingface-ai-energy-score-v2-refreshed-leaderboard-now-with-reasoning)

### Inferences
- **Validation, medium (MLPerf v6.x):** new models (gpt-oss-120b, Qwen3-VL, DeepSeek-R1) and new hardware (MI355X, MI350P, GB300, Vera Rubin) widen our throughput coverage. If the visualiser has v6.x Power rows, integration idea: extend our MLPerf ingestion to v6.0 and v6.1 Power rows. Otherwise use performance rows only, with a power model applied.
  - The MLPerf Client benchmark (on-device) is out of scope for cloud serving; not researched further.
- **Validation, low-medium (AI Energy Score):** it is GPU-only energy for open models at fixed batch on one hardware type (H100 in v1, assumed for v2, not verified). It is useful as an independent per-model ranking check against ML.ENERGY, but says nothing about W1, W2 or W5.
- **Model-quality axis, low (LMArena):** LMArena gives no serving, energy or token-volume data. It is useful only for the quality axis in routing. OpenRouter `/benchmarks` already gives AA indices under clearer terms.

### Gaps
- Whether v6.0 or v6.1 contain any Power-division LLM results (needs the mlcommons.org results tables).
- AI Energy Score: the date of the latest refresh, the hardware used for v2, and the licence of the Space data were not confirmed.
- LMArena data licence and API were not researched within budget.
- The AA hardware dashboard's numeric agents/MW values are not in page text (chart only).

## Summary table: usefulness for grams-per-token (my rating)

| Source | W1 batch/util | W2 hardware | W3 closed size | W4 tokens | W5 throughput/latency | Licence/redistribution |
|---|---|---|---|---|---|---|
| AA serverless benchmarks | Medium (indirect) | Low | Low | – | **High** | Attribution required; redistribution needs a Commercial contract |
| AA-AgentPerf | **High** (concurrency vs. measured power) | **High** (named systems) | – | – | Medium | No licence stated; ask AA |
| OpenRouter live endpoint perf | Medium (indirect) | – | – | – | **High** | Not explicitly licensed (the Data API CC BY covers datasets only) |
| OpenRouter Data API rankings | – | – | – | **High** (model level only) | – | **CC BY 4.0** |
| a16z/OpenRouter State of AI | – | – | – | Low (2025 context) | – | Report; cite only |
| Epoch hardware, clusters, data centres | – | **Medium** (embodied carbon/specs: High) | – | – | – | **CC BY 4.0** |
| Epoch energy/query | Validation | – | Low | – | – | CC BY 4.0 (Epoch parts only) |
| IKP paper / lhl repo / Baidu | – | – | Medium-low (wide bands) | – | – | arXiv; repo unlicensed |
| MLPerf v6.0/v6.1 | Low | Medium | – | – | – | MLCommons results (already ingested for earlier rounds) |
| HF AI Energy Score | – | – | – | – | – | Open Space; licence unverified |
| HF Inference Providers | – | Low | – | – | – | – |
| LLMPerf, Martian, Unify, Vellum, LMArena | – | – | – | – | Low or none found | – |
