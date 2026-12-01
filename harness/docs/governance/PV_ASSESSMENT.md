# Photovoltaic · maturity assessment and gap analysis (2026-11-29)

Basis: `docs/backlog_views/renewables.md` (generated from `BACKLOG.md`), `src/engines/calculation/pv` (`epc_pv`), the PV stages of `src/disciplines/electrical_lv/stages` (`pv_stage.py`, `pv_feeders.py`, `pv_drawings.py`), the PV drawings in `epc_drawing`, reference project `reference_pv_plant`, the gate run of 2026-11-29. No external research was used. PV has no discipline code of its own yet: it lives inside the electrical pipeline and the calculation engines; the `renewables` skeleton (REC-03) is only a contract.

Counts (tasks with prefix PV or PVX): DONE 4, PARTIAL 7, MISSING 5, BLOCKED 0, DEPRECATED 0 (16 in all). Seventeen more tasks of other disciplines mention PV (list at the end of the view).

## 1. Existing
- **Engine `epc_pv`** (24 modules): irradiance, solar position, weather (PVGIS), thermal model, strings, power, layout, flat-roof and roof fill, orientation and tilt choice, module pick, equipment records (inverters from 10 data sheets, structures, module technologies, accessories), time zone, roof DXF reader.
- **Pipeline:** stage 3 PV section (`pv_stage`), plant AC feeders per inverter into the board (`pv_feeders`), PV drawings and 3D (`pv_drawings`, `pv_model3d`, `pv_roof_model3d`, FreeCAD macro), PV yield study, BOQ lines for modules, strings and inverters.
- **Drawings:** roof plans (layout, string wiring, reference DC cabling), plant single-line with library symbols (`pv_module`, `dc_disconnect`, `energy_meter_kwh`, inverter), 3D in blocks and sectors up to 206 MWp, equipment detail sheet, part library (50 parts of 85 records).
- **Landing:** minimal PV project form (structure and place), alternatives compared automatically.
- **Knowledge:** diagram knowledge for PV devices (57 devices mapped) and lessons LL-0001..0006.

## 2. Functional (done and covered)
A fictional ground or roof plant is built from a minimal form: the engine fills the site with modules, picks module, inverter, tilt and orientation, computes strings and yield, draws roof plans, single-line and 3D, sizes one AC feeder per inverter, and lists material. `reference_pv_plant` finishes its 12 stages in the reference run (BACKLOG GEN-02). Stress tested up to a 206 MWp plant (75 s). Economics only with the client's own energy price (nothing invented).

## 3. Partial (7)
PV-12 (equipment data connected; ambiguous inverters need a person), PV-13 (2D and 3D equipment detail; missing braces, brackets, frame section), PVX-02 (big-plant sheets not split), PVX-06 (board grows with the plant; DC cables and protections missing), PVX-09 (alternatives compared; foundation and cost not), PVX-10 (part library; needs data), PVX-12 (PV symbols; combiner and AC protections missing).

## 4. Missing
1. **DC side:** string cables and DC protections (string fuses, isolator sizing) and PV earthing: need norm values from a source the owner provides (PVX-13a, DGM-05, DGM-07). Three open source conflicts exist (string fuse factor, RCD type, rapid shutdown).
2. **Grid and load:** generation as a line of the load list, grid connection, self-consumption, protections and short-circuit contribution (PV-10 list).
3. **Documents:** PV memorandum, quantities (beyond the BOQ lines) and RFQ for PV (PV-10).
4. **Mechanical:** wind suction and ballast (no wind value in the norm register; results carry `roof_wind_pending`), non-rectangular roof planes, mixed roof and ground plants (PVX-03), placing roof planes on a building model (PVX-04 left).
5. **Design decisions:** inverter place between rows (PVX-05), accessory selection rule (combiner per N strings), structure choice by site and foundation (PVX-09/10).
6. **Yield and economics:** shading from obstacles, inverter curve, degradation, CAPEX, O&M, LCOE, feasibility (AUD-03: `epc_pv` does not yet read `row_spacing_kf`, losses, solar resource, tracker ratio, monthly temperature, STP25000 curve, `feasibility/*`).
7. **Commissioning and operation:** IEC 62446-1 commissioning, O&M plan, medium voltage (PV-10 list).
8. **Tooling:** web viewer of the part library (PVX-11), FreeCAD macro never run inside FreeCAD (PVX-07 left), STEP/FCStd output, interface to FreeCAD model as input.
9. **Environment:** the `timezonefinder` package is not installed in the repo environment; it makes `engine-pv` and 8 landing tests fail in the gate.

## 5. Findings of this review
- **F-1** PV tasks sit under the epic "En espera / Arquitectura (ARQ)": the epic grouping in `BACKLOG.md` misleads; the generated view groups by ID prefix to avoid it.
- **F-2** PV has no discipline module; stages are in `electrical_lv`. For parallel work (REC-03) a move to `renewables` is needed once ADR-0038 conversions allow (REC-06).
- **F-3** Missing norm sources: AEA 90364-7-712, IEC 62548, IEC 62446-1, NEC 690 were read only through secondary sources (DGM-06). Everything stays `pending review`.
- **F-4** PV-10 and PVX-13 are long compound tasks; they should be split into one task per item so status is visible.

## 6. Photovoltaic MVP (proposal)
Definition: from a site and a minimal form, a PV plant (roof or ground, one area) gives a coherent, drawn and documented draft package in edit mode, including the DC side, with every value traceable and `pending review`.
Required, in order:
1. Fix the environment: install `timezonefinder` (or make the offline fallback explicit) so the gate is green.
2. DC string cables and protections, and PV earthing, recorded as `pending review` records. Where the owner has no standard at hand: **Research-Derived, Pending Verification** values from public references, never silently authoritative.
3. Generation as a line of the load list and grid-connection protections (PV-10).
4. Complete single-line: combiner and AC protections (PVX-12) and the missing symbols (DGM-03).
5. PV documents: memorandum, quantities, RFQ.
6. Wind and ballast with a value in the register (also pending review), or a clear "not calculated" in the deliverable (already `roof_wind_pending`).
7. Wire the JSON references into `epc_pv` (AUD-03).
Not needed for the MVP: mixed plants (PVX-03), viewer (PVX-11), STEP/FCStd, MV.

## 7. Photovoltaic production ready (proposal)
MVP plus: norms read and values verified by a person (DGM-05/06 conflicts closed, rapid shutdown, string fuse factor, RCD type); inverter data sheets confirmed (PV-12); structure and foundation selection with prices (PVX-09); shading, inverter curve, degradation, economics and feasibility with CAPEX and O&M references verified; mixed plants and non-rectangular roofs (PVX-03); inverters between rows decided (PVX-05); IEC 62446-1 commissioning and O&M plan; MV connection; FreeCAD macro verified in FreeCAD and STEP/FCStd output; PV moved to its own discipline module with independent tests; reference PV projects green in the weekly simulation.

## 8. Gap analysis: current state vs target

| Area | Current | Target (production) | Gap | Needs |
|---|---|---|---|---|
| Layout and strings | Works, up to 206 MWp | Mixed plants, any roof shape | PVX-03, PVX-05 | Agent, owner decision |
| Yield | PVGIS, thermal model | Shading, curve, degradation | AUD-03 and PV-10 list | Agent |
| DC and protection | Not sized | Sized and verified | PVX-13a, DGM-05/07 | Owner sources |
| AC and grid | AC feeder per inverter | Grid connection, self-consumption, MV | PV-10 list | Agent, owner norms |
| Drawings | Plans, single-line, 3D | Complete single-line, parts library | PVX-12, DGM-03 | Agent |
| Documents | Yield study, BOQ lines | Memorandum, RFQ, commissioning | PV-10 list | Agent |
| Data | Equipment records pending | Confirmed by a person | PV-12 | Owner |
| Structure | Module of `electrical_lv` | Own discipline module | REC-06 | Agent |
| Environment | `timezonefinder` missing | Gate green | Install | Owner or agent |

Research-derived items: none were added in this review.
