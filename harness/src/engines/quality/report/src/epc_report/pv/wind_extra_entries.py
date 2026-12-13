"""The foundation checks (W-05 pile pull-out, W-06 short pile under lateral load, W-07 footing pressure) and the thermal movement (W-08) of the wind memorandum, in the fixed layout of the client
standard (PVW-100). Nothing is calculated here: the results are the engine's and the data are the ones the engine document carries in `inputs`. A check whose data the document does not carry has no
entry; the memorandum then keeps its table.
"""
from epc_report.pv import memory_layout as M

T = {
    "crit_sf": ("demand ≤ capacity / safety factor (utilisation ≤ 1)", "demanda ≤ capacidad / coeficiente de seguridad (utilización ≤ 1)"),
    "ok": ("The check holds (utilisation {u}).", "La verificación se cumple (utilización {u})."),
    "no": ("The check does not hold (utilisation {u}).", "La verificación no se cumple (utilización {u})."),
    "no_cap": ("The check does not hold: there is no capacity to compare with.", "La verificación no se cumple: no hay capacidad con la que comparar."),
    "res": ("demand {dem} N; allowable {al} N; utilisation {u}", "demanda {dem} N; admisible {al} N; utilización {u}"),
    "norm": ("no register record for this formula: textbook statics and soil mechanics ({label}, {status}); the soil data and the safety factor are the client's",
             "sin registro normativo para esta fórmula: estática y mecánica de suelos de manual ({label}, {status}); los datos de suelo y el coeficiente de seguridad son del cliente"),
    "w05": ("Foundation: pile pull-out", "Fundación: arranque del pilote"),
    "p_for": ("Q = π·d·L·f_s + W_pile;  allowable = Q / SF", "Q = π·d·L·f_s + W_pilote;  admisible = Q / CS"),
    "p_in": ("d = {d} m; L = {l} m; f_s = {fs} Pa; W_pile = {w} N; SF = {sf}; tension on the support {dem} N", "d = {d} m; L = {l} m; f_s = {fs} Pa; W_pilote = {w} N; CS = {sf}; tracción en el apoyo {dem} N"),
    "p_sub": ("Q = π × {d} × {l} × {fs} + {w} = {q} N;  allowable = {q} / {sf} = {al} N", "Q = π × {d} × {l} × {fs} + {w} = {q} N;  admisible = {q} / {sf} = {al} N"),
    "p_int": ("shaft capacity {shaft} N", "capacidad del fuste {shaft} N"),
    "w06": ("Foundation: short pile under lateral load", "Fundación: pilote corto con carga lateral"),
    "l_for": ("H_u = 0.5·γ·d·L³·K_p / (e + L);  K_p = tan²(45° + φ/2);  allowable = H_u / SF", "H_u = 0,5·γ·d·L³·K_p / (e + L);  K_p = tan²(45° + φ/2);  admisible = H_u / CS"),
    "l_in": ("d = {d} m; L = {l} m; γ = {g} N/m³; φ = {phi}°; e = {e} m; SF = {sf}; lateral demand {dem} N", "d = {d} m; L = {l} m; γ = {g} N/m³; φ = {phi}°; e = {e} m; CS = {sf}; demanda lateral {dem} N"),
    "l_sub": ("H_u = 0.5 × {g} × {d} × ({l})³ × {kp} / ({e} + {l}) = {hu} N;  allowable = {hu} / {sf} = {al} N", "H_u = 0,5 × {g} × {d} × ({l})³ × {kp} / ({e} + {l}) = {hu} N;  admisible = {hu} / {sf} = {al} N"),
    "l_int": ("K_p = {kp}; valid for a short rigid free-head pile in cohesionless soil only", "K_p = {kp}; válido solo para un pilote corto y rígido, de cabeza libre, en suelo sin cohesión"),
    "w07": ("Foundation: footing base pressure", "Fundación: presión en la base de la zapata"),
    "f_res": ("q_max = {qmax} Pa; q_min = {qmin} Pa; allowable {al} Pa", "q_máx = {qmax} Pa; q_mín = {qmin} Pa; admisible {al} Pa"),
    "f_crit": ("q_max ≤ allowable pressure of the soil", "q_máx ≤ presión admisible del suelo"),
    "f_for": ("e = M / V;  if e ≤ B/6: q = V/(B·L)·(1 ± 6·e/B);  else q_max = 2·V / (3·L·(B/2 − e))", "e = M / V;  si e ≤ B/6: q = V/(B·L)·(1 ± 6·e/B);  si no q_máx = 2·V / (3·L·(B/2 − e))"),
    "f_in": ("V = {v} N; M = {m} N·m; B = {b} m; L = {l} m; allowable {al} Pa", "V = {v} N; M = {m} N·m; B = {b} m; L = {l} m; admisible {al} Pa"),
    "f_sub_full": ("e = {m} / {v} = {e} m ≤ B/6;  q_max = {v} / ({b} × {l}) × (1 + 6 × {e} / {b}) = {qmax} Pa", "e = {m} / {v} = {e} m ≤ B/6;  q_máx = {v} / ({b} × {l}) × (1 + 6 × {e} / {b}) = {qmax} Pa"),
    "f_sub_part": ("e = {m} / {v} = {e} m > B/6;  q_max = 2 × {v} / (3 × {l} × ({b}/2 − {e})) = {qmax} Pa", "e = {m} / {v} = {e} m > B/6;  q_máx = 2 × {v} / (3 × {l} × ({b}/2 − {e})) = {qmax} Pa"),
    "f_sub_out": ("e = {m} / {v} = {e} m ≥ B/2: the resultant falls outside the base", "e = {m} / {v} = {e} m ≥ B/2: la resultante cae fuera de la base"),
    "f_int": ("eccentricity {e} m; {contact}", "excentricidad {e} m; {contact}"),
    "full": ("the whole base is in contact", "toda la base está en contacto"), "part": ("part of the base lifts off", "parte de la base se despega"),
    "w08": ("Thermal movement", "Movimiento térmico"),
    "t_res": ("ΔL = {x} mm{joints}", "ΔL = {x} mm{joints}"), "t_joints": ("; expansion joints: {n}", "; juntas de dilatación: {n}"),
    "t_crit": ("none: a movement the joints and the supports must take", "ninguno: es un movimiento que deben absorber las juntas y los apoyos"),
    "t_for": ("ΔL = α·L·ΔT;  joints = ceil(ΔL / movement per joint)", "ΔL = α·L·ΔT;  juntas = techo(ΔL / movimiento por junta)"),
    "t_in": ("material {mat}; α = {a} 1/K; L = {l} m; ΔT = {dt} K{per}", "material {mat}; α = {a} 1/K; L = {l} m; ΔT = {dt} K{per}"), "t_per": ("; movement per joint {x} mm", "; movimiento por junta {x} mm"),
    "t_sub": ("ΔL = {a} × {l} × {dt} × 1000 = {x} mm{tail}", "ΔL = {a} × {l} × {dt} × 1000 = {x} mm{tail}"), "t_tail": (";  joints = ceil({x} / {per}) = {n}", ";  juntas = techo({x} / {per}) = {n}"),
    "t_concl": ("The structure must allow this movement; the joints are not designed here.", "La estructura debe permitir este movimiento; las juntas no se diseñan aquí."),
    "t_norm": ("coefficient of the engine reference data ({label}, {status})", "coeficiente de los datos de referencia del motor ({label}, {status})"),
}


def _t(lang, key, **f):
    s = T[key][0 if lang == "en" else 1]
    return s.format(**f) if f else s


def _verdict(lang, item):
    if item.get("utilisation") is None:
        return _t(lang, "no_cap")
    return _t(lang, "ok" if item["ok"] else "no", u=M.number(item["utilisation"]))


def _check(lang, item, ids, given, keys, evidence, inter, sub):
    """The fields of a demand-against-capacity check; `ids` is (formula key, inputs key)."""
    g = M.number
    f = {k: g(given[src]) for k, src in keys.items()}
    f.update(sf=g(item["safety_factor"]), dem=g(item["demand_n"]), al=g(item["allowable_n"]), u=g(item["utilisation"]) if item["utilisation"] is not None else "-", **inter[1])
    return {"f_result": _t(lang, "res", **f), "f_criterion": _t(lang, "crit_sf"), "f_formula": _t(lang, ids[0]), "f_inputs": _t(lang, ids[1], **f), "f_subst": _t(lang, sub, **f),
            "f_inter": _t(lang, inter[0], **f), "f_evidence": evidence, "f_norm": _t(lang, "norm", label=item["label"], status=item["status"]), "f_concl": _verdict(lang, item)}


def _pile(lang, item, given, evidence):
    given = dict({"pile_weight_n": 0.0}, **given)
    inter = ("p_int", {"shaft": M.number(item["shaft_capacity_n"]), "q": M.number(round(item["shaft_capacity_n"] + item["pile_weight_n"], 2))})
    return _check(lang, item, ("p_for", "p_in"), given, {"d": "diameter_m", "l": "length_m", "fs": "skin_friction_pa", "w": "pile_weight_n"}, evidence, inter, "p_sub")


def _lateral(lang, item, given, evidence):
    inter = ("l_int", {"kp": M.number(item["kp"]), "hu": M.number(item["ultimate_lateral_n"])})
    return _check(lang, item, ("l_for", "l_in"), given, {"d": "diameter_m", "l": "length_m", "g": "unit_weight_n_m3", "phi": "friction_angle_deg", "e": "load_height_m"}, evidence, inter, "l_sub")


def _footing(lang, item, given, evidence):
    g = M.number
    outside = item["resultant_outside_base"]
    f = dict(v=g(given["vertical_n"]), m=g(given["moment_nm"]), b=g(given["width_m"]), l=g(given["length_m"]), al=g(item["allowable_pa"]), e=g(item["eccentricity_m"]),
             qmax="-" if outside else g(item["q_max_pa"]), qmin=g(item["q_min_pa"]))
    sub = "f_sub_out" if outside else ("f_sub_full" if item["full_contact"] else "f_sub_part")
    return {"f_result": _t(lang, "f_res", **f), "f_criterion": _t(lang, "f_crit"), "f_formula": _t(lang, "f_for"), "f_inputs": _t(lang, "f_in", **f), "f_subst": _t(lang, sub, **f),
            "f_inter": _t(lang, "f_int", e=f["e"], contact=_t(lang, "full" if item["full_contact"] else "part")), "f_evidence": evidence,
            "f_norm": _t(lang, "norm", label=item["label"], status=item["status"]), "f_concl": _verdict(lang, item)}


def _thermal(lang, thermal, evidence):
    g = M.number
    run, joints = thermal["expansion"], thermal.get("joints")
    x = g(run["expansion_mm"])
    f = dict(mat=run["material"], a=M.sci(run["alpha_per_k"]), l=g(run["length_m"]), dt=g(run["temperature_swing_k"]), x=x,
             per=_t(lang, "t_per", x=g(joints["movement_per_joint_mm"])) if joints else "")
    tail = _t(lang, "t_tail", x=x, per=g(joints["movement_per_joint_mm"]), n=joints["joints"]) if joints else ""
    return {"f_result": _t(lang, "t_res", x=x, joints=_t(lang, "t_joints", n=joints["joints"]) if joints else ""), "f_criterion": _t(lang, "t_crit"), "f_formula": _t(lang, "t_for"),
            "f_inputs": _t(lang, "t_in", **f), "f_subst": _t(lang, "t_sub", a=f["a"], l=f["l"], dt=f["dt"], x=x, tail=tail), "f_inter": _t(lang, "t_res", x=x, joints=""), "f_evidence": evidence,
            "f_norm": _t(lang, "t_norm", label=run["label"], status=run["status"]), "f_concl": _t(lang, "t_concl")}


CHECKS = (("pile_pullout", "pile", "W-05", "w05", _pile), ("lateral", "lateral", "W-06", "w06", _lateral), ("footing", "footing", "W-07", "w07", _footing))


def _data(doc, key):
    return ((doc.get("inputs") or {}).get("foundation") or {}).get(key)


def written(doc):
    """{foundation check name: entry id} of the checks that have an entry: the engine gave a result and the document carries its data."""
    found = doc["results"].get("foundation") or {}
    return {name: ident for name, key, ident, _, _ in CHECKS if name in found and _data(doc, key) is not None}


def present(doc):
    return list(written(doc).values()) + (["W-08"] if doc["results"].get("thermal") else [])


def blocks(lang, doc, evidence):
    out, found, entries = [], doc["results"].get("foundation") or {}, written(doc)
    for name, key, ident, title, make in CHECKS:
        if name in entries:
            out += M.entry_titled(lang, ident, _t(lang, title), make(lang, found[name], _data(doc, key), evidence))
    thermal = doc["results"].get("thermal")
    if thermal:
        out += M.entry_titled(lang, "W-08", _t(lang, "w08"), _thermal(lang, thermal, evidence))
    return out

