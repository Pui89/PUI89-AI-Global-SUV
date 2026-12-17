"""PUI89 SUV WS-02..WS-05 deterministic synthetic research baselines."""
from __future__ import annotations
import hashlib, json, math
from dataclasses import asdict, dataclass
from typing import Iterable, Optional

def _finite(x, name):
    x=float(x)
    if not math.isfinite(x): raise ValueError(f"{name} must be finite")
    return x

def _positive(x, name):
    x=_finite(x,name)
    if x<=0: raise ValueError(f"{name} must be > 0")
    return x

# WS-02: single-node first-order battery thermal model.
@dataclass(frozen=True)
class ThermalSample:
    time_s: float
    current_a: float
    ambient_c: float=25.0

@dataclass(frozen=True)
class BatteryThermalParameters:
    capacity_j_per_k: float=45000.0
    internal_resistance_ohm: float=0.045
    thermal_conductance_w_per_k: float=12.0
    initial_temperature_c: float=25.0
    max_abs_current_a: float=250.0
    def validate(self):
        for k,v in asdict(self).items():
            if k=="initial_temperature_c": _finite(v,k)
            else: _positive(v,k)

def simulate_battery_thermal(samples: Iterable[ThermalSample], params=BatteryThermalParameters()):
    params.validate(); data=tuple(samples)
    if len(data)<2: raise ValueError("at least two thermal samples required")
    temp=params.initial_temperature_c
    rows=[{"time_s":_finite(data[0].time_s,"time_s"),"current_a":_finite(data[0].current_a,"current_a"),"ambient_c":_finite(data[0].ambient_c,"ambient_c"),"heat_generation_w":0.0,"temperature_c":temp}]
    for prev,cur in zip(data,data[1:]):
        dt=_finite(cur.time_s,"time_s")-_finite(prev.time_s,"time_s")
        if dt<=0: raise ValueError("thermal timestamps must strictly increase")
        current=_finite(cur.current_a,"current_a"); ambient=_finite(cur.ambient_c,"ambient_c")
        if abs(current)>params.max_abs_current_a: raise ValueError("current exceeds configured simulation envelope")
        heat=current*current*params.internal_resistance_ohm
        cooling=params.thermal_conductance_w_per_k*(temp-ambient)
        temp += dt*(heat-cooling)/params.capacity_j_per_k
        rows.append({"time_s":cur.time_s,"current_a":current,"ambient_c":ambient,"heat_generation_w":heat,"temperature_c":temp})
    temps=[r["temperature_c"] for r in rows]
    return {"workstream":"WS-02","source_type":"SYNTHETIC_SIMULATED","status":"SIMULATED_NOT_BATTERY_VALIDATED","samples":rows,"initial_temperature_c":temps[0],"final_temperature_c":temps[-1],"peak_temperature_c":max(temps),"parameters":asdict(params),"ground_truth":"deterministic_lumped_thermal_state","limitations":["Single-node first-order approximation; not a cell/module/pack electro-thermal model.","No voltage, SOC, ageing, cooling-loop, propagation, BMS, contactor or high-voltage behaviour.","Illustrative parameters; not selected or calibrated for a PUI89 vehicle."]}

def inject_temperature_sensor_fault(samples, *, bias_c=8.0, start_index=2):
    bias_c=_finite(bias_c,"bias_c")
    if start_index<0: raise ValueError("start_index must be >= 0")
    return [{**r,"sensor_temperature_c":r["temperature_c"]+(bias_c if i>=start_index else 0.0),"sensor_fault_injected":i>=start_index} for i,r in enumerate(samples)]

# WS-03: linear quarter-car, 2-DOF vertical response.
@dataclass(frozen=True)
class RoadSample:
    time_s: float
    road_displacement_m: float

@dataclass(frozen=True)
class QuarterCarParameters:
    sprung_mass_kg: float=290.0
    unsprung_mass_kg: float=40.0
    suspension_stiffness_n_m: float=16000.0
    suspension_damping_n_s_m: float=1500.0
    tire_stiffness_n_m: float=190000.0
    def validate(self):
        for k,v in asdict(self).items(): _positive(v,k)

def simulate_ride_response(road: Iterable[RoadSample], params=QuarterCarParameters()):
    params.validate(); data=tuple(road)
    if len(data)<3: raise ValueError("at least three road samples required")
    zs=zu=vs=vu=0.0; accels=[]; travels=[]; tire=[]; rows=[]
    for i,s in enumerate(data):
        t=_finite(s.time_s,"time_s"); zr=_finite(s.road_displacement_m,"road_displacement_m")
        if i==0:
            rows.append({"time_s":t,"road_m":zr,"body_displacement_m":zs,"wheel_displacement_m":zu,"body_acceleration_m_s2":0.0}); continue
        dt=t-_finite(data[i-1].time_s,"previous time_s")
        if dt<=0 or dt>0.1: raise ValueError("road timestamps must increase with timestep <= 0.1 s")
        fs=params.suspension_stiffness_n_m*(zu-zs)+params.suspension_damping_n_s_m*(vu-vs)
        ft=params.tire_stiffness_n_m*(zr-zu)
        a_s=fs/params.sprung_mass_kg; a_u=(-fs+ft)/params.unsprung_mass_kg
        vs+=a_s*dt; vu+=a_u*dt; zs+=vs*dt; zu+=vu*dt
        accels.append(a_s); travels.append(zu-zs); tire.append(zr-zu)
        rows.append({"time_s":t,"road_m":zr,"body_displacement_m":zs,"wheel_displacement_m":zu,"body_acceleration_m_s2":a_s})
    rms=math.sqrt(sum(x*x for x in accels)/max(1,len(accels)))
    return {"workstream":"WS-03","source_type":"SYNTHETIC_SIMULATED","status":"SIMULATED_NOT_RIDE_VALIDATED","samples":rows,"body_acceleration_rms_m_s2":rms,"body_acceleration_peak_abs_m_s2":max(map(abs,accels),default=0.0),"suspension_travel_peak_abs_m":max(map(abs,travels),default=0.0),"tire_deflection_peak_abs_m":max(map(abs,tire),default=0.0),"parameters":asdict(params),"ground_truth":"deterministic_quarter_car_simulator_state","limitations":["Linear quarter-car 2-DOF approximation; no full vehicle pitch/roll, seat, cabin or tyre nonlinearities.","RMS body acceleration is an engineering proxy, not validated occupant comfort.","No subjective comfort study, regulatory assessment or physical suspension calibration."]}

# WS-04: deterministic fault injection and transparent rule hypotheses.
FAULT_RULES={"battery_overtemperature":("battery_temperature_c",50.0,"high"),"coolant_overtemperature":("coolant_temperature_c",110.0,"high"),"low_brake_pressure":("brake_pressure_bar",70.0,"low"),"excessive_vibration":("vibration_rms_m_s2",3.0,"high")}

def inject_fault(scenario, fault_code, value):
    if fault_code not in FAULT_RULES: raise ValueError("unsupported fault code")
    field,_,_=FAULT_RULES[fault_code]
    return {**scenario,field:_finite(value,field),"fault_injected":fault_code}

def diagnose_vehicle_state(observation, *, evidence_ref):
    if not evidence_ref or not evidence_ref.strip(): raise ValueError("evidence_ref is required")
    findings=[]
    for code,(field,threshold,direction) in FAULT_RULES.items():
        if field not in observation or observation[field] is None:
            findings.append({"code":code+"_unknown","status":"UNKNOWN","reason":f"Missing {field}; no inference made."}); continue
        value=_finite(observation[field],field); triggered=value>threshold if direction=="high" else value<threshold
        findings.append({"code":code,"status":"RULE_TRIGGERED_REQUIRES_REVIEW" if triggered else "NO_RULE_TRIGGER","observed_value":value,"threshold":threshold,"evidence_refs":[evidence_ref],"authority":"advisory_only"})
    return {"workstream":"WS-04","source_type":observation.get("source_type","UNKNOWN"),"status":"RULE_BASED_DIAGNOSTIC_NOT_ML_OR_VEHICLE_VALIDATED","findings":findings,"limitations":["Illustrative thresholds; not OEM limits, DTCs or validated fault signatures.","No remaining-useful-life estimate, maintenance interval or safety determination.","A rule trigger is a review prompt, not proof of component failure."]}

# WS-05: segment energy proxy. Water uncertainty always blocks entry advice.
@dataclass(frozen=True)
class RouteSegment:
    distance_m: float
    grade_rad: float
    speed_mps: float
    water_depth_m: Optional[float]=None
    water_current_mps: Optional[float]=None

@dataclass(frozen=True)
class RouteEnergyParameters:
    vehicle_mass_kg: float=2200.0
    rolling_resistance: float=0.012
    drag_coefficient: float=0.32
    frontal_area_m2: float=2.8
    drivetrain_efficiency: float=0.90
    regen_fraction: float=0.25
    def validate(self):
        _positive(self.vehicle_mass_kg,"vehicle_mass_kg"); _positive(self.frontal_area_m2,"frontal_area_m2"); _positive(self.drivetrain_efficiency,"drivetrain_efficiency")
        if self.drivetrain_efficiency>1 or not 0<=self.rolling_resistance<1 or not 0<=self.regen_fraction<=1 or not 0<self.drag_coefficient<2: raise ValueError("route parameter outside supported range")

def estimate_route_energy(segments: Iterable[RouteSegment], params=RouteEnergyParameters()):
    params.validate(); items=tuple(segments)
    if not items: raise ValueError("at least one route segment required")
    positive=regen=0.0; unknown=False; water="NO_WATER_DATA"
    for s in items:
        d=_positive(s.distance_m,"distance_m"); grade=_finite(s.grade_rad,"grade_rad"); speed=_finite(s.speed_mps,"speed_mps")
        if speed<0 or abs(grade)>=math.pi/2: raise ValueError("invalid speed or grade")
        rolling=params.vehicle_mass_kg*9.80665*params.rolling_resistance*math.cos(grade)
        grade_force=params.vehicle_mass_kg*9.80665*math.sin(grade)
        aero=0.5*1.225*params.drag_coefficient*params.frontal_area_m2*speed*speed
        wheel=(rolling+grade_force+aero)*d
        if wheel>=0: positive+=wheel/params.drivetrain_efficiency
        else: regen+=(-wheel)*params.regen_fraction
        if s.water_depth_m is None or s.water_current_mps is None: unknown=True
        else:
            depth=_finite(s.water_depth_m,"water_depth_m"); current=_finite(s.water_current_mps,"water_current_mps")
            if depth<0 or current<0: raise ValueError("water depth/current must be nonnegative")
            if depth>0 or current>0: water="WATER_PRESENT_REQUIRES_HUMAN_ASSESSMENT"
            elif water=="NO_WATER_DATA": water="NO_WATER_REPORTED_NOT_A_PASSABILITY_CERTIFICATE"
    if unknown: water="UNKNOWN_DO_NOT_ENTER"
    return {"workstream":"WS-05","source_type":"SYNTHETIC_OR_USER_SPECIFIED_ROUTE_INPUT","status":"ESTIMATE_NOT_ROUTE_OR_VEHICLE_VALIDATED","gross_wheel_energy_kwh":positive/3600000.0,"potential_regen_energy_kwh":regen/3600000.0,"net_energy_proxy_kwh":(positive-regen)/3600000.0,"segment_count":len(items),"water_assessment":water,"driving_authority":"human_driver_only","parameters":asdict(params),"limitations":["No selected PUI89 vehicle mass, tyre, powertrain maps, auxiliary loads or calibration.","No traffic, weather, surface, tyre grip, braking, dynamic manoeuvre or uncertainty model.","Unknown water depth/current means UNKNOWN_DO_NOT_ENTER; zero reported water is not a passability certificate.","Energy proxy is not certified fuel consumption, range guarantee or route safety advice."]}

def build_evidence_manifest(workstream, inputs, outputs, *, seed=8901):
    def canonical(x): return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)
    return {"manifest_version":"1.0","product":"PUI89 AI Global SUV","workstream":workstream,"source_type":outputs.get("source_type","UNKNOWN"),"ground_truth_source":outputs.get("ground_truth","deterministic_rule_or_physics_simulator"),"label_policy":"no_human_annotation_no_pseudo_labels_no_ai_ground_truth","seed":seed,"seed_used":False,"input_sha256":hashlib.sha256(canonical(inputs).encode()).hexdigest(),"output_sha256":hashlib.sha256(canonical(outputs).encode()).hexdigest(),"evidence_separation":"synthetic_simulator_state_is_not_physical_vehicle_evidence","status":outputs.get("status","UNKNOWN")}
