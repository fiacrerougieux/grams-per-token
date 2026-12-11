# Router baseline audit: full task carbon vs. grid-only, price, and speed

*Generated: 2026-12-11 (`grams-per-token v0.3.0`) by `scripts/audit_router_baselines.py`.*
*Source: saved snapshot `openrouter_endpoints_snapshot.json` (fetched 2026-12-05), annual grid averages. Representative workload: `1500` prompt / `500` output tokens (operational CO2e).*
*Replay: `python3 scripts/audit_router_baselines.py --verify` rebuilds these numbers offline from `Router baseline audit.manifest.json` (input hashes, code revision, result digest).*

## 1. Executive summary

Across **17 live multi-endpoint open-weight models** (97 active endpoints on OpenRouter), we compare `router.py`'s full attributed task-carbon ranking (`IT energy x PUE x harmonised lifecycle grid intensity`) against five decision baselines: legacy grid-only ranking (`PUE x grid intensity`), static annual-mean placement, carbon-blind default (equal-weight mean across active endpoints), cheapest endpoint (`:floor`), and fastest throughput (`:nitro`, when telemetry is exposed).

> **Disclosure uncertainty & abstention finding:** Under today's provider disclosure, the top-ranked endpoint's paired uncertainty band overlaps at least one alternative (`P < 85%`) on **15/17 models (88.2%)** (`high` strategy; full `[low, high]` intervals overlap every alternative on **17/17** models). All percentage differences below are **location-based attributed Scope 2 differences**, not guaranteed physical abatement.

| Strategy | Baseline compared | Applicable models | Disagreement rate | Median attributed mid CO2e diff (when disagree) | Median attributed high CO2e diff (when disagree) | Median cost delta (when disagree) |
|---|---|---:|---:|---:|---:|---:|
| Conservative (`high`) | Grid-only (`PUE x I`) | 17 | **9/17 (52.9%)** | +39.8% | +45.4% | -17.8% |
| Conservative (`high`) | Static annual-mean placement | 17 | **0/17 (0.0%)** | +0.0% | +0.0% | - |
| Conservative (`high`) | Carbon-blind default (equal-weight mean) | 17 | **14/17 (82.4%)** | +46.8% | +53.3% | +3.0% |
| Conservative (`high`) | Cheapest (`:floor`) | 17 | **8/17 (47.1%)** | +54.0% | +53.1% | +209.1% |
| Conservative (`high`) | Fastest (`:nitro`) | 0 | - | - | - | - |
| Midpoint (`mid`) | Grid-only (`PUE x I`) | 17 | **2/17 (11.8%)** | +16.6% | +34.2% | -14.8% |
| Midpoint (`mid`) | Static annual-mean placement | 17 | **0/17 (0.0%)** | +0.0% | +0.0% | - |
| Midpoint (`mid`) | Carbon-blind default (equal-weight mean) | 17 | **14/17 (82.4%)** | +47.4% | +53.3% | +3.0% |
| Midpoint (`mid`) | Cheapest (`:floor`) | 17 | **9/17 (52.9%)** | +55.8% | +35.1% | +87.5% |
| Midpoint (`mid`) | Fastest (`:nitro`) | 0 | - | - | - | - |

## 2. Where full task carbon disagrees with grid-only (`PUE x I`)

Cases where hardware efficiency (e.g. Blackwell/GB200/FP4 vs. Hopper/BF16) or tighter energy uncertainty overrides a cleaner nominal electricity grid:

| Model | Strategy | Full-carbon pick (HW · grid·PUE · mid mg) | Grid-only pick (HW · grid·PUE · mid mg) | Attributed mid diff | Attributed high diff |
|---|---|---|---|---:|---:|
| deepseek/deepseek-chat | high | `deepinfra/fp4/flex` (mix:b200+h200, 394 g/kWh, 241.6 mg) | `streamlake` (h800, 641 g/kWh, 911.2 mg) | +73.5% | +76.0% |
| deepseek/deepseek-r1-0528 | high | `deepinfra/fp4/flex` (mix:b200+h200, 394 g/kWh, 241.6 mg) | `siliconflow/fp8` (mix:b200+h200, 506 g/kWh, 401.1 mg) | +39.8% | +45.4% |
| meta-llama/llama-3.1-8b-instruct | high | `deepinfra/fp8` (h200, 394 g/kWh, 9.6 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200+trainium2+trainium3, 473 g/kWh, 16.0 mg) | +39.8% | +42.0% |
| meta-llama/llama-3.3-70b-instruct | high | `deepinfra/turbo` (h200, 394 g/kWh, 67.8 mg) | `amazon-bedrock/us-east-1` (mix:h100+h200+trainium2+trainium3, 473 g/kWh, 120.0 mg) | +43.5% | +45.7% |
| moonshotai/kimi-k2.5 | high | `siliconflow/int4` (mix:b200+h200, 506 g/kWh, 292.6 mg) | `amazon-bedrock/us-east-2` (mix:b200+h200+trainium2+trainium3, 473 g/kWh, 364.9 mg) | +19.8% | +43.5% |
| moonshotai/kimi-k2.5 | mid | `siliconflow/int4` (mix:b200+h200, 506 g/kWh, 292.6 mg) | `amazon-bedrock/us-east-2` (mix:b200+h200+trainium2+trainium3, 473 g/kWh, 364.9 mg) | +19.8% | +43.5% |
| openai/gpt-oss-120b | high | `nebius/fp4` (b200, 172 g/kWh, 14.5 mg) | `amazon-bedrock/eu-west-1` (mix:b200+h200+trainium2+trainium3, 285 g/kWh, 56.2 mg) | +74.2% | +55.5% |
| qwen/qwen3-32b | high | `deepinfra/fp8/flex` (h200, 394 g/kWh, 34.2 mg) | `siliconflow/fp8` (mix:b200+h100, 506 g/kWh, 47.7 mg) | +28.3% | +19.3% |
| qwen/qwen3.5-397b-a17b | high | `parasail/fp8` (mix:b200+h200, 346 g/kWh, 96.1 mg) | `alibaba` (mix:h100+h200, 606 g/kWh, 250.9 mg) | +61.7% | +59.9% |
| z-ai/glm-5 | high | `siliconflow/fp8` (mix:b200+h200, 506 g/kWh, 439.0 mg) | `amazon-bedrock` (mix:b200+h200+trainium2+trainium3, 438 g/kWh, 507.3 mg) | +13.5% | +24.9% |
| z-ai/glm-5 | mid | `siliconflow/fp8` (mix:b200+h200, 506 g/kWh, 439.0 mg) | `amazon-bedrock` (mix:b200+h200+trainium2+trainium3, 438 g/kWh, 507.3 mg) | +13.5% | +24.9% |

## 3. Full task carbon vs. cheapest (`:floor`) per model (`strategy='high'`)

| Model | Endpoints (pinned) | Abstain (tie-set) | Full-carbon pick | Mid / High mg | $/1k reqs | Cheapest (`:floor`) | Mid / High mg | $/1k reqs | Attributed mid diff | Cost delta |
|---|---:|---|---|---:|---:|---|---:|---:|---:|---:|
| `deepseek/deepseek-chat` | 3 (1) | yes (2/3) | `deepinfra/fp4/flex` | 241.6 / 918.8 | $0.740 | `deepinfra/fp4/flex` | 241.6 / 918.8 | $0.740 | 0.0% (same) | 0.0% |
| `deepseek/deepseek-r1-0528` | 4 (1) | yes (3/4) | `deepinfra/fp4/flex` | 241.6 / 918.8 | $1.460 | `deepinfra/fp4/flex` | 241.6 / 918.8 | $1.460 | 0.0% (same) | 0.0% |
| `google/gemma-3-12b-it` | 4 (1) | no | `nextbit/int4` | 7.1 / 12.1 | $0.750 | `deepinfra/bf16/flex` | 20.6 / 49.3 | $0.120 | **+65.3%** | +525% |
| `google/gemma-3-27b-it` | 6 (1) | yes (6/6) | `nextbit/fp8` | 15.4 / 30.3 | $0.295 | `deepinfra/fp8/flex` | 29.1 / 64.3 | $0.160 | **+47.1%** | +84% |
| `meta-llama/llama-3.1-8b-instruct` | 4 (1) | yes (4/4) | `deepinfra/fp8` | 9.6 / 20.6 | $0.050 | `deepinfra/fp8` | 9.6 / 20.6 | $0.050 | 0.0% (same) | 0.0% |
| `meta-llama/llama-3.3-70b-instruct` | 7 (1) | yes (7/7) | `deepinfra/turbo` | 67.8 / 154.3 | $0.310 | `deepinfra/turbo` | 67.8 / 154.3 | $0.310 | 0.0% (same) | 0.0% |
| `meta-llama/llama-4-scout` | 3 (0) | yes (3/3) | `deepinfra/fp8/flex` | 62.7 / 172.5 | $0.240 | `deepinfra/fp8/flex` | 62.7 / 172.5 | $0.240 | 0.0% (same) | 0.0% |
| `mistralai/mistral-nemo` | 6 (2) | no | `mistral/eu` | 2.8 / 6.1 | $0.300 | `io-net/fp8` | 13.4 / 32.4 | $0.038 | **+78.9%** | +697% |
| `moonshotai/kimi-k2.5` | 2 (1) | yes (2/2) | `siliconflow/int4` | 292.6 / 823.7 | $2.000 | `siliconflow/int4` | 292.6 / 823.7 | $2.000 | 0.0% (same) | 0.0% |
| `openai/gpt-oss-120b` | 21 (2) | yes (16/21) | `nebius/fp4` | 14.5 / 82.7 | $0.525 | `near-ai/fp4` | 43.6 / 127.5 | $0.120 | **+66.7%** | +338% |
| `openai/gpt-oss-20b` | 11 (1) | yes (9/11) | `amazon-bedrock/eu-west-1` | 11.5 / 32.5 | $0.295 | `darkbloom/fp4` | 14.5 / 44.3 | $0.068 | **+20.4%** | +334% |
| `qwen/qwen-2.5-72b-instruct` | 2 (0) | yes (2/2) | `deepinfra/fp8/flex` | 70.1 / 159.9 | $0.592 | `deepinfra/fp8/flex` | 70.1 / 159.9 | $0.592 | 0.0% (same) | 0.0% |
| `qwen/qwen3-14b` | 4 (1) | yes (4/4) | `nextbit/int4` | 7.8 / 13.5 | $0.425 | `deepinfra/fp8/flex` | 16.3 / 35.8 | $0.240 | **+52.2%** | +77% |
| `qwen/qwen3-30b-a3b` | 3 (0) | yes (3/3) | `deepinfra/fp8/flex` | 20.0 / 53.7 | $0.344 | `deepinfra/fp8/flex` | 20.0 / 53.7 | $0.344 | 0.0% (same) | 0.0% |
| `qwen/qwen3-32b` | 5 (0) | yes (5/5) | `deepinfra/fp8/flex` | 34.2 / 76.2 | $0.208 | `deepinfra/fp8/flex` | 34.2 / 76.2 | $0.208 | 0.0% (same) | 0.0% |
| `qwen/qwen3.5-397b-a17b` | 7 (2) | yes (7/7) | `parasail/fp8` | 96.1 / 431.5 | $2.550 | `deepinfra/fp8/flex` | 109.4 / 460.4 | $1.740 | **+12.2%** | +47% |
| `z-ai/glm-5` | 5 (3) | yes (5/5) | `siliconflow/fp8` | 439.0 / 1457.8 | $2.700 | `streamlake/fp8` | 992.2 / 3129.9 | $1.860 | **+55.8%** | +45% |

## 4. Key findings for carbon-aware routing

1. **Endpoint abstention dominates under today's disclosure (15/17 models):** Because OpenRouter providers rarely pin a single region or report metered per-endpoint energy or serving concurrency (which swings J/tok up to 32x in `arXiv:2608.06188`), paired uncertainty bands overlap across endpoints of the same model even after cancelling shared model/hardware error. Choosing a smaller/sparser model is currently a far more reliable lever than single-model endpoint routing, and this real-world abstention rate is the strongest empirical case for provider disclosure.
2. **Attribution, backfill, and demand signals (not physical abatement):** Ranking on average location-based grid intensity reallocates Scope 2 attribution; it does not guarantee physical system-wide emission reductions. On pre-provisioned third-party API capacity, steering requests to a cleaner endpoint can backfill other tenants onto dirtier capacity (`arXiv:2602.19310`), so API-level provider selection is best framed as a transparent **demand signal** rewarding disclosure rather than physical abatement. Conservative `high` differences are positive by construction (since `high` minimises that bound) and can carry significant price markups.
3. **Static geography vs. dynamic grid & carbon-blind default:** Comparing against static annual-mean placement separates permanent geography/hardware gains from live hourly grid dynamics (in offline snapshot mode, static annual-mean matches 0% disagreement by construction; run without `--offline` to measure live hourly deltas). Comparing against the equal-weight mean across active endpoints approximates OpenRouter's carbon-blind default load balancing.
4. **Grid-only vs. full task carbon:** Where a model is served across heterogeneous hardware fleets or quantizations (e.g. FP4 on Blackwell/GB200 vs. BF16/FP8 on Hopper/MI300X), ranking on `PUE x grid intensity` alone misses 2-4x IT energy differences.
5. **Session cache stickiness & telemetry gaps (`:nitro` / latency):** Switching providers mid-conversation forfeits warm prompt caches (raising turn emissions +126% to +632% in `arXiv:2610.35230`; pass `--current-provider` with `--cached-tokens` to price cold-prefill penalties). OpenRouter's public `/endpoints` response also frequently returns `null` for `throughput_last_30m` and `latency_last_30m`, meaning external customers cannot filter latency/throughput SLOs systematically without active probing or provider telemetry disclosure.
