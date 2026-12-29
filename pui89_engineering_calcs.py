"""AI Global SUV preliminary longitudinal vehicle engineering calculators."""
import math
G=9.80665
def _p(n,x,z=False):
    if not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 or (x==0 and not z): raise ValueError(f"{n} invalid")
    return float(x)
def ideal_braking_distance_m(speed_m_s,deceleration_m_s2):
    v=_p("speed_m_s",speed_m_s,True); a=_p("deceleration_m_s2",deceleration_m_s2)
    return v*v/(2*a)
def grade_resistance_n(vehicle_mass_kg,grade_percent,rolling_resistance=0.012):
    m=_p("vehicle_mass_kg",vehicle_mass_kg); crr=_p("rolling_resistance",rolling_resistance,True)
    if not isinstance(grade_percent,(int,float)) or grade_percent<0: raise ValueError("grade_percent must be non-negative")
    theta=math.atan(grade_percent/100)
    return m*G*(math.sin(theta)+crr*math.cos(theta))
def wheel_power_w(resistance_n,speed_m_s,drivetrain_efficiency=0.9):
    f=_p("resistance_n",resistance_n,True); v=_p("speed_m_s",speed_m_s,True); eta=_p("drivetrain_efficiency",drivetrain_efficiency)
    if eta>1: raise ValueError("efficiency must be <= 1")
    return f*v/eta
def usable_battery_energy_wh(nominal_wh,usable_fraction):
    e=_p("nominal_wh",nominal_wh); f=_p("usable_fraction",usable_fraction)
    if f>1: raise ValueError("usable_fraction must be <= 1")
    return e*f
