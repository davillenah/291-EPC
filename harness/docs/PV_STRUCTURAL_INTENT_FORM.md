# Structural intent form of a PV project (approved direction, 2026-12-02)

Status: direction approved by the owner on 2026-12-02; **the smallest part is implemented** by tranche 1 (backlog `DFN-05`); the rest waits (backlog STR-11). STR-01 resumes only after the repository is stabilised (NORM-02, hygiene, release readiness) and then follows this form and `PV_STRUCTURES_ENGINEERING_WORKFLOW.md`. Tranche 1 of the project definition (ADR-0054, `docs/PROJECT_CREATION_WORKFLOW.md`) takes the smallest part of this form: the scope and responsibility questions as mandatory, the default below, the three separate results and the status line on the cover, the summary and the design basis; it is documented, not implemented. The pre-engineering stop ("project must stop until approval exists") and the external decision record stay deferred.

## Principle

**Structural analysis is not structural approval.** Harness computes, evaluates, reports, traces and documents. Harness never approves, certifies or assumes professional responsibility: a responsible engineer does. A PV project does not stop or degrade because that approval has not happened yet.

## Three independent results

| Result | Values | Set by |
|---|---|---|
| **Project status** | APPROVED, REJECTED, PENDING | the pipeline and the project's own reviews |
| **Structural analysis** | PASS, FAIL, NOT REQUESTED | the structures engine (loads, reactions, required ballast, stability checks) |
| **Structural approval** | NOT REQUESTED, NOT EVALUATED, EXTERNAL REVIEW REQUIRED, PENDING REVIEW, APPROVED, REJECTED | a person; never the engine |

Today one `feasible` flag mixes the three: stability checks that fail on provisional inputs turn the whole project into `feasible = false`. They are split.

## The form

A Markdown file `inputs/structural_intent.md`, ticked with `[x]` like the goal file. Labels in English and Spanish. An unanswered section reads as unknown and Harness asks. The sections are the owner-approved ones:

1. **Structural scope** (choose one): no structural analysis; analysis only; structural approval required.
2. **Approval responsibility** (only when approval is required; choose one): external engineer; internal engineer; **Harness workflow record**, which means *approval documented in Harness*, never *approval decided by Harness*.
3. **Structure type** (one or more): rooftop, ground mount, carport, existing steel structure, tracker, other.
4. **Available engineering inputs** (tick what exists): module mass; support structure mass; wind basis; net pressure coefficients; foundation data; soil data; anchorage data; friction data; safety factors. What is not ticked is not available.
5. **Structural responsibility**: who supplies the inputs and who approves (client, EPC, external structural engineer, owner engineer, unknown).
6. **Approval gate**: effect on the project result (structural feasibility may affect project feasibility, or is informational only) and flow (the project may proceed without structural approval, or must stop until approval exists).
7. **Known provisional inputs**: ticks for the values the engineer already knows are placeholders or unconfirmed. Harness adds, on its own, every input it had to assume (a named, dated assumption, see the specification section 4.3); the declared and the detected lists are shown as one.
8. **Engineering notes**: **free text with no structure and no validation**, like the goal file: client instructions, assumptions, scope exclusions, responsibility splits, engineering concerns, special conditions, anything else. Harness reads it as context, quotes it in the design basis and never interprets it as a tick.

## Default when the form is missing

**Analysis only, informational, project may continue.** Harness calculates; it does not block.

## Behaviour (to implement under STR-11)

| Answer | What Harness does |
|---|---|
| No structural analysis | Wind and structure stages skipped; approval `NOT REQUESTED`. |
| Analysis only | Analysis runs and its numbers are issued as informative; approval `NOT EVALUATED`, or `EXTERNAL REVIEW REQUIRED` when the approver is external. Failing stability checks become a note, not a major finding, and do not change the project status. |
| Approval required, external | Analysis runs; approval `PENDING REVIEW`; the hand-over list for the structural engineer (loads, reactions per support, required ballast or pile capacity, sensitivity, provisional inputs); the decision is an external decision record (PVW-42). |
| Approval required, internal or Harness workflow record | Analysis runs; the responsible engineer's approval is recorded in Harness through gate G-STR; it cannot be recorded as APPROVED while a provisional input remains. |
| Informational and may proceed | The project completes; the structural status is printed on the cover and on every structural page. |
| May affect feasibility | The structural verdict enters the project status. |
| Must stop until approval exists | The pipeline stops before the issue stage with the reason `structural approval missing`; analysis outputs are kept. |
| Contradictory answers (for example approval by the Harness workflow record with an external approver) | Reported, never resolved silently. |

The answers become facts of the structural discipline (`structure.scope`, `structure.approver`, `structure.inputs_available`, `structure.effect_on_project`, `structure.flow`), proposed under STR-03 and approved by the owner before they enter the catalogue.

## What a project says when the structure is not approved

On the cover, in the design basis and on each structural page, in the language of the project: `Structural approval: NOT EVALUATED` / `EXTERNAL REVIEW REQUIRED` / `PENDING REVIEW`; never `feasible`, never `approved`. Project 01 today: reproducible; structural analysis computed (FAIL with the provisional anchorage); structural approval NOT EVALUATED.

## Tranche 1 (owner decisions, 2026-12-02; ADR-0054)

Decided: the split into three independent results (project, structural analysis, structural approval); the scope and the responsibility as the mandatory questions; the default when the form is missing (analysis only, informational, project may continue); Harness never approves, the engineer of record or an external engineer does. Still open: whether the same form applies to disciplines other than PV.

Clarification (owner, 2026-12-02): `Structural approval: NOT EVALUATED` is an objective status and is not a block of the PV study. With the intent analysis only or no structural analysis, the PV study may be completed, issued and considered valid while the approval stays `NOT EVALUATED` or `EXTERNAL ENGINEER REQUIRED`, provided the deliverables state the status clearly. The form exists to stop a PV result from being read as a structural approval, never to stop PV engineering. A package cannot be declared "Approved for Construction" while the structural approval that the scope requires is pending (owner, OD-16 = NO); the PV study can still be issued, approved and used within its scope, and the deliverables show `PV study: Approved` beside `Structural approval: NOT EVALUATED`.

Tranche 1 adds one line on the cover, the summary, the design basis and each structural page: `Structural analysis: <state>` and `Structural approval: NOT REQUESTED / NOT EVALUATED / EXTERNAL ENGINEER REQUIRED`. The existing `feasible` flag keeps its meaning; the new lines are added beside it. Backlog: `DFN-05` and `STR-11`.
