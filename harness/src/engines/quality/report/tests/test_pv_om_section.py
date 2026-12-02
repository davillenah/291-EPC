"""The O&M section of the PV descriptive report (PV-23): read from the engine plan, both languages, left out without a plan."""
import unittest

from epc_report.pv import om_section as S

PLAN = {"tasks": [{"id": "visual_inspection", "en": "General visual inspection", "es": "Inspección visual general", "every_months": 1, "source": "research"},
                  {"id": "module_cleaning", "en": "Module cleaning", "es": "Limpieza de módulos", "every_months": None, "source": "none"}],
        "not_found": [{"id": "inverter_checks", "en": "x", "es": "y"}]}


class OmSection(unittest.TestCase):
    def test_without_a_plan_nothing_is_written(self):
        self.assertEqual(S.om_blocks("en", {}), [])

    def test_the_tasks_and_intervals_come_from_the_plan_in_both_languages(self):
        self.assertIn("General visual inspection", str(S.om_blocks("en", {"om_plan": PLAN})))
        text = str(S.om_blocks("es", {"om_plan": PLAN}))
        self.assertIn("Inspección visual general", text)
        self.assertIn("a indicar por el cliente", text)

    def test_what_the_research_did_not_find_is_listed(self):
        self.assertIn("inverter_checks", str(S.om_blocks("en", {"om_plan": PLAN})))


if __name__ == "__main__":
    unittest.main()
