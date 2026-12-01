"""lightning: lightning exposure, rolling sphere, touch and step limits and electrodes of an exposed metallic structure (a PV table raised on columns, a canopy, a sign).

Grounding and lightning side of the architecture split (WND-04, ADR-0043 parent and child rule): the structural actions live in `epc_structures`, PV keeps the geometry and the documents.
Pure functions: every datum is an argument. Everything that comes from research is Research-Derived, Pending Verification (`data/lightning_reference.json`, `norm_register/`); the risk probabilities and
losses, the soil data and the clearing time are inputs of the client, never defaulted here.
"""
from epc_lightning.earthing_safety import electrodes_needed, ground_potential_rise, tolerable_voltages
from epc_lightning.errors import LightningError
from epc_lightning.memorandum import lightning_memorandum
from epc_lightning.reference import reference
from epc_lightning.risk import collection_area, dangerous_events, ground_flash_density, risk_components, rod_protection_radius, rolling_sphere

__all__ = ["LightningError", "reference", "ground_flash_density", "collection_area", "dangerous_events", "risk_components", "rolling_sphere", "rod_protection_radius", "tolerable_voltages",
           "ground_potential_rise", "electrodes_needed", "lightning_memorandum"]
__version__ = "0.1.0"
