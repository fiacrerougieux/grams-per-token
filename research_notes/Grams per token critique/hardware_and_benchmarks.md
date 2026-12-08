# Hardware and measured-benchmark inputs in grams-per-token: critique

Scope: SemiAnalysis InferenceX sweeps, MLPerf Inference Power v5.0/v5.1 floors, H100-relative GPU multipliers, the FP4-emulation penalty, the non-GPU accelerator proxy, provider fleet mixes, and embodied emissions. Each section separates "Repo says" (with file:line) from "Evidence says". Checked 2026-12-07.

Repo files read: `data/inferencex_power.json`, `data/mlperf_power.json`, `data/provider_hardware.json`, `scripts/refresh_inferencex.py`, `scripts/refresh_mlperf.py`, `token_carbon.py`, `test_calibration.py`, `reports/Inference carbon data gaps.md`, `reports/Accuracy deep research.md`. I also re-downloaded the MLPerf v5.0 and v5.1 `summary_results.json` files to check the repo's rows.

---

## Q1. Are InferenceX numbers suitable as energy ground truth? Measured or TDP-based? Single-GPU sweeps or real serving?

### Takeaway
InferenceX is the best open per-token energy source for current MoE models, but it is not ground truth. The "measured" basis is accelerator telemetry only (GPU chips). The repo's IT-basis rows ("both") come from InferenceX's beta power *model*, not from wall power. The dense Llama-3.3-70B rows are TDP-provisioned estimates. The p50 values are medians over whatever concurrency points SemiAnalysis chose to sweep, not a production operating point. AMD and NVIDIA supply the hardware, and NVIDIA cites the results in its marketing.

### Cited Findings
- **Repo says:** `data/inferencex_power.json` `_meta` describes "empirical energy per output token (J/out-tok, excl. PUE)" across 1k/1k and 8k/1k, as "p10/p25/p50/p75/p90 across concurrency and framework configs". Where only `gpu_measured` exists, the GPU value is multiplied by 1.40 (band 1.30–1.50) (`token_carbon.py:67-68`, `_row_it_j` around `token_carbon.py:555-575`).
- **Repo says:** the GPU-only J/tok is computed as `measuredGpuWatts / outputTputPerGpu` (`scripts/refresh_inferencex.py:180-183`). The IT value is InferenceX's `itModeledJPerOutputToken` field (`scripts/refresh_inferencex.py:182`).
- **Repo says:** the Llama-3.3-70B rows use the `y_gpuProvisionedJPerOutputToken` metric (`scripts/refresh_inferencex.py:126`) and are labelled `basis: "gpu_tdp_provisioned"`. A hard-coded `measured_to_tdp` of [0.70, 0.80, 0.95] is attached (`scripts/refresh_inferencex.py:284`). All 16 dense rows are dated 2025-10-29, and the test bridge multiplies them by 0.80 × 1.40 (`test_calibration.py:295`).
- **Repo data (derived):** 66 of the 80 InferenceX rows are GPU-only (`gpu_measured`) or TDP-provisioned. Only the 14 "both" rows are on an IT basis, all at 8k/1k. Their IT/GPU ratios span 1.29–1.51 (H200 DeepSeek-R1 1.507, MI325X 1.292, B200 1.357–1.397).
- **Evidence:** the InferenceX glossary defines two bases that "are not interchangeable". **All-in provisioned** divides "a facility power budget, including power delivery and cooling overhead" by measured token rates. **Measured** comes from "accelerator telemetry during the run" and describes "the chips alone". Measured values are withheld when telemetry is invalid or its scope is ambiguous. — [InferenceX glossary: Energy per token](https://inferencex.semianalysis.com/glossary/energy-per-token)
- **Evidence:** the tokens-per-megawatt metric uses all-in provisioned utility power, which the glossary calls a capacity model, distinct from measured telemetry. — [InferenceX glossary: tokens per megawatt](https://inferencex.semianalysis.com/glossary/tokens-per-megawatt)
- **Evidence:** the InferenceX repo lists an "Open-source power model (beta) for estimating system power from measured GPU, CPU and memory telemetry". It says measured power is now collected by default on multi-node runs, "including NVL72 Grace CPU, per-host GPU and AMD EPYC CPU package power". — [SemiAnalysisAI/InferenceX GitHub](https://github.com/SemiAnalysisAI/InferenceX)
- **Evidence (vendor adjacency):** the InferenceX README thanks AMD (Lisa Su, Anush Elangovan) for "providing the MI355X and CDNA3 GPUs" and NVIDIA (Jensen Huang, Ian Buck) for "access to a GB200 NVL72 rack (through OCI) and B200 GPUs". It also thanks Crusoe, CoreWeave, Nebius, TensorWave, Oracle and TogetherAI for compute. — [InferenceX GitHub](https://github.com/SemiAnalysisAI/InferenceX)
- **Evidence:** NVIDIA's blog uses InferenceX for performance-per-watt claims, such as "up to 25x over Hopper" for GB300 NVL72 on DeepSeek. These claims rest on the provisioned basis. — [NVIDIA blog: performance per watt](https://blogs.nvidia.com/blog/performance-per-watt-ai-infrastructure-efficiency/); [SemiAnalysis InferenceX v2 article](https://newsletter.semianalysis.com/p/inferencex-v2-nvidia-blackwell-vs?open=false)
- **Evidence (operating point matters):** independent measurements show H100 decode power at about 50–60% of TDP and idle at about 20% of TDP. So TDP-based J/tok overstates chip energy, and fixed idle power matters at low load. — [arXiv 2604.10852](https://arxiv.org/html/2604.10852v1)

### Inferences
- **"IT-basis" is modelled, not measured.** The repo treats `itModeledJPerOutputToken` as whole-node IT energy, but it comes from the beta power model. The 1.40× IT/GPU factor is derived mostly from those same modelled rows. Only one external check uses audited wall power: MLPerf node AC versus ML.ENERGY GPU-only, giving 1.37×. That check mixes BF16 and FP4 runs (`reports/Model validation.md:82`). The 1.40× factor is therefore only weakly independent.
- **Dense 70B rows rest on several layers of assumptions.** They take TDP-provisioned throughput, scale it by an assumed 0.80 measured/TDP ratio, then by an assumed 1.40 IT ratio. The 0.80 figure has no source in the repo, and the measurements above (decode at 50–60% of TDP on H100) suggest it may be high.
- **Possible double count in the dense rows.** It is unclear whether `y_gpuProvisionedJPerOutputToken` is GPU TDP alone or "all-in provisioned" with cooling and delivery overhead, which the glossary defines. If it is all-in, the repo double-counts overhead by applying ×1.40 and then PUE. The metric needs a written definition from InferenceX before it is used.
- **The p50 depends on the sweep design.** Pooling all concurrency points into p10–p90 and reading p50 means the result depends on how many low- versus high-concurrency points SemiAnalysis ran. The repo's own report says the same (`reports/Inference carbon data gaps.md:21`). A production operating point, such as a target interactivity or a utilisation-weighted point, would be more defensible.
- **"Single-GPU" means single GPU family, not one GPU.** InferenceX results are normalised per GPU (`outputTputPerGpu`) from multi-GPU nodes, and from multi-node runs for NVL72. So the data does include multi-GPU serving. What it does not capture is real production traffic: bursty load, mixed context lengths, prefix-cache hit rates, and idle capacity.
- **Missing measured values are not neutral.** InferenceX withholds measured values when telemetry is invalid, so rows with only `gpu_measured` or with no data may be a biased subset.
- **NVL72 rows (`gb200` and `gb300`) are flattered on the GPU-only basis.** GPU-only telemetry excludes Grace CPUs and NVLink switch trays, which are a larger share of rack power than in HGX nodes. Yet the repo gives GB200 and GB300 a *lower* IT/GPU ratio, 1.35 (`data/provider_hardware.json:83,96`), than HGX at 1.40. In the repo data, the GB300 Qwen fp4 8k/1k GPU-only p50 is 0.52 J against 0.93 J for B300, a 0.56× ratio. I found no source supporting 1.35.

### Gaps
- I found no public InferenceX document that specifies the telemetry sampling rate, how power is integrated over time, or how the power model maps GPU, CPU and memory telemetry to node IT power. I also found no independent validation of the power model against wall meters.
- I could not confirm the definition of `y_gpuProvisionedJPerOutputToken`.
- I found no source for NVL72 rack IT power relative to GPU power, which would be needed to justify 1.35.

---

## Q2. What does MLPerf Power actually measure, and is a "floor" the right use? Which submissions exist in v5.0/v5.1?

### Takeaway
MLPerf Power measures audited AC wall power for the whole system under test, during the performance run only. Using it as a saturation lower bound is conceptually sound. But the evidence is very thin: two submitters, one system each. The repo's own predictions sit about an order of magnitude above the floor, so the floor test cannot fail in practice. The repo also skips the MLPerf rows that best match interactive serving, and its parser has a latent GB200 misclassification bug.

### Cited Findings
- **Repo says:** `data/mlperf_power.json` `_meta` describes "Audited AC wall power for whole 8-GPU nodes under throughput-saturated Offline/Server runs … lower-bound IT-basis sanity check". The test `test_mlperf_node_ac_floor` (`test_calibration.py:263-282`) requires the Tier-4 BF16 H100 prediction × hardware multiplier to be ≥ MLPerf Offline J/tok for models ≤100B.
- **Evidence:** "Power is measured at the system level ('at the wall')". The workflow "measures AC power consumed at the wall", "including all components that are sensitized by LoadGen" (host CPU, accelerators, memory, fans). "Power is evaluated only in the performance phase". The flow "does not apply to disaggregated systems", and one meter connects to one system under test. — [MLCommons power_measurement.adoc](https://raw.githubusercontent.com/mlcommons/inference_policies/master/power_measurement.adoc)
- **Evidence:** a SPEC PTDaemon-certified analyzer is required, and PTDaemon runs on a separate machine. — [MLCommons power docs](https://docs.mlcommons.org/inference/power); [MLPerf Power paper, arXiv 2410.12032](https://arxiv.org/html/2410.12032v2)
- **Evidence:** MLCommons received only two power submissions in v5.1: a data-centre submission from Lenovo and an edge submission from GATEOverflow. — [insideHPC on v5.1](https://insidehpc.com/2025/09/mlcommons-releases-mlperf-inference-v5-1-benchmark-results); [HPCwire](https://hpcwire.com/2025/09/10/mlperf-inference-v5-1-results-land-with-new-benchmarks-and-record-participation)
- **Evidence (my re-pull of `summary_results.json`):**
  - **v5.0:** the only data-centre LLM power system is Fujitsu PRIMERGY CDI (8× **H100-NVL-94GB**). It covers llama2-70b-99/99.9, llama2-70b-interactive-99/99.9, mixtral-8x7b and gptj.
  - **v5.1:** the only systems are Lenovo ThinkSystem SR680a V3 and SR780a V3 (8× B200-SXM-180GB). They cover llama2-70b, llama3.1-8b and llama3.1-405b.
  - Values (W / tok/s → J/tok):
    - v5.0 llama2-70b Offline: 4952 W / 18,085 → 0.274
    - v5.0 llama2-70b Server: 0.296
    - v5.0 **llama2-70b-interactive Server: 4958 W / 11,042 → 0.449**
    - v5.0 **mixtral-8x7b Offline/Server: 0.132 / 0.134**
    - v5.1 B200 llama2-70b Offline: 10,401 W / 102,909 → 0.101
    - v5.1 B200 llama3.1-8b Offline: 0.064
    - v5.1 B200 llama3.1-405b Offline / Server: 6.04 / 7.66

  — [inference_results_v5.0 summary_results.json](https://raw.githubusercontent.com/mlcommons/inference_results_v5.0/main/summary_results.json); [inference_results_v5.1 summary_results.json](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json)
- **Repo issue (parser bug):** `scripts/refresh_mlperf.py:33-36` checks `"b200" in a` before `"gb200" in a`. Because "gb200" contains "b200", any future GB200 power submission would be labelled `b200`. There are no GB200 power rows yet, so the bug is latent.
- **Repo issue (skipped models):** `MODEL_MAP` (`scripts/refresh_mlperf.py:23-28`) leaves out `llama2-70b-interactive` and `mixtral-8x7b`. The interactive Server row is the MLPerf scenario closest to chat latency targets, and its J/tok is 1.5× the plain Server row (0.449 vs 0.296). Mixtral is the only MoE with a power result.
- **Repo issue (duplicated rows):** the -99 and -99.9 accuracy targets come from the same run with identical watts and throughput. Each is stored as its own row, which inflates the `len(rows) >= 8` check (`test_calibration.py:268`).
- **Repo issue (hardware mapping):** the H100-NVL (PCIe-class, 94 GB) result is mapped to `gpu_family: "h100"`, the SXM 700 W baseline. The H100 NVL has a much lower power envelope, 350–400 W per NVIDIA's spec table. — [NVIDIA H100](https://www.nvidia.com/en-us/data-center/h100/)
- **Repo issue (model and workload mismatch):** Llama-2-70B is mapped to `meta-llama/llama-3.1-70b-instruct`. MLPerf llama2-70b uses the OpenOrca short-prompt workload, and the 405B benchmark uses long inputs. The test already excludes 405B for this reason (`test_calibration.py:271`).

### Inferences
- **Treating MLPerf as a lower bound is correct.** The system is saturated and heavily tuned (TensorRT-LLM, FP8/FP4, large batches), only the active window is measured, and there is no idle, PUE, networking or storage. Real fleets cannot do better per token on the same hardware.
- **The floor test is very weak.** Repo InferenceX B200 Llama-3.3-70B fp4 1k/1k has a TDP-provisioned GPU p50 of 1.65 J. After ×0.8×1.4 that is about 1.85 J IT, roughly 18× the MLPerf B200 node-AC value of 0.10 J. H100: 2.39 J × 1.12 ≈ 2.7 J against 0.27–0.30 J for H100-NVL, roughly 9×. A test that passes by 10–18× does not constrain the model.
- **The more useful MLPerf signals are the ratios.** They give a generational ratio from audited wall power: B200/H100-NVL ≈ 0.101/0.274 = 0.37 for Llama-2-70B Offline. But the comparison is confounded by FP4 versus FP8, a newer software stack, and NVL rather than SXM. The interactive/Server ratio of 1.5× is a measured latency-constraint penalty.
- **The data cannot validate cross-vendor multipliers.** With no MI3xx, H200, GB200 or B300 power rows, MLPerf Power gives no audited check on the AMD or NVL72 multipliers.

### Gaps
- I did not independently verify the repo's claim that MLPerf v6.0 has zero power rows (`scripts/refresh_mlperf.py:4`).
- The MLPerf power rules document I fetched does not state the per-scenario metric definitions. They appear to be average watts for Offline/Server, which matches `Power_Units: Watts` in the summary files.

---

## Q3. Are the GPU multipliers consistent with published per-token energy and perf/W? Is the FP4-emulation penalty evidence-based?

### Takeaway
The B200, B300 and MI355X bands match the repo's own InferenceX data and the ML.ENERGY B200 result (cited in the repo) reasonably well. The evidence for H200 is contradictory, and the dense H200 band looks too high. The AMD CDNA3 band leans on few points. The GB200 and GB300 bands rest on GPU-only NVL72 rows and NVIDIA-cited figures. The 1.30–1.90× FP4-on-Hopper penalty has no primary measurement behind it: it is a fitted residual (repo `reports/Dense model energy calibration data.md:89`), calibrated mainly on one model, gpt-oss.

### Cited Findings
- **Repo says** (`data/provider_hardware.json:37-133`), as MoE / dense mid values relative to H100 SXM:
  - H200 0.67 / 0.85
  - B200 0.45 / 0.62
  - B300 0.43 / 0.56
  - GB200 0.45 / 0.55
  - GB300 0.40 / 0.52
  - MI355X 0.60 / 0.72
  - MI300X and MI325X 1.20 / 1.15

  The FP4 penalty is [1.30, 1.60, 1.90] for `fp4_native: false` (`data/provider_hardware.json:6`; `token_carbon.py:55,461-466`).
- **Repo says:** the source table is `reports/Accuracy deep research.md:68-75`. H200 0.67 comes from "InferenceX MiniMax" and B200 0.45 from "InferenceX MiniMax/gpt-oss". The repo's own report states that "the 0.45 and 0.67 multipliers come mainly from one model, MiniMax-M2.5" (`reports/Inference carbon data gaps.md:21`).
- **Evidence (repo-cited, primary):** ML.ENERGY v3 finds B200 uses a median 35% less energy per token than H100 at each GPU's minimum-energy configuration (0.65×). B200 wins 63 of 72 comparisons, with a range from +53% to −82%. — [arXiv 2601.22076](https://arxiv.org/html/2601.22076v2)
- **Evidence (repo data, my derivation, same model, precision and scenario, GPU-only p50):**
  - **H200/H100**, MiniMax fp8: 0.71 at 8k/1k but **1.14 at 1k/1k**. The H200 is worse at 1k/1k.
  - **H200/H100**, Llama-3.3-70B fp8 (TDP basis): 0.64–0.68.
  - **B200/H100**, MiniMax fp8: 0.42 (8k/1k) and 0.37 (1k/1k).
  - **MI355X/B200** fp4 1k/1k: DeepSeek 1.45, Qwen 1.65, GLM 1.50, MiniMax 1.46, gpt-oss 2.04, Kimi **0.63**.
  - **MI300X** DeepSeek fp8 8k/1k IT p50: 14.76 J against 7.75 J on H200, which is 1.9× H200, or about 1.27× H100 using the 0.67 H200 multiplier.
  - **Interactivity differs between rows.** p50 tok/s/user: MI300X 34 vs H200 48.
- **Evidence (MLPerf audited):** B200 (v5.1) / H100-NVL (v5.0) Llama-2-70B Offline node AC is 0.37×. — [v5.0](https://raw.githubusercontent.com/mlcommons/inference_results_v5.0/main/summary_results.json), [v5.1](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json)
- **Evidence (FP4 on Hopper):** H100 does not support FP4 natively but runs gpt-oss fine; it "just doesn't enjoy all the data types' benefits". — [The Register](https://www.theregister.com/2025/08/10/openai_mxfp4/). Hopper (SM90) kernels dequantise packed MXFP4 weights to FP8 or BF16 before the matmul. — [Modular mxfp4_dequant docs](https://docs.modular.com/mojo/kernels/linalg/mxfp4_dequant). I found no published measurement of the energy or throughput penalty.
- **Repo says:** the FP4 penalty was added to "explain the residual H200 gpt-oss gap" (`reports/Dense model energy calibration data.md:89`). The repo's report also notes that the gpt-oss sweep runs unusually fast: 246 and 204 tok/s/user on B200 against 172 and 128 on H200 (`reports/Dense model energy calibration data.md:55`).

### Inferences
- **H200 dense band (0.80–0.95) looks too high.** The repo's own InferenceX Llama-70B data gives 0.64–0.68. Its cited MLPerf "0.85–0.90 dense" figure for H200 has no H200 *power* row behind it, since there is no H200 power submission in v5.0 or v5.1. So the 0.85 figure must be throughput-based or from elsewhere, and it is not an energy measurement.
- **The H200 MoE value of 0.67 hides a sign flip.** It is 0.71 at 8k/1k but 1.14 at 1k/1k for the same model. The band should be wider or depend on the scenario.
- **The FP4 penalty is a curve-fitting term, not a measured effect.** Mechanically, weight-only MXFP4 on Hopper still saves HBM bandwidth (fewer bytes read) and pays a dequantisation cost. For memory-bound decode, the net effect relative to FP8 could even be below 1.0×. A 1.6× mid penalty relative to the Hopper FP8 multiplier implies FP4 on Hopper costs 60% more than FP8 on Hopper. That claim needs a direct measurement, for example gpt-oss MXFP4 against an FP8 checkpoint on H100 at matched interactivity. The gpt-oss gap it was fitted to is confounded by the very different interactivity of the B200 and H200 sweeps.
- **The penalty can be applied twice.** It multiplies the hardware multiplier (`token_carbon.py:463-466`), while precision also enters through `QUANT_TO_BYTES` (4-bit = 0.53 bytes) in the parametric decode. Precision effects may be counted twice on Tier 2–4 paths. The repo itself flags this double-count risk (`reports/Accuracy deep research.md:37`).
- **Vendor perf/W claims are much larger than measured ratios.** NVIDIA's "25× over Hopper" for GB300 refers to the all-in provisioned basis at specific operating points. The repo's 0.40 GB300 MoE mid (2.5×) is far more conservative, which is appropriate.

### Gaps
- I found no independent per-token energy measurement for MI300X/MI325X/MI355X outside InferenceX, and no AMD MLPerf *power* submission in v5.0/v5.1.
- I found no H200 MLPerf power result.
- I found no published FP4-emulation energy penalty measurement.

---

## Q4. What is known about Groq, Cerebras and SambaNova energy per token? Is the 0.5–2.0× H100 proxy defensible?

### Takeaway
No audited, independent per-token energy measurement exists for Groq, Cerebras or SambaNova. Vendor claims (Groq "up to 10× more efficient"; a widely repeated "1–3 J/token versus 10–30 for GPUs") are unverified. The best academic study found that these chips draw high idle power and that their gains shrink at scale. The repo's own research estimates single-user figures of about 11 J/tok for Cerebras and 22 J/tok for SambaNova. That would be several times *above* a batched H100, which contradicts a band that tops out at 2.0×.

### Cited Findings
- **Repo says:** `NON_GPU_PROVIDERS` covers Groq, Cerebras, SambaNova and Tenstorrent (`token_carbon.py:247-252`). It maps them to the H100 curve with `mult_band (0.50, 1.00, 2.00)` and forces Tier 5 (`token_carbon.py:496-503,857`).
- **Repo says** (its own research): "Cerebras CS-3 23 kW / 2,100 tok/s ≈ 10.95 J/tok; SambaNova SN40L ~21.7 J/tok; Groq 70B requires 8 racks / ~150–200 kW and needs 50k–150k+ aggregate tok/s to hit vendor's 1–3 J/tok claim" (`reports/Accuracy deep research.md:61`).
- **Evidence:** arXiv 2604.10852 compared CS-3, Groq, SambaNova (SN-30) and H100. Findings:
  - **No headline J/token numbers.** The energy-per-token Pareto results are plots only, and the Llama-70B analysis is partly modelled from peak power.
  - **Cerebras:** idle about 80% of TDP. Reaches "energy-per-token parity with a 32-GPU H100 cluster at 34% duty cycle". Energy-latency optimal at low batch but drops off the Pareto frontier as batch grows.
  - **SambaNova:** decode about 75% of TDP, idle about 40% of TDP.
  - **H100:** decode 50–60% of TDP, idle about 20% of TDP.
  - **Groq:** on the decode Pareto frontier only under zero-communication assumptions; it loses that position when scale-out communication is included.

  — [arXiv 2604.10852](https://arxiv.org/html/2604.10852v1)
- **Evidence:** Groq's 2024 power paper claims LPUs are "up to 10X more energy efficient than GPUs" at an architectural level. Its support is memory access energy: about 6 pJ/bit for off-chip HBM against 0.3 pJ/bit for on-chip SRAM. That is not a per-token measurement. — [GroqThoughts PowerPaper 2024 (now 404)](https://groq.com/wp-content/uploads/2024/07/GroqThoughts_PowerPaper_2024.pdf), via search snippet
- **Evidence:** the "1–3 J/token (Groq) vs 10–30 J/token (GPU)" figure circulates in secondary sources and a preprint without a traceable primary study. — [HackerNoon](https://hackernoon.com/groqs-deterministic-architecture-is-rewriting-the-physics-of-ai-inference); [arXiv 2608.28048](https://arxiv.org/pdf/2608.28048)
- **Evidence:** Cerebras claims CS-3 draws about 27 kW and delivers about 3× the compute per watt of an 8-GPU DGX. This is a vendor blog. — [Cerebras blog](https://www.cerebras.ai/blog/cerebras-cs-3-vs-groq-lpu)

### Inferences
- **A symmetric 0.5–2.0× band around H100 is not supported.** These systems are latency-optimised: single-user speeds of 1,000–3,000 tok/s on chips with high fixed power (Cerebras idle about 80% of TDP). Energy per token depends heavily on aggregate utilisation. At low duty cycle they can be far worse than H100; the repo's own back-of-envelope figures put Cerebras and SambaNova at roughly 5–20× a batched H100 for 70B. At high aggregate load they may beat it.
- **The band should be asymmetric or much wider.** A more defensible choice is about 0.5–5× or wider, or a refusal to give a point estimate. The mid of 1.0× has no evidence behind it.
- **Treat the vendor figures as unverified.** The "1–3 J/tok" claim has no traceable primary source and should be treated as such.
- **Groq's status is uncertain.** Groq's 2024 papers now return 404, and search results mention NVIDIA acquiring Groq ([Silicon Analysts](https://siliconanalysts.com/analysis/nvidia-groq)). The future hardware behind the "Groq" endpoint is unclear. I did not verify the acquisition.

### Gaps
- I found no audited system-level (wall-power) J/token for any LPU, WSE-3 or RDU deployment. SambaNova SN40L power was not measured in the academic study, which used SN-30.

---

## Q5. Provider fleet mixes

### Takeaway
A few provider-and-model overrides are tied to concrete public evidence, all of it from vendor blogs. Most `provider_defaults` and the global 50/50 and 80/20 blends are judgement calls dated 2026-12-04. Several defaults cite only a company homepage.

### Cited Findings
- **Repo says:** the overrides are:
  - Together DeepSeek → GB200
  - Fireworks Kimi → B200
  - Fireworks Llama-405B → MI300X

  The sources are an NVIDIA blog and a Fireworks/AMD partner page (`data/provider_hardware.json` `provider_model_overrides`). The global fallback is 50/50 H200/B200 for MoE models of 100B+ parameters and 80/20 H100/B200 otherwise (`data/provider_hardware.json:187-192`). The repo's report calls the 50/50 blend a "judgement" between IFP's "34% Hopper / 66% Blackwell by power" and Air Street's "<5% Grace-Blackwell deployed by June 2026" (`reports/Accuracy deep research.md:56`).
- **Repo says:** the Chutes mix (50% H200, 15% B200, 35% H100) comes from a third-party dashboard count of 2,202 H200 and 673 B200 out of 4,360 GPUs (`reports/Accuracy deep research.md:56`). The JSON cites only `https://chutes.ai/` (`data/provider_hardware.json:182`).
- **Repo says:** the Amazon Bedrock, Azure and Google defaults model open-weight serving on NVIDIA H100/H200/B200. The Bedrock basis itself notes "custom Trainium silicon" (`data/provider_hardware.json`, "Amazon Bedrock" entry).

### Inferences
- **The Bedrock default is internally inconsistent.** Its basis text mentions Trainium, yet its GPU-only mix leaves Trainium out.
- **Weak sources should be labelled as judgement.** Defaults whose only source is a homepage (Novita, BaseTen, CoreWeave, Nvidia, Baidu, StreamLake) are effectively undocumented assumptions and should carry a "judgement" label in provenance.
- **The two macro estimates the global blend sits between are about 13× apart**: 66% Blackwell against under 5% Grace-Blackwell, although they measure different things. Because the multipliers differ by about 2× between Hopper and Blackwell, fleet uncertainty alone moves estimates by about ±40%. The hardware band should reflect that, not just the per-GPU band.

### Gaps
- I did not independently re-verify the provider fleet claims; another researcher covers provider hardware.

---

## Q6. Embodied carbon: per-GPU and per-server values, lifetime, and per-request apportionment

### Takeaway
The repo copies EcoLogits: 5,700 kg for a server without GPUs, 273 kg per H100, a 3-year lifetime, and allocation by ΔT/(B·L), which implicitly assumes 100% utilisation. NVIDIA's ISO 14067 product footprints give 1,312 kg for an 8-GPU HGX H100 baseboard (about 164 kg per GPU, including NVSwitch and thermals) and 2,274 kg for HGX B200 (about 284 kg per GPU). So 273 kg per H100 is high against NVIDIA's baseboard-level number but plausible once you add scope NVIDIA leaves out. The 3-year life is shorter than the 5–6 years hyperscalers use for depreciation, while the 100%-utilisation assumption errs the other way. The two errors partly cancel. Embodied is always computed for H100 hardware, even when the target is B200 or GB300.

### Cited Findings
- **Repo says:** `SERVER_EMBODIED_KG = 5700`, `GPU_EMBODIED_KG = 273` ("per H100"), and `LIFETIME_S = 3 years` (`token_carbon.py:77-79`). Embodied = ((gpus/8)·5700 + gpus·273) × gen_time_s / (batch × LIFETIME_S) (`token_carbon.py:753-754`). The GPU count comes from an H100 80 GB baseline (`token_carbon.py:722-724`). Embodied uses the H100 baseline runs, not the resolved hardware (`token_carbon.py:850-852`). The idle overhead factor of 1.00/1.11/1.25 applies only to operational energy (`token_carbon.py:752`).
- **Evidence (EcoLogits):** the server without GPUs is 5,700 kgCO2eq, from an AWS p5.48xlarge reference. The GPU is 273 kgCO2eq per H100 80 GB, citing Lees-Perasso et al. (2026). The lifetime is 3 years, citing Ostrouchov et al. (2020) and a Tom's Hardware article. Allocation is ΔT/(B·ΔL) with B = 64, and EcoLogits says "We do not account for infrastructure overheads or utilization factors." — [EcoLogits LLM inference methodology](https://ecologits.ai/latest/methodology/llm_inference/)
- **Evidence (NVIDIA HGX H100 PCF):** cradle-to-gate for one HGX H100 baseboard (8× H100 SXM, 640 GB HBM3) is **1,312 kg CO2e**. Memory contributes 546 kg (42%), ICs 332 kg (25%), thermal 230 kg (18%), and assembly 8.6%. It excludes use-phase and end-of-life. Typical power is 5,600 W. — [NVIDIA HGX H100 PCF Summary](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-H100-PCF-Summary.pdf)
- **Evidence (NVIDIA HGX B200 PCF):** cradle-to-gate is **2,274 kg CO2e** per baseboard, with HBM 49%, ICs 28% and thermal 12%. NVIDIA says embodied intensity falls from 0.66 to 0.50 gCO2e per exaflop (FP16, lifetime FLOPS), a 24% reduction. — [NVIDIA HGX B200 PCF Summary](https://images.nvidia.com/aem-dam/Solutions/documents/HGX-B200-PCF-Summary.pdf); [NVIDIA developer blog](https://developer.nvidia.com/blog/nvidia-hgx-b200-reduces-embodied-carbon-emissions-intensity)
- **Evidence (Google TPU LCA):** Schneider, Patterson et al. give a cradle-to-grave analysis of five TPU generations. Operational electricity is "70%+" of a TPU's lifetime emissions. For TPU v6e, embodied is 692 kgCO2e over a **6-year** life against 2,141 kg market-based operational, about 24% embodied. Compute carbon intensity improved 3× from TPU v4 to Trillium. — [arXiv 2502.01671](https://arxiv.org/abs/2502.01671); [Google Cloud blog](https://cloud.google.com/blog/topics/sustainability/tpus-improved-carbon-efficiency-of-ai-workloads-by-3x)
- **Evidence (depreciation lives):**
  - **Amazon** shortened the useful life of a subset of servers and networking from 6 to 5 years from 1 Jan 2025, citing faster AI technology change, after extending it from 5 to 6 years in 2024. — [Deep Quarry](https://deepquarry.substack.com/p/amazon-revises-server-lifespan-amid); [The Register](https://www.theregister.com/2025/02/07/amazon_q4_fy_2024/)
  - **Meta** raised its estimate to 5.5 years from FY2025. — [Accounting Today](https://www.accountingtoday.com/articles/metas-accounting-move-on-ai-servers-to-boost-profit)
  - **Microsoft** has used 6 years since 2022. **Alphabet** reportedly moved from 4 to 6 years in 2023 (secondary source). — [Global Data Center Hub](https://www.globaldatacenterhub.com/p/how-long-does-an-ai-chip-last-and); [SiliconANGLE](https://siliconangle.com/2025/11/resetting-gpu-depreciation/)
- **Evidence (other frameworks):** a 2026 arXiv paper uses about 200 kgCO2eq per H100 with a 5-year default lifetime. — [arXiv 2605.14624](https://arxiv.org/pdf/2605.14624). SCARIF models server embodied carbon from vendor reports with 4–5-year lifetimes. — [arXiv 2401.06270](https://www.arxiv.org/pdf/2401.06270)

### Inferences
- **Per-GPU values bracket the repo's 273 kg.** NVIDIA's baseboard-only figure is about 164 kg per H100. The repo's 273 kg plus 5,700/8 = 712 kg of server share gives about 985 kg per GPU slot, so the server share dominates. 5,700 kg for a p5-class host (2 CPUs, about 2 TB RAM, about 30 TB SSD) is plausible but unverified. The NVIDIA PCFs also exclude end-of-life, networking fabric and data-centre building, which lowers their totals.
- **Lifetime choice.** Moving from 3 to 5–6 years cuts embodied per token by 40–50%. Depreciation life is an accounting choice, not a physical one: some reports say GPU economic life under AI demand may be shorter, which is why Amazon reversed. A 4–6 year band, mid 5, would be easier to defend than a fixed 3.
- **Utilisation choice.** ΔT/(B·L) charges each request only for its own busy time, as if the server were always fully batched. Real inference fleets are not 100% busy. The repo's own idle factor (Google's 10% idle) is applied to operational energy but not to embodied. To be consistent, embodied should be divided by fleet utilisation, using the same 1/0.90 mid at minimum, or a 30–70% duty cycle if that is the better assumption.
- **The two errors partly offset.** A 3-year life overstates embodied by about 1.7–2×; 100% utilisation understates it by about 1.1–3×.
- **Embodied ignores the hardware actually used.** On B200, per-GPU embodied is about 1.7× higher (2,274 vs 1,312 kg per baseboard), but each GPU-second produces 2–3× more tokens. The run time `gen_time_s` and GPU count come from the H100 baseline, so embodied is roughly H100-equivalent per token. That is acceptable as a first order if documented, but not hardware-aware.
- **Embodied is small but not negligible.** At about 37.5 g per GPU-hour (985 kg / 26,280 h) against about 1 kWh per GPU-hour IT (700 W × 1.4) at 400 g/kWh = 400 g per GPU-hour, embodied is about 9% of operational at 100% utilisation and a moderately carbon-intense grid. On low-carbon grids (FR, SE, Quebec) embodied can dominate, which is consistent with Google's TPU LCA finding of a 24–30% embodied share.

### Gaps
- I did not find or verify the Lees-Perasso et al. (2026) source for 273 kg per H100, or the AWS p5 5,700 kg figure.
- I did not retrieve Gupta et al. "Chasing Carbon", Boavizta's GPU and server model, or the Mistral Large 2 LCA. The time budget was used on primary NVIDIA and Google sources.
- I found no published fleet-wide inference GPU utilisation figure from a hyperscaler to calibrate the embodied allocation.
- I found no NVIDIA product footprint for the GB200/GB300 NVL72 rack, B300 or AMD Instinct parts.
