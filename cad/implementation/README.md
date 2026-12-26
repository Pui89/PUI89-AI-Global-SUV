# PUI89 AI Global SUV — CAD / Vehicle Integration Track

**Status:** ADVISORY-ONLY PRODUCT BOUNDARY DOCUMENTED; vehicle manufacturing CAD NOT AUTHORIZED OR CLAIMED.

## Scope boundary
PUI89 AI Global SUV is an advisory-only AI product. It must not directly actuate steering, braking, throttle, propulsion, transmission or other safety-critical vehicle controls. The base vehicle remains independently operable and responsible for certified vehicle functions.

## CAD toolchain
- FreeCAD: mounts, brackets, enclosures and service fixtures only when dimensions and vehicle interfaces are approved.
- KiCad: isolated accessory electronics and interface boards, subject to vehicle electrical requirements.
- CadQuery: scripted geometry checks and STEP exchange validation.
- Blender: visualization only.
- Vehicle-level CAD is not recreated or represented as OEM-authorized data.

## Product-specific engineering/CAD breakdown
1. Non-invasive mounting envelope and approved mounting interfaces.
2. Compute enclosure, thermal management and service access.
3. Sensor mounting studies, visibility and obstruction assessment.
4. Accessory power interface, isolation, fusing and harness routing.
5. User display/interface mounting and human-factors clearance.
6. Environmental protection, vibration isolation and retention.
7. Documentation of vehicle interface assumptions and excluded control paths.

## Mandatory CAD/BOM linkage
Every physical accessory instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. OEM parts and vehicle data require explicit rights and provenance.

## Release gates
- No control connection to safety-critical actuation.
- No invented vehicle dimensions, OEM interfaces, electrical limits, sensor performance or roadworthiness claims.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, sensors, compute, components and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Require EMC/EMI, thermal, vibration, retention, visibility, electrical protection, cybersecurity and driver-distraction review.
- Any vehicle modification requires qualified review and applicable legal/compliance approval.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, BOM, assembly register, interface-control document and SHA-256 manifest from one controlled revision.

## Current implementation boundary
This is an accessory/integration CAD track only. It does not claim a complete vehicle CAD, OEM authorization, road-legal modification, validated ADAS, autonomous driving or manufacturing-ready vehicle design.
