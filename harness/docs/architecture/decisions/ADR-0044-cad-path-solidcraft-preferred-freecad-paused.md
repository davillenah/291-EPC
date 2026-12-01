# ADR-0044: CAD path: SolidCraft MCP is the primary path, FreeCAD development paused

Status: accepted (owner decision, 2026-11-30; amended the same day: the evaluation of SolidCraft is finished and it is the primary path). Builds on ADR-0032 (single 2D/3D model with IFC export) and ADR-0042 (one drawing engine, called and parallel).

## Context
The harness exports its 3D models to FreeCAD (`<name>_pv_model_3d_freecad.FCMacro`, the `freecad` skill and MCP server, PVX-07, PV-13 and the part library of PVX-10). The owner has analysed the SolidCraft MCP (a parametric 3D CAD driven through MCP tools) and prefers it as the direction for CAD and 3D work.

## Decision
1. **FreeCAD is paused for new development.** No new FreeCAD-specific feature, export option or check is started. Nothing is removed: the existing FreeCAD functionality, the `.FCMacro` exports and their tests stay, and compatibility is kept.
2. **SolidCraft MCP is the primary CAD path.** The evaluation phase is closed: SolidCraft will be used, and future CAD, 3D, modelling, assembly, geometry and visualization development assumes it as the target platform. No work is spent on deciding whether to use it.
3. **The model stays the source.** The harness models (relational diagram model, PV 3D model, part library) stay the single source of truth (ADR-0012, ADR-0032); an export to SolidCraft would be one more adapter over them, not a second model.
4. **No architecture change is made by this record.** It is a priority and a direction; the adapter itself is a future task that needs its own evaluation and, if it changes a rule, its own ADR.

## Consequences
- The FreeCAD items that are not done (PVX-07 left: checks, STEP and FCStd; the FreeCAD parts of PV-13 and PVX-10) are parked, not cancelled.
- The BACKLOG item CAD-01 records the rule; CAD-02 is the task of building the SolidCraft adapter over the harness models.
