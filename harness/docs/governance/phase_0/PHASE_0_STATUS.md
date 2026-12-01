# Phase 0 status: decisions and ADRs (2026-11-30)

**Status:** Phase 0 deliverables are complete as DRAFTS for the owner's review. Phase 0 is documentation and governance only. **Phase 1 is not started and is not authorized** until the owner reviews these outputs.
Authorization (owner, 2026-11-30): ADR drafts 0045 to 0051, scenario library, baseline snapshot, intake-reader audit, register technology spike, owner-decision preparation. Priority order: ADRs and governance; scenario library; fact model and catalogue; register technology spike; intake-reader audit.

## 1. Deliverables
| # | Deliverable | Where | State |
|---|---|---|---|
| 1 | ADR drafts 0045 to 0051 (Proposed) | `docs/architecture/decisions/ADR-0045` to `ADR-0051` and their rows in the decisions `README.md` | draft |
| 2 | Scenario library: six scenarios with expected results | `docs/governance/phase_0/SCENARIO_LIBRARY.md` | draft, expected results pending owner confirmation (OD-20) |
| 3 | Fact model, formally defined | `docs/governance/phase_0/FACT_MODEL_SPEC.md` | draft |
| 4 | Fact catalogue (106 keys) | `docs/governance/phase_0/FACT_CATALOGUE_DRAFT.md` | draft, owner completes (OD-21, OD-22) |
| 5 | Register technology spike and recommendation | `docs/governance/phase_0/REGISTER_TECHNOLOGY_SPIKE.md` | done; recommendation Option A with a write protocol, fallback B (OD-02) |
| 6 | Intake-reader audit | `docs/governance/phase_0/INTAKE_READER_AUDIT.md` | done |
| 7 | Baseline snapshot | `docs/governance/phase_0/BASELINE_SNAPSHOT.md` | done |
| 8 | Owner-decision preparation | `docs/governance/phase_0/OWNER_DECISIONS.md` | done: 13 decisions to confirm (OD-01 to OD-13), 5 data items from the owner (OD-20 to OD-25), outstanding items |
| 9 | Implementation risks, updated | section 3 below | done |

## 2. Success criterion of Phase 0, point by point
| Criterion (owner) | Result |
|---|---|
| All ADR drafts available | yes: 0045 to 0051, each with Context, Decision, Consequences, Alternatives, Compatibility and rollback, open points |
| All open owner decisions isolated and documented | yes: `OWNER_DECISIONS.md` (section B for the architecture, C for the data, D for earlier items, E for what Phase 1 needs) |
| Scenario library completed | drafted: six scenarios (charger feed, existing structure, EPC, greenfield PV, fire detection, simple LV) with classification, disciplines, missing facts, contradictions, studies, gates, readiness. The expected results need the owner's confirmation before they are the oracle |
| Fact model formally defined | yes: statuses, fields, lifecycle, invariants, relation to registers, Discovery, disciplines and interfaces; the catalogue draft has 106 keys; its completion needs the owner |
| Register strategy recommendation documented | yes: Option A (spreadsheet as the live store) with a write protocol; criteria AC1 to AC8 passed in the spike; AC9 (Excel locking, co-authoring, real users) is to be tested in the Phase 2 pilot; fallback documented |
| Implementation risks updated | yes, section 3 |

## 3. Implementation risks, updated with what Phase 0 found
| # | Risk | New or changed | Level | Mitigation |
|---|---|---|---|---|
| 1 | The register store (a spreadsheet) behaves badly under real use: locking, co-authoring, pasted rows | refined by the spike: the library round trip and tamper detection work; Excel locking and co-authoring are untested | medium to high | one file per register, write by replacement with a base-hash check, audit log, pilot with real people in Phase 2, fallback Option B |
| 2 | The platform decoupling (FDA-20) touches the core of the working product | unchanged; 18 coupling sites known | high | Phase 4a alone, reference runs identical, own release and revert |
| 3 | Rules, thresholds and the fact catalogue depend on the owner | confirmed: the catalogue has 106 keys but no thresholds; intake-set minimum statuses are missing | medium | the engine fails loudly; first scenarios show which thresholds come first (OD-22, OD-23) |
| 4 | **The intake readers do not exist in the pipeline.** Only DXF plans are read; DWG, DOCX, XLSX, PPTX, photographs and text give a generic error that does not say what to send | new weight: the audit shows that Phase 3 is larger than it looked, and that the Discovery front end depends on it | medium to high | start with the named, bilingual requests in Phase 1 (small), readers in Phase 3 by priority (OD in the audit) |
| 5 | A photograph is refused as "not a drawing" although it is a valid source of `observed` facts | new | medium | a separate path for photographs in Phase 3, with review |
| 6 | ~~The baseline was taken on a working tree with uncommitted changes~~ | **closed 2026-11-30** | resolved | owner authorized a baseline commit and a tag: commit `761df7a`, annotated tag `baseline-pre-discovery-2026-11-30`, branch `baseline/pre-discovery`, not pushed (`BASELINE_SNAPSHOT.md`, section 0) |
| 7 | Folder-name rule conflict (`01-inputs` versus the snake_case rule) | new | low | OD-01 |
| 8 | Real client material enters the repository through scenarios or examples | new | high if it happens | the library is generic; the privacy rule is stated in it; no real file is a fixture |
| 9 | Review capacity of the owner paces the phases | unchanged | medium | owner decisions grouped (B, C of the decisions document) |
| 10 | Paused work (PV, fire, wind) accumulates | unchanged | low to medium | OD-13 |
| 11 | The layout reversal (PRD §10.3) touches paths, permissions and tests | unchanged | high | opt-in flag, Phase 5, version 1 default until Phase 7 |
| 12 | A rule base written from research is mistaken for authority | unchanged | medium | Research-Derived, Pending Verification marking, never authoritative by itself (ADR-0053) |

## 4. Preservation check (what Phase 0 changed in the repository)
Added (all untracked documents): seven ADR drafts; the `phase_0/` folder with eight documents; the two governance documents of the previous step (the roadmap and the implementation program). Modified: the decisions index `docs/architecture/decisions/README.md` (seven rows appended). **No production code, no data file, no schema, no config, no test, no golden, no norm value and no BACKLOG entry was changed.** The experiments of the spike and the baseline run live in `tmp/` (git-ignored). The reference projects and the gate were run read-only to record the baseline.

## 5. What is needed to authorize Phase 1
1. The owner's answers to OD-01 to OD-07 and OD-10 (so ADRs 0045 to 0048 and 0051 can be accepted).
2. Confirmation or correction of the six expected results (OD-20) and the catalogue starting point (OD-21).
3. ~~The baseline reference~~ **done:** tag `baseline-pre-discovery-2026-11-30` on commit `761df7a`.
4. The authorization to load the Phase 1 items (`DSC-*`) into the BACKLOG.
OD-22 to OD-24 can be answered while Phase 1 starts.
