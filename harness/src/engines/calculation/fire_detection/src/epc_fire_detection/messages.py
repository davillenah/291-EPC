"""Every error the engine can raise, in English (source) and Spanish. A message is a code with two templates; `{name}` is filled in from the call (ADR-0039)."""
from typing import Dict

MESSAGES: Dict[str, Dict[str, str]] = {
    "err_number": {
        "en": "{field} must be a finite number {rule} (got {value!r})",
        "es": "{field} debe ser un número finito {rule} (recibido {value!r})",
    },
    "err_choice": {
        "en": "{field} must be one of {options} (got {value!r})",
        "es": "{field} debe ser uno de {options} (recibido {value!r})",
    },
    "err_no_layout": {
        "en": "no grid of at most {limit} detectors per room side satisfies the radius {radius_m:g} m and the area {area_m2} m2",
        "es": "ninguna grilla de hasta {limit} detectores por lado cumple el radio {radius_m:g} m y el área {area_m2} m2",
    },
    "err_document": {
        "en": "fire detection memorandum input: {detail}",
        "es": "entrada de la memoria de detección de incendios: {detail}",
    },
    "unverified": {
        "en": "Research-Derived, Pending Verification: the coverage radii and areas, the durations, the sound levels and the other constants come from research (no primary standard was read) and must be verified by a person before any use; the fire strategy, the risk assessment and the authority's requirements are inputs of the project.",
        "es": "Derivado de investigación, pendiente de verificación: los radios y áreas de cobertura, las duraciones, los niveles sonoros y las demás constantes provienen de una investigación (no se leyó ninguna norma primaria) y una persona debe verificarlas antes de cualquier uso; la estrategia de incendio, la evaluación de riesgo y los requisitos de la autoridad son datos del proyecto.",
    },
}


def text(code: str, **params) -> Dict[str, str]:
    """The message `code` in both languages, with its parameters filled in."""
    entry = MESSAGES[code]
    return {lang: entry[lang].format(**params) for lang in ("en", "es")}
