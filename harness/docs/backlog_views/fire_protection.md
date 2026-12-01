# Backlog report: fire_protection (P2)

Generated from `docs/BACKLOG.md` by `tools/build/backlog_views.py`. Do not edit; edit BACKLOG.md.
Grouped as Epic (`##` section) > Feature (ID prefix) > Task. Line numbers point into BACKLOG.md.

Status: DONE 0, PARTIAL 4, MISSING 18, BLOCKED 0, DEPRECATED 0

## PARTIAL (4)

### Epic: Otras áreas (eléctricas: iluminación, tomacorrientes y el editor de planos)

**Feature FDA**
- `FDA-00` (line 951) Fire detection (discipline fire_protection, detection only; owner request 2026-11-30). Started 2026-11-30: the procedure docs/FIRE_DETECTION_ENGINEERING_PROCEDURE.md (the real engineering process, for
- `FDA-02` (line 953) FDA-02 (Professional Grade) Building and space data model: spaces with use, ceiling height and type, voids, partitions, environment (dust, steam, air flow, temperature), compartments, escape routes, s
- `FDA-03` (line 954) FDA-03 (Critical Path) First end-to-end fire detection pipeline stage of the fire_protection discipline: spaces in, device counts and layouts, zones, battery and circuit calculations, schedules, BOQ a
- `FDA-11` (line 962) FDA-11 (Professional Grade) Cause-and-effect matrix and interface list as structured documents (inputs, outputs, confirmation logic, signal types, owner of each interface, test record per line): HVAC,

## MISSING (18)

### Epic: Otras áreas (eléctricas: iluminación, tomacorrientes y el editor de planos)

**Feature FDA**
- `FDA-01` (line 952) FDA-01 (Professional Grade) Fire detection lifecycle and design basis (docs/FIRE_DETECTION_ENGINEERING_PROCEDURE.md F0 to F9): the fire strategy and risk basis as structured inputs, the fire detection
- `FDA-04` (line 955) FDA-04 (Professional Grade) Detector selection logic by environment and hazard as rules with source and review status (point optical, multi-sensor, heat, beam, ASD, linear heat, flame, gas, video); ne
- `FDA-05` (line 956) FDA-05 (Production Ready) Standards as extracted data: NFPA 72 (adopted edition), BS 5839-1:2025, CEN/TS 54-14:2018, EN 54-4 and EN 54-23, Decreto 351/79 Annex VII (articles 160 to 187) and the provin
- `FDA-06` (line 957) FDA-06 (Professional Grade) Layout of special spaces: corridors, sloped, peaked, high, beam and joist ceilings, voids, stratification and air-flow effects on detector positions; extends room_grid (fla
- `FDA-07` (line 958) FDA-07 (Professional Grade) Device layouts on the plans: positions, symbols (NFPA 170 or the project's), addresses and texts as DXF through the drawing engine, a layout per floor, the device schedule;
- `FDA-08` (line 959) FDA-08 (Professional Grade) Manual call point placement along the escape routes from the travel distance and the mounting height; the BS 5839-1 values are in the reference (secondary), NFPA 72 values 
- `FDA-09` (line 960) FDA-09 (Professional Grade) Notification design: sounder and beacon placement and coverage, strobe tables (not obtained), voice evacuation (speaker spacing, intelligibility), circuit splitting by the 
- `FDA-10` (line 961) FDA-10 (Professional Grade) Loop and panel design: loop topology with isolators, devices per loop and per isolator group, panel and loop sizing with spare capacity, networking and redundancy; the manu
- `FDA-12` (line 963) FDA-12 (Professional Grade) Zoning: zone plan and schedule from the layout and the rules (maximum area and search distance were not confirmed; zone_check takes the limit as input), stair, shaft and vo
- `FDA-13` (line 964) FDA-13 (Professional Grade) Detection equipment catalogues as data with certification and electrical values (detectors, panels, MCPs, sounders, strobes, isolators, modules, power supplies; currents an
- `FDA-14` (line 965) FDA-14 (Professional Grade) Fire detection documents: the memorandum, the design report, specification, data sheets, BOQ and RFQ of the detection equipment as documents of stage 11 (catalogue entries,
- `FDA-15` (line 966) FDA-15 (Professional Grade) Commissioning and acceptance: procedures and test forms (device tests, fault tests, C&E lines, interface tests, sound level measurements, soak period), the record of comple
- `FDA-16` (line 967) FDA-16 (Nice To Have) Handover and maintenance: as-built dossier, logbook, periodic test plan and records, servicing certificates, false-alarm management, change management. The intervals need FDA-05.
- `FDA-17` (line 968) FDA-17 (Production Ready) Verification campaign of every Research-Derived value of the fire detection engine against the standards by a person (coverage, durations, voltage budget, audibility, formula
- `FDA-18` (line 969) FDA-18 (Nice To Have) Other detection technologies and special areas: ASD pipe network design, beam detector range, flame detector field of view, linear heat cable, gas and CO detection, video detecti
- `FDA-19` (line 970) FDA-19 (Professional Grade) Interface definition with the future suppression workstream (signals only: release, discharge status, flow and tamper switches, pre-alarm); decide it before suppression sta
- `FDA-20` (line 971) FDA-20 (Professional Grade) The platform serves one discipline: the project store, run, review, approve, issue, the CLI and the MCP tools import disciplines.electrical_lv in 18 places (found 2026-11-3
- `FDA-21` (line 972) FDA-21 (Professional Grade) Documents of a non-electrical discipline: the fire detection documents carry a report of blocks (headings, paragraphs, tables, bullets) in the shape the PV and electrical d

## Roadmap classes of the open tasks

Judgement of the 2026-11-29 roadmap analysis (`tools/build/roadmap_classes.json`); status stays in BACKLOG.md. WAITING_FOR_OWNER, WAITING_FOR_STANDARD and WAITING_FOR_DATA mark a task that cannot advance without the owner, a standard or data.

### Critical Path (Electrical MVP, or PV MVP) (1)

- `FDA-03` [PARTIAL] First end-to-end fire detection pipeline stage of the `fire_protection` discipline: spaces in, device counts and layouts, zones, battery and circuit c

### Professional Grade (17)

- `FDA-00` [PARTIAL] Fire detection discipline: procedure, research and foundation engine.
- `FDA-01` [MISSING] Fire detection lifecycle and design basis (`docs/FIRE_DETECTION_ENGINEERING_PROCEDURE.md` F0 to F9): the fire strategy and risk basis as structured in
- `FDA-02` [PARTIAL] Building and space data model: spaces with use, ceiling height and type, voids, partitions, environment (dust, steam, air flow, temperature), compartm
- `FDA-04` [MISSING] Detector selection logic by environment and hazard as rules with source and review status (point optical, multi-sensor, heat, beam, ASD, linear heat, 
- `FDA-06` [MISSING] Layout of special spaces: corridors, sloped, peaked, high, beam and joist ceilings, voids, stratification and air-flow effects on detector positions; 
- `FDA-07` [MISSING] Device layouts on the plans: positions, symbols (NFPA 170 or the project's), addresses and texts as DXF through the drawing engine, a layout per floor
- `FDA-08` [MISSING] Manual call point placement along the escape routes from the travel distance and the mounting height; the BS 5839-1 values are in the reference (secon
- `FDA-09` [MISSING] Notification design: sounder and beacon placement and coverage, strobe tables (not obtained), voice evacuation (speaker spacing, intelligibility), cir
- `FDA-10` [MISSING] Loop and panel design: loop topology with isolators, devices per loop and per isolator group, panel and loop sizing with spare capacity, networking an
- `FDA-11` [PARTIAL] Cause-and-effect matrix and interface list as structured documents (inputs, outputs, confirmation logic, signal types, owner of each interface, test r
- `FDA-12` [MISSING] Zoning: zone plan and schedule from the layout and the rules (maximum area and search distance were not confirmed; `zone_check` takes the limit as inp
- `FDA-13` [MISSING] Detection equipment catalogues as data with certification and electrical values (detectors, panels, MCPs, sounders, strobes, isolators, modules, power
- `FDA-14` [MISSING] Fire detection documents: the memorandum, the design report, specification, data sheets, BOQ and RFQ of the detection equipment as documents of stage 
- `FDA-15` [MISSING] Commissioning and acceptance: procedures and test forms (device tests, fault tests, C&E lines, interface tests, sound level measurements, soak period)
- `FDA-19` [MISSING] Interface definition with the future suppression workstream (signals only: release, discharge status, flow and tamper switches, pre-alarm); decide it 
- `FDA-20` [MISSING] The platform serves one discipline: a plug-in interface for several is an architecture decision.
- `FDA-21` [MISSING] A shared document renderer for the report blocks of every discipline.

### Production Ready (2)

- `FDA-05` [MISSING] Standards as extracted data: NFPA 72 (adopted edition), BS 5839-1:2025, CEN/TS 54-14:2018, EN 54-4 and EN 54-23, Decreto 351/79 Annex VII (articles 16
- `FDA-17` [MISSING] Verification campaign of every Research-Derived value of the fire detection engine against the standards by a person (coverage, durations, voltage bud

### Nice To Have (2)

- `FDA-16` [MISSING] Handover and maintenance: as-built dossier, logbook, periodic test plan and records, servicing certificates, false-alarm management, change management
- `FDA-18` [MISSING] Other detection technologies and special areas: ASD pipe network design, beam detector range, flame detector field of view, linear heat cable, gas and
