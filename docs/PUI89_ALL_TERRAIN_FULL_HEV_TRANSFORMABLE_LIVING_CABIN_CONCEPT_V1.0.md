# PUI89 AI Global SUV — All-Terrain Full HEV & Transformable Living Cabin Concept v1.0

**Status:** Founder-approved product direction for research and engineering definition; not a production specification.
**Revision:** 2026-12-10
**Product:** Five-seat, medium-size PUI89 AI Global SUV
**Core concept:** All-terrain capability + petrol Full HEV + parked-only transformable two-level living cabin.

## 1. Product direction

PUI89 AI Global SUV is to be developed as one integrated product concept with three connected pillars:

1. **All-Terrain SUV:** everyday comfort with a studied capability envelope for rough roads, gravel, mud, uneven surfaces, steep grades and selected water-exposure scenarios.
2. **Petrol Full HEV:** a non-plug-in full hybrid. The petrol engine and electric motor(s) work together; the vehicle must be capable of electric-motor propulsion under defined conditions without external charging. This is not a mild hybrid, PHEV or BEV.
3. **Transformable Living Cabin:** a five-seat cabin that can be reconfigured for rest/sleep while parked, including a lower sleeping conversion and a separately engineered upper sleeping module.

These pillars are a product direction, not proof of a completed vehicle, selected platform, tested capability or production readiness. Requirements, architecture, dimensions and acceptance criteria must be established before detailed design.

## 2. All-terrain vehicle requirements

### 2.1 Mission profile

Study a global-market five-seat SUV for:
- Urban and highway travel with quiet, refined ride quality.
- Rural roads, gravel, corrugations, potholes and uneven tracks.
- Mud, wet grass, loose soil and low-friction surfaces.
- Steep grades, cross-axle articulation and controlled recovery scenarios.
- Rain, dust, heat, cold and regional road conditions.
- Water-on-road detection and conservative route avoidance.

Do not market the vehicle as an extreme rock crawler or claim a terrain rating before requirements and physical validation. The exact terrain severity, payload, tyre, speed and ambient conditions must be defined for every test.

### 2.2 Driveline and traction studies

- Retain **RWD-first** as the current baseline architecture for the Full HEV study.
- Evaluate **electric AWD / e-axle** as a candidate to improve traction and torque distribution without assuming a mechanical transfer case is required.
- Compare RWD, on-demand e-AWD and other technically justified layouts for mass, efficiency, thermal load, packaging, durability, serviceability and recovery.
- Study traction control, wheel-slip estimation, brake-based torque management and differential strategy. Any safety-critical wheel-torque control belongs to a deterministic vehicle-control system, not an unconstrained AI model.
- Low-range gearing, locking differentials and underbody protection are open trade studies. Do not add them by assumption; justify them against the intended terrain and HEV architecture.

### 2.3 Chassis, suspension and protection

Engineering work must define and verify:
- Ground clearance at stated load and measurement points.
- Approach, departure and breakover angles.
- Suspension travel, articulation, damping and bump-stop energy.
- Tyre size, load/speed rating, sidewall protection and approved wheel envelope.
- Underbody protection for battery enclosure, fuel system, exhaust, HV cables, motors and vulnerable structures.
- Cooling airflow and heat rejection at low vehicle speed and high ambient temperature.
- Recovery points, recovery load paths and safe recovery instructions.
- Steering, braking, stability and rollover behaviour on split-friction and cross-slope surfaces.

Existing preliminary ground-clearance study of 220–250 mm and 700 mm water-wading objective remain unverified targets only. They are not certified limits or permission to enter water.

### 2.4 Water and flood safety

Water capability must be treated as a separate engineering and safety programme. Validate intake/exhaust placement, HV isolation, connectors, battery enclosure, cooling, seals, pressure equalisation, buoyancy, stability, braking, corrosion and post-immersion inspection/recovery. Define water depth, flow, bed, speed, temperature and duration for each controlled test.

If depth, current, roadbed or passability is unknown, the vehicle advisory system must say **UNKNOWN — DO NOT ENTER**. Never infer safe passage from a camera image alone.

## 3. Petrol Full HEV powertrain

The current powertrain decision remains a comparative engineering study:
- **2.0 L petrol Full HEV RWD:** existing preferred evaluation baseline.
- **2.5 L petrol Full HEV:** comparison candidate, not a replacement selection.
- Naturally aspirated/turbo configurations and RWD/e-AWD topologies remain open trade studies.
- No engine, motor, transmission, battery, supplier, output, torque, fuel economy or range is selected or verified.

The Full HEV must support electric-motor propulsion under defined operating conditions without plugging into an external charger. Evaluate energy recovery, charge-sustain operation, sustained grades, low-speed traction, thermal performance, high ambient conditions and durability at representative vehicle mass and payload.

The powertrain control system must remain deterministic and safety-assessed. PUI89 AI is advisory/read-only for driver information, energy insights and diagnostics; it must not command steering, throttle, braking or propulsion and must not bypass battery, engine, emissions or vehicle safety protections.

See [Full HEV Powertrain Engineering Specification v1.0](PUI89_FULL_HEV_POWERTRAIN_ENGINEERING_SPECIFICATION_V1.0.md).

## 4. Transformable Living Cabin

### 4.1 Lower sleeping area

Study a flat, load-rated lower sleeping platform using a controlled rear-seat fold/reconfiguration or a removable module. Preserve:
- Seat-belt anchorages and occupant restraint geometry.
- Head-impact zones, seat structure and child-restraint provisions.
- Cargo retention, emergency equipment access and safe egress.
- HVAC ventilation, condensation management and manual access when power is lost.

No occupant may travel while lying on a sleeping platform or in an unapproved seating position.

### 4.2 Upper sleeping area

Study an integrated pop-up roof or separately engineered roof-mounted module. Assess:
- Roof mass, centre-of-gravity shift, rollover and body stiffness.
- Roof loads while driving versus parked occupancy loads; these are different load cases.
- Wind loads, aerodynamic drag, height/garage clearance and vehicle stability.
- Water/dust sealing, drainage, corrosion, thermal insulation and noise.
- Safe access, fall prevention, emergency egress, fire/smoke/CO risks and child safety.
- Mechanical/electrical interlocks that prevent deployment or occupancy while moving.

### 4.3 Operating interlocks

Both sleeping areas are **parked-only**. Before deployment, require the vehicle to be stationary on a suitable surface, propulsion secured and parking brake applied. The upper module must be physically and electrically interlocked against deployment while the vehicle is moving. Define manual release and emergency egress independent of normal electrical power.

No cutting or weakening of pillars, roof rails, roof structure, safety cell or restraint anchorages is permitted without qualified structural, crash and homologation review.

### 4.4 Energy and cabin environment

Assess parked HVAC energy, ventilation, auxiliary battery reserve, hybrid battery state-of-charge, engine restart behaviour, CO exposure, condensation and thermal comfort. Do not imply unlimited air-conditioning or overnight operation from stored energy. Define safe shutdown, ventilation and manual egress for low-energy or fault conditions.

See the separate [Transformable Living Cabin research proposal](PUI89_TRANSFORMABLE_LIVING_CABIN_RESEARCH_V0.1.md) when that proposal is integrated into the target branch.

## 5. AI and Physical Intelligence scope

Candidate advisory functions:
- Terrain and road-surface classification with uncertainty.
- Obstacle, ditch, slope, water-on-road and route-risk context.
- Wheel-slip / traction observations only where authorised sensor and vehicle interfaces support them.
- Vehicle-health, thermal and energy observations through verified read-only interfaces.
- Cabin environment monitoring with local processing and explicit privacy controls.
- Rest-stop, weather and route suggestions with evidence and uncertainty shown to the driver.

AI must abstain when sensors are missing, stale, obscured, conflicting or outside validated operating conditions. AI must not operate roof mechanisms, locks, steering, throttle, brakes or propulsion. Safety interlocks and vehicle controls require deterministic design, hazard analysis and independent verification.

## 6. Design benchmark policy — Honda CR-V

Honda CR-V may be used as a **market and usability benchmark** for family-SUV packaging, everyday ergonomics, visibility, cabin practicality, refinement and customer-oriented design evaluation. It is not a donor platform or a design to copy.

PUI89 must create its own exterior identity, proportions, cabin architecture, interfaces, mechanisms and intellectual property. Do not reproduce protected body panels, lighting signatures, interior layouts, CAD, software, logos or proprietary mechanisms. Any specific CR-V generation, feature, specification or performance claim must be supported by an authoritative source and clearly dated before it is used in a technical comparison.

Other benchmarks may inform safety, luxury, engineering, software-defined vehicle architecture and all-terrain usability, but benchmark learning never establishes PUI89 ownership or validation.

## 7. Verification and decision gates

| Gate | Required evidence |
|---|---|
| G0 — Requirements | Approved mission profiles, target markets, terrain severity, occupant needs and measurable requirements |
| G1 — Architecture | RWD/e-AWD study, HEV topology, chassis concept, cabin mechanism alternatives and hazard analysis |
| G2 — Feasibility | Packaging, mass/CG, axle loads, thermal model, structural/roof loads, energy model and serviceability |
| G3 — Detailed design | CAD, drawings, BOM, interfaces, material/process definitions, safety controls and traceability |
| G4 — Prototype authorization | Separate Founder approval, budget, qualified engineering ownership and build/test safety plan |
| G5 — Verification | Requirements-linked bench and vehicle tests, measured results, failure closure and configuration records |
| G6 — Release | Destination-market homologation, manufacturing validation, service documentation and explicit release approval |

No prototype build, procurement, supplier nomination, vehicle integration, public-road test, merge or deployment is authorized by this document.

## 8. Open decisions

Terrain severity and test cycles; tyre and wheel package; suspension architecture; ground clearance; approach/departure/breakover; underbody protection; recovery loads; water-exposure envelope; RWD/e-AWD topology; engine and motor selection; battery and transmission; system power/torque; fuel economy; curb mass and axle loads; upper-roof mechanism; sleeping occupancy/load limits; egress; HVAC/energy budget; target markets; suppliers; certification route are all **OPEN / TBD**.

## 9. Maturity statement

**DOCUMENTED:** integrated product direction, candidate architecture, AI authority boundaries, safety principles, benchmark policy and engineering gates.

**NOT YET VERIFIED:** terrain capability, traction performance, wading, structural integrity, rollover/crash performance, HEV selection, efficiency, range, roof loads, sleeping capacity, HVAC endurance, vehicle integration, physical tests, supplier provenance and regulatory compliance.


## 10. Global all-weather and terrain mission matrix

The intended product is a global all-terrain SUV concept, not a promise that the vehicle can safely cross every route or climate. Define separate operating envelopes and test cases for each environment below.

| Environment / mission | Key engineering requirements | Required verification |
|---|---|---|
| Nepal / Himalayan foothills and mountain roads | Sustained high-altitude engine/HEV performance; cooling and derating; steep-grade launch/climb/descent; braking fade; low-traction surfaces; narrow-road manoeuvrability; altitude effects on occupants and HVAC | Altitude/thermal-chamber or controlled high-altitude powertrain tests; loaded gradeability; descent/brake endurance; cooling and restart tests |
| Rocky tracks / stone roads | Tyre cut/puncture resistance; wheel/tyre protection; suspension travel; underbody protection; battery/fuel/HV cable shielding; recovery points; controlled low-speed traction | Articulation, impact, abrasion, tyre-damage and underbody inspections; recovery-load tests; durability cycles |
| Desert / sand / dunes | High ambient heat; dust filtration and sealing; radiator/intercooler/condenser sand protection; cooling at low speed; soft-sand flotation; tyre pressure operating procedure; high-voltage battery thermal management | Hot-soak, dust-ingress, sand mobility, thermal derating, filter loading and post-test inspection |
| Snow / ice / freezing rain | Cold-start and cold-soak; battery power limits; winter tyres; traction/stability calibration; defrost/demist; door/seal/washer function; corrosion protection | Cold-chamber start, braking and handling on controlled low-friction surfaces; visibility/defrost tests |
| Heavy rain / wet roads / monsoon | Aquaplaning resistance; drainage; visibility; wiper/washer performance; connector sealing; corrosion; conservative water-hazard detection | Wet braking, visibility, spray, water-ingress and corrosion tests; sensor degradation/abstention tests |
| Mud / wet grass / soft soil | Tyre tread and flotation; ground clearance; traction control; thermal load at low speed; recovery strategy | Repeatable mud/soft-soil mobility, thermal, recovery and post-cleaning inspections |
| Tropical heat / coastal salt | HVAC capacity; battery/electronics thermal control; UV ageing; salt corrosion; humidity and condensation management | Heat soak, humidity, thermal cycling, salt-corrosion and HVAC endurance tests |
| Rough rural roads / corrugations | Body/chassis fatigue; suspension durability; interior rattle; connector/harness retention; serviceability | Proving-ground durability, vibration, fatigue, fastener-retention and inspection programme |

### 10.1 High-altitude Nepal and Himalayan operating conditions

High altitude reduces oxygen availability and can reduce naturally aspirated engine output; turbocharging may mitigate some altitude-related loss but introduces thermal, durability, emissions and complexity trade-offs. The HEV system must be evaluated for sustained climbs, repeated hairpins, low-speed crawling, regenerative descent, battery state-of-charge limits and cooling at altitude. Do not promise a specific altitude ceiling or gradeability until tested at representative vehicle mass, payload, ambient temperature and altitude.

Mountain safety requirements include predictable low-speed control, brake-temperature monitoring, fade resistance, stable downhill speed management, tyre suitability, visibility, safe recovery and route advice that considers road width, gradient, weather, landslide/rockfall exposure and route closure. AI route advice is advisory only and must abstain when evidence is insufficient.

### 10.2 Desert and sand requirements

Evaluate dust filtration and service intervals, radiator/condenser clogging, engine/inverter/battery cooling, cabin filtration, UV exposure, tyre pressure procedures, soft-sand traction and recovery. Do not recommend tyre deflation pressures without tyre/wheel load data and a validated operating procedure. No claim of dune-climbing capability is established.

### 10.3 All-weather vehicle and cabin systems

The design study must include sealing and drainage, corrosion-resistant materials/processes, thermal management, demisting/defrosting, wipers/washers, lighting visibility, door and tailgate operation, sensor cleaning/health monitoring, cabin HVAC and battery thermal protection. A component IP rating does not by itself prove whole-vehicle immersion, salt, mud, dust or high-pressure wash capability.

## 11. Global mission profiles and acceptance criteria

Create named, measurable profiles before design freeze:
- **GMP-01 Urban/Highway:** comfort, efficiency, braking, noise/vibration and everyday usability.
- **GMP-02 Mountain/High Altitude:** altitude, grade, descent, brake thermal capacity, cooling and recovery.
- **GMP-03 Rocky/Rough Track:** underbody, suspension articulation, tyre protection, durability and recovery.
- **GMP-04 Desert/Sand:** heat, dust, soft-sand mobility, filtration and thermal derating.
- **GMP-05 Snow/Ice:** cold start, low-friction handling, braking, visibility and thermal limits.
- **GMP-06 Monsoon/Mud:** wet braking, visibility, corrosion, soft-soil mobility and water-hazard abstention.
- **GMP-07 Long-Distance Living-Cabin Travel:** occupant comfort, luggage, rest configuration, parked-only deployment interlocks, ventilation and auxiliary-energy budget.

For every profile, define vehicle mass and payload, tyre specification, speed, ambient conditions, route/surface severity, driver procedure, instrumentation, pass/fail thresholds, failure handling and retest rules. Do not combine all extremes into a single unsupported “all conditions” claim.

## 12. Global all-terrain safety boundaries

- The SUV must not be described as capable of every terrain or weather condition; operational limits and route closures always apply.
- AI may classify terrain and advise route risk but cannot guarantee route passability or operate vehicle controls.
- Unknown water depth/current/roadbed: **UNKNOWN — DO NOT ENTER**.
- Unknown avalanche, landslide, rockfall, flash-flood, wildfire or storm exposure: advise stopping/avoiding the route and seek authoritative local information.
- Driver remains responsible and retains all vehicle-control authority.
- A successful test in one environment does not establish capability in another environment or at a different payload, tyre, speed or temperature.
