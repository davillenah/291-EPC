# Fact model specification (Phase 0 deliverable)

**Status:** DRAFT for the owner (2026-11-30). A specification, not code and not data: no schema file is created in Phase 0 (that is work item DSC-01). It implements ADR-0045 (Discovery), ADR-0046 (fact register and ownership), ADR-0047 (registers), ADR-0049 (interfaces) and ADR-0050 (traceability). Keys: `FACT_CATALOGUE_DRAFT.md`. Research-Derived, Pending Verification.

## 1. Definitions
- **Fact:** a value, statement or reference to data that an engineering decision depends on. Examples: the length of a structure, the rating of the source breaker, the connection voltage, whether export is allowed.
- **Not a fact:** a question to a third party (information request register), the reason for adopting a value without evidence (assumptions register), a risk, a decision, a change (their own registers). A table of many values (survey points, load list) is a **dataset** in `01_inputs`; one fact of kind `dataset` points to it.
- **Granularity:** the unit an engineering decision depends on. A project has tens to a few hundred facts (an EPC project about a thousand).
- **Key:** the name of a fact from the **fact catalogue** (`domain.name`), shared by all projects; a project may add keys with a discipline prefix `x.<discipline>.<name>`.
- **Fact (row) versus key:** a key has at most one **active** row at any time (a row version in force); older versions are history. Two active rows of one key with different values are a **conflict**.

## 2. Fact row: fields
| Field | Type | Set by | Rule |
|---|---|---|---|
| `fact_id` | `F-nnnn` | platform | stable for the life of the project; never reused |
| `version` | integer from 1 | platform | increments on every change of value, status or source; earlier versions kept |
| `key` | catalogue key | proposer | must exist in the catalogue or be a project key |
| `kind` | `scalar`, `text`, `choice`, `dataset`, `reference` | catalogue | fixed per key |
| `value` | per kind | see section 5 | absent for `unknown` and `not_applicable` |
| `unit` | unit code | catalogue | required for scalars with a unit |
| `precision` | `exact`, `approximate`, `range` (with bounds) | proposer | approximate is never promoted to exact without a new version and a source |
| `status` | see section 3 | see section 5 | |
| `review` | `unreviewed`, `reviewed`, `rejected` | person | platform proposals start `unreviewed` |
| `supplier` | role | catalogue, editable | who must provide or confirm: client, surveyor, structural engineer, geotechnical engineer, utility, other |
| `source` | structured | creation, then frozen | for `given` and `observed`: received file id, place (page, sheet and cell, photo, clause); for `measured`: method, instrument, who, date; for `derived`: run id or rule id and key; for `decided`: decision id |
| `owner_discipline` | discipline | catalogue | exactly one |
| `custodian` | role | catalogue | required when the source is external |
| `recorded_by`, `recorded_at` | actor, time | platform | |
| `supersedes` | `fact_id` and version | platform | the version replaced |
| `links` | request, assumption, decision, risk, change ids | platform | |
| `consumers` | disciplines | derived | from intake sets and runs |
| `used_by` | runs, documents | derived | the versions used |
| `conflict` | flag and counterpart | derived | see section 4 |
| `acknowledgments` | per consumer and version | interface facts only | open point: columns or linked rows |
| `pair` | key of the other side | interface facts only | requirement and provision pairs |

## 3. Statuses
| Status | Meaning | Where the value is authoritative |
|---|---|---|
| `unknown` | needed and not available; the row exists with no value | none; it is what blocks |
| `given` | stated by the client or a third party | the register, with the source file |
| `observed` | seen, not measured; qualitative or approximate (a photo) | the register |
| `measured` | taken with an instrument or survey, with method | the register or the dataset it points to |
| `derived` | computed from other facts by an engine or deduced by a rule | the engine run or rule; the register holds a pointer and a displayed copy |
| `assumed` | adopted without evidence | the register; the assumptions register holds the reason, confidence and closure plan |
| `decided` | set by a decision gate or a design choice | the register, linked to the decision |
| `not_applicable` | does not apply, with the reason | the register |

**Strength order** used for readiness (strongest first): `measured` and reviewed `given`; `derived`; `decided`; `observed` and `assumed`; `unknown`. A discipline names, per fact key, the **minimum status** it accepts (for example, member sizes for a structural capacity check: `measured`).

## 4. Conditions and checks (derived, never edited)
- **Conflict:** two active rows of the same key with different values, or a requirement and provision pair where the provision falls short. A conflicted key is never used for readiness until resolved.
- **Stale:** a fact whose source is superseded (a new version of the received file).
- **Provisional:** `review = unreviewed`.
- **Orphan:** a fact without a catalogue key or without an owner discipline.
- **Missing owner or custodian:** the catalogue check fails when a key has zero or two owners, or an external source has no custodian.

## 5. Lifecycle and transitions
| From | To | Event | Who |
|---|---|---|---|
| (none) | `unknown` | a discipline, study or rule needs the key | platform (Discovery) |
| `unknown` | `given`, `observed`, `measured` | a received file or a measurement provides it | platform proposes; a person reviews |
| `unknown` | `assumed` | the owner adopts a value without evidence; an assumption row is created | engineer of record |
| `unknown` | `derived` | an engine or rule computes it | platform |
| `assumed` | `given`, `measured` | the assumption is closed by evidence; the assumption row closes | engineer |
| any | `not_applicable` | the owner states it does not apply, with a reason | engineer |
| any | `decided` | a decision gate sets it | decision authority |
| any active | new version of any status | the value, status or source changes | owner discipline, with a reason and a change reference |
| any | `rejected` review | a person rejects a proposal | engineer |
Rules: no transition deletes a version; a change of value always creates a new version; `derived` values are written only by the platform; a `given` or `measured` value is changed by a new version with a new source, never edited in place.

## 6. Datasets
A fact of kind `dataset` has `value` = file id and hash in `01_inputs`, plus a schema name that says how the file is read (for example a survey point table). It carries the same status, source and version rules. A new version of the file is a new version of the fact.

## 7. Relationship to the registers
| Register | Link |
|---|---|
| Information requests | a request targets one or more keys; an answer fills the fact and closes the request |
| Assumptions | holds reason, confidence and closure plan; the value stays in the fact |
| Risks | a risk lists the fact ids it depends on; opened by unknown, assumed or conflicted facts |
| Decision log | a gate depends on a set of facts; its outcome can set a `decided` fact |
| Changes | a new fact version opens a change; its impact list comes from `used_by` |
| Documents | each issued revision lists the fact versions it used |
| Received files | the source of every `given` and `observed` fact |

## 8. Relationship to Discovery and the disciplines
- Discovery reads the fact register, applies the rules, and **proposes** rows (`given`, `observed`) with their source; it records what is needed as `unknown`. It never invents a value.
- The Discovery Report is a **snapshot**: facts quoted by id and version, with the register version and hash.
- Each discipline publishes an **intake set**: for each key the minimum status, and whether the key is needed to prepare or to calculate. **Readiness:** Ready when every required key is present at the minimum status, reviewed and not conflicted; Partially Ready when the keys needed to prepare are present but some needed to calculate are missing, provisional or conflicted; Blocked otherwise.
- Disciplines produce facts (an inspection yields `measured` member data; an engine yields `derived` values) which enter through review.
- Engines are pure: the platform resolves facts into arguments and records which versions were used.

## 9. Interface facts
A fact whose consumers include a discipline other than the owner. Additional fields: producer, consumers, per-consumer acknowledgment per version, pair relation, custodian. Hold points batch acknowledgments (ADR-0049).

## 10. Snapshots and reproducibility
A snapshot carries the register version and a hash over the rows quoted. Every run records the fact versions it used (ADR-0050). Documents quote facts by id and version.

## 11. Invariants (testable)
1. Every row has a key in the catalogue or a project key.
2. Every key has exactly one owner discipline; every external source has a custodian.
3. At most one active row per key unless a conflict is flagged.
4. A version is never edited or removed.
5. A `derived` value equals the value of the run or rule it points to.
6. An `assumed` fact has exactly one open assumption row; closing it creates a new version.
7. A fact needed by a Ready discipline is `reviewed`, not conflicted, and at or above the minimum status.
8. No default values: a missing fact is `unknown`.

## 12. Worked examples
| id | key | value | status | review | note |
|---|---|---|---|---|---|
| F-0001 | structure.length | about 134 m | given, approximate | reviewed | client brief |
| F-0003 | structure.support_spacing | 4 m | given | reviewed | |
| F-0004 | structure.support_lines | 34 to 35 | derived | reviewed | from F-0001 and F-0003 |
| F-0005 | structure.member_size | no value | unknown | | blocking; supplier structural engineer |
| F-0006 | structure.condition | corrosion at bases | observed | unreviewed | from photos |
| F-0008 | source.breaker_rating | 1250 A and 630 A | given, two active rows | | conflict; supplier client |
| F-0009 | route.use_of_existing_structure | no, until answered | assumed | reviewed | assumption A3; closes at gate G-rack |

## 13. Open points (decisions for the owner, see `OWNER_DECISIONS.md`)
Whether `decided` is a status or a separate record; acknowledgment form for interface facts; pair modelling (one key with two sides or two linked keys); granularity rules for datasets; the register technology (`REGISTER_TECHNOLOGY_SPIKE.md`); the content of the catalogue and the minimum statuses of each intake set.
