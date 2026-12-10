# PUI89 Global Vehicle Platform & PUI89 AI Global SUV — Programme Strategy and Implementation Roadmap v1.0

**Status:** DOCUMENTED — proposed programme baseline for Founder and qualified engineering review.  
**Revision date:** 2026-12-10  
**Programme decision:** Develop the reusable PUI89 Global Vehicle Platform and the first product, PUI89 AI Global SUV, in parallel.  
**Authority:** Founder approval is required at every material architecture, procurement, supplier, build, test and release gate.

> This document establishes a programme strategy and controlled work plan. It is not a production engineering release, vehicle architecture selection, purchase approval, supplier nomination, prototype authorization, safety certification or claim of physical capability.

## 1. Executive decision

PUI89 will pursue two linked but separately governed development tracks:

1. **Programme A — PUI89 Global Vehicle Platform:** create PUI89-owned, reusable vehicle architecture requirements, interface definitions, engineering methods, software/electronic integration rules, validation evidence and IP.
2. **Programme B — PUI89 AI Global SUV:** develop the first complete vehicle product using the platform work as its foundation, while retaining product-specific requirements, design decisions, safety case and validation.

The platform is the long-term reusable technology asset. The SUV is the first product demonstrator and commercial product candidate. Shared components do not make the two programmes interchangeable: each has its own requirements, configuration, evidence and approval records.

## 2. Strategic intent and ownership

### 2.1 PUI89 business position

- Thailand-founded, Founder-led technology and product company.
- PUI89 owns and controls its brand, product definition, platform architecture, original designs and agreed core IP.
- International engineering, component and manufacturing partners may contribute under written contracts without receiving ownership of PUI89 background IP by default.
- Commercial pathways may include PUI89-branded vehicle sales, platform licensing, technology licensing and contract engineering/integration.
- Global market intent is subject to market-specific engineering, service, homologation and commercial readiness.

### 2.2 IP and contract controls

Before accepting any partner contribution or external technology, record:

- Background IP owner and evidence of authority to license.
- Foreground IP ownership and assignment obligations for newly created work.
- Commercial-use, modification, distribution, sublicensing and territory rights.
- Source-code, design-file, interface-document and build-record access where required.
- Third-party notices, patents, open-source obligations and export restrictions.
- Confidentiality, data rights, security, audit, warranty, indemnity and exit/continuity terms.

No partner, supplier or contributor may be represented as contracted until a signed agreement is recorded. No PUI89 IP assignment, exclusive licence, security interest or transfer is implied by this roadmap.

### 2.3 Technology and supply-chain screening

Apply existing PUI89 restrictions to all platform and SUV work:

- PASS only when commercial-use rights, provenance, origin/control, security and maintenance status are documented.
- CONDITIONAL/HOLD when evidence is incomplete or rights require clarification.
- REJECT when terms are incompatible, provenance is unverifiable, or the source violates PUI89 restrictions.
- No China-origin or China-controlled hardware, cloud, model, dataset, code, upstream dependency or supplier is to be adopted under the existing PUI89 policy.
- Do not infer country of origin from a brand headquarters, reseller, hosting location or marketing statement; assess actual ownership, control, manufacturing and upstream dependencies.
- No paid cloud, GPU, API, subscription, hardware purchase or supplier commitment without separate Founder approval.
- No pretrained weights or dataset use for training until the applicable PUI89 licence, provenance, privacy, security and training-approval gates pass.

## 3. Programme A — PUI89 Global Vehicle Platform

### 3.1 Platform mission

Define a reusable, modular vehicle technology foundation that PUI89 can own, validate and evolve across future vehicle programmes. The platform should support multiple vehicle configurations only where engineering evidence demonstrates safe and economically viable reuse.

The platform is not yet a selected chassis, dimensional package, powertrain, electronic architecture or production design.

### 3.2 Platform workstreams

| Workstream | Required outputs | Current status |
|---|---|---|
| Vehicle architecture | Mission profiles, package envelope, architecture trade studies, interfaces | SPECIFIED / selection open |
| Body and structure | Body concept alternatives, load cases, material/process studies, structural requirements | SPECIFIED / unverified |
| Chassis and suspension | Layout alternatives, kinematics targets, durability and serviceability requirements | SPECIFIED / unverified |
| Powertrain integration | HEV topology, RWD/e-AWD trade study, energy and thermal interfaces | RESEARCH BASELINE / components unselected |
| Electrical/electronic architecture | Power distribution, networks, compute, diagnostics and cybersecurity interfaces | SPECIFIED / detailed design open |
| Software platform | Software lifecycle, diagnostics, update integrity, logging and interface contracts | SPECIFIED / implementation evidence required |
| AI and Physical Intelligence | Shared AI Core interfaces, advisory functions, uncertainty and abstention contracts | SPECIFIED / model evidence required |
| Safety engineering | Hazard analysis, safety requirements, independence and verification plans | REQUIRED / safety case open |
| Manufacturing and service | Design-for-manufacture, repair, service access, quality and traceability | REQUIRED / partner-neutral |
| Compliance | Target-market regulatory applicability and homologation matrix | REQUIRED / market scope open |
| IP and supply chain | Ownership, licence, origin/control and supplier evidence registers | REQUIRED / ongoing |

### 3.3 Architecture selection policy

Do not select ladder-frame, unibody/monocoque, skateboard, body-on-frame or another architecture by brand preference or visual comparison alone.

Conduct a documented trade study covering:

- Occupant protection, crash load paths and structural stiffness.
- Vehicle mass, centre of gravity, axle loads and payload.
- Suspension packaging, articulation, handling and ride.
- HEV packaging, exhaust, fuel system, high-voltage battery and thermal management.
- All-terrain mission profile, underbody protection and recovery loads.
- Transformable cabin packaging and parked-use loads.
- Corrosion, water exposure, repairability and service access.
- Manufacturing processes, tooling burden, supplier independence and lifecycle cost.
- Applicable regulations and testability in each target market.

Architecture selection requires traceable evidence, a risk review and explicit Founder approval. Until then, alternatives remain OPEN.

## 4. Programme B — PUI89 AI Global SUV

### 4.1 Product direction

The first vehicle programme is the **PUI89 AI Global SUV**, intended as a premium, five-seat, global-market all-terrain SUV with:

- Petrol Full Hybrid Electric Vehicle (Full HEV); no external plug-in charging requirement.
- RWD-first evaluation baseline.
- RWD and electric AWD (e-AWD) comparison where technically justified.
- Everyday road comfort and a defined all-terrain mission envelope.
- PUI89 AI and Physical Intelligence for evidence-based driver advisories.
- A transformable living-cabin research direction for parked use only, subject to structural, occupant-safety and regulatory feasibility.

This is a product direction, not a selected production design or a verified capability.

### 4.2 Current powertrain research baseline

Carry forward the existing PUI89 research direction without silently changing candidate status:

- **2.0 L petrol Full HEV, RWD:** preferred evaluation baseline.
- **2.5 L petrol Full HEV:** comparative candidate.
- Series/parallel topology, engine aspiration, motor configuration, transmission, battery, output, torque, efficiency, emissions and supplier remain subject to evidence and the controlled powertrain specification.
- RWD-first is a study baseline; e-AWD remains a comparative option.
- No engine, motor, battery, transmission, supplier or component is approved for purchase or production.

Full HEV means the vehicle can propel itself using electric motor power under defined operating conditions without external charging. It is not a mild hybrid, PHEV or BEV.

### 4.3 Product requirements and open decisions

| Area | Programme direction | Evidence still required |
|---|---|---|
| Seating | Five-seat product target | Reconcile all legacy documents and verify package, restraints and occupant protection |
| Vehicle class | Medium-size global SUV concept | Target-market and package study |
| Driveline | RWD-first; compare e-AWD | Traction, mass, efficiency, thermal and durability trade study |
| Powertrain | Petrol Full HEV | Controlled comparison, packaging and safety analysis |
| Water exposure | 700 mm wading objective only | Dedicated component and whole-vehicle validation; never a safe-entry claim |
| All-terrain | Urban, highway, rural and selected rough-road use | Quantified terrain/load/speed/tyre test envelope |
| Cabin transformation | Parked-only lower/upper rest configuration research | Structural, roof-load, rollover, egress, restraint, fire/CO and interlock validation |
| AI | Advisory and driver-support functions | Data rights, model evaluation, HMI, fault response and independent safety review |
| Driving authority | Human driver retains control | No AI steering, throttle, braking or propulsion authority |

**Document reconciliation status:** the main-branch Master Engineering Specification v2 currently states four occupants, while the existing SUV Requirements Traceability & DVP&R already states five seats. This implementation branch proposes updating the master specification to five occupants and explicitly retaining package, restraint, airbag and occupant-protection validation as open requirements. The proposed correction is not effective on main until this Draft PR is reviewed and merged. Do not claim five-seat capability before validation.

### 4.4 All-terrain and water safety

Define measurable test conditions for road surface, grade, cross-slope, payload, speed, tyre, ambient temperature, traction and recovery.

The 700 mm water-wading value is a research objective only. Before any claim, qualified engineering must assess and test air intake, exhaust, fuel system, HV isolation, battery enclosure, connectors, harnesses, cooling, pressure equalisation, sealing, buoyancy/stability, braking, corrosion, recovery and post-immersion inspection.

When depth, current, roadbed or passability is unknown, the advisory must state **UNKNOWN — DO NOT ENTER**. A camera or AI estimate must never certify a water crossing as safe.

### 4.5 Transformable living cabin

The lower and upper rest configurations are for parked use only. They must not create unapproved passenger seating or permit travel while occupants are lying down.

Engineering must assess roof/body load paths, centre-of-gravity shift, rollover, wind load, roof height, water sealing, safe access, fall prevention, fire/smoke/CO, ventilation, condensation, emergency egress and manual release. Moving-vehicle deployment and occupancy must be prevented by appropriately engineered physical interlocks. No cutting or weakening of pillars, roof rails, safety cell or restraint anchorages without qualified structural and homologation review.

### 4.6 AI and vehicle control boundary

PUI89 AI may provide evidence-linked, uncertainty-aware, advisory observations for terrain, road hazards, water-on-road, obstacles, vehicle health, thermal/energy insights and cabin environment.

AI must abstain when inputs are missing, stale, obscured, contradictory, uncalibrated or outside the validated operating envelope. It must not command steering, throttle, brakes, gear selection, propulsion, roof mechanisms or other actuators. Safety-critical vehicle controls remain independently engineered, deterministic and subject to applicable safety processes.

## 5. Shared PUI89 technology and AI Core

Use the existing PUI89 Shared AI Core as common infrastructure. Do not create a duplicate SUV-only AI foundation or count the Shared AI Core as another product.

Integration requirements:

1. Use versioned canonical observation, world-state, proposal and failure-report contracts already established by PUI89.
2. Keep vehicle-specific sensors, calibration, units, timestamps and provenance explicit.
3. Separate perception/reasoning from safety-critical actuation and control.
4. Require uncertainty, out-of-distribution handling, abstention and fault reporting.
5. Keep privacy controls local-first and preserve physical camera/microphone privacy controls required by PUI89 standards.
6. Use deterministic, reproducible software tests and synthetic fixtures for software contracts only.
7. Do not treat synthetic fixtures as real-world training data or physical validation.
8. Do not claim a model is trained, evaluated or validated without run artefacts, datasets, metrics, test definitions and review records.

Candidate AI capabilities are research work packages, not installed product features: surround perception, obstacle/Vulnerable Road User awareness, road-surface and terrain understanding, temporal hazard context, sensor fusion, water-hazard uncertainty, vehicle-health anomaly support, energy insights and driver-facing explanation.

## 6. International partnership model

Target partnership roles are strategic hypotheses, not confirmed agreements:

| Geography | Potential contribution to evaluate |
|---|---|
| Thailand | Headquarters, programme ownership, integration, local engineering and industrial ecosystem |
| Germany | Vehicle engineering, chassis, safety, validation and industrial systems |
| Japan | Automotive sensors, electronics, components and manufacturing quality |
| United States | AI, robotics, software and advanced engineering |
| Switzerland | Precision engineering, automation and robotics |

Evaluate each organisation and supplier individually for technical competence, commercial rights, actual ownership/control, manufacturing origin, upstream dependencies, quality systems, cybersecurity, export restrictions, service support and financial viability. Geography alone is not an approval criterion.

## 7. Integrated implementation roadmap

Timing is indicative planning only. Work may proceed in parallel when dependencies, competent engineering review and approval gates allow.

| Phase | Indicative window | Platform outputs | SUV outputs | Exit evidence |
|---|---:|---|---|---|
| 0 — Programme control | Weeks 0–2 | Platform charter, ownership/IP register, decision log | Product charter, document conflict register | Founder-approved scope and governance |
| 1 — Requirements | Weeks 2–6 | Reusable requirements and interface catalogue | Five-seat SUV PRD, mission profiles, measurable targets | G0 requirements review |
| 2 — Research and trade studies | Weeks 4–12 | Chassis/body/electrical architecture alternatives | 2.0/2.5 L Full HEV, RWD/e-AWD, cabin and terrain studies | Evidence-based options and risks |
| 3 — Feasibility | Months 3–6 | Packaging, mass, load, thermal, safety and serviceability models | Vehicle package, axle-load/mass budget, powertrain/cabin feasibility | G1 architecture recommendation |
| 4 — Detailed engineering | Months 6–12 | Controlled interfaces, CAD requirements, platform design package | Product CAD, drawings, BOM baseline and verification plans | G2/G3 design review |
| 5 — Prototype readiness | Months 12–18 | Platform integration and supplier-neutral manufacturing package | Prototype configuration, build plan, hazard controls and budget proposal | Separate Founder prototype authorization |
| 6 — Prototype and verification | Months 18–24+ | Platform-level bench/integration evidence | Qualified prototype, test reports, corrective actions | G4/G5 evidence review |
| 7 — Production and market readiness | After validation | Reusable platform release package | Homologation, manufacturing quality, service and launch package | G6/G7 explicit release approvals |

No schedule milestone authorizes expenditure, supplier nomination, prototype construction, public-road testing or market release by itself.

## 8. Work-package backlog and ownership

| ID | Work package | Lead role | Dependency / gate |
|---|---|---|---|
| VP-01 | Platform requirements and reusable interface catalogue | Product Owner | G0 |
| VP-02 | Chassis/body architecture trade study | Technology Leader + qualified engineer | VP-01 |
| VP-03 | Mass, payload, centre-of-gravity and axle-load model | Qualified vehicle engineer | VP-01 |
| VP-04 | Electrical/electronic and software architecture | Technology Leader | VP-01 |
| VP-05 | Platform safety, cybersecurity and compliance framework | Qualified specialists | VP-01 |
| SUV-01 | Five-seat SUV PRD and legacy document reconciliation | Product Owner | G0 |
| SUV-02 | Full HEV 2.0 L / 2.5 L comparative study | Researcher + qualified powertrain engineer | SUV-01 |
| SUV-03 | RWD / e-AWD integration trade study | Technology Leader + qualified engineer | SUV-02 |
| SUV-04 | All-terrain mission and 700 mm water-exposure validation plan | Researcher + safety engineer | SUV-01 |
| SUV-05 | Parked-only transformable cabin feasibility | Product Owner + body/structural engineer | SUV-01 |
| SUV-06 | Shared AI Core advisory integration requirements | Technology Leader | VP-04 |
| SUV-07 | Global regulatory and homologation matrix | Qualified compliance specialist | SUV-01 |
| GOV-01 | IP, commercial licence and origin/control screening | Founder / delegated reviewer | Continuous |
| GOV-02 | Partner due diligence and contract templates | Founder / legal reviewer | G0 |
| GOV-03 | Evidence, risk, change and decision registers | Programme Owner | Continuous |

Role labels identify responsibility, not evidence that a qualified engineer or external partner has been appointed.

## 9. Verification, safety and release gates

| Gate | Minimum evidence | Authority |
|---|---|---|
| G0 — Requirements | Approved requirements, assumptions, target markets, hazards and traceability | Founder |
| G1 — Technology/rights | Commercial rights, provenance, origin/control, security and IP review | Founder/delegated reviewer |
| G2 — Architecture | Trade study, mass/packaging/thermal analysis, hazard review and rationale | Founder + qualified engineering review |
| G3 — Detailed design | Controlled CAD/drawings/interfaces/BOM, calculations and verification plan | Founder + qualified design authority |
| G4 — Prototype authorization | Approved budget, competent build team, configuration, risk assessment and test plan | Explicit Founder approval |
| G5 — Verification/validation | Traceable bench and vehicle test results, fault closure and independent review | Qualified engineering authority + Founder |
| G6 — Production readiness | Manufacturing process, quality controls, service, supply chain and conformity evidence | Founder + manufacturing/compliance authorities |
| G7 — Market release | Applicable type approvals, legal obligations, warranty/service and market release record | Explicit Founder approval |

A document, CAD model, simulation, software test or AI benchmark cannot substitute for physical vehicle validation or regulatory approval.

## 10. Evidence and reporting vocabulary

Use these states consistently:

- **PROPOSED:** candidate direction awaiting review.
- **DOCUMENTED / SPECIFIED:** written requirements or design intent exists.
- **IMPLEMENTED:** a software or controlled-document change exists in a traceable revision.
- **SIMULATED:** a defined simulation was executed with recorded inputs and outputs.
- **SOFTWARE-TESTED:** identified software tests ran and results are recorded.
- **BENCH-TESTED:** a physical subsystem test was performed with equipment and calibrated evidence.
- **FIELD-TESTED:** a defined controlled field test was performed and recorded.
- **VALIDATED:** requirements were demonstrated under approved representative conditions with reviewed evidence.
- **CERTIFIED / APPROVED:** applicable independent or regulatory approval is documented.
- **NOT YET VERIFIED:** evidence is absent, incomplete or not reviewed.

Never use a progress percentage without a defined denominator, evidence links and a dated status owner.

## 11. Current baseline and next actions

At creation of this programme document:

- Programme decision to develop both platform and SUV: **APPROVED AS STRATEGIC DIRECTION**.
- Programme roadmap and governance: **DOCUMENTED**.
- Vehicle platform architecture: **NOT SELECTED**.
- Five-seat specification: **PROGRAMME TARGET; legacy document reconciliation OPEN**.
- Full HEV: **RESEARCH BASELINE; components and supplier NOT SELECTED**.
- RWD-first/e-AWD comparison: **RESEARCH DIRECTION; NOT VERIFIED**.
- 700 mm water wading: **UNVERIFIED OBJECTIVE ONLY**.
- Physical prototype, vehicle integration and physical validation: **NOT YET PERFORMED / NOT EVIDENCED BY THIS DOCUMENT**.
- Manufacturing partner, purchase, budget and production authorisation: **NOT APPROVED**.

Immediate next actions:

1. Review this programme document against the open Full HEV powertrain specification and unified SUV architecture PR.
2. Reconcile five-seat versus four-occupant wording in the controlled master specification.
3. Link the programme document from the English and Thai product documentation after review.
4. Build a requirements traceability matrix linking platform and SUV work packages to evidence and gates.
5. Prepare a platform architecture trade-study template without selecting a chassis prematurely.
6. Keep all changes in a Draft PR until Founder review; do not merge or deploy.

## 12. Related controlled documents

- [Master Engineering Specification v2](MASTER_ENGINEERING_SPEC_V2.md)
- [Full HEV Powertrain Engineering Specification v1.0](PUI89_FULL_HEV_POWERTRAIN_ENGINEERING_SPECIFICATION_V1.0.md) — proposed in the open powertrain PR; confirm path after review/merge.
- [SUV Requirements Traceability and DVPR v1.0](PUI89_SUV_REQUIREMENTS_TRACEABILITY_DVPR_V1.0.md)
- [Global Vehicle Platform Architecture Trade Study Template v1.0](PUI89_GLOBAL_VEHICLE_PLATFORM_ARCHITECTURE_TRADE_STUDY_TEMPLATE_V1.0.md) — blank template; no weights approved and no architecture scored or selected.
- [SUV Automotive AI Compute and Sensor Architecture v1.0](SUV_AUTOMOTIVE_AI_COMPUTE_AND_SENSOR_ARCHITECTURE_V1.0.md)
- [Shared AI Core Integration v0.1](SHARED_AI_CORE_INTEGRATION_V0.1.md)
- [Safety Case](SAFETY_CASE.md)
- [Threat Model](THREAT_MODEL.md)

---

## ภาษาไทย — สรุปการตัดสินใจและขอบเขตโครงการ

PUI89 จะพัฒนา **แพลตฟอร์มยานยนต์ PUI89 Global Vehicle Platform** และ **รถยนต์รุ่นแรก PUI89 AI Global SUV** ควบคู่กัน โดยแพลตฟอร์มเป็นทรัพย์สินทางเทคโนโลยีที่นำกลับมาใช้ได้ในอนาคต ส่วน SUV เป็นผลิตภัณฑ์แรกที่ใช้พิสูจน์แนวทางดังกล่าว

### หลักการสำคัญ

- PUI89 เป็นเจ้าของแบรนด์ สถาปัตยกรรม เทคโนโลยี และทรัพย์สินทางปัญญาตามสิทธิที่จัดทำและบันทึกไว้อย่างถูกต้อง
- พันธมิตรต่างประเทศสามารถร่วมวิจัย ออกแบบ ผลิต หรือให้สิทธิใช้เทคโนโลยีได้ตามสัญญา โดยไม่ถือว่าได้รับกรรมสิทธิ์ใน IP หลักของ PUI89 โดยอัตโนมัติ
- ใช้ระบบเบนซิน Full HEV เป็นแนวทางศึกษา โดย 2.0 ลิตร RWD เป็นฐานเปรียบเทียบ และ 2.5 ลิตรเป็นตัวเลือกศึกษาเพิ่มเติม ยังไม่มีการเลือกชิ้นส่วนหรือผู้ผลิต
- ศึกษา RWD และ e-AWD โดยใช้หลักฐานทางวิศวกรรม ไม่เลือกโครงสร้างแชสซีล่วงหน้า
- SUV มีเป้าหมาย 5 ที่นั่ง แต่ต้องแก้ไขเอกสารเดิมที่ยังระบุ 4 ที่นั่งให้สอดคล้องกันก่อนตรึงแบบ
- เป้าหมายลุยน้ำ 700 มม. เป็นเป้าหมายวิจัยที่ยังไม่ผ่านการทดสอบ ไม่ใช่คำรับรองความสามารถหรือคำแนะนำให้ขับลงน้ำ
- ห้องโดยสารปรับเป็นพื้นที่พัก/นอนได้เฉพาะขณะจอด ต้องมีการตรวจสอบโครงสร้าง ความปลอดภัย และระบบป้องกันการใช้งานขณะรถเคลื่อนที่
- AI ทำหน้าที่รับรู้ วิเคราะห์ และแจ้งเตือนผู้ขับขี่เท่านั้น ไม่สั่งพวงมาลัย คันเร่ง เบรก หรือระบบขับเคลื่อน
- ต้องผ่านการตรวจสอบสิทธิการค้า แหล่งที่มา ความเป็นส่วนตัว ความปลอดภัย และข้อจำกัดประเทศต้นทาง/ผู้ควบคุมตามนโยบาย PUI89
- ห้ามจัดซื้อ ใช้บริการแบบมีค่าใช้จ่าย แต่งตั้งผู้ผลิต สร้างต้นแบบ หรือเริ่มทดสอบจริงโดยไม่มีการอนุมัติแยกจาก Founder

### สถานะ

เอกสารนี้เป็น **DOCUMENTED** สำหรับกลยุทธ์และแผนงานเท่านั้น ยังไม่ใช่การเลือกแพลตฟอร์มที่เสร็จสมบูรณ์ ไม่มีการสร้างรถต้นแบบ ไม่มีผลทดสอบทางกายภาพ และไม่มีการรับรองตามกฎหมาย

การเปลี่ยนแปลงทั้งหมดต้องอยู่ใน Draft Pull Request เพื่อให้ Founder ตรวจสอบก่อน ห้ามแก้ไข main โดยตรง ห้าม merge และห้าม deploy โดยไม่ได้รับอนุมัติ
