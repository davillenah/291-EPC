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
    "warn_block": {
        "en": 'The table is treated as one block with a single net coefficient for pressure and one for suction: no edge or corner zones, no row shielding, no dynamic amplification (flutter, galloping, vortex shedding) and no load combinations with snow or thermal loads.',
        "es": 'La mesa se trata como un solo bloque con un coeficiente neto de presión y otro de succión: sin zonas de borde ni de esquina, sin apantallamiento entre filas, sin amplificación dinámica (flameo, galope, desprendimiento de vórtices) y sin combinaciones de carga con nieve ni cargas térmicas.',
    },
    "warn_raised": {
        "en": "A raised, exposed table may be outside the validity of the coefficients of the standards (a source says wind-tunnel data would be needed): the coefficients are the client's and must be justified.",
        "es": 'Una mesa elevada y expuesta puede quedar fuera del campo de validez de los coeficientes de las normas (una fuente dice que harían falta datos de túnel de viento): los coeficientes son del cliente y deben justificarse.',
    },
    "warn_direction": {
        "en": 'Wind from one direction at a time; the stability model is two support lines across the wind.',
        "es": 'Viento de una dirección por vez; el modelo de estabilidad es de dos líneas de apoyo transversales al viento.',
    },
    "warn_long": {
        "en": 'The run is {length} m long: thermal expansion joints and the variation of wind along the length are not designed here.',
        "es": 'El tramo mide {length} m de largo: las juntas de dilatación térmica y la variación del viento a lo largo del tramo no se diseñan aquí.',
    },
    "src_record": {
        "en": 'Research record docs/governance/RESEARCH_PV_WIND_STRUCTURE.md (2026-11-30): two low-effort research passes; no primary standard was read.',
        "es": 'Registro de investigación docs/governance/RESEARCH_PV_WIND_STRUCTURE.md (2026-11-30): dos pasadas de investigación de bajo esfuerzo; no se leyó ninguna norma primaria.',
    },
    "src_en1991": {
        "en": "EN 1991-1-4 (terrain categories, roughness and peak velocity pressure): constants from a secondary page and the author's memory; Table 7.6 and the national annex were not obtained.",
        "es": 'EN 1991-1-4 (categorías de terreno, rugosidad y presión de velocidad pico): constantes de una página secundaria y de la memoria del autor; no se obtuvieron la Tabla 7.6 ni el anexo nacional.',
    },
    "src_asce": {
        "en": 'ASCE 7-16/7-22 chapter 26 (exposure constants, velocity pressure): search snippets; chapter 29 coefficients were not obtained.',
        "es": 'ASCE 7-16/7-22 capítulo 26 (constantes de exposición, presión de velocidad): extractos de búsqueda; no se obtuvieron los coeficientes del capítulo 29.',
    },
    "src_statics": {
        "en": "Statics of sliding, overturning and uplift: textbook equilibrium; the partial factors and the friction coefficient are the client's inputs.",
        "es": 'Estática de deslizamiento, vuelco y levantamiento: equilibrio de libro de texto; los factores parciales y el coeficiente de fricción son datos del cliente.',
    },
    "src_piles": {
        "en": "Pile pull-out, Broms (1964) short pile, footing pressure: textbook formulas from the author's memory; soil data are the client's inputs.",
        "es": 'Arranque de pilote, pilote corto de Broms (1964) y presión de zapata: fórmulas de libro de texto de memoria del autor; los datos de suelo son del cliente.',
    },
    "warn_per_table": {
        "en": 'Wind, weight, supports and piles are those of one table. No standard clause that fixes this unit has been read (pending review): confirm it with the standard that applies.',
        "es": 'El viento, el peso, los apoyos y los pilotes son los de una mesa. No se leyó ninguna cláusula de norma que fije esta unidad (pendiente de revisión): confírmela con la norma que corresponda.',
    },
    "warn_per_plant": {
        "en": 'Wind, weight, supports and piles are those of the whole plant taken as one run. No standard clause that fixes this unit has been read (pending review): confirm it with the standard that applies.',
        "es": 'El viento, el peso, los apoyos y los pilotes son los de toda la planta tomada como un solo tramo. No se leyó ninguna cláusula de norma que fije esta unidad (pendiente de revisión): confírmela con la norma que corresponda.',
    },
}


def text(code: str, **params) -> Dict[str, str]:
    """The message `code` in both languages, with its parameters filled in."""
    entry = MESSAGES[code]
    return {lang: entry[lang].format(**params) for lang in ("en", "es")}
