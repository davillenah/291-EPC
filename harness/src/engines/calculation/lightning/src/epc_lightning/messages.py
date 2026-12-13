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
    "err_document": {
        "en": "lightning memorandum input: {detail}",
        "es": "entrada de la memoria de rayos: {detail}",
    },
    "unverified": {
        "en": "Research-Derived, Pending Verification: formulas and constants come from research (no primary standard was read) and must be verified by a person before any use; probabilities, losses, soil data and the clearing time are inputs of the client.",
        "es": "Derivado de investigación, pendiente de verificación: las fórmulas y constantes provienen de una investigación (no se leyó ninguna norma primaria) y una persona debe verificarlas antes de cualquier uso; las probabilidades, las pérdidas, los datos del suelo y el tiempo de despeje son datos del cliente.",
    },
    "warn_terminals": {
        "en": "Whether a PV array and its frames need air terminals and how they join the lightning protection was not found in any source: the protection geometry here is a rolling-sphere check of the client's rod, not a design.",
        "es": 'No se halló en ninguna fuente si un generador FV y sus marcos necesitan terminales aéreos ni cómo se unen a la protección contra rayos: la geometría de protección es una comprobación por esfera rodante de la varilla del cliente, no un diseño.',
    },
    "warn_screening": {
        "en": "The touch and step check is a screening on the ground potential rise; the real layout's touch and step voltages are not calculated.",
        "es": 'La verificación de contacto y paso es un filtro sobre la elevación de potencial; no se calculan las tensiones de contacto y de paso de la disposición real.',
    },
    "warn_surge": {
        "en": 'Surge protection, the bonding between columns and the electrode lengths of IEC 62305-3 are not calculated.',
        "es": 'No se calculan la protección contra sobretensiones, la equipotencialidad entre columnas ni las longitudes de electrodo de IEC 62305-3.',
    },
    "src_record": {
        "en": 'Research record docs/governance/RESEARCH_PV_WIND_STRUCTURE.md (2026-11-30): two low-effort research passes; no primary standard was read.',
        "es": 'Registro de investigación docs/governance/RESEARCH_PV_WIND_STRUCTURE.md (2026-11-30): dos pasadas de investigación de bajo esfuerzo; no se leyó ninguna norma primaria.',
    },
    "src_iec2": {
        "en": "IEC 62305-2 style risk: collection area and dangerous events from a search snippet and the author's memory; probabilities and losses are the client's inputs.",
        "es": 'Riesgo al estilo de IEC 62305-2: área colectora y eventos peligrosos de un extracto de búsqueda y de la memoria del autor; las probabilidades y las pérdidas son datos del cliente.',
    },
    "src_iec1": {
        "en": 'IEC 62305-1 protection levels and rolling sphere: search snippets (a manual and blogs); the table was not read.',
        "es": 'Niveles de protección y esfera rodante de IEC 62305-1: extractos de búsqueda (un manual y blogs); no se leyó la tabla.',
    },
    "src_ieee80": {
        "en": 'IEEE Std 80 tolerable touch and step voltages: a secondary page and paper snippets; Cs is an input.',
        "es": 'Tensiones tolerables de contacto y de paso de IEEE Std 80: una página secundaria y extractos de artículos; Cs es un dato.',
    },
}


def text(code: str, **params) -> Dict[str, str]:
    """The message `code` in both languages, with its parameters filled in."""
    entry = MESSAGES[code]
    return {lang: entry[lang].format(**params) for lang in ("en", "es")}
