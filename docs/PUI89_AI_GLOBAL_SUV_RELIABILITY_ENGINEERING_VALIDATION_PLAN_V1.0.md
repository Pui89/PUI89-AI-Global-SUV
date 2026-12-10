# PUI89 AI Global SUV — Reliability Engineering & Validation Plan v1.0

**Status:** PROPOSED ENGINEERING REQUIREMENTS — NOT YET VERIFIED  
**Powertrain direction:** RWD-first Full HEV; preliminary 2.0L petrol research target, not a selected engine or production specification.

## 1. Purpose and evidence boundary

Establish a measurable, evidence-led reliability programme from concept architecture through component, subsystem, vehicle and field validation. Reliability is a product requirement, not a brand-ranking exercise.

Consumer Reports' US-market new-car reliability survey is contextual market evidence only. Brand scores and reported issue rates must not become PUI89 engineering targets or claims about Thailand or other markets. Record report edition, market, sample scope, methodology, model year, trim and powertrain before any benchmark comparison. A third-party survey does not certify a PUI89 design.

## 2. Architecture decision rules

1. Retain Full HEV as the preferred architecture for evaluation; do not change to PHEV on the basis of market trend or a single reliability survey.
2. Compare RWD-compatible full-hybrid topologies on system efficiency, thermal margins, durability, packaging, mass, serviceability, safety, supplier provenance, cost and regional support.
3. Keep 2.5L HEV, alternative motor/transmission arrangements and FWD/e-AWD as comparison cases only until a documented decision gate.
4. Do not select an engine, motor, transmission, battery chemistry/capacity, platform or supplier without a traceable trade study and Founder approval.
5. Avoid unnecessary component and software complexity; lower part count alone is not proof of higher reliability.
6. Maintain the non-China origin/control requirement for models, cloud, hardware and critical technology. Verify component origin at exact part/manufacturing level; distributor location is not proof of origin.

## 3. Reliability domains and evidence

| Domain | Engineering focus | Minimum evidence before release |
|---|---|---|
| ICE and fuel | Starts, lubrication, fuel delivery, vibration, emissions durability | Duty cycle, supplier data, endurance and fault-test reports |
| E-motor/inverter | Thermal cycling, insulation, vibration, ingress, electrical faults | Component qualification, limits, fault-injection results |
| HV battery | Capacity/power fade, temperature, isolation, aging | Chemistry-specific safety case, aging data, BMS fault tests, isolation procedure |
| 12V system | Brownouts, sleep current, restart behaviour | Load profile, voltage-drop/brownout and recovery tests |
| Transmission/driveline | Torque cycling, lubrication, shift quality, seals, bearings | Duty-cycle endurance, thermal/NVH reports, service procedure |
| Cooling/HVAC | Engine, inverter, motor and battery thermal control | Heat-rejection model, hot-soak and degraded-cooling tests |
| Wiring/ECU | Corrosion, fretting, EMC, connector retention, software reset | Harness/environmental tests, EMC evidence, diagnostic/recovery tests |
| Sensors | Calibration drift, occlusion, contamination, disagreement, stale data | Sensor-health, calibration, fault-injection and safe-degradation evidence |
| Body/chassis/water ingress | Corrosion, fatigue, sealing, vibration, road exposure | Material/coating evidence, ingress, fatigue and inspection reports |
| Service/parts | Diagnostic clarity, access, repair time, replaceability, parts support | Service studies, manuals, verified parts provenance and support plan |

No numeric life, failure-rate, warranty, wading or environmental capability is claimed until test conditions, sample sizes, acceptance limits and results are approved and recorded.

## 4. Validation ladder

- **V0 Requirements:** Define customer use cases, operating envelope, duty cycles, mission profiles, severity classes, acceptance criteria and traceability IDs.
- **V1 Analysis:** FMEA/FMECA, fault-tree analysis where appropriate, interface analysis, thermal/electrical budgets, maintainability and supplier-risk review.
- **V2 Component:** Supplier qualification and bench testing for environmental, electrical, mechanical, thermal, corrosion, vibration and aging.
- **V3 Subsystem:** Integrated powertrain, HV/LV, cooling, control, diagnostics and degraded-mode tests with controlled fault injection.
- **V4 Vehicle:** Prototype-level durability, climatic, road-load, NVH, braking/handling, ingress, EMC and serviceability validation on a defined test fleet.
- **V5 Field:** Controlled pilot fleet, operator/technician feedback, issue coding, root-cause closure and configuration tracking.
- **V6 Release:** Review open safety/reliability risks, compliance, manufacturing process capability, service readiness and Founder release approval.

Each gate requires a signed test plan, calibrated-equipment status, configuration/part/software versions, raw-data location and hash, conditions, pass/fail criteria, anomalies, corrective actions and reviewer sign-off. Simulation supports prioritisation but does not replace physical validation.

## 5. Fault detection and diagnostic requirements

- Define diagnostic coverage and severity for ICE, HV battery, inverter, e-motor, transmission, cooling, 12V, sensors and communication networks.
- Preserve signal provenance, timestamp, units, calibration, operating context, uncertainty, missingness and diagnostic software/model version.
- Detect sensor faults, implausible values, drift, intermittent faults, communication loss, thermal excursions and repeated diagnostic events.
- Distinguish confirmed fault, suspected anomaly, unknown condition and normal observation. Never present a prediction as a confirmed diagnosis.
- Provide clear driver warnings and technician evidence summaries; no unsupported remaining-useful-life or failure-date promises.
- AI functions remain read-only and advisory. No steering, throttle, braking, propulsion, HV isolation or actuator command path is permitted.
- Missing, stale, conflicting or out-of-distribution evidence must result in UNKNOWN/ABSTAIN or a conservative warning, not a safe-state assertion.

## 6. Metrics to define before testing

Select metric definitions and thresholds per component and mission profile before test execution. Candidate metrics:
- Failure rate by operating hour, distance, start cycle or energy throughput, with exposure denominator.
- MTBF/MTTF only where assumptions and censoring are handled transparently.
- Survival/reliability curves with confidence intervals and sample size.
- Diagnostic precision, recall, false-alarm rate, missed-fault rate, detection latency and calibration.
- Battery capacity/power retention under specified temperature and cycling conditions.
- Thermal margin, derating frequency and recovery behaviour.
- Repair time, first-time-fix rate, diagnostic time and parts availability.
- Field issue rate by severity, configuration, region, climate and usage.

Do not compare unlike duty cycles, vehicle generations, markets or issue definitions. Report denominators, uncertainty and missing data.

## 7. Full HEV trade-study criteria

Compare candidate Full HEV architectures using a weighted decision record with weights approved before scoring: system efficiency across urban/highway and hot-climate duty cycles; durability and thermal margin of engine, motor, inverter, battery and transmission; RWD packaging and potential AWD extension; HV/LV safety and service access; mass, cost, manufacturing complexity and regional service support; supplier origin/control, commercial rights, security and long-term support; failure containment, degraded operation, diagnostics and repairability.

A survey result or single brand ranking cannot determine architecture selection.

## 8. Required registers

1. Vehicle Reliability Requirements Register (ID, rationale, owner, acceptance criteria, verification method).
2. FMEA/FMECA and safety-risk register.
3. Component and supplier provenance/qualification register.
4. Test plan and results register (including raw evidence hashes).
5. Diagnostic fault catalogue and fault-injection matrix.
6. Field issue, root-cause and corrective-action register.
7. Powertrain topology and reliability decision log.

## 9. Maturity labels and current status

Use **PROPOSED**, **IMPLEMENTED**, **TESTED**, **VALIDATED** and **NOT YET VERIFIED** precisely. Current status: reliability framework PROPOSED; no physical SUV, selected platform/powertrain supplier, vehicle-level reliability test, field data, predictive-maintenance model training or validation is established.

## 10. Governance

This document authorises documentation and test planning only. It does not authorise paid compute, cloud GPU, purchases, external contact, unapproved GitHub Actions, dataset/model downloads, installations, real-data training, hardware integration, road testing, merge or deployment. Data/model/code use must meet commercial-use rights and exact provenance requirements. No China-origin/China-controlled models, cloud, hardware or critical technology may enter the PUI89 technology supply chain.

## 11. Reference use

For any future Consumer Reports benchmark, record the exact report edition, publication date, market, sample scope, methodology and original source URL. Re-check numeric claims before publication. Do not infer global or Thai-market reliability from US-market brand rankings.
