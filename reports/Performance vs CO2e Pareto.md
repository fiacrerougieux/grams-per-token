# Performance vs. CO2e Pareto Frontier (SWE-bench Verified, $0 Study)

*Generated `2026-12-06` from public MIT-licensed SWE-bench Verified (`mini-SWE-agent` bash-only) evaluation logs (`N = 100` deterministic stratified instances shared across all 15 models; API spend: `$0.00`).*

![SWE-bench Verified Performance vs Carbon Pareto Frontier](pareto_swe_bench.svg)

## Headline findings

1. **Carbon per solved task varies by `15.2x` across open-weight coding models** on the exact same hardware (`H200`, `US-MIDA-PJM` `415.5 g/kWh`, PUE `1.2`): from **`13.22 gCO2e/solved`** (MiniMax M2.5 (high), `73%` sample / `75.8%` full-500) up to **`201.11 gCO2e/solved`** (Devstral 2 (123B), `52%` sample / `53.8%` full-500).
2. **Within the frontier open-weight cohort (`>= 70%` full-500 Verified), model choice alone creates a `7.6x` carbon gap:** MiniMax M2.5 (high) (`75.8%` full-500) emits **`13.22 g/solved`** versus **`100.73 g/solved`** for DeepSeek V3.2 (high) (`70.0%` full-500), with Kimi K2.5 (`34.45 g/solved`) and GLM 5 (`40.00 g/solved`) in between. Active parameter count (`10B` vs `37–40B`), prompt-cache hit rate, and reasoning-token verbosity drive the spread.
3. **The cheapest model is *not* the lowest-carbon model:** `DeepSeek V3.2 Reasoner` is the cheapest option in the entire 15-model suite (`\$0.052/solved`, sitting on the Cost Pareto frontier), yet emits **`11.2x` more CO2e per solved task** than `MiniMax M2.5 (high)` on standardized H200 (`148.6` vs `13.2 g/solved`, and **`44x` more** on actual logged providers) because it generates `56.0k` output tokens (`46.2k` reasoning) on a `671B/37B` model.
4. **Single-model Carbon Pareto frontier (`gCO2e/solved`, standardized H200):** `MiniMax M2.5` dominates all 9 other open models under literal logged telemetry. Under inferred prefix caching for APIs that omit `cached_tokens` (Mistral Devstral), the frontier widens to `MiniMax M2.5, Devstral 24B`.
5. **Grid siting (`7.2x`, US-PJM `415.5` vs Finland `57.5 g/kWh`) stacks multiplicatively with model choice:** running `MiniMax M2.5` on a clean European grid drops carbon to **`1.83 g/solved`**.
6. **2-stage test-gated cascades extend the Pareto frontier past every single model:** `MiniMax M2.5 -> GLM 5` lifts resolve rate to **`76%`** (`+11 pp` over GLM 5 alone) while cutting carbon **`-44.5%`** vs GLM 5 (`22.20 g/solved`), and `Devstral 24B -> MiniMax M2.5` reaches **`80%`** (beating every single model including Claude 4.5 Opus, Gemini 3 Flash, and GPT 5.2 at `73%` on the same 100 tasks) at **`31.97 g/solved`**.

## 1. Open-weight Performance vs. Carbon table (turn-by-turn replay)

Every API turn in each trajectory is replayed individually through `token_carbon.estimate_it_energy()` at its true `(uncached_prompt, cached_prompt, output)` context length so quadratic attention, KV-cache decode scaling, and real prompt-cache hit rates are captured accurately. Closed models are excluded from CO2e estimation because their parameter counts and serving hardware are undisclosed.

| Model | Arch (Tot/Act) | Tier | Sample Res% (500-inst) | Mean Turns | Cache Hit% | Out+Reas (k tok) | Std H200 PJM g/task [lo–hi] | Std H200 PJM g/solved | Clean FI g/solved | Actual Prov. (g/kWh) | Actual g/solved | Pareto (g/solved) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| MiniMax M2.5 (high) | 230B/10B MoE | T1 | **73%** (75.8%) | 62.4 | 94.8% | 11.9k (4.2k) | 9.65 [6.28–17.02] | **13.22** | 1.83 | Novita (360) | 6.97 | **FRONTIER** |
| DeepSeek V3.2 (high) | 671B/37B MoE | T1 | **67%** (70.0%) | 87.7 | 67.7% | 26.9k (15.5k) | 67.49 [47.72–99.21] | **100.73** | 13.94 | AtlasCloud (288) | 63.16 | dominated |
| GLM 5 (high) | 744B/40B MoE | T2 | **65%** (72.8%) | 84.1 | 86.5% | 15.0k (4.7k) | 26.00 [18.74–50.84] | **40.00** | 5.54 | Novita (360) | 50.66 | dominated |
| Kimi K2.5 (high) | 1000B/32B MoE | T2 | **65%** (70.8%) | 53.2 | 90.6% | 10.7k (4.2k) | 22.39 [14.17–44.97] | **34.45** | 4.77 | Moonshot AI (497) | 29.74 | dominated |
| MiniMax M2 | 230B/10B MoE | T1 | **61%** (61.0%) | 70.3 | 0.0% | 36.6k (26.7k) | 48.33 [31.78–85.32] | **79.22** | 10.96 | Novita (360) | 42.22 | dominated |
| Kimi K2 Thinking | 1000B/32B MoE | T2 | **58%** (63.4%) | 48.5 | omitted* | 15.9k (0.0k) | 39.10 [24.73–78.53] | **67.41** | 9.33 | Moonshot AI (497) | 58.20 | dominated |
| DeepSeek V3.2 Reasoner | 671B/37B MoE | T1 | **58%** (60.0%) | 49.0 | 96.5% | 56.0k (46.2k) | 86.21 [60.95–126.73] | **148.64** | 20.57 | DeepSeek (525) | 303.30 | dominated |
| Devstral Small 2 (24B) | 24B dense | T4 | **58%** (56.4%) | 82.0 | omitted* | 14.9k (0.0k) | 20.47 [13.48–35.04] | **35.29** | 4.88 | Mistral (288) | 27.72 | dominated |
| GLM 4.6 (T=1) | 355B/32B MoE | T3 | **52%** (55.4%) | 43.4 | 77.1% | 8.3k (0.0k) | 14.27 [8.10–31.16] | **27.44** | 3.80 | Z.AI (497) | 27.89 | dominated |
| Devstral 2 (123B) | 123B dense | T4 | **52%** (53.8%) | 84.5 | omitted* | 16.8k (0.0k) | 104.58 [68.46–188.56] | **201.11** | 27.83 | Mistral (288) | 157.95 | dominated |

\* **Missing cache-telemetry sensitivity:** Three runs (`Devstral Small 2 (24B)`, `Devstral 2 (123B)`, and `Kimi K2 Thinking`) omitted `cached_tokens` in API usage logs, so the main table conservatively assumes `0%` prefix caching. Under standard multi-turn prefix caching (`min(prev_ctx, cur_prompt)`), their standardized US-PJM footprints fall sharply: **`Devstral Small 2 (24B)` drops from `35.29` to `3.81 g/solved`** (joining `MiniMax M2.5` on the lower-accuracy end of the Pareto frontier), **`Devstral 2 (123B)` drops from `201.11` to `49.63 g/solved`**, and **`Kimi K2 Thinking` drops from `67.41` to `48.47 g/solved`**. Similarly, `MiniMax M2` logged `0.0%` cache hits (`79.22 g/solved`) vs `MiniMax M2.5`'s `94.8%` (`13.22 g/solved`) on the same `230B/10B` architecture — showing how strongly prompt-cache behaviour and reasoning brevity govern agent carbon.

## 2. Carbon Pareto vs. Cost Pareto (including closed frontier anchors)

Does picking the cheapest model give you the lowest-carbon model, and how do open-weight models compare to closed frontier models on the exact same `mini-SWE-agent` harness?

| Model | Type | Sample Res% (500-inst) | Mean Turns | Cache Hit% | Out+Reas (k tok) | Mean Cost/task | Cost/solved | Cost Pareto (all) | Std H200 PJM g/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MiniMax M2.5 (high) | Open | **73%** (75.8%) | 62.4 | 94.8% | 11.9k (4.2k) | \$0.079 | \$0.108 | **FRONTIER** | 13.22 g |
| Claude 4.5 Opus (high) | Closed | **73%** (76.8%) | 33.4 | 94.8% | 10.3k (2.6k) | \$0.778 | \$1.065 | dominated | *undisclosed* |
| Gemini 3 Flash (high) | Closed | **73%** (75.8%) | 55.1 | 73.3% | 21.3k (15.9k) | \$0.350 | \$0.479 | dominated | *undisclosed* |
| GPT 5.2 (high) | Closed | **73%** (72.8%) | 35.3 | 82.8% | 13.6k (9.8k) | \$0.470 | \$0.643 | dominated | *undisclosed* |
| DeepSeek V3.2 (high) | Open | **67%** (70.0%) | 87.7 | 67.7% | 26.9k (15.5k) | \$0.435 | \$0.650 | dominated | 100.73 g |
| Claude 4.5 Sonnet (high) | Closed | **66%** (71.4%) | 48.8 | 96.5% | 15.7k (3.3k) | \$0.697 | \$1.056 | dominated | *undisclosed* |
| GLM 5 (high) | Open | **65%** (72.8%) | 84.1 | 86.5% | 15.0k (4.7k) | \$0.653 | \$1.004 | dominated | 40.00 g |
| Kimi K2.5 (high) | Open | **65%** (70.8%) | 53.2 | 90.6% | 10.7k (4.2k) | \$0.168 | \$0.259 | dominated | 34.45 g |
| MiniMax M2 | Open | **61%** (61.0%) | 70.3 | 0.0% | 36.6k (26.7k) | \$0.378 | \$0.619 | dominated | 79.22 g |
| Kimi K2 Thinking | Open | **58%** (63.4%) | 48.5 | omitted* | 15.9k (0.0k) | \$0.495 | \$0.854 | dominated | 67.41 g |
| DeepSeek V3.2 Reasoner | Open | **58%** (60.0%) | 49.0 | 96.5% | 56.0k (46.2k) | \$0.030 | \$0.052 | **FRONTIER** | 148.64 g |
| Devstral Small 2 (24B) | Open | **58%** (56.4%) | 82.0 | omitted* | 14.9k (0.0k) | \$0.208† | \$0.358† | dominated | 35.29 g |
| GPT 5 mini | Closed | **58%** (56.2%) | 19.5 | 44.9% | 4.1k (1.7k) | \$0.047 | \$0.081 | dominated | *undisclosed* |
| GLM 4.6 (T=1) | Open | **52%** (55.4%) | 43.4 | 77.1% | 8.3k (0.0k) | \$0.108 | \$0.207 | dominated | 27.44 g |
| Devstral 2 (123B) | Open | **52%** (53.8%) | 84.5 | omitted* | 16.8k (0.0k) | \$0.787† | \$1.513† | dominated | 201.11 g |

† *Mistral API runs logged `cost: null` in SWE-bench; proxy uses published Dec-2025 Mistral API rates (\$0.10/\$0.30 per 1M for Devstral Small 24B, \$0.40/\$2.00 for Devstral 123B).*

- **Open-weight Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas.`
- **All-model Cost Pareto frontier (`$/task`):** `MiniMax M2.5, DS-V3.2 Reas.`
- **Open-weight Carbon Pareto frontier (`gCO2e/task`, actual logged providers):** `MiniMax M2.5`

## 3. Empirical 2-stage escalation cascades (same 100 instances)

Because every model was evaluated on the **exact same 100 SWE-bench Verified repositories**, we can test real 2-stage cascades with zero synthetic assumptions: run Stage 1 first; if the repository's unit tests pass, stop (pay only Stage 1); if they fail, escalate to Stage 2 (pay Stage 1 + Stage 2). Values use standardized H200 US-PJM.

| Cascade (Stage 1 -> Stage 2) | Escalated% | Combined Res% | Delta Res vs S2 | gCO2e/task | gCO2e/solved | Delta g/solved vs S2 | Cost/solved |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Devstral 24B -> MiniMax M2.5 | 42% | **80%** | +7.0 pp | 25.58 g | **31.97 g** | +141.8% | \$0.317 |
| DS-V3.2 Reas. -> MiniMax M2.5 | 42% | **79%** | +6.0 pp | 91.95 g | **116.39 g** | +780.4% | \$0.096 |
| MiniMax M2.5 -> DeepSeek V3.2 | 27% | **77%** | +10.0 pp | 30.47 g | **39.57 g** | -60.7% | \$0.283 |
| Devstral 24B -> DeepSeek V3.2 | 42% | **77%** | +10.0 pp | 53.48 g | **69.46 g** | -31.0% | \$0.541 |
| MiniMax M2.5 -> GLM 5 | 27% | **76%** | +11.0 pp | 16.88 g | **22.20 g** | -44.5% | \$0.359 |
| MiniMax M2.5 -> Kimi K2.5 | 27% | **76%** | +11.0 pp | 17.26 g | **22.71 g** | -34.1% | \$0.182 |
| Kimi K2.5 -> MiniMax M2.5 | 35% | **76%** | +3.0 pp | 26.87 g | **35.35 g** | +167.4% | \$0.272 |
| GLM 4.6 -> MiniMax M2.5 | 48% | **75%** | +2.0 pp | 20.89 g | **27.86 g** | +110.7% | \$0.215 |
| Devstral 24B -> GLM 5 | 42% | **73%** | +8.0 pp | 33.12 g | **45.37 g** | +13.4% | \$0.741 |

## 4. Methodological notes & caveats

- **Zero API spend, 100% public data:** All trajectories come from the MIT-licensed `SWE-bench/swe-bench.github.io` leaderboard and public `s3://swe-bench-submissions/bash-only/` bucket. The compact turn-level dataset is cached in [swebench_pareto_sample.json](../data/swebench_pareto_sample.json) so this report reproduces offline.
- **Sample representativeness:** Compare `Sample Res%` against `(500-inst)` in Table 1; with `N = 100` shared instances, binomial standard error is `~4–5 pp`, while per-task token/energy means are well-converged.
- **DeepSeek V3.2 sparse attention caveat:** DeepSeek V3.2 shares V3/R1's `671B/37B` parameter count but adds DeepSeek Sparse Attention (DSA), which reduces long-context attention FLOPs below the standard V3/R1 `L_star` curve used here; its true long-context prefill energy may be somewhat lower than reported.
- **Why closed models have no CO2e column:** Without published active/total parameter counts, serving hardware, or region disclosure, attributing gCO2e to Claude, GPT, or Gemini would rely on unverified rumours. Reporting their exact token usage and cost alongside `*undisclosed*` carbon highlights the disclosure gap directly.
- **Cascade oracle gate:** Coding tasks have an objective automated test suite, making the pass/fail escalation gate realistic for software engineering. Non-verifiable tasks (e.g., strategy memos) require an imperfect verifier that would lower cascade efficiency.
