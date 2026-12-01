# Client deliverable standard (draft, 2026-12-01)

Status: proposal for the owner's review; backlog PVW-99 to PVW-104 and PVW-112. It changes no output today. Origin: the owner's review of the first generated package of a reference project (correct numbers and structure, but written for the system, not for the client).

Principle: the user consumes engineering, not software internals. Every document is written for people: owner, project manager, engineering manager, purchasing, contractor, site supervisor.

## 1. Who reads what
| Reader | Looks for | Gets |
|---|---|---|
| Owner | what is built, why, cost-relevant risks, what to decide | summary, decision package |
| Project manager | scope, assumptions, risks, dates, open items | summary, risk register, index |
| Engineering manager | basis, calculations, reviews, readiness | design basis, calculation memory, readiness report |
| Purchasing | what to buy, quantities, equipment data, alternatives | equipment and quantity lists, datasheet requests |
| Contractor | what to execute, in which order, how to accept it | installer execution package |
| Site supervisor | drawings, details, tests, safety | construction drawings, test list |

## 2. Order of every document
1. **What are we building?** (one paragraph and one figure)
2. **Why?** (the owner's objective, in the owner's words)
3. **What problem does it solve?**
4. **What assumptions were made?** (each with its name, date, reason and what closes it)
5. **What risks exist?** (top five, plain language, with the action)
6. **What decisions remain?** (who decides, by when, options, consequence, recommendation)
7. **What must the installer execute?** (scope, sequence, acceptance)

Only then: calculations, tables, references and the technical annex. No engine name, file format, internal identifier or software term appears in the body; they appear, if at all, in the trace index.

## 3. Calculation memory entry
Every significant result is one entry with fixed fields, in this order:

| Field | Content |
|---|---|
| Result | the value and its unit, in one line |
| Criterion | what it must satisfy, and where the criterion comes from |
| Formula | the equation, with the meaning of each symbol |
| Inputs | each input with its value, unit and source id |
| Substitution | the equation with the numbers |
| Intermediate results | the values between substitution and result |
| Evidence | ids of the photographs, measurements, drawings and datasheets that support the inputs |
| Normative reference | standard, edition, clause, and the review state of the value (approved or pending review) |
| Conclusion | accepted, rejected or not verified, with the margin |

Example (Project 01 style, illustrative layout): selected DC string cable 6 mm2 copper; criterion voltage drop below 1 percent; formula drop = 100 x 2 x L x R x I / (n x Vmp); inputs L, R at 70 C, I, n, Vmp with sources; substitution; result 0.86 percent; evidence: image measurement of the structure and datasheet; reference: research table pending review; conclusion: accepted, margin 0.14 points.

A result no engine can verify is written "not verified" with the reason; a missing input is written "not available"; nothing is guessed.

## 4. Evidence chain, in both directions
Ids: **R** result, **C** calculation entry, **E** evidence item, **D** drawing, **A** assumption, **S** source, **N** norm record. Each conclusion lists its C, E, D, A, S and N ids; each E, D, A, S and N lists the R ids that depend on it. A **trace index** at the end of each document and in the transmittal shows both tables, so a reader can go from a number to its evidence and from a photograph to every number it supports.

## 5. Package
- **Deliverables index** (first page of the transmittal): per file, a plain-language title, what it shows, which calculation or run produced it, its folder and format, and its trace line (calculated in, rendered by).
- **Decision package**: the decisions the customer must take, with options, consequences and a recommendation.
- **Installer execution package**: scope, sequence, details, tests and acceptance, derived from the design and flagged preliminary until detailed engineering.
- **Evidence pack**: the photographs, measurements, drawings and datasheet pages cited, with caption and source.
- 3D deliverables for the user: STEP, DXF and the SolidCraft model; no legacy modelling macros and no internal command scripts in the list.
- File names follow the project's own nomenclature (project code, discipline, document type, sheet, revision), never the name of a board or an engine.

## 6. Language and status
One language per file, or fully bilingual text; never a mixed body. Every page carries the status of the document (draft, for review, issued) and, while norm values are unreviewed, the edit-mode mark.

## 7. Readability check (before issue)
Audience stated; the seven questions answered in order; no internal identifiers in the body; every acronym explained once; every number traceable by its entry; figures have captions and sources; the decisions section names who decides and by when; the installer section can be read alone.

## 8. Maturity of drawings and models
Preliminary: generic conceptual 3D (structure, modules, inverters, main equipment, primary cable paths) and reference drawings. Detailed: construction-level sheets and structural models. Detailed structural checks and as-built fidelity belong to later phases; their gaps are recorded and traceable.
