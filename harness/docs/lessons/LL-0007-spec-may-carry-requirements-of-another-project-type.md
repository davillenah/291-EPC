# LL-0007 · A client specification may carry requirements of another project type

- **Discipline:** process (engineering discovery)
- **Status:** proposed
- **Date and origin:** 2026-11-30, manual Discovery validation exercise on a real tender specification (client data kept out of the repository)
- **Resumen (es):** Un pliego puede traer requisitos de otro tipo de proyecto (por ejemplo de FV dentro de un cargador de vehículos); se marcan como contradicción y no se aplican.

## Situation
A tender specification for a feeder and board that supply one DC charger contained photovoltaic requirements (performance ratio, module degradation, DC/AC ratio). The file list also named a PV roof project next to the charger work.

## Cause
Specifications are often built from earlier ones of another project type. A mention of a topic is not a scope.

## Solution
1. Activate a discipline from the facts of the scope (load, source, equipment), never from a keyword in the text.
2. Record the other-type requirements as "context" or as a contradiction with the clause and page, and ask the owner of the document.
3. Record the exclusion (`not_applicable`) with its reason, so the next reader sees it was decided.
Does not apply when the client confirms in writing that the requirement is intended.

## Evidence
Manual run: 12 disciplines activated, excluded or limited with reasons; PV not activated. Not checked: any engine (Discovery is not implemented).

## Sources
None (project facts only).

## Follow-up
Owner decision pending on the Discovery staging; no backlog item created.
