"""Regression tests for the repository audit of 8ce09f0 / de0a1c2 (reports/Repository audit 8ce09f0.md)."""
import unittest

import token_carbon as tc


class InputLengthContinuityTests(unittest.TestCase):
    """Finding 1: one extra input token must not switch benchmark curves."""

    def _wh(self, model, prompt, hardware):
        total, active = tc.MODELS[model]
        bits = tc.QUANT_TO_BITS[tc.MODEL_NATIVE_QUANT[model]]
        return tc.estimate_it_energy(model, None, total, active, 1000, prompt, 0, 30, bits,
                                     "model_native", False, hardware=hardware)["it_wh_mid"]

    def test_no_jump_and_no_saving_from_padding(self):
        for model in ("moonshotai/kimi-k2.5", "minimax/minimax-m2.5", "openai/gpt-oss-120b"):
            for hw in ("b200", "h200"):
                prev = None
                for n in (500, 1000, 2000, 3999, 4000, 4001, 6000, 8000, 12000):
                    wh = self._wh(model, n, hw)
                    if prev is not None:
                        self.assertGreaterEqual(wh, prev * 0.999, (model, hw, n))
                    prev = wh
                a, b = self._wh(model, 3999, hw), self._wh(model, 4000, hw)
                self.assertLess(abs(b - a) / a, 0.01, (model, hw))


if __name__ == "__main__":
    unittest.main()
