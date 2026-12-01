# fire_detection

First engine of the fire protection discipline: layout, power, audibility and zoning calculations of a fire detection and alarm system (detection only: suppression is a later, separate workstream). Pure functions: every datum is an argument.

**Research-Derived, Pending Verification.** The constants come from two research passes (`docs/governance/RESEARCH_FIRE_DETECTION.md`); no primary standard was read (NFPA 72, BS 5839-1, EN 54-14 and the EN 54 parts were not accessible). Each entry of `data/fire_detection_reference.json` says what it rests on; what was not obtained is under `not_obtained` and is an input of the project. The fire strategy, the risk assessment and the authority's requirements are inputs, never defaulted. A person verifies every value.

| Function | What it does |
|---|---|
| `coverage_rule` | coverage radius and area of a detector type under a standard (NFPA 72 smoke, BS 5839-1 smoke and heat), or the client's override from the detector listing |
| `room_grid`, `max_distance_to_detector` | the smallest regular detector grid of a rectangular room and an independent check of it |
| `battery_capacity_ah`, `voltage_drop`, `max_length_m`, `loop_check` | battery capacity, circuit voltage drop and length, loop limits against the manufacturer's values |
| `level_at_distance`, `distance_for_level`, `required_level_db`, `audibility_check` | free-field sound level of a sounder and the check at the farthest listener |
| `zone_areas`, `zone_check` | zone areas against a limit the project gives |
| `fire_detection_memorandum` | the whole chain as a document (`examples/office_floor.json`) |

Not covered: corridors, sloped, high, beam and joist ceilings, air flow, aspirating and beam detectors, strobes, manual call point positions, addressable loop design, cause and effect, networking and redundancy (FDA items of the BACKLOG).
