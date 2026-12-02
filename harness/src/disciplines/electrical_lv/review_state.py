"""The review state of a transmittal follows the workflow (SIM-06): `submit`, `approve` and `issue` write it in the manifest, the signer of `approve` included, and rewrite the cover of the transmittal.

The manifest of a run is `draft` and unsigned. After that it is only these fields that change, through `ProjectStore.record_review`:
  submit_for_review -> `for_review`
  approve           -> `approved_for_construction` in production (the D21 guard has checked the norm records), `approved` in edit mode (the package says it is not for production); `signed` = the actor and the date
  issue             -> `issued` (the signature stays)
The cover PDF (`TR-NNN_transmittal.pdf`) is rendered again with that state, the signer and the open `major` findings; it is not one of the files of the manifest, so its hash is in none.
A new run of a signed revision is still refused (the revision is closed): a correction is a new revision.
"""
import copy
import tempfile
from pathlib import Path

from disciplines.electrical_lv.stages import structural_status as SS

REVIEW_STATUS = {"submit_for_review": "for_review", "approve": "approved", "issue": "issued"}


def _for_construction(manifest):
    """True when an approval may say `for construction`: production, and no structural approval that the scope requires is still pending (OD-16)."""
    return manifest.get("mode") != "edit" and not (manifest.get("structural") or {}).get("approval_pending")


def status_after(transition, manifest):
    """The `review_status` a manifest takes after a transition; None when the transition does not touch it."""
    if transition == "approve" and _for_construction(manifest):
        return "approved_for_construction"
    return REVIEW_STATUS.get(transition)


def accept_majors(manifest, signer, reason):
    """The findings of `manifest` with every open `major` one accepted: the reason and the engineer who accepted it stay in the finding (SIM-07)."""
    return [dict(f, status="accepted", accepted_reason=reason, accepted_by=signer) if f.get("severity") == "major" and f.get("status", "open") == "open" else f
            for f in manifest["findings"]]


def see_notes(findings, signer):
    """The open `note` findings once the engineer of record approved: seen by them (status `accepted`, reason `seen at approval`), so the manifest tells the seen ones from the new ones (SIM-17)."""
    return [dict(f, status="accepted", accepted_reason="seen at approval", accepted_by=signer) if f.get("severity") == "note" and f.get("status", "open") == "open" else f for f in findings]


def reviewed(manifest, transition, signer, date, accept_reason=None):
    """The manifest after `transition`: its `review_status`, for `approve` `signed`, and with a reason the open `major` findings accepted. None when nothing changes."""
    status = status_after(transition, manifest)
    if status is None:
        return None
    out = copy.deepcopy(manifest)
    out["review_status"] = status
    if accept_reason:
        out["findings"] = accept_majors(manifest, signer, accept_reason)
    if transition == "approve" and "findings" in out:
        out["findings"] = see_notes(out.get("findings", []), signer)
    if transition == "approve":
        out["signed"] = {"signer": signer, "date": date}
    return out


def _cover(store, token, manifest):
    """Render the cover of the transmittal again with the state of `manifest` (only when the run wrote one)."""
    rel = f"deliverables/{manifest['transmittal']}/{manifest['transmittal']}_transmittal.pdf"
    if not store.resolve(rel).is_file():
        return
    from disciplines.electrical_lv.stages import rendering
    project = manifest["title"].split()[0]
    profile = store.read_profile() or {}
    language = profile.get("language") or "en"
    structural = SS.cover_section(profile, [f["name"] for f in manifest["files"]], manifest["review_status"], language)
    data = rendering.transmittal_data(manifest["transmittal"], project, manifest["revision"], manifest["pipeline_run_id"], manifest["files"], manifest["normative_profile"]["norm_records"],
                                      manifest.get("mode", "production"), manifest["review_status"], manifest["signed"], manifest["findings"],
                                      index=rendering.deliverables_index(manifest["files"], language), structural=structural)
    with tempfile.TemporaryDirectory() as tmp:
        source, _call = rendering.render_transmittal(data, tmp, manifest["transmittal"])
        store.copy_deliverable(token, Path(tmp) / source, rel)


def reflect(store, token, transition, signer, date, accept_reason=None):
    """Apply `transition` to every manifest in force (not superseded): the manifest first, then its cover. Returns the transmittals changed."""
    changed = []
    for _rel, manifest in store.read_manifests():
        if manifest.get("superseded_by") is not None:
            continue
        new = reviewed(manifest, transition, signer, date, accept_reason)
        if new is None:
            continue
        store.record_review(token, new)
        _cover(store, token, new)
        changed.append(new["transmittal"])
    return changed
