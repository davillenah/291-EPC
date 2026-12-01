# LL-0019 · Weather data is engineer obtainable: PVGIS is an approved source and a recorded workflow step

- **Discipline:** PV
- **Status:** standard (owner statement 2026-12-01 in session: platform knowledge)
- **Date and origin:** 2026-12-01, validation of the photovoltaic workflow against a real project (no client data)
- **Resumen (es):** Los datos meteorológicos los obtiene la ingeniería: PVGIS es una fuente aprobada y un paso registrado del flujo.

## Situation
The yield of the reference project waited for an hourly weather year; the first plan treated its source as an external convenience and a possible owner dependency.

## Cause
The weather source was implicit in the workflow.

## Solution
Make the acquisition a stage (S08A): coordinates from the location fact, one request to the public source (default PVGIS), and the source, version, coordinates, date and file stored as facts. Treat it like a survey or an inspection. Sending a project location to an external service needs the owner's go-ahead once; approximate coordinates serve until the survey.

## Evidence
PVGIS typical year retrieved for the reference project; yield run with it.

## Sources
None (own analysis).

## Follow-up
`BACKLOG` PVW-64, PVW-66.
