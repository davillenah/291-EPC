"""ADR-0054, tranche 1, slice S6b (DFN-05): the structural status is stated, separately from the PV study, in the documents, the cover and the manifest.

A project of the new flow with the intent `analysis only` gets its PV study made, reviewed and approved while the structural approval reads NOT EVALUATED, and every document and the cover say
so side by side (owner, 2026-12-02). A package is never "approved for construction" while the structural approval its scope requires is pending (OD-16). The old flow prints nothing new.
"""
import io
import re
import sys
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthetic_lv as S                                   # noqa: E402
from test_definition_unknown import FOLDER, NewFlowRun     # noqa: E402

from disciplines.electrical_lv import review_state                          # noqa: E402
from disciplines.electrical_lv.stages import structural_status as SS         # noqa: E402


def docx_text(path):
    xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf8", "ignore")
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xml))


def pdf_text(path):
    from pypdf import PdfReader
    return " ".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)


class AnalysisOnlyRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_ = NewFlowRun(drawing_date="2026-03-04", folder=FOLDER)
        cls.run_.init(unknown=(), drop=(), extra={"connection_type": "grid_tied", "structural_intent": {"scope": "analysis_only"}})
        cls.run_.complete_definition()
        cls.code, cls.answer = cls.run_.run()
        cls.docs = cls.run_.project / "deliverables" / "TR-001" / "06_DOCUMENTS"

    @classmethod
    def tearDownClass(cls):
        cls.run_.cleanup()

    def test_the_run_reaches_the_end(self):
        self.assertEqual(self.code, 0, self.answer)

    def test_the_manifest_carries_the_structural_status_and_no_pending_approval(self):
        manifest = S.read_json(self.run_.manifests()[0])
        self.assertEqual(manifest["structural"], {"scope": "analysis_only", "analysis": SS.NOT_COMPUTED, "approval": "NOT EVALUATED", "approval_pending": False})

    def test_every_rendered_document_opens_with_the_three_lines(self):
        files = sorted(self.docs.glob("*.docx"))
        self.assertTrue(files)
        for path in files:
            with self.subTest(document=path.name):
                text = docx_text(path)
                self.assertIn("Structural approval: NOT EVALUATED", text)
                self.assertIn("PV study: DRAFT", text)
                self.assertIn("Structural analysis: NOT COMPUTED", text)

    def test_the_cover_states_both_statuses_and_follows_the_review(self):
        cover = self.run_.project / "deliverables" / "TR-001" / "TR-001_transmittal.pdf"
        self.assertIn("Structural approval: NOT EVALUATED", pdf_text(cover))
        S.envelope(self.run_.root, "submit", self.run_.code, *S.ORCHESTRATOR)
        approved = S.envelope(self.run_.root, "approve", self.run_.code, *S.ENGINEER)[1]
        self.assertTrue(approved["ok"], approved)
        after = pdf_text(cover)
        self.assertIn("PV study: APPROVED", after)
        self.assertIn("Structural approval: NOT EVALUATED", after)             # the PV study is approved; the structural approval is another thing and stays what it is

    def test_the_old_flow_prints_no_structural_line(self):
        run = S.SyntheticRun(drawing_date="2026-03-04", folder=FOLDER)
        self.addCleanup(run.cleanup)
        run.init()
        run.run()
        docs = run.project / "deliverables" / "TR-001" / "06_DOCUMENTS"
        self.assertTrue(list(docs.glob("*.docx")))
        for path in docs.glob("*.docx"):
            self.assertNotIn("Structural approval", docx_text(path), path.name)
        self.assertNotIn("structural", S.read_json(run.manifests()[0]))


class ApprovalForConstructionTests(unittest.TestCase):
    def manifest(self, **structural):
        return {"mode": "production", **({"structural": structural} if structural else {})}

    def test_a_pending_structural_approval_is_never_approved_for_construction(self):
        self.assertEqual(review_state.status_after("approve", self.manifest(approval_pending=True)), "approved")

    def test_without_a_pending_one_production_approves_for_construction_as_before(self):
        self.assertEqual(review_state.status_after("approve", self.manifest(approval_pending=False)), "approved_for_construction")
        self.assertEqual(review_state.status_after("approve", self.manifest()), "approved_for_construction")

    def test_edit_mode_is_still_approved_and_the_other_transitions_are_unchanged(self):
        self.assertEqual(review_state.status_after("approve", {"mode": "edit", "structural": {"approval_pending": False}}), "approved")
        for transition, status in (("submit_for_review", "for_review"), ("issue", "issued")):
            self.assertEqual(review_state.status_after(transition, self.manifest(approval_pending=True)), status)


class SectionTests(unittest.TestCase):
    def test_the_blocks_of_a_project_that_is_not_of_the_new_flow_are_empty(self):
        self.assertEqual(SS.manifest_block({}, []), {})
        self.assertEqual(SS.cover_section({}, [], "draft")[1], "")
        self.assertIsNone(SS.document_block({}, [], "draft"))

    def test_the_data_marked_unknown_are_named_in_the_block_and_on_the_cover(self):
        profile = {"definition": {"flow": "definition", "unknown": ["supply.earthing_system", "supply.short_circuit_level"]}}
        self.assertIn("Data marked Unknown (to be obtained): supply.earthing_system, supply.short_circuit_level", SS.document_block(profile, [], "draft")["items"])
        self.assertIn("Datos marcados como desconocidos (a obtener): supply.earthing_system", SS.cover_section(profile, [], "draft", "es")[1])
        self.assertEqual(SS.unknown_line({"definition": {"flow": "definition"}}), [])

    def test_the_cover_section_and_the_document_block_follow_the_language(self):
        profile = {"definition": {"flow": "definition", "structural_intent": {"scope": "approval_required", "approver": ["external_structural_engineer"]}}}
        title, text = SS.cover_section(profile, ["wind_memorandum"], "for_review", "es")
        self.assertEqual(title, "Estado estructural")
        self.assertIn("Aprobacion estructural: REQUIERE INGENIERO EXTERNO", text)
        self.assertEqual(SS.document_block(profile, ["wind_memorandum"], "draft")["items"][0], "PV study: DRAFT")
        self.assertTrue(SS.manifest_block(profile, [])["structural"]["approval_pending"])


if __name__ == "__main__":
    unittest.main()
