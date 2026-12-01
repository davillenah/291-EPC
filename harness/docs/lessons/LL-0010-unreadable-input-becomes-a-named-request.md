# LL-0010 · An unreadable input becomes a named request, never a silent gap

- **Discipline:** process (intake)
- **Status:** proposed
- **Date and origin:** 2026-11-30, manual Discovery validation exercise (no client data)
- **Resumen (es):** Un archivo que no se puede leer se nombra con el formato que se pide en su lugar; no se omite en silencio.

## Situation
A single-line diagram arrived as a binary CAD file the readers cannot open, and the tables of a presentation were images in a vector format with no text. Seventeen documents named by the specification were not delivered at all.

## Cause
Intake readers cover limited formats; a client sends what it has.

## Solution
1. Read everything that can be read, to the end.
2. For each unreadable or missing item, add a line to the information request list: name, why it is needed, and the format to send instead (DXF or PDF for CAD; spreadsheet or text for tables).
3. List the documents the specification cites but that were not delivered.
4. Studies that need the item show as `blocked by` that request.

## Evidence
Header of the CAD file checked; text search of the presentation found no tables. Not checked: reading the images by other means.

## Sources
None.

## Follow-up
Matches the owner rule "any file in, read by the model"; no backlog item created.
