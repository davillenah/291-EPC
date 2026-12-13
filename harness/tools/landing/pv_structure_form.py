"""The wind and structure answers of the PV form (WND-05, STR-02): optional, advanced, never defaulted; they become `engine_inputs.pv.structure` and `layout.front_clearance_m`.

Every value is the client's (wind speed, net pressure coefficients, weight, soil): the form proposes none. The structure section needs its core answers together; the pile is optional but
needs its four data together. The weight is asked in kilograms and handed to the engine in newtons (standard gravity 9.80665 m/s2).
"""
METHODS = ("en1991-1-4", "asce7")
TERRAINS = ("0", "I", "II", "III", "IV")
EXPOSURES = ("B", "C", "D")
RESISTED_BY = ("weight", "foundations")
STANDARD_GRAVITY = 9.80665
SELECTS = {"wind_method": METHODS, "wind_terrain": TERRAINS, "wind_exposure": EXPOSURES, "struct_resisted_by": RESISTED_BY, "struct_data_per": ("table", "plant")}
NUMBERS = ("wind_speed_ms", "wind_cp_pressure", "wind_cp_suction", "struct_weight_kg", "struct_base_width_m", "struct_weight_lever_m", "struct_friction", "struct_gamma_g", "struct_gamma_w",
           "struct_supports_per_line", "front_clearance_m", "module_mass_kg", "struct_racking_kg", "pile_diameter_m", "pile_length_m", "pile_skin_friction_pa", "pile_safety_factor",
           "lateral_diameter_m", "lateral_length_m", "lateral_unit_weight_n_m3", "lateral_friction_angle_deg", "lateral_load_height_m", "lateral_safety_factor")
TEXTS = ("wind_cp_sensitivity",)
FIELDS = tuple(SELECTS) + NUMBERS + TEXTS
CORE = ("wind_method", "wind_speed_ms", "wind_cp_pressure", "wind_cp_suction", "struct_weight_kg", "struct_base_width_m", "struct_weight_lever_m", "struct_friction", "struct_gamma_g", "struct_gamma_w",
        "front_clearance_m")
PILE = ("pile_diameter_m", "pile_length_m", "pile_skin_friction_pa", "pile_safety_factor")
LATERAL = ("lateral_diameter_m", "lateral_length_m", "lateral_unit_weight_n_m3", "lateral_friction_angle_deg", "lateral_load_height_m", "lateral_safety_factor")
RANGES = {"module_mass_kg": (0.001, 1e4), "struct_racking_kg": (0, 1e9), "wind_speed_ms": (0.001, 200), "wind_cp_pressure": (-10, 10), "wind_cp_suction": (-10, 10), "struct_weight_kg": (0.001, 1e9), "struct_base_width_m": (0.001, 1e3),
          "struct_weight_lever_m": (0, 1e3), "struct_friction": (0, 5), "struct_gamma_g": (0.001, 10), "struct_gamma_w": (0.001, 10), "struct_supports_per_line": (1, 1e5),
          "front_clearance_m": (0, 100), "pile_diameter_m": (0.001, 10), "pile_length_m": (0.001, 100), "pile_skin_friction_pa": (0.001, 1e7), "pile_safety_factor": (1, 100), "lateral_diameter_m": (0.001, 10), "lateral_length_m": (0.001, 100), "lateral_unit_weight_n_m3": (1, 1e5), "lateral_friction_angle_deg": (1, 60),
          "lateral_load_height_m": (0, 100), "lateral_safety_factor": (1, 100)}
LEVEL_KEY = {"en1991-1-4": "wind_terrain", "asce7": "wind_exposure"}


def _given(v, names):
    return [k for k in names if k in v]


def _cp_list(v):
    """The net coefficients of the sensitivity as numbers above 0 from the comma-separated text, or None when the field is empty; raises ValueError when one is not."""
    if "wind_cp_sensitivity" not in v:
        return None
    values = [float(x) for x in v["wind_cp_sensitivity"].replace(";", ",").split(",") if x.strip()]
    if not values or any(c <= 0 or c > 10 for c in values):
        raise ValueError("cp")
    return values


def _group_problem(v, names):
    """`pv_missing` when some of a group of answers are given and others are not."""
    given = _given(v, names)
    return {"code": "pv_missing", "detail": ", ".join(k for k in names if k not in v)} if given and len(given) < len(names) else None


def _core_problem(v):
    """The structure section needs its core answers together, plus the terrain (EN) or the exposure (ASCE) of the method chosen."""
    started = _given(v, FIELDS)
    if not started:
        return None
    method = v.get("wind_method")
    need = CORE + ((LEVEL_KEY[method],) if method in LEVEL_KEY else ())
    absent = [k for k in need if k not in v]
    return {"code": "pv_missing", "detail": ", ".join(absent)} if absent else None


def _value_problem(v):
    """The first answer that is not one of its options or is out of its range."""
    wrong = next((n for n, options in SELECTS.items() if n in v and v[n] not in options), None)
    if wrong:
        return {"code": "pv_range", "detail": wrong}
    return next(({"code": "pv_range", "detail": f"{n} {lo}..{hi}"} for n, (lo, hi) in RANGES.items() if n in v and not lo <= v[n] <= hi), None)


def _mode_problem(v, mode):
    """The structure answers are for a ground plant: the table height comes from the ground layout."""
    if mode != "ground" and any(k in v for k in CORE + PILE + LATERAL):
        return {"code": "pv_range", "detail": "wind and structure answers are for a ground plant (the table height comes from the ground layout)"}
    return None


def _list_problem(v):
    try:
        _cp_list(v)
    except ValueError:
        return {"code": "pv_number", "detail": "wind_cp_sensitivity"}
    return None


def problem(v, mode):
    """The first problem of the wind and structure answers as {code, detail}, or None."""
    return _value_problem(v) or _list_problem(v) or _mode_problem(v, mode) or _core_problem(v) or _group_problem(v, PILE) or _group_problem(v, LATERAL)


def _pile(v):
    return {"pile": {"diameter_m": v["pile_diameter_m"], "length_m": v["pile_length_m"], "skin_friction_pa": v["pile_skin_friction_pa"], "safety_factor": v["pile_safety_factor"]}}


def _lateral(v):
    return {"lateral": {"diameter_m": v["lateral_diameter_m"], "length_m": v["lateral_length_m"], "unit_weight_n_m3": v["lateral_unit_weight_n_m3"], "friction_angle_deg": v["lateral_friction_angle_deg"],
                        "load_height_m": v["lateral_load_height_m"], "safety_factor": v["lateral_safety_factor"]}}


def _body(v):
    """The `structure` block of the memorandum input: the weight in newtons and the statics data, with the supports and what resists the wind when answered."""
    body = {"weight_n": round(v["struct_weight_kg"] * STANDARD_GRAVITY, 1), "base_width_m": v["struct_base_width_m"], "weight_lever_m": v["struct_weight_lever_m"], "friction": v["struct_friction"],
            "gamma_g": v["struct_gamma_g"], "gamma_w": v["struct_gamma_w"]}
    if "struct_supports_per_line" in v:
        body["supports_per_line"] = int(v["struct_supports_per_line"])
    if "struct_data_per" in v:
        body["data_per"] = v["struct_data_per"]
    if "struct_resisted_by" in v:
        body["resisted_by"] = v["struct_resisted_by"]
    return body


def _extras(v):
    """The optional parts the stage adds to the memorandum: module mass, racking mass, the coefficients of the sensitivity, and the foundation checks."""
    out = {name: v[key] for key, name in (("module_mass_kg", "module_mass_kg"), ("struct_racking_kg", "racking_kg")) if key in v}
    if "wind_cp_sensitivity" in v:
        out["cp_sensitivity"] = _cp_list(v)
    foundation = {**(_pile(v) if "pile_diameter_m" in v else {}), **(_lateral(v) if "lateral_diameter_m" in v else {})}
    return dict(out, foundation=foundation) if foundation else out


def structure(v):
    """The `pv.structure` section the stage reads (`epc_structures.wind_memorandum` input without `table`, which the ground layout gives), or {} when nothing was answered."""
    if "wind_method" not in v:
        return {}
    method = v["wind_method"]
    site = {"basic_wind_speed_ms": v["wind_speed_ms"], ("terrain" if method == "en1991-1-4" else "exposure"): v[LEVEL_KEY[method]]}
    out = {"method": method, "site": site, "coefficients": {"cp_net_pressure": v["wind_cp_pressure"], "cp_net_suction": v["wind_cp_suction"]}, "structure": _body(v)}
    return {"structure": dict(out, **_extras(v))}
