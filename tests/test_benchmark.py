import unittest
from benchmark import generate_cases, evaluate

class SyntheticBenchmarkTests(unittest.TestCase):
    def test_500_cases_and_all_invariants(self):
        result=evaluate(generate_cases(n=100))
        self.assertEqual(result["scenario_count"],500)
        self.assertTrue(result["pass"])
        self.assertEqual(set(result["per_package"].values()),{100})
    def test_reproducible_generation(self):
        self.assertEqual(generate_cases(seed=123,n=3),generate_cases(seed=123,n=3))
    def test_seed_changes_scenarios(self):
        self.assertNotEqual(generate_cases(seed=1,n=2),generate_cases(seed=2,n=2))
    def test_package_balance(self):
        result=evaluate(generate_cases(n=7))
        self.assertEqual(set(result["per_package"].values()),{7})
    def test_manifest_seed_matches_generator_seed(self):
        cases=generate_cases(seed=42,n=1)
        self.assertTrue(all(c["manifest"]["seed"]==42 for c in cases))


    def test_d01_friction_sensitivity(self):
        from pui89_car.suv_dynamics import allocate_axle_torque
        high=allocate_axle_torque(2000,.33,9000,12000,.9,.9,0,3000)
        low=allocate_axle_torque(2000,.33,9000,12000,.2,.2,0,3000)
        self.assertGreater(high.rear_capacity_nm,low.rear_capacity_nm)

    def test_d02_speed_sensitivity(self):
        from pui89_car.suv_dynamics import predict_vehicle_dynamics
        low=predict_vehicle_dynamics(10,.1,2.9,.8)
        high=predict_vehicle_dynamics(20,.1,2.9,.8)
        self.assertAlmostEqual(high.yaw_rate_rad_s,2*low.yaw_rate_rad_s)
        self.assertAlmostEqual(high.lateral_accel_m_s2,4*low.lateral_accel_m_s2)

    def test_d03_heat_sensitivity(self):
        from pui89_car.suv_dynamics import thermal_step
        low=thermal_step(30,25,100,.05,10000,1)
        high=thermal_step(30,25,500,.05,10000,1)
        self.assertGreater(high.next_temperature_c,low.next_temperature_c)

    def test_d04_charge_acceptance_boundary(self):
        from pui89_car.suv_dynamics import estimate_regenerative_energy
        r=estimate_regenerative_energy(2000,20,0,5,.8,50000,0)
        self.assertEqual(r.recovered_energy_j,0)
        self.assertAlmostEqual(r.friction_brake_energy_j,r.kinetic_energy_available_j)

    def test_d05_grade_sensitivity_and_domain(self):
        from pui89_car.suv_dynamics import estimate_terrain_energy
        flat=estimate_terrain_energy(2000,1000,15,0,.012,.32,2.8)
        uphill=estimate_terrain_energy(2000,1000,15,.08,.012,.32,2.8)
        self.assertGreater(uphill.net_wheel_energy_j,flat.net_wheel_energy_j)
        with self.assertRaises(ValueError):
            estimate_terrain_energy(2000,1000,15,1.5707963267948966,.012,.32,2.8)

if __name__=="__main__": unittest.main()
