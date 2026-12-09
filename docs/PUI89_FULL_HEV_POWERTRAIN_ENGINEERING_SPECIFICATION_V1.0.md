# PUI89 AI Global SUV — Full HEV Powertrain Engineering Specification v1.0

**Status:** Preliminary engineering specification and trade-study plan — NOT a selected production powertrain.
**Revision:** 2026-12-10
**Product:** Five-seat, medium-size PUI89 AI Global SUV
**Architecture intent:** Petrol-primary Full Hybrid Electric Vehicle (HEV); RWD-first study, with AWD as a separately evaluated variant.

## 1. Executive decision record

The repository's prior product direction identifies a **2.0 L petrol Full HEV with RWD as the preferred concept to evaluate**. The founder has now requested that a **2.5 L petrol Full HEV** be added with a complete engineering specification for comparison.

Therefore:
- **2.0 L Full HEV RWD:** existing preferred baseline for evaluation.
- **2.5 L Full HEV RWD:** newly added candidate / alternative for comparative study.
- **2.0 L turbo, 2.5 L naturally aspirated and 2.5 L turbo:** engine configurations to compare only if suitable, commercially usable, supportable and independently validated candidate hardware exists.
- No engine, motor, transmission, battery, supplier or platform is selected.
- This document does not authorize purchasing, procurement, physical build, vehicle integration or public-road testing.

The 2.5 L option is not silently substituted for the previously documented 2.0 L baseline. A formal decision requires the weighted trade study and evidence listed below.

## 2. Vehicle-level context

| Parameter | Current design target / status |
|---|---|
| Vehicle | Five-seat medium-size luxury SUV |
| Overall length | 4,800–4,950 mm (preliminary target) |
| Overall width | 1,900–1,980 mm, mirrors excluded (preliminary target) |
| Overall height | 1,750–1,850 mm (preliminary target) |
| Wheelbase | 2,850–2,950 mm (study range) |
| Curb mass | 2,100–2,300 kg is a preliminary proposal only; not calculated or verified |
| GVWR | 2,700 kg preliminary target only |
| Payload | 500 kg preliminary target only |
| Primary layout | RWD-first |
| Optional layout | AWD under study |
| Powertrain | Petrol Full HEV; not PHEV, not BEV |
| Wading objective | 700 mm research target only; not a rated capability |

Mass, axle loads, payload, packaging, towing, thermal capacity and regulatory limits must be reconciled before architecture freeze.

## 3. Engine displacement candidates

| Candidate | Nominal displacement | Status | Main question |
|---|---:|---|---|
| A — 2.0 L petrol | About 2,000 cc | Existing preferred evaluation baseline | Can it meet sustained grade, high-load, towing-if-ever-required and thermal duty efficiently? |
| B — 2.5 L petrol | About 2,500 cc | New comparative candidate | Does added displacement improve sustained performance/refinement enough to justify mass, cost and fuel use? |
| C — 2.0 L turbo petrol | About 2,000 cc | Configuration study only | Can downsized boosted operation meet transient and sustained-load demands with acceptable heat/durability? |
| D — 2.5 L turbo petrol | About 2,500 cc | Configuration study only | Is added boost complexity justified for this vehicle mission? |

Displacement figures are nominal class targets, not exact bore/stroke or a selected engine model. Do not infer output from displacement alone.

## 4. Full HEV architecture requirements

A Full HEV must be capable of electric-motor propulsion under defined operating conditions without an external charging connection. It is distinct from a mild hybrid and from a plug-in hybrid.

Evaluate:
- Petrol engine with start/stop, torque and thermal management.
- Traction motor(s) sized for launch, low-speed manoeuvring, transient assist and regenerative braking.
- Hybrid power-split / series-parallel topology suitable for the intended RWD layout.
- Hybrid transmission / reduction arrangement and mechanical efficiency.
- High-voltage traction battery, battery management, contactors, fusing, isolation monitoring and crash-safe disconnect.
- Separate 12 V low-voltage system for body electronics and control units.
- Regenerative/friction-brake blending with predictable pedal feel and fail-safe conventional braking.
- Cooling circuits for engine, inverter, motor, battery and cabin HVAC as required by the selected architecture.
- Exhaust after-treatment, evaporative emissions and OBD provisions for destination markets.
- Service disconnect, safe isolation, diagnostic access and qualified-technician procedures.

The exact topology, voltage, chemistry, capacity, motor count, gearing and component ratings remain TBD.

## 5. RWD and AWD decision

**RWD is the primary architecture under study.** The design must assess rear e-motor packaging, rear axle loads, traction on low-friction surfaces, stability control, cooling, crash structure and service access.

**AWD is an option, not an assumed feature.** Compare:
1. RWD with engine and electric drive at the rear.
2. RWD with a separate front e-axle for on-demand electric AWD.
3. Other mechanically/electrically coupled AWD layouts only where packaging, efficiency, durability and service evidence justify them.

Do not claim AWD capability until the actual torque path, controls, thermal limits and validation plan are defined.

## 6. Engine aspiration trade study

Compare naturally aspirated and turbocharged candidates on:
- low-speed torque and transient response;
- sustained high-load and long-grade performance at hot ambient temperature;
- altitude compensation;
- knock margin and fuel-grade sensitivity in target markets;
- cooling-system and underhood thermal burden;
- exhaust after-treatment and emissions compliance;
- fuel consumption over representative real-world cycles;
- noise, vibration and harshness;
- durability, service complexity, parts availability and lifecycle cost.

No configuration is selected by this document. A turbocharger is not automatically superior for a heavy hybrid SUV; the motor and control strategy materially affect the result.

## 7. Performance and efficiency requirements — values intentionally open

The engineering team must derive and approve measurable targets for:
- combined system power and torque curves;
- engine power/torque map and motor peak/continuous ratings;
- 0–100 km/h acceleration and passing response;
- sustained gradeability at defined mass, ambient temperature and altitude;
- maximum speed, where legally relevant;
- fuel consumption and CO₂/emissions by target-market test cycle;
- battery state-of-charge operating window and charge-sustain behaviour;
- regenerative braking limits and repeat-stop brake thermal performance;
- towing only if it becomes an approved product requirement.

**No horsepower, torque, fuel economy, range, acceleration or emissions figure is specified here.** These must come from simulation, supplier data under licence, calibrated vehicle models and controlled tests.

## 8. Thermal, durability and environmental validation

Develop duty cycles for city stop/start, highway cruising, mountain grades, high ambient temperature, cold start, hot soak, high altitude, dust, rain, water exposure and repeated transitions between engine and electric operation.

Required analyses and tests:
- engine and hybrid cooling capacity / heat rejection;
- battery and inverter thermal management;
- derating and safe shutdown under over-temperature or sensor fault;
- cold-start and low-temperature performance;
- thermal cycling, vibration, corrosion and fluid compatibility;
- hybrid transitions, engine restart quality and drivability;
- durability of engine, motor, transmission, mounts, half-shafts and cooling system;
- brake blending and regenerative-braking fault response;
- diagnostic coverage and service isolation.

The 700 mm water objective is not evidence that the engine intake, exhaust, HV system or vehicle is safe for immersion. Water-ingress and post-immersion recovery require a separate safety programme.

## 9. Mass, packaging and axle-load budget

The previously discussed 2,100–2,300 kg curb-mass band and 2,700 kg GVWR are preliminary targets, not engineering results. Build a component mass ledger for:
- engine, exhaust and after-treatment;
- traction motor(s), inverter(s), transmission and driveline;
- HV battery, enclosure, cooling and protection;
- fuel tank and fuel;
- cooling systems, HVAC and 12 V electrical system;
- body, chassis, suspension, steering, brakes, wheels and tyres;
- seats, restraints, interior, glass and closures;
- sensors, compute, wiring and cybersecurity hardware;
- optional roof/living-cabin equipment and payload.

Calculate front/rear axle loads for curb, driver-only, full passenger/payload, braking, cornering, grade and roof-module cases. Verify tyre, wheel, hub, bearing, brake, suspension and structural capacity. Do not assume that a 500 kg payload is feasible merely because GVWR minus curb mass appears to allow it; occupants, luggage, fuel, options and axle limits must all be included.

## 10. AI and vehicle-control boundary

PUI89 AI may provide advisory information on energy use, thermal trends, maintenance, road context and diagnostics through authorised interfaces. AI must not directly command steering, throttle, braking or propulsion. Hybrid powertrain control remains within a separately engineered, deterministic, safety-assessed vehicle control system. AI outputs must not bypass OEM interlocks, battery protections, emissions controls or driver authority.

## 11. Supplier, origin and commercial-use gates

Before any component or model is considered:
- verify exact manufacturer, model, country of manufacture and component origin;
- verify no China-origin or China-controlled technology/supply dependency under PUI89's current policy;
- verify automotive-grade qualification, lifecycle support, service network and second-source strategy;
- verify commercial-use rights for software, firmware, datasets and development tools;
- record datasheets, revision, safety manuals, interface controls and licence terms;
- no supplier is approved by appearance, reseller location or marketing claim alone.

No supplier, engine family or component is selected by this document.

## 12. Comparative decision matrix

Score each candidate only after evidence is available. Suggested weighting for the first trade study:

| Criterion | Weight |
|---|---:|
| Real-world fuel efficiency / emissions | 20% |
| Sustained performance at GVWR and hot ambient | 15% |
| Durability and reliability evidence | 15% |
| System mass and axle-load impact | 10% |
| Thermal-management complexity | 10% |
| Packaging and RWD/AWD compatibility | 10% |
| Serviceability and global parts support | 10% |
| Lifecycle cost and manufacturing feasibility | 10% |

Scores must cite source evidence and assumptions. If evidence is missing, mark **NOT SCORED** rather than guessing. Weighting is a proposed evaluation framework and may be revised before the study.

## 13. Required engineering deliverables and gates

1. Approved vehicle mission profile, target markets and duty cycles.
2. 2.0 L versus 2.5 L Full HEV architecture comparison.
3. Naturally aspirated versus turbo trade study, if candidate hardware supports a fair comparison.
4. RWD versus e-AWD topology and packaging study.
5. Engine/motor/battery/transmission mass and axle-load budget.
6. Thermal model and cooling-system concept.
7. Energy/fuel-consumption model with declared assumptions and sensitivity analysis.
8. Safety analysis covering HV isolation, crash disconnect, thermal events, braking and fault handling.
9. Serviceability, origin, licence and supplier-provenance register.
10. Requirements traceability matrix and verification plan.

**Gate 0 — documentation:** this specification is recorded.
**Gate 1 — concept selection:** only after comparative evidence and Founder approval.
**Gate 2 — detailed design:** only after qualified engineering review, packaging and safety analysis.
**Gate 3 — prototype/build:** requires separate explicit authorization, budget and safety plan.
**Gate 4 — validation/release:** requires measured results, compliance and release approval.

## 14. Open decisions

Engine displacement; engine model and cycle; naturally aspirated/turbo; compression ratio; fuel specification; system power/torque; motor count and location; hybrid topology; transmission; battery voltage/chemistry/capacity; inverter; cooling circuits; RWD/AWD; fuel economy; emissions; curb mass; axle loads; GVWR/payload; towing; target markets; supplier and manufacturing location are all **OPEN / TBD**.

## 15. Maturity statement

**DOCUMENTED:** candidate architecture, comparison criteria, safety boundaries and required evidence gates.
**NOT YET VERIFIED:** engine selection, power/torque, efficiency, range, mass, axle loads, thermal performance, durability, supplier provenance, vehicle integration, physical tests and regulatory compliance.
