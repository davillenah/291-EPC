"""The array entries of the PV memorandum (PVW-100): C-05/07/08, C-09, C-10 and C-13 in the nine fields, with the substitution repeatable from the numbers shown (checked against the engine trace)."""
import math
import unittest

from epc_report.pv import array_entries as A

MODULE = {"voc_v": 49.5, "vmp_v": 41.3, "isc_a": 18.49, "imp_a": 17.44, "pmax_w": 720.0, "beta_voc_pct_c": -0.27, "beta_vmp_pct_c": -0.34}
INVERTER = {"vdc_max_v": 1100.0, "mppt_v_min": 400.0, "mppt_v_max": 1000.0, "i_max_input_a": 40.0, "isc_max_input_a": 60.0, "n_mppt": 2, "pac0_w": 100000.0}
SPEC = {"module": MODULE, "inverter": INVERTER}
ORDER = ["Result", "Criterion", "Formula", "Inputs", "Substitution", "Intermediate results", "Evidence", "Normative reference", "Conclusion"]


def array():
    rng = {"s_min": 12, "s_max": 20}                 # what epc_pv.strings gives for this module and inverter at -5 C and 70 C
    tr = {"t_min_c": -5.0, "t_cell_max_c": 70.0, "beta_voc_pct_c": -0.27, "beta_vmp_pct_c": -0.34, "voc_cold_v": 53.5095, "vmp_cold_v": 45.5126, "vmp_hot_v": 34.9811, "s_max_voc": 20.5571, "s_max_mppt": 21.9719, "s_min_raw": 11.4347}
    return {"id": "A1", "modules": 52, "inverters": 1, "inverter_ac_kw": 100.0, "dc_kwp": 37.44, "ac_kw": 100.0, "dc_ac_ratio": 0.3744, "poa_kwh_m2": 1900.0, "ac_kwh": 55619.162, "clipping_kwh": 0.0, "dc_kwh": 57000.0,
            "specific_yield_kwh_kwp": 1485.5, "performance_ratio": 0.7819, "capacity_factor": round(55619.162 / (100.0 * 8760), 5),
            "strings": {"n_series": 13, "series_range": rng, "trace": tr, "strings": 4, "strings_per_inverter": 4, "strings_per_mppt": 2, "strings_per_mppt_limit": 2}}


def text(blocks):
    return str(blocks)


class Entries(unittest.TestCase):
    def test_the_series_entry_has_nine_fields_and_a_substitution_that_repeats_the_range(self):
        a = array()
        t = text(A.series_entry("en", a, SPEC))
        pos = [t.index(f"'{f}'") for f in ORDER]
        self.assertEqual(pos, sorted(pos))
        tr = a["strings"]["trace"]
        self.assertIn(f"V_oc,cold = 49.5 × (1 + -0.27/100 × (-5 − 25)) = {A.M.number(tr['voc_cold_v'])}", t)
        self.assertEqual(min(math.floor(tr["s_max_voc"]), math.floor(tr["s_max_mppt"])), a["strings"]["series_range"]["s_max"])
        self.assertIn("modules in series are inside the range", t)
        self.assertIn("módulos en serie están dentro", text(A.series_entry("es", a, SPEC)))

    def test_without_the_trace_or_the_data_the_short_form_is_used(self):
        a = array()
        del a["strings"]["trace"]
        self.assertIsNone(A.series_entry("en", a, SPEC))
        self.assertIsNone(A.series_entry("en", array(), {}))

    def test_the_mppt_entry_repeats_the_current_limit(self):
        t = text(A.mppt_entry("en", array(), SPEC))
        self.assertIn("strings per inverter = ceil(4 / 1) = 4;  N_p = ceil(4 / 2) = 2;  limit = floor(40 / 17.44) = 2", t)
        self.assertIn("do not exceed the limit", t)
        self.assertEqual(math.floor(40 / 17.44), 2)

    def test_the_ratio_entry_is_not_verified_and_repeats_the_arithmetic(self):
        t = text(A.ratio_entry("en", array(), SPEC))
        self.assertIn("P_dc = 52 × 720 / 1000 = 37.44 kWp", t)
        self.assertIn("Not verified", t)
        self.assertAlmostEqual(52 * 720 / 1000 / 100.0, 0.3744, places=4)

    def test_the_energy_entry_uses_a_year_only_when_the_engine_figure_agrees(self):
        a = array()
        self.assertEqual(A.annual_hours(a), 8760)
        self.assertIsNone(A.annual_hours(dict(a, capacity_factor=0.9)))
        without = str(A.energy_entry("en", a, None))
        self.assertIn("(from the engine: the hours", without)
        self.assertNotIn("× not available", without)
        t = text(A.energy_entry("en", a, 8760))
        self.assertIn("Y_f = 55619.162 / 37.44 = 1485.5 kWh/kWp", t)
        self.assertIn("Not verified", t)


if __name__ == "__main__":
    unittest.main()
