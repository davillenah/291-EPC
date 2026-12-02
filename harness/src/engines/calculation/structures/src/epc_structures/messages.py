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
    "err_height_range": {
        "en": "height {height_m:g} m is outside the range of the method ({low:g} to {high:g} m)",
        "es": "la altura {height_m:g} m está fuera del rango del método ({low:g} a {high:g} m)",
    },
    "err_document": {
        "en": "wind memorandum input: {detail}",
        "es": "entrada de la memoria de viento: {detail}",
    },
    "unverified": {
        "en": "Research-Derived, Pending Verification: formulas and constants come from research (no primary standard was read) and must be verified by a person before any use; the net pressure coefficients, the wind speed and the soil data are inputs of the client, not values of this engine.",
        "es": "Derivado de investigación, pendiente de verificación: las fórmulas y constantes provienen de una investigación (no se leyó ninguna norma primaria) y una persona debe verificarlas antes de cualquier uso; los coeficientes de presión neta, la velocidad del viento y los datos del suelo son datos del cliente, no valores de este motor.",
    },
}


def text(code: str, **params) -> Dict[str, str]:
    """The message `code` in both languages, with its parameters filled in."""
    entry = MESSAGES[code]
    return {lang: entry[lang].format(**params) for lang in ("en", "es")}
