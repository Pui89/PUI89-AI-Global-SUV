# PUI89 AI Global SUV — Requirements Traceability & Design Verification Plan (DVP&R) v1.0

**Status:** SPECIFIED / planning baseline only. No test execution, pass result, prototype, certification or production approval is claimed.
**Parent control:** PUI89 Global Regulatory, Standards & Validation Plan v1.0.
**Product baseline:** five-seat, five-door medium SUV concept; petrol-primary Full HEV; RWD-first with AWD/e-AWD study; transformable cabin for parked use only.
**Policy:** commercial-use rights and traceable origin required; exclude China-origin and China-controlled technology, components, suppliers, datasets and services under current PUI89 policy.

## 1. Purpose and use

This DVP&R turns product intent into traceable requirements, verification methods, objective evidence and release gates. It is a planning document, not a substitute for engineering calculations, legal interpretation, laboratory testing or homologation.

Every TBD must be assigned an owner and closed with approved evidence before the relevant design or release gate. No engineer may convert a target into a rated specification without approved calculations and validation.

## 2. Requirement and evidence rules

- Requirement IDs are stable; revisions must preserve history and rationale.
- Verification methods: **I** inspection, **A** analysis, **T** test, **D** demonstration, **R** regulatory/authority review.
- Every test record includes requirement ID, vehicle/part serial, hardware/software versions, configuration, mass and axle loads, tyres, ambient conditions, route/surface, instruments/calibration, procedure revision, raw data, acceptance criteria, result, anomalies, corrective action and reviewer.
- Acceptance values are **TBD** until the vehicle class, target markets, engineering architecture and applicable regulations are confirmed.
- A simulation, supplier datasheet, bench test or concept image does not by itself prove whole-vehicle compliance.
- Safety-critical failure, missing data, untraceable configuration or failed acceptance criterion blocks gate exit.

## 3. Requirements traceability and DVP&R matrix

| ID | System | Requirement / design intent | Method | Evidence / acceptance closure |
|---|---|---|---|---|
| SUV-REG-001 | Classification | Confirm vehicle category, mass class, variants and model-year basis for every target market | R | Signed legal applicability matrix; exact rules/series and transition dates |
| SUV-REG-002 | Homologation | Establish separate approval route for Thailand, EU/UK, US, Japan and each additional market | R | Written route and authority/lab confirmation per market |
| SUV-BDY-001 | Body structure | Define safety-cell architecture and load paths without relying on concept-render dimensions | A/I/T | Released CAD, material specs, structural analysis and correlated test evidence |
| SUV-BDY-002 | Crashworthiness | Demonstrate compliance with applicable frontal, side, rear, pole and other required impact regimes | A/T/R | Approved test protocols, raw results, injury criteria and authority/technical-service reports |
| SUV-BDY-003 | Roof strength | Validate roof, pillars, rails and any roof-module attachment for applicable loads and rollover requirements | A/T | Structural report and required physical test results |
| SUV-BDY-004 | Corrosion | Validate body/coating/joints against target lifecycle and environmental exposure | A/T | Corrosion plan, specimens/vehicle results, inspection and repair criteria |
| SUV-OCC-001 | Occupant restraints | Validate seats, belts, anchorages, airbags, head restraints and child-restraint interfaces | A/T/R | Component and vehicle test evidence for all seating positions |
| SUV-OCC-002 | Human factors | Validate ingress/egress, visibility, reach, seating and controls across defined occupant population | I/D/T | Approved anthropometric protocol and user-study report |
| SUV-BRK-001 | Brakes | Meet applicable service, secondary, parking, fade, wet and loaded braking requirements | A/T/R | Regulation-mapped brake DVP, measured results and approval reports |
| SUV-BRK-002 | ABS/ESC | Validate fitted anti-lock and stability functions, faults, split-friction and degraded modes | A/T | Scenario results, fault injection and applicable approval evidence |
| SUV-STR-001 | Steering | Validate steering integrity, assist failure, returnability and durability | A/T | Analysis, bench and vehicle test reports |
| SUV-HND-001 | Handling | Validate loaded/unloaded stability, lane change, cornering, crosswind and emergency manoeuvres | A/T | Defined test track, speed/load envelope and objective acceptance criteria |
| SUV-TYR-001 | Tyres/wheels | Select load/speed-rated tyres and wheels for GVWR, axle loads, temperature and terrain envelope | A/I/T | Approved fitment list, load calculations, endurance and market markings |
| SUV-MAS-001 | Mass properties | Establish curb mass, GVWR, front/rear GAWR, payload, roof load and centre of gravity | A/T | Weighed vehicle and axle data across variants; approved mass budget |
| SUV-MAS-002 | Payload | Reconcile proposed 500 kg payload study target with occupants, luggage, roof module, accessories, tyres, brakes and structure | A/T | Mass ledger and fully loaded vehicle validation; rating only after approval |
| SUV-HEV-001 | HEV architecture | Select Full HEV topology only after efficiency, packaging, safety, durability, service and cost trade studies | A | Approved architecture decision record; engine/motor/transmission remain TBD until evidence |
| SUV-HEV-002 | HEV performance | Validate gradeability, acceleration, engine restart, regenerative braking and driveability at defined loads/altitudes | A/T | Calibrated vehicle test results and approved operating envelope |
| SUV-HV-001 | HV protection | Protect against electric shock during normal operation, service, crash and post-crash conditions | A/T/R | Isolation, interlock, access protection and applicable R100/market evidence |
| SUV-HV-002 | REESS safety | Validate battery abuse, thermal, vibration, water, mechanical and crash-related safety | A/T/R | Cell/module/pack/vehicle reports and regulatory evidence |
| SUV-HV-003 | Thermal management | Validate battery, inverter, motor and cabin thermal limits in hot/cold/high-load use | A/T | Thermal maps, derating thresholds, fault response and durability results |
| SUV-FUE-001 | Fuel system | Validate fuel storage, lines, leakage, crash integrity, fire and evaporative emissions as applicable | A/T/R | Regulatory test reports and inspection records |
| SUV-EMC-001 | EMC | Validate emissions and immunity at component and vehicle level with all relevant operating modes | T/R | Test-lab reports and applicable approval |
| SUV-CYB-001 | Cybersecurity | Complete threat analysis, security concept, supplier controls and vulnerability response | A/I/R | Cybersecurity case and R155/market evidence where applicable |
| SUV-SWU-001 | Software updates | Control software identity, signed updates, rollback/recovery and update safety | T/D/R | Update/rollback test logs, release records and R156 evidence where applicable |
| SUV-FS-001 | Functional safety | Perform item definition, HARA, safety goals and safety lifecycle activities for safety-related E/E functions | A/T | Safety plan, HARA, safety case and independent assessment as required |
| SUV-ADAS-001 | Driver assistance | Define ODD and validate each fitted function, driver warnings, fallback and misuse cases | A/T | Function-specific scenario catalogue and market approval evidence |
| SUV-AI-001 | PUI89 AI | Keep AI advisory/read-only; no command path to steering, throttle, braking, propulsion or HV safety interlocks | I/A/T | Interface audit, architecture review and fault-injection evidence |
| SUV-AI-002 | AI uncertainty | Detect sensor obstruction, stale/conflicting inputs and out-of-distribution scenes; abstain and alert | T | Scenario-based test report, uncertainty thresholds TBD and event logs |
| SUV-ENV-001 | Climate | Define and validate subsystem-specific cold/hot operating, storage and survival limits | A/T | Environmental chamber and vehicle reports; programme climate envelope TBD |
| SUV-ENV-002 | Water ingress | Validate seals, drainage, connectors, intake and recovery after defined water exposure | A/T | Test depth/duration/speed configuration and post-test inspection; 700 mm remains research target only |
| SUV-ENV-003 | Dust/sand | Validate filtration, ingress, abrasion, cooling and service intervals in dust exposure | A/T | Dust test procedure, filter loading, component inspection and maintenance evidence |
| SUV-ENV-004 | Salt/corrosion | Validate coatings, fasteners, connectors and underbody for coastal/salt exposure | A/T | Corrosion test reports and post-test functional inspection |
| SUV-TER-001 | Mountain/high altitude | Validate grade climb/descent, cooling, braking fade, engine/HEV derating and restart at defined altitude/load | A/T | Route profile, altitude, mass, ambient, brake and powertrain data |
| SUV-TER-002 | Rocky/rough road | Validate suspension, tyres, wheels, underbody, mounts and recovery points | A/T | Defined obstacle/severity profile, fatigue/impact reports and inspections |
| SUV-TER-003 | Desert/firm sand | Validate traction, thermal performance, filtration and recovery on specified firm/loose sand | A/T | Surface classification, tyre pressures, load, speed and recovery test results |
| SUV-TER-004 | Snow/ice | If claimed, validate cold start, tyres, traction/stability, braking and visibility on defined low-friction surfaces | A/T | Winter test report; otherwise explicitly excluded from operating claims |
| SUV-TER-005 | Monsoon/mud | Validate wet braking, visibility, traction, drainage, sealing and mud accumulation limits | A/T | Controlled wet/mud test evidence and limitations |
| SUV-WAD-001 | Wading | Treat 700 mm as research objective only; prohibit entry when depth/current/bed/passability is unknown | A/T | Separate water-ingress, electrical, intake, cooling, stability, braking and post-immersion evidence; no rating before approval |
| SUV-CAB-001 | Living cabin | Ensure upper/lower sleeping layouts are parked-only and cannot deploy while driving | A/T | Interlock hazard analysis, fault injection, misuse tests and vehicle test |
| SUV-CAB-002 | Roof module | Validate module mass, centre of gravity, wind loads, attachment fatigue, leaks and emergency egress | A/T | Structural, wind, fatigue, water and egress reports |
| SUV-CAB-003 | Occupant protection | Preserve crash structure, belt/airbag geometry and safe egress in all cabin configurations | A/T/R | Configuration-specific structural and occupant-safety evidence |
| SUV-SRV-001 | Serviceability | Provide safe service access, diagnostic procedures, HV isolation steps and repair information | I/D | Workshop trials, service-time study and approved manuals |
| SUV-MFG-001 | Manufacturing quality | Establish qualified suppliers, process controls, traceability, first-article and end-of-line tests | I/A/T | Supplier audits, control plan, capability and first-article records |
| SUV-MFG-002 | Origin/licensing | Verify country of manufacture, upstream origin, commercial rights and lifecycle support for critical parts/software/data | I | Signed origin/licence evidence; reject prohibited or unverifiable sources |
| SUV-REL-001 | Release control | Block production and sale until all applicable safety/legal gates are closed | R/I | Signed release checklist, certificates, conformity-of-production and Founder approval |

## 4. Product-level design targets — not ratings

| Parameter | Current study direction | Release condition |
|---|---|---|
| Seating | Five seats | Package, restraint and occupant validation |
| Body | Five-door medium SUV | CAD, structural and market compliance |
| Powertrain | Petrol Full HEV; 2.0L evaluation baseline, 2.5L comparison only | Architecture and supplier approval; performance/durability validation |
| Drive | RWD-first; AWD/e-AWD study | Traction, thermal, durability, handling and cost validation |
| GVWR | 2,700 kg preliminary target | Mass budget, axle ratings, tyres, brakes and legal approval |
| Payload | 500 kg preliminary target | Verified loaded-vehicle ratings; no public claim before approval |
| Ground clearance | 220–250 mm study range | Loaded/unloaded CAD and physical measurement |
| Wading | 700 mm research objective only | Dedicated test and safety case; not a current capability claim |
| Climate | -40°C to +50°C target; extended challenge requires separate assessment | Subsystem and whole-vehicle environmental validation |
| Living cabin | Two-level sleeping concept while parked | Structural, occupant, fire, ventilation, egress and interlock validation |

## 5. Required DVP&R execution sequence

1. **Freeze classification and markets:** obtain written confirmation from homologation specialists.
2. **Freeze measurable requirements:** define numeric limits, test methods and acceptance criteria for each ID.
3. **Complete risk analysis:** system safety, DFMEA, cybersecurity, battery and living-cabin hazards.
4. **Complete design analysis:** mass/axle budget, structural CAE, thermal, electrical, braking and packaging.
5. **Qualify components:** origin, licence, ratings, supplier quality and component tests.
6. **Build controlled prototype:** approved CAD/BOM/configuration, inspection and build record.
7. **Execute DVP&R:** test by requirement ID; preserve raw data, failures and retests.
8. **Homologate per market:** submit exact vehicle variant and configuration.
9. **Validate production:** factory/site qualification, first article, process capability and end-of-line.
10. **Authorize release:** only after legal approvals, safety evidence, service readiness and Founder approval.

## 6. Current maturity declaration

- **DOCUMENTED:** global regulatory plan and this DVP&R planning matrix.
- **SPECIFIED:** product intent, candidate verification methods and release sequence.
- **NOT YET VERIFIED:** final vehicle classification, numeric acceptance criteria, selected production architecture, CAD, prototype, component qualification, crash/brake/EMC/HV/terrain tests, homologation and manufacturing readiness.
- **NOT AUTHORIZED:** procurement, physical build, public-road test, certification claims, production or sale.

**Release rule:** no safety-critical requirement may be waived by AI, schedule pressure or commercial preference. Any change affecting mass, structure, tyres, brakes, powertrain, battery, roof module, software or supplier origin requires impact analysis and regression verification.


## 8. HEV Battery Flood, Repairability & Mobility Continuity Addendum

This addendum maps the detailed requirement baseline in [PUI89 HEV Battery Flood Protection, Repairability & Mobility Continuity Requirements v1.0](PUI89_HEV_BATTERY_FLOOD_REPAIRABILITY_MOBILITY_CONTINUITY_V1.0.md) into the vehicle-level DVP&R. These rows are planning requirements; none is a completed test.

| ID | System | Requirement / design intent | Method | Evidence / acceptance closure | Status |
|---|---|---|---|---|---|
| SUV-HVF-001 | HEV HV battery flood protection | Define protected zones, sealing, drainage, ageing, corrosion and post-exposure inspection for battery and HV interfaces | A/I/T | Approved architecture, environmental profile, component test results and post-test inspection | PROPOSED |
| SUV-HVF-002 | HV isolation and safety monitoring | Define safe-state, fault detection, isolation and restart-inhibit requirements for flood-related HV hazards | A/T/R | Hazard analysis, fault matrix, qualified bench/HIL evidence and applicable regulatory review | PROPOSED |
| SUV-HVF-003 | Water ingress detection | Detect water/moisture and sensor faults; distinguish confirmed, suspected, stale, missing and unknown states | A/T | Sensor coverage, calibration, false/missed detection, latency and fault-injection report | PROPOSED |
| SUV-HVF-004 | Battery diagnostics | Provide authorised read-only battery diagnostics with provenance, quality flags and clear separation of measured/estimated data | I/A/T | Signal dictionary, interface authorisation, reference comparison and data-quality report | PROPOSED |
| SUV-HVF-005 | Parts availability and repairability | Define safe serviceable boundaries, traceable parts, qualified second sources and critical-parts risk controls | A/I/D | Approved service strategy, origin dossier, supplier qualification, parts-risk register and repair task study | PROPOSED |
| SUV-HVF-006 | Emergency mobility continuity | Define recovery, case ownership, repair-state communication, parts escalation and alternative mobility policy options | I/D | Tabletop exercise, case records, escalation evidence and approved customer policy | PROPOSED |

**Software prototype boundary:** the deterministic Python assessment engine and static dashboard are synthetic research tools only. They do not connect to a vehicle, replace the battery-management system, operate HV isolation or establish physical safety. Software unit tests cannot close the physical environmental, electrical, repairability or regulatory verification rows.

**Current evidence state:** requirement and software artefacts are committed on the feature branch. Test execution, test results, bench validation, supplier qualification and physical vehicle validation remain NOT YET VERIFIED.
