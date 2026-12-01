# Research record: PV operation and maintenance plan (PV-23) / Registro de investigación: plan de O&M fotovoltaico

**Label / Etiqueta:** Research-Derived, Pending Verification / Derivado de investigación, pendiente de verificación. Date: 2026-11-30. Method: two low-effort research agents (haiku), findings compared.

## Agreed findings / Hallazgos coincidentes
- Preventive tasks and frequencies come mainly from one page that was read in full: the PNNL O&M best-practices page and maintenance checklist for solar PV (a government summary of the NREL guide, no edition stated): monthly visual inspection, monthly production comparison, monthly check of safety placards; inverter checks "follow the manufacturer"; cleaning "as needed". / Una sola página leída completa: lista de mantenimiento de PNNL (resumen del NREL).
- Both agents agree that module cleaning is site-specific (soiling and cost-benefit), with no fixed interval, and that no primary document could be read as text (NREL TP-7A40-73822, SolarPower Europe v6.0, IEC 62446-1, IEC TS 63019 and IEA PVPS Task 13 were not accessible or only seen as snippets). / Ambos coinciden en que la limpieza depende del sitio y en que ningún documento primario pudo leerse.

## Conflicts and gaps / Conflictos y vacíos
- Visual inspection: monthly (PNNL, read) against annual (an NREL draft snippet, not read): the shorter interval governs and the conflict is kept in the data.
- Connection checks: monthly visual (PNNL) against annual torque/thermal (NREL snippet): the split is an inference of this record, not a source statement.
- Thermography "every four years at most" (IEC TS 62446-3 snippet), annual earthing check, sensor calibration and roof maintenance (NREL snippets): not read.
- Not found by either agent: string and combiner checks, spare-parts strategy, inverter replacement interval (10 to 15 years is not supported), numeric response times, lockout and tagout text, KPI benchmarks (PR and availability figures conflict between secondary sources), any Argentine O&M rule (CAMMESA, ENRE; the AEA 90364-7-712 text was not obtained).

## Implementation / Implementación
Engine `epc_pv.om_plan`, data `epc_pv/data/om_reference.json` (each task carries its `basis` and `conflict`; `not_found` lists the gaps), norm register `epc_pv/norm_register/om.json` (8 records, all `pending`), stage `engine_inputs.pv.om`, memorandum section. An interval the research does not give stays empty until the client gives it; nothing is invented. To close the gaps a person must supply the NREL guide, the SolarPower Europe guidelines or the maker manuals as text (the harness extracts the data into JSON and never stores the document).
