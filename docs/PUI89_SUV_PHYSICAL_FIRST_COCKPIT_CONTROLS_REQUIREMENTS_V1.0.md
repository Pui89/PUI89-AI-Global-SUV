# PUI89 AI Global SUV — Physical-First Cockpit Controls Requirements

**Document:** PUI89-SUV-PHYSICAL-CONTROLS-REQ  
**Version:** 1.0  
**Date:** 2026-12-14  
**Status:** Proposed product requirements — not implemented in a physical vehicle, not ergonomically validated, and not homologation evidence.  
**Applies to:** PUI89 AI Global SUV, five-seat Full HEV concept.

## 1. Design principle

**Physical Controls First. Digital Technology Second. AI as an Assistant.**

The driver must be able to operate essential and frequently used driving functions through clearly identifiable, tactile physical controls. The central touchscreen is a supplementary interface for navigation, media, vehicle information and less-frequent configuration; it must not become the sole access path for essential driving controls.

This is a human-centred design requirement, not a rejection of digital displays or software-defined vehicle technology.

## 2. Control architecture

Use three complementary interaction layers:

1. **Physical controls:** direct mechanical/electrical controls for essential and frequently used functions.
2. **Digital displays:** visualise vehicle state, navigation, media, settings and contextual information. Do not bury urgent warnings or essential controls in nested menus.
3. **Voice/AI assistance:** optional convenience and explanatory interface. Voice and AI must never be the only way to operate an essential function, and must not override the driver's direct control.

The driver retains authority over steering, braking, acceleration, gear selection and vehicle movement. PUI89 AI remains advisory-only and has no authorised command path to steering, throttle, braking, propulsion or safety-critical vehicle networks.

## 3. Proposed physical-control allocation

The following is a requirements baseline for ergonomic and regulatory review. Exact control form, location and implementation remain subject to vehicle architecture, applicable market rules and human-factors validation.

### 3.1 Direct physical controls — priority 1

Provide distinct, readily identifiable physical controls for:

- Turn indicators and hazard warning lights.
- Horn.
- Headlamp and required exterior-lighting functions.
- Windscreen wipers and washers, including a predictable intermittent/wipe-speed control.
- Front and rear defogging/defrosting functions as applicable to the final vehicle.
- Gear selection or a clearly tactile, unambiguous gear selector with a separate Park selection mechanism as required by the selected transmission architecture.
- Parking-brake control, subject to the selected brake architecture and applicable regulations.

### 3.2 Frequently used cabin controls — priority 2

Prefer physical buttons or rotary controls for:

- Cabin temperature adjustment.
- Fan speed and airflow mode.
- Front/rear defrost shortcuts.
- Audio volume and mute.
- Hazard-light access (must remain directly accessible even if also represented on a display).
- A clearly identifiable shortcut to disable or silence non-critical audio/voice interaction.

### 3.3 Steering-wheel controls — priority 3

Use tactile, logically grouped controls for selected driver-information and convenience functions, such as:

- Instrument display page/navigation.
- Audio volume and track selection.
- Voice-assistant activation/mute.
- Driver-assistance status or alert acknowledgement where appropriate.

Avoid placing complex menus, text entry or multi-step configuration on steering-wheel controls. Do not require the driver to navigate complex menus while moving.

## 4. Touchscreen and digital-display boundaries

The touchscreen may provide:

- Navigation and route planning.
- Media and entertainment.
- Detailed energy and vehicle information.
- Non-urgent preferences and personalisation.
- Explanations of advisory AI alerts and diagnostic information.

The touchscreen must not be the only interface for priority-1 functions. Critical warnings must be presented in a clear, persistent and prioritised manner; they must not be hidden behind entertainment or settings screens.

A touchscreen, infotainment software or central display failure must not remove the driver's ability to steer, brake, accelerate, select a gear, signal, sound the horn, operate required lights or use the wipers. The exact fallback architecture must be verified against the selected vehicle electrical/electronic design.

## 5. Human-factors requirements

- Controls must be distinguishable by shape, position, tactile texture and/or detents—not colour alone.
- High-priority controls must have consistent, predictable locations and operation.
- Controls must be reachable by the intended driver population without unsafe posture or excessive reach.
- Provide tactile confirmation where appropriate; avoid accidental activation and ambiguous states.
- Symbols, labels, illumination and feedback must be legible in day, night, glare and relevant temperature conditions.
- Evaluate use with common driving gloves and reduced visual attention where relevant.
- Minimise visual-manual demand and prevent avoidable driver distraction.
- Do not use a single identical-looking touch surface for unrelated high-priority functions without clear physical differentiation.
- Voice control is optional and may fail silently; essential physical controls remain available.

## 6. Fault handling and independence

Define and test behaviour for at least:

- Central touchscreen failure or reboot.
- Infotainment operating-system crash.
- Loss of network connectivity.
- Voice-assistant unavailability or recognition error.
- Low-voltage supply degradation and electrical faults.
- A stuck, open-circuit or short-circuit physical switch.
- Conflicting display state and physical-control state.

The design must distinguish a display/infotainment failure from a failure of the underlying vehicle function. A display going dark must not be represented as proof that the vehicle is electrically isolated or safe to service. High-voltage isolation and service disconnects are separate qualified engineering functions, not driver infotainment controls.

Do not add a generic cabin "emergency stop" that unexpectedly removes propulsion or essential vehicle systems while moving. Emergency response, safe stopping, parking and high-voltage isolation require vehicle-specific hazard analysis and qualified engineering.

## 7. Verification and acceptance plan

No requirement below is considered passed until supported by recorded evidence on a representative design or prototype.

| ID | Verification | Proposed acceptance evidence |
|---|---|---|
| PC-01 | Function-access audit | Every priority-1 function has a direct physical control; no touchscreen-only dependency. |
| PC-02 | Display-failure analysis/test | Priority-1 vehicle functions remain operable under defined display/infotainment failure scenarios. |
| PC-03 | Reach and identification study | Intended drivers can locate and identify priority controls under a documented human-factors protocol. |
| PC-04 | Eyes-off-road/distraction assessment | Visual-manual demand and task time meet applicable market requirements and project-defined targets. |
| PC-05 | Accidental-operation assessment | Control spacing, force, detents and feedback reduce foreseeable unintended activation. |
| PC-06 | Environmental/legibility assessment | Labels, illumination and control operation remain usable across the defined cabin temperature, lighting and glove conditions. |
| PC-07 | Fault-injection assessment | Stuck, disconnected and inconsistent control signals produce defined, understandable and safe responses. |
| PC-08 | Regulatory review | Control layout, symbols, functions and interfaces are checked against applicable regulations and standards for each target market. |

Record the test protocol, participant/sample basis where applicable, hardware/software version, conditions, observed failures, corrective actions and approval status. Do not claim compliance or successful validation from a paper design alone.

## 8. Design outputs required before hardware implementation

- Cockpit control-layout drawing with control IDs and reach envelopes.
- Physical-control bill of functions and interface requirements.
- Electrical/electronic architecture showing independence from infotainment.
- Human-machine interface state and fault-response specification.
- Hazard analysis for control failures and unintended activation.
- Applicable-market regulatory checklist.
- Verification plan and traceability matrix linking each requirement to evidence.

## 9. Status and evidence boundary

**Status: DOCUMENTED / PROPOSED. NOT IMPLEMENTED / NOT TESTED / NOT VALIDATED.**

This document records product requirements only. It does not establish a finished cockpit, selected switches, electrical architecture, supplier, physical prototype, ergonomic result, regulatory compliance or vehicle safety validation. No hardware purchase, supplier selection, vehicle modification or physical testing is authorised by this document alone.

## 10. Product design statement

**Physical Controls First. Digital Technology Second. AI as an Assistant.**

PUI89 AI Global SUV should combine the clarity and tactile confidence of physical controls with the flexibility of digital displays and optional AI assistance. The driver must retain direct, understandable control of essential vehicle functions even when infotainment, touchscreen, connectivity or voice assistance is unavailable.
