# PV deliverable capability audit (revision 2, 2026-12-01)

Question: can Harness produce everything a consulting engineer would hand to a client for a photovoltaic project? This is a capability audit, not a workflow review.

**Revision 2 replaces revision 1.** Revision 1 was done on a local clone that was 133 commits behind `origin/dev` (the clone sat on `baseline/pre-discovery`; the remote had the irradiation disk, the shading abacus, the PV report package, the SolidCraft 3D and more). Several "missing" verdicts were wrong. This revision reads `origin/dev` at 6b8db79 (read-only: `git ls-tree`, `git show`, `git archive` to a scratch folder) and runs the designed final-user path from that code.

Method. The reference project (an off-grid PV array on a long narrow existing steel structure) was run through the designed path: guided form (`harness/tools/landing`, `server.handle`) -> project creation -> 12-stage pipeline -> deliverables. Statuses: **A** produces it; **B** partial; **C** missing. The run used a recorded PVGIS file (no repeated query).

## 1. What the designed path produced (origin/dev)
Stages 1 to 11 ran and wrote about 60 files: DXF sheets on IRAM sheets (layout, stringing, cabling, single line, equipment detail, **irradiation disk**, **shading abacus**), 3D model (DXF, SolidCraft script and **STEP**), PDF and Word documents (calculation memo, design basis, descriptive report, project summary, **PV calculation memorandum**, **PV descriptive report**, PV summary, PV yield study, economic and savings memos, terminal list), a workbook. Stage 12 (transmittal) stopped: "two files of one transmittal share a name" (backlog PVW-105).

## 2. Resource assessment
| Output | Status | Evidence and gap |
|---|---|---|
| PVGIS weather acquisition, typical year | **A** | `epc_pv.weather`; the form calls it and stores the answer with its source record |
| Irradiation by orientation | **A** | `epc_pv.disk` (annual irradiation on every tilt and azimuth as a percentage of the best plane), `epc_draw.pv.disk` DXF sheet, figure in the report (`epc_report.pv.figures`) |
| Plane-of-array irradiance | **B** | annual value per array and the disk; hourly values are not output |
| Monthly irradiance | **B** | monthly energy is reported; no monthly irradiation table |
| Solar resource report | **B** | `shading_section` carries disk and abacus in the PV memorandum; no standalone resource report with monthly GHI, DNI, DHI, temperature |
| Real radiation series for the disk and abacus | **B** | today they use the run's weather (backlog PVX-16 e) |

## 3. Shading
| Output | Status | Evidence and gap |
|---|---|---|
| Shading abacus (cells A1 to D14) | **A** | `epc_pv.abacus`, `epc_draw.pv.abacus` DXF sheet, report figure; produced by stages 3 and 10 in the normal run |
| Far horizon, row shading, near obstacles | **A** in the engine | `epc_pv.shading` (`site.horizon`, `row_shading`), `epc_pv.nearshade` (boxes on the ground) |
| Obstacle and horizon inputs in the guided form | **C** | the form has no obstacle or horizon fields, so none enters a run (backlog PVW-81) |
| Hourly losses, annual shading report | **B** | losses computed; the memorandum has a shading section; hourly values not output |
| Electrical mismatch of shaded strings | **C** | waiting for a model choice (PVX-14) |
| 3D shading view | **C** | none |

## 4. Geometry, drawings and 3D
| Output | Status | Evidence and gap |
|---|---|---|
| Layout, stringing, cabling plans, top views | **A** for ground and roof plants | `epc_draw.pv.diagrams`, on IRAM sheets with title block |
| A long narrow structure (134 m by 1.5 m) | **C** in the form | ground mode: the default station (2.5 m deep) must fit the usable width, so a 1.4 m strip is refused; rooftop mode: the default walkway makes 1.5 m too narrow; the run had to use a 4 m wide site as a stand-in (a different design: 104 modules). Backlog PVW-82, PVW-95 |
| Equipment placement | **B** | positions from the layout engine on a plane; no elevation or supports; inverter pad warning for rows (PVX-05) |
| Cable route drawings | **B** | schematic cabling plan from the layout |
| 3D model | **A** for a conceptual model | `epc_draw.pv.model3d` (DXF), SolidCraft script, STEP and the FreeCAD macro (disabled by the owner); generic parts, not the real structure; the owner accepts a conceptual model for now |
| Construction drawings | **C** | every sheet is a draft marked as a reference |

## 5. Structure
| Output | Status | Evidence and gap |
|---|---|---|
| Wind load model | **B** | `epc_structures.wind` and the stage `pv_structure` when the section is supplied; the form does not ask; net pressure coefficients are not held by the engine |
| Foundation reactions | **B** | table forces, pile pull-out, short pile, footing pressure |
| 3D structure model, member checks, utilisation factors, base reinforcement | **C** | later maturity stage (owner, 2026-12-01); gap recorded (PVW-71, PVW-88, PVW-89) |

## 6. Electrical
| Output | Status | Evidence and gap |
|---|---|---|
| Single line diagram | **B** | PV block diagram to a station; no protections, combiners, SPD, earthing, no off-grid stage |
| String diagrams | **B** | stringing plan |
| DC cable, DC protection, earthing, O&M | **B** | engine modules and pipeline stages exist; the form does not ask for them, so the summary says "not available" for DC cable, AC cable, protections and earthing (PVW-94) |
| Cable and protection schedules for PV | **C** | the DC string cables are not scheduled |
| Off-grid operation, storage, charger load | **C** | no off-grid mode, no load, no battery in the form or the engine; the catalogue holds one off-grid inverter-charger record that the string design excludes |

## 7. Calculation traceability
| Output | Status | Evidence and gap |
|---|---|---|
| Calculation memorandum with data, formula, substitution, result, criterion and verdict | **A** | `epc_report.pv.calc_memo` (ADR-0043): items with codes ([C-05], [C-07]...), "not available" and "not verified" stated, compliance counts in the summary. It covers strings and the DC/AC ratio; cables, protections, earthing and structure appear as "not verified" because their inputs are not asked |
| Formula traceability, inputs, intermediate results | **B** | formulas shown for the verified items; intermediate hourly values not output |
| Standards references | **B** | LV memo lists norms; PV values are Research-Derived without clause |
| Calculation sheets | **B** | tables in one workbook |
| Descriptive and economic reports | **A** | `narrative` (plant, savings, economics) with "no figure invented" |

## 8. Final-user principle (answer, calculation, evidence, drawing, assumptions, source, traceability)
Status **C** for the chain as a whole: the memorandum links a result to its formula, but no deliverable links a conclusion to its evidence (photographs, image measurements, drawings), its drawing and its assumptions, in both directions (PVW-91, PVW-101). The readability of the documents for a client is not yet designed (PVW-99).

## 9. Other findings of the designed path
- The form offers TT, TN, IT for earthing only; two PV modes (ground, rooftop).
- Documents mix Spanish and English inside one file.
- Stage 12 fails with "two files of one transmittal share a name" on this project.
- The descriptive report says "the client did not describe the need": the guided form has no field for the objective of the project (PVW-99).

## 10. Corrections to the first revision and to earlier backlog items
Wrong in revision 1 (stale clone): irradiation disk (exists), shading abacus (exists, with DXF sheets and report figures), horizon and obstacle shading in the engine (exist), calculation memorandum with formulas (exists), PV descriptive reports (exist), STEP 3D (exists), figures in reports (exist for disk and abacus). Still valid after the check: no off-grid or battery in the form or engine, no net pressure coefficients in the structures engine, no obstacle or horizon fields and no wind, cable or earthing sections in the form, earthing list without TN-S.

Backlog: PVW-79 to PVW-106 (this audit), PVW-62 to PVW-78 (earlier gaps; re-verified against origin/dev in PVW-106).
