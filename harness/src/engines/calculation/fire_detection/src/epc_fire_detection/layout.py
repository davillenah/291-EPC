"""Detector layout of a rectangular room: the smallest regular grid whose every point is within the coverage radius of a detector and whose cell area does not pass the coverage area (research-derived, pending verification).

Geometry only: the coverage radius and area come from the standard and the detector type (arguments; the reference data lists the values found by research). A grid of `nx` by `ny` detectors puts one detector at the centre of each
cell of `dx = L / nx` by `dy = W / ny`; the farthest point of a cell from its detector is the half diagonal sqrt((dx/2)^2 + (dy/2)^2), which must not pass the radius; the cell area dx * dy must not pass the area.
Among the grids that satisfy both, the one with the fewest detectors is taken (the squarer one on a tie). Narrow rooms, corridors, beams, sloped ceilings, obstructions and wall distances are not modelled (the
module says which assumptions it makes). Pure functions.
"""
import math
from typing import Any, Dict, List, Optional

from epc_fire_detection.errors import FireDetectionError
from epc_fire_detection.reference import number, tag

LIMIT = 200          # detectors per side searched: far above any room


def _fits(dx: float, dy: float, radius: float, area: Optional[float]) -> bool:
    """True when a cell of dx by dy meets the radius and, when given, the area."""
    if math.hypot(dx / 2.0, dy / 2.0) > radius + 1e-9:
        return False
    return area is None or dx * dy <= area + 1e-9


def _smallest_grid(length: float, width: float, radius: float, area: Optional[float]):
    """((count, imbalance), nx, ny) of the smallest grid that fits, or None."""
    best = None
    for nx in range(1, LIMIT + 1):
        for ny in range(1, LIMIT + 1):
            dx, dy = length / nx, width / ny
            if not _fits(dx, dy, radius, area):
                continue
            key = (nx * ny, abs(dx - dy))
            if best is None or key < best[0]:
                best = (key, nx, ny)
            break                                            # more rows only add detectors for this nx
    return best


def room_grid(length_m: float, width_m: float, max_radius_m: float, max_area_m2: Optional[float] = None) -> Dict[str, Any]:
    """{count, nx, ny, spacing_x_m, spacing_y_m, max_distance_m, cell_area_m2, positions: [[x, y]]} of the smallest grid that satisfies the radius and, when given, the area."""
    length, width = number(length_m, "length_m", positive=True), number(width_m, "width_m", positive=True)
    radius = number(max_radius_m, "max_radius_m", positive=True)
    area = None if max_area_m2 is None else number(max_area_m2, "max_area_m2", positive=True)
    best = _smallest_grid(length, width, radius, area)
    if best is None:
        raise FireDetectionError("err_no_layout", limit=LIMIT, radius_m=radius, area_m2=area)
    _, nx, ny = best
    dx, dy = length / nx, width / ny
    positions: List[List[float]] = [[round(dx * (i + 0.5), 4), round(dy * (j + 0.5), 4)] for j in range(ny) for i in range(nx)]
    return tag({"count": nx * ny, "nx": nx, "ny": ny, "spacing_x_m": round(dx, 4), "spacing_y_m": round(dy, 4), "max_distance_m": round(math.hypot(dx / 2.0, dy / 2.0), 4), "cell_area_m2": round(dx * dy, 4),
                "positions": positions, "assumptions": ["flat ceiling, rectangular room, no obstructions, beams or partitions; detectors at the centre of each cell"]})


def max_distance_to_detector(positions: List[List[float]], length_m: float, width_m: float, step_m: float = 0.25) -> float:
    """The largest distance from a point of the room, sampled on a grid of `step_m`, to its nearest detector: an independent check of a layout."""
    length, width, step = number(length_m, "length_m", positive=True), number(width_m, "width_m", positive=True), number(step_m, "step_m", positive=True)
    worst, y = 0.0, 0.0
    while y <= width + 1e-9:
        x = 0.0
        while x <= length + 1e-9:
            worst = max(worst, min(math.hypot(x - px, y - py) for px, py in positions))
            x += step
        y += step
    return round(worst, 4)
