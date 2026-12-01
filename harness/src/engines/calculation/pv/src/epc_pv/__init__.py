"""epc_pv: hourly energy yield of a grid-connected photovoltaic plant and its string layout. See README.md."""
from epc_pv.dc_cables import ambient_factor as dc_cable_ambient_factor, conductor_temp_c as dc_cable_conductor_temp_c, reference as dc_cable_reference, sections as dc_cable_sections, size_string_cable, string_cable_total_m as dc_cable_total_m
from epc_pv.dc_protection import notes as dc_protection_notes, reference as dc_protection_reference, string_fuse
from epc_pv.earthing import bonding_conductor, notes as earthing_notes, reference as earthing_reference
from epc_pv.om_plan import plan as om_plan, reference as om_reference
from epc_pv.model import Options, PvError, Result
from epc_pv.layout import check as check_layout, plan as plan_layout
from epc_pv.roof import plan as plan_roof
from epc_pv.pipeline import run
from epc_pv.feasibility import add_inverters_for_current, economic_summary, technical_summary

__version__ = "0.1.0"                                    # equals config.VERSION and pyproject.toml (the architecture test checks the last)

__all__ = ["add_inverters_for_current", "economic_summary", "technical_summary", "run", "plan_layout", "check_layout", "plan_roof", "Options", "Result", "PvError", "__version__", "size_string_cable", "dc_cable_total_m", "dc_cable_sections", "dc_cable_reference", "dc_cable_ambient_factor", "dc_cable_conductor_temp_c", "string_fuse", "dc_protection_notes", "dc_protection_reference", "bonding_conductor", "earthing_notes", "earthing_reference", "om_plan", "om_reference"]
