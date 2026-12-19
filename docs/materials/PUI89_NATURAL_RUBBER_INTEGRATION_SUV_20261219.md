# PUI89 AI Global SUV — Natural Rubber Integration
**Status:** DOCUMENTED / PROPOSED. No automotive rubber component, supplier or vehicle test is approved.

## Existing research-topic alignment
- **V01 — Adverse road/water perception:** tyre/contact and mount vibration are contextual engineering variables, not perception ground truth.
- **V02 — Asynchronous multimodal risk with abstention:** elastomer-isolated mounts may introduce frequency-dependent attenuation, phase delay, timestamp mismatch or calibration drift.

## Candidate applications
- Sensor/electronics vibration-isolating mounts.
- Seals and protective interfaces where material compatibility is demonstrated.
- Tyre compound is a separate automotive engineering and qualification workstream; no tyre formulation is proposed here.

## Required experiments
- Characterize mount transmissibility, phase response, resonance and temperature dependence.
- Measure camera/LiDAR/IMU extrinsic stability, timestamp jitter, sensor disagreement and calibration drift under controlled vibration.
- Test ageing, heat, humidity, oil/chemical compatibility, ozone and other automotive exposures only against the intended use.
- Use sensor-simulator ground truth for timing/fault injection and calibrated physical instrumentation for bench measurements.

## AI and safety boundaries
V01 retains road/water perception. V02 must detect stale/asynchronous/faulty evidence and abstain when evidence is insufficient. No autonomous steering, throttle or braking. No automotive safety, ingress, fire, durability or regulatory claim without applicable qualification.

## Metrics
Mount transmissibility/phase, calibration drift, timestamp jitter, fault detection recall, unsupported-alert rate, missed-event rate, risk-coverage and named-hardware latency.

## Gates
Automotive material specification → supplier/origin/chemical screening → bench vibration and ageing tests → sensor calibration study → V01/V02 baselines → qualified vehicle-in-loop validation. No Q1 novelty PASS is claimed.
