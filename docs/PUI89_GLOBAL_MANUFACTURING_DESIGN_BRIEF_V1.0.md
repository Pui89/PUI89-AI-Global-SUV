# PUI89 AI Global SUV — Global Manufacturing Design Brief v1.0

**Document status:** Preliminary engineering design brief — requirements and candidate trade studies only  
**Revision date:** 22 November 2026  
**Manufacturing intent:** Transferable design for qualified manufacturing partners in multiple countries  
**Important:** This is not a released production specification, approved BOM, CAD drawing set, certification or proof of tested performance.

## 1. Product identity and scope

Medium-size five-door SUV design study with tall passenger cabin and rear cargo area; Full Hybrid (HEV) is the first powertrain architecture proposed for evaluation.

**Current evidence status:** Early software foundation and design study; no physical SUV prototype, selected platform, production powertrain, validated vehicle performance or certification is established.

## 2. Product envelope and dimensions

**Preliminary medium-size global SUV envelope:** overall length 4,800–4,950 mm × body width 1,900–1,980 mm (mirrors excluded) × overall height 1,750–1,850 mm. **Wheelbase study:** 2,850–2,950 mm. **Ground-clearance study:** 220–250 mm at the defined reference condition. Five seats remain the product direction. Existing 2,700 kg GVWR and 500 kg payload values remain preliminary targets only and must be reconciled through mass, axle, tyre, braking, occupant and crash engineering.

**Water/flood objective:** retain 700 mm wading as a research target only; it requires a separate water-ingress, electrical isolation, intake, cooling, buoyancy, stability, braking and post-immersion recovery programme. It is not a certified or approved wading depth. Approach/departure angles, breakover, track width, turning circle, cargo volume, towing and roof load remain TBD.

**Sizing rationale:** balance five-seat cabin space, luggage volume, urban manoeuvrability, all-weather road use, serviceability and underbody protection. Market-specific homologation, parking/garage constraints, pedestrian protection and repairability must be considered before freezing dimensions.


All released drawings shall use SI units (mm, kg, N, N·m, °C) and identify datums, tolerances, revision, material, finish, drawing scale and inspection method. Dimension values must be derived from approved requirements, CAD, human-factors data, structural analysis and verification—not copied from concept images.

## 3. Candidate materials — not an approved material list

Candidate study only: automotive high-strength/advanced high-strength steel for safety-cell and load paths; aluminium for selected closures/structures where lifecycle and repair justify; automotive PC/ABS/PP interior/exterior trim; EPDM weather seals; automotive glass; qualified coatings; corrosion-protected fasteners. Final materials require crash, fatigue, joining, repairability, corrosion, fire and regulatory analysis.

For every final material, the controlled manufacturing package must specify the exact standard and grade, temper/heat treatment where applicable, thickness/section, coating/finish, supplier traceability, certificate requirements, joining process and acceptance criteria. Candidate families above are for engineering trade studies only. No material grade is released for procurement.

## 4. Component architecture — no parts selected

Body-in-white, chassis/subframes, suspension, steering, brakes, wheels/tyres, occupant restraints, lighting, glazing, HVAC, wiring, ECUs, sensors and diagnostics. HEV powertrain is evaluation-first only; engine, motor, transmission, battery chemistry/capacity, ADAS sensors, compute and suppliers are not selected. AI remains advisory/read-only; driver controls steering, throttle and braking.

For each selected component, the BOM must include: PUI89 part number; description; function; quantity; approved manufacturer and exact model; revision; critical ratings; interface/connector; operating and storage limits; country of manufacture; origin evidence; licence/provenance where relevant; approved alternatives; lifecycle status; inspection criteria; and verification record. Do not substitute a component based on name or appearance alone.

## 5. Global human factors and usability

Design for global occupant anthropometry, ingress/egress, child restraints, luggage, visibility, climate control, service access, left-/right-hand-drive variants and local road conditions. Extreme climate requires subsystem-specific thermal design; battery charging/operation limits must be respected.

Use representative anthropometric datasets for intended markets and validate with users of different body sizes, ages, abilities, clothing and protective equipment. Provide clear physical controls, readable alerts, accessible service points and local-language/operator documentation where needed. Do not claim universal fit; document the tested user population and limitations.

## 6. Extreme-environment design strategy

PUI89's programme-level study envelope is -50°C to +60°C. This is a design objective, not a blanket operating rating. Each subsystem must have separate operating, storage, transport, charging and survival limits.

Required design reviews:
- Cold start, cold soak, low-temperature seals, lubricants, cables, displays and connector behaviour.
- High-temperature heat soak, solar loading, electronics/actuator derating and thermal runaway prevention.
- Thermal cycling, condensation, humidity and freeze/thaw.
- Dust/sand ingress, abrasion and filter/service intervals.
- Rain/water exposure, drainage, pressure equalisation and corrosion.
- Salt/corrosion exposure where the mission warrants it.
- Vibration, shock, drop and transport loads appropriate to the product.
- Battery-specific charge/discharge limits, preconditioning/heating/cooling and safe shutdown.

Select IP ratings and environmental test severities per product risk and use case. An IP rating does not prove resistance to immersion, salt, chemicals, pressure washing or extreme temperature unless those conditions are separately covered.

## 7. Design for manufacturing, assembly and service

- Prefer common metric fasteners and documented torque/locking methods.
- Use datum-based drawings, GD&T where needed, and inspectable tolerances.
- Design modular subassemblies with replaceable wear parts and accessible connectors.
- Avoid single-source/custom components unless justified and approved.
- Define process capability, special processes, operator qualification and inspection points.
- Provide assembly sequence, fixtures, calibration, firmware loading and end-of-line tests.
- Provide repair instructions, diagnostic access, spare-parts list and safe battery/service procedures.
- Validate interchangeable parts and alternate suppliers before release; form/fit alone is insufficient.

## 8. Global manufacturing transfer package

A qualified manufacturing site must receive the controlled, revision-matched package:
1. Approved 3D CAD and neutral STEP export.
2. Dimensioned 2D PDF and DXF drawings.
3. Released BOM and approved-source/alternative register.
4. Exact material and process specifications.
5. Assembly work instructions and special-tool/fixture list.
6. Wiring diagrams, connector pinouts and software/firmware release identifiers.
7. Inspection plan, gauges, calibration and acceptance criteria.
8. End-of-line functional and safety test procedures.
9. Packaging, transport and storage requirements.
10. Maintenance, repair and spare-parts documentation.
11. Non-conformance, deviation and engineering-change process.
12. First-article inspection and manufacturing-site qualification records.

A second-country factory must complete first-article inspection and process validation before production approval. A transferred drawing set alone does not establish manufacturing equivalence.

## 9. Quality, safety and compliance

Create a product-specific compliance matrix for each destination country and exact product classification. Identify applicable legislation, standards, test laboratories, certification/approval route, importer/manufacturer obligations, language/label requirements and change-control duties. EU, US and Japan requirements are not interchangeable.

Quality records must be traceable by part, lot, serial number, software version, calibration status, inspection result and release approval. Do not publish or mark CE/FCC/PSE/UL/ISO/NASA compliance unless the relevant scope and evidence support the exact claim.

## 10. Required engineering release gates

| Gate | Required evidence |
|---|---|
| G1 Requirements | Approved users, mission, operating envelope, measurable requirements |
| G2 Preliminary design | Architecture, packaging, anthropometry, material/component trade studies |
| G3 Detailed design | Released CAD/drawings, calculations, interfaces, draft BOM and risk controls |
| G4 Prototype | Build record, configuration baseline, inspection and bench tests |
| G5 Verification | Requirements-linked test procedures, measured results and resolved failures |
| G6 Manufacturing validation | First-article inspection, process capability, supplier/site qualification |
| G7 Market release | Applicable conformity assessment, technical file, labels, manuals and release approval |

## 11. Open decisions register

Every unresolved dimension, tolerance, material grade, component model, supplier, power rating, battery limit, environmental rating, payload, performance value and acceptance threshold must remain **TBD / OPEN** with an owner and closure evidence. Do not fill gaps with invented values.

## 12. Evidence and configuration rules

Use four distinct labels: **Proposed**, **Specified**, **Tested**, and **Verified**. A design target is not a measured result. A simulation is not physical validation. A component datasheet is not system qualification. Preserve test failures and engineering evidence in controlled internal records; publish only approved summaries.

**PUI89 objective:** a competent engineer in another country can understand the product, identify every open decision, reproduce the approved configuration, build it using qualified processes, inspect it against explicit criteria and maintain it without relying on undocumented founder knowledge.


## Mandatory manufacturing handoff control

This brief must be used together with the [PUI89 Global Manufacturing Handoff System v1.0](PUI89_GLOBAL_MANUFACTURING_HANDOFF_SYSTEM_V1.0.md). That system defines the mandatory part/BOM fields, material and process definitions, interface controls, work instructions, inspection and acceptance records, stop-work/TQ/NCR rules, substitution approval, traceability, factory qualification and release authority. If a required value or acceptance criterion is missing, mark it **TBD / NOT RELEASED**; do not guess or procure/build against an assumption.


## 13. Full HEV powertrain engineering specification

The controlled powertrain study is defined in [PUI89 Full HEV Powertrain Engineering Specification v1.0](PUI89_FULL_HEV_POWERTRAIN_ENGINEERING_SPECIFICATION_V1.0.md). The 2.0 L petrol Full HEV RWD remains the existing preferred evaluation baseline; 2.5 L petrol Full HEV is an added comparison candidate. Engine, motor, transmission, battery and suppliers remain unselected. System output, fuel economy, curb mass, axle loads and durability are open pending engineering analysis and verification.


## 14. Integrated All-Terrain Full HEV & Transformable Living Cabin concept

The product direction combines all-terrain requirements, petrol Full HEV and a two-level transformable living cabin for stationary use. The 2.0 L petrol Full HEV RWD remains the evaluation baseline and 2.5 L is a comparison candidate; RWD/e-AWD, traction, chassis, underbody protection, terrain envelope, water exposure and roof/sleeping architecture remain open engineering studies. The upper sleeping module must be parked-only and interlocked against deployment while moving. Structural integrity, rollover, emergency egress, HVAC energy, mass/CG and destination-market regulations require qualified analysis and verification. Honda CR-V is a usability benchmark only; no protected design or technology is to be copied. See [All-Terrain Full HEV & Transformable Living Cabin Concept v1.0](PUI89_ALL_TERRAIN_FULL_HEV_TRANSFORMABLE_LIVING_CABIN_CONCEPT_V1.0.md). All capability claims remain NOT YET VERIFIED.
