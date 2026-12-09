# PUI89 AI Global SUV — Global Regulatory, Standards & Validation Plan v1.0

**Status:** SPECIFIED — compliance planning baseline; NOT a certification, test report, approved design or production release.
**Product scope:** five-seat, five-door medium SUV concept; petrol-primary Full HEV under study; RWD-first with AWD/e-AWD evaluation; transformable living-cabin concept for parked use only.
**Supply-chain constraint:** commercial-use rights and traceable origin required; no China-origin or China-controlled technology, components, data, software or suppliers under the current PUI89 policy.

## 1. Purpose and governing rule

Establish a market-by-market compliance and validation process before architecture freeze, prototype build, public-road testing or sale. The exact vehicle category, mass class, powertrain topology, markets, model year and applicable legal instruments must be confirmed with competent homologation specialists and authorities. A standard appearing in this plan is a candidate to assess, not a declaration that it applies or has been satisfied.

**No compliance claim without objective evidence.** Never display a certification mark, rating, approval number or “compliant” statement until the exact configuration has completed the legally required assessment and the evidence is approved.

## 2. Regulatory workstreams to assess

| Workstream | Candidate regulatory/standard references | Required project evidence |
|---|---|---|
| Vehicle type approval | UNECE 1958 Agreement regulations where adopted; destination-country vehicle construction/use rules | Classification, applicability matrix, approval route, technical file, certificates and authority decisions |
| Occupant/crash safety | Applicable UNECE crash, restraint, seat, belt, anchorage, head restraint and child-restraint requirements; US FMVSS where sold | Restraint package, structural CAE correlation, sled/full-vehicle tests as required, occupant protection evidence |
| Braking | UNECE R13-H or applicable destination equivalent; ABS/ESC requirements according to classification and market | Service/secondary/parking brake performance, fade, wet tests, ABS/ESC verification and loaded-vehicle tests |
| Steering/handling | Applicable steering, tyre, stability and control requirements | Steering integrity, handling, high-speed stability, split-friction, load and failure-mode tests |
| Lighting/visibility | Applicable lighting installation, signalling, glazing, mirrors/camera-monitor and driver field-of-view rules | Photometry, aim, visibility, glare, tell-tales and variant-specific verification |
| HEV/high voltage | Applicable electrical safety requirements including UNECE R100 where applicable to the vehicle's electrified powertrain; destination equivalents | Isolation, protection against electric shock, REESS safety, thermal propagation/fire risk, crash/post-crash electrical safety |
| EMC/radio | UNECE R10 or destination EMC rules; radio equipment rules for fitted transmitters | Vehicle/component emissions and immunity, coexistence, antenna and software configuration records |
| Cybersecurity/software updates | UNECE R155/R156 where adopted and applicable; ISO/SAE 21434 and ISO 24089 as engineering references | Cybersecurity management, threat analysis, supplier evidence, update governance, rollback/recovery and software configuration traceability |
| Functional safety | ISO 26262 as an engineering lifecycle reference where applicable; legal requirements remain market-specific | Item definition, HARA, safety goals, safety case, verification/validation and independent assessment as needed |
| ADAS/AI functions | Applicable rules for each installed function (for example, AEBS, lane functions, driver monitoring or event data recording only if fitted) | Function-specific ODD, driver information, fallback, misuse, sensor fault and scenario-based evidence |
| Fuel/thermal/fire | Applicable fuel-system, fire-risk, exhaust/emissions, evaporative-emissions and OBD requirements | Fuel integrity, hot-surface/fire assessment, emissions/OBD tests and high-temperature durability |
| Environment/durability | ISO 16750 and ISO 20653 as engineering references; market-specific noise, emissions and environmental laws | Temperature, vibration, shock, dust, water, corrosion, salt, humidity and lifecycle test reports |
| Production quality | IATF 16949 / ISO 9001 as quality-management system references, where selected by PUI89/manufacturing partners | Supplier qualification, APQP/PPAP where adopted, control plan, FMEA, traceability, audit and end-of-line records |

**Important:** UNECE regulation numbers and ISO references above are candidate workstreams. Applicability, series of amendments, transitional provisions, exemptions and exact test procedures must be confirmed for the SUV's final classification and each sales jurisdiction. ISO/IATF management or engineering standards do not themselves grant vehicle road approval.

## 3. Market approval matrix — open until market selection

| Market | Required investigation | Release evidence |
|---|---|---|
| Thailand | Department of Land Transport vehicle type/registration requirements; applicable TISI/ministerial requirements; emissions, noise, safety, labels and import/manufacture obligations | Written applicability register and required approvals from competent Thai authorities/labs |
| EU / EEA | EU whole-vehicle type approval framework and applicable UNECE/EU acts; emissions, safety, cybersecurity/software update and market surveillance | EU type-approval route, technical service reports, certificates and conformity of production |
| United Kingdom | UK vehicle approval route and applicable GB/NI rules | Correct approval route and market-specific certificates |
| United States | NHTSA self-certification against applicable FMVSS; EPA/CARB emissions requirements where applicable; labeling, recalls and reporting | Compliance test evidence, manufacturer certification basis, emissions certificates and required filings |
| Japan | MLIT type designation/notification, safety, emissions, noise, recycling and domestic requirements | Required Japanese approvals and conformity evidence |
| Other ASEAN markets | Country-specific vehicle category, import/manufacture, safety, emissions, noise and registration requirements; do not assume one approval automatically covers all markets | Separate country-by-country approval register |

No market is considered approved merely because another market has approved the vehicle. Confirm recognition arrangements and exact model/variant scope in writing.

## 4. Vehicle-specific safety engineering

### 4.1 Body, occupants and transformable living cabin
- Preserve the occupant safety cell, pillars, roof rails, side-impact load paths, seat-belt anchorages, airbags and child-restraint anchorages.
- Upper and lower sleeping configurations are for **stationary use only**. Interlocks must prevent deployment while driving; no occupant may ride on a sleeping platform.
- Any roof opening, pop-up module or structural change requires body-in-white analysis, rollover/roof-strength review, crashworthiness assessment, ingress/egress and emergency-egress analysis, water-leak, wind-load, fatigue and corrosion verification.
- Reconcile the proposed 2,700 kg GVWR / 500 kg payload study targets with actual curb mass, axle loads, occupants, luggage, roof module, tyres, brakes and structural margins before publishing ratings.

### 4.2 Full HEV and high-voltage safety
- Complete topology and voltage-class selection only after architecture, packaging and market requirements review.
- Verify isolation monitoring, service disconnect, interlocks, cable protection, crash shut-down, post-crash access, thermal management, battery abuse response and emergency-responder information.
- Validate engine, motor, inverter, battery and cooling performance over altitude, temperature, towing/load (if ever specified), grade and repeated high-demand operation.
- AI remains advisory/read-only; it cannot command steering, throttle, braking, propulsion, high-voltage switching or safety interlocks.

### 4.3 All-terrain / all-weather claims
- Define separate verified operating envelopes for highway, mountain/high altitude, rocky track, desert/firm sand, snow/ice, monsoon/mud, tropical heat, dust and coastal salt.
- 700 mm wading remains a research objective only, not a safe or certified rating. Unknown water depth/current/roadbed/passability = **UNKNOWN — DO NOT ENTER**.
- Test tyres, underbody, cooling, intake, braking, traction, stability, recovery points, corrosion and thermal limits in the exact loaded configuration.
- Do not claim “go anywhere”; publish only the surfaces, gradients, temperatures, loads, speeds and limitations actually tested.

## 5. Verification and validation gates

| Gate | Minimum evidence to exit |
|---|---|
| V0 — Classification & markets | Vehicle category, intended markets, variant strategy and legal applicability register approved |
| V1 — Requirements & hazards | Traceable requirements, ODD, HARA, DFMEA/PFMEA plan, safety goals and acceptance criteria |
| V2 — Architecture | Mass/axle budget, structural concept, HEV/HV architecture, restraint/ADAS/AI boundaries and supplier-origin/licence checks |
| V3 — Detailed design | Released CAD/drawings, calculations, interfaces, DVP&R, software/hardware configuration baseline |
| V4 — Component & subsystem | Bench, environmental, electrical, EMC, battery, brake, steering, sensor and software tests with raw data |
| V5 — Prototype vehicle | Build conformity, inspection, calibration, closed-course and controlled durability test reports |
| V6 — Vehicle validation | Crash/occupant, braking, handling, climate, corrosion, all-terrain and long-duration evidence; failures closed and regression completed |
| V7 — Homologation | Required technical-service/laboratory reports, authority approvals, labels, manuals and market technical file |
| V8 — Production readiness | Qualified suppliers/factory, process capability, control plan, end-of-line tests, traceability, service/recall readiness and conformity of production |
| V9 — Market release | Signed release authority, approved configuration, valid approvals and post-market monitoring process |

Each requirement must map to an owner, verification method (inspection/analysis/test/demonstration), test configuration, instrument calibration, acceptance threshold, raw evidence, result, anomaly and closure. Preserve failures and retests; do not report only successful runs.

## 6. Minimum test families

1. Structural: static stiffness, fatigue, torsion, roof strength/rollover, attachment integrity and crashworthiness.
2. Occupant: restraints, airbags, seats, belts, head restraints, child restraints, ingress/egress and emergency egress.
3. Chassis: braking loaded/unloaded, fade, wet braking, ABS/ESC, steering, tyres, handling and stability.
4. HEV/HV: electrical shock protection, isolation, battery abuse/thermal, crash response, EMC and thermal endurance.
5. Environment: cold/hot soak, thermal cycling, humidity, dust, water ingress, salt/corrosion, vibration and shock.
6. Global terrain: grades, descents, repeated braking, rocky surfaces, firm sand, snow/ice (if claimed), mud, altitude and recovery.
7. Software/AI: scenario coverage, sensor obstruction/fault, uncertainty/abstention, cybersecurity, update/rollback, logging and fail-safe behaviour.
8. Living cabin: parked-only interlocks, roof deployment cycles, wind loads, water leaks, occupant loads, ventilation, egress, fire safety and post-deployment stability.
9. Manufacturing: incoming inspection, critical process control, torque traceability, end-of-line tests, software identity, audit and first-article conformity.

## 7. Required controlled records
- Regulatory applicability matrix by market, model, variant and model year.
- Requirements traceability matrix and DVP&R.
- System safety plan, HARA, DFMEA/PFMEA, cybersecurity case and safety case.
- Approved CAD/drawings, BOM, material/process specifications and supplier origin/licence records.
- Component certificates, calibration records, test plans, raw data, reports, nonconformance and corrective actions.
- Software bill of materials, model/data provenance, version hashes, update and rollback records.
- Homologation technical file, labels, owner/repair manuals, conformity-of-production and release approvals.

## 8. Release decision and current status

**Current status: DOCUMENTED / SPECIFIED only.**
- No production-intent vehicle prototype or selected production platform.
- No crash, brake, EMC, battery, road, terrain, climate, corrosion or durability test results established by this document.
- No homologation, type approval, emissions certificate, safety rating or manufacturing release.
- All performance, payload, GVWR, wading, range, emissions and operating-climate values remain targets/open until supported by approved engineering evidence.

**Stop-ship rule:** Any unresolved safety-critical failure, missing legal approval, untraceable safety-related component/software, or unclosed nonconformance blocks market release.

## 9. Approval ownership
PUI89 Founder approval is required for product direction, budget, market entry and release. Qualified automotive engineering, accredited test laboratories, homologation specialists and competent authorities must determine technical compliance and legal approval. Documentation work does not substitute for those independent assessments.
