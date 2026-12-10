# PUI89 AI Global SUV — Founder Product Direction Decision: AWD-First v1.0

**Decision status:** Founder direction recorded  
**Date:** 2026-12-10  
**Product:** PUI89 AI Global SUV  
**Scope:** Product target and engineering study priority; not a component or production architecture selection.

## 1. Direction

The PUI89 AI Global SUV shall be developed toward an **AWD-first All-Terrain product target**, rather than treating RWD as the primary product configuration.

The preferred topology to investigate is **petrol Full HEV + e-AWD**: a Full HEV propulsion system with a separately driven electric front axle, if a feasible, safe, commercially supportable and PUI89-compliant architecture can be established.

This decision sets the product objective and research priority. It does not select an engine model, motor, inverter, battery, e-axle, transmission, supplier, manufacturing partner or final AWD topology.

## 2. Candidate hierarchy for engineering study

1. **Preferred candidate — petrol Full HEV + e-AWD:** investigate a rear Full HEV propulsion path with a separately driven front electric axle. Confirm that the architecture can deliver the required traction over the defined operating envelope, including low battery state of charge, hot ambient conditions, sustained grades and fault cases.
2. **Comparison/fallback — petrol Full HEV RWD:** retain as a benchmark for mass, energy efficiency, cost, packaging, durability and serviceability. It is not the AWD-first product target.
3. **Conditional alternative — mechanically coupled AWD Full HEV:** investigate only if a compatible and supportable Full HEV topology can be demonstrated and its added mass, complexity, efficiency, durability and service requirements are justified.

The 2.0 L petrol Full HEV remains the evaluation baseline for engine displacement study; 2.5 L remains a comparative candidate. Engine displacement and driveline topology are separate decisions and must not be conflated.

## 3. Required product outcomes

The eventual AWD system must be engineered against measurable requirements for:
- Traction and controllability on wet pavement, gravel, loose soil, mud and defined uneven-road conditions.
- Uphill starts, sustained grades, low-speed manoeuvring and controlled recovery.
- Split-friction braking, stability, predictable torque transitions and fault response.
- Performance at defined vehicle loads, ambient temperatures, altitudes and battery states of charge.
- Mass, centre of gravity, axle loads, payload, cargo packaging and ground clearance.
- Thermal management, durability, ingress protection, corrosion resistance and serviceability.
- Safe degraded operation when a motor, inverter, sensor, battery or communication path is unavailable.

Do not claim permanent four-wheel propulsion, off-road capability, water-wading depth or a specific traction performance until the system operating envelope and validation evidence support those claims.

## 4. Safety and AI authority boundary

- Human driver remains in control.
- Safety-critical torque distribution, traction control, stability control and braking remain deterministic, independently engineered and safety-assessed vehicle functions.
- PUI89 AI may provide advisory road/terrain observations, hazard warnings, energy insights and diagnostics through authorised read-only interfaces.
- PUI89 AI must not command steering, throttle, braking, propulsion, gear selection or AWD actuators.
- Define HV isolation, crash disconnect, thermal protection, fault containment, warning, degraded mode and recovery requirements before detailed design.
- Unknown water depth, current, roadbed or route passability must result in a conservative warning; AI must never declare an unknown crossing safe.

## 5. Mandatory PUI89 governance

Any candidate hardware, software, dataset, model, tool, supplier or manufacturing partner must pass:
- Commercial-use rights and licence review.
- Country-of-origin, ownership and control review under PUI89's non-China policy.
- Cybersecurity, privacy, provenance and lifecycle-support review.
- Safety, serviceability, repairability and second-source assessment.

No paid service, cloud GPU, procurement, supplier commitment, prototype build, physical integration, public-road test, merge or deployment is authorised by this direction document. Such work requires separate Founder approval and a qualified engineering safety plan.

## 6. Decision gates

| Gate | Required evidence | Current status |
|---|---|---|
| G0 — Product direction | AWD-first target recorded | DOCUMENTED |
| G1 — Requirements | Measurable terrain, traction, duty-cycle and load requirements | OPEN |
| G2 — Architecture feasibility | e-AWD / RWD / mechanical AWD topology, packaging and mass comparison | NOT STARTED |
| G3 — Engineering analysis | Axle loads, energy, thermal, safety and fault analysis | NOT STARTED |
| G4 — Detailed design | CAD, interfaces, component specifications and traceability | NOT STARTED |
| G5 — Prototype authorisation | Separate Founder approval, budget and safety plan | NOT AUTHORISED |
| G6 — Verification and release | Measured test evidence and destination-market approvals | NOT STARTED |

## 7. Maturity statement

- **DOCUMENTED:** AWD-first product direction and preferred e-AWD feasibility-study priority.
- **NOT SELECTED:** final AWD topology, engine model, motor, e-axle, battery, inverter, transmission and supplier.
- **NOT YET VERIFIED:** traction, gradeability, efficiency, mass, axle loads, thermal performance, durability, water exposure, safety and regulatory compliance.
- **NOT PERFORMED:** CAD packaging, simulation, bench testing, vehicle integration or physical validation.
