"""Offline tests: python3 -m unittest test_grid -v"""
import json
import unittest
from unittest import mock

import grid
import token_carbon as tc

ENTSOE_XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<GL_MarketDocument xmlns="urn:iec62325.351:tc57wg16:451-6:generationloaddocument:3:0">
 <TimeSeries><inBiddingZone_Domain.mRID>10YFR-RTE------C</inBiddingZone_Domain.mRID>
  <MktPSRType><psrType>B14</psrType></MktPSRType>
  <Period><timeInterval><start>2026-11-03T04:00Z</start><end>2026-11-03T05:00Z</end></timeInterval>
   <resolution>PT15M</resolution>
   <Point><position>1</position><quantity>40000</quantity></Point>
   <Point><position>2</position><quantity>40000</quantity></Point></Period></TimeSeries>
 <TimeSeries><inBiddingZone_Domain.mRID>10YFR-RTE------C</inBiddingZone_Domain.mRID>
  <MktPSRType><psrType>B04</psrType></MktPSRType>
  <Period><timeInterval><start>2026-11-03T04:00Z</start><end>2026-11-03T05:00Z</end></timeInterval>
   <resolution>PT15M</resolution>
   <Point><position>1</position><quantity>10000</quantity></Point>
   <Point><position>2</position><quantity>10000</quantity></Point></Period></TimeSeries>
 <TimeSeries><outBiddingZone_Domain.mRID>10YFR-RTE------C</outBiddingZone_Domain.mRID>
  <MktPSRType><psrType>B10</psrType></MktPSRType>
  <Period><timeInterval><start>2026-11-03T04:00Z</start><end>2026-11-03T05:00Z</end></timeInterval>
   <resolution>PT15M</resolution>
   <Point><position>1</position><quantity>99999</quantity></Point></Period></TimeSeries>
</GL_MarketDocument>"""

ENTSOE_A03_XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<GL_MarketDocument xmlns="urn:iec62325.351:tc57wg16:451-6:generationloaddocument:3:0">
 <TimeSeries><inBiddingZone_Domain.mRID>10YFR-RTE------C</inBiddingZone_Domain.mRID>
  <curveType>A03</curveType>
  <MktPSRType><psrType>B14</psrType></MktPSRType>
  <Period><timeInterval><start>2026-11-03T04:00Z</start><end>2026-11-03T05:00Z</end></timeInterval>
   <resolution>PT15M</resolution>
   <Point><position>1</position><quantity>40000</quantity></Point></Period></TimeSeries>
 <TimeSeries><inBiddingZone_Domain.mRID>10YFR-RTE------C</inBiddingZone_Domain.mRID>
  <curveType>A01</curveType>
  <MktPSRType><psrType>B04</psrType></MktPSRType>
  <Period><timeInterval><start>2026-11-03T04:00Z</start><end>2026-11-03T05:00Z</end></timeInterval>
   <resolution>PT15M</resolution>
   <Point><position>1</position><quantity>10000</quantity></Point>
   <Point><position>2</position><quantity>10000</quantity></Point></Period></TimeSeries>
</GL_MarketDocument>"""

EIA_JSON = json.dumps({"response": {"data": [
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "NG", "value": 5000},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "SUN", "value": 0},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "WAT", "value": 3000},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "BAT", "value": -500},
    {"period": "2026-11-03T03", "respondent": "CISO", "fueltype": "NG", "value": 9999},
]}}).encode()

EIA_PARTIAL_LATEST_JSON = json.dumps({"response": {"data": [
    # Newest hour only has 1 fuel reported so far; previous hour has 4.
    {"period": "2026-11-03T05", "respondent": "CISO", "fueltype": "NG", "value": 5000},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "NG", "value": 5000},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "WAT", "value": 3000},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "SUN", "value": 1000},
    {"period": "2026-11-03T04", "respondent": "CISO", "fueltype": "NUC", "value": 1000},
]}}).encode()


def fake_secret(service, *envs):
    return None if service == "electricitymaps-api-key" else "x"


class GridTests(unittest.TestCase):
    def setUp(self):
        grid._mem.clear()

    @mock.patch("grid.secret", fake_secret)
    @mock.patch("grid._get", return_value=ENTSOE_XML)
    def test_entsoe(self, _):
        r = grid.intensity("FR", "2026-11-03T04:20:00Z")
        # 40 GW nuclear*12 + 10 GW gas*490 over 50 GW; storage charging ignored
        self.assertAlmostEqual(r["carbonIntensity"], (40000 * 12 + 10000 * 490) / 50000, delta=0.1)
        self.assertEqual(r["source"], "entso-e")
        self.assertEqual(r["datetime"], "2026-11-03T04:15:00+00:00")

    @mock.patch("grid.secret", fake_secret)
    @mock.patch("grid._get", return_value=ENTSOE_A03_XML)
    def test_entsoe_a03_forward_fill(self, _):
        r = grid.intensity("FR", "2026-11-03T04:20:00Z")
        # Nuclear (A03, pos 1 only) carries forward to pos 2 (04:15) alongside 10 GW gas.
        self.assertAlmostEqual(r["carbonIntensity"], (40000 * 12 + 10000 * 490) / 50000, delta=0.1)
        self.assertEqual(r["datetime"], "2026-11-03T04:15:00+00:00")

    @mock.patch("grid.secret", fake_secret)
    @mock.patch("grid._get", return_value=EIA_JSON)
    def test_eia(self, _):
        r = grid.intensity("US-CAL-CISO", "2026-11-03T04:30:00Z")
        self.assertAlmostEqual(r["carbonIntensity"], (5000 * 490 + 3000 * 24) / 8000, delta=0.1)
        self.assertEqual(r["source"], "eia")

    @mock.patch("grid.secret", fake_secret)
    @mock.patch("grid._get", return_value=EIA_PARTIAL_LATEST_JSON)
    def test_eia_skips_partial_latest_hour(self, _):
        r = grid.intensity("US-CAL-CISO", "2026-11-03T05:30:00Z")
        self.assertEqual(r["datetime"], "2026-11-03T04:00Z")
        expected = (5000 * 490 + 3000 * 24 + 1000 * 45 + 1000 * 12) / 10000
        self.assertAlmostEqual(r["carbonIntensity"], expected, delta=0.1)

    @mock.patch("grid.secret", fake_secret)
    @mock.patch("grid._get", return_value=EIA_JSON)
    def test_direct_basis(self, _):
        r = grid.intensity("US-CAL-CISO", "2026-11-03T04:30:00Z", basis="direct")
        self.assertAlmostEqual(r["carbonIntensity"], 5000 * 370 / 8000, delta=0.1)

    @mock.patch("grid.secret", fake_secret)
    def test_failed_lookup_not_cached(self):
        with mock.patch("grid._get", side_effect=TimeoutError("transient")):
            self.assertIsNone(grid.intensity("US-CAL-CISO", "2026-11-03T04:30:00Z"))
        with mock.patch("grid._get", return_value=EIA_JSON):
            r = grid.intensity("US-CAL-CISO", "2026-11-03T04:30:00Z")
            self.assertIsNotNone(r)
            self.assertEqual(r["source"], "eia")

    def test_resolve_cloud_region(self):
        with mock.patch("grid.data_centers", return_value={"gcp-us-central1": {"zoneKey": "US-CENT-SWPP"}}):
            self.assertEqual(grid.resolve_zone("gcp:us-central1"), "US-CENT-SWPP")
            self.assertEqual(grid.resolve_zone("SE-SE3"), "SE-SE3")

    @mock.patch("grid.intensity", return_value=None)
    def test_fallback(self, _):
        gen = {"model": "meta-llama/llama-3.1-70b-instruct", "provider_name": "X", "tokens_prompt": 10,
               "tokens_completion": 400, "generation_time": 5200, "created_at": "2026-11-03T05:00:00Z"}
        fp = tc.footprint(gen, zones=["FR"])
        self.assertTrue(fp.zones[0]["source"].startswith("fallback-ember-"))
        self.assertAlmostEqual(fp.usage_g_mid, tc.FALLBACK_INTENSITY["FR"] * fp.energy_wh / 1000)

    @mock.patch("grid.intensity", return_value=None)
    def test_even_length_true_median(self, _):
        gen = {"model": "meta-llama/llama-3.1-8b-instruct", "provider_name": "X", "tokens_prompt": 10,
               "tokens_completion": 100, "generation_time": 1000, "created_at": "2026-11-03T05:00:00Z"}
        fp = tc.footprint(gen, zones=["FR", "SG"])
        expected_mid = ((tc.FALLBACK_INTENSITY["FR"] + tc.FALLBACK_INTENSITY["SG"]) / 2) * fp.energy_wh / 1000
        self.assertAlmostEqual(fp.usage_g_mid, expected_mid)
        self.assertLess(fp.usage_g_mid, fp.usage_g_high)
        self.assertGreater(fp.usage_g_mid, fp.usage_g_low)

    @mock.patch("grid.intensity", return_value=None)
    def test_unresolved_cloud_region_does_not_crash(self, _):
        gen = {"model": "meta-llama/llama-3.1-8b-instruct", "provider_name": "X", "tokens_prompt": 10,
               "tokens_completion": 100, "generation_time": 1000, "created_at": "2026-11-03T05:00:00Z"}
        with mock.patch("grid.data_centers", return_value={}):
            fp = tc.footprint(gen, zones=["aws:us-east-1", "FR"])
        self.assertAlmostEqual(fp.usage_g_mid, tc.FALLBACK_INTENSITY["FR"] * fp.energy_wh / 1000)
        self.assertTrue(any("aws:us-east-1" in n for n in fp.notes))

    @mock.patch("grid.intensity", return_value=None)
    def test_quantization_and_custom_silicon_notes(self, _):
        gen = {"model": "deepseek/deepseek-chat", "provider_name": "Groq", "tokens_prompt": 100,
               "tokens_completion": 200, "latency": 500, "generation_time": 2000,
               "created_at": "2026-11-03T05:00:00Z"}
        fp_native = tc.footprint(gen, zones=["FR"])
        fp_fp16 = tc.footprint(gen, zones=["FR"], quantization="fp16")
        # DeepSeek V3 natively FP8 uses half the GPUs of FP16 (16 vs 32)
        self.assertLess(fp_native.energy_wh, fp_fp16.energy_wh * 0.6)
        self.assertTrue(any("Groq LPU" in n for n in fp_native.notes))
        self.assertTrue(any("FP8" in n for n in fp_native.notes))

    @mock.patch("grid.intensity", return_value=None)
    def test_mixed_basis_note(self, _):
        gen = {"model": "meta-llama/llama-3.1-8b-instruct", "provider_name": "X", "tokens_prompt": 10,
               "tokens_completion": 100, "generation_time": 1000, "created_at": "2026-11-03T05:00:00Z"}
        # FR (Ember lifecycle) + US-CAL-CISO (eGRID direct)
        fp = tc.footprint(gen, zones=["FR", "US-CAL-CISO"])
        self.assertTrue(any("mix lifecycle and direct" in n for n in fp.notes))


if __name__ == "__main__":
    unittest.main()
