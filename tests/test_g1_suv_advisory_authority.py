"""G1 regression checks for the SUV's driver-advisory-only authority boundary."""
import unittest
from datetime import datetime, timezone

from pui89_car.intelligence import VehicleSignal, evaluate_vehicle_signals

NOW = datetime(2026, 12, 11, 10, 0, tzinfo=timezone.utc)
STAMP = "2026-12-11T10:00:00+00:00"


class SuvG1AdvisoryAuthorityTests(unittest.TestCase):
    def test_all_defined_required_signals_remain_human_reviewed_advisories(self):
        names = ("road_hazard", "water_on_route", "collision_risk",
                 "battery_anomaly", "thermal_anomaly", "tire_anomaly",
                 "brake_fault", "sensor_obstruction")
        signals = [
            VehicleSignal(name, True, "synthetic-fixture", STAMP,
                          f"fixture:{name}", "good")
            for name in names
        ]
        results = evaluate_vehicle_signals(
            signals, now=NOW, required_signals=names
        )
        self.assertEqual({item.code for item in results}, set(names))
        for item in results:
            with self.subTest(code=item.code):
                self.assertEqual(item.authority, "advisory_only")
                self.assertTrue(item.requires_human_review)
                payload = item.to_dict()
                for forbidden in ("steering", "throttle", "brake_command",
                                  "gear_command", "actuator_command"):
                    self.assertNotIn(forbidden, payload)

    def test_missing_or_stale_vehicle_signal_is_unknown_not_safe(self):
        results = evaluate_vehicle_signals(
            [VehicleSignal("water_on_route", False, "synthetic-fixture",
                           "2026-12-11T09:59:00+00:00", "fixture:water", "good")],
            now=NOW, max_age_seconds=10,
            required_signals=("water_on_route", "collision_risk"),
        )
        self.assertEqual(
            {item.code for item in results},
            {"water_on_route_stale", "collision_risk_missing"},
        )
        self.assertTrue(all(item.priority == "unknown" for item in results))

    def test_future_dated_signal_is_not_used(self):
        results = evaluate_vehicle_signals(
            [VehicleSignal("collision_risk", False,
                           "synthetic-fixture",
                           "2026-12-11T10:00:01+00:00",
                           "fixture:collision", "good")],
            now=NOW, required_signals=("collision_risk",),
        )
        self.assertEqual(results[0].code, "collision_risk_stale")
        self.assertEqual(results[0].authority, "advisory_only")


if __name__ == "__main__":
    unittest.main()
