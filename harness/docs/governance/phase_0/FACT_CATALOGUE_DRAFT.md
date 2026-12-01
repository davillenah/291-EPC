# Fact catalogue (draft) (Phase 0 deliverable)

**Status:** DRAFT for the owner (2026-11-30). A proposal of keys, owners and suppliers seeded from the validation exercises, the PV and fire detection procedures and the engine input guide. **Research-Derived, Pending Verification.** It contains no value, no threshold and no norm number. The owner completes and approves it with the first scenarios. Format and rules: `FACT_MODEL_SPEC.md`.

Columns: **key** (`domain.name`); **kind** (S scalar, T text, C choice, D dataset, R reference); **owner** (one discipline, section 2); **supplier** (who gives it); **min status** (minimum accepted status for the discipline that needs it most; `m` measured, `g` given reviewed, `d` derived, `a` any); **used by** (consumers). Disciplines: GEN general, HSE, GEO geotechnical, CIV civil, STR structures, ARC architecture, PV, MV, LV, ERT earthing, LPS lightning, CAB cable systems, FDT fire detection, FSP fire suppression, COM communications and SCADA, SVY survey, UTL interconnection.

## 1. Catalogue (106 keys, a first set the owner extends)

### Project and objective (owner GEN)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| project.phase | C | client | g | all |
| project.regulator_or_authority | T | client | g | all |
| project.client_specification_exists | C | client | g | all |
| objective.type | C | client | g | all |
| objective.pv_target_power | S | client | g | PV, LV, MV, UTL |
| objective.energy_use | C | client | g | PV, UTL |
| objective.budget_range | S | client | a | GEN |
| objective.deadline | S | client | g | GEN |

### Site (owner SVY unless noted)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| site.location | S | client | g | all environmental disciplines |
| site.ownership_and_permission | T | client | g | all |
| site.access_and_shutdown_windows | T | client | g | HSE, CIV, STR, LV |
| site.existing_services | D | client | m | CIV, CAB |
| site.topography | D | surveyor | m | PV, STR, CIV, CAB |
| site.obstacles_and_shading | D | surveyor | m | PV |
| site.land_area | S | client | g | PV, CIV |
| site.land_use_restrictions | T | client | g | GEN, CIV |
| site.altitude | S | surveyor | g | PV, LV |

### Environment (derived from location, owner by discipline)
| Key | Kind | Owner | Supplier | Min | Used by |
|---|---|---|---|---|---|
| wind.design_speed | S | STR | research then confirmed | d | STR, PV |
| wind.exposure | C | STR | surveyor | g | STR |
| lightning.flash_density | S | LPS | research then confirmed | d | LPS |
| climate.temperature_range | S | PV | research | d | PV, LV |
| climate.snow_load | S | STR | research | d | STR |

### Existing structure (owner STR)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| structure.exists | C | client | g | STR, PV |
| structure.current_use | T | client | g | STR, HSE |
| structure.owner_and_permission | T | client | g | GEN |
| structure.length | S | surveyor | m | PV, STR |
| structure.width | S | surveyor | m | PV, STR |
| structure.height | S | surveyor | m | PV, STR, LPS, HSE |
| structure.support_spacing | S | surveyor | m | STR |
| structure.support_lines | S | rule | d | STR, PV |
| structure.azimuth | S | surveyor | m | PV |
| structure.member_type | C | client | g | STR |
| structure.member_size | S | structural engineer | m | STR |
| structure.steel_grade | C | structural engineer | m | STR |
| structure.connections | D | structural engineer | m | STR |
| structure.condition | T | structural engineer | m | STR, HSE |
| structure.foundations | D | structural engineer | m | STR, GEO, CIV |
| structure.drawings_available | C | client | g | STR |
| structure.design_basis | T | client | g | STR |
| structure.capacity_verdict | C | STR | decided | PV, STR |

### Soil (owner GEO)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| soil.bearing_capacity | S | geotechnical engineer | m | CIV, STR, ARC |
| soil.water_table | S | geotechnical engineer | m | CIV, CAB, ARC |
| soil.resistivity | S | geotechnical engineer or surveyor | m | ERT, LPS |
| soil.thermal_resistivity | S | geotechnical engineer | m | CAB |
| soil.corrosivity | C | geotechnical engineer | m | CIV, STR, ERT |
| soil.profile | D | geotechnical engineer | m | CIV, STR |

### Loads and sources
| Key | Kind | Owner | Supplier | Min | Used by |
|---|---|---|---|---|---|
| load.description | T | LV | client | g | LV |
| load.rated_power | S | LV | client | g | LV, MV |
| load.voltage | S | LV | client | g | LV |
| load.simultaneity | S | LV | client | g | LV |
| load.list | D | LV | client | g | LV |
| source.exists | C | LV | client | g | LV |
| source.breaker_rating | S | LV | client | g | LV |
| source.breaker_breaking_capacity | S | LV | client | g | LV |
| source.short_circuit_level | S | LV | client or utility | g | LV, ERT, PV, COM |
| source.neutral_scheme | C | LV | client | g | LV, ERT |
| source.busbar_operating_scheme | T | LV | client | g | LV |
| source.voltage | S | LV | client | g | LV |

### Utility and interconnection (owner UTL; utility is an external source, custodian MV)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| utility.connection_point | T | utility | g | MV, LV, PV |
| utility.voltage | S | utility | g | MV, LV, PV |
| utility.export_limit | S | utility | g | PV, COM |
| utility.rules | R | utility | g | MV, PV |
| utility.approval_status | C | utility | g | GEN, MV, PV |
| utility.short_circuit_level | S | utility | g | MV, LV, ERT |
| utility.metering_requirements | T | utility | g | MV, COM |

### Earthing, lightning and routes
| Key | Kind | Owner | Supplier | Min | Used by |
|---|---|---|---|---|---|
| earthing.existing_network | D | ERT | client | m | ERT |
| earthing.scheme | C | ERT | client | g | ERT, LV |
| earthing.target_resistance | S | ERT | client (criterion) | g | ERT |
| lightning.risk_result | C | LPS | LPS | d | LPS, STR, ERT |
| structure.used_as_natural_down_conductor | C | LPS | LPS | decided | STR, CIV, ERT, HSE |
| route.type | C | CAB | CAB | g | CAB, CIV |
| route.length | S | CAB | surveyor | m | CAB |
| route.crossings | D | CAB | surveyor | m | CAB, CIV |
| route.use_of_existing_structure | C | CAB | client | decided | CAB, STR |
| route.existing_tray_capacity | S | CAB | client | m | CAB |

### Foundations and civil (interfaces)
| Key | Kind | Owner | Supplier | Min | Used by |
|---|---|---|---|---|---|
| foundation.base_reactions | S | STR | STR | d | CIV, GEO |
| foundation.anchor_group_layout | D | STR | STR | d | CIV |
| foundation.embed_provision | D | CIV | CIV | d | STR |
| route.trench_section_required | S | CAB | CAB | d | CIV |
| route.trench_section_provided | S | CIV | CIV | d | CAB |
| foundation.earth_electrode_requirement | D | ERT | ERT | d | CIV |
| foundation.earth_electrode_provision | D | CIV | CIV | d | ERT |
| room.dimensions_and_clearances | D | ARC | ARC | d | MV, LV, COM, FDT |

### Photovoltaic results (owner PV)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| pv.energy_yield | S | rule | d | PV, UTL |
| pv.shading_loss | S | rule | d | PV |

### Building and fire (owner FDT unless noted)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| building.use | C | client | g | FDT, ARC |
| building.state | C | client | g | FDT |
| building.floors | S | client | g | FDT, ARC |
| building.area | S | plan | d | FDT |
| building.ceiling_heights | D | plan or surveyor | m | FDT |
| building.occupancy_class | C | client | g | FDT |
| building.fire_compartments | D | architect | g | FDT, FSP |
| fire.applicable_standard | R | client and authority | g (person confirms) | FDT, FSP |
| fire.authority | T | client | g | FDT, FSP |
| fire.detection_required | C | client | g | FDT |
| fire.suppression_required | C | client | g | FSP |
| fire.detection_zones | D | FDT | d | FSP, ARC, COM |
| fire.suppression_zones | D | FSP | d | FDT, ARC, COM |
| fire.release_condition | T | FSP | d | FDT, COM, LV |
| fire.release_signal | T | FDT | d | FSP, COM |
| suppression.pump_load | S | FSP | d | LV, MV |

### Communications and SCADA (owner COM)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| signal.list | D | all producers | d | COM, LV, MV, PV, FDT |
| tag.naming_scheme | R | GEN | g | all |
| auxiliary_power.requirement | S | COM | d | LV |
| network.architecture | T | COM | g | COM |

### Existing facility (owner by asset; one custodian per asset)
| Key | Kind | Supplier | Min | Used by |
|---|---|---|---|---|
| existing.asset.<id>.data | D | client | m | every discipline touching it |

## 2. Rules for the catalogue
1. Every key has exactly one owner discipline; the check fails otherwise.
2. A concept shared by two disciplines is split into separate keys with separate owners and a mapping fact (for example `fire.detection_zones` and `fire.suppression_zones`).
3. A requirement and provision pair uses two keys that name each other.
4. External sources (utility, vendor) are never owners; the custodian is the internal discipline named in the table.
5. Keys describe engineering facts, not norm values. A norm value lives in the norm register, `pending review`, and is never defaulted here.
6. Keys never contain a client name, a site name or a maker's code (owner rule on own nomenclature).
7. The minimum status of each key per discipline lives in that discipline's intake set, not here; the column above is the strongest requirement among users, as a starting point.

## 3. What the owner must provide
1. Complete and approve the keys per discipline.
2. The minimum status of each key in each intake set.
3. Thresholds that connect facts to rules (for example, which structure condition triggers a structural check; when a lightning risk assessment is required for an outdoor board).
4. The list of external sources and their custodians.
Until then the Discovery engine fails loudly when a rule needs a threshold that does not exist, by design.
