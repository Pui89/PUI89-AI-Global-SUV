# PUI89 Free CAD Master Standard — PUI89 AI Global SUV

**Document ID:** P89-CAD-GLOBAL-SUV-001 | **Version:** 1.0 | **Date:** 26 December 2026  
**Status:** ADOPTED AS DESIGN/TOOLING POLICY — NOT A PRODUCT CAD RELEASE

## 1. Product scope

current scope is vehicle architecture research and AI driver-advisory/read-only integration. Vehicle dimensions, platform, chassis, suspension and powertrain remain TBD. Do not imply a production-ready vehicle CAD or permit AI actuation of steering, throttle, brakes, propulsion, restraints, BMS or high-voltage systems.

This standard does not claim a complete native CAD model, released drawings, approved BOM, prototype, supplier qualification or physical validation.

## 2. Approved zero-cost toolchain

| Purpose | Free/open-source tool | Authority and limitation |
|---|---|---|
| Mechanical master | **FreeCAD 26.3** | Native parametric mechanical CAD, assemblies, drawings, STEP, mass properties, CAM/FEM workflows. Master source is FCStd plus linked dependencies. |
| Parametric automation | **CadQuery** | Scripted geometry, repeatable components, STEP import/inventory and geometry checks; not a replacement for reviewed assembly intent. |
| Scripted solids | **OpenSCAD** | Parameter-driven brackets, fixtures and simple CSG components; not the master for complex vehicle assemblies. |
| Electrical / PCB | **KiCad** | Schematics, PCB, ERC/DRC, Gerber, electrical BOM and harness references. |
| Vehicle dynamics | **Project Chrono** | Research simulation of vehicle dynamics when suitable modules and validated input models are available; not CAD or homologation. |
| CFD (optional) | **OpenFOAM** | Advanced fluid/thermal studies only when a justified question and validated setup exist; high compute burden, not a default dependency. |
| Visualization | **Blender** | Renderings and animation only, never dimensional manufacturing authority. |
| Structural analysis | **FreeCAD FEM + Gmsh + CalculiX** | Preliminary FEA with reviewed material, loads, constraints, contacts, mesh convergence and solver settings. |
| Controls / system simulation (optional) | **OpenModelica** | Open-source multi-domain dynamic system modelling; not a mechanical CAD authority. |

**Decision:** FreeCAD is the single mechanical CAD authority across all six PUI89 product repositories. No one free program is the most accurate for every domain. Accuracy depends on correct inputs, units, constraints, tolerances, material properties, calibration, solver setup, engineering review and physical verification.

Official references:
- FreeCAD: https://www.freecad.org/ and https://www.freecad.org/releases/26-3/
- CadQuery: https://cadquery.readthedocs.io/
- OpenSCAD: https://openscad.org/
- KiCad: https://www.kicad.org/ and https://docs.kicad.org/
- Project Chrono: https://projectchrono.org/
- OpenFOAM: https://www.openfoam.com/
- Blender: https://www.blender.org/
- Gmsh: https://gmsh.info/
- OpenModelica: https://openmodelica.org/

## 3. File authority

1. Native mechanical master: `.FCStd` with all linked files, revision and change history.
2. Neutral exchange: STEP AP242 preferred where both parties support it; retain native FCStd as authority.
3. Manufacturing definition: dimensioned PDF and editable DXF as appropriate; state units, datums, tolerances, material, finish, revision and approval.
4. STL/3MF only for mesh/printing; never substitute mesh for native parametric source or STEP B-rep.
5. Electrical package: native KiCad project, schematics, PCB, ERC/DRC, Gerbers, drill files, BOM, harness and pinout.
6. Every release artifact receives SHA-256 and a manifest; exports come from one approved revision.

## 4. Geometry rules

- Explicit units and coordinate systems; define origin, datums, interfaces and sign conventions.
- Fully constrain critical sketches; use named parameters/expressions.
- Unique part, drawing, assembly and revision identifiers.
- Every released part has material grade, density source, process, tolerance, finish and inspection characteristics.
- Do not infer material or mass from appearance; unknown density means mass is NOT VERIFIED.
- Check recompute, solid validity, gaps, interference, clearance, tolerance stacks, fastener access, cable routing, serviceability, CoG and inertia.
- FEA records must include material source, loads, constraints, contacts, mesh convergence, solver version and reviewer.
- Simulation PASS is not physical validation or regulatory compliance.

## 5. System BOM completeness

Reconcile fabricated parts, bought-out parts and exact MPNs, fasteners, seals, bearings, wheels/tyres, suspension, steering/brakes, powertrain, battery/BMS, charging, fuses/disconnects, power conversion, wiring, compute, PCBs, sensors, thermal management, safety hardware, HMI, software/firmware, tooling, inspection instruments, packaging and service parts. Separate unique part definitions from assembly instance quantities. CAD body count is not BOM completeness.

## 6. Signals and control authority

Model mounting envelopes, field-of-view/occlusion, cable routes, connectors, thermal/vibration interfaces only for sensors justified by a defined use case. Every signal contract defines source identity, timestamp/clock domain, coordinate frame, units, calibration revision, validity/health, uncertainty, provenance and fault state. Validate and synchronize before fusion. Safety-critical vehicle control remains independent of advisory AI; stale, conflicting or invalid signals cause a defined degraded/hold response. No AI actuation authority is created by this CAD standard.

## 7. PUI89 sourcing and licensing

- No China-origin materials, components, equipment or manufacturing inputs. Verify origin and manufacturing site for every relevant BOM line; unknown = HOLD.
- Screen manufacturer, manufacturing site, parent/beneficial ownership, controllers, JVs and strategic/manufacturing partners. Brand nationality or seller location is not origin evidence.
- Check commercial-use rights for CAD add-ons, scripts, libraries, models, firmware and datasets.
- No paid CAD, cloud, API, GPU or subscription is assumed; prefer local/offline.
- This tooling policy is not permission to purchase, install, contact suppliers or commission production.

## 8. Evidence gates

| Gate | Evidence required | Failure state |
|---|---|---|
| Requirements | Controlled dimensions, interfaces, hazards and operating envelope | HOLD |
| CAD source | Native FCStd, dependencies, revision, datums | NOT VERIFIED |
| Geometry | Recompute, validity, interference, clearance, tolerance report | NOT TESTED |
| System BOM | Parts, quantities, MPNs, materials, process, origin evidence | HOLD |
| Electrical/signals | Schematics, harness, calibration, synchronization, fault handling | NOT TESTED |
| Analysis | Reviewed loads, FEA/dynamics/thermal calculations | NOT VERIFIED |
| Prototype | Build record, measured mass/dimensions and configuration | NOT BUILT |
| Validation | Test procedures, instruments, criteria, results, independent review | NOT VALIDATED |
| Manufacturing | Approved drawings, BOM, work instructions, QC and supplier qualification | NOT FOR MANUFACTURE |

## 9. Implementation boundary

The standard is DOCUMENTED. It does not prove CAD applications installed, product CAD created, geometry correct, signals integrated, components selected, prototype built or product validated. Report DOCUMENTED / IMPLEMENTED / TESTED / VALIDATED separately. Unknown remains UNKNOWN/HOLD.
