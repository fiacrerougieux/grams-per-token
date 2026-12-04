# Where first-party labs and hyperscaler providers on OpenRouter run inference (as of Dec 2026)

Conventions: cloud region ids are written `aws:…`, `gcp:…`, `azure:…`. Electricity Maps zone keys appear in [brackets]. Each region-to-zone mapping is my own geographic inference unless a source is cited for it. Evidence types: **official** (provider or cloud docs), **reported** (press), **inferred** (my reasoning).

Recommended treatment of grid zones in the database:
- aws:us-east-1 / us-east-2 → [US-MIDA-PJM] (Virginia / Ohio)
- aws:us-west-2 → [US-NW-BPAT] (Oregon)
- aws:eu-west-1 → [IE]
- gcp:us-central1 → [US-MIDW-MISO] (Iowa)
- gcp:europe-west1 → [BE]; gcp:europe-west4 → [NL]; gcp:europe-west3 → [DE]
- azure:swedencentral → [SE-SE3] (Gävle area)
- azure:westeurope → [NL]
- azure:eastus / eastus2 → [US-MIDA-PJM] (Virginia)

All of these mappings are inferred from each region's publicly known metro area. Check them against the Electricity Maps zone list.

---

## 1. Which regions does OpenRouter call for Bedrock, Vertex and Azure, and do cross-region / global endpoints make the region unknown?

### Takeaway
OpenRouter's own docs give its default in-region locations:
- **Bedrock:** `us-east-1` for US and `eu-west-1` for EU.
- **Vertex:** recommended `us-central1` for US and `europe-west1` for EU.
- **Azure:** region is fixed per resource (EU examples given: Sweden Central, West Europe).

Global endpoints (Bedrock `global.`, Vertex `global`, Azure Global Standard) are explicitly excluded from OpenRouter's regional routing. Their docs say the processing region cannot be known. Traffic on the standard `openrouter.ai` domain may therefore run anywhere within a geography, or worldwide.

### Cited Findings
**OpenRouter regional routing**
- OpenRouter offers in-region routing through `eu.openrouter.ai` and a US regional domain. EU requests go only to provider endpoints in the EU/EEA, UK and Switzerland — [OpenRouter in-region routing docs](https://openrouter.ai/docs/guides/features/in-region-routing); [OpenRouter blog](https://openrouter.ai/blog/announcements/us-in-region-routing)
- **Bedrock (official, OpenRouter):** If the configured region is outside the data region, or none is set, OpenRouter "invokes Bedrock in a default in-region location": `eu-west-1` for EU and `us-east-1` for US. Regional endpoints have slugs such as `amazon-bedrock/eu-west-1`. A bare `amazon-bedrock` does not pin a region. On regional domains, BYOK `global.` profiles are rewritten to the matching `us.` or `eu.` profile — [OpenRouter in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing)
- **Vertex (official, OpenRouter):**
  - Recommended locations are `europe-west1` for EU and `us-central1` for US.
  - An unset or "global" region resolves to an unnamed default inside the data region.
  - Models served through Vertex's OpenAI-compatible endpoint default to `global` without enforcement.
  - Source: [OpenRouter in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing)
- **Azure (official, OpenRouter):** The region is fixed when the resource is created. EU examples are "Sweden Central or West Europe". Keys left on "Global" are never used on a regional domain — [OpenRouter in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing)
- Global or cross-region deployments ("Bedrock global cross-region inference profiles or Vertex global locations") "do not guarantee residency" and are not eligible for regional routing — [OpenRouter in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing)
- OpenRouter's EU page lists these Europe providers:
  - Azure (28 models)
  - Amazon Bedrock (17)
  - Google (16)
  - Mistral (16)
  - Inceptron (6)

  In that list, OpenAI models are served via Azure and Anthropic models via Bedrock or Google. OpenAI, Anthropic and Cohere do not appear as EU provider labels — [OpenRouter Business EU](https://openrouter.ai/business/eu)

**Amazon Bedrock**
- Cross-region profiles route a request from a source region to a destination region "optimizing for performance". The destination regions for Global profiles "include all commercial Regions". Geography-tied profiles (US, EU, APAC) have fixed destination lists — [AWS Bedrock inference profiles](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html)
- **Example (official):** `us.anthropic.claude-3-haiku` called from us-east-2 can route to `us-east-1`, `us-east-2` or `us-west-2`. Called from us-west-2, it can route only to `us-east-1` and `us-west-2`. AWS warns: "Don't rely on the geographic prefix … alone" — [AWS Bedrock inference profiles](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html)
- Global cross-region profiles for Claude 4.5 and later models are callable from many source regions (India, South Africa, Middle East, SE Asia) — [AWS ML blog, global CRIS](https://aws.amazon.com/blogs/machine-learning/unlock-global-ai-inference-scalability-using-new-global-cross-region-inference-on-amazon-bedrock-with-anthropics-claude-sonnet-4-5); [AWS docs, global CRIS](https://docs.aws.amazon.com/bedrock/latest/userguide/global-cross-region-inference.html)

**Google Vertex AI**
- The Gemini and Claude partner-model location page lists:
  - `global`
  - multi-region `us` and `eu`
  - regional US endpoints: `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west4`
  - EU endpoints including `europe-west1`, `europe-west3`, `europe-west4`, `europe-west9`, `europe-north1` and others

  The fetched tables did not show per-model availability — [Vertex AI locations](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)
- **Vertex global endpoint (official):** you "can't control or know which region your ML processing requests are sent to". For partner models, the global endpoint "doesn't support data residency requirements" — [Vertex AI locations](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations)

**Azure OpenAI / Foundry**
- Azure deployment types:
  - **Global Standard:** may be processed "in any Azure region" where the model is deployed. Microsoft recommends it as the default.
  - **Data Zone Standard:** processed within the US, the EU, or (in newer docs) APAC.
  - **Standard (regional):** processed in the deployment region.

  Sources: [Azure OpenAI deployment types](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/deployment-types); [Foundry deployment types](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types)

### Inferences
- **Amazon Bedrock (US):** candidates are aws:us-east-1 (high confidence, OpenRouter default), aws:us-east-2 and aws:us-west-2 (medium; typical `us.` destinations). Evidence is official, from OpenRouter and AWS.
- **Amazon Bedrock (EU):** candidate is aws:eu-west-1 [IE] (high, official OpenRouter default). If an `eu.` profile is used, other EU regions such as eu-central-1 [DE], eu-west-3 [FR], eu-north-1 [SE-SE3] and eu-south-1 [IT-NO] are also possible (low, inferred).
- **Google Vertex (US):** candidate is gcp:us-central1 [US-MIDW-MISO] (medium; OpenRouter's recommended US value, not confirmed as its own default).
- **Google Vertex (EU):** candidate is gcp:europe-west1 [BE] (medium). gcp:europe-west4 [NL] is also possible (low).
- **Google AI Studio:** Gemini Developer API traffic has no published region, so treat it as "global / unknown Google fleet". No source was found that gives AI Studio's serving regions.
- **Azure:** for global-domain traffic, treat as unknown worldwide (Global Standard). For EU, candidates are azure:swedencentral [SE-SE3] and azure:westeurope [NL] (medium, from OpenRouter's examples). For US, azure:eastus / eastus2 are plausible but unconfirmed (low, inferred).
- **Practical rule:** on the default `openrouter.ai` domain, the location of Bedrock, Vertex and Azure inference is effectively unknown within at least a geography. Model it as a weighted mix, not as one zone.

### Gaps
- No source was found that states which exact region or profile OpenRouter's own (non-BYOK) Bedrock, Vertex and Azure keys use on the global domain.
- The exact OpenRouter UI labels, such as "Google Vertex (Europe)" or "Amazon Bedrock (US)", could not be confirmed by fetch.
- Per-model Vertex region availability tables did not render.
- The Azure Data Zone region membership page was not retrieved.

---

## 2. OpenAI (first-party API)

### Takeaway
The OpenAI API has regional hosts:
- `us.api.openai.com` and `eu.api.openai.com`, which OpenRouter uses for regional projects
- a Japan host, `jp.api.openai.com`, documented by OpenAI

The default `api.openai.com` is global and has no disclosed region. Physical serving most plausibly spans Azure regions and Stargate / OCI (Abilene, TX). No source confirms which site serves production API traffic.

### Cited Findings
- **OpenRouter's use of OpenAI regions:** regional projects route to `https://eu.api.openai.com` or `https://us.api.openai.com`. A plain key uses global `api.openai.com` and is never used on regional domains — [OpenRouter in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing)
- **OpenAI data residency docs:** regional endpoints exist, including eu.api.openai.com and a Japan endpoint, and the project region is fixed at creation — [OpenAI data residency guide](https://developers.openai.com/api/docs/guides/data-residency?site_locale=en)
- **European data residency:** OpenAI launched it in 2025, with in-region processing of API requests for eligible endpoints — [OpenAI: Introducing data residency in Europe](https://openai.com/index/introducing-data-residency-in-europe/)
- **At-rest residency:** at-rest storage covers Europe, UK, US, Canada, Japan, South Korea, Singapore, India, Australia and UAE. That list concerns storage, not necessarily inference — [OpenAI: expanding data residency](https://openai.com/index/expanding-data-residency-access-to-business-customers-worldwide); [OpenAI help 9903489](https://help.openai.com/en/articles/9903489)
- **Stargate Abilene (Jul 2025):** parts of the Abilene, TX site were running "early training and inference workloads" on OCI with NVIDIA GB200 — [OpenAI: Stargate advances with Oracle](https://openai.com/index/stargate-advances-with-partnership-with-oracle/)
- **Additional Stargate sites (Sep 2025):** OpenAI announced further sites. Bloomberg-sourced reporting names Texas, New Mexico, Ohio, Michigan, Wisconsin and Wyoming as additional Oracle-built sites — [OpenAI: five new Stargate sites](https://openai.com/index/five-new-stargate-sites/)

### Inferences
- **OpenAI (global `api.openai.com`):** location unknown. Candidates:
  - Azure US regions, e.g. azure:eastus2 / southcentralus (low, inferred from the Microsoft partnership)
  - Abilene, TX [US-TEX-ERCO] (low; officially confirmed only for "early inference")
- **OpenAI (EU endpoint):** in-region Europe, specific site undisclosed (official that it is in-EU; site unknown). If forced to choose, use an EU average or Azure EU regions (low, inferred).
- **OpenAI via Azure on OpenRouter:** see Azure in section 1.

### Gaps
- No public source maps OpenAI API traffic to specific Azure regions, OCI regions, CoreWeave or Google Cloud sites.
- OpenAI model-name details in search snippets (e.g. "GPT-6.2") could not be verified and are omitted.

---

## 3. Anthropic (first-party API)

### Takeaway
Anthropic's API is a single global host with an `inference_geo` parameter. `"global"` is the default and `"us"` restricts inference to US infrastructure. There is no EU option.

Anthropic runs on three compute platforms: AWS Trainium (Project Rainier, New Carlisle, Indiana), Google Cloud TPUs (up to 1M TPUs, more than 1 GW from 2026), and NVIDIA GPUs. It is also building its own Fluidstack data centres in Texas and New York. No public source maps API traffic to specific regions.

### Cited Findings
- **`inference_geo` parameter:** values are `"global"` (default) and `"us"`; `"us"` limits inference to US-based infrastructure. It is priced at 1.1x for Claude 4.6 and later. It is not applied on Microsoft Foundry, where US Data Zone Standard is used instead — [Claude docs: data residency](https://platform.claude.com/docs/en/manage-claude/data-residency)
- **OpenRouter's handling:** OpenRouter adds `inference_geo: "us"` for Claude 4.6 and later when a key is declared US. Anthropic has "no EU option" — [OpenRouter in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing)
- **Google TPU deal (Oct 23, 2025):** up to 1M TPUs, more than 1 GW expected in 2026. Google says the TPUs are to "train and serve" Claude. Amazon remains the "primary training partner and cloud provider" — [Anthropic news](https://anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services); [Google Cloud press](https://www.googlecloudpresscorner.com/2025-10-23-Anthropic-to-Expand-Use-of-Google-Cloud-TPUs-and-Services?s=31)
- **Fluidstack build-out (Nov 12, 2025):** a $50B plan to build data centres with Fluidstack in Texas and New York, coming online through 2026 — [Anthropic news](https://www.anthropic.com/news/anthropic-invests-50-billion-in-american-ai-infrastructure?from_blog=true); [TechCrunch](https://www.techcrunch.com/2025/11/12/anthropic-announces-50-billion-data-center-plan/)
- **Project Rainier location:** an $11B AWS campus in New Carlisle, Indiana (Trainium2) — [Converge Digest](https://convergedigest.com/what-we-know-about-anthropics-infrastructure-commitments-so-far/). Introl says the cluster spans Pennsylvania, Indiana and Mississippi, which conflicts with the single-site description — [Introl](https://introl.com/blog/anthropic-50-billion-data-center-plan-december-2025)
- **Unverified Colossus claim:** a single low-authority source (NextBigFuture, Jun 2026) claims xAI's Colossus 1 is leased to Anthropic for inference. It is not corroborated — [NextBigFuture](https://www.nextbigfuture.com/2026/06/spacexai-5-data-center-locations-more-energy-rubin-chips-300-billion-revenue-runrate.html)

### Inferences
- **Anthropic (direct, global):** mixed fleet, unknown. Candidates:
  - aws:us-east-1 / us-east-2 / us-west-2 (low–medium, inferred from AWS being the primary cloud)
  - New Carlisle, IN [US-MIDA-PJM] (low, reported site; serving role unconfirmed; utility is AEP/I&M, which is in PJM)
  - GCP US TPU regions such as gcp:us-central1 / us-east5 (low, inferred)
  - Texas [US-TEX-ERCO] and New York [US-NY-NYIS] Fluidstack sites (low; reported, completion date uncertain)
- **Anthropic with `inference_geo: us`:** the US is confirmed (official), but the zone is unknown, so use a US-average mix.

### Gaps
- Anthropic publishes no region list for first-party API serving.
- The operational status of the Texas and New York sites in late 2026 is unconfirmed.

---

## 4. xAI, Mistral, Cohere, Perplexity, AI21, Inflection, Meta

### Takeaway
- **xAI:** compute is concentrated in Memphis, TN [US-TEN-TVA] and Southaven, MS. Sources say these sites both train and run Grok, but xAI does not document API serving regions.
- **Mistral:** official docs confirm an EU endpoint (`api.eu.mistral.ai`) served from "multiple data centers in EU and EFTA countries". Own compute is in Essonne, France [FR] (2026) and Sweden via EcoDataCenter, and Google Cloud is reported as a subprocessor.
- **Cohere:** runs on Oracle OCI.
- **Perplexity:** historically AWS, with Cerebras for Sonar.
- **AI21:** first-party API region undisclosed; on clouds it is us-east-1 / Azure regions.
- **Inflection and Meta:** no data found.

### Cited Findings
**xAI**
- Colossus is in a former Electrolux plant in South Memphis, launched Sep 2024 for Grok training — [xAI Memphis](https://x.ai/memphis); [TechCrunch](https://techcrunch.com/2025/03/07/elon-musks-ai-company-xai-acquires-1-million-square-foot-property-in-memphis)
- xAI uses its data centres to "train and run" Grok. The portfolio has expanded into Mississippi (Southaven), with two additional Mississippi campuses — [DCD](https://datacenterdynamics.com/en/news/spacexai-launching-two-additional-data-center-campuses-in-mississippi-to-further-expand-colossus-2); [SemiAnalysis Colossus 2](https://newsletter.semianalysis.com/p/xais-colossus-2-first-gigawatt-datacenter)
- A Southaven, MS site is listed as an "AI inference data center" under construction (directory listing, low authority) — [Baxtel](https://baxtel.com/data-center/xai-macrohardrr)

**Mistral**
- **Official EU endpoint:** `api.eu.mistral.ai` serves inference from multiple EU/EFTA data centres. Account, billing and log data may be processed outside the zone — [Mistral regional inference](https://docs.mistral.ai/inference/regional-inference)
- **Essonne cluster:** Mistral raised $830M of debt (Mar 2026) for 13,800 GB300 GPUs and 44 MW at an Eclairion data centre in Bruyères-le-Châtel, Essonne, for inference and training. The online date is reported as Q2 or H2 2026 — [DCD](https://datacenterdynamics.com/en/news/mistral-ai-raises-830m-in-debt-financing-for-data-center-in-paris-france); [Euronews](https://www.euronews.com/2026/03/30/europe-needs-ai-cloud-infrastructure-mistral-raises-830m-for-data-centre-near-paris). FrenchWeb reports that Fluidstack withdrew and the original plan was revised, which conflicts with the other reports — [FrenchWeb](https://www.frenchweb.fr/mistral-mobilise-705-millions-deuros-pour-son-data-center-et-avancerait-desormais-seul/461087)
- **Sweden:** a €1.2B EcoDataCenter deal (Feb 2026) — [Techzine](https://www.techzine.eu/news/applications/140079/mistral-raises-e723m-to-expand-its-ai-infrastructure)
- **Digital Realty:** a 10 MW Mistral cluster in Paris (May 2026) — [DCD](https://www.datacenterdynamics.com/en/news/mistral-ai-leverages-digital-realty-to-expand-its-ai-services-across-europe-digital-realty-to-host-10-mw-mistral-ai-compute-cluster-as-europe-ramps-up-ai-capacity-paris-france-may-28-2026-digital-realty-nyse-dlr-the-worlds-largest-clo/)
- **Google Cloud subprocessor:** a secondary source says Mistral's primary inference subprocessor is Google Cloud (Ireland as the EU default; a US option was added in Feb 2025) — [Waimakers](https://www.waimakers.com/en/resources/ai-data-security/mistral-ai). Not verified against [trust.mistral.ai/subprocessors](https://trust.mistral.ai/subprocessors).

**Cohere**
- Oracle case study titled "Cohere trains and deploys its generative AI models on OCI" (page returned 403; title only) — [Oracle](https://www.oracle.com/cloud/technical-case-studies/cohere/)
- Cohere is also available via Bedrock, SageMaker, Azure and OCI — [Cohere deployment options](https://docs.cohere.com/docs/deployment-options)

**Perplexity**
- AWS case study: Perplexity uses AWS for training and inference, and its API Sonar models were hosted on AWS (date approx. 2024) — [AWS case study](https://aws.amazon.com/solutions/case-studies/perplexity-bedrock-case-study)
- Cerebras powered Sonar for Pro users from Feb 2025. At launch, the API was "not yet" on Cerebras — [Cerebras PR](https://www.cerebras.ai/press-release/cerebras-powers-perplexity-sonar-with-industrys-fastest-ai-inference); [Perplexity blog](https://perplexity.ai/hub/blog/meet-new-sonar)

**AI21**
- Jamba 1.5 launched on Bedrock in us-east-1 (2024) — [AWS blog](https://aws.amazon.com/es/blogs/aws/jamba-1-5-family-of-models-by-ai21-labs-is-now-available-in-amazon-bedrock/)
- Azure lists Jamba 1.5 Mini in East US 2 and Sweden Central — [Azure serverless availability](https://learn.microsoft.com/en-ca/azure/ai-studio/how-to/deploy-models-serverless-availability)

### Inferences
- **xAI:** Memphis, TN [US-TEN-TVA] (medium; reported; serving role is implied rather than documented). Southaven, MS [US-MIDW-MISO, served by Entergy Mississippi] (low–medium, reported). Both sites rely partly on on-site gas turbines, so grid-zone intensity may understate the real figure (inferred).
- **Mistral:** [FR] (medium; the company is France-based and has an official EU endpoint, while the Essonne site is reported). gcp:europe-west1 [BE] or a GCP Ireland region (low, from a secondary source). [SE-SE3] (low; reported investment, serving unconfirmed). For a single value, use an EU mix weighted to FR.
- **Cohere:** OCI, with region unknown. Oracle is headquartered in Austin and Cohere in Toronto, but no region is documented (unknown). Use a North America average (low).
- **Perplexity:** aws:us-east-1 (low; inferred from the AWS case study plus the AWS default region). Cerebras data centres in Oklahoma City / Minneapolis etc. are possible but unverified here (low, inferred).
- **AI21 (direct):** no region found. If routed via cloud, use aws:us-east-1 (official for Bedrock) or azure:eastus2 / swedencentral (official for Azure).

### Gaps
- **Inflection:** not researched; no sources found. Its API reportedly ran on Microsoft Azure or CoreWeave historically, but this is unverified and should be treated as unknown.
- **Meta:** not researched. Meta is not known to be a first-party inference provider on OpenRouter; Llama models are served by third parties.
- **Cohere:** no OCI region list was found.
- **Perplexity:** current Sonar API hosting is undisclosed.
- **Mistral:** the subprocessor list was not fetched directly.
- **xAI:** no developer-doc statement on API serving regions.
