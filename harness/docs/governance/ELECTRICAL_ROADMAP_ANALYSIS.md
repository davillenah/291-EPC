# Electrical roadmap analysis (2026-11-29)

Inputs: `docs/backlog_views/electrical_lv.md` (its last section, "Roadmap classes of the open tasks", lists every open task with its class and note; data in `tools/build/roadmap_classes.json`, covered by a test so that no open task is left unclassified), the code of `src/disciplines/electrical_lv` and `src/engines`, and the gate. The classification is a judgement; the status of each task stays in `BACKLOG.md`. Nothing here was researched outside the repository.

## 0. Corrections to the earlier assessment (code checked on 2026-11-29)
- **The pipeline has 12 stages** (`STAGE_TABLE`), not 16. The 16 in `BACKLOG.md` is stale (finding F-1 closed).
- **PRB-06 is mostly stale.** Lighting, HVAC, receptacles, motors, reactive, lightning, backup and coordination are already slices of stages 3 and 6 (`stages/README.md`), and the transformer of stage 4 can take its demand from the board (`transformer.demand = "board"`). What remains is that these slices run only when their `engine_inputs` section is present (no form asks for them: AUD-05, SIM-05). My earlier advice to start with PRB-06 was wrong; the real first step is to verify and close or cut it.
- `document_verifier` is not called by any stage, so AUD-02 is valid.
- ARQ-42 to ARQ-46 say "done 2026-11-15" in their text but are still open; they need to be closed or split.
- `timezonefinder` 9.2.0 is now installed in `.venv` (it was in `requirements.txt` but missing from the environment; nothing in the repository changed). The 31 tests of `test_landing.py` pass.

## 1. Open electrical work by class (numbers from the generated view)
Open = PARTIAL, MISSING or BLOCKED: 147 tasks.

| Class | Tasks | What it means |
|---|---|---|
| Critical Path (Electrical MVP) | 14 | Needed so a person gets a coherent, drawn and documented draft package, run unattended, without hand-typed numbers |
| Professional Grade | 48 | Needed for a professional workflow: parallel and repeatable runs, one drawing and one symbol engine, coordination, complete lighting and receptacles |
| Production Ready | 21 | Needed for production: verified norm values, golden re-recorded, real catalogues, owner decisions |
| Nice To Have | 64 | Can wait: raster-plan accuracy, editor ergonomics, extras, performance |

Reading the Nice To Have group: 51 of its tasks are `ARQ` and `TRZ` items about reading raster or scanned plans. The owner rule "any file in, read by the model" (INP-01) suggests many of them may be superseded; the owner should decide if they are deprecated (flag `needs owner` on ARQ-01..10, 29..33 and TRZ-26..31).

## 2. Dependency analysis

Chains (letters match the `chain` field in the data):

- **A. Engine contract chain:** DGM-16 (engines as called functions, ADR-0038) and OPT-02 → DRW-01/DRW-02 (one drawing engine, ADR-0042) and ARQ-37 → SYM-02 to SYM-07 (one symbol engine; each phase needs the golden review) → DGM-02 (SLD/MLD read the relational model) → DGM-12 (analysis, netlist, calculation) → DGM-10 (control schemes, needs ADR-0041 accepted and symbols by a person) and DGM-15 (leaders and coordinators) and ESP-02 (IFC). Largest unlocker of professional work: 18 tasks in the data.
- **B. Norm verification chain:** NORM-01 (owner reviews 302 records and 200 rules) → re-record the golden once (87 cases) → E2-13 (insulation default), AUD-01 (rules feed stage 2), E5-01/ILU-01/ILU-02/TOM-01/E5-04, DGM-04/05/06, PRB-04 full and PRB-07 → production. 16 tasks in the data. It is the single blocker of "Production Ready"; it does not block the MVP (edit mode exists, ADR-0035).
- **C. Unattended run chain:** PRB-05 → SIM-05 (guided loads) → AUD-05 (MCP and form for the engine blocks) → SIM-13, SIM-16, E2-12. Together they make an agent able to run the whole pipeline without manual steps: the true MVP gate.
- **D. Documents chain:** PLG-01 (owner picks one specification structure) → E4-02 → E4-13 (material list) → AUD-02 (verifier at close). E2-04 and E4-05 follow.
- **E. Catalogue and data chain:** AUD-04 (one luminaire source) → ILU-03, TOM-02, E4-08, E5-02 (owner delivers data) → lighting and receptacle completeness (ILU-05, 06, 08, 11, 12; TOM-03 to 06).
- **F. Coordination and editor chain:** TRZ-14, 15, 21, 23, 32 and ARQ-39 to 41 depend on chain A for drawing; they deliver coordination between disciplines.
- **G. Raster input chain:** E5-03 (real plans) → ARQ and TRZ-26..31; superseded or reduced if INP-01 is the route.

True critical path to the MVP: **PRB-05 → AUD-02 → SIM-05 → AUD-05 → SIM-13/SIM-16 → E4-13 → E4-02 (after the owner decides PLG-01)**. It touches no norm value and no golden, and chain A is not on it (it is on the professional path). Tasks that unlock the most: DGM-16 (chain A), NORM-01 (chain B), AUD-05 and SIM-05 (chain C).

Risks on the path: E4-02 waits for an owner decision (PLG-01); any change that alters a drawing byte (SYM, DRW) needs the golden review, which is the owner's; PRB-04 and PRB-07 need verified factors.

## 3. Recommended execution order (maximum value per step)

**Step 0 · Hygiene (agent, no code risk)**
- Verify and close or cut PRB-06; confirm PRB-05 with a test; close ARQ-42..46 if confirmed; correct the stage count in `BACKLOG.md`.
- Split compound tasks that hide status (for example PRB-06, PV-10, PVX-13).

**Step 1 · MVP: unattended run (agent)**
- PRB-05, PRB-04 (explicit "not supported" result), AUD-02, SIM-05, AUD-05.

**Step 2 · MVP: package quality (agent, one owner decision)**
- SIM-13, SIM-16, E2-12, E4-13; E4-02 once PLG-01 is decided.
- Result: Electrical MVP.

**Step 3 · Professional foundation (agent; golden review by the owner at SYM steps)**
- DGM-16 and OPT-02, then DRW-02/DRW-01, then SYM-02 to SYM-07, then DGM-02 and DGM-12.
- Result: parallel and repeatable engines, one drawing and symbol engine (the gate already guards the parts).

**Step 4 · Professional features (agent)**
- ILU-05, 06, 08, 11, 12; TOM-03 to 06; E3-10; E4-05; DGM-10 once ADR-0041 is accepted; TRZ-14, 15, 21, 23; ARQ-39 to 41.

**Step 5 · Production (owner first)**
- NORM-01 and the owner items (E5-01..05, ILU-01..04, TOM-01/02, DGM-04/05/06, SYM-OD, E2-11); then the golden re-record, E2-13, AUD-01, PRB-04 full, PRB-07.

**Parallel owner track from day 1:** NORM-01, PLG-01, ADR-0041 and ADR-0042 acceptance, decision on ARQ/TRZ raster items vs INP-01, delivery of standards and catalogues. Work in the owner track does not block agent steps 0 to 4.

Proposed first implementation, once you lift the hold: **Step 0 then Step 1 in the order PRB-05, AUD-02, SIM-05, AUD-05**, each as its own small change with tests.

## 4. Gap analysis: current state vs target

| Dimension | Current | MVP | Professional | Production |
|---|---|---|---|---|
| Run | 12-stage pipeline, forms needed by hand for several engine blocks | Agent runs it unattended | Parallel, repeatable engines | Signed workflow on a real project |
| Calculation | Works; values typical or pending | Parallel cables flagged clearly | Reads the AEA rules | Verified values, parallel cables, MV |
| Drawings | SLD, MLD, plans work | Readable plans | One engine, library symbols, control schemes | Golden re-recorded |
| Documents | Many generated | Verified at close, material list, spec | Word and PDF, coordination | Reviewed and signed |
| Input | DXF plans, forms | Guided loads | Any file read by the model | Real plans tested |
| Norm data | 302 records pending | Pending, marked | Marked and reviewed in parts | Approved by a person |
| Quality | Gate 55 of 58 before the install; goldens frozen | Gate green | Characterization of every engine | CI green, simulation weekly |

Research-derived items: none were added in this analysis.

## 5. MVP status re-evaluation (2026-11-29, after SIM-13 and SIM-05)

Critical path of the Electrical MVP (the electrical tasks of class Critical Path, without the PV ones):

| Task | State | What is left |
|---|---|---|
| PRB-05 | Done | Not an engine error; pinned by tests |
| AUD-02 | Done (re-scoped) | Economic check in stage 12; AUD-06 for the Markdown-folder checks |
| AUD-05 | Done | Guide and MCP tool for the `engine_inputs` sections |
| SIM-05 | Partial | Field questions for 8 of 32 sections; the other 24 need the stage read one by one; no typed screen |
| SIM-16 | Partial | Accepted by `building`; asked as a field when SIM-05 covers `building` |
| SIM-13 | Measured, no fix | Not reproduced for a 14 m house; scale gap 1:25 to 1:50 explains small plans of 17 to 26 m; options P1 to P5 wait for an owner decision on format or scales |
| PRB-04 | Open | For the MVP only the clear "not supported" result; not done yet |
| PRB-06 | Partial (mostly done) | Remaining work is SIM-05 and AUD-05 |
| E2-12 | Open | The editor proposing the vertical run (web editor) |
| E4-02 | Open, unblocked | Proposal A is the working baseline; what is left is the agent writing the text blocks of sections 3, 5, 7, 10 and 11 |
| E4-13 | Waiting For Owner Data | Manufacturer catalogues and reference prices; no invention |

Reading: the unattended run is now possible and describable (guide, saved inputs, roster), the quality checks of stage 12 run, and the two "unknown" items (PRB-05 and SIM-13) are measured. What still separates the project from the MVP as defined (section 2 of the assessment): the 24 sections without field questions (SIM-05), PRB-04's explicit "not supported" message, E4-02 text, and an owner decision on the sheet format or scales (SIM-13), which does not block the MVP because `drawings.sheet_format` and `paper_scale` already exist. Not started and not needed for the MVP: DGM-16, OPT-02 (Professional Grade).

### 5b. After SIM-05, PRB-04 and E4-02 (2026-11-29)

| Task | State | Evidence and what is left |
|---|---|---|
| PRB-05, AUD-02, AUD-05 | Done | See section 5 |
| PRB-06 | Done | Closed: the engines were already slices; the guide and the MCP tool now ask for their sections |
| SIM-05 | Done for the MVP | 18 sections list fields from the stage code (a test guards the names); `receptacles` and `hvac` give the structure of the engine schema; the rest say why they list none (`fields_status`); 4 sections not traced yet (SIM-21) |
| SIM-16 | Done | The guide names the room data of `building` |
| SIM-13 | Done | P3 accepted, P4 implemented (informational note under 40 %), P1 and P2 deferred (SIM-20) |
| PRB-04 | MVP part done | A major finding says parallel conductors are not calculated and the 300 mm2 shown is not valid; the calculation is Production Ready (needs the owner's parallel factors) |
| E4-02 | Structure done | Proposal A is the baseline in code and documents; the Document Writer drafting the text blocks is agent work; the Spanish text is SPC-01 |
| E2-12 | Open | The editor proposing the vertical run; the pipeline already routes it |
| E4-13 | Waiting For Owner Data | Manufacturer catalogues and reference prices |

Found on the way (and fixed): findings with `i18n` or `message` were refused by the project state schema (REC-15), which affected the receptacles slice, the economic note of AUD-02 and the first version of the sheet-use note.

**MVP reading.** Against the MVP definition of section 6, everything an agent can do without owner data is done except three open points: E2-12 (the editor), the agent text of the specification and its Spanish version (E4-02, SPC-01), and the 4 untraced sections (SIM-21). The first needs the web editor, the second is agent work plus a translation, the third needs reading each stage. None changes a norm value. The Professional Grade tasks (DGM-16, OPT-02, DGM-12) were not started, as instructed.
