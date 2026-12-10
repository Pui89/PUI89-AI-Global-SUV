# PUI89 AI Global SUV — AWD-First Driveline Topology Trade Study Template v1.1

**Status:** AWD-FIRST PRODUCT DIRECTION DOCUMENTED / NOT SCORED / NO HARDWARE OR TOPOLOGY SELECTED  
**Revision date:** 2026-12-10  
**Programme:** PUI89 Global Vehicle Platform + PUI89 AI Global SUV  
**Approval:** Founder approval is required before candidate scoring, architecture selection, supplier nomination or physical integration.

> This document defines a comparable engineering study. It contains no measured vehicle data, simulation results, supplier quotations, selected components or proof of traction capability.

## 1. Decision to be made

Implement the Founder-directed AWD-first product target by evaluating e-AWD as the preferred architecture candidate, while retaining RWD as a comparison/fallback and mechanically coupled AWD as an alternative only if justified. The purpose is to determine the safest, most feasible and serviceable AWD topology for the petrol Full HEV SUV—not to assume a component or system is already selected.

The current product research direction remains:
- Five-seat medium-size SUV.
- Petrol Full HEV; not PHEV and not BEV.
- 2.0 L petrol Full HEV remains the engine evaluation baseline; 2.5 L is a comparative candidate.
- AWD is the product target.
- e-AWD is the preferred topology candidate for feasibility study; RWD remains a comparison/fallback, not the product target.
- Mechanically coupled AWD may be studied only if a compatible Full HEV architecture and evidence justify it.
- AI remains advisory/read-only and must not command steering, braking, throttle or propulsion.

This study does not assume that e-AWD is automatically safer, more capable, more efficient or better suited to all-terrain use.

## 2. Candidate configurations

### A — e-AWD Full HEV (preferred candidate to investigate)
A petrol Full HEV architecture with rear propulsion and a separately driven front electric axle, if a technically compatible and commercially supportable system can be demonstrated. The exact engine orientation, hybrid transmission, motor locations, reduction gearing, front e-axle and rear differential remain open.

Study:
- Complete front and rear torque paths and their operating envelopes.
- Front/rear axle, tyre and suspension load capacity.
- Hybrid and e-axle packaging, cooling, service access and crash protection.
- Low-friction launch, gradeability, cornering and recovery scenarios.
- Stability and traction-control requirements using independently engineered vehicle controls.
- e-AWD availability at low state of charge, high/low battery temperature and sustained load.

### B — RWD Full HEV (comparison / fallback)
A rear-driven petrol Full HEV without a front driven axle. Keep this candidate to quantify the mass, efficiency, cost, durability and serviceability trade-offs; it does not meet the AWD-first product target unless a separate AWD variant is later approved.

Study:
- Rear-axle torque path and available traction under defined load cases.
- Rear axle, tyre and suspension load capacity.
- Hybrid system packaging, cooling, service access and crash protection.
- Low-friction launch, gradeability, cornering and recovery scenarios.
- Stability and traction-control requirements using independently engineered vehicle controls.

### C — Mechanically coupled AWD Full HEV (conditional alternative)
Study a mechanically coupled AWD layout only if a compatible petrol Full HEV architecture can be identified and independently assessed. Evaluate transfer gearing, prop shafts, differentials, packaging, mass, efficiency, durability and serviceability. Do not assume a FWD donor hybrid system can be converted to RWD or AWD without a complete engineering assessment.

## 3. Non-negotiable pass/fail gates

A candidate failing a mandatory gate is not eligible for weighted ranking.

| Gate | Requirement | Evidence required | Status |
|---|---|---|---|
| T01 | Compatible with petrol Full HEV architecture | Complete engine/motor/transmission/driveline topology and package | OPEN |
| T02 | Five-seat vehicle mass and axle-load feasibility | Mass ledger, axle-load calculations, tyre/brake/suspension limits | OPEN |
| T03 | Occupant and road-user safety development path | Hazard analysis, crash structure and control-system safety plan | OPEN |
| T04 | Predictable braking and stability behaviour | Brake/regen coordination, split-friction and fault-response plan | OPEN |
| T05 | Thermal feasibility at hot ambient and sustained load | Motor/inverter/battery/gearbox thermal model and derating strategy | OPEN |
| T06 | Commercial-use rights and PUI89 origin/control policy | Actual manufacturer, manufacturing origin, ownership/control, licences and upstream evidence | OPEN |
| T07 | Serviceability and safe high-voltage isolation | Service procedures, diagnostics, isolation and recovery plan | OPEN |
| T08 | AI cannot actuate driveline or safety controls | Interface and authority-boundary audit | OPEN |
| T09 | Target-market compliance path | Market-specific applicability review and validation plan | OPEN |

No gate may be marked PASS based only on marketing claims, concept images, supplier slides or unverified AI-generated analysis.

## 4. Comparison criteria and proposed weights

Draft weights are proposed for Founder review only. Approve or revise them before scoring.

| Criterion | Draft weight | Questions |
|---|---:|---|
| Traction and controllability across defined surfaces | 20 | Does the layout meet measurable launch, grade, split-friction and low-speed traction requirements? |
| Safety, stability and fault response | 20 | Are torque transitions, loss-of-drive faults, braking and stability predictable and independently controlled? |
| Energy efficiency and usable HEV operation | 15 | What is the measured/modelled energy penalty or benefit over representative duty cycles? |
| Added mass, axle loads and packaging | 15 | What are the complete system mass, front/rear axle effects, cargo and payload consequences? |
| Thermal performance and durability | 10 | Can components sustain defined duty cycles without unacceptable derating or degradation? |
| Serviceability and lifecycle support | 8 | Can technicians isolate, diagnose, repair and source parts over the intended service life? |
| Manufacturing and supply-chain independence | 7 | Are qualified, rights-cleared and PUI89-compliant suppliers available? |
| Lifecycle cost and platform reuse | 5 | Is added capability justified by lifecycle cost and future platform value? |
| **Total** | **100** | |

## 5. Required common assumptions

Use identical vehicle-level assumptions for all candidates. Record the revision and source of each assumption.

- Vehicle package, wheelbase, track, ground clearance and tyre envelope.
- Five-occupant package and occupant/cargo/accessory load cases.
- Curb-mass estimate, GVWR target and axle-load limits; all remain unverified until calculated.
- Engine candidate and Full HEV topology.
- Battery voltage, chemistry, usable energy and power limits only when supported by a defined candidate.
- Tyre model, size, pressure, tread condition and load/speed rating.
- Ambient temperature, altitude, road gradient, surface friction and duty-cycle duration.
- Driver demand, vehicle speed, payload, trailer status (if towing is ever approved) and thermal starting condition.
- Control-system assumptions and fault-injection cases.

Do not compare candidates using different tyres, loads, ambient conditions or control assumptions without explicitly labelling the result as a sensitivity study.

## 6. Required analysis and test plan

### 6.1 Traction and vehicle dynamics
- Dry, wet, gravel, loose soil and low-friction surfaces with defined coefficients or documented surface characterisation.
- Launch and low-speed manoeuvring at empty, nominal and maximum approved test loads.
- Uphill start, sustained grade, downhill control and repeated transitions.
- Split-friction braking and acceleration; wheel-slip and yaw response.
- Cross-axle articulation and uneven-surface cases within a defined safe test envelope.
- Recovery scenarios with rated recovery points and controlled procedures.

### 6.2 Energy and thermal
- Charge-sustain energy use over representative city, highway and rough-road duty cycles.
- Incremental energy use attributable to front e-axle mass, electrical losses and cooling.
- Battery power availability across state-of-charge and temperature.
- Sustained grade and repeated low-speed high-torque operation at hot ambient.
- Thermal derating, fault detection and safe degraded operation.

### 6.3 Mass, packaging and structure
- Component-level mass and centre-of-gravity impact.
- Front/rear axle loads at curb, five occupants, luggage and accessories.
- Front subframe, steering, suspension, crash structure and service-access interference.
- HV cable routing, shielding, isolation, sealing and underbody protection.
- Tyre, wheel, hub, bearing, brake and suspension capacity.

### 6.4 Durability and service
- Motor/inverter/gear reduction durability duty cycles.
- Water splash, dust, mud, salt and corrosion exposure appropriate to the defined mission.
- Connector, seal, harness and enclosure inspection.
- Safe isolation, diagnostic access, removal/replacement and post-fault recovery.
- Supplier lifecycle, repair capability, spare parts and second-source feasibility.

No physical test is authorised by this template. Physical testing requires a separate approved plan, qualified personnel, controlled facilities, risk assessment and explicit Founder approval.

## 7. Fault and safety cases

At minimum, analyse:
- Front e-axle unavailable or derated while moving.
- Rear traction path fault.
- Loss or corruption of wheel-speed, torque, temperature or isolation signals.
- HV isolation fault, over-temperature or contactor fault.
- Inverter or motor overcurrent and thermal shutdown.
- Mismatched front/rear torque request or communication loss.
- Regenerative-braking limitation or loss.
- Water ingress, impact damage or post-crash isolation.
- Low battery state-of-charge during a high-traction demand.

Define detection, driver warning, torque limitation, safe transition, braking interaction, recovery and diagnostic evidence. The vehicle must not depend on AI to make safety-critical torque or braking decisions.

## 8. Evidence and scoring rules

- Score candidates only after the Founder approves the candidate set, criteria, weights and evidence plan.
- Use 0–5 scores with written rationale and traceable evidence for every criterion.
- 0 = infeasible or no credible evidence; 1 = major deficiency; 2 = significant unresolved gaps; 3 = plausible with material work; 4 = strong evidence with manageable gaps; 5 = strong, independently reviewed evidence.
- Mark unknowns **TBD / NOT SCORED**; do not replace missing evidence with estimates presented as facts.
- Any score must cite the exact analysis revision, test report, source, assumptions and reviewer.
- Mandatory gates override weighted totals.
- A final recommendation requires sensitivity analysis, risk review, qualified engineering review and an explicit Founder decision.

### Candidate scorecard — intentionally blank

| Criterion | Weight | A: e-AWD Full HEV | B: RWD Full HEV | C: Mechanical AWD Full HEV |
|---|---:|---:|---:|---:|
| Traction / controllability | 20 | TBD | TBD | TBD |
| Safety / fault response | 20 | TBD | TBD | TBD |
| Energy efficiency | 15 | TBD | TBD | TBD |
| Mass / axle loads / packaging | 15 | TBD | TBD | TBD |
| Thermal / durability | 10 | TBD | TBD | TBD |
| Serviceability | 8 | TBD | TBD | TBD |
| Manufacturing / sourcing | 7 | TBD | TBD | TBD |
| Lifecycle cost / reuse | 5 | TBD | TBD | TBD |
| **Total** | **100** | **NOT SCORED** | **NOT SCORED** | **NOT SCORED** |

## 9. Decision record

| Field | Entry |
|---|---|
| Study ID | PUI89-SUV-DRIVELINE-TS-001 |
| Study owner | TBD |
| Qualified reviewers | TBD |
| Candidate set approved | NOT YET |
| Weights approved | NOT YET |
| Common assumptions frozen | NOT YET |
| Mandatory gates passed | 0 / 9 |
| Evidence package complete | NO |
| Scoring complete | NO |
| Selected topology | NONE |
| Founder decision | PENDING |
| Decision date | PENDING |

## 10. Current maturity and next actions

- **DOCUMENTED:** AWD-first product direction, candidate topology definitions, mandatory gates, proposed criteria and evidence plan.
- **NOT SCORED / NOT SELECTED:** final AWD topology and all hardware.
- **NOT PERFORMED:** CAD packaging, mass/axle-load calculation, energy simulation, thermal simulation, physical test or independent review.
- **NEXT:** reconcile this template with the Full HEV Powertrain Engineering Specification v1.0 after its review; confirm common vehicle assumptions; obtain Founder approval of candidate set and weights; then commission qualified evidence-backed analysis. The AWD-first product target is recorded; final AWD topology and components remain unselected.
