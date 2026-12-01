# LL-0008 · Conflicting data about an existing source blocks the studies until confirmed

- **Discipline:** electrical LV | process
- **Status:** proposed
- **Date and origin:** 2026-11-30, manual Discovery validation exercise on a real tender (no client data)
- **Resumen (es):** Si dos fuentes dan datos distintos de la fuente existente (interruptor, tierra), se registran ambos, se bloquean los estudios que dependen de eso y se pregunta.

## Situation
The rating of the existing reserve breaker differed between the specification text and a board-front update note. The earthing clause asked for an "independent" system and also a tie to the existing network. The neutral scheme and the short-circuit level were not given.

## Cause
Documents of different dates and authors describe a changing installation; a design that picks one silently inherits the error.

## Solution
1. Keep every value with its source and date; do not choose one.
2. Mark the fact `conflicting` and block the studies that use it (short circuit, cable sizing, selectivity).
3. Ask one blocking question to the client, naming both values.
4. A contradiction inside one document is a finding for the client, not for the designer to resolve.
Does not apply when a later document states that it replaces the earlier one.

## Evidence
Found by reading specification, panel-front note and photos together. Not checked: the real breaker nameplate.

## Sources
None.

## Follow-up
Information request to the client; no backlog item created.
