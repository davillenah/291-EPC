"""PV-22: lifetime economics. Research-Derived, Pending Verification; the checks use closed forms (zero rates) and the defining property of each indicator."""
import unittest

from epc_pv import PvError, lifetime_economics as life

BASE = dict(energy_kwh_year=100000.0, capex=80000.0, om_year=1000.0, price_kwh=0.1, years=20, discount_rate_pct=8.0, degradation_pct_year=0.5, price_escalation_pct_year=2.0, om_escalation_pct_year=2.0)


def calc(**kw):
    return life(**dict(BASE, **kw))


class Lifetime(unittest.TestCase):
    def test_zero_rates_give_closed_forms(self):
        got = calc(discount_rate_pct=0.0, degradation_pct_year=0.0, price_escalation_pct_year=0.0, om_escalation_pct_year=0.0)
        self.assertAlmostEqual(got["npv"], 20 * (100000 * 0.1 - 1000) - 80000, places=2)
        self.assertAlmostEqual(got["lcoe"], (80000 + 20 * 1000) / (20 * 100000), places=6)
        self.assertEqual(got["simple_payback_years"], round(80000 / 9000, 2))
        self.assertEqual(got["tlcc"], 100000.0)

    def test_the_npv_at_the_irr_is_zero(self):
        got = calc()
        irr = got["irr_pct"]
        self.assertIsNotNone(irr)
        flows = [r["cash_flow"] for r in got["rows"]]
        npv = sum(cf / (1 + irr / 100.0) ** n for n, cf in enumerate(flows, 1)) - BASE["capex"]
        self.assertAlmostEqual(npv, 0.0, delta=5.0)

    def test_degradation_and_a_higher_discount_rate_lower_the_npv(self):
        self.assertLess(calc(degradation_pct_year=3.0)["npv"], calc(degradation_pct_year=0.0)["npv"])
        self.assertLess(calc(discount_rate_pct=15.0)["npv"], calc(discount_rate_pct=5.0)["npv"])

    def test_a_plant_that_never_pays_back_has_no_payback_and_a_negative_irr(self):
        got = calc(capex=10_000_000.0)
        self.assertIsNone(got["simple_payback_years"])
        self.assertLess(got["irr_pct"], 0)
        self.assertLess(got["npv"], 0)

    def test_the_result_is_labelled_deterministic_and_has_a_row_per_year(self):
        a, b = calc(), calc()
        self.assertEqual(a, b)
        self.assertEqual(len(a["rows"]), 20)
        self.assertEqual((a["label"], a["status"]), ("Research-Derived, Pending Verification", "pending review"))
        self.assertTrue(a["assumptions"][0]["en"] and a["assumptions"][0]["es"])

    def test_nothing_is_defaulted_and_bad_values_are_refused_in_both_languages(self):
        with self.assertRaises(TypeError):
            life(energy_kwh_year=1, capex=1)
        for change in ({"years": 0}, {"years": 61}, {"years": 2.5}, {"capex": 0}, {"price_kwh": -1}, {"om_year": -1}, {"degradation_pct_year": 100}, {"discount_rate_pct": float("nan")}, {"capex": True}):
            with self.subTest(change=change), self.assertRaises(PvError) as ctx:
                calc(**change)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class Edges(unittest.TestCase):
    def test_a_discount_rate_of_minus_100_percent_is_refused(self):
        with self.assertRaises(PvError):
            calc(discount_rate_pct=-100.0)

    def test_a_plant_that_costs_more_to_run_than_it_earns_has_no_irr(self):
        self.assertIsNone(calc(om_year=1_000_000.0)["irr_pct"])


if __name__ == "__main__":
    unittest.main()
