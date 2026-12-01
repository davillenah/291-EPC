# LL-0017 · Never call a failure known without listing the failing tests

- **Discipline:** process
- **Status:** proposed
- **Date and origin:** 2026-12-01, validation of the photovoltaic workflow against a real project (no client data)
- **Resumen (es):** Nunca llamar «conocida» a una falla sin listar los tests que fallan.

## Situation
A gate reported eight failing tests, described as the known characterization failure. The real causes included an edit of a rules file, a command-line tool writing files in the source tree and unpinned engines, besides the known ones.

## Cause
The count was matched to a story instead of read.

## Solution
List every failing test by name, match each with its cause, fix the real ones at the root, and report the known remainder by name. Check generated files and stale expectations (a test pinned to an old stage count) before concluding.

## Evidence
Gate runs of 2026-11-30 and 2026-12-01; tests failing at the committed state in a clean worktree.

## Sources
None (own analysis).

## Follow-up
`BACKLOG` PVW-51.
