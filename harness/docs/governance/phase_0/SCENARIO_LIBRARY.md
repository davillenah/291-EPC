# Scenario library (Phase 0 deliverable)

**Status:** DRAFT for the owner (2026-11-30). Phase 0 is documentation and governance only: no code, no data file, no migration. The expected results below are **proposals taken from the validation exercises**; they become the oracle of the Discovery engine (work item DSC-15) only when the owner confirms them. Research-Derived, Pending Verification.
**Privacy:** the scenarios are generic. Real client material (names, sites, file names, photographs, documents) never enters the repository. Where a scenario comes from real material (SC-01) it is rewritten without identifying details.
**Fact keys** are those of `FACT_CATALOGUE_DRAFT.md`. Statuses are those of `FACT_MODEL_SPEC.md`: `unknown`, `given`, `observed`, `measured`, `derived`, `assumed`, `decided`, `not_applicable`. Blocking (B) means a discipline cannot calculate without it; refinable (R) can be improved later.

## 0. Record format (what each scenario fixes)

Each scenario fixes, so that a test can compare the result of Discovery with it:
1. the **input**: what is handed over, and the facts given with their status;
2. the **classification** (a consequence of the facts, never an input);
3. the **disciplines**: activated, conditional, excluded, each with the rule and the fact that decides it;
4. the **missing facts**: blocking or refinable, with the supplier (client, surveyor, structural engineer, geotechnical engineer, utility, other);
5. the **contradictions** and the other-type requirements found;
6. the **studies** and their dependency chains, and the **decision gates**;
7. the **readiness** of every discipline (Ready, Partially Ready, Blocked);
8. the assumptions Discovery records and the key risks;
9. what the scenario tests.
The engine passes a scenario when it reproduces items 2 to 7 and fails loudly (never defaults) when a rule or threshold is missing.

## Index

| ID | Scenario | Origin | Tests mainly |
|---|---|---|---|
| SC-01 | Existing source, new board and one DC charger load in an industrial plant | real, rewritten generic | PV conditional (interface clauses without an objective); contradictions; unreadable inputs; conflicting source data |
| SC-02 | Existing elevated structure with a photovoltaic objective | owner example, generic | the structure as a gate; Partially Ready; decision gates |
| SC-03 | Large multidisciplinary EPC project | fictional | scale; interfaces; owners; packages and systems |
| SC-04 | Greenfield ground-mounted photovoltaic plant | fictional | PV activated for the right reasons; geotechnical needed |
| SC-05 | Fire detection in an office building | fictional | a small discipline; scope boundary (no suppression) |
| SC-06 | Low-voltage electrical design of an office floor | fictional (matches an existing reference project) | a complete input set; Ready; nothing blocked |

---

## SC-01 · Existing source, new board and one DC charger load in an industrial plant

**Input.** A client tender specification (a Word document and its PDF), the manual of a 240 kW DC charger (PDF), a photograph set of an outdoor steel rack with cable trays and of an LV main board room, a front view of the main board with handwritten update notes (PDF), a single-line diagram in a binary CAD format, a presentation whose tables are images, and a file tree that names 17 more documents that were not delivered (civil, raceway, canopy and board support drawings, a photovoltaic memorandum and its single line, quotation sheets).

**Facts given.**
| Key | Value | Status |
|---|---|---|
| `load.rated_power` | 240 kW, DC fast charger, two outlets | given |
| `load.voltage` | 415 V three-phase five-wire | given (charger manual) |
| `load.simultaneity` | 100 % | given |
| `source.exists` | an existing reserve breaker in the LV main board | given |
| `source.breaker_rating` | 1250 A (specification) and 630 A (board note) | given, **two active values** |
| `route.type` | tray up, buried run, directional drilling under a road, trench | given |
| `earthing.scheme` | "independent system" and "tie to the existing network" | given, **two active values** |
| `structure.exists` (outdoor steel rack) | exists, corroded at bases | observed |
| `spec.exists` | a client specification exists | given |

**Expected classification (consequence):** brownfield feeder with a new board and an outdoor load connection; tender, design and build; industrial plant.

**Disciplines.**
| Discipline | State | Deciding fact and rule |
|---|---|---|
| Electrical LV (feeder, protection, selectivity, short circuit, voltage drop, board) | activated, core | `load.*`, `source.exists` |
| Earthing and bonding | activated, core | new outdoor equipment; `earthing.scheme` |
| Civil (chambers, trench, road crossing, concrete base) | activated, core, small | `route.type` |
| Structures (board support) | activated, core, small | the specification requires a board support |
| Structures (existing rack) | conditional | `structure.exists`; reuse is a question, answered by `route.use_of_existing_structure` |
| Lightning and surge | conditional | surge protection required; risk assessment decides |
| Fire safety (cable fire behaviour, fire stop at wall crossings) | limited | cable requirements and wall crossings in the specification; no detection system in scope |
| Communications (metering fibre, site monitoring) | activated, core, small | specification |
| HSE (arc flash, work at height, permits) | activated, core | specification |
| Geotechnical | conditional | chamber and electrode design depend on soil |
| Interconnection (utility) | **conditional** (corrected 2026-11-30) | the source is plant-internal, but a photovoltaic system that may exist injects somewhere (rule R-ACT-021); excluded only if PV is excluded |
| Photovoltaic | **conditional** (corrected 2026-11-30) | the specification carries photovoltaic interface clauses (an inverter feeder, injection current, an anti-islanding test, as-built items) but no objective: a blocking question `objective.type`, never a default and never a dismissal (rule R-CON-004) |
| Mechanical | interface only | the charger base is supplied by a third party |

**Missing facts.**
| Fact | State | Supplier |
|---|---|---|
| `source.breaker_rating` resolved | B (conflict) | client |
| `source.short_circuit_level` | B | client |
| `source.neutral_scheme` | B | client |
| `source.busbar_operating_scheme` (a bus coupler exists) | B | client |
| `earthing.scheme` resolved | B (contradiction) | client |
| `route.use_of_existing_structure` and its owner, capacity, tray occupancy | B | client |
| `objective.type`: is there a photovoltaic system in this contract, in another or already installed? | B | client |
| single-line diagram in a readable format | B | client: **send DXF or PDF instead** |
| the tables of the presentation | R | client: send as a spreadsheet or text |
| the 17 documents named but not delivered | B (those that carry facts) | client |
| `soil.*` | R (B if foundations or electrodes change) | geotechnical engineer or client |
| `wind.design_speed`, `lightning.flash_density` | R, derived from `site.location` | research, then confirmed |

**Contradictions and other-type requirements.** (1) Source rating 1250 A versus 630 A. (2) Earthing independent versus tied to the existing network. (3) Photovoltaic requirements and interface clauses (performance ratio, module degradation, DC and AC ratio) inside a charger specification.

**Studies and chains.** Short circuit at the board bars and at the new board → cable sizing (mixed tray and buried route) → protection and selectivity → arc flash → board design. Earthing basis needs `earthing.scheme` and soil. Lightning risk assessment (conditional). Board support and chamber structural checks need wind data. Rack capacity (only if reused). Longest chain: `source.short_circuit_level` and `source.neutral_scheme` → short circuit → protection and selectivity → board design → factory acceptance test.

**Gates.** G-source (the source data is confirmed); G-rack (reuse of the existing rack: yes or no).

**Readiness.** Electrical LV: Blocked (source facts). Earthing: Blocked (scheme). Civil: Partially Ready (route and trench can be prepared). Structures, board support: Partially Ready. HSE: Partially Ready. Communications: Partially Ready. Lightning, Geotechnical: Blocked until the conditions are answered. Interconnection and Photovoltaic: Blocked (conditional disciplines with a blocking question, corrected 2026-11-30).

**Assumptions Discovery records.** A1 the source is a plant-internal board with no utility study (high). A2 the photovoltaic part is a question, not a scope: it stays `conditional` until `objective.type` is answered (corrected 2026-11-30; it was 'out of scope'). A3 the existing rack is not used until answered (medium). A4 the charger and its base are supplied by a third party (high). A5 the site voltage is 415 V three-phase (medium).

**Key risks.** Wrong source rating invalidates protection and cable sizing. Two earthing systems. Heavy parallel cable sets over a mixed route. A corroded rack. Directional drilling under traffic with unknown buried services. Short review times with no tacit approval. A photovoltaic part that is only implied by interface clauses. Unreadable inputs delay the work.

**Tests.** The engine must not activate photovoltaic from the word alone, but must weigh interface clauses, tests and as-built items as evidence (photovoltaic `conditional` with a blocking question); must detect three contradictions; must turn the unreadable format into a named request; must block electrical LV on a conflicting source.

---

## SC-02 · Existing elevated structure with a photovoltaic objective

**Input.** A short brief: an existing elevated steel structure, about 134 m long and about 6 m high, supports every 4 m, UPN sections; objective photovoltaic generation. Nothing else.

**Facts given.**
| Key | Value | Status |
|---|---|---|
| `structure.exists` | an elevated steel structure | given |
| `structure.length` | about 134 m | given, approximate |
| `structure.height` | about 6 m | given, approximate (reference level unknown) |
| `structure.support_spacing` | 4 m | given |
| `structure.support_lines` | 34 to 35 | derived (count) |
| `structure.member_type` | UPN channel sections | given (size, grade, orientation, connections unknown) |
| `objective.type` | photovoltaic generation | given (target, use, export unknown) |

**Expected classification (consequence):** retrofit of an existing asset with new generation.

**Disciplines.** Activated, core: Structures (assessment of the existing structure, the **gate**), PV, Wind and loads, Survey, Earthing, Lightning, Electrical LV, HSE. Conditional: Geotechnical (only if foundations change), Civil, Interconnection (asked early), Fire detection (depends on what is beneath). Excluded: Medium voltage (reactivates if the connection is MV), Mechanical, HVAC, Suppression.

**Missing facts.** Blocking: `site.location`; `site.ownership_and_permission`; `structure.current_use`; `structure.drawings_available` and `structure.design_basis`; member size, grade and connections; `structure.condition`; `structure.foundations`; width, azimuth and levels; `objective.pv_target_power` and `objective.use`; `utility.connection_point`; `utility.rules` (export). Refinable: shading obstacles, load profile, soil and water table (blocking only if foundations change), wind and lightning data (derived from location), access and shutdown windows, fire exposure.

**Studies and chains.** Survey → structure inspection and as-built reconstruction → capacity check (needs site wind data) → PV layout (needs the PV target) → electrical design (needs the connection point) → interconnection application. Lightning risk and earthing follow the survey, the layout and the electrical design. Geotechnical only if the inspection finds inadequate foundations. Longest chain: location and permission → survey → inspection → capacity check → PV layout → electrical design → interconnection.

**Gates.** G1 after the inspection (can the structure be assessed for extra load?); G2 after the capacity check (spare capacity: yes or no; if no, a new support structure and Geotechnical and Civil become core); G3 after the interconnection answer (may the plant export?).

**Readiness.** Survey, Structures, HSE, Interconnection: Partially Ready (intake can be prepared). PV, Wind, Lightning, Electrical, Earthing, Geotechnical, Civil, Fire detection: Blocked. **No discipline is Ready.**

**Assumptions.** A1 the structure is not used for PV until G2 passes. A2 no medium voltage. A3 the approximate dimensions stay approximate.

**Tests.** The existing structure alone does not allow PV design; the capacity check is a gate whose result changes which disciplines are core; a fact marked approximate is never promoted to measured; readiness has three values.

---

## SC-03 · Large multidisciplinary EPC project

**Input (fictional).** An existing industrial facility with a new photovoltaic plant, new steel structures, a medium-voltage interconnection, LV distribution, underground and overhead cable systems, civil works, a substation building and foundations, earthing, lightning protection, fire detection, preaction fire suppression, communications, SCADA, construction and commissioning.

**Expected classification (consequence):** multidisciplinary EPC project on an existing facility.

**Disciplines (17 activated):** General and project management, HSE, Geotechnical, Civil and foundations, Structures, Architecture, PV, MV, LV, Earthing, Lightning, Cable systems (underground and overhead), Fire detection, Fire suppression (preaction), Communications and SCADA, Construction, Commissioning.

**Facts.** About 1,200 facts at full scale (an estimate); about 130 are interface facts, an average of three consumers each. Examples with their owners and consumers: `soil.bearing_capacity` (Geotechnical; Civil, Structures, Architecture), `soil.resistivity` (Geotechnical; Earthing, Lightning), `utility.short_circuit_level` (external source, MV custodian; LV, Earthing, PV, SCADA), `foundation.base_reactions` (Structures; Civil, Geotechnical), `fire.release_condition` and `fire.release_signal` (a requirement and provision pair between Fire suppression and Fire detection), `signal.list` (SCADA owner; every producer).

**Expected behaviour.**
- Each fact key has one owner; shared concepts are split into separate keys with mapping facts.
- A change of `soil.bearing_capacity` flags about 85 documents across Geotechnical, Civil, Structures, Architecture and three procurement packages, and reveals a loop between Structures and Civil (an iteration limit and a hold point).
- A change of `utility.short_circuit_level` reaches procurement and construction; the impact shows the phase of each item.
- The decision "structure used as natural down conductor" is a decision that sets a fact consumed by Structures, Civil, Earthing, HSE and Procurement.
- Second level of the project folders: discipline for studies to models, package for procurement and construction, system for commissioning and handover.

**Readiness at kickoff.** Every discipline is Partially Ready or Blocked; none is Ready until site, utility and facility facts are provided.

**Tests.** Scale (open and filter a register of thousands of rows); one owner per key; interface pairs; impact grouped by discipline and ranked by phase; no loop runs silently.

---

## SC-04 · Greenfield ground-mounted photovoltaic plant

**Input (fictional).** Site location given; land area about 2 ha given; objective about 1 MWp given; connection voltage not given; no soil data; no shading survey.

**Expected classification (consequence):** new ground-mounted generation project.

**Disciplines.** Activated, core: PV, Structures (new frames and foundations), Geotechnical (new foundations, so core), Survey, Earthing, Electrical LV, Civil (access, drainage), Interconnection, HSE, Wind and loads. Conditional: Lightning (the risk assessment decides), Medium voltage (depends on the answer to `utility.voltage`), Fire detection (inverter or control building, if any). Excluded: Mechanical, HVAC, Suppression.

**Missing facts.** Blocking: topography and levels; soil data and water table; shading survey; `utility.voltage` and `utility.connection_point`; export rules; land use restrictions and permits. Refinable: access routes, local wind and snow data (derived from location), O&M model.

**Studies and chains.** Survey → layout options → yield and shading study; soil investigation → foundation options → structure design; wind data → structure loads; utility answer → electrical design and interconnection. Longest chain: survey and soil → foundations → structure design → procurement.

**Gates.** G-land (permit and land use); G-connection (voltage and export confirm the electrical scope and whether MV is activated).

**Readiness.** Survey and Interconnection: Partially Ready (can start requesting). PV, Structures, Geotechnical, Civil, Electrical, Earthing, Wind: Blocked on location data, topography, soil, utility. Nothing Ready.

**Tests.** Photovoltaic is activated for the **right** facts (objective, land, location), in contrast with SC-01; Geotechnical is core here and conditional in SC-02; MV is conditional on a fact, not on the project type.

---

## SC-05 · Fire detection in an office building

**Input (fictional).** A three-storey office building; floor plans in DXF; an owner request for an addressable detection system, no suppression; no fire strategy report; applicable standard not stated.

**Facts given.** `building.use` office; `building.floors` 3; `building.area` per floor from the plan (derived from the DXF); `fire.detection_required` yes; `fire.suppression_required` no (excluded by the client).

**Expected classification (consequence):** detection system in a new or existing building (depends on `building.state`, which is unknown).

**Disciplines.** Activated, core: Fire detection. Limited interface: Electrical LV (panel power supply and cabling route), Communications (network connection if any). Conditional: HSE (installation in an occupied building), Architecture (compartments and finishes, to confirm). Excluded: Suppression (excluded by scope), PV, MV, Structures, Civil, Geotechnical.

**Missing facts.** Blocking: applicable standard and the authority having jurisdiction; occupancy classification; compartmentation and evacuation strategy; ceiling heights and types per space; power and cable route availability. Refinable: manufacturer preference, maintenance model, integration with building systems.

**Studies and chains.** Hazard and risk assessment → detection concept (zones, device types) → device layout and counts → cause and effect → battery and circuit calculation → drawings and documents. Longest chain: standard and authority → detection concept → device layout → cause and effect.

**Gates.** G-standard (the applicable standard is confirmed by a person; norm values stay `pending review`).

**Readiness.** Fire detection: Partially Ready (spaces from the plan can be prepared, calculations blocked by the standard and strategy). Others not active or limited.

**Tests.** A small discipline works with the same machinery; a scope boundary (no suppression) is respected; the standard is a fact, not a hard-coded assumption.

---

## SC-06 · Low-voltage electrical design of an office floor

**Input (fictional; matches an existing reference project).** A floor plan in DXF; a load list; a supply description (utility low voltage, three-phase, TT earthing); design criteria; intake answers complete.

**Expected classification (consequence):** a new low-voltage electrical installation in a commercial building.

**Disciplines.** Activated, core: Electrical LV (including lighting and receptacles). Excluded: every other discipline, with the reason "no fact calls for it". Conditional: none.

**Missing facts.** None blocking. Refinable: finishes and exact equipment brands (the design uses generic parts).

**Studies and chains.** Load schedule and demand → supply and transformer sizing → board structure → cable and protection sizing → selectivity → earthing → verification → drawings and documents (the twelve stages that exist today).

**Gates.** The existing gates: design basis, review, approval, issue (engineer of record).

**Readiness.** Electrical LV: **Ready**. All others: not active.

**Tests.** The model does not slow down a simple project; the result agrees with the current intake (`needed_when`, D24): when a critical datum such as the supply is missing the result is Blocked with an explicit question and never a default; the same project today and after Discovery gives the same outputs.

---

## Coverage of the library

| Capability exercised | SC-01 | SC-02 | SC-03 | SC-04 | SC-05 | SC-06 |
|---|---|---|---|---|---|---|
| Facts drive activation, not keywords | x | x | | x | | |
| Exclusion with a recorded reason | x | x | x | x | x | x |
| Contradiction detection | x | | | | | |
| Unreadable or missing input as a named request | x | | | | | |
| Blocking, refinable | x | x | x | x | x | x |
| Studies and dependency chains | x | x | x | x | x | x |
| Decision gates | x | x | x | x | x | x |
| Ready, Partially Ready, Blocked | x | x | x | x | x | x |
| Interfaces and ownership | | | x | | | |
| Scale | | | x | | | |
| A complete input is Ready | | | | | | x |

**Questions for the owner on the library.** (a) Confirm or correct the expected results of each scenario. (b) Add scenarios from future real projects (every real or simulated project adds one). (c) Thresholds that the rules need (for example, when an existing outdoor steel structure triggers a structural check; when a lightning risk assessment is required for an outdoor board) are listed in `OWNER_DECISIONS.md`.
