# PUI89 HEV Battery Flood Protection, Repairability & Mobility Continuity Requirements v1.0

**Document ID:** PUI89-SUV-REQ-HV-FLOOD-001  
**Status:** DOCUMENTED / PROPOSED REQUIREMENTS — NOT IMPLEMENTED, NOT TESTED, NOT VEHICLE-VALIDATED  
**Applies to:** PUI89 AI Global SUV, petrol-primary Full HEV (RWD-first research direction); future variants require configuration-specific review.  
**Resource policy:** Free-first research and documentation. No paid API, cloud, hosted GPU or procurement is assumed.  
**Safety boundary:** Engineering requirements baseline only; not a repair manual, HV service instruction, wading approval or certification.

## 1. Purpose

Prevent flood-related damage where reasonably practicable, detect water ingress and electrical hazards early, support safe isolation and qualified diagnosis, reduce avoidable repair delays, and preserve practical mobility options when the vehicle is unavailable.

This scope explicitly applies to a Full Hybrid (HEV), not only BEVs. A HEV contains a high-voltage traction system even though it is not plug-in and does not require external charging. The traction battery and 12 V auxiliary battery are distinct systems.

## 2. System boundaries

- **HV traction system:** traction battery, battery enclosure, service disconnect where specified, HV cables/connectors, inverter/converter, electric machine(s), and associated monitoring/protection.
- **LV system:** 12 V battery, low-voltage distribution, controllers and auxiliary loads. LV presence does not prove the HV system is safe.
- **Water ingress:** water/moisture entering a protected enclosure, connector, cable interface, sensor cavity or protected zone beyond its defined environmental limit.
- **Flood exposure:** standing or moving water, spray, pressure, contaminated water, post-flood moisture, salt and mud. These are distinct test conditions.
- **Mobility continuity:** safe support such as recovery, alternative transport, repair-status communication and parts escalation; it does not mean the damaged vehicle can continue operating.

## 3. Requirements

### 3.1 Hybrid Battery Flood Protection (HVF-01)

1. Define protected zones and exposure assumptions for the HV battery, HV connectors, cable routes, inverter/converter, junctions and relevant electronics.
2. Specify enclosure/connector sealing, corrosion resistance, drainage and pressure equalisation only after architecture, materials and environmental loads are defined.
3. Avoid water traps and provide inspectable interfaces; service access must not require unsafe exposure to live HV parts.
4. Analyse impact, abrasion, road debris, thermal cycling, ageing, seal degradation, chemical contamination and post-flood corrosion—not only short-duration immersion.
5. The discussed 700 mm wading objective remains an unvalidated vehicle-level research target and is not an HV component rating or safe-crossing claim.
6. No “waterproof”, “flood-proof” or “safe to drive after flood” claim without configuration-specific test evidence and applicable approval.

### 3.2 Battery Isolation & Safety Monitoring (HVF-02)

1. Define a vehicle-level hazard analysis and safe-state strategy for suspected water ingress, insulation degradation, short circuit, abnormal temperature, crash damage and loss of monitoring.
2. Use the selected battery-management and vehicle safety architecture to detect/report relevant faults, including insulation-monitoring faults where applicable, sensor plausibility failures, abnormal voltage/temperature behaviour and communication loss.
3. Specify isolation behaviour, interlocks, discharge strategy, warnings and restart inhibition through qualified HV engineering. Do not invent thresholds or assume all HEVs use the same topology.
4. A suspected flood/HV fault must produce a clear warning and conservative no-drive/recovery recommendation under the approved safety case. Do not repeatedly power-cycle or automatically restart.
5. HV isolation, measurement, disconnection, opening, repair and recommissioning are restricted to trained and authorised technicians using approved procedures, PPE and verified equipment.
6. PUI89 AI is read-only and advisory. It must never command HV contactors, service disconnects, propulsion, steering, throttle or braking.

### 3.3 Water Ingress Detection (HVF-03)

1. Evaluate candidate detection methods by protected zone: moisture/water sensors, humidity/temperature trends, insulation-monitoring signals, connector diagnostics and visual inspection points.
2. Record sensor identity, location, calibration, timestamp, status, uncertainty, diagnostic coverage and failure modes.
3. Distinguish confirmed water detection, suspected moisture, sensor fault, stale data and unknown state. Missing data must never be displayed as “dry” or “safe”.
4. Provide local warnings without mandatory cloud/mobile connectivity where the vehicle architecture permits.
5. Evaluate false alarms, missed detection, latency, contamination, condensation, sensor ageing and disconnected/shorted sensor cases.
6. AI may correlate evidence and explain risk; it must not override hardware safety monitoring or declare a flood-exposed vehicle safe.

### 3.4 Battery Health Diagnostics (HVF-04)

1. Define an authorised, read-only diagnostic interface for available battery state/health indicators, cell/block voltage spread where exposed, temperature distribution, insulation status, fault codes, event history and BMS communication status.
2. Display only signals actually exposed by the selected architecture. Mark unavailable fields NOT AVAILABLE; do not infer or fabricate cell-level data.
3. Separate measured values, calculated estimates, model predictions and technician-confirmed findings.
4. Preserve pre-event/post-event diagnostic snapshots where lawful and technically available; record source, software version, timestamp, units and quality flags.
5. Use trend analysis only with validated baselines and uncertainty. Do not provide an SOH percentage or remaining-life claim without a defined validated method.
6. Require qualified technician diagnosis before declaring a flooded or suspected-damaged HV battery serviceable.

### 3.5 Parts Availability & Repairability (HVF-05)

1. Design serviceable subassemblies and replaceable non-HV peripherals where safe and justified; evaluate independent inspection/replacement of seals, connectors, harness segments, sensors, brackets and cooling components.
2. Do not require complete battery-pack replacement when safe, approved component-level repair is technically and legally permissible. Conversely, do not require module repair where pack replacement is the only approved safe route.
3. Publish controlled parts identification, revision, configuration applicability, supersession, origin, supplier, service instructions and post-repair calibration/relearn requirements.
4. Maintain a critical-parts risk register for HV battery assemblies, BMS-related components, connectors, seals, harnesses, sensors, inverter/cooling components and other long-lead items.
5. Evaluate qualified regional stock and second-source options across Thailand/ASEAN, Japan, South Korea, Europe and the United States. No supplier, source, stock level or lead time is currently approved or guaranteed.
6. Preserve PUI89's zero-China supply-chain and technology-dependence policy. Verify manufacturing origin, upstream ownership/control, sub-tier origin, software/firmware dependencies and support; distributor location alone is insufficient.
7. Alternative parts are not interchangeable until fit, electrical ratings, thermal behaviour, software compatibility, cybersecurity, safety and durability are independently verified.
8. Define availability measures: order confirmation time, quoted lead time, actual fulfilment time, backorder age, repair completion time, first-time-fix rate and obsolete-part exposure. Numerical targets are TBD.
9. Provide an escalation path for unavailable critical parts, including status updates, engineering-approved repair alternatives and mobility-support options.

### 3.6 Emergency Mobility Continuity (HVF-06)

1. Define customer support for an immobilised vehicle: safe-scene guidance, drivetrain-approved recovery/towing instructions, case ownership, diagnostic status, parts status and next update time.
2. Evaluate loaner vehicle, rental, alternative transport, towing/recovery coordination and reimbursement policies as future service commitments. These are proposed requirements, not current PUI89 services or guarantees.
3. Provide clear repair states: awaiting inspection, diagnosis, awaiting approval, parts ordered, parts backordered, repair in progress, post-repair checks and ready for collection.
4. Separate confirmed facts from estimates. If delivery timing is unknown, state UNKNOWN and give the next review/update date rather than inventing a completion promise.
5. Preserve customer consent and privacy; collect only necessary vehicle, location, contact and repair data, with access/retention/deletion rules defined before implementation.
6. Do not return a vehicle to service solely because a warning clears or a battery powers on. Require documented inspection, repair, diagnostics and approved post-repair verification.

## 4. System architecture and data contract

Proposed flow: physical sensors/authorised vehicle diagnostics → signal-quality and provenance checks → deterministic safety rules/fault-state mapping → advisory display and event log → qualified technician workflow.

Minimum event record:
- pseudonymised vehicle/configuration identifier where practical; event ID/type
- source ECU/sensor/interface and signal name
- timestamp, units, raw/derived classification
- calibration and software/firmware version where available
- value, status, uncertainty and quality flags
- rule/version producing the warning
- technician confirmation and repair reference, if provided

AI output must be labelled estimate/advisory. Hardware safety functions and qualified technicians remain authoritative.

## 5. Verification and validation plan (DVP&R seed)

| ID | Verification activity | Method | Required evidence | Status |
|---|---|---|---|---|
| HVF-T01 | Enclosure and connector ingress | Component environmental tests selected for design | Configuration, exposure profile, leakage/insulation results, inspection | NOT TESTED |
| HVF-T02 | Ageing and corrosion | Thermal cycling, vibration, contamination and corrosion sequence | Before/after inspection, electrical and sealing results | NOT TESTED |
| HVF-T03 | Isolation fault response | Bench/HIL fault injection under qualified supervision | Fault matrix, safe-state response, timing and logs | NOT TESTED |
| HVF-T04 | Water-sensor diagnostics | Wet/dry, contamination, open/short, stale and disconnected cases | Confusion matrix, latency, fault coverage and uncertainty | NOT TESTED |
| HVF-T05 | Diagnostic integrity | Compare read-only signals with qualified reference instruments | Signal mapping, accuracy, unavailable-data handling | NOT TESTED |
| HVF-T06 | Repairability | Timed technician task study on representative assemblies | Tool/access steps, hazards, labour time, post-repair checks | NOT TESTED |
| HVF-T07 | Parts resilience | Supplier and regional availability exercise | Origin dossier, second-source qualification, lead-time evidence | NOT TESTED |
| HVF-T08 | Mobility continuity | Tabletop service disruption/backorder scenario | Customer communication, escalation and continuity outcome | NOT TESTED |
| HVF-T09 | Post-flood return-to-service | Controlled procedure review and representative validation | Signed inspection, diagnostic and release record | NOT TESTED |

Numeric thresholds, exposure levels, pass/fail limits and regulatory applicability remain TBD until architecture, markets, materials and qualified engineering ownership are established. Synthetic simulations can test logic/reporting but cannot prove physical sealing, electrical safety, corrosion resistance or real repair time.

## 6. Required evidence package

Each requirement needs a unique ID, rationale, hazard link, owner, applicable configuration/revision, verification method, measurable acceptance criteria, test setup, calibrated equipment, conditions, raw data/logs/photos, hashes where applicable, deviations, corrective actions, retests and independent review.

Maturity labels: PROPOSED → SPECIFIED → IMPLEMENTED → TESTED → VALIDATED. Never advance status without corresponding evidence. A document or software test is not physical vehicle validation.

## 7. Release gates and current status

- **Gate A — Requirements:** proposed baseline documented; detailed architecture, hazards, owners and numeric criteria remain open.
- **Gate B — Bench feasibility:** NOT STARTED / NOT VERIFIED.
- **Gate C — Vehicle integration:** NOT STARTED / NOT VERIFIED; no donor platform or production architecture selected.
- **Gate D — Environmental and HV safety validation:** NOT STARTED / NOT VERIFIED.
- **Gate E — Service/parts readiness:** NOT STARTED / NOT VERIFIED; no suppliers, stock commitments or repair network selected.
- **Gate F — Customer mobility support:** PROPOSED only; no service programme exists.

**Overall status: DOCUMENTED / PROPOSED.** Implementation, bench testing, vehicle integration, supplier qualification, physical flood testing and validation are NOT YET VERIFIED.

## 8. Explicit exclusions

- No promise of safe 700 mm water crossing or post-flood operation.
- No DIY HV battery inspection, opening, disconnection, repair or energisation instructions.
- No autonomous vehicle control or remote propulsion.
- No guarantee of parts availability, repair duration, loaner vehicle or compensation.
- No invented chemistry, voltage, capacity, sealing rating, sensor threshold, part number or supplier.
- AI prediction is not ground truth and cannot replace hardware protection or qualified inspection.

## 9. Next free-first actions

1. Map HVF-01…HVF-06 to the SUV Requirements Traceability & DVP&R register and existing fire/flood requirements.
2. Draft a technology-neutral HEV/HV block diagram and signal dictionary using TBD fields only.
3. Create a synthetic fault-injection matrix for water-sensor states, stale/missing data, diagnostic disagreement and warning transitions.
4. Create a parts-risk register template and service-backorder tabletop scenario.
5. Review with qualified automotive HV, functional-safety, environmental-test and service engineers before physical implementation.

Documentation and synthetic-logic stages can be done free-first. Physical validation requires suitable facilities, equipment and qualified personnel; it is not represented as free or completed.
