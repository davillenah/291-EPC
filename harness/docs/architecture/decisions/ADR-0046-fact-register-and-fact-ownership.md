# ADR-0046: The fact register is the authoritative home of facts; every fact key has one owner

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted). Depends on ADR-0045. Related: ADR-0047, ADR-0049, ADR-0050. Formal definition: `docs/governance/phase_0/FACT_MODEL_SPEC.md`.

## Context
Facts are the unit Discovery follows, but they had no home. Assumptions, questions, risks and decisions each got a register in the exercises; facts (known, measured, derived, assumed, unknown) did not. Today inputs are JSON documents per engine with no status, source or owner per datum. The single-source analysis (D1) and the owner decision "Discovery cannot depend on hidden data if facts are first-class objects" require one visible authoritative source.

## Decision
1. **The Fact Register** (`12_registers/fact_register`) is the single authoritative home of facts: known, measured, observed, derived, assumed, decided, unknown and not applicable values.
2. A fact is a **value, statement or reference to data that an engineering decision depends on**. A table of many values (survey points, load list) is a dataset in `01_inputs`; the register holds one fact that points to it with file and hash.
3. A fact row has a stable id, a **version**, a catalogue key, value, unit, precision, status, review state, supplier, source, links and derived columns. A change of value is **always a new version**; earlier versions are kept, never overwritten.
4. **Statuses:** `unknown`, `given`, `observed`, `measured`, `derived`, `assumed`, `decided`, `not_applicable`. Conflict is a derived condition (two active facts of one key disagree), not a status. A discipline states the minimum status it accepts for each fact it needs.
5. **Derived facts** hold their value in the engine run or rule that produced them; the register holds a pointer and a displayed copy. **Assumed facts** hold their value in the register; the assumptions register holds the reason, confidence and closure plan, never a second value.
6. **Single owner per key.** One discipline is accountable for each fact key and alone issues new versions. A concept shared by two disciplines is split into separate keys with separate owners and a mapping fact. An external source (utility, vendor) never owns a fact: an internal **custodian** is named.
7. **Platform-proposed facts** (read from received files) enter as `Unreviewed` and count as provisional until a person reviews them. Provisional facts can make a discipline Partially Ready, never Ready.
8. Documents and Discovery outputs show **snapshots** of the register, carrying the register version and hash.
9. Hidden project data may cache, audit and derive; it never holds a second authoritative copy.

## Consequences
- Inputs of the current flow (immutable, hashed) are produced from confirmed facts at the design-basis gate for new projects; legacy projects keep their inputs as the source until migration (ADR-0048).
- The fact catalogue (keys, owners, units, minimum statuses) is data owned jointly with the owner; its first draft is in Phase 0.
- Reproducibility (ADR-0050) records the fact versions each run used.
- Interface governance (ADR-0049) is built on facts with two or more disciplines.

## Alternatives considered
- Facts only in hidden project data: violates the visibility principle and the single-source rule.
- Facts as part of the assumptions register: confuses a value with the reason for adopting it.

## Compatibility and rollback
Additive (a new register). Rollback: disable the component by flag; the existing inputs remain the source for the current flow.

## Open points for the owner
Whether `decided` is a status or a separate kind of record (proposed: a status linked to the decision); granularity rules (proposed: a decision-level unit, datasets for tables); the technology of the register (ADR-0047).
