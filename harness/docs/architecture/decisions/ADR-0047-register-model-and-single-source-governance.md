# ADR-0047: Registers are the primary project state; documents are snapshots; judgement has an authored source

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted). Depends on ADR-0045 and ADR-0046. Related: ADR-0048, ADR-0050. Technology evidence: `docs/governance/phase_0/REGISTER_TECHNOLOGY_SPIKE.md`.

## Context
The exercises showed that the real project is the registers; documents are snapshots at a moment. The Harness has no project-wide registers (the shared engines `risk`, `cost`, `pmo`, `field` and `commissioning` are README-only); state lives in `master_project_state.json`, manifests and findings.

## Decision
1. `12_registers/` holds the **living, authoritative** project state, kept for the whole life of the project: document, transmittal, information request, assumptions, risk, decision log, change, received files and the fact register (ADR-0046).
2. **Reports and Discovery outputs are snapshots** of the registers at a point in time (register version and hash). Engineering may also emit snapshots. The authoritative version is always in `12_registers/`.
3. **Single source.** A datum exists in one authoritative place. The platform may cache, audit and derive from it; it does not keep a second authoritative copy. What a person reads, edits or decides lives in a visible register and the platform reads it from there.
4. **Authority per column.** A register mixes: authoritative columns (set by people), generated columns (set by the platform at an event, never edited by hand: status, revision, hash), derived columns (computed from other registers: issued in, used by) and free columns (notes). Every row has a stable id.
5. **Audit of edits.** Every change to a register by a person or the platform is traceable (who, what, when).
6. **Views, not copies.** Navigation by question (what is current, open, changed) uses saved filtered views generated from the one register file.
7. **Engineering judgement has an authored source.** Reports contain objective facts (generated) and engineering judgement (human). Engineers never edit generated reports; judgement is authored in an explicit source with author, version and date, and inserted into the generated deliverable. Regenerating keeps the authored text; a hand edit of a generated file is detectable.
8. **Technology.** The user-facing register is authoritative (owner decision). Its technical form (the spreadsheet as the live store, with row ids, protected columns, validation on read and a concurrent-edit rule, or a spreadsheet surface over structured data) is decided with the evidence of the Phase 0 spike before any register is built.

## Consequences
- A generic register component is built once (Phase 2) and instanced per register; the Discovery lists (requests, assumptions, risks, decisions) become rows, not documents.
- Document status lives in the document register; folder position (`_superseded/`) must agree with it, and a disagreement is an error.
- Generated documents gain a place for authored blocks.

## Alternatives considered
Documents as the primary state with registers as indexes: breaks down at scale (duplicated status, no stable ids); the exercises showed the reverse.

## Compatibility and rollback
Additive. Existing state files remain; registers are new. Rollback: disable by flag.

## Open points for the owner
The register technology recommendation of the spike; where authored judgement is entered (a file per document, a register of authored blocks, or an annex per report).
