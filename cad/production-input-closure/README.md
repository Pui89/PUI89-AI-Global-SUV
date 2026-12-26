# PUI89 AI Global SUV — CAD input closure v0.1

**Architecture:** Advisory-only, read-only integration. No actuation of steering, brakes, throttle, propulsion or OEM safety systems.

## Controlled subsystem breakdown
- SUV-100 Non-invasive mounting and cabin interface
- SUV-200 Compute enclosure and thermal path
- SUV-300 Sensor brackets and field-of-view control
- SUV-400 Isolated accessory power and fusing
- SUV-500 Harness, connectors and service loops
- SUV-600 Display/driver information interface
- SUV-700 Cybersecurity, diagnostics and safe isolation

## Input closure
See `CAD_INPUT_CLOSURE_REGISTER.csv`. Each row remains HOLD until approved requirements, source datasheets, controlled drawings, calculations or test evidence are attached and reviewed. Run `python validate_cad_inputs.py` to audit closure status.

## Mandatory CAD authority and release controls
- Native FreeCAD `.FCStd` master; STEP AP242 is a derivative from the same approved revision.
- CadQuery may support repeatable parametric parts and geometry checks; KiCad owns PCB/schematic outputs where relevant; ROS 2/URDF/Gazebo only where supported by evidenced mass, inertia, joints and limits. Blender is visualization only.
- Every unique part definition has a stable Part ID; every installed occurrence has a unique instance ID. Reconcile CAD, BOM, assembly register, drawings, wiring and work instructions.
- Record exact manufacturer/MPN, material grade, process, tolerance, finish, mass source, country of origin, manufacturing site, ownership/control screen and evidence for every purchased/manufactured item.
- Exclude China-origin hardware, sensors, compute, components, equipment and manufacturing inputs under PUI89 policy. Unknown origin or ownership = HOLD.
- No dimensions, loads, part quantities, ratings, supplier origins or compliance claims may be invented. Missing values stay TBD/HOLD.
- Gate sequence: requirements/ODD → interfaces/datums → part geometry → assembly/BOM → materials/origin → analysis/safety → drawings/work instructions → prototype → verification/validation → production release.

## Product-specific guardrail
No steering/brake/throttle/propulsion control; no undocumented CAN injection. No OEM vehicle geometry or electrical interface may be guessed.

## Status
This increment adds a structured input-closure register and a deterministic gate script only. It does not create or validate product geometry, component selection, a complete BOM, manufacturing drawings, physical prototype or production readiness. Current release decision: **STOP / HOLD**.
