"""The wind memorandum report (PVW-100, STR-01): the engine document as a report in both languages, every result in the nine fields of the client standard, the substitutions repeatable from the numbers."""
import copy
import unittest

from epc_report.pv import wind_memo as W

ASCE = {"q_pa": 969.236, "kz": 0.9186, "kzt": 1.0, "kd": 0.85, "ke": 1.0, "height_m": 6.6515, "effective_height_m": 6.6515, "exposure": "C", "method": "asce7", "basic_speed_ms": 45.0, "zg_m": 274.32, "alpha": 9.5,
        "q_coefficient": 0.613, "label": "Research-Derived, Pending Verification", "status": "pending review"}
GEO = {"area_m2": 161.5303, "centre_height_m": 6.3258, "depth_m": 1.303, "footprint_depth_m": 1.1284, "highest_edge_height_m": 6.6515, "length_m": 123.968, "lowest_edge_height_m": 6.0, "tilt_deg": 30.0}
CASE = {"cp_net": 1.0, "horizontal_n": 78280.49, "normal_n": 156560.98, "vertical_n": 135585.79}
STAB = {"checks": {"overturning": {"capacity_nm": 8788.91, "demand_nm": 844469.43, "ok": False, "utilisation": 96.0836}, "sliding": {"capacity_n": 0.0, "demand_n": 117420.74, "ok": False, "utilisation": None},
                   "uplift": {"capacity_n": 17577.81, "demand_n": 203378.68, "ok": False, "utilisation": 11.5702}},
        "extra_weight_by_check_n": {"overturning": 1857067.83, "sliding": 641337.03, "uplift": 206445.42}, "governing": "overturning", "per_support_shear_n": 2096.8, "per_support_tension_n": 29845.73, "required_ballast_kg": 189368.22,
        "label": "Research-Derived, Pending Verification", "status": "pending review",
        "inputs": {"weight_n": 19530.9, "horizontal_n": 78280.49, "uplift_n": 135585.79, "wind_height_m": 6.3258, "base_width_m": 1.0, "weight_lever_m": 0.5, "uplift_lever_m": 0.5, "friction": 0.3, "gamma_g": 0.9, "gamma_w": 1.5, "supports_per_line": 28}}
DOC = {"label": "Research-Derived, Pending Verification", "assumptions": [{"en": "Research-derived values.", "es": "Valores derivados de investigación."}], "warnings": ["w1"], "sources": ["s1"], "not_obtained": [{"en": "n1", "es": "n1 es"}],
       "results": {"wind": ASCE, "geometry": GEO, "forces": {"area_m2": 161.5303, "cases": {"pressure": CASE, "suction": CASE}, "label": "Research-Derived, Pending Verification", "pressure_pa": 969.236, "status": "pending review"},
                   "stability": STAB, "foundation": {}, "thermal": {}},
       "summary": {"resisted_by": "weight", "required_ballast_kg": 189368.22},
       "dead_load": {"modules": 52, "module_mass_kg": 38.3, "total_module_mass_kg": 1991.6, "per_metre_kg": 16.07, "racking_kg": None, "total_kg": None, "mass_source": "client", "label": "Research-Derived, Pending Verification", "status": "pending review"},
       "sensitivity": {"pressure_pa": 969.236, "area_m2": 161.5303, "rows": [{"cp_net": 0.5, "normal_n": 78280.49, "vertical_n": 67792.9, "horizontal_n": 39140.25}, {"cp_net": 1.0, "normal_n": 156560.98, "vertical_n": 135585.79, "horizontal_n": 78280.49}]}}
ORDER = ["Result", "Criterion", "Formula", "Inputs", "Substitution", "Intermediate results", "Evidence", "Normative reference", "Conclusion"]


def text(blocks):
    return str(blocks)

TRACE = {"catalogue": {"W-03": {"name": {"en": "n", "es": "n"}, "norm": ["x.rule"], "sources": [{"en": "Client data", "es": "Datos del cliente"}], "drawings": [], "assumptions": [], "evidence": []}},
         "norm_records": [{"id": "x.rule", "title": {"en": "A rule", "es": "Una regla"}, "status": "pending"}], "findings": [], "drawings": []}


class Trace(unittest.TestCase):
    def test_the_trace_index_closes_the_memorandum_only_when_trace_data_is_given(self):
        self.assertNotIn("Trace index", text(W.wind_report(DOC, "P", "en")["blocks"]))
        t = text(W.wind_report(DOC, "P", "es", TRACE)["blocks"])
        self.assertIn("Índice de trazabilidad", t)
        self.assertIn("x.rule", t)
        self.assertEqual(W.present(DOC), ["W-01", "W-02", "W-03", "W-04"])
        self.assertEqual(W.present(dict(DOC, dead_load=None)), ["W-01", "W-02", "W-03"])


class Report(unittest.TestCase):
    def test_every_result_has_its_nine_fields_in_order_and_the_entries_come_in_order(self):
        t = text(W.wind_report(DOC, "P", "en")["blocks"])
        for ident in ("[W-01] Velocity pressure", "[W-02] Wind forces on the table", "[W-03] Stability of the structure", "[W-04] Dead load of the modules"):
            self.assertIn(ident, t, ident)
        starts = [t.index(f"[W-0{n}]") for n in (1, 2, 3, 4)]
        self.assertEqual(starts, sorted(starts))
        first = t[starts[0]:starts[1]]
        positions = [first.index(f"'{f}'") for f in ORDER]
        self.assertEqual(positions, sorted(positions))
        es = text(W.wind_report(DOC, "P", "es")["blocks"])
        for f in ("Resultado", "Criterio", "Fórmula", "Datos de entrada", "Sustitución", "Resultados intermedios", "Evidencia", "Referencia normativa", "Conclusión", "[W-01] Presión de velocidad del viento"):
            self.assertIn(f, es, f)

    def test_the_pressure_substitution_can_be_redone_from_the_numbers_shown(self):
        t = text(W.wind_report(DOC, "P", "en")["blocks"])
        for v in ("K_z = 2.01 × (6.6515 / 274.32)^(2/9.5) = 0.9186", "q = 0.613 × 0.9186 × 1 × 0.85 × 1 × 45² = 969.236 Pa"):
            self.assertIn(v, t, v)
        kz = 2.01 * (6.6515 / 274.32) ** (2 / 9.5)
        self.assertAlmostEqual(kz, ASCE["kz"], places=3)
        self.assertAlmostEqual(0.613 * ASCE["kz"] * 0.85 * 45 ** 2, ASCE["q_pa"], delta=0.05)

    def test_the_stability_shows_demand_and_capacity_of_each_check_and_what_fails(self):
        t = text(W.wind_report(DOC, "P", "en")["blocks"])
        for v in ("844,469.43 N·m against 0.9 × 19,530.9 × 0.5 = 8788.91 N·m", "no capacity", "Does not hold: overturning, sliding, uplift", "189,368.22 kg", "(governing: overturning)"):
            self.assertIn(v, t, v)
        self.assertIn("No se cumple: vuelco, deslizamiento, levantamiento", text(W.wind_report(DOC, "P", "es")["blocks"]))
        self.assertIn("844.469,43 N·m", text(W.wind_report(DOC, "P", "es")["blocks"]))            # Spanish groups with a point and writes the decimal with a comma
        ok = copy.deepcopy(DOC)
        for c in ok["results"]["stability"]["checks"].values():
            c["ok"] = True
        self.assertIn("All the checks hold", text(W.wind_report(ok, "P", "en")["blocks"]))

    def test_the_forces_substitution_and_the_dead_load_entry(self):
        t = text(W.wind_report(DOC, "P", "en")["blocks"])
        self.assertIn("F_n = 969.236 × 1 × 161.5303 = 156,560.98 N", t)             # the number is shown as the memorandum writes it (as the engine returned it, with its thousands grouped)
        self.assertIn("G = 52 × 38.3 = 1991.6 kg;  g = 1991.6 / 123.968 = 16.07 kg/m", t)
        self.assertIn("not given (never estimated)", t)
        self.assertEqual(52 * 38.3, 1991.6)

    def test_a_dead_load_that_was_not_computed_is_said_and_a_missing_one_is_left_out(self):
        none = dict(copy.deepcopy(DOC), dead_load=None)
        self.assertIn("was not computed", text(W.wind_report(none, "P", "en")["blocks"]))
        gone = copy.deepcopy(DOC)
        del gone["dead_load"], gone["sensitivity"]
        t = text(W.wind_report(gone, "P", "en")["blocks"])
        self.assertNotIn("[W-04]", t)
        self.assertNotIn("Sensitivity", t)

    def test_the_en_method_has_its_own_substitution(self):
        en = {"method": "en1991-1-4", "terrain": "II", "height_m": 6.0, "effective_height_m": 6.0, "kr": 0.19, "cr": 0.34, "vm_ms": 10.2, "iv": 0.19, "qp_pa": 150.0, "qb_pa": 90.0, "air_density_kg_m3": 1.25, "basic_speed_ms": 30.0,
              "z0_m": 0.05, "orography_c0": 1.0, "directional_factor": 1.0, "season_factor": 1.0, "peak_factor_k": 3.5, "label": "Research-Derived, Pending Verification", "status": "pending review"}
        d = copy.deepcopy(DOC)
        d["results"]["wind"] = en
        t = text(W.wind_report(d, "P", "en")["blocks"])
        self.assertIn("q_p = (1 + 3.5 × 0.19) × 0.5 × 1.25 × 10.2² = 150 Pa", t)
        self.assertIn("c_r = 0.19 × ln(6 / 0.05) = 0.34", t)

    def test_the_foundation_and_thermal_tables_follow_when_the_engine_gave_them(self):
        d = copy.deepcopy(DOC)
        d["results"]["foundation"] = {"pile_pullout": {"capacity_n": 31415.9, "ok": True, "label": "x", "status": "y"}}
        self.assertIn("Foundation checks: pile_pullout", text(W.wind_report(d, "P", "en")["blocks"]))

    def test_each_check_with_its_data_and_the_thermal_movement_are_entries(self):
        tag = {"label": "Research-Derived, Pending Verification", "status": "pending review"}
        d = copy.deepcopy(DOC)
        d["results"]["foundation"] = {
            "pile_pullout": dict(tag, demand_n=1000.0, allowable_n=2000.0, safety_factor=2.0, utilisation=0.5, ok=True, shaft_capacity_n=3900.0, pile_weight_n=100.0),
            "lateral": dict(tag, demand_n=900.0, allowable_n=600.0, safety_factor=2.0, utilisation=1.5, ok=False, ultimate_lateral_n=1200.0, kp=3.0),
            "footing": dict(tag, eccentricity_m=0.1, q_max_pa=16000.0, q_min_pa=4000.0, allowable_pa=100000.0, utilisation=0.16, ok=True, full_contact=True, resultant_outside_base=False)}
        d["results"]["thermal"] = {"expansion": dict(tag, material="aluminium", alpha_per_k=2.3e-05, length_m=100.0, temperature_swing_k=50.0, expansion_mm=115.0),
                                   "joints": dict(tag, joints=8, movement_per_joint_mm=15.0, expansion_mm=115.0)}
        d["inputs"] = {"foundation": {"pile": {"diameter_m": 0.2, "length_m": 2.0, "skin_friction_pa": 3100.0},
                                      "lateral": {"diameter_m": 0.2, "length_m": 2.0, "unit_weight_n_m3": 18000.0, "friction_angle_deg": 30.0, "load_height_m": 1.0},
                                      "footing": {"vertical_n": 10000.0, "moment_nm": 1000.0, "width_m": 1.0, "length_m": 1.0}}}
        self.assertEqual(W.present(d)[4:], ["W-05", "W-06", "W-07", "W-08"])
        t = text(W.wind_report(d, "P", "en")["blocks"])
        for v in ("[W-05]", "allowable = 4000 / 2 = 2000 N", "[W-06]", "does not hold (utilisation 1.5)", "[W-07]", "e = 1000 / 10,000 = 0.1 m", "[W-08]", "expansion joints: 8"):
            self.assertIn(v, t, v)
        self.assertNotIn("Foundation checks:", t)
        es = text(W.wind_report(d, "P", "es")["blocks"])
        self.assertIn("[W-05] Fundación: arranque del pilote", es)
        self.assertIn("α = 2,3 × 10^-5 1/K", es)                               # a small coefficient is never rounded to 0,00
        self.assertIn("× (2)³ ×", es)
        from epc_report.core.numbers import text as written
        self.assertEqual(written("v = 27.4115² and 2.5³ m²", "es", 4), "v = 27,4115² and 2,5³ m²")          # a number with a power is still a number


if __name__ == "__main__":
    unittest.main()
