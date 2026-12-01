# Backlog report: renewables (P1)

Generated from `docs/BACKLOG.md` by `tools/build/backlog_views.py`. Do not edit; edit BACKLOG.md.
Grouped as Epic (`##` section) > Feature (ID prefix) > Task. Line numbers point into BACKLOG.md.

Status: DONE 12, PARTIAL 22, MISSING 113, BLOCKED 0, DEPRECATED 2

## DONE (12)

### Epic: Discovery-centric platform program (DEC, DSC, FCT, RGS, PLT, TRC, PRJ, INT, MGR)

**Feature PVW**
- `PVW-51` (line 1083) PVW-51 (Professional Grade) [process] DONE 2026-12-01: two build tests failed at HEAD. The review list was regenerated (the impact map had changed from 7 to 4 dependent engines for one unit; no norm v
- `PVW-64` (line 1096) PVW-64 (Critical Path) [stage] DONE 2026-12-01 (owner approved the stage and the four keys; the keys are in the catalogue as approved): stage S08A Meteorological Dataset Acquisition (engineer obtainab
- `PVW-74` (line 1106) PVW-74 (Critical Path) [deliverable] A plan drawing of the strip layout (modules, supports, inverters, cable runs) cannot be issued: the layout is geometry on a plane without a drawing; add a drawing 
- `PVW-75` (line 1107) PVW-75 (Critical Path) [deliverable] Preliminary package generator: the twelve reports (design basis, system, layout, electrical architecture, strings, DC cabling, AC cabling, yield, structural, risks
- `PVW-88` (line 1120) PVW-88 (Critical Path) [platform] Structural model of an existing structure: a 3D model from survey data (columns, bracing, top truss, bases, existing cables) with the modules and equipment placed on 
- `PVW-90` (line 1122) PVW-90 (Critical Path) [platform] Calculation sheet generator: for every important number the equation, the inputs with source, the intermediate results, the standard clause and the norm record state;
- `PVW-98` (line 1130) PVW-98 (Critical Path) [deliverable] Shading abacus and irradiation disk: the abacus method has its data (shading_loss_tables_ar.json: 24 jurisdictions, 30 tables, 14 hour bands by 4 sun-path strips, 

### Epic: En espera / más adelante

**Feature PVX**
- `PVX-01` (line 1237) Fixes from the PV stress test (pvmax, 2026-11-20). inverter: auto raised for the MPPT input current now says the installed count and the real DC/AC (inverters_raised, en/es; before, inverter_auto said
- `PVX-04` (line 1240) Roof plants: 3D, equipment detail sheet and plant single-line. Done 2026-11-21: 3D model (pv_roof_model3d), equipment detail sheet and plant single-line (pv_roof._sld, inverters without positions, lib
- `PVX-07` (line 1243) FreeCAD export from the harness model. Done 2026-11-20: stage 10 writes <name>_pv_model_3d_freecad.FCMacro (epc_drawing.pv_freecad) in 05_3D: every distinct table and inverter is one part, every insta
- `PVX-08` (line 1244) The time zone needs timezonefinder. Done 2026-11-20: the form says pv_timezone (en/es) naming the missing package, or that the point has no zone, and asks for utc_offset_h.

**Feature PV**
- `PV-15` (line 1252) DC and AC cables and their voltage drops (done 2026-11-30 for the DC string cable, under the autonomous continuation policy: the approach was chosen and documented, not asked). engine_inputs.pv.dc_cab

## PARTIAL (22)

### Epic: Discovery-centric platform program (DEC, DSC, FCT, RGS, PLT, TRC, PRJ, INT, MGR)

**Feature PVW**
- `PVW-01` (line 1015) PVW-01 (Professional Grade) (2026-11-30, drafted) PV engineering workflow from client request to as-built: 39 stage cards with the eleven fields, 36 gates, the Discovery interaction (creates, requests

### Epic: En espera / más adelante

**Feature PV**
- `PV-12` (line 1234) Conectar epc_pv a los datos de equipos (2026-11-20). Hecho: epc_pv.equipment (inversores derivados de las 10 fichas, estructuras, formatos y tecnologías de módulos, accesorios, referencias de factibil
- `PV-13` (line 1235) Detalle 2D y 3D del equipamiento PV desde los JSON (2026-11-20). Hecho: módulo (marco, caja de conexiones, celdas), inversor (envolvente, bornes, display, interruptor) y postes con el perfil del regis
- `PV-10` (line 1236) PV-10 (2026-11-30: split into one task each, PV-14 to PV-28, below PVX-13; this entry keeps the history) Proyecto PV completo (análisis de brechas 2026-11-19, /mnt/project-files/pv/INFORME_brechas_PV.
- `PV-14` (line 1250) Shading by obstacles (child of PV-10, split 2026-11-30). Done 2026-11-30 under the autonomous continuation policy (Research-Derived, Pending Verification, docs/governance/RESEARCH_PV_SHADING.md): epc_
- `PV-31` (line 1251) Wire the obstacle shading into the yield (from PV-14, 2026-11-30). Done 2026-11-30 (Research-Derived, Pending Verification): an array may carry shading_loss_pct (validated 0 to 100); the engine keeps 
- `PV-16` (line 1254) DC protections and the contribution of the generator to the short circuit (child of PV-10 and PVX-13 a). Done 2026-11-30 for the string fuse, under the autonomous continuation policy (research, choose
- `PV-17` (line 1256) PV earthing (child of PV-10). Done (research-derived, pending verification, docs/governance/RESEARCH_PV_EARTHING.md): epc_pv.bonding_conductor (minimum frame bonding section by material, with and with
- `PV-20` (line 1259) PV documents (child of PV-10). Done 2026-11-30: the PV study report (pv_yield_study) carries the DC string cables, the string fuses and the frame bonding when stage 3 computed them, each labelled Rese
- `PV-32` (line 1260) What is left of the PV documents (from PV-20, 2026-11-30). Done 2026-11-30: the PV calculation memorandum is its own document (pv_memorandum, type CAL, pv_calculation_memo; catalogue, naming, stage 11
- `PV-21` (line 1261) Inverter efficiency curve in the yield (child of PV-10 and AUD-03). Done (research-derived, pending verification, docs/governance/RESEARCH_PV_INVERTER_EFFICIENCY.md): optional efficiency_curve in the 
- `PV-22` (line 1262) Economic feasibility (child of PV-10 and PVX-09). Done 2026-11-30 (Research-Derived, Pending Verification): epc_pv.lifetime_economics gives the net present value, internal rate of return, levelised co
- `PV-23` (line 1263) O&M plan (child of PV-10). Done 2026-11-30 (Research-Derived, Pending Verification, docs/governance/RESEARCH_PV_OM.md): epc_pv.om_plan lists 9 preventive tasks with their interval, basis and conflict 
- `PV-27` (line 1267) Roof planes that are not rectangles or not aligned with the axes (child of PV-10). Done 2026-11-30: a plane may carry an outline (points in its own coordinates); modules are placed only where they and
- `PV-34` (line 1269) What is left of the non-rectangular roof planes (from PV-27, 2026-11-30). Done 2026-11-30: the roof layout, stringing and cabling plans draw a plane with its own outline (a rectangular plane is drawn 

**Feature PVX**
- `PVX-02` (line 1238) Stage 10 memory and size on big plants. Done: the 3D in blocks, sectors and a master (see PVX-01), and a clear bilingual error when the system kills a run (cli_killed, 2026-11-20). Left: the 2D sheets
- `PVX-03` (line 1239) Mixed plants (roof and ground in one project). Done 2026-11-30: a section with roof and a ground layout is a mixed plant: the arrays of document stay (they are the ground arrays, placed by the layout)
- `PVX-06` (line 1242) The board, the memorandum and the terminal list do not grow with the plant. A 49 MWp plant with 512 inverters still produces one 3-terminal auxiliary circuit (E-AUX-01). Done 2026-11-21: the PV yield 
- `PVX-09` (line 1245) The harness compares alternatives and builds the best one (owner request, 2026-11-20). Done 2026-11-21: a ground plant filled to its site already tried every module, both orientations and the tilts; n
- `PVX-10` (line 1246) Part library from the equipment records (owner request, 2026-11-20). Done 2026-11-21: epc_drawing.part_library draws any record with a geometry (50 parts of 85 records today) as DXF blocks and a FreeC
- `PVX-12` (line 1248) Electrical symbols as SVG, parts as JSON (owner decision, 2026-11-21). 3D parts stay in JSON records (ADR-0012). The IEC 60617 symbol library already has SVG sources converted to DXF blocks (epc_symbo
- `PVX-13` (line 1249) Leftovers of the PV work, recorded when the thread closed (2026-11-21). (a) (split 2026-11-30: PV-15 cables, PV-16 protections, PV-18 generation as a load line) DC string cables and DC protections (st

## MISSING (113)

### Epic: Discovery-centric platform program (DEC, DSC, FCT, RGS, PLT, TRC, PRJ, INT, MGR)

**Feature PVW**
- `PVW-02` (line 1016) PVW-02 (Critical Path) Load the PV workflow into the Discovery assets: the 41 proposed fact keys, the new studies, calculations and deliverables, rules per stage, and the PV intake sets (DSC-02, DSC-0
- `PVW-03` (line 1017) PVW-03 (Professional Grade) Project 01 as the laboratory: re-run Discovery and the workflow as the undelivered documents arrive (PV memorandum, PV single line, roof layout, canopy structural drawing a
- `PVW-04` (line 1018) PVW-04 (Critical Path) Readiness with four levels (prepare, preliminary, detailed, IFC) in the intake-set schema, replacing prepare and calculate (finding F6 of the workflow); an owner decision before
- `PVW-05` (line 1019) PVW-05 (Critical Path) Finding F1 of the PV workflow: the engagement role (owner's engineer, contractor's engineer, independent reviewer) is a fact, project.engagement_role, that inverts steps (specif
- `PVW-06` (line 1020) PVW-06 (Critical Path) Finding F2: compound projects (two assets sharing a board or a route). The Discovery result gets sub-projects, classify_as fires per sub-project, and the shared board is an inte
- `PVW-07` (line 1021) PVW-07 (Critical Path) Findings F3 and F12: evidence is weighed by clause kind (scope, interface, test, as-built, annex, named drawing); a keyword is not a scope but an interface clause is evidence. R
- `PVW-08` (line 1022) PVW-08 (Professional Grade) Findings F4 and F5: scope-boundary facts (pv.subsystem_in_scope) and interface facts for items supplied by others; the pattern 'excluded but guaranteed' (a host structure e
- `PVW-09` (line 1023) PVW-09 (Professional Grade) Finding F7: a performance guarantee without a verification method; pv.performance_ratio_target carries its method and period, and a decision is taken at S00 or S08 (not at 
- `PVW-10` (line 1024) PVW-10 (Professional Grade) Finding F8: contractual review and acceptance rules (response times, no tacit approval, executive-project lead time, payment milestones tied to handover) as the fact projec
- `PVW-11` (line 1025) PVW-11 (Critical Path) Findings F9 and F14: documents named in a file tree but not delivered, and lists or annexes that a clause promises and the document does not contain, become blocking requests; a
- `PVW-12` (line 1026) PVW-12 (Professional Grade) Finding F10: never infer an equipment rating from a cable section or a drawing; the missing PV facts keep the discipline Blocked with a precise list. A rule and a test.
- `PVW-13` (line 1027) PVW-13 (Professional Grade) Finding F11: utility.operator_kind (external distributor, plant network operator, both); interconnection is conditional, not excluded, when a PV system may connect; the pla
- `PVW-14` (line 1028) PVW-14 (Professional Grade) Finding F13: the concept may be given by the client; S09A has two paths (develop, or verify and adopt a given concept as a decided fact whose source is the client).
- `PVW-15` (line 1029) PVW-15 (Critical Path) Readiness roadmap as a Discovery output: blockers by type (fact, document, decision, study, gate), provider, stage, disciplines blocked, unblocking document, work unlocked, rank
- `PVW-16` (line 1030) PVW-16 (Critical Path) Bridge decisions: an assumption package accepted as a unit at a gate converts blockers into recorded assumptions (name, date, reason, owner, closure), so that Preliminary engine
- `PVW-17` (line 1031) PVW-17 (Professional Grade) Load the 36 gates of the PV workflow as open_gate rules and decision-log records, with who decides and what each unlocks.
- `PVW-18` (line 1032) PVW-18 (Professional Grade) Reader requirement: the document reader handles lists, tables and annexes and reports a promised list that is absent; DOCX lists were the case found in the reference projec
- `PVW-19` (line 1033) PVW-19 (Professional Grade) Request package and answer tracking as a register view: documents and questions by provider, each with the reason and the stage it unblocks (generic form of the Project 01 
- `PVW-21` (line 1049) PVW-21 (Professional Grade) [study] Study and calculation catalogue completion found by the consistency check: add independent_verification; produces links for foundation reactions, soil thermal resis
- `PVW-22` (line 1050) PVW-22 (Critical Path) [rule] Rule base coverage found by running the rules against the scenario library and a real register: PV core activates LV, earthing and civil; fire detection activates LV and 
- `PVW-23` (line 1051) PVW-23 (Professional Grade) [rule] Scenario library fixes: fixtures carry their own thresholds; inputs complete from the evidence (metering); the oracle states the blocking set; SC-01 wording (two cub
- `PVW-24` (line 1052) PVW-24 (Critical Path) [platform] Blocking set and threshold semantics in the model: blocking = missing + conflicted + below minimum status + unreviewed; a missing threshold fails loudly only when the
- `PVW-25` (line 1053) PVW-25 (Critical Path) [fact] Multi-instance facts: several structures, boards, routes and cubicles in one project; asset id qualifier or a linked asset register; asset identity is a fact (an apparent
- `PVW-26` (line 1054) PVW-26 (Critical Path) [fact] Controlled vocabularies: every choice-kind key lists its allowed codes (choices); the register validates values; descriptions go to a note (a free-text value silenced the
- `PVW-27` (line 1055) PVW-27 (Professional Grade) [fact] Proposed-key path and missing key families: board., cable., charger. (equipment data), project. (contract facts), pv. (requirements); the register pilot had 27 of 52
- `PVW-28` (line 1056) PVW-28 (Critical Path) [platform] Reconcile the engine-input guide (32 sections, 75 fields, composite objects) with the Discovery catalogue (106 keys): one vocabulary, facts first, engine inputs deriv
- `PVW-29` (line 1057) PVW-29 (Critical Path) [stage] Tender-response stage and the award gate for a bidder: project.contract_stage, visit certificate, clarification circulars, bid forms, order note, schedule within the con
- `PVW-30` (line 1058) PVW-30 (Critical Path) [stage] Basic-design review stage and deliverable for a bidder: the client's basic engineering has no constructive character and must be reviewed; the discrepancy list is the fi
- `PVW-31` (line 1059) PVW-31 (Critical Path) [fact] Responsibility matrix per package (design, supply, install, test: client, contractor, third party) as facts, replacing a single engagement role; host variants (existing, 
- `PVW-32` (line 1060) PVW-32 (Professional Grade) [deliverable] Contract and project-management deliverables in the catalogue (class contract) and the missing project deliverables: quality plan and registers, pre-task anal
- `PVW-33` (line 1061) PVW-33 (Professional Grade) [fact] Contract and site facts: operating-plant work rules (lockout, hours, shifts, deliveries, fencing, noise), precedence rules, applicable standards with their availabil
- `PVW-34` (line 1062) PVW-34 (Professional Grade) [platform] Document register and title block: change description and signing technical responsible on every document; document approval stamps (approved, approved with obse
- `PVW-35` (line 1063) PVW-35 (Professional Grade) [platform] Output formats some clients require: editable DWG with PDF, digital file signature, schedule in Microsoft Project; first ask whether DXF, a signed PDF and a spre
- `PVW-36` (line 1064) PVW-36 (Critical Path) [platform] PV behind a load board in the pipeline and the engine inputs (injection into an existing board with loads, reverse power, maximum injection current), beside plant-onl
- `PVW-37` (line 1065) PVW-37 (Critical Path) [platform] Norm review pack per project: the norm records the calculations of a project use (from the run manifest) listed for the owner's review; IFC is blocked until they are 
- `PVW-38` (line 1066) PVW-38 (Professional Grade) [stage] Iteration clusters in the workflow: yield, shading, concept, equipment and layout iterate; declare first-pass assumptions, a loop limit and the closing gate (G-CONC
- `PVW-39` (line 1071) PVW-39 (Professional Grade) [process] Workflow cards cite catalogue ids (fact keys, study and calculation ids, deliverable ids, gate ids) and a check compares the cards with the Discovery assets; the 
- `PVW-40` (line 1072) PVW-40 (Professional Grade) [decision] Review the client-named tooling already in the repository (a skill for one client's specifications, a logo-layer test, notes about a client's plans in a symbol r
- `PVW-41` (line 1073) PVW-41 (Critical Path) [platform] Structured Discovery lines in the stage cards: for every stage the keys created (with status), requested (with supplier), blocking (with the blocked stages) and the k
- `PVW-42` (line 1074) PVW-42 (Professional Grade) [platform] External decision records: gate deciders such as the client, the utility, authorities, a structural engineer or an independent checker are not platform roles; re
- `PVW-43` (line 1075) PVW-43 (Professional Grade) [scenario] Scenarios for the PV variants not yet in the library: rooftop low-rise, rooftop high-rise, carport or canopy with a host by others, PV behind a load board, off-g
- `PVW-44` (line 1076) PVW-44 (Professional Grade) [process] Counts in prose drift between documents; avoid them or generate them, and add a docs check for the known counters.
- `PVW-45` (line 1077) PVW-45 (Critical Path) [platform] Calculation capability gaps found by comparing the workflow with the engines: arc flash study and labels per board, structural check of chambers, foundation design, r
- `PVW-46` (line 1078) PVW-46 (Critical Path) [study] Power quality study for a fast charger and PV inverters on one board: harmonics, flicker, power factor, reactive power, short-circuit ratio at the board; new study and f
- `PVW-47` (line 1079) PVW-47 (Professional Grade) [fact] PV technical topics absent from the stage cards: loss-model facts (albedo, bifaciality, clipping, mismatch), DC arc-fault protection, glare, hail and module robustne
- `PVW-48` (line 1080) PVW-48 (Critical Path) [platform] Requirements register with traceability: every requirement of the client's document linked to a stage, a deliverable and a verification; the compliance matrix (yes or
- `PVW-49` (line 1081) PVW-49 (Professional Grade) [process] Roadmaps and reports are views of the registers: they cite register ids (facts, assumptions, requests, contradictions) and are generated from them; a hand-written
- `PVW-50` (line 1082) PVW-50 (Professional Grade) [process] Load the items of the older PV gap analysis (docs/PHOTOVOLTAIC_ENGINEERING_PROCEDURE.md section 10.3) that have no backlog item: storage systems, floating systems
- `PVW-52` (line 1084) PVW-52 (Professional Grade) [process] The norm register shows 15 records with status pending (revision: approved), and the 200 indexed rules read as pending revision; define one state vocabulary for a
- `PVW-53` (line 1085) PVW-53 (Critical Path) [rule] Scenario oracle as a test: promote the throw-away rule evaluator into a tested helper so that the six scenarios and the rule base cannot drift (classification, states, bl
- `PVW-54` (line 1086) PVW-54 (Professional Grade) [fact] structure.exists mixes a yes or no with a description (the reference scenario holds a sentence): split into structure.exists (yes, no, unknown) and structure.descrip
- `PVW-55` (line 1087) PVW-55 (Critical Path) [fact] Obtainability class of every fact: obtained_by = owner_required (objectives, scope, acceptance, priorities, authorization), engineer_obtainable (geometry, orientation, di
- `PVW-56` (line 1088) PVW-56 (Critical Path) [rule] Operating mode of the PV system: fact pv.operating_mode (off-grid, grid-connected, hybrid); off-grid makes interconnection not applicable, does not open the export gate a
- `PVW-57` (line 1089) PVW-57 (Professional Grade) [platform] Project brief intake: a plain-language owner brief (a short numbered text) is a valid project source; the model extracts facts with the source brief item n, stat
- `PVW-58` (line 1090) PVW-58 (Critical Path) [platform] Intake reader gaps found on the reference project: a vector PDF drawing is read as text only (no page rendering: no renderer is installed), a binary CAD file has no r
- `PVW-59` (line 1091) PVW-59 (Professional Grade) [deliverable] Site visit pack generated from the open engineer-obtainable facts: a checklist of photographs, nameplates, measurements, inspection points and survey needs, a
- `PVW-60` (line 1092) PVW-60 (Professional Grade) [process] Readiness roadmaps classify every blocker as owner required, engineer obtainable, engineer derived, external party, now given or not applicable, and report the ow
- `PVW-61` (line 1093) PVW-61 (Critical Path) [stage] Engagement role changes the workflow: with project.engagement_role = owner_engineer the tender clauses of a client document are requirements the plant sets for its contr
- `PVW-62` (line 1094) PVW-62 (Critical Path) [platform] Off-grid PV on a narrow existing structure: the PV engine proposes layouts for a flat roof or a ground plant and models a grid-connected plant; the reference project 
- `PVW-63` (line 1095) PVW-63 (Critical Path) [rule] Authority of sources: an explicit owner brief outranks interpretations inferred from other documents (a question born from an ambiguity, for example two PV systems, close
- `PVW-65` (line 1097) PVW-65 (Critical Path) [platform] PV engine capability map and gaps (docs/PV_ENGINE_CAPABILITIES.md): the capabilities asked for (capacity, layout, weather, yield, strings, cabling) are not separate p
- `PVW-67` (line 1099) PVW-67 (Critical Path) [platform] Equipment catalogue gap found by designing an off-grid PV system: no battery inverter-charger, no MPPT charge controller and no storage records usable by the string d
- `PVW-68` (line 1100) PVW-68 (Critical Path) [platform] DC cable sizing limits found in real design: the reference table stops at 10 mm2, no parallel cables, 1 % drop default; a single central inverter on a 134 m strip fai
- `PVW-69` (line 1101) PVW-69 (Critical Path) [platform] Net pressure coefficients of open monopitch tables are not held by the structures engine (inputs); wind loads of PV tables cannot be computed without them; extract th
- `PVW-70` (line 1102) PVW-70 (Professional Grade) [platform] The module catalogue has no mass; the dead load of the array needs it (the value came from a research pass: 38.3 kg for a large-format module, 31.8 kg for anothe
- `PVW-71` (line 1103) PVW-71 (Critical Path) [platform] No engine checks an existing lattice structure (members, connections, bases) or designs the reinforcement of its bases; the preliminary assessment could only state lo
- `PVW-72` (line 1104) PVW-72 (Professional Grade) [platform] The AC sizing engine is board-oriented and its API is in Spanish; sizing one feeder meant building a one-circuit board; expose a feeder function with English nam
- `PVW-73` (line 1105) PVW-73 (Professional Grade) [platform] Module selection maximises installed power only: the chosen large-format module is heavier and may not suit the structure; add mass, voltage fit with the inverte
- `PVW-76` (line 1108) PVW-76 (Professional Grade) [process] Azimuth and shading cannot be derived offline from photographs: add the desk-study tasks (imagery, site plan, compass at the visit) to the site visit package gene
- `PVW-77` (line 1109) PVW-77 (Critical Path) [platform] Shading from a location: the shading engine takes obstacles as rectangles in the plane of the modules; a project has an obstacle list in geographic positions, heights
- `PVW-78` (line 1110) PVW-78 (Professional Grade) [fact] Source weight of an image measurement: a Google Earth measure by the owner (length, heading) is measured with approximate precision and a source rank below a compass
- `PVW-79` (line 1111) PVW-79 (Critical Path) [deliverable] Solar resource report: monthly GHI, DNI, DHI, air temperature and wind from the weather file, monthly and annual plane-of-array irradiation per array, long-term ba
- `PVW-80` (line 1112) PVW-80 (Critical Path) [deliverable] Charts in engineering reports: monthly irradiation, monthly energy, loss waterfall, performance ratio, sun path and horizon; the report engine has a figure block b
- `PVW-81` (line 1113) PVW-81 (Critical Path) [platform] Shading chain end to end: horizon profile, site obstacle list for ground and structure plants (positions, heights, footprints), shade diagrams, hourly loss output, an
- `PVW-82` (line 1114) PVW-82 (Critical Path) [deliverable] Layout drawings of a long narrow structure: several views or a break scale, side view and sections with heights, equipment on supports with elevations, dimensions 
- `PVW-83` (line 1115) PVW-83 (Critical Path) [deliverable] Equipment placement as input: place inverters, boards and combiners on supports at a given height and position (user or rule), drawn and checked against cable leng
- `PVW-84` (line 1116) PVW-84 (Critical Path) [deliverable] PV single line diagram with devices: DC combiners and isolators, string protection, SPD, AC breakers, metering, earthing, and an off-grid power stage with battery;
- `PVW-85` (line 1117) PVW-85 (Professional Grade) [deliverable] String wiring diagrams with cable data per string and per MPPT input. (capability audit 2026-12-01)
- `PVW-86` (line 1118) PVW-86 (Critical Path) [deliverable] DC and AC routing drawings with route lengths, supports and trays for PV; AC routing of a PV plant does not exist; the cabling plan is schematic. (capability audit
- `PVW-87` (line 1119) PVW-87 (Critical Path) [deliverable] PV cable schedule and protection schedule: DC string cables, DC fuses, AC feeders, with sections, lengths, drops and devices, in the transmittal and the workbook. 
- `PVW-89` (line 1121) PVW-89 (Critical Path) [platform] Structural analysis deliverables: member checks and utilisation factors, reactions per support, base reinforcement calculations (extends PVW-71) and a structural calc
- `PVW-91` (line 1123) PVW-91 (Critical Path) [platform] Result card: each important conclusion shown as answer, calculation, evidence, drawing, assumptions and traceability, linked through the fact register, run and transm
- `PVW-92` (line 1124) PVW-92 (Professional Grade) [deliverable] Evidence pack: photographs, image measurements (mapping screenshots), drawings and datasheet pages cited in the reports with caption and source, stored by ref
- `PVW-93` (line 1125) PVW-93 (Critical Path) [deliverable] Construction-level drawings: mounting details, base reinforcement details, board assembly, tray and cable details, with a path from draft to approved; today every 
- `PVW-94` (line 1126) PVW-94 (Professional Grade) [platform] Guided form coverage for PV: ask for the structure and wind data, DC cables, DC protection, earthing, lightning and O&M sections that the pipeline already suppor
- `PVW-95` (line 1127) PVW-95 (Critical Path) [platform] PV modes of the guided form: add an elevated or existing structure mode with a heading, equipment on supports and off-grid operation with a load; add TN-S and TN-C-S 
- `PVW-96` (line 1128) PVW-96 (Professional Grade) [process] Report consistency: one module count per report (the yield study showed 56 fitting and 52 designed), one language per document or full bilingual text (documents m
- `PVW-97` (line 1129) PVW-97 (Critical Path) [process] Final-user path rule: a simulation or a project package must use the designed interfaces (landing form, epc CLI, agents); the 2026-12-01 preliminary package of the ref
- `PVW-99` (line 1131) PVW-99 (Critical Path) [deliverable] Client-oriented documents: every document opens, before any equation or engine output, with what is being built, why, the assumptions, the risks, what the customer
- `PVW-100` (line 1132) PVW-100 (Critical Path) [platform] Calculation memory per result: selected value, inputs with source, length or other geometry, intermediate results, criterion, formula, normative reference with its r
- `PVW-101` (line 1133) PVW-101 (Critical Path) [platform] Evidence chain navigable in both directions: conclusion, calculation, evidence, drawing, assumptions, source, traceability; from a result to its evidence and from an
- `PVW-102` (line 1134) PVW-102 (Professional Grade) [deliverable] Decision package: what the customer must decide, the options, the consequence of each and a recommendation (for example the storage size or the charger power
- `PVW-103` (line 1135) PVW-103 (Professional Grade) [deliverable] Installer execution package: scope, sequence, details and acceptance tests the contractor executes, derived from the design; part of the documentation the ow
- `PVW-104` (line 1136) PVW-104 (Professional Grade) [process] Readability acceptance: a checklist and review for every client document (audience, plain language, glossary, one language per file or full bilingual text, no in
- `PVW-105` (line 1137) PVW-105 (Critical Path) [platform] Stage 12 of the designed path stopped on the reference project with two files of one transmittal share a name (stages 1 to 11 ran): find the colliding names (two PV 
- `PVW-106` (line 1138) PVW-106 (Critical Path) [process] Re-verify every capability gap recorded between 2026-11-30 and 2026-12-01 (PVW-62 to PVW-97) against origin/dev and origin/main, not against the local clone; close th
- `PVW-107` (line 1139) PVW-107 (Critical Path) [process] Synchronise the working branch with the remote before any audit or implementation: the local branch baseline/pre-discovery is 133 commits behind and 37 ahead of origi
- `PVW-108` (line 1140) PVW-108 (Professional Grade) [platform] The guided form has no field for the objective of the project: the PV descriptive report says the client did not describe the need; add the objective, the opera
- `PVW-109` (line 1141) PVW-109 (Critical Path) [deliverable] FreeCAD to a legacy role (owner, 2026-12-01; platform decision 2026-11-27: FreeCAD paused, SolidCraft strategic, MCP preferred). Where it is written: epc_draw.pv.
- `PVW-110` (line 1142) PVW-110 (Critical Path) [platform] Transmittal naming: name each file by its full file name (stem and format) or group the formats of one drawing under one entry, so that .dxf, .sc and .step of one mo
- `PVW-111` (line 1143) PVW-111 (Professional Grade) [deliverable] Own nomenclature of PV sheets: the files carry the board name (<board>_pv_layout_sheet.dxf) although the project is a PV plant, and no document code; apply t
- `PVW-112` (line 1144) PVW-112 (Critical Path) [deliverable] Deliverables index in the transmittal and the package: for each file its plain-language title, what it shows, which calculation or run produced it, its stage and 

### Epic: En espera / más adelante

**Feature PVX**
- `PVX-05` (line 1241) Inverters in the gap between rows (layout_pad_tight). Every plant with 0.5 m clearance and 2.3 m tables warns that the pad does not fit the gap, and the 3D draws the inverters there anyway. Decide whe
- `PVX-11` (line 1247) Minimal web viewer of the part library (owner request, 2026-11-21). A single local page (in harness/tools/landing/) where the author picks a part, sees it rendered in 3D (orbit, zoom, colours by data 

**Feature PV**
- `PV-29` (line 1253) What is left of the PV cables (from PV-15, 2026-11-30): the AC cables of the plant beyond the feeder per inverter, the length of a string cable computed from the layout instead of given, other makers 
- `PV-30` (line 1255) What is left of the PV protections (from PV-16, 2026-11-30): the DC isolator, the DC surge protection, the residual current device and the rapid shutdown (values not confirmed in any source: IEC 60947
- `PV-18` (line 1257) Generation as a line of the load list and the grid connection (child of PV-10, PVX-06 and PVX-13 a). The plant as a generating source in the load list and the protections of the connection point. Desi
- `PV-19` (line 1258) Self-consumption (child of PV-10). The share of the yield used on site against the load profile; needs a load profile from the client.
- `PV-24` (line 1264) Commissioning IEC 62446-1 (child of PV-10). Commissioning tests and records. WAITING_FOR_STANDARD (IEC 62446-1 read only through secondary sources, DGM-06).
- `PV-25` (line 1265) PV-25 DEFERRED (owner, 2026-11-30: no work on it or on prerequisites whose only purpose is MV integration until the owner decides) · Medium-voltage connection (child of PV-10). Connection of large pla
- `PV-26` (line 1266) Wind suction and ballast of the roof structures (child of PV-10). No wind value exists in the norm register; every roof result says roof_wind_pending. WAITING_FOR_STANDARD (wind loads, owner supplies)
- `PV-33` (line 1268) What is left of the O&M plan (from PV-23, 2026-11-30). String and combiner checks, spare parts, safety procedures (lockout and tagout, live-when-lit DC), alarm response times, KPI targets and any Arge
- `PV-28` (line 1270) Upload of the roof DXF from the landing (child of PV-10). Checked 2026-11-30, WAITING_FOR_OWNER (interface decision): the landing already saves attached files under inputs/docs/ (server.save_docs) and

## DEPRECATED (2)

### Epic: Discovery-centric platform program (DEC, DSC, FCT, RGS, PLT, TRC, PRJ, INT, MGR)

**Feature PVW**
- `PVW-20` (line 1048) PVW-20 (Critical Path) [gate] Gates catalogue as data (schema and data): id, question in both languages, who decides, what it unlocks, preconditions and outcomes (approved, approved with observations,
- `PVW-66` (line 1098) PVW-66 (Professional Grade) [platform] Weather data step as an engineering action of the workflow: coordinates from the location fact, one recorded request per project, the retrieved file stored by re

## Roadmap classes of the open tasks

Judgement of the 2026-11-29 roadmap analysis (`tools/build/roadmap_classes.json`); status stays in BACKLOG.md. WAITING_FOR_OWNER, WAITING_FOR_STANDARD and WAITING_FOR_DATA mark a task that cannot advance without the owner, a standard or data.

### Critical Path (Electrical MVP, or PV MVP) (67)

- `PVW-02` [MISSING] WAITING_FOR_OWNER Load the PV workflow into the Discovery assets: 41 proposed fact keys, new studies, calculations and deliverables, rules per stage, PV intake sets.
- `PVW-04` [MISSING] WAITING_FOR_OWNER Readiness with four levels (prepare, preliminary, detailed, IFC) in the intake-set schema; an owner decision before DSC-10.
- `PVW-05` [MISSING] Finding F1 of the PV workflow: the engagement role (owner's engineer, contractor's engineer, independent revie
- `PVW-06` [MISSING] Finding F2: compound projects (two assets sharing a board or a route). The Discovery result gets sub-projects,
- `PVW-07` [MISSING] Findings F3 and F12: evidence is weighed by clause kind (scope, interface, test, as-built, annex, named drawin
- `PVW-11` [MISSING] Findings F9 and F14: documents named in a file tree but not delivered, and lists or annexes that a clause prom
- `PVW-15` [MISSING] Readiness roadmap as a Discovery output: blockers by type (fact, document, decision, study, gate), provider, s
- `PVW-16` [MISSING] WAITING_FOR_OWNER Bridge decisions: an assumption package accepted as a unit at a gate converts blockers into recorded assumptio
- `PVW-20` [DEPRECATED] [gate] Gates catalogue as data (schema and data): id, question in both languages, who decides, what it unlocks
- `PVW-22` [MISSING] [rule] Rule base coverage found by running the rules against the scenario library and a real register: PV core
- `PVW-24` [MISSING] [platform] Blocking set and threshold semantics in the model: blocking = missing + conflicted + below minimum 
- `PVW-25` [MISSING] [fact] Multi-instance facts: several structures, boards, routes and cubicles in one project; asset id qualifie
- `PVW-26` [MISSING] [fact] Controlled vocabularies: every choice-kind key lists its allowed codes (`choices`); the register valida
- `PVW-28` [MISSING] WAITING_FOR_OWNER [platform] Reconcile the engine-input guide (32 sections, 75 fields, composite objects) with the Discovery cat
- `PVW-29` [MISSING] [stage] Tender-response stage and the award gate for a bidder: `project.contract_stage`, visit certificate, cl
- `PVW-30` [MISSING] [stage] Basic-design review stage and deliverable for a bidder: the client's basic engineering has no construc
- `PVW-31` [MISSING] [fact] Responsibility matrix per package (design, supply, install, test: client, contractor, third party) as f
- `PVW-36` [MISSING] [platform] PV behind a load board in the pipeline and the engine inputs (injection into an existing board with
- `PVW-37` [MISSING] WAITING_FOR_OWNER [platform] Norm review pack per project: the norm records the calculations of a project use (from the run mani
- `PVW-41` [MISSING] [platform] Structured Discovery lines in the stage cards: for every stage the keys created (with status), requ
- `PVW-45` [MISSING] [platform] Calculation capability gaps found by comparing the workflow with the engines: arc flash study and l
- `PVW-46` [MISSING] [study] Power quality study for a fast charger and PV inverters on one board: harmonics, flicker, power factor
- `PVW-48` [MISSING] [platform] Requirements register with traceability: every requirement of the client's document linked to a sta
- `PVW-53` [MISSING] Scenario oracle as a tested helper; state resolution rule.
- `PVW-55` [MISSING] [fact] Obtainability class of every fact: `obtained_by` = owner_required (objectives, scope, acceptance, prior
- `PVW-56` [MISSING] [rule] Operating mode of the PV system: fact `pv.operating_mode` (off-grid, grid-connected, hybrid); off-grid 
- `PVW-58` [MISSING] [platform] Intake reader gaps found on the reference project: a vector PDF drawing is read as text only (no pa
- `PVW-61` [MISSING] [stage] Engagement role changes the workflow: with `project.engagement_role = owner_engineer` the tender claus
- `PVW-62` [MISSING] [platform] Off-grid PV on a narrow existing structure: the PV engine proposes layouts for a flat roof or a gro
- `PVW-63` [MISSING] Authority ranking of sources; an owner brief closes contradictions between lower sources.
- `PVW-65` [MISSING] [platform] PV engine capability map and gaps (`docs/PV_ENGINE_CAPABILITIES.md`): the capabilities as
- `PVW-67` [MISSING] [platform] Equipment catalogue gap found by designing an off-grid PV system: no battery inverter-cha
- `PVW-68` [MISSING] [platform] DC cable sizing limits found in real design: the reference table stops at 10 mm2, no para
- `PVW-69` [MISSING] [platform] Net pressure coefficients of open monopitch tables are not held by the structures engine 
- `PVW-71` [MISSING] [platform] No engine checks an existing lattice structure (members, connections, bases) or designs t
- `PVW-77` [MISSING] [platform] Shading from a location: the shading engine takes obstacles as rectangles in the plane of
- `PVW-79` [MISSING] [deliverable] Solar resource report: monthly GHI, DNI, DHI, air temperature and wind from the weathe
- `PVW-80` [MISSING] [deliverable] Charts in engineering reports: monthly irradiation, monthly energy, loss waterfall, pe
- `PVW-81` [MISSING] [platform] Shading chain end to end: horizon profile, site obstacle list for ground and structure pl
- `PVW-82` [MISSING] [deliverable] Layout drawings of a long narrow structure: several views or a break scale, side view 
- `PVW-83` [MISSING] [deliverable] Equipment placement as input: place inverters, boards and combiners on supports at a g
- `PVW-84` [MISSING] [deliverable] PV single line diagram with devices: DC combiners and isolators, string protection, SP
- `PVW-86` [MISSING] [deliverable] DC and AC routing drawings with route lengths, supports and trays for PV; AC routing o
- `PVW-87` [MISSING] [deliverable] PV cable schedule and protection schedule: DC string cables, DC fuses, AC feeders, wit
- `PVW-89` [MISSING] [platform] Structural analysis deliverables: member checks and utilisation factors, reactions per su
- `PVW-91` [MISSING] [platform] Result card: each important conclusion shown as answer, calculation, evidence, drawing, a
- `PVW-93` [MISSING] [deliverable] Construction-level drawings: mounting details, base reinforcement details, board assem
- `PVW-95` [MISSING] [platform] PV modes of the guided form: add an elevated or existing structure mode with a heading, e
- `PVW-97` [MISSING] [process] Final-user path rule: a simulation or a project package must use the designed interfaces (
- `PVW-99` [MISSING] [deliverable] Client-oriented documents: every document opens, before any equation or engine output,
- `PVW-100` [MISSING] [platform] Calculation memory per result: selected value, inputs with source, length or other geomet
- `PVW-101` [MISSING] [platform] Evidence chain navigable in both directions: conclusion, calculation, evidence, drawing, 
- `PVW-105` [MISSING] [platform] Stage 12 of the designed path stopped on the reference project with `two files of one tra
- `PVW-106` [MISSING] [process] Re-verify every capability gap recorded between 2026-11-30 and 2026-12-01 (PVW-62 to PVW-9
- `PVW-107` [MISSING] WAITING_FOR_OWNER [process] Synchronise the working branch with the remote before any audit or implementation: the loc
- `PVW-109` [MISSING] [deliverable] FreeCAD to a legacy role (owner, 2026-12-01; platform decision 2026-11-27: FreeCAD pau
- `PVW-110` [MISSING] [platform] Transmittal naming: name each file by its full file name (stem and format) or group the f
- `PVW-112` [MISSING] [deliverable] Deliverables index in the transmittal and the package: for each file its plain-languag
- `PV-12` [PARTIAL] WAITING_FOR_DATA Equipment data connected; ambiguous inverters (Symo, SG110CX, SH10RT, SolarEdge, Enphase, Victron) wait for a person; structure choice by site.
- `PV-10` [PARTIAL] Umbrella of PV-14 to PV-28 (split 2026-11-30); its state follows the children.
- `PVX-06` [PARTIAL] Board grows with the plant (done); left: DC cables and protections, generation as a load-list line.
- `PVX-12` [PARTIAL] Single line: string combiner and AC protections; needs the protections the harness does not size yet.
- `PVX-13` [PARTIAL] Leftovers list; items (a) to (f) are split into PV-15, PV-16, PV-18 and the PVX tasks they name.
- `PV-16` [PARTIAL] String fuse done (research-derived). The isolator, SPD, RCD and rapid shutdown are PV-30.
- `PV-17` [PARTIAL] WAITING_FOR_STANDARD PV earthing: AEA 90364-7-712 and IEC 62548 read only through secondary sources.
- `PV-18` [MISSING] WAITING_FOR_OWNER Generation as a line of the load list: a design decision on the load schedule and the board.
- `PV-20` [PARTIAL] PV documents; the DC side follows PV-15 and PV-16.

### Professional Grade (63)

- `PVW-01` [PARTIAL] WAITING_FOR_OWNER PV engineering workflow from client request to as-built: 39 stage cards, 36 gates, Discovery interaction, 14 findings.
- `PVW-03` [MISSING] WAITING_FOR_DATA Project 01 as the laboratory: re-run Discovery and the workflow as the undelivered documents arrive (PV memora
- `PVW-08` [MISSING] Findings F4 and F5: scope-boundary facts (`pv.subsystem_in_scope`) and interface facts for items supplied by o
- `PVW-09` [MISSING] WAITING_FOR_OWNER Finding F7: a performance guarantee without a verification method; `pv.performance_ratio_target` carries its m
- `PVW-10` [MISSING] Finding F8: contractual review and acceptance rules (response times, no tacit approval, executive-project lead
- `PVW-12` [MISSING] Finding F10: never infer an equipment rating from a cable section or a drawing; the missing PV facts keep the 
- `PVW-13` [MISSING] Finding F11: `utility.operator_kind` (external distributor, plant network operator, both); interconnection is 
- `PVW-14` [MISSING] Finding F13: the concept may be given by the client; S09A has two paths (develop, or verify and adopt a given 
- `PVW-17` [MISSING] WAITING_FOR_OWNER Load the 36 gates of the PV workflow as `open_gate` rules and decision-log records, with who decides and what 
- `PVW-18` [MISSING] Reader requirement: the document reader handles lists, tables and annexes and reports a promised list that is 
- `PVW-19` [MISSING] Request package and answer tracking as a register view: documents and questions by provider, each with the rea
- `PVW-21` [MISSING] [study] Study and calculation catalogue completion found by the consistency check: add `independent_verificati
- `PVW-23` [MISSING] [rule] Scenario library fixes: fixtures carry their own thresholds; inputs complete from the evidence (meterin
- `PVW-27` [MISSING] [fact] Proposed-key path and missing key families: `board.*`, `cable.*`, `charger.*` (equipment data), `projec
- `PVW-32` [MISSING] [deliverable] Contract and project-management deliverables in the catalogue (class contract) and the missing p
- `PVW-33` [MISSING] [fact] Contract and site facts: operating-plant work rules (lockout, hours, shifts, deliveries, fencing, noise
- `PVW-34` [MISSING] [platform] Document register and title block: change description and signing technical responsible on every do
- `PVW-35` [MISSING] WAITING_FOR_OWNER [platform] Output formats some clients require: editable DWG with PDF, digital file signature, schedule in Mic
- `PVW-38` [MISSING] [stage] Iteration clusters in the workflow: yield, shading, concept, equipment and layout iterate; declare fir
- `PVW-39` [MISSING] Workflow cards cite catalogue ids and a check compares the cards with the Discovery assets.
- `PVW-40` [MISSING] WAITING_FOR_OWNER [decision] Review the client-named tooling already in the repository (a skill for one client's specifications,
- `PVW-42` [MISSING] [platform] External decision records: gate deciders such as the client, the utility, authorities, a structural
- `PVW-43` [MISSING] [scenario] Scenarios for the PV variants not yet in the library: rooftop low-rise, rooftop high-rise, carport 
- `PVW-44` [MISSING] [process] Counts in prose drift between documents; avoid them or generate them, and add a docs check for the k
- `PVW-47` [MISSING] [fact] PV technical topics absent from the stage cards: loss-model facts (albedo, bifaciality, clipping, misma
- `PVW-49` [MISSING] Roadmaps and reports are views of the registers and cite register ids.
- `PVW-50` [MISSING] Load the PV gap analysis items that have no backlog item (storage, floating, hosting capacity, site instructions).
- `PVW-52` [MISSING] One state vocabulary and one count for norm values (pending, approved) used by gate, review list and D21.
- `PVW-54` [MISSING] Split structure.exists from structure.description.
- `PVW-57` [MISSING] [platform] Project brief intake: a plain-language owner brief (a short numbered text) is a valid project sourc
- `PVW-59` [MISSING] [deliverable] Site visit pack generated from the open engineer-obtainable facts: a checklist of photographs, n
- `PVW-60` [MISSING] [process] Readiness roadmaps classify every blocker as owner required, engineer obtainable, engineer derived, 
- `PVW-66` [DEPRECATED] [platform] Weather data step as an engineering action of the workflow: coordinates from the location
- `PVW-70` [MISSING] [platform] The module catalogue has no mass; the dead load of the array needs it (the value came fro
- `PVW-72` [MISSING] [platform] The AC sizing engine is board-oriented and its API is in Spanish; sizing one feeder meant
- `PVW-73` [MISSING] [platform] Module selection maximises installed power only: the chosen large-format module is heavie
- `PVW-76` [MISSING] [process] Azimuth and shading cannot be derived offline from photographs: add the desk-study tasks (
- `PVW-78` [MISSING] [fact] Source weight of an image measurement: a Google Earth measure by the owner (length, heading) 
- `PVW-85` [MISSING] [deliverable] String wiring diagrams with cable data per string and per MPPT input. (capability audi
- `PVW-92` [MISSING] [deliverable] Evidence pack: photographs, image measurements (mapping screenshots), drawings and dat
- `PVW-94` [MISSING] [platform] Guided form coverage for PV: ask for the structure and wind data, DC cables, DC protectio
- `PVW-96` [MISSING] [process] Report consistency: one module count per report (the yield study showed 56 fitting and 52 
- `PVW-102` [MISSING] [deliverable] Decision package: what the customer must decide, the options, the consequence of each 
- `PVW-103` [MISSING] [deliverable] Installer execution package: scope, sequence, details and acceptance tests the contrac
- `PVW-104` [MISSING] [process] Readability acceptance: a checklist and review for every client document (audience, plain 
- `PVW-108` [MISSING] [platform] The guided form has no field for the objective of the project: the PV descriptive report 
- `PVW-111` [MISSING] [deliverable] Own nomenclature of PV sheets: the files carry the board name (`<board>_pv_layout_shee
- `PV-13` [PARTIAL] 2D and 3D equipment detail: braces, brackets, bolts, frame section; roof detail; full detail level.
- `PVX-02` [PARTIAL] 2D sheets of a 206 MWp plant are 19 MB, not split; probe beyond; open the master in AutoCAD, Revit, FreeCAD.
- `PVX-03` [PARTIAL] Mixed plants (roof and ground in one project): several plant areas, each with arrays.
- `PVX-05` [MISSING] Inverters in the row gap: needs a design decision (row end, outside the field or central station).
- `PVX-09` [PARTIAL] Compare foundation and cost, choose the structure automatically, vary pitch and table shape.
- `PVX-10` [PARTIAL] Part library: features and positions missing in 35 records; accessory selection rule needs the owner.
- `PV-14` [PARTIAL] Shading by obstacles; needs a shading method (references pending review).
- `PV-31` [PARTIAL] Shading wired into the yield; DXF heights are an owner decision.
- `PV-29` [MISSING] AC cables of the plant, the string cable length from the layout, other makers and sections above 10 mm2 (owner data).
- `PV-19` [MISSING] WAITING_FOR_DATA Self-consumption needs a load profile from the client.
- `PV-32` [PARTIAL] PV documents: fuse and bonding quantities wait for data.
- `PV-21` [PARTIAL] Inverter efficiency curves in the yield.
- `PV-22` [PARTIAL] Economic feasibility with references pending review; the client's own price stays an input.
- `PV-27` [PARTIAL] Non-rectangular or unaligned roof planes.
- `PV-33` [MISSING] O&M gaps wait for the standards and the guides as text.
- `PV-34` [PARTIAL] Non-rectangular roof planes: 3D slab, rotated grid, hips and valleys.

### Production Ready (5)

- `PV-30` [MISSING] WAITING_FOR_STANDARD Isolator, SPD, RCD, rapid shutdown and generator short-circuit contribution: values not confirmed in any source.
- `PV-23` [PARTIAL] O&M plan.
- `PV-24` [MISSING] WAITING_FOR_STANDARD IEC 62446-1 commissioning.
- `PV-25` [MISSING] MV connection; depends on PRB-07.
- `PV-26` [MISSING] WAITING_FOR_STANDARD Wind suction and ballast: no wind value in the norm register.

### Nice To Have (2)

- `PVX-11` [MISSING] Local web viewer of the part library.
- `PV-28` [MISSING] WAITING_FOR_OWNER Interface decision: how the person marks the roof DXF among the attached files and gives the setback and module data.

### Waiting (cannot advance without the owner, a standard or data)

- WAITING_FOR_DATA (3): `PVW-03`, `PV-12`, `PV-19`
- WAITING_FOR_OWNER (13): `PVW-01`, `PVW-02`, `PVW-04`, `PVW-09`, `PVW-16`, `PVW-17`, `PVW-28`, `PVW-35`, `PVW-37`, `PVW-40`, `PVW-107`, `PV-18`, `PV-28`
- WAITING_FOR_STANDARD (4): `PV-30`, `PV-17`, `PV-24`, `PV-26`

## Mentioned by tasks of other disciplines (53)

Matched by keyword (`backlog_disciplines.json`), not by ID prefix; read the task to see how it relates.

- `GEN-02` [DONE] (platform, line 53) Reference projects (was C). python harness/tools/ci/reference_run.py runs four fictional projects of harness/tests/golden_projects/ (synthet
- `GEN-09` [DONE] (platform, line 68) Engine contracts generated from schemas (was J). harness/docs/ENGINE_CONTRACTS.md is written by engine_contracts.py from the five engines th
- `OPT-16` [PARTIAL] (platform, line 69) One small versioned example case per engine, used as test, documentation and call example. Examples exist for aea90364, lighting, receptacle
- `SYM-01` [PARTIAL] (electrical_lv, line 82) Catalogue schema and epc_symbols API (resolve, svg_fragment, dxf_block, terminals, list) with aliases of the old names. Done 2026-11-22: epc
- `OPT-02` [DONE] (platform, line 84) All engines as called functions (ADR-0038) (checked 2026-11-30: the text below says ADR-0040 is complete for the five jobs: MLD, plan, PV dr
- `OPT-11` [PARTIAL] (platform, line 88) Read the project once: one loader builds the data package and hands it to each function. Done 2026-11-23: the title block request is read on
- `SYM-03` [PARTIAL] (electrical_lv, line 92) photovoltaic domain and PV drawings insert library symbols; (done 2026-11-23: pv_diagrams._symbol resolves through epc_symbols; pending: the
- `OPT-01` [MISSING] (platform, line 95) Optimise the engines (measured 2026-11-25). Measured: tray parts library 0.3 s (107 parts, 22 786 faces); writing 20 parts to DXF 1 s, of wh
- `DGM-15` [MISSING] (electrical_lv, line 119) Discipline leaders and interdisciplinary coordinators (owner, 2026-11-21): a coordination layer above each discipline flow: discipline leade
- `DGM-11` [MISSING] (electrical_lv, line 123) Same method for the other disciplines and for PV plants (owner, 2026-11-21): builders and topology kinds for PV strings and combiners, HVAC,
- `DGM-14` [MISSING] (electrical_lv, line 124) Same flow for photovoltaic plants (owner, 2026-11-21): analysis of the plant (string, optimizer, combiner, fuse, isolator, SPD, inverter, ra
- `DGM-07` [MISSING] (electrical_lv, line 125) Feed epc_pv and the PV drawings from these criteria (decision rules for DC protection, grounding, SPD) once the PV equipment loader (audit H
- `OPT-13` [DONE] (platform, line 135) Property tests for the calculation engines (done 2026-11-23 for voltage_drop, feeder_sizing (section choice), load_balance, grounding, short
- `DGM-05` [MISSING] (electrical_lv, line 170) Open source conflicts for a person: string fuse factor (1.5 x Isc vs 1.25 x 1.25 x Isc), RCD type on transformerless inverters (A vs B), rap
- `REC-06` [MISSING] (platform, line 189) Wire the runtime policy and skeletons. Make the orchestrator read ai_runtime.json; add the discipline contract test folder to the gate; move
- `CAD-02` [MISSING] (platform, line 191) Build the SolidCraft path for the 3D work (from CAD-01, ADR-0044; the evaluation is closed by the owner). An adapter over the harness models
- `REC-07` [DONE] (platform, line 192) Priorities and visibility (2026-11-29, owner decision): P0 electrical, P1 photovoltaics, P2 the rest (backlog_disciplines.json); reports by 
- `REC-14` [DONE] (platform, line 195) SIM-13 P4: informational note on low sheet use (2026-11-29): epc_drawing.export.plan_sheet.compose now also returns use_pct (share of the fr
- `REC-19` [DONE] (platform, line 201) Gate hygiene found while closing PV-15 (2026-11-30): (1) engine-plan failed now and then because test_draw_plan.TestDrawPlan.test_the_two_ca
- `REC-09` [DONE] (platform, line 204) Roadmap analysis (2026-11-29): every open electrical and PV task has a class (Critical Path, Professional Grade, Production Ready, Nice To H
- `SIM-21` [DONE] (electrical_lv, line 920) SIM-21 (from SIM-05) (2026-11-29, done: pv lists its 8 keys from pv_stage.KEYS; circuits checks each entry against mappings.OVERRIDE_KEYS; e
- `SIM-22` [DONE] (electrical_lv, line 921) SIM-22 (Professional Grade) Bug: epc engines inputs (and --check) crash in text mode with KeyError: 'engines inputs' (no renderer in cli/ren
- `SIM-23` [DONE] (electrical_lv, line 922) SIM-23 (Critical Path) A weather series shorter than a year is reported as annual energy: with the 72-hour synthetic series the run says 393
- `SIM-24` [PARTIAL] (electrical_lv, line 923) SIM-24 (Professional Grade) No wind finding for a ground-mounted structure: a ground layout raised 6 m (front_clearance_m) gives no warning 
- `SIM-25` [MISSING] (electrical_lv, line 924) SIM-25 (Production Ready) Structural verification of an elevated PV structure (a 134 m x 1.5 m strip 6 m above the ground in SIM-PV-01): win
- `SIM-26` [MISSING] (electrical_lv, line 925) SIM-26 (Professional Grade) The harness has no model of a raised strip structure: the elevation exists only as front_clearance_m (the 3D sho
- `SIM-27` [PARTIAL] (electrical_lv, line 926) SIM-27 (Professional Grade) The PV generation does not reach the electrical side: 7 inverters (25.76 kW AC) have no feeders in the board, th
- `SIM-28` [DONE] (electrical_lv, line 927) SIM-28 (Professional Grade) technical_feasibility.feasible is true while a major finding is open (DC string cable not sized) and the economi
- `SIM-29` [MISSING] (electrical_lv, line 928) SIM-29 (Professional Grade) A PV string cable that is not sized leaves the BOQ and the RFQ without any PV cable line and says nothing about 
- `SIM-30` [MISSING] (electrical_lv, line 929) SIM-30 (Professional Grade) Shading: the computed obstacle loss is applied only in roof mode and only when it exceeds the typical 3 % (PV-31
- `SIM-32` [MISSING] (electrical_lv, line 931) SIM-32 (Professional Grade) A non-building run delivers no document files unless engine_inputs.documents.formats is given: the first SIM-PV-
- `SIM-33` [MISSING] (electrical_lv, line 932) SIM-33 (Production Ready) Grounding and lightning of an elevated metallic structure: only the frame bonding section (6 mm2 copper) exists; n
- `SIM-34` [MISSING] (electrical_lv, line 933) SIM-34 (Professional Grade) A missing or relative datasheets.catalog_dir blocks the whole documents stage (11) and with it every PV document
- `SIM-35` [MISSING] (electrical_lv, line 934) SIM-35 (Nice To Have) Observations of SIM-PV-01 without a defect: after draft_ready a change of inputs needs a review correction record befo
- `SIM-36` [DONE] (electrical_lv, line 935) SIM-36 (Professional Grade) Found by SIM-PV-01C and fixed 2026-11-30: epc_structures returned inf as the utilisation of a check with no capa
- `WND-03` [PARTIAL] (platform, line 938) WND-03 (Production Ready) Net pressure coefficients of an open monopitch PV table by tilt and zone, edge and pressure-equalization factors, 
- `WND-04` [PARTIAL] (platform, line 939) WND-04 (Professional Grade) Architecture decision: where the structural calculations live. Proposal (docs/governance/RESEARCH_PV_WIND_STRUCT
- `WND-07` [PARTIAL] (platform, line 942) WND-07 (Production Ready) Foundations and anchors (driven piles, helical piles, micropiles, footings, ballast): pull-out and lateral checks;
- `WND-09` [PARTIAL] (platform, line 944) WND-09 (Production Ready) Dynamic response of long slender PV tables: torsional flutter and galloping at low tilt (about 0 to 30 degrees), v
- `WND-10` [MISSING] (platform, line 945) WND-10 (Professional Grade) Module mechanical rating check: compare the pressure of WND-03 with the module's rated front and rear load (IEC 
- `WND-11` [PARTIAL] (platform, line 946) WND-11 (Production Ready) Lightning exposure of an elevated metallic structure: IEC 62305 risk assessment (parts 1 to 4), whether the array 
- `WND-12` [PARTIAL] (platform, line 947) WND-12 (Production Ready) Grounding of an elevated metallic structure: an electrode per column or a ring, equipotential bonding between colu
- `WND-13` [PARTIAL] (platform, line 948) WND-13 (Professional Grade) Warnings before a full implementation (executable now): separate notes for the lightning exposure and the ground
- `WND-14` [MISSING] (platform, line 949) WND-14 (Professional Grade) Access at height: fall protection for cleaning and maintenance (EN 795 and EN 353 were named, not read); an O&M 
- `WND-15` [MISSING] (platform, line 950) WND-15 (Professional Grade) What is left after the implementation of 2026-11-30: (a) an ADR for the structural split and the two engines; (b
- `FDA-14` [MISSING] (fire_protection, line 965) FDA-14 (Professional Grade) Fire detection documents: the memorandum, the design report, specification, data sheets, BOQ and RFQ of the dete
- `FDA-21` [MISSING] (fire_protection, line 972) FDA-21 (Professional Grade) Documents of a non-electrical discipline: the fire detection documents carry a report of blocks (headings, parag
- `DSC-11` [MISSING] (platform, line 1009) DSC-11 (Critical Path) Intake sets of electrical LV, PV, structures, lightning, earthing, fire detection, HSE and survey; needs the minimum 
- `DRS-01` [DONE] (platform, line 1034) DRS-01 (Professional Grade) (2026-11-30) Local skill discipline-research (the user's skill folder, not in the repository): the repeatable pr
- `DRS-15` [MISSING] (platform, line 1070) DRS-15 (Professional Grade) [skill] Improve the local skill with the methods of the PV validation loop: analysis tools (consistency script, 
- `AUD-03` [MISSING] (electrical_lv, line 1275) AUD-03 (2026-11-30, WAITING_FOR_OWNER: the files exist in epc_pv/data/ (all pending review, extracted from delivered course material) and no
- `AUD-04` [MISSING] (electrical_lv, line 1276) AUD-04 (H9, H10) catalog_dir de datasheets no se fija por defecto y no hay hojas de datos de PV; epc_lighting/data/luminaires.json y harness
- `NAM-01` [PARTIAL] (platform, line 1278) File-name convention (owner, 2026-11-24): harness/docs/NAMING.md, gate check file-names, legacy list harness/tools/ci/file_names_legacy.json
