"""Deterministic synthetic benchmark for PUI89 SUV-D01..D05.
Offline research only; no vehicle control, calibration, or real-world claims.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path
from pui89_car.suv_dynamics import (allocate_axle_torque, predict_vehicle_dynamics,
    thermal_step, estimate_regenerative_energy, estimate_terrain_energy,
    build_synthetic_manifest)

SEED = 8901
N_PER_PACKAGE = 100

def _canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False)

def _record(package, i, parameters, output, seed):
    manifest = build_synthetic_manifest(package, f"{package}-{i:04d}", parameters, output, seed=seed)
    return {"package_id": package, "scenario_id": f"{package}-{i:04d}",
            "parameters": parameters, "expected_output": output, "manifest": manifest}

def generate_cases(seed=SEED, n=N_PER_PACKAGE):
    rng = random.Random(seed)
    cases = []
    for i in range(n):
        p = dict(requested_total_nm=round(rng.uniform(100,1800),6), wheel_radius_m=round(rng.uniform(.30,.38),6),
          front_normal_n=round(rng.uniform(7000,12000),6), rear_normal_n=round(rng.uniform(9000,15000),6),
          front_mu=round(rng.uniform(.15,.95),6), rear_mu=round(rng.uniform(.15,.95),6),
          front_drive_limit_nm=0.0, rear_drive_limit_nm=round(rng.uniform(900,2600),6))
        r=allocate_axle_torque(**p); cases.append(_record("SUV-D01",i,p,r.__dict__,seed))
        p=dict(speed_mps=round(rng.uniform(0,35),6), steer_angle_rad=round(rng.uniform(-.18,.18),6),
          wheelbase_m=round(rng.uniform(2.7,3.1),6), road_mu=round(rng.uniform(.1,1.0),6), caution_fraction=.8)
        r=predict_vehicle_dynamics(**p); cases.append(_record("SUV-D02",i,p,r.__dict__,seed))
        p=dict(temperature_c=round(rng.uniform(15,75),6), ambient_c=round(rng.uniform(-10,45),6),
          heat_generation_w=round(rng.uniform(0,5000),6), thermal_resistance_k_w=round(rng.uniform(.01,.12),6),
          thermal_capacitance_j_k=round(rng.uniform(5000,50000),6), dt_s=round(rng.uniform(.1,2),6))
        r=thermal_step(**p); cases.append(_record("SUV-D03",i,p,r.__dict__,seed))
        v0=round(rng.uniform(5,35),6); v1=round(rng.uniform(0,v0),6)
        p=dict(mass_kg=round(rng.uniform(1500,2800),6), initial_speed_mps=v0, final_speed_mps=v1,
          duration_s=round(rng.uniform(2,12),6), regen_efficiency=round(rng.uniform(.35,.85),6),
          max_regen_power_w=round(rng.uniform(15000,80000),6), charge_acceptance_power_w=round(rng.uniform(5000,60000),6))
        r=estimate_regenerative_energy(**p); cases.append(_record("SUV-D04",i,p,r.__dict__,seed))
        p=dict(mass_kg=round(rng.uniform(1500,2800),6), distance_m=round(rng.uniform(100,5000),6),
          speed_mps=round(rng.uniform(3,35),6), grade_rad=round(rng.uniform(-.12,.12),6),
          rolling_resistance=round(rng.uniform(.008,.035),6), drag_coefficient=round(rng.uniform(.25,.45),6),
          frontal_area_m2=round(rng.uniform(2.4,3.4),6), accessory_power_w=round(rng.uniform(100,1500),6))
        r=estimate_terrain_energy(**p); cases.append(_record("SUV-D05",i,p,r.__dict__,seed))
    return cases

def evaluate(cases):
    by={f"SUV-D{i:02d}":[] for i in range(1,6)}
    checks={"scenario_count":len(cases),"unique_scenario_ids":len({c["scenario_id"] for c in cases}),
      "all_synthetic":True,"all_finite":True,"d01_rwd_front_zero":True,
      "d04_energy_conservation":True,"hashes_valid":True}
    for c in cases:
        by[c["package_id"]].append(c)
        out=c["expected_output"]; m=c["manifest"]
        checks["all_synthetic"] &= m["source_type"]=="SYNTHETIC_SIMULATED"
        checks["hashes_valid"] &= hashlib.sha256(_canonical(c["parameters"]).encode()).hexdigest()==m["parameters_sha256"]
        checks["hashes_valid"] &= hashlib.sha256(_canonical(out).encode()).hexdigest()==m["result_sha256"]
        checks["all_finite"] &= all(math.isfinite(v) for v in out.values() if isinstance(v,(int,float)))
        if c["package_id"]=="SUV-D01": checks["d01_rwd_front_zero"] &= out["front_torque_nm"]==0.0
        if c["package_id"]=="SUV-D04":
            checks["d04_energy_conservation"] &= abs(out["recovered_energy_j"]+out["friction_brake_energy_j"]-out["kinetic_energy_available_j"])<1e-7
    counts={k:len(v) for k,v in by.items()}
    expected=next(iter(counts.values())) if len(set(counts.values()))==1 else -1
    checks["per_package"]=counts
    checks["pass"]=all(v for k,v in checks.items() if isinstance(v,bool)) and checks["unique_scenario_ids"]==checks["scenario_count"] and expected>0
    return checks

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",default="artifacts/suv_dynamics_benchmark")
    ap.add_argument("--seed",type=int,default=SEED)
    ap.add_argument("--per-package",type=int,default=N_PER_PACKAGE)
    a=ap.parse_args()
    cases=generate_cases(a.seed,a.per_package); summary=evaluate(cases)
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    jsonl="".join(_canonical(c)+"\\n" for c in cases)
    (out/"scenarios.jsonl").write_text(jsonl,encoding="utf-8")
    summary_text=json.dumps(summary,indent=2,sort_keys=True)+"\\n"
    (out/"summary.json").write_text(summary_text,encoding="utf-8")
    manifest={"benchmark":"PUI89 SUV-D01..D05 synthetic engineering screening benchmark","seed":a.seed,
      "scenario_count":len(cases),"source_type":"SYNTHETIC_SIMULATED",
      "sha256_scenarios_jsonl":hashlib.sha256(jsonl.encode()).hexdigest(),
      "sha256_summary_json":hashlib.sha256(summary_text.encode()).hexdigest(),
      "ground_truth":"deterministic model outputs from declared parameters; not physical ground truth",
      "rights":"No external datasets or assets used","status":"SOFTWARE_SYNTHETIC_BENCHMARK_ONLY"}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print(json.dumps({"summary":summary,"manifest":manifest},indent=2,sort_keys=True))
    if not summary["pass"]: raise SystemExit(1)

if __name__=="__main__": main()
