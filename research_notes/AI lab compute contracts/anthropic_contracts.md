# Anthropic compute and data-centre contracts (as of 12 December 2026)

Scope: every Anthropic compute or data-centre deal I could find, with dates, sizes and named sites, plus what is public about which deals carry inference. The best single source is Anthropic's S-1 and its amendments (first public S-1 around late October 2026; Amendment No. 1 on 2 Nov 2026; Amendment No. 2 on 10 Nov 2026). I could not load the SEC document itself (it is larger than 10 MB), so the S-1 figures below come from secondary reports of it (MLQ, Reuters via The Star, DCD headline). Check any figure that matters against EDGAR: https://www.sec.gov/Archives/edgar/data/0002130357/000162828026067168/anthropicpbc-sx1.htm

Quick reference table (S-1/A No. 2 figures as reported by MLQ, unless noted):

| # | Counterparty | Announced | Chips | Size | Committed $ (S-1/A2) | Named sites | Status, Dec 2026 |
|---|---|---|---|---|---|---|---|
| 1 | Amazon / AWS (Project Rainier, then Apr 2026 expansion) | Rainier live 29 Oct 2025; expansion 20 Apr 2026 | Trainium2, Trainium3, Trainium4, Graviton | Over 1M Trainium2 in use (Apr 2026); up to 5 GW, about 1 GW new by end 2026 | ≥$110.0B, May 2026 to Apr 2036 | New Carlisle, Indiana (main); Ridgeland, Mississippi (Epoch: likely, not confirmed) | In service, growing |
| 2 | Google Cloud (TPU hosting) | 23 Oct 2025 (up to 1M TPUs, well over 1 GW in 2026); expanded 6 Apr 2026 | TPUs | Oct 2025 deal: well over 1 GW in 2026. Apr 2026: "multiple GW" (5 GW per Anthropic's May 2026 post) from 2027 | ≥$121.3B, Apr 2026 to Jul 2033; plus an estimated $125–150B of extra TPUs delivered 2028–31 (outside the total) | None named; "vast majority" in the US | Oct 2025 tranche coming online in 2026; Apr 2026 tranche from 2027 |
| 3 | Broadcom (TPU equipment leases) | Tied to the 6 Apr 2026 deal | TPUs | 3.5 GW per a Broadcom SEC filing (TechCrunch) | About $161.2B rent over 5-year leases | Not named | Some online in 2026, more from 2027 |
| 4 | Microsoft Azure + Nvidia | 18 Nov 2025 | Nvidia Grace Blackwell, Vera Rubin | Up to 1 GW | $30B (Nov 2025), now ≥$47.2B, up to $49.2B, Nov 2026 to Jun 2033 | Not named | Contract starts Nov 2026 |
| 5 | SpaceX / xAI ("SpaceXAI"), Colossus 1 and later agreements | 6 May 2026 | Nvidia GPUs (over 220,000 at Colossus 1) | Over 300 MW at Colossus 1; more under later agreements | Up to $120.5B; agreements signed May to Oct 2026, terms into 2029 | Colossus 1, Memphis, Tennessee | Colossus 1 online May 2026; full capacity expected Dec 2026 |
| 6 | Fluidstack (Anthropic's own build) | 12 Nov 2025 ($50B) | Not stated | Not stated | Colocation and services agreement (no line amount found) | Texas and New York (exact sites not disclosed) | S-1 says the first data centre became operational in 2026 |
| 7 | Hut 8 via Fluidstack | 17 Dec 2025 | Not stated | 245 MW IT at River Bend (330 MW utility); right of first offer on up to 1 GW more; up to 2,295 MW across the partnership | $7B 15-year lease (up to $17.7B with options) | River Bend, West Feliciana Parish, Louisiana | Under construction; first hall due Q2 2027 |
| 8 | CoreWeave | 10 Apr 2026 | Nvidia GPUs (US data centres per one outlet) | Not disclosed | Not disclosed (about $35B per TheNextWeb, unverified) | Not named | Phased rollout from late 2026 |
| 9 | Nscale | 26 Aug 2026 | GPUs | Not disclosed | Up to $44.6B, into 2033, paid only on delivery | Not named in sources read | Contracted |
| 10 | Lambda | Aug 2026 | GPUs | Not disclosed | $41.3B total, of which the $34.9B August contract is now terminable by either party | Facility lease not secured | At risk |
| 11 | Volta Infra (with Bitdeer) | 5 Aug 2026 (Bloomberg named Anthropic; unconfirmed) | Nvidia Vera Rubin | 133 MW site | About $10B over 6 years | Tydal, Norway | Under construction; halls due end 2026 and end Mar 2027 |
| 12 | AMD | Jul 2026 ($5B reported) | Helios rack-scale systems | Not disclosed | Over $20B expected, from 2027 (S-1 estimate) | Not named | Contracted |
| 13 | TeraWulf | 2026 (per TeraWulf) | Not stated | About 401 MW critical IT | About $19B, 20-year lease, Google credit backstop | Justified campus, Kentucky | Phased from late 2027 to Q2 2028 |
| 14 | OnePWR / Caterpillar (power, not compute) | Late Sep 2026 (FT) | n/a | 1.7 GW of gas generators | About $3.4B | Not named | Contracted |

## Amazon/AWS: Project Rainier, investment terms, Bedrock serving

### Takeaway
AWS is Anthropic's largest provider of compute in service and its named "primary training and cloud provider". Anthropic had over 1 million Trainium2 chips in use by April 2026. The 20 April 2026 deal adds up to 5 GW (about 1 GW by end 2026) under a minimum of at least $110B over ten years. The only site AWS has publicly confirmed is New Carlisle, Indiana. AWS capacity is used for both training and inference, and the April 2026 deal specifically expands inference in Asia and Europe.

### Cited Findings
- 29 Oct 2025: AWS said Project Rainier was running with "nearly half a million" Trainium2 chips across multiple US data centres, and that Anthropic expected to be on more than 1 million Trainium2 chips by end 2025 "for workloads including training and inference" — [AWS / About Amazon](https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster); [The Register, 29 Oct 2025](https://theregister.com/2025/10/29/aws_rainier_ai_megacluster)
- The Indiana (New Carlisle, St Joseph County) campus is the main reported Rainier site: seven buildings holding nearly 500,000 Trainium2 chips at launch — [AWS / About Amazon](https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster)
- Epoch AI lists New Carlisle as operational, with chips owned by Amazon and used by Anthropic. Buildings 12–16 were operational as of March 2026 and later buildings were still under construction, with the projected expansion based on Trainium3 (third-party estimate, updated 2 Aug 2026) — [Epoch AI directory](https://epoch.ai/data/ai-data-centers/directory/anthropic-amazon-new-carlisle); [Epoch satellite explorer](https://epoch.ai/data/data-centers/satellite-explorer/AnthropicAmazonProjectRainierNewCarlisleIndiana)
- Epoch lists Ridgeland, Mississippi as "likely" part of Project Rainier and calls the attribution speculative — [Epoch AI](https://epoch.ai/data/ai-data-centers/directory/amazon-ridgeland)
- 20 Apr 2026 deal: "up to 5 gigawatts (GW) of capacity for training and deploying Claude", with nearly 1 GW of Trainium2 and Trainium3 by end 2026. It covers Graviton and Trainium2 through Trainium4 plus options on later generations. Anthropic says it already uses "over one million Trainium2 chips to train and serve Claude". Significant Trainium2 capacity arrives in Q2 2026 and Trainium3 at scale later in 2026 — [Anthropic, 20 Apr 2026](https://www.anthropic.com/news/anthropic-amazon-compute)
- Money: Anthropic commits "more than $100 billion over the next ten years to AWS technologies". Amazon invests $5B now and up to $20B more, on top of the $8B it invested earlier — [Anthropic, 20 Apr 2026](https://www.anthropic.com/news/anthropic-amazon-compute)
- "We continue to choose AWS as our primary training and cloud provider for mission-critical workloads." "The agreement includes expansion of inference in Asia and Europe." Over 100,000 customers run Claude on Bedrock, and the full Claude Platform is coming to AWS — [Anthropic, 20 Apr 2026](https://www.anthropic.com/news/anthropic-amazon-compute)
- S-1/A No. 2 (10 Nov 2026): the Amazon minimum is at least $110.0B, take-or-pay, May 2026 to Apr 2036 — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/). Amazon may cancel only for its own uncured material breach — [search summary of S-1/A coverage, e.g. securities.io](https://www.securities.io/anthropic-reports-895-4-billion-in-compute-and-infrastructure-commitments/)

### Inferences
- Of all Anthropic's providers, AWS probably had the most capacity in service through 2026: over 1M Trainium2 chips, plus about 1 GW added in 2026. It therefore probably carries the largest single share of Claude inference, including Bedrock traffic and first-party API traffic placed on Trainium.
- The April 2026 deal names Asia and Europe for inference expansion, so at least some non-US Claude inference runs in AWS regions. No region names were found.

### Gaps
- Which AWS regions serve Claude first-party API or claude.ai traffic: not disclosed.
- Rainier sites other than New Carlisle: not officially named (Ridgeland is only Epoch's speculation).
- Whether the 1M Trainium2 target was met by end 2025 is not confirmed, though the April 2026 "over one million" statement implies it was met by April 2026.

## Google Cloud: TPU deals and Vertex serving

### Takeaway
Two stacked deals. The first, on 23 Oct 2025, covers up to 1M TPUs and well over 1 GW coming online in 2026, worth "tens of billions". The second, on 6 Apr 2026, covers "multiple GW" of next-generation TPUs from 2027: Anthropic later wrote 5 GW, and a Broadcom filing says 3.5 GW. By the S-1/A it amounts to at least $121.3B of Google Cloud hosting plus about $161.2B of Broadcom TPU leases, and possibly $125–150B more in TPUs for 2028–31. No sites are named.

### Cited Findings
- 23 Oct 2025: Anthropic announced it would use up to 1 million Google TPUs, with "well over" 1 GW coming online in 2026, worth tens of billions of dollars — [Anthropic, 23 Oct 2025](https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services) (terms as summarised by [Safeguard](https://safeguard.sh/resources/blog/anthropic-compute-commitments-explained-providers-chips-contract-terms))
- 6 Apr 2026: "We have signed a new agreement with Google and Broadcom for multiple gigawatts of next-generation TPU capacity", which "we expect to come online starting in 2027". "The vast majority of the new compute will be sited in the United States." "We train and run Claude on a range of AI hardware—AWS Trainium, Google TPUs, and NVIDIA GPUs… we can match workloads to the chips best suited for them." The same post calls Amazon the primary cloud and training partner — [Anthropic, 6 Apr 2026](https://www.anthropic.com/news/google-broadcom-partnership-compute)
- A Broadcom SEC filing puts the April 2026 deal at 3.5 GW — [TechCrunch, 7 Apr 2026](https://techcrunch.com/2026/04/07/anthropic-compute-deal-google-broadcom-tpus/). Anthropic's 6 May 2026 post describes Google/Broadcom as 5 GW from 2027 — [Anthropic, 6 May 2026](https://www.anthropic.com/news/higher-limits-spacex). The two figures conflict, and the 5 GW may include options.
- S-1/A No. 2: Google Cloud hosting minimum of at least $121.3B, take-or-pay, Apr 2026 to Jul 2033. Broadcom TPU master equipment leases come to about $161.2B in rent (the "2026 Lease Arrangement" is about $125.2B of that), over 5-year terms that cannot be cancelled except on lessor default. Anthropic estimates $125–150B for additional Google TPUs delivered 2028–2031, which is not in the headline total — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- The earlier draft prospectus gave Google at about $111.1B — [Safeguard, relaying cloudcomputing-news/Reuters](https://safeguard.sh/resources/blog/anthropic-compute-commitments-explained-providers-chips-contract-terms). Superseded by the S-1/A figure of ≥$121.3B.
- Google also provides credit backstops for third-party Anthropic sites: Hut 8 River Bend and TeraWulf Kentucky — [DCD](https://www.datacenterdynamics.com/en/news/hut-8-signs-245mw-capacity-deal-with-fluidstack-as-part-of-multi-gigawatt-partnership-with-anthropic); [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)

### Inferences
- The Broadcom leases cover TPU hardware "in data centers run for Anthropic". Some of the TPU fleet may therefore sit in non-Google facilities, such as the Fluidstack, Hut 8 and TeraWulf sites that Google backstops. Under this reading, "Google TPU" capacity is not the same as capacity inside Google data centres. This is inferred from the lease structure and the Google backstops; it is not confirmed.
- With well over 1 GW of TPUs coming online during 2026, Google is likely the second-largest carrier of Claude compute by end 2026, close to AWS.

### Gaps
- No Google data-centre sites or regions are named for Anthropic's TPUs.
- No split of the TPU fleet between training and inference was found.
- The 3.5 GW and 5 GW figures for the April 2026 deal are unreconciled.

## Microsoft Azure / Nvidia

### Takeaway
The 18 Nov 2025 partnership was a $30B Azure commitment for up to 1 GW of Nvidia Grace Blackwell and Vera Rubin systems. Nvidia agreed to invest up to $10B and Microsoft up to $5B. The S-1/A of 10 Nov 2026 raised the Microsoft commitment to at least $47.2B (up to $49.2B), running Nov 2026 to Jun 2033. Capacity starts in Nov 2026, so Azure probably carried little Claude inference before late 2026. Claude is sold through Microsoft Foundry.

### Cited Findings
- 18 Nov 2025: Anthropic committed $30B to Azure compute, up to 1 GW, on Nvidia Grace Blackwell and Vera Rubin. Nvidia to invest up to $10B, Microsoft up to $5B — [Anthropic, 18 Nov 2025](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships) (as summarised by [Safeguard](https://safeguard.sh/resources/blog/anthropic-compute-commitments-explained-providers-chips-contract-terms))
- S-1/A No. 1 (2 Nov 2026): Microsoft at least $44.9B. S-1/A No. 2 (10 Nov 2026): at least $47.2B and up to $49.2B, Nov 2026 to Jun 2033, on Nvidia systems on Azure. Anthropic may cancel only for Microsoft's uncured breach or undelivered tranches — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/); [MLQ on amended S-1](https://mlq.ai/news/anthropics-amended-s-1-says-its-35-billion-lambda-compute-deal-can-now-be-cancelled-and-raises-its-microsoft-commitment/)
- The draft prospectus gave about $31.4B for Microsoft — [Safeguard](https://safeguard.sh/resources/blog/anthropic-compute-commitments-explained-providers-chips-contract-terms). Superseded.
- Claude is available on Microsoft Azure Foundry — [Anthropic, 6 Apr 2026](https://www.anthropic.com/news/google-broadcom-partnership-compute)

### Inferences
- The S-1/A says the Microsoft contract runs from Nov 2026. Azure-hosted Anthropic capacity was therefore probably small or nil for most of 2026, and Foundry Claude traffic may have been served from Anthropic's other clouds. This is not confirmed.

### Gaps
- Which Azure regions or sites host the Anthropic capacity, and how much was in service as of Dec 2026.
- Whether Foundry requests are served on Azure hardware or routed to Anthropic's own infrastructure.

## xAI / SpaceX and other neoclouds (CoreWeave, Fluidstack, Hut 8, Crusoe, Oracle, Nscale, Lambda, Volta, AMD, TeraWulf)

### Takeaway
**Yes, a contract with xAI exists.** On 6 May 2026 Anthropic agreed to take all the compute at Colossus 1 in Memphis: over 300 MW and over 220,000 Nvidia GPUs. The counterparty is xAI, which by then was owned by SpaceX after SpaceX acquired it. The S-1/A shows several agreements with "SpaceXAI", signed May–Oct 2026, worth up to $120.5B, with full capacity expected in Dec 2026. The non-cancellable periods end in Jan and Mar 2027, after which either side can exit on 90 days' notice. Anthropic also has deals with CoreWeave, Fluidstack/Hut 8, Nscale, Lambda (now at risk), Volta (reported), AMD and TeraWulf. **I found no Anthropic contract with Crusoe or Oracle.**

### Cited Findings
- **SpaceX/xAI.** 6 May 2026: Anthropic agreed to use "all of the compute capacity" at Colossus 1, over 300 MW and 220,000+ Nvidia GPUs, online "within the month". The capacity "directly" increases capacity for Claude Pro and Max subscribers. Anthropic also "expressed interest" in multiple GW of orbital compute with SpaceX — [Anthropic, 6 May 2026](https://www.anthropic.com/news/higher-limits-spacex); [CNBC, 6 May 2026](https://www.cnbc.com/2026/05/06/anthropic-spacex-data-center-capacity.html)
- **SpaceX/xAI.** A SpaceX SEC filing, as reported, shows Anthropic paying about $1.25B a month until May 2029, discounted for the first months, with 90-day termination by either side. Musk said xAI had moved training to Colossus 2 — [Digit](https://www.digit.in/news/general/anthropic-to-pay-elon-musks-xai-billions-until-2029-here-is-why.html/amp/); [WION](https://www.wionews.com/technology/anthropic-to-pay-1-25-billion-monthly-to-xai-for-compute-in-major-ai-infrastructure-deal-1779349213655); [TechCrunch, 6 May 2026](https://techcrunch.com/2026/05/06/is-xai-a-neocloud-now/). A "$5B annual" figure from KuCoin conflicts with this and is weaker — [KuCoin](https://www.kucoin.com/news/flash/xai-and-anthropic-sign-5-billion-annual-deal-for-colossus-1-data-center)
- **SpaceX/xAI.** S-1/A No. 2: "SpaceXAI" agreements signed May–Oct 2026, up to $120.5B, about $3.1B a month at the full rate, terms into 2029, full capacity expected Dec 2026, on Nvidia GPUs — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- **CoreWeave.** 10 Apr 2026: a multi-year agreement to run Claude workloads "at production scale", phased, with compute coming online later in 2026. Financial terms were not disclosed — [CoreWeave press release](https://coreweave.com/news/coreweave-announces-multi-year-agreement-with-anthropic); [Bloomberg, 10 Apr 2026](https://www.bloomberg.com/news/articles/2026-04-10/anthropic-agrees-to-rent-coreweave-ai-capacity-to-power-claude). TheNextWeb's figure of about $35B is unverified — [TheNextWeb](https://thenextweb.com/news/coreweave-has-agreed-a-multi-year-gpu-cloud-deal-with-anthropic-to-power-claude-at-production-scale-its-second-major-ai-infrastructure-announcement-in-48-hours)
- **Fluidstack (Anthropic's own build).** 12 Nov 2025: $50B for US data centres with Fluidstack in Texas and New York, "with more sites to come", coming online through 2026, creating about 800 permanent and 2,400 construction jobs — [Anthropic, 12 Nov 2025](https://www.anthropic.com/news/anthropic-invests-50-billion-in-american-ai-infrastructure); [TechCrunch](https://www.techcrunch.com/2025/11/12/anthropic-announces-50-billion-data-center-plan/)
- **Fluidstack (Anthropic's own build).** The S-1/A discloses a colocation and services agreement with Fluidstack, says the first data centre "became operational this year" (2026), and notes some sites run on dedicated on-site gas generation — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/). Exact Texas and New York locations are undisclosed. A tracker names Abernathy, TX as a candidate, which is speculative — [TechRepublic](https://www.techrepublic.com/article/news-anthropic-50b-ai-data-centers-texas-new-york/)
- **Hut 8.** 17 Dec 2025: Hut 8, Anthropic and Fluidstack announced a partnership. It covers 245 MW IT (330 MW utility) at River Bend, Louisiana, on a 15-year, $7B lease to Fluidstack with a Google backstop. Fluidstack has a right of first offer on up to 1 GW more, and the partnership could deliver up to 2,295 MW for Anthropic. The lease could rise to $17.7B and the first data hall is due Q2 2027 — [DCD](https://www.datacenterdynamics.com/en/news/hut-8-signs-245mw-capacity-deal-with-fluidstack-as-part-of-multi-gigawatt-partnership-with-anthropic); [Hut 8](https://canada.hut8.com/resources/press-releases/hut-8-announces-ai-infrastructure-partnership-with-anthropic-and-fluidstack). Hut 8 later raised $3.25B in bonds for the site — [DCD](https://www.datacenterdynamics.com/en/news/hut-8-selling-325bn-in-bonds-to-finance-google-and-anthropic-backed-river-bend-ai-data-center-campus/)
- **Nscale.** 26 Aug 2026: about $45B — [TechCrunch](https://techcrunch.com/2026/08/26/anthropic-continues-compute-gobbling-streak-in-45-billion-deal-with-nscale/). The S-1/A gives up to $44.6B, into 2033, with fees only on delivery — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/). An $86B figure appears in one secondary source and conflicts — [search results, Futurum/others](https://futurumgroup.com/insights/frenemies-in-the-cloud-anthropics-ipo-and-its-hyperscaler-reliance/)
- **Lambda.** $41.3B in total. The $34.9B August 2026 contract became terminable by either party after Lambda missed a deadline to secure a facility lease (S-1/A No. 2) — [MLQ](https://mlq.ai/news/anthropics-amended-s-1-says-its-35-billion-lambda-compute-deal-can-now-be-cancelled-and-raises-its-microsoft-commitment/)
- **Volta.** 5 Aug 2026: a reported $10B, 6-year deal for a 133 MW site with Bitdeer in Tydal, Norway, on Nvidia Vera Rubin. Bloomberg named Anthropic, but neither party confirmed — [The Register](https://assets.theregister.com/2026/08/05/20269/); [TheNextWeb](https://thenextweb.com/news/anthropic-volta-10bn-compute-deal)
- **AMD.** July 2026: a $5B deal was reported — [search summary, valueaddvc](https://valueaddvc.com/pulse/ai-compute-arms-race-275-billion-cloud-deals-2026). The S-1/A expects over $20B from 2027, for Helios rack systems — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- **TeraWulf.** A 20-year lease of about 401 MW critical IT at its Justified campus in Kentucky, worth about $19B, with a Google backstop and delivery from late 2027 to Q2 2028. Disclosed by TeraWulf; not named in the S-1 — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- **Power.** Late Sep 2026: Anthropic agreed to pay about $3.4B for 1.7 GW of Caterpillar gas generators via OnePWR (FT, as relayed) — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- **Aggregates and how they changed over time.** Non-cancellable commitments were $54.6B at end 2025. Commitments exceeded $417B covering 3.5 GW in early 2026 (draft S-1) — [Reuters via The Star, 30 Sep 2026](https://www.thestar.com.my/tech/tech-news/2026/09/30/exclusive-anthropic-ipo-prospectus-lays-bare-deep-dependence-on-big-tech-partners). The Information reported up to $517B and at least 14.8 GW added since Oct 2025 (8 Sep 2026) — [Developments Today](https://developmentstoday.com/ai-robotics/anthropic-signs-517-billion-compute-deals-after-risk-warning). The S-1/A gives about $895.4B — [DCD headline](https://www.datacenterdynamics.com/en/news/anthropic-s-1-update-reveals-8954bn-in-cloud-and-data-center-commitments/); MLQ computes $900.9B — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- **Compute spend.** Compute expense for the first nine months of 2026 was $18.8B (57% of $33.2B revenue). $6.5B of it was short-term compute bought at a premium — [MLQ](https://mlq.ai/news/anthropics-compute-bill-901-billion-of-cloud-chip-and-data-center-commitments-against-an-81-billion-run-rate/)
- **Capacity shortfall.** Anthropic says its cloud partners did not supply all the compute it asked for ("willing to provide"), so it is leasing its own data centres — [search summary of S-1 coverage, e.g. Futurum](https://futurumgroup.com/insights/frenemies-in-the-cloud-anthropics-ipo-and-its-hyperscaler-reliance/)

### Inferences
- The SpaceX/xAI capacity is explicitly tied to Pro/Max subscriber capacity, which means consumer claude.ai inference. That makes Colossus 1 in Memphis a named site that serves Claude inference.
- The SpaceX/xAI line rose from about $1.25B to about $3.1B a month at full rate. The expanded deal therefore likely covers more than Colossus 1's 300 MW, perhaps around 0.7 GW or more, but no other site is named.
- Lambda's ~$35B contract may never deliver. Volta, Nscale, AMD, Hut 8 and TeraWulf deliver mostly in 2027–28, so they carry little or no Claude traffic as of Dec 2026.

### Gaps
- Crusoe and Oracle: no Anthropic contract found in my searches (not exhaustively checked).
- Sites for the expanded SpaceX/xAI capacity, CoreWeave and Nscale were not found.
- Exact Fluidstack sites in Texas and New York, and the MW in service, are not found.

## Which sites per deal, training vs inference, and any stated traffic split

### Takeaway
Anthropic has never published how Claude API or claude.ai traffic splits across AWS, Google, Azure and the others. What is public: AWS is the "primary training" provider; all Trainium and TPU capacity is described as both training and serving; the SpaceX/xAI capacity serves Pro/Max subscribers; and AWS inference is expanding in Asia and Europe. About 47% of 2025 revenue came through cloud marketplaces (Bedrock and Vertex), which is a revenue split, not a compute split.

### Cited Findings
- "We train and run Claude on a range of AI hardware—AWS Trainium, Google TPUs, and NVIDIA GPUs… match workloads to the chips best suited for them" — [Anthropic, 6 Apr 2026](https://www.anthropic.com/news/google-broadcom-partnership-compute)
- AWS is the "primary training and cloud provider for mission-critical workloads". The April 2026 deal expands inference in Asia and Europe — [Anthropic, 20 Apr 2026](https://www.anthropic.com/news/anthropic-amazon-compute)
- SpaceX's Colossus 1 capacity "directly" raises Claude Pro/Max capacity — [Anthropic, 6 May 2026](https://www.anthropic.com/news/higher-limits-spacex)
- Cloud marketplace sales were about $2.16B, or 47% of 2025 revenue. Sales through Amazon and Google were 11% of revenue in 2023, 32% in 2024, and nearly half in 2025. The US was nearly two-thirds of sales — [Reuters via The Star, 30 Sep 2026](https://www.thestar.com.my/tech/tech-news/2026/09/30/exclusive-anthropic-ipo-prospectus-lays-bare-deep-dependence-on-big-tech-partners)
- Named sites with an Anthropic link:
  - New Carlisle, Indiana (AWS, confirmed)
  - Ridgeland, Mississippi (AWS, speculative)
  - Memphis, Tennessee, Colossus 1 (SpaceX/xAI, confirmed)
  - Texas and New York, sites unnamed (Fluidstack)
  - River Bend, Louisiana (Hut 8/Fluidstack)
  - Justified campus, Kentucky (TeraWulf)
  - Tydal, Norway (Volta, reported)
  - Sources: the AWS, Anthropic, DCD, MLQ and Register links above.

### Inferences
These are my rough estimates for Dec 2026, not sourced figures. They use deal sizes and timing because no traffic split is published.

| Provider | Hardware | Estimated GW in service, late 2026 | Rough share of Claude inference |
|---|---|---|---|
| AWS | Trainium | Roughly 1.5–2.5 GW (over 1M Trn2 plus about 1 GW added in 2026) | 35–50%, the largest |
| Google | TPU | Roughly 1–1.5 GW (the Oct 2025 tranche of well over 1 GW coming online in 2026) | 30–40% |
| SpaceX/xAI | Nvidia GPU (Memphis) | Roughly 0.3–0.7 GW | 10–20%, mostly consumer claude.ai |
| Microsoft Azure, CoreWeave, Fluidstack | Nvidia GPU | Ramping from late 2026 | Under 10% combined |

- These shares assume inference spreads roughly in proportion to capacity in service. It may not: AWS is the "primary training" provider, so a larger share of AWS capacity may go to training, which would shift inference share towards Google and the GPU clouds.
- Bedrock traffic most likely runs on AWS hardware and Vertex traffic on Google hardware. That is not stated publicly.

### Gaps
- No public statement splits Claude API or claude.ai traffic by provider.
- No figure was found for total GW actually in service (as opposed to contracted) in Dec 2026. The only official-ish figure is 3.5 GW of "dedicated capacity" covered by commitments in early 2026, and that is contracted capacity, not capacity in service.
- No region list was found for first-party API serving.
- The S-1 primary text was not read directly (too large to fetch), so line items rely on MLQ, Reuters/The Star and others. The secondary sources disagree on Microsoft ($44.9B vs $47.2B, explained by the two amendments) and on Nscale ($44.6B vs $86B).
