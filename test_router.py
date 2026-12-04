"""Offline tests for router.py. Run: python3 -m unittest test_router -v"""
import unittest
from unittest import mock

import router

FAKE_DCS = {
    "azure-swedencentral": {"zoneKey": "SE-SE3"},
    "aws-eu-west-1": {"zoneKey": "IE"},
    "aws-us-east-1": {"zoneKey": "US-MIDA-PJM"},
    "gcp-europe-west1": {"zoneKey": "BE"},
}

SAMPLE_ENDPOINTS = [
    {"provider_name": "Azure", "tag": "azure/swedencentral", "quantization": "bf16", "status": 0},
    {"provider_name": "Amazon Bedrock", "tag": "amazon-bedrock/eu-west-1", "quantization": "bf16", "status": 0},
    {"provider_name": "Google", "tag": "google-vertex/europe", "quantization": "bf16", "status": 0},
    {"provider_name": "Google", "tag": "google-vertex/global/flex", "quantization": "bf16", "status": 0},
    {"provider_name": "DeepSeek", "tag": "deepseek/fp8", "quantization": "fp8", "status": 0},
    {"provider_name": "Amazon Bedrock", "tag": "amazon-bedrock/us-east-1", "quantization": "bf16", "status": -1},
]


class RouterTests(unittest.TestCase):
    @mock.patch("grid.intensity", return_value=None)
    @mock.patch("grid.data_centers", return_value=FAKE_DCS)
    def test_conservative_ranking_prefers_pinned_clean_regions(self, *_):
        ranked = router.rank_endpoints(SAMPLE_ENDPOINTS, strategy="high")
        tags = [s.tag for s in ranked]
        # Offline endpoint (status=-1) excluded.
        self.assertNotIn("amazon-bedrock/us-east-1", tags)
        # SE-SE3 (~35) < BE (~150) < IE (~257) < global (~497 max) < CN (~525).
        self.assertEqual(tags[:3], ["azure/swedencentral", "google-vertex/europe", "amazon-bedrock/eu-west-1"])
        self.assertTrue(ranked[0].pinned)
        self.assertEqual(ranked[0].provider_preference(), {"only": ["azure/swedencentral"], "allow_fallbacks": False})

    @mock.patch("grid.intensity", return_value=None)
    @mock.patch("grid.data_centers", return_value=FAKE_DCS)
    def test_pinned_only_and_confidence_filters(self, *_):
        pinned = router.rank_endpoints(SAMPLE_ENDPOINTS, pinned_only=True)
        self.assertTrue(all(s.pinned for s in pinned))
        self.assertNotIn("google-vertex/global/flex", [s.tag for s in pinned])

        official = router.rank_endpoints(SAMPLE_ENDPOINTS, min_confidence="official")
        self.assertTrue(all(s.confidence_base == "official" for s in official))

    @mock.patch("grid.intensity", return_value=None)
    @mock.patch("grid.data_centers", return_value=FAKE_DCS)
    def test_format_table(self, *_):
        ranked = router.rank_endpoints(SAMPLE_ENDPOINTS)
        out = router.format_table(ranked)
        self.assertIn("azure/swedencentral", out)
        self.assertIn("PUE", out)
        self.assertIn("Recommended OpenRouter provider filter", out)

    @mock.patch("grid.intensity", return_value=None)
    def test_btm_flag_and_pue_on_endpoint(self, *_):
        eps = [
            {"provider_name": "xAI", "tag": "xai/us", "quantization": "fp8", "status": 0},
            {"provider_name": "Google", "tag": "google-vertex/europe", "quantization": "bf16", "status": 0},
        ]
        with mock.patch("grid.data_centers", return_value=FAKE_DCS):
            ranked = router.rank_endpoints(eps)
        by_tag = {s.tag: s for s in ranked}
        self.assertEqual(by_tag["google-vertex/europe"].pue, 1.09)
        self.assertEqual(by_tag["google-vertex/europe"].pue_high, 1.09)
        self.assertEqual(by_tag["google-vertex/europe"].pue_source, "published")
        self.assertEqual(by_tag["xai/us"].pue, 1.18)
        self.assertEqual(by_tag["xai/us"].pue_high, 1.30)
        self.assertEqual(by_tag["xai/us"].pue_source, "class:ai_factory")
        self.assertTrue(by_tag["xai/us"].btm_power)
        self.assertTrue(by_tag["xai/us"].btm_blended)
        # BTM gas blend lifts xAI upper intensity above raw TVA/MISO grid (~423) to 600 direct.
        self.assertGreater(by_tag["xai/us"].intensity_high, 500.0)
        table = router.format_table(ranked)
        self.assertIn("[BTM!]", table)
        self.assertIn("1.10–1.30", table)
        self.assertIn("Provenance:", table)

    @mock.patch("grid.intensity", return_value=None)
    def test_published_pue_beats_unpublished_pue_band_on_same_zone(self, *_):
        # Same single grid zone (IE = 256): AWS published PUE 1.15 must beat an unpublished provider (high PUE 1.56).
        eps = [
            {"provider_name": "Amazon Bedrock", "tag": "amazon-bedrock/eu-west-1", "status": 0},
            {"provider_name": "DeepSeek", "tag": "deepseek", "status": 0},
        ]
        with mock.patch("grid.data_centers", return_value=FAKE_DCS), \
             mock.patch("token_carbon.provider_zones", return_value=(["IE"], "official")):
            ranked = router.rank_endpoints(eps, strategy="high")
        self.assertEqual(ranked[0].tag, "amazon-bedrock/eu-west-1")


if __name__ == "__main__":
    unittest.main()
