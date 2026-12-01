# Research record: DC string protection of a PV plant (PV-16, 2026-11-30)

Status: **Research-Derived, Pending Verification.** Every source is secondary or a maker document; no standard text was read and none was supplied by the owner. The data are in `harness/src/engines/calculation/pv/src/epc_pv/data/dc_protection_reference.json`, one `pending` record per factor in `epc_pv/norm_register/dc_protection.json`. The method is the one of `RESEARCH_PV_DC_CABLES.md`: two low-effort research agents, one on the string fuse and one on the isolator, surge protection, residual current device and rapid shutdown, then compared here.

## What was found and what was used

| Item | Finding | Used? |
|---|---|---|
| When a string fuse is needed | (N - 1) x Isc above the module maximum series fuse rating (two secondary sources agree); with one string never | **Yes**; without the module limit the stage says it cannot tell |
| Lower bound of the fuse rating | 1.5 x Isc (a wiki attributes it to IEC 60364-7-712, 712.433.1.101.2); 1.25 x 1.25 = 1.5625 x Isc (NEC 690.8 and 690.9, trade articles); one article reads IEC 62548 as 1.5 x NG x Isc | **Both readings kept; the larger (1.5625) governs** because it meets both. The NG reading is recorded as a doubt (open conflict DGM-05) |
| Upper bound | 2.4 x Isc (one wiki, not seen in IEC 62548); the module maximum series fuse rating | **Yes**, the smaller of the two |
| Module limit below the lower bound | The tension between the NEC rule and the module label | **Flagged as a conflict (`major`), no rating chosen** |
| Standard gPV 10x38 ratings | Eaton 1, 5, 10, 15 A; Weidmuller 2, 10, 30 A; Hager 10 A; Mersen 1 to 32 A unconfirmed; no 10x38 at 1500 V (the 1500 V ones are 10x85) | **No list is assumed**: the engineer gives the ratings of the maker's catalogue |
| DC isolator (DC-PV2), Voc correction, 1.25 x Isc | not confirmed in any source | **Not sized**; a note says so |
| DC surge protection, 10 m and 30 m thresholds, Ucpv | the 10 m appears in vendor snippets, the 30 m in none | **Not sized**; a note says so |
| Residual current device | type B for a transformerless inverter unless the maker excludes DC residual currents (SMA guidelines citing HD 60364-7-712); editions differ | **Note only** |
| Rapid shutdown | NEC 690.12: 30 V in 30 s outside the array, 80 V inside (2019); no equivalent IEC or HD rule found | **Note only**, for a project that follows the NEC |

## Assumptions
1. The strings in parallel on an input are the `strings_per_mppt` of the engine.
2. The Isc used is the one of the module at STC (no irradiance factor).
3. A fuse chosen is the smallest rating of the list the engineer gives that lies inside the window.

## Doubts for the owner (also in the data file)
- Read IEC 62548 and IEC 60364-7-712 for the need, the two bounds and the clause numbers (DGM-06).
- Close the reading of the lower bound (DGM-05).
- Give the module datasheet limit and the ratings of the maker's catalogue.
- Say whether the NEC rapid shutdown applies to the project.
