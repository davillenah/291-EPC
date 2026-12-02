"""The structural intent of a project of the new flow and the three separate results it gives (ADR-0054, tranche 1; owner, 2026-12-02).

Structural analysis is not structural approval. Harness calculates, evaluates, documents and traces; it never approves. A pending structural approval does not block the PV study nor make
it infeasible when the intent is "analysis only" or "no structural analysis": the study is made, issued and valid as a PV study, and the documents say, side by side, what the PV study is and
what the structural approval is. A package cannot be "approved for construction" while the structural approval its scope requires is pending (OD-16).

A project that is not of the new flow has no `definition` section: nothing here changes it.
"""
SCOPES = ("none", "analysis_only", "approval_required")
DEFAULT_SCOPE = "analysis_only"                       # the owner's default when the intent is absent
EXTERNAL = "external_structural_engineer"
STRUCTURE_FIELD = "structure/"                        # the prefix of the findings of the wind and structure memorandum

NOT_REQUESTED, NOT_EVALUATED, EXTERNAL_ENGINEER = "NOT REQUESTED", "NOT EVALUATED", "EXTERNAL ENGINEER REQUIRED"
COMPUTED, NOT_COMPUTED = "COMPUTED, informative (inputs not verified)", "NOT COMPUTED (inputs not given)"
ES = {NOT_REQUESTED: "NO SOLICITADO", NOT_EVALUATED: "NO EVALUADA", EXTERNAL_ENGINEER: "REQUIERE INGENIERO EXTERNO", COMPUTED: "CALCULADO, informativo (datos sin verificar)",
      NOT_COMPUTED: "NO CALCULADO (faltan datos)", "DRAFT": "BORRADOR", "FOR REVIEW": "EN REVISION", "APPROVED": "APROBADO", "ISSUED": "EMITIDO"}
PV_STUDY = {"draft": "DRAFT", "for_review": "FOR REVIEW", "approved": "APPROVED", "approved_for_construction": "APPROVED", "issued": "ISSUED"}
LABELS = {"en": ("Structural analysis", "Structural approval", "PV study"), "es": ("Analisis estructural", "Aprobacion estructural", "Estudio fotovoltaico")}


def intent_of(profile):
    """{scope, approver} of the structural intent of a project of the new flow (analysis only when it gave none); None for any other project."""
    definition = (profile or {}).get("definition")
    if not isinstance(definition, dict):
        return None
    intent = definition.get("structural_intent") or {}
    return {"scope": intent.get("scope") or DEFAULT_SCOPE, "approver": list(intent.get("approver") or [])}


def informative(profile):
    """True for a project of the new flow whose intent is `none` or `analysis_only`: its structural findings are informative and never block the PV study."""
    intent = intent_of(profile)
    return intent is not None and intent["scope"] != "approval_required"


def without_structure(profile, section):
    """The PV section without the wind and structure memorandum input when the intent is `none` (the analysis was not requested); the lightning memorandum is not part of it."""
    intent = intent_of(profile)
    return dict(section, structure=None) if intent is not None and intent["scope"] == "none" else section


def adapt(profile, findings):
    """The findings of the structure memorandum as informative notes when the intent is `none` or `analysis_only` (the analysis is made, on inputs nobody has verified: it is not a verdict)."""
    if not informative(profile):
        return findings
    return [dict(f, severity="note") if str(f.get("field", "")).startswith(STRUCTURE_FIELD) and f.get("severity") == "major" else f for f in findings]


def _approval(intent):
    if intent["scope"] == "none":
        return NOT_REQUESTED
    return EXTERNAL_ENGINEER if EXTERNAL in intent["approver"] else NOT_EVALUATED


def _analysis(intent, computed):
    if intent["scope"] == "none":
        return NOT_REQUESTED
    return COMPUTED if computed else NOT_COMPUTED


def status_of(profile, documents):
    """The structural status of a project of the new flow: {scope, analysis, approval, approval_pending}; None for any other project. `documents` are the names of the documents of the run:
    the analysis is computed when the wind memorandum is among them. The approval word is only ever one of the three above: a person sets any other."""
    intent = intent_of(profile)
    if intent is None:
        return None
    return {"scope": intent["scope"], "analysis": _analysis(intent, "wind_memorandum" in documents), "approval": _approval(intent),
            "approval_pending": intent["scope"] == "approval_required"}


def lines(status, review_status, language="en"):
    """The three lines that sit side by side in a document (`PV study`, `Structural analysis`, `Structural approval`), in English or Spanish; [] when there is no status."""
    if status is None:
        return []
    es = language == "es"
    analysis, approval, study = LABELS["es" if es else "en"]
    word = lambda w: ES.get(w, w) if es else w            # noqa: E731
    return [f"{study}: {word(PV_STUDY.get(review_status, 'DRAFT'))}", f"{analysis}: {word(status['analysis'])}", f"{approval}: {word(status['approval'])}"]


def manifest_block(profile, documents):
    """The `structural` block of the manifest of a project of the new flow (what the approval guard of OD-16 reads); {} for any other project."""
    status = status_of(profile, documents)
    return {} if status is None else {"structural": status}


def cover_section(profile, documents, review_status, language="en"):
    """[title, text] of the structural status for the cover of the transmittal, empty text when the project is not of the new flow."""
    title = "Estado estructural" if language == "es" else "Structural status"
    return [title, "\n".join(lines(status_of(profile, documents), review_status, language) + unknown_line(profile, language))]


def document_block(profile, documents, review_status, language="en"):
    """The block that opens a rendered document: the three lines side by side; None for a project that is not of the new flow."""
    shown = lines(status_of(profile, documents), review_status, language) + unknown_line(profile, language)
    return {"type": "bullets", "items": shown} if shown else None


def unknown_line(profile, language="en"):
    """[line] naming the data the project marked Unknown (to be obtained), in English or Spanish; [] when there is none (ADR-0054: the documents say what is unknown)."""
    unknown = ((profile or {}).get("definition") or {}).get("unknown") or []
    label = "Datos marcados como desconocidos (a obtener)" if language == "es" else "Data marked Unknown (to be obtained)"
    return [f"{label}: {', '.join(unknown)}"] if unknown else []
