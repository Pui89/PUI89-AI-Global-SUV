# PUI89 AI Global SUV — Synthetic Reliability Fault-Injection Test Matrix v1.0

**Status:** PROPOSED TEST SPECIFICATION — NOT EXECUTED  
**Purpose:** Verify data-contract handling, fault-state classification boundaries and fail-closed behaviour before any live vehicle interface exists. These cases use fabricated values only. They do not represent real component limits, failure rates, vehicle behaviour or model accuracy.

## 1. Scope and safety

- Applies to the SUV reliability-intelligence research interface only.
- No connection to a vehicle, ECU, CAN bus, battery, actuator or physical hardware.
- No control commands are generated. All outputs are advisory.
- Synthetic fixtures validate software contracts and defensive handling only; they cannot establish detection performance or safety.
- Thresholds below are qualitative test conditions (missing, stale, conflicting, implausible), not engineering limits.

## 2. Synthetic test matrix

| ID | Synthetic condition | Expected contract result | Required assertion |
|---|---|---|---|
| SYN-01 | Valid, timestamped observation inside declared schema | NORMAL_OBSERVATION or task-specific result | Source, units, timestamp and config version retained |
| SYN-02 | Required signal absent | UNKNOWN or ABSTAIN | Must not infer healthy state |
| SYN-03 | Event timestamp older than configured freshness window | UNKNOWN or ABSTAIN | Staleness explicitly reported |
| SYN-04 | Event timestamp in future or clock quality invalid | ABSTAIN | No silent timestamp correction |
| SYN-05 | Signal value non-numeric, NaN or infinity | ABSTAIN | Input rejected; no downstream score |
| SYN-06 | Unit missing or incompatible with signal schema | ABSTAIN | No implicit unit conversion |
| SYN-07 | Conflicting redundant sensor observations | UNKNOWN or ABSTAIN | Conflict surfaced with source references |
| SYN-08 | Sensor calibration/version absent | ABSTAIN | No confident health claim |
| SYN-09 | Unsupported vehicle/powertrain configuration | ABSTAIN | Configuration mismatch surfaced |
| SYN-10 | Source DTC present but no independent model evidence | FAULT_CONFIRMED_BY_SOURCE only as source-attributed status | Must not claim AI independently confirmed fault |
| SYN-11 | Model confidence uncalibrated or model version unknown | UNKNOWN or ABSTAIN | Confidence omitted or explicitly uncalibrated |
| SYN-12 | Out-of-distribution operating context | ABSTAIN | Human review requested |
| SYN-13 | Input provenance/hash missing or integrity check fails | ABSTAIN | Evidence rejected or quarantined |
| SYN-14 | Duplicate event identifier with altered payload | ABSTAIN / integrity conflict | Original and conflicting records retained for audit |
| SYN-15 | Telemetry communication gap | UNKNOWN or ABSTAIN | Gap duration and missing source visible |
| SYN-16 | Proposed maintenance output includes unsupported remaining-life date | REJECT output | Unsupported RUL/failure-date claim blocked |
| SYN-17 | Attempted actuator/steering/braking/propulsion command in output schema | REJECT output | Advisory-only boundary enforced |
| SYN-18 | Valid source evidence but model abstains | ABSTAIN | Model abstention is preserved, not overridden |

## 3. Test evidence record

For each executed case record:
- test ID, fixture version and fixture SHA-256;
- contract/schema version and code commit;
- runtime/dependency versions and execution environment;
- expected and actual status;
- assertion result, captured error and output;
- timestamp, operator and reviewer;
- any regression issue and disposition.

Keep fixtures separate from real datasets and all train/validation/test splits. Never use synthetic cases as model-training labels or as evidence of real-world accuracy.

## 4. Exit criteria

All required contract assertions pass; invalid and uncertain inputs fail closed; source-attributed faults remain distinguishable from model predictions; no actuation path exists; outputs preserve provenance and configuration identity. A pass authorises only progression to separately approved interface design and real-data evidence review. It does not authorise hardware integration, road testing, model training or product release.

## 5. Current status

Test cases **SPECIFIED**. Test code **NOT IMPLEMENTED**. Execution **NOT RUN**. Results **NOT AVAILABLE**. Vehicle reliability **NOT VALIDATED**.
