# Performance vs. CO2e Pareto Frontier (SWE-bench Verified, $0 Study)

*Generated `2026-12-06` from public MIT-licensed SWE-bench Verified (`mini-SWE-agent` bash-only) evaluation logs (`N = 100` deterministic stratified instances shared across all 15 models; API spend: `$0.00`).*

![SWE-bench Verified Performance vs Carbon Pareto Frontier](pareto_swe_bench.svg)

## Headline findings

1. **Carbon per solved task varies by `15.2x` across open-weight coding models** on the exact same hardware (`H200`, `US-MIDA-PJM` `415.0 g/kWh` lifecycle, PUE `1.2`): from **`13.20 gCO2e/solved`** (MiniMax M2.5 (high), `73%` sample / `75.8%` full-500) up to **`200.86 gCO2e/solved`** (Devstral 2 (123B), `52%` sample / `53.8%` full-500).
2. **Within the frontier open-weight cohort (`>= 70%` full-500 Verified), model choice alone creates a `7.6x` carbon gap:** MiniMax M2.5 (high) (`75.8%` full-500) emits **`13.20 g/solved`** versus **`100.61 g/solved`** for DeepSeek V3.2 (high) (`70.0%` full-500), with Kimi K2.5 (`34.40 g/solved`) and GLM 5 (`39.95 g/solved`) in between. Active parameter count (`10B` vs `37-40B`), prompt-cache hit rate, and reasoning-token verbosity drive the spread.
3. **The cheapest model is *not* the lowest-carbon model:** `DeepSeek V3.2 Reasoner` is the cheapest option in the entire 15-model suite (`\$0.052/solved`, sitting on the Cost Pareto frontier), yet emits **`11.2x` more CO2e per solved task** than `MiniMax M2.5 (high)` on standardized H200 (`148.5` vs `13.2 g/solved`, and **`38x` more** on actual logged providers) because it generates `56.0k` output tokens (`46.2k` reasoning) on a `671B/37B` model.
4. **Single-model Carbon Pareto frontier (`gCO2e/solved`, standardized H200):** `MiniMax M2.5` dominates all 9 other open models under literal logged telemetry. Under inferred prefix caching for APIs that omit `cached_tokens` (Mistral Devstral), the frontier widens to `MiniMax M2.5, Devstral 24B`.
5. **Grid siting (`7.2x`, US-PJM `415.0` vs Finland `57.5 g/kWh`) stacks multiplicatively with model choice:** running `MiniMax M2.5` on a clean European grid drops carbon to **`1.83 g/solved`**.
6. **Oracle 2-stage cascade upper bound (and verifier sensitivity):** Under an *oracle* hidden-test escalation gate (upper bound only), `MiniMax M2.5 -> GLM 5` reaches **`76%`** (`+11 pp` vs GLM 5 alone) at `22.18 g/solved` (`-44.5%` vs GLM 5), and `Devstral 24B -> MiniMax M2.5` reaches `80%` at `31.93 g/solved`. However, under a realistic imperfect verifier (`TPR=0.80, FPR=0.20`, excluding verifier inference energy), `MiniMax M2.5 -> GLM 5` drops to `73.2%` at `26.2 g/solved` and `Devstral 24B -> MiniMax M2.5` drops to `74.2%` at `34.3 g/solved` — matching `MiniMax M2.5` alone (`73%`) at ~2-2.6x its carbon. Deployable cascades therefore require a near-oracle verifier.

## 1. Open-weight Performance vs. Carbon table (turn-by-turn replay)

Every API turn in each trajectory is replayed individually through `token_carbon.estimate_it_energy()` at its true `(uncached_prompt, cached_prompt, output)` context length so quadratic attention, KV-cache decode scaling, and real prompt-cache hit rates are captured accurately. Closed models are excluded from CO2e estimation because their parameter counts and serving hardware are undisclosed.

| Model | Arch (Tot/Act) | Tier | Sample Res% (500-inst) | Mean Turns | Cache Hit% | Out+Reas (k tok) | Std H200 PJM g/task [lo–hi] | Std H200 PJM g/solved | Clean FI g/solved | Actual Prov. (g/kWh) | Actual g/solved | Pareto (g/solved) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| MiniMax M2.5 (high) | 230B/10B MoE | T1 | **73%** (75.8%) | 62.4 | 94.8% | 11.9k (4.2k) | 9.64 [6.27–17.00] | **13.20** | 1.83 | Novita (415) | 8.04 | **FRONTIER** |
| DeepSeek V3.2 (high) | 671B/37B MoE | T1 | **67%** (70.0%) | 87.7 | 67.7% | 26.9k (15.5k) | 67.41 [47.66–99.09] | **100.61** | 13.94 | AtlasCloud (277) | 60.70 | dominated |
| GLM 5 (high) | 744B/40B MoE | T2 | **65%** (72.8%) | 84.1 | 86.5% | 15.0k (4.7k) | 25.97 [18.72–50.78] | **39.95** | 5.54 | Novita (415) | 58.39 | dominated |
| Kimi K2.5 (high) | 1000B/32B MoE | T2 | **65%** (70.8%) | 53.2 | 90.6% | 10.7k (4.2k) | 22.36 [14.15–44.92] | **34.40** | 4.77 | Moonshot AI (497) | 29.74 | dominated |
| MiniMax M2 | 230B/10B MoE | T1 | **61%** (61.0%) | 70.3 | 0.0% | 36.6k (26.7k) | 48.27 [31.74–85.22] | **79.13** | 10.96 | Novita (415) | 48.66 | dominated |
| Kimi K2 Thinking | 1000B/32B MoE | T2 | **58%** (63.4%) | 48.5 | omitted* | 15.9k (0.0k) | 39.05 [24.71–78.44] | **67.33** | 9.33 | Moonshot AI (497) | 58.20 | dominated |
| DeepSeek V3.2 Reasoner | 671B/37B MoE | T1 | **58%** (60.0%) | 49.0 | 96.5% | 56.0k (46.2k) | 86.11 [60.88–126.58] | **148.46** | 20.57 | DeepSeek (525) | 303.30 | dominated |
| Devstral Small 2 (24B) | 24B dense | T4 | **58%** (56.4%) | 82.0 | omitted* | 14.9k (0.0k) | 20.45 [13.47–35.00] | **35.25** | 4.88 | Mistral (277) | 26.64 | dominated |
| GLM 4.6 (T=1) | 355B/32B MoE | T3 | **52%** (55.4%) | 43.4 | 77.1% | 8.3k (0.0k) | 14.25 [8.09–31.12] | **27.41** | 3.80 | Z.AI (497) | 27.89 | dominated |
| Devstral 2 (123B) | 123B dense | T4 | **52%** (53.8%) | 84.5 | omitted* | 16.8k (0.0k) | 104.45 [68.38–188.34] | **200.86** | 27.83 | Mistral (277) | 151.81 | dominated |

\* **Missing cache-telemetry sensitivity:** Three runs (`Devstral Small 2 (24B)`, `Devstral 2 (123B)`, and `Kimi K2 Thinking`) omitted `cached_tokens` in API usage logs, so the main table conservatively assumes `0%` prefix caching. Under standard multi-turn prefix caching (`min(prev_ctx, cur_prompt)`), their standardized US-PJM footprints fall sharply: **`Devstral Small 2 (24B)` drops from `35.25` to `3.81 g/solved`** (joining `MiniMax M2.5` on the lower-accuracy end of the Pareto frontier), **`Devstral 2 (123B)` drops from `200.86` to `49.58 g/solved`**, and **`Kimi K2 Thinking` drops from `67.33` to `48.41 g/solved`**. Similarly, `MiniMax M2` logged `0.0%` cache hits (`79.13 g/solved`) vs `MiniMax M2.5`'s `94.8%` (`13.20 g/solved`) on the same `230B/10B` architecture — note that this coincides with a harness upgrade from `mini-SWE-agent v1.17.0` to `v2.0.0`, illustrating how strongly prompt-cache behaviour, harness design, and reasoning brevity govern agent carbon.

## 2. Carbon Pareto vs. Cost Pareto (including closed frontier anchors)

Does picking the cheapest model give you the lowest-carbon model, and how do open-weight models compare to closed frontier models on the exact same `mini-SWE-agent` harness?

| Model | Type | Sample Res% (500-inst) | Mean Turns | Cache Hit% | Out+Reas (k tok) | Mean Cost/task | Cost/solved | Cost Pareto (all) | Std H200 PJM g/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MiniMax M2.5 (high) | Open | **73%** (75.8%) | 62.4 | 94.8% | 11.9k (4.2k) | \$0.079 | \$0.108 | **FRONTIER** | 13.20 g |
| Claude 4.5 Opus (high) | Closed | **73%** (76.8%) | 33.4 | 94.8% | 10.3k (2.6k) | \$0.778 | \$1.065 | dominated | *undisclosed* |
| Gemini 3 Flash (high) | Closed | **73%** (75.8%) | 55.1 | 73.3% | 21.3k (15.9k) | \$0.350 | \$0.479 | dominated | *undisclosed* |
| GPT 5.2 (high) | Closed | **73%** (72.8%) | 35.3 | 82.8% | 13.6k (9.8k) | \$0.470 | \$0.643 | dominated | *undisclosed* |
| DeepSeek V3.2 (high) | Open | **67%** (70.0%) | 87.7 | 67.7% | 26.9k (15.5k) | \$0.435 | \$0.650 | dominated | 100.61 g |
| Claude 4.5 Sonnet (high) | Closed | **66%** (71.4%) | 48.8 | 96.5% | 15.7k (3.3k) | \$0.697 | \$1.056 | dominated | *undisclosed* |
| GLM 5 (high) | Open | **65%** (72.8%) | 84.1 | 86.5% | 15.0k (4.7k) | \$0.653 | \$1.004 | dominated | 39.95 g |
| Kimi K2.5 (high) | Open | **65%** (70.8%) | 53.2 | 90.6% | 10.7k (4.2k) | \$0.168 | \$0.259 | dominated | 34.40 g |
| MiniMax M2 | Open | **61%** (61.0%) | 70.3 | 0.0% | 36.6k (26.7k) | \$0.378 | \$0.619 | dominated | 79.13 g |
| Kimi K2 Thinking | Open | **58%** (63.4%) | 48.5 | omitted* | 15.9k (0.0k) | \$0.495 | \$0.854 | dominated | 67.33 g |
| DeepSeek V3.2 Reasoner | Open | **58%** (60.0%) | 49.0 | 96.5% | 56.0k (46.2k) | \$0.030 | \$0.052 | **FRONTIER** | 148.46 g |
| Devstral Small 2 (24B) | Open | **58%** (56.4%) | 82.0 | omitted* | 14.9k (0.0k) | \$0.208† | \$0.358† | dominated | 35.25 g |
| GPT 5 mini | Closed | **58%** (56.2%) | 19.5 | 44.9% | 4.1k (1.7k) | \$0.047 | \$0.081 | dominated | *undisclosed* |
| GLM 4.6 (T=1) | Open | **52%** (55.4%) | 43.4 | 77.1% | 8.3k (0.0k) | \$0.108 | \$0.207 | dominated | 27.41 g |
| Devstral 2 (123B) | Open | **52%** (53.8%) | 84.5 | omitted* | 16.8k (0.0k) | \$0.787† | \$1.513† | dominated | 200.86 g |

† *Mistral API runs logged `cost: null` in SWE-bench; proxy uses published Dec-2025 Mistral API rates (\$0.10/\$0.30 per 1M for Devstral Small 24B, \$0.40/\$2.00 for Devstral 123B).*

- **Open-weight Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas.`
- **All-model Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas.`
- **Open-weight Carbon Pareto frontier (`gCO2e/task`, actual logged providers):** `MiniMax M2.5`

## 3. Oracle 2-stage escalation upper bounds & noisy-verifier sensitivity (same 100 instances)

Because every model was evaluated on the **exact same 100 SWE-bench Verified repositories**, we can compute the **oracle upper bound** of 2-stage escalation (escalating on SWE-bench's hidden `FAIL_TO_PASS` `resolved` flag, which a real agent does not observe) alongside an **imperfect-verifier sensitivity check** (`TPR = 0.80` accepting passing patches, `FPR = 0.20` falsely accepting failing patches, before charging verifier inference energy). Values use standardized H200 US-PJM.

| Cascade (Stage 1 -> Stage 2) | Oracle Esc% | Oracle Res% | Oracle g/solved | Delta g/solved vs S2 | Noisy Verifier Res% (TPR 0.8 / FPR 0.2) | Noisy Verifier g/solved | Oracle Cost/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Devstral 24B -> MiniMax M2.5 | 42% | **80%** | **31.93 g** | +141.8% | 74.2% | 34.28 g | \$0.317 |
| DS-V3.2 Reas. -> MiniMax M2.5 | 42% | **79%** | **116.25 g** | +780.4% | 73.6% | 124.29 g | \$0.096 |
| MiniMax M2.5 -> DeepSeek V3.2 | 27% | **77%** | **39.53 g** | -60.7% | 74.2% | 47.98 g | \$0.283 |
| Devstral 24B -> DeepSeek V3.2 | 42% | **77%** | **69.38 g** | -31.0% | 71.2% | 75.44 g | \$0.541 |
| MiniMax M2.5 -> GLM 5 | 27% | **76%** | **22.18 g** | -44.5% | 73.2% | 26.18 g | \$0.359 |
| MiniMax M2.5 -> Kimi K2.5 | 27% | **76%** | **22.69 g** | -34.1% | 73.2% | 25.51 g | \$0.182 |
| Kimi K2.5 -> MiniMax M2.5 | 35% | **76%** | **35.31 g** | +167.4% | 73.2% | 36.85 g | \$0.272 |
| GLM 4.6 -> MiniMax M2.5 | 48% | **75%** | **27.83 g** | +110.7% | 70.0% | 28.79 g | \$0.215 |
| Devstral 24B -> GLM 5 | 42% | **73%** | **45.31 g** | +13.4% | 68.4% | 48.56 g | \$0.741 |

## 4. Methodological notes & caveats

- **Zero API spend, 100% public data:** All trajectories come from the MIT-licensed `SWE-bench/swe-bench.github.io` leaderboard and public `s3://swe-bench-submissions/bash-only/` bucket. The compact turn-level dataset is cached in [swebench_pareto_sample.json](../data/swebench_pareto_sample.json) so this report reproduces offline.
- **SWE-bench Verified contamination & test-suite caveats:** OpenAI discontinued reporting SWE-bench Verified in Feb 2026 after auditing specification/test flaws and training contamination, and UTBoost documented false passes concentrated in `django` and `sympy` (which make up 61 of our 100 sampled IDs). Memorised fixes use fewer turns and tokens, which can bias contaminated models favourably on both axes.
- **Sample size & single-run variance:** Compare `Sample Res%` against `(500-inst)` in Table 1; with `N = 100` shared instances and one run per model, binomial standard error is `~4-5 pp` (paired differences among top models are not statistically significant at `N = 100`), and agent run-to-run token variance is unmeasured. Only API inference energy is counted (container sandbox CPU, tool-wait idle time, and verifier energy are excluded).
- **Harness & cache-telemetry confounds:** `MiniMax M2` (`0%` cache) ran on `mini-SWE-agent v1.17.0` while `MiniMax M2.5` (`94.8%` cache) ran on `v2.0.0`, and three runs omitted `cached_tokens` altogether.
- **DeepSeek V3.2 sparse attention caveat:** DeepSeek V3.2 shares V3/R1's `671B/37B` parameter count but adds DeepSeek Sparse Attention (DSA), which reduces long-context attention FLOPs below the standard V3/R1 `L_star` curve used here; its true long-context prefill energy may be somewhat lower than reported.
- **Why closed models have no CO2e column:** Without published active/total parameter counts, serving hardware, or region disclosure, attributing gCO2e to Claude, GPT, or Gemini would rely on unverified rumours. Reporting their exact token usage and cost alongside `*undisclosed*` carbon highlights the disclosure gap directly.
- **Oracle cascade gate:** Section 3's oracle columns gate on SWE-bench's hidden `resolved` flag and represent a theoretical upper bound (and `Devstral 24B -> MiniMax M2.5` is a post-hoc union across pairs). As the `TPR 0.8 / FPR 0.2` columns show, a moderately noisy verifier erases the accuracy/carbon advantage over running `MiniMax M2.5` alone.
