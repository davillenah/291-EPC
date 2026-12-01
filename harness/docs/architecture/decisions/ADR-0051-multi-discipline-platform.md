# ADR-0051: The platform serves several disciplines through one discipline interface (resolves FDA-20)

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted). Depends on ADR-0045. Resolves BACKLOG item FDA-20 once accepted.

## Context
The project store, `run`, review, `approve`, `issue`, the CLI and the MCP tools import `disciplines.electrical_lv` in 18 places: the platform serves one discipline. The fire detection discipline has its own self-contained pipeline with no platform store; its documents (FDA-21) do not go through the same flow. Discovery presumes a platform that starts the pipelines of the disciplines in scope.

## Decision
1. The platform talks to disciplines through **one discipline interface** (a contract): initialise a project, declare the **intake set**, run its stages, report its documents and findings. The store, run, review, workflow and issue machinery are discipline-agnostic.
2. The decoupling is done **first, alone, with no change in behaviour** (Phase 4a): the electrical LV reference projects must produce byte-identical outputs before and after; characterization tests and goldens stay unchanged.
3. A second discipline (fire detection) is attached through the same interface as the proof.
4. Facts reach disciplines through the platform: it resolves confirmed facts into the inputs of the engines, passes them as arguments (engines fetch nothing, ADR-0038), and records the fact versions used (ADR-0050). Disciplines also produce facts, which enter through review.
5. The workflow machine keeps its states and guards (`approve` and `issue` for the engineer of record, the D2 rule, segregation of duties); Discovery adds the `discovery` state and gates beside them.

## Consequences
- The 18 coupling sites are inventoried and covered by characterization before any change (Phase 4a).
- The decoupling is its own release with its own revert; nothing else rides on it.
- The existing documents of the PV and fire work gain a place in the flow (FDA-21).

## Alternatives considered
- Duplicate the store per discipline: duplicates the review and issue machinery and the single source.
- Do the decoupling together with Discovery: makes a behaviour change impossible to verify.

## Compatibility and rollback
High-risk refactor of the core product; isolated, reversible by revert; reference runs identical is its acceptance. 

## Open points for the owner
The contract shape of a discipline (reviewed in Phase 4a); the order of disciplines attached after the first two.
