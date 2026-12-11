"""Settlement re-estimates energy from what was executed and reports per accepted result."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import router

SMALL = "meta-llama/llama-3.1-8b-instruct"
LARGE = "meta-llama/llama-3.3-70b-instruct"


def _ep(provider: str, tag: str, model: str) -> router.EndpointScore:
    s = router.score_endpoint({"provider_name": provider, "tag": tag, "quantization": "fp8"},
                              "2026-12-01T00:00:00Z", model=model,
                              prompt_tokens=2000, output_tokens=500)
    assert s is not None and s.energy_wh_mid is not None
    return s


@mock.patch("grid.intensity", return_value=None)
class SettlementTests(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.led = Path(self._td.name) / "l.jsonl"

    def tearDown(self):
        self._td.cleanup()

    def _log(self, chosen, baseline, ts="2026-12-01T00:00:00Z", **kw):
        return router.log_decision(self.led, chosen, baseline=baseline, at_iso=ts,
                                   prompt_tokens=2000, output_tokens=500, **kw)

    def test_same_tokens_reproduce_dispatch_energy(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        self._log(small, large, execution={"request_id": "r1", "success": True,
                                           "prompt_tokens": 2000, "completion_tokens": 500})
        rep = router.settle_decisions(self.led, live_grid=False)
        row = rep["decisions"][0]
        self.assertEqual(row["energy_basis"], "modelled_observed")
        self.assertAlmostEqual(row["settled_chosen_wh"], row["dispatch_chosen_wh"], places=9)
        self.assertAlmostEqual(rep["settled_chosen_g"], rep["dispatch_chosen_g"], places=6)

    def test_longer_output_than_forecast_raises_settled_energy(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        self._log(small, large, execution={"request_id": "r1", "success": True,
                                           "prompt_tokens": 2000, "completion_tokens": 4000})
        rep = router.settle_decisions(self.led, live_grid=False)
        row = rep["decisions"][0]
        self.assertGreater(row["settled_chosen_wh"], 2 * row["dispatch_chosen_wh"])
        self.assertGreater(rep["forecast_drift_pct"], 100.0)
        # The baseline is re-estimated for the same observed tokens, so the comparison stays like for like.
        self.assertGreater(rep["settled_baseline_g"], rep["dispatch_baseline_g"])

    def test_fallback_provider_is_charged_not_the_chosen_one(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        self._log(small, large, execution={"request_id": "r1", "success": True, "provider_name": "Together",
                                           "tag": "together/fp8", "prompt_tokens": 2000, "completion_tokens": 500})
        rep = router.settle_decisions(self.led, live_grid=False)
        row = rep["decisions"][0]
        self.assertEqual(row["chosen_tag"], "deepinfra/fp8")
        self.assertEqual(row["served_tag"], "together/fp8")

    def test_attempts_grouped_into_tasks_per_accepted_result(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        obs = {"prompt_tokens": 2000, "completion_tokens": 500}
        # Task A: two failed attempts, then accepted. Task B: API success but failed the acceptance check.
        self._log(small, large, task_id="A", execution={"request_id": "a1", "success": False, **obs})
        self._log(small, large, task_id="A", execution={"request_id": "a2", "success": True, "accepted": False, **obs})
        self._log(small, large, task_id="A", execution={"request_id": "a3", "success": True, **obs})
        self._log(small, large, task_id="B", execution={"request_id": "b1", "success": True, "accepted": False, **obs})
        # A forecast-only decision is not an attempt.
        self._log(small, large)
        rep = router.settle_decisions(self.led, live_grid=False)
        oc = rep["outcomes"]
        per_call = rep["decisions"][0]["attempt_wh"]
        self.assertEqual(rep["n_dispatched"], 4)
        self.assertEqual((oc["n_tasks"], oc["n_accepted"]), (2, 1))
        self.assertAlmostEqual(oc["attempts_per_task"], 2.0)
        self.assertAlmostEqual(oc["wh_per_accepted"], 4 * per_call, places=5)
        self.assertEqual(oc["baseline_basis"], "counterfactual: one attempt per task, all accepted")
        # Four small-model calls per accepted result can cost more than one large-model call.
        self.assertIsNotNone(oc["wh_saved_per_accepted_pct"])

    def test_nothing_accepted_reports_totals_but_no_per_result_figure(self, *_):
        small = _ep("DeepInfra", "deepinfra/fp8", SMALL)
        self._log(small, None, task_id="A", execution={"request_id": "a1", "success": False,
                                                       "prompt_tokens": 100, "completion_tokens": 10})
        rep = router.settle_decisions(self.led, live_grid=False)
        oc = rep["outcomes"]
        self.assertIsNone(oc["wh_per_accepted"])
        self.assertGreater(oc["total_wh"], 0.0)
        self.assertIn("n/a (nothing accepted)", router.format_settlement(rep))

    def test_metered_reading_replaces_model_and_is_labelled(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        self._log(small, large, execution={"request_id": "m1", "success": True, "prompt_tokens": 2000,
                                           "completion_tokens": 500, "metered_energy_wh": 0.5,
                                           "metered_boundary": "GPU board power x site PUE"})
        self._log(small, large, execution={"request_id": "m2", "success": True,
                                           "prompt_tokens": 2000, "completion_tokens": 500})
        rep = router.settle_decisions(self.led, live_grid=False)
        eb = rep["energy_basis"]
        self.assertEqual(rep["decisions"][0]["energy_basis"], "metered")
        self.assertAlmostEqual(rep["decisions"][0]["attempt_wh"], 0.5)
        self.assertAlmostEqual(eb["share"]["metered"] + eb["share"]["modelled_observed"], 1.0, places=3)
        self.assertEqual(eb["metered_boundaries"], ["GPU board power x site PUE"])
        out = router.format_settlement(rep)
        self.assertIn("Metered boundary", out)

    def test_arms_and_weekly_totals(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        obs = {"prompt_tokens": 2000, "completion_tokens": 500, "success": True}
        self._log(large, None, arm="control", task_id="c1", execution={"request_id": "c1", **obs})
        self._log(small, None, arm="trial", task_id="t1", execution={"request_id": "t1", **obs})
        self._log(small, None, arm="trial", task_id="t2", ts="2026-12-09T00:00:00Z",
                  execution={"request_id": "t2", **obs})
        rep = router.settle_decisions(self.led, live_grid=False)
        self.assertEqual(set(rep["arms"]), {"control", "trial"})
        self.assertLess(rep["arms"]["trial"]["wh_per_accepted"], rep["arms"]["control"]["wh_per_accepted"])
        self.assertEqual([w["week"] for w in rep["weekly"]], ["2026-W49", "2026-W50"])
        self.assertEqual([w["attempts"] for w in rep["weekly"]], [2, 1])
        self.assertIn("Arm trial", router.format_settlement(rep))

    def test_record_without_task_id_or_usage_settles_as_before(self, *_):
        small, large = _ep("DeepInfra", "deepinfra/fp8", SMALL), _ep("DeepInfra", "deepinfra/fp8", LARGE)
        self._log(small, large, execution={"request_id": "r1", "success": True})
        rep = router.settle_decisions(self.led, live_grid=False)
        row = rep["decisions"][0]
        self.assertEqual(row["energy_basis"], "modelled_forecast")
        self.assertEqual(row["task_id"], "r1")
        self.assertEqual(rep["claim_basis"], "realised")
        self.assertEqual(rep["forecast_drift_g"], 0.0)


if __name__ == "__main__":
    unittest.main()
