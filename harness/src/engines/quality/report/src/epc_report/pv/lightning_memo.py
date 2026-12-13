"""The lightning and earthing memorandum of the PV structure (PVW-100, STR-01) as a report in English or Spanish, every result in the nine fields of the client standard.

Entries: L-01 exposure, L-02 risk, L-03 protection by the rolling sphere, L-04 earthing (tolerable voltages, ground potential rise, electrodes). An entry whose data the client did not give is left out and listed as
not available, with the data that would make it (client standard section 3).
Nothing is calculated here: every number is one the engine returned. Research-Derived, Pending Verification.
"""
from typing import Any, Dict, List

from epc_report.core.numbers import localize
from epc_report.pv import memory_layout as M
from epc_report.pv.memory_layout import sci
from epc_report.pv.evidence_section import blocks as trace_blocks
from epc_report.pv.wind_memo import DECIMALS, T as WT, _lang, _tail

T = {
    "title": ("Lightning and earthing memorandum", "Memoria de rayos y puesta a tierra"),
    "l01": ("Lightning exposure of the structure", "Exposición de la estructura a los rayos"), "l02": ("Lightning risk", "Riesgo por rayos"),
    "loc_surrounded_by_higher": ("surrounded by higher objects", "rodeada de objetos más altos"), "loc_surrounded_by_same_height": ("surrounded by objects of the same height or lower", "rodeada de objetos de igual o menor altura"),
    "loc_isolated": ("isolated", "aislada"), "loc_isolated_on_hilltop": ("isolated on a hilltop", "aislada en la cima de una colina"),
    "h_na": ("Not available", "No disponible"),
    "na_l02": ("{t}: not available, the probability and loss of each risk component and the tolerable risk were not given.", "{t}: no disponible, no se dieron la probabilidad y la pérdida de cada componente de riesgo ni el riesgo tolerable."),
    "na_l03": ("{t}: not available, the protection level was not given.", "{t}: no disponible, no se dio el nivel de protección."),
    "na_l04": ("{t}: not available, the earthing data (fault current, resistance, soil) were not given.", "{t}: no disponible, no se dieron los datos de puesta a tierra (corriente de falla, resistencia, suelo)."),
    "l03": ("Protection by the rolling sphere", "Protección por esfera rodante"), "l04": ("Earthing and touch and step voltages", "Puesta a tierra y tensiones de contacto y de paso"),
    "none": ("none: an exposure figure used by the entries that follow", "ninguno: es una cifra de exposición usada por las entradas siguientes"),
    "e_res": ("N_d = {nd} dangerous events per year (N_g = {ng} per km2 and year, A_d = {ad} m2)", "N_d = {nd} eventos peligrosos por año (N_g = {ng} por km2 y año, A_d = {ad} m2)"),
    "e_for": ("A_d = L·W + 2·(3H)·(L + W) + π·(3H)²;  N_d = N_g·A_d·C_d·10^-6", "A_d = L·W + 2·(3H)·(L + W) + π·(3H)²;  N_d = N_g·A_d·C_d·10^-6"),
    "e_in": ("L = {l} m; W = {w} m; H = {h} m; location factor C_d = {cd} ({loc}); N_g = {ng} per km2 and year ({src})", "L = {l} m; W = {w} m; H = {h} m; factor de ubicación C_d = {cd} ({loc}); N_g = {ng} por km2 y año ({src})"),
    "e_sub": ("A_d = {l} × {w} + 2 × (3 × {h}) × ({l} + {w}) + π × (3 × {h})² = {ad} m2;  N_d = {ng} × {ad} × {cd} × 10^-6 = {nd}", "A_d = {l} × {w} + 2 × (3 × {h}) × ({l} + {w}) + π × (3 × {h})² = {ad} m2;  N_d = {ng} × {ad} × {cd} × 10^-6 = {nd}"),
    "e_int": ("A_d = {ad} m2; N_g = {ng}", "A_d = {ad} m2; N_g = {ng}"), "src_given": ("given by the client", "dato del cliente"), "src_days": ("from {td} thunderstorm days per year", "a partir de {td} días de tormenta por año"),
    "e_concl": ("{nd} dangerous events per year are expected on the structure; used in L-02.", "Se esperan {nd} eventos peligrosos por año sobre la estructura; usado en L-02."),
    "r_res": ("R = {r} against a tolerable risk of {tol}: protection {need}", "R = {r} frente a un riesgo tolerable de {tol}: protección {need}"),
    "r_crit": ("R ≤ R_T, with R_T = {tol} ({basis})", "R ≤ R_T, con R_T = {tol} ({basis})"), "r_for": ("R = Σ N_d·P·L over the components", "R = Σ N_d·P·L sobre los componentes"),
    "r_in": ("N_d = {nd}; components (probability P, loss L): {comps} (client data)", "N_d = {nd}; componentes (probabilidad P, pérdida L): {comps} (datos del cliente)"),
    "r_sub": ("{terms} = {r}", "{terms} = {r}"), "r_int": ("risk by component: {parts}", "riesgo por componente: {parts}"),
    "basis_memory": ("from the author's memory; verify", "de memoria del autor; verificar"), "component": ("risk component {n}", "componente de riesgo {n}"),
    "need_y": ("is needed", "es necesaria"), "need_n": ("is not needed", "no es necesaria"),
    "r_ok": ("The risk is below the tolerable risk with the data given.", "El riesgo es menor que el tolerable con los datos dados."),
    "r_no": ("The risk exceeds the tolerable risk: a lightning protection system is needed. The tolerable value is marked for verification.", "El riesgo supera el tolerable: se necesita un sistema de protección contra rayos. El valor tolerable está marcado para verificación."),
    "p_res": ("Level {lv}: rolling sphere {rs} m; the rod protects a radius of {rad} m at {ph} m", "Nivel {lv}: esfera rodante {rs} m; el pararrayos protege un radio de {rad} m a {ph} m"),
    "p_res_n": ("Level {lv}: rolling sphere {rs} m (no rod given)", "Nivel {lv}: esfera rodante {rs} m (sin pararrayos indicado)"),
    "p_crit": ("the points to protect must lie within the protected radius", "los puntos a proteger deben estar dentro del radio protegido"),
    "p_for": ("r = √(H·(2R − H)) − √(h·(2R − h))", "r = √(H·(2R − H)) − √(h·(2R − h))"),
    "p_in": ("R = {rs} m (level {lv}); rod height H = {rh} m; point height h = {ph} m (client data)", "R = {rs} m (nivel {lv}); altura del pararrayos H = {rh} m; altura del punto h = {ph} m (datos del cliente)"),
    "p_sub": ("r = √({rh} × (2 × {rs} − {rh})) − √({ph} × (2 × {rs} − {ph})) = {rad} m", "r = √({rh} × (2 × {rs} − {rh})) − √({ph} × (2 × {rs} − {ph})) = {rad} m"),
    "p_int": ("sphere radius of the level {rs} m", "radio de la esfera del nivel {rs} m"), "p_c_rod": ("A point at {ph} m within {rad} m of the rod is protected; the layout of the modules against that radius is for the engineer of record.", "Un punto a {ph} m dentro de {rad} m del pararrayos está protegido; la comparación con la disposición de los módulos corresponde al ingeniero responsable."),
    "p_c_lv": ("Only the sphere of the level is given; the rod geometry is the client's.", "Solo se da la esfera del nivel; la geometría del pararrayos es del cliente."),
    "g_res": ("Tolerable touch {tv} V and step {sv} V; ground potential rise {gpr} V ({scr}){el}", "Tensión de contacto tolerable {tv} V y de paso {sv} V; elevación de potencial {gpr} V ({scr}){el}"),
    "g_el": ("; {n} electrodes in parallel give {r} ohm", "; {n} electrodos en paralelo dan {r} ohm"), "scr_ok": ("below the touch limit", "menor que el límite de contacto"), "scr_no": ("above the touch limit", "mayor que el límite de contacto"),
    "g_crit": ("GPR ≤ tolerable touch voltage (first screening)", "GPR ≤ tensión de contacto tolerable (primer filtro)"),
    "g_for": ("I_B = k / √t;  E_touch = (R_B + 1.5·C_s·ρ_s)·I_B;  E_step = (R_B + 6·C_s·ρ_s)·I_B;  GPR = I·R;  R = R_1 / (n·η)", "I_B = k / √t;  E_contacto = (R_B + 1,5·C_s·ρ_s)·I_B;  E_paso = (R_B + 6·C_s·ρ_s)·I_B;  GPR = I·R;  R = R_1 / (n·η)"),
    "g_in": ("t = {t} s; ρ_s = {rho} Ω·m; C_s = {cs}; k = {k}; R_B = {rb} Ω; I = {i} A; R = {r} Ω{elin}", "t = {t} s; ρ_s = {rho} Ω·m; C_s = {cs}; k = {k}; R_B = {rb} Ω; I = {i} A; R = {r} Ω{elin}"),
    "g_elin": ("; R_1 = {r1} Ω; target {tg} Ω; η = {eta}", "; R_1 = {r1} Ω; objetivo {tg} Ω; η = {eta}"),
    "g_sub": ("I_B = {k} / √{t} = {ib} A;  E_touch = ({rb} + {tf} × {cs} × {rho}) × {ib} = {tv} V;  E_step = ({rb} + {sf} × {cs} × {rho}) × {ib} = {sv} V;  GPR = {i} × {r} = {gpr} V{elsub}",
              "I_B = {k} / √{t} = {ib} A;  E_contacto = ({rb} + {tf} × {cs} × {rho}) × {ib} = {tv} V;  E_paso = ({rb} + {sf} × {cs} × {rho}) × {ib} = {sv} V;  GPR = {i} × {r} = {gpr} V{elsub}"),
    "g_elsub": (";  n = ceil({r1} / ({eta} × {tg})) = {n}, R = {r1} / ({n} × {eta}) = {rn} Ω", ";  n = ceil({r1} / ({eta} × {tg})) = {n}, R = {r1} / ({n} × {eta}) = {rn} Ω"),
    "g_int": ("body current {ib} A", "corriente por el cuerpo {ib} A"),
    "g_ok": ("The ground potential rise is below the tolerable touch voltage: no further study is needed at this screening.", "La elevación de potencial es menor que la tensión de contacto tolerable: no se necesita más estudio en este filtro."),
    "g_no": ("The ground potential rise exceeds the tolerable touch voltage: the touch and step voltages of the real layout must be calculated.", "La elevación de potencial supera la tensión de contacto tolerable: deben calcularse las tensiones de contacto y de paso de la disposición real."),
}


def _t(lang, key, **f):
    s = T[key][0 if lang == "en" else 1]
    return s.format(**f) if f else s


def _common(lang, doc, field_values):
    n = WT["norm"][0 if lang == "en" else 1].format(label=doc["label"], status=doc["status"])
    return dict(field_values, f_evidence=WT["evidence"][0 if lang == "en" else 1], f_norm=n.replace("structures_reference.json", "lightning_reference.json"))


def _exposure(lang, doc):
    g, e, site = M.number, doc["results"]["exposure"], (doc.get("inputs") or {}).get("site", {})
    a, ev = e["collection_area"], e["events"]
    src = _t(lang, "src_given") if "ng_per_km2_year" in site else _t(lang, "src_days", td=g(site.get("thunderstorm_days")))
    f = dict(l=g(a["length_m"]), w=g(a["width_m"]), h=g(a["height_m"]), ad=g(a["collection_area_m2"]), ng=g(e["ng_per_km2_year"]), cd=g(ev["cd"]), loc=_t(lang, "loc_" + ev["location"]), nd=sci(ev["nd_per_year"]), src=src)
    v = _common(lang, doc, {"f_result": _t(lang, "e_res", **f), "f_criterion": _t(lang, "none"), "f_formula": _t(lang, "e_for"), "f_inputs": _t(lang, "e_in", **f), "f_subst": _t(lang, "e_sub", **f),
                            "f_inter": _t(lang, "e_int", **f), "f_concl": _t(lang, "e_concl", **f)})
    return M.entry_titled(lang, "L-01", _t(lang, "l01"), v)


def _risk(lang, doc):
    r = doc["results"]["exposure"].get("risk")
    if not r:
        return []
    g = M.number
    comps = r["components"]
    f = dict(nd=sci(r["nd_per_year"]), r=sci(r["total_risk"]), tol=sci(r["tolerable_risk"]), basis=_t(lang, "basis_memory"), need=_t(lang, "need_y" if r["protection_needed"] else "need_n"))
    names = [c["name"] or _t(lang, "component", n=n) for n, c in enumerate(comps, start=1)]
    f["comps"] = "; ".join(f"{name} (P = {g(c['probability'])}, L = {g(c['loss'])})" for name, c in zip(names, comps))
    terms = " + ".join(f"({f['nd']}) × {g(c['probability'])} × {g(c['loss'])}" for c in comps)
    v = _common(lang, doc, {"f_result": _t(lang, "r_res", **f), "f_criterion": _t(lang, "r_crit", **f), "f_formula": _t(lang, "r_for"), "f_inputs": _t(lang, "r_in", **f), "f_subst": _t(lang, "r_sub", terms=terms, r=f["r"]),
                            "f_inter": _t(lang, "r_int", parts="; ".join(f"{name} {sci(c['risk'])}" for name, c in zip(names, comps))), "f_concl": _t(lang, "r_no" if r["protection_needed"] else "r_ok")})
    return M.entry_titled(lang, "L-02", _t(lang, "l02"), v)


def _protection(lang, doc):
    p = doc["results"]["protection"]
    if not p:
        return []
    g, lv, rod = M.number, p["level"], p.get("rod")
    f = dict(lv=lv["level"], rs=g(lv["rolling_sphere_m"]))
    if rod:
        f.update(rh=g(rod["rod_height_m"]), ph=g(rod["point_height_m"]), rad=g(rod["protected_radius_m"]))
        v = {"f_result": _t(lang, "p_res", **f), "f_formula": _t(lang, "p_for"), "f_inputs": _t(lang, "p_in", **f), "f_subst": _t(lang, "p_sub", **f), "f_concl": _t(lang, "p_c_rod", **f)}
    else:
        v = {"f_result": _t(lang, "p_res_n", **f), "f_formula": _t(lang, "p_for"), "f_inputs": _t(lang, "p_in", rh="-", ph="-", **f), "f_subst": "-", "f_concl": _t(lang, "p_c_lv")}
    v.update(f_criterion=_t(lang, "p_crit"), f_inter=_t(lang, "p_int", **f))
    return M.entry_titled(lang, "L-03", _t(lang, "l03"), _common(lang, doc, v))


def _earthing(lang, doc):
    a = doc["results"]["earthing"]
    if not a:
        return []
    g, lim, gp, el = M.number, a["limits"], a["gpr"], a.get("electrodes")
    f = dict(t=g(lim["fault_clearing_time_s"]), rho=g(lim["surface_resistivity_ohm_m"]), cs=g(lim["surface_layer_factor_cs"]), k=g(lim["body_current_coefficient"]), rb=g(lim["body_resistance_ohm"]), tf=g(lim["touch_factor"]),
             sf=g(lim["step_factor"]), ib=g(lim["body_current_a"]), tv=g(lim["touch_v"]), sv=g(lim["step_v"]), i=g(gp["fault_current_a"]), r=g(gp["earthing_resistance_ohm"]), gpr=g(gp["gpr_v"]))
    elin = elsub = elres = ""
    if el:
        e = dict(r1=g(el["single_electrode_resistance_ohm"]), tg=g(el["target_ohm"]), eta=g(el["utilisation_factor"]), n=el["electrodes"], rn=g(el["resistance_ohm"]))
        elin, elsub, elres = _t(lang, "g_elin", **e), _t(lang, "g_elsub", **e), _t(lang, "g_el", n=e["n"], r=e["rn"])
    scr = _t(lang, "scr_ok" if gp["screening_ok"] else "scr_no")
    v = {"f_result": _t(lang, "g_res", tv=f["tv"], sv=f["sv"], gpr=f["gpr"], scr=scr, el=elres), "f_criterion": _t(lang, "g_crit"), "f_formula": _t(lang, "g_for"), "f_inputs": _t(lang, "g_in", elin=elin, **f),
         "f_subst": _t(lang, "g_sub", elsub=elsub, **f), "f_inter": _t(lang, "g_int", **f), "f_concl": _t(lang, "g_ok" if gp["screening_ok"] else "g_no")}
    return M.entry_titled(lang, "L-04", _t(lang, "l04"), _common(lang, doc, v))


def _not_available(lang, doc):
    missing = [n for n in ("L-02", "L-03", "L-04") if n not in present(doc)]
    if not missing:
        return []
    keys = [n.replace("-0", "0").lower() for n in missing]
    return [{"type": "h", "text": _t(lang, "h_na")}, {"type": "bullets", "items": [_t(lang, "na_" + k, t=_t(lang, k)) for k in keys]}]


def present(doc: Dict[str, Any]) -> List[str]:
    r = doc["results"]
    return ["L-01"] + (["L-02"] if r["exposure"].get("risk") else []) + (["L-03"] if r["protection"] else []) + (["L-04"] if r["earthing"] else [])


def lightning_report(doc: Dict[str, Any], project: str, language: str = "en", trace: Dict[str, Any] = None) -> Dict[str, Any]:
    """The report structure of the lightning memorandum `doc` (the engine document), in `language`."""
    lang = _lang(language)
    assumption = doc["assumptions"][0]
    blocks: List[Dict[str, Any]] = [{"type": "p", "text": f"{doc['label']}. {assumption[lang] if isinstance(assumption, dict) else assumption}"}]
    blocks += _exposure(lang, doc) + _risk(lang, doc) + _protection(lang, doc) + _earthing(lang, doc) + _not_available(lang, doc) + _tail(lang, doc) + trace_blocks(present(doc), trace, lang)
    title = _t(lang, "title")
    report = {"title": title, "subtitle": project, "footer": f"{title} - {project}", "page_label": "Page {n} of {total}" if lang == "en" else "Página {n} de {total}", "blocks": blocks}
    return localize(report, lang, decimals=DECIMALS)
