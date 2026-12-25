# PUI89 AI Global SUV — 360° Engineering Implementation

**Date:** 26 December 2026 | **Status:** DOCUMENTED; vehicle platform/hardware NOT YET VERIFIED  
**Role:** driver-advisory intelligence only. Driver retains control. No autonomous steering/braking/throttle, roadworthiness, crash rating, wading or production claim.  
**Research lock:** V01 road/water-hazard perception; V02 asynchronous multimodal vehicle risk with fault-aware abstention.

## Sensor baseline (candidates)
Forward HDR camera; surround-view cameras; 77 GHz automotive radar; ultrasonic parking sensors; optional LiDAR only if justified; GNSS; automotive IMU; wheel-speed and steering-angle signals; rain/light/temperature; TPMS; read-only CAN/OBD. Existing production vehicle safety systems remain authoritative.

## Seven mandatory gates
1. **Component/datasheet:** exact automotive-qualified models and official datasheets for cameras, radar, optional LiDAR, ultrasonic, GNSS, IMU, vehicle-state interfaces, TPMS, compute, power conditioning and connectors. Verify automotive temperature/vibration/EMC/ingress, latency, FOV/range, power transients, pinout, functional-safety evidence where applicable and regional RF approvals. Hobby modules are not presumed vehicle-grade.
2. **Origin/rights:** apply non-China sourcing to sensors, compute, electronics/components, models/weights, cloud, dependencies and platforms. Verify manufacturer/factory/country and supplier; unknown = HOLD. Check commercial rights for software/models/maps/data. Per-file lawful use, privacy, provenance and commercial/AI-training rights for real road data. Check map/data jurisdiction restrictions.
3. **Circuit/PCB:** automotive transient/load-dump/reverse-polarity protection, regulated rails, EMC filters, grounding, thermal and harness design. Keep advisory compute isolated from safety-critical actuation. CAN/OBD read-only by default with message whitelist, bus-load and cybersecurity review. Schematic, PCB, BOM, power/thermal budget and DRC/ERC.
4. **CAD:** package cameras for visibility/cleaning, radar behind validated radomes, ultrasonic in bumper zones and optional LiDAR with clear view. Check blind zones, sensor overlap, mounting stiffness, vibration, ingress, heat, service access, harness and wiper/light interference. No chassis dimensions assumed until platform selection.
5. **Firmware:** synchronized sensor acquisition, calibration, health checks, read-only CAN/OBD, diagnostics, secure update/logging, watchdog and graceful degradation. V01 estimates road/water geometry; V02 exposes timestamp uncertainty, contradictions and insufficient evidence. Alerts advisory and understandable; no actuator commands.
6. **Simulation/testing:** road/weather/visibility models. Test road geometry, water surfaces, reflections, rain, glare, darkness, occlusion and calibration uncertainty; asynchronous timestamps, delay/dropout, drift, camera-radar disagreement and OOD. Include power transient, EMC pre-compliance, thermal and vibration. Never conduct dangerous floodwater driving tests. Simulator geometry and injected faults supply automatic GT with leakage audit.
7. **Physical validation:** bench calibration and static integration, then controlled proving-ground tests with qualified personnel. Validate range/velocity, perception, timing, weather robustness, power/thermal, false alerts and graceful degradation. Production safety systems remain active and unmodified. No public-road/wading/ADAS safety claim without applicable independent validation and approvals.

## Acceptance evidence
Calibration/range and perception; timing/uncertainty; read-only vehicle bus integrity; environmental/EMC evidence; advisory UX/false-alert tests; cybersecurity and fault-handling review.

## Initial status
G1–G7: **NOT YET VERIFIED**. No donor platform, exact part, supplier, origin clearance, PCB, CAD, firmware, simulation or road validation is claimed.
