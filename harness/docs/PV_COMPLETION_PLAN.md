# Photovoltaic Completion Plan

**Status:** DRAFT for the owner's review (2026-11-30). This is an engineering and product planning document. It creates no code, implements nothing and **does not change the BACKLOG**: every item named here already exists in `docs/BACKLOG.md` (by its ID) or is a *proposal* (marked PRC, from `PHOTOVOLTAIC_ENGINEERING_PROCEDURE.md` section 10.5) that enters the backlog only if the owner approves. Implementation stays paused until this plan is reviewed.

**Point of view:** an engineering company that delivers photovoltaic projects. The question is not "what is left in the Harness" but "what must exist before the company can produce real PV engineering with it, and sign it". The Harness is compared with that, in sections 1 and 2.

**Labels:** **[EP]** established engineering practice (the author's description, for the owner to review); **[RD]** Research-Derived, Pending Verification; **[OD]** an owner decision, a standard or data a person must supply. Classes: **Critical Path** (the first real project cannot be delivered without it), **Professional Grade** (needed for a professional, repeatable workflow), **Production Ready** (needed to sign and issue for construction: verified values, goldens, real data), **Nice to Have**, **Deferred** (the owner parked it).

## 0. Summary

- PV today is a **strong calculation and drawing kernel with a thin engineering process around it**. It can simulate yield, lay out a ground or roof plant, size strings, produce plans, a single-line, a 3D model, the BOQ and RFQ lines and a memorandum, and it now carries research-derived wind, stability, foundation, lightning and earthing calculations. Everything is a **draft**: not one norm value has been verified by a person (424 norm records in the repository, 409 unverified), the golden files wait for the owner's review of the norms, and the Harness has never produced a signed PV project.
- What an engineering company still needs and the Harness lacks falls in four groups: **(1)** site data in (survey, horizon, obstacles, soil); **(2)** the generated plant connected to the rest of the electrical engineering (generation in the board, protections, short circuit, interconnection); **(3)** the verification of every research-derived value against the standards, which only a person can do, and the standards as text; **(4)** the process around the calculations (commissioning and handover records, procurement evaluation, HSE, change control).
- A defined **minimum professional scope** is proposed in section 3 (low-voltage, fixed-tilt, rooftop and ground, Argentina, no medium voltage, no storage or trackers). Inside the scope table of section 2, **14 items** are Critical Path; **most of them need something from the owner** (standards as text, decisions, data of the first project) and not only code.
- The three measurable stop criteria (section 6) are proposals for the owner to confirm.

## 1. Current state

### 1.1 What is implemented and working (tested)
| Area | State | Tested |
|---|---|---|
| Yield simulation (`epc_pv`) | Hourly: solar position, transposition, temperature, module and inverter models, losses, clipping, monthly energy; a weather series shorter than a year is flagged and no annual figure or economics are given (SIM-23) | 194 engine tests, 4 stage test files |
| String layout | Series length from the voltage window, strings per MPPT and inverter, DC/AC ratio, automatic inverter and module pick from the catalogues | Engine and stage tests |
| Layouts | Ground layout (fill mode, tables, rows, pitch, pads, clearance), rectangular and non-rectangular roof planes with obstacles and setbacks, flat-roof proposal, mixed roof plus ground | Engine and stage tests, end-to-end to stage 10 |
| Equipment data | Module, inverter and structure records with source and review state (about 85 records); part library to DXF blocks | Schema and library tests |
| Drawings | Layout, stringing, cabling and single-line sheets, equipment detail sheet, 3D DXF model, FreeCAD macro (paused), board single-line and multi-line diagrams, transmittal PDF | Drawing engine tests and the simulation runs |
| Documents | PV yield study, PV memorandum, wind memorandum, lightning memorandum, BOQ and RFQ lines of the PV equipment and the sized string cable, calculation memo, summary; rendering to PDF, Word, Excel | Stage and rendering tests |
| Project flow | Intake, run in edit mode, findings, review, approval by the engineer of record, issue, with the guard against unverified norm values | Platform tests, simulation SIM-PV-01 |
| Electrical pipeline of the plant's auxiliary board | Loads, cables, protection, short circuit, selectivity, earthing of circuits, transformer sizing, calculation check | Many tests |
| Quality gate | 61 checks; 60 pass; the only failure is the golden comparison of the board single-line (waits on NORM-01) | The gate |

### 1.2 What is research-derived [RD] (implemented, not verified)
The first research round and the wind round used no primary standard (none was readable). Every one of these says so in its output and is registered as `pending` in a norm register:
- **DC side:** string cable ampacity table (only 4, 6 and 10 mm2), the string fuse window and notes, the frame bonding conductor and the earthing notes (PV-15, PV-16, PV-17).
- **Yield refinements:** the inverter efficiency curve, the obstacle shading method and its clear-sky weighting (PV-21, PV-14, PV-31).
- **Economics and operation:** lifetime NPV, IRR, LCOE and payback formulas (client's figures), the O&M task list with intervals (PV-22, PV-23).
- **Wind, structure, foundations, lightning, earthing safety** (`epc_structures`, `epc_lightning`): velocity pressure (Eurocode and ASCE styles), table forces from client-given net coefficients, sliding, overturning, uplift, ballast, pile pull-out, Broms short pile, footing pressure, thermal movement, ground flash density, collection area, risk, rolling sphere, touch and step limits, electrodes (WND-02 to WND-12). Constants come from secondary pages, snippets or the author's memory; the net pressure coefficients, wind speed, soil, factors, probabilities and losses are inputs of the client, never defaulted.

### 1.3 What is production-ready
**Nothing is production-ready in the strict sense.** The Harness runs in edit mode (marked "not for production"), every norm value is pending review, the goldens are not re-recorded, and no project has been signed. The kernel is mature as software (tested, deterministic, bilingual); it is not yet certified as engineering.

### 1.4 What remains experimental
Research-derived calculations (1.2), the elevated-strip model (only a clearance parameter, no columns or bracing: SIM-26), the 3D of non-rectangular roofs (2D only), the economics beyond the client's figures, the O&M plan with its gaps, mixed plants with a roof and a ground layout (done 2026-11-30, little exercised), and the PV flow through a project of a real building (never run).

### 1.5 What the simulations found (SIM-PV-01, 2026-11-30)
14 findings and 1 later bug. Fixed: the text-mode CLI crash (SIM-22), 72 hours reported as a year (SIM-23, critical), the missing wind finding for ground structures (SIM-24 note; its `wind_proxy` rename waits on a golden), the feasibility flag with an open major (SIM-28), the transformer against the generation (SIM-27 warning), infinite ratios that are not JSON (SIM-36). **Open:** the generation is absent from the board, cables, short circuit and single-line (SIM-27 rest, PV-18); a not-sized cable leaves no BOQ line and no statement (SIM-29); computed shading is hidden by the typical loss (SIM-30); generic document names (SIM-31); documents not rendered unless asked (SIM-32); a missing catalogue blocks all documents (SIM-34); no model of a raised strip (SIM-26); structural, grounding and lightning verification of an elevated structure (SIM-25, SIM-33).

## 2. Remaining PV scope

Each item: the engineering capability, its Harness status, its class, its ID and what blocks it. "Needs" lists the person-supplied inputs.

### 2.1 Inputs and site data (procedure activities A1 to A4)
| # | Capability | Harness status | Class | ID | Needs |
|---|---|---|---|---|---|
| 1 | Survey intake: roof dimensional plan, topographic plan, obstacles with heights, horizon profile as inputs of layout and shading | Roof DXF with plane outlines read (no heights, no horizon); no topographic input | Critical Path | PRC-04, PV-28, SIM-30 | **[OD]** DXF convention for heights and obstacles |
| 2 | Real weather and site data of a project | Designed PVGIS step exists outside the pipeline; a year-length check exists | Critical Path | PVX-08 (done), SIM-23 (done) | Network step run by a person; typical-year source accepted |
| 3 | Requirements specification and assumption register with owners | Missing | Professional Grade | PRC-02 | None |
| 4 | Host-structure assessment inputs for roofs (capacity per area, point loads), roof zoning, waterproofing | Missing | Critical Path (rooftop) | PRC-06, PV-26 | **[OD]** who assesses the host structure |
| 5 | Geotechnical data model (borings, SPT/CPT, resistivity, corrosivity, test piles) | Missing | Critical Path (ground) | PRC-05 | Geotechnical reports |
| 6 | Interconnection study (voltage rise, hosting, short circuit with plant, anti-islanding, reactive power, protection settings) | Missing | Critical Path (for LV grid-tied) | PRC-10, PV-18 | **[OD]** regime and the distributor's technical conditions |

### 2.2 Electrical design (A5)
| # | Capability | Status | Class | ID | Needs |
|---|---|---|---|---|---|
| 7 | Generation as a line of the plant's electrical system: inverter AC feeders in the board, cables, short circuit with the PV contribution, selectivity, single-line | Warning only (transformer against generation) | Critical Path | PV-18, SIM-27 | **[OD]** design decision on the load-list representation |
| 8 | DC cable beyond the 4-10 mm2 table, parallel conductors, string length from the layout | Table-limited; typed length; nothing sized on long runs | Critical Path | PV-29, SIM-29 | Maker cable data; **[OD]** standard |
| 9 | DC protections: isolator, surge protection, residual-current device, rapid shutdown, combiner | Fuse window and notes only | Critical Path | PV-30, DGM-05, DGM-06 | **[OD]** standard (IEC 62548 / AEA 90364-7-712 as text); the open fuse-factor conflict |
| 10 | AC side of the plant beyond one feeder per inverter: collection, transformer for the plant, metering | Partial | Professional Grade | PV-29, PRC-10 | Interconnection conditions |
| 11 | Monitoring and SCADA design (points list, weather station, communications) | Missing | Professional Grade | proposal | None |
| 12 | Self-consumption against a load profile | Missing | Professional Grade | PV-19 | **[OD]** load profile from the client |
| 13 | Economic feasibility beyond the lifetime formulas: export tariff, financing, tax, sensitivity, P50/P90 | Formulas only | Nice to Have | PV-22 | **[OD]** which terms |
| 14 | Shading: ground obstacles, horizon profile, applied flag | Roof-only, hidden by the typical loss | Professional Grade | SIM-30, PV-14, PV-31 | Item 1 |
| 15 | Equipment library to cover real projects (modules, inverters, structures, cables, protections) with datasheets | About 85 records, gaps flagged | Professional Grade | PV-12, AUD-03, AUD-04, PVX-10 | **[OD]** supplier data; mapping of the reference files |
| 16 | Medium-voltage connection | Not started | **Deferred** | PV-25 | Owner decision |

### 2.3 Structures, wind, foundations (A6, A8)
| # | Capability | Status | Class | ID | Needs |
|---|---|---|---|---|---|
| 17 | Wind loads table for the structure supplier and the host structure, with the module rating check | Calculations exist [RD]; coefficients are inputs; rating check missing | Critical Path | WND-02, WND-03, WND-10 | **[OD]** CIRSOC 102 / EN 1991-1-4 / ASCE 7 as text; the coefficients and the method |
| 18 | Ballast and stability for roofs and ground | Implemented [RD] | Production Ready (verify) | WND-06, WND-05 | **[OD]** factors from the standard |
| 19 | Foundations for ground (piles, footings) with real soil data | Pull-out, short pile and footing implemented [RD]; cohesive soil, long piles, groups missing | Professional Grade | WND-07, PRC-05 | Geotechnical data, **[OD]** standard |
| 20 | Structural verification of the mounting structure (combinations, members, connections, deflection) | Mostly the supplier's calculation; Harness has the statics only | Professional Grade | WND-08, PRC-08 | **[OD]** which structural codes; whether the supplier design is reviewed or replaced |
| 21 | Elevated structure special case (wind tunnel decision, dynamics, thermal, columns and bracing) | Partial [RD] | Deferred until the owner picks the project types | WND-09, SIM-25, SIM-26 | **[OD]** |
| 22 | The architecture decision of the structural split (ADR) | Built, ADR missing | Professional Grade | WND-04, WND-15 | Owner acceptance |

### 2.4 Earthing, lightning, safety (A7, A9, HSE)
| # | Capability | Status | Class | ID | Needs |
|---|---|---|---|---|---|
| 23 | Earthing: bonding sections, electrode, touch and step check on the real layout | Bonding and screening [RD]; real-layout check missing | Critical Path | PV-17, WND-12, SIM-33 | Soil resistivity; **[OD]** standard |
| 24 | Lightning risk assessment and LPS integration | Risk and rolling sphere [RD]; array bonding rules missing | Professional Grade | WND-11 | **[OD]** IEC 62305 / IRAM; the air-termination rule for arrays |
| 25 | Work at height, fall protection, rescue, fire access, rapid shutdown, environmental plan | Missing | Professional Grade | WND-14, PRC-09 | **[OD]** company rules |
| 26 | The O&M plan complete (string checks, spare parts, safety procedures, response times) | Partial [RD] | Professional Grade | PV-33, PV-23 | **[OD]** guides as text |

### 2.5 Documents, drawings, process (A11 to A16)
| # | Capability | Status | Class | ID | Needs |
|---|---|---|---|---|---|
| 27 | Document hygiene: issued names, formats asked by default, optional catalogue, PV cable lines or an explicit gap statement | Open | Critical Path | SIM-31, SIM-32, SIM-34, SIM-29 | None |
| 28 | PV drawings complete for IFC: DC and AC cable routes, combiner and inverter details, structure and foundation drawings, earthing and lightning drawings | Layout, stringing, cabling, SLD, detail; others missing | Critical Path | PVX-12, PVX-05, PV-13 | **[OD]** symbol geometry (DGM-03) |
| 29 | Specification and datasheet packages for procurement (modules, inverters, structure, cables) | Memoranda and BOQ lines; no technical specification | Critical Path | PV-32, PRC-11 | None |
| 30 | Procurement evaluation (bid comparison, vendor document review, inspection plans) | Missing | Professional Grade | PRC-11 | None |
| 31 | Commissioning procedures and records (IEC 62446-1 style), performance test, utility acceptance | Missing | Critical Path | PV-24, PRC-12 | **[OD]** IEC 62446-1 as text |
| 32 | Handover dossier: as-built, manuals, O&M, spare parts, warranty register | Missing | Professional Grade | PRC-13 | None |
| 33 | Process level: lifecycle with gates, risk and assumption registers, change control, RFIs, document register | Missing | Professional Grade | PRC-01, PRC-02, PRC-03 | **[OD]** the procedure review |
| 34 | 3D and CAD: the SolidCraft path for structure, part library and coordination; paused FreeCAD kept | SolidCraft adapter not started | Professional Grade | CAD-02, PRC-14, PV-13 | None |
| 35 | Roof non-rectangular 3D and hips, mixed-plant extras, part library completion, web viewer, alternatives comparison | Partial | Nice to Have | PV-34, PVX-03, PVX-09, PVX-10, PVX-11 | Equipment data |

### 2.6 Verification and release (Production Ready)
| # | Capability | Status | Class | ID | Needs |
|---|---|---|---|---|---|
| 36 | A person verifies every norm value and research-derived constant used by PV (about 64 PV, structure and lightning records plus the PV equipment and data) against the standards | Not started | Production Ready | PRC-15, WND-01, NORM-01, AUD-03 | **[OD]** the standards and the owner's time |
| 37 | Goldens re-recorded after the verification; gate fully green | Waits | Production Ready | NORM-01 | Item 36 |
| 38 | A pilot project signed by the engineer of record, issued in production mode | Never done | Production Ready | proposal | Items above; a real or realistic project |
| 39 | Production-mode release flow | Exists | Production Ready | existing | After 36 to 38 |

### 2.7 Deferred or later
Medium-voltage connection (PV-25, deferred by the owner); storage, trackers, bifacial and floating systems (PRC-17, Nice to Have/Deferred); a second discipline served by the platform (FDA-20, architecture decision; not required for PV, which lives inside the electrical pipeline today; the `renewables` discipline module of REC-06 waits for it).

## 3. Minimum viable professional PV package

### 3.1 The scope envelope proposed
To start producing real projects soon, narrow the envelope **[OD to confirm]**:
- **Types:** low-voltage grid-tied **rooftop** (low-rise) and **ground-mounted** fixed-tilt plants, up to a size the owner sets (the connection stays in low voltage: no medium voltage).
- **Out of the first envelope:** high-rise rooftops, elevated structures, trackers, storage, bifacial, floating, mixed plants as a design target (they work but are not exercised), non-rectangular roof 3D, off-grid.
- **Region:** Argentina, with AEA 90364-7-712 / IEC 62548 as the reference for the DC system and CIRSOC 102 / EN 1991-1-4 / ASCE 7 for wind **[OD]**.
- **Structure:** the mounting structure's structural design stays with the supplier **[EP: usual practice]**; the company verifies and passes the loads (wind table, ballast, anchors) and checks the host structure or foundations. The Harness's role: loads, ballast, module check, documentation.

### 3.2 What cannot wait (without these there is no signed project)
1. Site data in (items 1, 2): obstacles with heights, horizon, roof and soil data.
2. The generation inside the electrical system and the interconnection basis (items 6, 7): feeders, short circuit, single-line of the whole plant.
3. A complete DC side (items 8, 9): sized cables or an explicit statement, protections per the standard.
4. Wind and structural loads with the module check and verified inputs (items 17, 18, 36 for the used values).
5. Earthing and lightning of the plant with verified criteria (items 23, 24, 36).
6. Document hygiene and the procurement package: names, formats, cable lines, specifications (items 27, 29).
7. Drawings for IFC (item 28).
8. Commissioning records (item 31).
9. The verification of the values actually used and the pilot signature (items 36, 38).

### 3.3 What can wait
Economics beyond the client's figures (13), self-consumption (12) unless the client asks, the part library completion, web viewer, alternatives comparison (35), the O&M plan gaps for the first project (26: a manufacturer-based plan is enough at first), the SolidCraft adapter (34: the issued deliverables are 2D; 3D is for coordination), the process-level registers (33: managed outside the Harness at first, with the plan to bring them in), dynamics, elevated structures, high-rise (21), medium voltage, and everything in 2.7.

### 3.4 What the owner must supply, whatever the code does
The standards as text (or the extracted tables), the decisions on the envelope, the wind method, the structural scope and the DC protection rules, the soil and survey data of the first project, supplier data, and the time to verify the research-derived values. Most of the Critical Path depends on this, not only on development.

## 4. Dependency analysis: PV-specific against shared work

| Group | What it holds | PV-specific? | Blocks PV complete? |
|---|---|---|---|
| **PV** | Layout, strings, yield, DC cable, PV protections, PV drawings and documents, equipment records, O&M, economics | Yes | Yes (items 1, 7 to 15, 27 to 29) |
| **Electrical (shared)** | The generation in the board, short circuit, selectivity, single-line symbols, interconnection study, SCADA | Shared with every electrical project | Yes: PV cannot be declared complete while the plant's electrical system ignores the generation (items 6, 7, 10) |
| **Structures (shared)** | Wind action, stability, ballast, foundations, thermal movement, member and connection design | Shared (roofs, canopies, signs, equipment platforms) | Wind loads, ballast and the module check: yes (items 17 to 20). The full structural design of the mounting system: no, if the supplier designs it |
| **Lightning and earthing (shared)** | Risk, rolling sphere, touch and step, electrodes, bonding | Shared with buildings | Yes for earthing and the lightning basis (items 23, 24) |
| **Geotechnical and civil (shared, not started)** | Soil data model, foundations design, drainage, roads | Shared with ground projects | Soil data model: yes for ground (item 5). Drainage, roads: no, they are civil design |
| **Governance** | Verification campaign, norm records, goldens, review and sign-off, the lifecycle and registers | Platform | Verification and goldens: yes (items 36, 37). Lifecycle and registers: Professional Grade, not blocking the first project |
| **CAD (shared)** | SolidCraft adapter, part library, drawings from models | Shared | No for the first project: the 2D drawings are the issued deliverables; yes for Professional Grade (3D coordination) |
| **HSE (shared, not started)** | Hazards, work at height, rescue, fire access, environmental plan | Shared | A basic package is needed for Professional Grade (item 25); not blocking a first small project if the company's HSE process covers it |
| **Interconnection (shared)** | Utility conditions, voltage rise, protection settings, grid code | Shared with every generator | Yes for grid-tied LV (item 6) |
| **Procurement and commissioning (shared)** | Bid evaluation, vendor review, test records, handover | Shared | Commissioning records: yes (item 31). Bid evaluation, handover dossier: Professional Grade |
| **Platform (multi-discipline, FDA-20)** | Serving more than one discipline | Platform | No: PV lives in the electrical pipeline today |

**Truly required before PV is declared substantially complete:** the electrical connection of the generation and the interconnection basis, the DC side with its protections, the wind and ballast loads with verified inputs, earthing and lightning, site data intake, the document and drawing package, commissioning records, and the verification and pilot of Production Ready. Everything else is professional polish or later scope.

## 5. Proposed completion roadmap

Ordered by what unblocks real projects. Value: H high, M medium, L low. Effort is relative: S small (days of work), M medium, L large (several steps). "Owner" means the item needs the owner before or during development.

### Step 0. Owner decisions and inputs (no code)
| Item | Reason | Dependency | Value | Class |
|---|---|---|---|---|
| Review and approve `PHOTOVOLTAIC_ENGINEERING_PROCEDURE.md` and this plan | Fix the process and the roadmap | None | H | Critical Path |
| Confirm the scope envelope (3.1) | Decide what "complete" means | Review | H | Critical Path |
| Supply the standards as text or tables: wind (CIRSOC 102, EN 1991-1-4, ASCE 7), DC system (IEC 62548 or AEA 90364-7-712), IEC 62305, IEC 62446-1, the DC fuse-factor decision (DGM-05) | Unblocks about half of the Critical Path | None | H | Critical Path (WND-01, DGM-05, DGM-06, PV-24, PV-30) |
| Decide the wind method for each project type and the structural scope with the supplier | Decides what is calculated and what is reviewed | Standards | H | Critical Path (WND-03) |
| Decide the representation of the generation in the electrical system (PV-18) | Needed to build the connection | None | H | Critical Path |
| Provide the data of the first pilot project (survey, soil, utility conditions) | A real test | None | H | Production Ready |

### Step 1. Hygiene and inputs (small, high value, no norm values)
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| SIM-31, SIM-32, SIM-34, SIM-29 | Documents named, delivered and complete or explicit; one catalogue gap must not block the rest | None | H / S | Critical Path |
| SIM-30 | Applied flag for the shading and ground obstacles input | Step 0 decision on the DXF convention | M / S | Professional Grade |
| PRC-04 and PV-28 (site data intake: obstacles with heights, horizon) | The layout and shading need real site data | DXF convention | H / M | Critical Path |

### Step 2. Connect the generation to the electrical system
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| PV-18 and the rest of SIM-27: inverter feeders, short-circuit contribution, selectivity, plant single-line | The plant must exist in the electrical engineering | Step 0 decision | H / M | Critical Path |
| PRC-10 interconnection basis: voltage rise, hosting check, protection settings table, anti-islanding and reactive power as inputs from the utility | The grid connection is a deliverable | Utility conditions | H / M | Critical Path |

### Step 3. Complete the DC side
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| PV-29: cable sections above 10 mm2, parallel conductors, length from the layout | Real strings need real cables | Maker data | H / M | Critical Path |
| PV-30: isolator, SPD, residual-current device, rapid shutdown, combiner | DC protection per the standard | DC standard | H / M | Critical Path |
| PV-13 and PVX-12 (symbols, details): drawings of DC and AC cable routes, combiner, details | IFC drawings | DGM-03 symbol geometry | M / M | Critical Path |

### Step 4. Loads, structure, earthing, lightning with verified inputs
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| WND-10 module rating check; WND-13 notes; SIM-24 rename of the warning | Close the wind chain for the supplier and the module | Coefficients and rating from the data sheet | H / S | Critical Path |
| WND-02, WND-03, WND-06 values replaced with the verified standard values | The wind loads become real | Step 0 standards | H / M | Critical Path |
| WND-12 and PV-17: touch and step on the real layout, electrode design, bonding rules | Earthing is a deliverable | Soil data, standard | H / M | Critical Path |
| WND-11: lightning risk with the IEC tables and the array bonding rule | LPS decision | IEC 62305 text | M / M | Professional Grade |
| PRC-05 and WND-07: soil data model and the foundation checks with real soil | Ground projects | Geotechnical reports | M / M | Critical Path (ground) |
| PRC-06 and PV-26: host-structure and roof zoning inputs, wind and ballast for roofs | Rooftop projects | Host assessment | H / M | Critical Path (rooftop) |

### Step 5. Procurement and delivery records
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| Specifications and datasheet packages (PV-32 left, PRC-11) | Tender support | None | H / M | Critical Path |
| PV-24 and PRC-12: commissioning procedures and records, performance test | Delivery and acceptance | IEC 62446-1 text | H / M | Critical Path |
| PRC-13: handover dossier; PV-33: O&M plan complete | Close the project | None / guides as text | M / M | Professional Grade |

### Step 6. Professional grade
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| PRC-01, PRC-02, PRC-03: lifecycle, registers, change control | The company's process in the tool | Procedure approved | M / L | Professional Grade |
| PRC-09 and WND-14: HSE basics (work at height, rescue, fire access) | Safety by design | Company rules | M / M | Professional Grade |
| CAD-02 and PRC-14: SolidCraft adapter (structure, part library, coordination) | 3D coordination model | None (decision made) | M / L | Professional Grade |
| PV-19, PV-22 extensions, SIM-26 and the elevated case, PV-34, PVX-09, PVX-10, PVX-11 | Polish and later project types | Owner priorities | L to M | Nice to Have / Deferred |
| WND-04 ADR and WND-15 items | Record the architecture | None | M / S | Professional Grade |

### Step 7. Production ready
| Item | Reason | Dependency | Value / effort | Class |
|---|---|---|---|---|
| PRC-15: verification campaign of every used value by a person; NORM-01 for the norm records | The numbers become authoritative | Standards, owner time | H / L (owner-heavy) | Production Ready |
| Re-record the goldens; gate fully green | The regression baseline is the truth | Verification | H / S | Production Ready |
| Pilot project: run, review by a second engineer, sign and issue in production mode | Prove it with a real project | All Critical Path items | H / M | Production Ready |

## 6. Stop criteria

The criteria are measurable and are **proposals** for the owner to confirm or change. "Envelope" is the scope of 3.1.

### 6.1 PV Engineering Complete
The PV capability covers every activity of the envelope. Complete when **all** hold:
1. **Procedure coverage:** for each activity A1 to A16 of the procedure and each project type of the envelope, every deliverable listed in the procedure's section 7 (phases P1 to P10) is either **produced by the Harness** or **explicitly assigned** to a human process with an interface (a document template or a checklist in the repository). Count of unassigned deliverables: **0**.
2. **Backlog:** the PV, WND, SIM-PV and PRC items of the envelope are all **done, deferred by the owner with a recorded reason, or waiting with a named owner**. Count of Critical Path PV items open and not waiting on the owner: **0**.
3. **Simulation campaign:** at least **5** simulated projects of different shapes (low-rise roof with obstacles, ground 1 MWp, ground on a slope, a roof plus ground plant, a plant with a long string run) run to issue in edit mode with **0** crashes, **0** silent gaps (every missing item produces a finding) and **0** findings left unclassified in the backlog.
4. **Cross-checks:** each calculation (yield, strings, cables, protections, earthing, wind, stability, foundation, lightning) is reproduced by at least **one independent hand calculation** in the tests (a worked example from a source or an independent closed form).
5. **Interfaces:** the generation appears in the board, cables, short-circuit and single-line (item 7), checked by a test on the pilot data.

### 6.2 PV Professional Grade
The workflow is repeatable and professional. Achieved when **all** of 6.1 hold and:
1. **Quality metrics:** coverage of the PV engines, the structures and lightning engines and the PV stages at or above **95 %** (today's floors: PV 98.9 %, structures 97 %, lightning 99 %); complexity baseline not raised; the gate green except the checks that wait on the owner.
2. **Bilingual:** **100 %** of the user-visible texts of PV outputs exist in English and Spanish (a test enumerates them).
3. **Process:** the lifecycle with gates, the registers and the change control (PRC-01 to PRC-03) exist and a project's run records its phase and gate state; the HSE basics (PRC-09) and the procurement and commissioning packs (PRC-11, PRC-12, PRC-13) exist.
4. **Document package:** the issued package of a pilot project has **0** generic names, **0** unrendered documents and **0** documents with an unexplained gap; names follow the project's nomenclature.
5. **3D and drawings:** the IFC drawing set of the procedure (layouts, strings, cable routes, SLD, structure, foundation, earthing, lightning, details) is generated, and the SolidCraft coordination model is built from the same data with a measured volume and bounding box check.
6. **Review:** an independent engineer reviews the pilot package and the findings of the review are recorded as items; 0 open items of class Critical Path.

### 6.3 PV Production Ready
The numbers are authoritative and a project can be signed for construction. Achieved when **all** of 6.2 hold and:
1. **Verified values:** **100 %** of the norm records and research-derived constants that the PV, structures and lightning engines use are **verified by a person** (status `verified` with the clause and edition) or removed from the engines; **0** records `pending review` in those packages (today: 64 records and the constants of the data files, all pending).
2. **Standards register:** every standard used is registered with its edition and the date of the verification; the extracted data cites it.
3. **Goldens:** re-recorded after the verification; the gate runs **61 of 61** (or its successor) with no known failure; CI green on `dev` and `main`.
4. **Pilot:** at least **one real or realistic project** runs in production mode, is reviewed by a second engineer, signed by the engineer of record, approved and issued with all norm records used verified; the manifest shows `signed`.
5. **Traceability:** every number in the issued package traces to an input, an engine version and a norm record (the manifest check passes).
6. **Release:** `main` in production mode, `dev` in edit mode, local and remote synchronised, as the release flow requires.

### 6.4 How the criteria differ
- **Engineering Complete** asks whether the *capability exists* for the envelope (coverage).
- **Professional Grade** asks whether it is *repeatable, reviewed and packaged* like a company's output (quality, process).
- **Production Ready** asks whether the *numbers can be trusted and signed* (verification, goldens, pilot).

## 7. Risks and open questions for the review

1. **The verification is the long pole.** About 64 PV, structure and lightning norm records and the constants behind them must be checked by a person against the standards; none of the three stop criteria can close without it. Ask: who verifies, and when?
2. **The standards must be supplied as text or tables.** Two research rounds could read none of them. Without the texts the engines stay research-derived.
3. **The envelope drives the plan.** Elevated structures, high-rise roofs and medium voltage are far larger than a LV rooftop or ground project. Do you want to include them in "complete" or leave them as the next envelope?
4. **The supplier question.** If the racking supplier's structural design is reviewed and not replaced, the structural scope shrinks to loads, host structure and foundations; if the company designs the structure, WND-08 (member and connection design) becomes Critical Path.
5. **Interconnection depends on the distributor.** Its technical conditions are inputs the Harness cannot guess.
6. **The process layer (PRC-01 to PRC-03) is large** and changes how a project is modelled; whether it is built before or after the first pilot is a decision.
7. **The goldens and the `wind_proxy` rename** wait on the owner's review of the norms.
8. **The numbers of section 6** (5 simulated projects, 95 %, 100 %) are proposals; adjust them.
