# Backlog report: electrical_lv (P0)

Generated from `docs/BACKLOG.md` by `tools/build/backlog_views.py`. Do not edit; edit BACKLOG.md.
Grouped as Epic (`##` section) > Feature (ID prefix) > Task. Line numbers point into BACKLOG.md.

Status: DONE 104, PARTIAL 33, MISSING 118, BLOCKED 2, DEPRECATED 0

## DONE (104)

### Epic: Siguiente (repo nuevo, 2026-11-13)

**Feature RUN**
- `RUN-01` (line 16) Etapa de partida automática (2026-11-14). epc run --resume compara las firmas de las entradas de la última corrida (runs/<id>/run_inputs.json) con las nuevas y arranca en la primera etapa que lee algo

**Feature PRB**
- `PRB-01` (line 19) Lista de cargas inválida por --loads (2026-11-13). La etapa 1 valida con el esquema la lista recibida en memoria; antes una carga con kind inválido rompía la etapa 4 con KeyError.
- `PRB-02` (line 20) La etapa 3 lee el contenido del plano (2026-11-13). Regla IV-05: un .dxf que epc_arch no puede leer bloquea la etapa 3 (antes bastaba que el archivo existiera). Otros formatos de plano siguen sin abri
- `PRB-03` (line 23) epc approve alcanzable por CLI (2026-11-14). Nuevo epc submit (API submit, MCP epc_project_submit): draft_ready → in_review; después epc approve (ingeniero de registro) y la guarda D21 siguen igual. F
- `PRB-05` (line 25) Acometidas con together (2026-11-29). Not an engine error: a feeder with load_a is taken as typed and never split; together splits the head current only among the feeders that were given no current. I
- `PRB-08` (line 26) Etapa de tomacorrientes (2026-11-14). El motor epc_receptacles (ADR-0031) ya existía y se usaba en el ingreso de edificios; ahora también es el slice 31 de la etapa 3 (engine_inputs.receptacles, opcio
- `PRB-06` (line 27) Motores fuera del pipeline. (Closed 2026-11-29: what was left, a form or tool that asks for the engine_inputs sections, is done by SIM-05 and AUD-05. Re-scoped 2026-11-29, Step 0: the text below is fr

**Feature MOD**
- `MOD-02` (line 21) Modo por defecto según la rama (2026-11-14, ADR-0035). epc run sin --mode usa EPC_RUN_MODE o, si no está, harness/config/default_run_mode: edit en dev, production en main; un --mode explícito siempre 
- `MOD-01` (line 22) Modos de corrida producción y edición (2026-11-14, ADR-0035). epc run --mode production|edit (API y MCP mode). production es el comportamiento de siempre (por defecto). En edit las normas sin verifica

### Epic: Roadmap (organized 2026-11-22, owner request)

**Feature SYM**
- `SYM-00` (line 166) DXF block lookup in the SLD and MLD path (done 2026-11-24, owner OK to re-record the golden once). bloques_dxf finds the library file through the library's _catalog.json (id to file) and keeps the blo

**Feature DGM**
- `DGM-01` (line 175) Research data and bridge to the symbol library (2026-11-21). 57 devices mapped to epc_symbols symbols and ports, netlist contract proposal and 18 netlists.
- `DGM-08` (line 176) Code that reads the diagram knowledge (2026-11-21). epc_drawing.diagram_knowledge: rules(), matching(variables), symbol_for(device_id) and check_board(calculo) (advisory notes EN/ES, never changes a r
- `DGM-09` (line 177) Stage 9 lists the diagram-rule notes (2026-11-21). calc_check_stage.diagram_findings: where the protective device of a circuit differs from the one the LV rules select for its current, a note finding 

### Epic: Recovery (REC)

**Feature SPC**
- `SPC-01` (line 199) The specification is written in English only (done 2026-11-30: specification.build writes every fixed text as an English and Spanish pair chosen by profile.language, English when it is not given; the 

### Epic: Disciplina eléctrica: hoja de ruta para terminarla

**Feature E1**
- `E1-01` (line 731) E1-01 (2026-11-08) Estudio de cortocircuito (short_circuit_study): documento del proyecto generado en Markdown a partir de las memorias de los tableros (resumen por tablero, hallazgos de poder de cort
- `E1-02` (line 732) E1-02 (2026-11-08) Estudio de selectividad (selectivity_study): documento del proyecto generado en Markdown desde los pares de protecciones en serie de las memorias de los tableros (resumen por tabler
- `E1-03` (line 733) E1-03 (2026-11-08) Lista de cables (cable_list y los _cables de iluminación, tomacorrientes, climatización y fuerza motriz): una fila por cable (tablero, desde, hasta, sistema, cable como lo escribe e
- `E1-04` (line 734) E1-04 (2026-11-08) Planilla de cargas (load_schedule): una fila por circuito de cada tablero (carga, fases, tensión, Ib, In y potencia aparente) y un TOTAL por tablero que suma los circuitos con carga
- `E1-05` (line 735) E1-05 (2026-11-08) Memoria de cables y canalizaciones (raceway_memo, documento nuevo del catálogo): cada vez que el diseño automático dimensiona una hoja se guarda su resultado y se rehace el document
- `E1-07` (line 736) E1-07 (2026-11-08) Icc de barras seguida desde la alimentación: un tablero alimentado por un circuito de otro recibe la Icc de las barras de arriba reducida por el cable que los une (short_circuit.ik_
- `E1-08` (line 737) E1-08 (2026-11-08) Planilla de cargas con reparto por fase y simultaneidad: cada circuito monofásico se propone en la fase menos cargada (el mayor primero) y el trifásico se reparte en tercios; el TOT
- `E1-10` (line 738) E1-10 (2026-11-09) Demanda por tipo de carga y fase guardada: la fila DEMAND de la planilla de cargas suma cada circuito por el factor de demanda de su tipo (iluminación, tomacorrientes, fuerza motriz
- `E1-11` (line 739) E1-11 (2026-11-09) En el editor del unifilar, el panel del cable de un circuito monofásico tiene el selector de la fase que carga (automática, R, S o T), que se guarda, la usa la planilla de cargas y 
- `E1-09` (line 740) E1-09 (2026-11-08) Cortocircuito desde la red y el transformador: el tablero de cabecera acepta la potencia de cortocircuito de la red (MVA), el transformador (kVA) y su uk (%) y de ahí sale su Icc (s
- `E1-06` (line 741) E1-06 (2026-11-08) Emitir ofrece generar lo que falte: la pantalla avisa qué documentos de la plataforma (estudios, listas de cables, planilla de cargas, listados) están sin hacer y el botón «Generar 

**Feature E2**
- `E2-01` (line 744) E2-01 (2026-11-09) El unifilar dibuja todas las acometidas del tablero (cada una con su cable de entrada, su Q-GRAL y su texto sobre la misma barra) y las que alimentan juntas (campo nuevo «Alimenta j
- `E2-02` (line 745) E2-02 (2026-11-09) El agrupamiento se toma del plano: cada circuito tiene un campo «Agrupados» (circuitos tendidos juntos, baja la corriente admisible) y, vacío, usa los que el plano cuenta en su tram
- `E2-03` (line 746) E2-03 (2026-11-09) Circuitos entre niveles: los niveles que el cable atraviesa sin hoja propia suman la altura del pleno (una por nivel); un nodo con enlace a otro nivel (conducto vertical) encadena l
- `E2-06` (line 749) E2-06 (2026-11-09) Plantillas de circuitos por familia en el catálogo de circuitos típicos de la organización: iluminación, tomacorrientes de uso general y especial, climatización (split y equipo con 
- `E2-07` (line 750) E2-07 (2026-11-09) Un plano por piso también para el troncal de bandejas, los planos de bandejas de iluminación, tomacorrientes, climatización y fuerza motriz, y los planos de climatización y fuerza m
- `E2-08` (line 751) E2-08 (2026-11-09) Defectos de comportamiento de harness/docs/refactor/RESULTADOS.md: F2 (el informe de alimentador aplica «XLPE sin método = B2»), F4 (el analizador de IA ya no fuerza una herramienta
- `E2-09` (line 752) Iz, k2 convencional y k1 de no disparo) viven en la sección de constantes de aea_tables.json y policy.py los entrega con funciones: un valor corregido en la página de normas rige sin reiniciar y se ap

**Feature E3**
- `E3-01` (line 759) E3-01 (2026-11-09) Estudio de fuerza motriz generado (power_study, motor nuevo aea_motor): cada circuito con arrancador de motor (directo, estrella-triángulo, suave, variador) con su corriente de arra
- `E3-09` (line 760) E3-09 (2026-11-09) Fuerza motriz: el estudio da la protección propia del motor (relé térmico con su rango, clase de disparo y magnético mínimo), suma a la caída del arranque la de los alimentadores de
- `E3-02` (line 761) E3-02 (2026-11-09) Análisis de climatización generado (hvac_power_study): circuitos de los equipos cargados como climatización, con potencia instalada por tablero, corriente, cable, caída y arranque d
- `E3-03` (line 763) E3-03 (2026-11-09) Estudio de puesta a tierra generado (documento nuevo earthing_study): esquema, tensión a tierra, tiempos máximos de desconexión y de seccionales, Ra máximo que exige el diferencial 
- `E3-07` (line 764) E3-07 (2026-11-09) Puesta a tierra: el conductor de equipotencialidad principal se dimensiona con la regla de la norma (la mitad del PE más grande, entre 6 y 25 mm², constantes nuevas a confirmar). Fa
- `E3-11` (line 765) E3-11 (2026-11-09) Puesta a tierra: el estudio propone la toma como jabalinas, conductor horizontal, placas o malla cuadrada (fórmula de Sverak, [VERIFICAR]), según electrode_kind del tablero (elegibl
- `E3-04` (line 766) E3-04 (2026-11-09) Estudio de compensación de energía reactiva generado (documento nuevo reactive_study, motor nuevo aea_reactive): P, Q y fp de las cargas de cabecera de cada tablero, reactiva que fa
- `E3-05` (line 767) E3-05 (2026-11-09) Estudio de grupo electrógeno y UPS generado (documento nuevo backup_study, motor nuevo aea_backup): cada circuito puede marcarse esencial («grupo» o «UPS», hereda el del grupo de ar
- `E3-08` (line 768) E3-08 (2026-11-09) El unifilar dibuja el enclavamiento del interruptor de transferencia entre la red y la acometida del grupo electrógeno, y el by-pass manual de la UPS (se detectan por la fuente de l
- `E3-12` (line 769) E3-12 (2026-11-09) El unifilar dibuja el símbolo IEC 60617 del generador (círculo G 3~) y de la UPS (caja) en su acometida y el recuadro ATS sobre el enclavamiento de la transferencia. El interruptor 
- `E3-06` (line 770) E3-06 (2026-11-09) Motor aea_lightning de protección contra descargas atmosféricas: superficie de captación, impactos anuales, frecuencia tolerable, eficiencia requerida, nivel de protección I a IV y 
- `E3-13` (line 771) E3-13 (2026-11-09) Estudio de protección contra descargas atmosféricas generado (lightning_study): dimensiones de la estructura, densidad Ng y factores de riesgo se cargan en el tablero de cabecera (c
- `E3-14` (line 772) E3-14 (2026-11-09) Descargas atmosféricas: pantalla del tablero con los datos de la estructura y el plano de captores y bajadas: subdisciplina «Protección contra descargas atmosféricas» con captores (
- `E3-15` (line 773) E3-15 (2026-11-09) Climatización conectada a la plataforma: los espacios y las condiciones de diseño se cargan por la API (/sld/hvac/spaces), el motor epc_hvac da la carga de refrigeración de cada uno
- `E3-18` (line 774) E3-18 (2026-11-09) El unifilar dibuja el interruptor de transferencia (ATS) como un solo aparato: la acometida de la red y la del grupo electrógeno entran por sus lados, con el rótulo «enclavamiento r
- `E3-17` (line 775) E3-17 (2026-11-09) Pantalla de climatización en Datos de entrada (debajo de la lista de cargas): condiciones de diseño, espacios con sus dimensiones, ocupantes, uso, iluminación, equipos, muro y venta
- `E3-16` (line 776) E3-16 (2026-11-09) El unifilar dibuja el recuadro ATS del símbolo IEC 60617 sobre el enclavamiento entre la red y el grupo, con su rótulo. Dibujar el interruptor de transferencia con sus dos entradas 

**Feature E4**
- `E4-01` (line 779) E4-01 (2026-11-09) Informe técnico eléctrico generado (electrical_report): alcance, criterios del cálculo, una fila por tablero (circuitos, potencia, sección máxima, cumplimiento y estado) y observaci
- `E4-06` (line 780) E4-06 (2026-11-09) El informe técnico eléctrico trae los capítulos de criterios de diseño (normas, caídas máximas, conductor y aislación, diferencial y reserva, condiciones de instalación, verificació
- `E4-03` (line 782) E4-03 (2026-11-09) Versión en Word de los documentos que salen en Emitir: los estudios, el informe y las memorias MC y SP se pueden emitir también como .docx (formats en cada ítem de la emisión; el Wo
- `E4-14` (line 783) E4-14 (2026-11-09) Pantalla de Emitir: cada documento que tiene versión opcional (Word) muestra una casilla «.docx», activa cuando el documento está elegido; sin tildarla sale solo el PDF.
- `E4-04` (line 784) E4-04 (2026-11-09) El plano con su lámina IRAM: lo que se emite de un plano del editor (iluminación, tomacorrientes, bandejas, fuerza motriz, climatización) es ahora el plano dentro de la lámina del f
- `E4-15` (line 785) E4-15 (2026-11-09) El formato de lámina (A0 a A4) y la escala (1:N o la mayor que cabe) de cada plano se eligen en la vista previa, se guardan en el plano (sheet_format, paper_scale) y son los que usa
- `E4-07` (line 787) E4-07 (2026-11-09) Listado de materiales (material_list, documento nuevo del catálogo, XLSX al emitir): tableros, protecciones (consolidadas por tipo, corriente, curva y poder de corte) y cables (metr
- `E4-09` (line 790) E4-09 (2026-11-09) Los documentos que la plataforma escribe en Markdown o CSV (estudios, informe técnico, listas de cables, planilla de cargas, listados y análisis de cargas) salen en Emitir: los Mark
- `E4-10` (line 791) E4-10 (2026-11-09) Formato común de los documentos emitidos: el PDF abre con una carátula (logos del emisor y del cliente, título, proyecto, código, disciplina, fecha, revisión, emisión y transmittal)
- `E4-11` (line 792) E4-11 (2026-11-09) Logos SVG en las carátulas de los PDF y de los Word: el motor los dibuja (epc_drawing.export.logo: formas con sus colores, huecos y trazos; sin degradados ni textos) y los pasa como
- `E4-12` (line 793) E4-12 (2026-11-09) La carátula y el formato común también en las memorias MC y SP de cada tablero y en los estudios de iluminación y tomacorrientes (engineering.issue_cover).

### Epic: Otras áreas (eléctricas: iluminación, tomacorrientes y el editor de planos)

**Feature ILU**
- `ILU-14` (line 825) ILU-14 (2026-11-09) Las memorias de iluminación que se emiten abren con la carátula con los logos (PNG y JPG), el proyecto, la disciplina, la fecha y la revisión (E4-10 y E4-12). Los logos SVG → E4-11
- `ILU-20` (line 833) ILU-20 (2026-11-18) Mapa de lux en DXF: lámina <tablero>_luxmap_<planta>.dxf en 04_PLANS y figuras en el PDF y el Word del estudio luminotécnico (celdas de color según el nivel exigido y curvas con su
- `ILU-22` (line 837) ILU-22 (2026-11-09) Versión en Word de la memoria de iluminación: sale en Emitir como .docx opcional (E4-03).

**Feature TOM**
- `TOM-07` (line 852) TOM-07 (2026-11-09) El informe de tomacorrientes trae el mapa de la hoja: los ambientes como contornos y los tomacorrientes colocados (uso general en azul, especial en rojo).

**Feature TRZ**
- `TRZ-01` (line 859) TRZ-01 (2026-11-09) Ya estaba hecho y probado en el editor: Imán (snap) a nodos y vértices del fondo, con la grilla opcional.
- `TRZ-02` (line 860) TRZ-02 (2026-11-09) Ya estaba hecho y probado en el editor: Línea continua: sigue desde el último punto hasta Esc (PlanEditor.test.tsx).
- `TRZ-03` (line 861) TRZ-03 (2026-11-09) Ya estaba hecho y probado en el editor: Barra de coordenadas bajo el lienzo: X, Y en metros, zoom, imán y escala.
- `TRZ-04` (line 862) TRZ-04 (2026-11-09) Ya estaba hecho y probado en el editor: Colorear por tipo o por circuito, con leyenda.
- `TRZ-05` (line 863) TRZ-05 (2026-11-09) Ya estaba hecho y probado en el editor: Selección por caja arrastrada (probado).
- `TRZ-06` (line 864) TRZ-06 (2026-11-09) Ya estaba hecho y probado en el editor: Menú contextual con clic derecho (probado).
- `TRZ-07` (line 867) TRZ-07 (2026-11-09) Hecho en E4-04: vista previa de impresión con la lámina IRAM y su rótulo.
- `TRZ-11` (line 873) TRZ-11 Conectar nodos entre niveles (sube/baja) y ruta entre niveles por plenos. — Hecho: el enlace nivel:nodo de un conducto vertical y su comprobación (existe, cae en el mismo lugar, apunta de vuelt
- `TRZ-13` (line 877) TRZ-13 Ruta de un circuito entre niveles: hoy solo se comprueban los enlaces de los conductos verticales; no se mide un circuito que cruza niveles (por plenos o por conductos verticales). → se hace en
- `TRZ-16` (line 878) TRZ-16 (2026-11-09) Hecho en E4-04: vista previa de impresión con la lámina IRAM y su rótulo.

**Feature SIM**
- `SIM-01` (line 906) SIM-01 (T-01) Vía soportada (CLI/MCP o formulario) para definir ambientes, muros y aberturas desde cero; hoy epc_arch solo lee o redibuja planos existentes. Hecho 2026-11-15: epc_arch.author dibuja la
- `SIM-02` (line 907) SIM-02 (T-02) El lector de planos pierde ambientes (5 de 7) cuando hay ventanas en un muro vertical exterior (x = 0). Hecho 2026-11-15: las anotaciones ya no toman por etiqueta la esquina de muro entr
- `SIM-03` (line 908) SIM-03 (T-03) Leer el código del ambiente (PB-01…) del texto del plano; hoy vuelven r1…r7 con code vacío. Hecho 2026-11-15: el plano escribe "PB-01 · 53,0 m²" bajo el nombre y el lector lo recupera (c
- `SIM-04` (line 909) SIM-04 (T-04) Poder indicar el ambiente (por id) donde va el tablero o el shaft, en vez de coordenadas en el marco de la hoja. Hecho 2026-11-15: board, shaft y main_board aceptan {"room": id, código o
- `SIM-05` (line 910) SIM-05 (2026-11-29: closed for the MVP; 4 sections left as SIM-21) (T-05, T-07) Bloque guiado para cargas y engine_inputs (luminarias, tomas, estudios, HVAC, tierra) y que el agente electrical_lv pued
- `SIM-06` (line 911) SIM-06 (hecho 2026-11-16: review_state.py; el manifiesto sigue el flujo y la carátula muestra estado, firmante y hallazgos mayores) (B-01) Tras approve e issue, el manifiesto y el PDF del transmittal 
- `SIM-07` (line 912) SIM-07 (parcial 2026-11-16, opción «solo reflejar»: los major se listan en la carátula y en la respuesta de approve/issue; decisión del dueño pendiente: si algún major debe bloquear o aceptarse con mo
- `SIM-08` (line 913) SIM-08 (B-04) Falta el dato de protección diferencial en el formulario y en engine_inputs: 20 hallazgos major (differential_ok = False, esquema TT).
- `SIM-09` (line 914) SIM-09 (B-05) F-0060: la caída de tensión máxima del dibujo (2,17) no coincide con la esperada (2,53); averiguar si es redondeo o fuente.
- `SIM-10` (line 915) SIM-10 (B-07) Los entregables sin entrada en engine_inputs.deliverable_names salen sin el código del proyecto; derivar el nombre AAAA-PROVEEDOR-CLIENTE-CODIGO desde el proyecto.
- `SIM-11` (line 916) SIM-11 (B-08) Unificar las tres convenciones de capas (A-, ARQ-/ELEC-/PLAN-, 291-) y la tipografía (OpenSans/Liberation vs Arial).
- `SIM-12` (line 917) SIM-12 (B-09) El rótulo del unifilar deja vacíos cliente, ubicación, estado y revisión; llenarlos desde fields.
- `SIM-13` (line 918) SIM-13 (B-10) (2026-11-29, owner decision: P3 accepted, P4 done, P1 and P2 deferred as SIM-20; the text below is the history) Plano eléctrico de PB: el edificio ocupa poca hoja y los circuitos tapan l
- `SIM-21` (line 920) SIM-21 (from SIM-05) (2026-11-29, done: pv lists its 8 keys from pv_stage.KEYS; circuits checks each entry against mappings.OVERRIDE_KEYS; extra_circuits rows need a tag; criteria ids are checked agai
- `SIM-22` (line 921) SIM-22 (Professional Grade) Bug: epc engines inputs (and --check) crash in text mode with KeyError: 'engines inputs' (no renderer in cli/render.py); only --json works. Found in SIM-PV-01, 2026-11-30. 
- `SIM-23` (line 922) SIM-23 (Critical Path) A weather series shorter than a year is reported as annual energy: with the 72-hour synthetic series the run says 393.565 kWh per year and the economics give a payback of 5293 y
- `SIM-28` (line 927) SIM-28 (Professional Grade) technical_feasibility.feasible is true while a major finding is open (DC string cable not sized) and the economics are absurd. Include the open major findings and a simple 
- `SIM-36` (line 935) SIM-36 (Professional Grade) Found by SIM-PV-01C and fixed 2026-11-30: epc_structures returned inf as the utilisation of a check with no capacity (and as the footing pressure when the resultant leaves 
- `SIM-14` (line 973) SIM-14 (B-11) Idioma: con el proyecto en es, el informe descriptivo sale en inglés.
- `SIM-15` (line 974) SIM-15 (B-12) Etapa 4: sin etapa para un edificio alimentado en BT directo.
- `SIM-16` (line 976) SIM-16 (B-13) (2026-11-29: the guide asks for it: the building.floors question names the room data activity, luminaire, height_m and coefficient_of_utilisation, none defaulted; read from intake/buildi
- `SIM-17` (line 977) SIM-17 (B-14) Los hallazgos note quedan abiertos sin dueño; el manifiesto no distingue los ya vistos. Hecho 2026-11-17: al aprobar, los hallazgos note abiertos pasan a accepted (motivo «seen at approv
- `SIM-18` (line 978) SIM-18 (B-15) Probar si una nueva corrida marca como cambiado el acta de inputs/minutes/ editada después de la corrida. Hecho 2026-11-17: verificado: inputs/minutes/ es una entrada más; editarla despu
- `SIM-19` (line 979) SIM-19 (B-06) Cinco entradas del manifiesto no tienen archivo (boq, datasheets, lighting_study, rfq, terminal_block_list): decidir si se renderizan o se quitan.

**Feature S1**
- `S1-B02` (line 975) S1-B02 El lector devuelve 27 muros donde se dibujaron 11 (los muros se parten en tramos entre aberturas y encuentros, no es un error) y en la planta alta P1 lee 7 de 8 ventanas: falta la del muro nort

### Epic: En espera / más adelante

**Feature ARQ**
- `ARQ-19` (line 1079) ARQ-19 Empaquetado: agregar epc_style.json al package-data de pyproject.toml (hoy funciona con PYTHONPATH=src). Hecho 2026-11-15: epc_style.json agregado al package-data.
- `ARQ-27` (line 1090) ARQ-27 El DXF ignora CIRCLE ("not read: 12 circle"): las burbujas de los ejes se pierden y la lámina sale sin ejes dibujados, solo con las letras. Leerlos como arcos de 360° y mandarlos a anotaciones.
- `ARQ-28` (line 1091) ARQ-28 Los códigos de rótulo con dígito en la sigla (N1-01, P1-02) no se reconocen: quedan pegados al nombre ("HABITACIÓN 101 N1-01") y no se lee la superficie escrita (written_m2 vacío). TAG_CODE y T

**Feature AUD**
- `AUD-02` (line 1176) AUD-02 (H6) (2026-11-29, re-scoped). Stage 12 now calls the check of epc_documents.document_verifier that applies to the structured documents of stage 11: economic confidentiality (RG-21, comprobar_co
- `AUD-05` (line 1180) AUD-05 (H13, H14) (2026-11-29) El MCP epc solo exponía el pipeline; los bloques model3d, boq, datasheets, rfq, hvac, receptacles de engine_inputs no los pedía ningún formulario. Ahora la herramienta e

## PARTIAL (33)

### Epic: Siguiente (repo nuevo, 2026-11-13)

**Feature PRB**
- `PRB-04` (line 24) Cables en paralelo. (2026-11-29, MVP part done: when no single section up to 300 mm2 fits, stage 6 now gives one major finding per circuit, <tag>/parallel_needed, saying in English and Spanish that pa

### Epic: Roadmap (organized 2026-11-22, owner request)

**Feature SYM**
- `SYM-01` (line 82) Catalogue schema and epc_symbols API (resolve, svg_fragment, dxf_block, terminals, list) with aliases of the old names. Done 2026-11-22: epc_symbols.registry over the five libraries (catalogue id, qua
- `SYM-02` (line 89) SLD and MLD generators use the API (no engine builds a symbol file name). Done 2026-11-23: both generators resolve the symbol file through epc_symbols.resolve for the default library. Symbols are plac
- `SYM-03` (line 92) photovoltaic domain and PV drawings insert library symbols; (done 2026-11-23: pv_diagrams._symbol resolves through epc_symbols; pending: the photovoltaic domain and the end of the box fallback, which 
- `SYM-04` (line 98) electrical-plan domain: the 31 symbols of epc_plan/symbols.json move into epc_symbols (replaced through a reviewed change, not deleted silently). Done 2026-11-23: the file and pleno.svg moved unchange
- `SYM-05` (line 99) architecture domain: the 25 epc_arch/biblioteca symbols and the door and window drawings. Done 2026-11-23: the 25 symbols (catalogo.json, svg/, contact sheet, repertoire) moved unchanged to epc_symbol
- `SYM-07` (line 100) Gate guard (done 2026-11-23: test_symbol_access lets no file outside epc_symbols build a symbol file name, and the allowed list only shrinks; pending: deliverable DXF with INSERT blocks (needs the gol

**Feature DGM**
- `DGM-16` (line 83) Engines are called functions (owner, 2026-11-22, ADR-0038): every engine receives all its data and answers; none reads files, workbooks or environment variables on its own or searches for work. Conver
- `DGM-02` (line 121) SLD/MLD read the relational model (ADR-0037, 2026-11-21). Hecho: model per board (devices, loads, wires, circuits by stable ids; cable data stays in the stage 8 cable list), schemas, typical topologie
- `DGM-10` (line 122) The harness draws functional and control schemes (owner, 2026-11-21; design written 2026-11-23 as ADR-0041, proposed, for the owner to accept; the engine waits for it and for the IEC 60617 geometry of
- `DGM-03` (line 168) Six devices without a library symbol: IMD, blocking diode, power optimizer, rapid shutdown device, RCMU, string combiner box. Done: each is now a block placeholder (a box with the device name; SVG, DX

**Feature DRW**
- `DRW-01` (line 85) One drawing base (2026-11-23, owner request, three stages). Option B done 2026-11-24 (PR open, awaiting the owner's approval of the proposed layer names): all layers 291- NCS/AIA, English, with descri

### Epic: Disciplina eléctrica: hoja de ruta para terminarla

**Feature E2**
- `E2-05` (line 748) E2-05 (2026-11-09) La lista de lo que hay que revisar sale sola en harness/docs/REVISION_NORMAS.md (python tools/build/review_list.py): los puntos pendientes de cada unidad de la página de normas y la
- `E2-12` (line 753) E2-12 (2026-11-30, WAITING_FOR_OWNER: the plan editor is a web application and its code is not in this repository, only ADR-0021 and the engines; the pipeline already routes the vertical run. Decide w
- `E2-13` (line 754) E2-13 (2026-11-09) F5 (decisión del dueño): el motor, cuando no recibe criterios, usa aislación PVC, y el catálogo de criterios del proyecto usa XLPE; la plataforma siempre pasa los criterios, así que

**Feature E3**
- `E3-10` (line 762) E3-10 (2026-11-09) Climatización: motor epc_hvac (ADR-0033), estudio de carga térmica (E3-15) y el plano de climatización: subdisciplina «Climatización (potencia eléctrica)» del editor de planos con e

**Feature E4**
- `E4-02` (line 781) E4-02 (2026-11-30: the Spanish text is done, SPC-01) (2026-11-29: the structure is now PLG-01 Proposal A, the working baseline the owner accepted, stated in specification.STRUCTURE and in docs/governa
- `E4-05` (line 786) E4-05 (2026-11-09) Catálogo de fabricantes sembrado en shared/catalog/manufacturers/<fabricante>/ (un JSON por fabricante y por categoría): Schneider Electric, ABB, Siemens (interruptores) y Prysmian 
- `E4-13` (line 788) E4-13 (2026-11-09) (2026-11-29: what is left is data from the owner, so it is not an MVP blocker: manufacturer catalogue entries and reference prices; the quantities from the plans are done) Listado d

**Feature E5**
- `E5-04` (line 800) E5-04 (2026-11-09) Las reglas nuevas (descargas atmosféricas, equipotencialidad, fuerza motriz, reactiva, respaldo) ya se ven en la página de normas con su título, como pendientes. (Dueño) las revisa 

### Epic: Otras áreas (eléctricas: iluminación, tomacorrientes y el editor de planos)

**Feature TRZ**
- `TRZ-10` (line 870) TRZ-10 Biblioteca de símbolos del catálogo, con rotación. — Hecho: giro del símbolo (también en el DXF). Falta: elegir el símbolo con una vista previa.

**Feature SIM**
- `SIM-24` (line 923) SIM-24 (Professional Grade) No wind finding for a ground-mounted structure: a ground layout raised 6 m (front_clearance_m) gives no warning that wind, ballast, foundations and structure are not calcul
- `SIM-27` (line 926) SIM-27 (Professional Grade) The PV generation does not reach the electrical side: 7 inverters (25.76 kW AC) have no feeders in the board, the cable sizing, the short-circuit and selectivity studies or

### Epic: En espera / más adelante

**Feature TRZ**
- `TRZ-08` (line 1103) TRZ-08 Modos por disciplina: la botonera y la paleta se adaptan (eléctrica, cloacas, etc.). — La paleta sale del perfil; la herramienta Ruta solo aparece en eléctrica.
- `TRZ-09` (line 1104) TRZ-09 Pendiente automática en cloacas con aviso si queda fuera de norma. — El motor ya calcula las cotas y avisa; ahora se ven sobre los nodos. Los valores de la norma siguen pendientes de confirmar.
- `TRZ-12` (line 1105) TRZ-12 Pellizco para zoom, dos dedos para panear, asas grandes de arrastre. — Hecho en el código; falta probarlo en una pantalla táctil real.
- `TRZ-26` (line 1116) TRZ-26 Fase 2, imágenes y PDF escaneado: paredes horizontales y verticales y huecos; sin arcos de puerta.

**Feature ARQ**
- `ARQ-42` (line 1128) ARQ-42 Alzados y secciones (epc_arch.sections, hecho 2026-11-15: alzado N/S/E/O, sección por plano x o y, apilado de plantas, lámina y DXF): falta pedir las alturas en el formulario o el editor, muros
- `ARQ-43` (line 1129) ARQ-43 Canalizaciones y cañerías en 3D (epc_plan.solid, hecho 2026-11-15: sólidos, mallas, escena para visor, isométrica y DXF 3D): falta el visor 3D del navegador (ADR-0032, fase F2), los accesorios 
- `ARQ-44` (line 1130) ARQ-44 3D de todo el proyecto y cortes de detalle (hecho 2026-11-15: epc_arch.model3d da el edificio con muros abiertos en puertas y ventanas, losas y vidrios; epc_plan.scene3d une edificio y servicio
- `ARQ-45` (line 1131) ARQ-45 Disciplinas de edificio y de planta en 2D y 3D (hecho 2026-11-15: perfiles nuevos de pluviales, agua fría y caliente y gas; incendio, HVAC, cloacas y mecánica ampliados con montantes, bombas, t
- `ARQ-46` (line 1132) ARQ-46 Modelo de fabricación hacia LOD 400 (epc_plan.detail, hecho 2026-11-15: tramos rectos con largo de corte, codos a inglete con su ángulo, tes, reducciones, soportes colgados de la losa (trapecio

**Feature DRW**
- `DRW-02` (line 1182) One drawing engine, called and parallel (owner, 2026-11-24, ADR-0042 proposed): epc_draw with one function per kind of drawing over one kernel; every call receives all its data and returns the drawing

## MISSING (118)

### Epic: Siguiente (repo nuevo, 2026-11-13)

**Feature PRB**
- `PRB-07` (line 28) Tensión fuera de 380/400 V. El pipeline bloquea media tensión (p. ej. 13200 V) en la etapa 4. Obra civil y estructura (civil_structural) no tienen motores.

### Epic: Roadmap (organized 2026-11-22, owner request)

**Feature SYM**
- `SYM-06` (line 97) Complete electrical-mv: DXF blocks for mld-mv and ssd-mv. Checked 2026-11-23: mld-mv-symbol has an empty catalogue ("pending: no MV MLD symbols yet") and ssd-mv-symbol holds one SVG, so there is no ex

**Feature DGM**
- `DGM-12` (line 118) Circuit analysis first, then netlist, then calculation (owner, 2026-11-21): the order of the flow changes. (1) The circuit analysis lists the devices of each circuit (roles, from the load type, the ty
- `DGM-15` (line 119) Discipline leaders and interdisciplinary coordinators (owner, 2026-11-21): a coordination layer above each discipline flow: discipline leader (owns its flow and verdict), interdisciplinary coordinator
- `DGM-13` (line 120) Research follow-ups of the assembler flow (2026-11-21, agent reports, all unverified): (a) one device catalogue for the diagrams (today the symbol tables are duplicated across sld_generator.py, device
- `DGM-11` (line 123) Same method for the other disciplines and for PV plants (owner, 2026-11-21): builders and topology kinds for PV strings and combiners, HVAC, lighting and control schemes, same four-file model and id r
- `DGM-14` (line 124) Same flow for photovoltaic plants (owner, 2026-11-21): analysis of the plant (string, optimizer, combiner, fuse, isolator, SPD, inverter, rapid shutdown, RCMU or IMD, AC protection), netlist per array
- `DGM-07` (line 125) Feed epc_pv and the PV drawings from these criteria (decision rules for DC protection, grounding, SPD) once the PV equipment loader (audit H1-H3) is in.
- `DGM-04` (line 169) Confirm the 'close' symbol matches (e.g. RCD types A/B/F to the RCCB symbol, ANSI relays to the generic relay) and the contactor main-contact symbol (S00286 note says closed at rest). (Owner)
- `DGM-05` (line 170) Open source conflicts for a person: string fuse factor (1.5 x Isc vs 1.25 x 1.25 x Isc), RCD type on transformerless inverters (A vs B), rapid shutdown threshold (30 V / 30 s from SMA, not in IEC 6036
- `DGM-06` (line 171) Standards read only through secondary sources: IEC 60445 / EN 50005 terminal marking, IEC 81346-2, IEC 62548, AEA 90364-7-712, NEC 690. Read the standards and promote values (pending review).

### Epic: Disciplina eléctrica: hoja de ruta para terminarla

**Feature E2**
- `E2-04` (line 747) E2-04 Los DXF del unifilar y del multifilar se generan al emitir. Hoy se generan junto con el SVG y quedan guardados. Sin urgencia (2026-11-09): es una optimización de velocidad; el DXF que se emite y
- `E2-11` (line 755) E2-11 Las pestañas de nivel del lienzo (L0, +L1…): decidir si se quitan porque un plano es un piso y los niveles salen del requisito. (Dueño decide)

**Feature E4**
- `E4-08` (line 789) E4-08 (Dueño) Entregar catálogos PDF de fabricantes para que se actualice y complete el catálogo (poder de corte, curvas, dimensiones), y marcar lo contrastado como verified.

**Feature E5**
- `E5-05` (line 796) E5-05 (Dueño) Entregar las normas que faltan para reemplazar los valores típicos (lista y dónde se usan en harness/docs/FUENTES_NORMAS.md): IEC 62305 / IRAM 2184 (descargas), ASHRAE (carga térmica y v
- `E5-01` (line 797) E5-01 Aprobar los niveles del Decreto 351/79 y los valores típicos de iluminación y de tomacorrientes en la página de normas (ILU-01, ILU-02, TOM-01).
- `E5-02` (line 798) E5-02 Cargar las luminarias y los tomacorrientes reales del proyecto o de la organización (ILU-03, TOM-02), y la tarifa y el límite de W/m² si se quieren (ILU-04).
- `E5-03` (line 799) E5-03 Conseguir planos reales (PDF de CAD con mucho rayado, DXF y PNG de arquitectura) para ajustar el reconocimiento.

### Epic: Otras áreas (eléctricas: iluminación, tomacorrientes y el editor de planos)

**Feature ILU**
- `ILU-01` (line 808) ILU-01 Revisar y aprobar los niveles del Decreto 351/79 en la pantalla de normas ("Niveles de iluminación"). Mientras estén pendientes no alimentan ninguna meta.
- `ILU-02` (line 809) ILU-02 Confirmar con la norma vigente los criterios de emergencia antipánico (0,5 lx y relación máx/mín 40) y el factor 0,9 del chequeo directo: están como valores típicos con confianza 0,5.
- `ILU-03` (line 810) ILU-03 Reemplazar las luminarias de fábrica por las del proyecto (flujo, potencia, factor de potencia, curva): hoy son valores típicos marcados como ilustrativos.
- `ILU-04` (line 811) ILU-04 Cargar el límite de W/m² y la tarifa por kWh en las opciones de cada hoja si quieres que la verificación de energía y el costo se calculen: el programa no trae ninguno.
- `ILU-05` (line 814) ILU-05 Filas industriales de la Tabla 2 del Decreto 351/79 (hoy hay una fila marcada "sin cargar").
- `ILU-06` (line 815) ILU-06 Reglas de uniformidad y relaciones de luminancia del Decreto: se revisan pero no se usan para verificar.
- `ILU-07` (line 816) ILU-07 Otras normas de iluminación (IRAM-AADL J 20-06, EN 12464-1) como paquetes de norma, con el selector de norma (ADR-0028).
- `ILU-08` (line 817) ILU-08 Ambientes que no son rectángulos: se calcula sobre el rectángulo envolvente y se descartan las luminarias que caen fuera. Falta calcular sobre el contorno real y los ambientes girados.
- `ILU-09` (line 818) ILU-09 Inter-reflexiones en el punto a punto (hoy solo luz directa) y luminarias inclinadas o giradas.
- `ILU-10` (line 819) ILU-10 Cálculo propio de UGR (hoy solo se compara un valor calculado afuera).
- `ILU-11` (line 820) ILU-11 Áreas exteriores: ubicar los proyectores (hoy solo se calcula la cantidad), tabla de niveles exteriores típicos y aprovechamiento del haz (CBU) desde la curva isocandela.
- `ILU-12` (line 821) ILU-12 Emergencia: el motor ya revisa rutas de escape, pero la pantalla no deja dibujarlas ni cargar sus datos; tampoco hay campo para la iluminancia mínima propia del ambiente.
- `ILU-13` (line 822) ILU-13 Importar curvas de fabricante (archivos IES y LDT) y tablas de utilización del fabricante. (La planilla del catálogo ya se importa, sin curvas.)
- `ILU-15` (line 826) ILU-15 Un solo estudio por hoja (sin historial de estudios anteriores).
- `ILU-16` (line 827) ILU-16 La revisión de las reglas de iluminación guarda su estado junto al de AEA 90364 (un solo archivo de revisión): moverlo al motor de iluminación cuando haya más normas.
- `ILU-17` (line 828) ILU-17 La pantalla de revisión de normas para reglas de iluminación no se probó en el navegador (sí por API y tipos).
- `ILU-18` (line 829) ILU-18 Las pruebas de emergencia tardan unos 6 s (búsqueda de hasta 400 luminarias): acelerar la búsqueda o limitarla.
- `ILU-19` (line 830) ILU-19 Las luminarias del grupo emergency no se ofrecen al comparar ni al elegir sola; hoy el grupo solo lo trae la de fábrica (las del catálogo propio que sean de emergencia deben llevar ese grupo).
- `ILU-21` (line 834) ILU-21 Arrastrar las luminarias de la vista previa antes de aplicar (hoy se arrastran después, ya como nodos).

**Feature TOM**
- `TOM-01` (line 842) TOM-01 Confirmar en la página de normas los valores típicos de «Tomacorrientes · valores típicos»: solo el depósito (un tomacorriente cada 9 m de perímetro, mínimo 2) viene de una cláusula; el resto e
- `TOM-02` (line 843) TOM-02 Reemplazar los tomacorrientes de fábrica por los del proyecto (potencia, corriente, IP).
- `TOM-03` (line 846) TOM-03 Cantidades por cláusula de la norma para viviendas (770) y locales (771) cuando se carguen y aprueben las reglas.
- `TOM-04` (line 847) TOM-04 Posición según puertas, muebles y puestos de trabajo (hoy se reparte parejo por las paredes); ambientes que no son rectángulos (hoy se usa el rectángulo envolvente).
- `TOM-05` (line 848) TOM-05 Reglas especiales ya cargadas en las reglas de AEA que aún no se verifican: aulas con tomacorrientes junto al pizarrón, jardines infantiles a 1,7 m, tomas accesibles a niños (2x10+T con pantall
- `TOM-06` (line 849) TOM-06 Tomacorrientes de uso especial: un circuito por cada uno, con su destino.
- `TOM-08` (line 853) TOM-08 Exportar a DXF queda en espera con todo lo de optimizar el DXF.
- `TOM-09` (line 854) TOM-09 La pantalla de normas con la unidad nueva no se probó en el navegador (sí por API y pruebas).

**Feature TRZ**
- `TRZ-20` (line 881) TRZ-20 Probar a mano en el navegador lo que solo tiene prueba automática: matriz de copias, plantillas, copiar a otros niveles, reservar espacio, comentarios fijados, herramienta Ruta, alinear y recor

**Feature SIM**
- `SIM-20` (line 919) SIM-20 (from SIM-13) Deferred by the owner, outside the MVP, standards or architecture decisions: P1 automatic sheet format selection (changes the A1 default and DXF bytes) and P2 intermediate scales 
- `SIM-25` (line 924) SIM-25 (Production Ready) Structural verification of an elevated PV structure (a 134 m x 1.5 m strip 6 m above the ground in SIM-PV-01): wind loads and suction, overturning, ballast, foundation checks
- `SIM-26` (line 925) SIM-26 (Professional Grade) The harness has no model of a raised strip structure: the elevation exists only as front_clearance_m (the 3D shows the modules at 6 m); no columns or spans, no bracing, no 
- `SIM-29` (line 928) SIM-29 (Professional Grade) A PV string cable that is not sized leaves the BOQ and the RFQ without any PV cable line and says nothing about it there (the major finding is only in the findings): state 
- `SIM-30` (line 929) SIM-30 (Professional Grade) Shading: the computed obstacle loss is applied only in roof mode and only when it exceeds the typical 3 % (PV-31 keeps the larger), so SIM-PV-01B (a mast and a cabinet on t
- `SIM-31` (line 930) SIM-31 (Professional Grade) Document file names: the rendered documents are called boq.pdf, calculation_memo.docx and so on and the manifest carries code: null for every entry, so the automatic names 
- `SIM-32` (line 931) SIM-32 (Professional Grade) A non-building run delivers no document files unless engine_inputs.documents.formats is given: the first SIM-PV-01 run produced only the DXF drawings (the manifest listed t
- `SIM-33` (line 932) SIM-33 (Production Ready) Grounding and lightning of an elevated metallic structure: only the frame bonding section (6 mm2 copper) exists; no earth electrode or grid study for the structure, no lightn
- `SIM-34` (line 933) SIM-34 (Professional Grade) A missing or relative datasheets.catalog_dir blocks the whole documents stage (11) and with it every PV document: an optional catalogue should not block the memorandum, the
- `SIM-35` (line 934) SIM-35 (Nice To Have) Observations of SIM-PV-01 without a defect: after draft_ready a change of inputs needs a review correction record before a rerun (the state machine works as designed); the drawin

### Epic: En espera / más adelante

**Feature E2**
- `E2-10` (line 1054) E2-10 (en espera: gestión, no eléctrico) Flujo de gestión: las pruebas de management/workflow no corren en el gate (necesitan 90_MANAGEMENT/DELIVERABLES.md); un proyecto que termina en conceptual o en

**Feature ARQ**
- `ARQ-01` (line 1060) ARQ-01 Puertas finas del baño en PNG (p1 y p6): 4 de 6. Se ven completas en la imagen; una (0,6 m) no pasa los criterios de swings.doors_at_wall_ends. Falta instrumentar arco, espacio libre y hoja par
- `ARQ-02` (line 1061) ARQ-02 IoU de muros en PNG de p1, p3 y p6: 0,50 a 0,70 (meta 0,90). Muros de 12 cm pierden en la lectura de imagen.
- `ARQ-03` (line 1062) ARQ-03 Escala de los PNG sin unidades: sale de las puertas (0,8 m típicas), con error de 2 a 4 % (p4: 10 %). Con una referencia en la imagen (escala gráfica, cota, o que el usuario la diga) se resuelv
- `ARQ-04` (line 1063) ARQ-04 Área de ambientes: 3 a 5 % de error contra una meta de 3 %. Pide cuadrícula más fina o calcular el polígono exacto.
- `ARQ-05` (line 1064) ARQ-05 p2: cocina y estar son un solo espacio abierto para el motor (el tabique no cierra); la verdad los separa.
- `ARQ-06` (line 1065) ARQ-06 Filtro de etiquetas antes de buscar puertas (R3.4): círculos, hexágonos, rombos y directrices a 45°.
- `ARQ-07` (line 1066) ARQ-07 Huecos anchos (R3.7): portón de 3 m y corrediza de 1,2 m están en la verdad y se detectan en los planos de prueba; falta descartar huecos falsos por etiquetas en láminas reales.
- `ARQ-08` (line 1067) ARQ-08 Espesores por familia (R3.3): vectorial ya da error de 0 cm; en imágenes depende de la escala.
- `ARQ-09` (line 1068) ARQ-09 Verdad con coordenadas para láminas reales (A-201): hoy solo hay conteos; hace falta etiquetar a mano para medir F1 y wall_iou ahí.
- `ARQ-10` (line 1069) ARQ-10 Planta alta de A-201: espesor 40 cm contra 30 cm de la baja y 45 muros; sospechoso.
- `ARQ-11` (line 1071) ARQ-11 Escala automática que llene mejor la lámina (hoy 1:100 por defecto; una casa de 14 m queda chica en A1). Cambia el comportamiento por defecto del PRD: decidir antes.
- `ARQ-12` (line 1072) ARQ-12 Nombre del ambiente que no cabe en una sala angosta: escribirlo más pequeño en vez de omitirlo.
- `ARQ-13` (line 1073) ARQ-13 Etiqueta redonda P-02 del estudio de A-201 no se mueve.
- `ARQ-14` (line 1074) 16,00 m²) pueden caer sobre un borde: son anotaciones del original.
- `ARQ-15` (line 1075) ARQ-15 Muro marcado en gris oscuro y trazos extra en ventanas de la parte central de A-201.
- `ARQ-16` (line 1076) ARQ-16 DXF sin logos del rótulo (el DXF no guarda imágenes aquí).
- `ARQ-17` (line 1077) ARQ-17 PDF con Helvetica estándar (no lleva fuente embebida) y PNG con Arial del sistema: no se redistribuye arial.ttf.
- `ARQ-18` (line 1078) ARQ-18 Renderizador de SVG (PNG vs SVG no se compara: la app no tiene ninguno).
- `ARQ-20` (line 1081) ARQ-20 Rendimiento: un PNG de 2340×1740 tarda 15 s (meta 10 s por plano en A3): 26 lecturas de muros, huecos y ambientes, búsqueda de puertas (3,6 s) y relleno de ambientes (2 s). Posible mejora: evit
- `ARQ-21` (line 1082) ARQ-21 Caché de máscaras repetidas (R4.8): no hecha porque el cuello de botella resultó ser el cálculo.
- `ARQ-22` (line 1083) ARQ-22 CI propio de epc_arch (R4.9): hoy lo cubre el gate completo.
- `ARQ-23` (line 1084) ARQ-23 Regresión visual PNG contra SVG (falta renderizador) y contra imágenes guardadas.
- `ARQ-24` (line 1086) ARQ-24 El backend debe componer la lámina IRAM (epc_titleblock.service.render con los datos del proyecto) y dársela al motor (sheets.iram_template o --sheet-svg): hoy el comando v2 la genera él mismo 
- `ARQ-25` (line 1087) ARQ-25 Cambios del PRD que modifican código existente y esperan aprobación: unificar los dibujantes antiguos (svgout.py, planta_prueba) con el modelo común drawing.py (fase de unificación, "primero su
- `ARQ-26` (line 1088) ARQ-26 Editor del Layout: verificar visualmente el cambio de capas ocultables tras las anotaciones y la separación de láminas.
- `ARQ-29` (line 1092) ARQ-29 Puertas de 1,40 m (de camilla): 4 de 4 en el nivel de quirófanos y la de acceso de la planta baja no se reconocen; salen como hueco o como ventana "de un trazo". Revisar los rangos de ancho de 
- `ARQ-30` (line 1093) ARQ-30 Una puerta que abre hacia un pasillo lo parte: aparecen dos ambientes sin nombre de 4 a 10 m² por nivel y el pasillo principal pierde el 25 % de su área medida. Descontar las hojas y arcos de g
- `ARQ-31` (line 1094) ARQ-31 Ventanas en PNG (tres trazos de 1 px en muros de 12 a 30 cm a 60 px/m): 16 de 35. Es la misma debilidad de las ventanas finas de los PNG ya anotada arriba.
- `ARQ-32` (line 1095) ARQ-32 Área medida de los locales: 5 a 9 % de error medio (máximo 26 % en pasillos) contra la verdad calculada con shapely; la meta es 3 %.
- `ARQ-33` (line 1096) ARQ-33 Una ventana falsa de "2 paneles dentro del muro" en la planta de internación, junto a una puerta de 0,90 m.
- `ARQ-34` (line 1097) ARQ-34 PNG de 2940 × 2220: 16 a 21 s por plano (ya anotado en rendimiento).
- `ARQ-35` (line 1099) ARQ-35 Falta verificar con un proyecto real que la lámina propia (márgenes, rótulo) sale bien en los unifilares y multifilares: la configuración ya viaja en titleblock.sheet_config.
- `ARQ-36` (line 1100) ARQ-36 La franja de coordenadas se escribe en mm (es demasiado angosta para arrastrarla); los márgenes sí se arrastran en la vista de toda la lámina.
- `ARQ-37` (line 1101) ARQ-37 epc_plan (DXF de las disciplinas) y los generadores de unifilares dibujan con sus propias plumas: no leen todavía las de la organización.
- `ARQ-39` (line 1125) ARQ-39 epc_arch.author: ambientes que no son rectángulos (en L), muros de distinto espesor (exterior e interior), puertas dobles y corredizas, y escaleras.
- `ARQ-40` (line 1126) ARQ-40 epc_arch.review (qué ambientes une cada puerta; ambientes sin puerta, sin nombre, con código repetido o con área escrita distinta de la medida): mostrarlo en el editor y pasarlo al pipeline com
- `ARQ-41` (line 1127) ARQ-41 Ubicar el tablero contra un muro del ambiente (hoy {"room": ...} lo pone en el centro).
- `ARQ-38` (line 1133) ARQ-38 Fotos con OpenCV (Apache-2.0, opencv-python-headless): corregir la perspectiva marcando 4 puntos, detectar líneas en cualquier ángulo (hoy una imagen solo lee muros horizontales, verticales y a

**Feature TRZ**
- `TRZ-14` (line 1106) TRZ-14 Valores típicos, no de norma: tamaños de cada tipo, separaciones mínimas entre disciplinas y límites de ocupación son valores típicos; confirmarlos para cada proyecto contra su norma.
- `TRZ-15` (line 1107) TRZ-15 Alineación entre disciplinas: dos disciplinas de un mismo nivel deben compartir el punto 0,0; avisar o alinear automáticamente.
- `TRZ-17` (line 1108) TRZ-17 Táctil: pellizco y arrastre con dos dedos probados en pantalla táctil real; imán a vértices del fondo probado con un DXF real.
- `TRZ-18` (line 1109) TRZ-18 Teléfono: el encabezado del trazado ocupa casi toda la primera pantalla; plegarlo para que el editor quede a la vista.
- `TRZ-19` (line 1110) TRZ-19 Elegir símbolo con vista previa (biblioteca) y modos por disciplina (botonera propia de cada una).
- `TRZ-21` (line 1111) TRZ-21 Reglas de separación de la empresa: hay API y panel dentro del proyecto, falta la pantalla en Datos de la consola.
- `TRZ-22` (line 1112) TRZ-22 Más disciplinas con perfil propio (comunicaciones, climatización, civil, incendio): hoy solo hay eléctrica y cloacas, así que reglas como "fuerza y datos" no tienen con qué probarse.
- `TRZ-23` (line 1113) TRZ-23 Pasos y aberturas coordinadas: hoy son un pedido con medidas; falta que aparezcan como marca en el plano de las dos disciplinas.
- `TRZ-24` (line 1114) TRZ-24 Pendientes de antes: curvas en cables, elegir nodo intermedio de una ruta, desempate entre rutas iguales, valores de pendiente de cloacas de la norma, verificar el DXF en AutoCAD, GitHub Action
- `TRZ-25` (line 1115) TRZ-25 Subir dev a GitHub (solo cuando el responsable lo pida).
- `TRZ-27` (line 1117) TRZ-27 Probarlo con planos reales de arquitectura y ajustar los umbrales (params.json): hasta ahora solo hay pruebas con planos sintéticos.
- `TRZ-28` (line 1118) TRZ-28 Aceptar, corregir o borrar cada elemento reconocido (hoy se reconoce todo o nada); mostrar la confianza en el editor.
- `TRZ-29` (line 1119) TRZ-29 Imágenes: paredes en diagonal, arcos de puerta (visión clásica) y planos fotografiados o torcidos.
- `TRZ-30` (line 1120) TRZ-30 PDF de varias páginas y formularios anidados; rotación de página.
- `TRZ-31` (line 1121) TRZ-31 Planos con mucho detalle: el fondo que dibuja el motor es simplificado (sin textos ni sombreados); ofrecer mantener el fondo fiel y superponer lo reconocido.
- `TRZ-32` (line 1122) TRZ-32 Reglas de arquitectura para el trazado: avisar si una bandeja atraviesa una pared fuera de una puerta o ventana.

**Feature ESP**
- `ESP-01` (line 1134) ESP-01 Exportar a DXF los mapas de lux y el plano de tomacorrientes, y todo lo de optimizar el DXF (decidido el 2026-11-01; ver ILU-20).
- `ESP-02` (line 1135) ESP-02 Modelo único 2D/3D con exportación IFC (ADR-0032), fases 1 a 5. DWG no se necesita.
- `ESP-03` (line 1136) ESP-03 Subir dev a GitHub (solo cuando el dueño lo pida).

**Feature AUD**
- `AUD-01` (line 1175) AUD-01 (auditoría 2026-11-20, /mnt/project-files/auditoria/INFORME_auditoria_motores_pipelines.md, H4 y H5) Las 177 reglas AEA (config/normative/AR/electrical/aea90364/rules/) solo las consulta norm_r
- `AUD-06` (line 1177) AUD-06 (from AUD-02) Decide what happens with the Markdown-folder checks of document_verifier (CAL-010, a PM² framework tool): retire them as legacy, or adapt them to the rendered text of the delivera
- `AUD-03` (line 1178) AUD-03 (2026-11-30, WAITING_FOR_OWNER: the files exist in epc_pv/data/ (all pending review, extracted from delivered course material) and no code reads them, but nothing in the repository says which r
- `AUD-04` (line 1179) AUD-04 (H9, H10) catalog_dir de datasheets no se fija por defecto y no hay hojas de datos de PV; epc_lighting/data/luminaires.json y harness/catalogs/manufacturers son dos fuentes de la misma clase de

## BLOCKED (2)

### Epic: Siguiente (repo nuevo, 2026-11-13)

**Feature NORM**
- `NORM-01` (line 17) Revisar los valores de norma con harness/docs/validation/norm_verification_worksheet.xlsx y luego pedir la regeneración de los golden (87 casos de aea90364 y drawing), único motivo por el que la CI qu

### Epic: Roadmap (organized 2026-11-22, owner request)

**Feature SYM**
- `SYM-OD` (line 167) Open decisions of the PRD section 9: ids (keep file names plus aliases, or rename), shared record across views for the same meaning, where the catalogue spreadsheet lives, placement of the architectur

## Roadmap classes of the open tasks

Judgement of the 2026-11-29 roadmap analysis (`tools/build/roadmap_classes.json`); status stays in BACKLOG.md. WAITING_FOR_OWNER, WAITING_FOR_STANDARD and WAITING_FOR_DATA mark a task that cannot advance without the owner, a standard or data.

### Critical Path (Electrical MVP, or PV MVP) (5)

- `DGM-07` [MISSING] Feed `epc_pv` and PV drawings from the DC protection, earthing and SPD decision rules.
- `DGM-03` [PARTIAL] Combiner and AC protections in the single line; PV symbols.
- `E2-12` [PARTIAL] WAITING_FOR_OWNER The plan editor (web) is not in this repository; the pipeline already routes the vertical run. Decide where the editor lives or provide it.
- `E4-02` [PARTIAL] Structure is Proposal A and the text is bilingual (SPC-01). Left: the Document Writer agent drafts the text blocks (agent work, not code).
- `AUD-03` [MISSING] WAITING_FOR_OWNER The files exist and nothing says which result each feeds: decide per file, cross-check or driver.

### Professional Grade (57)

- `SYM-01` [PARTIAL] One symbol engine; each phase needs the golden review.
- `DGM-16` [PARTIAL] Mostly done (SLD, MLD, plan, PV, 3D, architecture are called functions). What is left is the purity baseline (24 uses in 14 files) and the dynamic test of DRW-02 (a); no byte may change.
- `DRW-01` [PARTIAL] One drawing engine over one kernel (ADR-0042).
- `SYM-02` [PARTIAL] One symbol engine; each phase needs the golden review.
- `SYM-03` [PARTIAL] One symbol engine; each phase needs the golden review.
- `SYM-06` [MISSING] WAITING_FOR_DATA Symbols without real geometry; a person supplies IEC 60617 shapes.
- `SYM-04` [PARTIAL] One symbol engine; each phase needs the golden review.
- `SYM-05` [PARTIAL] One symbol engine; each phase needs the golden review.
- `SYM-07` [PARTIAL] One symbol engine; each phase needs the golden review.
- `DGM-12` [MISSING] Relational diagram model drives SLD/MLD; analysis before netlist before calculation.
- `DGM-15` [MISSING] Discipline leaders and interdisciplinary coordinators.
- `DGM-13` [MISSING] Relational diagram model drives SLD/MLD; analysis before netlist before calculation.
- `DGM-02` [PARTIAL] Relational diagram model drives SLD/MLD; analysis before netlist before calculation.
- `DGM-10` [PARTIAL] WAITING_FOR_OWNER Functional and control schemes; needs ADR-0041 accepted and symbol geometry by a person.
- `DGM-11` [MISSING] Builders and topologies for PV strings and combiners, same model as the board.
- `DGM-14` [MISSING] Relational flow for PV plants (analysis, netlist, calculation, audit).
- `E2-04` [MISSING] HVAC power plan, manufacturer catalogue, DXF on issue.
- `E3-10` [PARTIAL] HVAC power plan, manufacturer catalogue, DXF on issue.
- `E4-05` [PARTIAL] HVAC power plan, manufacturer catalogue, DXF on issue.
- `E4-13` [PARTIAL] WAITING_FOR_DATA Material list: what is left is manufacturer catalogue data and reference prices from the owner; quantities from plans are done. Not an MVP blocker.
- `E4-08` [MISSING] WAITING_FOR_DATA Manufacturer catalogues and one luminaire source.
- `ILU-05` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-06` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-08` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-11` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-12` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-16` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-17` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `ILU-19` [MISSING] Lighting completeness: industrial rows, uniformity rules, non-rectangular rooms, exterior, emergency drawing.
- `TOM-03` [MISSING] Receptacles: clause quantities, placement by doors and furniture, special rules, special circuits.
- `TOM-04` [MISSING] Receptacles: clause quantities, placement by doors and furniture, special rules, special circuits.
- `TOM-05` [MISSING] Receptacles: clause quantities, placement by doors and furniture, special rules, special circuits.
- `TOM-06` [MISSING] Receptacles: clause quantities, placement by doors and furniture, special rules, special circuits.
- `SIM-24` [PARTIAL] No wind finding for a ground-mounted structure: a ground `layout` raised 6 m (`front_clearance_m`) gives no warning that wind, ballast, foundations an
- `SIM-26` [MISSING] The harness has no model of a raised strip structure: the elevation exists only as `front_clearance_m` (the 3D shows the modules at 6 m); no columns o
- `SIM-27` [PARTIAL] The PV generation does not reach the electrical side: 7 inverters (25.76 kW AC) have no feeders in the board, the cable sizing, the short-circuit and 
- `SIM-29` [MISSING] A PV string cable that is not sized leaves the BOQ and the RFQ without any PV cable line and says nothing about it there (the major finding is only in
- `SIM-30` [MISSING] Shading: the computed obstacle loss is applied only in roof mode and only when it exceeds the typical 3 % (PV-31 keeps the larger), so SIM-PV-01B (a m
- `SIM-31` [MISSING] Document file names: the rendered documents are called `boq.pdf`, `calculation_memo.docx` and so on and the manifest carries `code: null` for every en
- `SIM-32` [MISSING] A non-building run delivers no document files unless `engine_inputs.documents.formats` is given: the first SIM-PV-01 run produced only the DXF drawing
- `SIM-34` [MISSING] A missing or relative `datasheets.catalog_dir` blocks the whole documents stage (11) and with it every PV document: an optional catalogue should not b
- `ARQ-24` [MISSING] Architecture authoring and review, board against a wall, IRAM sheet from backend.
- `ARQ-25` [MISSING] WAITING_FOR_OWNER PRD changes awaiting approval.
- `ARQ-35` [MISSING] Architecture authoring and review, board against a wall, IRAM sheet from backend.
- `ARQ-37` [MISSING] One drawing engine over one kernel (ADR-0042).
- `TRZ-14` [MISSING] Editor: typical sizes, alignment and coordination between disciplines, separation rules, openings, architecture rules.
- `TRZ-15` [MISSING] Editor: typical sizes, alignment and coordination between disciplines, separation rules, openings, architecture rules.
- `TRZ-21` [MISSING] Editor: typical sizes, alignment and coordination between disciplines, separation rules, openings, architecture rules.
- `TRZ-22` [MISSING] Editor: typical sizes, alignment and coordination between disciplines, separation rules, openings, architecture rules.
- `TRZ-23` [MISSING] Editor: typical sizes, alignment and coordination between disciplines, separation rules, openings, architecture rules.
- `TRZ-32` [MISSING] Editor: typical sizes, alignment and coordination between disciplines, separation rules, openings, architecture rules.
- `ARQ-39` [MISSING] Architecture authoring and review, board against a wall, IRAM sheet from backend.
- `ARQ-40` [MISSING] Architecture authoring and review, board against a wall, IRAM sheet from backend.
- `ARQ-41` [MISSING] Architecture authoring and review, board against a wall, IRAM sheet from backend.
- `ESP-02` [MISSING] Single 2D/3D model with IFC export (ADR-0032).
- `AUD-04` [MISSING] WAITING_FOR_DATA Manufacturer catalogues and one luminaire source.
- `DRW-02` [PARTIAL] One drawing engine over one kernel (ADR-0042).

### Production Ready (24)

- `NORM-01` [BLOCKED] WAITING_FOR_STANDARD Verification of norm values by a person; then re-record the golden once. Gates production and the D21 rule.
- `PRB-04` [PARTIAL] WAITING_FOR_STANDARD MVP part done (explicit parallel_needed finding). The calculation needs parallel-conductor factors from the standard, verified by a person.
- `PRB-07` [MISSING] Voltages outside 380/400 V and MV.
- `SYM-OD` [BLOCKED] WAITING_FOR_OWNER Standards and decisions only the owner can supply.
- `DGM-04` [MISSING] WAITING_FOR_OWNER Standards and decisions only the owner can supply.
- `DGM-05` [MISSING] WAITING_FOR_STANDARD Standards and decisions only the owner can supply.
- `DGM-06` [MISSING] WAITING_FOR_STANDARD Standards and decisions only the owner can supply.
- `E2-05` [PARTIAL] WAITING_FOR_STANDARD Norm review list; the owner reviews.
- `E2-13` [PARTIAL] WAITING_FOR_OWNER Default insulation PVC vs XLPE; changes 28 tests and golden results; owner approves.
- `E5-05` [MISSING] WAITING_FOR_STANDARD Standards and decisions only the owner can supply.
- `E5-01` [MISSING] WAITING_FOR_STANDARD Verification of norm values by a person; then re-record the golden once. Gates production and the D21 rule.
- `E5-02` [MISSING] WAITING_FOR_DATA Real luminaires and receptacles.
- `E5-03` [MISSING] WAITING_FOR_DATA Real plans to tune the readers.
- `E5-04` [PARTIAL] WAITING_FOR_STANDARD Verification of norm values by a person; then re-record the golden once. Gates production and the D21 rule.
- `ILU-01` [MISSING] WAITING_FOR_STANDARD Verification of norm values by a person; then re-record the golden once. Gates production and the D21 rule.
- `ILU-02` [MISSING] WAITING_FOR_STANDARD Verification of norm values by a person; then re-record the golden once. Gates production and the D21 rule.
- `ILU-03` [MISSING] WAITING_FOR_DATA Real luminaires and receptacles.
- `ILU-04` [MISSING] WAITING_FOR_DATA Real luminaires and receptacles.
- `TOM-01` [MISSING] WAITING_FOR_STANDARD Verification of norm values by a person; then re-record the golden once. Gates production and the D21 rule.
- `TOM-02` [MISSING] WAITING_FOR_DATA Real luminaires and receptacles.
- `TRZ-20` [MISSING] Manual browser test of the editor.
- `SIM-25` [MISSING] Structural verification of an elevated PV structure (a 134 m x 1.5 m strip 6 m above the ground in SIM-PV-01): wind loads and suction, overturning, ba
- `SIM-33` [MISSING] Grounding and lightning of an elevated metallic structure: only the frame bonding section (6 mm2 copper) exists; no earth electrode or grid study for 
- `AUD-01` [MISSING] WAITING_FOR_OWNER The 177 AEA rules feed stage 2 and calc_check; owner decides.

### Nice To Have (67)

- `E2-11` [MISSING] WAITING_FOR_OWNER Owner decisions or release tasks (outside agent work).
- `ILU-07` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `ILU-09` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `ILU-10` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `ILU-13` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `ILU-15` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `ILU-18` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `ILU-21` [MISSING] Lighting extras: other standards, inter-reflections, UGR, IES import, history, speed, drag preview.
- `TOM-08` [MISSING] DXF export of lux and receptacle maps; browser check.
- `TOM-09` [MISSING] DXF export of lux and receptacle maps; browser check.
- `TRZ-10` [PARTIAL] Editor ergonomics and modes.
- `SIM-20` [MISSING] WAITING_FOR_OWNER Deferred owner decisions from SIM-13: automatic sheet format (P1) and intermediate scales (P2).
- `SIM-35` [MISSING] Observations of SIM-PV-01 without a defect: after `draft_ready` a change of inputs needs a review correction record before a rerun (the state machine 
- `E2-10` [MISSING] WAITING_FOR_OWNER Owner decisions or release tasks (outside agent work).
- `ARQ-01` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-02` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-03` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-04` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-05` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-06` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-07` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-08` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-09` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-10` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-11` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-12` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-13` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-14` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-15` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-16` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-17` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-18` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-20` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-21` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-22` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-23` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-26` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-29` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-30` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-31` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-32` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-33` [MISSING] Accuracy of reading raster plans (PNG): may be superseded by INP-01; owner to decide.
- `ARQ-34` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ARQ-36` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `TRZ-08` [PARTIAL] Editor ergonomics and modes.
- `TRZ-09` [PARTIAL] Editor ergonomics and modes.
- `TRZ-12` [PARTIAL] Editor ergonomics and modes.
- `TRZ-17` [MISSING] Editor ergonomics and modes.
- `TRZ-18` [MISSING] Editor ergonomics and modes.
- `TRZ-19` [MISSING] Editor ergonomics and modes.
- `TRZ-24` [MISSING] Editor ergonomics and modes.
- `TRZ-25` [MISSING] WAITING_FOR_OWNER Owner decisions or release tasks (outside agent work).
- `TRZ-26` [PARTIAL] Scanned and photographed plans: may be superseded by INP-01 (the model reads any file).
- `TRZ-27` [MISSING] Editor ergonomics and modes.
- `TRZ-28` [MISSING] Editor ergonomics and modes.
- `TRZ-29` [MISSING] Scanned and photographed plans: may be superseded by INP-01 (the model reads any file).
- `TRZ-30` [MISSING] Scanned and photographed plans: may be superseded by INP-01 (the model reads any file).
- `TRZ-31` [MISSING] Scanned and photographed plans: may be superseded by INP-01 (the model reads any file).
- `ARQ-42` [PARTIAL] 3D, sections and LOD 400: the text says done on 2026-11-15; confirm and close.
- `ARQ-43` [PARTIAL] 3D, sections and LOD 400: the text says done on 2026-11-15; confirm and close.
- `ARQ-44` [PARTIAL] 3D, sections and LOD 400: the text says done on 2026-11-15; confirm and close.
- `ARQ-45` [PARTIAL] 3D, sections and LOD 400: the text says done on 2026-11-15; confirm and close.
- `ARQ-46` [PARTIAL] 3D, sections and LOD 400: the text says done on 2026-11-15; confirm and close.
- `ARQ-38` [MISSING] Sheet cosmetics, speed, visual regression, photos.
- `ESP-01` [MISSING] DXF export of lux and receptacle maps; browser check.
- `ESP-03` [MISSING] WAITING_FOR_OWNER Owner decisions or release tasks (outside agent work).
- `AUD-06` [MISSING] WAITING_FOR_OWNER Decide the fate of the Markdown-folder checks of document_verifier; optional `together` note.

### Waiting (cannot advance without the owner, a standard or data)

- WAITING_FOR_DATA (9): `SYM-06`, `E4-13`, `E4-08`, `E5-02`, `E5-03`, `ILU-03`, `ILU-04`, `TOM-02`, `AUD-04`
- WAITING_FOR_OWNER (14): `DGM-10`, `SYM-OD`, `DGM-04`, `E2-12`, `E2-13`, `E2-11`, `SIM-20`, `E2-10`, `ARQ-25`, `TRZ-25`, `ESP-03`, `AUD-01`, `AUD-06`, `AUD-03`
- WAITING_FOR_STANDARD (11): `NORM-01`, `PRB-04`, `DGM-05`, `DGM-06`, `E2-05`, `E5-05`, `E5-01`, `E5-04`, `ILU-01`, `ILU-02`, `TOM-01`
