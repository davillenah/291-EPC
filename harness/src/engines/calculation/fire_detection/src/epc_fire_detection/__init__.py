"""fire_detection: layout, power, audibility and zoning calculations of a fire detection and alarm system (detection only: no suppression).

First engine of the fire protection discipline (FDA items of the BACKLOG). Pure functions: every datum is an argument. Everything that comes from research is Research-Derived, Pending Verification
(`data/fire_detection_reference.json`, `norm_register/`): the standard, the coverage overrides, the durations, the ageing factor, the circuit data, the sound levels and the zone limit are inputs of the project,
never defaulted here; what the research could not obtain is listed under `not_obtained`.
"""
from epc_fire_detection.audibility import audibility_check, distance_for_level, level_at_distance, required_level_db
from epc_fire_detection.coverage import coverage_rule
from epc_fire_detection.errors import FireDetectionError
from epc_fire_detection.layout import max_distance_to_detector, room_grid
from epc_fire_detection.memorandum import fire_detection_memorandum
from epc_fire_detection.power import battery_capacity_ah, loop_check, max_length_m, voltage_drop
from epc_fire_detection.reference import reference
from epc_fire_detection.zoning import zone_areas, zone_check

__all__ = ["FireDetectionError", "reference", "coverage_rule", "room_grid", "max_distance_to_detector", "battery_capacity_ah", "voltage_drop", "max_length_m", "loop_check", "level_at_distance",
           "distance_for_level", "required_level_db", "audibility_check", "zone_areas", "zone_check", "fire_detection_memorandum"]
__version__ = "0.1.0"
