# LL-0022 · Use the platform's designed path before writing a project script

- **Discipline:** process
- **Status:** proposed
- **Date and origin:** 2026-12-01, preliminary engineering of a reference project (no client data)
- **Resumen (es):** Usar el camino diseñado de la plataforma antes de escribir un script del proyecto.

## Situation
A twelve-report preliminary package was produced by calling the engines from a project script. Later, the guided form and the 12-stage pipeline (the designed final-user path) produced a larger and more complete package from the same facts, with drawings on IRAM sheets, a 3D model, a transmittal and the documents, and the same numbers. The script had also re-created things the platform already had (a PVGIS step, drawings, documents) and wrongly recorded them as gaps.

## Cause
The capability inventory was not done before executing, and the designed interface was not tried first.

## Solution
Before executing a project: list what the platform produces (engines, stages, landing, documents) and run the designed path first, even with assumptions; use scripts only for what the path cannot do, and record that as a gap. Compare the two outputs when both exist.

## Evidence
`docs/PV_DELIVERABLE_CAPABILITY_AUDIT.md`; the simulation folder of the designed path.

## Sources
None (own analysis).

## Follow-up
`BACKLOG` PVW-97.
