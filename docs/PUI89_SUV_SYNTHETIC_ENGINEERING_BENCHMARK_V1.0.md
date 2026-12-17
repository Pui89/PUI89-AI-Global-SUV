# PUI89 SUV-D01–D05 Synthetic Vehicle Engineering Benchmark v1.0

**Status:** IMPLEMENTED IN REPOSITORY / EXECUTION EVIDENCE PENDING  
**Scope:** software-only deterministic screening benchmark for the five existing SUV engineering work packages.  
**Architecture:** RWD Full HEV first; E-AWD remains a conditional future derivative.

## Scenario design

The generator creates 100 cases per package (500 total by default), using a fixed seed (8901) and Python's standard-library PRNG. Each case stores declared parameters, deterministic model output, and a manifest with SHA-256 hashes.

| Package | Synthetic variables | Core invariants |
|---|---|---|
| D01 Intelligent Torque Distribution | requested axle torque, wheel radius, normal loads, friction coefficients, drive limits | RWD baseline has zero front drive capacity; delivered torque never exceeds declared capacity |
| D02 Predictive Vehicle Dynamics | speed, steering angle, wheelbase, road friction | finite outputs in sampled domain; friction utilization is model-derived, not a stability guarantee |
| D03 Battery & Motor Thermal Intelligence | initial/ambient temperature, heat, thermal resistance/capacitance, time step | finite one-step Euler result; model assumptions remain explicit |
| D04 Adaptive Regenerative Braking | mass, initial/final speed, duration, efficiency, power and charge limits | recovered energy plus residual friction-brake energy equals available kinetic energy |
| D05 Terrain-Aware Energy Optimization | mass, distance, speed, signed grade, rolling resistance, drag, frontal area, accessories | component energy terms sum to net wheel-energy estimate |

## Reproducibility

Run from the repository root:

```bash
python -m unittest discover -s tests -p "test_suv_dynamics.py" -v
python -m unittest discover -p "test_benchmark.py" -v
python benchmark.py --out artifacts/suv_dynamics_benchmark
```

Outputs: `scenarios.jsonl`, `summary.json`, and `manifest.json`. The benchmark uses no external dataset, model weights, network access, paid service, or external asset.

## Evidence and limitations

- Ground truth is the deterministic output of the declared simplified equations and scenario parameters. It is **not** physical vehicle ground truth, measured vehicle data, or an OEM reference.
- Synthetic and real evidence must remain separate. This benchmark contains synthetic data only.
- No human annotation, pseudo-labels, or AI-generated ground truth are used.
- No actuator, ECU, CAN, BMS, brake, steering, throttle, propulsion, contactor, or high-voltage isolation interface is implemented.
- The D02 bicycle proxy, D03 single-node thermal model, and D05 quasi-steady energy proxy omit important coupled vehicle effects. D01 omits dynamic load transfer and tyre transients. D04 is an energy-budget estimate, not brake blending logic.
- Parameter sweeps do not establish physical validity, safety, performance, calibration, roadworthiness, regulatory compliance, or production readiness.
- The benchmark does not validate the 700 mm wading target or battery flood protection.

## Gate status

| Gate | Status |
|---|---|
| Scenario generator and manifest code | IMPLEMENTED |
| Unit tests | IMPLEMENTED; execution must be recorded from an actual local run |
| Benchmark artifact generation | IMPLEMENTED; execution pending |
| Independent numerical review / ablation | NOT YET VERIFIED |
| Calibration against measured vehicle data | NOT STARTED |
| Bench / HIL / vehicle / road testing | NOT STARTED |
| Safety and regulatory validation | NOT STARTED |

Never describe synthetic benchmark PASS as vehicle validation. No GitHub Actions, PR, merge, deployment, procurement, or physical test is authorized by this change.
