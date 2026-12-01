# LL-0025 · The registry hash must not depend on the operating system

- **Discipline:** process
- **Status:** proposed
- **Date and origin:** 2026-12-01, pull requests of a capability integration (no client data)
- **Resumen (es):** El hash del registro de plugins ordenaba los archivos con un orden que cambia entre Windows y Linux.

## Situation
A plugin registry regenerated on a Windows machine failed the `registry` check of the CI, and a clean checkout of the development branch failed the same check locally while its CI was green. It looked like stale data and had been "fixed" by regenerating the file, which only made the CI fail.

## Cause
`tree_hash` took the files of a folder in `sorted(Path)` order. A `WindowsPath` compares by lower case; a `PosixPath` compares case-sensitively, so a folder with names that differ by case in their order (`README.md` next to `data`) gave two different hashes for the same bytes.

## Solution
Sort by the parts of the relative path as plain strings (`key=lambda p: p.relative_to(d).parts`), which is what Linux already did: the hashes in the repository do not change and Windows now agrees. A test writes a folder with mixed-case names and compares the hash with one written by hand. General rule: anything that is hashed or written to a generated file must be ordered by an explicit key, never by the order of `Path`, `os.listdir` or `rglob`.

## Evidence
A clean checkout of `origin/dev` failed `epc_build.py registry --check` on Windows and passed with the case-sensitive order; the 17 branches of the integration were then regenerated and the CI of the pull requests confirmed it.

## Sources
None.

## Follow-up
Check the other generated files and hashes for `sorted(` over paths (`regen_all.py --check` on Windows against the CI).
