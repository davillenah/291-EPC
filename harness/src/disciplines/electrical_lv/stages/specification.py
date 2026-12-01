"""The technical specification (pliego), draft, with a PROVISIONAL structure: PLG-01 Proposal A (`docs/governance/PLG_01_PROPOSAL_A.md`), accepted by the owner on 2026-11-29 as the working baseline until a formal revision.

The discipline writes no number and invents no norm value: every figure is read from the results of the run (the load list, the lighting and routing of stage 3, the voltage-drop limits of stage 6, the
cable list of stage 11) and every datum the project does not have is a `gap` block (`[DEFINIR]`, with who must give it). The structure follows the correspondence of PLG-01 between the nine chapters of the
old skill and the sections of the new agent: Objective, Scope, Descriptive memo, Normative framework, General conditions of execution, Technical requirements, Tests, Acceptance criteria, Technical
documentation, Responsibilities of the contractor, Provisional and final reception. It is built only when stage 3 routed the floors (without it the specification stays pending).

Language (SPC-01): every fixed text is written once as an English and Spanish pair, `say(en, es)`, and the document is in the project language (`profile.language`, `es` or `en`; English when it is
not given), as the descriptive report is (SIM-14). Figures, circuit tags, file names and the names the project gives are data and are never translated.

A document is {"document", "status", "structure", "sections": [{"id", "title", "blocks"}], "gaps"}; a block is a paragraph, a list, a table or a gap.
"""
import copy

from disciplines.electrical_lv.stages.doc_blocks import gap, items, paragraph, section, table

STRUCTURE = "provisional (PLG-01 Proposal A, working baseline accepted 2026-11-29; formal revision pending)"
LANGUAGES = ("en", "es")


# How a kind of load of the load list reads in a Spanish document (English keeps the word of the list); the kinds are those of `mappings.KIND_TAG_PREFIX`.
KIND_ES = {"lighting": "iluminación", "receptacles": "tomacorrientes", "motor": "motor", "special": "especial"}


def speaker(language):
    """`say(en, es)`: the text of the project language (English unless the project is in Spanish)."""
    return (lambda en, es: es) if language == "es" else (lambda en, es: en)


def _site(context):
    profile = context.profile or {}
    return {"code": profile.get("project_code", ""), "client": (profile.get("client") or {}).get("name", ""), "type": (profile.get("site") or {}).get("installation_type", ""),
            "supply": profile.get("supply") or {}, "norms": (profile.get("normative_profile") or {})}


def _reference(say):
    return say("Makes and models are given as a reference or an approved equivalent, never as the only option.",
               "Las marcas y modelos se dan como referencia o equivalente aprobado, nunca como única opción.")


def _objective(site, say):
    return section(1, say("Objective", "Objeto"),
                   paragraph(say(f"This specification sets the technical requirements for the low-voltage electrical installation of project {site['code']} ({site['type']}) for {site['client']}.",
                                 f"Este pliego fija los requisitos técnicos de la instalación eléctrica de baja tensión del proyecto {site['code']} ({site['type']}) para {site['client']}.")),
                   paragraph(say("The values it quotes come from the calculation of the platform for this project; the contractor keeps the detail engineering and the final selection of equipment.",
                                 "Los valores que cita provienen del cálculo de la plataforma para este proyecto; el contratista conserva la ingeniería de detalle y la selección final de los equipos.")))


def _scope(context, rows, say):
    areas = [(a["id"], a["name"]) for a in (context.loads or {}).get("areas", [])]
    kinds = {}
    for load in (context.loads or {}).get("loads", []):
        kinds[load["kind"]] = kinds.get(load["kind"], 0) + 1
    return section(2, say("Scope", "Alcance"), paragraph(say("The installation covers the areas and loads below.", "La instalación abarca las áreas y cargas siguientes.")),
                   table([say("area", "área"), say("name", "nombre")], areas),
                   table([say("kind of load", "tipo de carga"), say("circuits", "circuitos")], [(say(k, KIND_ES.get(k, k)), n) for k, n in sorted(kinds.items())]),
                   paragraph(say(f"The cable list has {len(rows)} sized circuit(s).", f"La lista de cables tiene {len(rows)} circuito(s) dimensionado(s).")))


def _memo(site, context, say):
    supply = site["supply"]
    sc = supply.get("short_circuit_level") or {}
    volt = supply.get("voltage") or {}
    lines = [say(f"Earthing system: {supply.get('earthing_system', '')}.", f"Esquema de puesta a tierra: {supply.get('earthing_system', '')}."),
             say(f"Supply voltage: {volt.get('value', '')} {volt.get('unit', '')}.", f"Tensión de alimentación: {volt.get('value', '')} {volt.get('unit', '')}."),
             say(f"Available short-circuit level: {sc.get('value', '')} {sc.get('unit', '')} ({sc.get('origin', '')}).",
                 f"Nivel de cortocircuito disponible: {sc.get('value', '')} {sc.get('unit', '')} ({sc.get('origin', '')}).")]
    floors = ((context.results.get(3).outputs.get("routing") or {}).get("floors") or {}) if context.results.get(3) else {}
    lines += [say(f"Floor {f}: {len(d['proposed'])} branch circuit(s), {len(d['schedule']['containers'])} tray or conduit section(s).",
                  f"Piso {f}: {len(d['proposed'])} circuito(s) de rama, {len(d['schedule']['containers'])} tramo(s) de bandeja o cañería.") for f, d in sorted(floors.items())]
    return section(3, say("Descriptive memo", "Memoria descriptiva"), items(lines),
                   gap(say("name and registration of the engineer of record", "nombre y matrícula del ingeniero de registro"), say("engineer of record", "ingeniero de registro")))


def _norms(site, say):
    revisions = [(part, rev) for part, rev in sorted((site["norms"].get("revisions") or {}).items()) if rev]
    jurisdiction = site["norms"].get("jurisdiction", "")
    return section(4, say("Normative framework", "Marco normativo"),
                   paragraph(say(f"Jurisdiction: {jurisdiction}. The parts of AEA 90364 that apply, with the revision the project adopts:",
                                 f"Jurisdicción: {jurisdiction}. Las partes de la AEA 90364 que aplican, con la revisión que adopta el proyecto:")),
                   table([say("part", "parte"), say("revision", "revisión")], revisions),
                   paragraph(say("Norm values that the platform has not had reviewed by a person are typical values to be verified; they are not approved for construction.",
                                 "Los valores de norma que la plataforma no hizo revisar por una persona son valores típicos a verificar; no están aprobados para construcción.")))


def _conditions(say):
    return section(5, say("General conditions of execution", "Condiciones generales de ejecución"),
                   items([say("Work follows the issued drawings and the cable list; any change is submitted for approval before it is built.",
                              "La obra sigue los planos emitidos y la lista de cables; todo cambio se presenta para aprobación antes de ejecutarse."),
                          say("Materials are new, of the type and rating the calculation gives, and keep their identification until accepted.",
                              "Los materiales son nuevos, del tipo y la capacidad que da el cálculo, y conservan su identificación hasta ser aceptados."), _reference(say)]),
                   gap(say("work schedule, site access and coordination with other trades", "plan de trabajo, acceso a la obra y coordinación con otros gremios"),
                       say("project manager", "director de proyecto")))


def _protections(rows, say):
    return table([say("circuit", "circuito"), say("from", "desde"), say("to", "hasta"), "In (A)", "Ib (A)"], [(r["circuit"], r["from"], r["to"], r["in_a"], r["ib_a"]) for r in rows])


def _conductors(rows, say):
    return table([say("circuit", "circuito"), say("material", "material"), say("insulation", "aislación"), say("section (mm2)", "sección (mm2)"), say("method", "método"),
                  say("length (m)", "longitud (m)"), say("drop (%)", "caída (%)")],
                 [(r["circuit"], r["material"], r["insulation"], r["s_mm2"], r["method"], r["length_m"], r["du_pct"]) for r in rows])


def _raceways(context, say):
    floors = ((context.results.get(3).outputs.get("routing") or {}).get("floors") or {}) if context.results.get(3) else {}
    by_kind = {}
    for data in floors.values():
        for c in data["schedule"]["containers"]:
            by_kind[c["kind"]] = by_kind.get(c["kind"], 0) + 1
    return table([say("kind of run (BN tray, CN conduit)", "tipo de tramo (BN bandeja, CN cañería)"), say("sections", "tramos")], sorted(by_kind.items()))


def _lighting(context, say):
    study = (context.results.get(3).outputs.get("lighting") or {}) if context.results.get(3) else {}
    counts = study.get("counts") or {}
    return paragraph(say(f"Lighting: {counts.get('luminaires', 0)} luminaire(s) in {counts.get('rooms', 0)} room(s), placed by the lighting calculation (draft).",
                         f"Iluminación: {counts.get('luminaires', 0)} luminaria(s) en {counts.get('rooms', 0)} ambiente(s), ubicadas por el cálculo de iluminación (borrador)."))


def _technical(context, rows, say):
    return section(6, say("Technical requirements", "Requisitos técnicos"), paragraph(say("Boards and protective devices, as calculated:", "Tableros y dispositivos de protección, según el cálculo:")),
                   _protections(rows, say), paragraph(say("Conductors, as sized by the voltage drop by electrical moments:", "Conductores, según el dimensionamiento por caída de tensión por momentos eléctricos:")),
                   _conductors(rows, say), paragraph(say("Trays and conduits, as laid out for the project:", "Bandejas y cañerías, según el trazado del proyecto:")), _raceways(context, say),
                   _lighting(context, say),
                   gap(say("lighting fittings and receptacle models, and the makes accepted as reference", "modelos de artefactos de iluminación y tomacorrientes, y las marcas aceptadas como referencia"),
                       say("client or project engineer", "cliente o ingeniero de proyecto")))


def _tests(say):
    return section(7, say("Tests", "Ensayos"),
                   items([say("Insulation resistance of every circuit.", "Resistencia de aislación de cada circuito."),
                          say("Continuity of the protective conductors and equipotential connections.", "Continuidad de los conductores de protección y de las conexiones equipotenciales."),
                          say("Earth fault loop impedance at the far end of the circuits.", "Impedancia del lazo de falla a tierra en el extremo de los circuitos."),
                          say("Operation of the residual current devices.", "Funcionamiento de los dispositivos de corriente diferencial."),
                          say("Earth electrode resistance.", "Resistencia de la toma de tierra.")]),
                   gap(say("test values and instruments: take them from the norm clause once the norm records are reviewed", "valores de ensayo e instrumentos: tomarlos del artículo de la norma una vez revisados los registros de norma"),
                       say("engineer of record", "ingeniero de registro")))


def _acceptance(context, say):
    limits = ((context.results.get(6).outputs.get("voltage_drop") or {}).get("limits_pct") or {}) if context.results.get(6) else {}
    return section(8, say("Acceptance criteria", "Criterios de aceptación"),
                   paragraph(say("The maximum voltage drop of each kind of circuit is the one the calculation used:", "La caída de tensión máxima de cada tipo de circuito es la que usó el cálculo:")),
                   table([say("kind of circuit", "tipo de circuito"), say("limit (%)", "límite (%)")], sorted(limits.items())),
                   paragraph(say("An item is accepted when its test passes and its record is delivered.", "Un ítem se acepta cuando su ensayo es satisfactorio y se entrega su registro.")))


def _documentation(context, docs, say):
    names = sorted(docs)
    files = [f["path"] for f in (context.results.get(10).outputs.get("files") if context.results.get(10) else [])]
    return section(9, say("Technical documentation", "Documentación técnica"),
                   paragraph(say("The issue includes these documents and drawings; the contractor delivers the as-built version of each.",
                                 "La emisión incluye estos documentos y planos; el contratista entrega la versión conforme a obra de cada uno.")), items(names), items(files))


def _responsibilities(say):
    return section(10, say("Responsibilities of the contractor", "Responsabilidades del contratista"),
                   items([say("Builds the installation as issued and answers for the quality of the work and the materials.", "Construye la instalación según lo emitido y responde por la calidad de la obra y de los materiales."),
                          say("Reports any conflict between the drawings and the site before building.", "Informa todo conflicto entre los planos y la obra antes de construir.")]),
                   gap(say("contractor, insurance and warranty period", "contratista, seguros y plazo de garantía"), say("client", "cliente")))


def _reception(say):
    return section(11, say("Provisional and final reception", "Recepción provisoria y definitiva"),
                   items([say("Provisional reception follows the passed tests and the delivery of the as-built documents.", "La recepción provisoria sigue a los ensayos aprobados y a la entrega de la documentación conforme a obra."),
                          say("Final reception follows the warranty period.", "La recepción definitiva sigue al plazo de garantía.")]),
                   gap(say("warranty period and conditions of reception", "plazo de garantía y condiciones de recepción"), say("client", "cliente")))


def build(context, docs):
    """The draft specification of the run, in the language of the project. `docs`: the documents of the stage, by name, with the cable list among them."""
    say = speaker((context.profile or {}).get("language"))
    rows = docs["cable_list"]["rows"]
    site = _site(context)
    sections = [_objective(site, say), _scope(context, rows, say), _memo(site, context, say), _norms(site, say), _conditions(say), _technical(context, rows, say), _tests(say),
                _acceptance(context, say), _documentation(context, docs, say), _responsibilities(say), _reception(say)]
    gaps = [{"section": s["id"], "text": b["text"], "who": b["who"]} for s in sections for b in s["blocks"] if b["type"] == "gap"]
    return {"document": "specification", "status": "draft", "structure": STRUCTURE, "sections": copy.deepcopy(sections), "gaps": gaps}
