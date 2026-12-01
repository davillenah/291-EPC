# Photovoltaic roadmap analysis (2026-11-29, secondary to Electrical)

Inputs: `docs/backlog_views/renewables.md` (last section: classes of the open tasks; data in `tools/build/roadmap_classes.json`), the code of `epc_pv` and the PV stages. Open PV tasks (PARTIAL, MISSING): 12 with a PV or PVX prefix; five more electrical-prefix tasks feed PV (AUD-03, DGM-07, DGM-11, DGM-14, DGM-03).

## 1. Classes

| Class | Tasks |
|---|---|
| Critical Path (PV MVP) | PV-10, PVX-06 (left part), PVX-12, PVX-13, PV-12 (owner); AUD-03, DGM-07, DGM-03 (electrical prefix) |
| Professional Grade | PV-13, PVX-02, PVX-03, PVX-05, PVX-09, PVX-10; DGM-11, DGM-14 |
| Production Ready | the PV-10 tail (IEC 62446-1 commissioning, O&M, MV), DGM-05 and DGM-06 (owner norms), wind and ballast values |
| Nice To Have | PVX-11 (viewer), PVX-07 left (FreeCAD checks, STEP/FCStd) |

PV-10 and PVX-13 are long compound tasks; they should be split so that each item has its own status.

## 2. Dependency analysis
- **Chain P1, DC side (the true critical path):** DGM-05 (owner: string fuse factor 1.5 x Isc vs 1.25 x 1.25 x Isc, RCD type, rapid shutdown) and DGM-06 (standards read: AEA 90364-7-712, IEC 62548, NEC 690) → DGM-07 (criteria feed `epc_pv`) → PVX-13a/PVX-06 (DC string cables, protections, earthing; generation as a load line) → PVX-12 (combiner and AC protections in the single line, needs DGM-03 symbols) → PV-10 documents. If the owner cannot supply the standards, DC values may be proposed as **Research-Derived, Pending Verification** with references, never authoritative (rule of 2026-11-29); they still end as `pending review` records.
- **Chain P2, data wiring (no norm needed):** AUD-03 (read the new JSON references) → shading, losses and yield → economics (needs CAPEX and O&M references pending review) → feasibility. PV-12 (owner confirms the ambiguous inverter sheets) and AUD-04 (datasheet folder) support it.
- **Chain P3, geometry and design decisions:** PVX-05 (owner decision: where inverters go) → PVX-03 (mixed plants) → PVX-09 (compare foundation and cost; needs prices) → PVX-10 (part library, accessory rule by owner) → PVX-11.
- **Link to Electrical:** DGM-14 (relational flow for PV) depends on chain A of Electrical (DGM-16, DGM-12). PV moving to its own discipline module (REC-06) also waits for that chain.

Tasks that unlock the most: DGM-05/DGM-06 (owner) for the DC side; AUD-03 for yield and economics.

## 3. Recommended execution order

**Step 1 · Environment (done 2026-11-29):** `timezonefinder` installed in `.venv`; PV landing tests pass. Split PV-10 and PVX-13 into one task per item (agent, documentation only).

**Step 2 · Wiring without norms (agent):** AUD-03 reads the JSON references into `epc_pv`; check with the reference PV project and the characterization tests.

**Step 3 · DC side, marked pending (agent, owner in parallel):** owner closes DGM-05 and delivers standards (DGM-06); if not, research-derived records with references. Then DGM-07, DC string cables and protections, PV earthing, generation as a load-list line.

**Step 4 · Drawings and documents (agent):** PVX-12 with combiner and AC protections, DGM-03 symbols (a person supplies real IEC 60617 geometry; placeholders exist), PV memorandum, quantities and RFQ.

**Step 5 · Professional (agent):** PVX-05 (after the owner decision), PVX-03, PVX-09, PVX-10, PV-13, PVX-02, DGM-14.

**Step 6 · Production (owner):** verified values, commissioning (IEC 62446-1), O&M, MV, wind and ballast value, FreeCAD run.

PV runs only after Electrical Steps 0 to 2 (focus rule), except Step 1 and the wiring in Step 2, which are cheap and independent.

## 4. Gap analysis: current state vs target

| Dimension | Current | MVP | Professional | Production |
|---|---|---|---|---|
| Layout and strings | Roof and ground to 206 MWp | Same | Mixed plants, roof shapes | Same, verified |
| DC side | Not sized | Sized, pending review | Compared alternatives | Verified |
| AC and grid | One AC feeder per inverter | Grid connection, generation in the load list | Self-consumption, MV | Verified, MV |
| Yield | PVGIS and thermal model | JSON references wired | Shading, curve, degradation | Verified references |
| Drawings | Plans, single line, 3D | Combiner and AC protections | Control schemes, parts library | Reviewed |
| Documents | Yield study, BOQ lines | Memorandum, quantities, RFQ | Economics | Commissioning, O&M |
| Structure | Inside `electrical_lv` | Same | Own discipline module | Own tests in the gate |

Research-derived items: none were added in this analysis.

## Progress (2026-11-30)
- Step 1 done (environment; PV-10 and PVX-13 split into PV-14 to PV-28).
- Step 3, first item done under the autonomous continuation policy: **PV-15, the DC string cable**, with Research-Derived, Pending Verification values (`RESEARCH_PV_DC_CABLES.md`). Only 4, 6 and 10 mm2 have an ampacity from a primary datasheet; longer strings are reported as not sized.
- Waiting: PV-16 and PV-17 (WAITING_FOR_STANDARD), PV-18 (WAITING_FOR_OWNER), AUD-03 and PV-28 (WAITING_FOR_OWNER), PV-12 and PV-19 (WAITING_FOR_DATA).
- Next executable by the same method (research, choose, document, mark): PV-16 with the open source conflict of DGM-05 handled as a recorded parameter (fuse factor 1.5 x Isc against 1.25 x 1.25 x Isc, both listed), PV-17 PV earthing, PV-21 inverter curve, PV-14 shading.
- 2026-11-30, second item of Step 3: **PV-16, the string fuse** (`RESEARCH_PV_DC_PROTECTION.md`). The two readings of the open conflict DGM-05 are kept and the stricter lower bound governs; a module limit under it is a flagged conflict. The isolator, surge protection, residual current device and rapid shutdown are not sized: no source confirmed their values (PV-30, WAITING_FOR_STANDARD).
- Next executable by the same method: PV-17 (PV earthing), PV-21 (inverter curve), PV-14 (shading), PV-20 (documents).
