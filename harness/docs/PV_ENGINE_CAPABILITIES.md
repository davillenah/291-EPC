# PV engine: capabilities, inputs, outputs, dependencies and external sources

Status: description of what `epc_pv` does today (2026-12-01), written for the photovoltaic workflow (`PV_ENGINEERING_WORKFLOW.md`). Nothing here changes the engine. The names asked for (`capacity`, `layout`, `weather`, `yield`, `strings`, `cabling`) are capabilities; the code modules that implement each are listed. Where a capability does not exist as a separate module, the table says so (backlog PVW-65). All values the engine uses are typical or Research-Derived and stay `pending review`; the engine says so in its warnings.

Rule of the engine (ADR-0038, ADR-0042): a function receives all its data as arguments and returns its answer; it reads no network, file, clock or environment. The only network step is the weather data step, which is outside the engine proper and runs once per project (S08A).

## Capability map

| Capability | Code today | Inputs | Outputs | Depends on | Assumptions | External source |
|---|---|---|---|---|---|---|
| **capacity** | `flatroof.capacity`, `roof`, `modulepick`, `layout.table_size` | structure geometry (length, width), setback, walkway, module dimensions, table pattern, tilt, solar altitude of the design hour | tables and modules that fit, row pitch, footprint; with the module catalog, installed kWp | `layout`, `equipment` (module catalog) | flat plane; row pitch from the sun at noon of the winter solstice; no obstacles inside the frame; overhang not modelled | none |
| **layout** | `layout`, `flatroof`, `roof`, `roofdxf` | site frame, module dimensions, tables, station, inverter pads, roof planes or a DXF roof plan | positions of tables, inverters and station; strings assigned to tables | `strings` (counts) | geometry in metres on a plane; no elevation, no mounting on supports | none (a DXF plan is an input file) |
| **weather** | `weather` (data step), `timezone` | latitude, longitude, UTC offset, years | hourly typical year: GHI, DNI, DHI, air temperature, wind, with its source record (provider, database, years, coordinates, date) | none | typical year mixes months of different years; times moved to local standard time | **PVGIS** (European Commission JRC), one query per project, stored `pending review` |
| **yield** | `pipeline.run`, `solar`, `irradiance`, `thermal`, `power`, `inverter_curve`, `orient` | weather dataset, site, arrays (module data, tilt, azimuth), inverter data, losses | per array and total: DC and AC energy, monthly energy, specific yield, performance ratio, capacity factor, clipping, plane-of-array irradiance | `weather`, `strings`, `equipment` | Hay-Davies transposition, Faiman cell temperature, PVWatts DC, typical losses; no horizon shading, no bifacial gain, no soiling by season, no degradation by year; grid-connected plant with an inverter | none (reads the weather dataset it is given) |
| **strings** | `strings` | module voltages and currents, inverter limits (MPPT window, maximum voltage, current limits), minimum temperature, DC/AC ratio or inverter count | modules in series, whole strings, strings per MPPT, inverter count | `equipment` | whole strings only: the module count is rounded to whole strings and **may exceed the geometric capacity** (finding PVW-65) | none |
| **cabling** | `dc_cables`, `dc_protection`, `earthing` | string current and voltage, length, ambient temperature, installation, voltage-drop limit | DC string cable section, string fuse need and rating, bonding conductor of the frames | reference tables in `data/` (Research-Derived) | typical ambient factors; AC cables and the connection to the board are not here (low-voltage engine) | none |
| **shading** | `shading` | obstacles (prisms on the roof plane), sun positions | share of direct beam lost per module | `solar` | obstacles on the roof plane only; no horizon profile | none |
| **economics** | `economics`, `feasibility` data | energy, capex, O&M, tariff, rates | NPV, IRR, LCOE, payback | `yield` | course formulas, not verified | none |
| **operations** | `om_plan` | plant data | maintenance tasks and intervals | none | research without a primary document | none |

## Not covered today (needed by some projects)
- Off-grid or hybrid operation: load profile, storage or direct coupling to a charger, sizing without export.
- A structure that is not a flat plane (a narrow truss top with overhang, equipment fixed to supports at a given height).
- Horizon shading from a profile; AC cabling; structural loads on the supports (the `structures` engine does wind and members).

## Where each capability sits in the workflow
`weather` is S08A; `yield` is S08; `capacity` serves S09A (concept); `layout` is S11; `strings` is S12; the DC `cabling` is S13 (AC cabling, S14, is in the low-voltage engine); `shading` is S09.
