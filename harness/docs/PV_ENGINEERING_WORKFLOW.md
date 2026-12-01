# Photovoltaic engineering workflow: from client request to as-built

**Status:** DRAFT for the owner (2026-11-30; revision B the same day adds the stages S03A Topographical Assessment, S09A Concept Design and S31A Testing, and the line "facts that unlock IFC issuance" on every card). An engineering exercise, not software. It states how a photovoltaic project is executed when it is executed well, step by step, in the form that Discovery, the fact catalogue, readiness, the study and deliverable catalogues, the registers and the discipline manifest will consume. **Research-Derived, Pending Verification:** it contains no norm value, no calculated number and no text copied from a standard; every value that a step needs comes from an engine, a norm record `pending review` or a person.
**Relation to earlier documents:** it deepens `PHOTOVOLTAIC_ENGINEERING_PROCEDURE.md` (phases P0 to P10, activities A1 to A16, project types, annex on wind, structures and lightning), which stays as the reference for the project types and the technical annex; this workflow adds the stage cards, the facts, the gates and the link with Discovery. It does not replace the BACKLOG, the ADRs or the program documents (`DISCOVERY_PLATFORM_ROADMAP.md`, `DISCOVERY_PLATFORM_IMPLEMENTATION_PROGRAM.md`). Nothing here changes production behaviour.
**Reference project:** the private material of Project 01 (`.local/01`, never in this repository) was used as the validation case; its stage-by-stage record is private. The generic findings it exposed are in section 8.

## 1. How to read it
Each of the 40 stages is a card with the eleven fields requested: objective, entry criteria, input facts, missing facts, required studies, required calculations, required decisions, required deliverables, required registers, decision gates and exit criteria; and six lines on the interaction with Discovery: the facts Discovery creates, the facts it requests, the blocking facts and what they block (the full list of missing facts is the row above), the facts that unlock preliminary engineering, those that unlock detailed engineering and those that unlock IFC issuance.
Conventions: `code` is a fact key of `config/discovery/fact_catalogue.json` or, when marked new, a proposed addition (section 6); study and calculation ids are those of `config/discovery/studies.json` or proposed (marked new); statuses are `unknown`, `given`, `observed`, `measured`, `derived`, `assumed`, `decided`, `not_applicable`. **Owner decisions [OD]** are marked where a person must supply a value, a threshold or a standard.

## 2. The four levels of engineering readiness
The levels define what Discovery means by "can start" and "can issue":
| Level | What it allows | What the facts must be |
|---|---|---|
| **Prepare** | Plan, request, collect, prepare scopes; no engineering result | Nothing beyond the request; the rows exist as `unknown` |
| **Preliminary** | Concept and basic engineering, budget and feasibility, with explicit assumptions | `given`, `approximate`, `observed` or `assumed` facts (each assumption has a name, a date and a reason); Research-Derived values flagged; nothing is issued |
| **Detailed** | Calculations, drawings, schedules and specifications for review | Facts at their minimum status for calculation (`measured`, reviewed `given`, `derived` from reviewed inputs, `decided`), reviewed, not conflicted; norm values may still be `pending review`; only non-critical, recorded assumptions open |
| **IFC issuance** | The package issued for construction | Every gate of the design passed; every needed fact at its minimum status and unchanged since the check; no critical assumption open; no norm value `pending review` in a deliverable for construction (rule D21); independent check done; the engineer of record signs (G-IFC) |
Today the intake sets have two levels (`prepare`, `calculate`); this workflow needs four (finding F6). Every stage card states which facts unlock each level.

## 3. Roles and variants
**Engagement role** (a fact, `project.engagement_role`): owner's engineer (writes the specification, evaluates bids), contractor's engineer on a tender or a design-and-build contract (answers a client specification, designs, supplies, builds, tests), independent reviewer. The stage cards are written for the contractor or owner's engineer in the same order; where a step inverts (S28 specification, S30 procurement) the card says so.
**Project types** (S02): rooftop low-rise, rooftop high-rise, ground-mounted, elevated structure, and **carport or canopy**; and the connection types: behind a load board, grid-connected, off-grid. A compound project is split into sub-projects, each classified from its own facts. The activities specific to each type are in `PHOTOVOLTAIC_ENGINEERING_PROCEDURE.md` section 5.
**Disciplines** (the discipline manifests): general and project management, HSE, survey, geotechnical, civil, structures, architecture, PV, MV, LV, earthing, lightning, cable systems, fire, communications and SCADA, interconnection. Their roles are in the earlier procedure.

## 4. The 40 stages at a glance

| Stage | Title | Phase | Gates | Main deliverables |
|---|---|---|---|---|
| S00 | Client Request and Requirements Baseline | P0 to P1 | **G-REQ** requirements baseline accepted by the client. | Requirements specification |
| S01 | Discovery | P0 to P2 | **G-DISC** Discovery Report reviewed and issued (revision A) by the engineer of record. | Discovery Report |
| S02 | Project Classification | P1 | Part of G-DISC. | Classification record inside the Discovery Report (revision B). |
| S03 | Site Information Collection | P2 | **G-SITE** site information accepted. | Site information report |
| S03A | Topographical Assessment | P2 | **G-TOPO** topographic survey accepted (checked against independent control points). | Topographic plan and terrain model |
| S04 | Utility Information Collection | P3 | **G-UTIL** technical connection conditions received, or an assumption accepted by the owner. | Utility enquiry letter |
| S05 | Existing Structure Assessment | P2 to P5 | **structure_assessable** (G1); **structure_capacity** (G2). | Structure condition report |
| S06 | Geotechnical Assessment | P2 to P5 | **G-GEO** geotechnical report accepted. | Soil report review |
| S07 | Wind and Environmental Assessment | P4 to P6 | **G-ENV** environmental basis confirmed by the engineer of record. | Wind assessment report |
| S08 | Energy Yield Assessment | P1 to P5 | **G-YIELD** yield basis accepted by the client. | Yield report |
| S08A | Meteorological Dataset Acquisition | P2 to P5 | none (a data step; its record is part of G-YIELD) | Weather dataset record |
| S09 | Shading Assessment | P2 to P5 | Part of G-CONCEPT. | Shading report and map. |
| S09A | Concept Design | P4 | **G-CONCEPT** concept approved by the client. | Concept report |
| S10 | Equipment Selection | P4 to P6 | **G-EQUIP** equipment basis approved by the client. | Equipment list |
| S11 | Layout Development | P4 to P6 | **G-BASIC** basic layout frozen (the concept was approved at S09A). | PV layout (revision A concept, B basic, then detailed) |
| S12 | String Design | P5 to P6 | Part of G-BASIC. | PV calculation report |
| S13 | DC Design | P5 to P6 | Part of G-BASIC. | DC single-line diagram |
| S14 | AC Design | P5 to P6 | Part of G-BASIC. | AC single-line and multi-line diagrams |
| S15 | MV Design | P5 to P6 | **G-MV** utility accepts the MV scheme. | MV single-line diagram |
| S16 | Protection Philosophy | P5 | **G-PROT** philosophy approved by the client and, where required, the utility. | Protection philosophy document (new deliverable). |
| S17 | Protection Coordination | P6 | **G-SETTINGS** settings accepted by the utility and the client before commissioning. | Electrical calculation report |
| S18 | Cable Routing | P5 to P6 | **rack_reuse** when an existing structure is a candidate. | Cable route plan |
| S19 | Earthing | P5 to P6 | **G-EARTH** scheme decided and every contradiction resolved. | Earthing basis report |
| S20 | Lightning Protection | P5 to P6 | **G-LPS** lightning concept accepted. | Lightning risk report |
| S21 | Structural Design | P5 to P6 | **G-STRUCT** structural design reviewed by an independent check. | Structural calculation report |
| S22 | Civil Design | P5 to P6 | **G-CIVIL** civil design reviewed. | Civil calculation report |
| S23 | Substation and Equipment Building Design | P5 to P6 | **G-SUBST** layout verified for clearances, ventilation and fire access. | Building layout |
| S24 | SCADA, Communications and Monitoring | P5 to P6 | **G-SCADA** signal list agreed with every producer. | Signal list |
| S25 | HSE, Fire and Constructability Review | P4 to P8 | **G-HSE** design HSE review passed. | HSE plan |
| S26 | Interconnection Application and Permits | P3 to P6 | **export_allowed** (G3); **G-PERMIT** permits obtained. | Application package (new) |
| S27 | Bill of Quantities | P1 to P7 | **G-BOQ** BoQ reviewed. | BoQ |
| S28 | Technical Specifications | P6 | **G-SPEC** specifications reviewed. | Technical specifications |
| S29 | Design Review and Issued For Construction | P6 | **G-IFC** signed by the engineer of record (no approval on an unreviewed norm value). | Issued-for-construction set |
| S30 | Procurement Support | P7 | **G-PO** orders placed and vendor drawings approved. | RFQ package |
| S31 | Construction Support | P8 | **G-MC** mechanical completion. | Field reports |
| S31A | Testing | P8 to P9 | **G-TEST** test results accepted and the plant ready for commissioning. | Factory and site acceptance protocols |
| S32 | Commissioning | P9 | **G-ENERG** energisation authorisation. | Commissioning procedure |
| S33 | Performance Verification | P9 | **G-PERF** performance accepted. | Performance test report. |
| S34 | Handover | P10 | **G-HAND** handover certificate. | O&M manual |
| S35 | As Built | P8 to P10 | **G-ASB** as-built accepted. | As-built set (layout, single-line diagram, earthing) |

## 5. Stage cards

### S00 · Client Request and Requirements Baseline (P0 to P1)

| Field | Content |
|---|---|
| **Objective** | Capture what the client wants and why, fix the boundary of the scope (who supplies what) and the role of the engineering team, and freeze a requirements baseline that every later step traces to. |
| **Entry criteria** | A request exists in any form (brief, tender, call, meeting, e-mail). No site or grid data is needed yet. |
| **Input facts** | `objective.type`, `objective.pv_target_power`, `objective.energy_use`, `objective.budget_range`, `objective.deadline`, `project.client_specification_exists`, `project.regulator_or_authority`, `site.location` (as stated); new: `pv.subsystem_in_scope`, `project.engagement_role`, `project.contract_form`, `project.review_rules`, `pv.performance_ratio_target`, `pv.design_life`, `pv.degradation_rate`. |
| **Missing facts** | Target power or energy; use of the energy; budget and deadline; scope boundary (modules, inverters, structure, building, connection, monitoring: by whom); engagement role (owner's engineer or contractor's engineer); contract form (design only, design and build, EPC); contractual review and acceptance rules; the list of documents the client holds. |
| **Required studies** | None. Requirements analysis is a task with a record, not a study. |
| **Required calculations** | None. No order-of-magnitude number is written by hand: a first size comes from an engine run in S08 or S11. |
| **Required decisions** | Proceed or not (go/no-go); engagement form; jurisdiction and standards basis (a person confirms the standards; norm values stay `pending review`). |
| **Required deliverables** | Requirements specification; scope boundary statement; meeting minutes; first Information Request List. |
| **Required registers** | Received files; fact (given, unknown); information request; assumptions (scope); risk (first entries); decision log (go/no-go); document register (rows `Planned` seeded from the Deliverables Plan). |
| **Decision gates** | **G-REQ** requirements baseline accepted by the client. |
| **Exit criteria** | Requirements have ids and acceptance criteria; the scope boundary and the engagement role are stated; open questions are registered with a supplier. |
| *Facts Discovery creates* | Facts stated in the request (`given`, with the source file and place); `unknown` rows for every key the intake sets will need. |
| *Facts Discovery requests* | Objective, use, power, budget, deadline, scope boundary, engagement role, standards basis, contractual review rules. |
| *Blocking facts and what they block* | Nothing is calculated yet; every discipline is Blocked or Partially Ready (can prepare). |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Not an input of the IFC package; the requirements baseline (G-REQ) is what the package traces to. |

### S01 · Discovery (P0 to P2)

| Field | Content |
|---|---|
| **Objective** | Determine what must be known before engineering decisions can be made: disciplines in and out with reasons, missing facts, studies, dependencies, gates, assumptions, risks, deliverables and the readiness of every discipline. |
| **Entry criteria** | A request and the received files; ideally G-REQ. Discovery runs again whenever a fact changes. |
| **Input facts** | Every fact of S00 and every fact proposed from the received files (`Unreviewed` until a person reviews); the rule base, the study and deliverable catalogues, the intake sets. |
| **Missing facts** | Whatever the rules mark with `need_fact` (blocking or refinable), including documents named but not delivered and files that cannot be read (with the format to send instead). |
| **Required studies** | None. Discovery is the planner of the studies. |
| **Required calculations** | None. |
| **Required decisions** | Acceptance of the recorded assumptions; review of proposed facts; answers to the thresholds that the rules need (owner). |
| **Required deliverables** | Discovery Report; Information Request List; Study Plan; Deliverables Plan. |
| **Required registers** | All registers are opened: fact, information request, assumptions, risk, decision log, document, received files. |
| **Decision gates** | **G-DISC** Discovery Report reviewed and issued (revision A) by the engineer of record. **fire_standard_confirmed** when a fire system is in scope. |
| **Exit criteria** | Readiness stated per discipline (Ready, Partially Ready, Blocked) with the reason; every blocking fact has a request and a supplier; contradictions and unreadable inputs are listed. |
| *Facts Discovery creates* | All the facts above; contradictions; assumptions with the rule that raised them; the dependency chains and gates of the Study Plan. |
| *Facts Discovery requests* | Every blocking and refinable fact, to its supplier (client, surveyor, structural engineer, geotechnical engineer, utility, authority). |
| *Blocking facts and what they block* | Any discipline whose intake set is incomplete or conflicted. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | The current Discovery Report shows every discipline at IFC readiness: no blocking fact, no conflicted fact, no critical assumption open. |

### S02 · Project Classification (P1)

| Field | Content |
|---|---|
| **Objective** | State what kind of project the facts describe (host: roof low-rise, roof high-rise, ground, elevated structure, carport or canopy; new or retrofit; behind a load board, grid-connected or off-grid; power class) so that the right activities, studies and risks apply. Classification is a consequence of the facts, never an input. |
| **Entry criteria** | Discovery Report revision A. |
| **Input facts** | `structure.exists`, `site.land_area`, `building.state`, `objective.*`, `utility.voltage`, `pv.subsystem_in_scope`; new: `pv.mounting_type`, `pv.connection_type`. |
| **Missing facts** | Host type; new or existing host; point of connection; power class; whether the project is compound (two assets that share a board or a route). |
| **Required studies** | None. |
| **Required calculations** | None. |
| **Required decisions** | Confirm the classification and select the variant of the procedure (sections of the project types). A compound project is split into sub-projects with their own classification. |
| **Required deliverables** | Classification record inside the Discovery Report (revision B). |
| **Required registers** | Fact (`pv.mounting_type`, `pv.connection_type`); decision log. |
| **Decision gates** | Part of G-DISC. **source_data_confirmed** when an existing source feeds the work. |
| **Exit criteria** | Classification stated with its basis (the facts), the variant selected, sub-projects identified. |
| *Facts Discovery creates* | `pv.mounting_type` and `pv.connection_type` as `derived` facts with the rule. |
| *Facts Discovery requests* | Host type and connection type when missing. |
| *Blocking facts and what they block* | Structure, geotechnical and civil decisions until the host type is known. |
| *Facts that unlock preliminary engineering* | Host type and power class (given, approximate allowed). |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Classification confirmed and unchanged since the design basis (a change reopens the design basis). |

### S03 · Site Information Collection (P2)

| Field | Content |
|---|---|
| **Objective** | Obtain the non-geometric facts of the site: location, access, existing services, environment, soiling, restrictions and permissions (the geometry is S03A). |
| **Entry criteria** | G-DISC; permission to enter and to survey. |
| **Input facts** | `site.location`, `site.ownership_and_permission`, `site.access_and_shutdown_windows`, `site.existing_services`, `site.land_area`, `site.land_use_restrictions`, `site.altitude`; new: `site.soiling_conditions`, `site.corrosivity_category`. |
| **Missing facts** | Access and crane routes; services; environment (dust, salinity, birds, agriculture); restrictions; permissions. |
| **Required studies** | `site_survey` (the non-geometric part: services, access, environment). |
| **Required calculations** | None. |
| **Required decisions** | Scope of the site information to collect; extra investigations (services, environment). |
| **Required deliverables** | Site information report; photograph record with scale; services map. |
| **Required registers** | Received files; fact (`measured`, `observed`); information request; risk. |
| **Decision gates** | **G-SITE** site information accepted. **land_permit** when land use or a permit applies. |
| **Exit criteria** | Site information reviewed; access, services, environment and restrictions recorded with their source. |
| *Facts Discovery creates* | `site.*` facts as `given` or `observed` with source. |
| *Facts Discovery requests* | Client: access, services, restrictions, permissions. Surveyor: photographs with scale (geometry is requested in S03A). |
| *Blocking facts and what they block* | Everything that needs the location: yield, wind, lightning density, utility enquiries. |
| *Facts that unlock preliminary engineering* | Location and approximate access (`given`). |
| *Facts that unlock detailed engineering* | Reviewed `given` access, services and restrictions. |
| *Facts that unlock IFC issuance* | Site facts accepted (G-SITE), `measured` or reviewed `given`, unchanged since. |

### S03A · Topographical Assessment (P2)

| Field | Content |
|---|---|
| **Objective** | Obtain the geometry of the site and of any host: boundary, levels, contours, a terrain model, existing features, obstacles with heights, horizon, coordinate system and datum, so that every later drawing and calculation shares one geometric basis. |
| **Entry criteria** | G-DISC; permission to enter and to survey; control points available or to be established. |
| **Input facts** | `site.topography` (dataset), `site.land_area`, `site.obstacles_and_shading`, `structure.length`, `structure.width`, `structure.height`, `structure.azimuth`; new: `site.horizon_profile`, `site.coordinate_system`, `site.control_points`. |
| **Missing facts** | Boundary; levels and contours; terrain model; obstacle heights; horizon; coordinate system and datum; control points. |
| **Required studies** | `site_survey` (the topographic part). |
| **Required calculations** | Slope and aspect analysis; usable area after exclusions; earthwork volumes (later, with civil). |
| **Required decisions** | Survey method and accuracy class (total station, drone, laser scan); coordinate system and datum; additional surveys (utilities, trees). |
| **Required deliverables** | Topographic plan and terrain model; boundary plan; survey report with control points. |
| **Required registers** | Received files; fact (`measured` datasets); information request; risk (access, vegetation). |
| **Decision gates** | **G-TOPO** topographic survey accepted (checked against independent control points). |
| **Exit criteria** | Terrain model and boundary delivered and checked; every obstacle that can shade or obstruct has a height; the coordinate system is stated on every drawing. |
| *Facts Discovery creates* | `site.topography`, `site.horizon_profile`, `site.coordinate_system` as `measured`; usable area and slope as `derived`. |
| *Facts Discovery requests* | Surveyor: boundary, contours, obstacle heights, horizon, control points, photographs with scale. Client: permission to survey and access. |
| *Blocking facts and what they block* | Shading, layout, wind exposure, civil design, cable routing (they need levels and obstacles). |
| *Facts that unlock preliminary engineering* | Approximate area and orientation (`given`, `approximate`) or public elevation data flagged Research-Derived. |
| *Facts that unlock detailed engineering* | `measured` terrain model and obstacle heights. |
| *Facts that unlock IFC issuance* | `measured` topography with control points checked (G-TOPO); one coordinate system on every drawing. |

### S04 · Utility Information Collection (P3)

| Field | Content |
|---|---|
| **Objective** | Learn how the plant may connect: point of connection, voltage, rules, fault level, export limit, metering, protection and anti-islanding requirements, approval path. The 'utility' may be an external distributor, the plant's own network operator, or both. |
| **Entry criteria** | Classification and power class known (S02). |
| **Input facts** | `utility.connection_point`, `utility.voltage`, `utility.export_limit`, `utility.rules`, `utility.approval_status`, `utility.short_circuit_level`, `utility.metering_requirements`, `source.*` for a connection behind an existing board; new: `utility.grid_code`, `utility.protection_requirements`, `utility.anti_islanding_requirements`, `utility.reactive_power_requirements`, `utility.operator_kind`. |
| **Missing facts** | Usually all of them at the start; the fault level and the approval path take longest. |
| **Required studies** | `interconnection_study` (requested from the utility or the network operator). |
| **Required calculations** | None yet. |
| **Required decisions** | Connection voltage and point; export or zero export; capacity to request. |
| **Required deliverables** | Utility enquiry letter; pre-application documents; interconnection study report when received. |
| **Required registers** | Received files; fact (`given`, custodian named for the external source); information request; risk (schedule); decision log. |
| **Decision gates** | **G-UTIL** technical connection conditions received, or an assumption accepted by the owner. |
| **Exit criteria** | Connection conditions documented; fault level known or assumed with owner acceptance; export decision made or scheduled. |
| *Facts Discovery creates* | `utility.*` unknown rows with a custodian; assumptions where the owner accepts one. |
| *Facts Discovery requests* | Utility or network operator: connection point and voltage, fault level, rules, protection and anti-islanding requirements, metering, approval path and deadlines. |
| *Blocking facts and what they block* | MV design, AC design, protection coordination, interconnection application. |
| *Facts that unlock preliminary engineering* | Assumed fault level and voltage, recorded as assumptions. |
| *Facts that unlock detailed engineering* | Fault level, rules and approvals `given` by the utility. |
| *Facts that unlock IFC issuance* | Connection conditions `given` by the utility and not superseded; approvals consistent with the issued single-line diagram. |

### S05 · Existing Structure Assessment (P2 to P5)

| Field | Content |
|---|---|
| **Objective** | Decide whether an existing host (building roof, canopy, elevated structure) can carry the plant, and with which allowable load and area; otherwise a new support structure. The assessment is a gate: nothing is laid out on a host of unknown capacity. |
| **Entry criteria** | `structure.exists` = yes; permission to inspect and load it; geometry started (S03A). |
| **Input facts** | `structure.*` (length, width, height, support spacing, member type, size, grade, connections, condition, foundations, drawings, design basis, current use, owner and permission); new: `roof.type`, `roof.load_capacity`, `roof.waterproofing`, `roof.access`; `wind.design_speed` (derived); module weight (preliminary). |
| **Missing facts** | Drawings and design basis; condition; foundations; member data; capacity. |
| **Required studies** | `structural_condition_survey`; `structure_capacity_assessment`. |
| **Required calculations** | `wind_loads_calculation`; `structure_member_check`. |
| **Required decisions** | Reuse, reinforce or replace; allowable load and area; capacity verdict. |
| **Required deliverables** | Structure condition report; capacity assessment report. |
| **Required registers** | Fact (`measured`, `decided`); decision log (verdict); assumptions (structure not used until the check passes); risk. |
| **Decision gates** | **structure_assessable** (G1); **structure_capacity** (G2). |
| **Exit criteria** | Verdict recorded with its basis; allowable load and area stated; or no-go and a new support structure. |
| *Facts Discovery creates* | `structure.*` facts as `observed`, `measured` or `derived`; the verdict as a `decided` fact. |
| *Facts Discovery requests* | Structural engineer: member data, corrosion and damage survey, foundations, design basis, verdict. Client: drawings, permission, current use. |
| *Blocking facts and what they block* | PV layout on the host, structural design, lightning concept that uses the structure. |
| *Facts that unlock preliminary engineering* | Layout with an assumed allowable load (an assumption with a name and a date). |
| *Facts that unlock detailed engineering* | The capacity verdict, with `measured` member data. |
| *Facts that unlock IFC issuance* | Capacity verdict `decided` on `measured` host data (G2); the allowable load covers the issued layout. |

### S06 · Geotechnical Assessment (P2 to P5)

| Field | Content |
|---|---|
| **Objective** | Obtain the soil parameters for foundations, earthing and cable thermal rating; decide the foundation family. |
| **Entry criteria** | Foundations, earthing or trenches are needed (ground-mounted, carport, new supports) or the existing foundations are in doubt. |
| **Input facts** | `soil.bearing_capacity`, `soil.water_table`, `soil.resistivity`, `soil.thermal_resistivity`, `soil.corrosivity`, `soil.profile`; `foundation.base_reactions` (preliminary). |
| **Missing facts** | Normally all soil data. |
| **Required studies** | `soil_investigation`. |
| **Required calculations** | None (the analysis belongs to the study). |
| **Required decisions** | Investigation scope (boreholes, penetration tests, pull-out tests, resistivity method); foundation type. |
| **Required deliverables** | Soil report review; soil dataset. |
| **Required registers** | Received files; fact (`measured`); risk. |
| **Decision gates** | **G-GEO** geotechnical report accepted. |
| **Exit criteria** | Parameters recorded with method; foundation options feasible; resistivity handed to earthing. |
| *Facts Discovery creates* | `soil.*` facts and the dataset. |
| *Facts Discovery requests* | Geotechnical engineer: bearing capacity, water table, resistivity, corrosivity, profile. |
| *Blocking facts and what they block* | Foundation design, earthing calculation, cable derating. |
| *Facts that unlock preliminary engineering* | An assumed soil class recorded as an assumption. |
| *Facts that unlock detailed engineering* | `measured` soil parameters. |
| *Facts that unlock IFC issuance* | `measured` soil parameters at every foundation location; geotechnical report accepted (G-GEO). |

### S07 · Wind and Environmental Assessment (P4 to P6)

| Field | Content |
|---|---|
| **Objective** | Define the environmental design basis: wind, snow, temperature extremes, corrosion, soiling, seismic and lightning density. |
| **Entry criteria** | Location (S03) and geometry (S03A) known. |
| **Input facts** | `site.location`, structure or plant geometry, `wind.exposure`, `site.altitude`, `climate.temperature_range`, `climate.snow_load`, `lightning.flash_density`; new: `site.seismic_basis`, `site.corrosivity_category`. |
| **Missing facts** | The code basis and return period; local data. |
| **Required studies** | `wind_assessment`. |
| **Required calculations** | None here (loads are S21). |
| **Required decisions** | Code basis and return period; exposure category. |
| **Required deliverables** | Wind assessment report; environmental basis inside the basis of design. |
| **Required registers** | Fact (`derived`, Research-Derived until a person approves); decision log; assumptions. |
| **Decision gates** | **G-ENV** environmental basis confirmed by the engineer of record. |
| **Exit criteria** | Basis recorded with its source; values flagged Research-Derived, Pending Verification until a person approves. |
| *Facts Discovery creates* | `derived` environmental facts from the location (research, never authoritative by itself). |
| *Facts Discovery requests* | Engineer of record: confirmation of the basis. |
| *Blocking facts and what they block* | Final structural design and lightning decision. |
| *Facts that unlock preliminary engineering* | Research-Derived values. |
| *Facts that unlock detailed engineering* | Values approved by a person. |
| *Facts that unlock IFC issuance* | Environmental basis approved by a person (G-ENV); no Research-Derived value left `pending review` in the package. |

### S08 · Energy Yield Assessment (P1 to P5)

| Field | Content |
|---|---|
| **Objective** | Estimate energy production and the performance ratio; basis for sizing, economics and the contractual guarantee. |
| **Entry criteria** | Location, orientation options, weather data, preliminary layout and loss assumptions. |
| **Input facts** | `site.location`, `pv.module_data`, `pv.inverter_data`, `pv.tilt`, `pv.azimuth`, `pv.shading_loss`, `pv.degradation_rate`, `pv.performance_ratio_target`, `climate.temperature_range`, `site.soiling_conditions`; new: `pv.weather_dataset` (obtained in S08A), `pv.availability_assumption`. |
| **Missing facts** | Weather dataset (S08A); module and inverter data; loss assumptions; the performance guarantee basis. |
| **Required studies** | `pv_yield_study`. |
| **Required calculations** | Yield engine run. |
| **Required decisions** | Loss assumptions (the weather source and year basis are settled in S08A); probability level (P50, P90) policy (owner). |
| **Required deliverables** | Yield report; yield sheet. |
| **Required registers** | Fact (`derived`: `pv.energy_yield`, performance ratio); assumptions (losses); decision log. |
| **Decision gates** | **G-YIELD** yield basis accepted by the client. |
| **Exit criteria** | Yield with its basis and uncertainty; ratio comparable with the contractual target. |
| *Facts Discovery creates* | `pv.energy_yield` and the performance ratio as `derived`. |
| *Facts Discovery requests* | Module and inverter choice; guarantee basis (the weather dataset is obtained by engineering in S08A). |
| *Blocking facts and what they block* | Economics and the guarantee until equipment and shading are known. |
| *Facts that unlock preliminary engineering* | Generic equipment, horizon-only shading. |
| *Facts that unlock detailed engineering* | Selected equipment, the shading result and an accepted weather basis. |
| *Facts that unlock IFC issuance* | Yield basis accepted (G-YIELD) with the selected equipment and the measured shading; guarantee basis consistent. |

### S08A · Meteorological Dataset Acquisition (P2 to P5)

| Field | Content |
|---|---|
| **Objective** | Turn the project location into the weather data the yield needs: the typical meteorological year (hourly irradiance and air temperature), the monthly solar resource and the long-term averages, with the source recorded. Engineering work, like a survey or an inspection: it is never asked of the owner. |
| **Entry criteria** | `site.location` with coordinates (an approximate town position is enough for a first pass; the surveyed position replaces it). |
| **Input facts** | `site.location`, `site.altitude`; new: `pv.weather_dataset_coordinates`. |
| **Missing facts** | The dataset itself and its record. |
| **Required studies** | none. |
| **Required calculations** | none: a data step (`epc_pv.weather`, one query per project to the default public source, PVGIS, unless another approved source is chosen; the engine itself never reads the network). |
| **Required decisions** | Source and year basis (default PVGIS typical year); whether a measured year replaces it. A query that sends a project location to an external service needs the owner's go-ahead once. |
| **Required deliverables** | Weather dataset record (appendix of the yield report). |
| **Required registers** | Fact (`obtained`: source, version, coordinates, date, files); decision log. |
| **Decision gates** | none; accepted with the yield basis at **G-YIELD**. |
| **Exit criteria** | The dataset is stored with provider, database, years, coordinates, request date and retrieved file, status `pending review`; the yield uses exactly that file. |
| *Facts Discovery creates* | `pv.weather_dataset`, `pv.weather_dataset_source`, `pv.weather_dataset_version`, `pv.weather_dataset_coordinates`, `pv.weather_dataset_date` as engineer-obtainable facts. |
| *Facts Discovery requests* | none from the owner; a task for engineering. |
| *Blocking facts and what they block* | The dataset blocks the yield (S08) and the performance estimate. |
| *Facts that unlock preliminary engineering* | Location with approximate coordinates and a retrieved typical year. |
| *Facts that unlock detailed engineering* | The surveyed coordinates and the dataset retrieved for them; a decision on measured data if available. |
| *Facts that unlock IFC issuance* | Dataset record complete and unchanged since the yield run. |

### S09 · Shading Assessment (P2 to P5)

| Field | Content |
|---|---|
| **Objective** | Quantify shading from the horizon, obstacles and rows; decide row pitch and exclusion zones. |
| **Entry criteria** | Obstacle heights and horizon (S03A); preliminary layout. |
| **Input facts** | `site.horizon_profile`, `site.obstacles_and_shading` (with heights), `pv.tilt`, `pv.azimuth`, geometry, `pv.module_data`. |
| **Missing facts** | Obstacle heights; growth of trees; heights of neighbouring buildings. |
| **Required studies** | `pv_shading_study`. |
| **Required calculations** | Obstacle and row-to-row shading. |
| **Required decisions** | Row pitch; exclusion zones; acceptable loss. |
| **Required deliverables** | Shading report and map. |
| **Required registers** | Fact (`derived`: `pv.shading_loss`); assumptions; risk. |
| **Decision gates** | Part of G-CONCEPT. |
| **Exit criteria** | Shading loss per plane or module group; zones excluded; the layout updated. |
| *Facts Discovery creates* | `pv.shading_loss` as `derived`. |
| *Facts Discovery requests* | Surveyor: obstacle heights and horizon. |
| *Blocking facts and what they block* | Final yield. |
| *Facts that unlock preliminary engineering* | Horizon profile only. |
| *Facts that unlock detailed engineering* | `measured` obstacle heights. |
| *Facts that unlock IFC issuance* | `measured` obstacle heights; shading result consistent with the issued layout. |

### S09A · Concept Design (P4)

| Field | Content |
|---|---|
| **Objective** | Choose the concept before the basic design: mounting type, technology, orientation and tilt options, inverter topology, connection scheme, structure concept, indicative size and cost, with alternatives compared and the client's approval. |
| **Entry criteria** | Preliminary yield and shading, host verdict or assumption (S05), preliminary utility conditions (S04), equipment shortlist (S10), budget. |
| **Input facts** | `objective.*`, site and host facts, preliminary yield and shading, utility conditions, `pv.mounting_type`, `pv.connection_type`, budget; new: `pv.concept_option`, `pv.indicative_cost`. |
| **Missing facts** | The client's preference and budget confirmation; the host verdict if still an assumption; the connection scheme if the utility has not answered. |
| **Required studies** | `pv_concept_comparison` (new); `pv_layout_options`; `pv_yield_study`. |
| **Required calculations** | Indicative size and cost by an engine run; yield per alternative. |
| **Required decisions** | Concept selection; the assumptions the concept rests on (each with a name and a date); proceed to basic design. |
| **Required deliverables** | Concept report; concept layout; concept single-line diagram; indicative BoQ; 3D massing. |
| **Required registers** | Decision log (concept); assumptions; risk; document. |
| **Decision gates** | **G-CONCEPT** concept approved by the client. |
| **Exit criteria** | One concept selected with its alternatives recorded; assumptions registered; open questions that the concept depends on have an owner and a date. |
| *Facts Discovery creates* | `pv.concept_option` as a `decided` fact; `pv.indicative_cost` as `derived`. |
| *Facts Discovery requests* | Client: preference, budget, constraints. Engineer of record: acceptance of the assumptions. |
| *Blocking facts and what they block* | Basic design and layout detail until the concept is decided. |
| *Facts that unlock preliminary engineering* | Given or approximate facts with recorded assumptions (this stage is itself preliminary engineering). |
| *Facts that unlock detailed engineering* | Not applicable (the concept is frozen; later changes go through the change register). |
| *Facts that unlock IFC issuance* | Concept approved and frozen (G-CONCEPT); every later change is in the change register. |

### S10 · Equipment Selection (P4 to P6)

| Field | Content |
|---|---|
| **Objective** | Choose modules, inverters, mounting system, cables and protections by technical criteria, recorded as parts in the project's own nomenclature (never a maker's codes). |
| **Entry criteria** | Preliminary yield and layout; requirements; utility requirements; environmental basis. |
| **Input facts** | `pv.module_data`, `pv.inverter_data`, `utility.grid_code`, corrosivity, budget; new: `pv.mounting_system`, `pv.equipment_warranty_basis`. |
| **Missing facts** | Vendor datasheets; availability; certifications; warranty terms; lead times. |
| **Required studies** | `pv_equipment_selection` (new). |
| **Required calculations** | None. |
| **Required decisions** | Module and inverter model and topology (string or central); mounting system; monitoring; vendor shortlist. |
| **Required deliverables** | Equipment list; datasheet register; selection report. |
| **Required registers** | Document; received files (datasheets are read, not kept); fact (`given` from vendor documents); decision log; risk (lead times). |
| **Decision gates** | **G-EQUIP** equipment basis approved by the client. |
| **Exit criteria** | Equipment basis frozen as part records, enough for string and layout design. |
| *Facts Discovery creates* | `pv.module_data`, `pv.inverter_data` as `given` datasets with source. |
| *Facts Discovery requests* | Vendor datasheets and certificates; availability and lead times. |
| *Blocking facts and what they block* | Final string design and layout. |
| *Facts that unlock preliminary engineering* | Generic parts. |
| *Facts that unlock detailed engineering* | The selected parts with datasheets. |
| *Facts that unlock IFC issuance* | Equipment basis frozen (G-EQUIP) with a reviewed datasheet dataset for every part. |

### S11 · Layout Development (P4 to P6)

| Field | Content |
|---|---|
| **Objective** | Arrange modules, rows or planes, inverters, access and maintenance paths and firefighter setbacks within the allowed area and load; iterate from concept to basic to detailed. |
| **Entry criteria** | The approved concept (S09A), allowed area and load (S05 verdict or land), shading, equipment basis, setback and access rules. |
| **Input facts** | `site.topography`, `structure.*`, `roof.*`, `pv.tilt`, `pv.azimuth`, `pv.module_data`, shading, `pv.setback_rules` (new), fire and maintenance access. |
| **Missing facts** | Setback and access rules; cable corridors; inverter and equipment positions. |
| **Required studies** | `pv_layout_options`. |
| **Required calculations** | Capacity per plane (kWp), row pitch. |
| **Required decisions** | Layout option; tilt and azimuth; DC to AC ratio target. |
| **Required deliverables** | PV layout (revision A concept, B basic, then detailed); coordinated 3D model. |
| **Required registers** | Document; fact (`derived`: module count, kWp); change; decision log. |
| **Decision gates** | **G-BASIC** basic layout frozen (the concept was approved at S09A). |
| **Exit criteria** | Module count, area, access, inverter positions and cable corridors consistent with the structure verdict and the shading result. |
| *Facts Discovery creates* | Module count and installed power as `derived`. |
| *Facts Discovery requests* | Authority and client: setback and access rules. |
| *Blocking facts and what they block* | String design (final), BoQ. |
| *Facts that unlock preliminary engineering* | Assumed setbacks, recorded. |
| *Facts that unlock detailed engineering* | Frozen basic layout with confirmed rules. |
| *Facts that unlock IFC issuance* | Basic layout frozen (G-BASIC); the detailed layout consistent with structure, shading, routes and setbacks. |

### S12 · String Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Configure modules into strings and inverter inputs within the limits of the inverter across the temperature range. |
| **Entry criteria** | Equipment basis, layout groups, temperature range. |
| **Input facts** | `pv.module_data`, `pv.inverter_data`, `climate.temperature_range`, layout groups, `pv.dc_ac_ratio` target; new: `pv.string_configuration`. |
| **Missing facts** | Voltage and current limits of the inverter inputs; module temperature coefficients. |
| **Required studies** | None. |
| **Required calculations** | `pv_string_sizing`. |
| **Required decisions** | String length; strings per input; DC to AC ratio. |
| **Required deliverables** | PV calculation report; string table. |
| **Required registers** | Fact (`derived`); document. |
| **Decision gates** | Part of G-BASIC. |
| **Exit criteria** | Every string within voltage and current limits at the temperature extremes; the number of inverters follows the string current (lesson LL-0001). |
| *Facts Discovery creates* | `pv.string_configuration` as `derived`. |
| *Facts Discovery requests* | Datasheet limits. |
| *Blocking facts and what they block* | DC design. |
| *Facts that unlock preliminary engineering* | Generic parts. |
| *Facts that unlock detailed engineering* | Selected parts. |
| *Facts that unlock IFC issuance* | Strings verified for the selected parts at the temperature extremes; table reviewed. |

### S13 · DC Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Size DC cables, string protection, combiners, isolation, surge protection, rapid shutdown where required, and DC earthing. |
| **Entry criteria** | Strings, layout, preliminary cable lengths. |
| **Input facts** | `pv.string_configuration`, route lengths (S18), ambient temperature, installation method, cable data; new: `pv.dc_protection_basis`. |
| **Missing facts** | Cable lengths; installation methods; fuse limits from the module datasheet. |
| **Required studies** | None. |
| **Required calculations** | `pv_dc_cable_sizing` (new id), `pv_dc_protection` (new id). |
| **Required decisions** | Cable type and insulation; fuse and isolator strategy; combiner topology; voltage drop target. |
| **Required deliverables** | DC single-line diagram; DC cable list; calculation report. |
| **Required registers** | Document; fact; decision log. |
| **Decision gates** | Part of G-BASIC. |
| **Exit criteria** | DC cables and protection verified for ampacity, drop and fault; lists complete. |
| *Facts Discovery creates* | Cable sections as `derived`. |
| *Facts Discovery requests* | Datasheet fuse limits. |
| *Blocking facts and what they block* | BoQ. |
| *Facts that unlock preliminary engineering* | Lengths from the layout geometry. |
| *Facts that unlock detailed engineering* | Lengths from the routing. |
| *Facts that unlock IFC issuance* | DC cables and protection verified with routed lengths; lists complete. |

### S14 · AC Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Size inverter outputs, AC cables, AC protection, the point of common coupling, metering and the anti-islanding function. |
| **Entry criteria** | Inverter selection, connection point, fault level (given or assumed). |
| **Input facts** | `pv.inverter_data`, `source.*`, `utility.*`, `load.*` behind a board, route lengths, protection requirements; new: `pv.max_injection_current`, `pv.pcc_definition`. |
| **Missing facts** | Point of common coupling; fault level; metering; reactive requirements. |
| **Required studies** | None. |
| **Required calculations** | `cable_sizing_calculation` (AC), `load_schedule_calculation` (behind a board), voltage drop, inverter fault contribution. |
| **Required decisions** | Point of common coupling; export limiting or zero export; AC protection scheme; metering. |
| **Required deliverables** | AC single-line and multi-line diagrams; electrical calculation report; cable list. |
| **Required registers** | Document; fact; decision log; interface facts with the board owner. |
| **Decision gates** | Part of G-BASIC. |
| **Exit criteria** | AC design verified against the fault level and the utility conditions; the injection current is accepted by the receiving board. |
| *Facts Discovery creates* | `pv.max_injection_current` as `derived`. |
| *Facts Discovery requests* | Utility or network operator: fault level, rules, metering. Board owner: busbar and protection data. |
| *Blocking facts and what they block* | Final protection coordination. |
| *Facts that unlock preliminary engineering* | Assumed fault level. |
| *Facts that unlock detailed engineering* | Fault level `given`. |
| *Facts that unlock IFC issuance* | AC design verified against the `given` fault level and the receiving board data; injection accepted by its owner. |

### S15 · MV Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Design transformers, MV collection, MV switchgear, MV protection and earthing; or record that medium voltage is not involved. |
| **Entry criteria** | The connection voltage is above the owner's threshold (`thr.mv_activation_voltage`) or the size requires it. |
| **Input facts** | `utility.voltage`, `utility.connection_point`, fault levels, transformer data, collection layout, cable lengths, `soil.thermal_resistivity`. |
| **Missing facts** | Utility MV conditions; transformer specification. |
| **Required studies** | `mv_design_study` (new). |
| **Required calculations** | Short circuit, load flow, voltage rise, MV cable sizing, transformer sizing. |
| **Required decisions** | Voltage level; transformer count and ratings; switchgear scheme; MV neutral earthing. |
| **Required deliverables** | MV single-line diagram; MV calculation report; specifications. |
| **Required registers** | Document; fact; decision log. |
| **Decision gates** | **G-MV** utility accepts the MV scheme. |
| **Exit criteria** | Scheme accepted by the utility; calculations verified. Implementation of the MV capability is deferred by the owner (PV-25); the stage stays in the procedure. |
| *Facts Discovery creates* | Conditional activation of the MV discipline from `utility.voltage`. |
| *Facts Discovery requests* | Utility: MV conditions. |
| *Blocking facts and what they block* | MV design until the voltage is known. |
| *Facts that unlock preliminary engineering* | Single-line concept. |
| *Facts that unlock detailed engineering* | Utility-accepted scheme. |
| *Facts that unlock IFC issuance* | If MV applies, the scheme accepted by the utility (G-MV) and the calculations verified. |

### S16 · Protection Philosophy (P5)

| Field | Content |
|---|---|
| **Objective** | Fix the protection principles: zones, devices, grid-code functions (anti-islanding, voltage and frequency), arc flash, surge protection, coordination approach, interlocks, remote tripping, who owns the settings. |
| **Entry criteria** | AC and MV single-line concept; utility protection requirements. |
| **Input facts** | `utility.protection_requirements`, `utility.anti_islanding_requirements`, fault levels, existing source protections, client standards. |
| **Missing facts** | Utility settings; data of the existing relays and breakers. |
| **Required studies** | None. |
| **Required calculations** | None: the philosophy is a decision. |
| **Required decisions** | Scheme; device types; interlocks; settings basis; ownership of settings. |
| **Required deliverables** | Protection philosophy document (new deliverable). |
| **Required registers** | Decision log; assumptions; risk; document. |
| **Decision gates** | **G-PROT** philosophy approved by the client and, where required, the utility. |
| **Exit criteria** | Philosophy signed; the list of studies to run is fixed. |
| *Facts Discovery creates* | `decided` facts for the scheme. |
| *Facts Discovery requests* | Utility and client: protection requirements and existing settings. |
| *Blocking facts and what they block* | Protection coordination. |
| *Facts that unlock preliminary engineering* | Not applicable (a decision). |
| *Facts that unlock detailed engineering* | Signed philosophy. |
| *Facts that unlock IFC issuance* | Philosophy approved (G-PROT). |

### S17 · Protection Coordination (P6)

| Field | Content |
|---|---|
| **Objective** | Calculate short-circuit currents, selectivity and arc flash; issue setting sheets and labels. |
| **Entry criteria** | G-PROT; fault levels; device data. |
| **Input facts** | `source.short_circuit_level`, `source.neutral_scheme`, `source.busbar_operating_scheme`, device data and curves, cable data, inverter fault contribution. |
| **Missing facts** | Settings and curves of the existing devices. |
| **Required studies** | None. |
| **Required calculations** | `short_circuit_calculation`, `protection_selectivity_calculation`, `arc_flash_calculation`. |
| **Required decisions** | Settings; accepted compromises on selectivity. |
| **Required deliverables** | Electrical calculation report; time-current curves; setting sheets; arc flash labels. |
| **Required registers** | Document; fact (`derived`); change. |
| **Decision gates** | **G-SETTINGS** settings accepted by the utility and the client before commissioning. |
| **Exit criteria** | Selective or justified; settings and labels issued. |
| *Facts Discovery creates* | Setting values as `derived`. |
| *Facts Discovery requests* | Existing device data from the board owner. |
| *Blocking facts and what they block* | A conflict in a fault-level fact blocks the study. |
| *Facts that unlock preliminary engineering* | Assumed fault level (recorded). |
| *Facts that unlock detailed engineering* | `given` fault level and device data. |
| *Facts that unlock IFC issuance* | Settings accepted (G-SETTINGS) from `given` fault level and device data; arc flash labels defined. |

### S18 · Cable Routing (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Define the routes of DC, AC, MV and communication cables: trays, trenches, crossings, separations, derating; and decide whether an existing structure may carry them. |
| **Entry criteria** | Layout, equipment positions, map of existing services. |
| **Input facts** | `site.existing_services`, `route.type`, `route.length`, `route.crossings`, `route.use_of_existing_structure`, `route.existing_tray_capacity`, `soil.thermal_resistivity`, `structure.*`. |
| **Missing facts** | Existing services; permission to use a structure; crossings. |
| **Required studies** | `route_selection`. |
| **Required calculations** | Cable lengths (feed S13 and S14); tray fill and sizing. |
| **Required decisions** | Trench or tray; use of an existing structure (gate); separation of power and signal. |
| **Required deliverables** | Cable route plan; cable list. |
| **Required registers** | Document; decision log; fact; interface facts with civil and structures. |
| **Decision gates** | **rack_reuse** when an existing structure is a candidate. |
| **Exit criteria** | Routes with a length and an installation method for every cable; interfaces registered. |
| *Facts Discovery creates* | `route.length` as `derived`. |
| *Facts Discovery requests* | Client: services drawings; owner of any structure to be used. |
| *Blocking facts and what they block* | Final DC and AC sizing; trench design. |
| *Facts that unlock preliminary engineering* | Lengths from the layout geometry. |
| *Facts that unlock detailed engineering* | Lengths from the routing plan. |
| *Facts that unlock IFC issuance* | Routes with a length and a method per cable; the use of any existing structure decided and acknowledged (rack_reuse). |

### S19 · Earthing (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Design the earthing and bonding of the array, structure, inverters and MV; touch and step voltages; integration with the lightning concept. |
| **Entry criteria** | Soil resistivity; fault levels; structure bonding concept; the earthing scheme decided. |
| **Input facts** | `soil.resistivity`, `earthing.scheme`, `earthing.existing_network`, `earthing.target_resistance`, `source.neutral_scheme`, `utility.short_circuit_level`, structure materials, lightning concept. |
| **Missing facts** | Resistivity; the scheme (independent or tied); data of the existing network. |
| **Required studies** | `earthing_basis`. |
| **Required calculations** | `earthing_calculation`. |
| **Required decisions** | Independent or tied; target resistance; electrode type. |
| **Required deliverables** | Earthing basis report; earthing layout; calculation report; later, the measurement protocol. |
| **Required registers** | Fact; decision log; document; interface facts with civil. |
| **Decision gates** | **G-EARTH** scheme decided and every contradiction resolved. |
| **Exit criteria** | System verified against the target; bonding list complete. |
| *Facts Discovery creates* | `earthing.target_resistance` decision. |
| *Facts Discovery requests* | Client: the scheme and the existing network. |
| *Blocking facts and what they block* | A contradiction on `earthing.scheme` blocks the discipline. |
| *Facts that unlock preliminary engineering* | Assumed soil class. |
| *Facts that unlock detailed engineering* | `measured` resistivity and a decided scheme. |
| *Facts that unlock IFC issuance* | Scheme decided (G-EARTH), resistivity `measured`, calculation verified. |

### S20 · Lightning Protection (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Assess the lightning risk; decide external protection, surge protection and bonding; integrate with the structure. |
| **Entry criteria** | Geometry, flash density, structure materials, existing lightning protection. |
| **Input facts** | `lightning.flash_density`, `structure.height`, structure materials, existing protection data, `soil.resistivity`, SPD ratings of the equipment. |
| **Missing facts** | Existing protection drawings. |
| **Required studies** | `lightning_risk_assessment`. |
| **Required calculations** | `lightning_protection_level`. |
| **Required decisions** | Protection needed or not; natural down-conductor use (`structure.used_as_natural_down_conductor`); SPD types and places. |
| **Required deliverables** | Lightning risk report; lightning layout; calculation report. |
| **Required registers** | Decision log; fact; interface facts (structures, civil, earthing, HSE); risk. |
| **Decision gates** | **G-LPS** lightning concept accepted. |
| **Exit criteria** | Decision recorded with the assessment; the interfaces acknowledged by their consumers. |
| *Facts Discovery creates* | `lightning.risk_result` as `derived`; the down-conductor decision as `decided`. |
| *Facts Discovery requests* | Client: existing protection. Owner: the threshold `thr.lightning_assessment_trigger`. |
| *Blocking facts and what they block* | Structural bonding details. |
| *Facts that unlock preliminary engineering* | Risk screening. |
| *Facts that unlock detailed engineering* | The assessment and the decision. |
| *Facts that unlock IFC issuance* | Lightning decision recorded (G-LPS); interfaces acknowledged by their consumers. |

### S21 · Structural Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Design the mounting structure and its connections; loads; fixing to the host or foundations; verify the module and the host. |
| **Entry criteria** | The G2 verdict (host) or soil data (ground); the wind basis; the layout; the module mechanical data. |
| **Input facts** | `wind.design_speed`, `structure.*`, `soil.*`, module mechanical limits, layout geometry, thermal range. |
| **Missing facts** | Clamp zones; ballast or anchor allowances. |
| **Required studies** | None (the verdict belongs to S05). |
| **Required calculations** | `wind_loads_calculation`, `structure_member_check`, stability, ballast and anchors, `foundation_design_calculation` (with civil). |
| **Required decisions** | Structure type; ballasted or anchored; materials and corrosion protection; connections. |
| **Required deliverables** | Structural calculation report; support details; structure model. |
| **Required registers** | Document; fact (`foundation.base_reactions`, an interface); change. |
| **Decision gates** | **G-STRUCT** structural design reviewed by an independent check. |
| **Exit criteria** | Members, connections, anchors and reactions complete; the interface with civil frozen at a hold point. |
| *Facts Discovery creates* | `foundation.base_reactions` as `derived`. |
| *Facts Discovery requests* | Engineer of record: confirmation of the wind basis. |
| *Blocking facts and what they block* | Civil design; IFC. |
| *Facts that unlock preliminary engineering* | Research-Derived wind basis. |
| *Facts that unlock detailed engineering* | Approved basis, `measured` host data. |
| *Facts that unlock IFC issuance* | Structural design independently checked (G-STRUCT) on the approved environmental basis; reactions frozen at a hold point. |

### S22 · Civil Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Foundations, grading, drainage, roads, trenches, chambers, fencing, equipment pads. |
| **Entry criteria** | Reactions, soil data, layout, routes. |
| **Input facts** | `foundation.base_reactions`, `soil.*`, `site.topography`, `route.*`, trench requirements. |
| **Missing facts** | Drainage data; permits. |
| **Required studies** | None. |
| **Required calculations** | `foundation_design_calculation`, `chamber_structural_check`. |
| **Required decisions** | Foundation type; drainage strategy; fencing. |
| **Required deliverables** | Civil calculation report; civil drawings; specifications. |
| **Required registers** | Document; fact; change; acknowledgments of the interfaces. |
| **Decision gates** | **G-CIVIL** civil design reviewed. |
| **Exit criteria** | Foundations and civil works consistent with the reactions and routes. |
| *Facts Discovery creates* | `foundation.embed_provision` as `derived`. |
| *Facts Discovery requests* | Geotechnical engineer: the data that is still missing. |
| *Blocking facts and what they block* | IFC of the civil package. |
| *Facts that unlock preliminary engineering* | Assumed soil class. |
| *Facts that unlock detailed engineering* | `measured` soil and frozen reactions. |
| *Facts that unlock IFC issuance* | Civil design reviewed (G-CIVIL) on frozen reactions and `measured` soil data. |

### S23 · Substation and Equipment Building Design (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | House the inverters, switchgear, transformer and control: a building or a prefabricated enclosure; layout, clearances, ventilation, fire, cable entries. |
| **Entry criteria** | Equipment selection; the MV and AC schemes. |
| **Input facts** | `room.dimensions_and_clearances`, equipment dimensions and heat loads, fire requirements, site facts. |
| **Missing facts** | Heat loads; fire strategy. |
| **Required studies** | None. |
| **Required calculations** | Ventilation load when enclosed; building earthing; structural check. |
| **Required decisions** | Building or prefabricated enclosure; ventilation approach. |
| **Required deliverables** | Building layout; general arrangement drawings; specification. |
| **Required registers** | Document; interface facts (architecture and electrical). |
| **Decision gates** | **G-SUBST** layout verified for clearances, ventilation and fire access. |
| **Exit criteria** | Layouts verified. |
| *Facts Discovery creates* | `room.dimensions_and_clearances` as `derived` by the owner discipline. |
| *Facts Discovery requests* | Client: fire strategy. |
| *Blocking facts and what they block* | Building IFC. |
| *Facts that unlock preliminary engineering* | Equipment footprints. |
| *Facts that unlock detailed engineering* | Vendor dimensions and heat loads. |
| *Facts that unlock IFC issuance* | Building layout verified (G-SUBST) with vendor dimensions and heat loads. |

### S24 · SCADA, Communications and Monitoring (P5 to P6)

| Field | Content |
|---|---|
| **Objective** | Monitoring and control: inverter communications, meters, weather station, plant controller (export limit), network, cyber security, utility telemetry. |
| **Entry criteria** | Equipment; utility requirements; client monitoring needs. |
| **Input facts** | `signal.list`, `network.architecture`, `utility.metering_requirements`, `auxiliary_power.requirement`; new: `pv.monitoring_requirement`. |
| **Missing facts** | Protocol requirements; client IT constraints. |
| **Required studies** | `network_architecture`. |
| **Required calculations** | Auxiliary power. |
| **Required decisions** | Protocols; plant controller; data ownership. |
| **Required deliverables** | Signal list; network diagram; specification. |
| **Required registers** | Fact (`signal.list`, an interface); document. |
| **Decision gates** | **G-SCADA** signal list agreed with every producer. |
| **Exit criteria** | One signal list, one owner. |
| *Facts Discovery creates* | `signal.list` as `derived` from all producers. |
| *Facts Discovery requests* | Client IT: protocols and constraints. |
| *Blocking facts and what they block* | Specification of the controller. |
| *Facts that unlock preliminary engineering* | Typical signals. |
| *Facts that unlock detailed engineering* | Agreed list. |
| *Facts that unlock IFC issuance* | Signal list agreed by every producer (G-SCADA), one owner. |

### S25 · HSE, Fire and Constructability Review (P4 to P8)

| Field | Content |
|---|---|
| **Objective** | Design for safe construction, operation and maintenance: work at height, fall protection and rescue, DC fire risk and firefighter access, rapid shutdown, live-plant constraints, permits. |
| **Entry criteria** | Concept layout; the construction approach. |
| **Input facts** | Hazard facts, `site.access_and_shutdown_windows`, `structure.height`, fire strategy facts, crane access, existing live services. |
| **Missing facts** | Client HSE standards; constraints of the plant in service. |
| **Required studies** | `hazard_identification`; a constructability study (new). |
| **Required calculations** | Anchor and lifeline loads (with structures). |
| **Required decisions** | Fall protection and access method; crane plan; permits. |
| **Required deliverables** | HSE plan; method statements (later); risk register. |
| **Required registers** | Risk; decision log; document. |
| **Decision gates** | **G-HSE** design HSE review passed. |
| **Exit criteria** | Significant hazards with controls; permit list. |
| *Facts Discovery creates* | Risk rows from unknown, assumed or conflicting facts. |
| *Facts Discovery requests* | Client: HSE standards and plant constraints. |
| *Blocking facts and what they block* | Construction start. |
| *Facts that unlock preliminary engineering* | Hazard list. |
| *Facts that unlock detailed engineering* | Approved plan. |
| *Facts that unlock IFC issuance* | HSE design review passed (G-HSE); permits identified. |

### S26 · Interconnection Application and Permits (P3 to P6)

| Field | Content |
|---|---|
| **Objective** | Obtain the approvals: utility application, electrical and building permits, environmental and municipal approvals; keep the approval status current. |
| **Entry criteria** | A basic design adequate for the application; the connection conditions. |
| **Input facts** | `utility.rules`, `utility.approval_status`, `project.regulator_or_authority`, design data. |
| **Missing facts** | Forms, fees and timings. |
| **Required studies** | `interconnection_study` (the utility's). |
| **Required calculations** | Technical memory; protection settings. |
| **Required decisions** | Submission timing; scope of the application; capacity requested. |
| **Required deliverables** | Application package (new); single-line diagram as submitted; protection settings document. |
| **Required registers** | Transmittal (to the utility); received files; information request; decision log (approval status); risk (schedule). |
| **Decision gates** | **export_allowed** (G3); **G-PERMIT** permits obtained. |
| **Exit criteria** | Written approvals or documented conditions. |
| *Facts Discovery creates* | Approval status facts with the utility as external source and an internal custodian. |
| *Facts Discovery requests* | Utility and authorities: requirements, forms, timings. |
| *Blocking facts and what they block* | Energisation. |
| *Facts that unlock preliminary engineering* | Pre-application. |
| *Facts that unlock detailed engineering* | Approvals in hand. |
| *Facts that unlock IFC issuance* | Approvals and permits obtained or their conditions recorded (G-PERMIT); the export decision made. |

### S27 · Bill of Quantities (P1 to P7)

| Field | Content |
|---|---|
| **Objective** | Quantities taken from the design (single source), by package, from budget to tender level. |
| **Entry criteria** | Basic layout and schedules. |
| **Input facts** | Design data: module count, strings, cable lengths, structure mass, civil quantities. |
| **Missing facts** | Wastage rules; unit definitions. |
| **Required studies** | None. |
| **Required calculations** | Quantity take-off, derived only from design objects. |
| **Required decisions** | Package breakdown; wastage; contingencies (owner). |
| **Required deliverables** | BoQ; cable list; equipment list; RFQ package. |
| **Required registers** | Document; fact (`derived`); change (impact on the BoQ). |
| **Decision gates** | **G-BOQ** BoQ reviewed. |
| **Exit criteria** | Every quantity traces to a design object; revision A budget, revision B tender. |
| *Facts Discovery creates* | Quantities as `derived`. |
| *Facts Discovery requests* | Owner: wastage and contingency policy. |
| *Blocking facts and what they block* | RFQ. |
| *Facts that unlock preliminary engineering* | Budget level. |
| *Facts that unlock detailed engineering* | Tender level. |
| *Facts that unlock IFC issuance* | Every BoQ quantity traces to a design object at the issued revision (G-BOQ). |

### S28 · Technical Specifications (P6)

| Field | Content |
|---|---|
| **Objective** | Specifications of equipment and installation for the tender, in the project's own nomenclature, with testing and acceptance requirements. |
| **Entry criteria** | Equipment basis, design, standards list (norm records `pending review`). |
| **Input facts** | Design basis, standards list, client and utility specifications. |
| **Missing facts** | Client general conditions; QA and QC requirements. |
| **Required studies** | None. |
| **Required calculations** | None. |
| **Required decisions** | Acceptance criteria; testing requirements; guarantees. |
| **Required deliverables** | Technical specifications; datasheet templates; inspection and test plan. |
| **Required registers** | Document; decision log. |
| **Decision gates** | **G-SPEC** specifications reviewed. |
| **Exit criteria** | Specifications consistent with the calculations. |
| *Facts Discovery creates* | Nothing new; consumes the design facts. |
| *Facts Discovery requests* | Client: general conditions and QA requirements. |
| *Blocking facts and what they block* | Tender. |
| *Facts that unlock preliminary engineering* | Outline. |
| *Facts that unlock detailed engineering* | Issued. |
| *Facts that unlock IFC issuance* | Specifications reviewed (G-SPEC) and consistent with the calculations. |

### S29 · Design Review and Issued For Construction (P6)

| Field | Content |
|---|---|
| **Objective** | Independent review, closure of findings and issue of the construction package. |
| **Entry criteria** | Every design stage has passed its gate; findings closed or accepted. |
| **Input facts** | All deliverables, the review checklist, findings, the open assumptions. |
| **Missing facts** | Assumptions that must close before issue. |
| **Required studies** | None. |
| **Required calculations** | Independent verification (`calc_check`). |
| **Required decisions** | Release for construction; acceptance of residual assumptions. |
| **Required deliverables** | Issued-for-construction set; final design basis; transmittal. |
| **Required registers** | All; transmittal register; document register (status `Current`, revision numbers). |
| **Decision gates** | **G-IFC** signed by the engineer of record (no approval on an unreviewed norm value). |
| **Exit criteria** | Package signed; no norm value `pending review` in a deliverable for construction. |
| *Facts Discovery creates* | Readiness `Final` per discipline. |
| *Facts Discovery requests* | The closure of every open assumption. |
| *Blocking facts and what they block* | Issue, if any needed fact is below its minimum status for final engineering. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | All intake sets complete at final tier. |
| *Facts that unlock IFC issuance* | Every gate above passed; findings closed; open assumptions closed or accepted; no norm value `pending review` in a deliverable for construction; the engineer of record signs (G-IFC). |

### S30 · Procurement Support (P7)

| Field | Content |
|---|---|
| **Objective** | Tender, evaluate, award; review vendor documents. |
| **Entry criteria** | G-IFC or a tender-ready package. |
| **Input facts** | BoQ, specifications, offers (received), lead times. |
| **Missing facts** | Vendor responses. |
| **Required studies** | Technical bid evaluation (new). |
| **Required calculations** | None. |
| **Required decisions** | Award; alternates; deviations. |
| **Required deliverables** | RFQ package; quotation comparison; vendor document review reports. |
| **Required registers** | Received files; document; change (vendor deviations); decision log; risk (lead time). |
| **Decision gates** | **G-PO** orders placed and vendor drawings approved. |
| **Exit criteria** | Orders placed; vendor documents approved or commented. |
| *Facts Discovery creates* | Vendor data as new fact versions. |
| *Facts Discovery requests* | Vendors: offers and documents. |
| *Blocking facts and what they block* | Construction of the items ordered. |
| *Facts that unlock preliminary engineering* | Budget offers. |
| *Facts that unlock detailed engineering* | Firm offers. |
| *Facts that unlock IFC issuance* | Follows the issue; vendor data received later may open revisions through the change register. |

### S31 · Construction Support (P8)

| Field | Content |
|---|---|
| **Objective** | Answer requests for information, inspect, control changes, collect as-built data, assure quality. |
| **Entry criteria** | Construction has started. |
| **Input facts** | Field reports, RFIs, non-conformities, change requests, site conditions. |
| **Missing facts** | The conditions actually found. |
| **Required studies** | None. |
| **Required calculations** | Change impact calculations. |
| **Required decisions** | Acceptance of deviations; changes. |
| **Required deliverables** | Field reports; RFI log; inspection reports; revised drawings; redlines. |
| **Required registers** | Change; received files; risk; decision log. |
| **Decision gates** | **G-MC** mechanical completion. |
| **Exit criteria** | Mechanical completion certificate; redlines complete. |
| *Facts Discovery creates* | Facts found on site as new versions; impact propagation through the change register. |
| *Facts Discovery requests* | Site: reports and measurements. |
| *Blocking facts and what they block* | Commissioning if redlines are incomplete. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Follows the issue; site conditions found later open revisions through the change register. |

### S31A · Testing (P8 to P9)

| Field | Content |
|---|---|
| **Objective** | Verify quality before energisation: factory acceptance of the equipment, receipt inspection, construction quality checks and pre-commissioning tests (insulation, continuity, polarity, earthing, curve tracing, thermography, protection secondary injection, communications), with calibrated instruments and signed records. |
| **Entry criteria** | Items delivered or installed; the inspection and test plan approved; instruments calibrated; witnesses notified. |
| **Input facts** | Inspection and test plan, specification acceptance criteria, setting sheets, instrument calibration records, `earthing.target_resistance`, the as-installed condition. |
| **Missing facts** | Calibration certificates; witness availability; the acceptance criteria of any item not specified. |
| **Required studies** | None. |
| **Required calculations** | Evaluation of test results against the criteria; verification of protection settings. |
| **Required decisions** | Acceptance of each result; retest; classification of non-conformities. |
| **Required deliverables** | Factory and site acceptance protocols; test reports; earthing measurement protocol; non-conformity and punch list. |
| **Required registers** | Received files (site records); document; risk; decision log. |
| **Decision gates** | **G-TEST** test results accepted and the plant ready for commissioning. |
| **Exit criteria** | Every test passed or its non-conformity recorded and dispositioned; records signed with instrument and calibration data. |
| *Facts Discovery creates* | Test results as `measured` facts with method and instrument. |
| *Facts Discovery requests* | Calibration certificates; witnesses; the acceptance criteria that are missing. |
| *Blocking facts and what they block* | Commissioning and energisation. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Follows the issue. |

### S32 · Commissioning (P9)

| Field | Content |
|---|---|
| **Objective** | Energise and bring the plant into operation: protection and grid-code functional checks (anti-islanding, ramp and export limit), utility witness, trial run and stabilisation; hand the plant to operation. |
| **Entry criteria** | G-TEST passed; settings accepted; permission to energise. |
| **Input facts** | The construction package, commissioning procedure, setting sheets, the test records of S31A. |
| **Missing facts** | Witness arrangements; utility availability. |
| **Required studies** | None. |
| **Required calculations** | Verification of test results and of protection settings. |
| **Required decisions** | Energisation go; classification of the punch list. |
| **Required deliverables** | Commissioning procedure; checklists; energisation certificate; trial-run report; grid-code test records. |
| **Required registers** | Document; received files (site records); risk; decision log. |
| **Decision gates** | **G-ENERG** energisation authorisation. |
| **Exit criteria** | Tests passed; priority punch items closed; plant energised. |
| *Facts Discovery creates* | Site records as `measured` facts. |
| *Facts Discovery requests* | Utility: witness and availability; client: operators. |
| *Blocking facts and what they block* | Energisation until protections and approvals are in place. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Follows the issue. |

### S33 · Performance Verification (P9)

| Field | Content |
|---|---|
| **Objective** | Verify performance (performance ratio, capacity, availability) against the requirement by a defined method and period. |
| **Entry criteria** | The plant is energised and monitored; weather data available. |
| **Input facts** | `pv.performance_ratio_target`, the test method (decided), weather and monitoring data. |
| **Missing facts** | Method; acceptance criteria; corrections. |
| **Required studies** | Performance test analysis (new). |
| **Required calculations** | Weather-corrected performance ratio. |
| **Required decisions** | Method, period and tolerance (agreed at S00 or S08, applied here). |
| **Required deliverables** | Performance test report. |
| **Required registers** | Fact (`measured`); decision log; risk. |
| **Decision gates** | **G-PERF** performance accepted. |
| **Exit criteria** | Performance within the criteria or a corrective action plan. |
| *Facts Discovery creates* | Performance facts as `measured`. |
| *Facts Discovery requests* | Client: acceptance method if absent. |
| *Blocking facts and what they block* | Final acceptance. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Follows the issue. |

### S34 · Handover (P10)

| Field | Content |
|---|---|
| **Objective** | Deliver the dossier, training, spare parts and warranties; transfer to the operator. |
| **Entry criteria** | G-PERF or provisional acceptance. |
| **Input facts** | Certificates, manuals, warranties, as-built information. |
| **Missing facts** | Vendor manuals; training attendance. |
| **Required studies** | None. |
| **Required calculations** | None. |
| **Required decisions** | Acceptance of the handover. |
| **Required deliverables** | O&M manual; equipment register; final dossier; training records; spares list. |
| **Required registers** | Document (all); received files (vendor manuals); transmittal register. |
| **Decision gates** | **G-HAND** handover certificate. |
| **Exit criteria** | Certificate signed; the operator accepts. |
| *Facts Discovery creates* | Equipment serial numbers and warranties as `given` facts. |
| *Facts Discovery requests* | Vendors: manuals and certificates. |
| *Blocking facts and what they block* | Closure. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Follows the issue. |

### S35 · As Built (P8 to P10)

| Field | Content |
|---|---|
| **Objective** | Final as-built drawings, models and calculations that reflect the installed plant; lessons learned. |
| **Entry criteria** | Redlines complete; commissioning data available. |
| **Input facts** | Redlines, site measurements, final settings. |
| **Missing facts** | Unrecorded deviations. |
| **Required studies** | None. |
| **Required calculations** | Updated calculations where as-built values differ. |
| **Required decisions** | Acceptance of the as-built. |
| **Required deliverables** | As-built set (layout, single-line diagram, earthing); updated calculations; model; estimated production report. |
| **Required registers** | Document (status as-built); change (closed); lessons. |
| **Decision gates** | **G-ASB** as-built accepted. |
| **Exit criteria** | As-built issued; registers closed; the project archived with its traceability. |
| *Facts Discovery creates* | As-built facts as new versions; closure of every change. |
| *Facts Discovery requests* | Site: the last redlines. |
| *Blocking facts and what they block* | Closure. |
| *Facts that unlock preliminary engineering* | Not applicable. |
| *Facts that unlock detailed engineering* | Not applicable. |
| *Facts that unlock IFC issuance* | Follows the issue. |

## 6. Decision gates

The table lists the gates of the workflow and, in the last rows, the gates of the rule base that were found missing from it by the consistency check (finding L-001). The rule-base names (lower case with underscores) are the ids used by the rules; PVW-20 unifies the two lists in one catalogue.

| Gate | After | Question | Decided by | Unlocks |
|---|---|---|---|---|
| G-REQ | S00 | Is the requirements baseline accepted? | client | Discovery |
| G-DISC | S01 | Is the Discovery Report reviewed and issued? | engineer of record | every discipline's preparation |
| G-SITE | S03 | Is the site information accepted? | engineer of record | utility enquiries, wind, environment |
| G-TOPO | S03A | Is the topographic survey accepted? | engineer of record | shading, layout, civil, routing |
| G-UTIL | S04 | Are the connection conditions received, or an assumption accepted? | owner | AC and MV design, protection |
| structure_assessable | S05 | Can the host structure be assessed for extra load? | engineer of record | capacity assessment |
| structure_capacity | S05 | Does the host have spare capacity for the load and the wind? | structural engineer, engineer of record | layout on the host; structural design |
| G-GEO | S06 | Is the geotechnical report accepted? | engineer of record | foundations, earthing, cable rating |
| G-ENV | S07 | Is the environmental basis confirmed? | engineer of record | final structural design, lightning |
| G-YIELD | S08 | Is the yield basis accepted? | client | economics, guarantee |
| G-CONCEPT | S09A | Is the concept approved? | client | basic design |
| G-EQUIP | S10 | Is the equipment basis approved? | client | string design, final layout |
| G-BASIC | S11 to S14 | Is the basic design frozen? | engineer of record | detailed design, BoQ |
| G-MV | S15 | Does the utility accept the MV scheme? | utility | MV detail |
| G-PROT | S16 | Is the protection philosophy approved? | client, utility | coordination studies |
| G-SETTINGS | S17 | Are the settings accepted? | utility, client | commissioning |
| rack_reuse | S18 | May an existing structure carry the new route? | structure owner | route design |
| G-EARTH | S19 | Is the earthing scheme decided and every contradiction resolved? | engineer of record | earthing detail |
| G-LPS | S20 | Is the lightning concept accepted? | engineer of record | bonding details |
| G-STRUCT | S21 | Is the structural design checked independently? | independent checker | civil, IFC |
| G-CIVIL | S22 | Is the civil design reviewed? | engineer of record | civil IFC |
| G-SUBST | S23 | Is the building layout verified? | engineer of record | building IFC |
| G-SCADA | S24 | Is the signal list agreed by every producer? | SCADA owner | controller specification |
| G-HSE | S25 | Does the design pass the HSE review? | HSE lead | construction start |
| export_allowed | S26 | May the plant export? | utility, owner | sizing, economics |
| G-PERMIT | S26 | Are the permits obtained? | authorities | energisation |
| G-BOQ | S27 | Is the BoQ reviewed? | engineer of record | RFQ |
| G-SPEC | S28 | Are the specifications reviewed? | engineer of record | tender |
| G-IFC | S29 | Is the package released for construction? | engineer of record | procurement, construction |
| G-PO | S30 | Are the orders placed and the vendor drawings approved? | owner, client | construction of the items |
| G-MC | S31 | Is mechanical completion reached? | client | testing |
| G-TEST | S31A | Are the test results accepted and the plant ready for commissioning? | client, utility witness | commissioning, energisation |
| G-ENERG | S32 | May the plant be energised? | utility, client | performance verification |
| G-PERF | S33 | Is the performance accepted? | client | handover |
| G-HAND | S34 | Is the handover accepted? | client, operator | as-built closure |
| G-ASB | S35 | Is the as-built accepted? | client | project closure |
| source_data_confirmed | S02 | Is the data of the existing source (rating, fault level, neutral scheme) confirmed? | owner of the source | every design that connects to it |
| land_permit | S03 | Are the permit and the land use confirmed? | authorities, land owner | site works, civil design |
| fire_standard_confirmed | S01 | Has a person confirmed the applicable standard (when a fire system is in scope)? | engineer of record | the fire detection design |

Gates that already exist in the rule base (`config/discovery/rules.json`): `structure_assessable`, `structure_capacity`, `export_allowed`, `source_data_confirmed`, `rack_reuse`, `land_permit`, `fire_standard_confirmed`. The others are proposed. A gate outcome is a record in the decision log with the fact versions it relied on (ADR-0047, ADR-0049).

## 7. Proposed additions to the fact catalogue, studies and deliverables

45 keys (the catalogue has 106). They are proposals; the owner approves them and then they are added to the catalogue (DSC-02) with a bilingual question each.

| Key | Kind | Owner | Supplier | Stage | Note |
|---|---|---|---|---|---|
| `pv.subsystem_in_scope` | choice | pv | client | S00 | yes, no, by others, already installed, unknown |
| `project.engagement_role` | choice | general | client | S00 | owner's engineer, contractor's engineer, independent reviewer |
| `project.contract_form` | choice | general | client | S00 | design only, design and build, EPC |
| `project.review_rules` | text | general | client | S00 | response times, no tacit approval, acceptance rules of the client |
| `pv.performance_ratio_target` | scalar | pv | client | S00, S08 | with the method of verification |
| `site.coordinate_system` | text | survey | surveyor | S03A | datum and projection |
| `site.control_points` | dataset | survey | surveyor | S03A | benchmarks |
| `pv.concept_option` | choice | pv | discipline | S09A | decided |
| `pv.indicative_cost` | scalar | pv | discipline | S09A | derived by an engine run |
| `pv.design_life` | scalar | pv | client | S00 | years |
| `pv.degradation_rate` | scalar | pv | client | S00, S08 | per year |
| `pv.mounting_type` | choice | pv | rule | S02 | roof low-rise, roof high-rise, ground, elevated, carport or canopy |
| `pv.connection_type` | choice | pv | rule | S02 | behind a load board, grid-connected, off-grid |
| `site.horizon_profile` | dataset | survey | surveyor | S03A | horizon elevation by azimuth |
| `site.soiling_conditions` | text | pv | client | S03 | dust, salinity, birds, agriculture |
| `site.corrosivity_category` | choice | civil | surveyor | S03, S07 | atmosphere and soil |
| `site.seismic_basis` | text | structures | research | S07 | Research-Derived until approved |
| `utility.grid_code` | reference | interconnection | utility | S04 | custodian: mv |
| `utility.protection_requirements` | text | interconnection | utility | S04, S16 | custodian: mv |
| `utility.anti_islanding_requirements` | text | interconnection | utility | S04, S16 | custodian: mv |
| `utility.reactive_power_requirements` | text | interconnection | utility | S04 | custodian: mv |
| `utility.operator_kind` | choice | interconnection | client | S04 | external distributor, plant network operator, both |
| `roof.type` | choice | structures | structural_engineer | S05 | slab, deck, canopy, membrane |
| `roof.load_capacity` | scalar | structures | structural_engineer | S05 | allowable extra load |
| `roof.waterproofing` | text | architecture | client | S05 | penetration rules |
| `roof.access` | text | hse | client | S05, S25 | stairs, hatch, lift |
| `pv.module_data` | dataset | pv | vendor | S08, S10 | from the datasheet, in the project's own part nomenclature |
| `pv.inverter_data` | dataset | pv | vendor | S08, S10 | from the datasheet |
| `pv.tilt` | scalar | pv | discipline | S11 | design value |
| `pv.azimuth` | scalar | pv | discipline | S11 | design value |
| `pv.weather_dataset` | dataset | pv | research | S08A | the file used by the yield, stored with its source record |
| `pv.weather_dataset_source` | choice | pv | research | S08A | provider and database (default PVGIS) |
| `pv.weather_dataset_version` | text | pv | research | S08A | service version and years used |
| `pv.weather_dataset_coordinates` | text | pv | research | S08A | latitude and longitude of the request |
| `pv.weather_dataset_date` | scalar | pv | research | S08A | date of the request |
| `pv.availability_assumption` | scalar | pv | discipline | S08 | assumption with a record |
| `pv.mounting_system` | choice | structures | vendor | S10 | ballasted, anchored, driven, other |
| `pv.equipment_warranty_basis` | text | pv | vendor | S10 |  |
| `pv.setback_rules` | text | pv | authority | S11 | firefighter and maintenance access |
| `pv.dc_ac_ratio` | scalar | pv | discipline | S11, S12 | decided |
| `pv.string_configuration` | dataset | pv | discipline | S12 | derived |
| `pv.dc_protection_basis` | text | pv | discipline | S13 | fuse and isolator strategy |
| `pv.max_injection_current` | scalar | pv | discipline | S14 | interface with the receiving board |
| `pv.pcc_definition` | text | pv | discipline | S14 | point of common coupling |
| `pv.monitoring_requirement` | text | communications_scada | client | S24 |  |

New studies, calculations and deliverables: `pv_equipment_selection`, `pv_concept_comparison`, `mv_design_study`, a constructability study, a technical bid evaluation, a performance test analysis; new calculations `pv_dc_cable_sizing` and `pv_dc_protection` (the engine functions already exist in `epc_pv`); new deliverables: requirements specification, scope boundary statement, protection philosophy, utility enquiry letter, interconnection application package, equipment selection report, datasheet register, performance test report, punch list.

## 8. What the reference project exposed (generic findings)
Project 01 was used as the validation case. The material delivered is the tender of a load feeder with a charger; the photovoltaic part appears only by reference. Running the procedure against it exposed these weaknesses of the procedure, of Discovery and of the model. Each is stated so that it can become a rule, a fact or a gate.
| # | Finding | Evidence in the reference | Consequence |
|---|---|---|---|
| F1 | **The engagement role is a fact that changes the whole journey.** | A contractor's engineer on a tender receives the specification as an input and answers it; an owner's engineer writes it. Procurement, specification and review steps change meaning. | `project.engagement_role` from S00; stage cards state which steps invert. |
| F2 | **Compound projects exist.** | Two assets (for example a load feeder and a PV system) can share a board and a route. A single classification label hides one of them. | Classification per sub-project; the shared board is an interface; Discovery's `classify_as` can fire several times. |
| F3 | **A mention is not a scope, but specific evidence is.** | A keyword in a document does not activate a discipline; an interface clause, a test, an as-built item and a named drawing do. The earlier exercise treated all such text as another project's requirements and was wrong. | Rules must weigh evidence by clause kind: scope, interface, test, as-built, annex. Photovoltaic became `conditional` with a blocking question. |
| F4 | **Scope boundary items are first-class.** | Items 'supplied by others' still need interface facts (rating, position, dimensions, owner). | `pv.subsystem_in_scope` and the interface facts of the host and of the shared board. |
| F5 | **Excluded but guaranteed.** | A host structure can be excluded from the scope while a compatibility obligation remains. | The host is an interface fact with an owner even when its design is by others; the capacity gate applies. |
| F6 | **Readiness has four levels, not two.** | Work can prepare; proceed preliminarily on given, approximate or assumed facts with recorded assumptions; proceed to detailed engineering on facts at their minimum status; and be issued for construction (IFC) only when every gate has passed and nothing critical is open. | Intake sets carry `prepare`, `preliminary`, `detailed` and `ifc` (today `prepare` and `calculate`); a decision for the owner. |
| F7 | **A guarantee without a verification method.** | A performance target can exist with no method, period or correction. | A decision at S00 or S08 and a fact `pv.performance_ratio_target` that carries its method. |
| F8 | **Contractual rules are planning facts.** | Review times, absence of tacit approval, acceptance and rejection rules, payment milestones tied to handover. | `project.review_rules` as a fact; the gates G-IFC, G-MC and G-HAND carry them. |
| F9 | **The documents that carry the facts may not be delivered.** | Drawings, memoranda and sheets named in a file tree but absent are the main source of the PV facts. | Discovery lists named but undelivered documents as blocking requests. |
| F10 | **The central PV facts are absent.** | Power, equipment, geometry, orientation and weather basis were not in the material; the PV part cannot enter preliminary engineering. | Readiness `Blocked` for PV, with a precise list; nothing is inferred (for example from a cable section). |
| F11 | **The 'utility' may be the plant itself.** | An internal network operator and an external distributor can both apply. | `utility.operator_kind`; the interconnection discipline is conditional, not excluded, when a PV system connects. |
| F12 | **Tests, as-built lists and annexes reveal the scope.** | The as-built and test lists were the clearest statement of the PV scope. | Discovery reads the whole document, including annexes and acceptance lists. |
| F13 | **The concept may be given by the client.** | A roof layout drawing and a roof-with-panels drawing exist on the client side: the concept is not developed by the engineer but verified and adopted. | S09A has two paths: develop the concept, or verify and adopt a given one (a `decided` fact whose source is the client). |
| F14 | **A clause may promise a list that does not follow.** | The detail-engineering clause announces a list of minimum documents and the document contains none (the raw file was checked). | Discovery detects clauses that announce a list or an annex that is absent and raises `missing_listed_content` as a blocking request. |

**Correction of the earlier Discovery exercise.** The first validation (scenario SC-01) classified photovoltaic as not applicable and interconnection as excluded because a charger specification carried photovoltaic requirements. Reading the whole specification showed interface clauses (an inverter AC feeder to the board, injection current, anti-islanding test, an as-built of the solar system), so the correct result is photovoltaic `conditional` with a blocking question and interconnection `conditional`. The principle "facts drive Discovery, not keywords" stands; what changed is which facts count as evidence. The scenario, the rule R-EXC-003 and the lesson LL-0007 are corrected accordingly.

## 9. How Discovery and the engineering process interact
| Moment | What Discovery does | What engineering does |
|---|---|---|
| Before a step | Computes the readiness of the discipline from its intake set at the tier the step needs | Starts only at Ready, or prepares at Partially Ready |
| During a step | Records new facts as proposals; opens assumptions; raises contradictions | Produces studies and calculations; results return as `derived` or `measured` facts through review |
| At a gate | Lists the facts the gate relied on, with versions | A person decides; the outcome is a `decided` fact |
| When a fact changes | Re-runs, lists the studies and documents that used the old version | Engineering opens revision B for the affected items (change register) |
Patterns that repeat across the stages:
1. **Blocking facts** are the ones with no engineering value without them: location, geometry, host capacity verdict, connection voltage and fault level, soil data for foundations, equipment data for strings.
2. **Preliminary engineering** is allowed with `given` approximate or `assumed` facts and a recorded assumption; it never produces an issue for construction.
3. **Final engineering** needs `measured` or reviewed `given` facts, a confirmed environmental basis and approved norm values.
4. **External sources** (utility, vendors, authorities) never own a fact: an internal custodian is named.
5. **Interfaces** (host structure, shared board, soil, signals) are acknowledged by their consumers per version (ADR-0049).

## 10. The complete journey, tomorrow
If a new photovoltaic project enters the platform tomorrow, this is the journey from client request to as-built documentation.
1. **Request (S00).** The request is received; facts, scope boundary and the engagement role are captured; the requirements baseline is accepted (G-REQ). Received files are registered; unreadable files are named with the format to send instead.
2. **Discovery (S01, S02).** Discovery produces the report, the request list, the study plan and the deliverables plan; classification is stated as a consequence of the facts; the readiness of each discipline is stated (G-DISC).
3. **Collection in parallel (S03 to S07).** Site information, topographic survey (S03A), utility conditions, host structure assessment, geotechnical investigation and the environmental basis proceed in parallel; the gates G-SITE, G-TOPO, G-UTIL, `structure_assessable`, `structure_capacity`, G-GEO and G-ENV open the next work. The utility conditions, the approvals and the structure inspection are usually the longest.
4. **Yield, shading, concept, equipment, layout (S08 to S11).** Yield and shading feed the concept (S09A); the concept is approved (G-CONCEPT), the equipment basis fixed (G-EQUIP) and the layout developed to the basic layout.
5. **Electrical design (S12 to S17).** Strings, DC, AC and, when required, MV; the protection philosophy is approved (G-PROT) before the coordination studies; the settings are accepted (G-SETTINGS).
6. **Supporting disciplines (S18 to S25).** Routing, earthing, lightning, structure, civil, building, SCADA and HSE run against the basic layout; their interfaces are frozen at hold points; G-BASIC freezes the basic design.
7. **Approvals and tender documents (S26 to S28).** Interconnection application and permits, BoQ and specifications run in parallel with the detailed design.
8. **Review and issue (S29).** Independent review, closure of findings and assumptions, issue for construction (G-IFC).
9. **Procurement and construction (S30, S31).** Orders (G-PO); site support, changes and redlines, up to mechanical completion (G-MC).
10. **Testing, commissioning and performance (S31A, S32, S33).** Factory and site tests (G-TEST), commissioning and energisation (G-ENERG), performance verification (G-PERF).
11. **Handover and as-built (S34, S35).** Dossier, training, warranties (G-HAND) and the as-built set (G-ASB). Registers are closed and the project is archived with its traceability.
Critical path: S00, S01, the longest of S04 (utility), S05 (host assessment) and S03 (survey), then S09A, S11, S14, S16, S17, S29, S30, S31, S31A, S32. Items with long external lead times to start early: utility conditions and approvals, structural inspection, soil investigation, equipment procurement.

## 11. From this workflow to the platform manifest
| Element of this workflow | Becomes | Where |
|---|---|---|
| Stage and gate | A study plan line and a decision gate | `studies.json`, `rules.json` (`require_study`, `open_gate`) |
| Input facts, missing facts | Intake set of the discipline at three tiers | `intake_sets.schema.json` (DSC-10, DSC-11) |
| New keys | Fact catalogue entries | `fact_catalogue.json` (DSC-02) |
| Required deliverables | Deliverables catalogue entries | `deliverables.json` (DSC-05) |
| Discovery lines | Rule base entries | `rules.json` (DSC-03) |
| Findings F1 to F14 | Rules, facts and gates, or ADR amendments | DSC-03, DSC-06, ADR-0045, ADR-0046 |
Nothing here is loaded into those files yet; doing so is the next step once the owner reviews this workflow.

## 12. Open points for the owner
1. Approve the 41 proposed keys and the new studies and deliverables.
2. Decide the four readiness levels (prepare, preliminary, detailed, IFC) and the change to the intake-set schema.
3. Decide the probability level policy for yield (P50 or P90) and the performance verification method; both are [OD].
4. Confirm the engagement roles to support first (owner's engineer, contractor's engineer).
5. Confirm that a compound project is modelled as sub-projects with a shared interface.
6. The thresholds already pending (`thr.structural_check_trigger`, `thr.lightning_assessment_trigger`, `thr.geotechnical_core`, `thr.mv_activation_voltage`, `thr.condition_survey_scope`, `thr.pv_power_for_utility_study`).
