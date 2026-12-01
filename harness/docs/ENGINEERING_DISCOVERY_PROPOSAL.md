# Engineering Discovery: a proposal

**Status:** PROPOSAL for the owner's review (2026-11-30). Nothing is implemented, no code or schema was written, the BACKLOG is unchanged. The question this document answers: should *Project Discovery* become a first-class architectural component of the platform, and if so what is it?

**Point of view:** an engineering company at the first meeting with a client. The Harness is described only where it already has a piece of the answer (section 9) and where it falls short.

**Labels:** **[EP]** established engineering practice (the author's description, for the owner to review); **[OD]** a decision, a threshold, a standard or data a person must supply; **[RD]** research-derived, pending verification. Nothing here states a code value.

## 0. Summary

1. **Yes: Discovery should be a first-class component**, placed before every technical discipline. The documents written so far (the PV procedure, the PV completion plan, the fire detection procedure) each *assume* a project type and then run the engineering of that discipline. A real project starts one step earlier, with what the client *has*; the path of the engineering depends on it and is not known in advance.
2. Discovery is not a questionnaire and not a discipline. It is a **reasoning layer over facts**: it keeps what is known about the project (with source and status), applies **rules held as data** to decide which disciplines, studies and deliverables are required, computes **what is missing** for each study, and hands each discipline a **readiness answer** ("you can start", "you can start with these assumptions", "you are blocked by these facts").
3. The central idea in one sentence: **a design quantity is an output of studies, not an input**. "How many PV modules fit on this existing structure" is answered only after the structure's capacity, the wind loads and the foundations are known; Discovery makes that dependency explicit and refuses to skip it.
4. The knowledge lives in the disciplines (each registers its triggers, the facts it needs and the facts it produces); Discovery only routes and tracks. This keeps the disciplines independent, as the discipline contract already requires.
5. The cost is an architectural addition (a fact store, a rules and catalogue format, a pure reasoning engine, one new project state). It needs an ADR and the owner's decision; a staged path (section 11) lets the first stage be data and a pure function only.

## 1. The problem

The engineering process starts with *"what does the client have?"* and only then *"which disciplines are required?"*

| The client says | What the engineering must find out first |
|---|---|
| "I have a vacant parcel of land" | Topography, boundaries, soil, drainage and flooding, access, grid location and utility conditions, shading, environmental and permitting constraints |
| "I have a low-rise roof" | Roof type and condition, structural capacity of the host, waterproofing and warranty, access and lifting, fall protection, existing lightning protection, fire access |
| "I have a high-rise roof" | The same, plus wind at height (probably a wind-tunnel study), vertical logistics, the building manager's constraints, rescue from height, aviation and neighbours |
| "I have an existing elevated structure" | The structure itself: section, material, condition, connections, loads, foundations; the site wind; what may be attached to it; how to work on it safely |

Today the Harness starts later: the guided form (`/init`) asks the supply data of an electrical installation (the earthing scheme and the short-circuit level are mandatory, with no defaults) and a free-text `installation_type`; the discipline is known (`electrical_lv`) and the PV section is optional inside it. There is no layer that says *"with this asset, these disciplines and these facts are needed"*.

## 2. The central example: an existing elevated structure

The owner's example, taken literally: *an existing structure, 6 m high, 134 m long, supports every 4 m, built with UPN sections.*

The first engineering question is **not** "how many modules?". It is *"what information do I need before I can say how many modules can be installed?"* A Discovery pass should produce at least this:

**Consistency check on what is given:** 134 m is not a multiple of 4 m (33.5 bays): the exact support positions are a question, not an assumption.

**Disciplines required (with the reason):**
| Discipline | Why it is required | Trigger |
|---|---|---|
| PV | The goal is generation | goal = generate |
| Structures | An existing structure must be assessed for added load and uplift before anything is attached | asset = existing structure |
| Wind | A tall, long, open structure is wind-governed | height above ground and open exposure |
| Geotechnical / foundations | The supports' foundations carry the new uplift; their data are unknown | existing structure with unknown foundations |
| Lightning | The structure is the highest conductive object around once modules are on it | metallic structure with height |
| Earthing | Bonding of the structure and an electrode system are needed | metallic structure |
| HSE | Work at height, rescue and fall protection | work above a height threshold **[OD]** |
| Civil | Access, foundation works if the assessment asks for them | conditional on the structural result |
| Interconnection | Where and how the energy leaves | goal = generate and export or self-consume |
| Fire detection | Conditional: only if the structure or what is below it is a protected area | conditional |

**Missing information (blocking for the structural assessment):** the exact UPN designation (size and series) and whether the sections are single or paired; steel grade; how members are connected (welded, bolted) and the condition of the connections; the existing loads (self weight of cladding, equipment, anything attached) and how the structure is used; the as-built drawings or a measured survey; the foundation type and data and the soil; evidence of corrosion or damage (a condition survey); orientation and the exact support positions; any dynamic behaviour already observed.
**Missing for the wind study:** the site location (coordinates, terrain category and surroundings), the structure's exposure and the height above ground of the highest edge.
**Missing for the PV design:** the module and the mounting concept, the tilt and orientation allowed, shading, the grid connection point and the utility's conditions, the client's energy goal.
**Missing for safety:** the maintenance access wanted, the rescue strategy, the building or site rules.

**Order of studies (a dependency chain, not a list):**
1. Structure survey and condition assessment (gives the section properties and the condition).
2. Structural capacity of one bay and of the foundation (gives the allowable added dead load and the allowable uplift per support).
3. Wind loading at the site (gives the design wind action).
4. **PV pre-sizing inside the capacity** (the answer to "how many modules": the number is limited by the structure and the wind, then by the electrical and the area).
5. Earthing and lightning for the combined structure.
6. HSE: work at height, rescue, fall protection, maintenance access.
7. Electrical design and interconnection.
8. Documents, drawings, procurement, commissioning.

The PV step is **blocked by steps 1 to 3**: Discovery says so, lists the missing facts, and offers a *conditional* PV pre-sizing only if the owner records explicit assumptions (never silently).

**What the Harness cannot do today in this example:** it has no assessment of an existing steel structure (section properties of a UPN, bending, buckling and connection capacity of an existing frame), no condition survey model, no foundation data model, and the wind and uplift checks (`epc_structures`) are research-derived and need coefficients supplied by a person. Those are capabilities of the Structures discipline that Discovery would *require* and report as missing.

## 3. What Discovery is, and is not

**It is:**
- A **fact store** for the project: every datum with its source and status.
- A **rule base** (data) that maps facts to required disciplines, studies, questions and deliverables.
- A **catalogue** of studies and deliverables with the facts each one needs and produces.
- A **pure reasoning function**: facts + rules + catalogues in, a plan out (the called-function rule of ADR-0038).
- A **process state**: the project is in discovery until the scope is accepted.

**It is not:**
- A fixed questionnaire (the questions follow the answers).
- A place where engineering values are decided (no defaults; an assumption is an explicit, owned, dated record).
- A source of feasibility opinions ("it will fit"): it says what is required to know, not the answer.
- A replacement for the engineer of record: the classification and the scope are proposals the engineer confirms.

## 4. How the system identifies the project type

1. **Open start.** Universal questions, asked in any order, answered in words, with files (photos, plans, spreadsheets, datasheets): *what do you have; where is it; what do you want to achieve; what exists already; what are the constraints (budget, schedule, access, authority).* The owner rule "any file in, read by the model" applies: the model reads the photos and plans and *proposes* facts with their source and confidence; a person confirms.
2. **Asset classification as a set of tags, not one type.** An asset has a **kind** (land, roof, existing structure, building interior, industrial plant, car park, facade, water surface, ...) and **attributes** (low-rise or high-rise by height above ground, steel or concrete, elevated, linear, new or existing, occupied or not). A project may have several assets (a roof plus a parcel; a structure plus a building). The classification is the *result of rules* over the facts, not a field the user selects.
3. **Discriminating questions.** When two readings remain (for example "roof" could mean a concrete slab or a light deck), the engine returns the *one question that separates them* (what is the roof made of?), with who can answer.
4. **Confirmation gate.** The engineer of record confirms the classification; until then it is "proposed". A wrong classification is a revision of facts, not of code.
5. **Learning from cases.** A library of reference scenarios (the four examples of section 1, plus pergola, canopy, carport, industrial shed, data centre) fixes the expected classification and serves as the test oracle for the rules (section 10).

## 5. How the system determines the required disciplines

A **rule** is data with a source and a review status, in the same spirit as the norm records:

```json
{
  "id": "R-ELEVATED-STRUCTURE-WIND",
  "when": {"asset.kind": "existing_structure", "asset.open_exposure": true, "asset.height_above_ground_m": {"gte": "THRESHOLD_TO_DECIDE"}},
  "then": {"require_disciplines": ["wind", "structures", "lightning", "earthing", "hse"], "require_studies": ["wind_loading", "structural_capacity_existing"]},
  "basis": "engineering practice described in the procedure, section 5.4",
  "status": "pending review"
}
```

- Triggers use **facts the project has** (asset kind and attributes, goal, site conditions, building data, who works on it). A threshold is a datum with an owner and a review status **[OD]** (for instance the height from which work-at-height rules or a wind study apply); the proposal never invents it. An unset threshold produces a question, not a guess.
- **Rules compose.** The union of what every matching rule requires is the scope; every inclusion carries *which rule and which fact caused it*, so a person can challenge it.
- **The disciplines register their own triggers** (section 8). Discovery does not hold electrical or structural knowledge; it holds the *routing*.
- **Exclusions are explicit.** A discipline that is not required is recorded with the reason ("not required: no building below"), so that silence never means "forgotten".

## 6. How the system determines the missing information

Each **study** in the catalogue declares the facts it **requires** and the facts it **produces**:

```json
{
  "id": "structural_capacity_existing",
  "discipline": "structures",
  "requires": ["structure.section_designation", "structure.steel_grade", "structure.spans_m", "structure.connection_type", "structure.condition", "loads.existing", "foundation.type", "foundation.capacity_or_investigation"],
  "produces": ["structure.allowable_added_dead_load_per_bay_n", "structure.allowable_uplift_per_support_n"],
  "deliverables": ["structural_assessment_report", "capacity_table"],
  "phase": "P5"
}
```

- **Completeness is a computation:** required facts minus known facts. Each missing fact becomes a **question** with the wording in English and Spanish, *who can answer* (client, surveyor, structural engineer, geotechnical engineer, utility), *how to obtain it* (survey, test, drawing, document) and whether it is **blocking** or **refinable** (the study can start with an assumption and be refined).
- **Fact status:** `given` (by the client), `measured` (by a survey or test), `derived` (computed by a study), `assumed` (a recorded decision of a named person), `unknown` (asked, not answered), `not_applicable` (with a reason). Only `given`, `measured`, `derived` and `assumed` count as known, and an `assumed` fact marks every result built on it.
- **Consistency checks** run on every update (the 134 m against the 4 m bays; a roof height against the number of storeys; units).
- **Facts can contradict.** Two sources that disagree create an open item with both values shown; the engine never picks one.
- **The output is an Information Request List:** a document for the client and the surveyors, grouped by who answers, prioritised by what each answer unblocks.

## 7. How the system determines the required studies and deliverables

- **Studies:** the union of the studies required by the matching rules and by the disciplines' own triggers, ordered by the dependency graph (a study that produces a fact needed by another comes first). The result is a **Study Plan**: study, discipline, inputs missing, predecessors, the owner of the work, the phase.
- **Readiness levels per study:** `blocked` (blocking facts missing), `conditional` (can run with listed assumptions), `ready`, `done`. A study that is `conditional` shows its assumptions in every output.
- **Deliverables:** each study and each phase lists the documents, calculations and drawings it owes (the matrices of the PV and fire procedures, section 7 in each). The union is the **Deliverables Plan**: a document register skeleton with the expected documents, their phase and the study that produces each.
- **The Discovery Report** (the output of the layer, a reviewed document): the asset classification, the discipline scope with reasons and exclusions, the Information Request List, the Study Plan, the Deliverables Plan, the assumption register seeds and the risks. It becomes the basis of the **design basis** document of each discipline.

## 8. How Discovery interacts with the disciplines

Each discipline brings a **manifest** to Discovery. The discipline contract already exists (`config/disciplines/<name>.json`); the manifest would be a new section of it, or a sibling file:

| Part of the manifest | Meaning |
|---|---|
| `triggers` | Rules that say when this discipline is required |
| `studies` | The studies it performs, each with required and produced facts |
| `questions` | The questions it adds for its facts, with who and how |
| `deliverables` | The documents each study owes |
| `ready(project)` | A pure function: given the facts, `ready`, `conditional` with the assumptions, or `blocked` with the facts |

How each area uses it:

| Area | What Discovery asks of it | What it provides back |
|---|---|---|
| **PV** | Is PV in scope? What does it need to start (location, goal, available area or structure capacity, module concept, grid point)? | Capacity needs (the area or structure it may use), loads (dead weight, wind area), the electrical interface |
| **Structures** | Host or existing-structure assessment; mounting structure loads; foundations | Allowable added loads and uplift, support reactions, constraints on layout |
| **Wind** | Site, terrain, exposure, geometry; the method decision | Design wind action, local pressures, the wind-tunnel decision |
| **Lightning** | Geometry, location, existing protection, people at risk | Risk result, protection level, LPS and SPD requirements |
| **Earthing** | Soil resistivity, fault current, metallic extent | Electrode and bonding design, touch and step result |
| **Fire detection** | Is a protected building or area involved? | Zones, devices, interfaces (the FDA discipline) |
| **HSE** | Work at height, access, rescue, fire, environment | Hazard register, fall protection and rescue plans, permits |
| **Civil** | Terrain, drainage, roads, access, foundation works | Grading, drainage, roads, trenches |
| **Geotechnical** | Foundations, earthworks, soil data | Soil parameters, pile and footing recommendations, resistivity |
| **Interconnection** | Goal, power, location, voltage | Utility conditions, scheme, studies, protection settings |

**Cross-discipline dependencies are facts.** "Allowable added dead load per bay" is a fact produced by Structures and consumed by PV. This gives the coordination that ADR-0024 (coordination between disciplines) wants without disciplines importing one another: they exchange *facts* through the store, under the orchestrator.

## 9. What the Harness already has, and what it lacks

| Existing piece | How it relates |
|---|---|
| Guided intake (`/init`, `intake_answers`) and the D24 rule: missing critical supply data are explicit errors, never defaults | The seed of the principle "missing facts are explicit, never defaulted"; Discovery generalises it beyond the supply data |
| Engine input guide: 32 sections, each with `needed_when` and field questions in English and Spanish | A seed of "study requires facts" for the electrical engines; reusable as the first catalogue entries |
| `structure-customer-input` skill (voice of the customer into structured requirements with open questions) | The front end of the fact capture |
| Owner rule "any file in, read by the model" (plans, PDF, spreadsheets, images) | The way photos and drawings of the site become proposed facts with their source and page |
| Findings with severity, evidence and both languages | The form of "missing fact" and "assumption in use" findings |
| Discipline contracts (`config/disciplines/*.json`, isolation, extension points) | The place for the manifests |
| Norm records with `pending review`, rules as data | The pattern for Discovery rules and thresholds |
| The procedures (PV, fire detection) | The source of the first rules, studies and deliverables |
| The simulation method (fictional projects, minutes, a log of gaps) | The way to validate the scenario library |

| Missing | Notes |
|---|---|
| The fact store with status and source as a single source of truth for inputs | Today inputs are JSON documents per engine; ADR-0012 asks for one source per datum |
| The rule base, the study and deliverable catalogues | Data to be written, with the owner |
| The reasoning engine and the plan output | A pure function |
| The project state for discovery and the confirmation gates | A new state before intake |
| Asset classification and the question selection | Rules plus a model-assisted reader |
| The disciplines' manifests | PV, structures, lightning, earthing, fire detection first |
| Capabilities that Discovery will *require* and the Harness lacks: assessment of an existing structure, condition survey, foundation data model, geotechnical, HSE, interconnection, topography | Already listed in the PV completion plan (PRC items) |

## 10. Should it be a first-class component? Options and recommendation

| Option | What it is | Strengths | Weaknesses |
|---|---|---|---|
| **A. Inside each discipline** (status quo) | Each discipline asks its own questions | No new component | A discipline cannot discover that *another* is needed; duplication; the question "what does the client have" has no owner; the elevated-structure case is invisible |
| **B. A pre-step form only** | A longer intake form before the run | Simple | Static: cannot adapt to the answers, does not track what is missing, does not produce a plan, becomes stale |
| **C. First-class Discovery component** | Fact store, rule base, catalogues, a pure reasoning function, a project state, manifests per discipline | Finds disciplines and inputs for any project type; makes dependencies explicit; one place for assumptions; testable with scenarios | A new architectural layer; data to write; needs an ADR and discipline buy-in |

**Recommendation: Option C, in stages.** Reasons:
1. The failure it prevents is real and costly: designing PV on a structure that was never assessed.
2. The pieces exist in embryo (the D24 rule, `needed_when`, the findings, the contracts); the layer generalises them rather than inventing a parallel one.
3. It resolves two open items of the PV completion plan at the root (the site and survey intake, the process registers) instead of one by one, and gives the fire detection discipline the same front end.
4. It keeps the disciplines independent: Discovery only reads their manifests and exchanges facts.

**Architectural consequences (an ADR is needed):**
- A **fact store** becomes the single source of truth of the inputs; the immutable, hashed inputs of the current flow are produced from the confirmed facts at the "design basis" gate.
- A new **project state** (`discovery`) precedes intake in the workflow; the discipline pipelines start only for disciplines in scope.
- The **engine** is a called function (ADR-0038): no files, no clock, no environment.
- The **rule base and catalogues are data** with source and review status (ADR-0012, ADR-0053: research-derived content marked and never authoritative by itself).
- It interacts with the platform's multi-discipline question (FDA-20): Discovery presumes the platform serves several disciplines. The two decisions should be taken together.

## 11. Staging (proposal, nothing started)

| Stage | Content | Output | Depends on |
|---|---|---|---|
| D0 | Data model of facts, rules, studies, questions and deliverables; the format and its schema; the reference scenarios (four to six) written by the owner | A reviewed data specification and the scenario library | Owner review of this proposal |
| D1 | The pure reasoning function and a command line that, given a facts file, prints the classification, the discipline scope, the missing facts and the Study Plan; seeded from the PV, fire detection and electrical procedures | The first Discovery Report as a document | D0 |
| D2 | Manifests of PV, structures, wind, lightning, earthing, fire detection and HSE; the dependency chain of the elevated-structure example working end to end | The example of section 2 reproduced | D1 |
| D3 | Facts captured from files (photos, plans, spreadsheets) by the model with confirmation; adaptive questioning; the Information Request List as a deliverable | The guided front end | D2 |
| D4 | The project state and the gates in the platform; the facts feed the design basis and the inputs; coupling with the lifecycle (PRC-01 to PRC-03) | Discovery inside the project flow | D3, the multi-discipline platform decision |
| D5 | Learning: every simulation and real project adds scenarios and rules; thresholds confirmed by the owner | A growing, verified rule base | continuous |

**Test oracle:** the scenario library. For each scenario the expected asset classification, the discipline set and the key missing facts are fixed by the owner; the engine passes when it reproduces them and *fails loudly* (never defaults) when a threshold or a rule is missing.

## 12. Impact on the existing plans

- **PV completion plan:** Step 0 gains "review Discovery"; Step 1's site data intake (PRC-04) and the registers (PRC-02) are *absorbed* into D0 to D2; the scope envelope of the plan (3.1) becomes a set of scenarios in the library; the elevated-structure case moves from "deferred" to "the first discovery scenario that exposes the capabilities to build" (existing-structure assessment first).
- **PV engineering procedure:** the phases F1/P1 to P2 (requirements, site investigation) become the stage where Discovery runs.
- **Fire detection:** the building and space model (FDA-02) is a discipline fact set; the fire strategy inputs are facts with owners.
- **Structures, lightning and earthing:** their calculations stay; their *entry conditions* become studies with required facts.
- **Backlog (proposals only):** DSC-01 data model and scenario library (Professional Grade); DSC-02 the reasoning function and command line; DSC-03 discipline manifests; DSC-04 file-based fact capture; DSC-05 the project state and gates (needs the platform decision, FDA-20); DSC-06 the Discovery Report and Information Request List documents; DSC-07 the existing-structure assessment capability (Structures; Production Ready values from the standards); DSC-08 the ADR. None is in the BACKLOG; the owner decides.

## 13. Rules the layer must obey (governance)

1. **No engineering value is defaulted.** An unknown fact is a question; an assumption is a record with a name, a date and a reason.
2. **Every inference shows its basis:** the rule, the fact and the source.
3. **Research-derived rules are marked** `Research-Derived, Pending Verification` and never decide alone; thresholds are owner data.
4. **The engineer of record confirms** the classification and the scope; the layer proposes.
5. **Both languages.** Every question, finding and document text exists in English and Spanish.
6. **Client data stays out of the platform repository** (photos, plans, drawings of a real project live in the project's own repository, PRD section 17; see `docs/governance/LOCAL_DIRECTORY_PROPOSAL.md` for the `.local/` folder found on 2026-11-30).
7. **Independence of the disciplines:** they exchange facts, never import each other.
8. **Discovery never concludes feasibility.** It says what is needed to find out.

## 14. Questions for the owner

1. Do you accept Discovery as a first-class component (Option C), staged as D0 to D5, or do you prefer Option A or B?
2. Who owns the rule base and its thresholds (for example the height from which work-at-height and wind studies apply)?
3. Which reference scenarios should be written first (the four of section 1, a pergola or canopy, an industrial shed, a data centre)?
4. Should the facts file replace the per-engine input documents or feed them (a facts-to-inputs step at the design basis gate)?
5. How adaptive should the questioning be: a short list asked by the model, or a form that grows with the answers?
6. Should Discovery be decided together with the multi-discipline platform change (FDA-20)?
7. Is the existing-structure assessment (UPN and steel sections, condition, connections, foundations) in the first envelope of the company's work, and who performs it (in-house or a structural engineer)?
8. Which of the questions to the client are always asked in your practice, and which are asked by the surveyor or the structural engineer instead?
9. Where do the real project materials (photos, plans) live: the project's own repository under `projects/<code>/`?
10. May the first Discovery Report be produced for the real project whose material is in `.local/` once the folder question is decided, as the first test (with your authorisation to read it)?
