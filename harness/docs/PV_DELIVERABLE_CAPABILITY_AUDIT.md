# PV deliverable capability audit (2026-12-01)

Question: can Harness produce everything a consulting engineer would hand to a client for a photovoltaic project? This is a capability audit, not a workflow review.

Method. A reference project (an off-grid PV array on a long narrow existing steel structure) was run two ways: (1) by a project script that called the engines directly (the 12-report preliminary package), and (2) through the **designed final-user path**: the landing form (`harness/tools/landing`, `server.handle`) that creates the project and runs the 12-stage pipeline (simulation folder `tmp/p01_landing`, git-ignored). The first path under-used the platform: the second produced the real product. Both gave the same numbers (52 modules, 37.44 kWp, 30 kW AC, 55,619 kWh per year for the same azimuth and tilt), which is a consistency check of the engines. Every status below was verified by running or reading the code; the files named are what the second path wrote.

Status: **A** produces it; **B** produces it partially; **C** does not produce it.

## 1. What the designed path produced (28 files, transmittal TR-001)
| Folder | Files |
|---|---|
| 01_SLD | board single line (`SLD_TGBT.dxf`, table) |
| 05_3D | `TGBT_pv_model_3d.dxf`, FreeCAD macro |
| 06_DOCUMENTS (DOCX and PDF) | calculation memo (low voltage board), descriptive report, design basis, project summary, PV memorandum (1 page), PV yield study (2 pages), terminal block list |
| 07_TABLES | one workbook with the tables of the documents |
| 08_PV (IRAM sheets, DXF) | layout, stringing, cabling, single-line and equipment detail sheets, each marked "draft: reference drawing, values not verified" |
| root | transmittal PDF with SHA-256 of every file |

## 2. Resource assessment
| Output | Status | Evidence and gap |
|---|---|---|
| PVGIS weather acquisition | **A** | `epc_pv.weather`; the landing calls it (`pv.fetch_weather`) and stores `inputs/weather/weather_pvgis.json` with its source record |
| Typical meteorological year | **A** | 8760 hourly values in that file |
| Monthly irradiance | **C** | only monthly AC energy is reported; no monthly GHI, DNI, DHI, temperature table |
| Plane-of-array irradiance | **B** | annual value per array in the yield study; hourly values are computed and not output |
| Irradiance diagrams | **C** | no chart in any PV document; the report engine can draw figures but the PV documents use none. No irradiation disk exists in any branch (searched `dev`, `feat/*`, the marketplace build and the dev worktree) |
| Solar resource report | **C** | no document; the yield study holds a few annual figures |

## 3. Shading
| Output | Status | Evidence and gap |
|---|---|---|
| Horizon profile | **C** | not in the engine |
| Obstacle model | **B** | `epc_pv.shading`: prisms with height on the plane of a roof, from a DXF; no site obstacle list for ground or structure plants, no geographic positions (backlog PVW-77) |
| Shade diagrams | **C** | none. The abacus method exists **only as reference data**: `epc_pv/data/feasibility/shading_loss_tables_ar.json` (24 jurisdictions, 30 tables of 14 hour bands by 4 sun-path strips, loaded through `equipment.reference`); no function uses it, no DXF or report figure is produced from it |
| Hourly losses | **B** | computed internally (21st of each month, every 30 minutes, direct beam only, lower bound); not output; the landing form has no obstacles, so no shading enters the yield |
| Annual shading report | **C** | no document |
| 3D shading model | **C** | none |

## 4. Geometry and drawings
| Output | Status | Evidence and gap |
|---|---|---|
| Layout plans, module placement | **B** | `epc_drawing.pv_diagrams` writes layout and stringing plans on an IRAM sheet; for a 134 m by 1.5 m strip the whole plan fits one view and cannot be read (no detail views, no break scale) |
| Equipment placement plans | **B** | inverter and station positions come from the layout engine on a plane; no elevation, no mounting on supports, no user placement |
| Cable route drawings | **B** | cabling plan is schematic from the layout; no real routing, no lengths on the drawing; PV AC routing is **C** |
| Top view drawings | **A** | all plans are top views |
| 3D model | **B** | `pv_model3d` DXF and FreeCAD macro: reference geometry (tables, posts, rails, pads), "drawing conventions, not a structural design"; not the real structure |
| Construction drawings | **C** | every drawing is a draft marked as a reference; no mounting details, base details, board assembly or tray details |

## 5. Structure
| Output | Status | Evidence and gap |
|---|---|---|
| 3D structure model | **C** | generic posts and rails only |
| Wind load model | **B** | `epc_structures.wind` and the stage `pv_structure` give a wind memorandum when `engine_inputs.pv.structure` is supplied; the landing form does not ask for it (the simulation had none); net pressure coefficients are inputs the engine does not hold |
| Structural utilisation factors | **C** | none |
| Member checks | **C** | none |
| Foundation reactions | **B** | table forces, pile pull-out, short pile, footing pressure; no reactions per support of an existing structure |
| Base reinforcement calculations | **C** | none |

## 6. Electrical
| Output | Status | Evidence and gap |
|---|---|---|
| Single line diagram | **B** | board single line is generated; the PV single line is a block diagram (inverters to a generic "LV/MV station"): no protections, combiners, SPD, earthing, no off-grid stage |
| String diagrams | **B** | stringing plan shows strings per table; no wiring diagram with cable data |
| DC routing drawings | **B** | schematic cabling plan |
| AC routing drawings | **C** | none for the PV |
| Cable schedules | **B** | low voltage board cable list exists; the DC string cables (`pv_dc_cables`) are not scheduled |
| Protection schedules | **B** | board protections from the LV calculation; DC fuse need computed, no PV schedule |

## 7. Calculation traceability
| Output | Status | Evidence and gap |
|---|---|---|
| Calculation memory | **A** for the LV board, **B** for the PV | `calculation_memo` covers the board; `pv_memorandum` is one page and says every value comes from the engine |
| Formula traceability | **B** | `docs/formulas.md` and a norm register record per value exist; the reports do not show formulas |
| Input values | **B** | `design_basis` lists profile inputs with their source path; the PV inputs and equipment data are summarised |
| Intermediate results | **C** | hourly and per-step values are not output |
| Standards references | **B** | listed in the LV memo; PV values are Research-Derived with no clause |
| Calculation sheets | **B** | tables in one workbook; not per calculation with equations |

## 8. Final-user principle: answer, calculation, evidence, drawing, assumptions, traceability
Status **C**: no deliverable links a conclusion to its calculation, its evidence (photographs, image measurements, drawings), its drawing, its assumptions and its traceability. Facts, runs and transmittal hashes exist separately; the transmittal lists files and hashes, not the chain behind each number.

## 9. Other findings of the designed path
- The guided form has two modes for PV (ground, roof) and an earthing system list of TT, TN, IT; an off-grid array on an elevated structure fits neither.
- Documents mix languages inside one file (Spanish body, English headings); the bilingual rule is not met uniformly.
- The yield study reports 56 modules fit while the design uses 52: two counts in one report.
- The wind, DC cable, DC protection, earthing, lightning and O&M sections exist in the pipeline but the form does not ask for them: they were not produced.

Backlog: PVW-79 to PVW-97 (this audit), PVW-62 to PVW-78 (earlier gaps).

## 10. Verification note (2026-12-01)
The owner stated that an irradiation disk and a shading abacus are implemented, versioned and integrated with DXF output and report figures. Searched in every local branch, the dev worktree, the marketplace build and the whole tree except `.local`, `local` and `tmp`: the only trace is the abacus data file above. If they live elsewhere (another repository, `local/`, a branch not fetched), the path is needed; until then they are recorded as data (abacus) and missing (disk): PVW-98.
