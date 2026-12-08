# Router baseline audit: full task carbon vs. grid-only, price, and speed

*Generated: 2026-12-08 (`grams-per-token v0.3.0`) by `scripts/audit_router_baselines.py`.*
*Source: saved snapshot `openrouter_endpoints_snapshot.json` (fetched 2026-12-05), annual grid averages. Representative workload: `1500` prompt / `500` output tokens (operational CO2e).*

## 1. Executive summary

Across **17 live multi-endpoint open-weight models** (97 active endpoints on OpenRouter), we compare `router.py`'s full attributed task-carbon ranking (`IT energy x PUE x harmonised lifecycle grid intensity`) against five decision baselines: legacy grid-only ranking (`PUE x grid intensity`), static annual-mean placement, carbon-blind default (equal-weight mean across active endpoints), cheapest endpoint (`:floor`), and fastest throughput (`:nitro`, when telemetry is exposed).

> **Disclosure uncertainty & abstention finding:** Under today's provider disclosure, the top-ranked endpoint's paired uncertainty band overlaps at least one alternative (`P < 85%`) on **15/17 models (88.2%)** (`high` strategy; full `[low, high]` intervals overlap every alternative on **17/17** models). All percentage differences below are **location-based attributed Scope 2 differences**, not guaranteed physical abatement.

| Strategy | Baseline compared | Applicable models | Disagreement rate | Median attributed mid CO2e diff (when disagree) | Median attributed high CO2e diff (when disagree) | Median cost delta (when disagree) |
|---|---|---:|---:|---:|---:|---:|
| Conservative (`high`) | Grid-only (`PUE x I`) | 17 | **9/17 (52.9%)** | +49.9% | +39.6% | -17.8% |
| Conservative (`high`) | Static annual-mean placement | 17 | **0/17 (0.0%)** | +0.0% | +0.0% | - |
| Conservative (`high`) | Carbon-blind default (equal-weight mean) | 17 | **17/17 (100.0%)** | +42.4% | +45.9% | -9.1% |
| Conservative (`high`) | Cheapest (`:floor`) | 17 | **8/17 (47.1%)** | +54.7% | +51.7% | +209.1% |
| Conservative (`high`) | Fastest (`:nitro`) | 0 | - | - | - | - |
| Midpoint (`mid`) | Grid-only (`PUE x I`) | 17 | **0/17 (0.0%)** | +0.0% | +0.0% | - |
| Midpoint (`mid`) | Static annual-mean placement | 17 | **0/17 (0.0%)** | +0.0% | +0.0% | - |
| Midpoint (`mid`) | Carbon-blind default (equal-weight mean) | 17 | **17/17 (100.0%)** | +44.7% | +43.0% | +1.7% |
| Midpoint (`mid`) | Cheapest (`:floor`) | 17 | **10/17 (58.8%)** | +55.1% | +31.1% | +84.1% |
| Midpoint (`mid`) | Fastest (`:nitro`) | 0 | - | - | - | - |

## 2. Where full task carbon disagrees with grid-only (`PUE x I`)

Cases where hardware efficiency (e.g. Blackwell/GB200/FP4 vs. Hopper/BF16) or tighter energy uncertainty overrides a cleaner nominal electricity grid:

| Model | Strategy | Full-carbon pick (HW · grid·PUE · mid mg) | Grid-only pick (HW · grid·PUE · mid mg) | Attributed mid diff | Attributed high diff |
|---|---|---|---|---:|---:|
| deepseek/deepseek-chat | high | `deepinfra/fp4/flex` (mix:b200+h200, 394 g/kWh, 272.7 mg) | `streamlake` (h800, 641 g/kWh, 934.1 mg) | +70.8% | +72.4% |
| deepseek/deepseek-r1-0528 | high | `deepinfra/fp4/flex` (mix:b200+h200, 394 g/kWh, 272.7 mg) | `siliconflow/fp8` (mix:b200+h200, 506 g/kWh, 413.2 mg) | +34.0% | +28.7% |
| meta-llama/llama-3.1-8b-instruct | high | `deepinfra/fp8` (h200, 394 g/kWh, 7.5 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200, 473 g/kWh, 15.2 mg) | +50.5% | +50.2% |
| meta-llama/llama-3.3-70b-instruct | high | `deepinfra/turbo` (h200, 394 g/kWh, 72.4 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200, 473 g/kWh, 144.6 mg) | +49.9% | +50.1% |
| moonshotai/kimi-k2.5 | high | `siliconflow/int4` (mix:b200+h200, 506 g/kWh, 338.8 mg) | `amazon-bedrock/us-east-2` (mix:b200+h200, 473 g/kWh, 316.6 mg) | -7.0% | +32.4% |
| openai/gpt-oss-120b | high | `nebius/fp4` (b200, 172 g/kWh, 15.3 mg) | `amazon-bedrock/eu-west-1` (mix:b200+h200, 285 g/kWh, 37.0 mg) | +58.7% | +39.6% |
| qwen/qwen3-32b | high | `deepinfra/fp8/flex` (h200, 394 g/kWh, 31.1 mg) | `siliconflow/fp8` (mix:b200+h100, 506 g/kWh, 43.4 mg) | +28.3% | +20.1% |
| qwen/qwen3.5-397b-a17b | high | `parasail/fp8` (mix:b200+h200, 346 g/kWh, 96.9 mg) | `alibaba` (mix:h100+h200, 606 g/kWh, 253.0 mg) | +61.7% | +58.7% |
| z-ai/glm-5 | high | `siliconflow/fp8` (mix:b200+h200, 506 g/kWh, 566.2 mg) | `amazon-bedrock` (mix:b200+h200, 438 g/kWh, 490.2 mg) | -15.5% | +5.6% |

## 3. Full task carbon vs. cheapest (`:floor`) per model (`strategy='high'`)

| Model | Endpoints (pinned) | Abstain (tie-set) | Full-carbon pick | Mid / High mg | $/1k reqs | Cheapest (`:floor`) | Mid / High mg | $/1k reqs | Attributed mid diff | Cost delta |
|---|---:|---|---|---:|---:|---|---:|---:|---:|---:|
| `deepseek/deepseek-chat` | 3 (1) | yes (2/3) | `deepinfra/fp4/flex` | 272.7 / 639.5 | $0.740 | `deepinfra/fp4/flex` | 272.7 / 639.5 | $0.740 | 0.0% (same) | 0.0% |
| `deepseek/deepseek-r1-0528` | 4 (1) | yes (3/4) | `deepinfra/fp4/flex` | 272.7 / 639.5 | $1.460 | `deepinfra/fp4/flex` | 272.7 / 639.5 | $1.460 | 0.0% (same) | 0.0% |
| `google/gemma-3-12b-it` | 4 (1) | no | `nextbit/int4` | 5.4 / 10.0 | $0.750 | `deepinfra/bf16/flex` | 17.6 / 46.4 | $0.120 | **+69.6%** | +525% |
| `google/gemma-3-27b-it` | 6 (1) | yes (6/6) | `nextbit/fp8` | 13.6 / 29.1 | $0.295 | `deepinfra/fp8/flex` | 25.6 / 60.7 | $0.160 | **+47.1%** | +84% |
| `meta-llama/llama-3.1-8b-instruct` | 4 (1) | yes (4/4) | `deepinfra/fp8` | 7.5 / 17.8 | $0.050 | `deepinfra/fp8` | 7.5 / 17.8 | $0.050 | 0.0% (same) | 0.0% |
| `meta-llama/llama-3.3-70b-instruct` | 7 (1) | yes (7/7) | `deepinfra/turbo` | 72.4 / 172.6 | $0.310 | `deepinfra/turbo` | 72.4 / 172.6 | $0.310 | 0.0% (same) | 0.0% |
| `meta-llama/llama-4-scout` | 3 (0) | yes (3/3) | `deepinfra/fp8/flex` | 65.1 / 180.0 | $0.240 | `deepinfra/fp8/flex` | 65.1 / 180.0 | $0.240 | 0.0% (same) | 0.0% |
| `mistralai/mistral-nemo` | 6 (2) | no | `mistral/eu` | 2.5 / 5.9 | $0.300 | `io-net/fp8` | 11.0 / 28.9 | $0.038 | **+77.2%** | +697% |
| `moonshotai/kimi-k2.5` | 2 (1) | yes (2/2) | `siliconflow/int4` | 338.8 / 647.0 | $2.000 | `siliconflow/int4` | 338.8 / 647.0 | $2.000 | 0.0% (same) | 0.0% |
| `openai/gpt-oss-120b` | 21 (2) | yes (15/21) | `nebius/fp4` | 15.3 / 59.9 | $0.525 | `near-ai/fp4` | 43.3 / 92.6 | $0.120 | **+64.7%** | +338% |
| `openai/gpt-oss-20b` | 11 (1) | yes (10/11) | `amazon-bedrock/eu-west-1` | 11.1 / 30.2 | $0.295 | `darkbloom/fp4` | 13.3 / 41.3 | $0.068 | **+16.7%** | +334% |
| `qwen/qwen-2.5-72b-instruct` | 2 (0) | yes (2/2) | `deepinfra/fp8/flex` | 75.2 / 179.2 | $0.592 | `deepinfra/fp8/flex` | 75.2 / 179.2 | $0.592 | 0.0% (same) | 0.0% |
| `qwen/qwen3-14b` | 4 (1) | yes (4/4) | `nextbit/int4` | 6.5 / 12.1 | $0.425 | `deepinfra/fp8/flex` | 14.0 / 33.2 | $0.240 | **+53.7%** | +77% |
| `qwen/qwen3-30b-a3b` | 3 (0) | yes (3/3) | `deepinfra/fp8/flex` | 19.4 / 53.8 | $0.344 | `deepinfra/fp8/flex` | 19.4 / 53.8 | $0.344 | 0.0% (same) | 0.0% |
| `qwen/qwen3-32b` | 5 (0) | yes (5/5) | `deepinfra/fp8/flex` | 31.1 / 73.5 | $0.208 | `deepinfra/fp8/flex` | 31.1 / 73.5 | $0.208 | 0.0% (same) | 0.0% |
| `qwen/qwen3.5-397b-a17b` | 7 (2) | yes (6/7) | `parasail/fp8` | 96.9 / 255.8 | $2.550 | `deepinfra/fp8/flex` | 110.3 / 261.7 | $1.740 | **+12.2%** | +47% |
| `z-ai/glm-5` | 5 (3) | yes (5/5) | `siliconflow/fp8` | 566.2 / 1122.8 | $2.700 | `streamlake/fp8` | 1279.8 / 2308.4 | $1.860 | **+55.8%** | +45% |

## 4. Key findings for carbon-aware routing

1. **Endpoint abstention dominates under today's disclosure (15/17 models):** Because OpenRouter providers rarely pin a single region or report metered per-endpoint energy or serving concurrency (which swings J/tok up to 32x in `arXiv:2608.06188`), paired uncertainty bands overlap across endpoints of the same model even after cancelling shared model/hardware error. Choosing a smaller/sparser model is currently a far more reliable lever than single-model endpoint routing, and this real-world abstention rate is the strongest empirical case for provider disclosure.
2. **Attribution, backfill, and demand signals (not physical abatement):** Ranking on average location-based grid intensity reallocates Scope 2 attribution; it does not guarantee physical system-wide emission reductions. On pre-provisioned third-party API capacity, steering requests to a cleaner endpoint can backfill other tenants onto dirtier capacity (`arXiv:2602.19310`), so API-level provider selection is best framed as a transparent **demand signal** rewarding disclosure rather than physical abatement. Conservative `high` differences are positive by construction (since `high` minimises that bound) and can carry significant price markups.
3. **Static geography vs. dynamic grid & carbon-blind default:** Comparing against static annual-mean placement separates permanent geography/hardware gains from live hourly grid dynamics (in offline snapshot mode, static annual-mean matches 0% disagreement by construction; run without `--offline` to measure live hourly deltas). Comparing against the equal-weight mean across active endpoints approximates OpenRouter's carbon-blind default load balancing.
4. **Grid-only vs. full task carbon:** Where a model is served across heterogeneous hardware fleets or quantizations (e.g. FP4 on Blackwell/GB200 vs. BF16/FP8 on Hopper/MI300X), ranking on `PUE x grid intensity` alone misses 2-4x IT energy differences.
5. **Session cache stickiness & telemetry gaps (`:nitro` / latency):** Switching providers mid-conversation forfeits warm prompt caches (raising turn emissions +126% to +632% in `arXiv:2610.35230`; pass `--current-provider` with `--cached-tokens` to price cold-prefill penalties). OpenRouter's public `/endpoints` response also frequently returns `null` for `throughput_last_30m` and `latency_last_30m`, meaning external customers cannot filter latency/throughput SLOs systematically without active probing or provider telemetry disclosure.
