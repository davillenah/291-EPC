"""The shading and irradiation section of the PV calculation memorandum (PV-17): the loss by shading of the abacus and the irradiation by orientation of the disk, both read from `result["charts"]`.

Nothing is calculated here: a value is read from the engine result, or it is written 'not available'. The plant orientation is matched to the nearest cell of the disk (a reading, not an interpolation).
"""
from epc_report.pv import memory_layout as M
from epc_report.pv.figures import abacus_figure, disk_figure
from epc_report.pv.texts import tr

T = {
    "none": ("none: a shading loss figure of the site", "ninguno: es una cifra de pérdida por sombras del sitio"),
    "s_sub": ("not available: the engine adds the hourly shaded share; it does not return the cell by cell sum", "no disponible: el motor suma la parte sombreada hora a hora; no devuelve la suma celda por celda"),
    "s_inter": ("horizon points given: {n}; loss {loss} %", "puntos de horizonte dados: {n}; pérdida {loss} %"),
    "s_concl": ("Not verified: a loss of {loss} % is applied to the energy of the array. It comes from the horizon the client gave; with no horizon given there is no shading loss to report.",
                "No verificado: se aplica una pérdida de {loss} % a la energía del arreglo. Sale del horizonte que dio el cliente; sin horizonte dado no hay pérdida por sombras que informar."),
    "d_sub": ("not available: the engine returns the grid of annual irradiation, not the sum of each cell", "no disponible: el motor devuelve la grilla de irradiación anual, no la suma de cada celda"),
    "d_inter": ("grid of tilt {t0} to {t1} degrees; best orientation: tilt {bt}, azimuth {ba}", "grilla de inclinación de {t0} a {t1} grados; mejor orientación: inclinación {bt}, azimut {ba}"),
    "d_concl": ("Not verified: the share is for information; the orientation of the plant is the one of the run's input data.", "No verificado: la proporción es informativa; la orientación de la planta es la de los datos de entrada de la corrida."),
    "d_concl_chosen": ("Not verified: the share is for information; the client gave no orientation, the program chose it.",
                       "No verificado: la proporción es informativa; el cliente no dio la orientación, la eligió el programa."),
    "norm": ("no standard clause: irradiation model of the engine (Research-Derived, Pending Verification, pending review)", "sin cláusula normativa: modelo de irradiación del motor (Research-Derived, Pending Verification, pending review)"),
}


def _t(lang, key, **f):
    s = T[key][0 if lang == "en" else 1]
    return s.format(**f) if f else s


def _values(lang, result, criterion, formula, data, sub, inter, concl):
    return {"f_result": result, "f_criterion": criterion, "f_formula": formula, "f_inputs": data, "f_subst": sub, "f_inter": inter, "f_evidence": tr(lang, "dccable_evidence"), "f_norm": _t(lang, "norm"), "f_concl": concl}


def _nearest(values, wanted):
    return min(range(len(values)), key=lambda i: abs(values[i] - wanted))


def _shade(lang, abacus):
    pts = len(abacus.get("profile") or [])
    data = tr(lang, "horizon_pts", n=pts) if pts else tr(lang, "no_horizon")
    result = tr(lang, "shade_result", loss=abacus["loss_pct"], tilt=abacus["tilt_deg"], az=abacus["azimuth_deg"])
    loss = abacus["loss_pct"]
    return M.entry(lang, "C-14", "c_shade", _values(lang, result, _t(lang, "none"), tr(lang, "shade_formula"), data, _t(lang, "s_sub"), _t(lang, "s_inter", n=pts, loss=loss), _t(lang, "s_concl", loss=loss)))


def _disk(lang, disk, spec, chosen=False):
    best, tilts = disk["best"], disk["tilt_deg"]
    result = tr(lang, "disk_best", tilt=best["tilt_deg"], az=best["azimuth_deg"], kwh=best["kwh_m2"])
    if isinstance(spec, dict) and spec.get("tilt_deg") is not None and spec.get("azimuth_deg") is not None:
        i, j = _nearest(tilts, spec["tilt_deg"]), _nearest(disk["azimuth_deg"], spec["azimuth_deg"] % 360)
        result += "; " + tr(lang, "disk_plant", tilt=tilts[i], az=disk["azimuth_deg"][j], pct=disk["pct"][i][j])
    data = tr(lang, "disk_data", t0=tilts[0], t1=tilts[-1], hours=disk["hours"])
    inter = _t(lang, "d_inter", t0=tilts[0], t1=tilts[-1], bt=best["tilt_deg"], ba=best["azimuth_deg"])
    return M.entry(lang, "C-15", "c_disk", _values(lang, result, tr(lang, "disk_crit"), tr(lang, "disk_formula"), data, _t(lang, "d_sub"), inter, _t(lang, "d_concl_chosen" if chosen else "d_concl")))


def shading_blocks(lang, result, specs):
    """The blocks of the section; empty when the engine result carries no charts (the section is then left out, not invented)."""
    charts = result.get("charts") or {}
    if not charts.get("abacus") or not charts.get("disk"):
        return []
    first = next(iter(specs.values()), None)
    return ([{"type": "h", "text": tr(lang, "h_shade")}, {"type": "p", "text": tr(lang, "l_shade")}] + _shade(lang, charts["abacus"]) + ([abacus_figure(lang, charts["abacus"])] if charts["abacus"].get("cells") else [])
            + _disk(lang, charts["disk"], first, result.get("orientation_chosen")) + [disk_figure(lang, charts["disk"])] + [{"type": "p", "text": tr(lang, "t_shade")}])
