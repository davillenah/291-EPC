# Research record: PV earthing and bonding (PV-17) / Registro de investigación: puesta a tierra FV

**Label / Etiqueta:** Research-Derived, Pending Verification / Derivado de investigación, pendiente de verificación. Date: 2026-11-30. Method: two low-effort research agents (haiku), findings compared.

## Agreed findings / Hallazgos coincidentes
- Frame bonding conductor: 6 mm2 copper, 16 mm2 aluminium; with lightning protection 16 mm2 copper, 25 mm2 aluminium (KBE, SFlex, draft IEC 62548 snippet; secondary). / Conductor de equipotencialidad de marcos: 6 mm2 Cu, 16 mm2 Al; con pararrayos 16 Cu, 25 Al.
- DC side: no protective earthing of an array conductor; functional earthing of one conductor only with at least simple separation, single point, insulation monitoring when resistor-based (IEC 60364-7-712:2017 partial copy). / Lado CC: sin tierra de protección; tierra funcional solo con separación simple.

## Conflicts and gaps / Conflictos y vacíos
- One blog gives 4 mm2 copper (712.542.103): not confirmed; 6 mm2 governs.
- Steel with lightning protection: no source: not sized. Mechanical-protection split, "follows the DC cables", 0.1 ohm between frames, 1 MOhm: not confirmed.
- Whether every exposed part must be bonded or only where necessary: sources disagree; the harness does not decide.
- AEA 90364-7-712 text not found; FprHD 60364-7-712:2025 draft may change values. The AEA 771 PE table is for dwellings and was not applied.

## Implementation / Implementación
Engine `epc_pv.bonding_conductor`, data `epc_pv/data/earthing_reference.json`, norm register `epc_pv/norm_register/earthing.json` (5 records, all `pending`), stage `engine_inputs.pv.earthing`. Sources are listed in the data file. The owner replaces or confirms the values with the standard (WAITING_FOR_STANDARD stays for verification).
