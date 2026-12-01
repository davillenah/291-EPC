"""PV-23: the O&M plan. Research-Derived, Pending Verification (data/om_reference.json): the tests check what is given, what is never invented, the client's override and the refusals."""
import unittest

from epc_pv import PvError, om_plan, om_reference


class OmPlan(unittest.TestCase):
    def tasks(self, **kw):
        return {t["id"]: t for t in om_plan(**kw)["tasks"]}

    def test_the_monthly_tasks_and_the_yearly_ones_come_from_the_reference(self):
        t = self.tasks()
        self.assertEqual([t[k]["every_months"] for k in ("visual_inspection", "production_comparison", "safety_labels")], [1, 1, 1])
        self.assertEqual((t["earthing_electrical_check"]["every_months"], t["thermography"]["every_months"]), (12, 48))
        self.assertEqual(t["visual_inspection"]["per_year"], 12.0)
        self.assertEqual(t["thermography"]["per_year"], 0.25)

    def test_an_interval_no_source_gave_is_never_invented(self):
        t = self.tasks()
        for ident in ("inverter_checks", "module_cleaning"):
            self.assertIsNone(t[ident]["every_months"])
            self.assertEqual((t[ident]["source"], t[ident]["per_year"]), ("none", None))

    def test_the_client_can_set_an_interval_and_it_wins(self):
        t = self.tasks(intervals_months={"module_cleaning": 3, "thermography": 24})
        self.assertEqual((t["module_cleaning"]["every_months"], t["module_cleaning"]["source"]), (3, "client"))
        self.assertEqual(t["thermography"]["every_months"], 24)

    def test_a_task_that_does_not_apply_can_be_left_out(self):
        self.assertNotIn("roof_maintenance", self.tasks(exclude=["roof_maintenance"]))

    def test_the_plan_is_labelled_lists_what_was_not_found_and_has_both_languages(self):
        plan = om_plan()
        self.assertEqual((plan["label"], plan["status"]), ("Research-Derived, Pending Verification", "pending review"))
        self.assertTrue({"spare_parts", "safety_procedures", "response_times", "string_and_combiner_checks"} <= {n["id"] for n in plan["not_found"]})
        self.assertTrue(all(t["en"] and t["es"] for t in plan["tasks"]) and all(n["en"] and n["es"] for n in plan["not_found"]))
        self.assertTrue(plan["warnings"][0]["en"] and plan["warnings"][0]["es"])
        self.assertEqual(plan, om_plan())

    def test_a_conflict_is_kept_not_hidden(self):
        self.assertIn("annual", self.tasks()["visual_inspection"]["conflict"])
        self.assertTrue(om_reference()["tasks"]["connection_torque_check"]["conflict"])

    def test_bad_input_is_refused_in_both_languages(self):
        for kw in ({"intervals_months": {"nope": 1}}, {"intervals_months": {"thermography": 0}}, {"intervals_months": {"thermography": 121}}, {"intervals_months": {"thermography": 2.5}},
                   {"intervals_months": {"thermography": True}}, {"exclude": ["nope"]}):
            with self.subTest(kw=kw), self.assertRaises(PvError) as ctx:
                om_plan(**kw)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


if __name__ == "__main__":
    unittest.main()
