"""Slice 32 of stage 3 (photovoltaic plant: hourly energy yield and string layout), optional.

The discipline calculates nothing: it hands the `pv` section of `context.engine_inputs` to `epc_pv.run` and returns what comes back.
The section is `{"document": <input document of epc_pv>, "options": {<epc_pv.Options fields>}, "layout": {<input of epc_pv.plan_layout>}}`; `options` and `layout` are optional. `document` carries the site, the
hourly weather, the arrays with their module and inverter data and the typical-value assumptions (nothing is defaulted here). It is the photovoltaic
counterpart of the `lighting` section: the generation side cannot come from the load list, which only holds consumption.

  no `pv` section   the slice is not available and the stage goes on without it (`optional`, see `grouped.py`)
  invalid section   `blocked` with the engine's message in English and Spanish (or the unknown key); the grouped stage adds the `pv:` prefix
  valid section     `ok`: the engine result as it is, one engine call, and one `note` finding per engine warning (draft, D21: the engine's typical values are not confirmed)
  `weather_file`  path inside the project `inputs/` of the PVGIS file written by the data step `epc_pv.weather` (`{"weather", "source"}`); its `weather` replaces the one of `document` and its `source` is stated by one
                    `note` finding (typical year, pending review). The stage never reads the network: PVGIS is asked before the run (landing page or `python -m epc_pv.weather`).
  `roof`          the roof planes (`epc_pv.plan_roof`): the modules are placed on each plane and the arrays of the run are the result (one per plane, so one MPPT never mixes orientations); the plane's tilt and
                    azimuth are optional. Stage 10 draws the roof layout, stringing and cabling plans from it (`pv_drawings.py`). Wind uplift and ballast are not calculated (no wind value in the norm register).
  `roof_dxf`      `{"file": <DXF inside the project inputs>, "setback_m": <margin>}`: the planes of `roof` come from the DXF of the roof (`epc_pv.roofdxf`); `roof` then carries the rest (module size, gap,
                    array, target) and no `planes`.
  `flat_roof`     nothing is known about the roof: it is assumed flat and the harness proposes the structure (`epc_pv.flatroof`): the tilt that gives the most energy from the roof, the frames that fit,
                    their heights, the layout (so stage 10 draws the plans) and a `note` finding that states the assumption. Wind, ballast and fixings are not calculated.
  `layout.fill`   the structure is the site: `layout` carries `"fill": true` (and optional `target_modules` as a cap) and the harness fills the site with as many tables as fit at the chosen tilt
                    (`epc_pv.flatroof` rules): the arrays, strings, inverters and yield follow from the modules that really fit. A `note` finding states the result.
  inverter `"auto"`  (in an array template) the harness picks the catalog inverter whose count gives the DC/AC ratio closest to `dc_ac_ratio` for the modules that fit, and says so in a `note` finding.
  module `"auto"`  (`"auto": true` in the module block of an array template) the harness tries every module of the catalog (and both module orientations on a ground site or flat roof) on the structure and keeps the one
                    with the highest total installed power (`epc_pv.modulepick`), which may be a smaller module that fits more; the alternatives are stated in a `note` finding. `target_kwp` (a power cap) is turned into modules after the pick.
  `isc_max_input_a` null   the data sheet gap stays null: the engine checks the operating input current only and a `note` finding says the short-circuit limit was not checked (never silent).
  `economics`     `{"energy_price": <client price per kWh>, "currency": <text>, "investment": <optional client cost>}`: the saving is the yearly kWh of the engine times the client's price (all the energy is assumed
                    used on site, no export, no degradation, no price escalation); with an investment the simple payback is investment / saving. Every value is the client's own: none is recorded or invented here.
  without tilt or azimuth   the harness chooses them (`epc_pv.orient.optimal`: facing the equator, tilt searched on the weather year) and says so in one `note` finding.
  `structure`, `lightning`   the wind memorandum (`epc_structures`) and the lightning and earthing memorandum (`epc_lightning`) of the structure (WND-05, WND-11, WND-12, research-derived, pending verification): `outputs["wind_memorandum"]`,
                    `outputs["lightning_memorandum"]`, one more engine call each and findings; the wind speed, the net pressure coefficients, the supports, the soil and the risk data are the client's; the table geometry
                    is taken from the ground layout when not given. See `pv_structure.py`
  `dc_cables`     `{"length_m", "ambient_c", "installation", "max_drop_pct"}`: the DC string cable of every array (`epc_pv.size_string_cable`, PV-15, research-derived, pending verification): section, design current, ampacity and drop in
                    `outputs["dc_cables"]`, a note finding and a major finding when no section of the table serves the string; the length, the ambient and the installation are the engineer's. See `pv_dc_cables.py`
  `dc_protection`   `{"module_max_series_fuse_a", "fuse_ratings_a"}` (both optional): the string fuse window, need and rating of every array (`epc_pv.string_fuse`, PV-16, research-derived, pending verification) in
                    `outputs["dc_protection"]` and findings; the isolator, surge protection, residual current device and rapid shutdown are not sized (one note says so). See `pv_dc_protection.py`
  `earthing`      `{"material": "copper"|"aluminium"|"steel", "lightning_protection": bool}` (both optional): the minimum frame bonding conductor (`epc_pv.bonding_conductor`, PV-17, research-derived, pending
                    verification) in `outputs["earthing"]` and a note on the DC functional earth and the bonding of frames, which the harness does not decide. See `pv_earthing.py`
  `om`            `{"intervals_months": {<task>: <months>}, "exclude": [<task>]}`, both optional: the operation and maintenance plan (`epc_pv.om_plan`, PV-23, research-derived, pending verification) in
                    `outputs["om_plan"]` and one note finding; an interval the research did not give stays empty until the client gives it. See `pv_om.py`
  `roof` with `layout`   a mixed plant (PVX-03): the arrays of `document` are the ground arrays (placed by the layout) and the roof planes add theirs; ids must differ.
  with `layout`     the plant layout (`epc_pv.plan_layout`: tables, inverters, station, strings on each table) is added as `outputs["layout"]`, one more engine call, a `major` finding when the
                    tables do not fit the site, and stage 10 draws the layout, stringing and cabling plans and the single-line diagram of the plant from it (`pv_drawings.py`)

The result does not change the load list: the plant generates, the load list consumes. The auxiliary services of the plant are loads as any other.
"""
import copy
import json
from pathlib import Path

from disciplines.electrical_lv.stages import engine_calls as EC
from disciplines.electrical_lv.stages import pv_feeders as PF
from disciplines.electrical_lv.stages.base import Stage, StageInputError, reason

ENGINE = "calculation/pv"
FUNCTION = "epc_pv.run"
LAYOUT_FUNCTION = "epc_pv.plan_layout"
# `problem`: one line of text the person gives (consumption, tariff, the need); the summary prints it, the stage does not read it.
KEYS = ("document", "options", "layout", "weather_file", "roof", "flat_roof", "roof_dxf", "economics", "charts", "problem", "structure", "lightning", "dc_cables", "dc_protection", "earthing", "om")
NOT_PROVIDED = "pv inputs not provided"


BLOCKING_WARNINGS = {"warn_current": "major"}      # a string over the input current of the inverter cannot be built: it blocks approval


def warning_finding(n, run_id, slug, warning):
    """A note-severity finding that states one warning of the engine (text in English and Spanish)."""
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": BLOCKING_WARNINGS.get(warning["code"], "note"), "document": slug, "field": f"warning/{warning['code']}",
            "value": {"en": warning["en"], "es": warning["es"]}, "expected": "reviewed by the engineer of record", "clause": "engine warning",
            "action": "Review the warning or correct the input.", "evidence": [f"engine {FUNCTION}"], "status": "open"}


def wind_finding(n, run_id, slug, front_height_m):
    """A note finding (SIM-24): a ground or flat-roof structure is laid out but its wind loads, ballast, foundations and structure are not calculated (the roof mode says the same with `roof_wind_pending`)."""
    high = f" The lowest module edge is {front_height_m:g} m above the ground: a raised structure is more exposed." if front_height_m and front_height_m >= 2.0 else ""
    en = ("Wind suction and uplift, overturning, ballast, foundations, the structure and its connections are not calculated for this structure: they need the structure data and the wind code, and no wind value is "
          "recorded in the norm register. The layout is a geometric proposal, not a structural design." + high)
    es = ("La succión y el levantamiento por viento, el vuelco, el lastre, las fundaciones, la estructura y sus uniones no se calculan para esta estructura: requieren los datos de la estructura y la norma de viento, y no hay "
          "ningún valor de viento en el registro de normas. La implantación es una propuesta geométrica, no un diseño estructural." + (f" El borde inferior de los módulos está a {front_height_m:g} m del suelo: una estructura elevada está más expuesta." if high else ""))
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": "structure/wind_pending", "value": {"en": en, "es": es},
            "expected": "wind loads and structural verification by the engineer of record", "clause": "SIM-24: not calculated",
            "action": "Verify the structure, the foundations and the ballast for wind with the structure data and the wind code / Verifique la estructura, las fundaciones y el lastre por viento con los datos de la estructura y la norma de viento.",
            "evidence": [f"engine {FUNCTION}", "epc_pv.flatroof structure.not_calculated"], "status": "open"}


def layout_finding(n, run_id, slug, geometry):
    """A major finding: some tables of the plant do not fit the site (the engine says how many)."""
    left = geometry["counts"]["tables_left_out"]
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "major", "document": slug, "field": "layout/fits", "value": f"{left} table(s) left out", "expected": "all tables inside the site",
            "clause": "engine result layout fits", "action": "Enlarge the site, raise the modules per table or reduce the tilt; or confirm the reduced plant with the engineer of record.",
            "evidence": [f"engine {FUNCTION} / {LAYOUT_FUNCTION}"], "status": "open"}


def _check_optional_sections(section):
    """The optional sections (`dc_cables`, `structure`, `lightning`) are checked before the stage uses them: a problem blocks the stage with its reasons."""
    from disciplines.electrical_lv.stages import pv_dc_cables, pv_dc_protection, pv_earthing, pv_om, pv_structure
    problems = pv_dc_cables.check(section["dc_cables"]) if section.get("dc_cables") is not None else []
    problems += pv_dc_protection.check(section["dc_protection"]) if section.get("dc_protection") is not None else []
    problems += pv_earthing.check(section["earthing"]) if section.get("earthing") is not None else []
    problems += pv_om.check(section["om"]) if section.get("om") is not None else []
    for key in pv_structure.KEYS:
        problems += pv_structure.check(section[key], key) if section.get(key) is not None else []
    if problems:
        raise StageInputError(problems)


def _section(context):
    section = (context.engine_inputs or {}).get("pv")
    if section is None:
        return None
    if not isinstance(section, dict) or not isinstance(section.get("document"), (dict, str, bytes)):
        raise StageInputError(["must be an object with `document` (the epc_pv input) and optional `options`"])
    unknown = sorted(set(section) - set(KEYS))
    if unknown:
        raise StageInputError([f"unknown input(s) {', '.join(unknown)}"])
    if not isinstance(section.get("options", {}), dict):
        raise StageInputError(["`options` must be an object"])
    _check_optional_sections(section)
    return section


def _equipment_ids(document, geometry):
    """The ids of the equipment records that match what the layout drew, for the 3D detail: the module format with that outline and, per array, the inverter record of its model (None where the records have none)."""
    from epc_pv import equipment
    fmt = equipment.module_format(geometry["module"]["dimensions_mm"])
    by_model = {r["model"]: r["record"] for r in equipment.inverters()}
    models = {str(a["id"]): (a.get("inverter") or {}).get("model") for a in document.get("arrays", [])}
    return {"module_format": fmt["id"] if fmt else None, "inverter_records": {k: by_model.get(m) for k, m in models.items()}}


def _layout(section, document, result):
    import epc_pv
    try:
        geometry = epc_pv.plan_layout(document, result, section["layout"])
    except epc_pv.PvError as exc:
        raise StageInputError([f"layout: {exc} / {exc.es}"]) from exc
    return dict(geometry, equipment=_equipment_ids(document, geometry))


def _document_of(section):
    doc = section["document"]
    return json.loads(doc) if isinstance(doc, (str, bytes)) else doc


def source_finding(n, run_id, slug, source):
    """A note finding that states where the weather of the run comes from (origin, edition, date, status)."""
    value = f"{source.get('provider')} {source.get('radiation_db')}/{source.get('meteo_db')} {source.get('year_min')}-{source.get('year_max')}, retrieved {source.get('retrieved')}, {source.get('status')}"
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": "weather/source", "value": value, "expected": "weather confirmed by the engineer of record",
            "clause": "data source", "action": "Review the typical year (not a measured year) before relying on the yield.", "evidence": [f"{source.get('citation')}"], "status": "open"}


def _input_file(inputs_dir, name, label):
    """The file `name` inside the project inputs, or raises StageInputError (a path that leaves the inputs folder is refused)."""
    base = Path(inputs_dir).resolve() if inputs_dir else None
    target = (base / name).resolve() if base else None
    if target is None or base not in target.parents or not target.is_file():
        raise StageInputError([f"{label}: `{name}` is not a file inside the project inputs / no es un archivo dentro de las entradas del proyecto"])
    return target


def _refuse_constant(name):
    raise ValueError(f"{name} is not a number")


def _with_weather_file(section, inputs_dir):
    """(section with the weather of the PVGIS file in its document, source) or raises StageInputError; `section` without `weather_file` comes back as it is."""
    name = section.get("weather_file")
    if name is None:
        return section, None
    target = _input_file(inputs_dir, name, "weather_file")
    try:
        data = json.loads(target.read_text(encoding="utf-8"), parse_constant=_refuse_constant)
        document = dict(_document_of(section), weather=data["weather"])
    except (ValueError, KeyError, TypeError) as exc:
        raise StageInputError([f"weather_file: `{name}` is not a PVGIS weather file ({exc}) / no es un archivo de clima de PVGIS"]) from exc
    return dict(section, document=document), data.get("source") or {}


ORIENTATION_KEYS = ("tilt_deg", "azimuth_deg")


def _who_chose(result, findings, given):
    """The result saying that the program chose the orientation of the plant, when it did (the reports say who chose it): an array of the client's section without tilt or azimuth, or the engine's own choice."""
    arrays = (given.get("document") or {}).get("arrays") or []
    chosen = any(a.get("tilt_deg") is None or a.get("azimuth_deg") is None for a in arrays) or any(f["field"] == "orientation/chosen" for f in findings)
    return dict(result, orientation_chosen=True) if chosen else result


def orientation_finding(n, run_id, slug, chosen):
    value = f"tilt {chosen['tilt_deg']:g} deg, azimuth {chosen['azimuth_deg']:g} deg (from north), {chosen['specific_yield_kwh_kwp']:g} kWh/kWp: {chosen['method']}"
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": "orientation/chosen", "value": value, "expected": "reviewed by the engineer of record",
            "clause": "engine proposal", "action": "Confirm the orientation or give the real one (a roof fixes it).", "evidence": ["engine epc_pv.orient.optimal"], "status": "open"}


def _choose_orientation(document, template):
    """The orientation the engine proposes for `document` with `template` as its array (module, inverter, ratio)."""
    import epc_pv.orient
    probe = dict(document, arrays=[dict(template, id="PROBE", tilt_deg=0, azimuth_deg=0, n_modules=1)])
    try:
        return epc_pv.orient.optimal(probe)
    except epc_pv.PvError as exc:
        raise StageInputError([f"orientation: {exc} / {exc.es}"]) from exc


def _fill_planes(roof, document):
    """The orientation the engine chose when some plane lacks tilt or azimuth (the planes are completed in place), else None."""
    planes = [p for p in roof.get("planes", []) if isinstance(p, dict)]
    if not any(k not in p for p in planes for k in ORIENTATION_KEYS):
        return None
    chosen = _choose_orientation(document, roof.get("array") or {})
    for p in planes:
        for k in ORIENTATION_KEYS:
            p.setdefault(k, chosen[k])
    return chosen


def flat_roof_finding(n, run_id, slug, proposal):
    s = proposal["structure"]
    value = (f"{proposal['assumption']}: {s['frames']} frame(s) of {s['modules_per_frame']} module(s) at {proposal['tilt_deg']:g} deg, azimuth {proposal['azimuth_deg']:g} deg, "
             f"heights {s['front_height_m']:g} to {s['rear_height_m']:g} m; not calculated: {s['not_calculated']['en']}")
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": "roof/assumed_flat", "value": value, "expected": "roof data confirmed by the engineer of record",
            "clause": "engine proposal", "action": "Confirm the roof type and give its structure data; the wind and ballast study is pending.", "evidence": ["engine epc_pv.flatroof.propose"], "status": "open"}


def _auto_module(array):
    return isinstance(array, dict) and isinstance(array.get("module"), dict) and bool(array["module"].get("auto"))


def _apply_module(spec, array, row, rows, pmax_key=True):
    """Puts the picked module in `array` and its size in `spec` (the structure input); returns the note warning. A `target_kwp` cap becomes `target_modules` with the picked module."""
    import epc_pv.modulepick as mp
    import epc_pv.orient as orient
    from epc_pv.messages import item
    rec = row["record"]
    array["module"] = mp.block(rec)
    spec["module_dimensions_mm"] = list(rec["dimensions_mm"][:2])
    if "target_kwp" in spec:
        spec["target_modules"] = orient.modules_for_kwp(spec.pop("target_kwp"), float(rec["module"]["pmax_w"]))
    return item("module_auto", model=rec["model"], n=row["modules"], kwp=row["dc_kwp"], table=mp.summary(rows))


def _pick_site_module(document, spec, array, make_spec):
    """The best module row and the alternatives for a site or flat roof `spec` (the `propose` input) whose `array` has an `auto` module: the tilt comes from a first proposal, then every module is counted
    on the structure `make_spec(record, orientation)` gives (for a site, with the table reduced to fit)."""
    import copy
    import epc_pv.flatroof as flatroof
    import epc_pv.modulepick as mp
    site = document["site"]
    altitude = flatroof.lay.solar_altitude_deg(float(site["latitude_deg"]), float(site["longitude_deg"]))
    tilt = flatroof.propose(document, copy.deepcopy(dict(spec, array=array)))["tilt_deg"] if "tilt_deg" not in spec else float(spec["tilt_deg"])

    def count(rec, orientation):
        return flatroof.capacity(make_spec(rec, orientation), tilt, altitude)["modules"]
    return mp.best(count, ("portrait", "landscape"))


def _templates(section):
    """Every array template of the section (arrays of the document, roof, flat roof), as the dicts the engine will read."""
    document = section.get("document")
    arrays = list(document.get("arrays") or []) if isinstance(document, dict) else []
    return [a for a in arrays + [(section.get(k) or {}).get("array") for k in ("roof", "flat_roof")] if isinstance(a, dict)]


MODULE_NUMBERS = ("pmax_w", "voc_v", "vmp_v", "isc_a", "imp_a")


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value == value and abs(value) != float("inf")


def _bad_value(name, value, rule_en, rule_es):
    return f"{name} must be {rule_en} (got {value!r}) / {name} debe ser {rule_es} (se recibió {value!r})"


def _positive(name, value, rule_en="a number greater than 0", rule_es="un número mayor que 0"):
    """The message for a value that is not a number greater than 0, else None."""
    return None if _is_number(value) and value > 0 else _bad_value(name, value, rule_en, rule_es)


def _numbers_to_check(array):
    """(name, value) of each array number that must be greater than 0."""
    name, module = f"array {array.get('id', '?')}", array.get("module")
    own = isinstance(module, dict) and not module.get("auto")
    return [(f"{name} module.{k}", module[k]) for k in MODULE_NUMBERS if own and k in module] + [(f"{name} {k}", array[k]) for k in ("dc_ac_ratio", "n_inverters") if k in array]


def _template_errors(array):
    """The problems of one array template before any pick divides by its numbers: module data, `dc_ac_ratio`, `n_inverters`, `n_modules`."""
    out = [_positive(n, v) for n, v in _numbers_to_check(array)]
    count = array.get("n_modules")
    if "n_modules" in array and not (_is_number(count) and count > 0 and float(count).is_integer()):
        out.append(_bad_value(f"array {array.get('id', '?')} n_modules", count, "a whole number greater than 0", "un número entero mayor que 0"))
    return [m for m in out if m]


def _economics_errors(economics):
    """The problems of the client's economics block: price and investment must be numbers greater than 0."""
    if economics is None:
        return []
    if not isinstance(economics, dict):
        return ["economics must be an object / economics debe ser un objeto"]
    out = [_positive(f"economics.{k}", economics[k]) for k in ("energy_price", "investment") if economics.get(k) is not None]
    if "energy_price" not in economics:
        out.append("economics.energy_price is required / economics.energy_price es obligatorio")
    return [m for m in out if m]


def _asked_modules(section):
    """The modules each array template asked for, by id."""
    return {str(a["id"]): a["n_modules"] for a in _templates(section) if "id" in a and "n_modules" in a}


def _rounded_notes(asked, result):
    """A note per array whose installed modules differ from the modules asked (they go in whole strings)."""
    from epc_pv.messages import item
    return [item("modules_rounded", array=a["id"], asked=int(asked[str(a["id"])]), installed=a["modules"], n_series=a["strings"]["n_series"])
            for a in result["arrays"] if str(a["id"]) in asked and int(asked[str(a["id"])]) != a["modules"]]


def _all_ids(section):
    """The ids of the array templates and of the roof planes."""
    planes = [p for p in (section.get("roof") or {}).get("planes") or [] if isinstance(p, dict)]
    return [str(x["id"]) for x in _templates(section) + planes if "id" in x]


def _duplicate_ids(section):
    """A message per id used twice among the arrays and the roof planes."""
    ids = _all_ids(section)
    return [f"the id {d!r} is used twice (arrays and roof planes need their own id) / el id {d!r} se usa dos veces (arreglos y planos de techo necesitan un id propio)" for d in sorted({i for i in ids if ids.count(i) > 1})]


def check_templates(section):
    """Raises StageInputError (English and Spanish) for an array template with a value that is not a number or not in range, and for two arrays or roof planes with the same id."""
    errors = [e for a in _templates(section) for e in _template_errors(a)] + _economics_errors(section.get("economics")) + _duplicate_ids(section)
    if errors:
        raise StageInputError(errors)


def equipment_finding(n, run_id, slug, warning):
    """A note finding for an equipment assumption of the harness (inverter chosen, short-circuit current assumed)."""
    out = warning_finding(n, run_id, slug, warning)
    return dict(out, clause="engine proposal", action="Confirm the equipment with the engineer of record (pending review).", evidence=["engine epc_pv.catalog"])


def _with_equipment(section):
    """(section whose templates carry a usable inverter block, warnings): a placeholder for `auto` (the final pick needs the module count)."""
    import copy
    import epc_pv.catalog as catalog
    section = copy.deepcopy(section)
    for array in _templates(section):
        if array.get("inverter") == catalog.AUTO:
            array["inverter"] = catalog.with_isc(catalog.inverters()[0])
    return section, []


def _pick_inverters(section, originals):
    """(section whose `auto` arrays carry the catalog inverter that fits their module count, warnings); `originals` are the templates before `_with_equipment`."""
    import epc_pv.catalog as catalog
    from epc_pv.messages import item
    auto = [a for a in originals if a.get("inverter") == catalog.AUTO]
    if not auto:
        return section, []
    ratio = auto[0].get("dc_ac_ratio")
    if ratio is None:
        raise StageInputError(["inverter `auto` needs `dc_ac_ratio` in the array / el inversor `auto` necesita `dc_ac_ratio` en el arreglo"])
    warned, arrays = [], []
    for a in section["document"]["arrays"]:
        modules, pmax = int(a["n_modules"]), float(a["module"]["pmax_w"])
        rec = catalog.pick_inverter(modules, pmax, float(ratio), module=a["module"])
        block, notes = catalog.with_isc(rec), []
        n = max(1, catalog.half_up(modules * pmax / (float(ratio) * block["pac0_w"])))
        warned += notes + [item("inverter_auto", array=a["id"], model=rec["model"], n=n, kwp=round(modules * pmax / 1000.0, 2), ratio=ratio)]
        arrays.append(dict(a, inverter=dict(block, model=rec["model"], auto=True), **({"dc_ac_ratio": ratio} if "dc_ac_ratio" in a else {})))
    return dict(section, document=dict(section["document"], arrays=arrays)), warned


def ground_fill_finding(n, run_id, slug, proposal):
    s = proposal["structure"]
    value = (f"{proposal['assumption']}: {proposal['modules']} module(s) in {s['frames']} table(s) at {proposal['tilt_deg']:g} deg, azimuth {proposal['azimuth_deg']:g} deg; "
             f"the site holds up to {proposal['capacity_modules']} module(s)")
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": "layout/filled", "value": value, "expected": "site and table data confirmed by the engineer of record",
            "clause": "engine proposal", "action": "Confirm the site, the table and the tilt; the plant size is the result of the fill (pending review).", "evidence": ["engine epc_pv.flatroof.propose"], "status": "open"}


def _check_fill_layout(layout, target):
    """The site, table, module size, gaps and the optional `target_modules` of a `fill` layout are checked with the layout rules (names as the person wrote them), in English and Spanish."""
    import epc_pv
    if target is not None and not (_is_number(target) and target >= 1 and float(target).is_integer()):
        raise StageInputError([_bad_value("layout.target_modules", target, "a whole number of at least 1", "un número entero de al menos 1")])
    try:
        epc_pv.check_layout(layout)
    except epc_pv.PvError as exc:
        raise StageInputError([f"layout: {exc} / {exc.es}"]) from exc


def _with_fill(section):
    """(section whose arrays and layout come from filling the site with tables, proposal or None): only for a `layout` with `fill: true`."""
    layout = section.get("layout")
    if not isinstance(layout, dict) or not layout.get("fill"):
        return section, None
    import copy
    import epc_pv
    import epc_pv.flatroof as flatroof
    from epc_pv.messages import item
    document, layout = _document_of(section), copy.deepcopy(layout)
    arrays = document.get("arrays") or []
    if not arrays:
        raise StageInputError(["layout.fill: needs one array with the module and inverter / necesita un arreglo con el módulo y el inversor"])
    target = layout.pop("target_modules", None)
    layout.pop("fill")
    _check_fill_layout(layout, target)
    wanted, picked, array = layout["table"], [], dict(arrays[0])
    try:
        if _auto_module(array):
            def make(rec, o):
                trial = dict(layout, module_dimensions_mm=list(rec["dimensions_mm"][:2]), table=dict(layout["table"], orientation=o))
                return flatroof.spec_from_layout(flatroof.fit_table(trial), array)
            row, rows = _pick_site_module(document, flatroof.spec_from_layout(flatroof.fit_table(layout), array), array, make)
            layout = dict(layout, table=dict(layout["table"], orientation=row["orientation"]))
            picked = [_apply_module(layout, array, row, rows)]
            layout["module_dimensions_mm"] = list(row["record"]["dimensions_mm"][:2])
            target = layout.pop("target_modules", target)
            wanted = layout["table"]
        layout = flatroof.fit_table(layout)
        spec = flatroof.spec_from_layout(layout, array, target)
        proposal = flatroof.propose(document, spec)
        proposal["structure_options"] = flatroof.compare_structures(document, spec)      # the other structures tried on the same site (PVX-09); the person's choice is not changed
    except epc_pv.PvError as exc:
        raise StageInputError([f"layout: {exc} / {exc.es}"]) from exc
    proposal["warnings"] += picked
    if layout["table"] != wanted:
        proposal["warnings"].append(item("table_shrunk", rows=wanted["rows"], per_row=wanted["modules_per_row"], rows_fit=layout["table"]["rows"], per_row_fit=layout["table"]["modules_per_row"]))
    if proposal["modules"] < 1:
        raise StageInputError(["layout.fill: the site holds no table (smaller than one table plus margins) / el predio no admite ninguna mesa (menor que una mesa más los retiros)"])
    array = dict(array, id="A1", name="A1", tilt_deg=proposal["tilt_deg"], azimuth_deg=proposal["azimuth_deg"], n_modules=proposal["modules"])
    return dict(section, document=dict(document, arrays=[array]), layout=layout), proposal


def _with_flat_roof(section):
    """(section with the arrays and layout of the proposed structure, proposal or None)."""
    if section.get("flat_roof") is None:
        return section, None
    import copy
    import epc_pv
    import epc_pv.flatroof as flatroof
    from epc_pv.messages import item
    spec, document = copy.deepcopy(section["flat_roof"]), _document_of(section)
    picked, wanted = [], None
    try:
        flatroof.check(spec)
        wanted = spec["table"]
        if _auto_module(spec.get("array")):
            row, rows = _pick_site_module(document, flatroof.fit_spec(spec), spec["array"], lambda rec, o: flatroof.fit_spec(dict(spec, module_dimensions_mm=list(rec["dimensions_mm"][:2]), table=dict(spec["table"], orientation=o))))
            spec["table"] = dict(spec["table"], orientation=row["orientation"])
            picked = [_apply_module(spec, spec["array"], row, rows)]
        spec = flatroof.fit_spec(spec)
        proposal = flatroof.propose(document, spec)
    except epc_pv.PvError as exc:
        raise StageInputError([f"flat_roof: {exc} / {exc.es}"]) from exc
    proposal["warnings"] += picked
    if spec["table"] != wanted:
        proposal["warnings"].append(item("table_shrunk", rows=wanted["rows"], per_row=wanted["modules_per_row"], rows_fit=spec["table"]["rows"], per_row_fit=spec["table"]["modules_per_row"]))
    if proposal["modules"] < 1:
        need = flatroof.minimum_roof_m(spec)
        raise StageInputError([f"flat_roof: the roof ({spec['width_m']:g} x {spec['length_m']:g} m) holds no frame; with the setback and walkway given it needs at least {need['width_m']:g} x {need['length_m']:g} m for one module "
                               f"/ el techo ({spec['width_m']:g} x {spec['length_m']:g} m) no admite ningún bastidor; con el retiro y el pasillo dados necesita al menos {need['width_m']:g} x {need['length_m']:g} m para un módulo"])
    array = dict(spec["array"], id="A1", name="A1", tilt_deg=proposal["tilt_deg"], azimuth_deg=proposal["azimuth_deg"], n_modules=proposal["modules"])
    return dict(section, document=dict(document, arrays=[array]), layout=proposal["layout"]), proposal


def _dxf_planes(section, inputs_dir):
    """(roof with the planes of the DXF, warnings of the reading); a section without `roof_dxf` comes back as it is."""
    spec = section.get("roof_dxf")
    roof = section.get("roof")
    if spec is None:
        return roof, []
    import epc_pv
    import epc_pv.roofdxf as roofdxf
    if not isinstance(spec, dict) or "file" not in spec or "setback_m" not in spec or not isinstance(roof, dict) or "planes" in roof:
        raise StageInputError(["roof_dxf: needs `file` and `setback_m`, and `roof` without `planes` (module size, gap and array) / necesita `file` y `setback_m`, y `roof` sin `planes` (tamaño del módulo, separación y arreglo)"])
    target = _input_file(inputs_dir, spec["file"], "roof_dxf")
    try:
        read = roofdxf.read(target.read_bytes().decode("utf-8", errors="replace"), spec["setback_m"])
    except epc_pv.PvError as exc:
        raise StageInputError([f"roof_dxf: {exc} / {exc.es}"]) from exc
    return dict(roof, planes=read["planes"]), read["warnings"]


def _mixed_arrays(section, document, result):
    """The arrays of the plant (PVX-03): those of the roof planes; when the section also has a ground `layout`, the arrays of `document` stay (a mixed plant) and the ids must differ."""
    if section.get("layout") is None or not document.get("arrays"):
        return result["arrays"]
    clash = sorted({str(a["id"]) for a in document["arrays"]} & {str(a["id"]) for a in result["arrays"]})
    if clash:
        raise StageInputError([f"a mixed plant needs different array ids on the roof and on the ground: {', '.join(clash)} / una planta mixta necesita ids de arreglo distintos en cubierta y en terreno: {', '.join(clash)}"])
    return list(document["arrays"]) + list(result["arrays"])


def _with_roof(section, inputs_dir=None):
    """(section, roof result or None, orientation chosen or None): the arrays come from the roof planes; tilt and azimuth missing are chosen by the engine."""
    if section.get("roof") is None:
        return section, None, None
    import copy
    import epc_pv
    roof, warned = _dxf_planes(copy.deepcopy(section), inputs_dir)
    document = _document_of(section)
    chosen = _fill_planes(roof, document)
    picked = []
    try:
        if _auto_module(roof.get("array")):
            import epc_pv.modulepick as mp
            count = lambda rec, _o: epc_pv.plan_roof({k: v for k, v in dict(roof, module_dimensions_mm=list(rec["dimensions_mm"][:2])).items() if k != "target_modules"})["counts"]["capacity"]      # noqa: E731
            row, rows = mp.best(count)
            roof = dict(roof, array=dict(roof["array"]))
            picked = [_apply_module(roof, roof["array"], row, rows)]
        result = epc_pv.plan_roof(roof)
    except epc_pv.PvError as exc:
        raise StageInputError([f"roof: {exc} / {exc.es}"]) from exc
    if not result["arrays"]:
        raise StageInputError(["roof: no module fits on the planes (smaller than one module plus the setbacks) / ningún módulo cabe en los planos (menores que un módulo más los retiros)"])
    return dict(section, document=dict(document, arrays=_mixed_arrays(section, document, result))), dict(result, warnings=warned + result["warnings"] + picked), chosen


def _with_orientation(section):
    """Arrays of the document without tilt or azimuth get the engine's choice; (section, chosen or None)."""
    document = _document_of(section)
    arrays = document.get("arrays") or []
    if not arrays or all(k in a for a in arrays for k in ORIENTATION_KEYS):
        return section, None
    chosen = _choose_orientation(document, arrays[0])
    return dict(section, document=dict(document, arrays=[{**chosen_keys(chosen), **a} for a in arrays])), chosen


def chosen_keys(chosen):
    return {k: chosen[k] for k in ORIENTATION_KEYS}


def judged(summary, findings):
    """The technical feasibility after the findings of the run (SIM-28): it is not feasible while a `major` finding is open (a failed foundation or stability check, a layout that does not fit), and the
    open ones are listed. Only what the run itself produced is used: no threshold is invented."""
    majors = sorted({f["field"] for f in findings if f["severity"] == "major"})
    return dict(summary, open_major_findings=majors, feasible=bool(summary["feasible"] and not majors))


def epc_pv_error():
    import epc_pv
    return epc_pv.PvError


def _run(section):
    import epc_pv
    try:
        options = epc_pv.Options(**{**(section.get("options") or {}), "trace": True})                    # the memorandum shows the substitution of the string range
        return epc_pv.run(section["document"], options).as_dict()
    except epc_pv.PvError as exc:
        raise StageInputError([f"{exc} / {exc.es}"]) from exc
    except TypeError as exc:                      # an option the engine does not have
        raise StageInputError([reason(exc)]) from exc


def _trim_to_site(section, result, proposal):
    """(section, result) where the modules of a filled site are whole strings that still fit: strings round the module count up, and one more string can overflow the last table."""
    capacity, array = proposal["capacity_modules"], result["arrays"][0]
    if array["modules"] <= capacity:
        return section, result
    fitted = (capacity // array["strings"]["n_series"]) * array["strings"]["n_series"]
    if fitted < 1:
        n = array["strings"]["n_series"]
        raise StageInputError([f"site fill: one string is {n} module(s) long and the site or roof holds only {capacity} / un string tiene {n} módulo(s) y el predio o techo admite solo {capacity}"])
    arrays = [dict(a, n_modules=fitted) for a in section["document"]["arrays"]]
    section = dict(section, document=dict(section["document"], arrays=arrays))
    return section, _run(section)


def _fixed_plane(section):
    """(tilt, azimuth) of the first fixed array of the document, or None (tracker, no array, or a document still as text)."""
    document = section["document"]
    for array in (document.get("arrays") or []) if isinstance(document, dict) else []:
        if "tilt_deg" in array and "azimuth_deg" in array:
            return float(array["tilt_deg"]), float(array["azimuth_deg"])
    return None


def charts_of(section, result):
    """({"disk": ..., "abacus": ...}, engine calls): the irradiation disk of the site (coarse grid; the drawing refines it) and the shading abacus of the first fixed plane. `charts: false` in the section switches them off;
    a site the sky model cannot read (no weather) gives none, and the rest of the run goes on."""
    import epc_pv
    from epc_pv import abacus, disk
    if section.get("charts") is False:
        return {}, []
    out, calls = {}, []
    try:
        out["disk"] = disk.compute(section["document"], epc_pv.Options(**(section.get("options") or {})))
        calls.append(EC.record_for(ENGINE, "epc_pv.disk.compute"))
        plane = _fixed_plane(section)
        if plane is not None:
            out["abacus"] = abacus.compute(section["document"], plane[0], plane[1], epc_pv.Options(**(section.get("options") or {})))
            calls.append(EC.record_for(ENGINE, "epc_pv.abacus.compute"))
    except epc_pv.PvError:
        return {}, []
    return out, calls


def _proposals(roof, flat):
    """The roof result and the flat roof / site fill proposal as extra outputs."""
    key = "site_fill" if flat is not None and flat["assumption"].startswith("ground") else "flat_roof"
    return {**({"roof": roof} if roof is not None else {}), **({key: flat} if flat is not None else {})}


def _add_inverters_for_current(section, result):
    """(section, result) with the inverters raised for the input current: the calculation is `epc_pv.feasibility.add_inverters_for_current`; this only turns an engine error into a blocked input."""
    import epc_pv
    from epc_pv import feasibility
    try:
        return feasibility.add_inverters_for_current(section, result)
    except epc_pv.PvError as exc:
        raise StageInputError([f"{exc} / {exc.es}"]) from exc


class PvStage(Stage):
    wired = True
    wiring_task = "PV-1"
    optional = True      # without its inputs the grouped stage skips it instead of ending as not_available

    def _prepare(self, context):
        """(section ready for the engine, source, flat roof proposal, roof result, orientation chosen): every step that completes the section before the run."""
        section, source = _with_weather_file(_section(context), context.inputs_dir)
        check_templates(section)
        originals = [dict(a) for a in _templates(section)]
        section, assumed = _with_equipment(section)
        section, flat = _with_flat_roof(section)
        section, fill = _with_fill(section)
        section, roof, chosen = _with_roof(section, context.inputs_dir)
        if roof is None and flat is None and fill is None:
            section, chosen = _with_orientation(section)
        section, picked = _pick_inverters(section, originals)
        return section, source, flat or fill, roof, chosen, assumed + picked

    def _notes(self, context, found, first):
        """The note findings of the steps above, numbered after `first` findings."""
        _, source, flat, _, chosen, equipment = found
        proposal_finding = ground_fill_finding if flat and flat["assumption"].startswith("ground") else flat_roof_finding
        make = [(flat, proposal_finding), (chosen, orientation_finding), (source, source_finding)]
        out = []
        for value, fn in make:
            out += [fn(first + len(out) + 1, context.pipeline_run_id, self.spec.slug, value)] if value else []
        return out + [equipment_finding(first + len(out) + k, context.pipeline_run_id, self.spec.slug, w) for k, w in enumerate(equipment, start=1)]

    @staticmethod
    def _ground_only(document, result):
        """(document, result) with only the arrays the layout places: the arrays of the roof planes of a mixed plant (PVX-03) are left out."""
        roof_ids = {str(a["id"]) for a in (result.get("roof") or {}).get("arrays", [])}
        if not roof_ids:
            return document, result
        return (dict(document, arrays=[a for a in document["arrays"] if str(a["id"]) not in roof_ids]),
                dict(result, arrays=[a for a in result["arrays"] if str(a["id"]) not in roof_ids]))

    def _with_layout(self, context, section, result, state):
        """(result, warnings, calls, findings) with the plant layout added when the section has one."""
        warnings, calls, findings = state
        if section.get("layout") is None:
            return result, warnings, calls, findings
        document, ground = self._ground_only(_document_of(section), result)
        geometry = _layout(section, document, ground)
        findings = findings + ([layout_finding(1, context.pipeline_run_id, self.spec.slug, geometry)] if not geometry["fits"] else [])
        return dict(result, layout=geometry), warnings + geometry["warnings"], calls + [EC.record_for(ENGINE, LAYOUT_FUNCTION)], findings

    def _with_wind(self, context, section, result, findings):
        """The wind note of a ground or flat-roof structure (SIM-24); a roof plant has its own `roof_wind_pending` warning."""
        if not result.get("layout") or section.get("structure") is not None:       # with a wind memorandum the note is replaced by its findings
            return findings
        height = (section.get("layout") or {}).get("front_clearance_m")
        return findings + [wind_finding(len(findings) + 1, context.pipeline_run_id, self.spec.slug, height if isinstance(height, (int, float)) else None)]

    def _with_structure(self, context, section, result, findings, calls):
        """The wind memorandum of `structure` and the lightning memorandum of `lightning` (WND-05, WND-11, WND-12, research-derived, pending verification); unchanged without them."""
        from disciplines.electrical_lv.stages import pv_structure, structural_status as SS
        try:
            docs, extra, used = pv_structure.compute(SS.without_structure(context.profile, section), result, context.pipeline_run_id, self.spec.slug, len(findings) + 1)
        except ValueError as exc:                       # the engines' errors are ValueError with an `es` text
            raise StageInputError([f"{exc} / {getattr(exc, 'es', '')}".rstrip(" /")]) from exc
        return dict(result, **docs), findings + SS.adapt(context.profile, extra), calls + used

    def _with_dc_cables(self, context, section, result, findings, calls):
        """The DC string cables when the section gives `dc_cables` (PV-15, research-derived, pending verification); the result, findings and calls unchanged otherwise."""
        from disciplines.electrical_lv.stages import pv_dc_cables
        try:
            rows, extra, used = pv_dc_cables.compute(section, result, context.pipeline_run_id, self.spec.slug, len(findings) + 1)
        except epc_pv_error() as exc:
            raise StageInputError([f"{exc} / {exc.es}"]) from exc
        return (dict(result, dc_cables=rows) if rows else result), findings + extra, calls + used

    def _with_dc_protection(self, context, section, result, findings, calls):
        """The string fuse window and the research notes when the section gives `dc_protection` (PV-16, research-derived, pending verification); unchanged otherwise."""
        from disciplines.electrical_lv.stages import pv_dc_protection
        try:
            rows, extra, used = pv_dc_protection.compute(section, result, context.pipeline_run_id, self.spec.slug, len(findings) + 1)
        except epc_pv_error() as exc:
            raise StageInputError([f"{exc} / {exc.es}"]) from exc
        return (dict(result, dc_protection=rows) if rows else result), findings + extra, calls + used

    def _with_earthing(self, context, section, result, findings, calls):
        """The frame bonding conductor and the research notes when the section gives `earthing` (PV-17, research-derived, pending verification); unchanged otherwise."""
        from disciplines.electrical_lv.stages import pv_earthing
        try:
            rows, extra, used = pv_earthing.compute(section, context.pipeline_run_id, self.spec.slug, len(findings) + 1)
        except epc_pv_error() as exc:
            raise StageInputError([f"{exc} / {exc.es}"]) from exc
        return (dict(result, earthing=rows[0]) if rows else result), findings + extra, calls + used

    def _with_om_plan(self, context, section, result, findings, calls):
        """The O&M plan when the section gives `om` (PV-23, research-derived, pending verification); unchanged otherwise."""
        from disciplines.electrical_lv.stages import pv_om
        try:
            plan, extra, used = pv_om.compute(section, context.pipeline_run_id, self.spec.slug, len(findings) + 1)
        except epc_pv_error() as exc:
            raise StageInputError([f"{exc} / {exc.es}"]) from exc
        return (dict(result, om_plan=plan) if plan else result), findings + extra, calls + used

    def execute(self, context):
        if _section(context) is None:
            return self.result("not_available", message=NOT_PROVIDED, reason="no_pv_inputs")
        found = self._prepare(context)
        section, _, flat, roof, _, _ = found
        asked = _asked_modules(section)
        result = _run(section)
        section, result = _add_inverters_for_current(section, result)
        if flat is not None:
            section, result = _trim_to_site(section, result, flat)
        result = dict(result, **_proposals(roof, flat))
        warnings, calls, findings = list(result["warnings"]) + (roof or flat or {"warnings": []})["warnings"], [EC.record_for(ENGINE, FUNCTION)], []
        warnings += _rounded_notes(asked, result)
        calls += [EC.record_for(ENGINE, "epc_pv.plan_roof")] if roof is not None else []
        result, warnings, calls, findings = self._with_layout(context, section, result, (warnings, calls, findings))
        findings += self._notes(context, found, len(findings))
        findings += [warning_finding(len(findings) + n, context.pipeline_run_id, self.spec.slug, w) for n, w in enumerate(warnings, start=1)]
        result, findings, calls = self._with_dc_cables(context, section, result, findings, calls)
        result, findings, calls = self._with_dc_protection(context, section, result, findings, calls)
        result, findings, calls = self._with_earthing(context, section, result, findings, calls)
        result, findings, calls = self._with_om_plan(context, section, result, findings, calls)
        result, findings, calls = self._with_structure(context, section, result, findings, calls)
        findings = self._with_wind(context, section, result, findings)
        totals, counts = result["totals"], result["counts"]
        from epc_pv import feasibility
        result = dict(result, technical_feasibility=feasibility.technical_summary(result, section.get("economics")))
        result = dict(result, technical_feasibility=judged(result["technical_feasibility"], findings))
        result = dict(result, inputs_used={k: copy.deepcopy(section["document"][k]) for k in ("site", "arrays") if k in section["document"]})   # what the engine ran with (module and inverter chosen), without the weather: the reports read it
        result = _who_chose(result, findings, _section(context))
        charts, chart_calls = charts_of(section, result)
        result, calls = dict(result, charts=charts) if charts else result, calls + chart_calls
        context.engine_cache[PF.CACHE_KEY] = result
        return self.result("ok", outputs=result, findings=findings, engine_calls=calls,
                           message=f"{counts['arrays']} array(s), {counts['inverters']} inverter(s), {counts['modules']} module(s), "
                                   f"{totals['dc_kwp']} kWp DC, {totals['ac_kw']} kW AC (draft)")
