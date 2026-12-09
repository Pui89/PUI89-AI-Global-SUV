# PUI89 AI Global SUV — 60-Capability Intelligence Matrix v1.0

**Status:** Proposed capability architecture and implementation backlog.  
**Safety authority:** Driver-first, advisory-only. No steering, throttle, braking, gear, propulsion, ECU-write, vehicle-bus-write or actuator commands.  
**Architecture rule:** This expands the existing 24-module catalogue. It does not create 60 independent models or a second AI platform. Reuse PUI89 Shared AI Core contracts.

## 1. Counting and maturity rules

The 60 entries are capabilities to specify, implement and evaluate — not 60 trained models. One model or deterministic component may support multiple capabilities; each capability still requires its own requirements, evidence, tests, acceptance criteria and maturity status.

Status labels:
- **DOCUMENTED:** requirement/design written.
- **IMPLEMENTED:** code exists and is linked to a version/commit.
- **TESTED:** named tests ran and results are retained.
- **VALIDATED:** held-out or independent evidence supports the declared use and limits.
- **APPROVED:** authorised product decision after required gates.

Inclusion in this matrix does not mean trained, implemented, tested, validated or approved.

## 2. Capability matrix

### A. Vision and road-scene perception (10)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-001 | Road-user/object detection | Approved RGB/depth/radar; evidence-linked detections, no completeness guarantee | SUV-01, SUV-04 |
| SUV-AI-002 | Object classification | Detected/cropped objects; class and calibrated confidence, unknown allowed | SUV-01 |
| SUV-AI-003 | Multi-object tracking | Timestamped detections; track continuity and uncertainty, no identity recognition | SUV-01, SUV-12 |
| SUV-AI-004 | Drivable-area segmentation | Calibrated camera frames; candidate road/free-space regions, unobserved areas unknown | SUV-01 |
| SUV-AI-005 | Lane and road-edge perception | Forward camera; lane/edge observations with visibility and confidence | SUV-01 |
| SUV-AI-006 | Traffic-sign recognition | Forward camera; sign class and jurisdiction context, abstain if uncertain | SUV-01, SUV-23 |
| SUV-AI-007 | Traffic-signal recognition | Forward camera; observed signal state and uncertainty | SUV-01 |
| SUV-AI-008 | 3D scene understanding | Calibrated multi-view/depth; spatial representation with coordinate frame and uncertainty | SUV-01, SUV-12, SUV-13 |
| SUV-AI-009 | Depth estimation | Supported camera images; relative depth with error bounds, never sole proof of water depth | SUV-01, SUV-02 |
| SUV-AI-010 | Night/low-light perception | Low-light camera/thermal where approved; scene cues and degraded-visibility warning | SUV-01, SUV-03 |

### B. Terrain and off-road intelligence (8)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-011 | Terrain classification | Camera/depth; candidate paved, gravel, sand, mud or rock classes; unknown allowed | SUV-01 |
| SUV-AI-012 | Rough-road/pothole cues | Camera and validated motion context; road-condition cues, no suspension control | SUV-01, SUV-16 |
| SUV-AI-013 | Slope/grade estimation | Calibrated depth, IMU/GNSS; estimated grade with uncertainty | SUV-01, SUV-12 |
| SUV-AI-014 | Ground-condition assessment | Visual and approved sensor observations; evidence-based surface summary, no traction guarantee | SUV-01, SUV-12 |
| SUV-AI-015 | Obstacle awareness | Camera/depth/radar; obstacle locations and uncertainty, driver decides manoeuvre | SUV-01, SUV-04 |
| SUV-AI-016 | Wheel-slip/anomalous-motion cues | Validated wheel-speed/IMU where available; advisory only, missing signals stay unavailable | SUV-16, SUV-17 |
| SUV-AI-017 | Off-road exposure/risk assessment | Terrain, weather, route and vehicle evidence; conservative risk summary, no route-safety guarantee | SUV-02, SUV-03, SUV-09 |
| SUV-AI-018 | Terrain-aware route comparison | Licensed maps and observed terrain; candidate route context, driver chooses | SUV-09, SUV-23 |

### C. Flood and weather intelligence (7)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-019 | Floodwater detection | Camera; water-presence cue, reflections/shadows flagged | SUV-02 |
| SUV-AI-020 | Water-depth estimation research | Calibrated camera plus independently validated reference sensors; experimental estimate only | SUV-02 |
| SUV-AI-021 | Water-flow cue analysis | Video and approved external context; qualitative flow cues, no safe-crossing conclusion | SUV-02 |
| SUV-AI-022 | Road-submersion boundary detection | Camera, map and time-stamped observations; possible submerged boundary and uncertainty | SUV-02, SUV-09 |
| SUV-AI-023 | Heavy-rain scene assessment | Camera and approved rain/weather observations; observed rain/visibility context | SUV-03 |
| SUV-AI-024 | Fog/visibility estimation | Camera and validated visibility context; visibility band, uncertainty and sensor health | SUV-03 |
| SUV-AI-025 | Weather-related route risk | Licensed current weather/road feeds; route exposure advisory with freshness | SUV-03, SUV-09, SUV-23 |

### D. Driver and occupant awareness (5)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-026 | Driver attention cues | Optional in-cabin camera with privacy controls; limited attention cue, no identity inference | SUV-14 |
| SUV-AI-027 | Drowsiness cues | Optional in-cabin camera/approved signals; conservative rest prompt, no medical diagnosis | SUV-14, SUV-11 |
| SUV-AI-028 | Driving-pattern analysis | Validated minimised trip/vehicle signals; retrospective coaching, no punitive scoring | SUV-11, SUV-16 |
| SUV-AI-029 | Occupant/seatbelt status | Approved seat/seatbelt signals; status or unavailable, no face recognition | SUV-21 |
| SUV-AI-030 | Emergency-event recognition | Validated crash/event signals and user confirmation; escalation prompt, no detection guarantee | SUV-08, SUV-22 |

### E. Vehicle health and subsystem intelligence (10)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-031 | Engine-health anomaly analysis | Supported read-only diagnostics; evidence-linked advisory, no ECU write | SUV-16, SUV-17 |
| SUV-AI-032 | Transmission-health anomaly analysis | Supported read-only diagnostics; inspection advisory, no shift control | SUV-16, SUV-17 |
| SUV-AI-033 | Brake-system status analysis | Approved brake/ABS diagnostics; status advisory, never commands braking | SUV-16, SUV-17 |
| SUV-AI-034 | Tyre pressure/temperature intelligence | Validated TPMS; warnings with freshness and sensor state | SUV-15 |
| SUV-AI-035 | Battery state/degradation trends | Approved BMS read-only signals and service history; uncertainty summary, no BMS control | SUV-05, SUV-07 |
| SUV-AI-036 | Hybrid-system health analysis | Vehicle-approved read-only hybrid diagnostics; fault/status summary, no propulsion control | SUV-05, SUV-06, SUV-16 |
| SUV-AI-037 | Thermal anomaly analysis | Validated engine/inverter/motor/battery temperatures; qualified thresholds only | SUV-06 |
| SUV-AI-038 | Electrical-system anomaly analysis | Approved low-voltage/electrical diagnostics; inspection advisory, no isolation command | SUV-16, SUV-17 |
| SUV-AI-039 | Fault-code interpretation/triage | Validated DTC definitions, vehicle variant and service references; sourced explanation, no fault clearing | SUV-17 |
| SUV-AI-040 | Maintenance forecasting | Permissioned longitudinal service/diagnostic history; probabilistic prompt, no remaining-life guarantee | SUV-07 |

### F. Predictive and risk intelligence (5)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-041 | Temporal road-hazard risk prediction | Time-aligned detections, tracks and road context; calibrated event-risk advisory | SUV-04, SUV-12 |
| SUV-AI-042 | Near-miss pattern analysis | Privacy-reviewed event records; retrospective pattern summary, not collision prevention | SUV-04, SUV-10 |
| SUV-AI-043 | Sensor degradation/anomaly prediction | Sensor health, quality and diagnostic history; degradation warning/abstention trigger | SUV-12, SUV-17 |
| SUV-AI-044 | Fault-progression risk analysis | Validated fault history and engineering references; uncertain inspection priority | SUV-07, SUV-17 |
| SUV-AI-045 | Context-aware alert prioritisation | Active advisories, confidence, urgency and distraction constraints; bounded alert order/rate | SUV-11 |

### G. Navigation and global context (5)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-046 | Route-context understanding | Licensed map, route and jurisdiction metadata; sourced route summary | SUV-09, SUV-23 |
| SUV-AI-047 | Road-condition change awareness | Time-stamped observations and approved feeds; changed/uncertain road advisory | SUV-09, SUV-10 |
| SUV-AI-048 | Hazard-aware route alternatives | Route graph and verified hazard observations; candidate alternatives, no silent rerouting | SUV-09 |
| SUV-AI-049 | Offline navigation context | Locally cached licensed map/context; explicit offline/stale status | SUV-09, SUV-23 |
| SUV-AI-050 | Regional road-rule/sign context | Versioned official jurisdiction sources; dated contextual reminder, not legal advice | SUV-23 |

### H. Language, multimodal explanation and reasoning (5)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-051 | Vision-language scene description | Privacy-screened images and structured detections; evidence-grounded description | SUV-01, SUV-11 |
| SUV-AI-052 | Evidence-grounded Q&A | WorldState, evidence references and approved manuals; sourced answer or abstention | SUV-11, SUV-16 |
| SUV-AI-053 | Thai-English voice intent understanding | Driver-initiated speech and approved local models; non-control intents only | SUV-11 |
| SUV-AI-054 | Multimodal conflict explanation | Conflicting timestamped observations; explain disagreement, no forced consensus | SUV-12 |
| SUV-AI-055 | Advisory rationale generation | Structured risk result and evidence; concise explanation, no invented facts | SUV-11 |

### I. Energy and efficiency intelligence (3)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-056 | Fuel/energy-use analysis | Validated trip, fuel and energy records; retrospective insight, no economy guarantee | SUV-24 |
| SUV-AI-057 | Auxiliary-load energy awareness | Approved accessory/load and energy signals; advisory only, no power switching | SUV-24, SUV-16 |
| SUV-AI-058 | HEV trip-energy context modelling | Validated historical trip and hybrid energy observations; research estimate with uncertainty | SUV-24, SUV-05 |

### J. Cybersecurity and software integrity (2)

| ID | Capability | Inputs and intended output | Existing module |
|---|---|---|---|
| SUV-AI-059 | Vehicle-side security anomaly monitoring | Approved read-only security/integrity logs; alert and evidence record, no network-blocking command | SUV-19 |
| SUV-AI-060 | Software/model package integrity | Signed manifests, hashes, version and provenance; verification/rollback recommendation, no auto-install | SUV-20 |

## 3. Shared implementation contract

Every capability must preserve capability/module ID, schema/model/software version, input source, lawful-use basis, modality, timestamp, units, calibration, quality and provenance. Outputs must include confidence/calibration where applicable, uncertainty, evidence references, freshness and explicit UNKNOWN, CONFLICT, STALE or UNAVAILABLE states. Failures must create a traceable FailureReport.

Every proposal is advisory-only and must set execution_authorized to false. No actuator or vehicle-control route is permitted. VLM-generated text is not primary evidence; it may describe only supplied observations and must cite their evidence references. Missing, stale, conflicting or out-of-distribution evidence requires abstention or UNKNOWN.

## 4. Shared model strategy — avoid 60-model inflation

Use task-specific model families only where justified: visual encoders/detection/segmentation; tracking and temporal prediction; depth/spatial models with calibration; VLMs for evidence-grounded explanation; time-series/anomaly models for validated vehicle signals. Deterministic software remains responsible for schema validation, freshness, thresholds, safety gates and package integrity.

A shared model may serve multiple capabilities only when separate task-specific evaluation supports reuse. A model name is not approval to download, install or train it. Exact code, weights, dependencies, data licences, commercial ML rights and non-China origin/control must be screened.

## 5. Data and commercial-use gates

1. Record source owner, canonical URL, exact asset/file identifier, acquisition date and provenance.
2. Verify explicit commercial machine-learning/training rights; free-to-view or research access alone is insufficient.
3. Verify non-China origin/control under PUI89 sourcing rules; unknown origin/control is HOLD.
4. Review privacy, consent, faces, plates, location traces and retention.
5. Keep quarantine/intake separate from training-approved data; no training before rights and approval gates.
6. Preserve hashes, immutable manifests, split definitions and annotation/reviewer records.
7. Prevent leakage with route, geography, vehicle, time or capture-session separation as appropriate.

No Kaggle, paid API, paid cloud GPU, paid dataset or unapproved workflow is authorised by this document.

## 6. Safety and privacy requirements

- Human driver retains control and responsibility.
- No autonomous steering, throttle, braking, gear, propulsion or vehicle-bus write access.
- Unknown flood depth, current, submerged-road condition or passability means **UNKNOWN — DO NOT ENTER**. Visual estimation alone cannot certify safe wading.
- In-cabin sensing is optional, local-first, purpose-limited and privacy-reviewed. No face identification, emotion diagnosis or remote camera activation.
- Alerts must be concise and rate-limited. Sensor disagreement and blind zones remain visible; unobserved space is not clear space.
- Safety-critical thresholds/interfaces require qualified automotive engineering review and independent validation.

## 7. Implementation sequence and acceptance gates

| Gate | Scope | Minimum evidence | Status |
|---|---|---|---|
| G0 | Specify all 60 capabilities | Reviewed requirements, dependencies, hazards and acceptance criteria | DOCUMENTED by this matrix; review pending |
| G1 | Deterministic software baseline | Reproducible contract/unit tests, malformed/stale/conflict handling, pinned dependencies | Existing baseline described elsewhere; re-run required |
| G2 | Data readiness | Exact-file provenance, commercial rights, origin, privacy review and leakage-safe splits | NOT VERIFIED here |
| G3 | Offline model evaluation | Reproducible per-capability metrics, calibration, failure analysis and CPU/RAM/latency | NOT STARTED / NOT VERIFIED |
| G4 | Bench/edge feasibility | Qualified hardware review, power/thermal/resource tests and fault injection | NOT STARTED |
| G5 | Controlled vehicle research | Risk assessment, qualified supervision, closed-course approval and verified read-only isolation | NOT STARTED |
| G6 | Product/regulatory readiness | Independent automotive safety, cybersecurity, privacy and regulatory evidence | NOT STARTED |

## 8. Evaluation requirements

Predefine capability-specific acceptance criteria. Depending on task, report per-class precision/recall, mAP/IoU, false positives and missed hazards; tracking continuity and ID switches; temporal prediction error and warning lead time; depth error and calibration; flood/weather abstention and false alarms; diagnostic accuracy by supported vehicle variant; VLM evidence-grounding and unsupported-claim rate; cybersecurity detection and integrity verification; and CPU/RAM, model size, latency, sustained power, thermal behaviour and offline operation.

Use held-out route/geography/time/vehicle splits, include adverse conditions and subgroup analysis, and retain failed runs. A passing software benchmark does not establish physical vehicle safety or roadworthiness.

## 9. Relationship to existing project documents

- [24-module intelligence catalogue](SUV_MODULE_CATALOG.md)
- [AI architecture and advisory pipeline](AI_ARCHITECTURE.md)
- [Automotive AI compute and sensor architecture](SUV_AUTOMOTIVE_AI_COMPUTE_AND_SENSOR_ARCHITECTURE_V1.0.md)
- [Implementation status](IMPLEMENTATION_STATUS.md)
- [360-degree intelligence profile](PUI89_360_DEGREE_INTELLIGENCE_PROFILE_V1.0.md)
- [Shared AI Core integration](SHARED_AI_CORE_INTEGRATION_V0.1.md)

**Next deliverable:** capability-to-test traceability register and machine-readable schema, followed by deterministic synthetic tests. Real-data intake, model training and vehicle testing remain separate gated activities.
