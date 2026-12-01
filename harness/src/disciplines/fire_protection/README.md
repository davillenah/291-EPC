# `fire_protection`

Status: **in development** (detection only; suppression is a later, separate workstream)

Fire protection discipline. Scope: detection and alarm first, then evacuation interfaces; suppression later. Lead agent: `fire_protection_lead` (`harness/.claude/agents/disciplines/`). Contract: see `../README.md` and `config/disciplines/fire_protection.json`.

Procedure (the real engineering process, for the owner's review): `docs/FIRE_DETECTION_ENGINEERING_PROCEDURE.md`. Research: `docs/governance/RESEARCH_FIRE_DETECTION.md` (no primary standard could be read: everything is **Research-Derived, Pending Verification**).

| Part | What it is |
|---|---|
| `spaces.py`, `schemas/fire_protection_building.schema.json` | FDA-02: the building and space model (floors, rectangular spaces, ceiling, environment, zone) and its checks in English and Spanish |
| `config/fire_protection/detector_selection.json` | the detector selection rule as data, with its review status |
| `cause_effect.py` | FDA-11: the cause-and-effect matrix and the interface list from the interfaces the project gives, with their checks |
| `pipeline.py` | FDA-03: six stages (spaces check, selection, layout and calculations, schedules, cause and effect, documents); pure, no files |
| (adapter) | the command line is `harness/tools/fire_detection_cli.py BUILDING.json --out DIR`; it writes files, so it lives outside this folder (MIG-31) |
| `tests/disciplines/fire_protection/fixtures/office_building.json` | a fictional two-floor office building (example and test fixture) |
| engine `calculation/fire_detection` | the calculations (`epc_fire_detection`) |

Not yet part of the platform's project store, review and issue flow (FDA-20) nor of the shared document renderer (FDA-21). Reference standards (to register as pending review): NFPA 72, BS 5839-1, CEN/TS 54-14 and the EN 54 parts, Ley 19587 and Decreto 351/79 Annex VII, IRAM (to be registered as pending review by the owner).
