"""Grouped stages: one stage of the table that runs several slices (the former stages of the 16-stage table) and returns one result.

The outputs of a grouped stage hold one section per slice, named by the slice slug; each section is exactly what the slice returned, so the
consumers that read a slice (`epc_calc_check`, the documents) keep their vocabulary. The slices run in order and the first one that does not finish
`ok` ends the stage with its status, its findings and its message (the message names the slice). A slice marked `optional` that is `not_available` (its inputs were not given) is skipped: it leaves no section and does not end the stage. The findings, the engine calls and the messages of the
slices that did run are kept.
"""
from disciplines.electrical_lv.stages.base import D24_UNKNOWN, Stage, StageResult
from disciplines.electrical_lv.stages.table import SLICES, slice_spec


class GroupedStage(Stage):
    """Subclasses give `slice_classes`: the slice classes in run order; each slice is built with the spec of its own number and slug."""

    wired = True
    slice_classes = {}                # {slice number: Stage subclass}

    def slices(self):
        return [(number, cls(slice_spec(number))) for number, cls in self.slice_classes.items()]

    @staticmethod
    def _left_out(part, res, skipped):
        """True when the slice is left out of the stage: an optional slice without its inputs, or a slice that needs the board chain while D24 supply data are Unknown (ADR-0054; its slug is added to `skipped`)."""
        if res.status != "not_available":
            return False
        if getattr(part, "optional", False):
            return True                   # an optional slice without its inputs is left out: no section, no status
        if res.reason == D24_UNKNOWN:
            skipped.append((part.spec.slug, res.message))
            return True                   # the board chain is not run (D24 unknown): the slices that do not need it (the plant) still run
        return False

    def _stopped(self, slug, res, findings, calls):
        """The stage ends with the status, the findings and the message of the first slice that did not finish ok (the message names the slice)."""
        text = f"{slug}: {res.message}" if res.message else slug
        return StageResult(self.number, res.status, findings=findings, engine_calls=calls, message=text, reason=res.reason)

    def _finished(self, sections, findings, calls, notes, skipped):
        if skipped and not sections:
            return self.result("not_available", message=skipped[0][1], reason=D24_UNKNOWN)
        if skipped:
            notes.append(f"not run, D24 unknown: {', '.join(slug for slug, _ in skipped)}")
        return self.result("ok", outputs=sections, findings=findings, engine_calls=calls, message="; ".join(notes))

    def execute(self, context):
        sections, findings, calls, notes, skipped = {}, [], [], [], []
        for number, part in self.slices():
            res = part._guarded(context)
            if self._left_out(part, res, skipped):
                continue
            findings += res.findings
            calls += res.engine_calls
            slug = SLICES[number][0]
            if res.status != "ok":
                return self._stopped(slug, res, findings, calls)
            sections[slug] = res.outputs
            notes += [f"{slug}: {res.message}"] if res.message else []
        return self._finished(sections, findings, calls, notes, skipped)
