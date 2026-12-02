# lightning

Lightning exposure, rolling sphere, touch and step limits and electrodes of an exposed metallic structure (grounding and lightning side of the WND-04 split; the structural actions are in `epc_structures`). Pure functions: every datum is an argument.

**Research-Derived, Pending Verification.** The formulas and constants come from two research passes (`docs/governance/RESEARCH_PV_WIND_STRUCTURE.md`); no primary standard was read. The risk probabilities and losses, the soil data, the surface-layer factor and the clearing time are inputs of the client; what the research could not obtain is listed in `data/lightning_reference.json` under `not_obtained`. A person verifies every entry.

| Function | What it does |
|---|---|
| `ground_flash_density`, `collection_area`, `dangerous_events`, `risk_components` | exposure and risk against the tolerable risk |
| `rolling_sphere`, `rod_protection_radius` | protection level data and the radius a vertical rod protects |
| `tolerable_voltages`, `ground_potential_rise`, `electrodes_needed` | touch and step limits, GPR screening, electrodes in parallel |
| `lightning_memorandum` | the whole chain as a document (`examples/lightning_structure.json`) |

Not covered: whether a PV array needs air terminals and how it joins the protection, surge protection, the bonding between columns, the earth electrode lengths of IEC 62305-3, the touch and step voltages of a real layout (WND-11, WND-12).
