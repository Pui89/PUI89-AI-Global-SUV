"""Integration checks for the committed synthetic HEV flood scenarios.

These fixtures are software test cases only, never vehicle measurements or safety evidence.
"""
from __future__ import annotations

import json
from pathlib import Path
import unittest

from src.pui89_suv.hev_flood_safety import Signal, assess


FIXTURE_PATH = Path(__file__).parent / "fixtures" / "hev_flood_scenarios.json"


class HevFloodFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with FIXTURE_PATH.open("r", encoding="utf-8") as handle:
            cls.payload = json.load(handle)

    def test_fixture_declares_synthetic_evidence_only(self):
        self.assertEqual(
            self.payload.get("evidence_type"),
            "SYNTHETIC_TEST_FIXTURE_NOT_VEHICLE_DATA",
        )
        self.assertEqual(self.payload.get("schema_version"), "1.0")

    def test_fixture_ids_are_unique_and_scenarios_are_present(self):
        scenarios = self.payload.get("scenarios", [])
        self.assertGreater(len(scenarios), 0)
        ids = [scenario.get("id") for scenario in scenarios]
        self.assertTrue(all(ids))
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_fixture_matches_the_committed_assessment_engine(self):
        for scenario in self.payload["scenarios"]:
            with self.subTest(scenario=scenario.get("id")):
                statuses = scenario.get("statuses", {})
                signals = [
                    Signal(
                        name=name,
                        value=value,
                        status=statuses.get(name, "VALID"),
                    )
                    for name, value in scenario.get("signals", {}).items()
                ]
                result = assess(signals)
                self.assertEqual(
                    result.state,
                    scenario["expected"],
                    msg=f'{scenario.get("id")} ({scenario.get("name")}): '
                    f"expected {scenario['expected']}, got {result.state}",
                )
                # A synthetic NORMAL result must never be represented as a safety clearance.
                if result.state == "NORMAL":
                    self.assertIn("not proof", result.recommendation.lower())


if __name__ == "__main__":
    unittest.main()
