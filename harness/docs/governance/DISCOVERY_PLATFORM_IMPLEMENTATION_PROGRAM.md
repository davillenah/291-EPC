# Implementation program: Discovery-centric, fact-centric, multi-discipline EPC platform

**Status:** PROPOSAL for the owner (2026-11-30). It turns `DISCOVERY_PLATFORM_ROADMAP.md` into executable work. Nothing is loaded into `docs/BACKLOG.md`, no ADR is written, no code is changed. When the owner accepts a phase, its items are entered in the BACKLOG with their class (CP, PG, PR, NH of `tools/build/roadmap_classes.json`) and the ID prefixes below are added to the backlog views (`tools/build/backlog_disciplines.json`); this file is then a view, never a second tracker (ADR-0012, ADR-0043).
**Where the capability cards are:** the nine fields asked for each capability (description, current state, gap, dependencies, migration impact, compatibility risk, effort, recommended phase, acceptance) and the classification of R-01 to R-21 are in section 2 of the roadmap and are not repeated here. This document adds the work packages, milestones, tests, migration and rollback per capability.
Estimates (S, M, L, XL: up to one, one to three, three to eight, more than eight weeks of focused work) are judgement without data. Research-derived content (rules, thresholds, catalogue keys) is marked Research-Derived, Pending Verification and never authoritative by itself.

New ID prefixes (no clash with the 30 prefixes in use): `DEC` decisions and ADRs, `DSC` Discovery, `FCT` facts and the facts-to-disciplines flow, `RGS` registers, `PLT` platform and gates, `TRC` traceability, `PRJ` project structure, transmittals and scale, `INT` interfaces, `MGR` migration.

## 1. Sequence: confirmed, with three refinements

The phase order of the request stands: 0 Decisions and ADRs, 1 Discovery, 2 Facts and Registers, 3 Inputs and Engineering Judgement, 4 Discovery Inside the Project and the Multi-Discipline Platform, 5 Project Structure v2 and Transmittal References, 6 Interfaces and EPC Scale, 7 Migration and Adoption. The justification is the dependency and risk order of the roadmap: reversible and isolated work first, shared infrastructure next, changes to the working product last, migration at the end, and nothing removed before Phase 7.

Refinements, with reasons:
1. **Split Phase 4 into 4a and 4b.** 4a is the decoupling of the platform from `disciplines.electrical_lv` with **no change in behaviour** (FDA-20); 4b is Discovery inside the project. Reason: the decoupling is the riskiest refactor of the program and must be verifiable alone (reference runs byte-identical) before behaviour changes ride on it.
2. **A pilot at the end of Phases 2 and 4b.** The owner principle "simulations mirror real projects" is applied as a milestone: the charger scenario through Discovery and the registers (end of Phase 2), the existing-structure scenario through the project flow (end of Phase 4b), each with the outputs a real project would produce. Reason: it validates the model with user-visible results before the next phase builds on it.
3. **A cross-cutting track in every phase:** the gate checks, bilingual (en and es) text, user-guide pages and the BACKLOG and CHANGELOG updates are part of each phase's definition of done, not a final phase. Reason: avoids a documentation and test debt at the end.

## 2. Critical path
`DEC-01 to DEC-04, DEC-10, DEC-11` → `DSC-01` → `DSC-06` → `DSC-13` (M1) → `RGS-01, RGS-02` → `FCT-01, FCT-02` → `FCT-04` → `FCT-07` (M2) → `PLT-01 to PLT-05` (M4a) → `PLT-06, FCT-08, FCT-11` (M4b) → `PRJ-02, PRJ-03, PRJ-06, PRJ-08` (M5) → `INT-01, INT-07` (M6) → `MGR-01, MGR-05` (M7).
Off the critical path and parallel: registers beyond the first four, authored judgement, received files, the other disciplines' intake sets, scale tests, documentation.

## 3. Work packages by phase

Columns: ID, title, R, class, effort, depends on, test. Class: CP critical path, PG professional grade, PR production ready, NH nice to have.

### Phase 0 · Decisions and ADRs (milestone M0)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| DEC-01 | ADR-0045: Discovery as a first-class component, fact-centric model | R-01 | CP | M | | owner acceptance; ADR index check |
| DEC-02 | ADR-0046: fact register, ownership, versions | R-01 | CP | S | DEC-01 | same |
| DEC-03 | ADR-0047: register model, single source, authored judgement | R-01 | CP | M | DEC-01 | same |
| DEC-04 | ADR-0048: layout v2, transmittal references, revision names (reverses PRD §10.3) | R-01 | CP | M | DEC-01 | same |
| DEC-05 | ADR-0049: interfaces: ownership, acknowledgment, pairs | R-01 | PG | S | DEC-02 | same |
| DEC-06 | ADR-0050: reproducibility and retention | R-01 | PG | S | DEC-02 | same |
| DEC-07 | ADR-0051: the multi-discipline platform (resolves FDA-20) | R-01 | CP | M | DEC-01 | same |
| DEC-08 | Record the owner's decisions (roadmap section 6) in the decision register | R-01 | CP | S | | register check |
| DEC-09 | Audit of the intake readers per format, including the named-error behaviour for unreadable formats | R-19 | CP | S | | list of formats with result |
| DEC-10 | Spike: spreadsheet as the live register store (round trip, protected columns, validation on read, concurrent edit) | R-06 | CP | M | DEC-03 | acceptance criteria written first |
| DEC-11 | Scenario library: charger feed, existing structure, EPC project as oracle data | R-02 | CP | M | | owner reviews expected results |
| DEC-12 | Baseline snapshot: characterization and reference-run outputs recorded as the "before" of every phase | all | CP | S | | `reference_run.py`, characterization unchanged |
| DEC-13 | Docs check: every R item has an accepted decision before its phase starts | R-01 | PG | S | DEC-08 | docs test |

### Phase 1 · Discovery (milestone M1)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| DSC-01 | Data model: schemas for fact, rule, study, deliverable, question | R-02 | CP | M | DEC-01, DEC-02 | schema validation tests |
| DSC-02 | Fact catalogue seed (keys, owners, units) from the procedures | R-02, R-05 | CP | M | DSC-01 | catalogue consistency |
| DSC-03 | Rule base v1: discipline activation and exclusion (Research-Derived, Pending Verification) | R-02 | CP | L | DSC-01 | oracle scenarios |
| DSC-04 | Study catalogue and dependency data | R-02 | CP | M | DSC-01 | chains match the oracle |
| DSC-05 | Deliverables catalogue | R-02 | PG | M | DSC-01 | catalogue check |
| DSC-06 | Reasoning function: scope, missing, blocking, refinable, classification as a consequence | R-02 | CP | L | DSC-03, DSC-04 | oracle; same input gives same bytes |
| DSC-07 | Contradiction detection (conflicting facts, requirements of another project type) | R-02 | CP | M | DSC-06 | scenario 1 conflicts found |
| DSC-08 | Dependency chains and decision gates generation | R-02 | CP | M | DSC-06 | scenario 2 chains |
| DSC-09 | Engine package and `epc discover` CLI, registered in the gate, parallel-safe (ADR-0038, ADR-0042) | R-02 | CP | M | DSC-06 | engine checks (complexity, coverage, parallel) |
| DSC-10 | Intake-set schema and readiness computation (Ready, Partially Ready, Blocked) | R-08 | CP | M | DSC-01 | readiness table of each scenario |
| DSC-11 | Intake sets for electrical LV, PV, structures, lightning, earthing, fire detection, HSE, survey | R-08 | CP | M | DSC-10 | oracle |
| DSC-12 | Document types in the catalogue: Discovery Report, Information Request List, Study Plan, Deliverables Plan | R-03 | CP | S | DSC-01 | catalogue schema |
| DSC-13 | Discovery Report generator, English and Spanish, `.docx` and `.pdf` | R-03 | CP | L | DSC-06, DSC-12 | render test; i18n check; no hand edit |
| DSC-14 | Information Request List generator, with named unreadable-format items | R-03, R-19 | CP | M | DSC-13 | list matches scenario 1 |
| DSC-15 | Oracle tests of the three scenarios | R-02 | CP | M | DSC-06, DEC-11 | classification, scope, blocking facts, chains |
| PRJ-01 | `class` (study or calculation) in the document catalogue, and a check | R-12 | PG | S | DSC-12 | catalogue test |

### Phase 2 · Facts and Registers (milestone M2, with the pilot)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| RGS-01 | Register framework: row ids, versions, generated and human columns, protected columns | R-06 | CP | L | DEC-03, DEC-10 | property tests |
| RGS-02 | Spreadsheet surface: read, validate on read, write back keeping protected columns | R-06 | CP | L | RGS-01 | round trip byte-stable for unchanged rows |
| RGS-03 | Concurrent-edit rule (from the spike) | R-06 | CP | M | RGS-02 | concurrent-edit test |
| RGS-04 | Register edits into the audit trail | R-06 | CP | M | RGS-01 | audit test |
| RGS-05 | Snapshots (version and hash) and saved views generated from the one file | R-06 | PG | M | RGS-02 | snapshot reproduces |
| RGS-06 | `epc register` CLI; permissions: agents never write registers, the platform writes generated columns | R-06 | CP | M | RGS-02 | permission tests |
| RGS-07 | Gate checks for registers (schema, ids, protected columns) | R-06 | PG | S | RGS-02 | gate |
| FCT-01 | Fact register schema: eight statuses, lifecycle, versions, datasets, precision, review | R-04 | CP | M | DSC-01, RGS-01 | schema and lifecycle tests |
| FCT-02 | Lifecycle engine: transitions, conflict detection, supersedes | R-04 | CP | M | FCT-01 | transition table tests |
| FCT-03 | Fact proposals from received files with confirmation (`Unreviewed` until a person reviews) | R-04, R-19 | CP | L | FCT-01 | reader contract; fixtures |
| FCT-04 | Discovery reads and writes the fact register; the report is a snapshot | R-02, R-04 | CP | M | FCT-02, DSC-13 | report carries register version |
| FCT-05 | Fact register template (spreadsheet, English and Spanish) | R-04 | PG | S | FCT-01 | template check |
| FCT-06 | Ownership: one owner per key; custodian for external sources; checks | R-05 | CP | S | DSC-02 | catalogue check fails on 0 or 2 owners |
| FCT-07 | **Pilot:** the charger scenario through Discovery and the registers in `tmp/` | R-02, R-04 | CP | M | FCT-04 | outputs equal those of a real project |
| RGS-08 | Information request register | R-06 | CP | M | RGS-02 | answer fills the fact |
| RGS-09 | Assumptions register (value stays in the fact) | R-06 | CP | M | RGS-02 | single-value check |
| RGS-10 | Document register seeded from the Deliverables Plan (status Planned) | R-06 | CP | L | RGS-02, DSC-05 | plan rows appear |

### Phase 3 · Inputs and Engineering Judgement (milestone M3)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| RGS-11 | Authored-text store: versions, author, authority | R-18 | CP | M | DEC-03, RGS-02 | version tests |
| RGS-12 | Generators accept authored blocks and keep them on regeneration | R-18 | CP | M | RGS-11 | regenerate keeps text |
| RGS-13 | Detection of hand edits to generated documents (hash) | R-18 | PG | S | RGS-12 | edit detected |
| RGS-14 | Received-files register | R-19 | CP | M | RGS-02 | row per file with hash |
| RGS-15 | Unreadable-format request item, English and Spanish, naming the format to send | R-19 | CP | S | DEC-09 | never a silent skip |
| RGS-16 | Reader gaps found by DEC-09 (one item per format) | R-19 | PG | L | DEC-09 | fixtures per format |
| RGS-17 | Rule check: PDFs are read and never kept; only the extracted data and a short citation | R-19 | CP | S | | check on project folders |
| RGS-18 | Transmittal register (derived) | R-06 | PG | S | RGS-10 | derived from lists |
| RGS-19 | Decision log register | R-06, R-07 | CP | M | RGS-02 | decision links to facts |
| RGS-20 | Risk register, with rows opened by Discovery | R-06 | PG | M | RGS-02, DSC-06 | risks listed by fact id |

### Phase 4a · Multi-Discipline Platform, no behaviour change (milestone M4a)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| PLT-01 | Inventory of the 18 coupling sites; characterization coverage of each | R-09 | CP | M | DEC-07, DEC-12 | coverage report |
| PLT-02 | Discipline interface the platform calls (init, stages, intake set) | R-09 | CP | M | PLT-01 | contract tests |
| PLT-03 | Store, run, review and CLI behind the interface for electrical LV, behaviour-preserving | R-09 | CP | XL | PLT-02 | characterization and reference runs unchanged |
| PLT-04 | `fire_protection` as the second discipline through the same interface | R-09 | PG | L | PLT-03 | fire pipeline runs through the store |
| PLT-05 | Gate check: reference runs byte-identical before and after | R-09 | CP | S | DEC-12 | gate |

### Phase 4b · Discovery Inside the Project (milestone M4b, with the second pilot)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| PLT-06 | Project state `discovery` before intake, behind a flag | R-09 | CP | M | PLT-03 | old flow unchanged with the flag off |
| FCT-08 | Facts to `engine_inputs` mapping per discipline (electrical LV first) | R-09 | CP | L | FCT-04, PLT-03 | inputs equal today's for the reference projects |
| FCT-09 | Record the fact versions each run used | R-09, R-16 | CP | M | FCT-08 | run record lists versions |
| FCT-10 | Disciplines produce facts through review | R-09 | PG | M | FCT-08 | derived fact has source and run |
| FCT-11 | Readiness enforcement: no run without the intake set, unless a recorded assumption | R-08 | CP | M | DSC-10, PLT-06 | blocked discipline refuses to start |
| FCT-12 | Intake sets of PV, structures, lightning, earthing, fire, HSE enforced | R-08 | PG | M | FCT-11 | scenario 2 states |
| PLT-07 | Decision gate model: outcome, authority, fact versions | R-07 | CP | M | RGS-19 | gate record test |
| PLT-08 | Generalised gates (design basis, study verdicts) beside approve and issue; existing behaviour unchanged | R-07 | CP | L | PLT-07 | existing approve and issue tests unchanged |
| PLT-09 | Segregation-of-duties tests for the new gates | R-07 | CP | S | PLT-08 | role tests |
| TRC-01 | Run record fields: fact versions, input hashes, engine and norm record versions | R-16 | CP | M | FCT-09 | chain complete |
| TRC-02 | Show the chain in the document and register rows | R-16 | PG | M | TRC-01, RGS-10 | row shows chain |
| TRC-03 | Retention policy for run records (ADR-0050) | R-16 | PG | S | DEC-06 | retention test |
| DSC-16 | Discovery Report as a project deliverable | R-03 | CP | M | PLT-06, DSC-13 | issued like other documents |

### Phase 5 · Project Structure v2 and Transmittal References (milestone M5)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| PRJ-02 | `project_layout_version` in the profile and schema | R-10 | CP | S | DEC-04 | schema test |
| PRJ-03 | Store: 12-folder skeleton, path resolution, hidden `.epc/` per OS | R-10 | CP | L | PRJ-02, PLT-03 | v1 project untouched |
| PRJ-04 | Second-level categories per folder as data (discipline, package, system) | R-10, R-17 | CP | M | PRJ-03 | category lists check |
| PRJ-05 | Permission rules for v2 | R-10 | CP | M | PRJ-03 | permission tests |
| PRJ-06 | Manifest schema v2: references with relative link and hash | R-11 | CP | L | DEC-04 | v1 manifests still read |
| PRJ-07 | Naming: `_revX`, status codes, discipline letters S C G T A F I H and new types | R-11 | CP | L | DEC-04 | `naming.py` tests; goldens untouched |
| PRJ-08 | Package stage writes to natural folders instead of copying into a transmittal folder (v2 only) | R-11 | CP | XL | PRJ-03, PRJ-06, PRJ-07 | v1 output identical; v2 no duplicates |
| PRJ-09 | Supersession: move to `_superseded/`, update the register, atomically | R-11 | CP | L | PRJ-08, RGS-10 | nothing deleted; revert works |
| PRJ-10 | Transmittal list and cover (`.xlsx`, `.pdf`), optional issue package | R-11 | CP | L | PRJ-06 | references resolve, hashes match |
| PRJ-11 | Consistency check: document register against folder position | R-11 | CP | M | PRJ-09 | disagreement raises an error |
| PRJ-12 | Studies and calculations folder mapping; check that a study's numbers trace to a calculation | R-12 | PG | M | PRJ-01, PRJ-03 | untraceable number fails |
| PRJ-13 | CLI and MCP paths and rendering for v2 | R-10 | CP | M | PRJ-03 | parity tests (CLI, MCP) |
| PRJ-14 | `calc_check` manifests group for v2 | R-11 | PG | M | PRJ-06 | checks run on v2 |
| PRJ-15 | User documentation of the layout, English and Spanish | R-10 | PG | S | PRJ-03 | docs check |

### Phase 6 · Interfaces and EPC Scale (milestone M6)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| INT-01 | Interface relation in the fact schema: producer, consumers, pairs, custodian | R-13 | CP | M | FCT-06, DEC-05 | schema tests |
| INT-02 | Interface views and detection of unowned keys | R-13 | CP | S | INT-01 | check |
| INT-03 | Requirement and provision pair check; conflict propagates to both keys | R-13 | CP | M | INT-01 | shortfall raises conflict |
| INT-04 | Acknowledgment per consumer and per version | R-14 | CP | M | INT-01, RGS-02 | version requires new acknowledgment |
| INT-05 | Interface hold points batched into the gate model | R-14 | PG | M | INT-04, PLT-08 | freeze records versions |
| INT-06 | Approval-load report | R-14 | PG | S | INT-04 | report lists pending |
| INT-07 | Change register and impact computation, grouped by discipline and phase | R-15 | CP | L | TRC-01, RGS-10 | impact lists every user of a fact version |
| INT-08 | Response window and dispute resolution at a gate | R-15 | PG | M | INT-07, PLT-08 | dispute test |
| INT-09 | Loop detection and iteration limit | R-15 | CP | M | INT-07 | stops and reports |
| INT-10 | "Under revision" marking and revision B driven by facts | R-15 | CP | L | INT-07, PRJ-09 | revision B walkthrough reproduces |
| PRJ-16 | Document number allocation by the platform | R-17 | CP | M | PRJ-07 | parallel allocation never collides |
| PRJ-17 | Packages and systems as controlled lists | R-17 | PG | M | PRJ-04 | list checks |
| PRJ-18 | Synthetic EPC project generator for tests | R-17 | PG | L | PRJ-03 | project of the estimated size |
| PRJ-19 | Performance and concurrency tests at the estimated size | R-17 | PG | L | PRJ-18 | agreed times |
| RGS-21 | Saved views per discipline, package and status | R-17 | PG | M | RGS-05 | view equals filter of the register |
| DSC-17 | Discovery manifests for civil, geotechnical, MV, communications and SCADA, as their capabilities exist | R-08 | PG | L | FCT-12 | scenario 3 states |

### Phase 7 · Migration and Adoption (milestone M7)
| ID | Title | R | Class | Effort | Depends | Test |
|---|---|---|---|---|---|---|
| MGR-01 | `epc migrate-layout` with a dry run and a report | R-21 | CP | L | PRJ-08 | dry run changes nothing |
| MGR-02 | Migrate manifests v1 to v2 and rebuild registers from manifests and findings | R-21 | CP | L | MGR-01, PRJ-06 | hashes identical after migration |
| MGR-03 | Reversible migration log and rollback command | R-21 | CP | M | MGR-01 | failed migration leaves the original untouched |
| MGR-04 | Regeneration check (rebuild a revision and compare hash) | R-16 | PG | L | TRC-01 | same bytes or the missing input is named |
| MGR-05 | Default layout switch (owner decision) | R-21 | CP | S | MGR-02, MGR-03 | gate; reference runs on both layouts |
| MGR-06 | Retention window and deprecation of v1 readers | R-21 | PG | S | MGR-05 | schedule documented |
| MGR-07 | Training material and user guide | R-21 | PG | M | MGR-05 | docs check |
| MGR-08 | Closing audit: gate, reference runs, goldens untouched, CI green | all | CP | S | MGR-05 | audit report |
| MGR-09 | **Deferred:** policy for manual CAD and edited models | R-20 | NH | M | owner decision | decision first |

Total: 113 items (Phase 0: 13; Phase 1: 16; Phase 2: 17; Phase 3: 10; Phase 4: 18, of which 5 in 4a and 13 in 4b; Phase 5: 14; Phase 6: 16; Phase 7: 9, one of them deferred). These counts replace the estimates of the roadmap.

## 4. By capability: work packages, milestone, tests, migration, rollback

| R | Work packages | Milestone | Test strategy | Migration | Rollback |
|---|---|---|---|---|---|
| R-01 ADRs | DEC-01 to DEC-08, DEC-13 | M0 | owner acceptance, docs check | none | none (documents) |
| R-02 Discovery engine | DSC-01 to DSC-09, DSC-15, DEC-11 | M1 | oracle scenarios, determinism, engine gate checks | none, new engine | remove the engine |
| R-03 Report and documents | DSC-12 to DSC-14, DSC-16 | M1, M4b | render in en and es, no hand edit, snapshot version | catalogue types added | remove the generators |
| R-04 Fact Register | FCT-01 to FCT-05 | M2 | lifecycle tests, round trip | inputs of legacy projects stay the source | disable by flag |
| R-05 Ownership | DSC-02, FCT-06 | M2 | catalogue check (one owner, custodian) | none | revert catalogue |
| R-06 Registers | RGS-01 to RGS-10, RGS-18 to RGS-20 | M2, M3 | property, round-trip, concurrency, audit | none, additive | disable component by flag |
| R-07 Gates | RGS-19, PLT-07 to PLT-09 | M4b | existing approve and issue tests unchanged; role tests | extends the workflow, no replacement | flag keeps old gates |
| R-08 Readiness | DSC-10, DSC-11, FCT-11, FCT-12, DSC-17 | M1, M4b | readiness table equals oracle | none | flag turns enforcement off |
| R-09 Facts to disciplines and platform | PLT-01 to PLT-06, FCT-08 to FCT-10 | M4a, M4b | characterization and reference runs byte-identical | 18 sites behind a contract | decoupling is a separate release; revert it |
| R-10 12-folder structure | PRJ-02 to PRJ-05, PRJ-13, PRJ-15 | M5 | v1 untouched, v2 skeleton check, parity tests | opt-in per project | `project_layout_version` back to 1 |
| R-11 Transmittal references | PRJ-06 to PRJ-11, PRJ-14 | M5 | references resolve, no duplicates, supersession reversible | manifests v1 stay readable | v2 off by flag |
| R-12 Studies and calculations | PRJ-01, PRJ-12 | M1, M5 | catalogue and untraceable-number check | catalogue data only | revert data |
| R-13 Interface governance | INT-01 to INT-03 | M6 | schema, pair conflict tests | none | feature flag |
| R-14 Interface approval | INT-04 to INT-06 | M6 | acknowledgment per version tests | none | feature flag |
| R-15 Interface change | INT-07 to INT-10 | M6 | revision B walkthrough, loop limit | none for v1 | feature flag |
| R-16 Reproducibility | FCT-09, TRC-01 to TRC-03, MGR-04 | M4b, M7 | chain complete; regeneration compare | run records gain fields | fields ignored by v1 |
| R-17 EPC scale | PRJ-16 to PRJ-19, RGS-21, PRJ-04 | M6 | synthetic project, concurrency, times | none | feature flag |
| R-18 Authored judgement | RGS-11 to RGS-13 | M3 | regeneration keeps text | generators accept blocks | ignore blocks if absent |
| R-19 Received files | DEC-09, DSC-14, FCT-03, RGS-14 to RGS-17 | M0, M3 | fixtures per format; never a silent skip | v1 inputs already immutable | flag |
| R-20 Manual CAD and edited models | MGR-09 | deferred | decision first | n/a | n/a |
| R-21 Migration | MGR-01 to MGR-03, MGR-05 to MGR-08 | M7 | dry run, identical hashes, reversible log | the migration itself | rollback command |

## 5. Milestones
| Milestone | Content | Owner review |
|---|---|---|
| M0 | ADRs accepted, spike result, scenario library, baseline snapshot | the ADRs and the library |
| M1 | `epc discover` reproduces the three scenarios; the Discovery Report and the Information Request List in en and es | the reports |
| M2 | facts and the first registers; the charger pilot | the pilot outputs |
| M3 | authored judgement, received files, decisions and risks | the user-visible registers |
| M4a | platform decoupled; reference runs identical | the gate and the identity report |
| M4b | a project starts in Discovery; the existing-structure pilot | the pilot outputs |
| M5 | v2 layout, transmittal references, supersession | a v2 project folder |
| M6 | interfaces, change workflow, EPC scale tests | the synthetic EPC project |
| M7 | migration, default switch, closing audit | the owner's decision on the default |

## 6. Strategies common to all packages
**Test.** Unit tests per function; oracle scenarios for Discovery; round-trip and property tests for registers; characterization and reference runs unchanged at every phase end; a pilot per milestone that produces the outputs of a real project; English and Spanish checked for every user-visible text; the full gate and CI green before each release; no weakening of any test, check or golden; no norm value touched (rules and thresholds stay `pending review`).
**Migration.** Additive first: new schemas, folders and engines beside the old; one flag per behaviour change; v1 remains the default until MGR-05; v1 readers kept for a defined window (MGR-06); no golden regenerated without the owner.
**Rollback.** Each phase is a separate release of the owner's flow; a revert restores the previous behaviour; the flags above switch features off without a revert; the platform decoupling (4a) and the layout (5) have their own revert plans; migrations are reversible by the log of MGR-03.

## 7. Risks of the program
1. The register technology (spike DEC-10) is hard to reverse once the registers rest on it.
2. The decoupling of the platform (PLT-03) touches the core of the working product.
3. Rules, thresholds and the fact catalogue need the owner; without them the Discovery engine fails loudly, by design.
4. Concurrent editing and protected columns of spreadsheets at scale.
5. The owner's capacity to review pilots and ADRs paces the phases.
6. Paused work (PV, fire, wind) accumulates; its place is as discipline manifests in Phase 4.

## 8. Answer to the key question: if implementation starts tomorrow

**First (Phase 0 and the start of Phase 1):**
1. The decisions and ADRs `DEC-01` to `DEC-08`: they are documents, cheap to correct, and everything else rests on them.
2. The scenario library `DEC-11` and the baseline snapshot `DEC-12`: the oracle for Discovery and the proof that nothing that works breaks.
3. The data model `DSC-01`, the fact catalogue `DSC-02` and the rule base `DSC-03`.
4. In parallel the register spike `DEC-10` and the readers audit `DEC-09`, because they remove the two unknowns (store technology, readable formats) before anything is built on them.

**Second:**
1. The reasoning function and the Discovery Report (`DSC-06` to `DSC-15`): the first measurable value, isolated, with no change to the working product.
2. Then the register framework and the Fact Register (`RGS-01`, `RGS-02`, `FCT-01` to `FCT-07`), with the charger pilot.

**What should definitely wait:**
1. The platform decoupling `PLT-03` until the fact model and intake sets exist: it is the riskiest refactor and should be done once.
2. The 12-folder layout, transmittal references and migration (`PRJ-02` to `PRJ-15`, `MGR-*`): they touch every path and test and add nothing before facts and registers exist.
3. Interfaces and EPC scale (`INT-*`, `PRJ-16` to `PRJ-19`): they need facts, registers, change tracking and traceability.
4. Regeneration (`MGR-04`), manual CAD and edited models (`MGR-09`) and the default switch (`MGR-05`): they need real projects.
5. Resuming the paused PV, fire and wind completion work, until Phase 4 gives it its place.

**Why.** The order follows dependency and risk: decisions, then data, then pure functions, then shared infrastructure, then changes to the working product, then migration. Everything before Phase 4 is additive and reversible; nothing that works today is touched until the oracle, the baseline and the pilot exist to prove it still works; nothing is removed before Phase 7.

## 9. Decisions needed from the owner to start
1. Accept the sequence with the three refinements (4a and 4b, pilots, cross-cutting track).
2. Accept the ID prefixes and that accepted items are entered in the BACKLOG, with this file as a view.
3. The eight decisions listed in section 6 of the roadmap (register technology, authored judgement, naming and folder rules, PRD reversal, priority against the paused plans, thresholds, interface choices).
4. Whether Phase 0 may start with the ADR drafts only, writing no code.
