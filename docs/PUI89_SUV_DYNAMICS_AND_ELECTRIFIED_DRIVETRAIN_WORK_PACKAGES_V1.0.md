# PUI89 AI Global SUV — Vehicle Dynamics & Electrified Drivetrain Engineering Work Packages v1.0

**Document ID:** PUI89-SUV-DYN-EPOWER-WP-001  
**Date:** 2026-12-17  
**Status:** DOCUMENTED / SPECIFIED — implementation and verification not yet claimed  
**Programme:** PUI89 AI Global SUV  
**Decision compatibility:** Series 1 petrol-primary RWD Full HEV first; future E-AWD Full HEV only after separate feasibility and approval.

## 1. Purpose

This document converts five approved engineering directions into bounded, testable work packages:

- **SUV-D01 — Intelligent Torque Distribution**
- **SUV-D02 — Predictive Vehicle Dynamics**
- **SUV-D03 — Battery & Motor Thermal Intelligence**
- **SUV-D04 — Adaptive Regenerative Braking**
- **SUV-D05 — Terrain-Aware Energy Optimization**

These are vehicle-engineering research packages, not five additional AI products or a second AI platform. They reuse the existing SUV Five Intelligence Workstreams (WS-01–WS-05) and PUI89 Shared AI Core. The BMW M electric-vehicle programme is an external benchmark for studying integrated vehicle dynamics, multi-motor torque coordination and thermal engineering; no BMW proprietary design, software, calibration, component or performance claim is adopted.

## 2. Binding architecture and safety constraints

1. **Series 1 remains RWD petrol-primary Full HEV.** Do not change it to BEV, PHEV or four-motor electric propulsion.
2. **Future E-AWD is a conditional derivative.** A front e-axle or multi-motor topology is a study option only; no motor, inverter, battery, supplier or control architecture is selected.
3. **AI is advisory and read-only.** PUI89 AI must not issue torque, throttle, steering, friction-brake, regenerative-brake, gear, charging, BMS, contactor, high-voltage isolation or other actuator commands.
4. **OEM control independence:** production-intent powertrain, ABS, ESC, brake-by-wire, BMS and thermal-protection controllers (if any) must remain independent of PUI89 AI. Their safety authority cannot be replaced, bypassed or tuned by an AI model.
5. Missing, stale, implausible, contradictory or out-of-domain data must produce UNKNOWN / DEGRADED / ABSTAIN, never a fabricated safe state.
6. AI predictions are not ground truth. Synthetic ground truth must come from deterministic equations, simulator internal state, explicit parameters or injected faults. No human annotation or pseudo-labels.
7. Synthetic/simulated evidence and real measured evidence must remain separate and carry provenance, units, timestamps, configuration, code version and uncertainty.
8. Zero-cost first: local/offline Python and open-source tools; no paid API, cloud/GPU, subscription, purchase, Kaggle or paid service.
9. Preserve the zero-China-dependence requirement for hardware, sensors, compute, AI models/weights, infrastructure and platform dependencies. Any future technology or supplier requires origin, control, security, rights and supportability screening.
10. No unapproved GitHub Actions, merges, deployments, purchases, vehicle connections or physical tests.

## 3. Work package specifications

### SUV-D01 — Intelligent Torque Distribution

**Purpose:** Compare deterministic torque-allocation strategies for the current RWD Full HEV baseline and a future, conditional E-AWD variant.

**Research scope**
- Establish the RWD reference case before modelling any additional driven axle.
- For a future E-AWD study, evaluate front/rear axle torque allocation under declared limits for tyre-road friction, estimated normal load, axle capability, thermal derating and energy availability.
- Compare transparent baselines: fixed split, load-informed split and traction-limited split.
- Evaluate sensitivity to split error, friction uncertainty, asymmetric grip and loss of one drive unit.
- Record feasibility and packaging dependencies; do not assume four motors or independent wheel motors.

**Inputs:** simulator vehicle mass and axle loads; wheel radius; speed; longitudinal/lateral acceleration; road grade; friction coefficient scenarios; available axle torque limits; temperature/derating state; battery power limit; uncertainty and signal freshness.

**Outputs:** offline simulated axle-torque allocation, traction utilisation, wheel-slip proxy, energy estimate, constraint violations and an explanation of the limiting factor. Outputs are analysis artefacts only, not actuator requests.

**Ground truth:** simulator states and deterministic tyre/vehicle equations. Friction values are scenario assumptions, not sensed real-road truth.

**Metrics:** traction-constraint violation count; wheel-slip proxy error; yaw/longitudinal response error; energy per scenario; constraint satisfaction rate; sensitivity to friction/load uncertainty; deterministic reproducibility.

**Acceptance:** RWD baseline reproduced; E-AWD remains explicitly conditional; no unsafe torque allocation in the declared simulation envelope; out-of-envelope cases abstain; all assumptions and parameter ranges traceable.

### SUV-D02 — Predictive Vehicle Dynamics

**Purpose:** Estimate and explain vehicle-stability and ride-related risk indicators from simulated or authorised read-only observations, supporting driver awareness.

**Research scope**
- Model longitudinal/lateral acceleration, yaw rate, sideslip proxy, roll/pitch proxy, wheel-slip indicators and road-input disturbance.
- Evaluate prediction horizon and uncertainty under changing speed, curvature, grade, surface grip and payload assumptions.
- Produce driver-facing advisory categories only; do not steer, brake, throttle or alter suspension.
- Preserve OEM ABS/ESC and stability-control independence.

**Inputs:** simulator vehicle state; speed; steering-angle observation only if authorised/read-only; IMU/yaw observations; road curvature/grade; tyre and load assumptions; timestamps, calibration and uncertainty.

**Outputs:** predicted state ranges, stability-risk indicators, confidence/coverage, reasons for abstention and a non-actuating driver advisory.

**Ground truth:** simulator internal state and deterministic vehicle-dynamics equations. No claim of measured vehicle stability or human comfort.

**Metrics:** yaw-rate and lateral-acceleration MAE/RMSE; sideslip/roll proxy error; event detection precision/recall; prediction-horizon degradation; calibration; false-alert rate; abstention quality.

**Acceptance:** correct units/sign conventions; bounded prediction error on declared synthetic scenarios; stale/conflicting sensor cases degrade safely; no actuator interface or control output exists.

### SUV-D03 — Battery & Motor Thermal Intelligence

**Purpose:** Study thermal behaviour and diagnostic observability for a Full HEV traction battery, e-motor, inverter and cooling-loop concepts.

**Research scope**
- Use simplified, documented lumped-parameter thermal models before detailed models or hardware data exist.
- Simulate ambient temperature, load cycles, heat generation, cooling response, sensor bias/dropout, blocked-flow proxy and derating scenarios.
- Track temperature estimates and uncertainty; distinguish cell/module, motor, inverter and coolant nodes where model fidelity supports it.
- Carry forward existing battery flood protection, isolation, water-ingress detection, serviceability and emergency-mobility requirements.
- Treat thermal runaway, propagation, immersion and crash behaviour as specialist safety topics requiring qualified design and independent physical validation; a simplified model cannot certify them.

**Inputs:** synthetic current/power profiles; ambient temperature; thermal capacitance/resistance assumptions; cooling-flow proxy; component losses; sensor-health state; simulated fault injections.

**Outputs:** simulated temperatures, temperature-rise estimates, thermal-balance residual, anomaly hypotheses, uncertainty and advisory maintenance/risk notes.

**Ground truth:** simulator state and energy/thermal balance equations. Synthetic temperatures are not physical measurements; synthetic SOH is not real battery life.

**Metrics:** temperature MAE/RMSE; energy/thermal-balance residual; threshold-event precision/recall; detection delay; sensor-fault detection; uncertainty calibration; robustness to parameter variation.

**Acceptance:** energy/thermal balance checks pass within declared numerical tolerance; sensor faults are surfaced; no BMS, contactor, charging, isolation or cooling-actuator commands; no fire-safety or battery-life claim.

### SUV-D04 — Adaptive Regenerative Braking

**Purpose:** Compare energy-recovery and brake-blending concepts in simulation while preserving conventional friction-brake capability and OEM safety authority.

**Research scope**
- Model deceleration demand, motor regeneration capability, battery charge-acceptance limits, speed dependence and traction limits.
- Compare coast/regeneration/friction-brake energy flows using declared assumptions.
- Evaluate low-SOC, cold/hot battery, high-SOC, low-grip, split-grip and regenerative-system-unavailable scenarios.
- Consider brake feel, transition smoothness and ABS/ESC coordination as vehicle-level engineering requirements, not AI outputs.
- PUI89 AI may estimate or explain energy-recovery opportunities offline; it must not request or modulate braking or regeneration.

**Inputs:** synthetic speed/deceleration traces; vehicle mass; wheel radius; motor/generator efficiency map assumptions; battery charge-power limit; SOC and temperature simulator state; friction and wheel-slip scenarios.

**Outputs:** simulated recovered energy, friction-brake energy share, deceleration tracking error, constraint violations and scenario explanation. No live brake command.

**Ground truth:** deterministic kinetic-energy balance and simulator state.

**Metrics:** energy-balance residual; deceleration tracking error; constraint violations; recovered-energy estimate error; transition discontinuity proxy; robustness to unavailable regeneration and battery charge-limit changes.

**Acceptance:** friction braking remains available in every simulated fault case; no regenerative or friction-brake command path; energy balance closes within tolerance; unsupported states abstain. Actual brake performance requires qualified vehicle tests.

### SUV-D05 — Terrain-Aware Energy Optimization

**Purpose:** Compare relative energy demand and operating margins across road and terrain contexts without claiming that a route is safe or changing vehicle controls.

**Research scope**
- Estimate relative traction/energy demand from grade, rolling resistance, surface roughness proxy, speed profile, vehicle mass and ambient conditions.
- Compare route and operating scenarios for urban, highway, wet, gravel, rough-road and steep-grade cases.
- Reuse existing flood-risk advisory logic; unknown water depth, current or passability must remain **UNKNOWN — DO NOT ENTER**.
- Report energy and uncertainty trade-offs; avoid guaranteeing fuel savings, traction or passability.

**Inputs:** synthetic route graph; distance/elevation/grade; speed and stop-start profile; surface/roughness parameters; ambient conditions; WS-01 energy model; WS-02 thermal constraints; existing road/flood risk outputs where validated.

**Outputs:** relative energy-demand estimate, uncertainty interval, scenario ranking, dominant factors and unavailable/abstain status.

**Ground truth:** known synthetic route geometry and deterministic energy/rolling-resistance calculations. Real map, weather or road data requires separate source-level rights and provenance approval.

**Metrics:** energy-estimation MAE/RMSE; route-ranking consistency; grade/surface sensitivity; energy-balance residual; uncertainty calibration; abstention quality for missing or hazardous context.

**Acceptance:** energy estimates are traceable to assumptions; unknown flood conditions never become a passable recommendation; no autonomous navigation or powertrain command; route comparisons are labelled simulation-only.

## 4. Crosswalk to existing SUV intelligence workstreams

Do not create duplicate AI workstreams. Use the existing 2027 programme as follows:

| New engineering package | Primary existing workstream | Supporting workstream |
|---|---|---|
| SUV-D01 Torque distribution | WS-01 HEV Energy Intelligence | WS-04 Vehicle Digital Twin |
| SUV-D02 Predictive dynamics | WS-03 Ride Comfort Intelligence | WS-04 Vehicle Digital Twin |
| SUV-D03 Battery & motor thermal | WS-02 Battery & Thermal Intelligence | WS-04 Vehicle Digital Twin |
| SUV-D04 Regenerative braking | WS-01 HEV Energy Intelligence | WS-02 Battery & Thermal Intelligence |
| SUV-D05 Terrain energy optimization | WS-05 Predictive Route & Energy Advisor | WS-01 HEV Energy Intelligence; WS-03 Ride Comfort |

The new D01–D05 identifiers are engineering requirement packages, not new Shared AI Core capability families and not five additional products.

## 5. Common data and evidence contract

Each simulation run must record:
- package ID, scenario ID, fixed random seed and run ID;
- source class: SYNTHETIC / SIMULATED / REAL_MEASURED;
- model equations, parameter values, units and parameter provenance;
- code commit, dependency versions and execution environment;
- input/output timestamps or simulation time;
- ground-truth method and numerical tolerance;
- uncertainty, calibration and sensor-health state;
- status: VALID / DEGRADED / UNKNOWN / ABSTAIN;
- metric definitions, evaluation split and known limitations.

Keep synthetic and physical evidence in separate directories and reports. Never promote model predictions to ground truth. Do not add a physical-data training gate until exact file-level rights, privacy, provenance and commercial AI-training rights are approved.

## 6. Free-first implementation sequence

1. **Specification baseline:** review this document against the Full HEV specification, RWD-first decision, existing WS-01–WS-05 and Shared AI Core contracts.
2. **Deterministic models:** implement small, unit-tested Python models for energy balance, vehicle dynamics proxies, lumped thermal response and regenerative energy balance. No external hardware or paid dependency.
3. **Synthetic scenario generator:** generate fixed-seed nominal, boundary, fault and out-of-domain cases with deterministic ground truth.
4. **Validation:** test units, sign conventions, conservation/balance equations, bounds, fault handling, uncertainty and reproducibility.
5. **Independent review:** compare assumptions and safety boundaries with qualified automotive engineering references before any vehicle-specific numerical design.
6. **Physical-data/hardware gate:** separately approved only after rights, sourcing, electrical safety, vehicle interface, warranty/legal, cybersecurity and qualified engineering review.

## 7. Verification matrix

| ID | Minimum software verification | Physical evidence still required |
|---|---|---|
| D01 | RWD baseline; torque-limit and friction-boundary tests; E-AWD conditional topology tests | Tyre, axle, e-drive, thermal, durability and closed-course validation |
| D02 | Equation/unit tests; yaw/lateral response scenarios; stale/conflicting sensor tests | Instrumented vehicle tests and qualified handling/safety review |
| D03 | Thermal-balance tests; sensor bias/dropout; cooling degradation cases | Cell/pack/motor/inverter bench tests, abuse and safety validation |
| D04 | Energy conservation; charge-acceptance limits; regeneration-loss and friction-fallback cases | Brake dynamometer, ABS/ESC integration, environmental and vehicle tests |
| D05 | Grade/rolling-resistance cases; route ranking; flood-unknown abstention | Controlled route energy tests and validated road/flood data |

**No software simulation can substitute for crash testing, homologation, high-voltage qualification, brake certification, battery abuse testing or physical vehicle validation.**

## 8. Status at creation

| Item | Status |
|---|---|
| Founder direction to study D01–D05 | APPROVED |
| Engineering scope and safety boundaries | DOCUMENTED in this proposal |
| Python models | IMPLEMENTED — deterministic screening models in `pui89_car/suv_dynamics.py` |
| Unit tests | 15/15 PASS — local standard-library `unittest`, 2026-12-17 |
| Synthetic benchmark report / scenario dataset | NOT YET GENERATED |
| Shared AI Core conformance | NOT YET VERIFIED |
| Physical hardware / vehicle integration | NOT STARTED |
| Vehicle, safety and regulatory validation | NOT STARTED |

This document authorises documentation and free-first software research planning only. It does not select components, freeze a vehicle design, authorise procurement, connect to a vehicle, command an actuator, approve public-road testing, or establish product readiness.

---

# ภาษาไทย

## 1. วัตถุประสงค์

เอกสารนี้แปลงทิศทางวิศวกรรม 5 ด้านที่ได้รับอนุมัติให้เป็นชุดงานที่กำหนดขอบเขตและตรวจสอบได้ ได้แก่

- **SUV-D01 — การกระจายแรงบิดอัจฉริยะ (Intelligent Torque Distribution)**
- **SUV-D02 — การคาดการณ์พลวัตของรถ (Predictive Vehicle Dynamics)**
- **SUV-D03 — ความฉลาดด้านความร้อนของแบตเตอรี่และมอเตอร์ (Battery & Motor Thermal Intelligence)**
- **SUV-D04 — การจัดการพลังงานเบรกกลับคืน (Adaptive Regenerative Braking)**
- **SUV-D05 — การเพิ่มประสิทธิภาพพลังงานตามสภาพเส้นทาง (Terrain-Aware Energy Optimization)**

ทั้งห้านี้เป็นชุดข้อกำหนดวิศวกรรมยานยนต์ ไม่ใช่ผลิตภัณฑ์ AI ใหม่ 5 รายการ และไม่ใช่ AI Platform แยกต่างหาก โดยนำไปเชื่อมกับ 5 Intelligence Workstreams (WS-01–WS-05) ที่มีอยู่ และ PUI89 Shared AI Core

BMW M รถไฟฟ้าเป็น Benchmark ภายนอกสำหรับศึกษาแนวคิดการรวมระบบพลวัต การประสานแรงบิดหลายมอเตอร์ และวิศวกรรมความร้อนเท่านั้น ไม่ได้นำแบบออกแบบ ซอฟต์แวร์ ค่าปรับเทียบ ชิ้นส่วน หรือข้อกล่าวอ้างสมรรถนะที่เป็นกรรมสิทธิ์มาใช้

## 2. ข้อกำหนดสถาปัตยกรรมและความปลอดภัยที่ต้องรักษา

1. **Series 1 ยังคงเป็น Full HEV ใช้น้ำมันเป็นหลัก ขับเคลื่อนล้อหลัง (RWD) ก่อน** ห้ามเปลี่ยนเป็น BEV, PHEV หรือระบบขับเคลื่อนไฟฟ้า 4 มอเตอร์
2. **E-AWD เป็นรุ่นต่อยอดในอนาคตแบบมีเงื่อนไข** มอเตอร์เพลาหน้าหรือระบบหลายมอเตอร์เป็นเพียงตัวเลือกเพื่อศึกษา ยังไม่มีการเลือกมอเตอร์ อินเวอร์เตอร์ แบตเตอรี่ ซัพพลายเออร์ หรือสถาปัตยกรรมควบคุม
3. **PUI89 AI ทำหน้าที่ให้คำแนะนำและอ่านข้อมูลเท่านั้น** ห้ามส่งคำสั่งแรงบิด คันเร่ง พวงมาลัย เบรกแบบเสียดทาน เบรกชาร์จกลับ เกียร์ การชาร์จ BMS คอนแทคเตอร์ ระบบแยกไฟฟ้าแรงดันสูง หรือแอคชูเอเตอร์อื่น
4. **ระบบควบคุม OEM ต้องเป็นอิสระ:** ระบบ Powertrain, ABS, ESC, Brake-by-wire, BMS และระบบป้องกันความร้อนต้องไม่ถูกแทนที่ ข้าม หรือปรับโดย AI
5. ข้อมูลขาดหาย เก่า ไม่น่าเชื่อถือ ขัดแย้ง หรืออยู่นอกขอบเขต ต้องรายงาน UNKNOWN / DEGRADED / ABSTAIN ห้ามสร้างสถานะปลอดภัยขึ้นเอง
6. Ground Truth ต้องมาจากสมการที่กำหนดแน่นอน สถานะภายใน Simulator พารามิเตอร์ที่ระบุ หรือ Fault Injection ห้ามใช้ Human Annotation และ Pseudo-labels
7. แยกหลักฐาน Synthetic/Simulation ออกจากข้อมูลวัดจริง พร้อมที่มา หน่วย เวลา Configuration เวอร์ชันโค้ด และ Uncertainty
8. เริ่มด้วยเครื่องมือฟรีและทำงานในเครื่อง ไม่ใช้ Paid API, Cloud/GPU แบบคิดเงิน, Subscription, การซื้อ, Kaggle หรือบริการเสียเงิน
9. รักษาข้อกำหนด Zero-China-Dependence สำหรับฮาร์ดแวร์ เซนเซอร์ Compute โมเดล/Weights โครงสร้างพื้นฐาน และ Platform โดยต้องตรวจสอบแหล่งกำเนิด การควบคุม ความปลอดภัย สิทธิ์ และการสนับสนุนก่อนนำเทคโนโลยีมาใช้
10. ไม่เปิด GitHub Actions, Merge, Deploy, ซื้ออุปกรณ์ เชื่อมต่อรถ หรือทดสอบทางกายภาพโดยไม่ได้รับอนุญาต

## 3. ขอบเขตชุดงานวิศวกรรม

### SUV-D01 — การกระจายแรงบิดอัจฉริยะ

**วัตถุประสงค์:** เปรียบเทียบวิธีจัดสรรแรงบิดแบบกำหนดแน่นอน สำหรับรถ Full HEV RWD รุ่นแรก และรุ่น E-AWD ในอนาคตที่ต้องผ่านการอนุมัติแยกต่างหาก

- สร้างกรณีอ้างอิง RWD ก่อนศึกษาการเพิ่มเพลาขับ
- สำหรับ E-AWD ศึกษาการจัดสรรแรงบิดหน้า/หลังภายใต้ข้อจำกัดแรงเสียดทาน น้ำหนักกดเพลา ขีดจำกัดระบบขับเคลื่อน การลดกำลังจากความร้อน และพลังงานที่มี
- เปรียบเทียบ Fixed Split, Load-informed Split และ Traction-limited Split
- วิเคราะห์ความไวต่อความผิดพลาดในการแบ่งแรงบิด ความไม่แน่นอนของแรงเสียดทาน การยึดเกาะซ้าย/ขวาไม่เท่ากัน และการสูญเสียชุดขับเคลื่อนหนึ่งชุด
- ไม่สมมติว่าต้องใช้ 4 มอเตอร์หรือมอเตอร์แยกทุกล้อ

**อินพุต:** มวลรถและน้ำหนักกดเพลาจาก Simulator, รัศมีล้อ, ความเร็ว, ความเร่ง, ความชัน, ค่าสัมประสิทธิ์แรงเสียดทานในสถานการณ์จำลอง, ขีดจำกัดแรงบิด, อุณหภูมิ/การลดกำลัง, ขีดจำกัดกำลังแบตเตอรี่ และ Uncertainty

**เอาต์พุต:** ผลการจัดสรรแรงบิดเพลาจาก Simulation, การใช้ขีดจำกัดแรงยึดเกาะ, ตัวแทนค่าการลื่นไถล, พลังงาน, การละเมิดข้อจำกัด และเหตุผลที่เป็นข้อจำกัด ทั้งหมดเป็นผลวิเคราะห์ออฟไลน์ ไม่ใช่คำสั่งควบคุม

**Ground Truth:** สถานะ Simulator และสมการยาง/พลศาสตร์รถแบบกำหนดแน่นอน ค่าสัมประสิทธิ์แรงเสียดทานเป็นสมมติฐานของฉากจำลอง ไม่ใช่ค่าที่วัดจากถนนจริง

**ตัวชี้วัด:** จำนวนครั้งที่ละเมิดข้อจำกัดแรงยึดเกาะ ความคลาดเคลื่อนของตัวแทน Wheel Slip ความคลาดเคลื่อน Yaw/Longitudinal Response พลังงานต่อฉาก ความสามารถทำตามข้อจำกัด ความไวต่อความไม่แน่นอน และการทำซ้ำได้

### SUV-D02 — การคาดการณ์พลวัตของรถ

**วัตถุประสงค์:** ประเมินและอธิบายตัวชี้วัดความเสี่ยงด้านเสถียรภาพและความนุ่มนวลจากข้อมูลจำลองหรือข้อมูลอ่านอย่างเดียวที่ได้รับอนุญาต เพื่อช่วยให้ผู้ขับขี่รับรู้สถานการณ์

- จำลองความเร่งตามยาว/ด้านข้าง อัตราการหมุน Yaw ตัวแทนมุม Sideslip ตัวแทน Roll/Pitch สัญญาณการลื่นไถล และแรงรบกวนจากพื้นถนน
- ประเมินการคาดการณ์เมื่อความเร็ว ความโค้ง ความชัน แรงยึดเกาะ และน้ำหนักบรรทุกเปลี่ยน
- แสดงผลเป็นคำแนะนำผู้ขับขี่เท่านั้น ห้ามควบคุมพวงมาลัย เบรก คันเร่ง หรือช่วงล่าง
- รักษาความเป็นอิสระของ OEM ABS/ESC และระบบควบคุมเสถียรภาพ

**อินพุต:** สถานะรถจาก Simulator, ความเร็ว, มุมพวงมาลัยที่อ่านได้อย่างเดียวเมื่อได้รับอนุญาต, IMU/Yaw, ความโค้งถนน/ความชัน, สมมติฐานยางและน้ำหนักบรรทุก รวมถึงเวลา Calibration และ Uncertainty

**เอาต์พุต:** ช่วงค่าคาดการณ์ ตัวชี้วัดความเสี่ยงเสถียรภาพ Confidence/Coverage เหตุผลการงดประเมิน และคำแนะนำที่ไม่สั่งการรถ

**Ground Truth:** สถานะภายใน Simulator และสมการพลศาสตร์รถ ไม่มีการกล่าวอ้างว่าผ่านการวัดเสถียรภาพรถจริงหรือความสบายของผู้โดยสาร

**ตัวชี้วัด:** MAE/RMSE ของ Yaw Rate และ Lateral Acceleration, ความคลาดเคลื่อน Sideslip/Roll Proxy, Precision/Recall, ความเสื่อมของการคาดการณ์ตาม Horizon, Calibration, False Alert และ Abstention Quality

### SUV-D03 — ความฉลาดด้านความร้อนของแบตเตอรี่และมอเตอร์

**วัตถุประสงค์:** ศึกษาพฤติกรรมความร้อนและความสามารถในการวินิจฉัยของแบตเตอรี่ขับเคลื่อน Full HEV มอเตอร์ไฟฟ้า อินเวอร์เตอร์ และแนวคิดวงจรหล่อเย็น

- เริ่มจากแบบจำลองความร้อน Lumped-parameter ที่เรียบง่ายและระบุสมมติฐานชัดเจน
- จำลองอุณหภูมิแวดล้อม รอบโหลด การเกิดความร้อน การตอบสนองการระบายความร้อน เซนเซอร์คลาดเคลื่อน/ขาดหาย และการไหลเวียนผิดปกติ
- แยกจุดวัด Cell/Module, Motor, Inverter และ Coolant เมื่อความละเอียดแบบจำลองรองรับ
- เชื่อมข้อกำหนดเดิมเรื่อง Battery Flood Protection, Isolation, Water Ingress Detection, Serviceability และ Emergency Mobility
- Thermal Runaway, การลุกลามของความร้อน การจมน้ำ และอุบัติเหตุ ต้องใช้ผู้เชี่ยวชาญและการทดสอบจริงอิสระ แบบจำลองอย่างง่ายไม่สามารถรับรองความปลอดภัยได้

**อินพุต:** โปรไฟล์กระแส/กำลังสังเคราะห์ อุณหภูมิแวดล้อม Thermal Capacitance/Resistance สมมติฐานอัตราการไหล การสูญเสียของอุปกรณ์ สถานะเซนเซอร์ และ Fault Injection

**เอาต์พุต:** อุณหภูมิจำลอง การเพิ่มขึ้นของอุณหภูมิ Thermal Balance Residual สมมติฐานความผิดปกติ Uncertainty และคำแนะนำด้านความเสี่ยง/การบำรุงรักษา

**Ground Truth:** สถานะ Simulator และสมการสมดุลพลังงาน/ความร้อน อุณหภูมิสังเคราะห์ไม่ใช่การวัดจริง และ SOH สังเคราะห์ไม่ใช่อายุแบตเตอรี่จริง

**ตัวชี้วัด:** Temperature MAE/RMSE, Thermal Balance Residual, Precision/Recall ของเหตุการณ์เกินเกณฑ์, Detection Delay, การตรวจจับ Sensor Fault, Calibration และความทนทานต่อพารามิเตอร์ที่เปลี่ยน

### SUV-D04 — การจัดการพลังงานเบรกกลับคืน

**วัตถุประสงค์:** เปรียบเทียบแนวคิดการนำพลังงานกลับคืนและการแบ่งงานระหว่าง Regenerative/Friction Braking ใน Simulation โดยรักษาความสามารถของเบรกเสียดทานและอำนาจควบคุมความปลอดภัยของ OEM

- จำลองความต้องการลดความเร็ว ความสามารถ Regeneration ขีดจำกัดการรับประจุของแบตเตอรี่ ความเร็ว และข้อจำกัดแรงยึดเกาะ
- เปรียบเทียบพลังงานจากการไหลอิสระ การชาร์จกลับ และเบรกเสียดทาน
- ประเมินกรณี SOC ต่ำ แบตเตอรี่เย็น/ร้อน/SOC สูง แรงยึดเกาะต่ำ พื้นผิวซ้ายขวาไม่เท่ากัน และระบบ Regeneration ใช้ไม่ได้
- พิจารณาความรู้สึกแป้นเบรก ความนุ่มนวลของการเปลี่ยนผ่าน และการประสาน ABS/ESC ในฐานะข้อกำหนดวิศวกรรมรถ ไม่ใช่เอาต์พุตของ AI
- PUI89 AI ทำได้เพียงประเมินหรืออธิบายโอกาสการคืนพลังงานแบบออฟไลน์ ห้ามสั่งหรือปรับเบรกและ Regeneration

**อินพุต:** โปรไฟล์ความเร็ว/การชะลอจำลอง มวลรถ รัศมีล้อ สมมติฐานประสิทธิภาพ Motor/Generator ขีดจำกัดกำลังรับประจุ SOC และอุณหภูมิจาก Simulator รวมถึงฉากแรงเสียดทานและ Wheel Slip

**เอาต์พุต:** พลังงานที่คืนได้จาก Simulation สัดส่วนพลังงานเบรกเสียดทาน ความคลาดเคลื่อนการชะลอ การละเมิดข้อจำกัด และคำอธิบายฉากจำลอง ไม่มีคำสั่งเบรกจริง

**Ground Truth:** สมดุลพลังงานจลน์แบบกำหนดแน่นอนและสถานะ Simulator

**ตัวชี้วัด:** Energy Balance Residual, Deceleration Tracking Error, Constraint Violations, ความคลาดเคลื่อนพลังงานที่คืนได้, ตัวแทนความไม่ต่อเนื่องในการเปลี่ยนผ่าน และความทนทานเมื่อ Regeneration ใช้ไม่ได้

### SUV-D05 — การเพิ่มประสิทธิภาพพลังงานตามสภาพเส้นทาง

**วัตถุประสงค์:** เปรียบเทียบความต้องการพลังงานและขอบเขตการใช้งานในสภาพถนน/ภูมิประเทศต่าง ๆ โดยไม่กล่าวอ้างว่าเส้นทางปลอดภัยหรือเปลี่ยนการควบคุมรถ

- ประเมินแรงฉุดและพลังงานสัมพัทธ์จากความชัน Rolling Resistance ตัวแทนความขรุขระ ความเร็ว มวลรถ และสภาพอากาศ
- เปรียบเทียบฉากเมือง ทางหลวง ถนนเปียก กรวด ทางขรุขระ และทางลาดชัน
- ใช้ระบบ Flood-risk Advisory เดิม โดยความลึกน้ำ กระแสน้ำ หรือความสามารถผ่านที่ไม่ทราบ ต้องรายงาน **UNKNOWN — DO NOT ENTER**
- แสดงการแลกเปลี่ยนระหว่างพลังงานกับ Uncertainty ห้ามรับประกันการประหยัดน้ำมัน แรงยึดเกาะ หรือความสามารถผ่านเส้นทาง

**อินพุต:** กราฟเส้นทางสังเคราะห์ ระยะทาง/ระดับความสูง/ความชัน โปรไฟล์ความเร็วและการหยุด-ออกตัว พารามิเตอร์พื้นผิว สภาพอากาศ แบบจำลองพลังงาน WS-01 ข้อจำกัดความร้อน WS-02 และผลประเมินความเสี่ยงถนน/น้ำท่วมที่ผ่านการตรวจสอบแล้ว

**เอาต์พุต:** ค่าประมาณพลังงานสัมพัทธ์ ช่วง Uncertainty การจัดอันดับฉาก ปัจจัยหลัก และสถานะ Unavailable/Abstain

**Ground Truth:** รูปทรงเส้นทางสังเคราะห์ที่ทราบแน่นอนและสมการพลังงาน/แรงต้านการกลิ้ง ข้อมูลแผนที่ อากาศ หรือถนนจริงต้องผ่านการตรวจสอบสิทธิ์และที่มาแยกต่างหาก

**ตัวชี้วัด:** Energy MAE/RMSE, ความสม่ำเสมอของอันดับเส้นทาง, ความไวต่อความชัน/พื้นผิว, Energy Balance Residual, Calibration และ Abstention Quality

## 4. การเชื่อมโยงกับชุดงานเดิม

ไม่สร้าง AI Workstream ซ้ำ โดยเชื่อมดังนี้

| ชุดงานใหม่ | Workstream หลักเดิม | Workstream สนับสนุน |
|---|---|---|
| SUV-D01 Torque Distribution | WS-01 HEV Energy Intelligence | WS-04 Vehicle Digital Twin |
| SUV-D02 Predictive Dynamics | WS-03 Ride Comfort Intelligence | WS-04 Vehicle Digital Twin |
| SUV-D03 Battery & Motor Thermal | WS-02 Battery & Thermal Intelligence | WS-04 Vehicle Digital Twin |
| SUV-D04 Regenerative Braking | WS-01 HEV Energy Intelligence | WS-02 Battery & Thermal Intelligence |
| SUV-D05 Terrain Energy Optimization | WS-05 Predictive Route & Energy Advisor | WS-01 HEV Energy Intelligence; WS-03 Ride Comfort |

รหัส D01–D05 เป็นชุดข้อกำหนดวิศวกรรม ไม่ใช่ Capability Family ใหม่ของ Shared AI Core และไม่ใช่ผลิตภัณฑ์เพิ่มอีก 5 รายการ

## 5. สัญญาข้อมูลและหลักฐานร่วม

ทุก Simulation ต้องบันทึก Package ID, Scenario ID, Random Seed, Run ID, ประเภทข้อมูล SYNTHETIC/SIMULATED/REAL_MEASURED, สมการและพารามิเตอร์พร้อมหน่วยและที่มา, Commit ของโค้ด, Dependency, เวลา, Ground Truth Method, Numerical Tolerance, Uncertainty, Calibration, Sensor Health, สถานะ VALID/DEGRADED/UNKNOWN/ABSTAIN, นิยาม Metric, Evaluation Split และข้อจำกัด

แยกหลักฐานสังเคราะห์กับข้อมูลจริง ห้ามใช้ผลทำนายของโมเดลเป็น Ground Truth และห้ามเปิด Training Gate สำหรับข้อมูลจริงจนกว่าจะอนุมัติสิทธิ์รายไฟล์ ความเป็นส่วนตัว ที่มา และสิทธิ์ Commercial AI Training

## 6. ลำดับการพัฒนาแบบไม่เสียค่าใช้จ่าย

1. ตรวจทานข้อกำหนดนี้กับ Full HEV Specification, RWD-first Decision, WS-01–WS-05 และ Shared AI Core
2. สร้างแบบจำลอง Python ขนาดเล็กที่กำหนดแน่นอนและมี Unit Tests สำหรับ Energy Balance, Vehicle Dynamics Proxy, Lumped Thermal Response และ Regenerative Energy Balance
3. สร้าง Synthetic Scenario แบบ Fixed Seed ทั้งกรณีปกติ ขอบเขต Fault และ Out-of-domain พร้อม Ground Truth ที่สร้างแบบกำหนดแน่นอน
4. ตรวจสอบหน่วย เครื่องหมาย สมการอนุรักษ์พลังงาน/สมดุล ขอบเขต การจัดการ Fault, Uncertainty และ Reproducibility
5. ให้ผู้มีคุณสมบัติด้านวิศวกรรมยานยนต์ตรวจสอบสมมติฐานและขอบเขตความปลอดภัยก่อนกำหนดตัวเลขเฉพาะรถ
6. การใช้ข้อมูลจริงหรือฮาร์ดแวร์ต้องผ่านการอนุมัติแยกต่างหาก รวมถึงสิทธิ์ข้อมูล ความปลอดภัยไฟฟ้า อินเทอร์เฟซรถ Warranty/กฎหมาย Cybersecurity และการตรวจสอบโดยวิศวกรที่มีคุณสมบัติ

## 7. ตารางการตรวจสอบ

| ID | การตรวจสอบซอฟต์แวร์ขั้นต่ำ | หลักฐานทางกายภาพที่ยังต้องมี |
|---|---|---|
| D01 | RWD Baseline, Torque Limit, Friction Boundary และ E-AWD แบบมีเงื่อนไข | ยาง เพลา E-drive ความร้อน ความทนทาน และ Closed-course |
| D02 | สมการ/หน่วย Yaw/Lateral Response และกรณี Sensor เก่าหรือขัดแย้ง | ทดสอบรถติดตั้งเครื่องมือและทบทวนด้าน Handling/Safety |
| D03 | Thermal Balance, Sensor Bias/Dropout และ Cooling Degradation | ทดสอบ Cell/Pack/Motor/Inverter, Abuse และ Safety |
| D04 | Energy Conservation, Charge Acceptance, Regeneration Loss และ Friction Fallback | Brake Dynamometer, ABS/ESC Integration และทดสอบรถ |
| D05 | Grade/Rolling Resistance, Route Ranking และ Flood-unknown Abstention | ทดสอบพลังงานเส้นทางแบบควบคุมและข้อมูลถนน/น้ำท่วมที่ผ่านการตรวจสอบ |

**Simulation ไม่สามารถทดแทนการทดสอบการชน การรับรองมาตรฐาน การทดสอบไฟฟ้าแรงดันสูง การรับรองเบรก การทดสอบ Abuse ของแบตเตอรี่ หรือการตรวจสอบรถจริงได้**

## 8. สถานะเมื่อจัดทำเอกสาร

| รายการ | สถานะ |
|---|---|
| ทิศทางผู้ก่อตั้งให้ศึกษา D01–D05 | APPROVED |
| ขอบเขตวิศวกรรมและความปลอดภัย | DOCUMENTED ในข้อเสนอนี้ |
| Python Models / Generators | NOT YET IMPLEMENTED จากเอกสารนี้ |
| Unit Tests | NOT YET RUN |
| ผล Synthetic Benchmark | NOT YET AVAILABLE |
| Shared AI Core Conformance | NOT YET VERIFIED |
| ฮาร์ดแวร์/การเชื่อมต่อรถจริง | NOT STARTED |
| การตรวจสอบรถ ความปลอดภัย และกฎระเบียบ | NOT STARTED |

เอกสารนี้อนุญาตเฉพาะการจัดทำข้อกำหนดและวางแผนวิจัยซอฟต์แวร์แบบไม่เสียค่าใช้จ่าย ไม่ได้เลือกชิ้นส่วน ตรึงแบบรถ อนุมัติจัดซื้อ เชื่อมต่อรถ สั่งงานแอคชูเอเตอร์ ทดสอบบนถนนสาธารณะ หรือยืนยันความพร้อมผลิต
