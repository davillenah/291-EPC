# ADR-0049: Interfaces between disciplines: ownership, approval and change propagation

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted). Depends on ADR-0046 and ADR-0047.

## Context
In a multidisciplinary project the problems come from shared facts and shared ownership, not from documents (civil and structures, structures and lightning, geotechnical and civil, MV and protection, fire detection and preaction, SCADA and electrical, utility and interconnection). The interface validation of 2026-11-30 found that the fact-centric model holds, with rules needed.

## Decision
1. An **interface fact** is a fact used by two or more disciplines. It is a filtered view of the fact register (more than one discipline in `disciplines`); whether interfaces get a register of their own is open.
2. **One owner per key** (ADR-0046). The producer may differ from the owner; consumers are derived. External sources have an internal custodian.
3. **Two shapes.** A shared value (produced once, used by others); a **requirement and provision pair** (one discipline states what it needs, another what it provides). A shortfall of a provision against a requirement sets a conflict on both keys until resolved.
4. **Approval workflow.** Proposed by the producer; reviewed by the owner; **acknowledged by each consumer, per version** (accept, or reject with a reason that opens an information request to the owner); frozen in batches at an interface hold point recorded in the decision log (which versions, accepted by whom). After a freeze, any change goes through the change workflow.
5. **Change workflow.** A new fact version opens one row in the change register with impact grouped by discipline and ranked by phase (not designed, designed, issued, ordered, built). Each consuming discipline answers in a fixed window: no impact, impact accepted, or counter-proposal. Disputes are resolved at a gate by the lead engineer, escalating to the project manager. Accepted impacts mark the affected documents "Under revision" and lead to revision B discipline by discipline. The new version is acknowledged again.
6. **Impact propagation** uses the links from each run and document to the fact versions it used. **Circular dependencies** (structures and civil, earthing and lightning) iterate with a recorded limit and a hold point; a loop never runs silently.
7. A decision can set a fact (a fact with status `decided` linked to the decision), so design choices propagate like values.

## Consequences
- The fact register gains per-consumer acknowledgment (columns or a linked list: open), producer and consumer links, pair relation and custodian.
- Impact needs the phase of each affected item, so a change to something already ordered or built is visible as such.
- Approval load is batched by interface pair; about 400 acknowledgments are expected in a large project (an estimate from the exercise).

## Alternatives considered
A separate interface register from the start; deferred until the filtered view proves insufficient.

## Compatibility and rollback
Additive and last in the sequence (Phase 6). Rollback: feature flag.

## Open points for the owner
Acknowledgment form (columns or rows); pairs as one key with two sides or two linked keys; the iteration limit; whether an interface register is separate.
