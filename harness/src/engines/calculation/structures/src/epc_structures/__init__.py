"""structures: wind action, stability, foundations and thermal movement of exposed structures (a PV table raised on columns, a canopy, a sign).

Shared structural engine (ADR-0043 parent and child rule, WND-04): PV keeps the geometry and the documents, this engine keeps the wind and the statics. Pure functions: every datum is an argument.
Everything that comes from research is Research-Derived, Pending Verification (`data/structures_reference.json`, `norm_register/`): the net pressure coefficients, the wind speed, the soil data and the safety
factors are inputs of the client, never defaulted here.
"""
from epc_structures.errors import StructuresError
from epc_structures.foundations import broms_short_cohesionless, footing_pressure, pile_pullout
from epc_structures.loads import dead_load, force_sensitivity
from epc_structures.memorandum import wind_memorandum
from epc_structures.reference import reference
from epc_structures.stability import stability
from epc_structures.thermal import expansion, joints_needed
from epc_structures.wind import asce_velocity_pressure, en_velocity_pressure, table_geometry, table_wind_forces

__all__ = ["StructuresError", "reference", "en_velocity_pressure", "asce_velocity_pressure", "table_geometry", "table_wind_forces", "stability", "pile_pullout", "broms_short_cohesionless",
           "footing_pressure", "expansion", "joints_needed", "wind_memorandum", "dead_load", "force_sensitivity"]
__version__ = "0.1.0"
