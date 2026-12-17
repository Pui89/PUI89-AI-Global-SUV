"""SUV-D01..D05 deterministic research models; synthetic/offline/advisory only.

These transparent screening models are not calibrated vehicle models, safety
controllers, OEM calibrations, or evidence of vehicle performance. No actuator,
ECU, CAN, BMS, brake, steering, throttle, or propulsion interfaces exist.
"""
from __future__ import annotations
from dataclasses import asdict, dataclass
import hashlib
import json
import math

G = 9.80665
RHO_AIR = 1.225


def _finite(name, value, minimum=None, maximum=None):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{name} must be <= {maximum}")
    return value


@dataclass(frozen=True)
class TorqueAllocation:
    status: str
    front_torque_nm: float
    rear_torque_nm: float
    total_delivered_nm: float
    unmet_request_nm: float
    front_capacity_nm: float
    rear_capacity_nm: float
    source_type: str = "SYNTHETIC_SIMULATED"
    authority: str = "OFFLINE_ANALYSIS_ONLY_NO_ACTUATOR_COMMANDS"


def allocate_axle_torque(requested_total_nm, wheel_radius_m, front_normal_n,
                         rear_normal_n, front_mu, rear_mu,
                         front_drive_limit_nm, rear_drive_limit_nm):
    """D01: allocate positive axle torque proportional to feasible capacity.

    RWD baseline uses front_drive_limit_nm=0. Friction capacity is a simple
    mu*N*r bound; dynamic load transfer and tyre transients are omitted.
    """
    req = _finite("requested_total_nm", requested_total_nm, 0)
    radius = _finite("wheel_radius_m", wheel_radius_m, 1e-6)
    fn = _finite("front_normal_n", front_normal_n, 0)
    rn = _finite("rear_normal_n", rear_normal_n, 0)
    fmu = _finite("front_mu", front_mu, 0, 2)
    rmu = _finite("rear_mu", rear_mu, 0, 2)
    fl = _finite("front_drive_limit_nm", front_drive_limit_nm, 0)
    rl = _finite("rear_drive_limit_nm", rear_drive_limit_nm, 0)
    fc, rc = min(fl, fmu * fn * radius), min(rl, rmu * rn * radius)
    cap = fc + rc
    delivered = min(req, cap)
    front = 0.0 if cap <= 0 else delivered * fc / cap
    rear = 0.0 if cap <= 0 else delivered * rc / cap
    return TorqueAllocation("VALID" if delivered >= req - 1e-9 else "DEGRADED",
                            front, rear, delivered, max(0.0, req-delivered), fc, rc)


@dataclass(frozen=True)
class DynamicsEstimate:
    status: str
    yaw_rate_rad_s: float
    lateral_accel_m_s2: float
    friction_limit_m_s2: float
    stability_utilization: float
    advisory: str
    source_type: str = "SYNTHETIC_SIMULATED"
    authority: str = "DRIVER_ADVISORY_ONLY_NO_STEERING_OR_BRAKE_CONTROL"


def predict_vehicle_dynamics(speed_mps, steer_angle_rad, wheelbase_m, road_mu,
                             caution_fraction=0.8):
    """D02: steady-state bicycle-model screening proxy."""
    v = _finite("speed_mps", speed_mps, 0)
    steer = _finite("steer_angle_rad", steer_angle_rad)
    if abs(steer) >= math.radians(80):
        raise ValueError("steer_angle_rad outside supported model domain")
    wb = _finite("wheelbase_m", wheelbase_m, 0.1)
    mu = _finite("road_mu", road_mu, 0, 2)
    caution = _finite("caution_fraction", caution_fraction, 0.1, 1)
    yaw = v * math.tan(steer) / wb
    ay = v * yaw
    limit = mu * G
    utilization = math.inf if limit == 0 and abs(ay) > 0 else (0.0 if limit == 0 else abs(ay)/limit)
    status = "DEGRADED" if utilization >= 1 else "VALID"
    advisory = "UNKNOWN_LOW_GRIP" if mu == 0 else ("HIGH_MODELLED_LATERAL_DEMAND" if utilization >= caution else "NO_THRESHOLD_CROSSED_IN_MODEL")
    return DynamicsEstimate(status, yaw, ay, limit, utilization, advisory)


@dataclass(frozen=True)
class ThermalStep:
    status: str
    next_temperature_c: float
    heat_rejection_w: float
    net_heat_w: float
    source_type: str = "SYNTHETIC_SIMULATED"
    authority: str = "MONITORING_ESTIMATE_ONLY_NO_BMS_OR_COOLING_COMMANDS"


def thermal_step(temperature_c, ambient_c, heat_generation_w,
                 thermal_resistance_k_w, thermal_capacitance_j_k, dt_s):
    """D03: one-node explicit-Euler lumped thermal model."""
    temp = _finite("temperature_c", temperature_c)
    ambient = _finite("ambient_c", ambient_c)
    heat = _finite("heat_generation_w", heat_generation_w, 0)
    resistance = _finite("thermal_resistance_k_w", thermal_resistance_k_w, 1e-9)
    capacitance = _finite("thermal_capacitance_j_k", thermal_capacitance_j_k, 1e-9)
    dt = _finite("dt_s", dt_s, 1e-9)
    rejection = (temp - ambient) / resistance
    net = heat - rejection
    next_temp = temp + (net / capacitance) * dt
    if not math.isfinite(next_temp):
        raise ValueError("thermal integration became non-finite")
    return ThermalStep("VALID", next_temp, rejection, net)


@dataclass(frozen=True)
class RegenEstimate:
    status: str
    kinetic_energy_available_j: float
    recovered_energy_j: float
    friction_brake_energy_j: float
    regen_power_limited_j: float
    charge_acceptance_limited_j: float
    source_type: str = "SYNTHETIC_SIMULATED"
    authority: str = "OFFLINE_ENERGY_ESTIMATE_NO_BRAKE_OR_REGEN_COMMANDS"


def estimate_regenerative_energy(mass_kg, initial_speed_mps, final_speed_mps,
                                 duration_s, regen_efficiency, max_regen_power_w,
                                 charge_acceptance_power_w):
    """D04: estimate recoverable energy; friction braking is the residual."""
    mass = _finite("mass_kg", mass_kg, 1e-9)
    v0 = _finite("initial_speed_mps", initial_speed_mps, 0)
    v1 = _finite("final_speed_mps", final_speed_mps, 0)
    dt = _finite("duration_s", duration_s, 1e-9)
    eff = _finite("regen_efficiency", regen_efficiency, 0, 1)
    pmax = _finite("max_regen_power_w", max_regen_power_w, 0)
    pcharge = _finite("charge_acceptance_power_w", charge_acceptance_power_w, 0)
    if v1 > v0:
        raise ValueError("final_speed_mps must not exceed initial_speed_mps in a braking event")
    kinetic = 0.5 * mass * (v0*v0 - v1*v1)
    power_limited, charge_limited = pmax*dt, pcharge*dt
    recovered = min(kinetic*eff, power_limited, charge_limited)
    return RegenEstimate("VALID", kinetic, recovered, max(0.0, kinetic-recovered),
                         power_limited, charge_limited)


@dataclass(frozen=True)
class TerrainEnergyEstimate:
    status: str
    rolling_energy_j: float
    aerodynamic_energy_j: float
    grade_energy_j: float
    accessory_energy_j: float
    net_wheel_energy_j: float
    source_type: str = "SYNTHETIC_SIMULATED"
    authority: str = "ROUTE_COMPARISON_ONLY_NO_POWERTRAIN_COMMANDS"


def estimate_terrain_energy(mass_kg, distance_m, speed_mps, grade_rad,
                            rolling_resistance, drag_coefficient, frontal_area_m2,
                            accessory_power_w=0.0, air_density_kg_m3=RHO_AIR):
    """D05: quasi-steady route energy proxy; grade may be uphill/downhill."""
    mass = _finite("mass_kg", mass_kg, 1e-9)
    distance = _finite("distance_m", distance_m, 0)
    speed = _finite("speed_mps", speed_mps, 0)
    grade = _finite("grade_rad", grade_rad)
    if abs(grade) >= math.pi/2:
        raise ValueError("grade_rad outside supported range")
    crr = _finite("rolling_resistance", rolling_resistance, 0, 1)
    cd = _finite("drag_coefficient", drag_coefficient, 0, 2)
    area = _finite("frontal_area_m2", frontal_area_m2, 0)
    accessory = _finite("accessory_power_w", accessory_power_w, 0)
    rho = _finite("air_density_kg_m3", air_density_kg_m3, 0)
    rolling = crr * mass * G * math.cos(grade) * distance
    aero = 0.5 * rho * cd * area * speed*speed * distance
    grade_energy = mass * G * math.sin(grade) * distance
    accessory_j = accessory * (distance/speed if speed > 0 else 0.0)
    return TerrainEnergyEstimate("VALID", rolling, aero, grade_energy, accessory_j,
                                 rolling+aero+grade_energy+accessory_j)


def build_synthetic_manifest(package_id, scenario_id, parameters, result, seed=8901):
    """Create stable provenance hashes for a deterministic synthetic run."""
    if not package_id.startswith("SUV-D") or not scenario_id.strip():
        raise ValueError("valid package_id and scenario_id are required")
    canonical = lambda obj: json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return {
        "manifest_version": "1.0", "product": "PUI89 AI Global SUV",
        "package_id": package_id, "scenario_id": scenario_id,
        "source_type": "SYNTHETIC_SIMULATED",
        "ground_truth_method": "deterministic_physics_equations_and_declared_scenario_parameters",
        "labeling_policy": "no_human_annotation_no_pseudo_labels_no_ai_ground_truth",
        "seed": seed, "seed_used_for_randomness": False,
        "parameters_sha256": hashlib.sha256(canonical(parameters).encode()).hexdigest(),
        "result_sha256": hashlib.sha256(canonical(result).encode()).hexdigest(),
        "status": "SOFTWARE_SIMULATION_ONLY_NOT_VEHICLE_VALIDATED",
        "limitations": ["Simplified research model; no selected vehicle calibration.",
                        "No actuator, ECU, CAN, BMS, brake, steering or propulsion interface."],
    }
