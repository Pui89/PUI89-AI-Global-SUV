# WS-01 HEV Energy Intelligence — software baseline

This folder's implementation is a deterministic, standard-library-only
longitudinal energy simulator for synthetic drive cycles. It is an engineering
research demonstrator, not a calibrated HEV model, vehicle controller, or
production fuel-economy estimator.

## Run locally (Python 3.10+)

From the repository root:

```bash
python -m unittest discover -s tests -p 'test_hev_energy.py' -v
python scripts/run_ws01_hev_energy.py --output artifacts/ws01-hev-energy
```

No third-party package, network access, paid API, cloud compute, Kaggle data,
or GitHub Actions is required.

## Generated evidence

- `simulation_result.json`: energy-flow estimates and explicit limitations.
- `validation_report.json`: numerical invariant checks.
- `experiment_manifest.json`: input/result SHA-256, provenance and run metadata.

The default scenario is synthetic. The default parameters are illustrative
assumptions, not selected PUI89 vehicle specifications. Fuel energy is a
simplified proxy and must not be reported as litres/100 km or certified
consumption. Accessories are reported separately. No physical vehicle data is
ingested. No ECU or actuator interface exists.

## Evidence status

- Code: IMPLEMENTED (on this branch).
- Unit tests: added; execution status is reported separately after running.
- Synthetic numerical validation: only if the local test/runner report passes.
- Training: NOT APPLICABLE / NOT STARTED (this baseline is not an ML model).
- Physical calibration, vehicle integration, safety validation and homologation:
  NOT STARTED.
