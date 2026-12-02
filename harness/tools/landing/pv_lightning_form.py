"""The lightning answers of the PV form (WND-11, WND-12, LGT-01): optional, advanced, never defaulted, all customer data; they become `engine_inputs.pv.lightning`.

The form proposes no probability, loss, flash density or resistance: the research found no table for them (`not_obtained` of the engine reference) and every one is the client's. The
exposure needs the location and the flash density (the density itself, or the thunderstorm days it is computed from); the size of the structure is taken from the site and the highest edge of the
tables unless the person types it. A group of answers (a risk component, a rod, the earthing, the electrodes) is asked together.
"""
LOCATIONS = ("surrounded_by_higher", "surrounded_by_same_height", "isolated", "isolated_on_hilltop")
LEVELS = ("I", "II", "III", "IV")
BODY_WEIGHTS = ("50", "70")
SELECTS = {"lightning_location": LOCATIONS, "lightning_protection_level": LEVELS, "lightning_body_weight_kg": BODY_WEIGHTS}
NUMBERS = ("lightning_thunderstorm_days", "lightning_ng_per_km2_year", "lightning_length_m", "lightning_width_m", "lightning_height_m", "lightning_risk_probability", "lightning_risk_loss",
           "lightning_rod_height_m", "lightning_rod_point_height_m", "earth_fault_current_a", "earth_resistance_ohm", "earth_fault_clearing_time_s", "earth_surface_resistivity_ohm_m",
           "earth_surface_layer_factor_cs", "earth_single_electrode_ohm", "earth_target_ohm", "earth_utilisation_factor")
FIELDS = tuple(SELECTS) + NUMBERS
RANGES = {"lightning_thunderstorm_days": (0.001, 400), "lightning_ng_per_km2_year": (0.001, 100), "lightning_length_m": (0.001, 1e5), "lightning_width_m": (0.001, 1e5), "lightning_height_m": (0.001, 1e3),
          "lightning_risk_probability": (0, 1), "lightning_risk_loss": (0, 1), "lightning_rod_height_m": (0.001, 1e3), "lightning_rod_point_height_m": (0.001, 1e3), "earth_fault_current_a": (0.001, 1e7),
          "earth_resistance_ohm": (0.0001, 1e5), "earth_fault_clearing_time_s": (0.001, 100), "earth_surface_resistivity_ohm_m": (0.001, 1e6), "earth_surface_layer_factor_cs": (0.001, 1),
          "earth_single_electrode_ohm": (0.001, 1e5), "earth_target_ohm": (0.001, 1e5), "earth_utilisation_factor": (0.001, 1)}
GROUPS = {"risk component": ("lightning_risk_probability", "lightning_risk_loss"), "rod": ("lightning_rod_height_m", "lightning_rod_point_height_m"),
          "electrodes": ("earth_single_electrode_ohm", "earth_target_ohm", "earth_utilisation_factor"),
          "earthing": ("earth_fault_current_a", "earth_resistance_ohm", "earth_fault_clearing_time_s", "earth_surface_resistivity_ohm_m")}
EXPOSURE_NEED = "lightning_location"
DENSITY = ("lightning_thunderstorm_days", "lightning_ng_per_km2_year")


def _value_problem(v):
    wrong = next((n for n, options in SELECTS.items() if n in v and v[n] not in options), None)
    if wrong:
        return {"code": "pv_range", "detail": wrong}
    return next(({"code": "pv_range", "detail": f"{n} {lo}..{hi}"} for n, (lo, hi) in RANGES.items() if n in v and not lo <= v[n] <= hi), None)


def _whole_group_problem(v):
    """A group (a risk component, a rod, the earthing, the electrodes) is given whole or not at all."""
    for names in GROUPS.values():
        given = [k for k in names if k in v]
        if given and len(given) < len(names):
            return {"code": "pv_missing", "detail": ", ".join(k for k in names if k not in v)}
    return None


def _group_problem(v):
    """The groups are whole, and the electrodes need the earthing they belong to."""
    whole = _whole_group_problem(v)
    if whole:
        return whole
    electrodes, earthing = GROUPS["electrodes"], GROUPS["earthing"]
    if all(k in v for k in electrodes) and not all(k in v for k in earthing):
        return {"code": "pv_missing", "detail": ", ".join(earthing)}
    return None


def _exposure_problem(v):
    """Anything of the lightning memorandum needs the exposure: the location and one of the two ways to give the flash density."""
    if not any(k in v for k in FIELDS):
        return None
    if EXPOSURE_NEED not in v:
        return {"code": "pv_missing", "detail": EXPOSURE_NEED}
    if not any(k in v for k in DENSITY):
        return {"code": "pv_missing", "detail": " or ".join(DENSITY)}
    return None


def problem(v, mode):
    """The first problem of the lightning answers as {code, detail}, or None."""
    if any(k in v for k in FIELDS) and mode != "ground":
        return {"code": "pv_range", "detail": "lightning answers are for a ground plant (the structure comes from the ground layout)"}
    return _value_problem(v) or _group_problem(v) or _exposure_problem(v)


def _site(v):
    return {"ng_per_km2_year": v["lightning_ng_per_km2_year"]} if "lightning_ng_per_km2_year" in v else {"thunderstorm_days": v["lightning_thunderstorm_days"]}


def _earthing(v):
    if "earth_fault_current_a" not in v:
        return {}
    out = {"fault_current_a": v["earth_fault_current_a"], "earthing_resistance_ohm": v["earth_resistance_ohm"], "fault_clearing_time_s": v["earth_fault_clearing_time_s"],
           "surface_resistivity_ohm_m": v["earth_surface_resistivity_ohm_m"]}
    if "earth_surface_layer_factor_cs" in v:
        out["surface_layer_factor_cs"] = v["earth_surface_layer_factor_cs"]
    if "lightning_body_weight_kg" in v:
        out["body_weight_kg"] = v["lightning_body_weight_kg"]
    if "earth_single_electrode_ohm" in v:
        out.update(single_electrode_resistance_ohm=v["earth_single_electrode_ohm"], target_ohm=v["earth_target_ohm"], utilisation_factor=v["earth_utilisation_factor"])
    return {"earthing": out}


def lightning(v):
    """The `pv.lightning` section the stage reads (`epc_lightning.lightning_memorandum` input), or {} when nothing was answered."""
    if "lightning_location" not in v:
        return {}
    size = {k: v[f"lightning_{k}"] for k in ("length_m", "width_m", "height_m") if f"lightning_{k}" in v}
    out = {"structure": dict({"location": v["lightning_location"]}, **size), "site": _site(v)}
    if "lightning_risk_probability" in v:
        out["risk"] = {"components": [{"name": "component given by the client", "probability": v["lightning_risk_probability"], "loss": v["lightning_risk_loss"]}]}
    if "lightning_protection_level" in v:
        out["protection_level"] = v["lightning_protection_level"]
    if "lightning_rod_height_m" in v:
        out["rods"] = {"rod_height_m": v["lightning_rod_height_m"], "point_height_m": v["lightning_rod_point_height_m"]}
    out.update(_earthing(v))
    return {"lightning": out}
