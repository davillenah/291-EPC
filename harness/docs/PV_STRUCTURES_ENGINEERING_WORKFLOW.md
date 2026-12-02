# PV structures: discipline research and specification of the minimum inputs (2026-12-02)

Status: **Research-Derived, Pending Verification.** Method: the local skill `discipline-research` (version 1.2). It changes no behaviour, no golden and no output; it adds this document and backlog items. No norm value is stated here as authoritative: clauses are cited by title only and every value stays `pending review` until a person approves it.

Why it exists (owner decision 2026-12-02): STR-01 must not keep growing because new benchmark scenarios appear; it must follow an explicit structural specification for photovoltaic systems. This document answers one question: **which real-world inputs does a PV structural discipline need, which are mandatory, which optional, which may be inferred, and which must come from the client or the engineer of record.**

## 1. Frame

**Scope (in):** the support structure of a PV plant and what it rests on, for every host: ground-mounted fixed tables, elevated structures (a long table on columns), roofs (ballasted or anchored), carports and canopies. Loads on the structure (wind, dead, snow, thermal, seismic where it governs), the equilibrium of the structure (sliding, overturning, uplift), connections and anchors, foundations (ballast, footings, driven or helical piles, micropiles), the reuse check of an existing host, the module rating against the computed pressure, and the structural deliverables.

**Out (neighbours):** soil investigation (geotechnical discipline, a study that supplies parameters), lightning and earthing (own discipline; the structure only supplies geometry and the bonding of frames and columns), the electrical design, module and inverter selection (PV discipline; the structure needs the module mass and size from it), civil site works (roads, drainage).

**Roles to support:** owner engineer (the owner is the engineer of record), client without an engineer, contractor, third-party structural engineer (checker), geotechnical consultant.

**Owner questions:** (1) the minimum set of real inputs; (2) which are mandatory, optional, inferable, client or engineer only; (3) a formal specification that STR-01 follows from now on.

## 2. Inventory of what exists (dev b5fe9a9)

| Piece | State |
|---|---|
| `epc_structures`: wind pressure (EN 1991-1-4 style and ASCE 7 style), forces on a table from the client's net coefficients, stability (sliding, overturning, uplift, ballast), pile pull-out, short pile under lateral load, footing pressure, thermal movement, dead load, force sensitivity, `wind_memorandum` | Implemented. Constants from secondary sources and memory, all `Research-Derived, Pending Verification`, own `not_obtained` list. |
| Memorandum in the report engine (W-01 to W-04, bilingual, nine fields, trace index); foundation and thermal entries as tables | Implemented; foundation and thermal entries not yet in the nine-field layout (needs a project that has the data). |
| Landing form fields for wind, structure, pile, lateral pile, module mass, racking, sensitivity (STR-02a) | Implemented; no footing, no ballast block, no anchor type, no soil block. |
| Stage 3 feasibility judged by the structure (`structure_holds_the_modules`, finding `structure/wind_check`) | Implemented. |
| Discovery fact catalogue: `structure.*` (19), `soil.*` (6), `foundation.*` (5), `wind.*` (2), `climate.snow_load`, `site.topography`, `site.altitude` | Present for the existing-structure path (S05) and soil (S06); **no keys for module mass, racking, net pressure coefficients, return period, partial and safety factors, base type, anchor data, load combinations, seismic, corrosivity category.** |
| Stage cards S05 (existing structure), S06 (geotechnical), S07 (wind and environment) in `PV_ENGINEERING_WORKFLOW.md` | Present; S21 (loads) is referenced but has no card of its own for structures. |
| Discipline contract `config/disciplines/civil_structural.json` | Skeleton (`status: planned`, no engines registered, no norm records). |
| Research record `docs/governance/RESEARCH_PV_WIND_STRUCTURE.md` (two rounds) | Present; this document turns it into a specification. |
| Backlog: STR-01, STR-02, STR-02a, PVW-45, PVW-54, PVW-69, PVW-71, PVW-73, PVW-88, PVW-89 | Open or partial; see section 9 for how the new items relate. |
| Engine capability gaps | No member check of an existing structure (PVW-71, PVW-89), no net pressure coefficient table (PVW-69), no module rated-load check, no load combinations, no dynamic or fatigue check, no snow, no seismic, no connection or anchor design. |

## 3. Research basis and what was not obtained

Reused: the two research rounds of the 2026-11-30 record (secondary pages, search snippets, the author's memory; no primary standard text was read). This investigation ran **no new independent research pass** (the skill asks for two; they would repeat the same sources and the same outcome: primary texts are paywalled or unreadable). **Not obtained, therefore inputs of a person:** net pressure coefficients of an open monopitch table by tilt and zone, array edge and shielding factors, basic wind speed and return period of a site, authoritative friction and safety factors, skin friction by soil, snow and seismic provisions, module rated mechanical load of a given module (a data sheet value), and the national provisions of the project's country. Everything below is therefore a **specification of what must be supplied and by whom**, not a source of values.

## 4. The input specification

### 4.1 Classes used

**Level of need** (the four readiness levels of the platform): **P** prepare (framing the project), **PR** preliminary (concept, indicative checks, assumptions allowed with a name, a date and a reason), **D** detailed engineering (calculations that a reviewer can check), **I** IFC issuance (what is drawn for construction).

**Obtainability class** (owner rule 2026-12-01): **owner required** (objectives, scope, acceptance, authorization; only the owner can answer), **engineer obtainable** (from drawings, survey, photographs, imagery, inspection, a site visit, a data sheet), **engineer derived** (calculated by an engine from other facts), **external party** (a geotechnical consultant, an authority, a manufacturer, a third-party engineer), plus **given** and **not applicable**.

**Inference rule** (what the platform may do without asking): **never** (the value decides safety and no honest default exists: a person supplies it, and a placeholder is allowed only as a named assumption that forces `feasible = false` for engineering approval), **assume** (a default that may be used with a recorded assumption: name, date, reason, what closes it), **derive** (computed from other facts by an engine), **read** (taken from a catalogue or data sheet record).

### 4.2 Table of inputs

Keys already in the fact catalogue are written as they are; **proposed** keys are new and are not written into the catalogue without the owner's approval. "Project 01" says what the reference project gives today.

**A. Host and geometry**

| # | Input (key) | Unit | Need | Class | Inference | Project 01 today |
|---|---|---|---|---|---|---|
| A1 | Host type: ground, elevated structure, roof (new or existing), carport (proposed `pv.mounting_type`) | choice | PR | owner required | never | given (elevated structure on columns) |
| A2 | Table geometry: depth along the slope, length, lowest and highest edge height, tilt, azimuth (`structure.length/width/height`, `structure.azimuth`; layout) | m, deg | PR | engineer obtainable / derived from the layout | derive | given by the layout |
| A3 | Support grid: spacing, number of lines, supports per line (`structure.support_spacing`, `structure.support_lines`) | m, count | PR | engineer obtainable | derive from the layout | given (28 per line) |
| A4 | Ground clearance, row spacing, table gaps (blockage and shielding depend on them) | m | D | engineer obtainable | derive | given by the layout |
| A5 | Tributary areas of rails, posts and connections | m2 | D | engineer derived | derive | not computed |

**B. Environmental actions**

| # | Input | Unit | Need | Class | Inference | Project 01 today |
|---|---|---|---|---|---|---|
| B1 | Design code basis and its national annex (proposed `site.structural_code_basis`) | choice | PR | owner required (decided with the engineer of record) | never | placeholder (ASCE-style method) |
| B2 | Basic wind speed and return period (`wind.design_speed`) | m/s, years | PR placeholder, **D person-approved** | external party (map of the standard) or engineer obtainable | never | placeholder 45 m/s |
| B3 | Terrain category or exposure, topography factor (`wind.exposure`, `site.topography`) | choice | PR | engineer obtainable (imagery, survey) | assume with a named assumption | placeholder (exposure C) |
| B4 | **Net pressure coefficients** of the table by tilt and zone, array edge and shielding factors (proposed `structure.net_pressure_coefficients`) | dimensionless | **D** | external party (code table or wind-tunnel study) | **never** | placeholder 1.0 for both directions |
| B5 | Snow load (`climate.snow_load`) | kPa | D where snow occurs, else not applicable | engineer obtainable (local code map) | never | not applicable (stated, not asked) |
| B6 | Temperature range for thermal movement (`climate.temperature_range`) | C | D for long runs | engineer obtainable (weather file) | derive from the weather file | derived from the weather file |
| B7 | Seismic basis where it governs (proposed `site.seismic_basis`) | choice, accel. | D | external party | never | not asked |
| B8 | Corrosivity category (proposed `site.corrosivity_category`, `soil.corrosivity`) | choice | D | engineer obtainable | assume with a named assumption | not asked |
| B9 | Altitude (`site.altitude`), air density | m | PR | engineer obtainable | derive | derived |

**C. Modules and racking**

| # | Input | Unit | Need | Class | Inference | Project 01 today |
|---|---|---|---|---|---|---|
| C1 | Module mass, dimensions (proposed `pv.module_mass`, from the module record) | kg, m | PR | engineer obtainable (data sheet) | read from the catalogue | given (38.3 kg) |
| C2 | Module rated mechanical load (front and back, data sheet) and the test basis | Pa | D | engineer obtainable (data sheet) | read | not used |
| C3 | Racking mass per metre, rail and post sections, material and grade (`structure.member_type/size/steel_grade`) | kg/m, mm | D | external party (racking maker) or engineer | never | not given (stated as not estimated) |
| C4 | Clamp and connection capacities | N | D | external party | never | not given |

**D. Base, anchorage and foundation (the data that decides feasibility)**

| # | Input | Unit | Need | Class | Inference | Project 01 today |
|---|---|---|---|---|---|---|
| D1 | **Resistance mechanism**: by weight (ballast or footing) or by foundations (pile, anchor), per support (existing `resisted_by`) | choice | PR | owner required with the engineer | never | by weight (placeholder) |
| D2 | **Resisting weight per support** (ballast and footing mass) and **base geometry** (width, lever of the weight and of the uplift) | N, m | **D** | engineer obtainable (design) or engineer derived (required ballast is an output) | **never typed as a default**; outputs the required value | placeholder weight 19,531 N, base 1 m, levers 0.5 m |
| D3 | **Base friction coefficient** on the supporting surface | dimensionless | **D** | external party (geotechnical) or engineer obtainable by test | assume only as a named assumption; never approved by the platform | placeholder 0.3 |
| D4 | Anchor or pile type, diameter, length, embedment, installation method (proposed `foundation.pile_type`, `foundation.pile_diameter`, `foundation.pile_length`, `foundation.embed_depth`) | mm, m | D when resisted by foundations | engineer obtainable (design) | never | form fields exist, not used by Project 01 |
| D5 | Footing size and depth (proposed `foundation.footing_size`) | m | D when footings | engineer obtainable (design) | never | **missing in the form** (STR-01 step) |
| D6 | Existing foundations of an existing host (`structure.foundations`, `foundation.anchor_group_layout`) | dataset | D | engineer obtainable (survey, drawings) | never | not applicable |
| D7 | Base reactions per support (`foundation.base_reactions`) | N | PR to D | engineer derived | derive | derived (tension 29,846 N and shear 2,097 N per support) |

**E. Soil (study of the geotechnical discipline)**

| # | Input | Unit | Need | Class | Inference | Project 01 today |
|---|---|---|---|---|---|---|
| E1 | Soil profile, groundwater, frost depth (`soil.profile`, `soil.water_table`) | m | D | external party (investigation) | assume a soil class for PR only, with a named assumption | not given |
| E2 | Bearing capacity, skin friction, unit weight, friction angle (`soil.bearing_capacity`; proposed `soil.skin_friction`, `soil.unit_weight`, `soil.friction_angle`) | kPa, N/m3, deg | **D, I at every foundation location** | external party | **never** | not given |
| E3 | Pile load test results where the design relies on pull-out | N | I (hands-on proof) | external party | never | not applicable |
| E4 | Soil resistivity (to earthing) | ohm m | D | external party | never | not given |

**F. Design basis and factors**

| # | Input | Unit | Need | Class | Inference | Project 01 today |
|---|---|---|---|---|---|---|
| F1 | Partial factors (permanent favourable, wind) and the load combinations | dimensionless | D | owner required (engineer of record) | assume a named default pending review | placeholder 0.9 and 1.5 |
| F2 | Safety factors of pile and footing checks | dimensionless | D | owner required (engineer of record) | never | not used |
| F3 | Serviceability limits (deflection) | mm or ratio | D | owner required (engineer of record) | never | not used |
| F4 | Design life, importance class (consequence class) | years, class | PR | owner required | never | not given |

**G. Existing host (only where one exists; S05)**

| # | Input | Need | Class | Inference |
|---|---|---|---|---|
| G1 | As-built drawings and design basis (`structure.drawings_available`, `structure.design_basis`) | PR | engineer obtainable or external party | never |
| G2 | Member sizes, steel grade, connections, condition, corrosion (`structure.member_*`, `structure.connections`, `structure.condition`) | D | engineer obtainable (survey) | never |
| G3 | Permission to load or modify the host (`structure.owner_and_permission`) | PR | owner required | never |
| G4 | Capacity verdict of the host (`structure.capacity_verdict`) | D, I | decided by the engineer of record | never |

### 4.3 Summary of the answer to the owner

- **Mandatory for any structural statement (preliminary):** A1 to A3, B1 to B3, B9, C1, D1 and the geometry of the table. With these the platform can state *loads and the required ballast or tension per support* but **never feasibility**.
- **Mandatory for a feasibility statement (detailed):** B2 (person-approved), **B4**, D2, D3 (or D4 with E2), F1, F2, plus soil E1 and E2 where foundations resist. These are the inputs the engine currently fills with placeholders in Project 01 (wind speed, exposure, net coefficients, weight, friction, factors): that is why `feasible = false` and why the "real anchorage data" statement stays open.
- **Optional (improve the result, not required):** A4 and A5 (blockage and tributary refinement), B5 where snow does not occur, B7 where seismic does not govern, C2 (module check), C3 and C4 (member and clamp checks, later phase), F3, F4.
- **May be inferred by the platform (with a record):** geometry from the layout, module mass and size from the catalogue, temperature range and altitude from the weather file and the site, base reactions, tributary areas, **required ballast or pile capacity** (an output, never an input).
- **Only a person can supply:** the code basis and wind speed (an engineer of record or the authority's map), the net pressure coefficients, the soil parameters (geotechnical), the resistance mechanism and base design (engineer of record), the partial and safety factors (engineer of record), seismic basis, and any capacity verdict of an existing host.

**Rule for a placeholder:** a value of the "never" class used only to let the engine run is written as a named assumption (name, date, reason, what closes it), shown in every memorandum as *provisional*, and **blocks any claim of structural feasibility** until a person replaces it. This is the behaviour Project 01 already shows; section 9 asks that the platform say it explicitly and list the provisional inputs.

## 5. Stages (cards in short; the full S05 to S07 cards stay in `PV_ENGINEERING_WORKFLOW.md`)

| Stage | Objective | Facts created | Facts requested | Gate | Unlocks |
|---|---|---|---|---|---|
| S-ST1 Structural basis | Fix the host, the code basis and the design basis | `pv.mounting_type`, `site.structural_code_basis`, design life, importance class | B1, F4 | G-BASIS: the engineer of record accepts the basis | preliminary loads |
| S-ST2 Actions | Wind, snow, thermal, seismic basis of the site | design speed, exposure, temperature range | B2 to B9 | **G-ENV** (exists in S07): environmental basis approved by a person | detailed loads |
| S-ST3 Loads on the table | Pressure, forces, reactions per support | q, forces, reactions | B4, C1, A2, A3 | none (calculation) | stability |
| S-ST4 Resistance concept | Choose by weight or by foundations; size the ballast or the piles | required ballast or pile capacity | D1 to D5, E1 to E3, F1, F2 | **G-FDN**: foundation concept accepted | detailed checks |
| S-ST5 Verification | Sliding, overturning, uplift, foundation checks, module check, connection and member checks | utilisations, verdict | C2 to C4, F3 | **G-STR** (S05 `structure_capacity` for an existing host): the engineer of record accepts the verdict | IFC drawings |
| S-ST6 Documentation | Memorandum, drawings, foundation and structure schedules | deliverables | none | issue review | IFC |

Studies (judgement): structural condition survey (existing host), soil investigation, wind assessment (S07), foundation concept. Calculations (engine): wind pressure, table forces, stability, pile and footing checks, thermal movement, dead load, force sensitivity (all exist), and **missing** module rated-load check, load combinations, member and connection checks, snow, seismic where it governs, dynamic and fatigue checks (long slender tables).

## 6. Readiness (what unlocks each level)

| Level | Structural statement allowed | Unlocked by |
|---|---|---|
| Prepare | The host type and the questions | A1, B1 stated |
| Preliminary | Loads, reactions per support and the **required** ballast or pile capacity, as indicative figures with named assumptions | A1 to A3, B1 to B3, C1, D1; placeholders for B2, B4, D3, F1 allowed as named assumptions |
| Detailed | Feasibility of the structure and foundations | B2 approved, B4 from a code table or a study, D2 to D4, D3, E1 and E2 (where foundations resist), F1 and F2 approved, G-ENV and G-FDN passed |
| IFC issuance | Structural drawings and schedules for construction | Detailed plus soil parameters at every foundation location, pile tests where relied on, G-STR passed, no `pending review` norm value left in the package |

## 7. Deliverables and registers

Structural basis (inside the design basis), wind assessment, loads and reactions report (the memorandum), foundation concept and schedule, structure and foundation drawings, structure condition report and capacity assessment (existing host), module check, evidence pack (photographs, measurements, data sheets cited). Registers: facts (`given`, `measured`, `derived`, `decided`), assumptions (every provisional input), decisions (G-BASIS, G-ENV, G-FDN, G-STR), risks.

## 8. Risks and hidden assumptions

1. **Placeholders read as design values.** A memorandum that prints a pressure and a utilisation looks like a design. Mitigation: list the provisional inputs, state `feasible = false` for engineering approval, mark every page.
2. **Net coefficients at 1.0 for an elevated 6 m open table.** The usual PV provisions are for low tables; the research record says wind-tunnel data are needed for final design. A person decides the basis (B4).
3. **Resisting weight confused with required weight.** The engine takes a weight as an input and returns the extra weight needed; a reader may take the input as the design. The input must come from the base design (D2).
4. **Long slender table dynamics** (flutter, galloping, thermal movement of a 100 m run) are not calculated; recorded as a warning and a backlog item.
5. **Existing host reuse** is a different path (S05) with its own capacity verdict; the wind memorandum must not be read as approving the host.
6. **National basis.** The reference constants follow a secondary reading of ASCE and EN styles; the project's country code (for example CIRSOC) decides. Until a person approves, nothing is final.
7. **Responsibility.** In a project where the owner is the engineer of record, F1, F2, D1 and B1 are the owner's decisions; with a client who has no engineer they must come from a third-party engineer: the form must ask who the engineer of record is.

## 9. Validation against the reference project (Project 01)

Read from the run of 2026-12-02 on dev b5fe9a9 (11 stages ok). Given by the form: table geometry, tilt and azimuth, support lines (28), module mass (38.3 kg), method, resisted by weight. **Placeholders:** basic wind speed 45 m/s, exposure C, net coefficients 1.0 for pressure and suction, resisting weight 19,531 N per support, base width 1.0 m, levers 0.5 m, friction 0.3, factors 0.9 and 1.5. Result: overturning, sliding and uplift do not hold, 189,368 kg of extra weight asked, finding `structure/wind_check` major, `feasible = false`. **Reading:** the engine is correct; the inputs of classes D2, D3, B2, B4 and F1 are not real. Structural feasibility cannot be shown until the owner supplies them: this is the whole content of "engineering approval pending real anchorage data".

Findings of this validation: (a) the platform does not list which inputs of a run are provisional; (b) there is no input that distinguishes a weight given by a design from a weight guessed; (c) the form has no footing, no ballast block and no soil block; (d) no module rated-load check exists although the data sheet value is a mandatory-class input for the module; (e) the fact catalogue has no keys for the inputs marked proposed.

## 10. Findings turned into backlog items

Recorded in `BACKLOG.md` (section "PV Maturity Phase") with the ids STR-03 to STR-10. They are specified here and not implemented: the owner decides the order.

| Id | Item | Kind |
|---|---|---|
| STR-03 | Discovery facts for structures: add the proposed keys (section 4.2) as a draft for the owner's approval; split `structure.exists` (PVW-54) | fact |
| STR-04 | Input classification as data: for every structural input its need level, obtainability class and inference rule, read by the form, Discovery and the memorandum (single source) | platform |
| STR-05 | Provisional inputs: the run lists every input that is a named assumption and the memorandum prints it as provisional; feasibility cannot read `true` while one remains | platform |
| STR-06 | Base and anchorage model: separate the resisting weight designed by a person from the required weight the engine returns; form block for ballast or footing (weight, size, levers) and anchor type | platform |
| STR-07 | Module rated-load check: compare the computed pressure with the data sheet value of the module (a calculation, not a qualification claim) | calculation |
| STR-08 | Load combinations and serviceability: a combination table owned by the engineer of record (inputs, never defaulted), applied in the stability and foundation checks | calculation |
| STR-09 | Structural gates G-BASIS, G-FDN and G-STR with the deciders and what they unlock (G-ENV exists in S07) | gate |
| STR-10 | Dynamic and thermal checks of a long slender table (flutter, galloping, fatigue, expansion joints) and the member and connection checks (PVW-71, PVW-89) | calculation |

Related and kept: PVW-69 (net coefficients as data), PVW-71 and PVW-89 (existing structure and analysis deliverables), PVW-73 (module weight in the selection), PVW-88 (structural model), STR-01 (step 6) which **resumes only after the owner reviews this specification** and follows the classes above.
