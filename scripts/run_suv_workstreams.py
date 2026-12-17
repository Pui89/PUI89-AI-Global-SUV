"""Generate free local synthetic evidence for PUI89 SUV WS-02..WS-05.
Run WS-01 separately with scripts/run_ws01_hev_energy.py.
"""
import argparse, json
from pathlib import Path
from pui89_car.suv_workstreams import *

def dump(folder,name,payload):
    (folder/name).write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",default="artifacts/suv-workstreams")
    args=parser.parse_args(); root=Path(args.output); root.mkdir(parents=True,exist_ok=True)
    summary={}
    thermal=[ThermalSample(float(t),80.0 if 20<=t<120 else 15.0,35.0) for t in range(181)]
    r2=simulate_battery_thermal(thermal); r2["sensor_observations"]=inject_temperature_sensor_fault(r2["samples"],bias_c=6,start_index=90)
    d=root/"WS-02"; d.mkdir(exist_ok=True); dump(d,"thermal_simulation.json",r2); dump(d,"experiment_manifest.json",build_evidence_manifest("WS-02",[s.__dict__ for s in thermal],r2)); summary["WS-02"]=r2["status"]
    road=[RoadSample(i*.01,.025 if 2<=i*.01<2.08 else 0) for i in range(601)]
    r3=simulate_ride_response(road); d=root/"WS-03"; d.mkdir(exist_ok=True); dump(d,"ride_simulation.json",r3); dump(d,"experiment_manifest.json",build_evidence_manifest("WS-03",[s.__dict__ for s in road],r3)); summary["WS-03"]=r3["status"]
    obs={"source_type":"SYNTHETIC_SIMULATED","battery_temperature_c":56.0,"coolant_temperature_c":92.0,"brake_pressure_bar":88.0,"vibration_rms_m_s2":1.2}
    r4=diagnose_vehicle_state(obs,evidence_ref="synthetic:ws04:scenario-001"); d=root/"WS-04"; d.mkdir(exist_ok=True); dump(d,"diagnostic_report.json",r4); dump(d,"experiment_manifest.json",build_evidence_manifest("WS-04",obs,r4)); summary["WS-04"]=r4["status"]
    route=[RouteSegment(5000,.01,15),RouteSegment(2000,.04,12),RouteSegment(1000,-.02,8)]
    r5=estimate_route_energy(route); d=root/"WS-05"; d.mkdir(exist_ok=True); dump(d,"route_energy_report.json",r5); dump(d,"experiment_manifest.json",build_evidence_manifest("WS-05",[s.__dict__ for s in route],r5)); summary["WS-05"]=r5["status"]
    report={"project":"PUI89 AI Global SUV","source_type":"SYNTHETIC_SIMULATED","workstreams":summary,"water_assessment":r5["water_assessment"],"interpretation":"Software research artefacts only; no physical validation."}
    dump(root,"execution_summary_ws02_ws05.json",report); print(json.dumps(report,indent=2,sort_keys=True))

if __name__=="__main__": main()
