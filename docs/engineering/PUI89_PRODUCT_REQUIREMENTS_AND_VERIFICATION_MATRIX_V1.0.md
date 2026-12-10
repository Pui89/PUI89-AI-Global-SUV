# PUI89 AI Global SUV — Product Requirements & Engineering Verification Matrix v1.0

**Product ID:** SUV  
**Baseline date:** 10 December 2026  
**Maturity:** Preliminary requirements for a concept and software/architecture engineering track.  
**Product direction:** Medium-size five-door SUV concept, HEV-first, AI-assisted road and risk awareness.  
**Preliminary envelope:** 4,800–4,950 × 1,900–1,980 × 1,750–1,850 mm (L × W × H, mirrors excluded).

## 1. Purpose and status

This matrix converts the current product concept baseline into traceable requirements and verification plans. It does not claim that a physical product has been built, integrated, tested, field-validated or certified. Dimensions are preliminary targets. Any acceptance values not explicitly quantified here must be baselined through a controlled engineering decision before verification begins.

## 2. Requirements and verification

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| SUV-SYS-001 | Preliminary vehicle envelope | Concept package shall state L 4,800–4,950 mm, W 1,900–1,980 mm, H 1,750–1,850 mm with mirrors excluded and measurement convention recorded. | CAD/package dimensional audit; later prototype measurement. | Vehicle package, controlled drawing, measurement record. | Specified target; no physical vehicle verified. |
| SUV-HEV-001 | HEV-first architecture study | Powertrain trade study shall compare feasible full-hybrid architectures, packaging, thermal loads, serviceability, efficiency assumptions and regional compliance; no production topology is implied. | Requirements-based trade study and independent engineering review. | Trade-study matrix, assumptions, supplier-independent evidence and review minutes. | Proposed direction; architecture not selected/validated. |
| SUV-AI-001 | Advisory road and risk awareness | AI shall provide driver-facing risk information with evidence, uncertainty and time relevance; it shall not control steering, throttle, braking or propulsion. | Replay/closed-course perception evaluation and driver-HMI usability review; no public-road claims from simulation. | Scenario catalogue, metrics, HMI review, audit logs. | Specified boundary; no vehicle integration/performance verified. |
| SUV-SAFE-001 | Driver and vehicle safety authority | Driver retains control; vehicle's independent safety systems remain separate from AI. AI proposals cannot bypass OEM safety interlocks or issue actuator-level commands. | Architecture and interface audit, hazard analysis, fault injection and HIL before vehicle integration. | Safety concept, hazard analysis, interface audit, HIL evidence. | Specified principle; no vehicle safety validation. |
| SUV-ADAS-001 | Sensor and operating-domain definition | Candidate camera/radar/other sensing and operational design domain shall be defined with weather, lighting, road type, speed and occlusion limitations; unsupported conditions must be declared. | Sensor trade study and scenario-based perception evaluation across declared ODD boundaries. | Sensor rationale, ODD document, dataset provenance, evaluation report. | Proposed; sensor stack/ODD not finalized. |
| SUV-ERG-001 | Five-door, five-seat packaging study | Package study shall demonstrate five-door/five-seat target, occupant/package envelopes, ingress/egress and luggage/cargo trade-offs before design freeze. | Digital human/package review and later physical buck assessment. | Package CAD, occupant accommodation report, buck evaluation. | Concept target; packaging not validated. |
| SUV-VAL-001 | Vehicle-level validation and compliance | Crashworthiness, braking, steering, emissions, electrical safety, durability, water ingress/wading and regional homologation must be separately planned and independently evidenced. | Applicable standards-based test plan and accredited/qualified test evidence; not replaced by AI software tests. | Compliance matrix, laboratory reports, homologation records. | Not yet verified; no certification claimed. |

## 3. Common software and AI requirements

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| SUV-CORE-001 | Shared contract compatibility | Product adapter uses versioned Observation, WorldState, ActionProposal and FailureReport contracts; preserves timestamps, provenance, quality, uncertainty and missing/conflicting data. | Schema validation, contract tests and compatibility tests. | Adapter implementation, schema-validation output, compatibility report. | Specified by Shared AI Core; product adapter not yet verified. |
| SUV-CORE-002 | Advisory-only AI boundary | AI may observe, interpret and propose; no direct actuator command or bypass of independent product safety/human authority. | Static/interface audit, negative tests and safety review. | Interface map, negative-test output, hazard review. | Specified principle; product integration not established. |
| SUV-CORE-003 | Offline-first operation | Core status, safety-relevant state and local evidence handling operate without cloud; reconnection never automatically resumes hazardous activity. | Network isolation, reconnect and fault-injection tests. | Test logs, state-transition trace, recovery review. | Specified; product execution not yet verified. |
| SUV-CORE-004 | Abstention and degraded state | Insufficient, stale, invalid or conflicting evidence produces explicit unknown/abstain/degraded state rather than an unsupported confident output. | Negative, stale-data, sensor-loss and conflict tests. | Test fixtures, outputs, error analysis. | Specified; product execution not yet verified. |
| SUV-CORE-005 | Traceable evidence | Every material AI output links to source evidence, model/version, timestamp, quality, uncertainty and operator disposition where applicable. | End-to-end lineage and integrity tests. | Evidence bundle, hash/metadata audit, test report. | Specified; end-to-end product evidence not yet verified. |

## 4. Verification gates

- **V0 — Requirements review:** IDs, assumptions, interfaces, operating domain and measurable acceptance criteria reviewed and approved.
- **V1 — Software verification:** schema, unit, integration, negative, security/privacy and fault-injection tests executed; results retained.
- **V2 — Simulation:** scenario coverage, assumptions, model/version and repeatable results retained. Simulation is not physical validation.
- **V3 — Bench/prototype verification:** calibrated instruments, controlled setup, safety controls and repeatable test records.
- **V4 — Controlled field/closed-course validation:** approved protocol, representative conditions, risk controls, incidents/deviations and independent review.
- **V5 — Compliance/certification:** applicable standards and independent conformity evidence completed where required.

A gate is **not passed** until the required evidence is attached, reviewed and dispositioned. Do not mark a requirement PASS from a proposed design, a document, a generated image or an unexecuted test.

## 5. Change control and ownership

- Requirement IDs are stable; changes require revision history and rationale.
- Product-specific numerical acceptance limits must be approved before a test is considered pass/fail.
- A test record must identify requirement ID, build/commit, hardware and software versions, model/data provenance, setup, operator, date, raw result, deviations and reviewer.
- Safety-critical requirements require independent review; AI model metrics alone cannot establish system safety.
- This matrix is documentation and planning. It does not authorize procurement, hazardous actuation, public-road testing, physical deployment or certification.

## 6. Related baseline

Refer to the product's `PUI89_PRODUCT_CONCEPT_BASELINE_V1.1.md` and the Shared AI Core common contracts and portfolio registry. Keep concept targets, implemented artifacts, test results and validated performance separate.
