# Architecture decision records

Format: `ADR-NNNN-title.md` with Status, Context, Decision, Consequences. A decision is never edited after acceptance; a new ADR supersedes it.

| ADR | Title | Status |
|---|---|---|
| [0001](ADR-0001-modular-monolith-monorepo.md) | Monorepo with a modular monolith backend | Proposed |
| [0002](ADR-0002-three-kinds-of-management.md) | Three kinds of "management" with three homes | Proposed |
| [0003](ADR-0003-engine-and-claude-layer.md) | Engine as pure libraries, Claude layer as thin packaging | Proposed |
| [0004](ADR-0004-client-visibility.md) | The client sees only deliverables and data | Accepted (already implemented) |
| [0005](ADR-0005-private-material-and-local-folder.md) | Private material lives in an ignored `local/` folder | Proposed |
| [0006](ADR-0006-database-strategy.md) | PostgreSQL for platform state, files for engineering artifacts | Accepted |
| [0007](ADR-0007-desktop-edition-rust.md) | Desktop edition with Rust (Tauri), engine stays in Python | Deferred |
| [0008](ADR-0008-cad-strategy-2d-first.md) | CAD strategy: 2D first with ezdxf and shapely | Accepted |
| [0009](ADR-0009-identity-and-subscriptions.md) | Accounts, organizations (individual and corporate) and tenant isolation | Accepted |
| [0010](ADR-0010-registers-as-platform-data.md) | Management registers are platform data, defined by the methodology | Accepted |
| [0011](ADR-0011-norm-review.md) | Norm review by a dedicated reviewer role | Accepted |
| [0012](ADR-0012-single-source-of-truth.md) | One source of truth per datum | Accepted |
| [0013](ADR-0013-account-types-and-permissions.md) | Account types, a permission matrix and an audit log | Accepted |
| [0014](ADR-0014-sign-in-alias-and-providers.md) | Sign-in with an alias and with external providers | Accepted |
| [0015](ADR-0015-development-master-account.md) | A MASTER account for development only | Accepted |
| [0016](ADR-0016-organizations-own-their-engineering.md) | Organizations do their own engineering; their data is their own | Accepted |
| [0017](ADR-0017-company-registration.md) | A company registers with its own form, an e-mailed code and validation by the team | Accepted |
| [0018](ADR-0018-ai-usage-metering-and-limits.md) | Use of Claude is metered per organization and limited by a monthly allowance | Accepted (design) |
| [0019](ADR-0019-engineering-roadmap.md) | What the engineering area grows into | Accepted (direction) |
| [0020](ADR-0020-plan-canvas.md) | Drawing the routes over the architectural plan | Accepted (direction) |
| [0021](ADR-0021-plan-drawing-editor.md) | Plan-drawing editor: levels, scale, graph, circuits and DXF | Accepted |
| [0022](ADR-0022-engine-split-generated-plugins.md) | Drawing engine split into independent packages; plugins generated from the code | Accepted |
| [0023](ADR-0023-drawing-services-and-standard-solutions.md) | Drawings as services; DXF layer catalog; standard solutions | Accepted (direction) |
| [0024](ADR-0024-coordination-between-disciplines.md) | Coordination between disciplines | Accepted |
| [0025](ADR-0025-architecture-recognition.md) | Architecture recognition as an isolated engine | Accepted |
| [0026](ADR-0026-automatic-circuit-design.md) | Automatic design of circuits and runs | Accepted |
| [0027](ADR-0027-one-engine-per-norm.md) | One engine per norm | Accepted |
| [0028](ADR-0028-norm-selector.md) | Norm selector: generic calculation engines, norms as complete packages, one registry | Proposed |
| [0029](ADR-0029-lighting-engine.md) | Lighting engine | Accepted |
| [0030](ADR-0030-lighting-in-the-platform.md) | Lighting in the platform: backend module and plan-editor integration | Proposed |
| [0031](ADR-0031-receptacles-engine.md) | Receptacles engine and its place in the platform | Accepted |
| [0032](ADR-0032-single-2d-3d-model.md) | One model of the building, versioned as text; the 3D view is drawn from it and IFC is an output | Proposed |
| [0033](ADR-0033-hvac-engine.md) | HVAC engine: the thermal side of the air-conditioning | Accepted |
| [0034](ADR-0034-claude-code-harness.md) | Claude Code harness: the platform driven from Claude Code (commands, MCP tools, roster, no git writes by the loop) | Accepted |
| [0035](ADR-0035-run-modes-production-and-edit.md) | Run modes: production (strict, the default) and edit (norm records not verified do not stop approve and issue; the package is marked not for production) | Accepted |
| [0036](ADR-0036-photovoltaic-engine.md) | Photovoltaic engine: hourly yield and string layout, validated against pvlib, no dependencies | Accepted |
| [0037](ADR-0037-relational-diagram-model.md) | Relational diagram model per board: devices, loads, wires and circuits linked by stable ids; the netlist holds no values; templates plus a builder | Accepted |
| [0038](ADR-0038-engines-are-called-functions.md) | Engines are called, not watching (a set of functions with one entry point): the caller hands over all data, the engine never reads files or environment variables or searches for work; converted one by one, SLD first | Accepted |
| [0039](ADR-0039-engine-errors-and-results.md) | Engine errors and results: one error class per engine built from a stable code with English and Spanish messages, warnings with codes, a generated error catalogue, input checked against the schema at the entry point | Proposed |
| [0040](ADR-0040-single-entry-points-for-drawing-engines.md) | One public entry point for the MLD, the plan, the architecture reader and the PV drawings, with a typed input and the same bytes | Accepted (owner, standing authorization 2026-11-23) |
| [0041](ADR-0041-functional-and-control-schemes.md) | Functional and control schemes drawn from the relational model: a view of it, one drawing function, a ladder layout, symbols from the one symbol engine | Proposed |
| [0042](ADR-0042-one-drawing-engine-called-and-parallel.md) | One drawing engine, called as a function (no self-sourced input, bytes returned) and safe to run in parallel | Accepted |
| [0043](ADR-0043-one-report-engine-called-and-parallel.md) | One report engine, called as a function (bytes returned, text as data) and safe to run in parallel; the calculation engines only calculate | Proposed |
| [0044](ADR-0044-cad-path-solidcraft-preferred-freecad-paused.md) | CAD path: SolidCraft MCP preferred, FreeCAD development paused | Accepted |
| [0045](ADR-0045-engineering-discovery-first-class-component.md) | Engineering Discovery is a first-class component and the entry point of the platform | Proposed (draft, Phase 0) |
| [0046](ADR-0046-fact-register-and-fact-ownership.md) | The fact register is the authoritative home of facts; every fact key has one owner | Proposed (draft, Phase 0) |
| [0047](ADR-0047-register-model-and-single-source-governance.md) | Registers are the primary project state; documents are snapshots; judgement has an authored source | Proposed (draft, Phase 0) |
| [0048](ADR-0048-project-layout-v2-and-transmittal-references.md) | Project layout v2 (12 fixed numbered folders), transmittals as references, revisions in file names | Proposed (draft, Phase 0) |
| [0049](ADR-0049-interface-governance-and-change-propagation.md) | Interfaces between disciplines: ownership, approval and change propagation | Proposed (draft, Phase 0) |
| [0050](ADR-0050-traceable-reproducibility.md) | Every issued file is traceable to its facts, inputs, engine and norm versions | Proposed (draft, Phase 0) |
| [0051](ADR-0051-multi-discipline-platform.md) | The platform serves several disciplines through one discipline interface (resolves FDA-20) | Proposed (draft, Phase 0) |
| [0052](ADR-0052-authority-of-sources.md) | Sources have an authority rank; an explicit owner brief outranks inferred interpretations | Proposed (draft) |
| [0053](ADR-0053-engine-classification-and-single-source-preservation.md) | Classification of the empty engines, `pmo` as a duplicate, and single source of truth preservation (renumbered from the local ADR-0043) | Accepted (owner, 2026-11-29) |
| [0054](ADR-0054-project-definition-tranche-1.md) | Project definition, tranche 1: Definition state, "I do not know", connection type, structural intent (documented, not implemented) | Accepted (owner, 2026-12-02) |
