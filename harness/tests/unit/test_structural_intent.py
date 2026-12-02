"""ADR-0054, tranche 1, slice S6a (DFN-05): the structural intent changes how the structure memorandum counts, only for a project of the new flow.

`none`: the wind and structure memorandum is not made. `analysis_only` (the default): it is made, informative, and its failing checks are notes: they do not make the project infeasible
and do not stop `approve` and `issue`. `approval_required`: today's behaviour (a failed check is a major finding). A project that is not of the new flow does not change at all.
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T                      # noqa: E402
import test_pv_structure_stage as TS           # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES   # noqa: E402
from disciplines.electrical_lv.stages import structural_status as SS   # noqa: E402


def failing_section():
    sec = TS.section(lightning=False)
    sec["structure"]["foundation"]["pile"]["length_m"] = 0.05             # a pile too short to take the tension: the stability check fails
    return sec


def stage(scope=None, new_flow=True, **kw):
    ctx = T.ctx_with(failing_section())
    ctx.profile = dict(ctx.profile or {})
    if new_flow:
        ctx.profile["definition"] = {"flow": "definition", **({"structural_intent": {"scope": scope}} if scope else {})}
    return STAGES[2].run(ctx)


def check(res):
    return [f for f in res.findings if f["field"] == "structure/wind_check"]


class ScopeTests(unittest.TestCase):
    def test_an_old_flow_project_keeps_the_major_finding_and_the_infeasibility(self):
        res = stage(new_flow=False)
        self.assertEqual([f["severity"] for f in check(res)], ["major"])
        self.assertFalse(res.outputs["pv"]["technical_feasibility"]["feasible"])

    def test_analysis_only_is_the_default_and_makes_the_check_a_note(self):
        for scope in (None, "analysis_only"):
            with self.subTest(scope=scope):
                res = stage(scope)
                self.assertEqual([f["severity"] for f in check(res)], ["note"])
                self.assertTrue(res.outputs["pv"]["technical_feasibility"]["feasible"])
                self.assertIn("wind_memorandum", res.outputs["pv"])

    def test_approval_required_keeps_the_major_finding(self):
        res = stage("approval_required")
        self.assertEqual([f["severity"] for f in check(res)], ["major"])
        self.assertFalse(res.outputs["pv"]["technical_feasibility"]["feasible"])

    def test_no_structural_analysis_does_not_make_the_memorandum(self):
        res = stage("none")
        self.assertNotIn("wind_memorandum", res.outputs["pv"])
        self.assertFalse(check(res))
        self.assertTrue(res.outputs["pv"]["technical_feasibility"]["feasible"])

    def test_the_other_findings_are_not_touched(self):
        informative, old = stage("analysis_only"), stage(new_flow=False)
        other = lambda r: sorted((f["field"], f["severity"]) for f in r.findings if f["field"] != "structure/wind_check")      # noqa: E731
        self.assertEqual(other(informative), other(old))


class StatusTests(unittest.TestCase):
    def profile(self, **intent):
        return {"definition": {"flow": "definition", "structural_intent": intent}}

    def test_a_project_that_is_not_of_the_new_flow_has_no_status(self):
        self.assertIsNone(SS.status_of({}, []))
        self.assertEqual(SS.lines(None, "draft"), [])

    def test_the_approval_word_is_one_of_three_and_never_approved(self):
        cases = ((dict(scope="none"), SS.NOT_REQUESTED), (dict(scope="analysis_only"), SS.NOT_EVALUATED),
                 (dict(scope="analysis_only", approver=["external_structural_engineer"]), SS.EXTERNAL_ENGINEER),
                 (dict(scope="approval_required", approver=["client"]), SS.NOT_EVALUATED), (dict(scope="approval_required", approver=["external_structural_engineer"]), SS.EXTERNAL_ENGINEER))
        for intent, word in cases:
            with self.subTest(intent=intent):
                self.assertEqual(SS.status_of(self.profile(**intent), ["wind_memorandum"])["approval"], word)

    def test_the_analysis_is_computed_only_when_the_memorandum_exists(self):
        profile = self.profile(scope="analysis_only")
        self.assertEqual(SS.status_of(profile, ["wind_memorandum"])["analysis"], SS.COMPUTED)
        self.assertEqual(SS.status_of(profile, [])["analysis"], SS.NOT_COMPUTED)
        self.assertEqual(SS.status_of(self.profile(scope="none"), ["wind_memorandum"])["analysis"], SS.NOT_REQUESTED)

    def test_the_approval_is_pending_only_when_the_scope_requires_it(self):
        self.assertTrue(SS.status_of(self.profile(scope="approval_required"), [])["approval_pending"])
        self.assertFalse(SS.status_of(self.profile(scope="analysis_only"), [])["approval_pending"])

    def test_the_three_lines_sit_side_by_side_in_both_languages(self):
        status = SS.status_of(self.profile(scope="analysis_only"), ["wind_memorandum"])
        self.assertEqual(SS.lines(status, "approved"), ["PV study: APPROVED", "Structural analysis: COMPUTED, informative (inputs not verified)", "Structural approval: NOT EVALUATED"])
        es = SS.lines(status, "approved", "es")
        self.assertEqual((es[0], es[2]), ("Estudio fotovoltaico: APROBADO", "Aprobacion estructural: NO EVALUADA"))
        self.assertEqual(SS.lines(status, "for_review")[0], "PV study: FOR REVIEW")


if __name__ == "__main__":
    unittest.main()
