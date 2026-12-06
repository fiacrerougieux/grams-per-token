# Router baseline audit: full task carbon vs. grid-only, price, and speed

*Generated: 2026-12-05 (`grams-per-token v0.3.0`) by `scripts/audit_router_baselines.py`.*
*Source: saved snapshot `openrouter_endpoints_snapshot.json` (fetched 2026-12-05), annual grid averages. Representative workload: `1500` prompt / `500` output tokens (operational CO2e).*

## 1. Executive summary

Across **17 live multi-endpoint open-weight models** (97 active endpoints on OpenRouter), we compare `router.py`'s full task-carbon ranking (`IT energy × PUE × grid intensity`) against three decision baselines: legacy grid-only ranking (`PUE × grid intensity`), cheapest endpoint (`:floor`), and fastest throughput (`:nitro`, when telemetry is exposed).

| Strategy | Baseline compared | Applicable models | Disagreement rate | Median mid CO2e saved (when disagree) | Median high CO2e saved (when disagree) | Median cost delta (when disagree) |
|---|---|---:|---:|---:|---:|---:|
| Conservative (`high`) | Grid-only (`PUE × I`) | 17 | **7/17 (41.2%)** | +24.6% | +42.7% | -49.1% |
| Conservative (`high`) | Cheapest (`:floor`) | 17 | **8/17 (47.1%)** | +40.5% | +38.9% | +102.5% |
| Conservative (`high`) | Fastest (`:nitro`) | 0 | — | — | — | — |
| Midpoint (`mid`) | Grid-only (`PUE × I`) | 17 | **2/17 (11.8%)** | +23.3% | +13.7% | +1.4% |
| Midpoint (`mid`) | Cheapest (`:floor`) | 17 | **7/17 (41.2%)** | +52.3% | +34.0% | +337.5% |
| Midpoint (`mid`) | Fastest (`:nitro`) | 0 | — | — | — | — |

## 2. Where full task carbon disagrees with grid-only (`PUE × I`)

Cases where hardware efficiency (e.g. Blackwell/GB200/FP4 vs. Hopper/BF16) or tighter energy uncertainty overrides a cleaner nominal electricity grid:

| Model | Strategy | Full-carbon winner (HW · grid·PUE · mid mg) | Grid-only winner (HW · grid·PUE · mid mg) | Mid CO2e saved | High CO2e saved |
|---|---|---|---|---:|---:|
| meta-llama/llama-3.1-8b-instruct | high | `deepinfra/fp8` (h200, 360 g/kWh, 10.3 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200, 474 g/kWh, 19.3 mg) | +46.7% | +42.7% |
| meta-llama/llama-3.3-70b-instruct | high | `deepinfra/turbo` (h200, 360 g/kWh, 70.1 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200, 474 g/kWh, 170.3 mg) | +58.8% | +61.0% |
| meta-llama/llama-3.3-70b-instruct | mid | `deepinfra/turbo` (h200, 360 g/kWh, 70.1 mg) | `akashml/fp8` (mix:b200+h100, 340 g/kWh, 72.0 mg) | +2.7% | +8.4% |
| moonshotai/kimi-k2.5 | high | `siliconflow/int4` (mix:b200+h200, 439 g/kWh, 391.9 mg) | `amazon-bedrock/us-east-2` (mix:b200+h200, 474 g/kWh, 422.6 mg) | +7.3% | +40.3% |
| openai/gpt-oss-120b | high | `nebius/fp4` (b200, 172 g/kWh, 15.1 mg) | `sambanova` (non_gpu, 244 g/kWh, 25.0 mg) | +39.7% | +47.7% |
| openai/gpt-oss-20b | high | `siliconflow/fp8` (mix:b200+h100, 439 g/kWh, 40.1 mg) | `amazon-bedrock/eu-west-1` (mix:h100+h200, 292 g/kWh, 38.8 mg) | -3.2% | +48.3% |
| openai/gpt-oss-20b | mid | `groq` (non_gpu, 389 g/kWh, 21.8 mg) | `amazon-bedrock/eu-west-1` (mix:h100+h200, 292 g/kWh, 38.8 mg) | +43.9% | +19.1% |
| qwen/qwen3-32b | high | `deepinfra/fp8/flex` (h200, 360 g/kWh, 28.8 mg) | `siliconflow/fp8` (mix:b200+h100, 439 g/kWh, 38.1 mg) | +24.6% | +21.1% |
| z-ai/glm-5 | high | `siliconflow/fp8` (mix:b200+h200, 439 g/kWh, 482.6 mg) | `amazon-bedrock` (mix:b200+h200, 401 g/kWh, 440.7 mg) | -9.5% | +12.2% |

## 3. Full task carbon vs. cheapest (`:floor`) per model (`strategy='high'`)

| Model | Endpoints (pinned) | Full-carbon pick | Mid / High mg | $/1k reqs | Cheapest (`:floor`) | Mid / High mg | $/1k reqs | Mid CO2e saved | Cost delta |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|
| `deepseek/deepseek-chat` | 3 (1) | `deepinfra/fp4/flex` | 331.4 / 770.3 | $0.740 | `deepinfra/fp4/flex` | 331.4 / 770.3 | $0.740 | 0.0% (same) | 0.0% |
| `deepseek/deepseek-r1-0528` | 4 (1) | `siliconflow/fp8` | 351.9 / 758.2 | $1.840 | `deepinfra/fp4/flex` | 331.4 / 770.3 | $1.460 | **-6.2%** | +26% |
| `google/gemma-3-12b-it` | 4 (1) | `nextbit/int4` | 11.0 / 31.5 | $0.750 | `deepinfra/bf16/flex` | 18.0 / 53.4 | $0.120 | **+39.0%** | +525% |
| `google/gemma-3-27b-it` | 6 (1) | `nextbit/fp8` | 14.2 / 37.6 | $0.295 | `deepinfra/fp8/flex` | 24.5 / 66.9 | $0.160 | **+42.1%** | +84% |
| `meta-llama/llama-3.1-8b-instruct` | 4 (1) | `deepinfra/fp8` | 10.3 / 32.9 | $0.050 | `deepinfra/fp8` | 10.3 / 32.9 | $0.050 | 0.0% (same) | 0.0% |
| `meta-llama/llama-3.3-70b-instruct` | 7 (1) | `deepinfra/turbo` | 70.1 / 194.1 | $0.310 | `deepinfra/turbo` | 70.1 / 194.1 | $0.310 | 0.0% (same) | 0.0% |
| `meta-llama/llama-4-scout` | 3 (0) | `deepinfra/fp8/flex` | 61.9 / 162.1 | $0.240 | `deepinfra/fp8/flex` | 61.9 / 162.1 | $0.240 | 0.0% (same) | 0.0% |
| `mistralai/mistral-nemo` | 6 (2) | `mistral/eu` | 2.8 / 8.0 | $0.300 | `io-net/fp8` | 14.6 / 48.6 | $0.038 | **+80.7%** | +697% |
| `moonshotai/kimi-k2.5` | 2 (1) | `siliconflow/int4` | 391.9 / 791.8 | $2.000 | `siliconflow/int4` | 391.9 / 791.8 | $2.000 | 0.0% (same) | 0.0% |
| `openai/gpt-oss-120b` | 21 (2) | `nebius/fp4` | 15.1 / 52.9 | $0.525 | `near-ai/fp4` | 43.6 / 80.1 | $0.120 | **+65.5%** | +338% |
| `openai/gpt-oss-20b` | 11 (1) | `siliconflow/fp8` | 40.1 / 60.8 | $0.150 | `darkbloom/fp4` | 44.6 / 95.9 | $0.068 | **+10.2%** | +121% |
| `qwen/qwen-2.5-72b-instruct` | 2 (0) | `deepinfra/fp8/flex` | 72.5 / 200.1 | $0.592 | `deepinfra/fp8/flex` | 72.5 / 200.1 | $0.592 | 0.0% (same) | 0.0% |
| `qwen/qwen3-14b` | 4 (1) | `nextbit/int4` | 12.5 / 34.7 | $0.425 | `deepinfra/fp8/flex` | 15.4 / 45.0 | $0.240 | **+18.5%** | +77% |
| `qwen/qwen3-30b-a3b` | 3 (0) | `deepinfra/fp8/flex` | 38.7 / 84.4 | $0.344 | `deepinfra/fp8/flex` | 38.7 / 84.4 | $0.344 | 0.0% (same) | 0.0% |
| `qwen/qwen3-32b` | 5 (0) | `deepinfra/fp8/flex` | 28.8 / 76.9 | $0.208 | `deepinfra/fp8/flex` | 28.8 / 76.9 | $0.208 | 0.0% (same) | 0.0% |
| `qwen/qwen3.5-397b-a17b` | 7 (2) | `deepinfra/fp8/flex` | 99.0 / 220.8 | $1.740 | `deepinfra/fp8/flex` | 99.0 / 220.8 | $1.740 | 0.0% (same) | 0.0% |
| `z-ai/glm-5` | 5 (3) | `siliconflow/fp8` | 482.6 / 949.5 | $2.700 | `streamlake/fp8` | 1257.4 / 2267.9 | $1.860 | **+61.6%** | +45% |

## 4. Key findings for carbon-aware routing

1. **Grid-only vs. full task carbon:** Where a model is served across heterogeneous hardware fleets or quantizations (e.g. FP4 on Blackwell/GB200 vs. BF16/FP8 on Hopper/MI300X, or non-GPU proxies with wide bands), ranking on `PUE × grid intensity` alone misses 2–4× IT energy differences and picks a higher-carbon endpoint.
2. **Price vs. carbon (`:floor` baseline):** Cheapest endpoints on OpenRouter are frequently unpinned multi-region or high-intensity pools, whereas full-carbon routing favors pinned clean-grid or efficient-hardware endpoints—at a measurable, model-dependent cost delta.
3. **Telemetry gap (`:nitro` / latency):** OpenRouter's public `/endpoints` response frequently returns `null` for `throughput_last_30m` and `latency_last_30m`, meaning external customers cannot compare speed vs. carbon systematically without active probing or provider telemetry disclosure.
