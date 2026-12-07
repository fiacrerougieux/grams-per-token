# Performance vs. CO2e Pareto Frontier (SWE-bench Verified, $0 Study)

*Generated `2026-12-07` from public MIT-licensed SWE-bench Verified (`mini-SWE-agent` bash-only) evaluation logs (`N = 500` deterministic stratified instances shared across all 15 models; API spend: `$0.00`).*

![SWE-bench Verified Performance vs Carbon Pareto Frontier](pareto_swe_bench.svg)

## Headline findings

1. **Carbon per solved task varies by `18.2x` across open-weight coding models** on the exact same hardware (`H200`, `US-MIDA-PJM` `415.0 g/kWh` lifecycle, PUE `1.2`): from **`13.05 gCO2e/solved`** (MiniMax M2.5 (high), `76%` sample / `75.8%` full-500) up to **`237.39 gCO2e/solved`** (Devstral 2 (123B), `54%` sample / `53.8%` full-500).
2. **Within the frontier open-weight cohort (`>= 70%` full-500 Verified), model choice alone creates a `9.1x` carbon gap:** MiniMax M2.5 (high) (`75.8%` full-500) emits **`13.05 g/solved`** versus **`118.58 g/solved`** for DeepSeek V3.2 (high) (`70.0%` full-500), with Kimi K2.5 (`18.40 g/solved`) and GLM 5 (`35.58 g/solved`) in between. Active parameter count (`10B` vs `37-40B`), prompt-cache hit rate, and reasoning-token verbosity drive the spread.
3. **The cheapest model is *not* the lowest-carbon model:** `DeepSeek V3.2 Reasoner` is the cheapest option in the entire 15-model suite (`\$0.047/solved`, sitting on the Cost Pareto frontier), yet emits **`10.5x` more CO2e per solved task** than `MiniMax M2.5 (high)` on standardized H200 (`136.9` vs `13.0 g/solved`, and **`27x` more** on actual logged providers) because it generates `52.1k` output tokens (`43.4k` reasoning) on a `671B/37B` model.
4. **Single-model Carbon Pareto frontier (`gCO2e/solved`, standardized H200):** `MiniMax M2.5` dominates all 9 other open models under literal logged telemetry. Under inferred prefix caching for APIs that omit `cached_tokens` (Mistral Devstral), the frontier widens to `MiniMax M2.5, Devstral 24B`.
5. **Grid siting (`7.2x`, US-PJM `415.0` vs Finland `57.5 g/kWh`) stacks multiplicatively with model choice:** running `MiniMax M2.5` on a clean European grid drops carbon to **`1.81 g/solved`**.
6. **Oracle 2-stage cascade upper bound (and verifier sensitivity):** Under an *oracle* hidden-test escalation gate (upper bound only), `MiniMax M2.5 -> GLM 5` reaches **`81%`** (`+8 pp` vs Stage 2 alone) at `23.14 g/solved` (`-35.0%` vs Stage 2). However, under a realistic imperfect verifier (`TPR=0.80, FPR=0.20`, excluding verifier inference energy), `MiniMax M2.5 -> GLM 5` drops to `78.3%` at `26.0 g/solved` — roughly matching `MiniMax M2.5` alone (`75.8%`) at ~2x its carbon. Deployable cascades therefore require a near-oracle verifier.

## 1. Open-weight Performance vs. Carbon table (turn-by-turn replay)

Every API turn in each trajectory is replayed individually through `token_carbon.estimate_it_energy()` at its true `(uncached_prompt, cached_prompt, output)` context length so quadratic attention, KV-cache decode scaling, and real prompt-cache hit rates are captured accurately. Closed models are excluded from CO2e estimation because their parameter counts and serving hardware are undisclosed.

| Model | Arch (Tot/Act) | Tier | Res% [95% CI] | p vs M2.5 | Mean Turns | Cache Hit% | Out+Reas (k) | Std H200 PJM g/solved [boot CI] | Clean FI g/solved | Actual Prov. (g/kWh) | Actual g/solved | Pareto (boot%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| MiniMax M2.5 (high) | 230B/10B MoE | T1 | **75.8%** [72.0–79.4] | ref | 60.4 | 94.7% | 11.6k (4.2k) | **13.05** [11.4–14.9] | 1.81 | Minimax (415) | 10.50 | **FRONTIER** (100%) |
| GLM 5 (high) | 744B/40B MoE | T2 | **72.8%** [68.8–76.6] | 0.086 | 76.0 | 87.6% | 13.9k (4.7k) | **35.58** [31.9–39.5] | 4.93 | Novita (415) | 51.83 | dominated (3%) |
| Kimi K2.5 (high) | 1000B/32B MoE | T2 | **70.8%** [66.8–74.8] | 0.001 | 49.4 | 90.7% | 9.4k (3.6k) | **18.40** [15.8–21.7] | 2.55 | Moonshot AI (497) | 18.73 | dominated (0%) |
| DeepSeek V3.2 (high) | 671B/37B MoE | T1 | **70.0%** [65.8–73.8] | <0.001 | 87.4 | 67.8% | 26.9k (15.9k) | **118.58** [106.6–133.1] | 16.43 | AtlasCloud (277) | 71.61 | dominated (0%) |
| Kimi K2 Thinking | 1000B/32B MoE | T2 | **63.4%** [59.0–67.6] | <0.001 | 46.8 | omitted* | 14.9k (0.0k) | **38.66** [33.0–45.3] | 5.36 | Moonshot AI (497) | 39.35 | dominated (0%) |
| MiniMax M2 | 230B/10B MoE | T1 | **61.0%** [56.6–65.4] | <0.001 | 74.1 | 0.0% | 37.1k (26.7k) | **92.84** [70.0–120.6] | 12.86 | Novita (415) | 57.11 | dominated (0%) |
| DeepSeek V3.2 Reasoner | 671B/37B MoE | T1 | **60.0%** [55.8–64.0] | <0.001 | 46.4 | 96.5% | 52.1k (43.4k) | **136.85** [121.5–154.9] | 18.96 | DeepSeek (525) | 281.31 | dominated (0%) |
| Devstral Small 2 (24B) | 24B dense | T4 | **56.4%** [52.0–60.8] | <0.001 | 86.9 | omitted* | 16.2k (0.0k) | **63.71** [51.4–79.3] | 8.83 | Mistral (277) | 48.15 | dominated (0%) |
| GLM 4.6 (T=1) | 355B/32B MoE | T3 | **55.4%** [51.0–59.8] | <0.001 | 49.3 | 83.5% | 8.7k (0.0k) | **28.48** [23.0–35.8] | 3.95 | Z.AI (497) | 28.99 | dominated (0%) |
| Devstral 2 (123B) | 123B dense | T4 | **53.8%** [49.6–58.2] | <0.001 | 75.1 | omitted* | 16.1k (0.0k) | **237.39** [192.3–288.8] | 32.89 | Mistral (277) | 179.42 | dominated (0%) |

\* **Missing cache-telemetry sensitivity:** Three runs (`Devstral Small 2 (24B)`, `Devstral 2 (123B)`, and `Kimi K2 Thinking`) omitted `cached_tokens` in API usage logs, so the main table conservatively assumes `0%` prefix caching. Under standard multi-turn prefix caching (`min(prev_ctx, cur_prompt)`), their standardized US-PJM footprints fall sharply: **`Devstral Small 2 (24B)` drops from `63.71` to `5.84 g/solved`** (joining `MiniMax M2.5` on the lower-accuracy end of the Pareto frontier), **`Devstral 2 (123B)` drops from `237.39` to `58.49 g/solved`**, and **`Kimi K2 Thinking` drops from `38.66` to `25.79 g/solved`**. Similarly, `MiniMax M2` logged `0.0%` cache hits (`92.84 g/solved`) vs `MiniMax M2.5`'s `94.7%` (`13.05 g/solved`) on the same `230B/10B` architecture — note that this coincides with a harness upgrade from `mini-SWE-agent v1.17.0` to `v2.0.0`, illustrating how strongly prompt-cache behaviour, harness design, and reasoning brevity govern agent carbon.

## 2. Carbon Pareto vs. Cost Pareto (including closed frontier anchors)

Does picking the cheapest model give you the lowest-carbon model, and how do open-weight models compare to closed frontier models on the exact same `mini-SWE-agent` harness?

| Model | Type | Sample Res% (500-inst) | Mean Turns | Cache Hit% | Out+Reas (k tok) | Mean Cost/task | Cost/solved | Cost Pareto (all) | Std H200 PJM g/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Claude 4.5 Opus (high) | Closed | **77%** (76.8%) | 32.9 | 95.0% | 9.6k (2.4k) | \$0.754 | \$0.982 | **FRONTIER** | *undisclosed* |
| MiniMax M2.5 (high) | Open | **76%** (75.8%) | 60.4 | 94.7% | 11.6k (4.2k) | \$0.073 | \$0.097 | **FRONTIER** | 13.05 g |
| Gemini 3 Flash (high) | Closed | **76%** (75.8%) | 56.1 | 72.4% | 20.1k (15.1k) | \$0.356 | \$0.470 | dominated | *undisclosed* |
| GLM 5 (high) | Open | **73%** (72.8%) | 76.0 | 87.6% | 13.9k (4.7k) | \$0.534 | \$0.734 | dominated | 35.58 g |
| GPT 5.2 (high) | Closed | **73%** (72.8%) | 35.0 | 83.0% | 13.4k (9.7k) | \$0.474 | \$0.650 | dominated | *undisclosed* |
| Claude 4.5 Sonnet (high) | Closed | **71%** (71.4%) | 48.3 | 96.6% | 14.7k (3.0k) | \$0.658 | \$0.921 | dominated | *undisclosed* |
| Kimi K2.5 (high) | Open | **71%** (70.8%) | 49.4 | 90.7% | 9.4k (3.6k) | \$0.147 | \$0.207 | dominated | 18.40 g |
| DeepSeek V3.2 (high) | Open | **70%** (70.0%) | 87.4 | 67.8% | 26.9k (15.9k) | \$0.448 | \$0.640 | dominated | 118.58 g |
| Kimi K2 Thinking | Open | **63%** (63.4%) | 46.8 | omitted* | 14.9k (0.0k) | \$0.438 | \$0.691 | dominated | 38.66 g |
| MiniMax M2 | Open | **61%** (61.0%) | 74.1 | 0.0% | 37.1k (26.7k) | \$0.428 | \$0.702 | dominated | 92.84 g |
| DeepSeek V3.2 Reasoner | Open | **60%** (60.0%) | 46.4 | 96.5% | 52.1k (43.4k) | \$0.028 | \$0.047 | **FRONTIER** | 136.85 g |
| Devstral Small 2 (24B) | Open | **56%** (56.4%) | 86.9 | omitted* | 16.2k (0.0k) | \$0.238† | \$0.422† | dominated | 63.71 g |
| GPT 5 mini | Closed | **56%** (56.2%) | 20.1 | 45.6% | 4.2k (1.7k) | \$0.047 | \$0.084 | dominated | *undisclosed* |
| GLM 4.6 (T=1) | Open | **55%** (55.4%) | 49.3 | 83.5% | 8.7k (0.0k) | \$0.097 | \$0.174 | dominated | 28.48 g |
| Devstral 2 (123B) | Open | **54%** (53.8%) | 75.1 | omitted* | 16.1k (0.0k) | \$0.676† | \$1.256† | dominated | 237.39 g |

† *Mistral API runs logged `cost: null` in SWE-bench; proxy uses published Dec-2025 Mistral API rates (\$0.10/\$0.30 per 1M for Devstral Small 24B, \$0.40/\$2.00 for Devstral 123B).*

- **Open-weight Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas.`
- **All-model Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas., Claude 4.5 Opus`
- **Open-weight Carbon Pareto frontier (`gCO2e/task`, actual logged providers):** `MiniMax M2.5`

## 3. Oracle 2-stage escalation upper bounds & noisy-verifier sensitivity (same 500 instances)

Because every model was evaluated on the **exact same 500 SWE-bench Verified repositories**, we can compute the **oracle upper bound** of 2-stage escalation (escalating on SWE-bench's hidden `FAIL_TO_PASS` `resolved` flag, which a real agent does not observe) alongside an **imperfect-verifier sensitivity check** (`TPR = 0.80` accepting passing patches, `FPR = 0.20` falsely accepting failing patches, before charging verifier inference energy). Values use standardized H200 US-PJM.

| Cascade (Stage 1 -> Stage 2) | Oracle Esc% | Oracle Res% | Oracle g/solved | Delta g/solved vs S2 | Noisy Verifier Res% (TPR 0.8 / FPR 0.2) | Noisy Verifier g/solved | Oracle Cost/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MiniMax M2.5 -> GLM 5 | 24% | **81%** | **23.14 g** | -35.0% | 78.3% | 26.02 g | \$0.312 |
| Devstral 24B -> MiniMax M2.5 | 44% | **80%** | **51.88 g** | +297.7% | 74.7% | 55.41 g | \$0.349 |
| MiniMax M2.5 -> DeepSeek V3.2 | 24% | **80%** | **45.00 g** | -62.1% | 77.0% | 54.65 g | \$0.255 |
| DS-V3.2 Reas. -> MiniMax M2.5 | 40% | **80%** | **110.44 g** | +746.5% | 74.9% | 116.88 g | \$0.087 |
| MiniMax M2.5 -> Kimi K2.5 | 24% | **79%** | **18.34 g** | -0.4% | 76.7% | 19.88 g | \$0.155 |
| Kimi K2.5 -> MiniMax M2.5 | 29% | **79%** | **22.09 g** | +69.3% | 76.7% | 23.02 g | \$0.225 |
| GLM 4.6 -> MiniMax M2.5 | 45% | **78%** | **27.78 g** | +112.9% | 73.3% | 29.14 g | \$0.178 |
| Devstral 24B -> GLM 5 | 44% | **78%** | **64.76 g** | +82.0% | 72.6% | 68.64 g | \$0.685 |
| Devstral 24B -> DeepSeek V3.2 | 44% | **76%** | **110.16 g** | -7.1% | 70.6% | 114.58 g | \$0.630 |

## 4. Methodological notes & caveats

- **Zero API spend, 100% public data:** All trajectories come from the MIT-licensed `SWE-bench/swe-bench.github.io` leaderboard and public `s3://swe-bench-submissions/bash-only/` bucket. The compact gzipped turn-level dataset is cached in [swebench_pareto_sample.json.gz](../data/swebench_pareto_sample.json.gz) so this report reproduces offline.
- **SWE-bench Verified contamination & test-suite caveats:** OpenAI discontinued reporting SWE-bench Verified in Feb 2026 after auditing specification/test flaws and training contamination, and UTBoost documented false passes concentrated in `django` and `sympy`. Memorised fixes use fewer turns and tokens, which can bias contaminated models favourably on both axes.
- **Paired bootstrap CIs & single-run variance:** Table 1 reports 95% paired task-bootstrap CIs (`2,000` resamples over `N = 500` shared tasks), probabilistic Pareto frontier membership (`boot%`), and exact two-sided McNemar p-values vs `MiniMax M2.5`. Each model has only one evaluation run, so agent run-to-run token variance is unmeasured. Only API inference energy is counted (container sandbox CPU, tool-wait idle time, and verifier energy are excluded).
- **Harness & cache-telemetry confounds:** `MiniMax M2` (`0.0%` cache) ran on `mini-SWE-agent v1.17.0` while `MiniMax M2.5` (`94.7%` cache) ran on `v2.0.0`, and three runs omitted `cached_tokens` altogether.
- **DeepSeek V3.2 sparse attention caveat:** DeepSeek V3.2 shares V3/R1's `671B/37B` parameter count but adds DeepSeek Sparse Attention (DSA), which reduces long-context attention FLOPs below the standard V3/R1 `L_star` curve used here; its true long-context prefill energy may be somewhat lower than reported.
- **Why closed models have no CO2e column:** Without published active/total parameter counts, serving hardware, or region disclosure, attributing gCO2e to Claude, GPT, or Gemini would rely on unverified rumours. Reporting their exact token usage and cost alongside `*undisclosed*` carbon highlights the disclosure gap directly.
- **Oracle cascade gate:** Section 3's oracle columns gate on SWE-bench's hidden `resolved` flag and represent a theoretical upper bound (and `Devstral 24B -> MiniMax M2.5` is a post-hoc union across pairs). As the `TPR 0.8 / FPR 0.2` columns show, a moderately noisy verifier erases the accuracy/carbon advantage over running `MiniMax M2.5` alone.
