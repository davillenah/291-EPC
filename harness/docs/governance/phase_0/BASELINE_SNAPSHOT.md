# Baseline snapshot (Phase 0 deliverable)

**Status:** DRAFT record (2026-11-30). It is the "before" of every later phase: the state of the working product that the preservation rule protects. It was taken read-only: the reference projects and the gate were run; nothing in the repository was changed by it. The run outputs are in `tmp/phase0_baseline/` (git-ignored). Phases compare against this record with `python harness/tools/ci/reference_run.py` and the gate; the rule is that existing outputs, goldens and workflows stay unchanged and every new capability is additive until migration.

## 0. Official baseline reference (owner authorization, 2026-11-30)
| Item | Value |
|---|---|
| **Commit** | `761df7a56ad65d915f23ed03e0a1a8b5af8beff4` (`761df7a`) |
| **Tag (annotated)** | `baseline-pre-discovery-2026-11-30` |
| Branch | `baseline/pre-discovery` (cut from `main` at `5ce7720`); not pushed, not merged |
| Content | one commit of 309 files (19,962 insertions, 199 deletions): the accumulated work since the last release plus the Phase 0 documents, staged by explicit path |
| Not included on purpose | `.local/`, `tmp/` and the stray `CLAUDE.md.mi-copia-local` (the owner's file, still untracked) |
This is the unique point in history that all later validation and migration work references. The fingerprints below were taken on the working tree that this commit contains; the documents of this folder describe it.

**Correction found after the commit (2026-11-30).** The gate of section 4 was run when the 229 files were still untracked. Two checks read only tracked files, so committing the baseline exposed two failures that were hidden before: `file-names` (three hyphenated governance files made a folder mix `-` and `_`) and `complexity` (17 functions above 10 written in earlier threads). The literal gate of commit `761df7a` is therefore **58 of 61** (`file-names`, `complexity` and the known `harness-tests` characterization failure). They were fixed in three commits on top, without touching the tag:
| Commit | Change |
|---|---|
| `25bdcb2` | three governance files renamed to snake_case (references updated: the BACKLOG, one generated view, two comments) |
| `a208d80` | 17 functions split into helpers, behaviour-preserving: compared with `761df7a` on grids and random inputs (about 70,000 cases, 0 differences); no test, check or baseline file changed |
| `229feb4` | the plugin registry regenerated after the helper splits |
**Second correction (2026-11-30).** The "8 failed" of `harness-tests` were reported as the known characterization failure. They were not: three entries are the golden characterization (stage 10 and stage 12 hashes, `NORM-01`), one is `test_the_listed_modules_are_clean_under_mypy` (mypy is not installed in the local virtual environment, so it fails locally; CI installs it), and four were real defects of earlier work that the gate had been hiding inside that count: the `harness/CLAUDE.md` rule line no longer carried the phrase `` `local/` is off limits `` (my `.local/` edit), the fire detection command line wrote files inside `src/disciplines` (MIG-31), and the three new engines were not pinned in the characterization. They were fixed at the root (the rule line, the adapter moved to `harness/tools/fire_detection_cli.py`, the engines listed in `ALREADY_PINNED`), with no test weakened and no golden touched. The gate now fails only on the golden characterization and on mypy missing locally.

At the branch tip the full gate gives **60 of 61** (only the known `harness-tests` failure: 8 failed, 1,002 passed) and the four reference projects reproduce the fingerprints of section 2 exactly. The behavioural reference stays `761df7a` (tag `baseline-pre-discovery-2026-11-30`); the tip carries gate fixes only. If the owner prefers the tag on the corrected commit, moving it is a decision for the owner.

## 1. Repository state when the snapshot was taken
| Item | Value |
|---|---|
| Branch | `main` |
| Last commit before the baseline | `5ce7720` (merge of pull request #188) |
| Default run mode | `production` (`harness/config/default_run_mode`) |
| Working tree | 230 uncommitted entries (modified and untracked), the work of previous sessions plus the Phase 0 documents. They are now fixed in the baseline commit of section 0 (229 of them: the 230th, the stray file, was left out) |
| Protected | `.local/` is ignored by `.gitignore`, `.claudeignore`, `.dockerignore` and allowed by `check_ignored_sources.py` (Option B) |

## 2. Reference projects (the four fictional projects of `harness/tests/golden_projects/`)
Each was run end to end through the real `epc` CLI in edit mode, with the drawing date fixed. All twelve stages finished `ok` in every project.
| Project | Exit | Stages `ok` | Findings | Delivered files | Time | Fingerprint of stages, findings and files |
|---|---|---|---|---|---|---|
| `synthetic_lv_small` (office floor) | 0 | 12 of 12 | 6 | 2 (`01_SLD/SLD_TS-SYNTH.dxf` and `_TABLA.dxf` in `deliverables/TR-001/`) | 2.2 s | `5548f2b606465fdd` |
| `reference_dwelling` | 0 | 12 of 12 | 6 | 2 | 0.9 s | `833626b2947e5115` |
| `reference_shed` | 0 | 12 of 12 | 6 | 2 | 1.3 s | `af698ee90ebbd829` |
| `reference_pv_plant` | 0 | 12 of 12 | 9 | 2 | 1.1 s | `020c549175f33944` |
The fingerprint is a SHA-256 prefix over the stage statuses, the findings and the delivered file list of the run report; it excludes times. A later phase must reproduce these four values (this is the acceptance test PLT-05 of Phase 4a). Note that the delivered tree today is `deliverables/TR-001/<kind>/<file>` (the layout v1 that v2 will not change for v1 projects).

## 3. Frozen data (fingerprints, LF-normalised)
| Data | Files | Fingerprint |
|---|---|---|
| Golden projects (`harness/tests/golden_projects/`) | 22 | `0c22983183f1a188` |
| Characterization golden (`harness/tests/characterization/golden/engines.json`) | 1 | `e9c10e32fba24d0d` |
| AEA 90364 engine tests and reference cases (`harness/src/engines/calculation/aea90364/tests`) | 44 | `dbf351fc72e3e0dc` |
Goldens are never edited. Any phase that changes one of these fingerprints is stopped.

## 4. Gate
The full gate (`python harness/tools/ci/run_gate.py`, 61 checks) was run from `E:\291-EPC` with the repository virtual environment.
| Result | Detail |
|---|---|
| **60 of 61 checks pass** | the single failing check is `harness-tests` |
| `harness-tests` | 8 failed, 1002 passed, 1 skipped, 4,634 subtests passed (6 min 31 s). The failures are the known characterization failure: `test_characterization_engines` (stage hashes of the SLD DXF of stages 10 and 12 and the Windows `\` versus `/` path keys), a golden comparison that stays red until the owner approves the golden regeneration (NORM-01) |
| Note on a second result in the log | the log shows a second run with 59 of 61 (adding `claude-validate`: `sld` and `spec-writer` "Validation failed"). Two gate runs were started at the same time by mistake and wrote to the same log; the `claude-validate` failure occurred only in the run that overlapped the other (both assemble and validate the plugins in the same folders). It did not occur in the other run (`claude-validate` PASS). This is an inference from the logs; it was not re-run alone. The baseline value is 60 of 61 |

## 5. Engines and architecture decisions
| Item | Value |
|---|---|
| Engines under `harness/src/engines/calculation/` | 16 packages (including `pv`, `structures`, `lightning`, `fire_detection`) |
| Engine families | `bim`, `cad`, `calculation`, `commissioning`, `contracts`, `cost`, `fabrication`, `field`, `geometry`, `hse`, `pmo`, `procurement`, `quality`, `risk`, `validation` |
| Disciplines | `electrical_lv` (served by the platform), `fire_protection` (self-contained pipeline), the others empty and on hold |
| ADRs | 0001 to 0044 plus the seven drafts 0045 to 0051 (Proposed) |
| Workflow states | `init, intake_done, running, draft_ready, in_review, corrected, approved, issued` |
| Project layout (v1) | `inputs/`, `deliverables/TR-NNN/`, hidden `.epc/` |

## 6. How to compare in later phases
1. `python harness/tools/ci/reference_run.py --out tmp/<phase>` runs the four reference projects; compare the four fingerprints of section 2.
2. `python harness/tools/ci/run_gate.py` (run it **alone**, never two at a time); the only failure allowed is the known `harness-tests` characterization failure until the owner approves the goldens.
3. Compare the fingerprints of section 3.
4. Record the commit of the baseline of the phase.

## 7. Caveats
- Times are indications from one run on the development machine.
- The fingerprint of section 2 does not hash the DXF bytes (the run folder is temporary); the byte-level identity is held by the characterization golden. Phase 0 did not add a byte-level fingerprint of delivered files to avoid changing code; DEC-12 of the program may add one in a later step.
- The baseline commit gathers work of several earlier threads (PV, structures, lightning, fire detection, wind, the `.local/` protection) in one commit; the history inside it is not split by topic.
- Seven files had CRLF line endings on disk; Git normalised them to LF in the commit (`.gitattributes` `eol=lf`). The gate was not re-run after the commit; its result in section 4 was taken on the same content.
