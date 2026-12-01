# Backlog report: renewables (P1)

Generated from `docs/BACKLOG.md` by `tools/build/backlog_views.py`. Do not edit; edit BACKLOG.md.
Grouped as Epic (`##` section) > Feature (ID prefix) > Task. Line numbers point into BACKLOG.md.

Status: DONE 5, PARTIAL 22, MISSING 29, BLOCKED 0, DEPRECATED 0

## DONE (5)

### Epic: En espera / más adelante

**Feature PVX**
- `PVX-01` (line 1140) Fixes from the PV stress test (pvmax, 2026-11-20). inverter: auto raised for the MPPT input current now says the installed count and the real DC/AC (inverters_raised, en/es; before, inverter_auto said
- `PVX-04` (line 1143) Roof plants: 3D, equipment detail sheet and plant single-line. Done 2026-11-21: 3D model (pv_roof_model3d), equipment detail sheet and plant single-line (pv_roof._sld, inverters without positions, lib
- `PVX-07` (line 1146) FreeCAD export from the harness model. Done 2026-11-20: stage 10 writes <name>_pv_model_3d_freecad.FCMacro (epc_drawing.pv_freecad) in 05_3D: every distinct table and inverter is one part, every insta
- `PVX-08` (line 1147) The time zone needs timezonefinder. Done 2026-11-20: the form says pv_timezone (en/es) naming the missing package, or that the point has no zone, and asks for utc_offset_h.

**Feature PV**
- `PV-15` (line 1155) DC and AC cables and their voltage drops (done 2026-11-30 for the DC string cable, under the autonomous continuation policy: the approach was chosen and documented, not asked). engine_inputs.pv.dc_cab

## PARTIAL (22)

### Epic: Discovery-centric platform program (DEC, DSC, FCT, RGS, PLT, TRC, PRJ, INT, MGR)

**Feature PVW**
- `PVW-01` (line 1015) PVW-01 (Professional Grade) (2026-11-30, drafted) PV engineering workflow from client request to as-built: 39 stage cards with the eleven fields, 36 gates, the Discovery interaction (creates, requests

### Epic: En espera / más adelante

**Feature PV**
- `PV-12` (line 1137) Conectar epc_pv a los datos de equipos (2026-11-20). Hecho: epc_pv.equipment (inversores derivados de las 10 fichas, estructuras, formatos y tecnologías de módulos, accesorios, referencias de factibil
- `PV-13` (line 1138) Detalle 2D y 3D del equipamiento PV desde los JSON (2026-11-20). Hecho: módulo (marco, caja de conexiones, celdas), inversor (envolvente, bornes, display, interruptor) y postes con el perfil del regis
- `PV-10` (line 1139) PV-10 (2026-11-30: split into one task each, PV-14 to PV-28, below PVX-13; this entry keeps the history) Proyecto PV completo (análisis de brechas 2026-11-19, /mnt/project-files/pv/INFORME_brechas_PV.
- `PV-14` (line 1153) Shading by obstacles (child of PV-10, split 2026-11-30). Done 2026-11-30 under the autonomous continuation policy (Research-Derived, Pending Verification, docs/governance/RESEARCH_PV_SHADING.md): epc_
- `PV-31` (line 1154) Wire the obstacle shading into the yield (from PV-14, 2026-11-30). Done 2026-11-30 (Research-Derived, Pending Verification): an array may carry shading_loss_pct (validated 0 to 100); the engine keeps 
- `PV-16` (line 1157) DC protections and the contribution of the generator to the short circuit (child of PV-10 and PVX-13 a). Done 2026-11-30 for the string fuse, under the autonomous continuation policy (research, choose
- `PV-17` (line 1159) PV earthing (child of PV-10). Done (research-derived, pending verification, docs/governance/RESEARCH_PV_EARTHING.md): epc_pv.bonding_conductor (minimum frame bonding section by material, with and with
- `PV-20` (line 1162) PV documents (child of PV-10). Done 2026-11-30: the PV study report (pv_yield_study) carries the DC string cables, the string fuses and the frame bonding when stage 3 computed them, each labelled Rese
- `PV-32` (line 1163) What is left of the PV documents (from PV-20, 2026-11-30). Done 2026-11-30: the PV calculation memorandum is its own document (pv_memorandum, type CAL, pv_calculation_memo; catalogue, naming, stage 11
- `PV-21` (line 1164) Inverter efficiency curve in the yield (child of PV-10 and AUD-03). Done (research-derived, pending verification, docs/governance/RESEARCH_PV_INVERTER_EFFICIENCY.md): optional efficiency_curve in the 
- `PV-22` (line 1165) Economic feasibility (child of PV-10 and PVX-09). Done 2026-11-30 (Research-Derived, Pending Verification): epc_pv.lifetime_economics gives the net present value, internal rate of return, levelised co
- `PV-23` (line 1166) O&M plan (child of PV-10). Done 2026-11-30 (Research-Derived, Pending Verification, docs/governance/RESEARCH_PV_OM.md): epc_pv.om_plan lists 9 preventive tasks with their interval, basis and conflict 
- `PV-27` (line 1170) Roof planes that are not rectangles or not aligned with the axes (child of PV-10). Done 2026-11-30: a plane may carry an outline (points in its own coordinates); modules are placed only where they and
- `PV-34` (line 1172) What is left of the non-rectangular roof planes (from PV-27, 2026-11-30). Done 2026-11-30: the roof layout, stringing and cabling plans draw a plane with its own outline (a rectangular plane is drawn 

**Feature PVX**
- `PVX-02` (line 1141) Stage 10 memory and size on big plants. Done: the 3D in blocks, sectors and a master (see PVX-01), and a clear bilingual error when the system kills a run (cli_killed, 2026-11-20). Left: the 2D sheets
- `PVX-03` (line 1142) Mixed plants (roof and ground in one project). Done 2026-11-30: a section with roof and a ground layout is a mixed plant: the arrays of document stay (they are the ground arrays, placed by the layout)
- `PVX-06` (line 1145) The board, the memorandum and the terminal list do not grow with the plant. A 49 MWp plant with 512 inverters still produces one 3-terminal auxiliary circuit (E-AUX-01). Done 2026-11-21: the PV yield 
- `PVX-09` (line 1148) The harness compares alternatives and builds the best one (owner request, 2026-11-20). Done 2026-11-21: a ground plant filled to its site already tried every module, both orientations and the tilts; n
- `PVX-10` (line 1149) Part library from the equipment records (owner request, 2026-11-20). Done 2026-11-21: epc_drawing.part_library draws any record with a geometry (50 parts of 85 records today) as DXF blocks and a FreeC
- `PVX-12` (line 1151) Electrical symbols as SVG, parts as JSON (owner decision, 2026-11-21). 3D parts stay in JSON records (ADR-0012). The IEC 60617 symbol library already has SVG sources converted to DXF blocks (epc_symbo
- `PVX-13` (line 1152) Leftovers of the PV work, recorded when the thread closed (2026-11-21). (a) (split 2026-11-30: PV-15 cables, PV-16 protections, PV-18 generation as a load line) DC string cables and DC protections (st

## MISSING (29)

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

### Epic: En espera / más adelante

**Feature PVX**
- `PVX-05` (line 1144) Inverters in the gap between rows (layout_pad_tight). Every plant with 0.5 m clearance and 2.3 m tables warns that the pad does not fit the gap, and the 3D draws the inverters there anyway. Decide whe
- `PVX-11` (line 1150) Minimal web viewer of the part library (owner request, 2026-11-21). A single local page (in harness/tools/landing/) where the author picks a part, sees it rendered in 3D (orbit, zoom, colours by data 

**Feature PV**
- `PV-29` (line 1156) What is left of the PV cables (from PV-15, 2026-11-30): the AC cables of the plant beyond the feeder per inverter, the length of a string cable computed from the layout instead of given, other makers 
- `PV-30` (line 1158) What is left of the PV protections (from PV-16, 2026-11-30): the DC isolator, the DC surge protection, the residual current device and the rapid shutdown (values not confirmed in any source: IEC 60947
- `PV-18` (line 1160) Generation as a line of the load list and the grid connection (child of PV-10, PVX-06 and PVX-13 a). The plant as a generating source in the load list and the protections of the connection point. Desi
- `PV-19` (line 1161) Self-consumption (child of PV-10). The share of the yield used on site against the load profile; needs a load profile from the client.
- `PV-24` (line 1167) Commissioning IEC 62446-1 (child of PV-10). Commissioning tests and records. WAITING_FOR_STANDARD (IEC 62446-1 read only through secondary sources, DGM-06).
- `PV-25` (line 1168) PV-25 DEFERRED (owner, 2026-11-30: no work on it or on prerequisites whose only purpose is MV integration until the owner decides) · Medium-voltage connection (child of PV-10). Connection of large pla
- `PV-26` (line 1169) Wind suction and ballast of the roof structures (child of PV-10). No wind value exists in the norm register; every roof result says roof_wind_pending. WAITING_FOR_STANDARD (wind loads, owner supplies)
- `PV-33` (line 1171) What is left of the O&M plan (from PV-23, 2026-11-30). String and combiner checks, spare parts, safety procedures (lockout and tagout, live-when-lit DC), alarm response times, KPI targets and any Arge
- `PV-28` (line 1173) Upload of the roof DXF from the landing (child of PV-10). Checked 2026-11-30, WAITING_FOR_OWNER (interface decision): the landing already saves attached files under inputs/docs/ (server.save_docs) and

## Roadmap classes of the open tasks

Judgement of the 2026-11-29 roadmap analysis (`tools/build/roadmap_classes.json`); status stays in BACKLOG.md. WAITING_FOR_OWNER, WAITING_FOR_STANDARD and WAITING_FOR_DATA mark a task that cannot advance without the owner, a standard or data.

### Critical Path (Electrical MVP, or PV MVP) (17)

- `PVW-02` [MISSING] WAITING_FOR_OWNER Load the PV workflow into the Discovery assets: 41 proposed fact keys, new studies, calculations and deliverables, rules per stage, PV intake sets.
- `PVW-04` [MISSING] WAITING_FOR_OWNER Readiness with four levels (prepare, preliminary, detailed, IFC) in the intake-set schema; an owner decision before DSC-10.
- `PVW-05` [MISSING] Finding F1 of the PV workflow: the engagement role (owner's engineer, contractor's engineer, independent revie
- `PVW-06` [MISSING] Finding F2: compound projects (two assets sharing a board or a route). The Discovery result gets sub-projects,
- `PVW-07` [MISSING] Findings F3 and F12: evidence is weighed by clause kind (scope, interface, test, as-built, annex, named drawin
- `PVW-11` [MISSING] Findings F9 and F14: documents named in a file tree but not delivered, and lists or annexes that a clause prom
- `PVW-15` [MISSING] Readiness roadmap as a Discovery output: blockers by type (fact, document, decision, study, gate), provider, s
- `PVW-16` [MISSING] WAITING_FOR_OWNER Bridge decisions: an assumption package accepted as a unit at a gate converts blockers into recorded assumptio
- `PV-12` [PARTIAL] WAITING_FOR_DATA Equipment data connected; ambiguous inverters (Symo, SG110CX, SH10RT, SolarEdge, Enphase, Victron) wait for a person; structure choice by site.
- `PV-10` [PARTIAL] Umbrella of PV-14 to PV-28 (split 2026-11-30); its state follows the children.
- `PVX-06` [PARTIAL] Board grows with the plant (done); left: DC cables and protections, generation as a load-list line.
- `PVX-12` [PARTIAL] Single line: string combiner and AC protections; needs the protections the harness does not size yet.
- `PVX-13` [PARTIAL] Leftovers list; items (a) to (f) are split into PV-15, PV-16, PV-18 and the PVX tasks they name.
- `PV-16` [PARTIAL] String fuse done (research-derived). The isolator, SPD, RCD and rapid shutdown are PV-30.
- `PV-17` [PARTIAL] WAITING_FOR_STANDARD PV earthing: AEA 90364-7-712 and IEC 62548 read only through secondary sources.
- `PV-18` [MISSING] WAITING_FOR_OWNER Generation as a line of the load list: a design decision on the load schedule and the board.
- `PV-20` [PARTIAL] PV documents; the DC side follows PV-15 and PV-16.

### Professional Grade (27)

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
- WAITING_FOR_OWNER (8): `PVW-01`, `PVW-02`, `PVW-04`, `PVW-09`, `PVW-16`, `PVW-17`, `PV-18`, `PV-28`
- WAITING_FOR_STANDARD (4): `PV-30`, `PV-17`, `PV-24`, `PV-26`

## Mentioned by tasks of other disciplines (52)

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
- `AUD-03` [MISSING] (electrical_lv, line 1178) AUD-03 (2026-11-30, WAITING_FOR_OWNER: the files exist in epc_pv/data/ (all pending review, extracted from delivered course material) and no
- `AUD-04` [MISSING] (electrical_lv, line 1179) AUD-04 (H9, H10) catalog_dir de datasheets no se fija por defecto y no hay hojas de datos de PV; epc_lighting/data/luminaires.json y harness
- `NAM-01` [PARTIAL] (platform, line 1181) File-name convention (owner, 2026-11-24): harness/docs/NAMING.md, gate check file-names, legacy list harness/tools/ci/file_names_legacy.json
