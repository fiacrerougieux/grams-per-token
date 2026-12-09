# Changelog

All notable changes to `grams-per-token` are documented in this file.

## Unreleased

- Page checked against practice for carbon calculators and interactive articles. The headline now leads with the typical spread (16-fold across the middle 80% of paths, 1.4 g to 22 g) and keeps 270-fold as the extreme. The everyday equivalents name their sources (EPA US car, 393 g per mile; Carbon Trust European streaming, about 55 g per hour). A scope line under them says what is counted and left out, with the data date. The forking-paths chart opens on "Same hardware, other grid". The UK reporting figure says it is relative to comparable EU firms. The equivalents are exposed as a table to screen readers, the A-against-B verdict is announced, and the driver bars carry text labels.

- Merged the site into one page. `docs/index.html` now opens with the interactive forking-paths chart, followed by everyday equivalents, the case for labels, the drivers and the tools (one call, compare, models, logs, location, endpoints), then the method appendix. `docs/calculator.html` redirects there, keeping its #anchors. The headline figures, equivalents, drivers and grid list are now computed from the calculator's own path model, so the headline reads 270-fold (0.23 g to 61 g) instead of the old overview's separate approximation (340-fold, 0.18 g). The grid-list note now says H200, the chip the typical path actually uses.

- Fixed the 64 findings of the repository audit (`reports/Repository audit 8ce09f0.md`):
  - **Energy:** the InferenceX 1k/1k and 8k/1k sweeps are blended log-linearly in prompt length, so energy no longer jumps at 4,000 input tokens. Measured p25–p75 spreads are widened to a 90% interval. Zero-valued endpoints survive the uncertainty combiner. The grid blend uses all four corners of its range.
  - **Footprint:** falls back to OpenAI-style `usage` fields, caps cached tokens at the prompt, leaves per-output-token figures undefined when there is no output, scores grid location in `data_quality`, records whether a grid factor was forecast or actual, and states the embodied infrastructure uplift and hardware lifetime. `CarbonOpenRouter.chat` validates its inputs before sending the request and wraps any error after it in `FootprintError`, so the response is never lost.
  - **Router:** quality and latency gates are applied jointly across all model–endpoint pairs, falling back to the fewest violations. Cache discounts and the incumbent provider apply only to the current model. Zones are counted once. The baseline says when it is unavailable, and savings are split into energy and grid/PUE parts. The confidence tie set reports which candidate beats the winner. The carbon-blind baseline disagrees only when expected carbon differs, so the router audit now shows 13–14 of 17 models instead of 17 of 17.
  - **Settlement:** replays the stored metric and embodied boundary, de-duplicates zones, refuses to settle unknown energy, and labels claims `forecast_replay` unless an execution record exists. The report says "physical load difference" instead of "directly verifiable energy cut".
  - **Grid:** zero readings are kept. Live and historical reads use separate cache keys, and live entries expire after 5 minutes. The region cache is validated and written atomically.
  - **Advisor (Python and web):** borrowed proxy quality scores are no longer used, only explicit session IDs group calls, the combined total includes trimmed agent turns, naive timestamps are read as UTC, nested `usage` and envelope JSON are parsed, and cost coverage is reported. The web comparator computes its probability from the totals it displays.
  - **Pareto study:** `data/pareto_results.json` is the single source for the report, the calculator and the advisor. Cost sources, usage coverage and a single-provider scenario label are reported, and zero-solve or empty samples no longer crash. MiniMax M2.5 is now 12.14 g per solved task.
  - **Validation and data:** the report generator writes the corrected speculative-decoding table. The held-out MoE fit recomputes host energy for each kappa. Every GPU count is kept, and bumps are flagged `non_monotonic` instead of being excluded. Refreshers refuse to overwrite a snapshot when requests fail (`--allow-partial` keeps the earlier entries). The volume estimator honours the requested prompt share.
  - **Tests:** `test_audit_fixes.py` and `test_browser_advisor.py` hold regression tests. The parity test passes named serving regimes and covers interactive, single-stream and agentic cases.

- Embodied emissions now include racks, networking and the data-centre building: GPU and host manufacturing is multiplied by 1.25–1.40 (mid 1.325, `INFRA_EMBODIED_UPLIFT_BAND`), following the corporate AI framework in arXiv:2608.06733. Google TPUs are left as they were, because their published LCA already covers host and data centre. Embodied is 2–4% of a typical result, so headline grams rise by under 1%.
- Each result is now split by token type: prompt, cached prompt, visible output and reasoning, in proportion to modelled energy (`Footprint.token_split_g`), and given in grams per million input and output tokens (`g_per_mtok`). The calculator shows the split under the result, and the parity test checks it against Python.
- Each result now says how reliable its range is: the energy range held the measured value in 78–93% of validation cases (`RANGE_COVERAGE`), shown in the CLI summary and under the calculator's result.
- Each footprint records its grid factors' basis, sources and years, and that grid losses are excluded (`grid_factor`), and scores each input's data quality from 1 to 5 (`data_quality`). The calculator states its factor sources and vintages. The README and calculator L.1801 statements gain allocation and data-quality lines.
- Stated how the method lines up with published standards, without changing any number. The README and the calculator's new "Standards" section map the estimate onto the Software Carbon Intensity formula (ISO/IEC 21031:2024; GSF SCI for AI): energy, grid intensity, embodied and functional unit, each tied to the code. Both say the result is SCI-aligned but not a conformant SCI score, because energy is modelled rather than measured. They also give a partial-compliance statement for ITU-T L.1801 (02/2026), listing the functional unit, boundary, data, uncertainty evidence and justified exceptions. The physical figure is now labelled location-based and the contracts view market-based and outside SCI, in the CLI and on the web; the overview footer links to the statement. Background: `reports/AI inference carbon standards.md`.
- Corrected the speculative-decoding ranges against arXiv:2610.40287. The paper's 54% single-stream median is the best scheme per model across 11 models, not an MTP result, and `reports/Model validation.md` §7e no longer labels it as dense MTP. MTP and EAGLE ranges now use only the paper's cells where that method was best, or bounds from them. The EAGLE range reaches above 1.0x at batch 64, because EAGLE3 costs energy on Qwen3-14B there. In the web A/B comparison, EAGLE's saving now depends on the speed setting (batch 8 for Live, batch 64 for Batch) instead of a fixed 28%. A test checks the web values against `speculative_decode_band`.
- Added a provider-contracts layer, kept apart from the estimate. Every figure stays location-based (the physical grid plus any reported on-site generation); PPAs and renewable certificates are never subtracted. The calculator's new "Provider contracts" panel and `token_carbon.py --claims` show what each provider's purchases would claim: an hourly-matched band for Google Cloud regions from Google's published carbon-free energy share (`data/google_cfe.json`, 2025, Apache-2.0, refreshed by `scripts/refresh_google_cfe.py`), and the annual claim as text for AWS, Azure, Crusoe and Nebius, never as 0 g. Thirteen providers in `data/provider_zones.json` gain a sourced `procurement` block. The calculator has a new method card and limits bullet, and the overview footer states the method. Tests check that the headline grams are identical with or without this data, the formula edges, Python/JS parity on two Google cases, and that "100% renewable" never appears without "annual" or "certificate". Background: `reports/Provider PPAs and renewable accounting.md`.
- Split the site. `docs/index.html` is now a one-page overview in a light editorial style: a forking-paths chart of one coding-agent task (0.18 g to 61 g CO2e), a short case for labelling AI emissions, the drivers ranked by how far each moves the total, a grid-region comparison, and links to the tools. The full calculator, A/B comparison, Pareto frontier, Reduction Advisor and router moved to `docs/calculator.html`; the parity test, constant sync and CI now target it.
- Added a single icon set (24px grid, 1.5px stroke, always beside a text label) to the overview's navigation, chart stages, path labels, drivers and tools.
- Added everyday equivalents under the overview chart: each total shown as metres driven in an average petrol car (EPA, 393 g CO2e per mile) and minutes of video streaming (Carbon Trust, about 55 g per hour in Europe).
- Added a forking-paths hero graphic to the web page. It traces one 40-turn coding-agent task through serving, chip (GPUs and Groq, Cerebras, SambaNova, Tenstorrent), facility, grid region and on-site power to grams of CO2e, with A/B paired comparison. Serving and PUE factors in it are illustrative.
- Added an Open Electricity backend to `grid.py` for live 5-minute Australian grid intensity (NEM regions and WA), using the newest slot with rooftop solar reported.
- Added the other Australian grids (VIC, QLD, SA, WA SWIS, TAS, NT) to the annual fallbacks from DCCEEW NGA Factors 2025 Table 1, harmonised to lifecycle basis.
- Added the Reduction Advisor, quality-floored multi-model routing, and historical settlement of routing decisions.
- Fixed speculative decoding so it preserves prefill energy. Added sliding-window KV accounting to the Python and web calculators.
- Added public-data tools for OpenRouter rankings, Epoch fleet priors, and EIA generator proximity checks.
- Updated validation to compare SIMPLE's model estimates through the production estimator and to state the scope of the Gemini, Mistral, and Epoch anchors.

## [0.3.0] - 2026-12-05

### Added
- **ML.ENERGY v3 dense calibration anchor (`data/mlenergy_v3.json`, `scripts/refresh_mlenergy.py`):**
  - Vendored 453 Apache-2.0 GPU-measured steady-state sweeps (`H100` & `B200`) across 10 dense models (`8B` to `405B`) and 8 MoE models from `ml-energy/leaderboard@2bdd007`, with optional `--with-hf-prompts` hook for gated `prompt_tokens`.
  - Replaced EcoLogits dense decode (`0.52–2.54×` size-dependent bias) with the measured two-term weight-read + per-token model (`0.203·P·bytes_pp/B + 0.00566·P` J/tok on H100, `B = 64`, band `16–256`, fit residual `0.75–1.35×`, normalized to ML.ENERGY reference context `500` tokens). GPU count now drives host power and embodied carbon only. EcoLogits remains as Tier-5 fallback for non-GPU and `<7B` models.
- **Routing-aware MoE weight reads & FP4-on-Hopper penalty (`token_carbon.py`, `data/provider_hardware.json`):**
  - Added `MOE_ROUTING` verified directly from primary HuggingFace `config.json` files (14 MoE architectures), `moe_weight_gb`, and `moe_decode_j_raw` (`B_eff = 1.44·B^0.62` skewed mid, uniform routing upper band).
  - Replaced Tier-3 heuristic `0.7·act + 0.3·tot` transfer with the routing-aware two-term ratio, and calibrated Tier-4 MoE `KAPPA_MOE_GPU = 3.9` strictly at matched interactivity (`60 tok/s/user`, `log-SD <= 0.40`).
  - Applied `FP4_EMULATION_PENALTY_BAND = (1.30, 1.60, 1.90)` in `_hw_mult` when `<=4`-bit checkpoints run on non-FP4-native GPUs (Hopper/CDNA3).
- **MLPerf Inference Power floor & InferenceX Llama-3.3-70B TDP bridge:**
  - Vendored `data/mlperf_power.json` (`scripts/refresh_mlperf.py`, 12 audited whole-node AC wall-power rows from MLCommons v5.0 & v5.1, Apache-2.0) and added `test_mlperf_node_ac_floor`.
  - Added `Llama-3.3-70B-Instruct-FP8` (`basis: "gpu_tdp_provisioned"`, `measured_to_tdp = [0.70, 0.80, 0.95]`) to `data/inferencex_power.json` and fixed `Qwen-3.5-397B-A17B` `xAxis.mode == "e2e"` conversion (`1000 / e2el_s`) in `scripts/refresh_inferencex.py`.
- **Expanded dense catalog & HTML calculator parity:**
  - Added `qwen/qwen3-8b`, `qwen/qwen3-14b`, `google/gemma-3-12b-it`, `mistralai/mistral-7b-instruct`, `mistralai/mistral-nemo`, and `google/gemma-2-9b-it` to `MODELS`, synced `docs/index.html`, and expanded `data/calculator_parity_cases.json` to 17 cases (`<1%` tolerance).

## [0.2.0] - 2026-12-04

### Added
- **Hardware-aware 5-tier energy pipeline (`token_carbon.py`, `data/provider_hardware.json`):**
  - Tier 1 exact single-GPU InferenceX lookup at `p50` (`p25–p75` interquartile band), Tier 2 nearest-GPU cross-GPU multiplier scaling at the same `p50` basis, Tier 3 same-architecture MoE interpolation, Tier 4 parametric EcoLogits + FLOP prefill × hardware multiplier, Tier 5 non-GPU widened H100 proxy. Quantile-binned median speed curves (`curve_it` / `curve_gpu`) are evaluated only as read-only `streamed_speed_sensitivity_j` on streamed calls.
  - CLI `--hardware` and `footprint(..., hardware=...)` override (`h100`, `h800`, `h200`, `b200`, `b300`, `gb200`, `gb300`, `mi355x`, `mi300x`, `mi325x`).
  - Manual offline refresh helper `scripts/refresh_inferencex.py` (stdlib only, Apache-2.0 InferenceX API).
- **FLOP-based quadratic prefill & architecture-level KV-cache decode scaling:**
  - Replaced `prefill_ratio * f_e * gpus` (which inflated 16-GPU MoE prefill 5–8×) with GPU-count-invariant `PREFILL_WH_PER_B_ACTIVE_BF16 = 7.9e-7` + cache-read energy (`2–10%`) + exact cached-prefix cross-attention `U + ((C+U)² − C²)/L*`.
  - Architecture-level `L_kv` (`mla_moe`, `hybrid_moe`, `gqa_moe`, `dense`) checked against InferenceX `8k/1k` vs `1k/1k` scaling and TokenPowerBench dense 70B `2k → 10k`.
- **Log-space root-sum-square (RSS) uncertainty propagation:**
  - Combines independent energy uncertainty factors (operating-point/batch, hardware multiplier, IT/GPU conversion, idle headroom, inferred precision, unlisted model size, PUE band) and grid intensity bands in log space so bands stay physically realistic instead of stacking every worst-case corner.
- **Closed/unlisted model labeling:**
  - Models outside `MODELS` receive `provenance["model_size_source"] = "user_estimated"`, an additional `-35%/+55%` (`0.65-1.55x`) log-RSS size band, and `[estimated size]` in `Footprint.summary()`.
- **Facility PUE classes, updated PUEs, location fixes & zone-scoped BTM gas blends:**
  - Published PUEs updated: AWS `1.14` (incl. `Amazon Nova`), Azure `1.17`, Google `1.09`, Baidu `1.20`, Nebius `1.25`.
  - Added `pue_class` bands (`hyperscaler`, `ai_factory`, `neocloud_colo`, `chinese_hyperscale`, `retail_colo`).
  - Removed Mistral `SE-SE3` (added `SE-SE2` to `data/annual_intensity.json` for 2027), moved Fireworks US zones to `fireworks/us`, upgraded Nebius/CoreWeave/Cerebras/Tencent/Amazon Nova to `official`, corrected Groq Saudi site to Dammam.
  - Zone-scoped BTM gas blends matching each zone's `direct`/`lifecycle` basis for xAI (`US-TEN-TVA`, `US-MIDW-MISO`), OpenAI (`US-TEX-ERCO` only), and MARA (`US-TEX-ERCO` CCGT).
- **Automated parity, regression/calibration & freshness tests (plus LOMO validation script):**
  - `test_calculator_parity.py` + `data/calculator_parity_cases.json` enforce `<1%` parity between `token_carbon.py` and `docs/index.html` via Node.js.
  - `test_calibration.py` tests pure parametric Tier 4 directly against all 62 datacenter GPU rows in `data/inferencex_power.json` (`1k/1k` and `8k/1k`, including `GLM-5` and `gpt-oss-120b`), 11 held-out Tier-2 cross-GPU pairs via `_row_it_j`, context scaling profiles, and warns when reference JSON dates exceed 180 days.
- **Provider data correction issue template:** `.github/ISSUE_TEMPLATE/provider-data-correction.yml`.

### Migration notes (from `0.1.x` to `0.2.0`)
1. **`data/provider_zones.json` `btm_power` → structured `btm`:**
   - The boolean `"btm_power": true` key on provider entries is replaced by a zone-scoped `"btm"` object (`{"zones": [...], "f_btm": [lo, hi], "ef_lifecycle": [lo, mid, hi], "ef_direct": [lo, mid, hi], "fuel": "..."}`).
   - `token_carbon.provider_btm(provider) -> bool` remains backward-compatible (returns `True` whenever `btm` or legacy `btm_power` is present). Use `token_carbon.provider_btm_spec(provider)` and `token_carbon.blend_zone_intensity(grid_entry, spec)` for structured blending.
   - `router.EndpointScore` retains `btm_power: bool` and adds `btm_blended: bool` (True only when at least one candidate zone falls inside `btm["zones"]`).
2. **`data/inferencex_power.json` schema:**
   - Replaced flat pooled per-model dicts (`j_per_out_token_p10/med/p90`, mixed `hardware` lists) with `{"aliases": {...}, "models": {id: {"ix_model": ..., "rows": [...]}}}` where each row is strictly single-`gpu_family`, single-`precision`, single-`scenario`, with `gpu_j_p10/p25/p50/p75/p90`, `it_j_p10/p25/p50/p75/p90`, and binned median speed curves `curve_gpu` / `curve_it`.
3. **`token_carbon.energy()` parameters:**
   - Replaced `prefill_ratio` with `cached_in_tokens`, `prefill_mfu`, `cache_read_fraction`, `l_star`, and `l_kv`. Legacy constants `PREFILL_RATIO_BAND` and `PREFILL_TO_DECODE_RATIO` remain exported for callers importing them.
4. **`Footprint.provenance` keys:**
   - All existing keys (`grid_live_zones`, `grid_total_zones`, `grid_live_share`, `pue_source`, `quant_source`, `quant_bits`, `quant_widened_to_16bit`, `energy_source`, `has_empirical_benchmark`, `lca_scope`) are preserved.
   - New keys added: `pue_class`, `energy_tier`, `energy_basis`, `hardware_class`, `hardware_source`, `hardware_multiplier`, `inferencex_run_id`, `inferencex_scenario`, `operating_tps`, `streamed_speed_sensitivity_j`, `model_size_source`, `context_prefill_mult`, `context_decode_mult`, `uncertainty_method`, `btm_blended`.
   - `pue_source` may now be `"class:<pue_class>"` in addition to `"published"`, `"user"`, and `"default_band"`.
   - `energy_source` now reports the tier label (`"tier1_empirical_exact"` … `"tier5_parametric_h100_fallback"`) instead of static `"parametric_h100"`.
