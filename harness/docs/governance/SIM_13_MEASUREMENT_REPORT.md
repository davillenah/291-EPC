# SIM-13 · Measurement report: how a building plan uses its sheet (2026-11-29)

Status: measurement finished. Owner decision of 2026-11-29: **P3 accepted** (current format and scale behaviour kept), **P4 implemented** (informational note, section 8), **P1 and P2 deferred** (backlog SIM-20). No drawing, scale or DXF change. The simulation lives only in `tmp/sim13_building/` (git-ignored, never committed, no golden touched, no norm value touched). It is fictional data, edit mode, run through the designed interfaces: the plan was drawn with `python -m epc_arch.author`, the project was made with `api.init_project`, and the run is `api.run_pipeline` with `engine_inputs.building` and the DXF in `inputs/plans/`. Measurement scripts only read the output.

## 1. The simulation
- One floor "PLANTA BAJA", six rooms (living room, kitchen, bathroom, three bedrooms), 14 × 10 m between wall axes, walls 0.20 m, five doors, six windows. Board in room PB-01, one lighting luminaire type, one lighting circuit per the building design.
- Full pipeline, 12 stages: 11 `ok`, stage 4 `not_available` (no transformer section), 9 findings. Sheets produced: `plan_PB_sheet.dxf` and `lighting_PB_sheet.dxf` (04_PLANS), format A1 (the default), scale not given (so the engine chooses).

## 2. Measurements (as required)

| Item | Value |
|---|---|
| Building dimensions (all layers, plan units) | 14.20 × 10.20 m |
| Free area of the A1 sheet (without title block and margins) | 786 × 482 mm |
| Scale selected | 1:25 (the next larger drawing, 1:20, would need 710 × 510 mm: 106 % of the height, does not fit) |
| Drawn size on paper | 568 × 408 mm |
| Sheet use | 72 % of the free width, 85 % of the free height, **61 % of the free area** |
| White space | **39 %** (an effect of the aspect ratio of the building, 1.39, against the free area, 1.63, and of the step between standard scales) |
| What sets the extents | only the wall layer `291-A-WALL-FULL-N` (removing it shrinks the extents by 35 %); every other layer (lighting, trays, conduits, annotations, areas, board) changes the extents by 0 % |
| Circuits over walls | conduit polylines: 0 of 20.8 m (0 %); tray outlines: 0.4 of 36.1 m (1 %) |
| Draw order | electrical layers come first in the file (entities 0 to 96), the walls after them (97 to 115), and no sort-entities table exists; walls are closed polylines without fill, so they hide nothing |

Both plan sheets are equal in these figures (the lighting plan draws the same walls).

## 3. What was not reproduced
The observation "the building uses little of the sheet and the circuits cover the walls" (B-10, from an earlier simulation whose building and files were not found) is **not reproduced** for this 14 m house: the scale is the largest standard one that fits and the use is 61 %; circuits do not overlap walls.

## 4. What was found instead (a structural cause, measured with a what-if on plan size)
`plan_sheet.STANDARD_SCALES` has a gap between 1:25 and 1:50. A plan too large for 1:25 jumps to 1:50 and then uses only part of the sheet. Measured on A1 with plans of aspect ratio 1.4:

| Plan width × height | Scale now | Free area used |
|---|---|---|
| 14 × 10 m | 1:25 | 59 % |
| 16 × 11 m | 1:25 | 77 % |
| **18 × 13 m** | **1:50** | **24 %** |
| **20 × 14 m** | **1:50** | **30 %** |
| **24 × 17 m** | **1:50** | **43 %** |
| 28 × 20 m | 1:50 | 59 % |
| 40 × 29 m | 1:75 | 54 % |

Of 28 plan sizes between 6 and 60 m, 9 use less than 50 % of the free area. The worst range is plans from about 17 to 26 m wide: a small or medium building on A1 looks small. This is the most probable cause of the earlier observation; it is a consequence of the scale list and of the default format A1, not of a bug. `test_plan_sheet.py` pins the current rule.

## 5. Proposals (none implemented)
- **P1 · Choose the format from the plan.** With no `sheet_format` given, take the format and standard scale that give a good use and a legible scale, instead of always A1. Measured with the real free areas of each format (A4 165 × 194 mm, A3 365 × 184, A2 539 × 308, A1 786 × 482, A0 1129 × 708): a 20 × 14.3 m plan uses 30 % on A1 (1:50), **69 % on A2 (1:50)**, 57 % on A0 (1:25); an 18 × 12.9 m plan uses 25 % on A1, 56 % on A2 (1:50), 73 % on A0 (1:20); a 24 × 17.1 m plan uses 43 % on A1, 44 % on A2 (1:75), 61 % on A3 (1:100), 82 % on A0 (1:25). The rule needs a legibility limit (the smallest acceptable scale and the formats the organization prints), which is the owner's. Standard scales and formats only. It changes the default (A1) that BACKLOG ARQ-11 says to decide first, and the DXF bytes of every plan sheet, so the owner decides and any golden that pins a plan sheet is re-recorded once.
- **P2 · Add 1:30 and 1:40 to the scale list.** With them the same plans use 68 % to 84 % (what-if: 18 × 13 m 1:30 68 %; 20 × 14 m 1:30 84 %; 24 × 17 m 1:40 68 %) and the sizes below 50 % fall from 9 to 5. **Standards decision**: whether 1:30 and 1:40 are accepted scales for the owner's drawings is **Research-Derived, Pending Verification** (ISO 5455 lists no 1:25, 1:30 or 1:40; the list in the code already carries 1:25, 1:75, 1:125, 1:150; IRAM 4504 was not consulted). Only a person decides.
- **P3 · No code change: use what exists.** `engine_inputs.drawings.sheet_format` (A0 to A4) and `paper_scale` already override the choice per project. The guide of `engine_inputs` (REC-12) could name them in the form question for drawings.
- **P4 · Report the use.** An advisory `note` finding when the plan uses less than 40 % of the free area, with the format and the scale that would raise it (it needs the free area, which `plan_sheet` computes; the finding would be written by the stage, not by the engine, so no DXF byte changes).
- **P5 · Layer order.** Only if the complaint "circuits cover the walls" is reproduced with a real plan: draw the walls first. Today there is no evidence, so no change.

## 6. Limits of this measurement
One fictional building, one floor, edit mode; the plan comes from the authoring tool (clean walls), not from a real, cluttered DXF; no exterior areas or long annotations; the original B-10 files were not found. A real plan with far elements (backdrop, legends) could enlarge the extents; the leave-one-layer-out table in section 2 is the method to check it.

## 7. Reproduce (tmp only)
`tmp/sim13_building/`: `description.json` (the building), `run_sim.py` (project and run), `measure.py`, `measure2.py`, `measure3.py` (measurements). They are not versioned.

## 8. P4 implemented: the informational note (2026-11-29)
- `epc_drawing.export.plan_sheet.compose` returns one more number, `use_pct`: the share of the free area of the sheet that the plan fills (same formula as section 2). The sheet, the scale and the DXF are exactly as before.
- Stage 10 turns it into a `note` finding for every plan or PV sheet below **40 %** (`plan_drawings.LOW_SHEET_USE_PCT`). The action says that nothing was changed and names `drawings.sheet_format` and `drawings.paper_scale` as the way to a fuller sheet. English and Spanish text, the Spanish after ` / ES: ` inside `action` (the project state schema has no `i18n` field).
- **Why 40 %:** a presentation heuristic of the harness (a design default, not a norm value; marked so in the finding). The measured house uses 61 % and stays quiet; the plans that looked small use 24 to 43 % on A1, so the threshold catches the worst of that range without warning about ordinary sheets. The owner can change the constant; it never changes a drawing.
- Checked on the simulation: the 14 m house gives no note; a 20 x 14 m house gives two (30.3 % on A1 at 1:50).
- A first version of the finding used `i18n` and a new verifier name and stopped the run when the state was written: the schema refuses both. Fixed before it was recorded as done; the test `test_sheet_use_note.py` now validates both new findings against the state schema. The same risk may exist in the receptacles slice (backlog REC-15).
