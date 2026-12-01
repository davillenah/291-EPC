# LL-0015 · The operating mode of a photovoltaic system removes whole groups of requirements

- **Discipline:** PV
- **Status:** proposed
- **Date and origin:** 2026-12-01, validation of the photovoltaic workflow against a real project (no client data)
- **Resumen (es):** El modo de operación de un sistema fotovoltaico elimina grupos enteros de requisitos.

## Situation
For an off-grid system the draft rules still asked for the utility connection point, opened the export gate and kept anti-islanding and injection-current requirements.

## Cause
The rules assumed every photovoltaic system is grid-connected.

## Solution
Make the operating mode (off-grid, grid-connected, hybrid) a fact. Off-grid: no utility interface, no export gate, no anti-islanding or injection current, no synchronisation test; add the load profile and the storage or direct-coupling architecture instead.

## Evidence
Rule base run on the reference register.

## Sources
None (own analysis).

## Follow-up
`BACKLOG` PVW-56, PVW-62.
