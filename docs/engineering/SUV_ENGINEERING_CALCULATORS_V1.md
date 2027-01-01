# AI Global SUV — Preliminary Engineering Calculators v1.1

## Included screening calculations

- Ideal constant-deceleration braking distance: d = v² / (2a)
- Signed grade and rolling resistance: F = m g (sin(theta) + Crr cos(theta))
- Signed wheel power: P = F v / drivetrain efficiency
- Usable battery energy: Eusable = Enominal × usable fraction
- Static hydrostatic gauge pressure: p = rho g h
- Reaction-delay distance: ddelay = v × reaction/control delay

## SUV-specific use

The project direction remains petrol-primary HEV with RWD + E-AWD; the calculations do not change that architecture. For the 700 mm wading target, static hydrostatic pressure at 0.70 m in 998 kg/m³ water is approximately 6.85 kPa gauge. This is only a static pressure reference. It does not establish intake/exhaust protection, connector sealing, pressure equalization, dynamic splash/wave loads, hot-component cooling, drivetrain venting, ingress resistance or a water-crossing rating.

## Input validation

All numeric inputs reject booleans, strings, NaN and infinities. Grade is signed so downhill assistance is represented. Drivetrain efficiency and usable-energy fraction are bounded to (0, 1] and [0, 1], respectively.

## Limitations

These are screening equations, not a full vehicle dynamics model. They omit acceleration transients, tyre slip, aero drag, torque converter/transmission maps, hybrid power split, motor/inverter maps, battery voltage/thermal limits, brake build-up, ABS/ESC, load transfer, tyre-road friction, grade-dependent braking, cooling, water ingress and component derating. Negative downhill power is not evidence of regenerative-braking capability.

The 700 mm wading target requires separate requirements, intake/exhaust height, connector/seal design, vent routing, thermal management, static/dynamic pressure analysis, corrosion analysis, water-ingress tests and vehicle-level validation. No certification or roadworthiness is established.
