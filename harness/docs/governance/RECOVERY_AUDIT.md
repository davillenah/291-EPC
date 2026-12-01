# Phase 0.5 · Project discovery and recovery: audit (2026-11-29)

Source of truth: the repository at `main` (`5ce7720`, 592 commits, 2604 tracked files). Everything below was read from the tree, not from older documents. Pending work is NOT tracked here: it lives only in `docs/BACKLOG.md` (ADR-0012); this file is a snapshot.

## 1. Main finding

The repository is already governed. The directive's "missing governance" assumption does not hold:

| Directive artifact | Already in the repository |
|---|---|
| PRDs | `docs/prsad/PRD.md`, `PRD-symbols.md`, `PRD-diagram-flow.md`, `ROLES-single-responsibility.md` |
| ADRs | `docs/architecture/decisions/` ADR-0001 to ADR-0042 |
| Backlog (epics, features, tasks, status) | `docs/BACKLOG.md`: 228 `[ ]`, 55 `[~]`, 127 `[x]`; roadmap in 8 blocks with dependencies |
| Roadmap | `roadmap/phase_1.md` to `phase_3.md`, ADR-0019 |
| Decisions registry | `docs/OWNER_DECISIONS.md` |
| Assumptions / pending verification | `docs/NORM_REGISTER.md` (all values `pending review`), `docs/lessons/` |
| Governance (RACI, approvals, change policy, segregation of duties) | `docs/governance/` |
| Dependency map | `docs/architecture/DEPENDENCIAS.md` (generated) |
| Discipline isolation | `src/disciplines/<name>/` plus `.claude/roster.disciplines.json` (one lead agent per discipline) |
| Projects outside the platform | `projects/` holds only `README.md` and `_template` |
| Gate, CI, characterization tests | `tools/ci/run_gate.py`, `tests/characterization`, `tests/golden_projects` |

Creating parallel PRD/ADR/backlog trees would break "one source of truth per datum". The recovery work is therefore a gap analysis, below.

## 2. Disciplines: maturity (by code and data on disk)

| Discipline | State | Evidence |
|---|---|---|
| electrical_lv | **Mature (pipeline of 16 stages)** | 52 modules in `src/disciplines/electrical_lv`, engines in `src/engines/calculation` (266 py, 222 json), cad (278 py), quality, validation |
| electrical_mv | Empty | 0 files; pipeline blocks MV at stage 4 (PRB-07) |
| hvac | Engine exists outside the pipeline (ADR-0033), discipline folder empty | PRB-06 |
| renewables (PV) | Engine exists (ADR-0036), 4 reference projects include a PV plant | `golden_projects/reference_pv_plant`; no `renewables` discipline folder |
| civil_structural, mechanical, piping_plumbing, fire_protection, instrumentation_control, telecommunications | Empty folder plus a "planned" lead agent | 0 py, 0 json; BACKLOG "on hold since 2026-11-09, owner decision" |

## 3. Engines (`src/engines`, by file count)

Present: calculation (266), cad (278), quality (55), validation (34), procurement (25), bim (21), geometry (16), fabrication (8).
Empty (only a README): commissioning, contracts, cost, field, hse, pmo, risk. No BOQ cost, risk or HSE engine exists yet.
Platform services: audit, cli, epc_platform, events, mcp, permissions, workflow.

## 4. Libraries and knowledge

- Manufacturer catalogues: abb, prysmian, samet, schneider-electric, siemens (`catalogs/manufacturers`). Note: the folder names mix `-` and `_` rules; check `file_names_legacy.json` before touching.
- Standards data: `config/normative/AR` (Argentina), all `pending review`.
- Diagram and symbol knowledge: `knowledge/diagrams`.
- Templates: PM2 in `config/pmo`; specification skill `generate-specification`.
- Missing: libraries for every non-electrical discipline; non-AR normative sets.

## 5. Integrations

MCP server `epc` (`src/platform/mcp`), CLI `epc`, 13 plugins (`.claude/plugins`), 8 skills, hooks, FreeCAD MCP skill, DXF (ezdxf) and IFC through `bim`. Git: gate plus CI workflows with a documented release flow.

## 6. Architectural gaps and debt (all already in the BACKLOG)

- Engines outside the pipeline (PRB-06), parallel cables (PRB-04), MV (PRB-07).
- Engines to be pure called functions and one drawing engine (Block 3, DRW-02, ADR-0038/0042).
- Goldens blocked until the owner reviews norm values (NORM-01); this is the only reason CI is red per the BACKLOG.
- Speed: PDF text layout and repeated DXF reads (COD-05, Block 4).

## 7. Conflicts between the directive and the owner rules

These need the owner. Nothing below was done:

1. **`config/ai-runtime.json`** breaks the file-name rule (`ai_runtime.json`, under `harness/config/`). Also, agent model and effort come only from `roster.json` / `roster.disciplines.json`; a second source would break ADR-0012. Proposed: the roster stays the source, and `ai_runtime.json` holds only run policy (`multi_agent`, autonomy, research limits) and is read by the roster generator.
2. **Autonomous commits and "do not ask"**: git writes are allowed only under the standing release authorization (owner rule 2026-11-21); the gate and CI conditions stay.
3. **Research-derived norm values** (for example cable ampacity): rule says norm values are never approved or changed by agents, and numbers come only from engines. Research results may be recorded only as `pending review` with a citation, never written into an engine by hand.
4. **Haiku research agents**: allowed only if added to the roster; product agents may not choose their own model.
5. **Separate backlog per discipline**: BACKLOG.md is the only place for pending work; a per-discipline view would have to be generated from it, not hand-kept.

## 8. Proposed next steps (to be added to the BACKLOG once the owner decides)

- REC-01 Generated per-discipline view of BACKLOG.md (status DONE/PARTIAL/MISSING/BLOCKED/DEPRECATED by ID prefix).
- REC-02 `ai_runtime.json` run-policy file, generated into the roster (needs decision 1).
- REC-03 Discipline skeletons that match the lead agents (`renewables`, `hvac` move from engine to discipline folder) with an independent test folder each.
- REC-04 Empty engines (cost, risk, hse, contracts, commissioning, field, pmo): decide which are real, which are deprecated.
