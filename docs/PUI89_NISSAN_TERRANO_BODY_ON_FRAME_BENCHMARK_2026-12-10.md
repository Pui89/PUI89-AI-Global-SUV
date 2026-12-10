# Nissan Terrano Body-on-Frame Benchmark — PUI89 AI Global SUV

**Document status:** DOCUMENTED / STRATEGIC BENCHMARK  
**Date:** 2026-12-10  
**Evidence class:** Secondary-source report supplied for project analysis; underlying MIIT filing and production specification have not been independently verified in this document.  
**Decision status:** Research input only. No PUI89 platform, supplier, powertrain or production specification is changed by this benchmark.

## 1. Purpose and scope

Record the reported Nissan Terrano revival as a competitor and architecture case study for PUI89 AI Global SUV. The purpose is to identify engineering questions worth evaluating—not to copy a vehicle, protected design, proprietary system, software, data or China-origin technology.

The reported vehicle is associated with a Chinese MIIT filing and is described by the supplied article as a five-seat, body-on-frame off-road SUV with petrol, diesel and plug-in hybrid powertrain options. The filing and figures must be checked against primary records before being treated as verified engineering facts.

## 2. Reported vehicle data — unverified pending primary-source review

| Item | Reported value |
|---|---:|
| Architecture | Body-on-Frame |
| Seating | 5 |
| Length | 5,098 mm |
| Width | 1,980 mm |
| Height | 1,960 mm |
| Wheelbase | 2,850 mm |
| Approach angle | 36° |
| Departure angle | 31° |
| Towing capacity | 2,500 kg |
| Petrol engine | 2.0L turbo, reported 258 hp |
| Diesel engine | 2.3L turbo, reported 190 hp |
| PHEV engine | 2.0L turbo, reported 207 hp |
| PHEV motor | reported 272 hp peak |
| Battery | LFP, capacity not stated in supplied article |

**Data-quality notes**
- The supplied report does not establish combined system output, usable battery capacity, electric-only range, charging rate, kerb mass by variant, axle loads, ground clearance, breakover angle, 4WD hardware, low-range gearing, differential locks, thermal limits or test protocol.
- Engine and motor peak ratings must not simply be added to claim combined PHEV system power. Combined output depends on system limits and operating conditions.
- Towing capacity, approach/departure angles and body structure require variant-specific homologation and test evidence.
- No Thailand launch, price, local assembly, service network or Thai homologation is confirmed by the supplied report.

## 3. Relevance to PUI89 — comparison, not adoption

| Engineering question | Terrano report | PUI89 current direction | Required PUI89 action |
|---|---|---|---|
| Body structure | Body-on-Frame reported | Platform not selected; medium-size five-door SUV concept | Compare Body-on-Frame and Unibody using mass, stiffness, crash, NVH, packaging, cost and service evidence |
| Powertrain | Petrol / diesel / PHEV reported | Petrol-primary Full HEV is the preferred research direction | Keep Full HEV first; retain PHEV as a comparison study only |
| Driveline | Specific configuration not established by supplied report | RWD-first; AWD capability under study | Define RWD and AWD requirements, traction, thermal and durability cases |
| Dimensions | 5,098 × 1,980 × 1,960 mm reported | Preliminary envelope 4,800–4,950 × 1,900–1,980 × 1,750–1,850 mm | Preserve PUI89's own packaging target; do not inherit Terrano dimensions |
| Wading | Not supplied | 700 mm research target only | Treat as an engineering target requiring vehicle-level design and controlled validation |
| AI | No specific validated AI capability established by supplied report | Local, driver-first, advisory-only intelligence | Continue PUI89-specific perception, uncertainty and human-interface requirements |

## 4. Engineering work packages to add to the PUI89 evaluation

### 4.1 Chassis and vehicle dynamics
- Compare ladder-frame/body-on-frame and unibody architectures for torsional stiffness, bending stiffness, mass, durability, crash-energy management, NVH, packaging, repairability and manufacturing economics.
- Evaluate front/rear suspension architecture, wheel travel, articulation, axle loads, ground clearance, underbody protection, approach/departure/breakover geometry and turning circle.
- Define objective test methods and acceptance criteria only after the vehicle class, intended markets and candidate architecture are established.
- Do not infer off-road capability from body structure or approach/departure angles alone.

### 4.2 Hybrid system
- Keep petrol-primary Full HEV as PUI89's current preferred research direction; this benchmark does not change it to PHEV.
- Compare HEV and PHEV using total ownership cost, mass, packaging, fuel and electricity availability, thermal management, battery ageing, serviceability, emissions compliance and real-world duty cycles.
- Study motor placement, transmission/topology, regenerative braking, traction control coordination, battery protection and degraded-operation behaviour.
- Do not select a battery chemistry, capacity, supplier or engine from the Terrano report.

### 4.3 All-terrain and flood-risk engineering
- Define separate requirements for traction, articulation, ground clearance, underbody impact, water ingress, electrical isolation, thermal management, recovery points and post-exposure inspection.
- A 700 mm wading objective remains a PUI89 research target, not a certified rating or safe-crossing promise.
- Water depth, current, road edge and passability that cannot be verified must be reported as **UNKNOWN — DO NOT ENTER**.
- AI provides warnings and evidence-linked advice only; the driver retains steering, throttle, braking and propulsion authority.

### 4.4 PUI89 Shared AI Core allocation
Map the following reusable capability families to SUV requirements, without implying they are already integrated or validated:
- Object detection and segmentation: vehicles, pedestrians, cyclists, animals, debris and road boundaries.
- Object tracking and temporal reasoning: motion/context continuity and changing hazard state.
- Sensor fusion: combine only approved, calibrated and time-aligned sensor inputs; preserve modality disagreement and sensor-health status.
- Anomaly detection: identify sensor degradation or unusual vehicle/environment observations where verified inputs exist.
- VLM/LLM explanation: evidence-linked driver explanations only, with abstention when evidence is incomplete.
- Uncertainty and abstention: missing, stale, conflicting or out-of-distribution inputs must not be presented as safe.

No AI capability may command steering, throttle, braking or propulsion. No autonomous driving claim is in scope.

## 5. Commercial-use, origin and data controls

- This report is a competitor reference, not permission to use any manufacturer image, CAD, software, model, dataset, calibration data or proprietary engineering document.
- Do not ingest China-origin or China-controlled assets, models, code, services, suppliers or datasets into PUI89 development. The Terrano case may be described as a market/competitor observation only.
- For any non-China reference material, verify exact source, creator, licence, commercial ML rights, derivative-work rights, redistribution rights, provenance and dependencies before use.
- No third-party media is approved for training by this benchmark. No dataset acquisition, annotation, model training or validation is claimed.

## 6. Decision register

| Decision | Status |
|---|---|
| Add Terrano as a competitor/architecture case study | DOCUMENTED |
| Evaluate Body-on-Frame against Unibody | SPECIFIED — analysis required |
| Keep petrol-primary Full HEV as PUI89 preferred research direction | RETAINED |
| Keep PHEV as a comparison architecture, not current baseline | SPECIFIED |
| Retain RWD-first with AWD capability under study | RETAINED |
| Retain 700 mm wading as target only | RETAINED — NOT VALIDATED |
| Change PUI89 dimensions or platform based on Terrano | NOT APPROVED |
| Adopt Terrano/China-origin components, software, data or design | REJECT |
| Claim Thai launch, price, certification or local support | NOT VERIFIED |

## 7. Verification gates and next actions

1. Obtain and archive the exact primary MIIT filing or official manufacturer specification, with publication date and variant identifiers, if legally accessible.
2. Cross-check each reported dimension, engine rating, motor rating, battery chemistry, towing figure and off-road angle against the primary record.
3. Create a PUI89 architecture decision matrix for Body-on-Frame versus Unibody; include engineering, safety, serviceability, mass, cost and global homologation.
4. Update the SUV requirements traceability register only after requirements and measurable verification methods are agreed.
5. Run software-only Shared AI Core contract and synthetic-scenario tests for road hazards, flood uncertainty, sensor failure and conflicting observations; record exact commit and test evidence.
6. Do not proceed to vehicle integration, supplier selection, physical testing or public performance claims without separate evidence and approval gates.

## 8. Evidence and maturity statement

This document records a strategic benchmark and proposed work packages only. It does not establish that the Terrano specifications have been independently verified, that PUI89 has selected a chassis or powertrain, that a model has been trained, or that a vehicle prototype exists. Software-only tests, when performed, must be reported separately from hardware, road, crash, wading, homologation and production validation.
