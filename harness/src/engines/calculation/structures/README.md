# structures

Shared structural engine (ADR-0043 parent and child rule, WND-04): wind action, stability, foundations and thermal movement of exposed structures. PV keeps the geometry and the documents; this engine keeps the wind and the statics. Pure functions: every datum is an argument.

**Research-Derived, Pending Verification.** The formulas and constants come from two research passes (`docs/governance/RESEARCH_PV_WIND_STRUCTURE.md`); no primary standard was read. The net pressure coefficients, the wind speed, the soil data, the friction and the safety factors are inputs of the client, never defaulted; what the research could not obtain is listed in `data/structures_reference.json` under `not_obtained`. A person verifies every formula, coefficient and reference.

| Function | What it does |
|---|---|
| `en_velocity_pressure`, `asce_velocity_pressure` | peak velocity pressure at a height (EN 1991-1-4 style, ASCE 7 style) |
| `table_geometry`, `table_wind_forces` | area, heights and the forces of the pressure and suction cases on an inclined open table |
| `stability` | sliding, overturning, uplift, the ballast they ask for and the tension and shear per support |
| `pile_pullout`, `broms_short_cohesionless`, `footing_pressure` | pile pull-out, short pile under a lateral load, base pressure of a footing |
| `expansion`, `joints_needed` | thermal movement of a long run and the expansion joints |
| `wind_memorandum` | the whole chain as a document (`examples/wind_table.json`) |

Not covered: edge and corner zones, row shielding, dynamic response (flutter, galloping, vortex shedding), load combinations with snow, member and connection design, cohesive soils and long piles (WND-03, WND-08, WND-09). Lightning and earthing are in `epc_lightning`.
