"""The bonding conductor of the array frames (PV-17): its minimum cross-section by material, with and without lightning protection.

Research-Derived, Pending Verification: the values come from `data/earthing_reference.json` (secondary sources, no standard text read); the norm register has a record for each one,
all `pending`. Where a source gives a smaller value (4 mm2 copper) the larger governs. A steel conductor with lightning protection is not sized (no source). The harness does not
decide whether every conductive part must be bonded or how the DC side is earthed: `notes()` gives those research findings as text in English and Spanish.
"""
import json
from functools import lru_cache
from typing import Any, Dict, List

from epc_pv import config
from epc_pv.messages import text
from epc_pv.model import PvError

REFERENCE = config.HERE / "data" / "earthing_reference.json"
MATERIALS = ("copper", "aluminium", "steel")


@lru_cache(maxsize=None)
def reference() -> Dict[str, Any]:
    """The research-derived reference of the earthing (pending review)."""
    return json.loads(REFERENCE.read_text(encoding="utf-8"))


def notes() -> List[Dict[str, Any]]:
    """The qualitative findings (DC functional earth, frame bonding): [{id, en, es, source}], each Research-Derived, Pending Verification."""
    return [{"id": k, "en": v["en"], "es": v["es"], "source": v["source"]} for k, v in reference()["notes"].items()]


def bonding_conductor(material: str = "copper", lightning_protection: bool = False) -> Dict[str, Any]:
    """The minimum section of the frame bonding conductor: {material, lightning_protection, min_mm2 (None when no source gave one), reasons, label, status}."""
    if material not in MATERIALS or not isinstance(lightning_protection, bool):
        raise PvError("err_earthing_input", materials=", ".join(MATERIALS))
    ref = reference()
    bonding = ref["bonding_conductor"]
    table = bonding["min_mm2_with_lightning_protection"] if lightning_protection else bonding["min_mm2"]
    value = table[material]
    reasons = [f"{material}: {value} mm2" + (" with lightning protection" if lightning_protection else "") if value is not None else bonding["steel_with_lightning_note"]]
    if material == "copper":
        reasons.append("a source giving 4 mm2 was set aside: the larger value governs")
    reasons.append("the split by mechanical protection and the rule that the conductor follows the DC cables were not confirmed")
    out = {"material": material, "lightning_protection": lightning_protection, "min_mm2": value, "reasons": reasons, "label": ref["label"], "status": ref["status"]}
    if value is None:
        out["message"] = text("earthing_not_sized", material=material)
    return out
