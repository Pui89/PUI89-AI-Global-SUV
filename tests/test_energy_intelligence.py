import unittest

from pui89_car.energy_intelligence import (
    EnergyPolicy, EnergyTelemetry, allocate_advisory_energy,
    diagnose_energy_system, estimate_usable_energy_kwh,
    plan_emergency_reserve, predict_energy_use_kwh, recommend_degraded_mode,
)


def telemetry(**changes):
    values = dict(soc=0.6, soh=0.95, pack_temp_c=30.0,
                  cell_voltage_spread_v=0.02, isolation_resistance_kohm=1200.0,
                  water_ingress_detected=False)
    values.update(changes)
    return EnergyTelemetry(**values)


class EnergyIntelligenceTests(unittest.TestCase):
    def test_energy_prediction_is_deterministic(self):
        self.assertEqual(predict_energy_use_kwh([1, 2, 3]),
                         predict_energy_use_kwh([1, 2, 3]))

    def test_empty_energy_samples_rejected(self):
        with self.assertRaises(ValueError):
            predict_energy_use_kwh([])

    def test_usable_energy_respects_reserve_and_soh(self):
        result = estimate_usable_energy_kwh(10, telemetry())
        self.assertAlmostEqual(result["estimated_energy_above_reserve_kwh"], 3.8)

    def test_water_ingress_is_critical_advisory(self):
        result = diagnose_energy_system(telemetry(water_ingress_detected=True))
        self.assertEqual(result["severity"], "CRITICAL_ADVISORY")
        self.assertIn("WATER_INGRESS_DETECTED", result["flags"])

    def test_high_temperature_is_critical_advisory(self):
        result = diagnose_energy_system(telemetry(pack_temp_c=65))
        self.assertEqual(result["severity"], "CRITICAL_ADVISORY")

    def test_voltage_spread_and_isolation_flags(self):
        result = diagnose_energy_system(telemetry(
            cell_voltage_spread_v=0.1, isolation_resistance_kohm=400))
        self.assertIn("CELL_VOLTAGE_IMBALANCE_THRESHOLD", result["flags"])
        self.assertIn("INSULATION_RESISTANCE_WARNING_THRESHOLD", result["flags"])

    def test_emergency_reserve_is_estimate_only(self):
        result = plan_emergency_reserve(telemetry(), 2.0, 10.0)
        self.assertTrue(result["reserve_feasible_in_model"])
        self.assertIn("ESTIMATE_ONLY", result["status"])

    def test_power_budget_prioritises_safety_auxiliaries(self):
        result = allocate_advisory_energy(20, 5, 4, 7)
        self.assertEqual(result["allocated_kw"]["safety_critical_aux_kw"], 5)
        self.assertEqual(result["allocated_kw"]["traction_kw"], 2)
        self.assertEqual(result["allocated_kw"]["comfort_aux_kw"], 0)
        # Total demand is 29 kW; 7 kW is available and allocated.
        # The remaining 22 kW is unmet demand.
        self.assertEqual(result["unmet_demand_kw"], 22)

    def test_degraded_mode_never_claims_control(self):
        result = recommend_degraded_mode(telemetry(water_ingress_detected=True))
        self.assertEqual(result["suggested_review_state"],
                         "STOP_AND_FOLLOW_OEM_EMERGENCY_PROCEDURE")
        self.assertIn("RETAIN_AUTHORITY", result["status"])

    def test_invalid_telemetry_rejected(self):
        with self.assertRaises(ValueError):
            diagnose_energy_system(telemetry(soc=1.5))

    def test_policy_order_rejected(self):
        with self.assertRaises(ValueError):
            diagnose_energy_system(telemetry(), EnergyPolicy(reserve_soc=0.1, critical_soc=0.2))


if __name__ == "__main__":
    unittest.main()
