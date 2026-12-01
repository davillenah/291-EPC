# PLG-01 · Proposal A: one specification structure (2026-11-29)

Status: proposal for later formal review. It does not block the MVP (owner decision 2026-11-29: document the assumptions and continue). Nothing here is a norm value.

## 1. What exists today
- **Stage 11 already builds a draft specification** (`stages/specification.py`) with a structure marked provisional: 11 sections, built only when stage 3 routed the floors. Every figure comes from the run (load list, lighting and routing, voltage-drop limits, cable list); every missing datum is a `gap` block with who must give it.
- Three structures coexist (BACKLOG PLG-01): the new agent with 16 sections in one file, the old skill with 9 chapters, and the verifier (`specification_verifier`) that expects ten `NN_Name.md` files plus `00_Index_and_Control.md`.
- The harness document flow: structured document (sections of blocks) → renderers (`rendering.py`) → PDF, Word, workbook. The user never sees Markdown or JSON (rule of the project), so a specification is one structured document rendered to PDF and Word, not ten files.

## 2. Proposal A
**One structured document, 11 sections, rendered as PDF and Word. This is the structure stage 11 already produces; Proposal A adopts it as the standard and aligns the other two to it.**

| # | Section | Source in the run | Replaces (9-chapter skill) | Replaces (16-section agent) |
|---|---|---|---|---|
| 1 | Objective | project profile | Scope and generalities | Objective |
| 2 | Scope | areas and loads of stage 3 | Scope and generalities | Scope |
| 3 | Descriptive memo | routing and circuits of stage 3 | Descriptive report | Descriptive memo |
| 4 | Normative framework | profile, norm records | Standards | Normative framework |
| 5 | General conditions of execution | fixed text blocks | Execution | General conditions |
| 6 | Technical requirements | protections, cables, boards (stage 6, cable list) | Materials and equipment | Technical requirements |
| 7 | Tests | fixed text blocks | Quality controls | Tests |
| 8 | Acceptance criteria | voltage-drop limits of the calculation | Quality controls | Acceptance criteria |
| 9 | Technical documentation | the deliverables of the package | Delivery documentation | Technical documentation |
| 10 | Responsibilities of the contractor | fixed text blocks | Warranties, responsibilities | Responsibilities |
| 11 | Provisional and final reception | fixed text blocks | Warranties | Reception |

Rules:
1. Numbering and layout are the renderer's job, never typed in titles (the Pandoc rules of `document_verifier` stay valid for any Markdown text).
2. No number is written by hand; no norm value is invented; a missing datum is a `gap` (`[DEFINIR]`) with an owner.
3. Makes and models are given as a reference or an approved equivalent, never as the only option (already in the stage).
4. The text of the fixed sections (5, 7, 10, 11) is data in the stage today; if the owner prefers to edit them, move them to a text catalogue (one source, ADR-0012). Every user-visible text carries English and Spanish.
5. The agent `electrical-spec-writer` writes only text blocks into this structure; it does not change the structure.

## 3. Assumptions (Research-Derived, Pending Verification where noted)
- **A1** One document is better than ten files for a client who reads PDF and Word; the order of the 11 sections follows common technical-specification practice (objective, scope, norms, execution, requirements, tests, acceptance, documentation, responsibilities, reception). Research-Derived, Pending Verification: no external reference was consulted in this proposal; the order comes from the existing stage and from the correspondence already written in PLG-01.
- **A2** The owner may later add sections (for example warranties as its own section 12); adding a section does not change the others.
- **A3** The specification stays a draft: never approved by the harness.

## 4. Work Proposal A implies (not started)
- PLG-02: a mode of `specification_verifier` for one structured document instead of `NN_Name.md` files (obligations, repeated standards, commercial text).
- PLG-03: rewrite steps 2, 5 and 6 of the skill for the 11 sections.
- PLG-05: restrict where the agent may write.
- E4-02: the agent writes the text of sections 3, 5, 7, 10 and 11 into the structure.
- PLG-04: compare with a real specification (the HVAC part of `incoming/`); needs the owner's file.

## 5. Decision for the formal review
Accept A as the standard (recommended: it is already built and tested), or replace it with the owner's own structure; in both cases only `STRUCTURE` and the section list in `specification.py` change.
