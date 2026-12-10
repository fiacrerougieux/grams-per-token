# Published training energy and emissions for LLMs (numerator for amortised training per token)

As of 11 December 2026. "Disclosed" means the figure appears in the developer's model card, paper or blog, or in a credible third-party paper. "Derived" means I calculated it here, and the arithmetic is shown. Unless stated otherwise, derived energy uses GPU-hours × TDP × PUE 1.2. That is a GPU-only lower bound. Epoch AI's fuller method adds ×2.03 for non-GPU hardware and ×0.75 for average utilisation, which works out to about 1.52× the GPU-TDP figure.

## Q1. Which labs disclose training figures, model by model?

### Takeaway
Only five sources disclose final-run energy or emissions per model, either location- or market-based: Meta (Llama 2, 3, 3.1, 3.3, 4), Google for Gemma 1 only, AI2 (OLMo, OLMo 2, Olmo 3, with full development), BigScience (BLOOM) and Mistral (Large 2, as a lifecycle assessment that bundles training with use). OpenAI (gpt-oss), DeepSeek (V3, R1) and Microsoft (Phi-4) give accelerator-hours or cluster × days, so energy has to be derived. Qwen, Kimi K2, NVIDIA Nemotron-4, IBM Granite 3.x and Gemma 2/3 publish tokens and hardware but no energy. No closed frontier lab (OpenAI GPT-4/5, Anthropic, Google Gemini, xAI) has published per-model training energy or emissions.

### Master table

| Model (date of disclosure) | Params total/active | Train tokens | Accelerator, hours | Energy (MWh) | tCO2e location-based | tCO2e market-based | Grid / site | Scope | Status |
|---|---|---|---|---|---|---|---|---|---|
| Llama 2 7B/13B/70B (Jul 2023) | 7/13/70B dense | 2T | A100-80GB (400 W): 184,320 / 368,640 / 1,720,320; **total 3,311,616 GPU-h** | Not given. Derived: 3.31M × 0.4 kW = 1,325 MWh (Meta's "power" is already PUE-adjusted peak) | 31.22 / 62.44 / 291.42; **total 539** | "100% offset" | Meta DCs (RSC + prod), US | Pretraining only ("token counts refer to pretraining data only") | Disclosed |
| Llama 3 8B/70B (Apr 2024) | 8/70B | 15T+ | H100-80GB (700 W): 1.3M / 6.4M; **total 7.7M** | Derived: 7.7M × 0.7 = 5,390 MWh | 390 / 1,900; **total 2,290** | "100% offset" | Meta DCs | Pretraining | Disclosed |
| Llama 3.1 8B/70B/405B (Jul 2024) | 8/70/405B | ~15T | H100-80GB 700 W: 1.46M / 7.0M / 30.84M; **total 39.3M** | Derived: 39.3M × 0.7 = 27,510 MWh | 420 / 2,040 / 8,930; **total 11,390** | **0** | Meta DCs, US | "Total GPU time required for training each model"; experiments and post-training not stated | Disclosed |
| Llama 3.3 70B (Dec 2024) | 70B | ~15T | Card repeats 3.1-70B: 7.0M H100-h | Derived ≈ 4,900 MWh | 2,040 (headline repeats 11,390 family total) | 0 | Meta | Reuses 3.1 70B base; 3.3 post-training compute not separated | Disclosed (inherited) |
| Llama 4 Scout (Apr 2025) | 109B / 17B active (16E) | ~40T | H100-80GB 700 W: 5.0M | Derived: 3,500 MWh | 1,354 | 0 | Meta | Pre-training ("Model pre-training utilized…") | Disclosed |
| Llama 4 Maverick (Apr 2025) | 400B / 17B active (128E) | ~22T | H100: 2.38M | Derived: 1,666 MWh | 645 | 0 | Meta | Pre-training. Behemoth (teacher, distilled into both) **not reported** | Disclosed |
| gpt-oss-120b (Aug 2025) | 116.8B / 5.1B | "trillions" | **2.1M H100-h** ("the training run") | Derived: 2.1M × 0.7 × 1.2 = **1,764 MWh** (GPU-TDP); Epoch-style 2,686 MWh | Derived: at 0.38–0.40 kg/kWh (US avg) ≈ **670–1,070 t** | n/a | Not stated (OpenAI/Azure, US assumed) | Unclear whether CoT-RL post-training is included | H100-h disclosed; rest derived |
| gpt-oss-20b (Aug 2025) | 20.9B / 3.6B | "trillions" | "almost 10× fewer" than 120b → **≈0.21M H100-h** (derived) | ≈176 MWh (derived) | ≈70–110 t (derived) | n/a | — | as above | Derived |
| Gemma 1 2B/7B (Feb 2024) | 2B/7B | 3T/6T | TPUv5e | Not given | **≈131 tCO2eq** for pretraining (both models together) | Google says DCs "carbon neutral" | Google DCs, hourly per-cell carbon data | Pretraining, single family-level number | Disclosed |
| Gemma 2 (Jul 2024), Gemma 3 1B–27B (Mar 2025) | 27B: 14T; 12B: 12T; 4B: 4T; 1B: 2T (Gemma 3) | — | TPUv4p, v5p, v5e | None on card | Gemma 2 report uses the same method but I could not verify the number; Gemma 3 card gives none | — | — | — | Not disclosed / unverified |
| DeepSeek-V3 (Dec 2024) | 671B / 37B | 14.8T | H800: pre-training 2,664K + context extension 119K + post-training 5K = **2,788K GPU-h**; 180K GPU-h per trillion tokens; 2,048 H800 | Derived: 2.788M × 0.7 × 1.2 = **2,342 MWh** (Epoch-style 3,566) | Derived: at ~0.55 kg/kWh (China grid, assumed) ≈ **1,290 t** (1,960 t Epoch-style) | n/a | China | **Explicitly excludes** "prior research and ablation experiments" | GPU-h disclosed |
| DeepSeek-R1 (Nature, Sep 2025) | 671B / 37B | V3 base + RL | R1-Zero: 512 H800 × 198 h = 101,376; R1: 512 × 80 h = 40,960; SFT data ≈5K → **≈147K H800-h** (derived); priced at $294K (= 147K × $2) | Derived: 0.147M × 0.7 × 1.2 ≈ **124 MWh** | ≈68 t (derived, 0.55) | n/a | China | RL/post-training only, on top of V3. A100s used in "preparatory stages" (not quantified) | Hours/cost disclosed; rest derived |
| Kimi K2 (Jul 2025) | 1.04T / 32B | 15.5T | H800 cluster; **no GPU-h** | Derived compute: 6 × 32e9 × 15.5e12 = 2.98e24 FLOP. At an assumed 40% MFU on 989 TFLOP/s ≈ 2.1M H800-h → ≈1,760 MWh (highly uncertain) | — | — | China | — | Not disclosed |
| Qwen3 / Qwen family | e.g. 235B / 22B | 36T | Not disclosed | Compute 6 × 22e9 × 36e12 ≈ 4.8e24 FLOP (derived) | — | — | — | — | Not disclosed |
| Mistral Large 2 (LCA, 22 Jul 2025) | 123B | n/a | n/a | n/a | **20.4 ktCO2e for training + 18 months of use to Jan 2025**; 281,000 m³ water; 660 kg Sb eq. Includes embodied GPU impacts ("significant portion") | n/a | France (mainly) | Training + inference bundled; no published split | Disclosed (LCA with Carbone 4 and ADEME; peer review by Resilio and Hubblo) |
| BLOOM 176B (Nov 2022, JMLR 2023) | 176B dense | 366B | A100 on Jean Zay (France), ~1.08M GPU-h | <500 MWh (Bashir et al. cite "under 500 MWh") | **24.7 t dynamic only; 50.5 t** incl. idle, infrastructure and embodied | n/a | France, 57 gCO2e/kWh | Final run = 37% of total BigScience project emissions | Disclosed |
| OLMo / OLMo 2 series (ICLR 2025) | 20M–13B, plus OLMoE | up to 5.6T | H100; Jupiter (TX) and Augusta (IA); dev 680K GPU-h | Final runs: OLMo 2 7B 157 MWh, OLMo 2 13B 230 MWh, OLMoE 54 MWh; **all final 913 MWh**; dev 459 MWh | OLMo 2 7B 52 t, 13B 101 t; **final total 312 t; dev 159 t; embodied 22 t; ≥493 t overall** | n/a | 0.332 (TX) / 0.351 (IA) kg/kWh; PUE 1.2 / 1.12 | Full development + final + embodied | Disclosed |
| Olmo 3 7B/32B Instruct + Think (May 2026) | 7B, 32B dense | 6T pretrain + mid-training + long context | H100 (Jupiter, TX) + MI250X (Frontier) for synthetic data | 32B pretraining 1,423 MWh; 7B pretraining 304 MWh; **final runs 1,947 MWh; total development ≈12,300 MWh** | 32B pretraining 472 t; **final 646.5 t; total ≈4,251 t** (incl. 675 t data generation; embodied 172 t) | n/a | 0.332 kg/kWh, PUE 1.2, non-GPU overhead ×1.74 | **Everything**: experiments, failed runs, synthetic data generation, SFT/DPO/RL | Disclosed |
| Apertus 8B/70B (Sep 2025); Apertus 1.5 (Oct 2026) | 8B, 70B dense | 15T (1.0) | GH200 on CSCS Alps; ~9M GPU-h allocated; 70B production run >6M GPU-h | ≈**5 GWh** for 1.0 pretraining (GPU-h × 560 W assumed, 660 W cap); 1.5 continued pretraining ≈1.1 GWh over ~2M GPU-h | Not given; Alps runs on "carbon-free hydropower", lake-water cooling | n/a | Switzerland (Lugano) | Pretraining | Energy estimated by developer |
| Falcon 180B (Sep/Nov 2023) | 180B | 3.5T | 4,096 A100-40GB on AWS; ~7M GPU-h (HF blog); 43,500 PF-days (paper) | Derived: 7M × 0.4 × 1.2 = **3,360 MWh** | — | — | AWS (region not stated) | Pretraining | Hours from blog; rest derived |
| Phi-4 (Dec 2024) | 14B dense | 9.8T | 1,920 H100 × 21 days = **967,680 H100-h** (derived) | Derived: 0.968M × 0.7 × 1.2 = **813 MWh** | — | — | Azure | Training period Oct–Nov 2024 | Cluster × days disclosed |
| Nemotron-4 340B (Jun 2024) | 340B dense | 9T (8T + 1T) | 768 DGX H100 = 6,144 H100; ~41% MFU | Derived: 6 × 340e9 × 9e12 = 1.84e25 FLOP ÷ (0.41 × 989e12) ≈ **12.6M H100-h → ≈10,600 MWh** | — | — | NVIDIA | — | Hardware disclosed; rest derived |
| IBM Granite 3.0 8B (Oct 2024) | 8B | 12T (10T + 2T) | H100 on Blue Vela | Not on card | Not on card; "100% renewable energy" | — | US | — | Not disclosed. Granite Code (May 2024) gave ≈455 tCO2eq at a 0.423 kg/kWh US average |
| GPT-3 175B (Patterson 2021) | 175B | 300B | V100 | 1,287 MWh | 552 t (Patterson) / 502 t (as cited by Luccioni & Bashir) | — | 429 gCO2e/kWh | Final run | Third-party/Google estimate |

### Cited Findings
- Llama 4: "Model pre-training utilized a cumulative of 7.38M GPU hours of computation on H100-80GB (TDP of 700W)". Scout used 5.0M GPU-h for 1,354 t and Maverick 2.38M for 645 t, a total of 1,999 t location-based and 0 market-based. Scout ~40T tokens, Maverick ~22T. Power is "peak power capacity per GPU device… adjusted for power usage efficiency". — [Llama 4 Scout model card](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E)
- Llama 3.1 used 1.46M / 7.0M / 30.84M H100-h (8B/70B/405B), a total of 39.3M. Emissions were 420 / 2,040 / 8,930 t, a total of 11,390 t location-based and 0 market-based. The card defines training time as "the total GPU time required for training each model". — [Llama 3.1 405B card](https://huggingface.co/meta-llama/Llama-3.1-405B)
- Llama 3.3 70B's card lists 7.0M GPU-h and 2,040 t, while its headline repeats the 39.3M GPU-h / 11,390 t family total. — [Llama 3.3 card](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- Llama 3 used 7.7M H100-h (1.3M for 8B, 6.4M for 70B). "Estimated total emissions were 2290 tCO2eq, 100% of which were offset". — [Llama 3 8B card](https://huggingface.co/meta-llama/Meta-Llama-3-8B)
- Llama 2 used 3,311,616 A100-h at 400 W for a total of 539 tCO2eq (31.22 / 62.44 / 291.42 for 7B/13B/70B), "100% of which were offset". — [Llama 2 7B card](https://huggingface.co/meta-llama/Llama-2-7b)
- gpt-oss: "The training run for gpt-oss-120b required 2.1 million H100-hours to complete"; gpt-oss-20b needed "almost 10x fewer". 120b is 116.8B total / 5.1B active and 20b is 20.9B / 3.6B. Post-trained "using similar CoT RL techniques as OpenAI o3", with no RL compute given. — [gpt-oss model card (arXiv 2508.10925)](https://arxiv.org/html/2508.10925)
- Gemma 3 lists TPUv4p, v5p and v5e, and tokens of 14T / 12T / 4T / 2T for 27B / 12B / 4B / 1B. It gives no carbon figure. — [Gemma 3 27B card](https://huggingface.co/google/gemma-3-27b-it)
- Gemma 1 reports ≈131 tCO2eq for pretraining, from hourly TPU energy × hourly per-cell DC carbon data, and calls Google DCs carbon-neutral. — [Gemma report arXiv 2403.08295](https://arxiv.org/html/2403.08295)
- DeepSeek-V3 used 2,664K (pre-training) + 119K (context extension) + 5K (post-training) = 2,788K H800-h, or 180K GPU-h per trillion tokens on 2,048 H800s. It "include[s] only the official training… excluding the costs associated with prior research and ablation experiments". — [DeepSeek-V3 report](https://arxiv.org/html/2412.19437v2)
- DeepSeek-R1 (Nature, Sep 2025): about $294,000 of RL training on 512 H800s, with R1-Zero running ~198 h and R1 ~80 h, plus ~5,000 GPU-h for SFT data. The paper also acknowledged A100s used in preparatory stages. — [The Register](https://www.theregister.com/2025/09/19/deepseek_cost_train/); [Nature SI PDF](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-09422-z/MediaObjects/41586_2025_9422_MOESM1_ESM.pdf). 36Kr reports 648 GPUs instead of 512 for R1-Zero — [36Kr](https://eu.36kr.com/en/p/3471856369702276) (conflict, likely a reporting error).
- Kimi K2 is 1.04T total / 32B active, trained on 15.5T tokens on an H800 cluster. No GPU-h are published. — [Kimi K2 report](https://arxiv.org/html/2507.20534v2); [InfoQ](https://www.infoq.com/news/2025/11/kimi-k2-open-source-moe-ai)
- Mistral Large 2 LCA (22 Jul 2025): 20.4 ktCO2e, 281,000 m³ water and 660 kg Sb eq for training plus 18 months of use to January 2025. Marginal inference is 1.14 gCO2e per 400-token Le Chat response. GPU embodied impacts are a "significant portion". Carbone 4 and ADEME ran the study; Resilio and Hubblo peer-reviewed it. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- BLOOM: 24.7 tCO2eq for dynamic power only, 50.5 t for all processes. — [Luccioni, Viguier & Ligozat, JMLR 2023](https://jmlr.org/papers/v24/23-0069.html). The grid was 57 gCO2e/kWh (France). Dynamic GPU power was only 54.5% of system energy: idle added 32% and shared infrastructure 13.5%. — [Bashir et al. 2026 (Amazon Science)](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- OLMo/OLMo 2 final runs: OLMo 2 7B 157 MWh / 52 t; OLMo 2 13B 230 MWh / 101 t; OLMoE 54 MWh / 18 t; OLMo 7B on LUMI 149 MWh / 0 t (hydro). Total final 913 MWh / 312 t; development 680K GPU-h / 459 MWh / 159 t; embodied 22 t; overall ≥493 t and 2,769 kL water. Grid 0.332 kg/kWh (Austin Energy), PUE 1.2; Iowa 0.351, PUE 1.12. — [Morrison et al., ICLR 2025](https://arxiv.org/html/2503.05804v1)
- Olmo 3 (Morrison, Smith & Strubell, May 2026): 32B pretraining (6T) 1,050,287 GPU-h, 1,422,705 kWh, 472 t; 7B pretraining 234,475 GPU-h, 303,950 kWh, 101 t. All final runs total 1,485,329 GPU-h, 1,947 MWh and 646.5 t. Total development is 8,335,040 H100-h, of which 82.2% is development. Synthetic data generation used ≈4.87M MI250X GPU-h and emitted 675 t. Totals are ≈12.3 GWh, ≈4,251 tCO2eq and ≈15,887 kL water; embodied is 172 t. — [arXiv 2605.01158](https://arxiv.org/html/2605.01158)
- Apertus: the Apertus 1.0 pretraining is estimated at ≈5 GWh, computed as GPU-h × 560 W per GH200 under a 660 W cap. Apertus 1.5 continued pretraining is ≈1.1 GWh over ~2M GPU-h. Alps runs on carbon-free hydropower. No tCO2e is published. — [Apertus 1.5 report](https://arxiv.org/pdf/2610.15542); [Apertus 1.0 (alphaxiv)](https://www.alphaxiv.org/abs/2509.14233v1)
- Falcon 180B: 3.5T tokens on 4,096 A100-40GB (AWS), 43,500 PF-days — [Falcon paper](https://arxiv.org/html/2311.16867v2); ~7,000,000 GPU-h — [HF blog](https://huggingface.co/blog/falcon-180b)
- Phi-4: "1920 H100-80G", "21 days", "9.8T tokens", trained October–November 2024, no energy statement. — [Phi-4 card](https://huggingface.co/microsoft/phi-4)
- Nemotron-4 340B: 768 DGX H100 nodes (6,144 GPUs), ~41% MFU, 8T + 1T tokens, no energy figures. — [Nemotron-4 340B report](https://arxiv.org/pdf/2406.11704)
- Granite 3.0: trained on Blue Vela (H100), "100% renewable energy", 10T + 2T tokens, no MWh or tCO2e on the card. — [Granite 3.0 8B card](https://huggingface.co/ibm-granite/granite-3.0-8b-base). Granite Code reported ≈455 tCO2eq using a 0.423 kg/kWh US average. — [Granite Code paper](https://arxiv.org/pdf/2405.04324)
- EU AI Act: Annex XI technical documentation must include "known or estimated energy consumption", which may be based on computational resources if unknown. This goes to the AI Office and downstream providers, **not** the public. The mandatory public summary covers training data, not energy. Enforcement starts 2 August 2026, and models placed on the market before 2 August 2025 have until 2 August 2027. — [EC GPAI obligations](https://digital-strategy.ec.europa.eu/en/factpages/general-purpose-ai-obligations-under-ai-act); [Bundesnetzagentur](https://www.bundesnetzagentur.de/EN/Areas/Digitalisation/AI/12_EnergyEfficiency/start.html); [CoP transparency chapter](https://www.artificialintelligenceact.eu/ai-act-explorer/cop-transparency)
- Hugging Carbon (May/Jul 2026) estimates that training the popular HF models (>5,000 downloads) emitted ≈6.0×10⁴ t in total. It uses tiered imputation and notes uneven disclosure. Code and data are on GitHub (insait-institute/HuggingCarbon). — [arXiv 2605.01549](https://arxiv.org/abs/2605.01549)

### Inferences
- Implied Meta factors (derived): Llama 3.1 is 11,390 t ÷ 39.3M GPU-h = **0.290 kgCO2e per H100-h**; Llama 4 is 1,999 ÷ 7.38M = 0.271; Llama 3 is 0.297; Llama 2 is 539 ÷ 3.31M = 0.163 per A100-h. Dividing by 0.7 kW gives ≈0.41 kg/kWh. Meta's method is therefore roughly TDP × hours × a US-average grid factor, with the PUE adjustment folded into "power". It is a TDP-based estimate, not metered.
- For an estimator, the most defensible per-model numerators are the Llama cards (location-based), Olmo 3 (full development) and BLOOM. gpt-oss and DeepSeek V3 are good derived candidates because the developer supplies accelerator-hours.
- Mistral's 20.4 kt cannot be used directly as a training numerator because it bundles 18 months of inference. An upper bound on training alone is 20.4 kt.

### Gaps
- Gemma 2's tCO2e figure: the report reportedly uses the Gemma 1 method, but I could not verify the number. Gemma 3 has no figure.
- Qwen (all versions), Kimi K2/K2.5, Nemotron (4 and the later Nemotron/Llama-Nemotron cards) and Granite 3.x/4: no energy or GPU-h disclosure found.
- Llama 3.2 and Llama 4 Behemoth: no figures found. Behemoth was a teacher for Scout and Maverick, so their numerators are understated.
- Whether gpt-oss's 2.1M H100-h includes RL post-training is not stated.
- I did not obtain BLOOM's exact MWh or GPU-h from the primary paper; "<500 MWh" comes from Bashir et al.
- No primary-source Annex XI energy disclosures are public. They go to regulators only.

## Q2. Full development vs final run, and post-training/RL vs pretraining

### Takeaway
Full development costs a multiple of the final run, and the multiple varies widely: about 1.5× for OLMo/OLMo 2, about 2.7× for BLOOM, about 6.6× for Olmo 3 (emissions, including synthetic data) and about 25× for a novel architecture (Moshi). RL post-training for reasoning models is still a small share of pretraining for open models: about 5% for DeepSeek R1 vs V3 and about 7% for Olmo 3 32B Think. It is rising fast at the frontier, where Epoch says post-training compute can grow about 10× every 4 months.

### Cited Findings
- OLMo/OLMo 2: development was 459 MWh and 159 t versus final runs of 913 MWh and 312 t. Development is "∼50% of that of training", so the final run is ≈66% of operational total. — [Morrison et al. 2025](https://arxiv.org/html/2503.05804v1)
- Olmo 3: development (experiments, failed runs, ablations) is 82.2% of total compute (6.85M of 8.34M GPU-h) and 80.9% of GPU energy excluding data generation. Development shares by stage: pretraining 68.5%, mid-training/data mixing 97.5%, SFT 92.9%, DPO 97.1%, RL 91–93%. The authors compare this with ~50% in prior pretraining-focused pipelines. — [arXiv 2605.01158](https://arxiv.org/html/2605.01158)
- Olmo 3 reasoning: 32B Think post-training used 98,464 DC kWh versus 5,659 for 32B Instruct (17×). The RLVR generator is 87% of Think-specific post-training energy, with rollouts averaging over 10,000 tokens (up to 32,768). RL is ≈1.4M GPU-h, or 17% of total compute excluding data generation. — [arXiv 2605.01158](https://arxiv.org/html/2605.01158)
- Final run as a share of total project emissions: BLOOM 37%, OLMo ~50%, Moshi 4%. The "R&D multiplier" is 2–3× for well-understood architectures and up to 25× for novel ones. Embodied carbon adds 20–30%, or ~14.5% in independent LCAs. Grid intensity alone produces up to 7.5× variation (BLOOM at 57 g gave 25 t; GPT-3 at 429 g gave 502 t). The paper recommends per-output-token or per-I/O-token as the functional unit for LLMs. — [Bashir et al. 2026, "Amortizing AI Training Carbon Footprint"](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- DeepSeek: V3 post-training was 5K GPU-h out of 2,788K, and V3 excludes research and ablations. — [DeepSeek-V3](https://arxiv.org/html/2412.19437v2). R1's RL was ≈$294K (≈147K GPU-h at $2). — [The Register](https://www.theregister.com/2025/09/19/deepseek_cost_train/)
- Epoch (26 Sep 2025): "until recently" most LLMs used ~100× more pre-training than post-training compute. GPT-4.5 cost roughly $200M in pre-training and $2M in post-training. Post-training compute can be scaled ~10× every 4 months. GPT-4.5 "very likely used more training compute than GPT-5". OpenAI's R&D compute spend was ~$5B in 2024 and ~$9B in 2025 (projections). — [Epoch](https://epoch.ai/gradient-updates/why-gpt5-used-less-training-compute-than-gpt45-but-gpt6-probably-wont)
- o3 used ~10× the compute of o1, which Epoch attributes mostly to RL. — [Epoch, "How far can reasoning models scale"](https://epoch.ai/gradient-updates/how-far-can-reasoning-models-scale). xAI's Grok 4 launch chart implied RL compute comparable to pretraining. That rests on a forum report and is unverified. — [EA Forum](https://forum.effectivealtruism.org/posts/TysuCdgwDnQjH3LyY)

### Inferences
- Derived ratios. Olmo 3 total/final: 12.3 GWh ÷ 1.947 GWh = **6.3× energy**; 4,251 ÷ 646.5 t = **6.6× emissions**; 13.2M ÷ 1.485M = **8.9× GPU-h** including MI250X data generation. BLOOM: 1 ÷ 0.37 = 2.7×. OLMo 2: (913 + 459) ÷ 913 = 1.5× (operational).
- RL/pretraining (derived): R1 is 0.147M ÷ 2.788M = **5.3%** of V3. Olmo 3 32B Think post-training is 98,464 ÷ 1,422,705 kWh = **6.9%** of 32B pretraining energy.
- Suggested estimator defaults (my inference): show the disclosed final-run number. Offer a development multiplier with low 1.5×, central 3× and high 7×. Embodied adds +15–30% (or 0.013 kgCO2e per H100-h, per AI2). Llama, DeepSeek and gpt-oss figures that exclude experiments should be labelled "final run, lower bound".
- Meta's cards do not say whether experiments or post-training are included. The wording ("pre-training utilized" for Llama 4) suggests pretraining only.

### Gaps
- No frontier lab has published an RL:pretraining compute ratio. Grok 4 and o3 figures are inferred.
- Meta, Google and OpenAI give no data on development overhead.

## Q3. Estimates for closed frontier models

### Takeaway
Only third-party estimates exist, and they carry roughly order-of-magnitude uncertainty. Grok 4 (Epoch): about 310 GWh and 140–154 ktCO2e on gas turbines. GPT-4 (Morand et al.): about 32.8 GWh and 15 ktCO2e including embodied. There are no credible public numbers for GPT-5, Claude or Gemini 2.x/3.

### Cited Findings
- Grok 4 (Epoch, 12 Sep 2025): 246M H100-h. Energy is 310 GWh, assuming 700 W, ×2.03 non-GPU, PUE 1.2 and 3/4 average draw. Emissions are ≈150 kt (140 kt in the table, 154 kt in the text) at 0.49 kgCO2e/kWh for natural gas, since Colossus ran mainly on mobile gas turbines. Water is ≈750M L and cost ≈$490M. Epoch says "significant uncertainty" because it relies on vague xAI statements. — [Epoch Grok 4](https://epoch.ai/data-insights/grok-4-training-resources)
- Frontier training runs currently draw ~100–150 MW each and are projected to reach 1–2 GW by 2028. — [Epoch AI energy topic](https://epoch.ai/publications/ai-energy)
- GPT-4 (Morand, Névéol & Ligozat, v2 17 Sep 2026, based on the Epoch database): usage 27.4 GWh / 10.2 kt, infrastructure 5.4 GWh / 2.0 kt, embodied 3.3 kt, **total 32.8 GWh, 15 ktCO2e**. Embodied is 20% of carbon and ~100% of metal depletion. The authors call this consistent with reference estimates of 12–15 kt. Training impacts grew exponentially from 2013 to 2025. Embodied is typically ~1/3 of GWP and higher on low-carbon grids. — [arXiv 2510.09022](https://arxiv.org/pdf/2510.09022). The same paper's method overestimates BLOOM at 220 t versus 50–80 t because of location assumptions.
- GPT-4: ~57M A100-h and 2.1–3.0e25 FLOP, from leaks via the Epoch database. Another paper cites 7,200 MWh and 3,088 t, and Towards Data Science gives 51.8–62.3 GWh, a ~7× spread. — search summary of [arXiv 2510.09022](https://arxiv.org/pdf/2510.09022) and [TDS](https://towardsdatascience.com/the-carbon-footprint-of-gpt-4-d6c676eb21ae) (secondary; the leaks are unverified)
- GPT-3: 1,287 MWh and 552 tCO2e. — [Patterson et al. 2021](https://arxiv.org/pdf/2104.10350). Cited as 502 t by Bashir et al. 2026 (conflict).
- No model-level training emissions are published by OpenAI, Anthropic or Google for current frontier models. Anthropic reports company-wide via Watershed, and training allocation is "a work in progress". — [Fortune, 12 Aug 2026](https://fortune.com/2026/08/12/ai-giants-are-quiet-on-climate-in-sign-of-post-esg-wall-street/)

### Inferences
- Derived check on GPT-4. 57M A100-h × 0.4 kW × 1.2 = 27.4 GWh, which matches Morand's usage row. At a US average of ~0.39 kg/kWh that is ≈10.7 kt.
- Frontier final runs are therefore in the range of tens to hundreds of GWh and 10–150 ktCO2e location-based. That is 1–2 orders of magnitude above Llama 3.1 405B (8.9 kt) and DeepSeek V3 (~1.3 kt derived).

### Gaps
- There is no Epoch or other credible energy estimate for GPT-5, Claude 3.x/4.x or Gemini 2.5/3 that I could verify. Epoch's view that GPT-5 used less training compute than GPT-4.5 is qualitative.

## Q4. Embodied hardware emissions of training clusters

### Takeaway
Few sources report embodied emissions. AI2 gives about 0.013 kgCO2e per H100 GPU-hour, based on 463 kg per GPU over 4 years. Embodied emissions are roughly 3–30% of training totals depending on the grid. The share is highest on low-carbon grids such as France and Switzerland.

### Cited Findings
- AI2: ≈463 kgCO2e per GPU (3,700 kg per 8-GPU node) amortised over 4 years gives 0.013 kgCO2e per GPU-h. That is ≈22 t for 1.65M GPU-h (OLMo 2). — [Morrison et al. 2025](https://arxiv.org/html/2503.05804v1). For Olmo 3 it is ≈172 t, or 4% of 4,251 t. — [arXiv 2605.01158](https://arxiv.org/html/2605.01158)
- GPT-4 embodied is 3.3 of 15 kt (20%), and across the Epoch-database models it is typically ~1/3 of GWP. — [Morand et al.](https://arxiv.org/pdf/2510.09022)
- Embodied adds 20–30% (or ~14.5% in independent LCAs). — [Bashir et al. 2026](https://cdn.amazon.science/54/00/0f33941a4b97ad1c8cb1c2ef6c58/scipub-approval152129-49069538-amortizing-ai-training-carbon-footprint-challenges-limitations-and-a-path-forward.pdf)
- Mistral says embodied GPU impacts are a "significant portion" but gives no split. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai)
- BLOOM's 50.5 t total versus 24.7 t dynamic: the difference is idle power, infrastructure and embodied emissions. — [Luccioni et al.](https://jmlr.org/papers/v24/23-0069.html)

### Inferences
- Applying AI2's 0.013 kg per GPU-h (derived): Llama 3.1 is 39.3M × 0.013 ≈ 511 t embodied (+4.5% on 11,390 t location-based, but 100% of the market-based figure). DeepSeek V3 is 2.788M × 0.013 ≈ 36 t. Under market-based accounting, embodied becomes the dominant training term.

### Gaps
- No lab other than AI2 and Mistral publishes training-cluster embodied emissions. The per-GPU embodied factors (H100 and newer) rely on secondary LCAs.
