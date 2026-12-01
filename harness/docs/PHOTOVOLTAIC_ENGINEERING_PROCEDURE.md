# Photovoltaic Engineering Procedure

> **See also (2026-11-30):** `PV_ENGINEERING_WORKFLOW.md` states the same process as 40 stage cards with facts, gates and the interaction with Discovery, and is the source of the future PV discipline manifest. This document stays the reference for the project types and the technical annex.

**Status:** DRAFT for the owner's review and approval (2026-11-30). Nothing in this document has been approved. After the review the owner decides whether the Harness needs adjustments before photovoltaic development continues.

**What this is:** a description of how an engineering company really develops and delivers a photovoltaic (PV) project, from the first conversation with the client to the handover of the plant. It is written from the engineering side. The Harness appears only in section 10 (gap analysis), where it is compared with this procedure; the Harness has to adapt to the procedure, not the procedure to the Harness.

**What this is not:** a design standard. It does not state code values. Where a value comes from a code (wind speed, coefficients, partial factors, protection levels), the procedure says which code value is needed and who supplies it.

## 0. How to read this document

Every statement carries one of these labels when it matters:

| Label | Meaning |
|---|---|
| **[EP]** | Established engineering practice, written from general engineering knowledge. It is the author's description and the owner reviews it; no code text was read for it. |
| **[RD]** | **Research-Derived, Pending Verification.** It comes from the research passes of 2026-11-30 (`docs/governance/RESEARCH_PV_WIND_STRUCTURE.md`, `RESEARCH_PV_*.md`). The basis is explained next to it. Not authoritative. |
| **[OD]** | An owner decision, a standard or data that a person must supply. The procedure cannot continue past it without one. |

Standards named here are **leads to verify**, not requirements that were checked. The Argentine context is assumed (AEA 90364 series, IRAM, CIRSOC, CAMMESA and the distributed-generation regime), with IEC and EN standards as references; the owner confirms which apply to each project.

Abbreviations: DC/AC direct/alternating current; MPPT maximum power point tracker; BMU building maintenance unit; LPS lightning protection system; SPD surge protective device; POI point of interconnection; EoR engineer of record; HSE health, safety and environment; FAT/SAT factory/site acceptance tests; RFI request for information; O&M operation and maintenance.

## 1. Principles

1. **One engineer of record signs.** Every calculation, drawing and report is a draft until the EoR reviews and signs it. Nothing is "approved for construction" while it uses a value that no person has verified.
2. **Phases with gates.** A phase ends when its exit criteria are met and reviewed; the next phase uses the reviewed outputs, not the drafts. Changes after a gate go through a change record that says what changed, why and what must be recalculated.
3. **Inputs are traceable.** Every number has an origin: a client statement, a survey, a data sheet, a code clause, or a calculation. A number with no origin is not used.
4. **Assumptions are written down** with who must confirm them and when. An open assumption is a risk item until it is closed.
5. **Safety is a design input from day one**, not a document at the end: access, work at height, rescue, fire, electrical isolation and lightning decide layouts, not only paperwork.
6. **Interfaces are managed.** A PV project is electrical, structural, civil, geotechnical, architectural and HSE work at once; the interfaces between disciplines are listed and owned (section 8).
7. **Documents are issued in revisions** with a transmittal that lists what was issued, to whom and for what purpose (information, review, tender, construction, as-built).

## 2. Disciplines and roles

| Discipline | Role in a PV project |
|---|---|
| Project management | Scope, schedule, budget, risks, change control, client interface. |
| Electrical (power) | Yield, DC and AC design, protections, grounding, lightning (electrical part), interconnection, SCADA and monitoring, electrical specifications. |
| Structures | Mounting structure and its supports, loads (wind, snow, dead, thermal, seismic), member and connection design, interface with the host structure or the foundations. |
| Civil | Site grading, drainage, roads, trenches, foundations (with geotechnics), fencing, buildings for equipment. |
| Geotechnical | Ground investigation, soil parameters, pile and foundation recommendations, corrosivity, resistivity (shared with electrical). |
| Architecture | Integration with the building, roof zoning, access and plant rooms, aesthetics, glare and visual impact, coordination with building services and fire strategy. |
| Surveying | Topographic and bathymetric surveys, boundary and obstacle survey, as-built survey. |
| HSE | Hazard identification, construction safety plan, work-at-height and rescue plans, fire safety, environmental management, permits. |
| Procurement | Equipment and installation tenders, bid comparison, vendor documents, logistics, expediting. |
| Construction | Constructability review, method statements, site supervision, quality control. |
| Commissioning | Test plans and procedures, tests, punch lists, grid-code and utility acceptance tests, handover to O&M. |
| Utility / permitting liaison | Connection studies, technical conditions, permits, inspections. |
| Client / operator | Requirements, access to site and data, approvals, O&M expectations. |

## 3. Phase model

| Phase | Name | Purpose | Gate (exit criteria) |
|---|---|---|---|
| P0 | Conception | Understand the opportunity and the client's goals; decide whether to proceed. | Client brief accepted; go/no-go. |
| P1 | Requirements and pre-feasibility | Fix the requirements, the constraints and a first order of magnitude of size, yield and cost. | Requirements baseline signed; pre-feasibility report issued. |
| P2 | Site investigation | Collect the facts about the site, the host structure and the grid. | Survey and investigation reports reviewed; data gaps closed or accepted. |
| P3 | Interconnection and permitting study | Define how the plant connects and what the utility and authorities require. | Technical connection conditions received or assumed in writing. |
| P4 | Concept design | Choose the concept (type, layout, technology, interconnection scheme) and compare alternatives. | Concept report approved by the client; design basis issued. |
| P5 | Basic design | Size the main systems and verify feasibility of structure, wind, lightning and earthing. | Basic design package reviewed; BOQ at budget level; HSE risk review done. |
| P6 | Detailed design | Complete calculations, drawings and specifications for tender and construction. | Issued for construction (IFC) package signed by the EoR. |
| P7 | Procurement support | Tender, evaluate, award and review vendor documents. | Orders placed; vendor drawings approved. |
| P8 | Construction support | Answer RFIs, inspect, control changes, collect as-built data. | Mechanical completion; as-built redlines complete. |
| P9 | Testing and commissioning | Verify that the plant is built as designed and performs; energise; accept. | Commissioning records signed; utility acceptance; performance test. |
| P10 | Handover and operation | Deliver the as-built dossier, training and the O&M plan; start the warranty. | Handover certificate; as-built issued. |

## 4. Activities common to every PV project

For each activity: what it is, the inputs, the work, the calculations, the deliverables and who takes part. Details specific to a project type are in section 5. The technical annex (section 6) develops the wind, structure, foundation, lightning and earthing calculations.

### A1. Client requirements definition (P0, P1)
- **Inputs:** client brief, energy bills or load profiles, tariff and regulatory regime, site location, budget, schedule, appetite for risk, existing documents.
- **Work:** interviews; define the purpose (self-consumption, export, mixed), target size or energy, constraints (area, height, budget, aesthetics, operation hours), required standards, the client's own standards, and the acceptance criteria. Record every statement with its source. Separate **requirements** (must) from **wishes** (should) and **assumptions** (to confirm).
- **Calculations:** first-order energy balance (load against yield), a first size estimate, payback order of magnitude from the client's own prices **[EP]**.
- **Deliverables:** requirements specification with acceptance criteria and open questions; stakeholder list; assumption register; pre-feasibility note.
- **Disciplines:** project management (lead), electrical, architecture or civil as relevant, client.
- **Check:** the client confirms the requirements baseline in writing.

### A2. Site survey (P2)
- **Inputs:** site address and access, drawings of the host building or land, previous reports.
- **Work:** visit the site with a checklist: orientation, available area, obstacles and shading sources (trees, buildings, chimneys, equipment, neighbouring structures), access routes, existing electrical installation, existing lightning protection, structure condition, roof condition and type or ground condition, existing services (buried and overhead), water and drainage, security, local climate evidence (wind exposure, snow, flooding, corrosion), nearby airports (glare, obstruction rules) and neighbours.
- **Deliverables:** site survey report with photographs and measurements; list of constraints; list of data still missing.
- **Disciplines:** electrical, structures, civil, architecture, HSE, surveying.
- **Check:** every item of the checklist answered or marked not applicable with a reason.

### A3. Topographic survey (P2)
- **Inputs:** survey scope from the design team, coordinates system of the project, existing cadastral data.
- **Work:** topographic survey with contours and spot heights; boundaries and easements; obstacles and their heights; existing structures and services; for roofs, a dimensional survey (planes, slopes, parapets, penetrations, equipment, access points) and, for tall buildings, the heights above ground. Deliver as a coordinate-referenced drawing (DXF or equivalent) and a point cloud when used.
- **Calculations:** surface of usable area, slopes and aspect by zone, terrain shading profile (horizon line) **[EP]**.
- **Deliverables:** topographic plan, roof dimensional plan, obstacle list with heights, horizon profile.
- **Disciplines:** surveying (lead), civil, architecture.
- **Check:** survey tolerance stated; control points documented.

### A4. Utility and interconnection study (P3)
- **Inputs:** utility's technical connection rules, single-line diagram of the supply, available short-circuit power at the POI, voltage level, metering rules, grid-code requirements, local regulation of generation (for Argentina the distributed-generation regime and the rules of the distributor, ENRE and CAMMESA for larger plants) **[OD: which regime applies]**.
- **Work:** request and obtain technical conditions; define the POI, voltage, metering and protection scheme; check hosting capacity, voltage rise at the POI, reverse power, fault level contribution, anti-islanding, ride-through and reactive power requirements; agree the interconnection scheme and the commissioning tests the utility will witness.
- **Calculations:** voltage rise at the POI, short-circuit levels with and without the plant, transformer and cable loading, power factor and reactive capability, harmonic and flicker screening **[EP; limits from the grid code]**.
- **Deliverables:** interconnection study report; single-line diagram of the connection; protection and metering scheme; utility application documents.
- **Disciplines:** electrical (lead), utility liaison, project management.
- **Check:** utility technical conditions in writing, or the assumptions the project may proceed on and who accepts the risk.

### A5. Electrical studies (P4 to P6)
- **Yield and performance (P1, P4, P5):** irradiance and temperature data of the site (a typical year from a recognised source, with its uncertainty); plane-of-array transposition; temperature model; module and inverter models; losses (soiling, shading, mismatch, wiring, availability, degradation); specific yield, performance ratio, capacity factor and P50/P90 energy **[EP; the uncertainty terms are the owner's choice]**.
- **DC design (P5, P6):** string length from the voltage window of the inverter: the maximum string length keeps the open-circuit voltage at the lowest design temperature below the system and inverter limit, the minimum keeps the maximum-power voltage at the highest cell temperature above the MPPT minimum **[EP]**; strings per MPPT from the current limit; DC/AC ratio and clipping; DC cable sizing from the design current (a multiple of the short-circuit current fixed by the code), ampacity with temperature and installation factors, and the voltage drop; string and array protection (fuse need and rating from the reverse-current rule), isolators, surge protection, residual-current monitoring, rapid shutdown where required **[EP; values from the code]**.
- **AC design (P5, P6):** inverter AC protection and cables, combiner or AC boards, transformer sizing against the generation and the load, MV cables and switchgear when applicable **[deferred in the Harness]**, voltage drop, short-circuit and selectivity studies, earthing scheme of the AC side.
- **Auxiliary design:** lighting and receptacles of equipment rooms, HVAC of inverter rooms, monitoring, communication, CCTV and security power, UPS.
- **Grounding and lightning:** section A9 and A10.
- **Monitoring and control (P6):** meters, weather station (irradiance, module and ambient temperature, wind), data logger, communications, alarm philosophy, data points list.
- **Deliverables:** electrical design basis; yield report; calculation memoranda (strings, DC cables, AC cables, protections, short circuit, selectivity, earthing, voltage drop); single-line, multi-line, string and cable diagrams; cable schedule; load and generation balance; equipment list; electrical specification; protection settings table; monitoring points list.
- **Disciplines:** electrical (lead), civil (trenches), structures (cable supports), HSE (isolation).
- **Check:** independent review of the calculations; the generation is included in the load, cable, short-circuit and selectivity studies of the plant board.

### A6. Structural studies (P4 to P6)
- **Inputs:** layout, module and structure data (weights, dimensions, supplier load tables), site loads (wind, snow, seismic, temperature), foundation or host-structure data.
- **Work:** define the load cases and combinations; verify the mounting structure (members, connections, deflections), its supports and the load path into the host structure or the foundations; verify the host structure for the added loads (for roofs); define ballast, anchors or piles; verify sliding, overturning and uplift; check thermal movement and expansion joints; define corrosion protection and the fastener system.
- **Calculations and methods:** section 6.
- **Deliverables:** structural basis of design; load calculation memorandum (wind, snow, seismic, dead, thermal); structure verification report; foundation or anchor design; structural drawings; connection details; structural specification; supplier design review.
- **Disciplines:** structures (lead), geotechnical, civil, architecture, supplier.
- **Check:** every load path is closed (module, rail, purlin, frame, support, foundation or host structure); every verification has a utilisation below one with stated factors.

### A7. Grounding studies (P5, P6)
- **Work:** soil resistivity measurement (Wenner or equivalent) at several depths and positions; design the earthing of the plant: equipotential bonding of frames, rails and structure; the bonding conductor section from the fault current and clearing time; the earth electrode (rods, ring, mesh) from the resistance target and the touch and step voltages; separation of the DC functional earth, the AC protective earth and the lightning earth, joined at one point; surge protection earthing.
- **Calculations:** resistance of electrodes in the measured soil; ground potential rise; tolerable touch and step voltages and the check against the real layout; conductor section from the fault current **[EP; method of the grounding engine and the standard]**.
- **Deliverables:** grounding study report; earthing layout drawing; grounding details; test procedure of the earthing; specification.
- **Disciplines:** electrical (lead), geotechnical (resistivity), structures, civil.

### A8. Wind studies (P4 to P6)
Specific to the project type (section 5) and developed in section 6.1: site wind data and return period, terrain and exposure, velocity pressure, pressure coefficients of the structure, forces and the checks they feed (module rating, structure, supports, ballast, foundation). When the geometry falls outside the validity of the code coefficients, wind-tunnel or computational wind engineering is commissioned.
- **Deliverables:** wind calculation memorandum (or the wind-tunnel report); loads table for the structure; wind data sheet for the supplier; module mechanical-load check.
- **Disciplines:** structures (lead), electrical (module data), architecture (building geometry), specialist consultant.

### A9. Lightning studies (P5, P6)
- **Work:** risk assessment of the structure and of the plant by a recognised method (collection area, frequency of dangerous events, risk components against the tolerable risk); decide the protection level and the LPS (air terminals, down conductors, bonding, earth termination); decide the surge protection coordination at the DC, AC and data interfaces; integrate with the building's existing LPS and check separation distances.
- **Calculations and methods:** section 6.4 **[RD]**.
- **Deliverables:** lightning risk assessment; LPS design drawings; SPD specification and coordination; test and inspection plan.
- **Disciplines:** electrical (lead), structures, architecture, HSE.

### A10. Equipment selection (P4 to P6)
- **Work:** define the selection criteria; shortlist modules, inverters, structures, cables, protections, transformers, monitoring; compare by technical data, certification, warranty, availability, price, lead time and bankability; verify compatibility (voltage windows, current limits, DC/AC ratio, mounting method, module clamping zones, mechanical load rating); record the selection and its reason.
- **Deliverables:** equipment selection report; data sheets of the selected equipment; compatibility matrix; approved vendor list; equipment list.
- **Disciplines:** electrical (lead), structures, procurement, client.

### A11. Layout development (P4 to P6)
- **Work:** place the modules and equipment on the site or the roof from the survey, the shading profile, the structure's module grid and spacing rules, access and maintenance paths, fire access, setbacks and equipment rooms; verify row spacing against shading; define strings, inverters and combiners positions; route cables and cable supports; produce the layout in stages (concept, basic, detailed).
- **Calculations:** module count, installed power, row spacing for a design hour or an annual loss target, area use, string and inverter allocation **[EP]**.
- **Deliverables:** layout drawings (plans, sections, elevations), string layout, cable routing plans, equipment room layout, 3D model for coordination, quantities.
- **Disciplines:** electrical, structures, civil, architecture, HSE.

### A12. Documentation (all phases)
- **Work:** manage the document register, numbering, revisions, status (draft, for review, for tender, for construction, as built) and transmittals; keep the calculation, drawing and specification sets consistent; issue only reviewed documents.
- **Deliverables:** document register; design basis; calculation memoranda; drawings; specifications; data sheets; BOQ; RFQ; transmittals; change records.

### A13. Procurement support (P7)
- **Work:** define packages (modules, inverters, structure, cables, switchgear, civil works, installation); prepare technical specifications and data-sheet requirements; prepare the RFQ with commercial terms supplied by the client; technical bid evaluation and bid comparison; clarification meetings; vendor document review (calculations, drawings, certificates, test reports); factory tests and inspection plans; logistics and expediting support.
- **Deliverables:** technical specifications; data-sheet requirements; BOQ; RFQ package; bid comparison and technical evaluation report; vendor document review records; inspection and test plans.
- **Disciplines:** procurement (lead), electrical, structures, civil, HSE, construction.
- **Check:** every quoted item matches the specification line by line; deviations are listed and accepted or rejected in writing.

### A14. Construction support (P8)
- **Work:** constructability review before issue; method statements and temporary works review; answer RFIs; review of submittals and shop drawings; site inspections against the drawings; non-conformity management; change control with technical and cost impact; progress and quality reporting; as-built redlines.
- **Deliverables:** constructability review; RFI log and answers; site instructions; inspection reports; non-conformity reports; change records; as-built redlines.
- **Disciplines:** construction (lead), electrical, structures, civil, HSE.

### A15. Commissioning (P9)
- **Work:** commissioning plan and procedures written before construction ends; pre-commissioning checks (visual, torque, labelling, polarity, continuity, insulation resistance, earth continuity and resistance); string tests (open-circuit voltage, short-circuit current, I-V curve where specified, thermography); inverter and protection functional tests; SCADA point-to-point checks; energisation sequence; utility witness tests (protection, anti-islanding, ride-through, reactive power); performance test against the model (performance ratio under stated conditions); punch list; acceptance.
- **Deliverables:** commissioning plan; test procedures; test records and forms; punch list; energisation certificate; performance test report; utility acceptance.
- **Disciplines:** commissioning (lead), electrical, HSE, utility liaison, client.

### A16. Handover (P10)
- **Work:** assemble the as-built dossier; train the operator; deliver the O&M plan, spare parts list, warranties and manuals; define the performance guarantee; close the project (lessons learned, final cost report).
- **Deliverables:** as-built drawings and calculations; equipment manuals and certificates; O&M plan and schedule; spare parts list; warranty register; training records; handover certificate.
- **Disciplines:** commissioning, project management, client, construction.

## 5. Project types

Each type adds activities to section 4, or changes their content. Where a value depends on a code, it is supplied by the code and the EoR **[OD]**.

### 5.1 Comparison of the four types

| Topic | Rooftop, low-rise (for example 4 storeys, about 12 to 15 m) | Rooftop, high-rise (for example 30 storeys, about 100 m or more) | Ground-mounted | Elevated structure (for example 134 m x 1.5 m, 6 to 9 m above ground) |
|---|---|---|---|---|
| Host | Existing or new roof slab or deck | Roof of a tall building, often with plant rooms, BMU rails, helipad or crown | Ground | Columns on foundations, ground below is free |
| Structure | Roof capacity, load path to columns, waterproofing, parapets; ballast or anchors | Same plus the roof is a high-wind zone; strict mass limits, no heavy ballast; anchoring into a structure designed for other loads | Frames on piles, ballast or ground screws; soil-structure interaction | Slender long structure on columns; own columns, bracing, foundations |
| Wind | Building height small: edge and corner zones of the roof, parapet effects, wake of the building | Very high wind speed at height, roof-edge acceleration, uplift on corner zones; wind-tunnel testing usual | Low height: array coefficients and row shielding, edge rows | Exposed at height with air flow under and over: outside the usual envelope of the PV array provisions; special study |
| Access | Stairs, hatch or ladder; roof access for people and tools | Lift to the top then stairs or ladder; roof access may be controlled by the building manager | Roads and paths | Ground access below; access to modules at height by platform, lift or rope |
| Lifting | Crane or hoist at street level; manual carry for small parts | Tower crane or building hoist, vertical logistics in lifts, time-windows | Telehandlers and trucks | Mobile cranes and elevated platforms, pile rigs |
| Maintenance | Cleaning and inspection from the roof | Cleaning and inspection with fall arrest and possible rope access or BMU | Walk or drive between rows; vegetation | Cleaning and inspection at 6 to 9 m: platform, lift or rope |
| Fall protection | Parapet height check, guardrails, lifelines, anchor points | Mandatory design of collective protection and anchors; edge exposure at great height; rescue from height | Low; trenches and equipment pits | Work at height on the structure itself: collective protection and rescue plan |
| Lightning exposure | Existing LPS integration; roof plant adds air-terminal needs | High exposure; side flashing at the upper part; the building LPS decides | Extensive plant; LPS of buildings; SPD; earth grid | The structure is the tallest conductive object of the site: strong exposure |
| Evacuation and fire | Firefighter access paths and setbacks on the roof; smoke vents; fire strategy | Firefighter access and setbacks, rapid shutdown, interaction with stairs, pressurisation and helipad rules | Fire breaks, access roads, vegetation | Fire under and around; clearance to vehicles and people; rescue routes |
| Construction logistics | Street staging, hoist, small crane | Vertical logistics, craneage plan, night works, delivery slots, neighbours | Laydown, access roads, trenching, piling | Piling, long-element handling, platforms, traffic below |

### 5.2 Rooftop systems

#### 5.2.1 Common to rooftop systems
- **Host verification (P2, P4):** as-built drawings and an inspection of the roof structure: material, spans, condition, existing loads and spare capacity; a structural assessment states what additional load per unit area and what point loads the roof accepts. When drawings do not exist, an investigation (cores, scans, load tests) is commissioned **[EP]**.
- **Roof zoning:** setbacks from edges and parapets, access paths, equipment zones, drainage, existing penetrations and rooftop equipment (HVAC, antennas, lift machine rooms), and the shading from them.
- **Waterproofing and penetrations:** the mounting system is chosen with the roofing warranty in mind; penetrations are detailed and sealed; ballasted systems check the load on the membrane.
- **Fire:** roof classification and the module fire rating; firefighter access paths and rapid-shutdown requirements **[OD: local fire code]**.
- **Electrical routes:** vertical risers and cable routes through the building, fire stopping, fire rating of cables, DC cables inside the building minimised and protected; location of the inverters (roof, plant room, floor) and the isolators.
- **Occupant interface:** noise, glare to neighbours, shadows, access during works, insurance.
- **Deliverables added:** roof structural assessment; roof layout with zones; structure and ballast calculations; waterproofing details; roof access and fall-protection plan; fire strategy note; riser route drawings.

#### 5.2.2 Low-rise buildings (for example a 4-storey building)
- **Structure:** often the existing slab can take ballasted or lightly anchored systems after assessment; check slab and column capacities and the local punching or bearing under feet; ballast mass from the sliding, overturning and uplift checks (section 6.2).
- **Wind:** the roof edge and corner zones of the roof surface carry higher suction; parapets change the coefficients; the design wind speed is for the building height plus array height. Use the standard's method for roof-mounted arrays where the geometry fits; otherwise a specialist study **[OD]**.
- **Access:** a permanent safe access route (stairs preferred to ladders) with safe landing at the roof; consider the lifting of modules by crane or hoist to the roof, with the street closed or protected during lifts.
- **Lifting:** a crane at street level is common; the lifting plan covers crane position, outrigger loads on the pavement, exclusion zones and weather limits.
- **Maintenance and fall protection:** parapet height against the required guardrail height; where it is lower, collective protection or anchor points and lifelines; an array layout that leaves walkways.
- **Lightning:** existing LPS of the building is extended or checked: bonding of the array frames to the LPS, separation distances to air terminals, SPD at the DC and AC sides.
- **Evacuation:** keep firefighter routes and the access to stairwell doors and smoke vents clear.
- **Logistics:** small staging area; materials hoisted; work during limited hours if the building is occupied.

#### 5.2.3 High-rise buildings (for example a 30-storey building)
- **Structure:** the roof of a tall building is usually designed for light loads and plant; adding mass needs a full assessment of the roof and the structure below; ballast is generally not acceptable, so the system uses light mounting with anchors or connection to dedicated steel. Interaction with the building's own movement (sway, thermal) is checked for the connections and for the long cable runs.
- **Wind:** the design speed at 100 m or more is much higher than at 15 m, and the flow over the roof edge is accelerated; roof-edge and corner uplift governs; wind-tunnel testing of the building and of the array on its roof is the normal way to get reliable coefficients and the local pressures **[EP]**. Modules and clamps are checked against the local pressures, with the module mechanical rating as an input.
- **Access:** access to the roof is through the building (lifts and stairs), controlled by the building manager; permits for works; a protected route for people and materials; the lift capacity and the building's hoist limit the logistics.
- **Lifting:** tower crane or building hoist, helicopter lifts only exceptionally; modules, rails and equipment are moved in packages to match the lift capacity; crane position, wind limits for lifting and the risk to the public below are part of the lifting plan.
- **Maintenance:** the array shares the roof with the BMU or window-cleaning equipment; cleaning and inspection at height require a permanent safe system: guardrails, anchor lines certified for the use, possibly rope access; rescue from height is planned (section 5.5).
- **Fall protection:** permanent protection is designed, not improvised; anchors are certified and tested; the work at the roof edge at 100 m has the highest consequence of a fall.
- **Lightning:** a tall building has high exposure; the array on the roof is connected to the building's LPS; side flashing at the upper part of the building is considered; the SPD and bonding coordinate with the building services.
- **Evacuation and fire:** firefighter access, rapid shutdown, a fire strategy agreed with the authority; interaction with smoke extraction, stair pressurisation and the helipad (if any); DC cable routing in the risers with the building's fire engineer.
- **Construction logistics:** vertical logistics through the building, delivery slots, noise and working hours, neighbours, pedestrian protection at street level, tower-crane interference with neighbouring buildings.
- **Additional deliverables:** wind-tunnel report or the justification for not needing one; building-structure assessment with the added loads; lifting plan; rope-access and rescue plan; coordination memorandum with the building services and the BMU; fire strategy.

### 5.3 Ground-mounted systems

- **Topography (P2):** topographic survey; slope and aspect; grading needs and balance of cut and fill; level tolerance of the structure; horizon shading; the choice between fixed tilt and trackers **[OD]**.
- **Hydrology and drainage:** rainfall and flood data, catchments, flow paths, erosion risk; drainage design (swales, culverts, detention); flood level against the lowest equipment; effect of the foundations on the water flow.
- **Geotechnical studies (P2, P5):** borings and in-situ tests (SPT or CPT), soil profile, groundwater, bearing and shear parameters, frost depth, corrosivity (chlorides, sulphates, pH, resistivity), pile pull-out and lateral load tests, rock or cemented layers, soil thermal resistivity for cables, and the earth resistivity for grounding.
- **Foundations:** choice among driven piles, ground screws, micropiles, concrete footings, ballasted blocks; design for uplift, lateral load and overturning from the wind and other loads, with the geotechnical parameters; corrosion allowance; installation tolerance and refusal criteria; test piles.
- **Structures:** the fixed-tilt or tracker frame, members and connections, module attachment; deflection limits for module warranty; thermal expansion; supplier design review.
- **Wind exposure:** array coefficients by row position and tilt; edge rows and end effects; row shielding; clearance to the ground; tracker stow strategy and dynamic effects **[OD: method]**.
- **Access roads:** perimeter and internal roads for construction and maintenance; widths and turning radii for the vehicles; surface and drainage; gates.
- **Maintenance access:** paths between rows, cleaning method, vegetation control, equipment access, safe working distances from energised equipment, signage.
- **Site works:** fencing and security, laydown areas, cable trenches and thermal backfill, MV collection **[MV deferred in the Harness]**, buildings for inverters or stations, the earth grid, lightning protection of buildings, environmental permits.
- **Additional deliverables:** topographic plan; geotechnical report; hydrology and drainage report; grading plan; foundation design report and drawings; road design; fence and gate details; environmental management plan; construction methodology.

### 5.4 Elevated structures (for example 134 m x 1.5 m at 6 to 9 m above the ground)

An elevated, long and narrow PV structure behaves like a bridge, a canopy or a sign structure carrying PV modules. It is not a standard array: the ground clearance changes the wind flow under the table and the structure is a long slender element. This case is the one that motivated the wind and lightning research of 2026-11-30.

- **Wind actions:** velocity pressure at the height of the highest edge; pressure coefficients for an open monopitch or flat structure by tilt and zone, with the effect of the air flow under it; the choice of method (canopy, free-standing wall or sign, array) is an open owner decision, and a wind-tunnel study is probable **[OD]**; forces along the 134 m length vary with the end zones and cannot be taken as one block for the final design.
- **Uplift and overturning:** suction on the underside and the top, uplift on the foundations and columns; sliding if resting on ballast; overturning about the downwind support line (section 6.2).
- **Structural verification:** load combinations (dead, wind, snow, thermal, maintenance loads, accidental impact where over a road); columns, bracing, beams and rails; second-order effects for slender columns; connections; serviceability (deflection, vibration); fatigue of connections under wind cycles; corrosion protection and durability **[OD: structural codes]**.
- **Foundations:** a pile or footing per column or pair of columns, with the pull-out and lateral checks for the column loads (section 6.3), the geotechnical report, test piles and a monitoring of installation tolerance.
- **Dynamic behaviour:** natural frequencies of the structure, torsional flutter and galloping of low-tilt tables, vortex shedding at high tilt, the damping and the stiffness needed; dynamic amplification factors or a dynamic wind analysis; vibration comfort for people working on the structure **[RD for the phenomena; OD for the method]**.
- **Thermal movement:** a 134 m run of aluminium or steel changes length with temperature (section 6.5); expansion joints, sliding supports and the electrical bonding across the joints.
- **Grounding of the elevated metallic structure:** equipotential bonding of every column, rail and frame; an earth electrode per column or a ring; step and touch voltage below the tolerable limits; connection with the lightning down conductors (section 6.4).
- **Lightning:** the structure is the highest conductive object in its surroundings, and the collection area grows with the height and the length; risk assessment, protection level, use of the structure as natural LPS components, the SPD coordination, the protection of people working on it **[RD]**.
- **Maintenance access:** a permanent access system (stair or ladder with cage, platform) or the use of mobile elevating work platforms below; walkways on the structure if cleaning is manual; the loads of the access equipment on the structure.
- **Work-at-height requirements:** all work above 2 m (or the legal threshold **[OD]**) needs collective protection first, personal protection second; anchors designed for the fall loads; training and authorisation; weather limits for work; tools and falling objects control (exclusion zone below).
- **Rescue considerations:** a rescue plan before the first work at height: rescue from a suspended position (suspension trauma), from a platform and from the structure; rescue equipment on site; trained rescuers; emergency access for ambulances and fire brigade to the base of the structure; communication.
- **Fire:** fire under the structure (vegetation, vehicles, storage) and its effect on the modules and the structure; clearance, fire breaks; DC cable protection.
- **Other consequences:** shade on the ground below, rainwater runoff from the modules, noise from wind, bird nesting, vandalism and impact protection of the columns, vehicle clearance and signage, glare, aviation obstruction rules for tall elements **[OD]**.
- **Additional deliverables:** wind study (code method, wind-tunnel decision); structural design report and drawings; foundation design and test plan; dynamic assessment; lightning risk assessment and LPS design; grounding study for the elevated structure; access and work-at-height plan; rescue plan; thermal expansion design; inspection and maintenance plan for the structure.

## 6. Technical annex: wind, structures, foundations, lightning and grounding

This annex collects what was researched on 2026-11-30 and implemented in the Harness (`epc_structures`, `epc_lightning`), and places it in the engineering process. **Everything in it is [RD]**: the formulas are standard statics and the constants come from secondary pages, search snippets or the author's memory; **no primary standard was read** (the EN 1991-1-4, ASCE 7, IEC 62305 and IEEE Std 80 texts were not accessible). A person verifies every formula, constant and coefficient before any use. Section 6.7 says what was not obtained.

### 6.1 Wind action
**When:** P4 for the concept (order of magnitude), P5 for the basic design, P6 for the final design; the wind-tunnel decision is taken in P4 or P5.
**Who:** structures (lead), with the site wind data supplied by the wind or meteorological source and the module data from electrical.

**Method A, an Eurocode-style velocity pressure [RD]:**
- Terrain factor k_r = 0.19 (z0 / z0,II)^0.07 with z0,II = 0.05 m. Basis: a search snippet of a worked example; not read in the primary text.
- Roughness factor c_r(z) = k_r ln(z / z0) for z between z_min and 200 m (z below z_min uses z_min). z0 and z_min by terrain category 0, I, II, III, IV: z_min 1, 1, 2, 5, 10 m (search snippet of a slideshow of Table 4.1, hard to read); z0 0.003, 0.01, 0.05, 0.3, 1.0 m (the author's memory, not verified).
- Mean speed v_m = c_r c0 v_b with the orography factor c0 = 1 (memory). Turbulence intensity I_v = k_I / (c0 ln(z / z0)) with k_I = 1 (memory).
- Peak velocity pressure q_p = (1 + 7 I_v) 0.5 rho v_m^2 with rho = 1.25 kg/m^3 (memory).
- The basic wind speed v_b and its return period come from the wind map of the site (the CIRSOC 102 map in Argentina) **[OD]**.

**Method B, an ASCE 7-style velocity pressure [RD]:**
- K_z = 2.01 (z / z_g)^(2 / alpha) with alpha and z_g by exposure B, C, D: 7.0 and 365.76 m; 9.5 and 274.32 m; 11.5 and 213.36 m (search snippets of ASCE 7-16 Table 26.11-1, not read in the primary text); z not below 4.572 m (memory).
- q = 0.613 K_z K_zt K_d K_e V^2 in N/m2 with V in m/s; K_d = 0.85 (memory); K_zt and K_e are 1.0 on flat ground at sea level.

**Forces on a table [EP formulas, RD coefficients]:**
- Net force normal to the plane F = q c_p,net A, with A the plane area (depth along the slope x length). Components: vertical F cos(tilt), horizontal F sin(tilt).
- The net pressure coefficients (pressure and suction cases) by tilt, zone and blockage come from the standard (for example the free-standing monopitch canopy table of the Eurocode, a ground-mounted array provision of ASCE 7-22) or from a wind-tunnel study. **They were not obtained**: they are inputs supplied by the client or the EoR. Sources conflict on the basis (canopy roof, free-standing wall or sign, array); a raised exposed table is outside the usual envelope, and a source says wind-tunnel data would be needed for final design.
- Edge and equalisation factors, row shielding, dynamic amplification and the variation along a 134 m length are not calculated.

**Checks fed by the wind action:** module mechanical rating against the local pressure (IEC 61215 asks for at least 2400 Pa as a qualification test and IEC TS 62782 for the cyclic test, per secondary sources; the module data sheet gives the design load); rail and clamp capacity; support and foundation loads (6.2 and 6.3).
**Deliverables:** wind calculation memorandum; wind loads table for the supplier and the structural design; the wind-tunnel report when required.
**Implemented in the Harness:** `epc_structures.en_velocity_pressure`, `asce_velocity_pressure`, `table_geometry`, `table_wind_forces`, `wind_memorandum`.

### 6.2 Stability, ballast, anchoring [RD]
**When:** P5 and P6. **Who:** structures, geotechnical for the foundations.
- **Model:** two support lines across the wind; the leeward line is the overturning edge; the weight W acts at a lever x_g from that edge, the horizontal wind force H at the height h_w, and the uplift U at the lever x_u. Partial factors gamma_G on the permanent favourable weight and gamma_W on the wind (the research recalled 0.9 and 1.5 from the Eurocode combinations for stability; not verified, and they are inputs).
- **Sliding:** gamma_W H <= mu (gamma_G W - gamma_W U). Friction mu: 0.3 where the surface is unknown with a partial factor of 1.35 in a UK guidance page (secondary); no authoritative value was found.
- **Overturning:** gamma_W (H h_w + U x_u) <= gamma_G W x_g.
- **Uplift:** gamma_W U <= gamma_G W (when the weight alone resists).
- **Extra weight for ballast:** the largest of the three: uplift (gamma_W U - gamma_G W) / gamma_G; sliding (gamma_W H / mu + gamma_W U) / gamma_G - W; overturning (M_over / gamma_G - W x_g) / x_b with x_b the lever of the added weight.
- **When piles or anchors resist (not weight):** the windward line carries the couple not covered by the weight, T = (M_over - M_stab) / base width, shared among the supports of the line; the lateral shear per support is gamma_W H over twice the supports per line; both go to the foundation checks.
- **Ballast factors found in other sources** (67 % and 50 to 200 % in a patent, 1.5 or more in a vendor article) differ and are not authoritative; none is recorded.
**Deliverables:** stability calculation; ballast plan and mass table (roofs and ground); anchor design; loads on the host structure.
**Implemented:** `epc_structures.stability`.

### 6.3 Foundations [RD]
**When:** P5 (type and feasibility), P6 (design with the geotechnical report). **Who:** geotechnical (lead for parameters), structures, civil.
- **Pile pull-out:** Q = pi d L f_s + W_pile, checked as demand <= Q / safety factor. Only skin friction above the frost line and the self weight resist uplift; uplift often governs and its skin friction is lower than in compression (secondary sources). The skin friction f_s by soil, from the ground investigation or the test piles, was not obtained (a vendor calculation shows an allowable value of about 12 kPa; not a code).
- **Short pile under lateral load (Broms, cohesionless soil) [the author's memory of Broms 1964]:** H_u = 0.5 gamma d L^3 K_p / (e + L), K_p = tan^2(45 + phi / 2), valid only for a short rigid free-head pile; cohesive soils and long piles were not obtained.
- **Footing:** q = V / (B L) (1 +/- 6 e / B) for e <= B/6, a triangular distribution beyond; the resultant must stay inside the base; the allowable pressure comes from the geotechnical report.
- **Inputs needed:** soil profile, SPT or CPT, unit weight, friction angle, cohesion, groundwater, frost depth, corrosivity, load tests.
- **Deliverables:** foundation design report; pile load test programme and results; foundation drawings; installation tolerances and acceptance criteria.
**Implemented:** `epc_structures.pile_pullout`, `broms_short_cohesionless`, `footing_pressure`.

### 6.4 Lightning [RD]
**When:** P5 (risk assessment and level), P6 (LPS design and SPD coordination). **Who:** electrical (lead), structures, architecture, HSE.
- **Ground flash density:** N_g = 0.04 Td^1.25 per km2 and year from the thunderstorm days (the author's memory; a local map value replaces it).
- **Collection area of an isolated structure:** A_d = L W + 2 (3 H)(L + W) + pi (3 H)^2 (matches a search snippet that reproduces the standard).
- **Dangerous events:** N_D = N_g A_d C_d 1e-6 per year with the location factor C_d (surrounded by higher structures 0.25, by structures of the same height 0.5, isolated 1, isolated on a hilltop 2: the author's memory of IEC 62305-2 Table A.1).
- **Risk:** R = sum of N P L over the components; compared with the tolerable risk (1e-5 for loss of human life: the author's memory). The probabilities P and losses L come from the IEC tables, which were **not obtained**; they are inputs.
- **Protection levels I to IV:** rolling sphere radius 20, 30, 45, 60 m; minimum peak current 3, 5, 10, 16 kA; interception efficiency 0.98, 0.95, 0.90, 0.80 (search snippets reproducing IEC 62305-1).
- **Protected radius of a vertical rod at height h** for sphere radius R and rod height H: r(h) = sqrt(H (2R - H)) - sqrt(h (2R - h)).
- **Not found:** whether a PV array and its frames need air terminals and how they are bonded to the LPS; the earth electrode lengths per level and the 10 ohm target of IEC 62305-3; surge protection rules. These are decisions of the EoR with the standard in hand **[OD]**.
**Deliverables:** lightning risk assessment report; protection level and LPS drawings; SPD selection and coordination; bonding and earthing details; inspection plan.
**Implemented:** `epc_lightning.ground_flash_density`, `collection_area`, `dangerous_events`, `risk_components`, `rolling_sphere`, `rod_protection_radius`, `lightning_memorandum`.

### 6.5 Thermal movement [RD]
Length change dL = alpha L dT. Coefficients per kelvin from secondary pages: aluminium 23e-6, carbon steel 10.8 to 12.5e-6 (12e-6 used), stainless 304 17.3e-6, stainless 316 16.0e-6. Example: 134 m of aluminium over a 50 K swing gives about 154 mm (the swing is an input). The joints needed follow from the movement one joint takes (supplier data). Deliverables: expansion design, joint details, bonding across joints.
**Implemented:** `epc_structures.expansion`, `joints_needed`.

### 6.6 Grounding of the structure and touch and step voltage [RD]
**When:** P5 and P6. **Who:** electrical, geotechnical.
- **Tolerable body current:** I_B = k / sqrt(t_s), k = 0.116 (50 kg) or 0.157 (70 kg), valid 0.03 to 3 s (IEEE Std 80 as seen on secondary pages).
- **Tolerable voltages:** E_touch = (1000 + 1.5 Cs rho_s) I_B; E_step = (1000 + 6 Cs rho_s) I_B, with the surface resistivity rho_s and the surface-layer factor Cs (its expression was not obtained: an input).
- **Ground potential rise:** GPR = I R; if it is below the tolerable touch voltage no further study is needed, otherwise the real touch and step voltages of the layout must be calculated (not implemented).
- **Electrodes:** the number n of identical electrodes in parallel with utilisation factor eta reaches R = R1 / (n eta); the rod resistance and the utilisation factor are inputs (the grounding engine has the rod formula).
- **Inputs:** fault current and clearing time (from the protection study), soil resistivity (measured), the surface layer.
**Deliverables:** grounding study; touch and step check; earthing drawings; test records.
**Implemented:** `epc_lightning.tolerable_voltages`, `ground_potential_rise`, `electrodes_needed`.

### 6.7 What was not obtained, and where it lands in the process
The research could not read primary texts, so the following remain inputs of the client or the EoR, or items for a person to verify **[OD]**: basic wind speed and the wind map; the net pressure coefficients by tilt, zone and blockage, the edge, equalisation and shielding factors; authoritative friction and safety factors for ballast; skin friction by soil, the cohesive-soil and long-pile forms of Broms; the IEC 62305-2 probabilities, losses, location factors and tolerable risks (the values above are memory); the air-termination rules for PV arrays; the earth electrode lengths; Cs; the dynamic analysis (flutter, galloping, vortex shedding, natural frequency); load combinations with snow and member and connection design. The Harness lists them as `not_obtained` in the reference data of each engine.

### 6.8 Where these calculations sit in the project
| Calculation | Phase | Needs from earlier phases | Feeds |
|---|---|---|---|
| Wind velocity pressure and table forces | P4 (order), P5, P6 | Survey (heights, terrain), wind data, layout | Structure design, module check, foundations, procurement specification |
| Stability and ballast / anchor loads | P5, P6 | Wind forces, structure weights, geometry | Foundation design, ballast plan, host-structure check |
| Foundations | P5, P6 | Geotechnical report, support loads | Foundation drawings, tests, BOQ |
| Thermal movement | P6 | Structure material, temperature range | Joint design, bonding, specification |
| Lightning risk and LPS | P5, P6 | Geometry, site flash density, existing LPS | LPS drawings, SPD, bonding, earthing |
| Grounding and touch/step | P5, P6 | Soil resistivity, fault current, protection study | Earthing drawings, tests |
| Dynamics | P5, P6 | Structure stiffness and mass | Structure design, bracing, dampers |

## 7. Engineering deliverables by phase

| Phase | Calculations and studies | Drawings and models | Reports and memoranda | Specifications, datasheets, BOQ, RFQ | Records |
|---|---|---|---|---|---|
| P0 | Order of magnitude of size and cost | Site sketch | Opportunity note | None | Meeting minutes |
| P1 | First yield and energy balance; first cost range | Concept sketch, area study | Requirements specification, pre-feasibility report | Budget BOQ (order of magnitude) | Assumption register, minutes |
| P2 | Shading and horizon profile; roof or soil data analysis | Topographic plan, roof dimensional plan, obstacle map | Site survey report, geotechnical report, structural condition report, resistivity report | None | Survey records, photographs |
| P3 | Voltage rise, short-circuit with plant, hosting check | Connection single-line diagram | Interconnection study | Utility application documents | Utility correspondence, technical conditions |
| P4 | Yield by alternative, layouts compared, preliminary loads, preliminary lightning screening | Concept layouts, concept single-line diagram, 3D massing | Concept report, design basis, alternatives comparison | Equipment shortlist, budget BOQ | Decision log |
| P5 | Strings, DC and AC sizing, short circuit, grounding and lightning basis, wind and structural feasibility, foundation type | Basic layout, single-line and multi-line, structural concept, 3D model | Basic design report, yield report (P50/P90), wind memorandum (basic), lightning risk assessment, HSE risk review, constructability note | Basic specifications, equipment data sheets, BOQ (budget) | Review records, risk register |
| P6 | Final calculations of all disciplines (electrical memoranda, structural verification, foundations, wind, lightning, grounding, cable schedules, protection settings) | IFC drawings: layouts, single-line, strings, cabling, structural, foundations, grounding, lightning, civil, details, 3D coordination model | Calculation memoranda, structure and foundation design reports, grounding and LPS reports, commissioning plan (draft), O&M plan (draft) | Technical specifications, data sheets, BOQ (quantities), RFQ packages | Signed design review, change records, transmittal |
| P7 | Technical bid evaluation | Vendor drawings review | Bid comparison, vendor document review reports | Final specifications, purchase specifications, inspection and test plans | RFQ log, clarifications, award records |
| P8 | Change impact calculations | Revised and as-built redlines | RFI answers, inspection and non-conformity reports | Revised specifications when changed | RFI log, site instructions, inspection records |
| P9 | Performance test calculations, protection setting verification | As-built single-line | Commissioning reports, performance test report | None | Test records and forms (insulation, continuity, earth, strings, I-V, thermography, inverter and protection tests), punch list, energisation and acceptance certificates |
| P10 | As-built update of calculations | As-built drawings and model | As-built dossier, O&M manual, lessons learned | Spare parts list | Handover certificate, training records, warranty register |

## 8. Discipline mapping

P performs; R reviews and approves; C is consulted; I informed.

| Activity | Electrical | Structures | Civil | Geotechnical | Architecture | HSE | Surveying | Procurement | Construction | Commissioning |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 Requirements | P | C | C | I | C | C | I | I | I | I |
| A2 Site survey | P | P | P | C | P | P | C | I | C | I |
| A3 Topographic survey | C | C | P | C | C | I | P | I | I | I |
| A4 Interconnection | P | I | I | I | I | C | I | I | I | C |
| A5 Electrical studies | P | C | C | I | C | C | I | C | C | C |
| A6 Structural studies | C | P | C | C | C | C | I | C | C | I |
| A7 Grounding | P | C | C | C | I | C | I | I | I | C |
| A8 Wind | C | P | I | I | C | C | I | I | I | I |
| A9 Lightning | P | C | I | I | C | C | I | I | I | C |
| A10 Equipment selection | P | C | I | I | I | C | I | P | C | C |
| A11 Layout | P | P | P | C | P | C | C | I | C | I |
| A12 Documentation | P | P | P | P | P | P | P | C | C | C |
| A13 Procurement | C | C | C | I | I | C | I | P | C | C |
| A14 Construction support | C | C | C | C | C | P | C | C | P | C |
| A15 Commissioning | P | I | I | I | I | P | I | I | C | P |
| A16 Handover | C | C | C | I | C | C | I | I | C | P |

The foundation and geotechnical items are covered by A6 with geotechnical and civil; work at height, rescue and fire are HSE items inside A2, A6, A11, A14 and A15.

## 9. CAD and 3D workflow (target platform: SolidCraft)

**Decision (owner, 2026-11-30, ADR-0044):** SolidCraft MCP is the primary CAD path; FreeCAD development is paused. Existing FreeCAD functionality and exports (for example the `.FCMacro` of the PV 3D model) stay and stay compatible; nothing is removed. Future CAD, 3D, modelling, assembly, geometry and visualisation work assumes SolidCraft as the target; no further evaluation of alternatives is made.

How the engineering process uses CAD and 3D:

| Need | Phase | What the model is for | SolidCraft target |
|---|---|---|---|
| Massing and shading study | P4 | Check the layout against buildings, trees and the horizon; communicate with the client | Parametric massing of the site or roof from the survey values |
| Structure model | P5, P6 | The table, rails, columns, bracing and foundations as parametric parts whose dimensions follow the design parameters (tilt, depth, length, clearance, spacing) | Parts built from expressions, named features, checks of volume and bounding box after each stage |
| Coordination model | P6 | Clash check with roof equipment, the BMU, cable routes and risers; constructability review | One assembled model per project, exported for the coordination tool |
| Part library | P5, P6 | Module, inverter and structure parts from the equipment records | Parametric parts instead of fixed macros |
| Drawings from the model | P6 | Sections, elevations and details consistent with the plans | Views from the model; 2D drawings stay the issued deliverable |
| As-built | P8, P10 | Update the model with as-built redlines | The model is the base of the as-built dossier |

The harness models (the plant layout and the equipment records) stay the single source; a SolidCraft export is an adapter over them, not a second model. The adapter is the backlog item CAD-02.

## 10. Gap analysis against the Harness

State of the Harness as read from the repository on 2026-11-30. "Supported" means that the capability exists, is tested and produces output; it does not mean that its norm values are verified: **every norm value of the Harness is pending review** by the owner. Research-derived capabilities are listed apart.

### 10.1 Fully supported today (exists, tested, produces output)
- **Hourly PV yield simulation** of a plant from a weather series (`epc_pv`): transposition, temperature, module and inverter models, losses, clipping, monthly energy, with a check that the weather covers a year before an annual figure is shown (SIM-23).
- **String layout:** modules in series within the voltage window, strings per MPPT and per inverter, DC/AC ratio, automatic pick of the inverter and of the module from the catalogues.
- **Ground layout** in fill mode (tables, rows, pitch, station and inverter pads, setbacks, clearance to the ground) and **rectangular roof planes** with obstacles and setbacks; **mixed roof plus ground plants**.
- **Equipment data** for modules, inverters and mounting structures (JSON records with source and review state) and the **part library** to DXF blocks.
- **Electrical low-voltage pipeline** for the plant's auxiliary board: loads, cables, protections, short circuit, selectivity, earthing of circuits, transformer sizing, calculation check, the calculation memorandum and the project summary.
- **Drawings:** PV layout, stringing, cabling and single-line sheets, equipment detail sheet, 3D DXF model, board single-line and multi-line diagrams, transmittal PDF; **document rendering** to PDF, Word and Excel.
- **BOQ, RFQ and datasheet records** for the board and the PV equipment lines.
- **Project workflow:** intake, review, approval and issue with the engineer-of-record signature and the guard against unverified norm values; edit mode marking.
- **Findings and traceability:** every run records findings with severity, engine calls and inputs.

### 10.2 Partially supported (exists but incomplete)
- **DC cables:** only 4, 6 and 10 mm2, no parallel conductors, the string cable length is typed (not taken from the layout), a not-sized cable leaves no cable line in the BOQ and RFQ without saying so (PV-29, SIM-29).
- **Protections:** string fuse window and notes only; isolator, DC surge protection, residual-current device and rapid shutdown are not sized (PV-30); the PV contribution to short circuit is not in the board studies.
- **Generation in the electrical system:** the inverter feeders are not in the board, cable, short-circuit and selectivity studies; the transformer is sized from a typed demand, with only a warning when it is below the plant AC power (PV-18, SIM-27).
- **Earthing:** frame bonding conductor and notes; no electrode, grid, touch and step study of the real layout.
- **Shading:** obstacles with heights on roof planes only, hidden by the typical flat loss when smaller (SIM-30); no ground obstacles, no horizon profile.
- **Economics:** a lifetime NPV, IRR, LCOE and payback from the client's figures; no export tariff, financing, taxes, sensitivity or P50/P90.
- **Roofs:** non-rectangular planes are placed and drawn in 2D, not in 3D; no hips or valleys; no roof structure data.
- **Equipment detail:** module, inverter and posts drawn from records; braces, brackets, clamps and bolts are not (no data).
- **Documents:** the PV memorandum, the wind and lightning memoranda, the yield study, BOQ and RFQ exist; document names are generic and not the project's issued names (SIM-31); documents are not rendered unless asked (SIM-32).
- **O&M plan:** a research-derived task list with intervals; many tasks have no interval.
- **Process control:** findings and an approval flow exist, but there is no model of the phases, gates, action registers, RFIs, change records or document register as the process in sections 1 and 3 describes.

### 10.3 Missing (not present)
- **Process level:** the phase model and gates; a requirements specification and assumption register with a status; a risk register; change control; RFI and site-instruction logs; a document register with revisions and transmittal types beyond the current one; as-built management.
- **Site data:** ingestion of topographic and roof surveys (point cloud, contours) as design inputs; horizon-profile shading; glare; soiling; snow.
- **Geotechnical and civil:** soil investigation data model, foundation selection and design with real soil data, hydrology and drainage, grading, roads, trenches, fence.
- **Interconnection:** utility study (voltage rise, hosting capacity, grid-code requirements, protection settings 27, 59, 81, anti-islanding), harmonics and flicker, reactive power, metering; the medium-voltage connection (deferred by the owner, PV-25).
- **Structural design:** load combinations, member and connection design, deflection and vibration checks, fatigue, seismic and snow loads, dynamic analysis, wind coefficients by zone, wind-tunnel interface, row shielding (WND items).
- **HSE:** hazard identification, construction safety plan, work-at-height and fall-protection design, rescue plan, fire strategy, firefighter access, environmental plan.
- **Procurement and construction:** bid comparison and technical evaluation, vendor document review, inspection and test plans, constructability review, method statements.
- **Commissioning and handover:** commissioning procedures and the IEC 62446-1 style test records (PV-24), performance test, utility acceptance tests, punch list, the as-built dossier and handover certificate.
- **Monitoring and SCADA design:** points list, weather station, communications.
- **Storage, trackers, bifacial and floating systems.**
- **CAD:** the SolidCraft adapter (CAD-02) and a model of a raised strip structure with columns and bracing (SIM-26).

### 10.4 Research-Derived (implemented, pending technical verification)
Marked Research-Derived, Pending Verification in the engines and their documents; a person verifies the formulas, the coefficients and the references:
- **Wind, stability, foundations and thermal movement** (`epc_structures`): velocity pressure (Eurocode and ASCE styles), table forces, sliding, overturning, uplift and ballast, pile pull-out, short-pile lateral capacity, footing pressure, thermal expansion, the wind calculation memorandum. Net pressure coefficients, wind speed, soil and factors are client inputs.
- **Lightning and earthing safety** (`epc_lightning`): ground flash density, collection area, dangerous events, risk against the tolerable risk, protection levels and rolling sphere, touch and step limits, ground potential rise, electrodes, the lightning memorandum.
- **PV research data:** DC cable ampacity table (4, 6, 10 mm2), string fuse window, frame bonding conductor, inverter efficiency curve, obstacle shading, lifetime economics formulas, the O&M plan.
- **Typical engine values** (losses, temperature model) pending the owner.

### 10.5 Recommended backlog changes (proposals; nothing was added to the BACKLOG)
The owner approves the procedure first. If it is approved, these items are proposed (class: CP critical path, PG professional grade, PR production ready, NH nice to have):

| Proposal | Class | What |
|---|---|---|
| PRC-01 | PG | A project-lifecycle model in the Harness: phases P0 to P10, gates, entry and exit criteria per phase, status per deliverable, as described here (replaces the single run-and-issue view). |
| PRC-02 | PG | Requirements specification, assumption register and risk register as structured, reviewable data with owners and due dates; findings link to them. |
| PRC-03 | PG | Change control and RFI logs; revisions of calculations with impact on dependent deliverables. |
| PRC-04 | CP | Site data intake: topographic plan, roof dimensional plan, obstacle list with heights and the horizon profile as inputs; shading from them for ground and roof. |
| PRC-05 | PG | Geotechnical data model (borings, SPT/CPT, resistivity, corrosivity, test piles) feeding the foundation checks. |
| PRC-06 | PG | Rooftop process: host-structure assessment inputs (capacity per area, point loads), roof zoning with setbacks and access paths, waterproofing and penetrations, firefighter access. |
| PRC-07 | PG | High-rise rooftop module: wind-tunnel interface, lifting plan inputs, BMU interface, rope access and rescue plan, vertical logistics. |
| PRC-08 | CP | Elevated and ground structure structural verification: load combinations, member and connection checks, deflection limits (WND-08), after the owner chooses the code set. |
| PRC-09 | PG | HSE package: hazard identification, work-at-height and fall-protection design, rescue plan, fire strategy, environmental plan, as documents with their calculations. |
| PRC-10 | PG | Interconnection study module: voltage rise, hosting, short-circuit with plant, protection settings, anti-islanding, reactive power; generation in the board (PV-18). |
| PRC-11 | PG | Procurement package: technical bid evaluation and comparison, vendor document review, inspection and test plans from the specifications. |
| PRC-12 | CP | Commissioning module: procedures and test records (IEC 62446-1 style), performance test, utility acceptance tests, punch list (PV-24). |
| PRC-13 | PG | Handover module: as-built dossier, O&M manual, spare parts list, warranty register, handover certificate. |
| PRC-14 | PG | SolidCraft adapter for the structure, the part library and the coordination model (CAD-02), with the elevated strip as the first case. |
| PRC-15 | PR | Verification campaign of every Research-Derived value (wind, stability, foundation, lightning, earthing, O&M, PV data) against the standards by a person, with the standards supplied as text (WND-01). |
| PRC-16 | PG | Wind coefficient set and method for open raised tables, decided by the owner, with the wind-tunnel decision rule (WND-03). |
| PRC-17 | NH | Storage, trackers, bifacial and floating systems as later project types. |

## 11. Questions for the owner's review

1. Are the phases P0 to P10 and their gates the right ones for the company, or does the company use other names or gates?
2. Which regulatory regime applies to the typical project (distributed generation, larger plants, the distributor, ENRE, CAMMESA) and which standards set is the reference for each discipline (AEA, IRAM, CIRSOC, IEC, EN, ASCE)?
3. For raised exposed tables: which wind method is the company's reference, and from what size or height is a wind-tunnel study required?
4. Which structural codes govern the member and connection design (CIRSOC 301 and 201, Eurocodes, others)?
5. For roofs: who assesses the host structure (the company or a subcontractor), and what is the company's rule for ballast on tall buildings?
6. What are the company's rules on work at height, fall protection and rescue (thresholds, anchor systems, rope access)?
7. Which lightning standard set and protection level criteria does the company use, and who signs the risk assessment?
8. What does the company deliver at each phase to the client, and in what format (the deliverables table of section 7 is a proposal)?
9. Are the disciplines of section 8 performed in house or by subcontractors, and who is the engineer of record for each?
10. Which items of section 10.5 should enter the BACKLOG, and in what order?

## Appendix: standards named in this document (leads to verify, none was read as text)

Wind: EN 1991-1-4, ASCE 7 (chapters 26 to 31), SEAOC PV2, CIRSOC 102, IEC TS 62738 (ground-mounted plants). Modules: IEC 61215, IEC 61730, IEC TS 62782. Inverters and grid: IEC 62109, IEC 62116 and the local grid code. System: IEC 62548 (array design), IEC 60364-7-712 and AEA 90364-7-712 (PV supply systems), IEC 62446-1 (documentation, commissioning tests and inspection), IEC 61724 (monitoring and performance). Lightning and earthing: IEC 62305 (parts 1 to 4), IRAM 2184 and AEA 92305 series, IEC 60364-5-54, IEEE Std 80, AEA 95201. Structure: EN 1990, EN 1993, EN 1999, EN 1997, CIRSOC 301 and 201, ASCE 7. Fall protection: EN 795 and EN 353 were named by the research. For the details and the research basis see `docs/governance/RESEARCH_PV_WIND_STRUCTURE.md`, `RESEARCH_PV_OM.md` and the other `RESEARCH_PV_*.md` records.
