# Google Cloud Vertex AI (now "Gemini platform") — open-weight models as managed APIs, by region; PUE and CFE per region

Research date: 2026-12-10. All Google doc pages read show "Last updated 2026-12-09 UTC". The old `cloud.google.com/vertex-ai/generative-ai/docs/...` URLs now 301-redirect to `docs.cloud.google.com/...`, and most model pages redirect again to `docs.cloud.google.com/gemini/platform/...`. Vertex AI generative AI docs are now branded "Gemini platform".

Method note: an AI summary of the locations page (WebFetch) wrongly said every open model was available in all regions. The tables only mark support with a CSS class (`compare-yes`), so the cells look empty as text. Every table below comes from parsing the raw HTML for that class, and the result was checked against each model's own page.

## Q1. Which regions serve each listed model as a managed (MaaS, pay-per-token) API?

### Takeaway
As of December 2026 the open-model MaaS catalogue is small. On 2026-10-21 Google retired most of the models on the list: Llama 3.3 70B, Qwen3 235B, DeepSeek R1/V3.1/V3.2, Kimi K2 Thinking, GLM 4.7/5, MiniMax M2 and gpt-oss-20b. The listed models (or close variants) still served:
- gpt-oss-120b: `global` endpoint only.
- GLM 5.2: `global` only.
- DeepSeek V4.1 Flash: `global` only.
- Gemma 4 26B A4B, a variant standing in for Gemma 3 27B: `global` only.
- Llama 4 Maverick: regional `us-east5` (Columbus, Ohio) only.
- Mistral Small 3.1: `us-central1` and `europe-west4`.

None of these is served from europe-north1, europe-west9, northamerica-northeast1/2, us-west1, southamerica-east1 or europe-west1.

### Cited Findings

**The current managed open-model catalogue**
- The "open models for MaaS" page lists exactly 7 managed open models:
  - DeepSeek-V4.1-Flash
  - DeepSeek-V4.1-Flash-1017
  - Gemma 4 26B A4B IT
  - GLM 5.2
  - gpt-oss 120B
  - Llama 4 Maverick 17B-128E
  - Llama 4 Scout 17B-16E

  Source: [Gemini platform open models for MaaS](https://docs.cloud.google.com/gemini/platform/models/maas/use-open-models)
- Mistral Small 3.1 (25.03) is listed as a *partner* model, not an open model. Other partner models in the same group: Mistral Medium 3, Mistral OCR, Mistral Large 24.07, Codestral. — [Locations page, partner models](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)

**Endpoint availability.** These are the `compare-yes` cells of the "Google Cloud open model endpoint locations" and "partner model endpoint locations" tables on the [Locations page](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations).

| Model (MaaS ID) | global | us / eu multi-region | Regional endpoints | Launch stage |
|---|---|---|---|---|
| gpt-oss-120b (`gpt-oss-120b-maas`) | Yes | No | none | GA, released 2025-08-13 |
| GLM 5.2 (`glm-5.2-maas`) | Yes | No | none | Preview, released 2026-08-24 |
| DeepSeek-V4.1-Flash / -1017 (`deepseek-v4.1-flash[-1017]-maas`) | Yes | No | none | Preview |
| Gemma 4 26B A4B IT (`gemma-4-26b-a4b-it-maas`) | Yes | No | none | Experimental, released 2026-04-03 |
| Llama 4 Maverick 17B-128E (also Scout 17B-16E) | No | No | us-east5 (Columbus) only | Preview (per the residency page) |
| Mistral Small 3.1 (25.03), partner model | No | No | us-central1 (Iowa), europe-west4 (Eemshaven, NL) | GA |

Each row is confirmed on the model's own page:
- gpt-oss-120b. Model availability: "Global: global". ML processing: "Multi-region: us". — [gpt-oss 120B page](https://docs.cloud.google.com/gemini/platform/models/maas/openai/gpt-oss-120b)
  - Conflict: the same page lists a quota for "us-central1: 131,072 maximum output". The locations table has no us-central1 tick. This is probably a leftover from before; treat it as stale.
- GLM 5.2. Availability: global. ML processing: "Global: global", so there is no residency commitment. — [GLM 5.2 page](https://docs.cloud.google.com/gemini/platform/models/maas/zaiorg/glm-52)
- Gemma 4 26B A4B IT. Availability: global. ML processing: "Multi-region: us". — [Gemma 4 26B A4B page](https://docs.cloud.google.com/gemini/platform/models/maas/google/gemma-4-26b-a4b-it)
- DeepSeek V4.1 Flash and V4.1 Flash-1017. Regions: "global". — [DeepSeek models page](https://docs.cloud.google.com/gemini/platform/models/maas/deepseek)
- Llama 4 Maverick. Availability: "United States us-east5". ML processing: "United States Multi-region". — [Llama 4 Maverick page](https://docs.cloud.google.com/gemini/platform/models/partner-models/llama/llama4-maverick)
- Llama overview. Only Llama 4 Maverick and Scout are now listed as managed Llama models. — [Fully-managed Llama models](https://docs.cloud.google.com/gemini/platform/models/partner-models/llama)
- Mistral Small 3.1. Availability: us-central1 and europe-west4. ML processing: US multi-region and EU multi-region. — [Mistral Small 3.1 page](https://docs.cloud.google.com/gemini/platform/models/partner-models/mistral/mistral-small-3-1)

**Retired models.** The [Open model deprecations page](https://docs.cloud.google.com/gemini/platform/models/deprecations/open-models) lists these as deprecated on 2026-07-21 and retired on 2026-10-21. After retirement, "API requests calling a retired model ID will fail".
- deepseek-r1-0528-maas
- deepseek-v3.1-maas
- deepseek-v3.2-maas
- deepseek-ocr-maas
- glm-4.7-maas
- glm-5-maas
- gpt-oss-20b-maas
- kimi-k2-thinking-maas
- llama-3.3-70b-instruct-maas
- minimax-m2-maas
- qwen3-235b-a22b-instruct-2507-maas
- qwen3-coder-480b-a35b-instruct-maas
- qwen3-next-80b-a3b-instruct-maas
- qwen3-next-80b-a3b-thinking-maas
- the two multilingual-e5 embedding models

Each of these has a "Self-deploy … in the model garden" alternative.

Other redirects:
- The old `.../maas/qwen`, `.../maas/kimi` and `.../maas/minimax` URLs now redirect to that deprecations page. Checked with curl against https://docs.cloud.google.com/vertex-ai/generative-ai/docs/maas/qwen.
- `.../maas/llama` returns 404.

**Self-deployed endpoints.** These exist for every retired model: "Self-deploy X in the model garden". They are dedicated, not pay-per-token, and are out of scope here. — [Open model deprecations](https://docs.cloud.google.com/gemini/platform/models/deprecations/open-models)

**Per-model status against the list**

| Requested model | Status on Vertex MaaS (Dec 2026) |
|---|---|
| Llama 3.1 8B | Not served. Not on current pages. |
| Qwen3 14B | Not served. |
| Mistral Small 3.1 24B | Served: us-central1, europe-west4. |
| Gemma 3 27B | Not served. Closest is Gemma 4 26B A4B (global only). |
| Qwen3 32B | Not served. |
| Llama 3.3 70B | Retired 2026-10-21. |
| Llama 3.1 405B | Not served. No managed listing and no entry on the current deprecation pages. It was retired earlier and the date was not found. |
| Llama 4 Maverick | Served: us-east5 only. |
| Qwen3 235B A22B | Retired 2026-10-21. |
| Qwen3.5 397B A17B | Never listed on the current pages. |
| DeepSeek V3 / R1 / V3.1 / V3.2 | Retired 2026-10-21. Successor DeepSeek-V4.1-Flash is global only. |
| Kimi K2 / K2.5 | Kimi K2 Thinking retired 2026-10-21. No K2.5 listing. |
| GLM 4.x / 5 | GLM 4.7 and GLM 5 retired 2026-10-21. GLM 5.2 is served, global only. |
| MiniMax M2 / M2.5 | M2 retired 2026-10-21. No M2.5 listing. |
| gpt-oss-120b | Served: global only (ML processing in the US). |

**Clean regions.** None of the open or Mistral MaaS models is ticked for any of these regions:

| Region | Location |
|---|---|
| europe-north1 | Finland |
| europe-west9 | Paris |
| northamerica-northeast1 | Montréal |
| us-west1 | Oregon |
| southamerica-east1 | São Paulo |
| europe-west1 | Belgium |

northamerica-northeast2 (Toronto) does not appear in the table columns at all. — [Locations page](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)

### Inferences
- For token-trace, Google MaaS open-model traffic comes from three sources:
  - (a) the "global" endpoint. For gpt-oss-120b and Gemma 4 the commitment is US multi-region processing. For GLM 5.2 and DeepSeek V4.1 there is no commitment at all.
  - (b) us-east5, for Llama 4.
  - (c) us-central1 or europe-west4, for Mistral Small 3.1.
- The repo's existing tags fit this well:
  - us-east5 matches Llama 4.
  - "us" for global-but-US-processed models is defensible.
  - eu/europe-west1 is not used by any open model at Google. The EU option for Mistral is europe-west4 (Netherlands), not europe-west1.
- OpenRouter's "Google Vertex" provider entries for Qwen, DeepSeek R1/V3.x, Kimi, MiniMax, GLM 4.x/5 and Llama 3.x will have gone away after 2026-10-21, if they routed to the retired MaaS IDs.

### Gaps
- The retirement date of Llama 3.1 405B/8B MaaS is not on the current deprecation pages, and I did not search older release notes.
- I found no page stating which physical regions actually serve "global" traffic for GLM 5.2 or DeepSeek V4.1.

## Q2. What does the "global" endpoint mean for data processing location?

### Takeaway
"global" means Google may run the inference in any Google Cloud region worldwide, and gives no residency guarantee. The exception is a model whose page states an ML-processing boundary, for example "Multi-region: us" for gpt-oss-120b and Gemma 4.

### Cited Findings
- "Requests submitted to a global endpoint may be processed in any Google Cloud location around the world, and therefore don't provide any data residency guarantees." — [Data residency](https://docs.cloud.google.com/gemini/platform/resources/data-residency)
- Global endpoints "route and process data anywhere globally… designed to maximize availability and minimize latency by terminating TLS sessions as close to the client as possible, but they don't provide regional isolation or data residency guarantees." — [Data residency](https://docs.cloud.google.com/gemini/platform/resources/data-residency)
- "Don't use the global endpoint if you have ML processing requirements, because you can't control or know which region your ML processing requests are sent to." The page also lists the global endpoint's benefits as availability and fewer 429 errors. — [Locations page](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)
- Locational endpoints such as us-central1 keep processing within the wider jurisdiction ("requests to us-central1 are processed within the United States"). They do not keep it within that single region. — [Data residency](https://docs.cloud.google.com/gemini/platform/resources/data-residency)
- The open-model ML-processing table ticks "US multi-region" for Gemma 4 26B A4B, gpt-oss 120B, Llama 4 Maverick and Llama 4 Scout. It ticks nothing for DeepSeek-V4.1-Flash (both versions) or GLM 5.2. — [Data residency, open models table](https://docs.cloud.google.com/gemini/platform/resources/data-residency)
- Mistral Small 3.1, Mistral Medium 3, Mistral OCR and Codestral 2 are ticked for US multi-region, EU multi-region and Netherlands (europe-west4). — [Data residency, partner models table](https://docs.cloud.google.com/gemini/platform/resources/data-residency)
- Open-model data at rest stays in the selected region, "but the regionalization of data processing may vary." — [Open models for MaaS](https://docs.cloud.google.com/gemini/platform/models/maas/use-open-models)

### Inferences
- For carbon accounting:
  - gpt-oss-120b and Gemma 4 through global: use a US blend. us-central1 is the likely primary, since the gpt-oss page still carries a us-central1 quota. This is inference only.
  - GLM 5.2 and DeepSeek V4.1 Flash through global: location unknown. Use a global or fleet-average factor.
  - Llama 4: us-east5 is the endpoint, but processing is only promised within the "US multi-region", so the request might run elsewhere in the US.

### Gaps
- Google does not publish which regions the global pool serves from.

## Q3. Google per-data-centre PUE and per-region hourly CFE%

### Takeaway
The latest PUE data is 2026 Q2 (fleet average: 1.10 for the quarter, 1.09 trailing twelve months). The latest machine-readable CFE% is 2025. The rendered region-carbon page still says it shows "2024 data". The repo's figures (europe-west1 0.79, us-central1 0.88, us-east5 0.57) match the 2025 CSV exactly.

### Cited Findings

**PUE, 2026 Q2** — [Google data centers efficiency](https://datacenters.google/efficiency/) (google.com/about/datacenters/efficiency redirects here)

Campuses relevant to Vertex regions (quarterly / TTM):

| Campus | Quarterly | TTM |
|---|---|---|
| Council Bluffs, Iowa | 1.12 | 1.11 |
| Council Bluffs, Iowa (2nd facility) | 1.08 | 1.08 |
| Central Ohio — Columbus | 1.06 | 1.06 |
| Central Ohio — Lancaster | 1.04 | 1.04 |
| Central Ohio — New Albany | 1.08 | 1.07 |
| St. Ghislain, Belgium | 1.08 | 1.08 |
| Eemshaven, Netherlands | 1.07 | 1.07 |
| Hamina, Finland | 1.09 | 1.09 |
| The Dalles, Oregon | 1.10 | 1.10 |
| The Dalles, Oregon (2nd facility) | 1.07 | 1.06 |
| The Dalles, Oregon (3rd facility) | 1.08 | 1.08 |
| Berkeley County, South Carolina | 1.11 | 1.10 |
| Loudoun County, Virginia (both facilities) | 1.09 | 1.08 |
| Henderson, Nevada | 1.10 | 1.09 |
| Midlothian, Texas | 1.12 | 1.11 |
| Red Oak, Texas | 1.14 | — |
| Changhua County, Taiwan | 1.13 | 1.13 |
| Inzai, Japan | 1.11 | 1.10 |
| Singapore | 1.13 | 1.12 |
| Singapore (2nd facility) | 1.17 | 1.15 |
| Quilicura, Chile | 1.07 | 1.08 |

- No PUE is listed for Montréal, Toronto, Paris, São Paulo, Frankfurt, London, Zürich, Madrid, Milan or Warsaw. The list covers only Google-owned campuses. — [Google data centers efficiency](https://datacenters.google/efficiency/)

**CFE% and grid intensity**
- Google CFE% is "the average percentage of carbon free energy consumed in a particular location on an hourly basis", including Google-attributed clean energy. The page says "we… have provided the 2024 data below". The hourly grid data comes from Electricity Maps and "has not been assured". — [Region carbon page](https://cloud.google.com/sustainability/region-carbon)
- The 2025 yearly file exists in Google's GitHub repo, so the rendered page is stale. — [region-carbon-info 2025.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2025.csv); [2024.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2024.csv)

**Per-region table.** Sources:
- CFE 2025 and grid gCO2/kWh 2025: [2025.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2025.csv)
- CFE 2024: [2024.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2024.csv)
- Open MaaS models served: [Locations page](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)
- PUE (2026 Q2 TTM): [efficiency page](https://datacenters.google/efficiency/)

The likely-campus column is my inference (see Q4).

| Region | Location (Google label) | Open/Mistral MaaS served | Likely PUE campus (TTM) | CFE 2025 | CFE 2024 | Grid gCO2/kWh 2025 |
|---|---|---|---|---|---|---|
| global | anywhere | gpt-oss-120b (US processing), Gemma 4 26B (US processing), GLM 5.2, DeepSeek V4.1 Flash | fleet 1.09 | n/a | n/a | n/a |
| us-east5 | Columbus | Llama 4 Maverick/Scout | Central Ohio 1.04–1.07 | 0.57 | 0.62 | 343.48 |
| us-central1 | Iowa | Mistral Small 3.1 | Council Bluffs 1.11 / 1.08 | 0.88 | 0.87 | 431.95 |
| europe-west4 | Eemshaven (Netherlands) | Mistral Small 3.1 | Eemshaven 1.07 | 0.82 | 0.83 | 194.35 |
| europe-west1 | Belgium | none | St. Ghislain 1.08 | 0.79 | 0.84 | 126.43 |
| europe-north1 | Finland | none | Hamina 1.09 | 0.98 | 0.98 | 29.84 |
| europe-west9 | Paris | none | none listed | 0.96 | 0.96 | 15.83 |
| northamerica-northeast1 | Montréal | none | none listed | 0.97 | 0.99 | 11.36 |
| northamerica-northeast2 | Toronto | none | none listed | 0.80 | 0.84 | 74.20 |
| us-west1 | Oregon | none | The Dalles 1.06–1.10 | 0.83 | 0.87 | 97.85 |
| southamerica-east1 | São Paulo | none | none listed | 0.87 | 0.88 | 73.25 |
| us-east4 | Northern Virginia | none | Loudoun 1.08 | 0.57 | 0.62 | 343.48 |

- 2023 values, for comparison with the repo: europe-west1 0.82, us-central1 0.95, us-east5 0.52. — [2023.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2023.csv)
- Low-carbon threshold: Google labels a region "Low CO2" if its CFE% is at least 75%, or, where CFE% is unavailable, if grid intensity is at most 200 g/kWh. — [Region carbon page](https://cloud.google.com/sustainability/region-carbon)

### Inferences
- The repo constants are the 2025 CFE values, which is the latest year available.
- us-east5 and us-east4 share identical 2025 values (0.57 and 343.48). Google appears to model them on the same grid zone (PJM).
- The PUE figures carry a little uncertainty for us-central1, which has two campuses (1.11 and 1.08 TTM), and us-east5, which has three Ohio campuses.

### Gaps
- I did not fetch the Google 2025/2026 Environmental Report, so these notes contain no report-based per-site PUE or CFE.
- Google publishes no PUE for colocated regions (Paris, Montréal, Toronto, São Paulo).

## Q4. Physical location of each region (for Electricity Maps zones)

### Takeaway
The regions that matter are:

| Region | Location | Electricity Maps zone |
|---|---|---|
| us-east5 | Columbus, Ohio | US-MIDA-PJM |
| us-central1 | Council Bluffs, Iowa | US-MIDW-MISO |
| europe-west4 | Eemshaven, Netherlands | NL |
| global (US-processed models) | US-wide | — |

### Cited Findings
- The Locations page names each region's city: Oregon (us-west1), Las Vegas (us-west4), Iowa (us-central1), South Carolina (us-east1), N. Virginia (us-east4), Columbus (us-east5), Dallas (us-south1), Montréal, São Paulo, London, Belgium, Netherlands (europe-west4), Zürich, Frankfurt, Finland (europe-north1), Warsaw, Milan, Madrid and Paris. — [Locations page](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)
- The region-carbon CSV labels europe-west4 "Eemshaven", us-east5 "Columbus" and europe-west1 "Belgium". — [2025.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2025.csv)
- Google-owned campuses in those areas are Central Ohio (Columbus, Lancaster, New Albany), Council Bluffs IA, Eemshaven NL, St. Ghislain BE, Hamina FI and The Dalles OR. — [efficiency page](https://datacenters.google/efficiency/)

### Inferences
Region-to-campus and region-to-zone pairings are my inference. They match on city and state but are not stated by Google in what I read:

| Region | Campus | Electricity Maps zone |
|---|---|---|
| us-central1 | Council Bluffs | US-MIDW-MISO |
| us-east5 | Central Ohio | US-MIDA-PJM |
| us-east4 | Loudoun County | US-MIDA-PJM |
| europe-west4 | Eemshaven | NL |
| europe-west1 | St. Ghislain | BE |
| europe-north1 | Hamina | FI |
| us-west1 | The Dalles | US-NW-BPAT |
| europe-west9 | Paris | FR |
| northamerica-northeast1 | Montréal | CA-QC |
| northamerica-northeast2 | Toronto | CA-ON |
| southamerica-east1 | São Paulo | BR-CS |

### Gaps
- Google does not publish an official region-to-campus mapping.
- Electricity Maps zone codes are not verified against the Electricity Maps zone list in this pass.
