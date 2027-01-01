"""AI Global SUV preliminary longitudinal and wading-pressure calculators.

Screening calculations only; not a vehicle dynamics model, powertrain sizing,
wading certification, roadworthiness determination or safety approval.
"""
import math

G = 9.80665


def _p(name, value, allow_zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} invalid")
    return value


def ideal_braking_distance_m(speed_m_s, deceleration_m_s2):
    speed = _p("speed_m_s", speed_m_s, allow_zero=True)
    deceleration = _p("deceleration_m_s2", deceleration_m_s2)
    return speed * speed / (2.0 * deceleration)


def grade_resistance_n(vehicle_mass_kg, grade_percent, rolling_resistance=0.012):
    """Signed grade plus rolling resistance; negative values indicate downhill assistance."""
    mass = _p("vehicle_mass_kg", vehicle_mass_kg)
    crr = _p("rolling_resistance", rolling_resistance, allow_zero=True)
    if isinstance(grade_percent, bool) or not isinstance(grade_percent, (int, float)):
        raise ValueError("grade_percent must be finite")
    grade_percent = float(grade_percent)
    if not math.isfinite(grade_percent):
        raise ValueError("grade_percent must be finite")
    theta = math.atan(grade_percent / 100.0)
    return mass * G * (math.sin(theta) + crr * math.cos(theta))


def wheel_power_w(resistance_n, speed_m_s, drivetrain_efficiency=0.9):
    """Signed wheel power demand; negative is downhill assistance, not guaranteed regen."""
    force = resistance_n
    if isinstance(force, bool) or not isinstance(force, (int, float)) or not math.isfinite(force):
        raise ValueError("resistance_n must be finite")
    speed = _p("speed_m_s", speed_m_s, allow_zero=True)
    efficiency = _p("drivetrain_efficiency", drivetrain_efficiency)
    if efficiency > 1.0:
        raise ValueError("drivetrain_efficiency must be <= 1")
    return float(force) * speed / efficiency


def usable_battery_energy_wh(nominal_wh, usable_fraction):
    energy = _p("nominal_wh", nominal_wh)
    fraction = _p("usable_fraction", usable_fraction, allow_zero=True)
    if fraction > 1.0:
        raise ValueError("usable_fraction must be <= 1")
    return energy * fraction


def hydrostatic_pressure_kpa(depth_m, water_density_kg_m3=998.0):
    """Static gauge pressure at depth; does not represent waves, splash or sealing/IP tests."""
    depth = _p("depth_m", depth_m, allow_zero=True)
    density = _p("water_density_kg_m3", water_density_kg_m3)
    return density * G * depth / 1000.0


def reaction_distance_m(speed_m_s, reaction_time_s):
    """Distance travelled during a fixed sensing/control/brake-build-up delay."""
    speed = _p("speed_m_s", speed_m_s, allow_zero=True)
    reaction_time = _p("reaction_time_s", reaction_time_s, allow_zero=True)
    return speed * reaction_time
