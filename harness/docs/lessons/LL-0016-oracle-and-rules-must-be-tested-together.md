# LL-0016 · A scenario oracle and the rule base must be run against each other

- **Discipline:** process
- **Status:** proposed
- **Date and origin:** 2026-12-01, validation of the photovoltaic workflow against a real project (no client data)
- **Resumen (es):** El oráculo de escenarios y las reglas deben ejecutarse uno contra otro.

## Situation
A throw-away evaluator run on six scenarios found eight mismatches the unit tests did not catch (disciplines not activated, a classification that required a discipline the oracle called conditional, thresholds that made the oracle unreproducible while owner-pending).

## Cause
The tests checked each asset alone, not their agreement.

## Solution
Keep an executable oracle test: classification, states, blocking facts, gates and studies per scenario; let a scenario carry test fixtures for owner-pending thresholds; define how competing rules for one discipline resolve.

## Evidence
Evaluator run before and after the rule corrections: zero differences after.

## Sources
None (own analysis).

## Follow-up
`BACKLOG` PVW-22, PVW-23, PVW-53.
