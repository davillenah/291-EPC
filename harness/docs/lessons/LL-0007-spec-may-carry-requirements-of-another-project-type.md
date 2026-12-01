# LL-0007 · A client specification may carry requirements of another project type

- **Discipline:** process (engineering discovery)
- **Status:** proposed
- **Date and origin:** 2026-11-30, manual Discovery validation exercise on a real tender specification (client data kept out of the repository)
- **Resumen (es):** Una palabra no es un alcance, pero las cláusulas de interfaz, ensayos y conforme a obra sí son evidencia: el pliego de un cargador con cláusulas FV deja la FV «condicional» con una pregunta bloqueante, ni se activa ni se descarta (corregido 2026-11-30).

## Situation
A tender specification for a feeder and board that supply one DC charger contained photovoltaic requirements (performance ratio, module degradation, DC/AC ratio). The file list also named a PV roof project next to the charger work.

## Cause
Specifications are often built from earlier ones of another project type. A mention of a topic is not a scope.

## Solution
1. Activate a discipline from the facts of the scope (load, source, equipment), never from a keyword in the text.
2. Weigh the kind of clause: a keyword in the scope text is not a scope; an **interface clause, a test, an as-built item or a named drawing** is evidence that something exists. When evidence exists without an objective, mark the discipline `conditional` and ask a blocking question; never default it on and never dismiss it.
3. Read the whole document: tests, as-built lists and annexes state the scope more clearly than the scope section.
4. Record the exclusion (`not_applicable`) only when no evidence exists, with its reason.
**Correction (2026-11-30).** The first version of this lesson recommended recording the photovoltaic requirements of a charger specification as another project type's and excluding photovoltaic. A second reading found interface clauses (an inverter feeder to the board, injection current, an anti-islanding test, as-built of the solar system), so the exclusion was premature.
Does not apply when the client confirms in writing that the requirement is intended.

## Evidence
Manual run: 12 disciplines activated, excluded or limited with reasons; PV first dismissed, then corrected to `conditional` with a blocking question after a second reading of the whole document. Not checked: any engine (Discovery is not implemented).

## Sources
None (project facts only).

## Follow-up
Owner decision pending on the Discovery staging; no backlog item created.
