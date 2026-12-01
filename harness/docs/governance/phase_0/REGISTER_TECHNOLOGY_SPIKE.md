# Register technology spike and recommendation (Phase 0 deliverable)

**Status:** DRAFT for the owner (2026-11-30). A throw-away experiment run outside the repository (scratch area, fictional rows, no production code, no repository change). Its question: can a spreadsheet be the **live, authoritative store** of a register (ADR-0047), read, validated and written by the platform and edited by people? The owner decision that the user-facing register is authoritative stands; this document gives evidence for its technical form.
Tool: Python with `openpyxl` 3.1.5 (the library the repository already uses for its spreadsheet outputs). Rows: 1,000, 5,000 and 20,000 of eleven columns (generated, authoritative and human columns). Times are wall clock on the development machine, a single run each; they are indications, not benchmarks.

## 1. Acceptance criteria (proposed thresholds, applied to the spike)
| # | Criterion | Threshold |
|---|---|---|
| AC1 | Read and validate a register of 5,000 rows | under 5 s |
| AC2 | Read and validate 20,000 rows | under 15 s |
| AC3 | Round trip (read, write back) keeps values, enumerations, freeze panes, filter, conditional format, column width | all kept |
| AC4 | A manual edit of a generated or protected column is detected on read | detected |
| AC5 | A duplicate id and a value outside an enumeration are detected on read | detected |
| AC6 | Two people edit copies: edits to different rows merge, edits to the same row are reported as a conflict | both behaviours |
| AC7 | File size at 20,000 rows | under 5 MB |
| AC8 | A filtered view is generated from the single file | yes |
| AC9 | Behaviour under real Excel (file locking, co-authoring in a shared drive, protection by users) | not measurable in this spike |

## 2. Measurements
| Rows | Write | Read | Validate | Size |
|---|---|---|---|---|
| 1,000 | 0.15 s | 0.10 s | under 0.01 s | 64 KB |
| 5,000 | 0.59 s | 0.36 s | 0.01 s | 301 KB |
| 20,000 | 2.88 s | 3.10 s | 0.07 s | 1.2 MB |

- **Round trip (5,000 rows):** values identical; both data-validation lists kept; freeze panes kept; filter range kept; conditional formatting kept; sheet protection kept; column width kept.
- **Protected columns:** the design is a row hash over the generated and authoritative columns, stored in the sheet. Changing a generated column (`key`) and a human-authored authoritative column (`value`) without recomputing the hash was detected in both rows (two errors reported). Sheet protection alone is weak (a person can remove it); the hash is what detects.
- **Invalid input on read:** a status outside the enumeration, a duplicate id and a tampered row were all reported.
- **Concurrent edit (5,000 rows, merge by row id and version, three-way against the base):** a same-row edit by two people produced one conflict (`F-00011`) and both non-conflicting edits (different rows) merged. Time under 0.01 s.
- **Alternative (structured store, JSON Lines, 20,000 rows):** write 0.05 s, read 0.06 s, 2.1 MB; a filter of 20,000 rows in under 0.01 s.

Result against the criteria: **AC1 to AC8 pass.** AC9 is not measured.

## 3. What the spike does not show (risks to test in Phase 2)
1. **Excel locking.** A file open in Excel on Windows is locked: the platform cannot write it, and two people cannot edit one file at once on a plain shared drive (the second gets read-only). On a cloud co-authoring drive edits merge in ways the platform does not control.
2. **Features lost by the library.** `openpyxl` keeps what the spike used; it does not preserve everything a person may add (images, charts, macros, pivot tables, some comment forms). The register must declare which features are supported.
3. **Human error.** A person can overwrite generated columns by pasting a whole row; the hash detects it after the fact, it does not prevent it.
4. **Many people, many files.** Contention is by file; one file per register spreads it, but the fact and document registers are the hot ones.
5. **Real users.** The test used synthetic edits, not people.

## 4. Options considered
| Option | Description | Evidence | Risk |
|---|---|---|---|
| **A. Spreadsheet is the live store** (the owner's decision) | The `.xlsx` in `12_registers/` is the one authoritative file; the platform reads it, validates it, and writes it through a protocol | AC1 to AC8 pass; matches "the user-facing location must be authoritative" | locking and co-authoring behaviour (AC9); tampering detected, not prevented |
| B. Structured store authoritative, spreadsheet as a generated view | Data in an internal structured file; the user edits the spreadsheet and a sync applies the changes | fastest and safest technically (0.05 s per 20,000 rows) | the structured file is a hidden second copy of the register: breaks the single-source rule unless the spreadsheet is not authoritative |
| C. A database server | Rows in PostgreSQL (ADR-0006), spreadsheet views | scales best | new infrastructure; a hidden copy; users cannot work offline |

## 5. Recommendation
**Option A with a write protocol**, and Option B only if the Phase 2 pilot with real users shows that A fails AC9.

The protocol (to be specified in work items RGS-02, RGS-03 and RGS-04, not implemented now):
1. **One file per register**, so contention is split.
2. **People edit only the human columns.** Generated columns carry a row hash and are protected by the sheet; a changed protected column is detected on read, quarantined and reported as a finding in both languages.
3. **The platform writes by replacement.** It reads the file, checks the base hash, applies its changes (generated and derived columns), writes a new file and swaps it atomically; it refuses to write when the base changed since it read (someone saved in between) and merges by row id and version, reporting same-row conflicts.
4. **Every row has a stable id**; every register has a snapshot (version and hash) used by the documents.
5. **An audit log** (who, what, when) is written by comparing before and after, in the hidden project area, so the history exists even if the spreadsheet has none.
6. **Saved views** are generated from the one file, never copied.
7. **A declared list of supported spreadsheet features;** anything else is flagged on read.
8. **Concurrency rule for the pilot:** one editor at a time per register file on shared drives, with the platform refusing a write that would overwrite someone else's save.
9. **Test with real people** in the Phase 2 pilot (charger scenario) before the registers are declared stable; the decision to keep A is confirmed or reversed there.

## 6. Decision for the owner
Confirm Option A with the protocol above as the working recommendation, and the fallback (Option B, or a hybrid) if the pilot fails. The decision is recorded in ADR-0047.
