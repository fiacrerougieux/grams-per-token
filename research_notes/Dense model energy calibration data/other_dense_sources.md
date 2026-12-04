# Measured inference energy for dense open-weight LLMs, excluding ML.ENERGY (as of 5 Dec 2026)

Convention: **[READ]** means the value was read directly from a source or file. **[DERIVED]** means I computed it, for example system W ÷ tokens/s. All derived arithmetic was done on the downloaded files, and the scripts are reproducible from the URLs given.

## 1. MLPerf Inference Power (v4.0, v4.1, v5.0, v5.1, v6.0): Llama-2-70B, Llama-3.1-8B, Llama-3.1-405B

### Takeaway
MLPerf is the strongest measured dense-model source. It records audited AC wall power for the whole node (8-GPU servers), Apache-2.0 licensed and machine-readable (`summary_results.json` in each results repo). Datacenter LLM power rows are few, though: NVIDIA MaxQ H100 (v4.0) and H200 (v4.1), Fujitsu 8×H100-NVL (v5.0), and Lenovo 8×B200 FP4 (v5.1). There are no MI300X power rows. **v6.0 (2026) has zero power submissions.** Derived node-level J per output token is about 0.06 J (Llama-3.1-8B, B200 FP4), 0.10–0.45 J (Llama-2-70B, by GPU and scenario), and 6–7.7 J (Llama-3.1-405B, B200 FP4). All are at very high batch (Offline/Server saturation).

### Cited Findings
**Data format and licence**
- Each round's GitHub repo (`mlcommons/inference_results_v5.0`, `_v5.1`, `_v6.0`) has a top-level `summary_results.json`. Fields include `Model`, `Scenario`, `Accelerator`, `a#` (accelerator count), `weight_data_types`, `Performance_Result` and `Performance_Units` ("Tokens/s"), `has_power`, `Power_Result` and `Power_Units` ("Watts"), plus `Accuracy` (which includes `TOKENS_PER_SAMPLE`). [READ] — [v5.1 summary_results.json](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json); [v5.0](https://raw.githubusercontent.com/mlcommons/inference_results_v5.0/main/summary_results.json)
- The repos carry an Apache License 2.0 `LICENSE.md`. [READ] — [v5.1 LICENSE.md](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/LICENSE.md)
- The v4.0 and v4.1 repos have no `summary_results.json` (404 for v4.1). Their power data sit in raw per-run files: `spl.txt` (1 Hz power-analyser log, total plus 3 channels) and `mlperf_log_detail.txt` (`power_begin` and `power_end` timestamps) under `closed/<submitter>/results/<system>/<model>/<scenario>/performance/run_1/`. [READ] — [v4.1 NVIDIA H200 MaxQ llama2-70b](https://github.com/mlcommons/inference_results_v4.1/tree/main/closed/NVIDIA/results/H200-SXM-141GBx8_TRT_MaxQ/llama2-70b-99)
- **v6.0 (2026): 520 summary rows, 0 with `has_power`=true.** v6.0 models include llama2-70b, llama3.1-8b, llama3.1-405b, deepseek-r1, gpt-oss-120b, qwen3-vl-235b, and others. [READ] — [v6.0 summary_results.json](https://raw.githubusercontent.com/mlcommons/inference_results_v6.0/main/summary_results.json)
- The v5.1 round received only two power submissions, Lenovo (datacenter) and GATEOverflow (edge). — [insideHPC v5.1](https://insidehpc.com/2025/09/mlcommons-releases-mlperf-inference-v5-1-benchmark-results)

**Datacenter LLM power rows: values read from summary JSON [READ], J/token = Power_Result ÷ Performance_Result [DERIVED]**

| Round / ID | System | Model | Prec. | Scenario | Tokens/s [READ] | System W [READ] | J/output-tok, node AC [DERIVED] | W per GPU incl. host share [DERIVED] |
|---|---|---|---|---|---|---|---|---|
| v5.0 / 5.0-0023 | Fujitsu PRIMERGY CDI 8×H100-NVL-94GB, TensorRT 10.8 | llama2-70b-99 | fp8 | Offline | 18,084.9 | 4,952.0 | **0.274** | 619 |
| v5.0 / 5.0-0023 | same | llama2-70b-99 | fp8 | Server | 16,848.6 | 4,994.3 | **0.296** | 624 |
| v5.0 / 5.0-0023 | same | llama2-70b-interactive-99 | fp8 | Server | 11,041.5 | 4,958.2 | **0.449** | 620 |
| v5.0 / 5.0-0023 | same | llama2-70b-interactive-99 | fp8 | Offline | 15,553.3 | 4,852.3 | 0.312 | 607 |
| v5.0 / 5.0-0023 | same | gptj-99 (6B dense) | fp8 | Offline / Server | 14,769.7 / 14,846.7 | 4,972.5 / 5,010.2 | 0.337 / 0.338 | ~622 |
| v5.0 / 5.0-0023 | same | mixtral-8x7b (MoE, for reference) | fp8 | Offline / Server | 37,713.6 / 37,934.5 | 4,970.0 / 5,076.3 | 0.132 / 0.134 | ~621 |
| v5.1 / 5.1-0061 | Lenovo ThinkSystem SR680a V3, 8×B200-SXM-180GB, TensorRT | llama2-70b-99 | fp4 | Offline | 102,909 | 10,401.0 | **0.101** | 1,300 |
| v5.1 / 5.1-0061 | same | llama2-70b-99 | fp4 | Server | 99,159.3 | 10,442.3 | **0.105** | 1,305 |
| v5.1 / 5.1-0062 | Lenovo ThinkSystem SR780a V3, 8×B200-SXM-180GB, TensorRT | llama3.1-8b | fp4 | Offline | 146,960 | 9,436.1 | **0.0642** | 1,180 |
| v5.1 / 5.1-0062 | same | llama3.1-8b | fp4 | Server | 128,689 | 9,011.1 | **0.0700** | 1,126 |
| v5.1 / 5.1-0062 | same | llama3.1-405b | fp4 | Offline | 1,637.11 | 9,891.8 | **6.04** | 1,236 |
| v5.1 / 5.1-0062 | same | llama3.1-405b | fp4 | Server | 1,249.04 | 9,566.2 | **7.66** | 1,196 |

Source for all rows: [v5.0 summary](https://raw.githubusercontent.com/mlcommons/inference_results_v5.0/main/summary_results.json), [v5.1 summary](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json).

- Accuracy fields give mean output tokens per sample. Llama-2-70B: 289.4 (Fujitsu v5.0), 273.3 (Lenovo v5.1). Llama-3.1-405B: 652.5 (Lenovo v5.1). [READ] — same summary files.

**NVIDIA MaxQ (power-capped) submissions, v4.0 and v4.1: derived from raw logs**
- v4.1 NVIDIA `H200-SXM-141GBx8_TRT_MaxQ`, llama2-70b-99. Offline: 25,262.1 tokens/s [READ]; Server: 23,113.14 completed tokens/s [READ]. Mean analyser power inside the `power_begin`–`power_end` window: 6,153 W Offline and 6,280 W Server [DERIVED]. That gives **0.244 J/tok (Offline)** and **0.272 J/tok (Server)** [DERIVED]. — [v4.1 NVIDIA H200 MaxQ results](https://github.com/mlcommons/inference_results_v4.1/tree/main/closed/NVIDIA/results/H200-SXM-141GBx8_TRT_MaxQ/llama2-70b-99)
- v4.0 NVIDIA `DGX-H100_H100-SXM-80GBx8_TRT_MaxQ`, llama2-70b-99.9 (the only llama variant in that MaxQ folder). Offline: 17,561.6 tokens/s [READ], window mean 5,888 W [DERIVED], **0.335 J/tok** [DERIVED]. Server: 15,487.46 tokens/s [READ], 5,909 W [DERIVED], **0.382 J/tok** [DERIVED]. — [v4.0 NVIDIA DGX-H100 MaxQ results](https://github.com/mlcommons/inference_results_v4.0/tree/main/closed/NVIDIA/results/DGX-H100_H100-SXM-80GBx8_TRT_MaxQ)
- Directory search found no other v4.0 or v4.1 closed llama2-70b submissions with `spl.txt` power logs. — [v4.1 repo](https://github.com/mlcommons/inference_results_v4.1)

**MI300X**
- AMD's v5.1 8×MI300X llama2-70b submissions (e.g. 5.1-0001, Interactive, 8,840.42 tokens/s, fp8, vLLM) have `has_power: false`. I found no MI300X, MI325X or MI355X power rows in v5.0, v5.1 or v6.0. [READ] — [v5.1 summary](https://raw.githubusercontent.com/mlcommons/inference_results_v5.1/main/summary_results.json)

### Inferences
- MLPerf power is AC wall power of the whole 8-GPU node (CPUs, fans, NICs; no facility PUE). It is therefore comparable to InferenceX's "IT" node basis, not its GPU-only basis. Per-GPU-equivalent draw is about 620 W for H100-NVL nodes and about 1.2–1.3 kW for B200 nodes (incl. host share). That fits a node-level basis.
- MLPerf "Tokens/s" for the LLM benchmarks is generated (output) tokens/s. The derived J/tok is therefore **node J per output token with prefill energy folded in**, the same convention as InferenceX's J/output-token. Input lengths differ by benchmark. Llama-2-70B uses OpenOrca with short prompts and about 270–290 output tokens; Llama-3.1-8B uses CNN/DailyMail summarisation; Llama-3.1-405B uses long-context inputs, which explains its 6–7.7 J/tok. Do not reuse these as 1k/1k or 8k/1k equivalents without adjusting for prefill.
- The operating point is throughput-saturated: Offline is maximum batch, and Server has a TTFT/TPOT SLO (Interactive has a tighter SLO). These are lower-bound, best-case J/tok, below what a 1k/1k mid-concurrency estimator point would give. The Llama-2-70B interactive vs. standard Server gap on the same hardware (0.449 vs 0.296 J/tok, +52%) shows the latency-SLO sensitivity.
- Hardware ratio check for the estimator: Llama-2-70B Server goes from H100-NVL FP8 at 0.296 J/tok to B200 FP4 at 0.105 J/tok, a ratio of about 0.36. That mixes a precision change (FP8 to FP4) with different submitters, so it is not a clean "B200 = 0.45×H100" test. H200 MaxQ FP8 at 0.272 vs DGX-H100 MaxQ at 0.382 (Server, same submitter) gives a ratio of about 0.71, close to the estimator's H200 multiplier of 0.67 (but v4.0 vs v4.1 software differ).
- MaxQ submissions are power-capped (efficiency-optimised) configurations, so they are not representative of default-TDP production serving.

### Gaps
- I did not verify mean input token counts for the MLPerf llama2-70b, llama3.1-8b and llama3.1-405b datasets from a primary source. The output-token means above are read from the accuracy fields.
- My v4.0/v4.1 window averages come from raw `spl.txt`. I did not cross-check them against the official MLCommons results-table "Power_Result" for those rounds (no summary JSON exists). Expect small differences.
- I did not inspect v4.0/v4.1 open-division or edge power rows.

## 2. TokenPowerBench (arXiv 2512.03024)

### Takeaway
The paper reports mostly ratios. It gives no readable absolute J/token for dense Llama-3 8B or 70B in text (those values are only in figures). The only absolute numbers cover Llama-3-405B and other very large models on 16×H100. It says it is open source, but the arXiv page gives no repo URL or licence.

### Cited Findings
- Hardware: an 8-node cluster with 4×H100 (94 GB) per node, 2× Xeon Gold 6426Y and 512 GB RAM per node. Engines: vLLM, TensorRT-LLM, DeepSpeed, Transformers (with Ray). Measurement: GPU (NVML/DCGM), CPU/DRAM (RAPL), node (IPMI/PDU). — [arXiv 2512.03024 HTML](https://arxiv.org/html/2512.03024)
- Absolute values in text: about 40 J/token (Standard Load) to over 60 J/token (High Throughput) for the best vs. worst parallelism split for 405B-class models on 16×H100. Llama-3-405B FP16 vs FP8 energy per batch falls from about 45 kJ to 32 kJ, with FP8 throughput of about 48–63 tok/s. — [arXiv 2512.03024](https://arxiv.org/html/2512.03024)
- Relative only: Llama 3 from 1B to 70B raises energy/token 7.3× (for 70× parameters); 2K to 10K input on 70B raises J/token about 3×; FP8 is about 30% lower J/token (405B); TensorRT-LLM and vLLM are 25–40% lower than Transformers. Batch sweep is 32–1024. — [arXiv 2512.03024](https://arxiv.org/html/2512.03024)
- The abstract says "we release TokenPowerBench as open source", but no URL or licence is on the abstract page. — [arXiv abs](https://arxiv.org/abs/2512.03024)

### Inferences
- The 7.3× (1B to 70B) scaling ratio is useful as a sanity check on the estimator's active-parameter scaling (sub-linear, about 0.47 power-law exponent: ln 7.3 / ln 70). The ~3× from 2K to 10K input can sanity-check the prefill term. Absolute values cannot be used without digitising figures.

### Gaps
- No absolute 8B or 70B J/token readable from text. Dataset and repo location are unknown.

## 3. Hugging Face AI Energy Score (v1 Feb 2025, v2 Dec 2025), LLM-Perf / optimum-benchmark

### Takeaway
AI Energy Score gives **measured GPU-only Wh per query on a single H100 at batch size 1**, machine-readable (CSV) and Apache-2.0 (Space licence). Batch-1 HF-Transformers numbers are far above production serving energy, especially for 70B multi-GPU. Output-token counts per query are not in the CSV, so J/token cannot be derived from the published data alone.

### Cited Findings
- Data file `data/energy/text_generation.csv` (columns: model, total_gpu_energy, energy_score, class, test date). The app multiplies `total_gpu_energy` by 1000 and labels it "GPU Energy (Wh) per 1k Queries", so the CSV value is **Wh per query**. The Space licence is apache-2.0. — [text_generation.csv](https://huggingface.co/spaces/AIEnergyScore/Leaderboard/resolve/main/data/energy/text_generation.csv); [app.py](https://huggingface.co/spaces/AIEnergyScore/Leaderboard/resolve/main/app.py)
- Dense-model values [READ], Wh/query, GPU-only:
  - Meta-Llama-3.1-8B: 0.017376 (Feb 25)
  - Meta-Llama-3-8B: 0.017333
  - Llama-2-7b: 0.016441
  - Llama-2-13b: 0.026102
  - Meta-Llama-3-70B: 1.719656
  - Llama-2-70b: 1.648505
  - Qwen2.5-72B-Instruct: 1.869553
  - Mistral-7B-v0.1: 0.01913
  - Ministral-8B-Instruct-2410: 0.020875
  - gemma-7b: 0.0189
  - gemma-2-2b-it: 0.018639
  - Yi-1.5-34B: 0.056079
  - phi-4 (14B): 0.028741
  - Dec 25 (v2) cohort:
    - gemma-3-27b-pt: 0.05041
    - gemma-3-4b-pt: 0.0343867
    - Mistral-Nemo-Instruct-2407 (12B): 0.02319
    - Qwen2.5-Coder-14B: 0.02712
    - EXAONE-4.0-32B: 0.05448
    - Apertus-8B: 0.02174
    - Apertus-70B-Instruct-2509: 0.69752
    - DeepSeek-R1-Distill-Llama-70B: 0.04953

  — [text_generation.csv](https://huggingface.co/spaces/AIEnergyScore/Leaderboard/resolve/main/data/energy/text_generation.csv)
- Methodology: NVIDIA H100 80GB; batch size 1; default PyTorch backend through Neuralwatt's `ai_energy_benchmarks`, with CodeCarbon/nvidia-smi; 1,000 queries sampled from WikiText, OSCAR and UltraChat (369,139 input tokens total, about 369 input tokens/query); 10 runs averaged; FP16 for text generation; **only GPU energy is scored**. CPU and RAM were "approximately 30% greater than GPU energy". Max output tokens are not stated on the page. — [AI Energy Score docs](https://huggingface.github.io/AIEnergyScore/)
- v2 (Dec 2025) added 39 models and a reasoning task. Reasoning models used on average about 30× more energy, driven by 300–800× more output tokens. Example: Phi-4-reasoning-plus used 9,462 Wh per 1k queries with reasoning on, vs about 18 Wh off. — [Fortune](https://fortune.com/2025/12/05/ai-reasoning-energy-problem-data-centers-30-times-more-power/); [reasoning.csv](https://huggingface.co/spaces/AIEnergyScore/Leaderboard/resolve/main/data/energy/reasoning.csv)
- Llama-3.1-8B 0.017376 Wh/query = **62.6 J/query** [DERIVED]. Llama-3-70B 1.7197 Wh = **6,191 J/query** [DERIVED].

### Inferences
- The roughly 100× gap between 8B and 70B is an artefact of batch-1 multi-GPU Transformers (70B sharded across GPUs with low utilisation). It must not be used for parameter scaling. The 70B values are not representative of vLLM/TGI serving. The odd DeepSeek-R1-Distill-Llama-70B value (0.0495 Wh) vs Llama-3-70B (1.72 Wh) in the same table shows a methodology or backend inconsistency across cohorts. Treat cross-cohort comparisons with caution.
- With about 369 input tokens per query and an unknown output cap, these give J/query, not J/token. They are useful only as a batch-1 upper bound.
- I did not re-verify the LLM-Perf leaderboard (optimum-benchmark energy). It appears superseded by AI Energy Score; see Gaps.

### Gaps
- Output-token counts per query (needed for J/token) are not published in the CSV. The v2 per-model setup (backend, vLLM vs Transformers) is not documented on the methodology page, which still describes the v1 setup.
- I did not check the status, licence or per-token energy columns of the LLM-Perf leaderboard (optimum-benchmark) within this budget.

## 4. InferenceX: dense models in the API?

### Takeaway
Yes, but without energy. The InferenceX API now lists **`Llama-3.3-70B-Instruct-FP8`** (category "deprecated", dbKey `llama70b`) and **`Qwen3.8-27B` / `Qwen3.8-27B-Eager`** (category "experimental", released 2026-08-05). The Llama 70B entry has 227 throughput points (single date, 2025-10-29) on 8 GPU/framework combos, but **0 points for any measured-energy metric**. The Qwen3.8-27B entries return 0 points for all metrics queried. InferenceX's TDP-based "GPU Provisioned J/output-token" is available for Llama 70B. It is modelled (TDP × time), not measured.

### Cited Findings
- `GET /api/v1/views/inference?model=Llama-3.3-70B` returns "Unknown model". The allowed list includes `Llama-3.3-70B-Instruct-FP8`, `Qwen3.8-27B`, `Qwen3.8-27B-Eager`, and the MoE families. [READ] — [InferenceX API](https://inferencex.semianalysis.com/api/v1/views/inference)
- `/api/v1/views/options`: Llama-3.3-70B-Instruct-FP8 has `category: deprecated`, `releaseDate 2024-12-06`, deprecated scenarios 1k/1k and 1k/8k. Qwen3.8-27B and Qwen3.8-27B-Eager have `category: experimental`, `releaseDate 2026-08-05`. Metric keys include `y_measuredJPerOutputToken`, `y_itModeledJPerOutputToken` ("All in Measured IT J per Output Token, no PUE"), `y_gpuProvisionedJPerOutputToken` ("GPU Level Provisioned J per Output Token (TDP)"), and `y_measuredAvgPower`. [READ] — [InferenceX options](https://inferencex.semianalysis.com/api/v1/views/options)
- Llama-3.3-70B-Instruct-FP8, `metric=y_tpPerGpu`, 1k-1k and 8k-1k, allPoints=true: count 227. Hardware: b200_trt, b200_vllm, mi355x_vllm, h200_trt, h200_vllm, mi325x_vllm, h100_vllm, mi300x_vllm. All points dated 2025-10-29. `y_measuredJPerOutputToken` and `itModeledJPerOutputToken` return count 0. [READ] — [InferenceX API](https://inferencex.semianalysis.com/api/v1/views/inference?model=Llama-3.3-70B-Instruct-FP8&scenario=1k-1k&metric=y_tpPerGpu&optimal=false&best=false&allPoints=true)
- TDP-provisioned GPU J/output-token, FP8, best point per concurrency [READ from API, TDP-modelled, **not measured**]:
  - **1k/1k:**
    - H100 vLLM (TP2): c16 1.79, c32 1.07, c64 0.66
    - H200 TRT (TP1): c16 1.06, c32 0.60, c64 0.38, c128 0.26
    - B200 TRT (TP1): c16 1.05, c32 0.59, c64 0.36, c128 0.245
    - MI300X vLLM: c32 0.82, c64 0.61
  - **8k/1k:**
    - H100 vLLM: c16 3.23, c32 2.67, c64 2.46 (TP4)
    - H200 TRT: c16 1.86, c32 1.37, c64 1.24
    - B200 TRT: c16 1.68, c32 1.22, c64 0.98

  — [InferenceX API](https://inferencex.semianalysis.com/api/v1/views/inference?model=Llama-3.3-70B-Instruct-FP8&scenario=1k-1k&metric=y_gpuProvisionedJPerOutputToken&optimal=false&best=false&allPoints=true)

### Inferences
- The Llama 70B rows predate InferenceX's power-measurement rollout, so they carry throughput only. Because the model is marked "deprecated", new measured-power runs are unlikely. Qwen3.8-27B (dense, experimental) is the most likely future dense measured row, but it is empty as of 5 Dec 2026.
- Calibration route: InferenceX measured-W ÷ TDP ratios from MoE rows on the same GPU, framework and concurrency can be applied to these Llama-70B TDP-provisioned values. That yields a "semi-measured" dense anchor with the same scenario definitions (1k/1k, 8k/1k) as the estimator. The TDP values are upper bounds for GPU-only energy.

### Gaps
- I did not query `y_measuredAvgPower`, other dates, or `unofficialrun` variants exhaustively. A `unofficialrun=true` query returned "Expected up to 8 positive safe numeric run IDs". No public statement from SemiAnalysis about dense-model plans was found.

## 5. Academic papers and vendor disclosures (2024–2026)

### Takeaway
Few papers report readable absolute J/token for dense Llama 8B or 70B at realistic batch. Most put absolute values in figures only. The usable text values are per-request Wh from Delavande/Pierrard/Luccioni (Jan 2026, H100, TGI) and implied per-token values from an analytical paper. Mistral's LCA gives gCO₂e, not energy.

### Cited Findings
- **Delavande, Pierrard, Luccioni, "Understanding Efficiency: Quantization, Batching, and Serving Strategies in LLM Energy Use", arXiv 2601.22362 (29 Jan 2026).** Setup: H100 SXM 80GB; Llama-3.1-8B-Instruct (also 70B on 4×H100 under TGI, bf16); prompts 200–4,000 tokens (mean about 1,200); outputs about 10–300 tokens; GPU energy (NVML/CodeCarbon), "GPU consumption only".
  - Per-request values [READ]:
    - Transformers sequential, 8B: 1.2×10⁻¹ Wh/request
    - TGI burst, 8B: 9.6×10⁻³ Wh/request
    - TGI with 500 ms arrival spacing, 8B: 1.1×10⁻³ Wh/request
    - TGI, 70B (4×H100): 2.4×10⁻² Wh/request
  - Per-token values are only in figures.
  - Data: scripts open-source; anonymised HF repo (huggingface.co/Anon152425).

  — [arXiv 2601.22362](https://arxiv.org/html/2601.22362)
- **Fernandez, Na, Tiwari, Bisk, Luccioni, Strubell, "Energy Considerations of LLM Inference and Efficiency Optimizations", arXiv 2504.17674 (Apr 2025).** Setup: Llama-3.1-8B (Base and Instruct), bf16, A6000, A6000 Ada and A100-80GB PCIe, batch 1–1024, PyTorch and vLLM, GPU energy via CodeCarbon/NVML. Absolute energy appears in figures only. Relative results: TP=2 on 8B at batch 1 gives +29.3% energy; TP=4 gives +55.2%; speculative decoding at batch 128 gives +25.65%. — [arXiv 2504.17674](https://arxiv.org/html/2504.17674v1)
- **Chen et al., "The 1/W Law…", arXiv 2603.17280 (Mar 2026, v2 Apr 2026).** Analytical, with "no new hardware experiments"; H100 calibrated to published measurements, B200/H200 projected (±20%). H100 tok/W: 17.6 at 4K context (256 in flight) and 1.5 at 64K. Qwen3-235B-A22B at 8K is about 37.8 tok/W, "5.1× Llama-3.1-70B". — [arXiv 2603.17280](https://arxiv.org/abs/2603.17280)
  - Implied Llama-3.1-70B H100 at 8K: about 7.4 tok/W, about **0.135 J/token** [DERIVED; basis likely per-GPU, not stated]. This is a model output, not a measurement.
- **Mistral Large 2 LCA (Jul 2025, with Carbone 4 and ADEME, peer-reviewed by Resilio and Hubblo).** A 400-token response is about 1.14 gCO₂e and 45 mL water. Lifecycle total is 20.4 ktCO₂e as of Jan 2025. Energy (Wh or J) per token is not disclosed. — [Mistral](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai); [The Register](https://www.theregister.com/2025/07/24/mistral_environmental_report_ai_cost/)
- **NVIDIA (vendor).** Reports Llama-3.1-8B MLPerf v5.1 throughput (more than 18,000 tokens/s per GPU, Offline) but no energy. — [NVIDIA blog](https://developer.nvidia.com/blog/nvidia-blackwell-ultra-sets-new-inference-records-in-mlperf-debut)

### Inferences
- Delavande et al. 70B TGI at 2.4×10⁻² Wh/request = 86 J/request [DERIVED]. At about 1,200 input and about 10–300 output tokens per request, this suggests roughly 0.3–1+ J per output token, GPU-only, on H100 under continuous batching. That is the same order as the InferenceX TDP-provisioned H100 70B values at c16–c64 and the estimator's fallback. It is too loosely specified (output length distribution unknown) to calibrate tightly.
- Mistral's 1.14 gCO₂e/400 tokens is a lifecycle-allocated figure (embodied plus training share plus France-grid inference). It cannot be inverted to energy without the grid factor and allocation method.

### Gaps
- I did not retrieve or verify "From Words to Watts" (Samsi et al., 2023, LLaMA-65B on V100/A100; pre-2024), Wilkins et al. (offline energy-optimal serving), or any AMD vendor energy-per-token disclosure. No AMD MI300X measured J/token for dense Llama was found in MLPerf or elsewhere.
- No B200 measured dense data exists outside MLPerf v5.1 (FP4, node-level, saturated).
