# INP-01 impact assessment on the ARQ and TRZ image-reading tasks (2026-11-29)

Status: assessment only. No task is closed or changed by it (owner decision 2026-11-29). It is not on the critical path of the Electrical MVP.

## Premise (INP-01, owner rule 2026-11-24)
Every file a person hands over is read by the Claude model; one reader per format gives the model text or structured data with source and page; an unreadable format is named in a bilingual error; protected files are read and never stored. Today `epc_arch` reads DXF plans and recognizes walls, rooms, doors and windows from vector strokes and from PNG and PDF images with classical computer vision (thresholds in `params.json`). Engines stay deterministic functions (ADR-0038): they take data in and give data out; the model is not inside an engine.

## What the premise changes
- For **raster and scanned plans**, the model can propose walls, rooms, scale and openings as structured data; the classical recognizer then becomes a deterministic cross-check and fallback, not the only reader.
- For **vector plans** (DXF, vector PDF) nothing changes: a deterministic reader is still the better source (exact geometry, no model error).
- The **review of what was recognized** (accept, correct, delete) matters more, not less: model output must be checked by a person before it feeds a calculation.

## Classification (assumptions marked A)

| Tasks | What they are | Class | Why |
|---|---|---|---|
| ARQ-01..10, ARQ-29..33 | Accuracy of the PNG recognizer: thin doors, wall IoU 0.50 to 0.70 against 0.90, scale from doors, area error, open spaces, label filter, wide openings, thickness, coordinate truth, false windows | **Partially Replaced** | A: a model reading the picture can supply scale, rooms and openings; the targets stay useful as the acceptance test of any reader (the measures remain), but the effort to push the classical recognizer to 0.90 on photos and PNG may not be needed |
| ARQ-38, TRZ-26, TRZ-29 | Photos with OpenCV perspective; scanned PDF and images (diagonal walls, door arcs, photographed plans) | **Obsolete (candidate)** | A: the model reads photographs and scans directly, which is the case INP-01 was written for. Confirm with a trial on real plans before closing |
| TRZ-30 | PDF of several pages, nested forms, page rotation | **Still Required** | INP-01 step (b) asks for source and page of every piece; the PDF reader must handle pages and rotation whoever reads the content |
| TRZ-28 | Accept, correct or delete each recognized element | **Still Required** | Becomes the review step for model-read plans; raise its priority if INP-01 goes ahead |
| TRZ-27 | Try with real plans and tune thresholds | **Partially Replaced** | Tuning thresholds stays valid for vector plans; for raster the trial becomes the INP-01 trial |
| TRZ-31 | Plans with much detail: simplified background | **Still Required** | Display problem of the editor, independent of who reads |
| ARQ-20, 21, 22, 34 | Speed of the PNG recognizer (15 to 21 s), mask cache, own CI | **Partially Replaced** | Worth doing only if the classical recognizer stays on the main path |
| ARQ-18, 23 | PNG against SVG renderer and visual regression | **Still Required** | Test tooling for drawings in general |
| ARQ-11..17, 24, 25, 26, 35, 36 | Sheet layout and cosmetics, fonts, logos in DXF, backend composes the IRAM sheet, editor coordinate strip | **Still Required** | Output side, not reading |
| ARQ-39, 40, 41 | Authoring non-rectangular rooms, review of recognized rooms, board against a wall | **Still Required** | Not reading |
| ARQ-42..46 | 3D, sections, disciplines, LOD 400 (text says done 2026-11-15, now partial) | **Still Required** | Not reading |
| TRZ-08..25, 32 | Editor modes, touch, rules of separation, coordination | **Still Required** | Editor, independent of the reader |

Counts of the table: Obsolete (candidate) 3, Partially Replaced 20, Still Required 41, 64 open tasks in all. These counts are an estimate from titles and first lines, not from running the recognizer.

## Proposed handling (nothing applied)
1. Do the INP-01 trial first: read two or three real raster plans with the model and compare with the truth the ARQ tasks already hold (counts of doors, windows, room areas).
2. If the model meets the ARQ accuracy targets, mark the **Partially Replaced** group as replaced and the **Obsolete (candidate)** group as obsolete, by the owner's decision, with the date and the trial as evidence.
3. If it does not, keep the classical recognizer and its targets.
4. In both cases keep TRZ-28 (review of what was read) and TRZ-30 (pages and source).

Research-derived items: the claim that a model can read plans as well as the targets ask is an **assumption (A), Pending Verification** by the trial of step 1.
