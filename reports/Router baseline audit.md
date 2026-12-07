# Router baseline audit: full task carbon vs. grid-only, price, and speed

*Generated: 2026-12-07 (`grams-per-token v0.3.0`) by `scripts/audit_router_baselines.py`.*
*Source: saved snapshot `openrouter_endpoints_snapshot.json` (fetched 2026-12-05), annual grid averages. Representative workload: `1500` prompt / `500` output tokens (operational CO2e).*

## 1. Executive summary

Across **17 live multi-endpoint open-weight models** (97 active endpoints on OpenRouter), we compare `router.py`'s full attributed task-carbon ranking (`IT energy x PUE x harmonised lifecycle grid intensity`) against three decision baselines: legacy grid-only ranking (`PUE x grid intensity`), cheapest endpoint (`:floor`), and fastest throughput (`:nitro`, when telemetry is exposed).

> **Disclosure uncertainty & abstention finding:** Under today's provider disclosure, the top-ranked endpoint's paired uncertainty band overlaps at least one alternative (`P < 85%`) on **16/17 models (94.1%)** (`high` strategy; full `[low, high]` intervals overlap every alternative on **17/17** models). All percentage differences below are **location-based attributed Scope 2 differences**, not guaranteed physical abatement.

| Strategy | Baseline compared | Applicable models | Disagreement rate | Median attributed mid CO2e diff (when disagree) | Median attributed high CO2e diff (when disagree) | Median cost delta (when disagree) |
|---|---|---:|---:|---:|---:|---:|
| Conservative (`high`) | Grid-only (`PUE x I`) | 17 | **9/17 (52.9%)** | +41.5% | +39.7% | -17.8% |
| Conservative (`high`) | Cheapest (`:floor`) | 17 | **9/17 (52.9%)** | +44.2% | +35.4% | +84.4% |
| Conservative (`high`) | Fastest (`:nitro`) | 0 | - | - | - | - |
| Midpoint (`mid`) | Grid-only (`PUE x I`) | 17 | **1/17 (5.9%)** | +30.0% | +8.5% | +47.5% |
| Midpoint (`mid`) | Cheapest (`:floor`) | 17 | **10/17 (58.8%)** | +41.0% | +30.4% | +84.1% |
| Midpoint (`mid`) | Fastest (`:nitro`) | 0 | - | - | - | - |

## 2. Where full task carbon disagrees with grid-only (`PUE x I`)

Cases where hardware efficiency (e.g. Blackwell/GB200/FP4 vs. Hopper/BF16) or tighter energy uncertainty overrides a cleaner nominal electricity grid:

| Model | Strategy | Full-carbon pick (HW · grid·PUE · mid mg) | Grid-only pick (HW · grid·PUE · mid mg) | Attributed mid diff | Attributed high diff |
|---|---|---|---|---:|---:|
| deepseek/deepseek-chat | high | `deepinfra/fp4/flex` (mix:b200+h200, 394 g/kWh, 362.8 mg) | `streamlake` (h800, 641 g/kWh, 916.9 mg) | +60.4% | +60.7% |
| meta-llama/llama-3.1-8b-instruct | high | `deepinfra/fp8` (h200, 394 g/kWh, 11.3 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200, 473 g/kWh, 19.3 mg) | +41.5% | +34.4% |
| meta-llama/llama-3.3-70b-instruct | high | `deepinfra/turbo` (h200, 394 g/kWh, 76.8 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200, 473 g/kWh, 170.1 mg) | +54.9% | +55.0% |
| moonshotai/kimi-k2.5 | high | `siliconflow/int4` (mix:b200+h200, 506 g/kWh, 451.7 mg) | `amazon-bedrock/us-east-2` (mix:b200+h200, 473 g/kWh, 422.1 mg) | -7.0% | +30.6% |
| openai/gpt-oss-120b | high | `nebius/fp4` (b200, 172 g/kWh, 15.1 mg) | `amazon-bedrock/eu-west-1` (mix:b200+h200, 292 g/kWh, 37.4 mg) | +59.8% | +41.2% |
| openai/gpt-oss-20b | high | `siliconflow/fp8` (mix:b200+h100, 506 g/kWh, 46.2 mg) | `amazon-bedrock/eu-west-1` (mix:h100+h200, 292 g/kWh, 38.8 mg) | -18.9% | +39.7% |
| openai/gpt-oss-20b | mid | `groq` (non_gpu, 485 g/kWh, 27.2 mg) | `amazon-bedrock/eu-west-1` (mix:h100+h200, 292 g/kWh, 38.8 mg) | +30.0% | +8.5% |
| qwen/qwen3-32b | high | `deepinfra/fp8/flex` (h200, 394 g/kWh, 31.5 mg) | `siliconflow/fp8` (mix:b200+h100, 506 g/kWh, 44.0 mg) | +28.3% | +21.7% |
| qwen/qwen3.5-397b-a17b | high | `parasail/fp8` (mix:b200+h200, 346 g/kWh, 95.2 mg) | `alibaba` (mix:h100+h200, 606 g/kWh, 248.5 mg) | +61.7% | +58.7% |
| z-ai/glm-5 | high | `siliconflow/fp8` (mix:b200+h200, 506 g/kWh, 556.3 mg) | `amazon-bedrock` (mix:b200+h200, 438 g/kWh, 481.6 mg) | -15.5% | +5.5% |

## 3. Full task carbon vs. cheapest (`:floor`) per model (`strategy='high'`)

| Model | Endpoints (pinned) | Abstain (tie-set) | Full-carbon pick | Mid / High mg | $/1k reqs | Cheapest (`:floor`) | Mid / High mg | $/1k reqs | Attributed mid diff | Cost delta |
|---|---:|---|---|---:|---:|---|---:|---:|---:|---:|
| `deepseek/deepseek-chat` | 3 (1) | yes (3/3) | `deepinfra/fp4/flex` | 362.8 / 894.2 | $0.740 | `deepinfra/fp4/flex` | 362.8 / 894.2 | $0.740 | 0.0% (same) | 0.0% |
| `deepseek/deepseek-r1-0528` | 4 (1) | yes (4/4) | `siliconflow/fp8` | 405.7 / 880.1 | $1.840 | `deepinfra/fp4/flex` | 362.8 / 894.2 | $1.460 | **-11.8%** | +26% |
| `google/gemma-3-12b-it` | 4 (1) | yes (4/4) | `nextbit/int4` | 11.0 / 31.5 | $0.750 | `deepinfra/bf16/flex` | 19.7 / 61.3 | $0.120 | **+44.2%** | +525% |
| `google/gemma-3-27b-it` | 6 (1) | yes (6/6) | `nextbit/fp8` | 14.2 / 37.6 | $0.295 | `deepinfra/fp8/flex` | 26.9 / 77.0 | $0.160 | **+47.1%** | +84% |
| `meta-llama/llama-3.1-8b-instruct` | 4 (1) | yes (4/4) | `deepinfra/fp8` | 11.3 / 37.6 | $0.050 | `deepinfra/fp8` | 11.3 / 37.6 | $0.050 | 0.0% (same) | 0.0% |
| `meta-llama/llama-3.3-70b-instruct` | 7 (1) | yes (7/7) | `deepinfra/turbo` | 76.8 / 223.2 | $0.310 | `deepinfra/turbo` | 76.8 / 223.2 | $0.310 | 0.0% (same) | 0.0% |
| `meta-llama/llama-4-scout` | 3 (0) | yes (3/3) | `deepinfra/fp8/flex` | 67.8 / 186.9 | $0.240 | `deepinfra/fp8/flex` | 67.8 / 186.9 | $0.240 | 0.0% (same) | 0.0% |
| `mistralai/mistral-nemo` | 6 (2) | no | `mistral/eu` | 2.8 / 8.0 | $0.300 | `io-net/fp8` | 14.0 / 47.7 | $0.038 | **+80.0%** | +697% |
| `moonshotai/kimi-k2.5` | 2 (1) | yes (2/2) | `siliconflow/int4` | 451.7 / 919.7 | $2.000 | `siliconflow/int4` | 451.7 / 919.7 | $2.000 | 0.0% (same) | 0.0% |
| `openai/gpt-oss-120b` | 21 (2) | yes (16/21) | `nebius/fp4` | 15.1 / 59.0 | $0.525 | `near-ai/fp4` | 42.7 / 91.2 | $0.120 | **+64.7%** | +338% |
| `openai/gpt-oss-20b` | 11 (1) | yes (11/11) | `siliconflow/fp8` | 46.2 / 70.9 | $0.150 | `darkbloom/fp4` | 43.7 / 106.4 | $0.068 | **-5.7%** | +121% |
| `qwen/qwen-2.5-72b-instruct` | 2 (0) | yes (2/2) | `deepinfra/fp8/flex` | 79.4 / 230.2 | $0.592 | `deepinfra/fp8/flex` | 79.4 / 230.2 | $0.592 | 0.0% (same) | 0.0% |
| `qwen/qwen3-14b` | 4 (1) | yes (4/4) | `nextbit/int4` | 12.5 / 34.7 | $0.425 | `deepinfra/fp8/flex` | 16.8 / 51.6 | $0.240 | **+25.6%** | +77% |
| `qwen/qwen3-30b-a3b` | 3 (0) | yes (3/3) | `deepinfra/fp8/flex` | 42.4 / 98.4 | $0.344 | `deepinfra/fp8/flex` | 42.4 / 98.4 | $0.344 | 0.0% (same) | 0.0% |
| `qwen/qwen3-32b` | 5 (0) | yes (5/5) | `deepinfra/fp8/flex` | 31.5 / 88.6 | $0.208 | `deepinfra/fp8/flex` | 31.5 / 88.6 | $0.208 | 0.0% (same) | 0.0% |
| `qwen/qwen3.5-397b-a17b` | 7 (2) | yes (6/7) | `parasail/fp8` | 95.2 / 251.3 | $2.550 | `deepinfra/fp8/flex` | 108.4 / 257.1 | $1.740 | **+12.2%** | +47% |
| `z-ai/glm-5` | 5 (3) | yes (5/5) | `siliconflow/fp8` | 556.3 / 1103.1 | $2.700 | `streamlake/fp8` | 1257.4 / 2267.9 | $1.860 | **+55.8%** | +45% |

## 4. Key findings for carbon-aware routing

1. **Endpoint abstention dominates under today's disclosure (16/17 models):** Because OpenRouter providers rarely pin a single region or report metered per-endpoint energy, uncertainty bands overlap across endpoints of the same model. Choosing a smaller/sparser model is currently a far more reliable lever than single-model endpoint routing, and this real-world abstention rate is the strongest empirical case for provider disclosure.
2. **Attribution vs. physical abatement:** Ranking on average location-based grid intensity reallocates Scope 2 attribution; it does not guarantee physical system-wide emission reductions without marginal/consequential signals or operator capacity control. Furthermore, conservative `high` differences are positive by construction (since `high` minimises that bound) and can carry significant price markups.
3. **Grid-only vs. full task carbon:** Where a model is served across heterogeneous hardware fleets or quantizations (e.g. FP4 on Blackwell/GB200 vs. BF16/FP8 on Hopper/MI300X), ranking on `PUE x grid intensity` alone misses 2-4x IT energy differences.
4. **Telemetry gap (`:nitro` / latency):** OpenRouter's public `/endpoints` response frequently returns `null` for `throughput_last_30m` and `latency_last_30m`, meaning external customers cannot compare speed vs. carbon systematically without active probing or provider telemetry disclosure.
