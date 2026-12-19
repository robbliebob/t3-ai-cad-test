# Engineering and CAD validation gate

Use this checklist for each mechanism. Attach calculations and CAD evidence. A checked box requires a verifiable observation, not an AI guess.

## Requirements
- [ ] Measurable travel, speed, force, duty cycle, budget and mass requirements documented.
- [ ] Units, reference frame, mounting envelope, season and rules revision identified.
- [ ] Any unknown or estimated value visibly labeled.

## Mechanical
- [ ] Motor curve, supply voltage, efficiency, continuous current and thermal limits considered.
- [ ] Torque and speed at expected load, acceleration and worst-case load evaluated with margin.
- [ ] Gears, sprockets, chains, pulleys and belts use compatible **exact** profile/pitch/width/teeth.
- [ ] Shaft/bearing geometry, loading, bending, retention, fit and key/hex/spline verified.
- [ ] Fastener engagement, bolt access, thread type, preload and vibration retention checked.
- [ ] Geometry, center distances, clearances, fastener access and serviceability measured.
- [ ] End stops, pinch points, pinch guards, wire/cable routing and emergency safe state considered.
- [ ] Elevator: backdrive/braking, hard stops, cable management, stage travel and tip stability considered.
- [ ] Intake/shooter: compression, wheel speed, contact loads, overspeed and guards considered.

## CAD
- [ ] Exact purchased component SKU mapped to verified vendor geometry or marked PROXY.
- [ ] Import units and at least one known dimension checked.
- [ ] Mate motion and degrees of freedom verified; interference checked at **min/mid/max** travel.
- [ ] BOM quantities, CAD filenames, revision and supplier links reconcile.
- [ ] Manufacturable features and tooling constraints reviewed.

## Season / evidence
- [ ] Relevant official game manual, updates and Q&A checked for the **correct season**.
- [ ] As of 2026-12-04, 2027 compliance is `NOT_CHECKED` (2027 manual unpublished).
- [ ] Physical testing plan and unresolved risks listed.

Statuses: `VERIFIED` with evidence; `ESTIMATED` with assumptions; `NOT_CHECKED` with reason; `BLOCKED` with next step. CAD checks do not replace physical tests.
