# Where to review the backlog, and the temporary reprioritization (2026-11-29)

`docs/BACKLOG.md` is the only source (ADR-0012, ADR-0043). Everything else below is generated from it by `python harness/tools/build/backlog_views.py` (also run by `regen_all.py`); never edit a view.

## Files to open

| You want to see | Open | Kind |
|---|---|---|
| Totals by discipline and priority | `harness/docs/backlog_views/INDEX.md` | generated |
| Everything electrical: Done, Partial, Pending (MISSING), Blocked, Deprecated, by Epic > Feature (ID prefix) > Task | `harness/docs/backlog_views/electrical_lv.md` | generated |
| Everything photovoltaic, plus the tasks of other disciplines that mention PV | `harness/docs/backlog_views/renewables.md` | generated |
| Other disciplines (HVAC, civil, fire...) | `harness/docs/backlog_views/<discipline>.md` | generated (empty ones show 0 tasks) |
| Shared platform work (tools, CI, naming, agents, engines) | `harness/docs/backlog_views/platform.md` | generated |
| Maturity (existing, functional, partial, missing, MVP, production ready) and gap analysis | `harness/docs/governance/ELECTRICAL_ASSESSMENT.md`, `harness/docs/governance/PV_ASSESSMENT.md` | written analysis of 2026-11-29 |
| The full text of one task | `harness/docs/BACKLOG.md` at the line printed next to the ID in a view | source |
| Why the discipline of a prefix | `harness/tools/build/backlog_disciplines.json` | data |
| Empty engines and their classes | `harness/docs/governance/ENGINE_CLASSIFICATION_REPORT.md`, ADR-0043 | report, ADR |
| Audit of the repository | `harness/docs/governance/RECOVERY_AUDIT.md` | report |

Status meanings: DONE `[x]`; PARTIAL `[~]`; MISSING `[ ]` (open work, called "Pending" in the requests); BLOCKED (not done and marked as an owner task); DEPRECATED (the text says superseded or obsolete; none today).

## Temporary reprioritization (owner decision, 2026-11-29)

| Priority | Scope | Rule |
|---|---|---|
| P0 | Electrical (`electrical_lv`) | Work first, in the order of the roadmap blocks of `BACKLOG.md` |
| P1 | Photovoltaics (`renewables`) | After a P0 item is blocked or done, or when P0 has nothing executable by an agent |
| P2 | Everything else | Not started; platform work only when a P0 or P1 task needs it |

A blocked workstream does not stop the platform: take the next executable task (`config/ai_runtime.json`, `blocked_workstream`). The priority per discipline is data in `backlog_disciplines.json`; the tasks themselves keep their ID and order in `BACKLOG.md`.

### Proposed order inside P0 (agent-executable first; owner items run in parallel)
1. Environment and visibility: gate green (install `timezonefinder` in the `.venv`, owner approval to install), REC-06.
2. PRB-06 engines into the pipeline (lighting, receptacles, HVAC), transformer demand from the board.
3. DGM-16 / OPT-02 engines as called functions, then DRW-02 and the symbol migration SYM-02..05.
4. AUD-02 document verifier in stage 12; AUD-05 MCP blocks; SIM-05 guided form for loads.
5. DGM-12 flow (analysis, netlist, calculation); PRB-05 confirm `together`.
6. Owner in parallel: NORM-01, E5-01..05, ILU-01/02, TOM-01, DGM-04/05/06.

### Proposed order inside P1
1. Environment fix above (the PV checks fail only because of it).
2. DC string cables, DC protections and PV earthing as `pending review` records (research-derived if no standard is supplied), then generation in the load list.
3. Complete single-line (PVX-12, DGM-03), PV documents, wiring of the JSON references (AUD-03).
4. Split PV-10 and PVX-13 into one task per item.
5. Later: mixed plants (PVX-03), inverters between rows (PVX-05), viewer (PVX-11).

### P2
Civil (CIV-01), mechanical (MEP-02), `platform` items that do not unlock P0 or P1, the seven empty engines (ADR-0043), HVAC, fire, piping, instrumentation, telecommunications, electrical MV.
