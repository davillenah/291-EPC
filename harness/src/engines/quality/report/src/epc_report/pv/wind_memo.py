"""The wind calculation memorandum of the PV structure (PVW-100, STR-01): the engine document (`epc_structures.wind_memorandum`) as a report in English or Spanish, every result in the fixed layout
of the client standard (result, criterion, formula, inputs, substitution, intermediate results, evidence, normative reference, conclusion).

Entries: W-01 velocity pressure, W-02 forces on the table, W-03 stability, W-04 dead load, W-05 to W-07 foundation checks and W-08 thermal movement (`wind_extra_entries`). The sensitivity to the
net coefficient follows as a table, and so does a foundation check whose data the document does not carry.
Nothing is calculated here: every number is one the engine returned (its answers carry the inputs and constants, so a reader can repeat each substitution). Research-Derived, Pending Verification.
"""
from typing import Any, Dict, List

from epc_report.core.blocks import table
from epc_report.core.numbers import localize
from epc_report.pv import memory_layout as M
from epc_report.pv import wind_extra_entries as X
from epc_report.pv.evidence_section import blocks as trace_blocks
from epc_report.pv.texts import tr

DECIMALS = 4              # the substitutions of this memorandum must be repeatable: constants such as K_z = 0.9186 and A = 161.5303 m2 keep their four places

T = {
    "title": ("Wind calculation memorandum", "Memoria de cálculo de viento"),
    "h_geom": ("1. Geometry of the table", "1. Geometría de la mesa"),
    "g_rows": (("lowest edge height (m)", "altura del borde inferior (m)"), ("highest edge height (m)", "altura del borde superior (m)"), ("depth along the slope (m)", "profundidad sobre la pendiente (m)"),
               ("length (m)", "largo (m)"), ("tilt (deg)", "inclinación (°)"), ("area (m2)", "área (m²)")),
    "none": ("none: an action on the structure, used by the entries that follow", "ninguno: es una acción sobre la estructura, usada por las entradas siguientes"),
    "w01": ("Velocity pressure", "Presión de velocidad del viento"), "w02": ("Wind forces on the table", "Fuerzas del viento sobre la mesa"), "w03": ("Stability of the structure", "Estabilidad de la estructura"),
    "w04": ("Dead load of the modules", "Carga permanente de los módulos"),
    # W-01
    "q_asce_res": ("q = {q} Pa at {z} m (exposure {exp}, V = {v} m/s)", "q = {q} Pa a {z} m (exposición {exp}, V = {v} m/s)"),
    "q_asce_for": ("q = C_q·K_z·K_zt·K_d·K_e·V²;  K_z = 2.01·(z / z_g)^(2/α)", "q = C_q·K_z·K_zt·K_d·K_e·V²;  K_z = 2,01·(z / z_g)^(2/α)"),
    "q_asce_in": ("V = {v} m/s; z = {z} m (effective {ze} m); exposure {exp}; K_zt = {kzt}; K_d = {kd}; K_e = {ke}", "V = {v} m/s; z = {z} m (efectiva {ze} m); exposición {exp}; K_zt = {kzt}; K_d = {kd}; K_e = {ke}"),
    "q_asce_sub": ("K_z = 2.01 × ({ze} / {zg})^(2/{al}) = {kz};  q = {c} × {kz} × {kzt} × {kd} × {ke} × {v}² = {q} Pa", "K_z = 2,01 × ({ze} / {zg})^(2/{al}) = {kz};  q = {c} × {kz} × {kzt} × {kd} × {ke} × {v}² = {q} Pa"),
    "q_asce_int": ("K_z = {kz}; z_g = {zg} m; α = {al}; C_q = {c}", "K_z = {kz}; z_g = {zg} m; α = {al}; C_q = {c}"),
    "q_en_res": ("q_p = {q} Pa at {z} m (terrain {terr}, v_b = {v} m/s)", "q_p = {q} Pa a {z} m (terreno {terr}, v_b = {v} m/s)"),
    "q_en_for": ("q_p = (1 + k·I_v)·½·ρ·v_m²;  v_m = c_r·c_0·c_dir·c_season·v_b;  c_r = k_r·ln(z / z_0)", "q_p = (1 + k·I_v)·½·ρ·v_m²;  v_m = c_r·c_0·c_dir·c_estación·v_b;  c_r = k_r·ln(z / z_0)"),
    "q_en_in": ("v_b = {v} m/s; z = {z} m (effective {ze} m); terrain {terr}; z_0 = {z0} m; ρ = {rho} kg/m³", "v_b = {v} m/s; z = {z} m (efectiva {ze} m); terreno {terr}; z_0 = {z0} m; ρ = {rho} kg/m³"),
    "q_en_sub": ("c_r = {kr} × ln({ze} / {z0}) = {cr};  v_m = {cr} × {c0} × {cd} × {cs} × {v} = {vm} m/s;  q_p = (1 + {k} × {iv}) × 0.5 × {rho} × {vm}² = {q} Pa", "c_r = {kr} × ln({ze} / {z0}) = {cr};  v_m = {cr} × {c0} × {cd} × {cs} × {v} = {vm} m/s;  q_p = (1 + {k} × {iv}) × 0.5 × {rho} × {vm}² = {q} Pa"),
    "q_en_int": ("k_r = {kr}; c_r = {cr}; v_m = {vm} m/s; I_v = {iv}; q_b = {qb} Pa", "k_r = {kr}; c_r = {cr}; v_m = {vm} m/s; I_v = {iv}; q_b = {qb} Pa"),
    "q_concl": ("Velocity pressure {q} Pa at the highest edge of the table, used in W-02.", "Presión de velocidad de {q} Pa en el borde superior de la mesa, usada en W-02."),
    # W-02
    "f_res": ("Suction: {sn} N normal ({sv} N vertical, {sh} N horizontal); pressure: {pn} N normal ({pv} N vertical, {ph} N horizontal)", "Succión: {sn} N normal ({sv} N vertical, {sh} N horizontal); presión: {pn} N normal ({pv} N vertical, {ph} N horizontal)"),
    "f_for": ("F_n = q·c_p,net·A;  F_v = F_n·cos(tilt);  F_h = F_n·sin(tilt)", "F_n = q·c_p,net·A;  F_v = F_n·cos(inclinación);  F_h = F_n·sin(inclinación)"),
    "f_in": ("q = {q} Pa; net coefficients: pressure {cpp}, suction {cps} (client data); A = {d} m × {l} m; tilt {t}°", "q = {q} Pa; coeficientes netos: presión {cpp}, succión {cps} (dato del cliente); A = {d} m × {l} m; inclinación {t}°"),
    "f_sub": ("suction: F_n = {q} × {cps} × {a} = {sn} N; F_v = {sn} × cos({t}°) = {sv} N; F_h = {sn} × sin({t}°) = {sh} N;  pressure: F_n = {q} × {cpp} × {a} = {pn} N", "succión: F_n = {q} × {cps} × {a} = {sn} N; F_v = {sn} × cos({t}°) = {sv} N; F_h = {sn} × sin({t}°) = {sh} N;  presión: F_n = {q} × {cpp} × {a} = {pn} N"),
    "f_int": ("A = {a} m²; height of the highest edge {hi} m; height of the centre {hc} m", "A = {a} m²; altura del borde superior {hi} m; altura del centro {hc} m"),
    "f_concl": ("The suction case gives the uplift ({sv} N vertical) and the horizontal force ({sh} N) used in W-03.", "El caso de succión da el levantamiento ({sv} N vertical) y la fuerza horizontal ({sh} N) usados en W-03."),
    # W-03
    "s_res": ("overturning: utilisation {uo} ({vo}); sliding: utilisation {us} ({vs}); uplift: utilisation {uu} ({vu}); extra weight needed {ex} kg", "vuelco: utilización {uo} ({vo}); deslizamiento: utilización {us} ({vs}); levantamiento: utilización {uu} ({vu}); peso adicional necesario {ex} kg"),
    "s_crit": ("demand ≤ capacity in each check (utilisation ≤ 1), resisted by {by}", "demanda ≤ capacidad en cada verificación (utilización ≤ 1), resiste por {by}"),
    "s_for": ("M_over = γ_w·(F_h·z + F_v·a);  M_stab = γ_g·W·b;  sliding: γ_w·F_h ≤ μ·(γ_g·W − γ_w·F_v);  uplift: γ_w·F_v ≤ γ_g·W", "M_vuelco = γ_w·(F_h·z + F_v·a);  M_estab = γ_g·W·b;  deslizamiento: γ_w·F_h ≤ μ·(γ_g·W − γ_w·F_v);  levantamiento: γ_w·F_v ≤ γ_g·W"),
    "s_in": ("W = {w} N; γ_g = {gg}; γ_w = {gw}; μ = {mu}; z = {z} m; a = {a} m; b = {b} m; lever of the weight {lw} m; F_h = {fh} N; F_v = {fv} N; supports per line {n} (client data)", "W = {w} N; γ_g = {gg}; γ_w = {gw}; μ = {mu}; z = {z} m; a = {a} m; b = {b} m; brazo del peso {lw} m; F_h = {fh} N; F_v = {fv} N; apoyos por línea {n} (dato del cliente)"),
    "s_sub": ("overturning: {gw} × ({fh} × {z} + {fv} × {a}) = {od} N·m against {gg} × {w} × {lw} = {oc} N·m;  sliding: {gw} × {fh} = {sd} N against {mu} × ({gg} × {w} − {gw} × {fv}), not below 0, = {sc} N;  uplift: {gw} × {fv} = {ud} N against {gg} × {w} = {uc} N",
              "vuelco: {gw} × ({fh} × {z} + {fv} × {a}) = {od} N·m frente a {gg} × {w} × {lw} = {oc} N·m;  deslizamiento: {gw} × {fh} = {sd} N frente a {mu} × ({gg} × {w} − {gw} × {fv}), no menor que 0, = {sc} N;  levantamiento: {gw} × {fv} = {ud} N frente a {gg} × {w} = {uc} N"),
    "s_int": ("extra weight by check: overturning {eo} N, sliding {es} N, uplift {eu} N; tension per support {tn} N, shear per support {sh} N", "peso adicional por verificación: vuelco {eo} N, deslizamiento {es} N, levantamiento {eu} N; tracción por apoyo {tn} N, corte por apoyo {sh} N"),
    "s_ok": ("All the checks hold with the data given.", "Todas las verificaciones se cumplen con los datos dados."),
    "s_no": ("Does not hold: {names}. The extra weight that would make every check pass is {ex} kg (governing: {gov}). The inputs are the client's.", "No se cumple: {names}. El peso adicional que haría cumplir todas las verificaciones es {ex} kg (gobierna: {gov}). Los datos son del cliente."),
    "ok": ("holds", "cumple"), "fails": ("fails", "no cumple"), "overturning": ("overturning", "vuelco"), "sliding": ("sliding", "deslizamiento"), "uplift": ("uplift", "levantamiento"),
    "by_weight": ("the weight", "el peso"), "by_foundations": ("the foundations", "las fundaciones"), "no_capacity": ("no capacity", "sin capacidad"),
    # W-04
    "d_res": ("{n} modules × {m} kg = {tot} kg{per}", "{n} módulos × {m} kg = {tot} kg{per}"), "d_per": (" ({p} kg per metre of table)", " ({p} kg por metro de mesa)"),
    "d_for": ("G = n·m;  g = G / L", "G = n·m;  g = G / L"),
    "d_in": ("n = {n} modules; m = {m} kg (given by the {src}); L = {l} m; racking {rk}", "n = {n} módulos; m = {m} kg (dado por el {src}); L = {l} m; estructura soporte {rk}"),
    "d_sub": ("G = {n} × {m} = {tot} kg{per}", "G = {n} × {m} = {tot} kg{per}"), "d_sub_per": (";  g = {tot} / {l} = {p} kg/m", ";  g = {tot} / {l} = {p} kg/m"),
    "d_int": ("racking: {rk}", "estructura soporte: {rk}"), "rk_given": ("{x} kg, total with racking {t} kg", "{x} kg, total con la estructura soporte {t} kg"), "rk_none": ("not given (never estimated)", "no indicada (nunca se estima)"),
    "src_client": ("client", "cliente"), "src_catalogue": ("catalogue", "catálogo"),
    "d_concl": ("Weight of the modules only; the racking and the anchoring are not included unless given.", "Peso de los módulos solamente; la estructura soporte y los anclajes no se incluyen si no se indican."),
    "d_none": ("The dead load was not computed: the mass of the module is not given and the catalogue has none for this module.", "La carga permanente no se calculó: no se dio la masa del módulo y el catálogo no la tiene para este módulo."),
    "norm": ("{label} ({status}): constants and factors of the engine reference data (structures_reference.json)", "{label} ({status}): constantes y factores de los datos de referencia del motor (structures_reference.json)"),
    "evidence": ("not available: the evidence chain is not linked yet (PVW-101)", "no disponible: la cadena de evidencia todavía no está vinculada (PVW-101)"),
    "h_sens": ("Sensitivity to the net pressure coefficient", "Sensibilidad al coeficiente neto de presión"),
    "sens_p": ("Velocity pressure {q} Pa, table area {a} m². The coefficient is the client's: the table shows how the force moves with it.", "Presión de velocidad {q} Pa, área de la mesa {a} m². El coeficiente es del cliente: la tabla muestra cómo se mueve la fuerza con él."),
    "sens_cols": (("cp net", "normal (N)", "vertical (N)", "horizontal (N)"), ("cp neto", "normal (N)", "vertical (N)", "horizontal (N)")),
    "h_found": ("Foundation checks", "Verificaciones de fundación"), "h_therm": ("Thermal movement", "Movimiento térmico"),
    "kv": (("item", "value"), ("elemento", "valor")),
    "h_warn": ("Warnings", "Advertencias"), "h_not": ("Not obtained by the research (inputs of the client)", "No obtenido por la investigación (datos del cliente)"), "h_src": ("Sources", "Fuentes"),
}


def _t(lang: str, key: str, **fmt) -> str:
    return T[key][0 if lang == "en" else 1].format(**fmt) if fmt else T[key][0 if lang == "en" else 1]


def _lang(language: str) -> str:
    return "es" if language == "es" else "en"


def _entry(lang: str, ident: str, title: str, values: Dict[str, str]) -> List[Dict[str, Any]]:
    return M.entry_titled(lang, ident, title, values)


def _pressure(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    g, w = M.number, doc["results"]["wind"]
    if w["method"] == "asce7":
        f = dict(q=g(w["q_pa"]), z=g(w["height_m"]), exp=w["exposure"], v=g(w["basic_speed_ms"]), ze=g(w["effective_height_m"]), kzt=g(w["kzt"]), kd=g(w["kd"]), ke=g(w["ke"]), zg=g(w["zg_m"]), al=g(w["alpha"]), kz=g(w["kz"]), c=g(w["q_coefficient"]))
        v = {"f_result": _t(lang, "q_asce_res", **f), "f_formula": _t(lang, "q_asce_for"), "f_inputs": _t(lang, "q_asce_in", **f), "f_subst": _t(lang, "q_asce_sub", **f), "f_inter": _t(lang, "q_asce_int", **f)}
    else:
        f = dict(q=g(w["qp_pa"]), z=g(w["height_m"]), terr=w["terrain"], v=g(w["basic_speed_ms"]), ze=g(w["effective_height_m"]), z0=g(w["z0_m"]), rho=g(w["air_density_kg_m3"]), kr=g(w["kr"]), cr=g(w["cr"]), c0=g(w["orography_c0"]),
                 cd=g(w["directional_factor"]), cs=g(w["season_factor"]), vm=g(w["vm_ms"]), k=g(w["peak_factor_k"]), iv=g(w["iv"]), qb=g(w["qb_pa"]))
        v = {"f_result": _t(lang, "q_en_res", **f), "f_formula": _t(lang, "q_en_for"), "f_inputs": _t(lang, "q_en_in", **f), "f_subst": _t(lang, "q_en_sub", **f), "f_inter": _t(lang, "q_en_int", **f)}
    v.update(f_criterion=_t(lang, "none"), f_evidence=_t(lang, "evidence"), f_norm=_t(lang, "norm", label=w["label"], status=w["status"]), f_concl=_t(lang, "q_concl", q=f["q"]))
    return _entry(lang, "W-01", _t(lang, "w01"), v)


def _forces(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    g, r = M.number, doc["results"]
    fo, ge = r["forces"], r["geometry"]
    p, s = fo["cases"]["pressure"], fo["cases"]["suction"]
    f = dict(q=g(fo["pressure_pa"]), cpp=g(p["cp_net"]), cps=g(s["cp_net"]), d=g(ge["depth_m"]), l=g(ge["length_m"]), t=g(ge["tilt_deg"]), a=g(ge["area_m2"]), sn=g(s["normal_n"]), sv=g(s["vertical_n"]), sh=g(s["horizontal_n"]),
             pn=g(p["normal_n"]), pv=g(p["vertical_n"]), ph=g(p["horizontal_n"]), hi=g(ge["highest_edge_height_m"]), hc=g(ge["centre_height_m"]))
    v = {"f_result": _t(lang, "f_res", **f), "f_criterion": _t(lang, "none"), "f_formula": _t(lang, "f_for"), "f_inputs": _t(lang, "f_in", **f), "f_subst": _t(lang, "f_sub", **f), "f_inter": _t(lang, "f_int", **f),
         "f_evidence": _t(lang, "evidence"), "f_norm": _t(lang, "norm", label=fo["label"], status=fo["status"]), "f_concl": _t(lang, "f_concl", **f)}
    return _entry(lang, "W-02", _t(lang, "w02"), v)


def _stability(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    g, st = M.number, doc["results"]["stability"]
    c, i, ex = st["checks"], st["inputs"], st["extra_weight_by_check_n"]
    by = _t(lang, "by_" + doc["summary"]["resisted_by"])
    util = lambda k: g(c[k]["utilisation"]) if c[k]["utilisation"] is not None else _t(lang, "no_capacity")      # noqa: E731
    verdict = lambda k: _t(lang, "ok" if c[k]["ok"] else "fails")                                                  # noqa: E731
    f = dict(w=g(i["weight_n"]), gg=g(i["gamma_g"]), gw=g(i["gamma_w"]), mu=g(i["friction"]), z=g(i["wind_height_m"]), a=g(i["uplift_lever_m"]), b=g(i["base_width_m"]), lw=g(i["weight_lever_m"]), fh=g(i["horizontal_n"]),
             fv=g(i["uplift_n"]), n=i["supports_per_line"], od=g(c["overturning"]["demand_nm"]), oc=g(c["overturning"]["capacity_nm"]), sd=g(c["sliding"]["demand_n"]), sc=g(c["sliding"]["capacity_n"]),
             ud=g(c["uplift"]["demand_n"]), uc=g(c["uplift"]["capacity_n"]), eo=g(ex["overturning"]), es=g(ex["sliding"]), eu=g(ex["uplift"]), tn=g(st["per_support_tension_n"]), sh=g(st["per_support_shear_n"]), ex=g(st["required_ballast_kg"]))
    failed = [_t(lang, k) for k in ("overturning", "sliding", "uplift") if not c[k]["ok"]]
    concl = _t(lang, "s_ok") if not failed else _t(lang, "s_no", names=", ".join(failed), ex=f["ex"], gov=_t(lang, st["governing"]) if st.get("governing") else "-")
    v = {"f_result": _t(lang, "s_res", uo=util("overturning"), vo=verdict("overturning"), us=util("sliding"), vs=verdict("sliding"), uu=util("uplift"), vu=verdict("uplift"), ex=f["ex"]),
         "f_criterion": _t(lang, "s_crit", by=by), "f_formula": _t(lang, "s_for"), "f_inputs": _t(lang, "s_in", **f), "f_subst": _t(lang, "s_sub", **f), "f_inter": _t(lang, "s_int", **f),
         "f_evidence": _t(lang, "evidence"), "f_norm": _t(lang, "norm", label=st["label"], status=st["status"]), "f_concl": concl}
    return _entry(lang, "W-03", _t(lang, "w03"), v)


def _dead_load(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    dead = doc.get("dead_load", "absent")
    if dead == "absent":
        return []
    if dead is None:
        return [{"type": "h", "text": f"[W-04] {_t(lang, 'w04')}"}, {"type": "p", "text": _t(lang, "d_none")}]
    g, geo = M.number, doc["results"]["geometry"]
    per = dead.get("per_metre_kg")
    rk = _t(lang, "rk_given", x=g(dead["racking_kg"]), t=g(dead["total_kg"])) if dead.get("racking_kg") is not None else _t(lang, "rk_none")
    f = dict(n=dead["modules"], m=g(dead["module_mass_kg"]), tot=g(dead["total_module_mass_kg"]), l=g(geo["length_m"]), src=_t(lang, "src_" + dead.get("mass_source", "client")), rk=rk, p=g(per) if per is not None else "")
    per_txt = _t(lang, "d_per", p=f["p"]) if per is not None else ""
    v = {"f_result": _t(lang, "d_res", n=f["n"], m=f["m"], tot=f["tot"], per=per_txt), "f_criterion": _t(lang, "none"), "f_formula": _t(lang, "d_for"), "f_inputs": _t(lang, "d_in", **f),
         "f_subst": _t(lang, "d_sub", n=f["n"], m=f["m"], tot=f["tot"], per=_t(lang, "d_sub_per", tot=f["tot"], l=f["l"], p=f["p"]) if per is not None else ""), "f_inter": _t(lang, "d_int", rk=rk),
         "f_evidence": _t(lang, "evidence"), "f_norm": _t(lang, "norm", label=dead["label"], status=dead["status"]), "f_concl": _t(lang, "d_concl")}
    return _entry(lang, "W-04", _t(lang, "w04"), v)


def _sensitivity(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    s = doc.get("sensitivity")
    if not s:
        return []
    g = M.number
    return [{"type": "h", "text": _t(lang, "h_sens")}, {"type": "p", "text": _t(lang, "sens_p", q=g(s["pressure_pa"]), a=g(s["area_m2"]))},
            table(list(T["sens_cols"][0 if lang == "en" else 1]), [[g(r["cp_net"]), g(r["normal_n"]), g(r["vertical_n"]), g(r["horizontal_n"])] for r in s["rows"]])]


def _scalars(item: Dict[str, Any]) -> List[List[Any]]:
    return [[k, v] for k, v in item.items() if k not in ("label", "status") and not isinstance(v, (dict, list))]


def _other(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    """The entries of the foundation checks and the thermal movement; a check without its data stays a table of what the engine returned."""
    out: List[Dict[str, Any]] = X.blocks(lang, doc, _t(lang, "evidence"))
    for name, item in (doc["results"].get("foundation") or {}).items():
        if name in X.written(doc):
            continue
        out += [{"type": "h", "text": f"{_t(lang, 'h_found')}: {name}"}, table(list(T["kv"][0 if lang == "en" else 1]), _scalars(item))]
    return out


def localized(lang: str, doc: Dict[str, Any], key: str) -> List[str]:
    """The texts of the engine's list `key` in the language of the document (`<key>_i18n`, with the plain list as a fallback)."""
    pairs = doc.get(f"{key}_i18n")
    return [p[lang] for p in pairs] if pairs else list(doc[key])


def _tail(lang: str, doc: Dict[str, Any]) -> List[Dict[str, Any]]:
    return [{"type": "h", "text": _t(lang, "h_warn")}, {"type": "bullets", "items": localized(lang, doc, "warnings")}, {"type": "h", "text": _t(lang, "h_not")},
            {"type": "bullets", "items": [n[lang] if isinstance(n, dict) else str(n) for n in doc["not_obtained"]]}, {"type": "h", "text": _t(lang, "h_src")}, {"type": "bullets", "items": localized(lang, doc, "sources")}]


def present(doc: Dict[str, Any]) -> List[str]:
    """The entries of the memorandum, in order of the document (W-04 only when the dead load was computed, W-05 to W-08 only when the engine ran them)."""
    return ["W-01", "W-02", "W-03"] + (["W-04"] if doc.get("dead_load") else []) + X.present(doc)


def wind_report(doc: Dict[str, Any], project: str, language: str = "en", trace: Dict[str, Any] = None) -> Dict[str, Any]:
    """The report structure of the wind memorandum `doc` (the engine document), in `language`."""
    lang = _lang(language)
    ge = doc["results"]["geometry"]
    keys = ("lowest_edge_height_m", "highest_edge_height_m", "depth_m", "length_m", "tilt_deg", "area_m2")
    assumption = doc["assumptions"][0]
    blocks = [{"type": "p", "text": f"{doc['label']}. {assumption[lang] if isinstance(assumption, dict) else assumption}"}, {"type": "h", "text": _t(lang, "h_geom")},
              table(list(T["kv"][0 if lang == "en" else 1]), [[T["g_rows"][n][0 if lang == "en" else 1], M.number(ge[k])] for n, k in enumerate(keys)])]
    blocks += _pressure(lang, doc) + _forces(lang, doc) + _stability(lang, doc) + _dead_load(lang, doc) + _sensitivity(lang, doc) + _other(lang, doc) + _tail(lang, doc) + trace_blocks(present(doc), trace, lang)
    title = _t(lang, "title")
    report = {"title": title, "subtitle": project, "footer": f"{title} - {project}", "page_label": "Page {n} of {total}" if lang == "en" else "Página {n} de {total}", "blocks": blocks}
    return localize(report, lang, decimals=DECIMALS)
