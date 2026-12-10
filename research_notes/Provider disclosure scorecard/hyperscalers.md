# Hyperscaler disclosure scorecard: AWS (Bedrock), Microsoft Azure (AI Foundry), Google Cloud (Vertex AI / "Gemini platform"). Status 2026-12-10

Scope: what each cloud *itself* publishes about the energy and emissions of serving inference, graded 0–3 on six criteria. model_size is **n/a** for all three because they are graded as hosts. Amazon Nova and Gemini are first-party models, but this pass found no parameter count published by AWS or Google Cloud. That is unverified, and both stay ungraded.

Method notes: I fetched pages on 2026-12-10. Some facts are reused from yesterday's notes in `research_notes/Direct cloud regions and named hosts/` and `research_notes/Provider PPAs and renewable accounting/`, and those are marked "(prior notes)". Where a doc page shows no date I write "undated, fetched 2026-12-10". Where I was unsure between two grades I gave the lower one and say why.

## Customer carbon tools: do any break out Bedrock / Foundry / Vertex inference, per model or per request?

### Takeaway
No. None of the three tools reports per model or per request. AWS's new Sustainability console breaks out only EC2, S3 and CloudFront, so Bedrock falls under "Other". Azure's Emissions Impact Dashboard filters by "Azure service" and region. Google Carbon Footprint breaks down per product, project and region, and it is the only one that gives location-based (hourly factors) and market-based results side by side. All three are monthly at best and none is assured at the customer level.

### Cited Findings
**AWS**
- The Customer Carbon Footprint Tool (CCFT) was replaced by the **AWS Sustainability console**, launched March 2026 as a "free, standalone service" — [AWS What's New, Mar 2026](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-launches-sustainability-console). The CCFT "will be deprecated on June 30th, 2026" — [AWS CFM blog](https://aws.amazon.com/blogs/aws-cloud-financial-management/updated-carbon-methodology-for-the-aws-customer-carbon-footprint-tool) (prior notes).
- On services, the console says: "Currently, Amazon Elastic Compute Cloud (EC2), Amazon Simple Storage Service (S3), and Amazon CloudFront are broken out … while all other products are displayed as **Other**." So **Bedrock has no line of its own** — [AWS Sustainability key concepts](https://docs.aws.amazon.com/sustainability/latest/userguide/key-concepts.html) (undated, fetched 2026-12-10).
- Granularity is per Region ("shows the environmental impact associated with each applicable AWS Region") and per account. Data is monthly: "New data is published monthly by the 21st of the month following the usage." Resolution is 1 gCO2e — [key concepts](https://docs.aws.amazon.com/sustainability/latest/userguide/key-concepts.html).
- The API can group emissions by account, Region and service, monthly, quarterly or yearly — [AWS Sustainability API reference](https://docs.aws.amazon.com/sustainability/latest/APIReference/Welcome.html).
- The CCFT added location-based emissions in June 2025 next to market-based ones. Methodology v2.0, assured by Apex, applies from January 2025 data. Scope 3 was added earlier — [AWS What's New, Jun 2025](https://aws.amazon.com/about-aws/whats-new/2025/06/customer-carbon-footprint-tool-location-based-emissions); [CCFT Scope 3 blog](https://aws.amazon.com/blogs/aws/aws-customer-carbon-footprint-tool-now-includes-scope-3-emissions/) (prior notes). Search summaries say the Sustainability console carries both market- and location-based figures by Region, service and scope. I did not quote that directly from a primary page.
- **Water** is in the console: "Water withdrawals … published with an annual granularity on a yearly basis. For example, 2025 data is published in Q2 2026", at 1 mL resolution — [key concepts](https://docs.aws.amazon.com/sustainability/latest/userguide/key-concepts.html); [AWS water-withdrawals blog](https://aws.amazon.com/blogs/infrastructure-sustainability/advancing-water-stewardship-at-aws-new-water-withdrawals-data-now-available-in-the-aws-sustainability-console/) (the post body did not render, so its date is unknown).

**Microsoft Azure**
- The Emissions Impact Dashboard for Azure GHG report "filter[s] by time horizon, yearly, monthly, and quarterly, in addition to subscription name and ID, Azure service, Azure region, and scope type." It includes Scope 3 — [Microsoft Learn: Explore Emissions Impact dashboards](https://learn.microsoft.com/en-us/training/modules/sustainability-emissions-impact-dashboards/explore-emissions-impact-dashboards) (updated 2026-03-31).
- Microsoft training material describes Scope 2 in the dashboard as market-based: "This calculation is market-based, meaning that it takes into account Microsoft's renewable energy power purchases." Usage is proxied: "Proxy usage measures are used in the place of true server-side compute and storage." — [Learn module intro](https://learn.microsoft.com/en-us/training/modules/sustainability-emissions-impact-dashboards/introduction); [Cloud for Sustainability API calculation method](https://learn.microsoft.com/industry/sustainability/api-calculation-method). These quotes come from search snippets. The method page now redirects to the Dynamics 365 Sustainability hub, so I could not re-read it.
- Embodied hardware emissions use the Cloud Hardware Emissions Methodology (CHEM), published as a whitepaper in January 2026 — [CHEM whitepaper](https://datacenters.microsoft.com/wp-content/uploads/2026/01/Whitepaper_Cloud-hardware-emissions-methodology.pdf); [Tech Community post](https://techcommunity.microsoft.com/t5/azure-infrastructure-blog/advancing-embodied-carbon-measurement-at-scale-for-microsoft/ba-p/4485784).

**Google Cloud**
- Carbon Footprint is "aggregated to a monthly granularity … with breakdowns per Google Cloud product, per customer-defined project, and per region" — [Carbon Footprint methodology](https://docs.cloud.google.com/carbon-footprint/docs/methodology) (undated, fetched 2026-12-10).
- It gives both bases: "In the in-console dashboard and BigQuery export, we provide both scope 2 market-based and scope 2 location-based emissions data, in addition to scope 1 and scope 3." Location-based uses hourly factors: "Hourly greenhouse gas emission factors are used to calculate location-based emissions." — [methodology](https://docs.cloud.google.com/carbon-footprint/docs/methodology).
- Scope 3 includes "Upstream lifecycle (embodied) emissions of data center equipment" — [methodology](https://docs.cloud.google.com/carbon-footprint/docs/methodology).
- It is not assured: "these emissions reports have not yet been third-party verified or assured" — [methodology](https://docs.cloud.google.com/carbon-footprint/docs/methodology).
- The methodology page does not mention Vertex, Gemini, AI or TPU — [methodology](https://docs.cloud.google.com/carbon-footprint/docs/methodology).

### Inferences
- Google's per-product breakdown means Vertex AI probably appears as a product line, but that would give monthly emissions per project, product and region, not per model or per request. Not verified in a console.
- Bedrock customers can see emissions only for the Region they call from, mixed into "Other". Cross-Region inference is billed in the source Region ([Bedrock CRIS doc](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html)), so the carbon tool may attribute emissions to the source Region rather than the Region where inference ran. That is unverified, but worth flagging.

### Gaps
- I could not confirm whether the Azure dashboard has a distinct "Azure OpenAI / Foundry Models" service line, or whether it now offers location-based figures.
- No primary AWS page in this pass confirmed location-based figures in the *Sustainability console* itself, as opposed to the legacy CCFT.
- No tool anywhere reports energy (kWh). All three report CO2e, plus water for AWS.

## Per-region PUE, water and assurance

### Takeaway
AWS publishes annual PUE and WUE per Region for 2022–2025. Google publishes PUE per campus, quarterly and trailing-twelve-month, through Q2 2026. Microsoft now publishes only global and continental FY25 PUE and WUE, because its per-region fact sheets were removed. I found no third-party assurance of PUE from any of the three.

### Cited Findings
- **AWS**: the figures are "average PUE and WUE ratings for data center regions operated by AWS between January 1 and December 31 of each year". The 2025 global PUE is 1.14. Region values run from 1.06 (Spain) and 1.09 (Stockholm) up to 1.46 (Osaka). A CSV covers 2022–2025 — [AWS cloud sustainability page](https://sustainability.aboutamazon.com/products-services/aws-cloud); [PUE/WUE CSV](https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/12-the-cloud/aws-pue-wue.csv) (prior notes, 2026-12-10).
- **Google**: it reports "a comprehensive trailing twelve-month (TTM) PUE of 1.09 across all our large-scale data centers" and says "We report individual campus TTM PUE only for campuses with at least twelve months of data". The latest quarter is Q2 2026 (1.10 quarterly) — [datacenters.google/efficiency](https://datacenters.google/efficiency/). The page mentions no third-party assurance, only consistency with The Green Grid guidelines.
- **Microsoft**: FY25 PUE / WUE (L/kWh) are Global 1.17 / 0.27, Americas 1.16 / 0.34, APAC 1.28 / 0.25, EMEA 1.16 / 0.03 — [Microsoft datacenter efficiency](https://datacenters.microsoft.com/sustainability/efficiency/) (prior notes). The last per-region PUE figures were CY2022 (e.g. Virginia 1.144), in fact sheets that have since been removed. The October 2025 location fact sheets carry no PUE — [Datacenter operations fact sheets](https://local.microsoft.com/blog/datacenter-operations-fact-sheets/) (prior notes).
- Customer-level water: AWS reports per-account water withdrawals (annual) — [key concepts](https://docs.aws.amazon.com/sustainability/latest/userguide/key-concepts.html). Google publishes a per-prompt water figure for Gemini Apps (see below). Microsoft publishes continental WUE only.

### Inferences
- PUE stays at grade 2 at most for everyone. Grade 3 needs per-site figures with assurance, and none was found.

### Gaps
- I did not check whether Amazon's, Microsoft's or Google's sustainability-report assurance statements (Apex, EY etc.) cover PUE or WUE specifically.

## Hourly CFE and location- vs market-based accounting

### Takeaway
Only Google publishes an hourly carbon-free-energy share per region. AWS and Microsoft publish both location- and market-based emissions but only annual renewable matching. Microsoft's hourly "100/100/0" goal has no published progress figure, and press reports say it was under review in 2026.

### Cited Findings
- Google CFE% is "the average percentage of carbon free energy consumed in a particular location on an hourly basis". The page shows 2024 data, a 2025 CSV is on GitHub, and the grid data "has not been assured" — [Google region carbon page](https://cloud.google.com/sustainability/region-carbon); [region-carbon-info 2025.csv](https://raw.githubusercontent.com/GoogleCloudPlatform/region-carbon-info/main/data/yearly/2025.csv) (prior notes).
- Microsoft: "In FY25, we matched 100% of our annual global electricity consumption with renewable energy" — [2026 Microsoft Environmental Sustainability Report](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf) (2026; quote via search snippet). Company-level location-based and market-based Scope 2 for FY25 are about 12.03 Mt and about 2.71 Mt — [2026 Environmental Data Fact Sheet](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf) (prior notes; from a snippet, not checked against the PDF). Fortune reports executives weighed shelving the hourly-matching target — [Fortune, 2026-07-09](https://fortune.com/2026/07/09/microsoft-carbon-emissions-2025-data-centers/) (secondary source).
- AWS: annual 100% renewable matching was claimed for 2023–2025. Amazon's methodology reports 2023 market-based 2.79 Mt against location-based 15.67 Mt — [Amazon carbon methodology](https://sustainability.aboutamazon.com/carbon-methodology) (prior notes). The customer tool has had both bases since June 2025 — [AWS What's New, Jun 2025](https://aws.amazon.com/about-aws/whats-new/2025/06/customer-carbon-footprint-tool-location-based-emissions).

### Gaps
- I found no hourly CFE% from AWS or Microsoft for any region.

## Does the inference API response or log say where a request ran?

### Takeaway
AWS yes, in CloudTrail per request. Google and Azure tell you the region of a regional deployment, but for their global routing modes I found no documented per-request field.

### Cited Findings
- Bedrock: "CloudTrail logs all cross-Region inference requests in your source Region. Look for the `additionalEventData.inferenceRegion` field to identify where requests were processed." — [Bedrock cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) (undated, fetched 2026-12-10). One caveat: the AgentCore docs say CloudWatch and CloudTrail logs for AgentCore Memory, Policy and Evaluations "won't specify the AWS Region in which data inference occurs" — [AgentCore CRIS](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/cross-region-inference.html) (search snippet).
- Azure: Global deployments "dynamically route traffic to the data center with best availability for each request". Standard/Regional deployments are "Processed in the region associated with your deployment." — [Azure OpenAI deployment types](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/deployment-types); [Foundry region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) (search snippets). Prior notes found the open-weight models Azure hosts are **Global Standard only** (prior notes, azure_regions.md).
- Google: Vertex regional endpoints fix the region, while the "global" endpoint and multi-region ML processing ("Multi-region: us") do not — [gpt-oss-120b page](https://docs.cloud.google.com/gemini/platform/models/maas/openai/gpt-oss-120b) (prior notes).

### Gaps
- I found no documentation that Azure returns a per-response processing-region header, or that Google Cloud Audit Logs record the serving region for global-endpoint calls. Both are untested.

## Hardware and per-request energy / water disclosures

### Takeaway
Google is the only one with a measured per-prompt method: 0.24 Wh, 0.03 gCO2e and 0.26 mL per median Gemini Apps prompt, May 2025 data, with an arXiv method paper. It applies to the consumer Gemini Apps, not to Vertex customers. Microsoft Research published a modelled estimate (0.34 Wh median, H100) that is not tied to the Azure fleet. AWS publishes nothing per request. On hardware, each says only fleet-level things, for example "Bedrock runs most of its inference on Trainium".

### Cited Findings
- Google: "we estimate the median Gemini Apps text prompt uses 0.24 watt-hours (Wh) of energy, emits 0.03 grams of carbon dioxide equivalent (gCO2e), and consumes 0.26 milliliters". The figure includes idle chips, host CPU and RAM, and PUE overhead. Counting active accelerator only gives 0.10 Wh. A method paper is linked ([arXiv 2508.15734](https://arxiv.org/abs/2508.15734)). The figures "do not represent the specific environmental impact for all Gemini App text-generation prompts", and Vertex is not addressed — [Google Cloud blog, 2025-08-22](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference).
- Microsoft: "we estimate a median energy per query of 0.34 Wh (IQR: 0.18–0.67) for frontier-scale models (>200 billion parameters)" on an H100 node, under modelled utilisation and PUE — [Microsoft Research: Energy Use of AI Inference](https://www.microsoft.com/en-us/research/publication/energy-use-of-ai-inference-efficiency-pathways-and-test-time-compute) (2025; exact date not verified). This is an estimate, not a disclosure of Azure's measured serving.
- AWS hardware: Amazon Bedrock "runs most of its inference on Trainium" — [About Amazon, 2026-07-31](https://www.aboutamazon.com/news/aws/amazon-ai-chips-business-history). There is no per-model or per-endpoint mapping. The article does not mention Nova.
- Google hardware: the inference blog names TPUs and GPUs only in general ("Our latest-generation TPU, Ironwood, is 30x more energy-efficient than our first publicly-available TPU") — [Google Cloud blog, 2025-08-22](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference).
- Microsoft hardware: no Microsoft page about serving hardware was retrieved in this pass.

### Inferences
- If the Gemini Apps study is not counted as a host disclosure, because Vertex customers get no figure, Google's per_request_energy falls from 2 to 0 and water from 2 to 1.

### Gaps
- Microsoft hardware grade: Maia and GB200 announcements probably support a 1, but none was sourced here, so it is graded 0.
- I could not verify whether AWS or Google publish Nova or Gemini parameter counts (model_size n/a in any case).

## Summary scorecard (grade · URL)

| Criterion | AWS (Bedrock) | Microsoft Azure (AI Foundry) | Google Cloud (Vertex AI) |
|---|---|---|---|
| **location** | **3**, from the CloudTrail `inferenceRegion` field on each request. Quote: "Look for the `additionalEventData.inferenceRegion` field to identify where requests were processed." (undated) · [link](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) | **2**, the region of Standard/Regional deployments: "Processed in the region associated with your deployment." For the Global Standard-only models it is effectively about 0. (undated) · [link](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability) | **2**, regional endpoints. No per-request field was found for the global endpoint. (page updated 2026-12-09) · [link](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations) |
| **pue** | **2**, per Region annually for 2022–25, not assured: "average PUE and WUE ratings for data center regions operated by AWS". (2026) · [link](https://sustainability.aboutamazon.com/products-services/aws-cloud) | **1**, continental FY25 only (Global 1.17, EMEA 1.16). Continental is broader than a region, so it gets the lower grade. (FY25) · [link](https://datacenters.microsoft.com/sustainability/efficiency/) | **2**, per campus TTM to Q2 2026, with no assurance stated: "We report individual campus TTM PUE only for campuses with at least twelve months of data." · [link](https://datacenters.google/efficiency/) |
| **hardware** | **1**: "runs most of its inference on Trainium" (2026-07-31) · [link](https://www.aboutamazon.com/news/aws/amazon-ai-chips-business-history) | **0**. No source was found in this pass, so it gets the lower grade (probably 1). | **1**, TPUs in general: "Our latest-generation TPU, Ironwood, is 30x more energy-efficient…" (2025-08-22) · [link](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference) |
| **per_request_energy** | **0**. Nothing published. The Sustainability console gives CO2e only, with Bedrock under "Other". · [link](https://docs.aws.amazon.com/sustainability/latest/userguide/key-concepts.html) | **1**, a modelled headline, not Azure-measured: "median energy per query of 0.34 Wh (IQR: 0.18–0.67)". It has a method, but that method is not for Azure's fleet, so 1 rather than 2. (2025) · [link](https://www.microsoft.com/en-us/research/publication/energy-use-of-ai-inference-efficiency-pathways-and-test-time-compute) | **2**, a published method (Gemini Apps, not Vertex): "median Gemini Apps text prompt uses 0.24 watt-hours (Wh) of energy". (2025-08-22) · [link](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference) |
| **accounting** | **2**, both location- and market-based in the customer tool since June 2025, with annual matching only. (2025-06) · [link](https://aws.amazon.com/about-aws/whats-new/2025/06/customer-carbon-footprint-tool-location-based-emissions) | **2**, location- and market-based in the FY25 fact sheet. No hourly CFE: "matched 100% of our annual global electricity consumption". (2026) · [link](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Data-Fact-Sheet-PDF.pdf) | **3**, hourly CFE per region: "the average percentage of carbon free energy consumed in a particular location on an hourly basis". (2024 page; 2025 CSV) · [link](https://cloud.google.com/sustainability/region-carbon) |
| **water_embodied** | **1**, per Region WUE plus annual per-account water withdrawals and Scope 3. Nothing per request: "Water withdrawals … published with an annual granularity". · [link](https://docs.aws.amazon.com/sustainability/latest/userguide/key-concepts.html) | **1**, continental WUE plus embodied emissions via CHEM and dashboard Scope 3. (FY25 / Jan 2026) · [link](https://datacenters.microsoft.com/wp-content/uploads/2026/01/Whitepaper_Cloud-hardware-emissions-methodology.pdf) | **2**, per prompt but not assured, Gemini Apps only: "consumes 0.26 milliliters (or about five drops) of water". (2025-08-22) · [link](https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference) |
| **model_size** | n/a (host). Nova sizes are not published by AWS (not verified). | n/a | n/a (host). Gemini sizes are not published (not verified). |

Totals across the six graded criteria: AWS 9, Azure 7, Google 12.
