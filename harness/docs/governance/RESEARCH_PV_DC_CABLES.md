# Research record: DC string cables of a PV plant (PV-15, 2026-11-30)

Status: **Research-Derived, Pending Verification.** Nothing here comes from a standard the owner supplied. It unblocks PV-15 under the autonomous continuation policy; the owner replaces or confirms every value. The data live in `harness/src/engines/calculation/pv/src/epc_pv/data/dc_cable_reference.json`; each value has a record in `epc_pv/norm_register/dc_cables.json` (all `pending`).

## How it was done
Two research agents (low effort, small model, as the policy says) worked apart: agent A on the ampacity of the solar cable, agent B on the sizing practice (design current factor, voltage drop). Their reports were compared here; where they gave no primary source, nothing was used.

## What was found, and what was used

| Item | Finding | Source type | Used? |
|---|---|---|---|
| Ampacity at 60 C ambient, 4, 6, 10 mm2 (free in air 55, 70, 98 A; single cable on a surface 52, 67, 93 A; two loaded cables touching 44, 57, 79 A) | read directly in the NKT datasheet for H1Z2Z2-K (EN 50618), p. 2 | manufacturer datasheet (primary for that cable) | **Yes**, only these three sections |
| Ampacity of 2.5, 16, 25, 35, 50 mm2 | 2.5 mm2 (41 A) only in a secondary snippet; a page with values for the others was internally inconsistent and rejected | secondary | **No**: a string that needs more than 10 mm2 is "not sized" |
| Ambient factor 70, 80, 90 C: 0.92, 0.84, 0.75; "up to 60 C" = 1 | NKT datasheet | manufacturer datasheet | **Yes**; an ambient between two columns takes the higher column (no interpolation) |
| Ambient factor of another maker (0.91, 0.82, 0.71) | Eland datasheet | manufacturer datasheet | **No**; recorded as a doubt (the maker of the cable bought governs) |
| Maximum conductor temperature 120 C in operation, 250 C in short circuit | NKT; the same 120 C in two more datasheets | manufacturer datasheets | Yes (recorded; the 120 C is not used in the drop) |
| Design current: 1.25 x Isc | NEC 690.8 (secondary articles); the IEC 62548 / 60364-7-712 clause not confirmed; some sources stack a second 1.25 (1.56 x Isc) | secondary | **Reused** the factor already registered in `params.json` (`strings.isc_factor` 1.25); the conflict is DGM-05 |
| Voltage drop limit | 1 % desirable for strings, 1.5 % home runs, 2 % ceiling for the DC side; 3 % in AS/NZS 5033 (all secondary) | secondary | **Proposal of 1 %** for a string cable (`design-default`, low confidence) |
| Drop formula | two conductors, round trip, I x R (Sandia PVPMC; Penn State) | secondary | Yes: `2 x L x R x Imp / (n_series x Vmp)` |
| Resistance of copper at temperature | not found with a citation by the research | none | **Taken from the AC sizing engine** (`epc_feeder_sizing.resistencia_ohm_km`, the repository's own table, pending review), at a proposed 70 C |
| Grouping factor for cables on a roof | not found | none | **No**; the column "two loaded cables touching" is the only conservative reading |

## Assumptions
1. The cable is H1Z2Z2-K, tinned copper, cross-linked, 1.5 kV DC (the common solar cable); the owner may name another.
2. The longest string cable of the plant sets the cable of every string of an array (conservative); the length is given by the engineer, not computed.
3. The drop is taken at the operating current (Imp) and the string voltage at the maximum power point (n_series x Vmp).
4. Copper conductors only; aluminium is not covered by the table.

## Doubts for the owner (also in the data file)
- Confirm the design-current factor (1.25 or 1.56 x Isc) and its clause.
- Confirm the drop limit (1 % proposed).
- Supply the maker's table for the cable bought, including 16 mm2 and above and the grouping factors.
- Read IEC 62548 and IEC 60364-7-712 (DGM-06).

## Housekeeping
The research tool saved two PDFs in the session's temporary folder; they were deleted. A PDF is read and never kept (owner rule); only the numbers above, with a short citation, are in the repository.
