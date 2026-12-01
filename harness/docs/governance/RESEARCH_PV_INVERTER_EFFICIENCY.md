# Research record: inverter efficiency curve in the yield (PV-21) / Registro de investigación: curva de eficiencia del inversor

**Label / Etiqueta:** Research-Derived, Pending Verification / Derivado de investigación, pendiente de verificación. Date: 2026-11-30. Two low-effort agents (haiku), findings compared.

## Findings / Hallazgos
- EU weights (5, 10, 20, 30, 50, 100 %): 0.03, 0.06, 0.13, 0.10, 0.48, 0.20. CEC (10, 20, 30, 50, 75, 100 %): 0.04, 0.05, 0.12, 0.21, 0.53, 0.05. Source: PVsyst help page (secondary); standard texts not read. / Pesos EU y CEC de la ayuda de PVsyst (secundaria).
- SAM interpolates its part-load curve linearly (search snippet, medium confidence); pvlib documents no interpolation. / SAM interpola linealmente; pvlib no documenta interpolación.

## Not confirmed / No confirmado
Behaviour below the first and above the last point, the clipping rule of each tool, night and standby loss (PVsyst IL_Night), the blending of curves at several DC voltages.

## Decision / Decisión
Optional `efficiency_curve` in the array inverter (`load_fraction`, `efficiency_pct`); linear interpolation, nearest point held outside (the harness' choice, recorded as such), AC found by fixed iteration then limited to the rating; standby not modelled. Without the curve the result is unchanged (PVWatts-style parametric curve). `epc_pv.inverter_weighted_efficiency` gives the EU or CEC value of a curve. Data: `epc_pv/data/inverter_efficiency_reference.json`, register `norm_register/inverter_efficiency.json` (2 records, `pending`). The digitised curve of the STP 25000TL-30 stays pending review and is supplied by the engineer or the catalogue; the stage passes it through the array's `inverter`.
