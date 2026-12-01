# Research record: shading of roof modules by obstacles (PV-14) / Registro: sombreado de módulos por obstáculos

**Label / Etiqueta:** Research-Derived, Pending Verification / Derivado de investigación, pendiente de verificación. Date: 2026-11-30. Method: geometry from first principles; no external source and no norm value, so no research agents were launched.

## Method / Método
- Obstacle = vertical prism over a rectangle of the roof plane (`height_m`). Shadow on the plane for one sun position = convex hull of the base and of the top projected along the sun ray. Shaded share of a module = shadow area inside the module rectangle. / Obstáculo = prisma vertical; sombra = envolvente convexa de la base y de la cima proyectada.
- Sun: `epc_pv.solar.position`, the 21st of each month, every 30 minutes, elevation above 5 degrees, sun in front of the plane.
- Weight: direct beam on the plane = clear-sky beam (Meinel and Meinel: 0.7 ** AM**0.678 times the extraterrestrial value) times cos of the angle of incidence. / Peso: haz directo de cielo claro por coseno de incidencia.

## Assumptions and limits / Supuestos y límites
- Clear-sky weighting and 12 sample days are assumptions; real weather would shift the percentage.
- Only the direct beam is shaded. Diffuse light is not reduced, so the loss is a lower bound.
- The roof DXF carries no obstacle height: `height_m` must be given; an obstacle without it is listed and not evaluated, never defaulted.
- Not covered: shade between rows of a flat roof (see `flatroof`), obstacles outside the plane (neighbouring buildings, trees), partial-shade effects on strings and bypass diodes (electrical mismatch), the `feasibility/shading_loss_tables_ar.json` tables (they need the sun-path chart of the province: AUD-03).

## Implementation / Implementación
`epc_pv.shading.obstacle_shading(plane, latitude, longitude)`, exported as `epc_pv.obstacle_shading`; tests `pv/tests/test_shading.py`. Not wired into the yield (`run`) yet: wiring changes yield numbers, see PV-31.
