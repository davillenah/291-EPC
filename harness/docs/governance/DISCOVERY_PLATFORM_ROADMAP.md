# Transformation roadmap: from the current Harness to the Discovery-centric, fact-centric, multi-discipline EPC platform

**Status:** PROPOSAL for the owner (2026-11-30). An implementation program, not a validation exercise. Nothing is in `docs/BACKLOG.md`, no ADR is written, no code is changed. Items carry roadmap labels `R-NN`; once the owner accepts a phase they become BACKLOG items with stable IDs (ADR-0012, ADR-0043: no parallel tracker).
**Baseline:** the owner's decisions of 2026-11-30 (Discovery, Facts, Registers, 12 folders, Studies versus Calculations, transmittals as references, interface governance, reproducibility) and the validation exercises that produced them. PV implementation, DSC items and the fire and PV completion work stay paused until the owner starts a phase.
**Estimates** (effort S, M, L, XL: up to one week, one to three, three to eight, more than eight weeks of focused work) are judgement without data; they exist to order the work.

## 1. Starting point: what the Harness is today

| Area | Today (read from the repository) |
|---|---|
| Project folder | `projects/<code>/` with `inputs/` (immutable, hashed), `deliverables/TR-NNN/` (the files issued in that transmittal), and hidden `.epc/` (profile, manifests, `master_project_state.json`, `ssot/`, `runs/`, `reviews/`, `audit/`). Class `ProjectStore` in `src/disciplines/electrical_lv/store.py` is the only writer; agents cannot write `ssot/`, `deliverables/` or `inputs/` |
| Transmittals | One manifest per transmittal (`.epc/manifests/TR-NNN.manifest.json`), keys include `revision`, `files` with hashes, `findings`, `review_status`, `signed`, `supersedes`, `superseded_by`. The files are **copied into** `deliverables/TR-NNN/` (`copy_deliverable`): the transmittal owns them |
| Workflow | states `init, intake_done, running, draft_ready, in_review, corrected, approved, issued`; guarded `approve` and `issue` (engineer of record); `epc submit`, `approve`, `issue`; audit trail and event log |
| Multi-discipline | the platform serves **one** discipline: the store, `run`, review and the CLI import `disciplines.electrical_lv` in 18 places (FDA-20, open). Other disciplines are empty or self-contained (`fire_protection` has its own pipeline, no platform store) |
| Naming | `naming.py` knows discipline `E` only (`LV`, `MV`), 14 types, codes `<project>-E-LV-<TYPE>-<NNN>_<description>`; no revision in the name |
| Inputs and facts | inputs are JSON per engine (`intake_answers`, 32 sections with `needed_when`), D24 (missing critical supply data is an error, never a default), skill `structure-customer-input` and `requirements.schema.json`; findings in the project-state shape. **No fact store, no registers** (the engines `risk`, `cost`, `pmo`, `field`, `commissioning`, `contracts`, `hse` are README-only) |
| Discovery | `docs/ENGINEERING_DISCOVERY_PROPOSAL.md` (stages D0 to D5, DSC-01 to DSC-08 proposed, none in the BACKLOG); two real scenarios and three fictional views exercised by hand in `tmp/` and `.local/` |
| Engines | pure called functions (ADR-0038, ADR-0042), 41 engines including PV, structures, lightning, fire detection; norm registers with `pending review`; goldens frozen |
| Process | ADRs to 0044; BACKLOG with classes CP, PG, PR, NH; gate of about 60 checks; modes `edit` and `production`; release flow |

Preservation rule for the whole program: **every existing capability keeps working with its current outputs.** Goldens are never changed; new behaviour is added beside the old and switched on by a version flag; the old path is removed only after an owner decision.

## 2. Capability cards

Fields: Description, Current state, Gap, Depends on, Migration impact, Compatibility risk, Effort, Phase, Acceptance. Classification: **IMP** already implemented, **PART** partially implemented, **DEF** architecturally defined (in the exercises), **ADR** requires ADR, **INF** requires new infrastructure, **MIG** requires migration, **DEFR** deferred.

### R-01 · Architecture decisions and ADR set
- **Description:** the written decisions that make the candidate architecture official: Discovery as a first-class component; fact-centric model and fact ownership; register model; project layout v2 and transmittal references; interfaces; reproducibility; the multi-discipline platform (FDA-20).
- **Current state:** exercises and proposals exist (`ENGINEERING_DISCOVERY_PROPOSAL.md`, this roadmap). No ADR.
- **Gap:** seven ADRs (proposed numbers 0045 to 0051) and the open owner decisions below.
- **Depends on:** the owner's answers to the open questions (section 6).
- **Migration impact:** none. **Compatibility risk:** none (documents). **Effort:** M. **Phase:** 0.
- **Acceptance:** each ADR accepted by the owner; the decision register of the BACKLOG updated; no ADR contradicts ADR-0012, 0038, 0042, 0043.
- **Class:** DEF, ADR.

### R-02 · Engineering Discovery engine (catalogues, rules, reasoning function, scenario library)
- **Description:** a pure called function: facts in, classification and discipline scope, readiness, missing facts, studies, dependencies, gates, assumptions, risks and deliverables out; rules, study catalogue, deliverable catalogue as data with source and review status.
- **Current state:** none. Seeds: D24, `needed_when` (32 sections), the PV and fire-detection procedures, the research files.
- **Gap:** the data model (schemas), the rule base, the catalogues, the function, the oracle (scenario library: the charger feed, the existing structure, the EPC project).
- **Depends on:** R-01 (ADR), R-04 (fact schema).
- **Migration impact:** none (new component; reads only). **Compatibility risk:** low (isolated engine, no existing flow touched).
- **Effort:** L. **Phase:** 1.
- **Acceptance:** the function reproduces the expected classification, discipline scope, blocking facts and chains of all scenarios of the library; fails loudly, never defaults, on a missing rule or threshold; same input gives the same bytes; engine gate checks pass (complexity, coverage, parallel safety).
- **Class:** DEF, ADR, INF.

### R-03 · Engineering Discovery Report and companion documents
- **Description:** the formal deliverable: classification, assets, objectives, activated and excluded disciplines with reasons, facts (known, missing, blocking, refinable), studies and dependencies, gates, assumptions, risks, requests, expected deliverables, readiness; plus Information Request List, Study Plan, Deliverables Plan; bilingual; issued as `.docx` and `.pdf`.
- **Current state:** none; a manual rehearsal exists in `tmp/`. Document generators exist for other documents (memo, specification, fire detection report blocks).
- **Gap:** document types in the catalogue; the report generator on the existing document infrastructure; bilingual text (en, es).
- **Depends on:** R-02, R-04, R-12 (document classes).
- **Migration impact:** document catalogue gains types. **Compatibility risk:** low. **Effort:** M. **Phase:** 1 (standalone), 4 (inside the project).
- **Acceptance:** the report of each library scenario renders in English and Spanish without a hand edit; every line cites a rule and a fact id; report is a snapshot that carries the register version.
- **Class:** DEF, PART (infrastructure exists).

### R-04 · Fact Register
- **Description:** the authoritative, user-facing register of facts: stable id, versions, key, value, unit, precision, status (`unknown`, `given`, `observed`, `measured`, `derived`, `assumed`, `decided`, `not_applicable`), review, supplier, source, links, derived columns; datasets referenced from `01_inputs`.
- **Current state:** none. Inputs are per-engine JSON documents; no status or source per datum.
- **Gap:** schema, lifecycle rules, validation, protected columns, spreadsheet surface, reading by the platform, audit of edits, the fact catalogue (keys per discipline).
- **Depends on:** R-01, R-06 (register infrastructure), R-05.
- **Migration impact:** the immutable hashed inputs of the current flow are produced from confirmed facts at the design-basis gate (ADR-0012); for legacy projects the inputs remain the source. **Compatibility risk:** medium: two sources of input data during the transition.
- **Effort:** L. **Phase:** 2.
- **Acceptance:** a fact changes only through a new version; the register survives a read, an edit by a person and a write by the platform without losing protected columns; every status transition follows the lifecycle; the register of a scenario round-trips (spreadsheet to data to spreadsheet) byte-stable for unchanged rows.
- **Class:** DEF, ADR, INF, MIG.

### R-05 · Fact ownership
- **Description:** one owner discipline per key; producer, consumers, supplier (including external suppliers with an internal custodian); shared concepts split into separate keys with a mapping fact.
- **Current state:** none (inputs have no owner).
- **Gap:** ownership table in the fact catalogue; checks that every key has one owner and every external source a custodian.
- **Depends on:** R-04, R-01. **Migration impact:** none. **Compatibility risk:** low. **Effort:** S. **Phase:** 2.
- **Acceptance:** the catalogue check fails when a key has zero or two owners, or an external source has no custodian.
- **Class:** DEF, ADR.

### R-06 · Register model (infrastructure and the eight other registers)
- **Description:** a generic register component (rows with stable ids, versions, generated versus human columns, protected columns, validation on read, audit, snapshots, filtered saved views) and its instances: document, transmittal, information request, assumptions, risk, decision log, change, received files.
- **Current state:** none as registers. Pieces: findings in the state, the audit trail, the event log, hashes of inputs, the manifest (document and transmittal data per run).
- **Gap:** the whole component; the decision of technology and concurrency (spike in Phase 0: spreadsheet as the live store, with row ids, protected columns and validation; fallback options listed in section 6); the document register seeded from the Deliverables Plan.
- **Depends on:** R-01; the audit trail and event log (exist).
- **Migration impact:** manifests and findings stay; registers are new. **Compatibility risk:** medium (technology choice is hard to reverse).
- **Effort:** XL. **Phase:** 2 (infrastructure and fact, document, request, assumption registers), 3 (transmittal, received files), 4 (decision, change, risk).
- **Acceptance:** concurrent-edit test passes the agreed rule; protected columns cannot be changed by a manual edit without detection; every register has snapshots and filtered views generated from the one authoritative file; a register edit is traceable (who, what, when).
- **Class:** DEF, ADR, INF.

### R-07 · Decision gates
- **Description:** gates (design basis, study verdict G1/G2, interface freeze, issue for construction) as records in the decision log with outcome, facts and versions, who decided; a gate may set a `decided` fact.
- **Current state:** PARTIAL: workflow gates exist (`approve`, `issue` guarded by role; D2 rule; signatures; segregation of duties).
- **Gap:** gates generalised beyond approve and issue; the decision log register; gates driven by Discovery (study results).
- **Depends on:** R-06, R-08. **Migration impact:** workflow machine extended, not replaced. **Compatibility risk:** medium (touches the review state machine). **Effort:** M. **Phase:** 4.
- **Acceptance:** existing approve and issue behaviour is unchanged (tests unchanged); new gates record outcome, authority and fact versions; segregation-of-duties checks still pass.
- **Class:** PART, ADR.

### R-08 · Ready / Partially Ready / Blocked
- **Description:** readiness of each discipline computed from facts and the discipline's intake set (keys, minimum status, tier "prepare" versus "calculate"); unreviewed facts give Partially Ready; conflicts block.
- **Current state:** none. D24 and `needed_when` are the seed (error when missing supply data).
- **Gap:** intake sets as data per discipline (manifests); the computation inside R-02.
- **Depends on:** R-02, R-04. **Migration impact:** none. **Compatibility risk:** low. **Effort:** M. **Phase:** 1 (computation), 4 (enforced in the flow).
- **Acceptance:** the readiness of every discipline in each scenario matches the owner's oracle; a discipline never runs when its intake set is incomplete unless the owner overrides with a recorded assumption.
- **Class:** DEF, PART (seeds exist).

### R-09 · Facts-to-disciplines pipeline (and the multi-discipline platform)
- **Description:** the platform resolves confirmed facts into each engine's input, passes them as arguments, records fact versions used; disciplines produce facts through review; Discovery starts the pipelines of the disciplines in scope.
- **Current state:** the platform serves one discipline (FDA-20); pipeline stages call engines with input documents; `fire_protection` has its own pipeline.
- **Gap:** decouple `ProjectStore`, `run`, review and CLI from `disciplines.electrical_lv` (FDA-20); a discipline interface (contract) the platform calls; the mapping from facts to `engine_inputs`; recording of used versions.
- **Depends on:** R-01 (ADR for FDA-20), R-04, R-08, R-10.
- **Migration impact:** high: 18 import sites, project store, CLI and MCP; characterization tests exist (COD-13) and must stay green. **Compatibility risk:** **high** (the core of the current product).
- **Effort:** XL. **Phase:** 4 (decoupling first, behind the existing behaviour, in a separate step).
- **Acceptance:** an electrical LV run produces byte-identical outputs to the reference projects before and after the decoupling (characterization and reference runs unchanged); a second discipline runs through the same store; the run record lists fact versions and hashes.
- **Class:** PART, ADR, MIG.

### R-10 · 12-folder project structure (layout v2)
- **Description:** `01_inputs` to `12_registers` fixed, empty folders kept; second-level categories per folder (discipline, package, system); `_superseded/` and `_drafts/`; hidden `.epc/` unchanged in role.
- **Current state:** `inputs/`, `deliverables/TR-NNN/`, `.epc/` (PRD §10.3). The earlier `transmittals/` folder was removed.
- **Gap:** layout version in the project profile; the store creates and resolves the 12 folders; paths of every writer (package stage, reviews, CLI, MCP, permission rules that forbid agent writes to `deliverables/`); skeleton creation; hidden-folder handling per OS.
- **Depends on:** R-01, R-11, R-12. **Migration impact:** high. **Compatibility risk:** **high**: reverses PRD §10.3 and the manifest model; all path-aware code and tests.
- **Effort:** XL. **Phase:** 5 (opt-in per project by `project_layout_version = 2`; v1 remains the default until Phase 7).
- **Acceptance:** a new v2 project has the 12 folders with the agreed second levels; a v1 project is untouched and runs as today; a project of any discipline has the same top level; no writer outside the store.
- **Class:** DEF, ADR, MIG.

### R-11 · Transmittal reference model, revisions and supersession
- **Description:** a transmittal lists references (code, title, revision, status, relative link, SHA-256, purpose, supersedes); files live in their natural folder with `_revA` names; old revisions move to `_superseded/`; the document register holds status; an optional issue package is generated.
- **Current state:** PART: the manifest has `revision`, `supersedes`, `superseded_by`, hashes; but it **owns** the files (copies into `deliverables/TR-NNN/`); naming has no revision.
- **Gap:** manifest schema v2 (references instead of copies), `naming.py` revision suffix and the transmittal list and cover generation; supersession moves; consistency check between register status and folder position.
- **Depends on:** R-06 (document and transmittal registers), R-10.
- **Migration impact:** manifests v1 stay readable; v2 for v2 projects; `calc_check` manifests group extended. **Compatibility risk:** medium to high (file names change for v2; full-run goldens, if any compare names, must remain on v1).
- **Effort:** L. **Phase:** 5.
- **Acceptance:** a file issued in three transmittals exists once; a transmittal list resolves every reference and hash; the check for register versus folder agrees; revision B moves A to `_superseded/` without deleting anything; a v1 project still produces the v1 manifest.
- **Class:** PART, ADR, MIG.

### R-12 · Studies versus calculations
- **Description:** each document class is `study` (answers a question, judgement) or `calculation` (traceable numbers); different folders and different traceability.
- **Current state:** PART: catalogue types `ANL`, `CAL`, `RPT` exist; the electrical calculation memos are calculations; the PV and fire reports mix both.
- **Gap:** a `class` field per catalogue entry and the folder mapping; studies cite calculations by id and never retype numbers.
- **Depends on:** R-01. **Migration impact:** catalogue data only. **Compatibility risk:** low. **Effort:** S. **Phase:** 1 (catalogue), 5 (folders).
- **Acceptance:** every catalogue entry has a class; a check fails when a study contains a number not traceable to a calculation id.
- **Class:** PART.

### R-13 · Interface governance
- **Description:** an interface fact is a fact with two or more disciplines; one owner per key; pairs (requirement and provision); custodians for external sources; filtered views.
- **Current state:** none (disciplines are isolated by contract; extension points exist).
- **Gap:** pair relation in the fact schema; interface views; detection of unowned or conflicting interface keys; the interface hold point concept in the decision log.
- **Depends on:** R-04, R-05, R-07. **Migration impact:** none. **Compatibility risk:** low. **Effort:** M. **Phase:** 6.
- **Acceptance:** a requirement and provision pair with a shortfall raises a conflict on both keys; every interface key resolves to one owner; views by pair are generated.
- **Class:** DEF, ADR.

### R-14 · Interface approval workflow
- **Description:** propose, owner review, per-consumer and per-version acknowledgment, batched freeze at an interface gate.
- **Current state:** none (segregation of duties exists for sign-off).
- **Gap:** acknowledgments as versioned data; batching by pair; reuse of the gate mechanism.
- **Depends on:** R-13, R-07. **Migration impact:** none. **Compatibility risk:** low. **Effort:** M. **Phase:** 6.
- **Acceptance:** a freeze records which consumer accepted which version; a new version requires new acknowledgments; the approval load report lists pending acknowledgments by discipline.
- **Class:** DEF, INF.

### R-15 · Interface change workflow and impact propagation
- **Description:** a new version of a fact opens one change row with impact grouped by discipline and ranked by phase; responses in a window; disputes resolved at a gate; loops iterate with a recorded limit; accepted impacts mark documents "Under revision" and lead to revision B.
- **Current state:** PART: manifests supersede revisions; `impact_map.py` is a build-time dependency map of the code (not of project data); engine input signatures drive `--resume`.
- **Gap:** `used_by` links from runs and documents to fact versions; impact computation; change register; the phase attribute of documents; loop handling.
- **Depends on:** R-04, R-06, R-11, R-16. **Migration impact:** none for v1. **Compatibility risk:** medium (touches run records). **Effort:** L. **Phase:** 6.
- **Acceptance:** a changed fact lists every document that used it, by discipline and phase; the revision B walkthrough reproduces end to end; a circular dependency stops at its limit and is reported, never loops silently.
- **Class:** DEF, INF.

### R-16 · Reproducibility model
- **Description:** every issued file traceable to file hash, fact versions, input hashes, engine version and norm record version; whether a file can be regenerated later is a stated capability.
- **Current state:** PART: inputs hashed and frozen; run inputs signatures (`run_inputs.json`); manifest lists engines and normative profile, file hashes; audit trail.
- **Gap:** fact versions in the run record; the chain shown in the document and transmittal rows; retention of run records; a regeneration check (rebuild and compare hash).
- **Depends on:** R-04, R-09. **Migration impact:** run records gain fields. **Compatibility risk:** low to medium. **Effort:** M for traceability (Phase 4); L for regeneration. **Phase:** 4 (traceability), 7 (regeneration).
- **Acceptance:** from any issued file the four items are listed; the regeneration check reproduces the same bytes for a recent revision or states which input is missing.
- **Class:** PART, ADR (retention policy).

### R-17 · EPC scale support
- **Description:** second-level axes (discipline for 03 to 06, package for 07 and 08, system for 09 and 10), packages and systems as controlled lists, platform-allocated numbering, saved views, impact grouping, concurrency, performance for about 5,000 documents and 3,500 fact versions.
- **Current state:** none (one discipline, one project of tens of documents); the gate measures stages, not scale.
- **Gap:** all of it, plus load tests with a synthetic EPC project.
- **Depends on:** R-06, R-10, R-11, R-15. **Migration impact:** none. **Compatibility risk:** low. **Effort:** L. **Phase:** 6 to 7.
- **Acceptance:** a synthetic project of the estimated size opens, filters, issues and changes within agreed times; numbering never collides under parallel allocation; the 12 top folders are unchanged.
- **Class:** DEF, INF.

### R-18 · Human engineering judgement source
- **Description:** an explicit authored source of engineer text (conclusions, judgement) inserted into generated documents; generated documents are never edited by hand.
- **Current state:** none; documents are generated by stages.
- **Gap:** a decision (D3 of the single-source exercise) and an authored-text store with versions and authority.
- **Depends on:** R-01, R-06. **Migration impact:** document generators accept authored blocks. **Compatibility risk:** low. **Effort:** M. **Phase:** 3 (decision in Phase 0).
- **Acceptance:** a study carries authored text from its source with the author, version and date; regenerating a document keeps the authored text; a hand edit of a generated file is detected.
- **Class:** DEF, ADR.

### R-19 · Intake of received files into `01_inputs`
- **Description:** every received file enters through `01_inputs`; the received-files register records origin and read status; unreadable formats are named in an error that says which format to send instead (en and es); PDFs are read, never kept.
- **Current state:** PART: inputs immutable and hashed (`freeze_inputs`); owner rule "any file in, read by the model"; the skill `structure-customer-input`; `requirements.schema.json`. Per-format readers to be audited in Phase 0.
- **Gap:** the received-files register; the unreadable-format request item; the rule for received files outside `01_inputs` (owner decision 7: none).
- **Depends on:** R-06. **Migration impact:** layout v1 already has `inputs/`. **Compatibility risk:** low. **Effort:** M. **Phase:** 3.
- **Acceptance:** every received file has a register row with hash and read status; an unreadable file produces a named request, never a silent skip.
- **Class:** PART.

### R-20 · Generated versus manual CAD, and edited models
- **Description:** traceability rules for hand-drawn drawings (origin `manual`) and hand-edited native models.
- **Current state:** engines generate drawings; native models by SolidCraft and FreeCAD are generated from part records (LL-0006 proposed).
- **Gap:** policy and traceability for the manual case.
- **Depends on:** R-04, R-16. **Class:** **DEFR** (owner: leave open). **Phase:** after 7 (decide when a real project needs it).
- **Acceptance (when started):** the owner chooses one policy; a manual drawing is registered, hashed and never regenerated.

### R-21 · Migration and adoption of existing projects
- **Description:** layout and manifest migration of v1 projects, switch of the default, retirement of v1 paths.
- **Current state:** v1 only.
- **Gap:** `epc migrate-layout` with dry run; v1 readers retained; documentation and training; owner decision to switch the default.
- **Depends on:** R-10, R-11, R-16. **Migration impact:** high. **Compatibility risk:** high. **Effort:** L. **Phase:** 7.
- **Acceptance:** a v1 project migrates with identical file hashes, a manifest v2, a rebuilt register set, and a reversible log; a failed migration leaves the original untouched.
- **Class:** MIG.

## 3. Phases

The sequence follows one rule: build what is reversible and isolated first (decisions, data, pure functions), then the shared infrastructure, then the changes that touch the existing flow, last the migration. The existing electrical LV flow keeps running unchanged until a phase explicitly switches it, with a version flag.

### Phase 0 · Decisions and guardrails
- **Content:** the ADR set (R-01), owner decisions of section 6, audit of the intake readers (R-19), a spike on the register technology (R-06), the three-scenario library written as oracle data, the freezing of characterization and reference outputs as the "before" of every later phase.
- **Backlog items needed:** about 8 (ADR drafts, readers audit, register spike, scenario library, guardrail checks).
- **ADRs:** 0045 Discovery as a first-class component; 0046 fact register and ownership; 0047 register model and single source; 0048 project layout v2 and transmittal references; 0049 interfaces; 0050 reproducibility; 0051 the multi-discipline platform (FDA-20).
- **Repository changes:** documents and data only; one new check that every R item has an owner decision.
- **User-visible:** none.
- **Risks:** decisions stall; the register technology is chosen wrongly (mitigated by the spike).
- **Rollback:** none needed (no code).

### Phase 1 · Discovery
- **Content:** R-02, R-03 (standalone), R-08 computation, R-12 catalogue classes. A new engine (pure function, CLI), the schemas, the catalogues and rules as data (marked Research-Derived, Pending Verification), the reports rendered in English and Spanish, the scenario library as tests.
- **Backlog items:** about 12 (DSC-01 to DSC-06 of the proposal, split by catalogue and by report).
- **ADRs:** 0045 (already from Phase 0).
- **Repository changes:** a new engine package, `config/` data for Discovery, schemas, document catalogue types, tests; engine registration in the gate; no change to any existing module.
- **User-visible:** `epc discover` produces the Discovery Report and the Information Request List from a facts file (spreadsheet) in a scratch folder.
- **Risks:** rules and thresholds need the owner; research-derived content mistaken for authority (marked and never authoritative).
- **Rollback:** remove the engine; nothing else depends on it.

### Phase 2 · Facts and registers
- **Content:** R-04, R-05, R-06 (infrastructure, fact, document, request and assumption registers), seeded from Discovery; facts read from received files with confirmation.
- **Backlog items:** about 20.
- **ADRs:** 0046, 0047.
- **Repository changes:** a register component (library plus CLI), schemas per register, a facts catalogue, audit integration, validation checks in the gate.
- **User-visible:** the registers as spreadsheets in a project folder (location-agnostic until Phase 5); the Discovery Report becomes a snapshot of the fact register.
- **Risks:** concurrency, protected columns, size; the technology decision.
- **Rollback:** the registers are additive; disable the component by flag.

### Phase 3 · Inputs, judgement and the remaining registers
- **Content:** R-18 (authored judgement), R-19 (received files and the unreadable-format request), transmittal and received-files registers, the decision and risk registers in their basic form.
- **Backlog items:** about 10. **ADRs:** none new (R-18 decision in 0047).
- **Repository changes:** register instances, document generators accepting authored blocks, intake audit follow-ups.
- **User-visible:** the user supplies engineer text in a defined place and sees it in the documents.
- **Risks:** reader gaps for formats; authored text discipline.
- **Rollback:** flag; generators ignore authored blocks when absent.

### Phase 4 · Discovery inside the project (the facts-to-disciplines flow)
- **Content:** R-09 (first the FDA-20 decoupling as its own step), R-07, R-08 enforcement, R-16 traceability, a `discovery` project state before intake, intake sets of the first disciplines (electrical LV, PV, structures, lightning, earthing, fire detection).
- **Backlog items:** about 25. **ADRs:** 0051, 0050 (traceability part).
- **Repository changes:** the store and platform generalised, the workflow machine extended, discipline contracts gain an intake set, run records gain fact versions.
- **User-visible:** a project now starts in Discovery; disciplines show Ready, Partially Ready or Blocked; the electrical flow is unchanged for existing projects.
- **Risks:** the highest of the program (core product); any change in outputs.
- **Rollback:** a flag keeps the old flow; the decoupling is a separate release with its own revert; characterization and reference runs must stay identical.

### Phase 5 · Project structure v2 and transmittal references
- **Content:** R-10, R-11, R-12 folders; layout version, 12-folder skeleton, references instead of copies, `_revX`, `_superseded`, transmittal lists and covers, the document-register consistency check.
- **Backlog items:** about 20. **ADRs:** 0048.
- **Repository changes:** the store, manifests v2, naming, package stage, CLI and MCP paths, permission rules, documents of the user guide.
- **User-visible:** new projects open with the 12 folders; legacy projects unchanged.
- **Risks:** path-aware code and tests; file names differ in v2.
- **Rollback:** v2 is opt-in by `project_layout_version`; set back to 1.

### Phase 6 · Interfaces and EPC support
- **Content:** R-13, R-14, R-15, R-17; multi-discipline manifests beyond Phase 4 (civil, geotechnical, MV, communications, SCADA, HSE as their capabilities exist).
- **Backlog items:** about 25. **ADRs:** 0049.
- **Repository changes:** interface relations, acknowledgment data, change and impact computation, scale tests with a synthetic EPC project, number allocation.
- **User-visible:** change requests show impact by discipline and phase; interface views; freezes.
- **Risks:** scale performance, loops; workflow load on people.
- **Rollback:** interface features are additive; flag.

### Phase 7 · Migration and adoption
- **Content:** R-21, regeneration capability of R-16, the switch of the default layout, the retirement of v1 paths after an owner decision, training material.
- **Backlog items:** about 10. **ADRs:** a decision record for the default switch.
- **User-visible:** the default project layout becomes v2; a migration command for old projects.
- **Risks:** a failed migration; user confusion.
- **Rollback:** reversible migration log; v1 readers kept for a defined period.

Deferred beyond Phase 7: R-20 (manual CAD and edited models), more disciplines as their engines mature.

## 4. Compatibility and rollback principles
1. Additive first: new schemas, new folders, new engines beside the old.
2. One flag per behaviour change (`project_layout_version`, a Discovery state flag); default stays old until an owner decision.
3. Goldens and characterization hashes never change; v2 file names live only in v2 projects; no golden is regenerated without the owner.
4. Each phase ends with the full gate and the reference runs identical.
5. Every phase is a separate release (release flow of the owner rules); a revert of the phase restores the previous behaviour.

## 5. Answer to the key question

**If implementation starts tomorrow:**

**First (Phase 0 and the start of Phase 1, all reversible and isolated):**
1. The owner decisions of section 6 and the ADRs 0045 to 0051.
2. The scenario library: the charger feed, the existing structure, the EPC project, written as oracle data (expected classification, disciplines, blocking facts, chains).
3. The fact data model and catalogue (schemas), because the registers, Discovery, the pipeline and the interfaces all rest on it.
Why: they are cheap, nothing depends on the old code, and everything later is tested against them. A wrong decision here costs a document; the same decision after Phase 4 costs a migration.

**Second:**
1. The Discovery engine and the Discovery Report (R-02, R-03) as a standalone function, with no change to the project store.
2. In parallel, the register-technology spike (R-06) and the intake readers audit (R-19).
Why: Discovery is the first measurable value, it validates the model on the owner's scenarios, and it needs no migration. The spike removes the largest open risk (the register store) before the infrastructure is built on it.

**What should definitely wait:**
1. The 12-folder layout, the transmittal reference model and the migration (Phases 5 and 7): they touch every path and test of the working product and add nothing until facts and registers exist.
2. The FDA-20 decoupling before the fact model exists: it is the riskiest refactor and should be done once, with the intake sets known (Phase 4).
3. The interface workflows and EPC scale (Phase 6): they need facts, registers, change tracking and traceability in place.
4. Reproducibility regeneration, manual CAD and edited models, the default layout switch: they need real projects to decide them.
5. Resuming the PV, structures and fire engines' completion plans: the owner paused them; they gain their place as discipline manifests in Phase 4.

Why: the order follows dependency and risk: decisions, then data, then pure functions, then shared infrastructure, then the changes that touch the existing flow, then migration. Nothing that works today is touched before Phase 4, and nothing is removed before Phase 7.

## 6. Owner decisions needed before Phase 0 closes
1. Accept the phase order and the rule that v1 stays the default until Phase 7.
2. Register technology: a spreadsheet as the live store (the owner's decision stands) with the spike's acceptance criteria; the fallback if it fails.
3. Where authored engineering judgement lives (R-18).
4. Confirm: a revision letter in file names, `_superseded/` folders, hyphen versus underscore in folder names (the owner file-name rule says underscores).
5. The reversal of PRD §10.3 (files by type, transmittals as references): an ADR.
6. Priority between the PV and fire completion plans and this program (both paused today).
7. Thresholds and the initial fact catalogue, to be written by the owner with the first scenarios.
8. The interface questions of the previous exercise (acknowledgment form, pairs, loops, custodian, own register or views).
