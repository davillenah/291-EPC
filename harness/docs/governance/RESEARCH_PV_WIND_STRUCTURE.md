# Research record: wind, structure, foundations, lightning and grounding of an elevated PV structure / Registro de investigación: viento, estructura, fundaciones, rayos y puesta a tierra de una estructura FV elevada

**Label / Etiqueta:** Research-Derived, Pending Verification / Derivado de investigación, pendiente de verificación. Date: 2026-11-30. Method: two low-effort research agents (haiku), findings compared. **Nothing was implemented.** Trigger: simulation SIM-PV-01 (a 134 m x 1.5 m structure with its lowest edge 6 m above the ground), finding SIM-24.

**Limit of this record / Límite:** neither agent could read a primary standard (EN 1991-1-4, ASCE 7-22, SEAOC PV2, CIRSOC 102, IEC TS 62738, IEC TS 62782, IEC 62305, IEC 62548, IRAM 2184, AEA 92305 and AEA 95201 were not accessible as text); everything comes from search snippets and secondary pages. Every clause number below is a lead to verify, never a requirement.

## 1. What calculations should exist / Qué cálculos deberían existir
1. **Wind action:** basic wind speed and return period; terrain category and height factor at the mounting height; velocity pressure q = 1/2 rho V^2 (EN: q_p(z) = c_e(z) q_b; ASCE: q_h = 0.00256 Kz Kzt Kd Ke V^2); net pressure coefficients of an open monopitch table by tilt and zone (edge and corner zones higher); array edge and pressure-equalization factors (gamma_E, gamma_a), row shielding; resulting suction, uplift and drag on modules, rails and posts (pressure times tributary area).
2. **Module check:** the computed pressure against the module's rated mechanical load (IEC 61215 asks for at least 2400 Pa and the dynamic test of IEC TS 62782; this is a qualification test, not a wind calculation).
3. **Equilibrium of the structure:** sliding, overturning and uplift for ballasted or foundation-supported tables, with friction and safety factors; load combinations (permanent, wind, snow, thermal) per the structural code; deflection and serviceability limits; connection and anchor design.
4. **Foundations and anchors:** driven piles, helical piles, micropiles, footings, ballast; pull-out and lateral checks with soil data (profile, SPT or CPT, groundwater, frost depth) and pile load tests.
5. **Dynamics of a long slender table:** torsional flutter and galloping at low tilt (about 0 to 30 degrees), vortex shedding at high tilt, natural frequency and damping, thermal expansion joints for a 134 m run, fatigue.
6. **Lightning and grounding of an elevated metallic structure:** IEC 62305 risk assessment (parts 1 to 4); whether the array needs air terminals and how frames and columns join the lightning protection (not found in any excerpt); bonding between columns; an earth electrode per column or a ring; step and touch voltage; soil resistivity; surge protection.
7. **Access at height:** fall protection for cleaning and maintenance (EN 795 and EN 353 were named, not read).

## 2. Inputs required / Datos necesarios
Site wind speed and return period, terrain category, mounting heights (lowest and highest edge), tilt, module and table dimensions (1.5 x 134 m), row spacing and gaps, ground clearance, module frame, rail and post geometry, module rated pressure, wind-tunnel data if any; soil data and resistivity; snow and temperature range; friction coefficient of the base; the owner's choice of design method (see conflicts).

## 3. Standards involved (leads, not verified) / Normas implicadas
Wind: EN 1991-1-4 (no PV clause; the canopy-roof section 7.3 is used in practice), ASCE 7-16 and 7-22 chapter 29 (rooftop arrays 29.4.3 and 29.4.4; ground-mounted fixed-tilt arrays reported in 7-22 as 29.4.5), SEAOC PV2-2017, IEC TS 62738 (ground-mounted plants, 5.6.2 wind), CIRSOC 102 (the INTI copy found is the 1994 edition; no PV provision seen). Structure: EN 1990, EN 1993, EN 1999, ASCE 7, CIRSOC 301 and 201. Foundations: EN 1997. Modules: IEC 61215, IEC TS 62782. Lightning and grounding: IEC 62305 (the 2024 edition of part 3 is current), IEC 62548-1:2023 (section 7.3.2 earthing and bonding), IEC 60364-7-712 and AEA 90364-7-712, IEC 60364-5-54, IRAM 2184 and AEA 92305 series, AEA 95201:2018.

## 4. Where each part belongs / Dónde va cada parte
- **PV (`epc_pv`, discipline stage):** the geometry the others need (table size, tilt, clearance, rows), the module rating check against a computed pressure, the documents and the findings; no wind code values.
- **A shared structural engine (parent):** wind action and its coefficients, load combinations, sliding, overturning and uplift, ballast, anchor and foundation checks, dynamic checks, thermal movement. It serves PV tables, roofs, canopies, signs and equipment platforms, so by the parent and child rule it should not be PV-specific. This is an architecture decision for the owner (WND-04).
- **Grounding and lightning (`grounding` engine and the electrical discipline):** electrodes of the columns, equipotential bonding, step and touch voltage, the lightning risk assessment and surge protection.

## 5. Conflicts between sources / Conflictos
- Free-standing PV tables: the canopy-roof approach (EN 1991-1-4 section 7.3, Dlubal) against the free-standing wall or signboard approach (a Chalmers thesis) against the array approach (ASCE 7-22).
- SEAOC PV2 is for low-profile roof arrays; a SEIA-hosted paper says its flexibility threshold is unsuitable for small ground-mounted arrays.
- CIRSOC 102: an AMCA study says it does not treat PV panels; interpretation varies.
- A 6 m elevated, exposed table is outside the usual envelope of the PV provisions; a source says they are a reasonable estimate only and wind-tunnel data are needed for final design.
- Ballast factors (67 % and 50 to 200 % in a patent, 1.5 or more in a vendor article, friction 0.3 with 1.35 in UK guidance) are not authoritative and differ; none is recorded.

## 6. Warnings that should exist before a full implementation / Avisos previos
Done: the note `structure/wind_pending` for ground and flat-roof structures (SIM-24). To add (WND-13): separate notes for lightning exposure and grounding of an elevated metallic structure, dynamic effects of long tables, fall protection for maintenance, and a line in the PV memorandum; the 2 m height at which the wind note says the structure is more exposed is a text choice of the harness, not a norm value, and the owner may set or remove it.

## 7. What a person must supply / Qué debe aportar una persona
The standards as text or the extracted tables (never stored as documents: the harness extracts data to JSON with a short citation): CIRSOC 102 (current edition) with the wind map, EN 1991-1-4 with the Argentine reading, ASCE 7-22 chapter 29, IEC TS 62738 section 5.6, IEC 62305-3:2024, IEC 62548-1:2023 section 7.3, IRAM 2184 or AEA 92305 and AEA 95201, plus the owner's decisions on the design method and on where the structural engine lives.

## 8. Second round and implementation (2026-11-30, owner instruction: research is not the end) / Segunda ronda e implementación
Two more research agents tried to extract the formulas, constants and tables (wind: EN 1991-1-4 and ASCE 7; stability, foundations, lightning and earthing). Neither could read a primary text (the EN PDF came back as binary; the IEC and IEEE pages were paywalled or images), and neither found the net pressure coefficients of Table 7.6 or a ground-mounted array table. What they found, and the standard statics and soil mechanics the author knows, were implemented and marked Research-Derived, Pending Verification:
- `epc_structures` (wind action, stability, foundations, thermal movement, `wind_memorandum`) and `epc_lightning` (exposure, rolling sphere, touch and step limits, electrodes, `lightning_memorandum`), two calculation engines with their constants in `data/*_reference.json` (each entry says what it rests on: a secondary page, a search snippet or the author's memory), their `not_obtained` list and `pending` norm records.
- The net pressure coefficients, the wind speed, the soil data, the friction and safety factors, the risk probabilities and losses, the surface-layer factor and the clearing time are INPUTS of the client and are never defaulted.
- Stage 3 takes `engine_inputs.pv.structure` and `.lightning` (the table is taken from the ground layout), raises findings, and stage 11 produces the `wind_memorandum` and `lightning_memorandum` documents.
- Values the author knows from memory and no source confirmed (z0 per category, c0, kI, rho = 1.25, the factor 7, Kd = 0.85, N_g = 0.04 Td^1.25, C_d, the tolerable risk 1e-5, the partial factors 0.9 and 1.5, Broms' short-pile formula) are labelled as such in the data; a person verifies them against the standards.
