# PUI89 Global Vehicle Platform — Architecture Trade Study Template v1.0

**Status:** TEMPLATE / NOT SCORED / NO ARCHITECTURE SELECTED  
**Programme:** PUI89 Global Vehicle Platform + PUI89 AI Global SUV  
**Revision date:** 2026-12-10  
**Approval:** Founder approval required before weights, candidate set, scoring or selection are treated as approved.

> This is a decision-support template, not engineering analysis. No candidate has been scored, simulated, designed, tested, selected or approved by this document.

## 1. Purpose

Select a vehicle architecture for the first PUI89 AI Global SUV while preserving a reusable platform strategy. The selected architecture must be justified by requirements, calculations, safety analysis, supply-chain evidence, serviceability and target-market compliance—not styling preference or a competitor's brand reputation.

The SUV programme target is five occupants, petrol Full HEV, RWD-first evaluation, with RWD and e-AWD considered where justified. A 700 mm water-wading figure remains an unverified research objective and is not a current vehicle capability or permission to enter floodwater.

## 2. Candidate architectures — research only

The following are candidates for study, not approved options:

- **A — Body-on-frame / ladder frame:** separate frame and body; assess durability, load paths, mass, ride, packaging and manufacturing implications.
- **B — Unibody / monocoque:** integrated body and structural floor; assess mass efficiency, crash structures, stiffness, repairability, packaging and all-terrain duty cycle.
- **C — Modular hybrid-specific structure:** modular underfloor/structural modules designed around a Full HEV package; assess whether modularity adds value without compromising crash, service and manufacturing performance.
- **D — Other justified architecture:** may be added only with a written rationale and equivalent evidence requirements.

A skateboard-style EV platform must not be assumed suitable for a petrol Full HEV. It may be included only if a technically credible engine, exhaust, fuel, transmission, battery, thermal and service package is demonstrated.

## 3. Non-negotiable pass/fail gates

A candidate that fails a mandatory gate is **REJECTED / NOT ELIGIBLE**, regardless of weighted score. A high commercial or performance score cannot compensate for a safety or legal failure.

| Gate ID | Mandatory condition | Evidence required | Result |
|---|---|---|---|
| G-A01 | Feasible five-occupant package and safe ingress/egress | Package study, occupant accommodation, restraint and airbag zones | OPEN |
| G-A02 | Feasible Full HEV integration | Engine, motor, transmission, fuel, HV battery, exhaust, cooling and service package | OPEN |
| G-A03 | Credible occupant-protection and crash-safety development path | Load paths, safety-cell concept, restraint integration, qualified crash analysis/test plan | OPEN |
| G-A04 | Applicable market compliance path can be established | Market list and written regulatory applicability review | OPEN |
| G-A05 | Commercial rights and origin/control screening pass PUI89 policy | Supplier, component, software, data, upstream and licence evidence | OPEN |
| G-A06 | No prohibited AI actuation path | Architecture and interface audit: AI remains advisory/read-only | OPEN |
| G-A07 | Manufacturing and service feasibility is evidenced | Process, supplier capability, repair and lifecycle assessment | OPEN |
| G-A08 | Critical hazards have owners and acceptable treatment plans | Preliminary hazard analysis, risk register and accountable review | OPEN |

No gate may be marked PASS based only on a concept image, marketing brochure, unsupported supplier claim or AI-generated analysis.

## 4. Draft weighted criteria

The following weights are a proposed starting point for Founder review. They total 100 points. Weights must be approved before scoring begins.

| Criterion | Draft weight | Evaluation questions |
|---|---:|---|
| Occupant safety and crash-structure development | 20 | Can the architecture support credible occupant protection, restraints, crash load paths and regulatory testing? |
| All-terrain mission and durability | 15 | Does it support the defined road/rough-road duty cycle, underbody protection, fatigue and recovery requirements? |
| Full HEV packaging and serviceability | 15 | Can it package and service engine, motor, transmission, fuel, HV battery, exhaust and thermal systems? |
| Mass, payload, axle loads and centre of gravity | 10 | Can it meet the approved mass budget without compromising axle, tyre, brake or stability limits? |
| Ride, handling and vehicle dynamics | 10 | Can it achieve measurable comfort, stability, braking and loaded/unloaded handling targets? |
| Manufacturing and supplier independence | 10 | Can it be manufactured with qualified, rights-cleared and PUI89-compliant suppliers? |
| Lifecycle cost and scalability | 8 | Are tooling, material, assembly, warranty and future derivatives economically plausible? |
| Repairability and global service | 7 | Can it be inspected, repaired and maintained safely across intended markets? |
| Reuse across future PUI89 vehicles | 5 | Can modules/interfaces be reused without forcing unsafe or inefficient commonality? |
| **Total** | **100** | |

## 5. Scoring method

After Founder approval of weights and evidence plan:

- Score each eligible candidate from **0 to 5** for each criterion.
- 0 = no credible evidence / infeasible.
- 1 = major deficiencies.
- 2 = significant unresolved gaps.
- 3 = plausible with material engineering work.
- 4 = strong evidence with manageable gaps.
- 5 = strong, independently reviewed evidence against approved requirements.
- Use **N/A** only with written rationale and approved reweighting; do not silently redistribute weights.
- Every score must cite an evidence record, analysis revision, test report or qualified reviewer.
- Mark unknowns as **TBD / NOT SCORED**, never as zero or an assumed average without explanation.
- Weighted total = sum(weight × score ÷ 5) for criteria with approved scoring rules. Do not calculate a final total while mandatory gates or critical evidence remain open.
- Scores support judgement; they do not override safety, compliance or Founder decision authority.

### Candidate scorecard — intentionally blank

| Criterion | Weight | A: Body-on-frame | B: Unibody | C: Modular HEV | D: Other |
|---|---:|---:|---:|---:|
| Safety / crash structure | 20 | TBD | TBD | TBD | TBD |
| All-terrain durability | 15 | TBD | TBD | TBD | TBD |
| Full HEV package/service | 15 | TBD | TBD | TBD | TBD |
| Mass / payload / CG | 10 | TBD | TBD | TBD | TBD |
| Ride / handling | 10 | TBD | TBD | TBD | TBD |
| Manufacturing / sourcing | 10 | TBD | TBD | TBD | TBD |
| Lifecycle cost / scalability | 8 | TBD | TBD | TBD | TBD |
| Repairability / service | 7 | TBD | TBD | TBD | TBD |
| Future platform reuse | 5 | TBD | TBD | TBD | TBD |
| **Total** | **100** | **NOT SCORED** | **NOT SCORED** | **NOT SCORED** | **NOT SCORED** |

## 6. Evidence package required per candidate

For each architecture, create a comparable evidence package with the same assumptions and boundary conditions:

1. Vehicle package: wheelbase, track, overall envelope, ground clearance, seating package, cargo and access.
2. Mass model: curb-mass estimate by subsystem, five occupants, payload, axle loads, GVWR and centre of gravity.
3. Structural concept: load paths, material/process assumptions, joints, corrosion, fatigue and crash development plan.
4. Suspension/driveline package: geometry, articulation, steering, brakes, tyres, differential, RWD/e-AWD arrangement and recovery provisions.
5. Full HEV package: candidate engine/motor/transmission topology, fuel system, HV battery, exhaust, cooling, thermal separation and service access.
6. Electrical/software package: power distribution, compute, wiring, network interfaces, diagnostics, cybersecurity and update strategy.
7. Safety package: preliminary HARA, DFMEA inputs, occupant protection, HV safety, fire, water ingress and cabin-transform mechanism hazards.
8. Manufacturing package: processes, tooling, assembly sequence, tolerances, supplier capability, quality controls and traceability.
9. Service package: inspection access, repair strategy, diagnostic access, parts availability and lifecycle support.
10. Compliance package: market-specific classification, regulations, technical-service/laboratory route and evidence plan.
11. Supply-chain/IP package: actual manufacturer, country of manufacture, upstream origin/control, commercial-use licence, security and maintenance.
12. Cost/resource package: transparent assumptions for engineering effort, tooling, component cost, validation and lifecycle; no expenditure commitment implied.

## 7. Required sensitivity studies

At minimum, test how the preferred candidate changes when these assumptions change:

- Five occupants plus luggage and installed accessories.
- 450–520 kg payload study range; not a rating.
- 2.0 L Full HEV evaluation baseline versus 2.5 L comparison candidate.
- RWD versus e-AWD.
- Different battery placements and cooling routes.
- High ambient temperature, sustained grade and loaded operation.
- Rough-road fatigue and underbody protection.
- Water exposure design objective versus conservative flood-avoidance-only configuration.
- Local manufacturing versus international contract manufacturing.
- Different target-market regulatory requirements.

Do not assume that a 700 mm water-wading objective is feasible for any architecture. Evaluate the complete vehicle and component safety implications only after requirements and qualified test methods are defined.

## 8. Decision record

| Field | Entry |
|---|---|
| Trade study ID | PUI89-VP-ARCH-TS-001 |
| Study owner | TBD |
| Qualified reviewers | TBD |
| Candidate set approved by Founder | NOT YET |
| Weights approved by Founder | NOT YET |
| Evidence baseline frozen | NOT YET |
| Mandatory gates completed | 0 / 8 |
| Scoring completed | NO |
| Recommended architecture | NONE |
| Founder decision | PENDING |
| Decision date | PENDING |
| Rationale and dissent | PENDING |

## 9. Review and approval sequence

1. Product Owner confirms mission profile and measurable requirements.
2. Researcher gathers traceable, commercially usable and PUI89-compliant evidence.
3. Technology Leader prepares comparable package, interface and feasibility studies.
4. Qualified vehicle, structural, powertrain, safety and compliance specialists review relevant evidence.
5. Programme owner records risks, unknowns, assumptions and dissenting opinions.
6. Founder approves the candidate set and weighting before scoring.
7. Qualified reviewers complete evidence-backed scoring and sensitivity analysis.
8. Founder selects, rejects or requests further study in a dated decision record.
9. Update the master engineering specification and DVP&R only through a reviewed change.
10. No procurement, supplier award, prototype build, public-road testing or production release follows automatically from architecture selection.

## 10. Current status

- **DOCUMENTED:** trade-study method, draft criteria, candidate definitions and evidence checklist.
- **NOT APPROVED:** scoring weights, candidates, architecture selection or any supplier.
- **NOT PERFORMED:** engineering calculations, CAD package comparison, simulation, physical test or independent design review.
- **NEXT:** Founder review of mission profile and draft weights; then prepare evidence-backed candidate packages.
