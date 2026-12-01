# Proposal: the `.local/` directory (local-only data and experiments)

**Status:** PROPOSAL for the owner's decision (2026-11-30). Nothing was changed: no ignore file, no check, no history, no file of `.local/`. Everything below was measured with read-only commands (`git status`, `git ls-files`, `git log`, `git check-ignore`, the gate check) and a throw-away exclude file outside the repository.

## 1. What was found

| Fact | Evidence |
|---|---|
| `.local/` exists at the repository root with one subfolder `01` (photos, plans) | 26 files, 56 MB: 21 `.jpg`/`.jpeg`, 2 `.pdf`, 1 `.dwg`, 1 `.docx`, 1 `.pptx` |
| **It is not ignored by Git.** `git status` shows `?? .local/` | 22 of the 26 files are untracked and **not** ignored (the photos and the `.pptx`) |
| The other 4 are hidden only by the global patterns | `*.pdf`, `*.dwg` and `*.docx` in `.gitignore`; so an accidental `git add -A` would commit the photos and the presentation and skip the rest |
| Nothing was ever committed | `git ls-files .local` is empty; `git log --all -- .local` is empty. **No history needs to be rewritten** |
| The ignore rules that exist cover `local/` (no dot) only | `.gitignore` line 4 `/local/`; `.claudeignore` `local/`; `.dockerignore` `local`; `check_ignored_sources.py` allows the top folder `local` |
| **The gate already fails because of it** | `python harness/tools/ci/check_ignored_sources.py` prints `FAIL ignored by .gitignore:` for the 4 ignored files of `.local/01/02_Planos/` (the check lists ignored files and allows only `local`, `.claude`, `respuestas.md`, `tmp` at the top level); the next full gate run will report 59 of 61 |
| The agents can read it and Docker would copy it | `.claudeignore` and `.dockerignore` do not name `.local` |
| The file names look like the material of a real client project (site photos of cables, a single-line diagram, a panel front, a 240 kW equipment sheet) | names only: the files were not opened |
| Two PDFs are inside | The owner rule says a delivered `.pdf` is read and never kept (not in the repository, `local/`, project files or memory); the data goes to a `.json` |
| A stray file at the root, not related: `CLAUDE.md.mi-copia-local` (5.5 KB, untracked, not ignored) | `git status` |

## 2. Risks until it is fixed

1. **A release would sweep it in.** The standing release authorization commits, pushes and merges at the end of a thread. A broad `git add` would add 22 files of probable client data (photos) and a presentation. Until the ignore rule exists, commits must name their paths; the agent will stage by explicit path only.
2. **Client data leaving the machine.** The platform repository is public-facing in its release flow (PRD section 17: client data never enters it; real projects live in their own repository).
3. **The gate is red for a reason unrelated to engineering** (`ignored-sources`).
4. **Agents may read client material** because `.claudeignore` does not exclude it.

## 3. Recommendation

### Option A (preferred): do not create a second private folder
The repository already has a private folder with its full set of protections: `local/` (ignored by `.gitignore`, `.claudeignore`, `.dockerignore`, allowed by the check, off limits to the agents by the owner rules). Move the contents of `.local/` into `local/` (an owner action: `local/` is off limits to the agent). Zero configuration change, one convention.

### Option B: keep `.local/` as a distinct folder
If the owner wants two folders, make them **two folders with two meanings and the same protection**, in one change set:

| File | Change |
|---|---|
| `.gitignore` | add `/.local/` next to `/local/` with a one-line comment (anchored at the root; the whole directory, whatever the extension) |
| `.claudeignore` | add `.local/` (agents do not read client material unless the owner asks) |
| `.dockerignore` | add `.local` |
| `harness/tools/ci/check_ignored_sources.py` | add `".local"` to `ALLOWED_TOP` (the check is a guard against source files ignored by mistake; a private folder is meant to be ignored) |
| `CLAUDE.md` and `harness/CLAUDE.md` | one sentence: `.local/` is private like `local/`; the owner rule "never read or write" applies to both, unless the owner asks in the current session |
| Verification | `git status` shows nothing under `.local/`; `git check-ignore -v .local/01/01_Fotos/x.jpg` names the rule; the gate check passes |

The rule `/.local/` was tested against the real paths with a throw-away exclude file (outside the repository): `.local`, `.local/01/01_Fotos/20261112_145709.jpg` and `.local/01/01_Fotos/Cables en parra.jpeg` are all matched by `/.local/`, so the proposed line works.

### Meaning of the private folders (so that they do not blur)
| Folder | Holds | Notes |
|---|---|---|
| `tmp/` | Fictional simulations (owner rule); ignored; allowed by the check | Never real data |
| `local/` | Standards, third-party reports, study material, legacy, demo data | Off limits to the agents |
| `.local/` (only if Option B) | The owner's local experiments and working copies | Same protection as `local/` |
| `projects/<code>/` | A real client project, **in its own repository** (PRD section 17) | The platform repository ignores `projects/*` |

**Real client material** (site photos, the client's plans and panel drawings) belongs in `projects/<code>/inputs/` of that project's own repository, not in a private folder of the platform repository. The two PDFs should be read, their data extracted to a `.json` with a short citation, and the PDFs not kept (owner rule); that is the owner's action.

### What not to do
- **Do not rewrite history.** Nothing was ever committed, so no history change is needed (and none is proposed).
- **Do not rely on `.git/info/exclude`** as the fix: it protects one clone only, not other machines or CI. It is acceptable as a stop-gap by the owner (the agent never edits `.git`).
- **Do not widen the global patterns** (`*.jpg`) to hide the photos: it would hide legitimate documentation images.

## 4. Decision requested

1. Option A (move to `local/`) or Option B (two folders with the same protection)?
2. If B, authorise the five-file change set above (one small commit, with the check updated and the gate re-run).
3. Where will the real project material live (its own repository under `projects/<code>/`)?
4. Confirm that the PDFs are to be extracted and not kept.
5. The stray `CLAUDE.md.mi-copia-local`: ignore it, move it or delete it (owner action).
