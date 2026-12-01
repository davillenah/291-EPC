# Autonomous status: primary resume document (2026-11-30)

Snapshot, not a tracker. Pending work lives only in `docs/BACKLOG.md` (ADR-0012, ADR-0053). After a context reset read, in order: `CLAUDE.md`, this file, `BACKLOG.md`, `RECOVERY_AUDIT.md`, `ELECTRICAL_ROADMAP_ANALYSIS.md`, `PV_ROADMAP_ANALYSIS.md`. Do not repeat Phase 0.5.

## Gate (2026-11-30, branch `main`, uncommitted work in the tree)
57 of 58 checks pass. The one failure is `harness-tests`: `test_characterization_engines` (SLD DXF hashes of `stage_10` and `stage_12`, and the Windows `\` against `/` path keys). This is the known golden block: goldens never change and wait for NORM-01 (owner). Not a regression of the work in the tree.

## Disciplines
| Discipline | State |
|---|---|
| Electrical LV | MVP done except E2-12 (editor code not in repository, WAITING_FOR_OWNER), E4-02 agent text and Spanish (SPC-01), E4-13 (WAITING_FOR_DATA). Professional Grade (DGM-16, OPT-02, DRW-02, SYM-xx) not started. |
| Photovoltaics | PV-14 and PV-31 shading, PV-20 report and BOQ lines, PV-32 memorandum, PV-22 lifetime economics, PV-23 O&M plan, PV-27 outline planes, PV-15 cables, PV-16 string fuse, PV-17 earthing, PV-21 inverter curve done as Research-Derived, Pending Verification. |
| HVAC, civil, mechanical, fire, instrumentation, others | Empty; on hold by owner decision since 2026-11-09. |
| Shared engines | cost, risk, hse, contracts, commissioning, field, pmo are README-only (REC-04). |

## PAUSED for the engineering-process review (owner, 2026-11-30)
The implementation flow is paused after the wind, structure and lightning package. The owner reviews `docs/PHOTOVOLTAIC_ENGINEERING_PROCEDURE.md` (the real PV engineering process, not the Harness process; section 10 compares it with the Harness; section 10.5 lists PRC-01 to PRC-17 as PROPOSALS, none is in the BACKLOG yet; section 11 lists the questions). After the review the owner decides whether the Harness needs adjustments before PV development continues. Do not resume PV implementation or add the PRC items until the owner says so. A second document waits for review: `docs/PV_COMPLETION_PLAN.md` (what is left before PV is substantially complete, a minimum professional scope, the roadmap and the measurable stop criteria for Engineering Complete, Professional Grade and Production Ready); it changes neither the code nor the BACKLOG. Two more proposals wait for the owner (architecture; nothing implemented, BACKLOG unchanged): `docs/ENGINEERING_DISCOVERY_PROPOSAL.md` (a first-class Project Discovery layer before the disciplines: facts, rules as data, studies, readiness; recommended in stages D0 to D5; needs an ADR and is linked to FDA-20) and `docs/governance/LOCAL_DIRECTORY_PROPOSAL.md` (`.local/` is untracked and NOT ignored, holds 26 files of probable client data, and already makes the gate check `ignored-sources` fail; until the owner decides, commits name their paths and never use a broad add).

## Fire detection (owner, 2026-11-30; started during the PV procedure review)
New discipline work: `fire_protection`, fire DETECTION only (suppression later, separate). Done: research (`governance/RESEARCH_FIRE_DETECTION.md`, no primary standard readable), the procedure `docs/FIRE_DETECTION_ENGINEERING_PROCEDURE.md` (for the owner's review), the engine `epc_fire_detection` (Research-Derived, Pending Verification) and the backlog items FDA-00 to FDA-19 (prefix `FDA`). FDA-02 (spaces model) and FDA-03 (a self-contained 5-stage pipeline with a command line) done 2026-11-30; the platform does not yet serve a second discipline (FDA-20, WAITING_FOR_OWNER, architecture). FDA-11 first version done (cause-and-effect matrix and interface list, stage 5 of the pipeline). Next executable: FDA-07 (layouts on plans), FDA-15 (commissioning records), FDA-12 (zoning rules); most values wait on FDA-05 (standards as text). PV development stays paused for the review of its procedure.

## Owner priority (2026-11-30)
Photovoltaics is the primary focus. Order after OPT-16: PV-32, PV-22, PV-23, PV-27, PV-13, PVX-03, PVX-09, PVX-10, PVX-11. PV-25 (medium voltage connection) and prerequisites whose only purpose is MV are DEFERRED until the owner decides. Do not spend effort on PV-18, PV-19, PV-24, PV-26, PV-28, PV-30 (waiting).

## Simulation SIM-PV-01 (2026-11-30, `tmp/sim_pv_01`, report and log there)
Characterization run of an elevated PV strip (134 x 1.5 m, 6 m): 12 stages ok, 30 files, issued in edit mode. 14 items found: SIM-22 to SIM-35 in the BACKLOG. SIM-23 done (a series shorter than a year is no longer reported as annual). SIM-22 and SIM-24 done (the `wind_proxy` rename waits for the owner: golden). SIM-28 and the SIM-27 warning done. Executable next: SIM-29, SIM-30, SIM-31, SIM-32, SIM-34.

## Architecture direction (owner, 2026-11-30, ADR-0044, CAD-01)
FreeCAD is PAUSED for new development (nothing removed, compatibility kept). SolidCraft MCP is the PRIMARY CAD and 3D path (the evaluation is closed; it will be used): new CAD, 3D, modelling, assembly, geometry and visualization work targets it (CAD-02 builds the adapter). PV-25 stays deferred.

## Wind, structure and lightning (2026-11-30, implemented as Research-Derived, Pending Verification)
Owner instruction: research is not the end. Record: `RESEARCH_PV_WIND_STRUCTURE.md` (section 8). Two new engines, `epc_structures` (wind, stability, foundations, thermal) and `epc_lightning` (lightning, touch and step, electrodes), with a wind and a lightning memorandum produced from `engine_inputs.pv.structure` and `.lightning`. Every constant says what it rests on; the client's inputs are never defaulted. WND-01 to WND-14 updated, WND-15 lists what is left (verification by a person first). SIM-27 warning done.

## Waiting
- WAITING_FOR_OWNER: NORM-01, PLG-01, E2-12, AUD-03, PV-18, PV-28, PVX-05, ARQ/TRZ raster items vs INP-01, items 1 to 5 of section 7 of `RECOVERY_AUDIT.md`.
- WAITING_FOR_STANDARD: PV-30 (isolator, surge protection, RCD, rapid shutdown), PV-24, PV-26.
- WAITING_FOR_DATA: PV-12, PV-19, E4-13.

## Executable next (no owner input)
1. PV-14 and PV-31 done for roof planes with obstacle heights (WAITING_FOR_OWNER: the height in the roof DXF).
2. PV-20 and PV-32 done (report DC sections, BOQ cable lines, own memorandum; the RFQ is built from the BOQ lines); PV-22 done for the lifetime economics. PV-23 and PV-27 done in part (gaps PV-33 WAITING_FOR_STANDARD, PV-34 executable, its 2D plans done). PV-13 checked: what is left is WAITING_FOR_DATA. PVX-03 done in part (roof + ground layout in one plant). Next: the SIM-PV-01 executable items (SIM-27 warning first), then the owner's order PVX-09, PVX-10, PVX-11; PV-34 when those diminish.
3. Shared: DGM-16 and OPT-02 (engines as called functions), then DRW-02. Drawing changes need the owner's golden review at each step, so only non-drawing parts proceed.
4. Drawing purity (DRW-02): the baseline only falls by removing a use, not by moving it to a CLI adapter; the next real step needs the owner's golden review. OPT-16 in progress (examples: pv, hvac, boq, rfq, transformer_sizing, datasheets, expr, arrays, select, changes, terminal_blocks, design_basis, descriptive_report, walls, dims, cutlist, voltage_drop, grounding, lighting, receptacles, sld, aea90364; one small change per remaining engine). Next executable: PV-32 pieces without data, then the Electrical Professional Grade items that do not change drawing bytes (ILU, TOM, E3-10, E4-05).

## Risks
- Large uncommitted tree (about 110 paths). No git write happens unless the owner closes a thread (standing release authorization).
- Every research-derived value stays `pending review`; none enters an engine as authoritative.
- Directive conflicts with owner rules (autonomous commits, Haiku research agents outside the roster, `ai_runtime.json` name and second source): see `RECOVERY_AUDIT.md` section 7; the owner rules win.

## Discovery-centric platform program (owner, 2026-11-30)
The owner accepted the sequence of `DISCOVERY_PLATFORM_IMPLEMENTATION_PROGRAM.md` (Phase 0, 1, 2, 3, 4a, 4b, 5, 6, 7) and authorized autonomous work under one rule: a decision already set by an accepted ADR, the approved roadmap, the implementation program or the approved validation exercises is authoritative and is not asked again. Escalate only when: an ADR must be accepted or rejected; a roadmap decision conflicts with an existing ADR; a change alters user-visible behaviour, existing outputs or goldens, invalidates the baseline, or removes or breaks an existing capability; or two product directions are equally valid. Preservation is absolute: additive only, version 1 of the project layout stays the default until Phase 7.
- **Phase 0:** done as drafts in `docs/governance/phase_0/` and the ADR drafts 0045 to 0051 (Proposed, acceptance open).
- **Baseline:** commit `761df7a`, tag `baseline-pre-discovery-2026-11-30`, branch `baseline/pre-discovery` (not pushed). The literal gate of that commit was 58 of 61 (the checks that read tracked files exposed `file-names` and `complexity`); fixed on top in `25bdcb2`, `a208d80` and `229feb4` with behaviour identical (four reference fingerprints, about 70,000 comparison cases). Details in `phase_0/BASELINE_SNAPSHOT.md`.
- **Phase 1 preparation (no production behaviour):** DSC-01 to DSC-05 and the scenario assets of DSC-15 are drafted as data in `config/discovery/` (schemas, vocabulary, 106-key fact catalogue, thresholds all `owner_pending`, 64 rules, 29 studies and calculations, 49 deliverables, six scenarios) with the test `tests/unit/test_discovery_assets.py`. Items are in the BACKLOG section "Discovery-centric platform program". Next: DSC-06 needs the owner's answers to OD-01 to OD-07 and OD-10 (`phase_0/OWNER_DECISIONS.md`).
- **The `harness-tests` failure is not one test.** After the fixes of 2026-11-30 it is the golden characterization (3 entries, NORM-01) and `test_typed_modules` (mypy is not installed in the local venv; CI has it). Anything else failing there is a new defect.
- **Do not run two gates at once:** they collide on plugin validation. The ratchet checks (`file-names`, `complexity`) read tracked files only, so run them after committing new files.
