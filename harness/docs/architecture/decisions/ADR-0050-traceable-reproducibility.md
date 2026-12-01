# ADR-0050: Every issued file is traceable to its facts, inputs, engine and norm versions

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted). Depends on ADR-0046, ADR-0047 and ADR-0048.

## Context
An issued revision is a record. Today the Harness hashes inputs, records the engines and the normative profile in the manifest, keeps run input signatures (`run_inputs.json`) and an audit trail. It does not record which fact versions a run used (facts are new), nor can it say whether a past revision can be rebuilt.

## Decision
1. **Requirement:** from any issued file the platform lists the **issued file hash, the fact versions used, the hashes of the input files, the engine version and the norm record version**. This is a requirement of the model whether or not regeneration is built.
2. The chain is held in the run record and shown in the document register and in the transmittal row.
3. The **issued file is the record.** Regenerating it later is a check, not the record: the platform rebuilds the revision and compares the hash, or names which input is missing.
4. **Whether the platform keeps enough to regenerate** is a stated capability with a retention policy (how long, where, how much). The data is held outside the user-facing folder tree.
5. A norm value stays `pending review` until a person approves it; the traceability records the version of the norm record used, including its review status.

## Consequences
- Run records gain fields (Phase 4); registers gain the chain columns (derived).
- Impact propagation (ADR-0049) rests on these links.
- Regeneration and retention volume are decisions of Phase 7; the requirement applies from Phase 4.

## Alternatives considered
Relying on the frozen file only: loses the ability to explain a past number or to prove a rebuild.

## Compatibility and rollback
Additive fields; version 1 projects ignore them. Rollback: the fields are ignored.

## Open points for the owner
Retention policy (duration, storage); whether a rebuild must be byte-identical or only equal in content.
