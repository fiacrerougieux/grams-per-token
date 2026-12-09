# Inference energy measurement methods, benchmark rules and uncertainty standards (as of Dec 2026)

Scope note: research done 2026-12-09 with web search and fetch, about 22 tool calls. Primary sources were fetched where possible (arXiv full text, MLCommons GitHub, HF docs, EcoLogits docs, Mistral blog). Paywalled standards (ISO/IEC TR 20226, ITU-T L.1801, AFNOR Spec 2314, ISO 14044) were seen only as catalogue entries or summaries.

## 1. MLPerf Inference Power (MLCommons)

### Takeaway
MLPerf Power is the closest thing to a formal, audited measurement rulebook for inference energy. It measures the whole system at the wall with a SPEC PTDaemon-connected analyzer. But it reports samples per joule or watts per scenario, not joules per token, and LLM power submissions in recent rounds are sparse. It is a measurement protocol for hardware vendors, not an estimation method.

### Cited Findings
- Rules (v2.0 power doc, updated 5 Jan 2022, the version on GitHub when fetched): power is measured at the system level, "at the wall", and covers total SUT power (host CPU running LoadGen, accelerators, memory, fans). There is no GPU-only option. Supply must be AC with no battery upstream of the PSUs, and disaggregated systems were out of scope — [MLCommons inference_policies power_measurement.adoc](https://github.com/mlcommons/inference_policies/blob/master/power_measurement.adoc)
- Submitters must use the MLPerf Power workflow built on SPEC PTDaemon, which requires MLCommons membership and an EULA. Supported analyzers were Yokogawa, with one meter per SUT. SUT and Director clocks are synchronised by NTP. Power is measured only in the Performance phase. Power and performance must come from the same run, and best-of-N cherry-picking is prohibited. The workflow uses "dynamic ranging": a ranging run first, then a measurement run at fixed ranges. Submitters must provide analyzer_table and power_settings files — [same](https://github.com/mlcommons/inference_policies/blob/master/power_measurement.adoc)
- The MLPerf Power paper (Tschand ... Janapa Reddi, arXiv 2410.12032, v2 Feb 2025) covers 1,841 measurements from 60 systems. Datacenter boundary is compute nodes plus interconnect fabric. Cooling and storage nodes are excluded, but drives in blades are included. Edge systems are measured as whole SoC plus peripherals, tiny systems as the whole device — [arXiv 2410.12032 HTML](https://arxiv.org/html/2410.12032v2)
- Metrics: Offline is samples/s ÷ W = samples per joule. SingleStream is the inverse of energy per inference. Minimum run is 60 s, and short workloads loop until it is reached. Initialisation, data setup and pre/post-processing are excluded. Idle power is not explicitly treated — [arXiv 2410.12032](https://arxiv.org/html/2410.12032v2)
- LLMs in the power paper: GPT-J 6B and Llama2-70B. Token throughput was converted to samples using median lengths of 69 and 292 tokens/sample, so there is no native J/token — [arXiv 2410.12032](https://arxiv.org/html/2410.12032v2)
- v5.1 (Sept 2025) added DeepSeek-R1, Llama 3.1 8B and Whisper. The headline metrics are throughput (tokens/s), not energy — [HPCwire](https://hpcwire.com/2025/09/10/mlperf-inference-v5-1-results-land-with-new-benchmarks-and-record-participation); [insideHPC](https://insidehpc.com/2025/09/mlcommons-releases-mlperf-inference-v5-1-benchmark-results)
- v6.0 (about 1 Apr 2026) added a DeepSeek-R1 Interactive scenario and Qwen3-VL-235B-A22B. 20 submitters used vLLM. No v6.0 power-category LLM results were found in search — [MLCommons public list](https://groups.google.com/a/mlcommons.org/g/public/c/TFU4lsU-e0A); [Red Hat](https://www.redhat.com/en/blog/red-hat-ai-tops-mlperf-inference-v60-vllm-qwen3-vl-whisper-and-gpt-oss-120b)
- TokenPowerBench lists these MLPerf Power limitations: single-node focus, modest model sizes, expensive external meters, no LLM-specific J/token normalisation, and static configurations — [arXiv 2512.03024](https://arxiv.org/html/2512.03024)

### Inferences
- For grams-per-token, MLPerf gives a defensible boundary convention ("wall power of the whole node during the timed run, idle excluded") and occasional calibration points: system W at a known tokens/s, giving J/token. It prescribes nothing about estimating a third party's service.
- The Server scenario runs at the maximum load that still meets the latency SLO, so MLPerf-derived J/token is a best-case, high-utilisation number, below production averages that include idle and overprovisioning.

### Gaps
- Could not confirm the current (v5.x/v6.0) power rules text. The fetched GitHub doc was the v2.0 version, and newer rules may differ (e.g. analyzer list, multi-node).
- Did not find the actual count or list of LLM power submissions in v5.0 to v6.0, or a published Server-scenario energy metric definition.

## 2. Hugging Face AI Energy Score

### Takeaway
It is a community rating scheme (relative 1 to 5 stars) on fixed hardware (H100) with a GPU-energy-only scored metric (Wh per 1,000 queries, batch size 1). It describes itself as an "initiative" for comparable ratings, not a formal standard.

### Cited Findings
- Team: Luccioni, Gamazaychikov, Strubell, Hooker, Jernite, Mitchell, Carole-Jean Wu. Ten tasks are covered, including text generation and reasoning. The stated aim is to "establish comparable energy efficiency ratings for AI models" — [HF AIEnergyScore org](https://huggingface.co/AIEnergyScore)
- "Only GPU energy consumption is used for scoring". CPU and RAM are measured for transparency. A rough +30% for CPU+RAM is suggested for totals, with total = (GPU+CPU+RAM+network+storage) × PUE — [AI Energy Score docs](https://huggingface.github.io/AIEnergyScore/)
- Setup: CodeCarbon (NVML) with Optimum Benchmark / AI Energy Benchmarks (Neuralwatt). H100 80GB only for the official board. Batch size 1. Each task uses 1,000 queries from 3 datasets, with 10 runs averaged. Metric is GPU Wh per 1,000 queries. Prefill and decode are measured separately and summed. Default model configs; FP16 for text generation — [docs](https://huggingface.github.io/AIEnergyScore/)
- Stars: the task energy range is split into 5 equal bands and recalibrated at each leaderboard update (every 6 to 9 months). Text-generation classes are A (≤~20B, single consumer GPU), B (≤~66B, single cloud GPU) and C (multi-GPU). Proprietary submissions must attest to production-representative settings — [docs](https://huggingface.github.io/AIEnergyScore/)

### Inferences
- Batch size 1 means AI Energy Score per-query values are upper-bound-ish for decode efficiency compared with production batched serving. The ratio between AIES and ML.ENERGY numbers for the same model shows the batch effect.

### Gaps
- No explicit versioned methodology (v1/v2) was found. The FAQ mentions a February 2025 leaderboard. I could not confirm whether a late-2025 or 2026 edition changed methodology.

## 3. ML.ENERGY Benchmark / Leaderboard (Zeus), TokenPowerBench, other academic methods

### Takeaway
ML.ENERGY is the most-cited open dataset of per-request GPU energy for production-like batched serving (vLLM, steady state). TokenPowerBench adds node- and rack-level measurement and a prefill/decode split. Both are academic conventions, not standards. Both show that configuration (batch, parallelism, quantisation) moves J/token by large factors.

### Cited Findings
- ML.ENERGY Benchmark (arXiv 2505.06371 v2, 16 Oct 2025) uses Zeus for software-based GPU energy measurement, justified by GPUs being 50 to 70% of provisioned datacenter power. The boundary is GPU-focused, and CPU/DRAM are not described as measured — [arXiv 2505.06371](https://arxiv.org/html/2505.06371v2)
- Setup: vLLM on A100-40GB and H100-80GB (AWS p4d / p5). Max batch size is swept (e.g. 4 to 64), and tensor parallelism varies. Measurement uses the steady-state window only, when the batch is saturated at the configured maximum. Ramp-up and ramp-down are excluded — [arXiv 2505.06371](https://arxiv.org/html/2505.06371v2)
- Normalisation: energy per request = (steady-state energy ÷ steady-state tokens) × average output tokens. Per-response reporting is preferred because per-token figures hide verbosity. Idle is not attributed, and the paper contrasts this with Google's inclusion of idle machines — [arXiv 2505.06371](https://arxiv.org/html/2505.06371v2)
- SLO-aware: the benchmark picks the minimum-energy config meeting a latency target. A 100 ms TPOT target for Llama 3.1 8B saves 44% vs latency-optimal. TDP-based estimates overstated energy by up to 4.1×. No error bars were reported (a single run was too costly) — [arXiv 2505.06371](https://arxiv.org/html/2505.06371v2)
- TokenPowerBench (Niu et al., arXiv 2512.03024, Dec 2025, AAAI 2026) measures at three levels. GPU via NVML/DCGM, CPU/DRAM via RAPL, node/wall via IPMI or a rack PDU. Power samples are tagged by stage, so E_total = E_prefill + E_decode. Metrics are J/token, J/response and peak power. Batch is swept from 1/32 to 1024. Models range from 1B to Llama3-405B — [arXiv 2512.03024](https://arxiv.org/html/2512.03024); [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/40535)
- TokenPowerBench finding: GPUs are typically more than 60% of total node energy, and fans a few percent. GPU-only and node traces scale similarly with context length. Idle handling is mentioned ("prefill, decode, and idle phases") but not specified — [arXiv 2512.03024](https://arxiv.org/html/2512.03024)
- 2026 preprints seen only as search titles, not verified: "Position: LLM Inference Should Be Evaluated as Energy-to-Token Production" ([arXiv 2605.11733](https://arxiv.org/pdf/2605.11733)), "The Token-Energy Law of LLM Decode: Active Bytes and Realized Time Account for Joules per Token" ([arXiv 2610.28576](https://arxiv.org/pdf/2610.28576)), "Measuring the Inference Energy Efficiency of Open-Weight LLMs across Benchmarks, Reasoning Modes, and Hardware" ([arXiv 2610.14389](https://arxiv.org/pdf/2610.14389)), and a systematic review ([arXiv 2611.18570](https://arxiv.org/pdf/2611.18570)). Their titles suggest the field is still arguing about the right functional unit (per token vs per response vs active bytes).

### Inferences
- A GPU-only measurement such as ML.ENERGY or AI Energy Score needs a multiplier to reach node level. The evidence spans 1/0.6 to 1/0.7 from TokenPowerBench and ML.ENERGY's 50 to 70% claim, and Google's split gives accelerator 58% of the comprehensive total. That is roughly ×1.4 to ×1.7 before idle and PUE.
- The convergent de facto convention is: measure in steady state at a declared batch/concurrency, normalise by output tokens (or response), and report prefill and decode separately when possible. Nobody prescribes how to treat idle except Google's disclosure.

### Gaps
- Did not verify an ML.ENERGY Leaderboard "v3" or a 2026 update, or whether it now measures node power.

## 4. Industry disclosures: Google Gemini (2025), Mistral LCA (2025), OpenAI/Altman (2025)

### Takeaway
Google's August 2025 paper is the reference for a "comprehensive boundary": accelerator, host, idle and PUE. It showed that the narrow accelerator-only boundary understates per-prompt energy by about 2.4×. Mistral's LCA is the only one claiming conformance to standards (ISO 14040/44, GHG Protocol Product Standard, AFNOR Frugal AI). Altman's figure has no methodology.

### Cited Findings
- Google (arXiv 2508.15734, 21 Aug 2025): the median Gemini Apps text prompt in May 2025 used 0.24 Wh. The split is active accelerators 0.14 (58%), host CPU+DRAM 0.06 (25%), idle machines 0.02 (10%) and PUE overhead 0.02 (8%). The narrow "existing approach" (active accelerator only, top-10% efficient DCs) gives 0.10 Wh — [arXiv 2508.15734 HTML](https://arxiv.org/html/2508.15734)
- Google emissions are 0.03 gCO2e/prompt, market-based. The net factor of 94 gCO2e/kWh comes from 345 location-based minus 251 clean procurement, using prior-year factors. Fleet PUE is 1.09, and water is 0.26 mL using WUE 1.15 L/kWh. Attribution: PSU-measured machine power × time allocated to the model, idle by idle time, divided by prompt count, then daily and monthly median. Google cites the GHG Protocol (Scope 2 MB) and ISO WUE category. It gives no uncertainty ranges and notes a skewed distribution (hence the median). Energy fell 33× and carbon 44× from May 2024 to May 2025 — [arXiv 2508.15734](https://arxiv.org/html/2508.15734); [abstract](https://arxiv.org/abs/2508.15734)
- Mistral Large 2 LCA (July 2025, with Carbone 4 and ADEME, peer-reviewed by Resilio and Hubblo): a 400-token Le Chat response, excluding user terminals, is 1.14 gCO2e, 45 mL water and 0.16 mg Sb eq marginal. Total after 18 months was 20.4 kt CO2e and 281,000 m³ of water — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- Mistral states it followed "the Frugal AI methodology developed by AFNOR" and is "compliant with ... GHG Protocol Product Standard and ISO 14040/44". It calls the work "a first approximation" because no LLM-specific standard exists, there is no reliable GPU LCI, and it uses location-based electricity. It proposes disclosing (1) absolute training impact, (2) marginal inference impact and (3) the inference/lifecycle ratio — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- OpenAI: Altman's "The Gentle Singularity" (10 Jun 2025) gives ~0.34 Wh per average ChatGPT query and ~0.000085 gal of water, with no methodology disclosed — [Simon Willison](https://simonwillison.net/2025/Jun/10/sam-altman/); [Wccftech on lack of methodology](https://wccftech.com/sam-altman-claims-chatgpt-uses-one-fifteenth-of-a-teaspoon-of-water-per-query-predicts-ais-cost-will-soon-match-electricity-but-offers-no-methodology/)

### Inferences
- Google's 0.10 vs 0.24 Wh is the best published evidence for the size of the boundary gap (×2.4). An outside estimator calibrated on GPU-only benchmarks should state which boundary its bands represent.
- Google's market-based 0.03 g vs location-based (~0.24 Wh × 345 g/kWh ≈ 0.08 g) shows that the accounting choice alone moves results by about 3.7× (my arithmetic from the cited factors).

### Gaps
- The full Mistral methodology report was not found. Its ADEME Base Empreinte listing is unconfirmed.
- I did not check whether OpenAI, Anthropic or Microsoft published any further per-query methodology in 2026.

## 5. Outside-in estimators: EcoLogits, CodeCarbon, Green Algorithms, Boavizta

### Takeaway
EcoLogits (GenAI Impact) is the direct methodological peer of grams-per-token. It estimates API impact from active parameters and batch size, with a regression fitted to ML.ENERGY data, plus server overhead, PUE, grid mix and Boavizta/ADEME embodied impacts. It gives min/max ranges driven by parameter-count uncertainty. Its LLM-inference page cites no ISO/ITU standard. CodeCarbon and Green Algorithms are measurement or TDP-based tools for code you run yourself.

### Cited Findings
- EcoLogits GPU energy per token: f_E(P_active, B) = α·e^(βB)·P_active + γ, with α=1.17e-6, β=−1.12e-2, γ=4.05e-5. It is fitted on ML.ENERGY (vLLM, H100), with B ≤ 512 and P ≤ 200B. B is fixed at 64. Request energy = T_out × f_E × #GPU — [EcoLogits LLM inference methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- EcoLogits MoE and sizing: P_active is used for energy and P_total for memory, M = 1.2 × P_total × Q/8 with Q = 16. GPU count = M/80 GB, rounded up to a power of 2 — [EcoLogits](https://ecologits.ai/latest/methodology/llm_inference/)
- EcoLogits non-GPU server: 1.2 kW for an 8-GPU p5.48xlarge, prorated by GPUs used and divided by B, times latency ΔT from OpenRouter (TTFT + tokens/TPS). E_request = PUE × E_server, with provider PUE e.g. Anthropic 1.09 to 1.14, Mistral 1.16, OpenAI 1.20, Google 1.09. Grid GWP comes from Our World in Data, and ADPe/PE from ADEME Base Empreinte — [EcoLogits](https://ecologits.ai/latest/methodology/llm_inference/)
- EcoLogits embodied: BoaviztAPI p5.48xlarge server without GPUs is 5,700 kgCO2e. H100 is 273 kgCO2e (Lees-Perasso et al. 2026, ADEME). Allocation is by ΔT/(B×lifetime) over a 3-year life. Boavizta's methodology "does not currently support uncertainty estimates" for embodied — [EcoLogits](https://ecologits.ai/latest/methodology/llm_inference/)
- EcoLogits proprietary models: parameters are estimated manually from leaks, benchmarks and pricing, e.g. GPT-4 176 to 528B active, Claude 3 Opus 200 to 600B active, GPT-4-Turbo 880B total / 88 to 264B active. A MoE activation ratio of 10 to 30% gives min/max — [EcoLogits proprietary models](https://ecologits.ai/latest/methodology/proprietary_models/)
- CodeCarbon: emissions = energy (kWh) × carbon intensity. It prefers hardware counters (RAPL, NVML) and falls back to TDP × load. RAM is modelled (reported ~3 W/8 GB) — [CodeCarbon methodology](https://docs.codecarbon.io/latest/explanation/methodology/); [review arXiv 2506.09683](https://arxiv.org/html/2506.09683v1)
- Green Algorithms takes TDP from a CPU database or user input (12 W/core default when unknown, per a review). Reviews criticise TDP defaults as weakly justified — [arXiv 2506.09683](https://arxiv.org/html/2506.09683v1); [arXiv 2306.08323](https://arxiv.org/pdf/2306.08323)

### Inferences
- grams-per-token's design (model size, MoE, batch, calibration on published measurements, low/mid/high) is structurally the same as EcoLogits. The obvious benchmark for cross-validation is EcoLogits output for the same model and token count. Main differences to check: EcoLogits' fixed B = 64, its 1.2 kW server proration, and its treatment of speculative decoding (none seen in the docs).
- EcoLogits' ranges are only parameter-count ranges, a "min/max scenario" approach. They are not a GUM-style uncertainty propagation, so no confidence level is attached.

### Gaps
- Did not confirm whether EcoLogits' general docs (outside the LLM inference page) claim ISO 14044 / LCA conformance. GenAI Impact's broader framing is LCA-based, but no explicit conformance claim was seen.
- Did not fetch Boavizta's own methodology page.

## 6. Formal standards bodies: ISO/IEC, ITU-T, AFNOR/CEN, IEEE, SPEC

### Takeaway
As of December 2026 I found no published formal standard (ISO/IEC/IEEE/IEC TS) that prescribes how to measure, or estimate, the energy per token of LLM inference, i.e. nothing analogous to IEC TS 63019 for PV. What exists are framework or LCA-guidance documents: ISO/IEC TR 20226:2025, ITU-T L.1801 (02/2026) and AFNOR Spec 2314 (2024). Data-centre KPIs (ISO/IEC 30134-2 PUE) also exist. MLPerf Power is the only detailed measurement rulebook, and it is an industry consortium benchmark.

### Cited Findings
- ISO/IEC TR 20226:2025 "Environmental sustainability aspects of AI systems" (JTC 1/SC 42, 1st ed., June/July 2025, 61 pp.) is a Technical Report, so informative, not normative. It covers life-cycle impacts including workload, resource utilisation, carbon and "related potential metrics" — [ISO 86177](https://www.iso.org/standard/86177.html); [SCC](https://scc-ccn.ca/standardsdb/standards/8190806)
- SC 42 has a joint advisory group on AI and sustainability with SC 39. ISO/IEC 30134-2:2026 (PUE) was cited as a 2026 edition — [ISO SC 42](https://committee.iso.org/committee/6794475.html); [aigl.blog](https://www.aigl.blog/iso-iec-ai-standards-comprehensive-reference-march-2026/) (secondary)
- ITU-T L.1801 (02/2026) "Guidelines for assessing the environmental impact of AI systems" is in force. It is LCA-based (ITU-T L.1410 / ETSI ES 203 199, plus L.1480 for enabling effects), with first-order (comparative LCA) and higher-order effects and an appendix of example LCI data. Aggregation to national/global level is out of scope — [ITU-T L.1801 summary](https://www.itu.int/dms_pubrec/itu-t/rec/l/T-REC-L.1801-202602-I!!SUM-HTM-E.htm); [ITU rec page](https://www.itu.int/rec/T-REC-L.1801)
- AFNOR Spec 2314 "Frugal AI" (28 June 2024) is an AFNOR Spec, explicitly not a French standard (NF). It gives a life-cycle methodology with supplier-defined scope, 31 good-practice sheets and rebound warnings. A CEN/CENELEC JTC 21 effort on AI environmental metrics was reported as underway — [AFNOR](https://www.afnor.org/en/news/artificial-intelligence/reference-framework-reduce-environmental-impact-ai/); [ecologie.gouv.fr](https://www.ecologie.gouv.fr/presse/publication-du-referentiel-general-lia-frugale-sattaquer-limpact-environnemental-lia); [GreenTech Innovation](https://greentechinnovation.fr/en/frugal-ai/)
- Search found no ISO/IEC or IEEE document on AI inference energy measurement and nothing on "IEEE P7100" — [search summary; SC 42 business plan](https://assets.iec.ch/further_informations/21538/ISO-IEC%20JTC%201_N17692_SC%2042%20Business%20Plan%202025.pdf)

### Inferences
- The defensible framing for the user is that the formal standards stack is "LCA framework (ISO 14040/44, ITU-T L.1410/L.1801, GHG Protocol Product Standard) + data-centre KPIs (ISO/IEC 30134) + an informative TR (ISO/IEC TR 20226)". The measurement rules for inference energy live in MLPerf Power (formal benchmark rules) and in academic conventions (ML.ENERGY, AI Energy Score, TokenPowerBench). None of them covers outside-in estimation of a black-box API.

### Gaps
- I could not read the normative content of TR 20226, L.1801 or Spec 2314, so I don't know whether any of them defines a per-query/per-token functional unit or idle-allocation rule.
- Unverified: IEEE projects (e.g. any P-number on AI accelerator efficiency), a SPEC ML benchmark, the status of the CEN/CENELEC JTC 21 work item, and the EU AI Act Article 40 harmonised standards on energy reporting for GPAI. None were confirmed in this pass.

## 7. Standards for expressing uncertainty of estimates

### Takeaway
No AI-specific uncertainty standard exists. The applicable generic ones are the GUM (JCGM 100:2008) with Monte Carlo Supplement 1 (JCGM 101:2008), the LCA data-quality and uncertainty approach (ISO 14044 plus the pedigree matrix as implemented in ecoinvent), and the GHG Protocol's uncertainty guidance (pedigree scoring plus Monte Carlo or Taylor propagation). None of the inference disclosures reviewed (Google, Mistral, ML.ENERGY, EcoLogits) reports a formal uncertainty statement.

### Cited Findings
- JCGM 101:2008 (GUM Supplement 1) propagates distributions with Monte Carlo for any number of inputs and a single output. It is intended for cases where the GUM's first-order linearisation is inadequate. JCGM 102:2011 extends it to multiple outputs — [BIPM JCGM 101](https://www.bipm.org/doi/10.59161/JCGM101-2008); [ISO/IEC Guide 98-3 Suppl. 1](https://www.bsigroup.com/contentassets/fb7f1499fa6f43c6b9084be8c2378bc9/iso_iec_guide_98-3_2008_suppl_1_2008e---propagation-of-distributions-using-a-monte-carlo-method.pdf)
- GHG Protocol Quantitative Uncertainty Guidance: when measured uncertainty is unavailable, score data-quality indicators with a pedigree matrix, map the scores to uncertainty ranges, then propagate by Monte Carlo or Taylor series. Activity data and emission factors are scored separately — [GHG Protocol guidance](https://ghgprotocol.org/sites/default/files/Quantitative%20Uncertainty%20Guidance.pdf); [GHG Protocol Product Standard](https://GHGprotocol.org/sites/default/files/standards/Product-Life-Cycle-Accounting-Reporting-Standard-EReader_041613_0.pdf)
- The ecoinvent v3 pedigree matrix has 5 indicators × 5 scores, with uncertainty factors refined empirically (Ciroth et al.). A revised pedigree matrix (PMC5919259) recommends pairing scoring with uncertainty analysis — [Int J LCA 10.1007/s11367-013-0670-5](https://link.springer.com/content/pdf/10.1007/s11367-013-0670-5.pdf); [PMC5919259](https://pmc.ncbi.nlm.nih.gov/articles/PMC5919259)
- In practice: Google reports a median with no interval ([arXiv 2508.15734](https://arxiv.org/html/2508.15734)). ML.ENERGY reports no error bars ([arXiv 2505.06371](https://arxiv.org/html/2505.06371v2)). Mistral calls its result "a first approximation" ([Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)). EcoLogits gives min/max from parameter-range assumptions, and Boavizta embodied has no uncertainty ([EcoLogits](https://ecologits.ai/latest/methodology/llm_inference/)).

### Inferences
- A GUM-compatible way to present grams-per-token's low/mid/high: treat each multiplier (params, MoE activation, batch, speculative decoding, node overhead, PUE, grid factor) as an input with a stated distribution (often uniform or triangular for Type B). Propagate via JCGM 101 Monte Carlo and report the median with a 90% or 95% coverage interval, labelling the bands as such. Pedigree scores per input would align with GHG Protocol/LCA practice. Many inputs are multiplicative, so the output is near-lognormal and a log-space treatment is natural (my inference, not from a source).
- ISO 14044 (2006) has data-quality requirements (time, geography, technology coverage, precision, completeness, representativeness, consistency, reproducibility, sources, uncertainty) and requires uncertainty and sensitivity analysis in interpretation. This is from background knowledge; the ISO text was not fetched.

### Gaps
- I did not verify the ISO 14044 clause wording, ISO 14067 (product carbon footprint) uncertainty requirements, or whether the 2024 to 2026 GHG Protocol revisions changed the uncertainty guidance (only a TOC of the Oct 2024 discussion paper was seen).
- I found no standard that specifically addresses estimating energy of a black-box service from outside. This appears to be a genuine gap.
