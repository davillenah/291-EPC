# LL-0024 · Synchronise with the remote before auditing capabilities

- **Discipline:** process
- **Status:** proposed
- **Date and origin:** 2026-12-01, capability audit of a reference project (no client data)
- **Resumen (es):** Sincronizar con el remoto antes de auditar capacidades.

## Situation
A capability audit declared the irradiation disk, the shading abacus, horizon shading, the calculation memorandum with formulas and the PV reports missing. They existed on the remote development branch; the local clone was 133 commits behind. The error was caught only when the owner repeated the check against the remote.

## Cause
The audit searched local branches; a local branch is not the state of the project.

## Solution
Before any audit or design: fetch the remote, state the commit audited (origin/dev), search `origin/*`, and read the backlog of that commit. State in the audit which commit it covers. Never record a gap as missing from a stale ref.

## Evidence
`git rev-list --left-right --count HEAD...origin/dev` gave 37 and 133; the audit was redone on origin/dev (revision 2).

## Sources
None (owner correction).

## Follow-up
`BACKLOG` PVW-106, PVW-107.
