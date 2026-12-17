# PUI89 AI Global SUV — Five Intelligence Workstreams

## Implemented research baselines
1. **WS-01 HEV Energy Intelligence** — existing longitudinal energy simulator and energy-balance validator.
2. **WS-02 Battery & Thermal Intelligence** — first-order lumped thermal simulator, deterministic ground truth and separately marked sensor-bias injection.
3. **WS-03 Ride Comfort Intelligence** — quarter-car 2-DOF road-response simulator and vibration proxies.
4. **WS-04 Vehicle Digital Twin & Predictive Maintenance** — synthetic fault injection and transparent threshold-based diagnostic hypotheses.
5. **WS-05 Predictive Route & Energy Advisor** — segment energy proxy with conservative water uncertainty handling.

## Free local execution (Python 3.10+, standard library only)
```bash
python -m unittest discover -s tests -p 'test_hev_energy.py' -v
python -m unittest discover -s tests -p 'test_suv_workstreams.py' -v
python scripts/run_ws01_hev_energy.py --output artifacts/suv-workstreams/WS-01
python scripts/run_suv_workstreams.py --output artifacts/suv-workstreams
```
No paid API, cloud/GPU, Kaggle, external dataset or GitHub Actions is required.

## Ground truth and provenance
- Ground truth is generated only from deterministic simulator states, equations and explicit rules.
- No human annotation, pseudo-labels or AI-prediction-as-ground-truth.
- Sensor-bias observations remain separate from simulator truth.
- Evidence manifests contain canonical JSON SHA-256 hashes and explicit source/label policy.
- Synthetic outputs must never be presented as physical vehicle evidence.

## Safety and limitations
- These are simplified research models, not selected or calibrated PUI89 vehicle specifications.
- No ECU, BMS, inverter, brake, steering, throttle, propulsion, charging, contactor or other actuator interface exists.
- Outputs are advisory/research-only; the human driver retains control.
- Unknown water depth/current returns `UNKNOWN_DO_NOT_ENTER`; even zero reported water is not a passability certificate.
- Thermal, ride and diagnostic models are not safety systems or OEM diagnostic thresholds.
- Route energy is not certified fuel consumption, range or route-safety advice.

## Evidence status
- Implementation: IMPLEMENTED on this branch.
- WS-02..WS-05 local tests: 20 PASS in the isolated working copy; tests still need to be rerun against the repository checkout after pull.
- WS-01 tests: previously added; not executed in this run.
- Physical calibration, vehicle integration, road testing, safety validation and homologation: NOT STARTED.
- No merge or workflow run is authorized by this change.
