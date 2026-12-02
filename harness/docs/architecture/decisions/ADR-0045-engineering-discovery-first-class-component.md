# ADR-0045: Engineering Discovery is a first-class component and the entry point of the platform

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted; the owner reviews it). Builds on ADR-0012 (single source of truth), ADR-0038 and ADR-0042 (engines are called functions), ADR-0053 (single source preservation). Related drafts: ADR-0046, ADR-0047, ADR-0051.

## Context
The platform starts today at intake: a guided form (`/init`, `intake_answers`) written for one discipline (low voltage). A discipline cannot discover that another is needed, cannot say what the client has not told, and cannot refuse to start for lack of a fact beyond the supply data (rule D24). The validation exercises of 2026-11-30 (a non-photovoltaic feeder project, an existing structure with a photovoltaic objective, a full EPC project) showed that what a project needs is determined by its **facts**, not by its type, and that the missing piece is a stage before the disciplines. The owner's principle: the project is a collection of facts; engineering is the controlled transformation of those facts into studies, calculations, decisions, documents and deliverables.

## Decision
1. **Engineering Discovery** becomes a first-class architectural component and the future entry point of the platform, ahead of every discipline.
2. Its purpose is to determine **what must be known before engineering decisions can be made**. Classifying the project is one of its outputs, never its goal. Facts drive Discovery; the project type is a consequence of the facts.
3. Discovery is a **pure called function** (ADR-0038): facts, rules and catalogues in, a result out; no files, clock, environment or network inside it. Same input, same bytes.
4. Its inputs and outputs are data: the **fact register** (ADR-0046), the **rule base**, the **study catalogue**, the **deliverable catalogue** and the **discipline intake sets**. Rules and catalogues carry their source and review status; research-derived content is marked Research-Derived, Pending Verification and is never authoritative by itself (ADR-0053).
5. Its outputs: the activated and excluded disciplines with reasons; known, missing, blocking and refinable facts; contradictions; required studies and their dependencies; decision gates; assumptions; risks; information requests; expected deliverables; the **readiness** of each discipline (Ready, Partially Ready, Blocked) with the reason.
6. The formal deliverable is the **Engineering Discovery Report** (with the Information Request List, the Study Plan and the Deliverables Plan). It is the handoff between project understanding and engineering execution: disciplines receive the reviewed report, not raw client information.
7. **No discipline silently starts work with a missing critical fact.** An unknown is a question; an adopted value is a recorded assumption with a name, a date and a reason. No engineering value is defaulted.
8. Discovery performs **no engineering**: it decides whether engineering can start.

## Consequences
- A new project state `discovery` precedes intake; the discipline pipelines start only for disciplines in scope and ready (Phase 4).
- Each discipline publishes an **intake set** (the fact keys it needs, the minimum status of each, which are needed to prepare and which to calculate). The disciplines stay independent: Discovery reads their intake sets and exchanges facts.
- The existing seeds are generalised, not replaced: D24, `needed_when` of the 32 engine input sections, the `structure-customer-input` skill, findings in both languages.
- Thresholds and the fact catalogue need the owner; without a rule or threshold the function fails loudly instead of defaulting.
- The rule base and scenario library are the test oracle (Phase 0 scenario library).

## Alternatives considered
- **Inside each discipline (status quo):** no discipline can find that another is needed; duplicated questions; the existing-structure case stays invisible.
- **A longer intake form:** static; does not adapt, does not track what is missing, does not produce a plan.

## Compatibility and rollback
Additive: a new engine and new data beside the current flow; the electrical flow is unchanged until a flag switches the `discovery` state on (Phase 4). Rollback: remove the engine; nothing else depends on it before Phase 4.

## Open points for the owner
Initial rule base and thresholds; the fact catalogue keys (see `FACT_CATALOGUE_DRAFT.md`); whether Discovery runs again automatically when a fact changes (proposed: yes, as a draft report).
