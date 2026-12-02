# Project creation workflow

Status: **approved line of reference** (owner decisions, 2026-12-02). Tranche 1 is **implemented** (slices S1 to S8, merged to `dev`, opt-in per project) and waits for its acceptance: the repeat of Project 02 as `sim-019` (section 6). The decisions are recorded in ADR-0054; this document holds the specification and the target. Backlog: `DFN-01` to `DFN-12`.

Principle (owner, 2026-12-02): a project begins with understanding, not engineering. Source of truth: `facts -> Discovery Report -> Project Execution Proposal`. The proposal is a client-facing **view** of Discovery, never a second source (ADR-0012).

## 1. Why

A simulation of project creation (Project 02, a fictional warehouse roof, 2026-12-02) showed that the platform creates and runs a project well, but does not understand what the user does not know. A user who said that the roof structure and the wind basis were unknown received a feasible result and 38 deliverables with no explicit statement that the structure was not evaluated (G-06). The gaps found are listed in section 5 with their backlog items.

## 2. Today (verified on `main` b3e3712)

- `epc init` creates a project from the guided-form answers, in a new or empty folder, in state `init`. The landing page builds the answers, the loads and the engine inputs from the form; the CLI needs the caller to supply the three files.
- `epc run` walks the workflow itself through `complete_intake` and `start_run`: there is no pause between creating a project and running it.
- Lifecycle: `init -> intake_done -> running -> draft_ready -> in_review -> corrected -> approved -> issued`.
- Absent: a registry of projects, linking an existing folder, a state where the system waits for the user, any classification of missing facts, Discovery, a proposal, an approval before the run.

## 3. Tranche 1 specification (implemented, opt-in)

What was built, where it differs from the text below, and what is not there (2026-12-02):

- The new flow is opt-in: a project is of the new flow when its answers carry `definition.flow = definition`. Any other project is untouched.
- `epc definition open|complete|reopen` (and three MCP tools) change the state; there is no `epc definition check`: the whole-form check is the page check (`/api/check`), and `/api/ready` checks again, has the requester complete the definition and starts the run.
- "I do not know" is the list `definition.unknown`; the page has no per-field switch yet. A D24 datum that is Unknown, or that an off-grid plant does not give, leaves the board calculation not run (stages 5 to 8, the board diagrams and the board documents are `not_available`); the plant, the PV and structure memoranda and the design basis are still made.
- The structural status lines open every rendered document and the cover; the PV study status on the cover follows the review. The status words other than NOT REQUESTED, NOT EVALUATED and EXTERNAL ENGINEER REQUIRED are never set by the code.
- Not built, as decided: Discovery, the proposal, the approval gate before engineering, the registry, the fact register, the technical table.

Text of the specification:

### 3.1 Definition state

| Item | Specification |
|---|---|
| States | New state `definition` before `intake_done`: `init -> definition -> intake_done -> running ...`. A project created the old way may still go `init -> intake_done`; the new flow is **opt-in per project** until the exit criterion (section 6) is met |
| Transitions | `open_definition` (`init` to `definition`), `complete_definition` (`definition` to `intake_done`), `reopen_definition` (`intake_done` to `definition`, only before the first run). Names are proposals |
| Who | `open_definition`: orchestrator or engineer. `complete_definition`: the new RACI role `requester` (its only new permission). Approving, signing and issuing stay with the engineer of record |
| `epc run` in `definition` | Refused with a stable code and the reason that the project is being defined |
| The user can | Save partial answers, add files, mark sections, leave and come back; each save is an audit event with a form version |
| Completeness check | One answer for the whole form: every required field of every discipline, every incomplete group (wind plus structure, DC cable triple, pile, lateral, station and pad pairs) and every field the backend requires but the form marks optional. Grouped, in the user's words, in English and Spanish |
| Message on opening | "Please complete the form and let me know when you are done. If you cannot complete every section, do not worry: we will review the missing information together and decide what can be derived, estimated or obtained later." (and its Spanish text) |
| Touch points | The workflow state machine and the permission triggers; the API entry messages; the state list kept in the electrical store (two copies exist today, to become one); the landing form, its check and submit; the intake answers schema |
| Not touched | The 12 stages, the engines, the goldens, norm records, D21, D15, D26, the run modes |

### 3.2 "I do not know"

| Item | Specification |
|---|---|
| States | `Provided`, `Unknown (to be obtained)`, `Not applicable`, stored with the answers, never as a typed fake value |
| Which fields | Any, except the identification of the project (code, client, language, site) and what the pipeline cannot start without (for PV: mode and coordinates) |
| Effect on the run | An unknown does not stop the run and fills nothing. It becomes a finding (a note by default; a major finding only where the unknown is a D24 item; an unknown structural input is a note, see 3.5), a line in the project summary and the design basis, and a **block on `approve` and `issue`** while a D24 item stays unknown, as unverified norm records block today (D21) |
| D24 | An unknown earthing scheme or short-circuit level is allowed at creation and blocks approval; for an off-grid plant they are `Not applicable` and the bus data are asked. This amends the effect of D24 (ADR-0054) |
| Never | A value for an unknown is never invented, estimated or defaulted by the platform. A person may type a named, dated, provisional assumption; it is labelled as such |

### 3.3 Connection type

`connection_type`: grid-tied, off-grid, hybrid. Required for PV, in the Project section. It gates the form (grid-tied and hybrid ask the supply questions; off-grid marks them not applicable and asks the bus data). In tranche 1 it is **recorded, printed in the summary and the design basis, and used to gate the form**; it changes no calculation.

### 3.4 Structural intent

Source: `PV_STRUCTURAL_INTENT_FORM.md`. Tranche 1 takes the smallest part that closes G-06.

| Item | Specification |
|---|---|
| Shown | In the form, as a short section after the structure data, for any plant with a structure |
| Mandatory questions | Scope: no structural analysis, analysis only, approval required. Who supplies the inputs and who approves (client, EPC, external structural engineer, owner engineer, unknown) |
| Optional | The list of available inputs, known provisional inputs, free engineering notes |
| Default if absent | Analysis only, informational, may proceed |
| Effect | One line on the cover, summary, design basis and each structural page: `Structural analysis: <state>` and `Structural approval: NOT REQUESTED / NOT EVALUATED / EXTERNAL ENGINEER REQUIRED`. Three separate results (project, structural analysis, structural approval); the existing `feasible` flag keeps its meaning and the new lines are added beside it. With scope "no analysis" the wind and structure stages are skipped and the summary says so |
| Deferred | "Project must stop until approval exists" (a pre-engineering gate), the external decision record, the provisional-input registry beyond the notes above |
| Rule | Harness never approves. Any status other than `NOT REQUESTED` and `NOT EVALUATED` is set by a person |

### 3.5 The structural status does not block the PV study

Owner clarification, 2026-12-02. `Structural approval: NOT EVALUATED` is an objective technical status and stays so while the real anchorage, foundation, soil and approved wind basis are missing. It is **not** a block of the photovoltaic study and **not** a statement that the PV project is infeasible. The purpose of the structural intent is never to stop PV engineering; it is to prevent a PV result from being read as a structural approval.

| Structural intent | What the PV project may do |
|---|---|
| No structural analysis | The PV study is produced in full; the wind and structure stages are skipped; the status line reads `NOT REQUESTED` |
| Analysis only (the default) | The PV study is produced in full; the structural analysis is produced as informative; failing structural checks on provisional inputs are notes, not major findings, and do not change the project result; the status line reads `NOT EVALUATED`, or `EXTERNAL ENGINEER REQUIRED` when an external engineer is named as approver |
| Approval required, by an external engineer | The PV study is produced in full; the status is `EXTERNAL ENGINEER REQUIRED` (then `PENDING EXTERNAL REVIEW`) with the hand-over list for that engineer |
| Approval required, within the Harness workflow | Deferred with the approval gate; no approval while any provisional structural input remains |

In every row the PV study may be completed, issued and considered valid as a PV study, provided the structural status is stated clearly in the deliverables: on the cover, the summary, the design basis and each structural page. The full PV scope stays available while the status is pending: the PV study, the electrical design, the energy yield and losses, the layout, the stringing, the protections, the electrical calculations, the calculation memoranda and the PV deliverables. The two are separated formally: PV engineering, and structural approval. Closing that separation is a main goal of tranche 1.

**Approved for construction (OD-16 = NO, owner, 2026-12-02).** A package cannot be declared "Approved for Construction" while the structural approval that the project scope requires stays pending. This is in addition to the D21 rule on unreviewed norm values. What is allowed is unchanged: the PV study can be issued, approved, used and considered complete within its scope. What must never happen is that the documentation leads a reader to believe that a structural approval exists when it was never issued.

The two statuses are shown side by side, each with its own value, for example `PV study: Approved` and `Structural approval: NOT EVALUATED`. The first is never read as the second, and the second is never presented as a failure of the first.

## 4. Target flow (deferred by the owner)

```text
Create or link the project -> form -> Definition -> facts -> Discovery
  -> Project Execution Proposal -> approval -> engineering -> deliverables
```

Only Definition, "I do not know", the connection type and the structural intent are authorised. Everything else here is the target, not scope, and needs a new decision: project registry and linking an existing folder (no existing folder is moved, copied or renamed; the folder stays the source of truth); the fact register and the classification of missing facts (given elsewhere, not applicable, derived by an engine, obtainable by the engineer, external party, owner required); Discovery; the proposal as a view of Discovery; the approval gate (the requester approves objectives, scope, assumptions and strategy, the engineer of record takes note; never norms, results or calculations; never an agent); the technical table of agents (at most five cheap agents, explicit roster, after Discovery and after engineering, every statement supported by facts, documents, norms or calculations or marked as a hypothesis).

## 5. Gaps found by Project 02

| Gap | What | Criticality | Closed by tranche 1 | Backlog |
|---|---|---|---|---|
| G-06 | Structure and wind unknown, result reads feasible | Critical | Yes | DFN-05, DFN-12, STR-11 |
| G-03 | No "I do not know" for the earthing scheme and short-circuit level | Critical | Yes | DFN-03 |
| G-04 | No connection type | Critical | Yes (recorded and gating) | DFN-04 |
| G-11 | The run starts as soon as the form is submitted | Critical | Yes | DFN-01 |
| G-02 | A check shows one discipline's problem at a time | High | Yes | DFN-02 |
| G-05 | No consumption, tariff or objective; the plant is what fills the roof | High | Partly; accepted: closed only by Discovery | PVW-108 |
| G-01 | Request words activate disciplines nobody asked for | Medium | No; accepted as deferred | DFN-09 |
| G-08 | Inverters that do not fit between rows, run reads feasible | Medium | No; a separate item | DFN-10 |
| G-10 | No project registry | Medium | No; accepted as deferred | DFN-11 |
| G-07, G-09, G-12 | Silent module and inverter choice; place typed three times; default mode of `main` is production | Low or info | No | none |

## 6. Exit criterion and acceptance for the repeat of Project 02

Harness is not ready for the first real PV project until the exit criterion is met. The official exit criterion (owner, 2026-12-02) is exactly these five points: (1) the documentation pull request is merged; (2) tranche 1 is implemented; (3) the Project 01 benchmark is intact; (4) `sim-019` is executed; (5) `sim-019` is approved against the acceptance criteria of tranche 1. Nothing else is an exit criterion: Discovery, NORM-01, `PVW-99` to `PVW-104` and the other deferred programs are not. The only question `sim-019` answers is whether Harness can run a PV project correctly using the new flow. The repeat of Project 02 runs as `sim-019` under `SIMULATION_RULES.md`. The sentence that may be said then, and not before, is in the root `CLAUDE.md`, section "Project definition".

Acceptance of the repetition (written before it runs):

1. The project stops in Definition and says so.
2. The user can mark earthing scheme, short-circuit level, roof structure and wind as unknown and is not made to type a value.
3. The user is asked the connection type.
4. The user is asked the structural intent.
5. One completeness answer lists everything missing.
6. When the run starts it carries the unknowns: findings, summary and design basis show them.
7. The cover and the summary state the structural analysis and the structural approval separately; approval reads NOT EVALUATED.
8. `approve` and `issue` refuse while a D24 item is unknown.
9. The Project 01 benchmark is unchanged: 55,619.162 kWh/year, 1485.555 kWh/kWp, 969.236 Pa, 1991.6 kg, 6 mm2, 0.856 %.
10. With the intent analysis only or no structural analysis, the PV study is produced and can be issued while the structural approval reads NOT EVALUATED or EXTERNAL ENGINEER REQUIRED; the status is on the cover and is never read as a block of the PV project.

## 7. Risks and what does not change

| Risk | Mitigation |
|---|---|
| "I do not know" becomes the easy way out | Unknowns show in the summary and cover; approve and issue are blocked while D24 items are unknown |
| The three-result split changes consumers of `feasible` | New fields beside `feasible`; goldens never change; changing `feasible` is a separate decision |
| Two flows diverge | One test per flow; the benchmark must stay identical |
| Amending D24 weakens a safety rule | The block moves from creation to approval, never to nothing |

Unchanged: the 12-stage pipeline, the engines, the goldens, norm records and their review, D15, D26, D21, the edit and production modes, `epc init` and `epc run` as commands, the landing page as the way a project is created, and the rule that agents write no number by hand.
