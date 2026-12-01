"""PV-22 in stage 3: `economics.lifetime` adds the lifetime economics of the client's own figures; nothing is defaulted."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402

LIFE = {"years": 20, "discount_rate_pct": 8, "degradation_pct_year": 0.5, "price_escalation_pct_year": 2, "om_year": 1000, "om_escalation_pct_year": 2}


def stage(economics, days=365):
    document = T.PV.doc()
    document["weather"] = T.PV.weather(days=days)                  # a full year: SIM-23 refuses annual figures and economics from a shorter series
    return STAGES[2].run(T.ctx_with({"document": document, "economics": economics}))


class Lifetime(unittest.TestCase):
    def test_the_lifetime_block_appears_with_the_clients_figures(self):
        res = stage({"energy_price": 0.1, "currency": "ARS", "investment": 500000, "lifetime": LIFE})
        self.assertEqual(res.status, "ok")
        life = res.outputs["pv"]["technical_feasibility"]["economic"]["lifetime"]
        self.assertEqual(len(life["rows"]), 20)
        self.assertEqual(life["label"], "Research-Derived, Pending Verification")

    def test_without_lifetime_nothing_changes(self):
        res = stage({"energy_price": 0.1, "currency": "ARS", "investment": 500000})
        self.assertNotIn("lifetime", res.outputs["pv"]["technical_feasibility"]["economic"])

    def test_a_missing_figure_or_investment_blocks_the_stage_with_a_reason(self):
        for economics in ({"energy_price": 0.1, "lifetime": LIFE}, {"energy_price": 0.1, "investment": 1, "lifetime": {"years": 20}}):
            res = stage(economics)
            self.assertNotEqual(res.status, "ok")


class ShortWeather(unittest.TestCase):
    """SIM-23: a weather series shorter than a year gives no annual figure: a major finding says so and the economics are not calculated."""

    def test_72_hours_give_a_major_finding_no_economics_and_a_period_that_says_so(self):
        res = stage({"energy_price": 0.1, "currency": "ARS", "investment": 500000, "lifetime": LIFE}, days=3)
        pv = res.outputs["pv"]
        self.assertEqual(pv["period"], {"hours": 72.0, "annual": False})
        major = [f for f in res.findings if f["field"] == "period/not_annual"]
        self.assertEqual([f["severity"] for f in major], ["major"])
        self.assertTrue(major[0]["value"]["en"] and major[0]["value"]["es"])
        eco = pv["technical_feasibility"]["economic"]
        self.assertTrue("en" in eco and "saving_year" not in eco and "lifetime" not in eco)

    def test_a_full_year_has_no_such_finding_and_says_annual(self):
        res = stage({"energy_price": 0.1, "currency": "ARS", "investment": 500000})
        self.assertEqual(res.outputs["pv"]["period"], {"hours": 8760.0, "annual": True})
        self.assertFalse([f for f in res.findings if f["field"] == "period/not_annual"])

    def test_the_reports_never_say_per_year_for_a_short_series(self):
        from disciplines.electrical_lv.stages import rendering
        res = stage(None, days=3)
        text = lambda fn: " ".join(b.get("text", "") for b in fn({"result": res.outputs["pv"], "engine": {"name": "epc_pv", "version": "x"}}, "P")["blocks"] if b["type"] == "p")  # noqa: E731
        for fn in (rendering._pv_memo_report, rendering._pv_report):
            self.assertIn("in the 72 hours simulated (not a year)", text(fn))
            self.assertNotIn("kWh per year", text(fn))


class Judged(unittest.TestCase):
    """SIM-28: the feasibility is false while a major finding is open, and a payback longer than the client's lifetime is flagged."""

    def test_a_clean_run_is_feasible_with_no_open_major(self):
        tf = stage({"energy_price": 0.1, "currency": "ARS", "investment": 500000}).outputs["pv"]["technical_feasibility"]
        self.assertTrue(tf["feasible"])
        self.assertEqual(tf["open_major_findings"], [])

    def test_an_open_major_finding_makes_it_not_feasible_and_names_the_finding(self):
        document = T.PV.doc()
        document["weather"] = T.PV.weather(days=365)
        res = STAGES[2].run(T.ctx_with({"document": document, "dc_cables": {"length_m": 600, "ambient_c": 45, "installation": "single_on_surface"}}))
        tf = res.outputs["pv"]["technical_feasibility"]
        self.assertFalse(tf["feasible"])
        self.assertTrue(any(f.startswith("dc_cable/") for f in tf["open_major_findings"]), tf["open_major_findings"])

    def test_a_payback_longer_than_the_lifetime_is_flagged_in_both_languages(self):
        eco = stage({"energy_price": 0.1, "currency": "ARS", "investment": 5_000_000, "lifetime": LIFE}).outputs["pv"]["technical_feasibility"]["economic"]
        self.assertTrue(eco["payback_exceeds_lifetime"])
        self.assertTrue(eco["note"]["en"] and eco["note"]["es"])
        ok = stage({"energy_price": 5.0, "currency": "ARS", "investment": 1000, "lifetime": LIFE}).outputs["pv"]["technical_feasibility"]["economic"]
        self.assertNotIn("payback_exceeds_lifetime", ok)


if __name__ == "__main__":
    unittest.main()


class MemorandumSection(unittest.TestCase):
    def test_the_memorandum_gets_the_economics_section_only_when_the_client_gave_the_figures(self):
        from disciplines.electrical_lv.stages import rendering
        heads = lambda eco: [b["text"] for b in rendering._pv_memo_report({"result": stage(eco).outputs["pv"], "engine": {"name": "epc_pv", "version": "x"}}, "P")["blocks"] if b["type"] == "h"]  # noqa: E731
        self.assertIn("Economics over the lifetime", heads({"energy_price": 0.1, "investment": 500000, "lifetime": LIFE}))
        self.assertNotIn("Economics over the lifetime", heads({"energy_price": 0.1, "investment": 500000}))
