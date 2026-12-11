# Token usage, cost and energy of AI coding agents, and the levers that reduce them (arXiv 2025–2026)

Scope note: this file adds to, and does not repeat, `reports/Related work flaws and improvements.md` (Token-Energy Law 2610.28576, SIMPLE 2611.03330, CarbonRouter 2610.35230, 2609.29707, 2610.40287). Several papers here are dated Nov–Dec 2026 and use 2026 model names (Opus 5, Sonnet 5/5.5, GPT-6 Astra, Kimi K3). Most numbers come from the papers' HTML full text, read with WebFetch. TurnCost and CacheLint were read from their PDFs, extracted locally. Items marked "(snippet)" were seen only in search abstracts or snippets. "Measured" means token counts or energy were recorded from real runs. "Priced" means the authors multiplied those counts by list prices. "Simulated" means the counts were reconstructed or replayed.

## Q1. Token composition of coding-agent sessions (cache reads vs fresh input vs output vs reasoning, context growth, subagent and tool-output shares)

### Takeaway
Across independent datasets, cached prefix re-reads make up about 93–99% of input tokens. Input outnumbers output by about 100–275:1, and output is only about 1% of tokens. In dollars, though, cache reads are roughly 35–60% of cost and output roughly 10–50%, depending on session length and the model. Context grows by about 1.7–1.8k tokens per step, almost monotonically. No paper reports a clean share of tokens spent in subagents.

### Cited Findings
- **TraceLab (arXiv:2606.30560, Zhu et al., UW, 30 Jun 2026). Measured, from the local Claude Code and Codex JSONL logs of 43 developers, Sep 2025–Jun 2026.** 4,265 sessions (Claude 2,676; Codex 1,589), about 357k LLM steps and 432.5k tool calls. Input totalled 54.90B tokens, of which 52.56B were prefix (cache-read) tokens, or about 95.7%. The other 2.34B were "append" tokens. Output, reasoning included, was 186.9M tokens. Codex reasoning tokens were 36.8M, about 41% of Codex output (my derivation from the table). Priced cost shares: prefix 59.5%, append 29.2%, output 11.2%. Mean session cost was $9.70 and the median $0.61. — [TraceLab](https://arxiv.org/html/2606.30560)
- TraceLab per-step medians: prefix 126,180 tokens (Claude) and 115,584 (Codex), with a p99 of 918k for Claude. Append median is 857 and 886 tokens. Output median is 252 and 184 tokens. Over 90% of steps append fewer than 1k tokens, yet more than 70% of append tokens come from steps that append 10k or more. — [TraceLab](https://arxiv.org/html/2606.30560)
- TraceLab context growth: 99.6% (Claude) and 96.6% (Codex) of steps grow the context, by a mean of 1,719 and 1,838 tokens per step. Compaction (a drop of 64k tokens or more) occurs in 9.7% of sessions: 4.5% for Claude and 18.4% for Codex. 86.5% of compactions are tool-initiated. — [TraceLab](https://arxiv.org/html/2606.30560)
- **GitHub Copilot in the wild (arXiv:2608.00101, Liu et al., Microsoft Azure Research, 30 Jul 2026). Measured, from production traces.** One week in June 2026: 13.5M sessions, 95.1M turns, 3.2M users, 760.5M LLM calls and 44.9T prompt tokens. The median prompt per call is 68k tokens, of which 63k are cached (about 93%). Median output is 247 tokens, and the input:output ratio is above 275:1. Prompt composition: conversation history 48%, function-call messages 28%, system prompt 14%, repository instructions and other context 10%. The paper has internal inconsistencies: the abstract says "95T tokens", which does not match its Table 3. — [Copilot in the wild](https://arxiv.org/html/2608.00101v1)
- **Bai et al., "How Do AI Agents Spend Your Money?" (arXiv:2604.22750, v4). Measured, more than 34,000 trajectories with OpenHands and mini-SWE-agent; Claude Code was not evaluated.** Agentic coding averages 2.00M tokens per task. Input is 96.6–98.9% of tokens. For Sonnet 4.5 under OpenHands, cache reads are 95% of tokens but 52% of cost. Output is 0.8% of tokens but 22% of cost. Uncached input plus cache creation is 4% of tokens and 26% of cost. Removing cache discounts would raise Sonnet 5's cost per task 5.5× ($4.09 vs $0.74). The cache-read share of cost rises from 43% in the Explore phase to 65% in Closeout, and the median trajectory is 68 rounds. — [Bai et al.](https://arxiv.org/html/2604.22750)
- **Torun & Yılmaz, "Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent" (arXiv:2612.11850, 7 Dec 2026). Measured and priced at list prices, 504 sessions with 3,561 turns.** Cost share depends on session length. In 4-turn sessions, output including thinking is the largest share (45% Sonnet, 51% Opus). In 12-turn sessions, cache reads are the largest (52% Sonnet, 41% Opus). A 12-turn session makes 49–72 calls and reads 3.6–7.4M cached tokens. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)
- The same paper fits an accounting model of per-call prompt growth to 777 within-turn pairs (R² = 0.998): Δprompt ≈ 0.99 × previous output + 0.39–0.49 × new tool-output characters + 46 × number of new tool results. The authors call it an accounting identity, not a law. Claude Code's first request is 30.5k tokens on their long scenario, against 18.7k for their agent. The 39% gap on turn 1 shrinks to 2% by turn 3. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)
- **"Token Reduction Is Not Cost Reduction" (arXiv:2607.12161 v5, Weinberger & Hozez, PointFive, Aug 2026). Measured, using provider-billed Claude Code runs.** Billed cost broke down as cache creation 44.3%, cache reads 35.4%, generated output 10.4%, uncached input 1.3% and an unattributed residual of 8.7%. The surfaces a user can reach (tool outputs, arguments, retrieved files, history) are about 6.0% of cost, and tool outputs alone about 3.3%. — [Weinberger & Hozez](https://arxiv.org/html/2607.12161v5)
- **TurnCost (arXiv:2610.15093, Kumar & Pandey, ASE 2026 POVC workshop). Simulated cache accounting over 600 public trajectories, 2 scaffolds (OpenHands, SWE-agent) × 2 models.** The median tool observation is only 118–286 tokens, and large build logs sit near the 99th percentile. 98.1–99.0% of input tokens would be served from the prefix cache. Read and execute turns are 67.4% + 29.9% of turns (my reading of the extracted Table 2). Median trajectories run 60–134 turns. — [TurnCost PDF](https://arxiv.org/pdf/2610.15093)
- **Toward Sustainable Agentic AI (arXiv:2611.12128, Ruf et al., AXA, Nov 2026).** In OpenHands on SWE-bench Lite, prompt tokens exceed 99% of all tokens at every iteration for all three models tested. — [Ruf et al.](https://arxiv.org/html/2611.12128)
- Subagents: the only subagent observation is from Torun & Yılmaz. Their agent's sub-agent tool "was never used by the model across six sessions" and added 1.5k tokens of prefix. TraceLab mentions the "Agent" tool only in its latency analysis. Copilot in the wild mentions sub-agents without giving a share. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850); [TraceLab](https://arxiv.org/html/2606.30560); [Copilot in the wild](https://arxiv.org/html/2608.00101v1)

### Inferences
- Our energy model has to give cache reads a non-trivial per-token weight. By token count they are 95% of everything, so even a small per-token energy for cached prefill or KV reads dominates the input side. Output-only energy accounting, as in Ruf et al., is a lower bound.
- The tool should report a cost split (cache read / cache write / fresh input / output and reasoning) alongside the token split. Papers consistently find the two splits diverge: cache reads are 95% of tokens but 35–60% of dollars.
- The order of levers changes with session length. On short sessions output and thinking dominate cost, so reasoning effort and model choice matter. On long sessions cache reads dominate, so turn count and context size matter. The report could pick its levers according to each session's turn count.
- The Torun & Yılmaz growth fit (about 0.99 × previous output + about 0.4 tokens per tool-output character) is a cheap explanation we could compute from JSONL: what share of each session's context growth came from tool outputs versus model output.

### Gaps
- No paper measured the share of tokens or cost spent inside Claude Code subagents (Task / Agent tool sidechains) compared with the main thread. Our own logs could provide a first figure.
- I did not reach the part of 2607.12161 that analyses 41 interactive sessions (3,991 requests, "user-accessible surface ≈30% of modeled cost"). The authors label it an unmeasured extrapolation.
- Reasoning tokens are reported separately only for Codex in TraceLab (about 41% of output by my derivation). No paper gives a Claude thinking-token share.

## Q2. Measured effect sizes of levers on cost/energy and task success

### Takeaway
The strongest evidence points to levers that cut the number of turns, keep the cached prefix stable, and pick a cheaper model or effort level for the whole session or subtask. Measured cost reductions are about 17–65%, with tests still passing. Compressing tool outputs cuts tokens but often leaves billed cost flat or higher once caching is counted. Compaction cuts prompt size by about 73% per event, but it destroys most of the cache on the next call and costs about 22% of turn time. Switching models mid-session collapses the cache hit rate to about 8%.

### Cited Findings
**Context compaction, summarisation and observation masking**
- The Complexity Trap (arXiv:2508.21433, Lindenbauer et al., JetBrains/TUM, 2025; SWE-agent on SWE-bench Verified, five model configurations; measured). Simple observation masking roughly halves cost relative to the raw agent. Its solve rate matches, and sometimes slightly exceeds, LLM summarisation. A hybrid cuts cost a further 7% (vs masking) and 11% (vs summarisation). Masking gave the lowest cost per instance in 4 of 5 settings. (snippet) — [arXiv:2508.21433](https://arxiv.org/abs/2508.21433)
- AgentDiet / trajectory reduction (arXiv:2509.23586, Xiao et al., FSE 2026; Trae Agent; measured). An LLM removes useless, redundant and expired information. Input tokens fall by 39.9–59.7% and final computational cost by 21.1–35.9%, with performance unchanged, on 2 LLMs × 2 benchmarks. (snippet) — [arXiv:2509.23586](https://arxiv.org/abs/2509.23586v2); [FSE 2026 listing](https://conf.researchr.org/details/fse-2026/fse-2026-research-papers/137/Reducing-Cost-of-LLM-Agents-with-Trajectory-Reduction)
- TurnCost re-scores trajectories with cache-aware pricing (simulated). Deterministic truncation and LLM delegation are indistinguishable on cost: the largest gap is 0.17 pp across 20 cell × threshold combinations. At aggressive thresholds both save 11–19%. At conservative thresholds savings fall toward zero and turn negative in 2 of 4 cells, because compressing late in a trajectory has too few remaining turns over which to repay itself. AgentDiet's Delete reaches 0.655 of baseline cost at a 58% pass rate, and its best learned reducer 0.652 at 60%. — [TurnCost PDF](https://arxiv.org/pdf/2610.15093)
- TurnCost break-even: replacing an r-token observation with a summary at turn j saves (r − s) · p_cache · (T − j). Compression therefore pays only if enough turns remain. — [TurnCost PDF](https://arxiv.org/pdf/2610.15093)
- Copilot in production (measured). Compaction cuts prompt tokens by a median 72.8% per event. But the first call after compaction loses a median 66.1% of its cache hits, and 34.3% of events erase at least 90% of cache hits. A compaction takes a median of about 22% of turn execution time (P90 about 34%). Triggers cluster at 50%, 65–66% (median), 80% and about 100% context utilisation. 7.8% of sessions compact, and those sessions carry 44.2% of all tokens. 22.6% of sessions with prompts over 100k tokens compact. — [Copilot in the wild](https://arxiv.org/html/2608.00101v1)
- CacheLint paper (arXiv:2610.34817) documents a real defect class: an agent rebuilt its prompt "mid-session, so each compaction silently rebuilt the cache instead of hitting it". — [Silent and Costly PDF](https://arxiv.org/pdf/2610.34817)
- "The Hidden Costs of Forgetting" (arXiv:2610.35496) studies trajectory deletion in SWE agents. Its related work cites a study that varied compression primitives from deployed agents across about 35,000 runs. I did not read the paper's results. (snippet) — [arXiv:2610.35496](https://arxiv.org/pdf/2610.35496)

**Tool-output truncation and compression**
- 2607.12161 (measured, provider-billed; 103 tasks, 712 runs per arm, Claude Code):

  | Tool | Tool-output tokens | Billed cost change (95% CI) |
  |---|---|---|
  | RTK | −1.3% | −2.7% (−5.6 to −0.1) |
  | RTK-ML | −38.4% | +6.8% (+2.8 to +11.3) |
  | Headroom proxy | not observed | +48.4% (+42.3 to +55.0) |

  Per-task correlation between tool-output reduction and cost change is r = 0.154 (CI crosses 0). Success rates stayed within 96–98%, with all paired differences crossing 0. The suggested mechanism is that retrieval savings were offset by extra diagnosis, testing and re-retrieval turns. The authors state the upper bound for visible-token compression is about 5% of cost. — [Weinberger & Hozez](https://arxiv.org/html/2607.12161v5)
- In Torun & Yılmaz, a tool-output digest shrank kept output from 925k to 183k characters over a day of Opus sessions. It accounted for −19% of the Opus cost reduction and −6% for Sonnet. Grep reshaping cut grep output by 28% but raised cost by 17%. Prefetching likely code raised cost by 5–32%. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)

**Prompt caching and cache stability**
- "Don't Break the Cache" (arXiv:2601.06007, Lumer et al., PwC, Jan 2026; DeepResearch Bench; OpenAI, Anthropic and Google; measured). Caching saves 41–80% of cost across providers. Caching only the system prompt gives the most consistent cost and latency benefit. Naive full-context caching can increase latency, because dynamic tool results trigger cache writes that are never reused. (snippet) — [arXiv:2601.06007](https://arxiv.org/html/2601.06007v2)
- Cache hit rate against idle time, measured in Copilot production: the median stays at or above 95% for gaps under 2 minutes, falls to about 70% at 2–10 minutes, and to about 0–5% beyond 10 minutes. Within a turn, call #1 hits about 45%, call #2 about 86%, and later calls 92–94%. Across turn boundaries the hit rate drops by an average of 26% for same-model turns. After a model switch the average hit rate is 8% (−67%). The median user idle time between turns is 25.2 minutes. — [Copilot in the wild](https://arxiv.org/html/2608.00101v1)
- TraceLab (measured hit rates; eviction sweep simulated). The overall prefix hit rate is 95.7%, but 84.4% on user-initiated steps against 97.5% on tool-result steps. Simulated eviction timeouts give these hit rates: 1 min 85.4%, 5 min about 94%, 1 hour 98.6%. Prefill amplification is 18.9×, 7.4× and 1.8× respectively. The authors put an upper bound on the avoidable share: 45.9% of append tokens, or 12.8% of priced cost, could be avoided with a retained cache. Human think time: median gap 1.4 min, p90 20.6 min, p99 13.9 h. — [TraceLab](https://arxiv.org/html/2606.30560)
- Torun & Yılmaz (measured) list four cache-defect classes, each with a before→after fix:

  | Class | Effect of the fix |
  |---|---|
  | D1 cache-key drift | cache writes per Opus session 232k → 44k |
  | D2 prefix mutation by tools | turn-2 writes 44–58k → 3.3k |
  | D3 self-editing system prompt | writes per resumed turn 110–200k → 2–33k |
  | D4 uncached tail | fresh input 31–59k → about 0.2k per session |

  They price cache reads at 1/20 of fresh input and cache writes at 1.25×. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)

**Model choice, cascades and subagent downgrades**
- Torun & Yılmaz (measured). Routing to Sonnet instead of Opus alone on a hard scenario: −64% ($1.82 → $0.65). Against Claude Code on real-world tasks: −65% (CI −71 to −59), all tests passing. Stepping simple prompts down to Haiku: −30%, but the interval spans zero, with +3.3 calls per task. A 12-turn session with all optimisations: Opus $6.70 → $3.28 (−51%), Sonnet $2.22 → $1.59 (−28%). — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)
- TurnCost (simulated). Delegating to a weak model raises cost in half of the settings evaluated. Swapping the model in-band for a whole turn helps only if the weak model's fresh-input price is below the strong model's cache-read price (p_W,in < p_S,cache). A weak model at 20% of list price "appears to offer an 80% saving under flat accounting but is a net loss once caching is counted". Flat input pricing overstates loop cost by a mean of 7.14× (5.33× under 40 turns, 7.99× over 130 turns), so routing papers that use flat pricing overstate their savings. — [TurnCost PDF](https://arxiv.org/pdf/2610.15093)
- Copilot model switches affect about 6.4% of sessions. They are mostly reactive: the non-success rate is 36% before a switch against an 8% baseline. — [Copilot in the wild](https://arxiv.org/html/2608.00101v1)
- Bai et al. (measured): model efficiency differs sharply. GPT-6 Astra and Sonnet 5 resolve similar shares (85.4% vs 86.7%), but Sonnet 5 uses about 3× the tokens. Cost per resolved task: Sonnet 5 $0.85, Kimi K3 $0.90, GPT-6 Astra $1.95. Token and dollar rankings of models agree only weakly (Kendall τ = 0.21). — [Bai et al.](https://arxiv.org/html/2604.22750)
- Librarian (arXiv:2605.27787): a persistent search sub-agent lowers energy per episode on SWE-bench Verified and SWE-Bench-Live, attributed mainly to fewer output tokens. (snippet; numbers not read) — [arXiv:2605.27787](https://arxiv.org/pdf/2605.27787)

**Reasoning effort**
- Torun & Yılmaz (measured): moving effort from high to medium cut cost by 17–40% across cells, with all tests passing. Against Claude Code at medium effort the difference was −13% (CI −23 to −2). — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)
- Bai et al. conclude that context management, not limiting reasoning, is the main cost lever. Within a problem, extra tokens buy almost no success (β = +0.03). Going from the cheapest run to the second-cheapest adds 4.4 pp of accuracy, and spending beyond that adds nothing reliable. — [Bai et al.](https://arxiv.org/html/2604.22750)

**Harness choice and turn count**
- Bai et al. (measured; 4 models, 500 tasks): mini-SWE-agent uses 79% fewer tokens than OpenHands (0.34M vs 1.60M per task) at similar resolve rates (91.3% vs 90.1%). It makes half as many LLM calls (19.3 vs 38.8), with almost the same observation size per call (478 vs 504 tokens). — [Bai et al.](https://arxiv.org/html/2604.22750)
- TurnCost: turn count explains 84% of the variance in log trajectory cost (exponent 1.23), against 4% for mean observation size. Cost per turn is stable (CV 0.28). From the first to the tenth decile of turn count, median cost rises 7×, while median observation size falls from 655 to 334 tokens. — [TurnCost PDF](https://arxiv.org/pdf/2610.15093)
- Torun & Yılmaz: single-turn gains of 40–61% shrank to within noise in multi-turn sessions. Several per-call savings raised total cost by adding calls. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)

### Inferences
- **Lever "cap prompts at 100k / compact"**: the evidence is mixed. It needs a cache-rebuild penalty. Copilot data shows compaction costs about 66% of the next call's cache hits plus extra time. By TurnCost's break-even, compaction pays only when many turns remain. The report should estimate savings as (tokens removed × cache-read price × expected remaining turns) − (rebuild write cost + summarisation call). Compaction should be recommended for long sessions that are still running, not near their end.
- **Lever "keep cache warm (avoid >5-min pauses)"**: strongly supported by measured data. Copilot hit rates fall from at least 95% under 2 minutes, to about 70% at 2–10 minutes, to about 0–5% over 10 minutes. TraceLab's simulated 5-minute TTL gives about 94% hit rate against 98.6% at 1 hour. The tool could also suggest the 1-hour cache TTL where the provider offers it, given the median human gap (TraceLab 1.4 min; p90 20.6 min).
- **Lever "subagents on a mid-tier model"**: supported when the cheaper model runs in a separate context, such as a subagent or a whole session. A cheaper model swapped into the same transcript is a different case. The TurnCost inequality p_weak_in < p_strong_cache should be checked: with Anthropic's 0.1× cache-read price, Haiku fresh input is not below Opus cache read for a large shared prefix. Copilot measured an 8% hit rate after a model switch. The report should warn against mid-session /model switches.
- **New levers to add**: (a) lower reasoning effort (−17 to −40%, measured); (b) cut turns or calls, since turn count is the main cost driver; (c) fix prefix instability (cache-write spikes on resumed turns, D1–D4); (d) choice of harness or agent (79% token difference at equal success).
- **Downgrade "tool-output truncation" as a lever**: tool outputs are about 3–6% of billed cost, and a measured −38% cut in tool-output tokens raised billed cost by 7%.

### Gaps
- None of these papers measured energy (as opposed to cost) for compaction, caching or effort levers. Energy effects have to be inferred through our own per-token model.
- The Complexity Trap, AgentDiet and Don't Break the Cache numbers are from abstracts or snippets. I did not verify their tables.
- No paper measured Claude Code's own auto-compact or `/compact` cache-rebuild cost. The Copilot figures are the closest proxy.
- Reasoning-effort evidence comes from one production agent with 2–3 sessions per cell.

## Q3. Papers analysing real-world agent logs/telemetry at scale; metrics and visualisations

### Takeaway
Two large real-world studies now exist. TraceLab builds on local Claude Code and Codex JSONL logs, the same input our tool reads. Copilot in the wild uses 13.5M production sessions. Both use CDFs, hit rate against idle time, and per-step breakdowns of prefix vs append vs output. Several smaller papers import Claude Code transcripts for cost observability.

### Cited Findings
- TraceLab builds its dataset from "externally visible logs, including token metadata". Claude Code and Codex persist a log of every session by default. Its figures include: prefix vs append scatter (Fig 1); append-length share by step count against token share (Fig 2); output attribution by model (Fig 3); per-step output distribution (Fig 4); decode speed against context length (Fig 6); tool-call counts and latency (Figs 7–9); an example session progression (Fig 10); cache hit rate against preceding idle time (Fig 11); and eviction-timeout trade-off curves (Fig 12). Its own metrics are prefill amplification and the storage ratio of suspended to active KV. — [TraceLab](https://arxiv.org/html/2606.30560)
- Copilot in the wild uses CDFs of tokens, duration and cache hit rate, diurnal and weekday/weekend plots, and bar charts of models, tools and switches. It also shows a failure-loop timeline and an idle predictor (ROC-AUC 0.73 for idle over 60 s). It defines turn archetypes: deep-loop read 30.5%, LLM-only 20.2%, multi-cycle edit 19.0%, multi-cycle other 13.2%, deep-loop with failures 9.1%, deep-loop run 8.1%. User archetypes are Readers 41.7%, Coders 30.4%, Terminal 11.0%, Deep-loop 9.2% and Chat-only 7.6%. Tool mix: get_file 35.0%, run_command 17.0%, replace_string 9.8%. 93% of tool batches are single-tool. — [Copilot in the wild](https://arxiv.org/html/2608.00101v1)
- Torun & Yılmaz report cost by token type (Fig 1), first-call prompt per turn (Fig 2), cost across harness states with whiskers (Fig 3), and effort-reduction bars (Fig 4). They give 95% Welch intervals on cost ratios. They also ran a retroactive defect scan over 239 stored sessions using only usage fields. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)
- "AI Observability for Developer Productivity Tools" (arXiv:2604.17092) imports Claude Code transcripts from local session files and checks token counts against billing. Validation covered 3 sessions and 375 API calls, so it is a tooling demo. (snippet) — [arXiv:2604.17092](https://arxiv.org/pdf/2604.17092)
- "The AI Era's Lines of Code? A Case Study on What an Engineer's Token Spend Measures" (arXiv:2611.13396) and "Inference Economics of Enterprise Coding Agents" (arXiv:2607.13080) also analyse token spend from real usage. Neither was read. (snippet) — [arXiv:2611.13396](https://arxiv.org/pdf/2611.13396); [arXiv:2607.13080](https://arxiv.org/pdf/2607.13080)

### Inferences
- TraceLab's prefix/append/output decomposition, its hit-rate-vs-idle curve and its "prefill amplification" metric can all be computed directly from the JSONL logs we already read. Those would be report panels backed by published precedent.
- Copilot's turn archetypes (classified from tool sequences and failures) would let the report show where cost concentrates, for example in "deep-loop with failures" turns.

### Gaps
- I found no public dataset of raw Claude Code traces. TraceLab's data availability was not checked.
- Copilot's numbers come from a hosted multi-model product and may not transfer to Claude Code's caching.

## Q4. Wasted / avoidable tokens and calls, and how to detect them from logs

### Takeaway
Detectable waste falls into four kinds: cache breaks (idle gaps, model switches, prefix mutation, compaction), failure loops (failed commands that are retried), re-reads and re-edits of files, and silent accounting bugs. Most of them can be flagged from usage fields and tool-call sequences without the content.

### Cited Findings
- Cache-break diagnostics from usage numbers alone. The "shortfall rule" flags a call whose first cache read drops below the previous prompt size. A "never-drop" rule is also defined. The shortfall rule flagged 29 of 31 sessions recorded before the fix as having prefix mutation (D2). — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)
- CacheLint (arXiv:2610.34817, Zhang et al., Oct 2026) studied 120 prompt-caching pull requests in 10 open-source agents. 90% (108) of mis-integrations are silent. 72% (86) are "silent waste", where the cache stops hitting and only the bill shows it. 18% (22) are "wrong telemetry", where cache-token counts are parsed, summed or displayed wrongly. One example: Cline hardcoded cache-creation tokens to 0, so its usage readout showed no caching while the cache kept hitting. Another: a renamed model slipped past a caching gate. Statically, CacheLint reaches 0.71 precision and 0.78 recall. On 571 projects in the wild it found 32 mis-integrations at 0.86 precision, with 18 upstream fixes, including one in Anthropic's SDK. — [Silent and Costly PDF](https://arxiv.org/pdf/2610.34817)
- Failure loops in Copilot: tool failures occur in 9% of turns. "Deep-loop with failures" turns (9.1%) have a median of 36 LLM calls, 4× the median turn, and failure-driven compute amplification reaches up to 4×. Failed run_build outputs are 7–8× more tokens at the median. A failed run_command takes 48× longer at P95. — [Copilot in the wild](https://arxiv.org/html/2608.00101v1)
- Redundant file operations: against the cheapest run of the same problem, the most expensive run makes 1.34 more file re-views and 2.81 more file re-edits. Run-to-run variance accounts for 25.2% of the variance in log tokens, and the most expensive run of a task averages 2.39× the cheapest. — [Bai et al.](https://arxiv.org/html/2604.22750)
- Work vs heat: in controlled rename tasks, about 80% (74–83%) of a successful run's tokens are "heat", turns that leave the requested change unmoved (reads, searches, test runs, edits outside the goal). Heat is classified per turn by whether the turn advances the fraction of target blocks in place. — [Aspuru-Guzik & Bernales, arXiv:2611.23375](https://arxiv.org/abs/2611.23375v1)
- TurnCost scans for truncation markers in observations and classifies the agent's next call as a narrowed re-query, an identical retry, a termination or neither. This is a regex-based detector of re-queries caused by truncation. — [TurnCost PDF](https://arxiv.org/pdf/2610.15093)
- AgentDiet classes waste as "useless, redundant, expired" information and says it is widespread in all trajectories. (snippet) — [arXiv:2509.23586](https://arxiv.org/abs/2509.23586v2)
- SWEnergy (arXiv:2512.09543) reports measured waste patterns: AutoCodeRover loops resubmitting the same failing test or malformed call; ReAct agents repeating steps; OpenHands issuing broad greps with huge outputs. — [SWEnergy](https://arxiv.org/html/2512.09543)
- AgentStop (arXiv:2605.15206) measured a failed SWE-bench Verified run with Qwen3-Coder-30B-A3B on a consumer device at 3,004.6 mWh. The first 10 steps account for most of the energy: about 60% in one version of the paper and 80% in another. Its lever is terminating likely-failing runs early. (snippet) — [AgentStop](https://arxiv.org/html/2605.15206)
- Budget alerts set at the 75th percentile of single-run consumption avoid about 31% of execution cost. A hard token cap is worse, because it also stops successful runs. — [Bai et al.](https://arxiv.org/html/2604.22750)

### Inferences
- **Concrete detectors for our report, all computable from JSONL usage fields and tool_use names or arguments:**
  1. A cache-break event: cache_read on a call falls well below the previous call's total prompt. Label its cause as an idle gap over 5 minutes, a model change, compaction, or an unexplained prefix mutation. The cost of each break is cache_creation × (write price − read price).
  2. Identical tool calls repeated within a session: the same Bash command after a non-zero exit, or the same file Read with no edit in between.
  3. Failure loops: three or more consecutive failed commands.
  4. Re-reads of the same file.
  5. A "heat share" proxy: turns with no Edit or Write tool call.
- **Self-check for our own parser**: the CacheLint "wrong telemetry" class is a warning for us. We should verify that cache_creation and cache_read are neither double-counted nor dropped, especially for Codex, where cached_tokens is a subset of input_tokens, and Anthropic, where cache fields are separate from input_tokens.

### Gaps
- No paper gave a validated precision/recall for log-based detection of redundant file reads or loops in Claude Code specifically.

## Q5. Per-task (rather than per-token) efficiency metrics

### Takeaway
Per-resolved-task metrics are now common: $ per resolved task, mgCO2e per resolved task, and kJ per run. Papers also recommend reporting cost as a distribution, because run-to-run variance is large. No paper gives a measured energy per resolved SWE-bench issue for a frontier API model.

### Cited Findings
- Ruf et al. (arXiv:2611.12128; SWE-bench Lite, OpenHands; estimated, output tokens only, Sweden grid 0.0256 kgCO2e/kWh):

  | Model | Cost/task | kWh/task | mgCO2e/task | Resolved | mgCO2e/resolved |
  |---|---|---|---|---|---|
  | GPT-4.1-mini | $0.123 | 0.0023 | 128 | 25.0% | 511 |
  | Claude Opus 4.6 | $2.912 | 0.0417 | 1,936 | 68.9% | 2,811 |
  | GPT-5.3-codex | $0.495 | 0.0292 | 1,363 | 81.2% | 1,677 |

  The assumed energy per output token is 0.48 mWh (GPT-4.1-mini), 6.68 mWh (Opus 4.6) and 2.43 mWh (GPT-5.3-codex). Only 45–48 instances from 2 repositories were used, so these figures are lower bounds. — [Ruf et al.](https://arxiv.org/html/2611.12128)
- In the same paper's self-refinement study, mini at k = 3 matches GPT-4.1 accuracy within 1 point at about 25% lower cost and lower carbon (236 vs 354 mgCO2e). k = 5 exceeds GPT-4.1's carbon. — [Ruf et al.](https://arxiv.org/html/2611.12128)
- SWEnergy (Dec 2025; measured with RAPL and NVML on an RTX A2000; small models on SWE-bench Verified Mini). Energy per run ranges from 23 kJ (OpenHands) to 216 kJ (AutoCodeRover), a 9.4× difference. Energy correlates with runtime (R = 0.89) and with output tokens (R = 0.88). Almost nothing was resolved (4% at best), so energy per resolved issue is effectively undefined. — [SWEnergy](https://arxiv.org/html/2512.09543)
- Bai et al. report $ per resolved task ($0.85–$1.95 by model) and recommend showing users cost ranges rather than point estimates. The median per-task log-SD across runs is 0.23–0.26 on SWE tasks. 4.6% of "<15 min" tasks cost more than the average ">1 hour" task. — [Bai et al.](https://arxiv.org/html/2604.22750)
- Torun & Yılmaz report cost per session with a pass/fail per turn, so levers are judged on whole sessions with tests passing, not per call. — [Torun & Yılmaz](https://arxiv.org/abs/2612.11850)

### Inferences
- Our logs carry no ground-truth "resolved" label. Usable proxies are cost and energy per user turn, per session, per committed change (if git data were joined), or per session ending without failure loops. The report should present these as distributions (median and IQR), following Bai et al.
- Ruf et al.'s output-only accounting misses more than 99% of tokens. Our prompt-and-cache-aware estimate is a real differentiator, and the reasons for the divergence should be documented.

### Gaps
- I found no measured energy per resolved issue for a frontier API agent. All frontier-model figures are estimates.
- I did not find a paper that links per-session energy to developer outcomes, such as merged PRs, in real-world logs.
