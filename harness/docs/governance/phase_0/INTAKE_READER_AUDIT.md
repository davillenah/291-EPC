# Intake-reader audit (Phase 0 deliverable)

**Status:** DRAFT for the owner (2026-11-30). A read-only audit: the code was read and one probe was run outside the repository with synthetic bytes; no file was changed. It checks the owner rule "any file in, read by the model" (every file handed over is read; a format that cannot be read is named in an error in English and Spanish that says which format to send instead; it is never skipped silently; protected files are read, never stored) against what the Harness has today. It is the input of BACKLOG item INP-01 and of Phase 3 (R-19, `RGS-14` to `RGS-17`).

## 1. What exists
| Piece | What it reads | Where |
|---|---|---|
| `epc_arch` reader (`sources.detect_kind`, `read`) | DXF, vector PDF, SVG, raster images **that are line drawings** | `src/engines/cad/arch/src/epc_arch/sources/` (dxf, pdf, svg, raster); the pipeline reads DXF plans in stage 3 (rule IV-05: an unreadable `.dxf` blocks the stage) |
| Errors of that reader | stable codes with English and Spanish text (ADR-0039): `err_file_kind`, `err_no_reader`, `err_image_not_drawing` (says to send a line drawing, a vector PDF or a DXF), `err_image_unreadable`, `err_pdf_too_many_strokes`, `err_image_too_many_strokes` | `epc_arch/messages.py` |
| Plugin `standard-ingest` | PDF of standards into rules (a workflow, not an input reader) | `.claude/plugins/standard-ingest` |
| Plugin `intake-analysis` and skill `structure-customer-input` | customer text (voice of customer, notes, documents) into structured requirements with open questions (`requirements.schema.json`) | `.claude/plugins/intake-analysis`, `.claude/skills/structure-customer-input` |
| Writers (not readers) | `.docx` (`report_docx.py`), `.xlsx` (`tables_xlsx.py`), PDF and DXF outputs | `epc_drawing` |
| The model itself | reads any file handed to it in a session (as done in the exercises of 2026-11-30) | not a harness function: there is no `read_input` the pipeline can call |

## 2. Probe results (synthetic bytes, `detect_kind`)
| Input | Result |
|---|---|
| DXF | recognised |
| PDF | recognised (as a drawing source; vector strokes) |
| JPEG or other raster | recognised as an image; a photograph is refused by `err_image_not_drawing` (names what to send) |
| **DWG** (binary CAD) | **`err_file_kind`: "the file is not a DXF, a PDF or an image"** |
| **DOCX, XLSX, PPTX** (zip containers) | `err_file_kind` |
| **EMF** (vector image used in presentations) | `err_file_kind` |
| **Plain text, CSV** | `err_file_kind` |

## 3. Audit by format
Columns: format; reader in the pipeline; behaviour when handed over; gap against the owner rule; effort to close (S, M, L); phase.
| Format | Reader | Behaviour today | Gap | Effort | Phase |
|---|---|---|---|---|---|
| DXF | yes (`epc_arch`) | read; a bad file blocks stage 3 | none for plans; no fact extraction (no source and page for a fact) | M | 2 to 3 (fact proposals) |
| PDF, vector drawing | yes (strokes) | read as a drawing | PDF as a **document** (text, tables, pages) has no pipeline reader; the model reads it in a session | M | 3 |
| PDF, scanned | no | `err_pdf_too_many_strokes` or unreadable | needs a named request or an image reader | M | 3 |
| Raster plan (PNG, JPG of a drawing) | partial (accuracy items ARQ-01 to ARQ-04, may be superseded by INP-01) | read with lower confidence | accuracy | L | later |
| Photographs | no (refused as "not a drawing") | the error says to send a line drawing | a photo is **valid input** for facts (status `observed`); there must be a path to the model with source recorded, never a refusal | M | 3 |
| DOCX | no | `err_file_kind` (generic, does not say what to send) | no reader; the message does not name an alternative | M | 3 |
| XLSX and CSV | no (outputs only) | `err_file_kind` | no reader; load lists and survey tables come this way | M | 3 |
| PPTX | no | `err_file_kind` | no reader; text and pictures (tables may be EMF or images) | M | 3 |
| Plain text, Markdown, JSON | partly (JSON answers) | text is `err_file_kind` | minutes and notes need a reader | S | 3 |
| **DWG** | no | `err_file_kind`, **no hint** | the rule asks for an error that **names the format to send instead (DXF or PDF)** | S (message), L (a reader is a future decision) | 3 |
| EMF, TIFF, other vector or image forms | no | `err_file_kind` | same; a table inside an image is not readable text | M | later |
| IFC, STEP, RVT (models) | no | `err_file_kind` | not needed for Phase 3; named request only | S | later |
| ZIP or folders of files | no | `err_file_kind` | unpack and read each file; register the container | S | 3 |
| E-mail and message files | no | `err_file_kind` | text and attachments | M | later |

## 4. Findings
1. **The rule exists, the harness reader does not.** `INP-01` (BACKLOG) lists it: only DXF plans are read by the pipeline; PDF and spreadsheets live in separate plugins; Word and images have no reader. This audit confirms it with probes.
2. **An unreadable format is not named.** The generic error `err_file_kind` ("not a DXF, a PDF or an image") does not say which format to send; only `err_image_not_drawing` does. Required: one bilingual error per unreadable format that names the format to send (for a DWG, a DXF or a PDF).
3. **A photograph is refused, but it is a valid input** for facts of status `observed`. A refusal by the plan reader must not be the answer to an intake file.
4. **There is no source recording.** The rule asks for the source and page of each piece. The plan reader returns primitives, not facts with a file id and a place.
5. **The model reads, the pipeline does not.** In a session the model reads any of these files; the pipeline has no function it can call. A `read_input` per format (INP-01 step b) is the gap, with data in and data out (ADR-0042), no files, clock or environment inside.
6. **Copyright.** Protected files are read and never stored; only the extracted data goes to a `.json` with a short citation. The check `RGS-17` (PDFs not kept) has no equivalent today.
7. **Delivered inputs that are not in the file set.** A specification may cite documents that were not delivered; today nothing lists them. The received-files register and the Information Request List must (Phase 3).
8. **Mixed unreadable content.** A readable file can hold unreadable parts (tables as images inside a presentation); the reader must report which parts were read and which were not, never succeed silently.

## 5. Requirements for the Phase 3 readers (input to `RGS-14` to `RGS-17`, `FCT-03`)
1. One reader per format family: DXF, PDF (document and drawing), spreadsheets and CSV, Word, presentations, images and photographs, text and Markdown, containers.
2. Each reader is a **pure function**: bytes and options in, structured content out, with the **source and page or place of each piece**.
3. Each reader reports what it **could not read** inside the file.
4. Every unreadable format answers a **stable code with English and Spanish text** that names the format to send instead (ADR-0039 pattern).
5. The result feeds **fact proposals** (`unreviewed`) with source; the model confirms and a person reviews.
6. Received PDFs are read and not kept; the register records origin and read status only.
7. Tests use synthetic files in each format; no real client file is a fixture.

## 6. Questions for the owner
1. Priority of formats for Phase 3 (suggested: DOCX, XLSX and CSV, PDF as a document, photographs, text, then presentations).
2. Whether a DWG reader is wanted (a future decision) or only the named request for DXF or PDF (proposed).
3. Whether the model-assisted reading of a photograph is acceptable as the way to obtain `observed` facts, with a person reviewing them.
