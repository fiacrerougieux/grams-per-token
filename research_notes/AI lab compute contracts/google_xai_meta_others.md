# Compute and data-centre arrangements of Google, xAI, Meta, Mistral, the Chinese labs, and third-party model hosts (as of 12 December 2026)

Scope: who runs whose models in whose data centres, apart from Anthropic's and OpenAI's own arrangements, which are covered separately. Cross-deals that involve Anthropic or OpenAI as tenants are included here. Every fact is dated. "Announced" and "operating" are kept apart. Source quality is flagged where a source is a tracker, aggregator or blog rather than primary reporting.

## Google: where Gemini is served, renting TPUs to other labs, and TPUs in third-party data centres

### Takeaway
Gemini runs on Google's own TPU fleet. The only site-level evidence found is third-party estimates (Epoch AI) for campuses such as Council Bluffs, Iowa; Google does not publish which sites serve Gemini. Google rents TPUs to Anthropic, Meta, Safe Superintelligence and reportedly OpenAI, and since 2026 it has been pushing TPUs into third-party data centres (Fluidstack, a Blackstone-backed neocloud, and Oracle resale reported for 2027). The biggest surprise of 2026 runs the other way: Google itself rents Nvidia GPU capacity from SpaceX/xAI, at $920M a month from October 2026, to serve Gemini Enterprise.

### Cited Findings
- **Serving fleet and demand (April 2026, Cloud Next):** Ironwood (TPU v7) is generally available. TPU 8t (training, Broadcom-designed) and TPU 8i (inference, MediaTek-designed) were previewed for late 2027. Google says it must double AI serving capacity every six months, and first-party models process more than 16 billion tokens per minute via direct customer API use. — [The Next Web](https://thenextweb.com/news/google-ironwood-tpu-inference-cloud-next); [Google blog, Cloud Next '26](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/)
- **Council Bluffs East, Iowa (third-party estimate, updated Aug 2026):** Epoch AI lists the campus as operational with Google-owned chips (TPU v5e, v5p, v6e, v7), about 237 MW of IT power and an estimated $9.0B capital cost. Epoch's own pages conflict on compute: 339k H100-equivalents in one, 163k in another. This is an estimate, not a Google disclosure. — [Epoch AI directory](https://epoch.ai/data/ai-data-centers/directory/google-council-bluffs-east); [Epoch satellite explorer](https://epoch.ai/data/data-centers/satellite-explorer/GoogleCouncilBluffsEast)
- **Anthropic (announced April 2026):** an agreement for "multiple gigawatts" of next-generation TPU capacity, expected from 2027 and mostly in the US. Secondary sources put it at about 3.5 GW. — [Anthropic](https://www.anthropic.com/news/google-broadcom-partnership-compute); [computeatlas (secondary)](https://computeatlas.net/blog/deep-dive-google-tpu-anthropic)
- **Fluidstack as a TPU host:** Fluidstack builds TPU campuses for Anthropic. It reportedly raised $1.5B at an $18B valuation (Forbes, 3 Sep 2026). Google is reported to have narrowed its neocloud TPU push to the Fluidstack deal for Anthropic. — [Forbes](https://www.forbes.com/sites/iainmartin/2026/09/03/a-tiny-startup-helping-google-take-on-nvidia-is-now-worth-18-billion/); [vff.ai (4 May 2026, secondary)](https://vff.ai/article/2026/05/04/nebius-lambda-and-coreweave-say-no-to-tpus-amid-google-s-push)
- **Neocloud outreach (2025–2026):** Google approached Crusoe and CoreWeave about hosting TPUs, but no CoreWeave TPU deal has been confirmed. In May 2026, Nebius, Lambda and CoreWeave executives reportedly said they had no near-term TPU plans. — [DCD](https://www.datacenterdynamics.com/en/news/google-offers-its-tpus-to-ai-cloud-providers-report/); [vff.ai](https://vff.ai/article/2026/05/04/nebius-lambda-and-coreweave-say-no-to-tpus-amid-google-s-push); [Winbuzzer, 15 Jul 2026](https://winbuzzer.com/2026/07/15/google-reportedly-courts-nvidia-focused-clouds-with-tpus-xcxwbn/)
- **Selling TPUs to outside operators:** Google said, for the first time, that it would sell TPUs to selected third-party data-centre operators. It is reportedly working with Blackstone on a TPU neocloud due to start renting capacity "next year", and Oracle is reported to resell TPUs from 2027. Both timelines are forward-looking and reported, not operating. — [RCR Tech](https://rcrtech.com/semiconductor-news/google-tpus-outside-google-cloud/); [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/google-takes-tpus-deeper-neoclouds-192710566.html)
- **Meta:** see the Meta section. It covers TPU rental through Google Cloud (reported February 2026) and a Crux AI TPU lease under negotiation (December 2026).
- **Safe Superintelligence (April 2025):** SSI said it would use Google Cloud TPUs for research, and TechCrunch reported Google Cloud is its primary compute provider. — [DCD](https://www.datacenterdynamics.com/en/news/ai-startup-safe-superintelligence-to-use-googles-tpu-chips-for-research/)
- **OpenAI:** OpenAI has reportedly rented Google AI chips since June 2025. A report dated 27 October (year not clear in the secondary source) said OpenAI plans to buy TPUs outright. Both are unconfirmed by the companies in the sources found. — [RCR Tech / aggregated](https://rcrtech.com/semiconductor-news/google-tpus-outside-google-cloud/)
- **Google rents GPUs from SpaceX/xAI (SEC filing, 5 Jun 2026):** $920M a month for about 110,000 Nvidia GPUs plus CPUs and memory in SpaceX data centres (Memphis area; the filing does not name sites). Capacity ramps through September 2026 at a reduced fee, and the full fee runs October 2026 to June 2029 (32 months). Google may cancel if the GPUs are not delivered by 30 Sep 2026; after 2026, either party can terminate on 90 days' notice. A Google Cloud spokesperson called it "bridge capacity" for demand for Gemini Enterprise. — [CNBC, 5 Jun 2026](https://www.cnbc.com/2026/06/05/google-to-pay-spacex-920-million-a-month-for-xai-compute-capacity.html)

### Inferences
- Since October 2026, some Gemini Enterprise traffic is plausibly served on Nvidia GPUs in xAI-built Memphis facilities rather than on TPUs. The filing does not say which workloads run there, so treat this as plausible, not confirmed.
- Google's TPU ecosystem outside its own data centres runs mainly through Anthropic and Fluidstack. Broad neocloud uptake had not happened by mid-2026.

### Gaps
- No Google disclosure of which data centres or regions serve Gemini. Vertex AI region lists exist, but I did not check them, and they show endpoint locations, not physical sites.
- I could not confirm the status of the OpenAI TPU purchase.
- I could not confirm the dates for the Blackstone TPU neocloud and Oracle TPU resale.

## xAI (SpaceXAI): Colossus 1 and 2, power, Saudi, capacity leased to or from others, cloud use

### Takeaway
xAI was acquired by SpaceX in February 2026 and is now SpaceXAI. It runs Colossus 1 (Memphis) and Colossus 2 (Memphis and Southaven, Mississippi), with gas turbines as a large power source. Yes, there is an arrangement with Anthropic: according to SpaceX's IPO filing, Anthropic rents Colossus capacity at $1.25B a month from May 2026 to May 2029. Google ($920M a month) and Reflection AI ($150M a month) are also tenants. No xAI arrangement with OpenAI was found. Grok is also hosted on Oracle Cloud and Microsoft Azure, and xAI said in 2025 that it would use OCI to train and serve models.

### Cited Findings
- **Corporate structure:** SpaceX acquired xAI in an all-stock deal on 2 Feb 2026 (xAI valued at $250B, SpaceX at $1T). xAI was rebranded SpaceXAI in July 2026, and SpaceXAI posted a $2.5B operating loss in Q1 2026. — [Wikipedia: SpaceXAI, citing NYT/Reuters](https://en.wikipedia.org/wiki/SpaceXAI); [CNBC, 29 May 2026](https://www.cnbc.com/2026/05/29/spacex-skeptics-concerned-as-musk-comments-diverge-from-ipo-filing.html)
- **Colossus 1, Memphis:** fully operational in December 2024 after a 122-day build, with about 150 MW peak. It initially ran on VoltaGrid methane generators; thermal imaging showed at least 33 generators (May 2025). Shelby County granted an air permit in July 2025. A small solar farm (about 30 MW) was announced in November 2025. — [Wikipedia: SpaceXAI, citing Ars Technica, New Yorker, Wired, TechCrunch](https://en.wikipedia.org/wiki/SpaceXAI)
- **Expansion:** on 30 Dec 2025, xAI bought a third Memphis building, targeting nearly 2 GW and at least 1M GPUs. — [Reuters via Wikipedia](https://www.reuters.com/business/musks-xai-buys-third-building-expand-ai-compute-power-2025-12-30/)
- **Colossus 2 / Southaven, MS power, and the turbine count conflict:**
  - xAI acknowledged 27 unpermitted turbines (January 2026).
  - Mississippi's Permit Board granted 41 permanent turbines on 10 Mar 2026.
  - DCD (May 2026) reported 19 more portable turbines installed late March to early May, for 46 in total.
  - Reuters (14 Jul 2026) reported 59 turbines without federal permits.
  - SELC puts turbine capacity at up to 495 MW, and one tracker says planned gas capacity is about 2 GW across the Memphis–Southaven footprint.
  - NAACP and environmental groups filed a Clean Air Act suit on 14 Apr 2026.
  - Sources: [Mississippi Free Press](https://www.mississippifreepress.org/mississippi-permit-board-grants-xais-request-for-41-southaven-gas-turbines-to-power-memphis-data-center/); [DCD](https://www.datacenterdynamics.com/en/news/xai-deploys-19-natural-gas-turbines-at-colossus-2-data-center-in-southaven-mississippi-report/); [The Next Web](https://thenextweb.com/news/xai-59-unpermitted-gas-turbines-memphis-southaven); [SELC](https://www.selc.org/news/xai-built-an-illegal-power-plant-to-power-its-data-center/); [Reuters, 14 Jul 2026](https://www.reuters.com/world/americas/pollution-musks-unpermitted-xai-power-project-hits-hardest-black-communities-2026-07-14/); [everydatacenter (tracker)](https://everydatacenter.com/colossus-2)
- **Deployed capacity per the S-1 (May 2026):** the filing cites roughly 1 GW as "nameplate compute draw" but directly references only about 330 MW across Colossus and Colossus 2. Q1 2026 capex was $10.1B, of which $7.7B was tied to xAI. — [DCD](https://www.datacenterdynamics.com/en/news/spacex-ipo-filing-reveals-anthropic-set-to-pay-musks-firm-125bn-a-month-to-rent-xai-data-center-space/); [CNBC](https://www.cnbc.com/2026/05/29/spacex-skeptics-concerned-as-musk-comments-diverge-from-ipo-filing.html)
- **Anthropic as tenant (announced about 6–9 May 2026; in the S-1, late May 2026):**
  - Terms: $1.25B a month through May 2029, with capacity "ramping in May and June 2026 at a reduced fee". Either party may terminate on 90 days' notice. On 27 May 2026, Musk described it as a "180 day lease with 90 day notice mutual cancellation thereafter", which the prospectus does not mention.
  - Site coverage: CNBC and early reports say Colossus 1, and Anthropic was reported to rent "all AI capacity at Colossus". A later secondary source says about 325,000 Nvidia GPUs across Colossus and Colossus II.
  - Contract value: about $45B is commonly cited, and one source says up to $84.5B in a later filing amendment (unverified).
  - Sources: [CNBC](https://www.cnbc.com/2026/05/29/spacex-skeptics-concerned-as-musk-comments-diverge-from-ipo-filing.html); [Yahoo Finance via Wikipedia](https://finance.yahoo.com/news/anthropic-to-rent-all-ai-capacity-at-spacexs-colossus-data-center-180327774.html); [Digiko/Market Anarchy, 23 Jul 2026 (secondary)](https://digiko.io/markets/spacex-booked-76b-in-ai-compute-rent-read-who-pays-it); [BigGo Finance (secondary)](https://finance.biggo.com/news/24d90a7f-d26d-413c-8685-bf4da9cb540d)
- **Google as tenant:** $920M a month, October 2026 to June 2029, about 110k GPUs (see the Google section). — [CNBC, 5 Jun 2026](https://www.cnbc.com/2026/06/05/google-to-pay-spacex-920-million-a-month-for-xai-compute-capacity.html)
- **Reflection AI as tenant (reported 22 Jun 2026):** about $150M a month from July 2026, up to about $6.3B. In total, SpaceX has booked more than $76B of AI compute rent through 2029, or about $2.3B a month at peak. — [Axios via Wikipedia](https://www.axios.com/2026/06/22/open-source-ai-gets-more-compute-from-spacex); [Digiko (secondary)](https://digiko.io/markets/spacex-booked-76b-in-ai-compute-rent-read-who-pays-it)
- **OpenAI:** no lease or capacity arrangement between xAI/SpaceX and OpenAI was found in any source.
- **Saudi Arabia:**
  - July 2025: Bloomberg reported talks to lease Saudi capacity from Humain, among others.
  - November 2025: xAI and Humain announced a planned facility of more than 500 MW where Grok will be deployed in Saudi Arabia. The site was not disclosed.
  - This is announced, not shown to be operating. No 2026 status was found.
  - Sources: [Yahoo/Bloomberg](https://finance.yahoo.com/news/xai-discussions-lease-data-center-152938689.html); [DCD](https://www.datacenterdynamics.com/en/news/xai-humain-data-center-elon-musk/)
- **Oracle (17 Jun 2025):** Grok models were added to the OCI Generative AI service. Oracle said xAI would also use OCI infrastructure "to train and run inferencing for its next-generation Grok models." — [Oracle press release](https://www.oracle.com/news/announcement/xais-grok-models-are-now-on-oracle-cloud-infrastructure-2025-06-17/)
- **Azure:** Grok 3 and Grok 3 Mini arrived on Azure AI Foundry in May 2025, Grok 4 by about September 2025, and Grok 4.3 was listed in Microsoft Foundry in May 2026. — [Microsoft Foundry devblog, May 2025](https://devblogs.microsoft.com/foundry/announcing-grok-3-and-grok-3-mini-on-azure-ai-foundry/); [Microsoft Foundry what's new, May 2026](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-may-2026/); [Yahoo Tech](https://tech.yahoo.com/ai/copilot/articles/microsoft-adds-grok-4-azure-143709397.html)

### Inferences
- From May 2026, much of Colossus 1 (and possibly part of Colossus 2) serves Anthropic, and from October 2026 some serves Google. Grok training and serving therefore appears concentrated in Colossus 2 and other capacity, but this is inferred, not disclosed.
- Grok tokens bought through Azure or OCI are most likely served from Microsoft or Oracle data centres, not Memphis. Neither company states the serving location for Grok.

### Gaps
- I could not confirm whether the Anthropic lease covers Colossus 2. Primary reports say Colossus 1; later secondary sources say both.
- I could not verify the $84.5B amended ceiling.
- No 2026 status found for the Humain Saudi site.
- Utilization and actual power draw are not disclosed.
- I did not determine the scale of xAI's training on OCI.

## Meta: Google Cloud, CoreWeave, Nebius, Hyperion/Prometheus, Llama API hosting

### Takeaway
Meta runs its own Prometheus cluster (New Albany, Ohio), operating in 2026, and is building Hyperion (Louisiana). On top of that it rents heavily: Google Cloud (at least $10B over 6 years from August 2025, plus TPU rental reported in 2026), CoreWeave (about $14.2B in September 2025, expanded to about $21B in 2026), and Nebius (up to about $27B, from early 2027). It is negotiating a TPU lease with Crux AI (December 2026). In July 2026 it was reported to be setting up "Meta Compute" to resell surplus capacity.

### Cited Findings
- **Google Cloud (22 Aug 2025):** at least $10B over six years for servers, storage and networking. Google confirmed the deal; Meta declined to comment. — [Bloomberg](https://www.bloomberg.com/news/articles/2025-08-22/meta-signs-10-billion-google-cloud-computing-deal-amid-ai-race); [CTV/Reuters](https://www.ctvnews.ca/business/article/meta-signs-over-us10-billion-cloud-deal-with-google-source-says/)
- **Google TPUs (reported February 2026):** Meta reportedly agreed to rent Google TPUs via Google Cloud for training and discussed buying TPUs for its own data centres. One tracker says the deal is up to 1M TPUs (more than 1 GW) from 2026 (unverified). — [Dataconomy, 27 Feb 2026](https://dataconomy.com/2026/02/27/meta-signs-multibillion-dollar-deal-to-rent-google-tpus-for-ai-training/); [greencio tracker](https://www.greencio.com/lab-deals/meta)
- **Crux AI TPU lease (December 2026, in negotiation):** Meta is reportedly close to leasing about 375 MW of TPU capacity for five years from Crux AI, a Blackstone-backed neocloud, and a similar-sized Google Cloud deal is reportedly in the works. — [DCD](https://datacenterdynamics.com/en/news/meta-negotiating-deal-with-blackstone-backed-neocloud-crux-ai-to-lease-375mw-of-tpu-capacity-report)
- **CoreWeave:** about $14.2B (September 2025), expanded to about $21B (reported 31 March or early April 2026) for capacity through December 2032. — [greencio tracker](https://www.greencio.com/lab-deals/meta); [computeneutral tracker](https://computeneutral.com/research/institutional-and-hyperscale-deals)
- **Nebius (March 2026):** about $12B of dedicated capacity plus up to $15B of additional capacity, about $27B in total, with deliveries from early 2027. — [greencio tracker](https://www.greencio.com/lab-deals/meta); [cm-term](https://www.cm-term.com/research/meta-cloud-plan-neocloud-repricing)
- **Meta Compute (Bloomberg, about 1 Jul 2026):** Meta is reportedly building a cloud business to sell excess AI capacity. CoreWeave and Nebius shares fell about 10–12%. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/meta-reportedly-plans-to-rent-out-its-ai-compute); [Eastern Herald](https://easternherald.com/2026/07/01/meta-compute-cloud-business-excess-ai-capacity-coreweave-nebius-2026-2/)
- **Prometheus, New Albany, Ohio (operating):** Epoch AI lists it as operational (updated October 2026). Meta's engineering blog (19 Oct 2026) describes "hundreds of thousands of GPUs" across several interconnected buildings, including tents and converted buildings. DCD reports GB200 and GB300 chips and a target of about 1M GPUs. — [Meta Engineering](https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/); [Epoch AI](https://epoch.ai/data/ai-data-centers/directory/meta-prometheus); [DCD](https://datacenterdynamics.com/en/news/meta-details-ohio-prometheus-data-center-campus-with-first-phase-live)
- **Hyperion, Richland Parish, Louisiana (under construction):** about 2 GW by 2030, scaling to 5 GW (July 2025 statement). It is a joint venture with Blue Owl funds (October 2025), with about $27B of development cost and the site leased to Meta. — [TechCrunch, 14 Jul 2025](https://techcrunch.com/2025/07/14/mark-zuckerberg-says-meta-is-building-a-5gw-ai-data-center); [greencio tracker](https://www.greencio.com/lab-deals/meta)
- **Llama on clouds:** Llama models are offered via Google Vertex AI, Microsoft Foundry and Amazon Bedrock. — [Analytics India Mag](https://analyticsindiamag.com/ai-news-updates/meta-strikes-10-billion-cloud-deal-with-google/); [getmaxim comparison](https://www.getmaxim.ai/articles/azure-foundry-vs-aws-bedrock/)

### Inferences
- Meta is both a large renter of capacity (about $48B committed across CoreWeave and Nebius, plus Google) and a would-be seller of it. Its frontier training is anchored at Prometheus, its own site.

### Gaps
- Llama API hosting: searches returned nothing on who serves Meta's first-party Llama API. The 2025 Cerebras and Groq partnerships are known from earlier, but I found no source in this research, so they are unverified here.
- I found no 2026 operating status for Hyperion.
- I could not find the Google TPU deal value or primary confirmation.

## Mistral, DeepSeek, Moonshot, Zhipu, Qwen: where are they served?

### Takeaway
Mistral is moving onto its own Nvidia-based "Mistral Compute" in France: a 44 MW Bruyères-le-Châtel (Eclairion) site, debt-financed in 2026. Fluidstack pulled out of Mistral-linked French projects in March 2026. The Chinese labs serve their first-party APIs from infrastructure in China, increasingly on Huawei Ascend chips (DeepSeek V4.1 serving on Ascend 950DT, December 2026; Z.ai's 1 GW domestic-chip data centre). Their open weights are also widely re-hosted outside China (Bedrock, Foundry, DeepInfra and others). Sources for the Chinese labs are mostly secondary.

### Cited Findings
- **Mistral Compute (announced June 2025):** a partnership with Nvidia, described as €4B for sites in France and Sweden, with a roadmap of 200 MW by 2027 and 1 GW by 2030. These are tracker figures. — [datacenterindex tracker](https://datacenterindex.ai/projects/mistral-ai-cluster-france); [VentureBeat](https://venturebeat.com/technology/mistral-ai-launches-vibe-expands-into-industrial-ai-and-announces-data-center-push-to-challenge-openai)
- **Bruyères-le-Châtel / Eclairion, 44 MW:** about €705M (one source says $830M) of bank debt raised in March 2026 to buy about 13,800 Nvidia GPUs. Status sources conflict: one says operating with 18,000 GB200s, another says ramping. — [Businesslife](https://www.businesslife.co/mistral-mobilizes-705-million-euros-for-its-data-center-and-would-now-move-forward-alone/); [AI Chat Daily](https://www.aichatdaily.com/ai-business/france-s-ai-buildout-goes-live-mistral-data); [aidatacenterindex](https://aidatacenterindex.com/datacenters/mistral-ai-cluster-france.html)
- **Fluidstack exit (March 2026, Bloomberg):** Fluidstack withdrew from the planned 1 GW Bosquel project (about €10B) and from the Eclairion/Mistral-linked project south of Paris, refocusing on the US. — [The Energy Mag, 19 Mar 2026](https://theenergymag.com/news/2026-03-19/fluidstack-drop-ai-france)
- **Campus IA (in development):** co-owned with MGX, Bpifrance and Nvidia. RTE signed a grid connection in January 2026 for 240 MW by end-2027 and 700 MW by end-2029. — [datacentersx](https://datacentersx.com/deployment-campus-ia-france.html)
- **Mistral on hyperscalers:** Mistral models are on Microsoft Foundry and Amazon Bedrock. — [getmaxim comparison](https://www.getmaxim.ai/articles/azure-foundry-vs-aws-bedrock/)
- **DeepSeek:** its privacy policy places its servers in the PRC (secondary report). By December 2026, DeepSeek V4.1 Flash was reportedly serving live traffic on Huawei Ascend 950DT. It reportedly plans a GW-scale Ulanqab data centre with at least 160k 950DT chips. — [Welcome.AI](https://welcome.ai/content/us-and-eu-hosting-makes-chinese-ai-models-accessible-to-regulated-firms); [OODAloop](https://oodaloop.com/analysis/disruptive-technology/china-ai-labs-move-onto-huawei-silicon-as-washington-closes-remote-compute-door/); [Dolphin Research](https://dolphinresearch.substack.com/p/squeezed-by-policy-and-rivals-deepseek)
- **Zhipu / Z.ai:** completed a large (about 1 GW) data centre to run entirely on Chinese training and inference chips. Bloomberg-sourced; location not disclosed. — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/z-ai-powers-up-1gw-ai-data-center-built-entirely-on-chinese-chips); [Silicon UK](https://www.silicon.co.uk/cloud/datacenter/zai-data-centre-630777)
- **Moonshot (Kimi):** first-party API calls go to Chinese-operated infrastructure (vendor framing from DeepInfra). One report says about 70% of Kimi pre-training runs on rented GB200/GB300 chips abroad (single secondary source). Kimi K3.1 support was added to vLLM-Ascend. — [DeepInfra](https://deepinfra.com/blog/chinese-open-weight-models-safety-risks); [Dolphin Research](https://dolphinresearch.substack.com/p/squeezed-by-policy-and-rivals-deepseek); [vLLM-Ascend releases](https://github.com/vllm-project/vllm-ascend/releases)
- **Qwen (Alibaba):** I found no specific serving-site disclosure. Qwen is served first-party through Alibaba Cloud (Model Studio/DashScope), but I found no 2026 source for this. Qwen is also on Bedrock. — [getmaxim comparison](https://www.getmaxim.ai/articles/azure-foundry-vs-aws-bedrock/)

### Inferences
- A token from a Chinese lab's own API is very likely served in China, increasingly on Ascend. The same model bought via Bedrock, Foundry, OpenRouter or DeepInfra is served on US or EU Nvidia hardware.

### Gaps
- No primary disclosure of DeepSeek, Moonshot or Qwen serving sites or regions.
- No source found on Alibaba Cloud's international regions serving Qwen, or on whether Kimi is served on Alibaba Cloud or Volcano Engine.
- The Mistral–Azure relationship (Microsoft's 2024 investment) was not re-verified for 2026.
- I could not verify the Mistral site's GPU count or status.

## Microsoft and AWS hosting third-party models

### Takeaway
Microsoft Foundry hosts Grok (since May 2025), Claude (generally available), DeepSeek, Llama, Mistral and Cohere, but not Gemini. Bedrock hosts Llama, Mistral, Qwen, DeepSeek (up to V3.2/R1 at last check), Kimi, GLM, MiniMax and others. In these cases the model maker's weights run on the hyperscaler's own hardware.

### Cited Findings
- **Microsoft Foundry, May 2026:** lists Grok 4.3 and DeepSeek V4 variants. — [Microsoft Foundry devblog](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-may-2026/)
- **Microsoft Foundry catalogue:** Claude is generally available, alongside Grok, Llama, DeepSeek, Mistral and Cohere, with no Gemini. — [getmaxim comparison (secondary)](https://www.getmaxim.ai/articles/azure-foundry-vs-aws-bedrock/)
- **Grok 4 on Azure:** priced at $5.5 per 1M input tokens and $27.5 per 1M output tokens (Global Standard). — [Yahoo Tech](https://tech.yahoo.com/ai/copilot/articles/microsoft-adds-grok-4-azure-143709397.html)
- **Bedrock batch:** added 18 fully managed open-weight models in one batch (Google, Moonshot, MiniMax, Mistral, NVIDIA, OpenAI, Qwen). A later model-card check lists Kimi K3.1, GLM 5.3 and Qwen3, with DeepSeek only up to V3.2/R1. This is secondary and conflicting. — [straitly.ai](https://straitly.ai/compare/aws-bedrock-alternatives); [getmaxim](https://www.getmaxim.ai/articles/azure-foundry-vs-aws-bedrock/)
- **Grok on OCI:** available since 17 Jun 2025. — [Oracle](https://www.oracle.com/news/announcement/xais-grok-models-are-now-on-oracle-cloud-infrastructure-2025-06-17/)

### Inferences
- For the carbon and region mapping in this project: the same model ID can run in very different physical places depending on the channel. Grok direct runs in Memphis, while Grok via Azure or OCI runs in those companies' regions. DeepSeek direct runs in China, while DeepSeek via Bedrock or Foundry runs in US or EU regions.

### Gaps
- I did not check the exact Bedrock and Foundry model and region lists for December 2026 against official catalogues. The secondary sources conflict on versions.
- I found no evidence that Gemini is hosted on Azure or AWS.
- I did not research the date and terms of Claude's arrival in Microsoft Foundry, because that is covered in the Anthropic research.
