# ADR-0054: Project definition, tranche 1 (Definition, Unknown, connection type, structural intent)

Status: accepted (owner decision, 2026-12-02). Implementation: **tranche 1 implemented** (slices S1 to S8, merged to `dev` on 2026-12-02, opt-in per project); acceptance pending: the repeat of Project 02 as `sim-019`. Builds on ADR-0045 (Engineering Discovery, still `Proposed`), ADR-0012 (one source of truth per datum) and ADR-0035 (run modes). Specification: `docs/PROJECT_CREATION_WORKFLOW.md`. Rules for the simulation that tests it: `docs/SIMULATION_RULES.md`. Backlog: `DFN-01` to `DFN-12`.

## Context

An end-user simulation of project creation (Project 02, 2026-12-02, a fictional warehouse roof) showed that the platform creates and runs a project but does not understand what the user does not know. A user who declared the roof structure and the wind basis unknown received a feasible result and 38 deliverables with no explicit statement that the structure was not evaluated (G-06). The form had no way to say "I do not know" (G-03), no connection type (G-04), and the run started as soon as the form was sent (G-11). The engines are not the bottleneck; the layer between the user and the engineering is.

## Decision

1. **OD-4, who approves before engineering.** The requester approves objectives, scope, assumptions and strategy; the engineer of record takes note. The approval never covers norms, results or calculations, and is never given by an agent. (The approval gate itself is deferred, see 2; this fixes what it will mean.)
2. **OD-8, scope.** Only tranche 1 is authorised: the Definition state, "I do not know", the connection type and the structural intent. **Deferred, not authorised:** project registry and linking an existing folder, the fact register as a component, Discovery, the Project Execution Proposal, the approval gate before engineering, the technical table of agents.
3. **OD-9, D24.** An unknown earthing scheme or short-circuit level is allowed at creation and **blocks `approve` and `issue`**, as unverified norm records do (D21). It is never filled with a default. For an off-grid plant they are `Not applicable` and the bus data are asked. The D24 text in BACKLOG HRN-64 and HRN-70 is not edited; both items carry a note.
4. **OD-10.** Any field may be `Unknown`, except the identification of the project (code, client, language, site) and what the pipeline cannot start without (for PV: mode and coordinates).
5. **OD-11.** The new flow is opt-in per project until the exit criterion of the root `CLAUDE.md` is met; then it becomes the default.
6. **OD-12.** A new RACI role `requester`, whose only new permission is `complete_definition`. The engineer of record keeps `approve` and `issue`.
7. **OD-13.** One list of workflow states in the code (today `workflow/machine.py` and `electrical_lv/store.py` each hold one), done as part of building tranche 1.
8. **OD-14, accepted gaps for the exit criterion.** G-01 and G-10 as deferred by decision 2; G-05 as closed only by Discovery; G-08 as a separate item.
9. **OD-15.** The connection type is recorded, printed and used to gate the form; it changes no calculation in tranche 1.
10. **Structural intent default (owner, 2026-12-02):** analysis only, informational, project may continue. Structural analysis is not structural approval: three separate results (project, structural analysis, structural approval); Harness never approves.
11. **Discovery is the source of truth;** the proposal is a client-facing view of it, never a second source.
12. **The structural status does not block the PV study (owner clarification, 2026-12-02).** `Structural approval: NOT EVALUATED` stays an objective technical status, but with the intent analysis only or no structural analysis it neither blocks nor makes infeasible the PV project: the PV study may be completed, issued and considered valid as a PV study while the approval stays pending (`NOT EVALUATED` or `EXTERNAL ENGINEER REQUIRED`), provided the status is stated clearly in the deliverables. The purpose of the structural intent is to stop a PV result from being read as a structural approval, never to stop PV engineering. A structural input that is unknown is a note, never a major finding; only an unknown D24 item (earthing scheme or short-circuit level) is a major finding.
13. **OD-16 = NO (owner, 2026-12-02).** A package cannot be declared "Approved for Construction" while the structural approval that the project scope requires is pending. The PV study can still be issued, approved, used and considered complete within its scope. The deliverables show the two statuses side by side, for example `PV study: Approved` and `Structural approval: NOT EVALUATED`, so that nothing suggests a structural approval that was never issued.

## Consequences

- A state `definition` before `intake_done`, with new transitions; a project created the old way still goes `init -> intake_done`.
- The existing `feasible` flag keeps its meaning; the new status lines are added beside it. Golden files never change; any change to `feasible` is a separate decision.
- The three results are reported separately; a result with an unknown structure says so on the cover, the summary and the design basis.
- Harness stays in the validation phase: it is not ready for the first real PV project until the five-point exit criterion of the root `CLAUDE.md` ("Project definition") is met: this PR merged, tranche 1 implemented, the Project 01 benchmark intact, `sim-019` executed and approved against the acceptance criteria of tranche 1. The gaps listed in `docs/PROJECT_CREATION_WORKFLOW.md` are the record of what the acceptance criteria check, not additional exit requirements.

## What does not change

The 12-stage pipeline, the engines, the goldens, norm records and their review, D15, D26, D21, the edit and production modes, `epc init` and `epc run` as commands, and the rule that agents write no number by hand.

## Amendment (owner, 2026-12-13)

- **Earthing scheme default.** An earthing scheme the person does not give, or marks unknown, is **TT**. The profile records its origin (`supply.earthing_origin`) and the design basis prints it. It is not applied to an off-grid plant (the field stays not applicable). The short-circuit level still has no default; points 3 and 8 keep applying to it.
- **Storage questions.** An off-grid or hybrid plant is asked the daily consumption, the peak power and the days of autonomy. Storage is not sized; the array study runs only when the person asks for it, with a major finding.
- **Unit of the structure data.** The person says whether weight, supports and pile data are per table or for the whole plant; wind is computed on the same unit. No standard clause fixing that unit has been read (pending review).
