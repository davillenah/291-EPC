# Owner decisions for Phase 0 (preparation material)

**Status:** DRAFT for the owner (2026-11-30). It isolates every open decision the program needs, with options, a recommendation and the consequence of each, so the owner can answer them without reading the whole program. A decision accepted here is recorded in the decision register of the BACKLOG and, where it changes an architecture rule, in its ADR (0045 to 0051). Nothing here changes code or data.

## A. Direction assumed for planning (owner preliminary decisions, 2026-11-30)
These are assumed as stated and are **not** reopened below; the owner may revise them later.
1. The 12-folder structure is the target model; the numbering is mandatory and never changes; folders may be empty and never disappear.
2. Discovery is a first-class component.
3. The Fact Register is the authoritative home of facts; registers are the primary project state.
4. Transmittals evolve toward a reference model.
5. Facts have a single owner; interface governance stays fact-centric.
6. Revision suffixes stay visible in file names; `_superseded/` is preferred.
7. Version 1 of the project layout stays the default until the migration phase.
8. Preservation rule: existing outputs, goldens and workflows stay unchanged; new capabilities are additive until migration.

## B. Decisions needed before Phase 1 is authorized
| ID | Decision | Options | Recommendation | Consequence | ADR |
|---|---|---|---|---|---|
| OD-01 | Folder names: hyphen (`01-inputs`) or underscore (`01_inputs`) | (a) underscore, as the file-name rule says (folders lower snake_case, no `-`); (b) hyphen, and change the rule for numbered project folders | (a): one rule per kind of file; the order and numbering are the same either way | (b) needs an amendment of `docs/NAMING.md`, the check `file-names` and the legacy list | 0048 |
| OD-02 | Register technology | (a) spreadsheet as the live store with the write protocol; (b) structured store with a generated spreadsheet view; (c) database server | (a), with (b) as the fallback if the Phase 2 pilot with real users fails (`REGISTER_TECHNOLOGY_SPIKE.md`) | (a) keeps the owner's "user-facing register is authoritative"; locking and co-authoring are the risks to test | 0047 |
| OD-03 | Where engineering judgement is authored | (a) a file of authored text per document, with block ids, versioned with the revision, merged into the generated document; (b) a register of authored blocks (rows of text) | (a): people write text in a document, not in cells; an index row in the document register links it | the generators gain a place for authored blocks; a hand edit of a generated file is detected | 0047 |
| OD-04 | `decided` | (a) a status of a fact, linked to the decision; (b) a separate kind of record | (a) | decisions propagate like values; one lifecycle | 0046 |
| OD-05 | Interfaces: acknowledgment form, pairs, own register | acknowledgment: (a) columns of the fact register, (b) linked rows; pairs: (a) one key with two sides, (b) two linked keys; interfaces: (a) filtered view, (b) own register | acknowledgment (b); pairs (b); interfaces (a) first | acknowledgments are per consumer and per version; a pair is two keys that name each other | 0049 |
| OD-06 | Reversal of PRD §10.3 (issued files under `deliverables/TR-NNN/`) | accept the new layout (ADR-0048) or keep both | accept, as opt-in per project with v1 the default (assumed in A.7) | PRD amended; manifest schema v2; permission rules rewritten for v2 | 0048 |
| OD-07 | Revision convention | letters until approval and numbers from issue for construction (`_revA`, `_rev0`), or letters only | letters then numbers | status codes (IFR, IFC, AB) live in the register, not the name | 0048 |
| OD-08 | DWG | (a) a named request for DXF or PDF only; (b) a DWG reader in the future | (a) now; (b) is a later decision with a license check | the error names the format to send (INTAKE_READER_AUDIT.md) | 0045 |
| OD-09 | Client and vendor PDFs | (a) keep the rule: read, never keep, register only; (b) an exception so users find what they sent | (a), plus the received-files register recording who holds the original | the user-facing `01_inputs` lists them in a register rather than storing them | 0047 |
| OD-10 | Platform decoupling (FDA-20) | (a) a discipline interface and a behaviour-preserving decoupling first (Phase 4a); (b) duplicate the store per discipline | (a) | reference runs identical before and after is the acceptance | 0051 |
| OD-11 | Reproducibility retention | duration and place of run records; byte-identical rebuild or equal content | keep run records for the life of the project plus a defined window; target byte-identical, accept equal content when a font or timestamp differs, stated | storage outside the user folder tree | 0050 |
| OD-12 | Numbering and codes | discipline letters (`S`, `C`, `G`, `T`, `A`, `F`, `I`, `H`), new types (`MDL` and others), allocation of numbers by the platform | accept as proposed in ADR-0048; allocation by the platform in Phase 6 | `naming.py` extended; goldens untouched | 0048 |
| OD-13 | Priority of the paused work (PV completion, fire detection, wind) | (a) stays paused until Phase 4; (b) bug fixes only in the meantime; (c) resume earlier | (b): fixes allowed, no new features, each discipline joins as a manifest in Phase 4 | the PV and fire engines already built are kept and used by the scenario library | none |

## C. Decisions only the owner can supply (data, not architecture)
| ID | What | Why it blocks |
|---|---|---|
| OD-20 | Review and correct the expected results of the six scenarios (`SCENARIO_LIBRARY.md`) | they are the oracle of the Discovery engine |
| OD-21 | Complete and approve the fact catalogue keys and owners (`FACT_CATALOGUE_DRAFT.md`) | the rules and intake sets refer to the keys |
| OD-22 | The minimum status of each key in each discipline's intake set | readiness (Ready, Partially Ready, Blocked) depends on it |
| OD-23 | **Thresholds** that connect facts to rules, at least: when an existing outdoor steel structure triggers a structural check; when a lightning risk assessment is required for an outdoor board; when Geotechnical is core or conditional; at which connection voltage MV is activated; which condition survey scope a structure needs | the engine fails loudly without them (by design) |
| OD-24 | The list of external sources and their internal custodians (utility, vendors, authorities) | a rule of the catalogue |
| OD-25 | More scenarios from real or simulated projects as they appear | the library grows with each project |

## D. Outstanding items from earlier work (not Phase 0, listed so they are not lost)
| Item | Note |
|---|---|
| Lessons LL-0007 to LL-0010 | stay `proposed`; promoted only if they repeat |
| Two PDFs inside the owner's `.local/` folder | the rule says a delivered PDF is read and never kept; the owner's action |
| A stray `CLAUDE.md.mi-copia-local` at the repository root | the owner's action |
| Paused: PV (including PV-25 MV), fire detection, wind method WND-03, `wind_proxy` rename (golden), standards as text (WND-01, FDA-05), NORM-01 | stay as they are |

## E. What Phase 1 needs from this list
To authorize Phase 1 (Discovery) the owner needs to answer at least OD-01 to OD-07 and OD-10 (the ADRs 0045 to 0048 and 0051 can then be accepted), confirm the scenario library (OD-20) and the catalogue starting point (OD-21). OD-22 to OD-24 can be answered while Phase 1 starts, because the engine is built to fail loudly where a threshold is missing; the first scenarios will show which ones are needed first.
