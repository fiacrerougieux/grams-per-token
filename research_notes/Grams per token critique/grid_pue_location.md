# Critique of the grid-intensity, PUE and provider-location layer in grams-per-token (token-trace)

Scope: `grid.py`, `router.py` (ranking), `token_carbon.py` (zone/PUE/BTM glue), `data/provider_zones.json`, `data/annual_intensity.json`, `reports/OpenRouter provider data centre locations.md`, and the earlier notes `research_notes/Inference carbon data gaps/marginal_signals.md` and `pue_and_btm.md`. Research date: 2026-12-07. Each finding is labelled **Repo says** (with file:line) or **Evidence says** (with a URL). Some items below were checked in the repo's earlier research notes (dated 2026-12-04) and re-verified here where a fetch was possible. Items I did not re-fetch are marked "per repo note".

## 1. Is routing on average (location-based) intensity defensible, or does it produce misleading "savings"?

### Takeaway
Average intensity is a defensible and well-precedented signal for *attributional* comparison and ranking, and the repo's reasoning for it is broadly sound. But the "saved %" numbers the router reports are re-allocations of attributed emissions, not demonstrated physical reductions, and the literature shows the two can diverge, even in sign. The repo's README claim that Electricity Maps "retired its marginal endpoints in 2025" is only half-supported: EM's own pages give both 2024 and 2025.

### Cited Findings
**Repo says**
- `grid.py:3-14` computes `sum(gen×EF)/sum(gen)` and says "Not replicated: cross-border flow tracing (imports)… results are the carbon intensity of what a zone *produces*". Nothing in the code is marginal.
- `README.md:94` says average intensity is used because "Electricity Maps retired its marginal endpoints in 2025". It also says average intensity "aligns with location-based GHG Protocol Scope 2 accounting and avoids noisy cross-region rankings" (citing Sukprasert 2024 and Wiesner & Kao 2025).
- `router.py:480-483` reports `carbon_mid_saved_pct` and `carbon_high_saved_pct` of the carbon-optimal endpoint against price and speed baselines ("Positive savings means full-carbon winner emits less").
- `router.py:391-396`: the default `strategy="high"` ranks on the *upper bound* across candidate zones × PUE high.

**Evidence: for average**
- Sukprasert et al. (EuroSys '24) explicitly "focus our analysis on average carbon emissions rather than marginal". They use Electricity Maps hourly data for 123 regions, 2020–2022, and justify the choice by noting that the GHG Protocol requires average reporting and marginal intensity needs "precise knowledge of when each generator and load starts and stops". — [arXiv 2306.06502v2](https://arxiv.org/html/2306.06502v2)
- Sukprasert et al. also find that "regions' carbon-intensity maintains the same rank order most of the time". One-time migration to the greenest region captures most of the benefit, and a clairvoyant hopping policy adds <10 gCO2eq/kWh. Ideal spatial shifting cuts ~96%, but with 50% utilisation plus a 50 ms latency limit the gain falls to ~31%. — [arXiv 2306.06502v2](https://arxiv.org/html/2306.06502v2)
- Electricity Maps (2022, updated 14/01/2025) argues "in most situations, the average signal is a better proxy for long-term impact". Marginal signals "miss the long-term benefits" and cannot be validated because the marginal plant is unobservable. — [EM: Marginal vs average](https://www.electricitymaps.com/blog/marginal-vs-average-real-time-decision-making)
- Wiesner & Kao (CarbonMetrics @ SIGMETRICS '25) call marginal carbon intensity a poor metric for both accounting and flexibility, citing non-observability, opaque models and no verifiability. — [arXiv 2507.11377](https://arxiv.org/abs/2507.11377) (per repo note; abstract consistent with search snippet)
- EM claims that across most grids, shifting load on marginal signals would *increase* the average-accounted footprint, and that WattTime's and PJM's own marginal figures diverge. EM is a commercial competitor of WattTime. — [EM blog](https://www.electricitymaps.com/blog/optimizing-electricity-consumption-with-a-marginal-signal-may-not-reduce-its-carbon-footprint)

**Evidence: against average (or for marginal)**
- WattTime argues that marginal rates are the appropriate metric for the *consequential* impact of load shifting and siting, and that shifting toward low-average hours does not reliably cut emissions. WattTime/RMI give a California example: average ~283 lb/MWh against marginal ~927 lb/MWh at the same time. — [WattTime: Average vs Marginal](https://watttime.org/?p=1737); [WattTime/RMI primer](https://bloomenergy.com/wp-content/uploads/watttime_the_rocky_mountain_institute.pdf)
- ElectricityEmissions.jl, a more neutral comparison framework, reports that shifting according to average metrics "can reduce the amount of emissions allocated to the consumer doing the shifting, while increasing the total emissions of the power system". — [arXiv 2411.06560](https://arxiv.org/html/2411.06560v2)
- WattTime concedes that validating MOER needs randomised load experiments that are hard to run at scale. — [WattTime MOER modelling 2022](https://watttime.org/wp-content/uploads/2023/11/WattTime-MOER-modeling-20221004.pdf)

**Evidence: did EM retire marginal in 2025?**
- EM's research post carries an editor's note: "we no longer offer marginal signals". The page was last updated 14/01/2025, which implies the product ended by January 2025 (i.e. in 2024). — [EM: Our latest research on marginal emission factors](https://www.electricitymaps.com/blog/innovations-marginal-signals) (per repo note)
- EM's API guide (search snippet only; the body returned 403) says the marginal offering was discontinued in 2025 over veracity and verifiability concerns. — [EM guide: About marginal emissions](https://app.electricitymaps.com/docs/guides/about-marginal-emissions)
- The "Marginal vs average" post does not itself state a discontinuation date. — [EM blog](https://www.electricitymaps.com/blog/marginal-vs-average-real-time-decision-making)

**Evidence: GHG Protocol status**
- The Scope 2 consultation (Oct 2025–Jan 2026) proposed an LBM emission-factor hierarchy that prioritises the most precise factor available. EM "fully supports" prioritising "hourly, consumption-based data at a local boundary". Dual reporting (location plus market) is retained. — [GHGP consultation PDF](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf); [EM response](https://www.electricitymaps.com/resources/publications/electricity-maps-response-to-the-ghg-protocol-scope-2-public-consultation)
- The ISB set a dual market-based direction in Sept 2026, and the Oct 2026 update proposes a separate "GHG Impact Statement" for real-world (consequential) impacts. A consolidated consultation is due Q2 2027 and the final standard Q4 2028. — [GHGP S2 MBM update Oct 2026](https://ghgprotocol.org/sites/default/files/2026-10/S2-Market-Based-Method-Update-20261006.pdf) (per repo note)
- The November 2026 workshop outcomes are described as "an interim step towards a final standard which will require additional steps and public consultation". No final decision on the hourly LBM hierarchy was found. — [GHGP Scope 2 workshop outcomes 2026-11-10](https://ghgprotocol.org/sites/default/files/2026-11/Scope2-Workshop-Outcomes-Overview-2026.11.10.pdf)

### Inferences
- Ranking providers on average intensity is defensible as an attributional "which deployment is cleaner to be allocated to" metric, and it is the dominant choice in the systems literature. **Labelling the result "saved" is not defensible** (`router.py:481-483`, and the "savings" tables in the reports). In LLM serving, the GPUs at both candidate endpoints are already powered and partly idle. The physical consequence of one request is a small *incremental* load, met at the margin in both zones. ElectricityEmissions.jl shows that average-based shifting can lower allocated emissions while raising system emissions. The router should call these "attributed-emissions difference" and keep any "avoided" claim for a separate, marginal-based (or LRMER) impact figure. That would mirror the GHGP Impact Statement direction.
- Spatial routing between providers is closer to Sukprasert's "stable rank order" case than to temporal shifting. Live, sub-hourly data barely changes the ranking. The ranking is dominated by **static zone assignment and the emission-factor basis**, which is where the repo's real errors are (Sections 2 and 3). The README's stress on live 15-minute feeds overstates their value for this use.
- The README's "retired in 2025" should read "discontinued (EM sources give 2024 and 2025)".
- WattTime's 283 against 927 lb/MWh example shows the size of the gap. In gas-on-the-margin regions (most of the US), marginal factors are roughly flat across zones (~400–500 g direct). The 10–30× cross-zone spread the router exploits (`reports/Minimum provider disclosure.md:98`) would shrink sharply under SRMER. **The router's headline differences are therefore a property of the attributional framing.**

### Gaps
- No peer-reviewed study was found that quantifies, specifically for *spatial* LLM-request routing between fixed GPU fleets, how far average-based "savings" diverge from marginal-based ones.
- EM's discontinuation date could not be confirmed from a primary page body (403).

## 2. Backend chain and mixing of lifecycle and direct emission factors

### Takeaway
The backend chain silently mixes three accounting bases: consumption-based lifecycle (EM), consumption-based operational (NESO), and production-based lifecycle or direct (ENTSO-E, EIA, annual fallbacks). The basis a zone gets depends on which API keys happen to be installed. The code flags the mix in a note but does not correct for it, so the ranking is biased systematically and by a material amount (roughly 10–30% on gas-heavy grids, several-fold for some fallback zones).

### Cited Findings
**Repo says**
- `grid.py:3`: "same idea as Electricity Maps, production-based only". However, the EM backend (`grid.py:97-112`) returns EM's own *flow-traced, consumption-based* value. Which method a zone gets therefore depends on whether an EM key exists.
- `grid.py:101`: the EM request never sends `emissionFactorType`, and `grid.py:111` reports whatever EM returns (default lifecycle). A caller asking for `basis="direct"` still gets lifecycle from EM, silently.
- `grid.py:115-128`: NESO for GB is labelled "operational, incl. imports". `token_carbon.py:373` treats it as direct for the BTM blend. `token_carbon.py:433-448` (`grid_intensity`) never passes `basis`, so ENTSO-E and EIA zones are lifecycle (`grid.py:221` default). GB is therefore operational and consumption-based, while the rest of Europe is lifecycle and production-based.
- `grid.py:37-44`: lifecycle gas is 490 against direct 370; coal 820 against 760; "unknown" 700 against 575.
- `grid.py:49`: ENTSO-E **B15 ("Other renewable")** is mapped to `unknown` (700 g lifecycle). B20 "Other" also maps to unknown.
- `token_carbon.py:1248-1252`: if candidate zones mix bases, a note "candidate zones mix lifecycle and direct/operational emission factors" is appended. No harmonisation is applied, and `router.py` ranking ignores it.
- `data/annual_intensity.json`: Europe and Asia use Ember (lifecycle). The US uses **eGRID2023 (direct)**, Canada NIR (direct) and AU-NSW NGA (direct, Scope 2). Mappings include `US-NW-BPAT` → NWPP 288.2 g ("NWPP is broader than BPA hydro-heavy footprint"), `US-NY-NYIS` → NYUP 110.1 g, `US-MIDA-PJM` → RFCW 415.5 g and `CA-QC` 2.1 g direct.
- `README.md:119` acknowledges the generation-versus-consumption issue and the mixed bases.

**Evidence**
- Consumption-based (flow-traced) and production-based intensities "often substantially differ" in European countries, 2016–2019. — [Schäfer, Tranberg, Jones, Weidlich 2020, arXiv 2008.00893](https://arxiv.org/pdf/2008.00893); [Real-time carbon accounting for European markets, arXiv 1812.06679](https://arxiv.org/pdf/1812.06679)
- The direction of the error depends on the zone. In high non-fossil zones, consumption intensity tends to be *higher* than production intensity because of imports from dirtier neighbours; the reverse holds for fossil-heavy zones. EM reports Austria's flow-traced intensity was above its production intensity all year. — [EM: Consumption vs production](https://www.electricitymaps.com/blog/consumption-carbon-intensity); [arXiv 1812.06679](https://arxiv.org/pdf/1812.06679)
- The GHGP Scope 2 revision proposes prioritising hourly, *consumption-based*, local factors in the location-based hierarchy. Production-based reconstruction would sit below EM or other flow-traced data. — [EM response to GHGP consultation](https://www.electricitymaps.com/resources/publications/electricity-maps-response-to-the-ghg-protocol-scope-2-public-consultation)
- EPA's eGRID page listed eGRID2023 as current, with eGRID2024 "planned January 2026". No EPA release of eGRID2024 was confirmed. A community-built "eGRID2024" exists on Zenodo, generated from open code rather than by EPA. — [EPA eGRID detailed data](https://www.epa.gov/egrid/detailed-data); [Zenodo 18968658](https://zenodo.org/records/18968658)

### Inferences
- **Size of the basis bias.** On a gas-dominated hour the lifecycle/direct ratio is 490/370 ≈ 1.32; for coal it is 820/760 ≈ 1.08. A US zone served by the eGRID (direct) fallback is ranked against an EU zone on Ember (lifecycle), and GB (NESO operational) against NL or DE (ENTSO-E lifecycle). The direct-basis zone therefore gets an unearned advantage of roughly 8–32%. That is comparable to or larger than the whole PUE spread the repo models (1.09–1.45). This is the biggest *systematic* error in this layer, and it is fixable: always request one basis, convert NESO and eGRID to lifecycle with fuel-mix uplift factors, and pass `emissionFactorType` to EM.
- **Key-dependent results.** The same request ranks differently depending on whether an EM key, an ENTSO-E token or an EIA key is installed. Without keys, US zones silently fall to 2023 annual direct values and EU zones to 2025 annual lifecycle values. Reproducibility suffers. The output should record the basis and method for each zone (partly done via `source`/`basis` fields) and rank only on harmonised values.
- **Specific fallback errors** (my derivation, not externally re-checked):
  - `US-NW-BPAT` at 288 g uses the NWPP regional average. BPA's own balancing area is dominated by hydro and nuclear, so the fallback probably overstates it several-fold. This penalises DeepInfra, CoreWeave, Fireworks and Groq candidates in the Pacific Northwest.
  - `US-NY-NYIS` → NYUP (110 g) understates the NYISO system average, because NYC (NYCW) is gas-heavy.
  - `US-MIDA-PJM` → RFCW ignores that aws:us-east-1 (Virginia) sits in eGRID SRVC.
  - `CA-QC` 2.1 g direct against ~24 g lifecycle for hydro is ~10× apart on basis alone.
- **B15 mapping.** Mapping "Other renewable" at 700 g lifecycle inflates zones with significant B15 output. The correct basis would be something like biomass/waste/marine, at under 250 g.
- **eGRID2023 still current.** eGRID2023 describes 2023 operations. A December 2026 tool using it is 3 years stale for US fallback zones, and no official eGRID2024 appears to exist. The Ember 2025 values for Europe are therefore ~2 years fresher than the US values.

### Gaps
- I did not quantify zone-by-zone production-versus-consumption differences for the specific zones in `provider_zones.json` (for example IE, NL, BE, FI, which are import-heavy).
- I could not confirm whether EPA has discontinued eGRID or only delayed eGRID2024.
- NESO's exact emission factors (and its biomass treatment) were not re-fetched in this pass.

## 3. Mapping OpenRouter providers to grid zones

### Takeaway
The mapping is transparent and honest about confidence: it uses official, declared, reported, inferred and unknown levels, and min/median/max ranges rather than false precision. Spot-checks broadly agree with public information. Structurally, though, the unweighted range and the "high" ranking strategy turn location *uncertainty* into a carbon *penalty*. That rewards single-zone providers and penalises multi-site or opaque ones regardless of where their traffic actually lands. A few mappings are stale or questionable.

### Cited Findings
**Repo says**
- `data/provider_zones.json` `_meta.caveat`: "No source says how a provider splits traffic between its sites… Re-check before citing." `_meta.lookup`: "Weights are not modelled: candidates form a min/median/max range." 73 providers. Many smaller providers are only `@US` or `@GLOBAL` with confidence "declared", "inferred" or "unknown".
- `token_carbon.py:271-272` and the `groups` block: `@US` covers PJM, ERCOT, CAISO, MISO, BPAT and SOCO, and omits NYISO, ISO-NE, SPP and AZ. `@GLOBAL` covers 11 zones.
- `router.py:183-190`: an endpoint counts as "pinned" only if all candidates resolve to one zone with data. `router.py:327` and `router.py:345` tie-break on `total_zones`, so fewer zones rank better.
- `router.py:391`: the default `strategy="high"` ranks on max-zone intensity × PUE-high.
- Spot-check entries:
  - DeepInfra → CISO, BPAT, PACW, PACE, SOCO, CA-ON.
  - xAI → US-TEN-TVA + US-MIDW-MISO ("Southaven MS (MISO)").
  - Nebius → FI, FR, SWPP, PJM, IS, GB.
  - Google → gcp:us-central1 / us-east5.
  - OpenAI → azure:eastus/eastus2 + ERCOT.

**Evidence**
- DeepInfra: 8 US sites plus Toronto (eStruxture, opened July 2026, 1.7 MW, >1,000 B300). US sites are reported in Washington, Utah, Georgia, Oregon and California via EdgeConnex, DataBank and CoreSite. — [DCD](https://www.datacenterdynamics.com/en/news/deepinfra-deploys-ai-inference-cloud-in-toronto-canada-data-center/); [StorageReview](https://www.storagereview.com/news/deepinfra-opens-1-7mw-toronto-data-center-with-1000-nvidia-b300-gpus). The repo's zone list matches these states. Whether the WA site sits in BPAT rather than the Seattle City Light or Puget Sound Energy balancing areas is not established.
- xAI Colossus 2: the campus "crosses the Tennessee-Mississippi state line south of Memphis". It was connected to TVA's grid over Thanksgiving 2026 (Musk: "almost a gigawatt of additional power"), with on-site battery storage. Further expansion is planned around Southaven. — [WSMV, 30 Nov 2026](https://www.wsmv.com/2026/11/30/elon-musks-mega-data-center-west-tennessee-connects-tva-power-grid/); [Baxtel](https://baxtel.com/news/tva-connects-spacex-s-colossus-2-campus-to-grid-adding-nearly-1-gw)
- Nebius Token Factory official locations and Kansas City → SPP: per repo note, sourced to [Nebius docs](https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/control-data-plane).
- Google's per-campus TTM PUE confirms that us-central1 (Council Bluffs) and us-east5 (Columbus) are distinct campuses. — [Google efficiency](https://datacenters.google/efficiency/)

### Inferences
- **The uncertainty penalty is a design choice the repo should disclose explicitly.**
  - Under `strategy="high"`, Groq (10 zones, including SA at 692 g and AU-NSW at 640 g) is scored as if every request ran in its dirtiest site.
  - A "declared SG" provider is scored at SG's single value.
  - This rewards *disclosure granularity*, not *actual cleanliness*. That may be intended as an incentive ("rewards pinned low-carbon deployments", `router.py:396`), but it means the ranking is not an emissions estimate.
  - Because the median of mids is unweighted, a provider with one tiny Finnish site and one huge Texan site gets a misleading central value.
- **xAI.** The MISO zone for Southaven is questionable. The campus straddles the state line, but its new grid connection is TVA (500 kV). The Southaven turbines are on-site generation, not MISO grid supply. Mapping to TVA only, with a BTM blend, is better supported.
- **OpenAI** is mapped to `azure:` regions but given `pue_class: neocloud_colo` (1.15–1.40) rather than Microsoft's 1.17. The PUE should follow the facility (Azure), not the brand.
- **Resellers and brokers.** Together lists 14 compute hosts, and Parasail, Chutes, Io Net and OpenRouter-only brokers resell others' capacity. For these, the provider name does not identify the facility at all, and `@US` or `@GLOBAL` is the honest answer. The `@US` group omits NYISO, ISO-NE and SPP, so it is not a neutral US average either.
- **Cross-region inference profiles.** Bedrock `us.` profiles, Azure Global Standard and Vertex "global" mean that even "official" hyperscaler mappings are probabilistic per request. The repo handles this with tags and data_region, which is about as good as public information allows.
- **Freshness of the location data.** DeepInfra's Toronto site (July 2026) is in the table as CA-ON, which is good. xAI's TVA connection (late Nov 2026) is newer than the 2026-12-04 `checked` date's sources.

### Gaps
- No provider publishes its traffic split between sites, so any weighting would be a guess.
- I did not independently re-verify Groq's 11-site list, Cerebras sites, or the Chinese-lab Singapore mappings in this pass.

## 4. Published fleet PUE values and facility-class bands

### Takeaway
The five cited fleet PUEs match current primary sources: Google 1.09 (2025), AWS 1.14 (2025), Microsoft 1.17 (FY25), Nebius 1.25 (2025 portfolio). Baidu 1.20 could not be verified in this pass. The bigger issues are methodological. Fleet averages are applied as zero-width point values to specific regions that measurably differ. Published values also get no uncertainty band while unpublished providers get wide ones, which under the "high" strategy gives disclosers a built-in ranking advantage. PUE matters far less than grid zone or basis.

### Cited Findings
**Repo says**
- `data/provider_zones.json` `_meta.pue`: Google 1.09, AWS 1.14, Azure 1.17, Baidu 1.20, Nebius 1.25. Class bands: hyperscaler 1.06/1.12/1.20; ai_factory 1.10/1.18/1.30; neocloud_colo 1.15/1.25/1.40; chinese_hyperscale 1.18/1.22/1.26; retail_colo 1.30/1.45/1.60; default 1.10/1.25/1.56 (`token_carbon.py:275-283`).
- `token_carbon.py:337-339`: a published PUE returns `(p, p, p)`, a zero-width band.
- `reports/Minimum provider disclosure.md:98`: PUE has "the smallest marginal impact… realistic PUEs span 1.09–1.45 (1.3×) vs 10–30× across grid zones".

**Evidence**
- Google: 2025 fleet annual 1.09; Q2 2026 quarterly 1.10 and TTM 1.09, "including all sources of overhead". Campus TTM (Q2 2026): Council Bluffs IA 1.11, Columbus OH 1.06, New Albany OH 1.07, St Ghislain BE 1.08. — [Google Data Centers: efficiency](https://datacenters.google/efficiency/)
- AWS: "In 2025, our data centers reported an average global PUE of 1.14", down from 1.15 in 2024. Country values range from Spain 1.06 to Paris 1.35. — [AWS sustainability](https://aws.amazon.com/sustainability/data-centers/) (per repo note)
- Microsoft: FY25 global 1.17 (FY24 1.16); APAC 1.28. — [Microsoft datacenter efficiency](https://datacenters.microsoft.com/sustainability/efficiency/) (per repo note)
- Nebius: 2025 portfolio 1.25 (IT-load-weighted, 7 sites); Finland-1 1.20; France-1 (colo) 1.23. Colo PUE "may reflect… a contractual PUE parameter". — [Nebius 2025 Sustainability Report](https://assets.nebius.com/assets/79cf11ba-bb23-4cb8-802e-21dc155be31c/Nebius%202025%20Sustainability%20Report.pdf?cache-buster=2026-07-31T14%3A46%3A57.627Z) (per repo note)
- Baidu: the FY2025 20-F mentions PUE optimisation and the Yangquan 5A carbon-neutral certification, but no figure was surfaced. — [Baidu 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1329099/000119312526109289/d38065d20f.htm)
- Industry baselines: Uptime 2025 survey 1.54; Alibaba self-built 1.190 / leased 1.253 (FY25); Tencent 1.246 (2025); Equinix 1.37; Digital Realty 1.38. — per repo note `pue_and_btm.md` (sources: [Alibaba 6-K](https://www.sec.gov/Archives/edgar/data/1577552/000110465925062815/tm2519164d1_ex99-2.pdf), [Tencent ESG 2025](https://static.www.tencent.com/uploads/2026/04/09/34cdfa7393ee49cd5677b28f38c68d74.pdf), [Equinix](https://www.equinix.com/about/sustainability/annual-report))

### Inferences
- The values are accurate as fleet numbers. Their **use** has three problems:
  - **Regional mismatch.** Council Bluffs is 1.11 against the 1.09 used. AWS Paris (1.35) or Frankfurt (1.24), and Microsoft APAC (1.28), differ from fleet averages by up to ~18%. Google publishes per-campus values and AWS per-country values, so region-specific PUE is available for the hyperscaler endpoints that resolve to cloud regions.
  - **Asymmetric uncertainty.**
    - Under `strategy="high"`, a published 1.14 competes against a hyperscaler-class high of 1.20 or a neocloud high of 1.40. A non-disclosing provider is penalised 5–23% purely by band width.
    - That may be a deliberate disclosure incentive, but it should be labelled.
    - A published fleet value should arguably carry a band of roughly ±0.03–0.10, set by the regional spread the operator itself publishes.
  - **Facility versus brand.** OpenAI is on Azure but uses the neocloud class. Anthropic on Bedrock is AWS, but Anthropic first-party is hyperscaler-class while also listing Fluidstack TX/NY.
- **Class bands** are reasonable and anchored on cited ranges. Two weak points:
  - The ai_factory mid (1.18) rests on *design* PUEs (Crusoe 1.2–1.4, Applied Digital 1.18), which are normally reached only at full load.
  - The chinese_hyperscale band (1.18–1.26) is very narrow for providers mapped to Singapore. Hyperscale sites in Singapore run at about 1.12–1.15 for Google, while colo-hosted Chinese labs likely run higher.
- **Baidu 1.20** should be marked unverified until the ESG PDF figure is checked. Its `confidence` is already "inferred".

### Gaps
- Baidu 2025 PUE was not found in a primary source in this pass.
- No measured PUE was found for Oracle OCI, CoreWeave, Together, Groq, Cerebras or xAI (per repo note).

## 5. On-site gas blends: xAI Colossus, OpenAI/Oracle Stargate Abilene (ERCOT), MARA

### Takeaway
All three BTM sites are real and publicly documented, and modelling a zone-scoped blend is better than a yes/no flag. But the blend fractions are judgement calls with no cited derivation. The xAI range (30–100% gas) looks out of date now that Colossus 2 is on TVA's 500 kV grid with large battery storage. Abilene's turbines are described by Crusoe as backup, which makes 0–50% plausible but undocumented. MARA's site is grid-plus-PPA, so a 50–100% CCGT share is unsupported.

### Cited Findings
**Repo says**
- xAI `btm`: zones TVA + MISO, `f_btm` 0.30–1.00, EF lifecycle 490/560/700 and direct 450/500/600, simple-cycle.
- OpenAI `btm`: ERCOT, `f_btm` 0.00–0.50, same EFs.
- Mara `btm`: ERCOT, `f_btm` 0.50–1.00, CCGT EF lifecycle 410/490/650 and direct 370/400/450, "Wolf Hollow II". Source cited: only `https://www.mara.com/`.
- `token_carbon.py:367-383`: blending is linear, `f×EF + (1−f)×grid`, on matching basis.
- Anthropic and Nebius gas plans are on a "watchlist, not yet blended" list.

**Evidence: xAI**
- Colossus 2 was connected to TVA's grid in late Nov 2026, adding "almost a gigawatt", with on-site battery storage. The site was "previously powered by more than two dozen natural gas turbines". The article does not say whether the turbines will continue to run. — [WSMV](https://www.wsmv.com/2026/11/30/elon-musks-mega-data-center-west-tennessee-connects-tva-power-grid/)
- Sources conflict on what happens to the turbines:
  - xAI says it will begin removing *temporary* turbines as a 1.2 GW permanent plant comes online. — [xAI Memphis updates](https://x.ai/memphis/updates)
  - Mississippi permitted 41 permanent turbines (~1.2 GW) in Southaven on 10 Mar 2026. — [DCD](https://www.datacenterdynamics.com/en/news/musks-xai-gets-go-ahead-for-41-natural-gas-turbines-in-mississippi-to-power-colossus-data-centers)
  - Some reports say the turbines are not being retired. — [Crypto Briefing](https://cryptobriefing.com/spacex-colossus-2-tva-grid-power/)
- 720 Megapacks reported at Southaven (July 2026). — [Canary Media](https://www.canarymedia.com/articles/batteries/xai-massive-battery-memphis-data-center)
- NAACP, SELC and Earthjustice sued in April 2026 over turbines run without permits. — [Cleanview: Colossus](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/colossus)

**Evidence: Stargate Abilene**
- The site is grid-connected to ERCOT with large on-site gas. Permits show 5 GE LM2500XPRESS units plus Solar Titan 350s, about 360 MW initially, with a total fleet estimate of ~1,180 MW (not confirmed by Crusoe). The first 200 MW phase came online in Sept 2025. — [Cleanview: Stargate Abilene](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene)
- Crusoe is reported as saying the turbines provide *backup* power, while Cleanview suggests they power early training load and then shift to backup. — [GridStatus: Hype or Hyperscale](https://blog.gridstatus.io/hype-or-hyperscale/); [Cleanview](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/stargate-abilene)
- OpenAI reportedly dropped a 600 MW Abilene expansion. — [Argus](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2799256-stargate-stall-shows-ercot-s-planning-problem)
- Separately, the OpenAI/Oracle/Vantage site in Shackelford County, TX, is to run on a ~700 MW off-grid VoltaGrid microgrid. — [POWER](https://www.powermag.com/oracle-taps-voltagrid-for-2-3-gw-modular-gas-fleet-to-power-ai-data-centers-across-texas/)

**Evidence: MARA**
- The Wolf Hollow site near Granbury is listed as 200 MW gross, owned and operated by MARA. It draws on "grid and behind-the-meter power through a PPA plus a firm grid interconnection". AI inference racks were installed at Granbury in Q3 2025 in a hybrid bitcoin/AI facility. — [MARA operations](https://www.mara.com/operations); [MARA: powering the inference era](https://www.mara.com/posts/powering-the-inference-era-of-ai)

### Inferences
- **xAI.**
  - An upper bound of `f_btm = 1.0` and a mid of 0.65 are hard to defend after a ~1 GW TVA connection plus very large battery storage.
  - The MISO zone should probably be dropped (see Section 3).
  - A better range would be about 0.1–0.6, revisited as the permanent Southaven plant is commissioned.
  - Even this is a guess. The direction of change is clear: the repo currently overstates xAI's gas share relative to the latest evidence.
- **Abilene.**
  - 0–50% is a reasonable uncertainty band for a site Crusoe describes as grid-plus-backup.
  - The blend is applied to the *whole* ERCOT candidate for OpenAI, while most OpenAI inference is plausibly on Azure regions.
  - With unweighted min/median/max over three zones, Abilene's blend mostly moves the `high` bound, which under the default strategy is the ranking value.
- **Simple-cycle EFs.** Direct 450–600 g/kWh is consistent with aeroderivative heat rates of roughly 9–11 MMBtu/MWh × ~53 kgCO2/MMBtu, which gives about 480–580 g (my derivation). The 450 low end is slightly optimistic for simple-cycle units. The lifecycle uplift (+40–100 g for upstream methane) is plausible but uncited. Methane-leakage assumptions can push gas lifecycle factors well above IPCC's 490.
- **MARA.** "Behind-the-meter via PPA + firm grid interconnection", on a site shared with bitcoin mining, does not support a 50–100% CCGT share for the inference racks. A wider 0–100% range, or the grid value with a flag, is more honest. The only cited source is a homepage.
- **Watchlist items.** Leaving Anthropic's and Nebius's gas plans unblended until operational is consistent and appropriate.

### Gaps
- No primary source gives actual MWh shares of on-site gas against grid for any of these sites.
- The current running status of xAI's Southaven turbines after the TVA connection is unresolved, because sources conflict.

## 6. Does ignoring market-based claims (PPAs, RECs, 24/7 CFE) bias comparisons, and does generation-based data cause errors?

### Takeaway
Ignoring market-based claims makes the router *harsher on hyperscalers relative to their own reporting*. Google, Microsoft and AWS report far lower market-based figures, and Google claims ~65% hourly CFE. It is *neutral between providers on the same grid*. For a physical-attribution router, ignoring annual RECs is correct. Ignoring hourly-matched, deliverable CFE is more debatable now that the GHGP is moving the market-based method toward exactly those criteria. The repo's own benchmark table compares its location-based numbers with Google's market-based 0.03 g per prompt, which is an apples-to-oranges comparison. Generation-based (non-flow-traced) data introduces zone-specific errors whose sign varies (Section 2).

### Cited Findings
**Repo says**
- `README.md:69,94`: average, location-based only. No market-based factors anywhere in `grid.py` or `token_carbon.py`.
- `reports/Benchmark and estimator comparison.md:69`: Google's median Gemini prompt is "`0.24 Wh`, `0.03 g CO₂e` (market-based)… our CO₂ uses location-based grid intensity".

**Evidence**
- Google's 2026 Environmental Report (released 30 June 2026) defines its operational footprint as Scope 1 plus Scope 2 *market-based*. Google contracted 12 GW of clean energy in 2025. — [Google 2026 Environmental Report blog](https://blog.google/company-news/outreach-and-initiatives/sustainability/2026-environmental-report/)
- S&P Global puts Google's global data-centre hourly CFE at 65% in 2025 (66% in 2024). Google acknowledges that "our AI infrastructure buildout is accelerating faster than the grid is decarbonizing". — [S&P Global, 3 Sept 2026](https://www.spglobal.com/energy/en/technology-ai-research-insights/blogs/googles-search-for-power-sustainability-is-yielding-results-but-ai-slows-progress) (secondary; not checked against the report PDF)
- The GHGP is moving the market-based method toward hourly matching, deliverability and incrementality (Method 1), with legacy annual REC matching (Method 2) allowed until a date still to be set. Dual reporting is retained. — [GHGP S2 MBM update Oct 2026](https://ghgprotocol.org/sites/default/files/2026-10/S2-Market-Based-Method-Update-20261006.pdf) (per repo note); [GHGP consultation](https://ghgprotocol.org/sites/default/files/2025-10/GHG-Protocol-Scope2-Public-Consultation.pdf)

### Inferences
- **Direction of bias.**
  - Compared with what hyperscalers publish, location-based numbers make them look worse. Compared with neoclouds, which mostly have no PPAs or CFE programmes, the treatment is symmetric.
  - Ignoring market instruments therefore does not bias the *ranking* toward or against hyperscalers on a like-for-like grid.
  - It does remove the hyperscalers' main legitimate differentiator: additional clean-energy procurement.
  - Where hourly, deliverable, additional CFE exists (Google's regional CFE%, Microsoft and AWS hourly-matching pilots), a location-based-only router undercounts real decarbonisation that procurement causes.
- **Recommendation.** Keep location-based as the ranking basis, which is comparable and verifiable. Optionally show a second, clearly labelled "hourly-CFE-adjusted" column only where an operator publishes regional hourly CFE. Never use annual REC claims. Fix `Benchmark and estimator comparison.md:69`: Google's 0.03 g is market-based and cannot validate a location-based estimate. Google's paper also gives a location-based figure, which the repo should use instead (not re-fetched here).
- **Generation-based data.** Because the error sign varies by zone (imports raise intensity in clean zones and lower it in dirty ones), production-based ENTSO-E and EIA data most likely *flatter* low-carbon, import-heavy zones. Candidates include Nordic zones, FR at times, and BE/NL/IE, which are favoured as "clean" picks. It errs the other way for fossil-heavy exporters. The free-tier result therefore tends to exaggerate the clean/dirty spread the router exploits. That is another reason the reported "savings" are an upper bound.

### Gaps
- I did not retrieve Google's own per-region hourly CFE table, Microsoft's or AWS's hourly-matching figures, or Google's location-based per-prompt figure.
- I found no study quantifying how far production-based intensity overstates the clean/dirty spread for the specific EU zones in `groups.EU`.
