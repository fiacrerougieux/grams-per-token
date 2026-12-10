# Azure AI Foundry: regions serving open-weight models pay-per-token, and Microsoft regional PUE (as of 10 Dec 2026)

Docs consulted (with "updated_at" dates):
- Foundry Models sold by Azure, updated 2026-11-24: https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure
- Region availability for Foundry Models sold by Azure, updated 2026-10-19 (older than the model list; see staleness flags): https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
- Deployment types, updated 2026-08-12: https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types
- Models from partners and community, updated 2026-11-24: https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-from-partners
- Fireworks model catalog, updated 2026-11-24: https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/fireworks-model-catalog
- Fireworks privacy FAQ, updated 2026-10-19: https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/privacy-compliance-faq
- Azure regions list, updated 2026-12-08: https://learn.microsoft.com/en-us/azure/reliability/regions-list

## Q1. For each listed model, which Azure regions and deployment types serve it pay-per-token?

### Takeaway
Of the 17 listed models, Azure itself hosts and sells only **Llama 3.3 70B, Llama 4 Maverick, DeepSeek V3.2, and Kimi K2.5** pay-per-token. All four are **Global Standard only**. They can be created from every public Foundry region in the table, including all the clean regions. None of them has a Data Zone or Standard/regional (single-region) deployment. The only open-weight model with a Data Zone EU option is DeepSeek-V4-Flash, which is not on the list. Qwen3, GLM, MiniMax, Gemma, Llama 3.1 8B/405B and gpt-oss-120b are available pay-per-token on Foundry only through **"Fireworks on Foundry"**, or not at all. Fireworks runs inference on its own GPUs outside Microsoft facilities, so Microsoft PUE does not apply to it. As of December 2026 most of the listed models have no Fireworks pay-per-token offer either; they are provisioned throughput (PTU) only. Mistral Small 3.1 exists as the partner Marketplace model `mistral-small-2503`, Global Standard only.

### Per-model table (pay-per-token unless noted)

| Listed model | What Foundry offers | Deployment type(s) | Regions where you can create it | Hosted by |
|---|---|---|---|---|
| Llama 3.1 8B | Not sold by Azure. `FW-Llama-v3.1-8B-Instruct` exists only as Fireworks **PTU** (Global/Data Zone Provisioned) | No pay-per-token | n/a | Fireworks |
| Qwen3 14B | Absent. Closest: Fireworks PTU `FW-Qwen3.5-9B`/`-27B` | No pay-per-token | n/a | Fireworks |
| Mistral Small 3.1 24B | `mistral-small-2503` (partner/Marketplace model; Mistral Small 3.1 = 2503) | Global Standard only (no Data Zone in partner table) | All listed regions incl. brazilsouth, canadacentral/east, eastus/2, westus3, francecentral, norwayeast, swedencentral, switzerlandnorth, westeurope | Partner offer via Marketplace; physical host not stated |
| Gemma 3 27B | Absent. Closest: Fireworks PTU `FW-Gemma-4-31B-IT`, `FW-Gemma-4-26B-A4B-IT` | No pay-per-token | n/a | Fireworks |
| Qwen3 32B | Sold by Azure **for fine-tuning only** (fine-tuned deployments: Global Standard only). Fireworks PTU `FW-Qwen3-32B` | No base-model pay-per-token | n/a | Azure (FT) / Fireworks (PTU) |
| Llama 3.3 70B | `Llama-3.3-70B-Instruct` (versions 1–5, 9), sold by Azure | Global Standard; Global Provisioned (v9). No Data Zone, no Standard/regional | All 12 Americas, 12 Europe, 5 APAC, 2 MEA regions in table | Azure |
| Llama 3.1 405B | Absent from both the sold-by-Azure and partner lists (only mentioned in descriptive text) | none | n/a | n/a |
| Llama 4 Maverick | `Llama-4-Maverick-17B-128E-Instruct-FP8`, sold by Azure | Global Standard only | All regions in table | Azure |
| Qwen3 235B A22B | Absent | none | n/a | n/a |
| Qwen3.5 397B A17B | `FW-Qwen3.5-397B-A17B` Fireworks **PTU only** | No pay-per-token | n/a | Fireworks |
| DeepSeek V3 / R1 / V3.1 | V3/R1/V3.1 not listed as sold by Azure (retired from the list). `FW-DeepSeek-V3.1` is Fireworks PTU only | n/a | n/a | n/a |
| DeepSeek V3.2 (closest served) | `DeepSeek-V3.2` and `DeepSeek-V3.2-Speciale`, sold by Azure | Global Standard; V3.2 also Global Provisioned | All regions in table | Azure |
| (newer DeepSeek) | `DeepSeek-V4-Flash`: Global Standard + **Data Zone Standard EU & US**. `DeepSeek-V4-Pro`: Global Standard + Data Zone US only. `DeepSeek-V4.1-Flash` (preview) is on the model page but not yet in the region tables | see left | DZ EU: francecentral, germanywestcentral, italynorth, polandcentral, spaincentral, swedencentral, westeurope | Azure |
| Kimi K2 / K2.5 | `Kimi-K2.5` (preview), sold by Azure; also K2.6, K2.7-Code, K3.1-Pro | Global Standard only | All regions in table | Azure |
| GLM 4.x/5 | Not sold by Azure. Fireworks pay-per-token: `FW-GLM-5.3` (Global + DZ US), `FW-GLM-5.3-Flash` (Global). GLM-4.7/5/5.1/5.2: PTU only (pay-per-token retired 2026) | Global Standard / Data Zone US | Global: all public regions; DZ: US regions only | Fireworks |
| MiniMax M2/M2.5 | Absent. `FW-MiniMax-M3` was DZ US pay-per-token, retired 2026-11-25; PTU remains | none (pay-per-token retired) | n/a | Fireworks |
| gpt-oss-120b | Listed under Azure OpenAI as `gpt-oss-120b` (Preview), "available for deployment" (needs a Foundry project) and managed compute, but **no row in any region-availability table**. `FW-GPT-OSS-120B` pay-per-token retired 2026-06-01; PTU remains | Unclear | Not documented | Azure (unclear) / Fireworks PTU |

### Cited Findings
- Sold by Azure: Meta offers only `Llama-4-Maverick-17B-128E-Instruct-FP8` and `Llama-3.3-70B-Instruct`. DeepSeek offers V4.1-Flash (Preview), V4-Pro, V4-Flash-0731, V4-Flash, V3.2-Speciale, V3.2. Moonshot offers Kimi-K3.1-Pro, K2.7-Code, K2.6, K2.5. No Qwen, GLM, MiniMax or Gemma is sold for inference. — [Foundry Models sold by Azure](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)
- "Models sold by Azure are also hosted by Azure and operated by Azure as part of the Foundry Models service." — [same](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)
- `Qwen3-32B` and `Llama-3.3-70B-Instruct` appear in the fine-tuning table. Their fine-tuned serverless deployments are "Only Global Standard deployment type". `gpt-oss-120b` is listed as "Available for deployment^1^ and via managed compute" and "requires a Foundry project to deploy". — [same](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure)
- Global Standard, "other Foundry Models sold by Azure": DeepSeek-V3.2, DeepSeek-V3.2-Speciale, DeepSeek-V4-Flash/-0731/-Pro, Kimi-K2.5/K2.6/K2.7-Code, Llama-3.3-70B-Instruct (v1–5, 9) and Llama-4-Maverick are ✅ in every region column. Americas: brazilsouth, canadacentral, canadaeast, centralus, eastus, eastus2, northcentralus, southcentralus, westcentralus, westus, westus2, westus3. Europe: francecentral, germanywestcentral, italynorth, norwayeast, polandcentral, spaincentral, swedencentral, switzerlandnorth, switzerlandwest, uksouth, ukwest, westeurope. APAC: australiaeast, japaneast, japanwest, koreacentral, southindia. MEA: southafricanorth, uaenorth. — [Region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
- Data Zone Standard (other models sold by Azure): US regions list DeepSeek-V4-Flash and DeepSeek-V4-Pro. The EU list (francecentral, germanywestcentral, italynorth, polandcentral, spaincentral, swedencentral, westeurope) includes DeepSeek-V4-Flash only. No Llama, Kimi or DeepSeek-V3.2 row appears in Data Zone. — [Region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
- Standard/Regional for "other Foundry Models sold by Azure": "Not available" in every geography. — [Region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
- Global Provisioned (other models): DeepSeek-V3.2 and Llama-3.3-70B-Instruct v9 in all regions. — [Region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
- Partner models, Global Standard: `mistral-small-2503`, `Ministral-3B`, `Codestral-2501`, `mistral-medium-2505`, `Mistral-large` and `Llama-4-Scout-17B-16E-Instruct` are ✅ in all Americas/Europe/APAC/MEA regions listed. Partner Data Zone Standard is Claude only, US only; Europe "Not available". — [Models from partners](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-from-partners)
- Fireworks pay-per-token GA (Dec 2026): FW-DeepSeek-V4.1-Flash (Global + DZ), FW-DeepSeek-V4.1-Flash-1017 (Global), FW-GLM-5.3 (Global + DZ), FW-GLM-5.3-Flash (Global), FW-Kimi-K3 (Global + DZ), FW-Kimi-K3.1-Pro (Global), FW-MiniMax-M3 (DZ, retiring 2026-11-25), Nemotron models (DZ). Retired pay-per-token: FW-DeepSeek-V3.2 (2026-06-01), FW-GLM-5 (2026-06-02), FW-GPT-OSS-120B (2026-06-01), FW-Kimi-K2.5 (2026-06-02), FW-Kimi-K2.6 (2026-09-25), and others. — [Fireworks model catalog](https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/fireworks-model-catalog)
- Fireworks PTU-only models include FW-Llama-v3.1-8B-Instruct, FW-Qwen3-32B, FW-Qwen3.5-397B-A17B, FW-Gemma-4-31B-IT, FW-GPT-OSS-120B, FW-GLM-4.7, FW-Kimi-K2-Instruct-0905, FW-DeepSeek-V3.1. — [Fireworks model catalog](https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/fireworks-model-catalog)
- Fireworks Global Standard/Provisioned "are available in all global Azure regions"; Data Zone "currently support only the US data zone": eastus, eastus2, centralus, northcentralus, southcentralus, westus, westus3. — [Fireworks model catalog](https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/fireworks-model-catalog)
- "customer data travels outside Microsoft facilities because Fireworks runs inferencing for this service on Fireworks' GPUs". The open-source models in it "are not designated as 'Foundry Models sold by Azure.'" — [Fireworks privacy FAQ](https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/privacy-compliance-faq). **Conflict:** the Fireworks pricing page says these models "are fully hosted and managed on Azure" — [Fireworks pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/fireworks/). The Learn FAQ is more specific and newer; trust it.
- "Fireworks on Foundry is currently excluded from EU Data Boundary commitments." — [Enable Fireworks models](https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/enable-fireworks-models)

### Inferences
- For the repo's Azure mapping, only Llama-3.3-70B, Llama-4-Maverick, DeepSeek-V3.2 and Kimi-K2.5 (plus mistral-small-2503 as a partner model) are true Azure-hosted pay-per-token rows. All are Global Standard, so the resource region (for example swedencentral) does **not** pin where inference runs. The existing `swedencentral`, `eu`, `us` tags cannot be justified for these models from the docs; only `global` can. `eu` would be valid only for DeepSeek-V4-Flash.
- Fireworks-served models (GLM-5.3, Kimi-K3, DeepSeek-V4.1-Flash) should not use Microsoft PUE or Azure-region grid factors. Microsoft says the inference runs on Fireworks GPUs, and the DZ US option means "US", not a specific Azure region.

### Gaps
- No doc says whether Azure-hosted Global Standard open-weight models are actually served from all listed regions, or from a smaller pool behind global routing.
- The region page (2026-10-19) predates the model list (2026-11-24): DeepSeek-V4.1-Flash and Kimi-K3.1-Pro are not yet in the region tables. Stale.
- gpt-oss-120b (Azure-direct) has no region row, so its pay-per-token availability is undocumented.
- Where Fireworks's GPUs physically are (cloud, country) is not documented on Learn.

## Q2. Where can Global Standard and Data Zone (EU/US) deployments process requests?

### Takeaway
Global Standard: any Azure region where the model is deployed, worldwide. Data Zone EU: anywhere within the EU Data Boundary, which can include EFTA countries such as Norway and Switzerland. Data Zone US: anywhere in the US. Standard/regional: within the customer's Azure geography, but this is not offered for any non-OpenAI open-weight model. Microsoft may add regions to a data zone without notice.

### Cited Findings
- "Global types: May be processed in any Azure region. Data Zone types: … only within the Microsoft-specified data zone (US, EU, or Asia Pacific (APAC)). Standard and Regional Provisioned types: Prompts and responses are processed within the customer-specified Azure geography and might be processed between regions within that geography for operational purposes." — [Deployment types](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types)
- "The EU Data Zone follows the Azure EU Data Boundary, which can include European Free Trade Association (EFTA) countries and regions such as Norway and Switzerland in addition to EU member states… Microsoft can add regions to either data zone without prior notice." — [Deployment types](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types)
- **Conflicting wording:** the region page defines Standard/Regional as "Processed in the region associated with your deployment", and EU DZ as "data processed within any EU member nation". — [Region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). The deployment-types page says "geography" and includes EFTA.
- Global Standard "dynamically route[s] traffic to available datacenters". — [Deployment types](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types)
- Regions that host Data Zone EU for non-OpenAI models: francecentral, germanywestcentral, italynorth, polandcentral, spaincentral, swedencentral, westeurope (no norwayeast/switzerlandnorth). Data Zone US: centralus, eastus, eastus2, northcentralus, southcentralus, westcentralus, westus, westus2, westus3. — [Region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
- Fireworks Data Zone is US only; "all Foundry DataZone deployments are pinned to the US regions". — [Fireworks privacy FAQ](https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/privacy-compliance-faq)

### Inferences
- A Data Zone EU request could be served in any of the seven EU DZ regions, possibly others. The grid mix ranges from Sweden (SE-SE3) to Poland (PL), so an "eu" tag should be a weighted or uncertain mix, not swedencentral+westeurope only.

### Gaps
- Microsoft does not publish traffic shares across regions in a data zone or in the global pool.

## Q3. Microsoft regional PUE/WUE figures

### Takeaway
Microsoft's current (FY25) published PUE is only global and continental: Global 1.17, Americas 1.16, EMEA 1.16, APAC 1.28. The per-region fact sheets that carried PUE (calendar-year 2022 data) have been taken down from datacenters.microsoft.com. The October 2025 location fact sheets that replaced them carry no PUE numbers. The last per-region figures are CY2022: Virginia (eastus/eastus2) 1.144, Netherlands (westeurope) 1.158, Arizona (westus3) 1.223, and Sweden (swedencentral) reportedly 1.172 (unverified). I found no published per-region PUE for Norway, France, Switzerland, Canada or Brazil.

### Cited Findings
- FY25 (Jul 2024–Jun 2025) PUE / WUE (L/kWh): Global 1.17 / 0.27; Americas 1.16 / 0.34; APAC 1.28 / 0.25; EMEA 1.16 / 0.03. FY24: Global 1.16 / 0.30; Americas 1.16 / 0.38; APAC 1.25 / 0.03; EMEA 1.16 / 0.03. — [Microsoft datacenter efficiency](https://datacenters.microsoft.com/sustainability/efficiency/)
- Virginia (East US & East US 2): PUE 1.144, Jan–Dec 2022; "Design PUE for new datacenters 1.12"; WUE 0.17 L/kWh (2022). — [Virginia fact sheet (archived 2024-05-20)](http://web.archive.org/web/20240520234202/https://datacenters.microsoft.com/globe/pdfs/sustainability/factsheets/Virginia%20(East%20US%20&%20East%20US%202).pdf)
- Netherlands (West Europe): PUE 1.158, Jan–Dec 2022; "Forecasted PUE for new datacenters: 1.12"; WUE 0.08 L/kWh. — [Netherlands fact sheet (archived 2025-11-17)](http://web.archive.org/web/20251117184422/https://datacenters.microsoft.com/globe/pdfs/sustainability/factsheets/Netherlands%20(West%20Europe).pdf)
- Arizona (West US 3): PUE 1.223, Jan–Dec 2022; forecasted PUE for new datacenters 1.12; WUE 2.24 L/kWh. — [Arizona fact sheet (archived)](http://web.archive.org/web/20230628234111/https://datacenters.microsoft.com/globe/pdfs/sustainability/factsheets/Arizona%20(West%20US%203).pdf)
- Sweden (Sweden Central): a search snippet reports PUE 1.172 for Jan–Dec 2022, "With increase of IT output, design PUE: 1.16". The original URL now returns 404 and has no Wayback capture, so I **could not verify** this. — [Sweden fact sheet URL (dead)](https://datacenters.microsoft.com/globe/pdfs/sustainability/factsheets/Sweden%20(Sweden%20Central).pdf)
- The datacenters.microsoft.com/globe/fact-sheets index now redirects to local.microsoft.com. It lists 41 location fact sheets dated 2025 (Sweden, Netherlands, Virginia, Arizona, Canada, Brazil, etc.). Their text links "PUE & WUE for operational datacenters" but gives no per-region number (checked: Sweden, Netherlands, Virginia, Arizona, Canada, Brazil, Ireland, Iowa, Texas, all "Published October 2025"). No Norway, France or Switzerland sheet is listed. — [Datacenter operations fact sheets](https://local.microsoft.com/blog/datacenter-operations-fact-sheets/); e.g. [Sweden 2025](https://local.microsoft.com/wp-content/uploads/2025/10/Microsoft-datacenters-in-Sweden-LOCALIZED.pdf)
- The Swedish facilities use outside-air cooling only, per the 2025 localized brochure (search summary). — [Sweden 2025](https://local.microsoft.com/wp-content/uploads/2025/10/Microsoft-datacenters-in-Sweden-LOCALIZED.pdf)

### Inferences
- The repo's bands (swedencentral 1.10–1.18, westeurope 1.13–1.22, eastus/eastus2 1.14–1.23) do contain the last published CY2022 point values (≈1.17, 1.158, 1.144) and the 1.12 design PUE sits just below or near their lower ends. There is no newer per-region source, so the bands remain defensible as uncertainty ranges. Their exact endpoints are not traceable to a Microsoft publication. The fleet value 1.17 matches FY25 Global.
- For the clean regions without data (norwayeast, francecentral, canada*, switzerlandnorth, brazilsouth), the best citable proxy is the FY25 continental figure: EMEA 1.16 or Americas 1.16.

### Gaps
- No per-region PUE newer than CY2022, and none at all for Norway East, France Central, Switzerland North, Canada Central/East or Brazil South.
- The Microsoft 2025/2026 Environmental Sustainability Report was not checked for regional tables; the efficiency page suggests only continental breakdowns.

## Q4. Physical location of each region (for Electricity Maps zones)

### Takeaway
Microsoft's regions list gives city or state per region. The Electricity Maps zone codes below are my own mapping, not Microsoft's.

### Cited Findings (physical location from [Azure regions list](https://learn.microsoft.com/en-us/azure/reliability/regions-list), updated 2026-12-08)

| Region | Microsoft physical location | Suggested Electricity Maps zone (inference) |
|---|---|---|
| swedencentral | Gävle, Sweden | SE-SE3 (sites Gävle/Sandviken in SE3; Staffanstorp is in SE4, per [Microsoft local](https://local.microsoft.com/blog/microsoft-datacenter-operations-staffanstorp-gavle-and-sandviken/)) |
| norwayeast | Norway (no city given) | NO-NO1 (Oslo area; inferred) |
| francecentral | Paris | FR |
| canadacentral | Toronto | CA-ON |
| canadaeast | Quebec | CA-QC |
| switzerlandnorth | Zurich | CH |
| brazilsouth | Sao Paulo State | BR-CS |
| westeurope | Netherlands | NL |
| northeurope | Ireland | IE |
| eastus / eastus2 | Virginia | US-MIDA-PJM |
| westus3 | Phoenix | US-SW-AZPS (inferred) |
| centralus | Iowa | US-MIDW-MISO |
| northcentralus | Illinois | US-MIDW-PJM / MISO (Chicago area is PJM-ComEd; inferred) |
| southcentralus | Texas | US-TEX-ERCO |
| westus | California | US-CAL-CISO |
| westus2 | Washington | US-NW-* (BPA/Grant PUD area; inferred) |
| westcentralus | Wyoming | US-NW-PACE (inferred) |
| germanywestcentral | Frankfurt | DE |
| italynorth | Milan | IT-NO |
| polandcentral | Warsaw | PL |
| spaincentral | Madrid | ES |
| uksouth | London | GB |

### Inferences
- The zone codes above are my inference from city or state. Check them against the Electricity Maps zone list before use.

### Gaps
- Microsoft gives no city for Norway East. Press coverage puts it in the Oslo area, but I did not verify this here.
