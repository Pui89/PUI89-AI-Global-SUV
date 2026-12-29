import unittest
from pui89_engineering_calcs import ideal_braking_distance_m, grade_resistance_n, wheel_power_w, usable_battery_energy_wh
class TestSUVCalculators(unittest.TestCase):
    def test_braking(self): self.assertAlmostEqual(ideal_braking_distance_m(10,5),10)
    def test_grade(self): self.assertGreater(grade_resistance_n(1800,10),0)
    def test_power(self): self.assertGreater(wheel_power_w(1000,20),0)
    def test_battery(self): self.assertAlmostEqual(usable_battery_energy_wh(10000,0.8),8000)
    def test_efficiency_bound(self):
        with self.assertRaises(ValueError): wheel_power_w(100,10,1.2)
if __name__ == "__main__": unittest.main()
