# PUI89 AI Factory Integration — Global SUV

**Integration state:** Proposed integration contract; no dataset/model is approved by this file.

## Product workcell
Five-seat luxury SUV with AI road-hazard intelligence as an advisory function only. AI must not command steering, throttle or braking.

## Required data contract
- Synchronized calibrated camera streams; LiDAR/radar only when available and fully documented.
- Classes: vehicles, pedestrians, cyclists, motorcycles, lanes, signs, debris, potholes, road edges and water hazards.
- Record camera calibration, sensor timestamps, route/site, weather, lighting, vehicle speed and source group.
- Flood intelligence requires measured water-depth ground truth, method, sensor location and timestamp. Wet-looking pixels are not a water-depth label.

## AI Factory intake
Use PUI89-MOS factory/schemas/resource_manifest.schema.json and the central register at research/resource-acquisition/pui89-huggingface-resource-acquisition-register-2026-12-03.md.

Pipeline: origin/capture-country/rights review → pinned local acquisition → hashes → calibration/synchronization QA → annotation QA → route/day/vehicle grouped split → baseline → advisory-only product tests.

## Candidate model roles
Road-user detector/tracker, lane and road segmentation, calibrated range/depth estimation, temporal hazard prediction and uncertainty-aware advisory. No model is authorised for vehicle actuation.

## Acceptance evidence
Per-class AP/recall; tracking metrics; lane/road IoU; range/depth error; water-depth MAE against measurement; warning lead time; false alerts/hour; calibration/abstention; p50/p95/p99 latency, power and thermal behavior.

## PUI89 gates
Verify non-Chinese origin/control per dataset, capture sequence and platform; commercial ML/derivative rights; free local access; hashes and split integrity. HOLD/REJECT cannot train. No paid services, Actions, deployment or autonomous-driving claims.
