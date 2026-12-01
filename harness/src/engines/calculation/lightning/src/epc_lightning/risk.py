"""Lightning exposure of a structure and its protection geometry (research-derived, pending verification).

Closed forms: ground flash density N_g = 0.04 Td^1.25 (or the client's own value), collection area of an isolated structure A_d = L W + 2 (3 H)(L + W) + pi (3 H)^2, dangerous events N_D = N_g A_d C_d 1e-6 per year,
risk component R = N P L and the comparison with the tolerable risk; the rolling-sphere radius of each protection level and the protected radius of a vertical rod at a given height,
r(h) = sqrt(H (2 R - H)) - sqrt(h (2 R - h)). The probabilities and losses of IEC 62305-2 were not obtained: they are INPUTS. Pure functions.
"""
import math
from typing import Any, Dict, Iterable

from epc_lightning.errors import LightningError
from epc_lightning.reference import choice, number, reference, tag


def ground_flash_density(thunderstorm_days: float) -> Dict[str, Any]:
    """N_g in flashes per km2 per year from the thunderstorm days per year (the client may instead give N_g from a local map)."""
    td, ng = number(thunderstorm_days, "thunderstorm_days", positive=True), reference()["ground_flash_density"]
    return tag({"thunderstorm_days": td, "ng_per_km2_year": round(ng["coefficient"] * td ** ng["exponent"], 4)})


def collection_area(length_m: float, width_m: float, height_m: float) -> Dict[str, Any]:
    """A_d (m2) of an isolated structure: the plan area plus the strip and the corner quarter circles at 3 H."""
    length, width, h = number(length_m, "length_m", positive=True), number(width_m, "width_m", positive=True), number(height_m, "height_m", positive=True)
    ad = length * width + 2.0 * (3.0 * h) * (length + width) + math.pi * (3.0 * h) ** 2
    return tag({"collection_area_m2": round(ad, 2), "length_m": length, "width_m": width, "height_m": h})


def dangerous_events(ng_per_km2_year: float, collection_area_m2: float, location: str) -> Dict[str, Any]:
    """N_D = N_g A_d C_d 1e-6 flashes per year with the location factor of `location` (surrounded_by_higher, surrounded_by_same_height, isolated, isolated_on_hilltop)."""
    ng, ad = number(ng_per_km2_year, "ng_per_km2_year", positive=True), number(collection_area_m2, "collection_area_m2", positive=True)
    table = reference()["location_factor_cd"]["values"]
    cd = table[choice(location, "location", table)]
    return tag({"nd_per_year": ng * ad * cd * 1e-6, "cd": cd, "location": location})


def risk_components(nd_per_year: float, components: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """The total risk R = sum of N P L over the components given as {name, probability, loss} (the probabilities and losses come from the client; the research found no table), and the comparison with the tolerable risk."""
    nd = number(nd_per_year, "nd_per_year", positive=True)
    rows, total = [], 0.0
    for c in components:
        p, loss = number(c.get("probability"), "probability", non_negative=True), number(c.get("loss"), "loss", non_negative=True)
        if p > 1.0 or loss > 1.0:
            raise LightningError("err_number", field="probability or loss", rule="from 0 to 1", value=max(p, loss))
        rows.append({"name": c.get("name"), "risk": nd * p * loss, "probability": p, "loss": loss})
        total += nd * p * loss
    tolerable = reference()["tolerable_risk"]["loss_of_human_life"]
    return tag({"components": rows, "nd_per_year": nd, "total_risk": total, "tolerable_risk": tolerable, "protection_needed": total > tolerable, "tolerable_basis": "the author's memory; verify"})


def rolling_sphere(level: str) -> Dict[str, Any]:
    """The rolling-sphere radius, the minimum peak current and the interception efficiency of a protection level (I, II, III, IV)."""
    table = reference()["levels"]
    return tag(dict(table[choice(level, "level", table)], level=level))


def rod_protection_radius(rod_height_m: float, point_height_m: float, sphere_radius_m: float) -> Dict[str, Any]:
    """The horizontal radius, at `point_height_m`, protected by a vertical rod of `rod_height_m` on the ground for a rolling sphere of `sphere_radius_m`: r = sqrt(H (2R - H)) - sqrt(h (2R - h)); 0 when the point is above what the rod protects."""
    big_h, h, r = number(rod_height_m, "rod_height_m", positive=True), number(point_height_m, "point_height_m", non_negative=True), number(sphere_radius_m, "sphere_radius_m", positive=True)
    if big_h > r:
        raise LightningError("err_number", field="rod_height_m", rule=f"not above the sphere radius {r:g}", value=big_h)
    if h > big_h:
        return tag({"protected_radius_m": 0.0, "rod_height_m": big_h, "point_height_m": h, "sphere_radius_m": r})
    return tag({"protected_radius_m": round(max(math.sqrt(big_h * (2 * r - big_h)) - math.sqrt(h * (2 * r - h)), 0.0), 4), "rod_height_m": big_h, "point_height_m": h, "sphere_radius_m": r})
