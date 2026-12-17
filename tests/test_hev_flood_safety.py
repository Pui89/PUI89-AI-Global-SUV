import unittest

from src.pui89_suv.hev_flood_safety import Signal, assess


def complete(**overrides):
    values = {
        "water_detected": False,
        "hv_insulation_fault": False,
        "battery_overtemperature": False,
        "bms_communication": True,
        "water_sensor_health": True,
        "flood_exposure_reported": False,
    }
    values.update(overrides)
    return [Signal(name, value) for name, value in values.items()]


class HevFloodAssessmentTests(unittest.TestCase):
    def test_clean_simulated_inputs_are_normal_but_not_a_safety_clearance(self):
        result = assess(complete())
        self.assertEqual(result.state, "NORMAL")
        self.assertIn("not proof", result.recommendation.lower())

    def test_water_detection_requires_stop_and_recovery(self):
        result = assess(complete(water_detected=True))
        self.assertEqual(result.state, "STOP_AND_RECOVER")

    def test_hv_insulation_fault_requires_stop_and_recovery(self):
        result = assess(complete(hv_insulation_fault=True))
        self.assertEqual(result.state, "STOP_AND_RECOVER")

    def test_overtemperature_requires_stop_and_recovery(self):
        result = assess(complete(battery_overtemperature=True))
        self.assertEqual(result.state, "STOP_AND_RECOVER")

    def test_bms_communication_loss_requires_stop_and_recovery(self):
        result = assess(complete(bms_communication=False))
        self.assertEqual(result.state, "STOP_AND_RECOVER")

    def test_failed_water_sensor_requires_stop_and_recovery(self):
        result = assess(complete(water_sensor_health=False))
        self.assertEqual(result.state, "STOP_AND_RECOVER")

    def test_flood_exposure_is_caution_not_clearance(self):
        result = assess(complete(flood_exposure_reported=True))
        self.assertEqual(result.state, "CAUTION")
        self.assertIn("Do not assume", result.recommendation)

    def test_missing_signal_is_unknown_not_normal(self):
        signals = [s for s in complete() if s.name != "water_detected"]
        result = assess(signals)
        self.assertEqual(result.state, "UNKNOWN")
        self.assertIn("water_detected", result.unknown_signals)

    def test_stale_signal_is_unknown(self):
        signals = complete()
        signals[0] = Signal("water_detected", False, status="STALE")
        result = assess(signals)
        self.assertEqual(result.state, "UNKNOWN")

    def test_critical_fault_takes_priority_over_missing_data(self):
        signals = [s for s in complete(water_detected=True) if s.name != "water_sensor_health"]
        result = assess(signals)
        self.assertEqual(result.state, "STOP_AND_RECOVER")
        self.assertIn("water_sensor_health", result.unknown_signals)


if __name__ == "__main__":
    unittest.main()
