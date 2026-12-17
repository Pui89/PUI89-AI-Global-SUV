"""PUI89 SUV Energy Intelligence advisory research module.

Deterministic, standard-library-only estimates and diagnostic flags.
NOT a BMS, safety controller, vehicle controller, or certified estimator.
No ECU/actuator interfaces; OEM protections and driver authority remain
independent and authoritative. Default thresholds are illustrative only.
"""
from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Iterable


def _finite(name: str, value: float) -> float:
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


@dataclass(frozen=True)
class EnergyTelemetry:
    soc: float
    soh: float
    pack_temp_c: float
    cell_voltage_spread_v: float
    isolation_resistance_kohm: float
    water_ingress_detected: bool
    auxiliary_load_kw: float = 0.0
    source_type: str = "SYNTHETIC_SIMULATED"

    def validate(self) -> None:
        for name in ("soc", "soh"):
            value = _finite(name, getattr(self, name))
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be in [0, 1]")
        for name in ("pack_temp_c", "cell_voltage_spread_v",
                     "isolation_resistance_kohm", "auxiliary_load_kw"):
            value = _finite(name, getattr(self, name))
            if name != "pack_temp_c" and value < 0:
                raise ValueError(f"{name} must be >= 0")
        if not isinstance(self.water_ingress_detected, bool):
            raise ValueError("water_ingress_detected must be bool")
        if self.source_type not in ("SYNTHETIC_SIMULATED", "AUTHORIZED_MEASURED"):
            raise ValueError("source_type must identify synthetic or authorized measured data")


@dataclass(frozen=True)
class EnergyPolicy:
    # Illustrative research thresholds; replace only with validated OEM limits.
    reserve_soc: float = 0.20
    critical_soc: float = 0.10
    thermal_warning_c: float = 45.0
    thermal_critical_c: float = 60.0
    voltage_spread_warning_v: float = 0.08
    isolation_warning_kohm: float = 500.0

    def validate(self) -> None:
        for name in ("reserve_soc", "critical_soc"):
            value = _finite(name, getattr(self, name))
            if not 0 <= value <= 1:
                raise ValueError(f"{name} must be in [0, 1]")
        if self.critical_soc > self.reserve_soc:
            raise ValueError("critical_soc must not exceed reserve_soc")
        for name in ("thermal_warning_c", "thermal_critical_c",
                     "voltage_spread_warning_v", "isolation_warning_kohm"):
            if _finite(name, getattr(self, name)) <= 0:
                raise ValueError(f"{name} must be > 0")
        if self.thermal_critical_c <= self.thermal_warning_c:
            raise ValueError("thermal_critical_c must exceed thermal_warning_c")


def predict_energy_use_kwh(samples_kwh: Iterable[float]) -> dict:
    """Return mean and conservative observed-maximum planning values."""
    values = tuple(_finite("energy sample", x) for x in samples_kwh)
    if not values:
        raise ValueError("at least one energy sample is required")
    if any(x < 0 for x in values):
        raise ValueError("energy samples must be >= 0")
    mean = sum(values) / len(values)
    return {
        "source_type": "SYNTHETIC_OR_AUTHORIZED_INPUT",
        "sample_count": len(values),
        "mean_energy_kwh": mean,
        "observed_max_energy_kwh": max(values),
        "status": "ESTIMATE_NOT_RANGE_OR_CONSUMPTION_VALIDATION",
    }


def estimate_usable_energy_kwh(nominal_capacity_kwh: float, telemetry: EnergyTelemetry,
                               policy: EnergyPolicy = EnergyPolicy()) -> dict:
    telemetry.validate()
    policy.validate()
    capacity = _finite("nominal_capacity_kwh", nominal_capacity_kwh)
    if capacity <= 0:
        raise ValueError("nominal_capacity_kwh must be > 0")
    usable_fraction = max(0.0, telemetry.soc - policy.reserve_soc)
    estimated = capacity * telemetry.soh * usable_fraction
    return {
        "estimated_energy_above_reserve_kwh": estimated,
        "status": "ESTIMATE_NOT_BMS_VALUE_OR_RANGE_PROMISE",
        "source_type": telemetry.source_type,
    }


def diagnose_energy_system(telemetry: EnergyTelemetry,
                           policy: EnergyPolicy = EnergyPolicy()) -> dict:
    """Create advisory flags; never issue isolation, charging or driving commands."""
    telemetry.validate()
    policy.validate()
    flags = []
    if telemetry.water_ingress_detected:
        flags.append("WATER_INGRESS_DETECTED")
    if telemetry.pack_temp_c >= policy.thermal_critical_c:
        flags.append("PACK_TEMPERATURE_CRITICAL_THRESHOLD")
    elif telemetry.pack_temp_c >= policy.thermal_warning_c:
        flags.append("PACK_TEMPERATURE_WARNING_THRESHOLD")
    if telemetry.cell_voltage_spread_v >= policy.voltage_spread_warning_v:
        flags.append("CELL_VOLTAGE_IMBALANCE_THRESHOLD")
    if telemetry.isolation_resistance_kohm <= policy.isolation_warning_kohm:
        flags.append("INSULATION_RESISTANCE_WARNING_THRESHOLD")
    if telemetry.soc <= policy.critical_soc:
        flags.append("LOW_SOC_CRITICAL_THRESHOLD")
    elif telemetry.soc <= policy.reserve_soc:
        flags.append("LOW_SOC_RESERVE_THRESHOLD")

    if "WATER_INGRESS_DETECTED" in flags or "PACK_TEMPERATURE_CRITICAL_THRESHOLD" in flags:
        severity = "CRITICAL_ADVISORY"
        recommendation = (
            "Stop relying on the affected high-voltage system; follow OEM emergency "
            "instructions and seek qualified service. Do not enter floodwater."
        )
    elif flags:
        severity = "WARNING_ADVISORY"
        recommendation = "Review OEM warnings and arrange qualified inspection as appropriate."
    else:
        severity = "NO_CONFIGURED_THRESHOLD_FLAG"
        recommendation = "No configured threshold flag; this is not proof of safety."
    return {
        "severity": severity,
        "flags": flags,
        "recommendation": recommendation,
        "source_type": telemetry.source_type,
        "status": "ADVISORY_ONLY_NOT_A_SAFETY_DECISION",
        "thresholds": asdict(policy),
    }


def plan_emergency_reserve(telemetry: EnergyTelemetry, expected_trip_energy_kwh: float,
                           nominal_capacity_kwh: float,
                           policy: EnergyPolicy = EnergyPolicy()) -> dict:
    """Compare an energy estimate with a planning reserve; no route guarantee."""
    expected = _finite("expected_trip_energy_kwh", expected_trip_energy_kwh)
    if expected < 0:
        raise ValueError("expected_trip_energy_kwh must be >= 0")
    available = estimate_usable_energy_kwh(nominal_capacity_kwh, telemetry, policy)
    remaining = available["estimated_energy_above_reserve_kwh"] - expected
    return {
        "estimated_energy_above_reserve_kwh": available["estimated_energy_above_reserve_kwh"],
        "estimated_after_trip_kwh": remaining,
        "reserve_feasible_in_model": remaining >= 0,
        "status": "PLANNING_ESTIMATE_ONLY_NOT_A_RANGE_OR_MOBILITY_GUARANTEE",
    }


def allocate_advisory_energy(traction_kw: float, safety_critical_aux_kw: float,
                             comfort_aux_kw: float, available_electric_kw: float) -> dict:
    """Prioritise a transparent planning budget; does not switch real loads."""
    values = {
        "traction_kw": _finite("traction_kw", traction_kw),
        "safety_critical_aux_kw": _finite("safety_critical_aux_kw", safety_critical_aux_kw),
        "comfort_aux_kw": _finite("comfort_aux_kw", comfort_aux_kw),
        "available_electric_kw": _finite("available_electric_kw", available_electric_kw),
    }
    if any(x < 0 for x in values.values()):
        raise ValueError("power values must be >= 0")
    remaining = values["available_electric_kw"]
    safety = min(remaining, values["safety_critical_aux_kw"])
    remaining -= safety
    traction = min(remaining, values["traction_kw"])
    remaining -= traction
    comfort = min(remaining, values["comfort_aux_kw"])
    unmet = (values["safety_critical_aux_kw"] - safety
             + values["traction_kw"] - traction
             + values["comfort_aux_kw"] - comfort)
    return {
        "allocated_kw": {"safety_critical_aux_kw": safety, "traction_kw": traction,
                         "comfort_aux_kw": comfort},
        "unmet_demand_kw": unmet,
        "priority_order": ["safety_critical_aux_kw", "traction_kw", "comfort_aux_kw"],
        "status": "ADVISORY_BUDGET_ONLY_NO_REAL_LOAD_CONTROL",
    }


def recommend_degraded_mode(telemetry: EnergyTelemetry,
                            policy: EnergyPolicy = EnergyPolicy()) -> dict:
    """Suggest a conservative review state; never changes vehicle operating mode."""
    diagnosis = diagnose_energy_system(telemetry, policy)
    if diagnosis["severity"] == "CRITICAL_ADVISORY":
        mode = "STOP_AND_FOLLOW_OEM_EMERGENCY_PROCEDURE"
    elif telemetry.soc <= policy.reserve_soc or diagnosis["flags"]:
        mode = "RESTRICT_NONESSENTIAL_LOADS_ONLY_IF_OEM_DESIGNED"
    else:
        mode = "NORMAL_MONITORING_NO_SAFETY_CLAIM"
    return {
        "suggested_review_state": mode,
        "reason_flags": diagnosis["flags"],
        "status": "HUMAN_DRIVER_AND_OEM_SYSTEM_RETAIN_AUTHORITY",
    }
