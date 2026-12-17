import unittest
from pui89_car.suv_dynamics import (
    allocate_axle_torque, predict_vehicle_dynamics, thermal_step,
    estimate_regenerative_energy, estimate_terrain_energy, build_synthetic_manifest,
)

class SUVWorkPackageTests(unittest.TestCase):
    def test_d01_rwd_allocates_only_rear(self):
        r = allocate_axle_torque(500, .35, 9000, 12000, .8, .8, 0, 2500)
        self.assertAlmostEqual(r.front_torque_nm, 0)
        self.assertAlmostEqual(r.rear_torque_nm, 500)
        self.assertEqual(r.status, "VALID")

    def test_d01_friction_caps_torque(self):
        r = allocate_axle_torque(5000, .3, 10000, 10000, .2, .2, 5000, 5000)
        self.assertLessEqual(r.total_delivered_nm, .2*20000*.3 + 1e-9)
        self.assertEqual(r.status, "DEGRADED")

    def test_d01_rejects_negative_request(self):
        with self.assertRaises(ValueError):
            allocate_axle_torque(-1, .3, 100, 100, .5, .5, 100, 100)

    def test_d02_yaw_rate_zero_at_zero_speed(self):
        r = predict_vehicle_dynamics(0, .1, 2.8, .8)
        self.assertAlmostEqual(r.yaw_rate_rad_s, 0)
        self.assertIn("NO_STEERING_OR_BRAKE_CONTROL", r.authority)

    def test_d02_high_lateral_demand_degrades(self):
        self.assertEqual(predict_vehicle_dynamics(30, .25, 2.8, .2).status, "DEGRADED")

    def test_d02_rejects_invalid_mu(self):
        with self.assertRaises(ValueError):
            predict_vehicle_dynamics(10, .1, 2.8, 2.1)

    def test_d03_heating_increases_temperature(self):
        self.assertGreater(thermal_step(25, 25, 100, .5, 1000, 10).next_temperature_c, 25)

    def test_d03_cooling_when_below_ambient_heat(self):
        self.assertLess(thermal_step(40, 20, 0, .5, 1000, 10).next_temperature_c, 40)

    def test_d03_rejects_zero_capacity(self):
        with self.assertRaises(ValueError):
            thermal_step(25, 20, 1, 1, 0, 1)

    def test_d04_energy_conservation(self):
        r = estimate_regenerative_energy(2000, 20, 0, 5, .7, 50000, 40000)
        self.assertAlmostEqual(r.recovered_energy_j+r.friction_brake_energy_j,
                               r.kinetic_energy_available_j)

    def test_d04_charge_acceptance_limits_regen(self):
        r = estimate_regenerative_energy(2000, 20, 0, 5, .9, 50000, 1000)
        self.assertAlmostEqual(r.recovered_energy_j, 5000)

    def test_d04_rejects_acceleration_as_braking(self):
        with self.assertRaises(ValueError):
            estimate_regenerative_energy(1000, 5, 10, 2, .7, 1000, 1000)

    def test_d05_uphill_grade_increases_energy(self):
        flat = estimate_terrain_energy(2000, 1000, 15, 0, .012, .32, 2.8)
        hill = estimate_terrain_energy(2000, 1000, 15, .1, .012, .32, 2.8)
        self.assertGreater(hill.net_wheel_energy_j, flat.net_wheel_energy_j)

    def test_d05_downhill_grade_reduces_grade_energy(self):
        r = estimate_terrain_energy(2000, 1000, 15, -.1, .012, .32, 2.8)
        self.assertLess(r.grade_energy_j, 0)

    def test_manifest_is_reproducible_and_synthetic(self):
        a = build_synthetic_manifest("SUV-D01", "case-1", {"mu": .4}, {"torque": 10})
        b = build_synthetic_manifest("SUV-D01", "case-1", {"mu": .4}, {"torque": 10})
        self.assertEqual(a, b)
        self.assertEqual(a["source_type"], "SYNTHETIC_SIMULATED")
        self.assertIn("no_human_annotation", a["labeling_policy"])

if __name__ == "__main__":
    unittest.main()
