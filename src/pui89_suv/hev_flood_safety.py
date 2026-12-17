"""Deterministic, advisory-only HEV flood fault assessment.

This module is a software research prototype. It is not an automotive safety controller,
does not connect to a vehicle, and must never be used to decide that a flooded vehicle
is safe to drive or to operate high-voltage hardware.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from enum import Enum
from typing import Any, Dict, Iterable, List, Optional
import json


class State(str, Enum):
    UNKNOWN = "UNKNOWN"
    NORMAL = "NORMAL"
    CAUTION = "CAUTION"
    STOP_AND_RECOVER = "STOP_AND_RECOVER"


@dataclass(frozen=True)
class Signal:
    name: str
    value: Any = None
    status: str = "VALID"  # VALID, MISSING, STALE, SENSOR_FAULT, INVALID
    unit: Optional[str] = None


@dataclass(frozen=True)
class Assessment:
    state: str
    recommendation: str
    reasons: List[str]
    unknown_signals: List[str]
    disclaimer: str = (
        "ADVISORY SOFTWARE TEST ONLY. Not a vehicle safety system. "
        "After flood exposure, do not assume the vehicle is safe; arrange qualified inspection."
    )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _valid(signal: Optional[Signal]) -> bool:
    return signal is not None and signal.status == "VALID" and signal.value is not None


def assess(signals: Iterable[Signal]) -> Assessment:
    """Assess simulated signals conservatively; unknown is never interpreted as safe.

    Supported names:
      water_detected: bool
      hv_insulation_fault: bool
      battery_overtemperature: bool
      bms_communication: bool (False means lost)
      water_sensor_health: bool
      flood_exposure_reported: bool
    """
    by_name = {s.name: s for s in signals}
    required = (
        "water_detected", "hv_insulation_fault", "battery_overtemperature",
        "bms_communication", "water_sensor_health", "flood_exposure_reported",
    )
    unknown = [name for name in required if not _valid(by_name.get(name))]
    reasons: List[str] = []
    critical = False
    caution = False

    for name in ("water_detected", "hv_insulation_fault", "battery_overtemperature"):
        s = by_name.get(name)
        if _valid(s) and bool(s.value):
            critical = True
            reasons.append(name + "=TRUE")

    for name in ("bms_communication", "water_sensor_health"):
        s = by_name.get(name)
        if _valid(s) and not bool(s.value):
            critical = True
            reasons.append(name + "=FAULT")

    exposure = by_name.get("flood_exposure_reported")
    if _valid(exposure) and bool(exposure.value):
        caution = True
        reasons.append("FLOOD_EXPOSURE_REPORTED")

    if critical:
        state = State.STOP_AND_RECOVER
        recommendation = (
            "Do not drive or repeatedly restart. Keep clear of suspected HV hazards "
            "and arrange recovery plus inspection by an authorised, qualified HV technician."
        )
    elif unknown:
        state = State.UNKNOWN
        recommendation = (
            "Safety state cannot be established from incomplete or invalid signals. "
            "Do not interpret missing data as dry or safe; arrange qualified inspection."
        )
        reasons.append("INCOMPLETE_OR_INVALID_INPUT")
    elif caution:
        state = State.CAUTION
        recommendation = (
            "Flood exposure is reported. Do not assume the vehicle is safe to drive; "
            "arrange qualified inspection and follow the vehicle maker's recovery guidance."
        )
    else:
        state = State.NORMAL
        recommendation = (
            "No simulated fault was detected in the supplied signals. This is not proof "
            "of vehicle safety and does not clear a vehicle after flood exposure."
        )
        reasons.append("NO_SIMULATED_FAULT_IN_PROVIDED_SIGNALS")

    return Assessment(state.value, recommendation, reasons, unknown)


def assess_json(payload: Dict[str, Any]) -> Dict[str, Any]:
    raw = payload.get("signals", [])
    signals = [Signal(**item) for item in raw]
    return assess(signals).to_dict()


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="PUI89 simulated HEV flood fault assessment")
    parser.add_argument("input", help="Path to a JSON scenario file")
    args = parser.parse_args()
    with open(args.input, "r", encoding="utf-8") as handle:
        payload = json.load(handle)
    print(json.dumps(assess_json(payload), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
