"""`run_pipeline`: the 12 stages over a project folder, recorded by the pipeline itself (the only writer of `ssot/`, `runs/`, `deliverables/`).

The role must be allowed to `start_run` (RACI: the orchestrator). The workflow is walked to `running` first and to `draft_ready` after a
complete, healthy run. Every number in the result is a stage result produced by an engine call inside the pipeline.
"""
import json

from disciplines.electrical_lv import pipeline
from disciplines.electrical_lv import resume as RS
from disciplines.electrical_lv.run_mode import default_mode
from disciplines.electrical_lv.intake.building import BuildingError, derive_all
from disciplines.electrical_lv.stages import STAGES, PipelineContext
from disciplines.electrical_lv.store import MODES, RUNS_DIR, ProjectStore, StoreError, check_run_id
from epc_platform.api import flow
from epc_platform.api.access import actor_of, existing_project, open_log
from epc_platform.api.envelope import ApiError, api_call, ok
from epc_platform.audit import AuditTrail
from epc_platform.permissions import may_trigger
from epc_platform.workflow import Workflow


def _trail(log, clock, run_id, rng):
    try:
        trail = AuditTrail(log, clock, rng=rng, run_id=check_run_id(run_id) if run_id else None)
    except StoreError as exc:
        raise ApiError("invalid_arguments", str(exc)) from exc
    if run_id is None:
        trail.new_run_id()
    return trail


def _check_objects(loads, engine_inputs):
    for name, value in (("loads", loads), ("engine_inputs", engine_inputs)):
        if value is not None and not isinstance(value, dict):
            raise ApiError("invalid_arguments", f"{name} must be an object")


def _check_stop_after(stop_after):
    """`invalid_arguments` (not a failed run) when `stop_after` is not a stage number."""
    last = len(pipeline.STAGES)
    if stop_after is not None and (not isinstance(stop_after, int) or isinstance(stop_after, bool) or not 1 <= stop_after <= last):
        raise ApiError("invalid_arguments", f"stop_after must be a stage number 1..{last}, got {stop_after!r} / stop_after debe ser un número de etapa 1..{last}, se recibió {stop_after!r}")


def _authorise(trail, actor, root):
    if may_trigger(actor["role"], "start_run"):
        return
    reason = f"{actor['role']} may not start a run (RACI)"
    trail.record(actor, "run:start", root.name, "denied", {"reason": reason})
    raise ApiError("permission_denied", reason, {"role": actor["role"], "transition": "start_run"})


def _start_detail(stop_after, revision, from_stage):
    return {"stop_after": stop_after, "revision": revision, **({"from_stage": from_stage} if from_stage else {})}


def _fail(trail, actor, name, exc, from_stage):
    """Log the failed run and raise it as an API error: `cannot_resume` when the stages before `from_stage` cannot be reused, else `run_failed`."""
    resume = isinstance(exc, pipeline.ResumeError)
    message = str(exc) if resume else f"{type(exc).__name__}: {exc}"
    trail.record(actor, "run:finish", name, "failed", {"error": message})
    details = {"pipeline_run_id": trail.run_id, **({"from_stage": from_stage} if resume else {})}
    raise ApiError("cannot_resume" if resume else "run_failed", message, details) from exc


def _execute(trail, actor, context, stop_after, clock, from_stage=None):
    name = context.store.root.name
    try:
        result = pipeline.run(context, stop_after=stop_after, run_id=trail.run_id, clock=clock, from_stage=from_stage)
    except Exception as exc:  # the run is reported, not raised
        _fail(trail, actor, name, exc, from_stage)
    trail.record(actor, "run:finish", name, "ok" if result.summary["ok"] else "failed", result.summary)
    return result


def _brief(run):
    """The run without the stage outputs: per stage the status, message, reason and the counts of findings and engine calls."""
    rows = [{"stage": r["stage"], "status": r["status"], "message": r["message"], "reason": r["reason"], "findings": len(r["findings"]),
             "engine_calls": r["engine_calls"]} for r in run["results"]]
    return dict(run, results=rows)


def _prepare(root, who, loads, engine_inputs):
    """The project store and its intake answers, after the argument checks."""
    _check_objects(loads, engine_inputs)
    store = ProjectStore(root)
    answers = store.read_answers()
    if answers is None:
        raise ApiError("no_answers", "the project has no intake answers: create it with init_project")
    return store, answers


def _special(engine_inputs, done):
    """The `special_locations` section the rooms declared in the building make (an explicit section of the caller is refused: it would be given twice)."""
    if not done["special"]:
        return {}
    if "special_locations" in engine_inputs:
        raise ApiError("invalid_arguments", "engine_inputs has both `building` rooms with `special` and `special_locations`: the section is derived from the building")
    return {"special_locations": {"locations": done["special"]}}


def _with_building(loads, engine_inputs, inputs_dir=None):
    """(loads, engine_inputs) after the building section, if any, has been turned into lighting loads and the lighting section of stage 3."""
    if not engine_inputs or "building" not in engine_inputs:
        return loads, engine_inputs
    if not isinstance(loads, dict):
        raise ApiError("invalid_arguments", "the building section adds lighting loads to a load list: give the load list")
    if "lighting" in engine_inputs:
        raise ApiError("invalid_arguments", "engine_inputs has both `building` and `lighting`: the lighting section is derived from the building")
    try:
        done = derive_all(engine_inputs["building"], loads, inputs_dir)
    except BuildingError as exc:
        raise ApiError("invalid_arguments", f"building: {exc}", {"errors": exc.errors}) from exc
    loads = done["loads"]
    circuits = dict(engine_inputs.get("circuits") or {})
    for load_id, options in done["circuits"].items():
        if load_id in circuits:
            raise ApiError("invalid_arguments", f"building: circuit options of {load_id} are given twice (building floor and engine_inputs.circuits)")
        circuits[load_id] = options
    return loads, dict(engine_inputs, lighting=done["lighting"], circuits=circuits, **({"routing": done["routing"]} if done["routing"] else {}), **_special(engine_inputs, done))


def _resume_stage(store, answers, loads, engine_inputs, mode="production"):
    """The first stage that reads something that changed since the last recorded run (RUN-01), or an ApiError `cannot_resume` that says why it cannot be resumed."""
    last = (store.read_state() or {}).get("pipeline_run_id")
    path = store.resolve(check_run_id(last), RUNS_DIR) / RS.FILE if last else None
    if path is None or not path.is_file():
        raise ApiError("cannot_resume", "no recorded run with its input signatures: run the pipeline from the start")
    try:
        return RS.first_stage(json.loads(path.read_text(encoding="utf-8")), RS.signatures(answers, loads, engine_inputs, mode))
    except RS.NothingToResume as exc:
        raise ApiError("cannot_resume", str(exc)) from exc


def _check_mode(mode):
    """The mode of a run: the one asked for, else the default mode (`run_mode.py`); it must be `production` or `edit` (anything else is an invalid argument)."""
    mode = default_mode() if mode is None else mode
    if mode not in MODES:
        raise ApiError("invalid_arguments", f"mode must be one of {', '.join(MODES)}, got {mode!r}")
    return mode


def _mode_answer(mode):
    """{"mode": "edit"} in the answer of a run in edit mode; nothing for production (its answer is what it always was)."""
    return {"mode": mode} if mode != "production" else {}


def _start_stage(store, inputs, from_stage, resume, mode="production"):
    """The stage a run starts from: the given `from_stage`, or with `resume` the first one that reads a changed input; `from_stage` and `resume` together are refused."""
    if not resume:
        return from_stage
    if from_stage is not None:
        raise ApiError("invalid_arguments", "give `from_stage` or `resume`, not both")
    return _resume_stage(store, *inputs, mode)


def _shape_warnings(engine_inputs):
    """AUD-05: the messages about the shape of `engine_inputs` (a section no stage reads is told, not ignored). The run refuses `derived_twice` by itself, so it is left out."""
    from disciplines.electrical_lv.intake import engine_inputs_guide      # imported when used, as the other API modules do with the discipline
    return [problem["message"] for problem in engine_inputs_guide.check(engine_inputs) if problem["code"] != "derived_twice"]


@api_call
def run_pipeline(project_dir, *, loads=None, engine_inputs=None, stop_after=None, run_id=None, clock, actor, revision="R0", detail=True, rng=None, from_stage=None, resume=False, mode=None):
    """Run the pipeline in the project. `loads` and `engine_inputs` are the load list and the extra calculation inputs (see the stage docs).

    `from_stage` N re-runs only stages N.. and reuses the recorded results of the earlier ones when they are still valid (a correction that
    only touches late inputs, such as the bill of quantities or the drawing date, does not repeat the calculation). With `resume` the first stage to re-run is found by comparing the inputs with
    the ones of the last recorded run (see `resume.py`); it cannot be combined with `from_stage`.

    `mode` is `production` (the strict behaviour, a norm record that is not verified keeps the package a draft and blocks approve and issue, D21) or `edit` (ADR-0035: records that are not
    verified do not stop the workflow, and the package, its documents and its transmittal say they were made in edit mode and are not for production). Without one it is the default mode
    (`run_mode.py`: `EPC_RUN_MODE`, else `harness/config/default_run_mode`: `edit` on dev, `production` on main)."""
    root, who = existing_project(project_dir), actor_of(actor)
    log = open_log(root, clock)
    trail = _trail(log, clock, run_id, rng)
    _authorise(trail, who, root)
    store, answers = _prepare(root, who, loads, engine_inputs)
    shape = _shape_warnings(engine_inputs)
    loads, engine_inputs = _with_building(loads, engine_inputs, store.inputs_dir)
    mode = _check_mode(mode)
    _check_stop_after(stop_after)
    from_stage = _start_stage(store, (answers, loads, engine_inputs), from_stage, resume, mode)
    workflow = Workflow(root, log, store)
    flow.enter_running(workflow, who, trail.run_id)
    trail.record(who, "run:start", root.name, "allowed", _start_detail(stop_after, revision, from_stage))
    context = PipelineContext(answers=answers, loads=loads, engine_inputs=engine_inputs, store=store, revision=revision, mode=mode)
    result = _execute(trail, who, context, stop_after, clock, from_stage)
    if result.summary["ok"] and result.summary["stages_run"] == len(STAGES):
        flow.apply(workflow, "finish_run", who, trail.run_id)
    run = result.to_dict()
    return ok({"pipeline_run_id": trail.run_id, "workflow_state": workflow.state, "run": run if detail else _brief(run), "audit": trail.summary(), **_mode_answer(mode)}, shape)
