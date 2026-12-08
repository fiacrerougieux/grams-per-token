# Performance vs. CO2e Pareto Frontier (SWE-bench Verified, $0 Study)

*Generated `2026-12-07` from public MIT-licensed SWE-bench Verified (`mini-SWE-agent` bash-only) evaluation logs (`N = 500` deterministic stratified instances shared across all 15 models; API spend: `$0.00`).*

![SWE-bench Verified Performance vs Carbon Pareto Frontier](pareto_swe_bench.svg)

## Headline findings

1. **Carbon per solved task varies by `22.5x` across open-weight coding models** on the exact same hardware (`H200`, `US-MIDA-PJM` `415.0 g/kWh` lifecycle, PUE `1.2`): from **`9.25 gCO2e/solved`** (MiniMax M2.5 (high), `76%` sample / `75.8%` full-500) up to **`208.19 gCO2e/solved`** (Devstral 2 (123B), `54%` sample / `53.8%` full-500).
2. **Within the frontier open-weight cohort (`>= 70%` full-500 Verified), model choice alone creates a `8.1x` carbon gap:** MiniMax M2.5 (high) (`75.8%` full-500) emits **`9.25 g/solved`** versus **`74.56 g/solved`** for DeepSeek V3.2 (high) (`70.0%` full-500), with Kimi K2.5 (`12.27 g/solved`) and GLM 5 (`23.94 g/solved`) in between. Active parameter count (`10B` vs `37-40B`), prompt-cache hit rate, and reasoning-token verbosity drive the spread.
3. **The cheapest model is *not* the lowest-carbon model:** `DeepSeek V3.2 Reasoner` is the cheapest option in the entire 15-model suite (`\$0.047/solved`, sitting on the Cost Pareto frontier), yet emits **`10.4x` more CO2e per solved task** than `MiniMax M2.5 (high)` on standardized H200 (`96.0` vs `9.3 g/solved`, and **`26x` more** on actual logged providers) because it generates `52.1k` output tokens (`43.4k` reasoning) on a `671B/37B` model.
4. **Single-model Carbon Pareto frontier (`gCO2e/solved`, standardized H200):** `MiniMax M2.5` dominates all 9 other open models under literal logged telemetry. Under inferred prefix caching for APIs that omit `cached_tokens` (Mistral Devstral), the frontier widens to `MiniMax M2.5, Devstral 24B`.
5. **Grid siting (`7.2x`, US-PJM `415.0` vs Finland `57.5 g/kWh`) stacks multiplicatively with model choice:** running `MiniMax M2.5` on a clean European grid drops carbon to **`1.28 g/solved`**.
6. **Oracle 2-stage cascade upper bound (and verifier sensitivity):** Under an *oracle* hidden-test escalation gate (upper bound only), `MiniMax M2.5 -> GLM 5` reaches **`81%`** (`+8 pp` vs Stage 2 alone) at `15.61 g/solved` (`-34.8%` vs Stage 2). However, under a realistic imperfect verifier (`TPR=0.80, FPR=0.20`, excluding verifier inference energy), `MiniMax M2.5 -> GLM 5` drops to `78.3%` at `17.7 g/solved` — roughly matching `MiniMax M2.5` alone (`75.8%`) at ~2x its carbon. Deployable cascades therefore require a near-oracle verifier.

## 1. Open-weight Performance vs. Carbon table (turn-by-turn replay)

Every API turn in each trajectory is replayed individually through `token_carbon.estimate_it_energy()` at its true `(uncached_prompt, cached_prompt, output)` context length so quadratic attention, KV-cache decode scaling, and real prompt-cache hit rates are captured accurately. Closed models are excluded from CO2e estimation because their parameter counts and serving hardware are undisclosed.

| Model | Arch (Tot/Act) | Tier | Res% [95% CI] | p vs M2.5 | Mean Turns | Cache Hit% | Out+Reas (k) | Std H200 PJM g/solved [boot CI] | Clean FI g/solved | Actual Prov. (g/kWh) | Actual g/solved | Pareto (boot%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| MiniMax M2.5 (high) | 230B/10B MoE | T1 | **75.8%** [72.0–79.4] | ref | 60.4 | 94.7% | 11.6k (4.2k) | **9.25** [8.3–10.4] | 1.28 | Minimax (415) | 7.43 | **FRONTIER** (100%) |
| GLM 5 (high) | 744B/40B MoE | T2 | **72.8%** [68.8–76.6] | 0.086 | 76.0 | 87.6% | 13.9k (4.7k) | **23.94** [21.6–26.4] | 3.32 | Novita (415) | 34.67 | dominated (3%) |
| Kimi K2.5 (high) | 1000B/32B MoE | T2 | **70.8%** [66.8–74.8] | 0.001 | 49.4 | 90.7% | 9.4k (3.6k) | **12.27** [10.9–13.9] | 1.70 | Moonshot AI (497) | 12.49 | dominated (0%) |
| DeepSeek V3.2 (high) | 671B/37B MoE | T1 | **70.0%** [65.8–73.8] | <0.001 | 87.4 | 67.8% | 26.9k (15.9k) | **74.56** [68.0–82.1] | 10.33 | AtlasCloud (277) | 44.87 | dominated (0%) |
| Kimi K2 Thinking | 1000B/32B MoE | T2 | **63.4%** [59.0–67.6] | <0.001 | 46.8 | omitted* | 14.9k (0.0k) | **35.75** [31.0–41.4] | 4.95 | Moonshot AI (497) | 36.39 | dominated (0%) |
| MiniMax M2 | 230B/10B MoE | T1 | **61.0%** [56.6–65.4] | <0.001 | 74.1 | 0.0% | 37.1k (26.7k) | **60.08** [47.5–75.8] | 8.32 | Novita (415) | 36.90 | dominated (0%) |
| DeepSeek V3.2 Reasoner | 671B/37B MoE | T1 | **60.0%** [55.8–64.0] | <0.001 | 46.4 | 96.5% | 52.1k (43.4k) | **95.98** [87.0–106.7] | 13.30 | DeepSeek (525) | 193.73 | dominated (0%) |
| Devstral Small 2 (24B) | 24B dense | T4 | **56.4%** [52.0–60.8] | <0.001 | 86.9 | omitted* | 16.2k (0.0k) | **67.10** [54.0–83.7] | 9.30 | Mistral (277) | 50.72 | dominated (0%) |
| GLM 4.6 (T=1) | 355B/32B MoE | T3 | **55.4%** [51.0–59.8] | <0.001 | 49.3 | 83.5% | 8.7k (0.0k) | **13.53** [11.4–16.4] | 1.87 | Z.AI (497) | 13.77 | dominated (0%) |
| Devstral 2 (123B) | 123B dense | T4 | **53.8%** [49.6–58.2] | <0.001 | 75.1 | omitted* | 16.1k (0.0k) | **208.19** [174.4–247.8] | 28.85 | Mistral (277) | 157.35 | dominated (0%) |

\* **Missing cache-telemetry sensitivity:** Three runs (`Devstral Small 2 (24B)`, `Devstral 2 (123B)`, and `Kimi K2 Thinking`) omitted `cached_tokens` in API usage logs, so the main table conservatively assumes `0%` prefix caching. Under standard multi-turn prefix caching (`min(prev_ctx, cur_prompt)`), their standardized US-PJM footprints fall sharply: **`Devstral Small 2 (24B)` drops from `67.10` to `9.23 g/solved`** (joining `MiniMax M2.5` on the lower-accuracy end of the Pareto frontier), **`Devstral 2 (123B)` drops from `208.19` to `29.30 g/solved`**, and **`Kimi K2 Thinking` drops from `35.75` to `17.29 g/solved`**. Similarly, `MiniMax M2` logged `0.0%` cache hits (`60.08 g/solved`) vs `MiniMax M2.5`'s `94.7%` (`9.25 g/solved`) on the same `230B/10B` architecture — note that this coincides with a harness upgrade from `mini-SWE-agent v1.17.0` to `v2.0.0`, illustrating how strongly prompt-cache behaviour, harness design, and reasoning brevity govern agent carbon.

## 2. Carbon Pareto vs. Cost Pareto (including closed frontier anchors)

Does picking the cheapest model give you the lowest-carbon model, and how do open-weight models compare to closed frontier models on the exact same `mini-SWE-agent` harness?

| Model | Type | Sample Res% (500-inst) | Mean Turns | Cache Hit% | Out+Reas (k tok) | Mean Cost/task | Cost/solved | Cost Pareto (all) | Std H200 PJM g/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Claude 4.5 Opus (high) | Closed | **77%** (76.8%) | 32.9 | 95.0% | 9.6k (2.4k) | \$0.754 | \$0.982 | **FRONTIER** | *undisclosed* |
| MiniMax M2.5 (high) | Open | **76%** (75.8%) | 60.4 | 94.7% | 11.6k (4.2k) | \$0.073 | \$0.097 | **FRONTIER** | 9.25 g |
| Gemini 3 Flash (high) | Closed | **76%** (75.8%) | 56.1 | 72.4% | 20.1k (15.1k) | \$0.356 | \$0.470 | dominated | *undisclosed* |
| GLM 5 (high) | Open | **73%** (72.8%) | 76.0 | 87.6% | 13.9k (4.7k) | \$0.534 | \$0.734 | dominated | 23.94 g |
| GPT 5.2 (high) | Closed | **73%** (72.8%) | 35.0 | 83.0% | 13.4k (9.7k) | \$0.474 | \$0.650 | dominated | *undisclosed* |
| Claude 4.5 Sonnet (high) | Closed | **71%** (71.4%) | 48.3 | 96.6% | 14.7k (3.0k) | \$0.658 | \$0.921 | dominated | *undisclosed* |
| Kimi K2.5 (high) | Open | **71%** (70.8%) | 49.4 | 90.7% | 9.4k (3.6k) | \$0.147 | \$0.207 | dominated | 12.27 g |
| DeepSeek V3.2 (high) | Open | **70%** (70.0%) | 87.4 | 67.8% | 26.9k (15.9k) | \$0.448 | \$0.640 | dominated | 74.56 g |
| Kimi K2 Thinking | Open | **63%** (63.4%) | 46.8 | omitted* | 14.9k (0.0k) | \$0.438 | \$0.691 | dominated | 35.75 g |
| MiniMax M2 | Open | **61%** (61.0%) | 74.1 | 0.0% | 37.1k (26.7k) | \$0.428 | \$0.702 | dominated | 60.08 g |
| DeepSeek V3.2 Reasoner | Open | **60%** (60.0%) | 46.4 | 96.5% | 52.1k (43.4k) | \$0.028 | \$0.047 | **FRONTIER** | 95.98 g |
| Devstral Small 2 (24B) | Open | **56%** (56.4%) | 86.9 | omitted* | 16.2k (0.0k) | \$0.238† | \$0.422† | dominated | 67.10 g |
| GPT 5 mini | Closed | **56%** (56.2%) | 20.1 | 45.6% | 4.2k (1.7k) | \$0.047 | \$0.084 | dominated | *undisclosed* |
| GLM 4.6 (T=1) | Open | **55%** (55.4%) | 49.3 | 83.5% | 8.7k (0.0k) | \$0.097 | \$0.174 | dominated | 13.53 g |
| Devstral 2 (123B) | Open | **54%** (53.8%) | 75.1 | omitted* | 16.1k (0.0k) | \$0.676† | \$1.256† | dominated | 208.19 g |

† *Mistral API runs logged `cost: null` in SWE-bench; proxy uses published Dec-2025 Mistral API rates (\$0.10/\$0.30 per 1M for Devstral Small 24B, \$0.40/\$2.00 for Devstral 123B).*

- **Open-weight Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas.`
- **All-model Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas., Claude 4.5 Opus`
- **Open-weight Carbon Pareto frontier (`gCO2e/task`, actual logged providers):** `MiniMax M2.5`

## 3. Oracle 2-stage escalation upper bounds & noisy-verifier sensitivity (same 500 instances)

Because every model was evaluated on the **exact same 500 SWE-bench Verified repositories**, we can compute the **oracle upper bound** of 2-stage escalation (escalating on SWE-bench's hidden `FAIL_TO_PASS` `resolved` flag, which a real agent does not observe) alongside an **imperfect-verifier sensitivity check** (`TPR = 0.80` accepting passing patches, `FPR = 0.20` falsely accepting failing patches, before charging verifier inference energy). Values use standardized H200 US-PJM.

| Cascade (Stage 1 -> Stage 2) | Oracle Esc% | Oracle Res% | Oracle g/solved | Delta g/solved vs S2 | Noisy Verifier Res% (TPR 0.8 / FPR 0.2) | Noisy Verifier g/solved | Oracle Cost/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MiniMax M2.5 -> GLM 5 | 24% | **81%** | **15.61 g** | -34.8% | 78.3% | 17.72 g | \$0.312 |
| Devstral 24B -> MiniMax M2.5 | 44% | **80%** | **52.01 g** | +462.0% | 74.7% | 55.74 g | \$0.349 |
| MiniMax M2.5 -> DeepSeek V3.2 | 24% | **80%** | **28.01 g** | -62.4% | 77.0% | 34.60 g | \$0.255 |
| DS-V3.2 Reas. -> MiniMax M2.5 | 40% | **80%** | **77.29 g** | +735.2% | 74.9% | 81.89 g | \$0.087 |
| MiniMax M2.5 -> Kimi K2.5 | 24% | **79%** | **12.50 g** | +1.8% | 76.7% | 13.64 g | \$0.155 |
| Kimi K2.5 -> MiniMax M2.5 | 29% | **79%** | **14.81 g** | +60.0% | 76.7% | 15.51 g | \$0.225 |
| GLM 4.6 -> MiniMax M2.5 | 45% | **78%** | **14.82 g** | +60.1% | 73.3% | 15.52 g | \$0.178 |
| Devstral 24B -> GLM 5 | 44% | **78%** | **60.53 g** | +152.9% | 72.6% | 64.64 g | \$0.685 |
| Devstral 24B -> DeepSeek V3.2 | 44% | **76%** | **87.29 g** | +17.1% | 70.6% | 92.26 g | \$0.630 |

## 4. Single-stream agent sensitivity (dedicated server vs. batched cloud API)

The main tables above model **shared, batched cloud API serving** (`serving_regime='single_node'`, `B = 64`), where each sequential agent turn shares GPU/host capacity with concurrent API users and local client/sandbox CPU energy is outside the provider boundary. By contrast, profiling of dedicated single-stream LLM agents on Blackwell hardware (Luo et al., `arXiv:2609.29707`) shows that GPU-only telemetry misses `41–45%` of total system energy across reasoning and agentic workloads (higher during subprocess tool-wait gaps), and sequential unbatched agent runs can consume up to `~63x` more system energy per output token than saturated batched serving.

Replaying the exact same `N = 500` SWE-bench trajectories under `serving_regime='agentic_single_stream'` (`B = 1` unbatched inference plus `1.50x` unamortized host CPU/DRAM and tool-wait idle uplift, band `1.21–2.14x` over batched `IT/GPU = 1.40`) raises standardized H200 US-PJM footprints by **`2.1x–11.2x`** depending on how weight-read vs. prefill/KV-dominated each model's trajectory is:

| Model | Arch (Tot/Act) | Batched API (`B=64`) g/solved | Single-Stream Agent (`B=1` + host/idle) g/solved [band] | Agentic / Batched | Single-Stream Pareto |
| :--- | :--- | :---: | :---: | :---: | :---: |
| MiniMax M2.5 (high) | 230B/10B MoE | 9.25 g | **54.6 g** [33.2–106.4] | 5.9x | **FRONTIER** |
| GLM 5 (high) | 744B/40B MoE | 23.94 g | **194.3 g** [130.1–414.9] | 8.1x | dominated |
| Kimi K2.5 (high) | 1000B/32B MoE | 12.27 g | **132.4 g** [84.4–265.0] | 10.8x | dominated |
| DeepSeek V3.2 (high) | 671B/37B MoE | 74.56 g | **521.5 g** [346.9–880.8] | 7.0x | dominated |
| Kimi K2 Thinking | 1000B/32B MoE | 35.75 g | **256.2 g** [163.3–513.1] | 7.2x | dominated |
| MiniMax M2 | 230B/10B MoE | 60.08 g | **249.3 g** [154.7–487.1] | 4.2x | dominated |
| DeepSeek V3.2 Reasoner | 671B/37B MoE | 95.98 g | **1070.6 g** [712.0–1808.2] | 11.2x | dominated |
| Devstral Small 2 (24B) | 24B dense | 67.10 g | **138.3 g** [82.4–242.1] | 2.1x | dominated |
| GLM 4.6 (T=1) | 355B/32B MoE | 13.53 g | **106.7 g** [59.7–196.4] | 7.9x | dominated |
| Devstral 2 (123B) | 123B dense | 208.19 g | **513.5 g** [294.5–889.9] | 2.5x | dominated |

- **Single-stream Carbon Pareto frontier (`gCO2e/solved`):** `MiniMax M2.5` (vs. batched cloud API frontier `MiniMax M2.5`).
- **Scope boundary reminder:** Even `agentic_single_stream` covers the inference server only (GPU + unamortized server CPU/DRAM + tool-wait idle); the separate client laptop or CI container running `pytest` / git sandboxes is excluded.

## 5. Methodological notes & caveats

- **Zero API spend, 100% public data:** All trajectories come from the MIT-licensed `SWE-bench/swe-bench.github.io` leaderboard and public `s3://swe-bench-submissions/bash-only/` bucket. The compact gzipped turn-level dataset is cached in [swebench_pareto_sample.json.gz](../data/swebench_pareto_sample.json.gz) so this report reproduces offline.
- **SWE-bench Verified contamination & test-suite caveats:** OpenAI discontinued reporting SWE-bench Verified in Feb 2026 after auditing specification/test flaws and training contamination, and UTBoost documented false passes concentrated in `django` and `sympy`. Memorised fixes use fewer turns and tokens, which can bias contaminated models favourably on both axes.
- **Paired bootstrap CIs & single-run variance:** Table 1 reports 95% paired task-bootstrap CIs (`2,000` resamples over `N = 500` shared tasks), probabilistic Pareto frontier membership (`boot%`), and exact two-sided McNemar p-values vs `MiniMax M2.5`. Each model has only one evaluation run, so agent run-to-run token variance is unmeasured. Only API inference energy is counted (container sandbox CPU, tool-wait idle time, and verifier energy are excluded).
- **Harness & cache-telemetry confounds:** `MiniMax M2` (`0.0%` cache) ran on `mini-SWE-agent v1.17.0` while `MiniMax M2.5` (`94.7%` cache) ran on `v2.0.0`, and three runs omitted `cached_tokens` altogether.
- **DeepSeek V3.2 sparse attention caveat:** DeepSeek V3.2 shares V3/R1's `671B/37B` parameter count but adds DeepSeek Sparse Attention (DSA), which reduces long-context attention FLOPs below the standard V3/R1 `L_star` curve used here; its true long-context prefill energy may be somewhat lower than reported.
- **Why closed models have no CO2e column:** Without published active/total parameter counts, serving hardware, or region disclosure, attributing gCO2e to Claude, GPT, or Gemini would rely on unverified rumours. Reporting their exact token usage and cost alongside `*undisclosed*` carbon highlights the disclosure gap directly.
- **Oracle cascade gate:** Section 3's oracle columns gate on SWE-bench's hidden `resolved` flag and represent a theoretical upper bound (and `Devstral 24B -> MiniMax M2.5` is a post-hoc union across pairs). As the `TPR 0.8 / FPR 0.2` columns show, a moderately noisy verifier erases the accuracy/carbon advantage over running `MiniMax M2.5` alone.
