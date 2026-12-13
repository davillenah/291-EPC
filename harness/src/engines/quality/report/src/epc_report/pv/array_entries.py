"""The array entries of the PV calculation memorandum in the fixed layout of the client standard (PVW-100): C-05/C-07/C-08 modules in series, C-09 strings per MPPT input, C-10 DC/AC ratio,
C-13 annual energy and yield. Nothing is calculated here: every number is read from the engine row of the array (with `strings.trace` when the engine was asked for it) or from the input
document the engine received; a quantity that is not there is written 'not available'.
"""
from epc_report.pv import memory_layout as M
from epc_report.pv.texts import tr

T = {
    "s_res": ("N_s = {ns} modules in series (allowed {lo} to {hi})", "N_s = {ns} módulos en serie (permitido de {lo} a {hi})"),
    "s_crit": ("N_s,min ≤ N_s ≤ N_s,max", "N_s,min ≤ N_s ≤ N_s,max"),
    "s_for": ("V_oc,cold = V_oc·(1 + β_Voc·(T_min − 25));  V_mp,cold = V_mp·(1 + β_Vmp·(T_min − 25));  V_mp,hot = V_mp·(1 + β_Vmp·(T_cell,max − 25));  N_s,max = min(floor(V_dc,max / V_oc,cold), floor(V_mppt,max / V_mp,cold));  N_s,min = ceil(V_mppt,min / V_mp,hot)",
              "V_oc,frío = V_oc·(1 + β_Voc·(T_mín − 25));  V_mp,frío = V_mp·(1 + β_Vmp·(T_mín − 25));  V_mp,calor = V_mp·(1 + β_Vmp·(T_celda,máx − 25));  N_s,máx = mín(piso(V_cc,máx / V_oc,frío), piso(V_mppt,máx / V_mp,frío));  N_s,mín = techo(V_mppt,mín / V_mp,calor)"),
    "s_in": ("V_oc = {voc} V; V_mp = {vmp} V; β_Voc = {bv} %/°C; β_Vmp = {bm} %/°C; V_dc,max = {vdc} V; MPPT {vlo} to {vhi} V; T_min = {tmin} °C; T_cell,max = {tcell} °C",
             "V_oc = {voc} V; V_mp = {vmp} V; β_Voc = {bv} %/°C; β_Vmp = {bm} %/°C; V_cc,máx = {vdc} V; MPPT de {vlo} a {vhi} V; T_mín = {tmin} °C; T_celda,máx = {tcell} °C"),
    "s_sub": ("V_oc,cold = {voc} × (1 + {bv}/100 × ({tmin} − 25)) = {vc};  V_mp,cold = {vmp} × (1 + {bm}/100 × ({tmin} − 25)) = {vmc};  V_mp,hot = {vmp} × (1 + {bm}/100 × ({tcell} − 25)) = {vmh};  "
              "N_s,max = min(floor({vdc} / {vc}), floor({vhi} / {vmc})) = min(floor({a}), floor({b})) = {hi};  N_s,min = ceil({vlo} / {vmh}) = ceil({c}) = {lo}",
              "V_oc,frío = {voc} × (1 + {bv}/100 × ({tmin} − 25)) = {vc};  V_mp,frío = {vmp} × (1 + {bm}/100 × ({tmin} − 25)) = {vmc};  V_mp,calor = {vmp} × (1 + {bm}/100 × ({tcell} − 25)) = {vmh};  "
              "N_s,máx = mín(piso({vdc} / {vc}), piso({vhi} / {vmc})) = mín(piso({a}), piso({b})) = {hi};  N_s,mín = techo({vlo} / {vmh}) = techo({c}) = {lo}"),
    "s_int": ("V_oc,cold = {vc} V; V_mp,cold = {vmc} V; V_mp,hot = {vmh} V; limits before rounding: {a}, {b}, {c}; N_s,min = {lo}; N_s,max = {hi}", "V_oc,frío = {vc} V; V_mp,frío = {vmc} V; V_mp,calor = {vmh} V; límites antes de redondear: {a}, {b}, {c}; N_s,mín = {lo}; N_s,máx = {hi}"),
    "s_ok": ("{ns} modules in series are inside the range the inverter accepts.", "{ns} módulos en serie están dentro del rango que acepta el inversor."),
    "s_no": ("{ns} modules in series are outside the range {lo} to {hi}.", "{ns} módulos en serie están fuera del rango de {lo} a {hi}."),
    "s_short": ("N_s,min = {lo}; N_s,max = {hi}; N_s = {ns}", "N_s,mín = {lo}; N_s,máx = {hi}; N_s = {ns}"),
    "norm_s": ("no standard clause: data-sheet limits of the module and the inverter (client data); method of the engine ({label}, {status})", "sin cláusula normativa: límites de la hoja de datos del módulo y del inversor (dato del cliente); método del motor ({label}, {status})"),
    "m_res": ("N_p = {np} strings per MPPT input (limit {lim})", "N_p = {np} strings por entrada MPPT (límite {lim})"), "m_crit": ("N_p ≤ limit of the input current", "N_p ≤ límite de la corriente de entrada"),
    "m_for": ("strings per inverter = ceil(strings / inverters);  N_p = ceil(strings per inverter / MPPT inputs);  limit = floor(I_max / I_mp), and not above floor(I_sc,max / (k·I_sc)) when I_sc,max is given",
              "strings por inversor = techo(strings / inversores);  N_p = techo(strings por inversor / entradas MPPT);  límite = piso(I_máx / I_mp), y no mayor que piso(I_sc,máx / (k·I_sc)) si se da I_sc,máx"),
    "m_in": ("strings = {st}; inverters = {inv}; MPPT inputs per inverter = {nm}; I_max,input = {imax} A; I_mp = {imp} A{isc}", "strings = {st}; inversores = {inv}; entradas MPPT por inversor = {nm}; I_máx,entrada = {imax} A; I_mp = {imp} A{isc}"),
    "m_isc": ("; I_sc,max = {x} A", "; I_sc,máx = {x} A"),
    "m_sub": ("strings per inverter = ceil({st} / {inv}) = {pi};  N_p = ceil({pi} / {nm}) = {np};  limit = floor({imax} / {imp}) = {l1}{tail}", "strings por inversor = techo({st} / {inv}) = {pi};  N_p = techo({pi} / {nm}) = {np};  límite = piso({imax} / {imp}) = {l1}{tail}"),
    "m_tail": (", and with the short-circuit term the engine returns {lim}", ", y con el término de cortocircuito el motor devuelve {lim}"), "m_int": ("strings per inverter = {pi}; limit of the current input = {lim}", "strings por inversor = {pi}; límite de la corriente de entrada = {lim}"),
    "m_ok": ("The strings per MPPT input do not exceed the limit.", "Los strings por entrada MPPT no superan el límite."), "m_no": ("The strings per MPPT input exceed the limit: add inputs or inverters.", "Los strings por entrada MPPT superan el límite: agregar entradas o inversores."),
    "norm_m": ("no standard clause: input current limits of the inverter data sheet (client data); method of the engine ({label}, {status})", "sin cláusula normativa: límites de corriente de entrada de la hoja de datos del inversor (dato del cliente); método del motor ({label}, {status})"),
    "r_res": ("R = P_dc / P_ac = {r}", "R = P_cc / P_ca = {r}"), "r_for": ("P_dc = N·P_mp;  P_ac = N_inv·P_inv;  R = P_dc / P_ac", "P_cc = N·P_mp;  P_ca = N_inv·P_inv;  R = P_cc / P_ca"),
    "r_in": ("N = {n} modules; P_mp = {pmp} W; N_inv = {inv}; P_inv = {pinv} kW", "N = {n} módulos; P_mp = {pmp} W; N_inv = {inv}; P_inv = {pinv} kW"),
    "r_sub": ("P_dc = {n} × {pmp} / 1000 = {dc} kWp;  P_ac = {inv} × {pinv} = {ac} kW;  R = {dc} / {ac} = {r}", "P_cc = {n} × {pmp} / 1000 = {dc} kWp;  P_ca = {inv} × {pinv} = {ac} kW;  R = {dc} / {ac} = {r}"),
    "r_sub_n": ("P_dc = {dc} kWp (from the engine); P_ac = {inv} × {pinv} = {ac} kW;  R = {dc} / {ac} = {r}", "P_cc = {dc} kWp (del motor); P_ca = {inv} × {pinv} = {ac} kW;  R = {dc} / {ac} = {r}"),
    "r_int": ("P_dc = {dc} kWp; P_ac = {ac} kW", "P_cc = {dc} kWp; P_ca = {ac} kW"), "r_crit": ("the limit of the DC/AC ratio is pending the owner; none is applied", "el límite de la relación CC/CA está pendiente del dueño; no se aplica ninguno"),
    "r_concl": ("Not verified: there is no limit to compare with.", "No verificado: no hay límite con el que comparar."),
    "norm_r": ("no standard clause: design ratio; method of the engine ({label}, {status})", "sin cláusula normativa: relación de diseño; método del motor ({label}, {status})"),
    "e_res": ("E = {e} kWh per year; Y_f = {yf} kWh/kWp; PR = {pr}; FC = {fc}", "E = {e} kWh por año; Y_f = {yf} kWh/kWp; PR = {pr}; FC = {fc}"),
    "e_for": ("E = Σ P_ac·Δt;  Y_f = E / P_dc;  PR = Y_f / H_POA;  FC = E / (P_ac·hours)", "E = Σ P_ca·Δt;  Y_f = E / P_cc;  PR = Y_f / H_POA;  FC = E / (P_ca·horas)"),
    "e_in": ("E = {e} kWh (hourly simulation of the engine); P_dc = {dc} kWp; H_POA = {poa} kWh/m²; P_ac = {ac} kW; hours = {h}", "E = {e} kWh (simulación horaria del motor); P_cc = {dc} kWp; H_POA = {poa} kWh/m²; P_ca = {ac} kW; horas = {h}"),
    "e_sub": ("Y_f = {e} / {dc} = {yf} kWh/kWp;  PR = {yf} / {poa} = {pr};  FC = {e} / ({ac} × {h}) = {fc}", "Y_f = {e} / {dc} = {yf} kWh/kWp;  PR = {yf} / {poa} = {pr};  FC = {e} / ({ac} × {h}) = {fc}"),
    "e_sub_nh": ("Y_f = {e} / {dc} = {yf} kWh/kWp;  PR = {yf} / {poa} = {pr};  FC = {fc} (from the engine: the hours of the simulated period are not returned)",
                 "Y_f = {e} / {dc} = {yf} kWh/kWp;  PR = {yf} / {poa} = {pr};  FC = {fc} (del motor: no devuelve las horas del período simulado)"),
    "e_int": ("clipping {clip} kWh; DC energy {dcE} kWh", "recorte {clip} kWh; energía en continua {dcE} kWh"), "e_crit": ("none: a yield figure, with no limit to satisfy", "ninguno: es una cifra de rendimiento, sin límite que cumplir"),
    "e_concl": ("Not verified: the energy comes from a model; it is checked against the measured production once the plant runs.", "No verificado: la energía sale de un modelo; se contrasta con la producción medida cuando la planta funcione."),
    "norm_e": ("no standard clause: yield model of the engine ({label}, {status})", "sin cláusula normativa: modelo de rendimiento del motor ({label}, {status})"),
}


def _t(lang, key, **f):
    s = T[key][0 if lang == "en" else 1]
    return s.format(**f) if f else s


LABEL, STATUS = "Research-Derived, Pending Verification", "pending review"


def _rest(lang, norm_key, **v):
    return dict(v, f_evidence=tr(lang, "dccable_evidence"), f_norm=_t(lang, norm_key, label=LABEL, status=STATUS))


def annual_hours(array):
    """8760 when the capacity factor of the engine is the energy over the rated AC power for a year (a comparison of two numbers the engine gave); None otherwise."""
    ac = array["ac_kw"]
    return 8760 if ac and round(array["ac_kwh"] / (ac * 8760), 5) == array["capacity_factor"] else None


def series_entry(lang, array, spec):
    """The entry of the modules in series; the short form of the old memorandum when the engine did not return the trace or the spec has no module and inverter."""
    g, s = M.number, array["strings"]
    rng, trace = s["series_range"], s.get("trace")
    f = dict(ns=s["n_series"], lo=rng["s_min"], hi=rng["s_max"])
    ok = rng["s_min"] <= s["n_series"] <= rng["s_max"]
    mod, inv = (spec or {}).get("module"), (spec or {}).get("inverter")
    if not (trace and isinstance(mod, dict) and isinstance(inv, dict)):
        return None
    f.update(voc=g(mod["voc_v"]), vmp=g(mod["vmp_v"]), bv=g(trace["beta_voc_pct_c"]), bm=g(trace["beta_vmp_pct_c"]), vdc=g(inv["vdc_max_v"]), vlo=g(inv["mppt_v_min"]), vhi=g(inv["mppt_v_max"]), tmin=g(trace["t_min_c"]), tcell=g(trace["t_cell_max_c"]),
             vc=g(trace["voc_cold_v"]), vmc=g(trace["vmp_cold_v"]), vmh=g(trace["vmp_hot_v"]), a=g(trace["s_max_voc"]), b=g(trace["s_max_mppt"]), c=g(trace["s_min_raw"]))
    v = _rest(lang, "norm_s", f_result=_t(lang, "s_res", **f), f_criterion=_t(lang, "s_crit"), f_formula=_t(lang, "s_for"), f_inputs=_t(lang, "s_in", **f), f_subst=_t(lang, "s_sub", **f),
              f_inter=_t(lang, "s_int", **f), f_concl=_t(lang, "s_ok" if ok else "s_no", **f))
    return M.entry(lang, "C-05 / C-07 / C-08", "c_series", v)


def _mppt_values(lang, array, mod, inv):
    g, s = M.number, array["strings"]
    isc = inv.get("isc_max_input_a")
    f = dict(st=s["strings"], inv=array["inverters"], nm=g(inv["n_mppt"]), imax=g(inv["i_max_input_a"]), imp=g(mod["imp_a"]), pi=s["strings_per_inverter"], np=s["strings_per_mppt"], lim=s["strings_per_mppt_limit"],
             l1=int(inv["i_max_input_a"] // mod["imp_a"]))
    f["isc"] = _t(lang, "m_isc", x=g(isc)) if isc is not None else ""
    f["tail"] = _t(lang, "m_tail", lim=f["lim"]) if isc is not None and f["l1"] != f["lim"] else ""
    return f


def mppt_entry(lang, array, spec):
    mod, inv = (spec or {}).get("module"), (spec or {}).get("inverter")
    if not (isinstance(mod, dict) and isinstance(inv, dict) and all(k in inv for k in ("i_max_input_a", "n_mppt")) and "imp_a" in mod):
        return None
    s, f = array["strings"], _mppt_values(lang, array, mod, inv)
    ok = s["strings_per_mppt"] <= s["strings_per_mppt_limit"]
    v = _rest(lang, "norm_m", f_result=_t(lang, "m_res", **f), f_criterion=_t(lang, "m_crit"), f_formula=_t(lang, "m_for"), f_inputs=_t(lang, "m_in", **f), f_subst=_t(lang, "m_sub", **f),
              f_inter=_t(lang, "m_int", **f), f_concl=_t(lang, "m_ok" if ok else "m_no"))
    return M.entry(lang, "C-09", "c_mppt", v)


def ratio_entry(lang, array, spec):
    g = M.number
    mod = (spec or {}).get("module")
    f = dict(n=array["modules"], inv=array["inverters"], pinv=g(array["inverter_ac_kw"]), dc=g(array["dc_kwp"]), ac=g(array["ac_kw"]), r=g(array["dc_ac_ratio"]), pmp=g(mod["pmax_w"]) if isinstance(mod, dict) and "pmax_w" in mod else None)
    f_in = _t(lang, "r_in", **f) if f["pmp"] is not None else _t(lang, "r_in", **dict(f, pmp=tr(lang, "n_a")))
    sub = _t(lang, "r_sub" if f["pmp"] is not None else "r_sub_n", **f)
    v = _rest(lang, "norm_r", f_result=_t(lang, "r_res", **f), f_criterion=_t(lang, "r_crit"), f_formula=_t(lang, "r_for"), f_inputs=f_in, f_subst=sub, f_inter=_t(lang, "r_int", **f), f_concl=_t(lang, "r_concl"))
    return M.entry(lang, "C-10", "c_ratio", v)


def energy_entry(lang, array, hours):
    g = M.number
    f = dict(e=g(array["ac_kwh"]), yf=g(array["specific_yield_kwh_kwp"]), pr=g(array["performance_ratio"]), fc=g(array["capacity_factor"]), dc=g(array["dc_kwp"]), poa=g(array["poa_kwh_m2"]), ac=g(array["ac_kw"]),
             h=g(hours) if hours else tr(lang, "n_a"), clip=g(array.get("clipping_kwh", 0)), dcE=g(array.get("dc_kwh", 0)))
    v = _rest(lang, "norm_e", f_result=_t(lang, "e_res", **f), f_criterion=_t(lang, "e_crit"), f_formula=_t(lang, "e_for"), f_inputs=_t(lang, "e_in", **f), f_subst=_t(lang, "e_sub" if hours else "e_sub_nh", **f),
              f_inter=_t(lang, "e_int", **f), f_concl=_t(lang, "e_concl"))
    return M.entry(lang, "C-13", "c_energy", v)
