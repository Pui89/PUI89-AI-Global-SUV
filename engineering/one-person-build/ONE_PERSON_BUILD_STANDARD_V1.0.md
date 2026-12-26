# PUI89 AI Global SUV — One-Person Build Package Standard

**Version:** 1.0 | **Date:** 26 December 2026 | **Status:** Controlled engineering template only; not a vehicle build release.

## Scope and build objective
PUI89 AI Global SUV remains advisory-only. This package is for controlled research geometry and interface documentation, not a complete vehicle design or authority to modify/actuate a vehicle. One competent builder/reviewer must be able to identify each approved prototype fixture/interface item, quantity, location, tool and inspection without guessing. Vehicle manufacture and roadworthiness are outside this package.

## Required engineering records
- FreeCAD native reference/package geometry with datums, coordinate frames, revisions and linked dependencies.
- STEP export from the same approved revision; exploded views with numbered items.
- Master BOM and assembly-instance register, including brackets, fasteners, connectors, harness segments, labels, sensor mounts and fixtures.
- Dimensioned interface drawings with units, datums, tolerances, materials, finishes and inspection points.
- Electrical interface architecture, KiCad source where an actual PCB/schematic is defined, connector pinout and isolation boundary.
- Sensor mounting/FOV/occlusion envelopes, compute packaging, power/network interfaces and thermal/environmental constraints.
- Advisory HMI and driver interface; explicit no-actuation boundary and fail-safe behaviour.
- Numbered assembly/inspection instructions, verification records and SHA-256 manifest.

## Design boundary
Vehicle platform, dimensions, chassis, suspension, powertrain, braking, airbag, steering, ADAS integration and OEM interfaces remain TBD unless supported by licensed, authoritative engineering data. Do not invent a vehicle BOM or treat a reference mesh as engineering geometry. Do not connect AI outputs to steering, braking, throttle or other vehicle actuators. Any real-vehicle interface requires OEM authorization, safety case, cybersecurity assessment and regulatory review.

## Part/BOM rules
Unique IDs for every approved part definition; separate unique definitions from instance quantities. Include every physical fastener, bracket, cable, connector, fuse, protection device, enclosure and fixture. Bought-out items require manufacturer and exact MPN. Wires need gauge, length, endpoints, pinout and routing. Record material grade, process, tolerance, finish, mass source, commercial-use rights, actual country of origin, manufacturing site and ownership screening. Unknown = TBD/HOLD; never infer from appearance or CAD body count.

## One-person safety
Only small, non-vehicle, non-safety-critical research fixtures may be considered for one-person assembly after a documented risk review. Any vehicle lifting, underbody work, high-voltage work, airbag/pretensioner handling, fuel-system work, road testing or safety-critical integration requires appropriately qualified personnel, equipment and controlled procedures. Do not design around unsafe solo lifting. Record tool access, isolation, pinch points, cable routing and service removal.

## Release gates
| Gate | Required evidence | Missing status |
|---|---|---|
| Scope/requirements | Approved advisory-only requirements and interface boundaries | HOLD |
| CAD | Native source, dependencies, datums and revision | NOT VERIFIED |
| Geometry | Validity, clearances and tolerance report | NOT TESTED |
| BOM | Approved items, exact quantities, MPN, origin and ownership evidence | HOLD |
| Electrical/cybersecurity | Schematics, isolation, interface controls and threat review | NOT TESTED |
| Drawings/work instructions | Controlled drawings and safe assembly/inspection steps | NOT VERIFIED |
| Prototype/validation | Authorized controlled test evidence | NOT BUILT / NOT VALIDATED |
| Release | OEM/legal/safety approvals where applicable | NOT FOR VEHICLE MODIFICATION OR MANUFACTURE |

## Current boundary
The companion CSV files are subsystem placeholders, not approved components, vehicle parts or quantities. This implementation does not create a complete SUV CAD, select parts, authorize vehicle integration, or prove safety/roadworthiness. Status remains NOT VERIFIED / HOLD.
