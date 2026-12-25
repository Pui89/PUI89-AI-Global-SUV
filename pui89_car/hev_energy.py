"""WS-01 deterministic HEV energy research simulator.

Software-only, synthetic and advisory research baseline. This is NOT a
production powertrain model, calibrated vehicle model, controller, or safety
system. No ECU/actuator interfaces are provided. Standard-library only.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import sys
from dataclasses import asdict, dataclass
from typing import Iterable


G = 9.80665
AIR_DENSITY_KG_M3 = 1.225


@dataclass(frozen=True)
class DriveSample:
    time_s: float
    speed_mps: float
    grade_rad: float = 0.0


@dataclass(frozen=True)
class HEVParameters:
    # Explicit research assumptions; not selected PUI89 vehicle specifications.
    mass_kg: float = 2200.0
    drag_coefficient: float = 0.32
    frontal_area_m2: float = 2.8
    rolling_resistance: float = 0.012
    drivetrain_efficiency: float = 0.90
    engine_efficiency: float = 0.34
    accessory_power_w: float = 700.0
    battery_capacity_kwh: float = 1.5
    initial_soc: float = 0.60
    electric_assist_fraction: float = 0.25
    max_electric_power_kw: float = 35.0
    regen_efficiency: float = 0.65
    max_regen_power_kw: float = 25.0

    def validate(self) -> None:
        positive = (
            self.mass_kg, self.frontal_area_m2, self.drivetrain_efficiency,
            self.engine_efficiency, self.battery_capacity_kwh,
            self.max_electric_power_kw,
        )
        if any(not math.isfinite(x) or x <= 0 for x in positive):
            raise ValueError("mass, area, efficiencies, capacity and power must be finite and > 0")
        if self.drivetrain_efficiency > 1 or self.engine_efficiency > 1:
            raise ValueError("efficiencies must be in (0, 1]")
        if not (0 < self.drag_coefficient < 2):
            raise ValueError("drag_coefficient must be between 0 and 2")
        if not (0 <= self.rolling_resistance < 1):
            raise ValueError("rolling_resistance must be in [0, 1)")
        if not (0 <= self.initial_soc <= 1):
            raise ValueError("initial_soc must be in [0, 1]")
        if not (0 <= self.electric_assist_fraction <= 1):
            raise ValueError("electric_assist_fraction must be in [0, 1]")
        if not (0 <= self.regen_efficiency <= 1):
            raise ValueError("regen_efficiency must be in [0, 1]")
        if not math.isfinite(self.accessory_power_w) or self.accessory_power_w < 0:
            raise ValueError("accessory_power_w must be finite and >= 0")
        if not math.isfinite(self.max_regen_power_kw) or self.max_regen_power_kw < 0:
            raise ValueError("max_regen_power_kw must be finite and >= 0")
        if not math.isfinite(self.max_regen_power_kw) or self.max_regen_power_kw < 0:
            raise ValueError("max_regen_power_kw must be finite and >= 0")


@dataclass(frozen=True)
class SimulationResult:
    status: str
    source_type: str
    scenario_id: str
    sample_count: int
    duration_s: float
    wheel_positive_kwh: float
    wheel_braking_kwh: float
    engine_wheel_kwh: float
    electric_wheel_kwh: float
    battery_discharge_kwh: float
    regenerative_charge_kwh: float
    accessory_energy_kwh: float
    fuel_energy_proxy_kwh: float
    initial_soc: float
    final_soc: float
    soc_min: float
    soc_max: float
    energy_balance_residual_kwh: float
    assumptions: dict
    limitations: tuple[str, ...]

    def to_dict(self) -> dict:
        value = asdict(self)
        value["limitations"] = list(self.limitations)
        return value


def _finite(value: float, name: str) -> float:
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def validate_drive_cycle(samples: Iterable[DriveSample]) -> tuple[DriveSample, ...]:
    cycle = tuple(samples)
    if len(cycle) < 2:
        raise ValueError("drive cycle requires at least two samples")
    previous = None
    for sample in cycle:
        t = _finite(sample.time_s, "time_s")
        speed = _finite(sample.speed_mps, "speed_mps")
        grade = _finite(sample.grade_rad, "grade_rad")
        if speed < 0:
            raise ValueError("speed_mps must be >= 0")
        if abs(grade) >= math.pi / 2:
            raise ValueError("grade_rad is outside the supported physical range")
        if previous is not None and t <= previous:
            raise ValueError("time_s must be strictly increasing")
        previous = t
    return cycle


def make_synthetic_drive_cycle(duration_s: int = 600, step_s: int = 1) -> tuple[DriveSample, ...]:
    """Create a fixed, deterministic stop/start + cruise + grade scenario."""
    if duration_s < 10 or step_s < 1 or duration_s % step_s:
        raise ValueError("duration_s must be >= 10 and divisible by step_s")
    samples = []
    for t in range(0, duration_s + 1, step_s):
        if t < duration_s * 0.20:
            speed = 8.0 * min(1.0, t / max(1.0, duration_s * 0.20))
        elif t < duration_s * 0.40:
            speed = 8.0
        elif t < duration_s * 0.50:
            speed = 8.0 * (1.0 - (t - duration_s * 0.40) / (duration_s * 0.10))
        elif t < duration_s * 0.65:
            speed = 0.0
        elif t < duration_s * 0.85:
            speed = 12.0
        else:
            speed = max(0.0, 12.0 * (1.0 - (t - duration_s * 0.85) / (duration_s * 0.15)))
        grade = 0.025 if duration_s * 0.65 <= t < duration_s * 0.85 else 0.0
        samples.append(DriveSample(float(t), speed, grade))
    return tuple(samples)


def simulate_hev_energy(
    samples: Iterable[DriveSample],
    parameters: HEVParameters = HEVParameters(),
    *,
    scenario_id: str = "WS01-SYNTHETIC-BASELINE-001",
) -> SimulationResult:
    """Run a transparent rule-based energy-flow baseline (not AI/control)."""
    cycle = validate_drive_cycle(samples)
    parameters.validate()
    if not scenario_id or not scenario_id.strip():
        raise ValueError("scenario_id is required")

    wheel_positive_j = 0.0
    wheel_braking_j = 0.0
    engine_wheel_j = 0.0
    electric_wheel_j = 0.0
    battery_discharge_j = 0.0
    regen_charge_j = 0.0
    accessory_j = 0.0
    fuel_energy_j = 0.0
    soc = parameters.initial_soc
    soc_values = [soc]

    for index in range(1, len(cycle)):
        prev, current = cycle[index - 1], cycle[index]
        dt = current.time_s - prev.time_s
        acceleration = (current.speed_mps - prev.speed_mps) / dt
        speed_mid = (current.speed_mps + prev.speed_mps) / 2.0
        grade = (current.grade_rad + prev.grade_rad) / 2.0

        rolling_force = parameters.mass_kg * G * parameters.rolling_resistance * math.cos(grade)
        grade_force = parameters.mass_kg * G * math.sin(grade)
        aero_force = 0.5 * AIR_DENSITY_KG_M3 * parameters.drag_coefficient * parameters.frontal_area_m2 * speed_mid**2
        tractive_force = parameters.mass_kg * acceleration + rolling_force + grade_force + aero_force
        wheel_power = tractive_force * speed_mid
        wheel_energy = wheel_power * dt

        if wheel_energy >= 0:
            positive = wheel_energy
            electric_at_wheel = min(
                positive * parameters.electric_assist_fraction,
                parameters.max_electric_power_kw * 1000.0 * dt * parameters.drivetrain_efficiency,
            )
            engine_at_wheel = positive - electric_at_wheel
            battery_dc = electric_at_wheel / parameters.drivetrain_efficiency
            wheel_positive_j += positive
            electric_wheel_j += electric_at_wheel
            engine_wheel_j += engine_at_wheel
            battery_discharge_j += battery_dc
            fuel_energy_j += engine_at_wheel / parameters.engine_efficiency
            soc -= battery_dc / (parameters.battery_capacity_kwh * 3_600_000.0)
        else:
            braking = -wheel_energy
            recovered = min(
                braking * parameters.regen_efficiency,
                parameters.max_regen_power_kw * 1000.0 * dt,
            )
            wheel_braking_j += braking
            regen_charge_j += recovered
            soc += recovered / (parameters.battery_capacity_kwh * 3_600_000.0)

        accessory = parameters.accessory_power_w * dt
        accessory_j += accessory
        # Accessories are reported separately; not silently assigned to a
        # particular engine/battery topology that has not been selected.
        soc = min(1.0, max(0.0, soc))
        soc_values.append(soc)

    residual = wheel_positive_j - engine_wheel_j - electric_wheel_j
    duration = cycle[-1].time_s - cycle[0].time_s
    to_kwh = 1.0 / 3_600_000.0
    return SimulationResult(
        status="SIMULATED_NOT_VEHICLE_VALIDATED",
        source_type="SYNTHETIC_SIMULATED",
        scenario_id=scenario_id,
        sample_count=len(cycle),
        duration_s=duration,
        wheel_positive_kwh=wheel_positive_j * to_kwh,
        wheel_braking_kwh=wheel_braking_j * to_kwh,
        engine_wheel_kwh=engine_wheel_j * to_kwh,
        electric_wheel_kwh=electric_wheel_j * to_kwh,
        battery_discharge_kwh=battery_discharge_j * to_kwh,
        regenerative_charge_kwh=regen_charge_j * to_kwh,
        accessory_energy_kwh=accessory_j * to_kwh,
        fuel_energy_proxy_kwh=fuel_energy_j * to_kwh,
        initial_soc=parameters.initial_soc,
        final_soc=soc,
        soc_min=min(soc_values),
        soc_max=max(soc_values),
        energy_balance_residual_kwh=residual * to_kwh,
        assumptions=asdict(parameters),
        limitations=(
            "Illustrative lumped model; not calibrated to a selected PUI89 vehicle or production HEV topology.",
            "Fuel energy is a simplified efficiency proxy, not litres, CO2, or a certified consumption result.",
            "Accessory energy is reported separately and is not assigned to an unselected powertrain path.",
            "SOC is a bounded synthetic state; battery voltage, temperature, ageing and BMS limits are not modelled.",
            "No engine start-stop, gearshift, motor map, power split device, thermal, tyre transient or control dynamics.",
            "This simulator is not connected to a vehicle and must never command vehicle actuators.",
        ),
    )


def validate_result(result: SimulationResult, *, tolerance_kwh: float = 1e-9) -> dict:
    """Deterministic numerical checks; passing is not physical validation."""
    if tolerance_kwh < 0 or not math.isfinite(tolerance_kwh):
        raise ValueError("tolerance_kwh must be finite and >= 0")
    checks = {
        "energy_balance": abs(result.energy_balance_residual_kwh) <= tolerance_kwh,
        "soc_bounds": 0.0 <= result.final_soc <= 1.0 and 0.0 <= result.soc_min <= result.soc_max <= 1.0,
        "nonnegative_energy": all(
            value >= -tolerance_kwh for value in (
                result.wheel_positive_kwh, result.wheel_braking_kwh,
                result.engine_wheel_kwh, result.electric_wheel_kwh,
                result.battery_discharge_kwh, result.regenerative_charge_kwh,
                result.accessory_energy_kwh, result.fuel_energy_proxy_kwh,
            )
        ),
        "synthetic_source_tag": result.source_type == "SYNTHETIC_SIMULATED",
        "advisory_only_scope": any(\n            "must never command vehicle actuators" in item for item in result.limitations\n        ),
    }
    return {
        "status": "PASS_NUMERICAL_CHECKS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "tolerance_kwh": tolerance_kwh,
        "interpretation": "Numerical/software checks only; not vehicle, powertrain, safety or fuel-economy validation.",
    }


def build_manifest(
    samples: Iterable[DriveSample],
    parameters: HEVParameters,
    result: SimulationResult,
    validation: dict,
    *,
    seed: int = 8901,
) -> dict:
    """Create reproducibility metadata and SHA-256 hashes for exact inputs."""
    cycle = validate_drive_cycle(samples)
    canonical = lambda value: json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    input_payload = {"drive_cycle": [asdict(x) for x in cycle], "parameters": asdict(parameters)}
    input_json = canonical(input_payload)
    result_json = canonical(result.to_dict())
    return {
        "manifest_version": "1.0",
        "product": "PUI89 AI Global SUV",
        "workstream": "WS-01-HEV-ENERGY-INTELLIGENCE",
        "scenario_id": result.scenario_id,
        "source_type": "SYNTHETIC_SIMULATED",
        "ground_truth_method": "deterministic_longitudinal_physics_and_simulator_state",
        "labeling_policy": "no_human_annotation_no_pseudo_labels_no_ai_ground_truth",
        "seed": seed,
        "deterministic_seed_used": False,
        "input_sha256": hashlib.sha256(input_json.encode("utf-8")).hexdigest(),
        "result_sha256": hashlib.sha256(result_json.encode("utf-8")).hexdigest(),
        "python_version": sys.version.split()[0],
        "platform": platform.system(),
        "parameters": asdict(parameters),
        "validation": validation,
        "limitations": list(result.limitations),
        "status": "IMPLEMENTED_SOFTWARE_BASELINE_NOT_PHYSICALLY_VALIDATED",
    }


def write_experiment(output_dir: str, samples: Iterable[DriveSample], parameters: HEVParameters = HEVParameters()) -> dict:
    """Write JSON evidence artefacts; caller chooses a local output directory."""
    from pathlib import Path

    cycle = validate_drive_cycle(samples)
    result = simulate_hev_energy(cycle, parameters)
    validation = validate_result(result)
    manifest = build_manifest(cycle, parameters, result, validation)
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "simulation_result.json").write_text(
        json.dumps(result.to_dict(), indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (target / "validation_report.json").write_text(
        json.dumps(validation, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (target / "experiment_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return manifest
