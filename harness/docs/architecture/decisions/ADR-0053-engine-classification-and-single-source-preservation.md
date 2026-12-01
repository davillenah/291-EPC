# ADR-0053: Classification of the empty engines, `pmo` as a duplicate, and single source of truth preservation

> Renumbered from ADR-0043 (migration note, 2026-12-01, owner decision): this decision was written and accepted on the local line (baseline/pre-discovery) as ADR-0043 (owner decision 2026-11-29, file `ADR-0043-engine-classification-and-single-source-preservation.md`, first committed 2026-11-30, author Daniel A. Villena H.). `origin/dev` already uses ADR-0043 for the report engine (`ADR-0043-one-report-engine-called-and-parallel.md`), which keeps that number. Documents of the local line that cite ADR-0043 for classification or single source mean this ADR-0053; the text below is unchanged.

Status: accepted (owner decision, 2026-11-29). Builds on ADR-0012 (one source of truth per datum) and ADR-0002 (three kinds of management). Report: `docs/governance/ENGINE_CLASSIFICATION_REPORT.md`.

## Context
Phase 0.5 (project discovery and recovery) found seven engine folders that hold only a README (`commissioning`, `contracts`, `cost`, `field`, `hse`, `pmo`, `risk`). The repository already has governance artifacts (backlog, PRD, ADR, roadmap, decision register); the audit must not create competing copies.

## Decision
1. **Classes.** Future: `commissioning`, `field`, `cost`. Optional: `contracts`, `risk`. Out-of-scope for phases 1 to 3: `hse`. Duplicate: `pmo`. No class is Core today.
2. **`pmo` is a Duplicate and deprecated.** Its function already lives in `config/pmo` (methodologies, templates, workflow), the plugin `pm2-docs` and the skill `create-management-document`. The folder stays for now. It is removed only after the traceability below is complete and the owner asks for the removal as a reviewed change. No code may be added to it.
3. **`cost` is not a standalone engine.** It becomes a pricing layer over `procurement` and its `boq` (cost engine = procurement + BOQ + pricing layer). No separate estimator and no second BOQ.
4. **`field` and `commissioning` are one engine, "Execution Engine"**, with two parts (field, commissioning) that share contracts, data model and workflows. The two folders stay as reserved names until that engine is designed; no second implementation.
5. **Single source of truth preservation (REC-05).** Where an authoritative artifact exists (BACKLOG, PRD, ADR, ROADMAP, decision register) no parallel version is created. Views, reports, projections and dashboards are generated from it (for example `docs/backlog_views/` from `BACKLOG.md`) and are never edited by hand.
6. **Research-derived content.** Values, methods or assumptions obtained by research instead of a standard the owner supplied are marked `Research-Derived, Pending Verification` with their references, and never become authoritative engineering data on their own (the norm-value rules of `harness/CLAUDE.md` still apply).

## Replacement references (for `pmo`)
| What `pmo` would have held | Where it lives today |
|---|---|
| Methodologies (PM², PMI, custom) | `harness/config/pmo/methodologies/` |
| Document and project templates | `harness/config/pmo/templates/` |
| Workflow rules, commands, scripts | `harness/config/pmo/workflow/` |
| Generation of PM² artifacts | skill `create-management-document` and plugin `pm2-docs` (`harness/.claude/`) |
| Management of the harness itself | `docs/BACKLOG.md`, `docs/governance/` |

## Consequences
- The engine tree stays the same; nothing is deleted, merged or restructured by this decision.
- Removing `src/engines/pmo` needs a follow-up task with the owner's request (BACKLOG REC-04).
- The later designs of `cost` and the Execution Engine must reuse `procurement/boq` and one shared contract; a proposal that duplicates them is rejected.
