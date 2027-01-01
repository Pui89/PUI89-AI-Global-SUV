import math
import unittest

from pui89_engineering_calcs import (
    grade_resistance_n,
    hydrostatic_pressure_kpa,
    ideal_braking_distance_m,
    reaction_distance_m,
    usable_battery_energy_wh,
    wheel_power_w,
)


class TestSUVCalculators(unittest.TestCase):
    def test_braking(self):
        self.assertAlmostEqual(ideal_braking_distance_m(10, 5), 10)

    def test_grade_uphill(self):
        self.assertGreater(grade_resistance_n(1800, 10), 0)

    def test_grade_downhill_signed(self):
        self.assertLess(grade_resistance_n(1800, -10, 0.005), 0)

    def test_power(self):
        self.assertGreater(wheel_power_w(1000, 20), 0)

    def test_downhill_power_is_signed(self):
        self.assertLess(wheel_power_w(-1000, 20), 0)

    def test_battery(self):
        self.assertAlmostEqual(usable_battery_energy_wh(10000, 0.8), 8000)

    def test_hydrostatic_pressure_at_700mm(self):
        self.assertAlmostEqual(hydrostatic_pressure_kpa(0.7), 998 * 9.80665 * 0.7 / 1000)

    def test_reaction_distance(self):
        self.assertAlmostEqual(reaction_distance_m(20, 0.5), 10)

    def test_invalid_numeric_inputs_rejected(self):
        for value in (True, float("nan"), float("inf"), "1800"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                grade_resistance_n(value, 10)

    def test_invalid_grade_rejected(self):
        for value in (True, float("nan"), float("inf"), "10"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                grade_resistance_n(1800, value)

    def test_efficiency_bounds(self):
        for value in (0, -0.1, 1.01, float("nan"), True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                wheel_power_w(100, 10, value)

    def test_battery_fraction_bounds(self):
        for value in (-0.1, 1.01, float("nan"), True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                usable_battery_energy_wh(10000, value)

    def test_zero_depth_and_reaction(self):
        self.assertEqual(hydrostatic_pressure_kpa(0), 0)
        self.assertEqual(reaction_distance_m(20, 0), 0)


if __name__ == "__main__":
    unittest.main()
