import unittest
from pui89_car.suv_workstreams import *

class WS02Tests(unittest.TestCase):
    def test_heating_increases_temperature(self):
        r=simulate_battery_thermal([ThermalSample(0,0),ThermalSample(1,100),ThermalSample(2,100)])
        self.assertGreater(r["final_temperature_c"],r["initial_temperature_c"])
        self.assertEqual(r["source_type"],"SYNTHETIC_SIMULATED")
    def test_cooling_returns_toward_ambient(self):
        p=BatteryThermalParameters(initial_temperature_c=60)
        r=simulate_battery_thermal([ThermalSample(0,0,25),ThermalSample(1,0,25)],p)
        self.assertLess(r["final_temperature_c"],60)
    def test_nonmonotonic_time_rejected(self):
        with self.assertRaises(ValueError): simulate_battery_thermal([ThermalSample(0,0),ThermalSample(0,1)])
    def test_current_limit_enforced(self):
        with self.assertRaises(ValueError): simulate_battery_thermal([ThermalSample(0,0),ThermalSample(1,300)])
    def test_sensor_fault_keeps_truth_separate(self):
        r=simulate_battery_thermal([ThermalSample(0,0),ThermalSample(1,50)])
        x=inject_temperature_sensor_fault(r["samples"],bias_c=7,start_index=1)
        self.assertEqual(x[1]["temperature_c"],r["samples"][1]["temperature_c"])
        self.assertEqual(x[1]["sensor_temperature_c"],r["samples"][1]["temperature_c"]+7)
        self.assertTrue(x[1]["sensor_fault_injected"])

class WS03Tests(unittest.TestCase):
    def test_flat_road_finite(self):
        r=simulate_ride_response([RoadSample(i*.01,0) for i in range(101)])
        self.assertGreaterEqual(r["body_acceleration_rms_m_s2"],0)
    def test_bump_response(self):
        r=simulate_ride_response([RoadSample(i*.01,.03 if 30<=i<35 else 0) for i in range(101)])
        self.assertGreater(r["body_acceleration_peak_abs_m_s2"],0)
    def test_large_step_rejected(self):
        with self.assertRaises(ValueError): simulate_ride_response([RoadSample(0,0),RoadSample(.2,0),RoadSample(.21,0)])
    def test_bad_mass_rejected(self):
        with self.assertRaises(ValueError): simulate_ride_response([RoadSample(0,0),RoadSample(.01,0),RoadSample(.02,0)],QuarterCarParameters(sprung_mass_kg=0))

class WS04Tests(unittest.TestCase):
    def test_fault_injection(self):
        x=inject_fault({"battery_temperature_c":30},"battery_overtemperature",60)
        self.assertEqual(x["fault_injected"],"battery_overtemperature")
    def test_trigger_has_evidence_and_advisory_authority(self):
        r=diagnose_vehicle_state({"battery_temperature_c":60,"coolant_temperature_c":80,"brake_pressure_bar":90,"vibration_rms_m_s2":1},evidence_ref="synthetic:1")
        x=next(y for y in r["findings"] if y["code"]=="battery_overtemperature")
        self.assertEqual(x["status"],"RULE_TRIGGERED_REQUIRES_REVIEW")
        self.assertEqual(x["authority"],"advisory_only")
        self.assertEqual(x["evidence_refs"],["synthetic:1"])
    def test_missing_is_unknown(self):
        r=diagnose_vehicle_state({},evidence_ref="synthetic:missing")
        self.assertTrue(all(x["status"]=="UNKNOWN" for x in r["findings"]))
    def test_missing_evidence_rejected(self):
        with self.assertRaises(ValueError): diagnose_vehicle_state({},evidence_ref="")
    def test_unknown_fault_rejected(self):
        with self.assertRaises(ValueError): inject_fault({},"not_a_fault",1)

class WS05Tests(unittest.TestCase):
    def test_unknown_water_blocks_entry(self):
        r=estimate_route_energy([RouteSegment(1000,0,10)])
        self.assertEqual(r["water_assessment"],"UNKNOWN_DO_NOT_ENTER")
        self.assertEqual(r["driving_authority"],"human_driver_only")
    def test_water_present_needs_human_assessment(self):
        r=estimate_route_energy([RouteSegment(1000,0,10,.1,.2)])
        self.assertEqual(r["water_assessment"],"WATER_PRESENT_REQUIRES_HUMAN_ASSESSMENT")
    def test_zero_water_not_certificate(self):
        r=estimate_route_energy([RouteSegment(1000,0,10,0,0)])
        self.assertIn("NOT_A_PASSABILITY_CERTIFICATE",r["water_assessment"])
    def test_negative_distance_rejected(self):
        with self.assertRaises(ValueError): estimate_route_energy([RouteSegment(-1,0,10)])
    def test_uphill_energy_increases(self):
        a=estimate_route_energy([RouteSegment(1000,0,10,0,0)])
        b=estimate_route_energy([RouteSegment(1000,.1,10,0,0)])
        self.assertGreater(b["gross_wheel_energy_kwh"],a["gross_wheel_energy_kwh"])

class ManifestTests(unittest.TestCase):
    def test_hashes_repeat(self):
        a=build_evidence_manifest("WS-02",{"x":1},{"source_type":"SYNTHETIC_SIMULATED","status":"SIMULATED"})
        b=build_evidence_manifest("WS-02",{"x":1},{"source_type":"SYNTHETIC_SIMULATED","status":"SIMULATED"})
        self.assertEqual(a["input_sha256"],b["input_sha256"])
        self.assertEqual(a["output_sha256"],b["output_sha256"])
        self.assertFalse(a["seed_used"])

if __name__=="__main__": unittest.main()
