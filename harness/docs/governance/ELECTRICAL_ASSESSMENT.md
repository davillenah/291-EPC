# Electrical (low voltage) · maturity assessment and gap analysis (2026-11-29)

Basis: `docs/backlog_views/electrical_lv.md` (generated from `BACKLOG.md`), the tree under `src/disciplines/electrical_lv` and `src/engines`, the gate run of 2026-11-29 (55 of 58 checks), `docs/NORM_REGISTER.md`. No external research was used; every statement comes from the repository. "Functional" means the backlog says it was done and a test or reference project covers it; it was not re-run task by task here.

Counts (tasks with an ID in `BACKLOG.md`): DONE 91, PARTIAL 24, MISSING 121, BLOCKED 2 (owner), DEPRECATED 0. Of the 121 MISSING, about 46 are `ARQ` items (architecture-plan reading, `epc_arch`) and 32 are `TRZ` (plan editor); they are labelled electrical by prefix but belong to the plan-input and editor layers.

## 1. Existing
- **Pipeline:** `src/disciplines/electrical_lv` (52 modules: intake, requirements, stages, rules, resume, review state, manifest, run modes edit and production). The backlog speaks of 16 stages, `CLAUDE.md` and some READMEs of 12: the number is inconsistent across documents (finding F-1).
- **Engines (calculation):** `aea90364`, `feeder_sizing`, `voltage_drop`, `short_circuit`, `selectivity`, `grounding`, `load_balance`, `transformer_sizing`, `lighting`, `receptacles`, `hvac`, `calc_common`. Drawing: `sld`, `mld`, `plan`, `dxf`, `symbols`, `titleblock`, `arch`, `drawing`. Quality and documents: `epc_documents`, design basis, descriptive report, `calc_check`. Procurement: BOQ, datasheets, RFQ.
- **Documents issued (E1, E3, E4):** short-circuit, selectivity, cable list, load schedule, raceway memo, motor power, HVAC power, earthing, reactive compensation, generator and UPS, lightning protection, electrical report, material list, Word versions, common cover page.
- **Governance:** reference projects (`synthetic_lv_small`, `reference_dwelling`, `reference_shed`), characterization tests (110 cases), weekly simulation.

## 2. Functional (done and covered)
End-to-end run of an LV project in edit mode from intake to a draft transmittal: loads, circuits, cable and protection sizing, voltage drop, short circuit, selectivity, earthing, SLD and MLD with library symbols (18 `INSERT` in the example SLD), plan drawings, DXF and PDF, documents, calc_check, manifest, resume (RUN-01), submit/approve/issue flow with run modes. Lighting (point by point, emergency), receptacles and the plan editor (TRZ-01..07) are done in their first versions.

## 3. Partial (24)
- Symbols: SYM-01..05, SYM-07 (one catalogue, migration of domains in parts).
- Drawing base and flow: DRW-01, DRW-02 (one drawing engine), DGM-02 (SLD/MLD read the relational model), DGM-10 (functional and control schemes), DGM-03 (six devices without a symbol).
- E2-05 review list, E2-12 vertical routing, E2-13 default insulation without criteria, E3-10 HVAC in the platform, E4-02 electrical specification, E4-05 manufacturer catalogue, E4-13 material list with motors, E5-04 new rules to review.
- TRZ-08/09/10/12/26: editor modes per discipline, sewer slope, symbol library, touch, scanned plans.

## 4. Missing (main blocks; the full list is in the view)
1. **Pipeline integration (PRB-06):** lighting, HVAC and receptacle engines are not stages of the main pipeline; the transformer demand is typed by hand.
2. **Calculation gaps:** parallel cables (PRB-04, needs norm factors), `together` feeders (PRB-05, to confirm), voltage outside 380/400 V and medium voltage (PRB-07, DGM-11).
3. **Flow redesign:** circuit analysis first, then netlist, then calculation (DGM-12), engines as called functions (DGM-16, OPT-02), discipline leaders and coordinators (DGM-15).
4. **Rules wiring:** the 177 AEA rules are consulted only by the norm review; they do not feed stage 2 or `calc_check` (AUD-01); `document_verifier` is not called in stage 12 (AUD-02); the MCP exposes only the pipeline (AUD-05).
5. **Input quality:** the guided block for loads and `engine_inputs` (SIM-05), plan drawing readability (SIM-13), room codes and board placement (SIM-03/04), reading of PNG, PDF and photos (ARQ-01..46, TRZ-26..31).
6. **Lighting and receptacle extensions (ILU, TOM):** non-rectangular rooms, UGR, manufacturer curves, special-use circuits.
7. **Owner tasks (BLOCKED or owner items):** NORM-01 (verify norm values), E5-01..05 (approve levels, real luminaires, real plans, standards, catalogues), ILU-01/02, TOM-01, DGM-04/05/06, SYM-OD.

## 5. Findings of this review
- **F-1** Stage count is inconsistent (16 vs 12) across `BACKLOG.md`, `CLAUDE.md` and READMEs.
- **F-2** `ARQ` and `TRZ` prefixes are mapped to electrical in `backlog_disciplines.json`; consider an `architecture_input` view if the owner wants electrical alone to be smaller and cleaner.
- **F-3** Several tasks sit under epics that do not describe them (PV tasks under "Arquitectura (ARQ)"; E2-10 says "not electrical").
- **F-4** No task is marked DEPRECATED anywhere; superseded tasks are probably still open.
- **F-5** 302 hand-made norm records and 200 indexed rules, all `pending review`, 202 without clause. This is the main limit for production.

## 6. Electrical MVP (proposal, to be confirmed by the owner)
Definition: a person gives a small or medium LV building (house, office floor, shed) and gets a coherent, drawn and documented draft package in edit mode, with no hand-typed numbers, where every value has a norm record `pending review`.
Required, in order:
1. PRB-06 lighting, receptacles and HVAC as pipeline stages; transformer demand from the board (stage 5).
2. DGM-16 / OPT-02 engines as called functions (a contract for parallel and repeatable runs) and DRW-02.
3. SIM-05 guided form for loads and `engine_inputs`; SIM-13 readable plans; E2-04 DXF generated on issue.
4. AUD-02 document verifier in stage 12 and AUD-05 MCP access for the blocks that no form asks for.
5. PRB-05 confirm or fix `together`; PRB-04 can be explicit "not supported" with a clear message for the MVP.
6. DGM-12 flow (analysis, netlist, calculation) for new projects.
Not needed for the MVP: MV (PRB-07), full architecture reading from photos, extra editor modes, UGR, manufacturer curves.

## 7. Electrical production ready (proposal)
MVP plus:
1. **Norm values verified by a person (NORM-01, E5-01, ILU-01/02, TOM-01)** and golden files re-recorded once (87 cases of `aea90364` and `drawing`). Without this, no deliverable may be called approved for construction (D21).
2. AUD-01: the AEA rules feed stage 2 and `calc_check`, unified with `criteria.json`.
3. Standards still missing as data (E5-05, DGM-06), real luminaires and receptacles (E5-02, ILU-03, TOM-02), manufacturer catalogues (E4-08), real plans (E5-03) to tune the readers.
4. PRB-04 parallel cables with verified factors; PRB-07 for MV if the market needs it.
5. Speed and limits (Block 4: PDF text layout, DXF re-reads), memory limits, security of untrusted inputs.
6. Gate fully green in CI, including the PV checks (the environment lacks `timezonefinder`), reference projects and weekly simulation green.
7. Signed workflow by the engineer of record, with the audit log and the transmittal flow tested on a real, anonymized project.

## 8. Gap analysis: current state vs target

| Area | Current | Target (production) | Gap | Needs |
|---|---|---|---|---|
| Calculation core | Works, values typical or pending | Verified values, parallel cables | Norm verification, PRB-04 | Owner |
| Pipeline | 12 or 16 stages, engines outside | One flow with all engines | PRB-06, DGM-12 | Agent |
| Drawings | SLD, MLD, plans, DXF/PDF work | One engine, parallel, library symbols | DRW-02, SYM-02..05 | Agent |
| Documents | Many generated | Verified, signed, Word and PDF | AUD-02, E4-02 | Agent |
| Inputs | Forms, DXF plans | Any file read by the model (INP-01), guided loads | INP-01, SIM-05, ARQ | Agent, owner data |
| Norm data | 302 records pending | Verified | NORM-01 | Owner |
| Quality | Gate 55/58, goldens frozen | Gate green, goldens re-recorded | Environment fix, re-record | Owner OK |
| MV and other voltages | Blocked at stage 4 | Supported | PRB-07 | Agent after norms |

Research-derived items: none were added in this review.
