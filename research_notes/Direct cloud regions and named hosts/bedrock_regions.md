# Amazon Bedrock: open-weight model regions, inference modes, and AWS per-region PUE

Retrieved 2026-12-10. Primary sources:
- RC = Bedrock "Regional availability" page, which replaced the old "Model support by AWS Region" page (that page now says "Information previously on this page has moved"): https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html (old URL: https://docs.aws.amazon.com/bedrock/latest/userguide/models-regions.html). It has no visible "last updated" date.
- Per-model cards (linked from https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html). Their format is `https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-<vendor>-<model>.html`.
- PUE: https://sustainability.aboutamazon.com/products-services/aws-cloud and its CSV, https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/12-the-cloud/aws-pue-wue.csv
- Region geography: https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html

How the RC tables are laid out: each model has a table. The rows are Regions and the columns are "In-Region (bedrock-mantle)", "In-Region (bedrock-runtime)", "Geo (bedrock-runtime)" and "Global (bedrock-runtime)". I parsed the check-mark icons (alt text "supported" or "not-supported") from the raw HTML. "In-Region" means on-demand serving in that Region. Geo and Global are cross-Region inference profiles, and the Region in the row is the *source* Region.

## Q1. Which listed models does Bedrock serve, in which Regions, and in what mode?

### Takeaway
Most newer open-weight models on Bedrock are served on-demand in-Region in a broad set of 8 to 13 Regions. These are Qwen3 32B, Qwen3 235B, DeepSeek V3.1/V3.2, Kimi K2.5, GLM 4.7/5, MiniMax M2.x and gpt-oss-120b, plus Gemma 3 27B in 10 Regions. The set always includes eu-north-1 (Stockholm), except for Gemma 3 27B and MiniMax M2. The Meta Llama models and DeepSeek-R1 remain US-only, mostly through the `us.` Geo profile. **No listed model is served in-Region in ca-central-1 or eu-west-3 (Paris).** These two Regions are reachable only through Global profiles (Kimi K3, Kimi K3.1, GLM 5.3, GLM 5.4) and, for Kimi K3 from ca-central-1, through the US Geo profile. Qwen3 14B, Mistral Small 3.1 and Qwen3.5 397B are not on Bedrock.

### Cited Findings

**Abbreviations:** e1 = us-east-1, e2 = us-east-2, w1 = us-west-1, w2 = us-west-2, euC1 = eu-central-1, euN1 = eu-north-1, euS1 = eu-south-1, euW1 = eu-west-1, euW2 = eu-west-2, euW3 = eu-west-3, apNE1 = ap-northeast-1, apS1 = ap-south-1, apSE2 = ap-southeast-2, apSE3 = ap-southeast-3 (Jakarta), saE1 = sa-east-1, caC1 = ca-central-1.

The "13-Region set" used below is e1, e2, w2, euC1, euN1, euS1, euW1, euW2, apNE1, apS1, apSE2, apSE3 and saE1.

| Requested model | What Bedrock serves (model name in docs) | In-Region on-demand Regions | Cross-Region profiles | Source |
|---|---|---|---|---|
| Llama 3.1 8B | Llama 3.1 8B Instruct (`meta.llama3-1-8b-instruct-v1:0`) | **w2 only** | US Geo `us.meta.llama3-1-8b-instruct-v1:0` from e1, e2 or w2. Destinations are e1, e2 and w2. | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html); [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-meta-llama-3-1-8b-instruct.html) |
| Qwen3 14B | **Not offered.** The nearest options are Qwen3 32B and Qwen3-Coder-30B-A3B. | n/a | n/a | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) (Qwen section lists only Qwen3 Coder Next, Coder 480B, 235B 2507, VL 235B, Next 80B, 32B, Coder-30B-A3B) |
| Mistral Small 3.1 24B | **Not offered.** "Mistral Small" on Bedrock is `mistral.mistral-small-2402-v1:0`, the 2024 Mistral Small 1, served in-Region in e1 only. The closest 24B model is **Magistral Small 2509**. | Magistral Small 2509: e1, e2, w2, euS1, euW1, euW2, apNE1, apS1, apSE2, saE1 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html); [Mistral Small card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-mistral-ai-mistral-small.html) |
| Gemma 3 27B | Listed as "Gemma 3 27B PT" | e1, e2, w2, euS1, euW1, euW2, apNE1, apS1, apSE2, saE1 (bedrock-mantle and bedrock-runtime) | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html); [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-google-gemma-3-27b-pt.html) |
| Qwen3 32B | Qwen3 32B | **13-Region set** (includes euN1 and saE1) | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| Llama 3.3 70B | Llama 3.3 70B Instruct | **e2 only** | US Geo `us.meta.llama3-3-70b-instruct-v1:0` from e1, e2 or w2. Destinations are e1, e2 and w2. | [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-meta-llama-3-3-70b-instruct.html) |
| Llama 3.1 405B | Llama 3.1 405B Instruct | w2, marked "Legacy (EOL: 2026-07-07)" | US Geo from e2, also marked "Legacy (EOL: 2026-07-07)" | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| Llama 4 Maverick | Llama 4 Maverick 17B Instruct | **none** | US Geo `us.meta.llama4-maverick-17b-instruct-v1:0`. From e1, e2 or w2 it routes to e1, e2 and w2. From w1 it routes to e1, e2, w1 and w2. | [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-meta-llama-4-maverick-17b-instruct.html) |
| Qwen3 235B A22B | Qwen3 235B A22B 2507 | e2, w2, euC1, euN1, euS1, euW2, apNE1, apS1, apSE2, apSE3 (**not e1, euW1 or saE1**) | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| Qwen3.5 397B A17B | **Not offered.** Close variants are listed in the next row. | n/a | n/a | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| (variants) | Qwen3 Coder 480B A35B | e2, w2, euN1, euW2, apNE1, apS1, apSE2, apSE3 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| (variants) | Qwen3 VL 235B A22B and Qwen3 Next 80B A3B | Both: e1, e2, w2, euS1, euW1, euW2, apNE1, apS1, apSE2, saE1 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| DeepSeek V3 / R1 | **DeepSeek V3.2** | e1, e2, w2, euN1, euW2, apNE1, apS1, apSE2, apSE3, saE1 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| | DeepSeek-V3.1 | e2, w2, euN1, euW2, apNE1, apS1, apSE2, apSE3 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| | DeepSeek-R1 | **none** | US Geo only, `us.deepseek.r1-v1:0`, from e1, e2 or w2. Destinations are e1, e2 and w2. | [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-deepseek-deepseek-r1.html) |
| Kimi K2 / K2.5 | **Kimi K2.5** | e1, e2, w2, euN1, euW2, apNE1, apS1, apSE2, apSE3, saE1 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| | Kimi K2 Thinking (on its model card only, not in RC) | e1, e2, w2, apNE1, apS1, apSE2, saE1, apSE3, ap-southeast-4, ap-northeast-2, ap-southeast-1, euN1, euW2 | none | [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k2-thinking.html) |
| | Kimi K3 (newer, launched 18 Sept 2026) and Kimi K3.1 Pro Highspeed | **none** | US Geo `us.moonshotai.kimi-k3` from e1, e2, w1, w2, caC1 or ca-west-1. India Geo `in.moonshotai.kimi-k3` from ap-south-1 or ap-south-2. Global `global.moonshotai.kimi-k3` from about 32 commercial source Regions, including euN1, euW3, caC1 and saE1. | [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html) |
| GLM 4.x / 5 | GLM 4.7 and GLM 5 | Both: e1, e2, w2, euN1, euW2, apNE1, apS1, apSE2, apSE3, saE1 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| | GLM 4.7 Flash | 13-Region set | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| | GLM 5.3 (launched 5 Oct 2026) and GLM 5.4 | **none** | US Geo from e1, e2, w1 or w2. Global from every commercial Region, including caC1, euW3, euN1 and saE1. | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html); [GLM 5.3 card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-3.html) |
| MiniMax M2 / M2.5 | MiniMax M2 | e1, e2, w2, euS1, euW1, euW2, apNE1, apS1, apSE2, saE1 | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| | MiniMax M2.1 and MiniMax M2.5 | 13-Region set | none | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |
| gpt-oss-120b | gpt-oss-120b (gpt-oss-20b has the same Regions) | 13-Region set, plus GovCloud: us-gov-west-1 in-Region, and US-gov Geo | none commercial | [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html) |

**Region view.** These Regions have in-Region on-demand serving of a listed model or its nearest variant. Source for every row: [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html).

- **eu-north-1 (Stockholm):** Qwen3 32B, Qwen3 235B 2507, Qwen3 Coder 480B, DeepSeek V3.1, DeepSeek V3.2, Kimi K2.5, Kimi K2 Thinking (card only), GLM 4.7, GLM 4.7 Flash, GLM 5, MiniMax M2.1, MiniMax M2.5 and gpt-oss-120b. It does **not** have Gemma 3 27B, MiniMax M2, Magistral or any Llama model.
- **ca-central-1:** none. Kimi K3 is available through US Geo (from ca-central-1 it routes to ca-central-1, e1, e2 and w2) and through Global. GLM 5.3, GLM 5.4 and Kimi K3.1 are available through Global only.
- **eu-west-3 (Paris):** none. Kimi K3, Kimi K3.1, GLM 5.3 and GLM 5.4 are available through Global only. (Pixtral Large, which is not on the list, has an EU Geo profile that includes eu-west-3.)
- **sa-east-1:** Qwen3 32B, Gemma 3 27B, DeepSeek V3.2, Kimi K2.5, Kimi K2 Thinking, GLM 4.7, GLM 4.7 Flash, GLM 5, MiniMax M2, MiniMax M2.1, MiniMax M2.5, gpt-oss-120b, Magistral Small and the Qwen3 VL and Next variants. It does **not** have Qwen3 235B or DeepSeek V3.1.
- **eu-central-1:** Qwen3 32B, Qwen3 235B 2507, GLM 4.7 Flash, MiniMax M2.1, MiniMax M2.5 and gpt-oss-120b. Gemma 4 models are on bedrock-mantle only. It does **not** have DeepSeek, Kimi, GLM 4.7, GLM 5 or Gemma 3.
- **eu-west-2 (London):** every model in the 13-Region set and the 10-Region sets. This includes Gemma 3, MiniMax M2, Magistral, DeepSeek V3.1, DeepSeek V3.2, Kimi K2.5, GLM 4.7, GLM 5 and Qwen3 Coder Next.
- **ap-northeast-1, ap-south-1, ap-southeast-2:** the same broad coverage as eu-west-2.
- **us-west-2:** the broad coverage, plus Llama 3.1 8B in-Region and Llama 3.1 405B (legacy).
- **us-east-2:** the broad coverage, plus Llama 3.3 70B in-Region.
- **us-east-1:** the broad coverage except Qwen3 235B, DeepSeek V3.1 and Qwen3 Coder 480B. It is the only Region for the old Mistral Small 2402.
- **eu-west-1 (Ireland):** Qwen3 32B, Gemma 3 27B, MiniMax M2, MiniMax M2.1, MiniMax M2.5, GLM 4.7 Flash, gpt-oss-120b and Magistral. It does **not** have DeepSeek, Kimi K2.5, GLM 4.7, GLM 5 or Qwen3 235B. This matters because the repo already tags eu-west-1 for Bedrock.

### Inferences
- The repo's current Bedrock tags (us-east-1, us-east-2, us-west-2, us, eu-west-1, global) miss eu-north-1. Stockholm is the lowest-carbon AWS Region that serves most of the listed frontier open-weight models in-Region: DeepSeek V3.2, Kimi K2.5, GLM 5, Qwen3 235B, gpt-oss-120b and MiniMax M2.5. sa-east-1 (hydro-heavy Brazil) is a second low-carbon option for many of them, though not for Qwen3 235B or DeepSeek V3.1.
- Meta Llama models (3.1 8B, 3.3 70B, Maverick) and DeepSeek-R1 are US-only. For those models, the existing "us" tag, meaning the e1/e2/w2 mix, is correct.
- The Global profiles for GLM 5.3, GLM 5.4, Kimi K3 and Kimi K3.1 can process a request in "any supported commercial AWS Region worldwide" ([Kimi K3 card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html)). The grid for these models therefore cannot be pinned down. A fleet or global average is the defensible choice.

### Gaps and conflicts
- **Kimi K2 Thinking** has a model card listing in-Region availability in 13 Regions, but it has no table on the RC page. It may be retiring: the card gives "EOL no sooner than Nov 06, 2026". This could not be resolved.
- **MiniMax M2.5** has two tables on the RC page. One lists only e1 and w2; the other lists 13 Regions. They are probably two variants or endpoints, but the page does not say which.
- **Llama 3.1 405B** is shown as "Legacy (EOL: 2026-07-07)". That date is already past as of 2026-12-10, yet the model is still listed. Treat it as likely unavailable.
- The DeepSeek V3.2 card says "EOL no sooner than: Dec 01, 2026", and that date has now passed. The model is still listed as available, with no legacy flag.
- The name "Gemma 3 27B **PT**" suggests the pretrained checkpoint, while Bedrock's 12B and 4B entries are "IT". It is unclear whether Bedrock serves an instruction-tuned 27B.
- The Mistral Small card shows a "Model launch date: Dec 16, 2025" for `mistral-small-2402`, which looks inconsistent. It may be a re-launch date.
- The meaning of the separate "bedrock-mantle" in-Region column is not defined in the parts I read. In every listed model the mantle and runtime columns match, except Gemma 4, which is mantle-only.
- Qwen3 14B, Mistral Small 3.1 and Qwen3.5 397B do not appear anywhere on Bedrock. I did not check whether they can be run through Custom Model Import or Marketplace, because that was out of scope.

## Q2. Which destination Regions do the cross-Region profiles route to?

### Takeaway
Every profile for a listed model uses the US Geo profile, the India Geo profile (Kimi K3) or the Global profile. **No listed open-weight model has an EU or APAC Geo profile.** From e1, e2 or w2, the US Geo profile routes to e1, e2 and w2. Calls from us-west-1 can also route to us-west-1, and calls from Canadian sources can also route to that Canadian Region. Global profiles route to all commercial Regions.

### Cited Findings
- US Geo destinations for Llama 3.1 8B, Llama 3.3 70B and DeepSeek-R1 are e1, e2 and w2, from any of the three source Regions. Source: [Llama 3.1 8B card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-meta-llama-3-1-8b-instruct.html), [Llama 3.3 70B card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-meta-llama-3-3-70b-instruct.html), [R1 card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-deepseek-deepseek-r1.html).
- Llama 4 Maverick (US Geo): from w1 it routes to e1, e2, w1 and w2; from other sources it routes to e1, e2 and w2. Source: [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-meta-llama-4-maverick-17b-instruct.html).
- Kimi K3: Source: [card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html).
  - The `us.` profile from ca-central-1 routes to ca-central-1, e1, e2 and w2. From ca-west-1 it routes to ca-west-1, e1, e2 and w2.
  - The `in.` profile routes only between ap-south-1 and ap-south-2.
  - The `global.` profile routes to "any supported commercial AWS Region worldwide".
- "The destination Regions for Global cross-Region inference profiles include all commercial Regions." Destinations can include opt-in Regions even if the account has not enabled them. Source: [inference-profiles-support](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html).
- Geography-tied profiles keep a fixed destination list, while Global profiles "can change over time". AWS also says not to rely on the prefix alone, and to call GetInferenceProfile from each source Region. Source: [inference-profiles-support](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html).
- **Conflicting doc text:** the same page still says the Global profile "is currently only supported on Anthropic Claude Sonnet 4". That statement is out of date, because GLM 5.3, GLM 5.4, Kimi K3 and Kimi K3.1 all list Global support. Source: [inference-profiles-support](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html) vs [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html).
- Geo prefixes in use: US, CA, EU, APAC, JP, AU and IN. `au.` routes only among Australian Regions, while `apac.` can route to any supported APAC Region. Source: [RC](https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html).

### Inferences
- For carbon attribution, a "us" Bedrock profile for these models means a mix of e1, e2 and w2. That is PJM, PJM, and Pacific Northwest (BPA or PacifiCorp). The repo's existing "us (those three)" mapping matches the docs.

### Gaps
- The docs give no traffic weights across destination Regions. AWS says only that routing is "optimizing for performance" ([inference-profiles-support](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html)).
- I did not extract GLM 5.3 and GLM 5.4 Geo destination tables, because the card text I parsed had no destination section. By analogy, US Geo from e1, e2 or w2 is likely e1, e2 and w2, but this is unverified.

## Q3. Does AWS publish PUE per Region?

### Takeaway
Yes. Amazon's sustainability site publishes an annual average PUE per AWS Region for 2022 to 2025, with a downloadable CSV. In 2025 the global fleet PUE was **1.14**. The CSV includes Stockholm, Paris and São Paulo, which the rendered HTML table drops. Milan (eu-south-1), Zurich (eu-central-2) and Seoul (ap-northeast-2) have no figure.

### Cited Findings
Source for all values: [AWS cloud sustainability page](https://sustainability.aboutamazon.com/products-services/aws-cloud) and its [PUE/WUE CSV](https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/12-the-cloud/aws-pue-wue.csv). The figures are "average PUE and WUE ratings for data center regions operated by AWS between January 1 and December 31 of each year". A dash (—) means AWS operated data centres there for less than 12 months; N/A means no water was used for cooling. WUE is in L/kWh.

| Region | PUE 2022 | PUE 2023 | PUE 2024 | **PUE 2025** | WUE 2025 |
|---|---|---|---|---|---|
| Global fleet | 1.15 | 1.15 | 1.15 | **1.14** | 0.12 |
| Europe (geo avg) | 1.11 | 1.11 | 1.11 | 1.11 | 0.05 |
| North America (geo avg) | 1.14 | 1.14 | 1.14 | 1.14 | 0.08 |
| Central/South America (geo avg) | — | 1.18 | 1.17 | 1.14 | 0.09 |
| Asia Pacific (geo avg) | 1.26 | 1.28 | 1.27 | 1.25 | 1.1 |
| us-east-1 | 1.16 | 1.15 | 1.15 | **1.15** | 0.06 |
| us-east-2 | 1.12 | 1.12 | 1.13 | **1.12** | 0.06 |
| us-west-1 | 1.17 | 1.17 | 1.18 | **1.18** | 0.39 |
| us-west-2 | 1.13 | 1.13 | 1.12 | **1.12** | 0.12 |
| ca-central-1 | 1.26 | 1.22 | 1.19 | **1.19** | 0.06 |
| ca-west-1 | — | — | 1.17 | **1.13** | 0.04 |
| eu-north-1 (Stockholm) | 1.12 | 1.12 | 1.10 | **1.09** | 0.02 |
| eu-west-1 (Ireland) | 1.10 | 1.10 | 1.11 | **1.10** | 0.02 |
| eu-west-2 (London) | — | — | — | **1.23** | 0.14 |
| eu-west-3 (Paris) | — | — | — | **1.35** | N/A |
| eu-central-1 (Frankfurt) | 1.32 | 1.33 | 1.35 | **1.24** | 0.17 |
| eu-south-2 (Spain) | — | 1.11 | 1.07 | **1.06** | 0.12 |
| sa-east-1 (São Paulo) | — | 1.18 | 1.17 | **1.14** | 0.09 |
| ap-northeast-1 (Tokyo) | 1.30 | 1.32 | 1.27 | **1.25** | 1.22 |
| ap-northeast-3 (Osaka) | — | — | — | **1.46** | N/A |
| ap-south-1 (Mumbai) | 1.43 | 1.44 | 1.42 | **1.40** | N/A |
| ap-south-2 (Hyderabad) | — | 1.50 | 1.46 | **1.43** | N/A |
| ap-southeast-1 (Singapore) | 1.33 | 1.30 | 1.32 | **1.30** | 1.57 |
| ap-southeast-2 (Sydney) | — | — | 1.16 | **1.14** | 0.10 |
| ap-southeast-3 (Jakarta) | 1.39 | 1.35 | 1.40 | **1.29** | 2.85 |
| ap-southeast-4 (Melbourne) | — | — | 1.07 | **1.07** | 0.06 |
| ap-southeast-7 (Thailand) | — | — | — | **1.38** | N/A |
| af-south-1 | 1.36 | 1.24 | 1.24 | **1.19** | N/A |
| me-south-1 (Bahrain) | 1.38 | 1.32 | 1.33 | **1.33** | N/A |
| me-central-1 (UAE) | — | 1.36 | 1.27 | **1.25** | N/A |
| il-central-1 (Tel Aviv) | — | — | — | **1.27** | N/A |
| cn-northwest-1 (Ningxia) | 1.28 | 1.26 | 1.25 | **1.25** | N/A |

- The rendered HTML table on the page ends at "Europe (London)" and leaves out Stockholm, Paris, Spain, São Paulo, Bahrain, UAE and Tel Aviv. The CSV linked from the same page includes them. Source: [page](https://sustainability.aboutamazon.com/products-services/aws-cloud) vs [CSV](https://sustainability.aboutamazon.com/content/dam/sustainability-marketing-site/12-the-cloud/aws-pue-wue.csv).

### Inferences
- The repo's fleet PUE of 1.14 matches AWS's 2025 global figure. Per-Region values range from 1.06 (Spain) and 1.09 (Stockholm) up to 1.46 (Osaka).
- Paris (1.35) has notably worse PUE than Stockholm (1.09). Paris serves no listed model in-Region anyway.
- For Regions without a value, the geography average is the obvious fallback. For Milan, Zurich and Seoul that would be Europe 1.11 or APAC 1.25.

### Gaps
- No published PUE for eu-south-1 (Milan), eu-central-2 (Zurich), ap-northeast-2 (Seoul), us-gov Regions, mx-central-1 or the newer APAC Regions (Taipei, Malaysia, New Zealand). eu-south-1 matters because it serves Gemma 3, MiniMax and Qwen3.
- 2026 figures are not yet published. 2025 is the latest year.
- I found no statement on whether these PUE figures cover only AWS self-operated sites or also colocation. The page says "data center regions operated by AWS".

## Q4. Where is each Region physically, and which Electricity Maps zone fits?

### Takeaway
AWS publishes only the country for each Region, not the city or grid zone. The Electricity Maps zones below are inferred from the Region's named city and widely reported siting. They are not AWS statements.

### Cited Findings
- Country per Region, from [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html):
  - United States: us-east-1 (N. Virginia), us-east-2 (Ohio), us-west-1 (N. California), us-west-2 (Oregon)
  - Canada: ca-central-1, ca-west-1 (Calgary)
  - Sweden: eu-north-1 (Stockholm)
  - Ireland: eu-west-1
  - United Kingdom: eu-west-2 (London)
  - France: eu-west-3 (Paris)
  - Germany: eu-central-1 (Frankfurt)
  - Switzerland: eu-central-2 (Zurich)
  - Italy: eu-south-1 (Milan)
  - Spain: eu-south-2
  - Brazil: sa-east-1 (São Paulo)
  - Japan: ap-northeast-1 (Tokyo), ap-northeast-3 (Osaka)
  - India: ap-south-1 (Mumbai), ap-south-2 (Hyderabad)
  - Australia: ap-southeast-2 (Sydney), ap-southeast-4 (Melbourne)
  - Indonesia: ap-southeast-3 (Jakarta)
  - Singapore: ap-southeast-1
  - South Korea: ap-northeast-2 (Seoul)
- Opt-in (disabled by default) Regions include eu-south-1, eu-south-2, eu-central-2, ca-west-1, ap-southeast-3, ap-southeast-4 and ap-south-2. Bedrock cross-Region profiles may still route to them. Sources: [AWS Regions](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html); [inference-profiles-support](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html).

### Inferences (zone mapping, not AWS-sourced)
- us-east-1 → US-MIDA-PJM (Northern Virginia)
- us-east-2 → US-MIDA-PJM (central Ohio is PJM/AEP territory)
- us-west-1 → US-CAL-CISO
- us-west-2 → US-NW-BPAT is the common choice. The Oregon sites around Boardman/Umatilla may instead fall in a PacifiCorp or UMEC area (US-NW-PACW), so this is uncertain.
- ca-central-1 → CA-QC (Montréal)
- ca-west-1 → CA-AB
- eu-north-1 → SE-SE3 (the Stockholm-area sites are in bidding zone SE3)
- eu-west-1 → IE
- eu-west-2 → GB
- eu-west-3 → FR
- eu-central-1 → DE
- eu-central-2 → CH
- eu-south-1 → IT-NO (Milan)
- eu-south-2 → ES (Aragón)
- sa-east-1 → BR-CS (São Paulo state is in the SE/CO subsystem)
- ap-northeast-1 → JP-TK
- ap-northeast-3 → JP-KN
- ap-south-1 → IN-WE (Maharashtra; check the zone naming in the current Electricity Maps zone list)
- ap-south-2 → IN-SO (Telangana)
- ap-southeast-2 → AU-NSW
- ap-southeast-4 → AU-VIC
- ap-southeast-3 → ID
- ap-southeast-1 → SG
- ap-northeast-2 → KR

### Gaps
- AWS does not publish data-centre city, county or grid operator for any Region. The mappings above rely on the Region names and general public knowledge, and I fetched no source to verify them. The us-west-2 balancing authority and the exact Indian zone codes are the least certain.
