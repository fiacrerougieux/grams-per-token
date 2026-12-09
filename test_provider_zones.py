"""Offline checks for data/provider_zones.json. Run: python3 -m unittest test_provider_zones -v"""
import json
import unittest
from pathlib import Path

import grid
import token_carbon as tc

HERE = Path(__file__).parent
CODES = json.loads((HERE / "zone_codes.json").read_text())
# Zones with data without paid or extra keys: EIA (US), NESO (GB), or a sourced annual fallback value.
KNOWN = {z for z in CODES["eia"] if z.startswith("US-")} | set(tc.FALLBACK_INTENSITY) | {"GB"}
SNAPSHOT = HERE / "data" / "openrouter_snapshot_2026-12-04" / "providers.json"
CONFIDENCE = {"official", "declared", "reported", "inferred", "unknown"}


def all_zone_lists(entry):
    yield entry["zones"]
    yield from entry.get("tags", {}).values()
    yield from entry.get("data_region", {}).values()


class ProviderZones(unittest.TestCase):
    def test_names_match_openrouter(self):
        raw = json.loads(SNAPSHOT.read_text())
        names = {p["name"] for p in raw.get("data", raw)}
        self.assertEqual([n for n in tc.PROVIDER_ZONES if n not in names], [])

    def test_all_declared_providers_are_mapped(self):
        raw = json.loads(SNAPSHOT.read_text())
        declared = [p["name"] for p in raw.get("data", raw) if p.get("datacenters")]
        missing = [n for n in declared if n not in tc.PROVIDER_ZONES]
        self.assertEqual(missing, [])

    def test_entries_well_formed(self):
        for name, e in tc.PROVIDER_ZONES.items():
            with self.subTest(name):
                self.assertIn(e["confidence"], CONFIDENCE)
                self.assertTrue(e["basis"])
                self.assertIsInstance(e["sources"], list)
                self.assertTrue(set(e.get("data_region", {})) <= {"us", "europe", "global"})

    def test_every_zone_resolves_to_a_zone_with_data(self):
        dc = grid.data_centers()
        if not dc:
            self.skipTest("Electricity Maps data centre map not cached and no network")
        for name, e in tc.PROVIDER_ZONES.items():
            for zs in all_zone_lists(e):
                for z in tc._expand(zs):
                    with self.subTest(provider=name, zone=z):
                        self.assertIn(grid.resolve_zone(z), KNOWN)


    def test_procurement_blocks_well_formed(self):
        n = 0
        for name, e in tc.PROVIDER_ZONES.items():
            pr = e.get("procurement")
            if not pr:
                continue
            n += 1
            with self.subTest(provider=name):
                self.assertIn(pr["matching"], {"hourly", "annual", "none", "unknown"})
                self.assertTrue(pr["claim"])
                self.assertTrue(pr["source"].startswith("https://"))
                self.assertIsInstance(pr["report_year"], int)
                self.assertIsInstance(pr["instruments"], list)
                if pr.get("via_host"):
                    self.assertIn(pr["via_host"], tc.PROVIDER_ZONES)
                if pr.get("hourly_cfe"):
                    self.assertEqual(pr["hourly_cfe"], "google")
        self.assertGreaterEqual(n, 10)

    def test_google_regions_used_have_cfe(self):
        for name in ("Google",):
            e = tc.PROVIDER_ZONES[name]
            for zs in all_zone_lists(e):
                for z in zs:
                    if z.startswith("gcp:"):
                        self.assertIn(z.split(":", 1)[1], tc.GOOGLE_CFE, z)

    def test_lookup_order_and_multisegment_tags(self):
        self.assertEqual(tc.provider_zones("Amazon Bedrock", "amazon-bedrock/eu-west-1")[0], ["aws:eu-west-1"])
        self.assertEqual(tc.provider_zones("Amazon Bedrock", None, "europe")[0], ["aws:eu-west-1"])
        self.assertEqual(tc.provider_zones("Amazon Bedrock")[0], ["aws:us-east-1", "aws:us-east-2", "aws:us-west-2"])
        self.assertEqual(tc.provider_zones("Azure", "azure/global"),
                         (tc._DB["groups"]["GLOBAL"], "unknown (endpoint tag azure/global)"))
        self.assertEqual(tc.provider_zones("Google", "google-vertex/global/flex"),
                         (tc._DB["groups"]["GLOBAL"], "unknown (endpoint tag google-vertex/global/flex)"))
        self.assertEqual(tc.provider_zones("Google", "google-vertex/global/priority")[0], tc._DB["groups"]["GLOBAL"])
        self.assertEqual(tc.provider_zones("Alibaba", "alibaba/fp8/us-east-1")[0], ["US-MIDA-PJM"])
        self.assertEqual(tc.provider_zones("Mistral", "mistral/nvfp4/eu")[0], ["FR"])
        self.assertEqual(tc.provider_zones("Mistral")[0], tc._DB["groups"]["GLOBAL"])
        self.assertEqual(tc.provider_zones("Fireworks")[0], tc._DB["groups"]["GLOBAL"])
        self.assertEqual(tc.provider_zones("Fireworks", "fireworks/us")[0],
                         ["US-MIDW-MISO", "US-MIDA-PJM", "US-CAL-CISO", "US-NW-BPAT", "US-SE-SOCO", "US-SW-AZPS"])
        self.assertEqual(tc.provider_zones("Nebius")[1], "official")
        self.assertEqual(tc.provider_zones("CoreWeave")[1], "official")
        self.assertEqual(tc.provider_zones("Amazon Nova")[1], "official")
        self.assertEqual(tc.provider_pue("Amazon Nova"), 1.14)
        self.assertEqual(tc.provider_pue("Nebius"), 1.25)
        self.assertEqual(tc.provider_pue_band("Baidu")[1], "class:chinese_hyperscale")
        self.assertEqual(tc.provider_pue("Azure"), 1.17)
        self.assertEqual(tc.provider_zones("Together", "together/us")[0], tc._DB["groups"]["US"])
        self.assertEqual(tc.provider_zones("DeepSeek"), (["CN"], "official"))
        self.assertIsNone(tc.provider_zones("No Such Provider"))

    def test_pinned_tag_extraction(self):
        self.assertEqual(tc._pinned_tag({"only": ["amazon-bedrock/eu-west-1"]}), "amazon-bedrock/eu-west-1")
        self.assertEqual(tc._pinned_tag({"order": ["azure/swedencentral"], "allow_fallbacks": False}),
                         "azure/swedencentral")
        self.assertIsNone(tc._pinned_tag({"order": ["azure/swedencentral"]}))
        self.assertIsNone(tc._pinned_tag({"only": ["amazon-bedrock/eu-west-1", "azure/swedencentral"]}))


if __name__ == "__main__":
    unittest.main()
