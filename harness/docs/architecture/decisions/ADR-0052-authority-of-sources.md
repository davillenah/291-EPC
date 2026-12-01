# ADR-0052: Sources have an authority rank; an explicit owner brief outranks inferred interpretations

Status: Proposed (DRAFT, 2026-12-01; not accepted). Depends on ADR-0045. Comes from BACKLOG item PVW-63 and lessons LL-0011, LL-0012 and LL-0020.

## Context
On the reference photovoltaic project a contradiction was raised from ambiguous tender wording (anti-islanding, injection and synchronisation clauses beside an off-grid brief). The model carried it as an owner question until the owner restated the project. Evidence also differs in weight: a test report or an as-built record says more than an isolated reference in a specification.

## Decision
1. Every fact records the **rank of its source**: (1) owner brief, (2) test and as-built evidence, (3) contract or specification stating the requirement directly, (4) drawings issued for construction, (5) drawings issued for verification, (6) photographs and measurements taken for the project, (7) ambiguous or indirect references, (8) inference by the platform.
2. A higher-ranked source closes a contradiction between lower-ranked ones; the closed contradiction stays in the register with the source that closed it. A contradiction between two sources of the same rank stays open.
3. An inferred interpretation never outranks a statement; a clause that conflicts with an explicit brief becomes `not_applicable` or a requirement for contractors, with the reason recorded.
4. A missing fact is classified (given, not applicable, derived, obtainable, external, owner required) before it is asked; the owner is asked only for objectives, scope, acceptance, priorities and authorization.
5. Discovery supports engineering; it never replaces the engineering that obtains or derives a fact.

## Consequences
- The fact model gains a source-rank field and the register shows the closing source; the Discovery report headlines the number of owner blockers.
- Rules that raise contradictions consult the rank before asking.

## Alternatives considered
- Treat all sources equally and ask the owner each time: raises avoidable questions and hides the weight of evidence.

## Compatibility and rollback
Additive: a new field and a new ordering rule; nothing existing changes until accepted.

## Open points for the owner
Acceptance; the exact ranking order; whether ranks 2 and 3 should be swapped for a contract that is itself under review.
