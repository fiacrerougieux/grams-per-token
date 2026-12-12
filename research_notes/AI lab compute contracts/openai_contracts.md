# OpenAI compute and data-centre contracts (as of 12 December 2026)

Scope: every known OpenAI compute deal, with supplier, chips, size, dates and sites, plus what is known about which clouds serve ChatGPT, Codex and the API. Researched 12 Dec 2026 with about 20 search and fetch calls. Many 2026 status figures come only from secondary trackers (Epoch AI is the strongest of these). Primary sources are marked where used.

Status labels: **ANNOUNCED** (contracted or LOI, not built); **PARTIAL** (some capacity in service); **IN SERVICE**; **SUPERSEDED / CANCELLED / PAUSED**.

## Q1. Microsoft Azure: the Oct 2025 restructuring, later changes, and Azure serving

### Takeaway
Azure is still OpenAI's "primary cloud partner" and carries most of the capacity in service. At 27 Feb 2026 it was explicitly "the exclusive cloud provider of stateless OpenAI APIs". The 27 Apr 2026 amendment made Microsoft's licence non-exclusive and lets OpenAI "serve all its products to customers across any cloud provider", with Azure keeping only a "ship first on Azure" priority. Whether the stateless-API hosting exclusivity survived April 2026 is ambiguous in the public text.

### Cited Findings
- **28 Oct 2025 restructuring (primary):** "OpenAI has contracted to purchase an incremental $250B of Azure services." "Microsoft will no longer have a right of first refusal to be OpenAI's compute provider." "Microsoft continues to have exclusive IP rights and Azure API exclusivity until AGI." "API products developed with third parties will be exclusive to Azure." "Non-API products may be served on any cloud provider." OpenAI may serve API access to US national-security customers on any cloud. Microsoft's IP rights run through 2032. — [OpenAI, The next chapter of the Microsoft–OpenAI partnership, 28 Oct 2025](https://openai.com/index/next-chapter-of-microsoft-openai-partnership/)
- **27 Feb 2026 joint statement, on the same day as the Amazon deal (primary):** "Azure remains the exclusive cloud provider of stateless OpenAI APIs. These APIs can be purchased from Microsoft or directly from OpenAI." "Any stateless API calls to OpenAI models that result from a collaboration between OpenAI and any third party – including Amazon – would be hosted on Azure." The Frontier application "will continue to be hosted on Microsoft Azure", with AWS as the exclusive third-party distribution provider. — [Microsoft/OpenAI joint statement, 27 Feb 2026](https://blogs.microsoft.com/blog/2026/02/27/microsoft-and-openai-joint-statement-on-continuing-partnership/); [OpenAI copy](https://openai.com/index/continuing-microsoft-partnership/)
- **Stateless vs stateful:** Commentators read the Amazon arrangement as opening a "stateful" runtime category on AWS outside Azure's exclusivity. Stateless API calls stay on Azure. — [InfoWorld](https://www.infoworld.com/article/4138825/openai-launches-stateful-ai-on-aws-signaling-a-control-plane-power-shift.html); [VentureBeat](https://venturebeat.com/orchestration/openais-big-investment-from-aws-comes-with-something-else-new-stateful)
- **27 Apr 2026 amendment (primary, Microsoft blog):** "Microsoft remains OpenAI's primary cloud partner, and OpenAI products will ship first on Azure, unless Microsoft cannot and chooses not to support the necessary capabilities." "OpenAI can now serve all its products to customers across any cloud provider." "Microsoft's license will now be non-exclusive." Microsoft stops paying revenue share to OpenAI. OpenAI's revenue-share payments to Microsoft "continue through 2030 ... at the same percentage but subject to a total cap". Microsoft's IP licence runs through 2032. The post does not mention the $250B commitment or stateless APIs. — [Microsoft blog, 27 Apr 2026](https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/); [OpenAI, next phase](https://openai.com/index/next-phase-of-microsoft-partnership)
- **Press coverage of the amendment:** The AGI clause was removed and Microsoft keeps its roughly 27% stake. Coverage framed the change as freeing OpenAI to sell on AWS and Google Cloud. — [The Register, 27 Apr 2026](https://www.theregister.com/2026/04/27/microsofts_and_openai_change_relationship/); [VentureBeat](https://venturebeat.com/technology/microsoft-and-openai-gut-their-exclusive-deal-freeing-openai-to-sell-on-aws-and-google-cloud); [DCD](https://www.datacenterdynamics.com/en/news/microsoft-loses-ip-exclusivity-rights-and-sees-revenue-payments-capped-in-updated-openai-deal/); [Axios, 28 Apr 2026](https://www.axios.com/2026/04/28/openai-microsoft-cloud-amazon)
- **Norway:** Microsoft took over the Narvik/Kvandal "Stargate Norway" lease in April 2026, about 230 MW. OpenAI is reportedly expected to rent compute from Microsoft there. — secondary trackers: [intuitionlabs](https://intuitionlabs.ai/articles/openai-stargate-datacenter-details); [datacentersx](https://datacentersx.com/deployment-stargate.html)
- **Abilene neighbour:** Microsoft partnered with Crusoe on an adjacent 900 MW campus after OpenAI dropped the Abilene expansion. — [Epoch AI, Apr 2026](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)

### Inferences
- From Oct 2025 the ChatGPT consumer product could legally run on any cloud. Until at least Feb 2026, the stateless API (Chat Completions and similar calls, including Azure OpenAI Service) was Azure-only by contract. After 27 Apr 2026 the API can run elsewhere. In practice Azure most likely still carries the largest share of API inference in late 2026, because it has the largest installed OpenAI fleet and the "ship first on Azure" clause.
- Azure OpenAI Service, Microsoft's own resale, always runs on Azure. This is Microsoft-operated inference and falls outside OpenAI's own GW counts. Epoch suggests hyperscaler-hosted inference adds about 25–50% on top of OpenAI's own compute ([via safeguard.sh summary](https://safeguard.sh/resources/blog/training-vs-inference-share-of-ai-compute-what-the-data-shows); not verified against Epoch directly).

### Gaps
- No public figure shows how much of the $250B Azure commitment has been drawn, or the Azure GW serving OpenAI.
- No primary text says whether the Feb 2026 "stateless API exclusive to Azure" clause was revoked or kept by the Apr 2026 amendment. One secondary source still describes AWS as holding only Frontier distribution exclusivity.
- No statement names the Azure regions that serve OpenAI's first-party API.

## Q2. Oracle / Stargate (US and international) and SoftBank

### Takeaway
Stargate's US programme (OpenAI, Oracle, SoftBank, about $500B and 10 GW headline) has seven named US sites totalling more than 9 GW planned. Only Abilene (Crusoe/Oracle, about 1.2 GW) was in service in 2026: about 0.2–0.3 GW in April and about 0.6 GW by September, with completion expected around Q4 2026. Oracle's roughly $300B, 4.5 GW contract delivers mainly from 2027. SoftBank's SB Energy signed a 20-year Ohio lease in Aug 2026 (4.25 GW guaranteed, up to about 8–10 GW), with service from about 2028–29. Abroad, the UAE is proceeding, the UK is paused, Norway passed to Microsoft, and India is early-stage.

### Cited Findings
**Oracle contract**
- The July 2025 Oracle–OpenAI agreement covers about 4.5 GW, roughly $300B over about five years starting 2027, about $30B a year. It is reported to remain in effect after the March 2026 Abilene expansion was dropped. — secondary: [regardsofwallstreet aggregator](https://www.regardsofwallstreet.com/data/ai-deals/entity/openai); [presenc.ai tracker](https://presenc.ai/research/openai-compute-commitments-tracker-2026). I did not verify this against an Oracle or OpenAI primary document in this session.
- Oracle's remaining performance obligations were $664B at 31 Aug 2026 (FQ1 FY27). Oracle does not disclose OpenAI's share. S&P estimates about half, and others say up to $300B. Oracle delivered 850 MW of additional data-centre capacity in FQ1 FY27 and more than 300,000 GPUs to AI-cloud customers. Morningstar says OpenAI's more than $300B of OCI capacity "is set to deliver starting in 2027". FQ2 FY27 results are due 14 Dec 2026. — [Oracle 10-Q, 31 Aug 2026](https://www.sec.gov/Archives/edgar/data/0001341439/000119312526389274/orcl-20260831.htm); [Oracle 8-K](https://www.sec.gov/Archives/edgar/data/0001341439/000119312526387905/orcl-ex99_1.htm); [Morningstar](https://www.morningstar.com/stocks/what-watch-oracle-earnings-amid-ai-financing-worries) (as summarised by search; not fetched in full)
- In March 2026 Oracle said "two buildings are completely operational and the rest of the campus is on track" at Abilene, and denied a Bloomberg report that the expansion had been dropped. — [CNBC, Oracle Q3 FY26, 10 Mar 2026](https://www.cnbc.com/2026/03/10/oracle-orcl-q3-earnings-report-2026.html)
- Oracle shares fell 9.5% on 4 Dec 2026 after a report that OpenAI missed internal revenue targets, raising counterparty risk. — [search summary of fxleaders / tikr, Dec 2026](https://www.fxleaders.com/news/2026/12/10/orcl-stock-failed-to-reclaim-100-can-oracle-earnings-reverse-the-selloff/)

**US Stargate sites (Epoch AI, 17 Apr 2026, updated 23 Apr 2026)** — [Epoch AI](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)

| Site | Developer | Cloud / owner | Planned (facility GW) | In service Apr 2026 | Expected completion | Notes |
|---|---|---|---|---|---|---|
| Abilene, TX | Crusoe | Oracle | 1.2 | ~0.3 (~250k H100e; Oracle implied ~200 MW) | Q4 2026 | Nvidia GB200/Blackwell; 2.1 GW expansion **CANCELLED** (redirected) |
| Shackelford County, TX | Vantage | Oracle | 2.0 | 0 | Q4 2028 | gas microgrid |
| Doña Ana County, NM ("Project Jupiter") | STACK | Oracle | 2.2 | 0 | Q4 2028 | two gas microgrids |
| Milam County, TX | SB Energy | SoftBank | 1.2 | 0 | Q4 2028 | |
| Port Washington, WI ("Lighthouse") | Vantage | Oracle | 1.3 | 0 | Q4 2028 | |
| Saline Twp, MI ("The Barn") | Related Digital | Oracle | 1.4 | 0 | Q4 2028 | local opposition |
| Lordstown, OH | SoftBank/Foxconn JV | SoftBank | <0.3 | 0 | unknown | Epoch reports a local ban on future data centres; no visible large build |

- Abilene later in 2026: secondary trackers report 618 MW "in customer hands" in Sept 2026. Epoch's Oct 2026 update (via search summary) says four buildings were operating and the remaining four were due around Nov 2026. Another tracker, verified 8 Oct 2026, listed two buildings operational and six under construction. — [search summary citing Epoch / llmpulse / 9to5ai](https://9to5ai.tech/the-gigawatt-datacenter-race); conflicting, so treat about 0.6 GW in service in autumn 2026 as the best estimate.
- At announcement, Milam and Lordstown were said to be able to scale to a combined 1.5 GW by 2027. — [OpenAI, five new Stargate sites, 23 Sep 2025](https://openai.com/index/five-new-stargate-sites/) (cited by Epoch)

**SoftBank / SB Energy Ohio (Aug 2026)**
- OpenAI announced a 20-year lease of an SB Energy campus in Ohio (PORTS Technology Campus, Pike County), which SB Energy builds, owns and operates. OpenAI cited "at least 10 GW" of new energy infrastructure. Other reports put it at 17 leases and about 8 GW. Nvidia's 10-Q describes guarantees, capped at $105B, covering about 4.25 GW of IT load, with nine data centres "expected to be placed in service beginning in fiscal year 2029". SB Energy granted OpenAI about $5.5B of warrants to sign. — [SiliconANGLE, 17 Aug 2026](https://siliconangle.com/2026/08/17/openai-leases-10-gigawatt-ai-data-center-campus-from-softbanks-sb-energy/); [Nvidia 10-Q, 26 Jul 2026 period](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm); [SB Energy S-1/A](https://www.sec.gov/Archives/edgar/data/0002133037/000162828026075026/sbenergy-sx1a3.htm); [The Next Web](https://thenextweb.com/news/sb-energy-openai-warrants-ohio-campus)

**International Stargates** (secondary trackers; low-to-medium confidence)
- **UAE (Abu Dhabi):** 1 GW cluster with G42, Oracle, Nvidia, Cisco and SoftBank. A first phase of about 200 MW was targeted for 2026. No confirmation that it is operational as of Nov 2026. **PARTIAL/ANNOUNCED** — [stargate.how tracker, 18 Nov 2026](https://stargate.how/location); [stargate.how global](https://stargate.how/news/stargate-global-tracker)
- **UK (Nscale):** OpenAI **PAUSED** it in April 2026, citing energy costs and regulation. Nscale's Sept 2026 S-1 reportedly says OpenAI withdrew. — [stargate.how](https://stargate.how/location)
- **Norway (Narvik, Nscale/Aker):** OpenAI stepped back and Microsoft took the lease in April 2026. **SUPERSEDED**: any OpenAI use would now come through Microsoft. — [intuitionlabs](https://intuitionlabs.ai/articles/openai-stargate-datacenter-details)
- **India:** partnership with Tata/TCS HyperVault, starting at 100 MW and scalable toward 1 GW. Site and timing not public. **ANNOUNCED** — [intelligencedisrupt](https://intelligencedisrupt.com/guides/stargate-data-centers); [datacentersx](https://datacentersx.com/deployment-stargate.html)
- Trackers also list Argentina and Australia as early-stage. — [stargate.how global](https://stargate.how/news/stargate-global-tracker)

### Inferences
- In 2026 the only Stargate capacity actually serving OpenAI is Abilene on OCI, at roughly 0.3 GW in spring rising toward about 1 GW by year end. Every other US Stargate site comes online from 2027 to 2029.
- Oracle's share of OpenAI capacity in service in 2026 is therefore modest, perhaps 15–30% of the total by late 2026. It becomes the largest single supplier from 2027–28 if the contracts hold. This rough estimate assumes about 2–3 GW of total OpenAI capacity in late 2026 (see Q4).

### Gaps
- No primary document gives the exact current split of the Oracle 4.5 GW across sites.
- No source says what Abilene serves: training or ChatGPT inference.
- Dates for UAE phase-1 go-live are unverified.

## Q3. AWS, CoreWeave, Google Cloud, Nvidia, AMD, Broadcom, Cerebras and others

### Takeaway
OpenAI's other deals are a mix of cloud rentals, mostly with capacity in service or starting soon (CoreWeave, AWS GPUs, Google Cloud), and chip-supply LOIs for 2026–2029 that need host data centres (Nvidia 10 GW, AMD 6 GW, Broadcom 10 GW, Cerebras 750 MW). The Nvidia $100B investment LOI was replaced in Feb 2026 by an equity investment of about $30B. The 10 GW hardware intent is not a firm contract.

### Cited Findings
**AWS**
- **3 Nov 2025:** $38B over seven years for Nvidia GB200/GB300 GPUs on EC2 UltraServers, with capacity targeted by end-2026 and room to expand into 2027. — [DCD](https://www.datacenterdynamics.com/en/news/openai-to-use-2gw-of-trainium-on-aws-expand-amazon-cloud-contract-by-100bn/) (background); amount confirmed in [Amazon press release, Feb 2026](https://press.aboutamazon.com/2026/2/openai-and-amazon-announce-strategic-partnership)
- **27 Feb 2026 (primary):** The agreement was expanded by $100B over eight years. OpenAI commits to about 2 GW of Trainium capacity (Trainium3 and Trainium4; Trainium4 deliveries from 2027). Amazon invests $50B in OpenAI. AWS becomes the exclusive third-party cloud distribution provider for OpenAI Frontier. — [Amazon press release](https://press.aboutamazon.com/2026/2/openai-and-amazon-announce-strategic-partnership); [SEC exhibit](https://www.sec.gov/Archives/edgar/data/1018724/000110465926021050/tm267374d1_ex99-1.htm); [Business Wire](https://www.businesswire.com/news/home/20260227557827/en/OpenAI-and-Amazon-Announce-Strategic-Partnership); [GeekWire](https://www.geekwire.com/2026/amazon-invests-50b-in-openai-deepens-aws-partnership-with-expanded-100b-cloud-deal/)
- Amazon's Q1 2026 8-K says the Trainium capacity ramps from 2027. — [Amazon 8-K](https://www.sec.gov/Archives/edgar/data/0001018724/000101872426000012/amzn-20260331xex991.htm)
- **2 Dec 2026:** Further collaboration added a cyber model on Bedrock, joint forward-deployed engineering and up to $25M in AWS credits. Greg Brockman said OpenAI models were growing faster on Bedrock than with any other provider. No new compute figure was given. — [Yahoo Finance, Dec 2026](https://finance.yahoo.com/technology/ai/articles/openai-amazon-expand-ai-partnership-183008648.html)

**CoreWeave**
- $11.9B in Mar 2025, plus $4B in May 2025, plus $6.5B on 25 Sep 2025, for a total of about $22.4B. The September tranche is for "training of OpenAI's most advanced next-generation models". Capacity is in service across CoreWeave US sites. I found no 2026 expansion. — [CoreWeave press release, 25 Sep 2025](https://www.coreweave.com/news/coreweave-expands-agreement-with-openai-by-up-to-6-5b); [Bloomberg](https://www.bloomberg.com/news/articles/2025-09-25/coreweave-expands-deals-with-openai-to-as-much-as-22-4-billion)

**Google Cloud**
- In 2025 OpenAI finalised a Google Cloud capacity deal to supplement Azure. It reportedly includes TPU rental, but The Information reported that Google withheld its most powerful TPUs. — [The Decoder](https://the-decoder.com/openai-renting-google-tpus-sends-a-strong-warning-shot-to-microsoft/); [TechCrunch, Jul 2025](https://techcrunch.com/2025/07/23/sundar-pichai-is-very-excited-about-google-clouds-openai-partnership)
- **27 Oct 2026:** The Information and Bloomberg reported that OpenAI plans to *buy* Google TPUs. Terms are not final and neither company commented. **REPORTED, NOT CONFIRMED** — [TechRadar](https://www.techradar.com/uk/pro/openai-pledges-to-buy-google-ai-chips-in-its-first-move-away-from-depending-solely-on-nvidia); [BetaNews](https://betanews.com/article/openai-plans-to-buy-google-tpu-chips/)

**Nvidia**
- **22 Sep 2025:** LOI for at least 10 GW of Nvidia systems, with the first GW on Vera Rubin in H2 2026. Nvidia would invest up to $100B progressively, one GW at a time. — [Nvidia press release](https://nvidianews.nvidia.com/news/openai-and-nvidia-announce-strategic-partnership-to-deploy-10gw-of-nvidia-systems)
- **Feb 2026:** The $100B staged plan was **SUPERSEDED** by an equity investment of up to $30B in OpenAI's funding round. Reports say the LOI never became a definitive contract. — [Business Standard, Feb 2026](https://www.business-standard.com/technology/tech-news/nvidia-30bn-openai-investment-after-shelving-100bn-deal-126022000503_1.html); [Il Sole 24 Ore](https://en.ilsole24ore.com/art/nvidia-and-openai-no-more-100-billion-agreement-but-30-billion-investment-AIqeyvWB); [eWeek](https://www.eweek.com/news/nvidia-openai-30b-plan/)
- **Aug 2026:** Nvidia guarantees, capped at $105B, back the SB Energy Ohio leases (see Q2). — [Nvidia 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm)
- Nvidia GPUs are also the hardware inside Azure, Oracle/Abilene, CoreWeave and the AWS $38B deal, so "Nvidia" is not a separate site.

**AMD**
- **6 Oct 2025:** 6 GW of Instinct GPUs, with the first 1 GW of MI450 from H2 2026. Warrants for up to 160M AMD shares vest with deployment. Per AMD (via a tracker), OpenAI expects Helios racks online from Q4 2026. I found no confirmation that any MI450 capacity is live. **ANNOUNCED** — [RCR Tech](https://rcrtech.com/ai-infrastructure-news/openai-amd-gpus/); [9to5ai tracker, Oct 2026](https://9to5ai.tech/the-gigawatt-datacenter-race)

**Broadcom**
- **13 Oct 2025:** 10 GW of OpenAI-designed accelerators plus Broadcom Ethernet. First racks late 2026, completion by end-2029. No financial terms. I found no confirmation of racks in service. **ANNOUNCED** — [TrendForce](https://www.trendforce.com/news/2025/10/15/news-openai-ramps-up-global-compute-power-with-nvidia-amd-and-broadcom-securing-26-gw-of-ai-infrastructure/); [State of AI compute index, 1 Oct 2026 cutoff](https://www.stateof.ai/compute)

**Cerebras**
- **14 Jan 2026 (primary):** 750 MW of "ultra-low-latency" inference compute, staged from 2026 through 2028, reported at more than $10B. Cerebras builds and leases the data centres. — [OpenAI](https://openai.com/index/cerebras-partnership/); [Bloomberg](https://www.bloomberg.com/news/articles/2026-01-14/openai-forges-10-billion-deal-with-cerebras-for-ai-computing); [Cerebras blog](https://cerebras.ai/blog/openai-partners-with-cerebras-to-bring-high-speed-inference-to-the-mainstream); [The Register](https://www.theregister.com/2026/01/15/openai_cerebras_ai/)
- **Codex on Cerebras:** GPT-5.3-Codex-Spark, a low-latency Codex tier, is reportedly served on Cerebras. **PARTIAL** — [Sacra (secondary)](https://sacra.com/chat/h/a4f5e065-e3e2-452d-96fc-6e309586e7ca/). This needs confirmation from OpenAI's model release page.

**Aggregate totals**
- At the end of 2025, OpenAI had about 1.9 GW of compute, up from 0.6 GW in 2024 and 0.2 GW in 2023 (CFO Sarah Friar, Jan 2026). — [DCD](https://datacenterdynamics.com/en/news/openai-cfo-says-company-ended-2025-with-19gw-of-compute-scaled-revenue-at-same-speed/); [SiliconANGLE, 19 Jan 2026](https://siliconangle.com/2026/01/19/openai-reveals-data-center-capacity-tripled-1-9gw-2025/)
- OpenAI later said it had "secured" 10 GW ahead of its 2029 target, with 3 GW of that contracted in the prior 90 days, including 2 GW from Amazon. DCD says this is contracted, not live. A 30 GW-by-2030 target was also reported. — [DCD](https://www.datacenterdynamics.com/en/news/openai-claims-to-have-secured-10gw-of-ai-infrastructure-capacity-ahead-of-2029-target/); [The Decoder](https://the-decoder.com/openai-says-it-hit-its-10-gigawatt-compute-goal-years-ahead-of-schedule/); [YourStory](https://yourstory.com/ai-story/openai-30gw-ai-compute-plan-2030)
- The Information (Jun 2026, via tracker) reported about $665B of purchase commitments in OpenAI's financial statements. One tracker counts about $730B and 25.5 GW from press releases, but only $415B in supplier filings. — [stackpath tracker](https://stackpath.ie/global/ai-compute-commitments); [presenc.ai](https://presenc.ai/research/openai-compute-commitments-tracker-2026) (secondary; totals disagree)

### Inferences
- The chip deals (Nvidia, AMD, Broadcom: 26 GW) overlap with the site deals (Stargate/Oracle, SB Energy, Azure, AWS). They should not be added together, because the chips go into those sites.
- Of the 1.9 GW at end-2025, the bulk was almost certainly Azure: Microsoft's own fleet, including Fairwater and Oracle/CoreWeave capacity contracted via Microsoft. The rest was CoreWeave direct, early Abilene (about 0.2 GW) and a small Google Cloud share. No source gives this split; it is an inference from deal timing.

### Gaps
- No public figure gives in-service GW per supplier for OpenAI. That includes AWS: how much of the $38B GPU capacity is live by Dec 2026 is not disclosed.
- No 2026 CoreWeave expansion was found. CoreWeave 10-Qs were not checked.
- The status of AMD MI450 and Broadcom racks as of Dec 2026 is unconfirmed.

## Q4. Inference vs training, and which cloud serves ChatGPT, Codex and the API

### Takeaway
OpenAI has never published a per-cloud serving map. The only explicit contractual statement is the Feb 2026 one that stateless API calls (including those via Amazon) are "hosted on Azure", and that Frontier is "hosted on Microsoft Azure". Cerebras is the one deal explicitly for inference, and reportedly serves a Codex-Spark tier. CoreWeave's Sept 2025 tranche is explicitly for training. Stargate was reframed toward more inference.

### Cited Findings
- Stateless OpenAI API, including third-party and Amazon-originated calls, is hosted on Azure (27 Feb 2026). Since 27 Apr 2026 OpenAI may "serve all its products ... across any cloud provider". — [Microsoft joint statement](https://blogs.microsoft.com/blog/2026/02/27/microsoft-and-openai-joint-statement-on-continuing-partnership/); [Microsoft blog, Apr 2026](https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/)
- Non-API products, including ChatGPT, may run on any cloud since 28 Oct 2025. — [OpenAI](https://openai.com/index/next-chapter-of-microsoft-openai-partnership/)
- Cerebras: 750 MW explicitly for low-latency inference. — [OpenAI](https://openai.com/index/cerebras-partnership/)
- CoreWeave Sept 2025: explicitly for training next-generation models. — [CoreWeave](https://www.coreweave.com/news/coreweave-expands-agreement-with-openai-by-up-to-6-5b)
- A DCD interview with OpenAI says Stargate plans more inference-focused compute than the original single training mega-cluster, "alongside an ongoing extensive relationship with Microsoft Azure". — [DCD analysis](https://www.datacenterdynamics.com/en/analysis/openai-building-stargate-nvidia-oracle-chatgpt/) (403 on fetch; via search snippet). One secondary source claims a 3 GW inference / 2 GW training split on Vera Rubin. This is unverified.
- Epoch estimates OpenAI's 2024 compute spend at about $5B R&D/training versus about $2B inference. The Information (via The Decoder) reported a planned $32B on training compute in 2026. — via [safeguard.sh summary](https://safeguard.sh/resources/blog/training-vs-inference-share-of-ai-compute-what-the-data-shows) (secondary)

### Inferences (rough serving shares for late 2026; low confidence)
- **OpenAI API (stateless, including Codex CLI/IDE calls via the API):** Most likely still predominantly **Azure**, perhaps 70–90%. This rests on the Feb 2026 contractual hosting clause and on Azure's installed base. Any post-April migration to OCI/Abilene or AWS is undisclosed. Codex-Spark is the exception: it reportedly runs on **Cerebras**.
- **ChatGPT:** It has been free to run anywhere since Oct 2025. The likely mix is Azure as the majority, plus Oracle/Abilene, CoreWeave and possibly Google Cloud and AWS GPU capacity. A rough guess is Azure about 50–70%, Oracle/Stargate about 15–30%, and others (CoreWeave, AWS, Google, Cerebras) about 10–25%. None of this is sourced.
- **Azure OpenAI Service:** 100% Azure, by definition.
- **Training:** CoreWeave, Azure (Fairwater-class) and Abilene are the likely training hosts in 2026. AWS Trainium (2027+) and Broadcom/AMD (late 2026+) are future.
- From 2027 onwards Oracle (4.5 GW) and SB Energy (4.25–10 GW, 2028–29) would dwarf current Azure capacity if they are built. The supplier mix will shift sharply away from Microsoft.

### Gaps
- No OpenAI statement maps ChatGPT, Codex or API traffic to specific clouds or regions.
- No 2026 OpenAI figure for total online GW was found; only end-2025 (1.9 GW) and "secured" (10 GW) are public.
- The DCD Stargate interview could not be fetched (403), so its quotes are from search snippets only.

## Dated deal list (summary)

| Date | Counterparty | Chips | Size | Sites | Status (Dec 2026) |
|---|---|---|---|---|---|
| 2019–2025 | Microsoft Azure (original exclusive) | Nvidia | n/a | Azure regions (e.g. Fairwater WI/Atlanta) | IN SERVICE; exclusivity superseded |
| 11 Mar / May / 25 Sep 2025 | CoreWeave | Nvidia | $11.9B + $4B + $6.5B = $22.4B | CoreWeave US DCs | IN SERVICE (training) |
| Jan 2025 | Stargate LLC (OpenAI, SoftBank, Oracle, MGX) | Nvidia | $500B / 10 GW headline | US sites below | PARTIAL (Abilene only) |
| Jul 2025 | Oracle | Nvidia (GB200+) | 4.5 GW, about $300B over about 5 years from 2027 | Abilene, Shackelford, Doña Ana, Port Washington, Saline | PARTIAL (Abilene about 0.6 GW, autumn 2026) |
| 2025 | Google Cloud | Nvidia GPUs + TPUs (not top-tier) | undisclosed | Google regions | IN SERVICE (small) |
| 22 Sep 2025 | Nvidia LOI | Vera Rubin etc. | ≥10 GW; $100B investment | host sites | LOI; investment **SUPERSEDED** Feb 2026 by about $30B equity |
| 23 Sep 2025 | Five new Stargate sites (Oracle 3, SoftBank 2) | n/a | about 7 GW combined with Abilene | Shackelford TX, Doña Ana NM, a Midwest site, Lordstown OH, Milam TX | ANNOUNCED / under construction (2027–28) |
| 6 Oct 2025 | AMD | MI450 → | 6 GW; warrants for 160M shares | undisclosed | ANNOUNCED (first GW from H2/Q4 2026) |
| 13 Oct 2025 | Broadcom | OpenAI custom accelerator | 10 GW | undisclosed | ANNOUNCED (late 2026–2029) |
| 28 Oct 2025 | Microsoft restructuring | n/a | +$250B Azure; ROFR ended | Azure | ACTIVE |
| 3 Nov 2025 | AWS | Nvidia GB200/GB300 | $38B / 7 yr | AWS US | PARTIAL / ramping (end-2026 target) |
| 14 Jan 2026 | Cerebras | WSE | 750 MW; >$10B | Cerebras DCs | PARTIAL (staged 2026–28) |
| Feb 2026 | Nvidia equity | n/a | up to $30B investment | n/a | replaces $100B LOI |
| 27 Feb 2026 | AWS expansion + $50B Amazon investment | Trainium3/4 | +$100B / 8 yr, about 2 GW | AWS | ANNOUNCED (ramp 2027) |
| Mar 2026 | Abilene expansion to 2.1 GW | n/a | n/a | Abilene | **CANCELLED** (capacity redirected; Microsoft–Crusoe took an adjacent 900 MW) |
| Apr 2026 | Stargate UK | n/a | n/a | UK (Nscale) | **PAUSED** / withdrawn |
| Apr 2026 | Stargate Norway | n/a | about 230 MW | Narvik | **SUPERSEDED** (Microsoft took the lease) |
| 27 Apr 2026 | Microsoft amendment | n/a | licence non-exclusive; revenue share capped to 2030 | any cloud | ACTIVE |
| May 2025 → 2026 | Stargate UAE (G42 et al.) | Nvidia | 1 GW (200 MW phase 1) | Abu Dhabi | ANNOUNCED / under construction |
| 2025–26 | Stargate India (Tata/TCS HyperVault) | n/a | 100 MW → 1 GW | undisclosed | ANNOUNCED |
| Aug 2026 | SB Energy Ohio 20-yr lease (Nvidia guarantees ≤$105B) | Nvidia | 4.25 GW guaranteed; up to about 8–10 GW | PORTS campus, Pike County OH | ANNOUNCED (service FY2029) |
| 27 Oct 2026 | Google TPU purchase | TPU | undisclosed | n/a | REPORTED only |
| 2 Dec 2026 | AWS collaboration add-on | n/a | credits, Bedrock cyber model | n/a | ACTIVE (no new compute) |
