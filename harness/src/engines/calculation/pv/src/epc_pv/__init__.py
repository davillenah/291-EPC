"""epc_pv: hourly energy yield of a grid-connected photovoltaic plant and its string layout. See README.md."""
from epc_pv.model import Options, PvError, Result
from epc_pv.layout import plan as plan_layout
from epc_pv.roof import plan as plan_roof
from epc_pv.pipeline import run
from epc_pv.dc_protection import notes as dc_protection_notes, reference as dc_protection_reference, string_fuse
from epc_pv.shading import obstacle_shading
from epc_pv.om_plan import plan as om_plan, reference as om_reference
from epc_pv.economics import lifetime as lifetime_economics
from epc_pv.earthing import bonding_conductor, notes as earthing_notes, reference as earthing_reference
from epc_pv.inverter_curve import weighted_efficiency as inverter_weighted_efficiency, reference as inverter_efficiency_reference
from epc_pv.dc_cables import ambient_factor as dc_cable_ambient_factor, conductor_temp_c as dc_cable_conductor_temp_c, reference as dc_cable_reference, sections as dc_cable_sections, size_string_cable, string_cable_total_m as dc_cable_total_m

__version__ = "0.1.0"                                    # equals config.VERSION and pyproject.toml (the architecture test checks the last)

__all__ = ["run", "obstacle_shading", "om_plan", "om_reference", "lifetime_economics", "plan_layout", "plan_roof", "string_fuse", "inverter_weighted_efficiency", "inverter_efficiency_reference", "bonding_conductor", "earthing_notes", "earthing_reference", "dc_protection_notes", "dc_protection_reference", "size_string_cable", "dc_cable_total_m", "dc_cable_sections", "dc_cable_conductor_temp_c", "dc_cable_ambient_factor", "dc_cable_reference", "Options", "Result", "PvError", "__version__"]
