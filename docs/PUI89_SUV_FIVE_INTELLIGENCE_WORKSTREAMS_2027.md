# PUI89 AI Global SUV — Five Intelligence Workstreams for 2027

**Document ID:** PUI89-SUV-INTELLIGENCE-WORKSTREAMS-2027  
**Version:** 1.0  
**Date:** 2026-12-17  
**Status:** PROPOSED / DOCUMENTED — not implemented, integrated, trained, tested, validated or vehicle-approved.  
**Product:** PUI89 AI Global SUV  
**Architecture rule:** Reuse PUI89 Shared AI Core; do not create a separate SUV AI platform.

## 1. Purpose and scope

This document adds five bounded engineering workstreams to the existing SUV programme. It does not create five new products or duplicate the existing road-perception, flood-risk, 360-degree awareness, vibration-detection, local-console, offline-intelligence or V01/V02 research work.

The five workstreams are:

1. HEV Energy Intelligence.
2. Battery and Thermal Intelligence.
3. Ride Comfort Intelligence.
4. Vehicle Digital Twin and Predictive Maintenance.
5. Predictive Route and Energy Advisor.

They are initially software-only research and simulation workstreams. No physical vehicle, powertrain, battery, sensor, ECU or vehicle-network integration is implied.

## 2. Non-negotiable constraints

- Series 1 remains the preferred research direction: petrol-primary Full HEV, RWD-first. Engine, topology, motor, transmission, battery, platform and suppliers remain unselected.
- Future E-AWD remains a later derivative subject to engineering feasibility and validation.
- AI is advisory-only. It must not command steering, throttle, braking, propulsion, charging, battery protection, high-voltage isolation or other safety-critical actuators.
- Vehicle data access is read-only and permitted only through documented, authorised interfaces.
- Unknown, missing, stale, conflicting or out-of-distribution inputs must produce UNKNOWN / ABSTAIN or a clearly degraded result, not a fabricated estimate.
- AI predictions are not ground truth. Ground truth may come from simulator state, explicit physics equations, deterministic rules, or verified measurements with provenance.
- Synthetic and physical evidence must remain separately identified.
- No human annotation or pseudo-labels. No AI prediction may be promoted to ground truth.
- Free-first execution: local Python and open-source tools; no paid API, hosted GPU, subscription, paid cloud or purchase is required for the initial research stage.
- No Kaggle. No unapproved GitHub Actions, workflows, deployments, merges or purchases.
- Preserve PUI89's zero-China-dependence requirements for hardware, sensors, compute, AI models/weights, infrastructure and platform dependencies. Worldwide media/data may be considered only after file-level provenance, privacy, licence and commercial AI-training rights are verified.
- No completion claim without reproducible evidence.

## 3. Workstream specifications

### WS-01 — HEV Energy Intelligence

**Objective:** Research predictive estimates of vehicle energy demand and compare candidate energy-management strategies without controlling a real powertrain.

**Inputs:** Synthetic drive-cycle speed and acceleration, road grade, vehicle mass assumptions, ambient conditions, accessory loads, and explicitly parameterised candidate HEV topology.

**Functions:**
- Estimate traction and accessory energy demand.
- Model candidate engine/e-motor/battery energy-flow scenarios at an abstract level.
- Estimate SOC trajectory using a documented battery model.
- Compare rule-based and model-predictive advisory strategies.
- Report fuel/energy estimates with assumptions and uncertainty.

**Ground truth:** Simulator state and deterministic energy-balance calculations only. Do not imply that a simplified model represents a selected production powertrain.

**Metrics:** Energy-balance residual, SOC estimation MAE/RMSE, constraint violations, strategy energy difference against a fixed baseline, runtime and sensitivity to parameter uncertainty.

**Not in scope:** ECU writes, engine/motor torque requests, regenerative-braking commands, battery charging commands or real-time powertrain control.

### WS-02 — Battery and Thermal Intelligence

**Objective:** Develop explainable battery-state and thermal-risk estimation methods using physics-based synthetic scenarios before any real battery data or hardware exists.

**Inputs:** Synthetic current/load profiles, ambient temperature, thermal parameters, cell/module assumptions, and simulated fault conditions.

**Functions:**
- SOC estimation and bounded SOC tracking.
- Exploratory SOH/degradation estimation under stated model assumptions.
- Thermal response and temperature-rise prediction.
- Detection of simulated over-temperature and sensor disagreement.
- Explicit model-domain and uncertainty reporting.

**Ground truth:** Simulator internal state and analytical thermal/electrical equations. Synthetic SOH is only the simulator's defined state, not a real battery-life measurement.

**Metrics:** SOC MAE/RMSE, temperature MAE/RMSE, energy/thermal balance residual, threshold-event precision/recall, calibration and out-of-domain abstention.

**Not in scope:** Battery-management-system control, contactor control, charging control, high-voltage isolation or safety-limit changes.

### WS-03 — Ride Comfort Intelligence

**Objective:** Evaluate ride-comfort indicators from synthetic vehicle-body and seat-rail motion signals, complementing—not duplicating—the existing vibration detection work.

**Inputs:** Synthetic road profiles, vehicle speed, simplified sprung/unsprung mass parameters, suspension parameter sets and simulated IMU/seat-rail acceleration.

**Functions:**
- Compute deterministic vibration features (RMS, peak, frequency-band energy and event duration).
- Estimate road-input severity under declared assumptions.
- Compare suspension parameter scenarios in simulation.
- Produce explainable comfort indicators and confidence/coverage status.

**Ground truth:** Known generated road profile and simulator state. Comfort scores are research proxies unless validated against an approved human-subject protocol and applicable standards.

**Metrics:** Signal reconstruction error, feature repeatability, scenario classification metrics, sensitivity to speed/road parameters and runtime.

**Not in scope:** Active suspension commands, steering/braking intervention or claims of measured passenger comfort.

### WS-04 — Vehicle Digital Twin and Predictive Maintenance

**Objective:** Create a modular, transparent simulation model of selected vehicle subsystems and use it to test diagnostic and degradation hypotheses.

**Initial simulated components:** Engine efficiency proxy, e-motor/inverter thermal proxy, battery model, cooling loop proxy, tyre/brake wear proxy and low-voltage electrical-load proxy. Each component must have explicit assumptions and parameter provenance.

**Functions:**
- Run normal, degraded and fault-injected scenarios.
- Compare expected and observed simulated signals.
- Track fault hypotheses, confidence, evidence and maintenance notes.
- Estimate trends only when the simulated or measured signal supports the estimate.
- Preserve model version, parameters, run seed and scenario manifest.

**Ground truth:** Injected simulator fault labels and deterministic component state. Do not present simulated remaining-useful-life as a real service-life prediction.

**Metrics:** Fault detection precision/recall, false alarms per simulated hour, detection delay, state-estimation error, calibration and repeatability across fixed seeds.

**Not in scope:** Certified diagnostics, warranty decisions, automatic service scheduling, safety-critical actuation or claims of real component life.

### WS-05 — Predictive Route and Energy Advisor

**Objective:** Compare route-level energy and comfort estimates using locally available, permissioned route and environmental context.

**Inputs:** Synthetic route graph or lawfully obtained map/grade data, distance, elevation profile, speed assumptions, weather only when sourced and timestamped, and energy-model outputs from WS-01.

**Functions:**
- Estimate relative energy demand across candidate routes.
- Include grade, distance and stop/start assumptions.
- Carry uncertainty from missing or stale route/context data.
- Surface road-hazard/flood information only from the existing validated advisory pipeline.
- Explain why a route estimate is uncertain or unavailable.

**Ground truth:** Known synthetic route graph, elevation and simulator energy calculation. Real-world route accuracy requires separate data-rights review and validation.

**Metrics:** Route energy-estimation MAE/RMSE on synthetic scenarios, ranking consistency, sensitivity to grade/speed assumptions, uncertainty calibration and abstention quality.

**Not in scope:** Autonomous navigation, vehicle control, guaranteed fuel savings, or declaring a flooded road passable. Unknown water depth/current/passability remains UNKNOWN — DO NOT ENTER.

## 4. Shared data and software contract

All five workstreams should use canonical Shared AI Core contracts where available. Do not create incompatible duplicate schemas. At minimum, every generated observation/result must carry:

- product and workstream identifier;
- scenario and run identifier, fixed random seed where applicable;
- source type: SYNTHETIC / SIMULATED / REAL_MEASURED;
- timestamp or simulation time and units;
- input provenance and parameter/configuration manifest;
- model/code version and dependency versions;
- calibration/quality status;
- uncertainty and limitations;
- ground-truth source and generation method;
- output status: VALID / DEGRADED / UNKNOWN / ABSTAIN;
- metric definitions and evaluation split.

Do not merge synthetic and physical data into one undifferentiated evaluation set.

## 5. Automatic ground-truth and reproducibility policy

Permitted synthetic ground-truth sources:
- simulator internal state;
- analytical physics equations;
- deterministic signal generation;
- explicit scenario parameters and fault injection;
- verified sensor measurements when physical data is later approved.

Prohibited:
- human annotation;
- pseudo-labels;
- treating model predictions as ground truth;
- filling missing labels by guessing.

Each run must write a manifest containing configuration, seed, input hashes, code version, ground-truth method, metric outputs and limitations. Re-running the same deterministic scenario should reproduce the same labels and expected outputs within declared numerical tolerance.

## 6. Free-first implementation sequence

### Stage A — Specification
- Freeze each workstream's input/output contract and assumptions.
- Define one simple baseline and one deterministic simulator per workstream.
- Record all TBD values; do not invent vehicle specifications.

### Stage B — Synthetic demonstrators
- Generate small deterministic scenarios with Python/NumPy/SciPy.
- Generate ground truth from equations and simulator state.
- Produce manifests and data-quality reports.
- Keep the five workstreams independently testable.

### Stage C — Baseline evaluation
- Compare against transparent rule-based or analytical baselines.
- Run parameter sensitivity, ablation, fault injection and fixed-seed reproducibility checks.
- Report negative results and failure cases.

### Stage D — Shared Core conformance
- Map outputs to pinned Shared AI Core contracts.
- Verify schema compatibility and failure/abstention behaviour.
- Record exact commit references and test logs.

### Stage E — Hardware-readiness review
- Only after software evidence exists, define required physical signals, approved read-only interfaces, sensor provenance, compute budget, safety review and supplier-origin checks.
- Hardware integration requires separate approval and qualified automotive engineering.

## 7. Suggested repository structure

```text
docs/
  PUI89_SUV_FIVE_INTELLIGENCE_WORKSTREAMS_2027.md
  evidence/
    suv-intelligence/
      WS01_HEV_ENERGY/
      WS02_BATTERY_THERMAL/
      WS03_RIDE_COMFORT/
      WS04_VEHICLE_DIGITAL_TWIN/
      WS05_ROUTE_ENERGY/
```

This is a proposed structure. Directories and evidence files should be created only when actual artefacts exist.

## 8. Acceptance gates

| Gate | Required evidence | Status at document creation |
|---|---|---|
| G0 Scope | Approved requirements and boundaries | DOCUMENTED / proposed |
| G1 Simulator | Deterministic simulator and equations | NOT IMPLEMENTED |
| G2 Ground truth | Generated labels with provenance | NOT IMPLEMENTED |
| G3 Baseline | Reproducible baseline metrics | NOT TESTED |
| G4 Robustness | Sensitivity, fault and abstention tests | NOT TESTED |
| G5 Shared Core | Pinned contract-conformance report | NOT VERIFIED |
| G6 Hardware | Approved interface and safety review | NOT STARTED |

No gate is passed by this document alone.

## 9. 2027 recommended order

1. WS-01 HEV Energy Intelligence — first, because it establishes the energy model used by WS-05.
2. WS-02 Battery and Thermal Intelligence — second, because it provides battery/thermal constraints for WS-01.
3. WS-03 Ride Comfort Intelligence — third, reusing the existing vibration research boundary.
4. WS-04 Vehicle Digital Twin — fourth, integrating the component models after their assumptions are explicit.
5. WS-05 Predictive Route and Energy Advisor — fifth, consuming validated outputs from WS-01 and existing road-risk advisories.

This order is a research plan, not a claim of implementation or a production schedule.

## 10. Evidence and release statement

**Initial status:** DOCUMENTED / PROPOSED.  
**Implementation:** NOT YET VERIFIED.  
**Training:** NOT STARTED.  
**Testing:** NOT STARTED.  
**Physical integration:** NOT STARTED.  
**Vehicle validation / homologation:** NOT STARTED.

The purpose of this addition is to make PUI89's SUV AI programme more coherent, testable, affordable and evidence-led while preserving human authority and the existing safety boundaries.
