import json
import tempfile
import unittest
from pathlib import Path

from pui89_car.hev_energy import (
    DriveSample,
    HEVParameters,
    build_manifest,
    make_synthetic_drive_cycle,
    simulate_hev_energy,
    validate_drive_cycle,
    validate_result,
    write_experiment,
)


class HEVEnergyTests(unittest.TestCase):
    def test_synthetic_cycle_is_deterministic(self):
        self.assertEqual(make_synthetic_drive_cycle(), make_synthetic_drive_cycle())

    def test_energy_balance_closes(self):
        result = simulate_hev_energy(make_synthetic_drive_cycle())
        report = validate_result(result)
        self.assertEqual(report["status"], "PASS_NUMERICAL_CHECKS")
        self.assertTrue(report["checks"]["energy_balance"])
        self.assertLessEqual(abs(result.energy_balance_residual_kwh), 1e-9)

    def test_soc_stays_bounded(self):
        result = simulate_hev_energy(make_synthetic_drive_cycle())
        self.assertGreaterEqual(result.soc_min, 0.0)
        self.assertLessEqual(result.soc_max, 1.0)
        self.assertGreaterEqual(result.final_soc, 0.0)
        self.assertLessEqual(result.final_soc, 1.0)

    def test_source_is_explicitly_synthetic(self):
        result = simulate_hev_energy(make_synthetic_drive_cycle())
        self.assertEqual(result.source_type, "SYNTHETIC_SIMULATED")
        self.assertEqual(result.status, "SIMULATED_NOT_VEHICLE_VALIDATED")

    def test_invalid_time_order_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_drive_cycle([DriveSample(0, 0), DriveSample(0, 1)])

    def test_negative_speed_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_drive_cycle([DriveSample(0, 0), DriveSample(1, -1)])

    def test_nonfinite_grade_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_drive_cycle([DriveSample(0, 0), DriveSample(1, 1, float("nan"))])

    def test_invalid_physics_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_hev_energy(make_synthetic_drive_cycle(), HEVParameters(mass_kg=-1))

    def test_invalid_assist_fraction_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_hev_energy(make_synthetic_drive_cycle(), HEVParameters(electric_assist_fraction=1.2))

    def test_manifest_hashes_are_repeatable(self):
        cycle = make_synthetic_drive_cycle()
        params = HEVParameters()
        result = simulate_hev_energy(cycle, params)
        report = validate_result(result)
        first = build_manifest(cycle, params, result, report)
        second = build_manifest(cycle, params, result, report)
        self.assertEqual(first["input_sha256"], second["input_sha256"])
        self.assertEqual(first["result_sha256"], second["result_sha256"])
        self.assertFalse(first["deterministic_seed_used"])

    def test_write_experiment_creates_three_evidence_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = write_experiment(tmp, make_synthetic_drive_cycle(duration_s=20, step_s=1))
            self.assertEqual(manifest["status"], "IMPLEMENTED_SOFTWARE_BASELINE_NOT_PHYSICALLY_VALIDATED")
            for filename in ("simulation_result.json", "validation_report.json", "experiment_manifest.json"):
                self.assertTrue((Path(tmp) / filename).is_file())
                json.loads((Path(tmp) / filename).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
