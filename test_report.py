"""Usage report: importers, normalising rules, offline estimation, totals, levers and safe rendering.

Fixtures in fixtures/usage/ are synthetic files in each tool's real log format (no real sessions).
"""
from __future__ import annotations

import base64
import contextlib
import hashlib
import io
import json
import os
import re
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

import grid
import report
import token_carbon as tc
import usage_import as ui

FIX = Path(__file__).resolve().parent / "fixtures" / "usage"
CLAUDE = FIX / "claude" / "projects"
CODEX = FIX / "codex" / "sessions"
OR_CSV = FIX / "openrouter" / "activity.csv"


def _no_network(*_a, **_kw):
    raise AssertionError("network request made in offline mode")


class ModelNames(unittest.TestCase):
    def test_slugs(self):
        cases = {("claude-opus-5-5", "anthropic"): "anthropic/claude-opus-5.5",
                 ("claude-haiku-5-5-20261001", "anthropic"): "anthropic/claude-haiku-5.5",
                 ("claude-3-5-sonnet-20241022", "anthropic"): "anthropic/claude-3.5-sonnet",
                 ("claude-opus-4-6[1m]", "anthropic"): "anthropic/claude-opus-4.6",
                 ("claude-opus-5", "anthropic"): "anthropic/claude-opus-5",
                 ("gpt-5.4", "openai"): "openai/gpt-5.4",
                 ("gpt-6.2-astra", "openai"): "openai/gpt-6.2-astra",
                 ("deepseek/deepseek-v3.1", "openai"): "deepseek/deepseek-v3.1"}
        for (raw, maker), want in cases.items():
            self.assertEqual(ui.model_slug(raw, maker), want, raw)

    def test_size_tiers(self):
        self.assertEqual(report.size_tier("anthropic/claude-opus-5.5"), "flagship")
        self.assertEqual(report.size_tier("anthropic/claude-sonnet-5.5"), "mid")
        self.assertEqual(report.size_tier("anthropic/claude-haiku-5.5"), "small")
        self.assertEqual(report.size_tier("openai/codex-auto-review"), "unknown")
        self.assertEqual(report.size_tier("someone/never-heard-of-it"), "unknown")
        for model in ("anthropic/claude-opus-5.5", "openai/gpt-6.2-astra"):
            self.assertNotIn(model, tc.MODELS, "closed models must never be added to MODELS")


class ClaudeCodeImport(unittest.TestCase):
    def setUp(self):
        self.calls, self.st = ui.parse_claude_code(CLAUDE / "-home-dev-alpha" / "s-alpha-1.jsonl")
        self.by = {c.call_id.split(":")[1]: c for c in self.calls}

    def test_one_record_per_response(self):
        self.assertEqual(sorted(self.by), ["msg_A", "msg_B", "msg_E"])
        self.assertEqual(self.st.duplicates, 2)          # msg_A was written as three lines

    def test_cached_tokens_added_back(self):
        a = self.by["msg_A"]
        self.assertEqual(a.tokens_prompt, 12 + 4000 + 30000)
        self.assertEqual(a.tokens_cached, 30000)
        self.assertEqual(a.tokens_cache_write, 4000)
        self.assertEqual(a.tokens_out, 350)
        self.assertEqual(a.tokens_reasoning, 120)

    def test_names_provider_and_time(self):
        a = self.by["msg_A"]
        self.assertEqual(a.model, "anthropic/claude-opus-5.5")
        self.assertEqual(a.provider, "Anthropic")
        self.assertIn(a.provider, tc.PROVIDER_ZONES)
        self.assertEqual(a.created_at, "2026-11-02T09:00:04+00:00")   # the first line's own timestamp

    def test_skips_are_counted_not_fatal(self):
        self.assertEqual(self.st.skipped, 3)
        self.assertEqual(self.st.skipped_reasons, {"synthetic or API error message": 2, "bad JSON": 1})

    def test_numbers_only(self):
        blob = json.dumps([ui.as_dict(c) for c in self.calls])
        for text in ("refactor", "script", "/home/dev"):
            self.assertNotIn(text, blob)

    def test_subagent_file(self):
        calls, _ = ui.parse_claude_code(CLAUDE / "-home-dev-alpha" / "sess-1" / "subagents" / "agent-1.jsonl")
        self.assertEqual(len(calls), 1)
        self.assertTrue(calls[0].subagent)
        self.assertEqual(calls[0].model, "anthropic/claude-haiku-5.5")
        self.assertEqual(calls[0].tokens_prompt, 900)

    def test_provider_override(self):
        calls, _ = ui.parse_claude_code(CLAUDE / "-home-dev-alpha" / "s-alpha-1.jsonl", provider="Amazon Bedrock")
        self.assertEqual({c.provider for c in calls}, {"Amazon Bedrock"})


class CodexImport(unittest.TestCase):
    def test_usage_records_preferred_and_match_codex_totals(self):
        path = CODEX / "2026" / "11" / "02" / "rollout-new.jsonl"
        calls, st = ui.parse_codex(path)
        self.assertEqual(len(calls), 2)
        self.assertEqual({c.call_id for c in calls}, {"codex:resp_1", "codex:resp_2"})
        own = ui.codex_logged_totals(path)
        self.assertEqual(sum(c.tokens_prompt for c in calls), own["input_tokens"])
        self.assertEqual(sum(c.tokens_out for c in calls), own["output_tokens"])
        self.assertEqual(sum(c.tokens_cached for c in calls), own["cached_input_tokens"])
        second = next(c for c in calls if c.call_id == "codex:resp_2")
        self.assertEqual((second.tokens_prompt, second.tokens_cached), (18800, 16000))   # input already includes cache
        self.assertEqual(second.model, "openai/gpt-6.2-astra")
        self.assertEqual(second.provider, "OpenAI")

    def test_token_count_fallback_skips_repeated_totals(self):
        path = CODEX / "2026" / "11" / "02" / "rollout-old.jsonl"
        calls, st = ui.parse_codex(path)
        self.assertEqual(len(calls), 2)
        self.assertEqual(st.duplicates, 1)
        own = ui.codex_logged_totals(path)
        self.assertEqual(sum(c.tokens_prompt for c in calls), own["input_tokens"])
        self.assertEqual({c.model for c in calls}, {"openai/gpt-5.4"})


class OpenRouterImport(unittest.TestCase):
    def test_activity_csv(self):
        calls, st = ui.parse_openrouter(OR_CSV)
        self.assertEqual(len(calls), 2)
        self.assertEqual(st.duplicates, 1)
        ds = next(c for c in calls if c.model.startswith("deepseek"))
        self.assertEqual(ds.provider, "DeepInfra")           # the upstream provider, never "OpenRouter"
        self.assertEqual(ds.generation_time_ms, 9000)
        self.assertAlmostEqual(ds.logged_cost_usd, 0.0021)
        self.assertEqual(report.call_cost(ds), (0.0021, "billed"))


class Discovery(unittest.TestCase):
    def test_home_folders(self):
        with tempfile.TemporaryDirectory() as home:
            h = Path(home)
            (h / ".claude" / "projects").mkdir(parents=True)
            (h / ".codex" / "sessions").mkdir(parents=True)
            env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CONFIG_DIR", "CODEX_HOME", "XDG_CONFIG_HOME")}
            with mock.patch.dict(os.environ, env, clear=True), mock.patch.object(ui, "_home", return_value=h):
                self.assertEqual(ui.claude_dirs(), [(h / ".claude" / "projects").resolve()])
                self.assertEqual(ui.codex_dirs(), [(h / ".codex" / "sessions").resolve()])
            with mock.patch.dict(os.environ, {**env, "CLAUDE_CONFIG_DIR": str(FIX / "claude")}, clear=True), \
                    mock.patch.object(ui, "_home", return_value=h):
                self.assertEqual(ui.claude_dirs()[0], CLAUDE.resolve())

    def test_cache_rereads_only_changed_files(self):
        with tempfile.TemporaryDirectory() as d:
            store = ui.UsageStore(Path(d) / "c.sqlite")
            files = {"claude-code": ui.session_files([CLAUDE]), "codex": ui.session_files([CODEX])}
            first = ui.import_files(store, files)
            second = ui.import_files(store, files)
            self.assertEqual(first.files_read, 4)
            self.assertEqual((second.files_read, second.files_cached), (0, 4))
            self.assertEqual(sorted(c.call_id for c in first.calls), sorted(c.call_id for c in second.calls))
            self.assertEqual(second.stats["claude-code"].duplicates, first.stats["claude-code"].duplicates)
            store.close()


class Offline(unittest.TestCase):
    GEN = {"model": "deepseek/deepseek-v3.1", "provider_name": "DeepInfra", "created_at": "2026-11-04T12:00:00+00:00",
           "native_tokens_prompt": 24000, "native_tokens_cached": 20000, "native_tokens_completion": 600}

    def test_offline_makes_no_request_and_matches_annual_fallback(self):
        with mock.patch.object(urllib.request, "urlopen", side_effect=_no_network):
            off = tc.footprint(dict(self.GEN), offline=True)
        with mock.patch.object(tc.grid, "intensity", return_value=None):
            ref = tc.footprint(dict(self.GEN))
        self.assertEqual((off.usage_g_low, off.usage_g_mid, off.usage_g_high),
                         (ref.usage_g_low, ref.usage_g_mid, ref.usage_g_high))
        self.assertTrue(all(z["source"].startswith("fallback") for z in off.zones if z["carbonIntensity"]))

    def test_fresh_install_resolves_provider_regions_offline(self):
        import re as _re
        regions = set(_re.findall(r'"((?:aws|gcp|azure):[a-z0-9-]+)"', (Path(tc.DATA) / "provider_zones.json").read_text()))
        with mock.patch.object(grid, "data_centers", return_value={}):
            for r in regions:
                self.assertNotIn(":", grid.resolve_zone(r, offline=True), r)
            with mock.patch.object(urllib.request, "urlopen", side_effect=_no_network):
                f = tc.footprint({**self.GEN, "model": "anthropic/claude-sonnet-5.5", "provider_name": "Amazon Bedrock"},
                                 total_b=700, active_b=35, offline=True)
        self.assertGreater(f.usage_g_mid, 0)

    def test_fallback_agrees_with_cached_map(self):
        dc = grid.data_centers(offline=True)
        for k, zone in grid.REGION_FALLBACK.items():
            if k in dc:
                self.assertEqual(dc[k]["zoneKey"], zone, k)

    def test_env_switch_and_override(self):
        with mock.patch.dict(os.environ, {"GPT_OFFLINE": "1"}):
            self.assertTrue(grid.is_offline())
            with mock.patch.object(urllib.request, "urlopen", side_effect=_no_network):
                self.assertIsNone(grid.intensity("GB", "2026-11-04T12:00:00Z"))
            with grid.offline_mode(False):
                self.assertFalse(grid.is_offline())
        with mock.patch.dict(os.environ, {"GPT_OFFLINE": ""}):
            self.assertFalse(grid.is_offline())


def _call(**kw) -> ui.Call:
    base = dict(call_id="t:1", agent="claude-code", model_raw="x", model="anthropic/claude-opus-5.5",
                provider="Anthropic", created_at="2026-11-02T09:00:00+00:00", tokens_prompt=40000,
                tokens_cached=30000, tokens_cache_write=4000, tokens_out=300, session_hash="s", project_hash="p")
    base.update(kw)
    return ui.Call(**base)


class Estimation(unittest.TestCase):
    def test_open_weight_call_matches_footprint(self):
        c = _call(model="deepseek/deepseek-v3.1", provider="DeepInfra", tokens_cache_write=0, agent="openrouter")
        e = report.estimate_call(c)
        gen, usage = report._gen(c, {})
        f = tc.footprint(gen, usage=usage, offline=True)
        self.assertEqual((e["lo"], e["mid"], e["hi"]), (f.usage_g_low, f.usage_g_mid, f.usage_g_high))
        self.assertEqual(e["kind"], "published")
        self.assertTrue(e["located"])

    def test_closed_model_range_spans_both_size_runs(self):
        c = _call()
        e = report.estimate_call(c)
        gen, usage = report._gen(c, {})
        pairs = report.tier_pairs("flagship")
        lo = tc.footprint(gen, *pairs["low"], usage=usage, offline=True)
        mid = tc.footprint(gen, *pairs["mid"], usage=usage, offline=True)
        hi = tc.footprint(gen, *pairs["high"], usage=usage, offline=True)
        self.assertEqual((e["lo"], e["mid"], e["hi"]), (lo.usage_g_low, mid.usage_g_mid, hi.usage_g_high))
        self.assertLess(e["lo"], e["mid"])
        self.assertLess(e["mid"], e["hi"])
        self.assertEqual((e["kind"], e["tier"]), ("estimated", "flagship"))
        self.assertIn("[estimated size]", mid.summary())

    def test_totals_add_low_mid_high_separately(self):
        calls = [_call(call_id=f"t:{i}", tokens_prompt=20000 + 5000 * i) for i in range(3)]
        est = {c.call_id: report.estimate_call(c) for c in calls}
        rep = report.build_report(calls, est, [], sources=[], skipped={}, names=None, share=False, notes=[], method="m")
        for k in ("lo", "mid", "hi", "emb"):
            self.assertAlmostEqual(rep["total"][k], sum(e[k] for e in est.values()), delta=1e-5 * rep["total"][k])

    def test_list_price_cost(self):
        c = _call(tokens_prompt=1_000_000, tokens_cached=600_000, tokens_cache_write=100_000, tokens_out=10_000)
        p = report.list_price(c.model)
        want = (300_000 * p["input"] + 600_000 * p["cache_read"] + 100_000 * p["cache_write"] + 10_000 * p["output"]) / 1e6
        usd, basis = report.call_cost(c)
        self.assertAlmostEqual(usd, want)
        self.assertEqual(basis, "list")


class Levers(unittest.TestCase):
    def test_cache_rebuild_after_pause(self):
        calls, _ = ui.parse_claude_code(CLAUDE / "-home-dev-alpha" / "s-alpha-1.jsonl")
        levers = {lv.key: lv for lv in report.find_levers(calls)}
        self.assertIn("warm_cache", levers)
        (cid, v), = levers["warm_cache"].variants.items()
        self.assertTrue(cid.startswith("claude-code:msg_E"))
        self.assertEqual(v, {"cached": 36005 - 5, "cache_write": 0})

    def test_subagent_and_compaction_levers(self):
        sub = _call(call_id="t:sub", subagent=True)
        small_sub = _call(call_id="t:haiku", subagent=True, model="anthropic/claude-haiku-5.5")
        big = _call(call_id="t:big", tokens_prompt=200_000, tokens_cached=180_000, tokens_cache_write=10_000)
        levers = {lv.key: lv for lv in report.find_levers([sub, small_sub, big])}
        self.assertEqual(set(levers["subagent_mid_tier"].variants), {"t:sub"})
        self.assertEqual(levers["compact_context"].variants["t:big"],
                         {"prompt": 100_000, "cached": 90_000, "cache_write": 5_000})
        base = {c.call_id: report.estimate_call(c) for c in (sub, big)}
        for lv in levers.values():
            alt = {cid: report.estimate_call(next(c for c in (sub, small_sub, big) if c.call_id == cid), v)
                   for cid, v in lv.variants.items()}
            s = report.lever_savings(lv, base, alt, sum(e["mid"] for e in base.values()))
            self.assertGreater(s["saved_g"][1], 0)
            self.assertLessEqual(s["saved_g"][0], s["saved_g"][2])


class EndToEnd(unittest.TestCase):
    def _run(self, *extra) -> tuple[str, dict]:
        d = tempfile.mkdtemp()
        args = ["--yes", "--no-cache", "--claude-dir", str(CLAUDE), "--codex-dir", str(CODEX),
                "--openrouter-csv", str(OR_CSV), "--out", d, *extra]
        with mock.patch.object(urllib.request, "urlopen", side_effect=_no_network), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(report.main(args), 0)
        return (Path(d) / "report.html").read_text(encoding="utf-8"), json.loads((Path(d) / "report.json").read_text(encoding="utf-8"))

    def test_report_numbers(self):
        _html, rep = self._run()
        self.assertEqual(rep["total"]["calls"], 3 + 1 + 2 + 2 + 2)
        self.assertEqual({s["agent"]: s["calls"] for s in rep["sources"]},
                         {"Claude Code": 4, "Codex CLI": 4, "OpenRouter": 2})
        self.assertLessEqual(rep["total"]["lo"], rep["total"]["mid"])
        self.assertLessEqual(rep["total"]["mid"], rep["total"]["hi"])
        models = {m["model"]: m for m in rep["models"]}
        self.assertEqual(models["deepseek/deepseek-v3.1"]["kind"], "published")
        self.assertEqual(models["deepseek/deepseek-v3.1"]["located_calls"], 1)
        self.assertEqual(models["anthropic/claude-opus-5.5"]["kind"], "estimated")
        self.assertIn("warm_cache", {a["key"] for a in rep["advice"] + rep["advice_other"]})
        self.assertEqual(rep["coverage"], list(tc.RANGE_COVERAGE))

    def test_html_is_inert_and_self_contained(self):
        html, rep = self._run()
        csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html).group(1)
        self.assertIn("default-src 'none'", csp)
        scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
        self.assertEqual(len(scripts), 1)
        sha = base64.b64encode(hashlib.sha256(scripts[0].encode()).digest()).decode()
        self.assertIn(f"'sha256-{sha}'", csp)
        self.assertNotRegex(html, r'(?:src|href|action)\s*=\s*"(?:https?:)?//')   # nothing loaded from elsewhere
        data = re.search(r'<script type="application/json" id="report-data">(.*?)</script>', html, re.S).group(1)
        self.assertNotIn("<", data)
        self.assertEqual(json.loads(data)["total"], rep["total"])
        # Log text never reaches the report, and a value carrying markup stays escaped data.
        for text in ("alert", "onerror", "refactor"):
            self.assertNotIn(text, html)
        self.assertNotIn("<b>app</b>", html)

    def test_project_names_and_share_export(self):
        _h, rep = self._run()
        self.assertTrue(all(re.fullmatch(r"project [0-9a-f]{6}", p["project"]) for p in rep["projects"]))
        _h, named = self._run("--project-names")
        self.assertIn("alpha", {p["project"] for p in named["projects"]})
        html, shared = self._run("--share")
        self.assertEqual({p["project"] for p in shared["projects"]}, {"Project A", "Project B", "Project C"})
        self.assertEqual(set(shared["series"]), {"week"})
        self.assertTrue(all(s["when"].startswith("week of ") for s in shared["sessions"]))
        self.assertNotIn("T", shared["generated"])
        self.assertNotIn("alpha", html)


if __name__ == "__main__":
    unittest.main()
