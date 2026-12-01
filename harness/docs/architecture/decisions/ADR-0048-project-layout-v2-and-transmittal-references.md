# ADR-0048: Project layout v2 (12 fixed numbered folders), transmittals as references, revisions in file names

Status: Proposed (DRAFT written in Phase 0, 2026-11-30; not accepted). Depends on ADR-0047. **Reverses the layout of PRD §10.3** (issued files under `deliverables/TR-NNN/`, one manifest covering the files of a transmittal) once accepted. Related: ADR-0050, ADR-0051.

## Context
Today a project has `inputs/`, `deliverables/TR-NNN/` and hidden `.epc/`; the transmittal **owns** the issued files (the package stage copies them into the transmittal folder). Engineers navigate by information type (discovery, studies, design, procurement, construction, commissioning, handover), not by transmittal number; transmittals are document control. The exercises validated a fixed layout up to a full EPC project without changing its first level.

## Decision
1. **Layout v2.** Every project, whatever the discipline or size, has the same twelve top-level folders, in this fixed order: `01_inputs`, `02_discovery`, `03_studies`, `04_calculations`, `05_design`, `06_models`, `07_procurement`, `08_construction`, `09_commissioning`, `10_handover`, `11_transmittals`, `12_registers`. The numbering is mandatory and never changes. Folders may be empty; they never disappear. The hidden `.epc/` remains for what the Harness keeps for itself.
2. **Second level** is a property of each folder, the same in every project: discipline for `03` to `06`, procurement package for `07` and `08`, system for `09` and `10`; the lists of disciplines, packages and systems are data. Never deeper than three levels; zone, block and level go into the file code.
3. **Studies and calculations are separate.** A study answers a question (judgement); a calculation produces traceable numbers. A study quotes numbers by the id of the calculation and never retypes them.
4. **Anything received from outside the project enters through `01_inputs`**, with one home; other folders reference it. Received PDFs are read and never kept; the received-files register records them.
5. **Transmittals are references.** `11_transmittals/TR-NNN/` holds only the cover and the list: code, title, revision, status, relative link, SHA-256, purpose, what it supersedes. Documents live in their natural folder once; a document issued in several transmittals exists once. An optional issue package is generated at sending and is disposable.
6. **Revisions are visible in the file name** (`_revA`, `_revB`; letters up to approval, numbers from issue for construction). An issued file is immutable and hashed. A superseded revision moves to a `_superseded/` folder next to the current one; nothing is deleted. Status (Planned, Draft, Current, Superseded, Void) lives in the document register; `_drafts/` holds disposable previews. A superseded or void document keeps its file.
7. **Version flag.** A project profile carries `project_layout_version`. **Version 1 remains the default until the migration phase.** Version 2 is opt-in per project until the owner switches the default.
8. Document naming follows the owner rule: `<code>_<description>.<ext>`, own nomenclature, never a maker's names. New discipline letters and document types extend the codes (proposed: `S`, `C`, `G`, `T`, `A`, `F`, `I`, `H`; types such as `MDL`) with allocation of numbers by the platform.

## Consequences
- The store, manifests (schema v2 with references), the package stage, naming, permission rules, CLI and MCP paths change for v2 projects only. Manifests v1 stay readable.
- Goldens and characterization hashes are never changed; v2 file names exist only in v2 projects.
- Agents' write permissions are rewritten for v2 (today they may not write `deliverables/`).
- The folder-name rule: the owner file-name rule asks for lower snake_case folders without `-`; the numbered folders are written `01_inputs`. If the owner prefers hyphens, that rule changes.

## Alternatives considered
- Keep `deliverables/TR-NNN/` and add views: the transmittal stays an owner of files; duplicates at scale.
- A `current/` copy of issued documents: a second storage location, violates the single source.

## Compatibility and rollback
Opt-in by `project_layout_version`; a migration tool with a dry run and a reversible log comes in Phase 7. Rollback: set the flag back to 1.

## Open points for the owner
Hyphen versus underscore in folder names; whether the issue package is offered; the numbering and status codes.
