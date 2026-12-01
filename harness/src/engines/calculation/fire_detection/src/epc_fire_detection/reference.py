"""The research-derived reference data (`data/fire_detection_reference.json`, pending review) and the checked-number helpers shared by the modules."""
import json
import math
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict

from epc_fire_detection.errors import FireDetectionError

REFERENCE = Path(__file__).parent / "data" / "fire_detection_reference.json"
LABEL, STATUS = "Research-Derived, Pending Verification", "pending review"


@lru_cache(maxsize=None)
def reference() -> Dict[str, Any]:
    """The reference constants with their basis; every entry is pending review."""
    return json.loads(REFERENCE.read_text(encoding="utf-8"))


def number(value: Any, field: str, *, positive: bool = False, non_negative: bool = False) -> float:
    """A finite number; `positive` (> 0) or `non_negative` (>= 0) when asked."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise FireDetectionError("err_number", field=field, rule="", value=value)
    if positive and value <= 0:
        raise FireDetectionError("err_number", field=field, rule="above 0", value=value)
    if non_negative and value < 0:
        raise FireDetectionError("err_number", field=field, rule="not below 0", value=value)
    return float(value)


def choice(value: Any, field: str, options) -> str:
    if value not in options:
        raise FireDetectionError("err_choice", field=field, options=", ".join(sorted(options)), value=value)
    return value


def tag(result: Dict[str, Any]) -> Dict[str, Any]:
    """The result with the label and the status of the research-derived policy."""
    return dict(result, label=LABEL, status=STATUS)
