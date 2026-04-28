import math
from typing import Sequence, Tuple, List, Dict


def _normalize(dx: float, dy: float) -> Tuple[float, float]:
    length = math.hypot(dx, dy)
    if length < 1e-9:
        return 1.0, 0.0
    return dx / length, dy / length


def compute_track_edges(track_points: Sequence[Dict[str, float]], closed: bool = True) -> Tuple[List[Tuple[float, float]], List[Tuple[float, float]]]:
    positions = [(point["x"], point["y"]) for point in track_points]
    count = len(positions)
    normals: List[Tuple[float, float]] = []

    for index in range(count):
        prev_index = (index - 1) % count if closed or index > 0 else index
        next_index = (index + 1) % count if closed or index < count - 1 else index

        prev_x, prev_y = positions[prev_index]
        next_x, next_y = positions[next_index]
        curr_x, curr_y = positions[index]

        dx = next_x - prev_x
        dy = next_y - prev_y

        if abs(dx) < 1e-9 and abs(dy) < 1e-9:
            dx = 1.0
            dy = 0.0

        normal_x, normal_y = -dy, dx
        normal_x, normal_y = _normalize(normal_x, normal_y)
        normals.append((normal_x, normal_y))

    inner_boundary: List[Tuple[float, float]] = []
    outer_boundary: List[Tuple[float, float]] = []

    for point, (nx, ny) in zip(track_points, normals):
        x = point["x"]
        y = point["y"]
        inner_boundary.append((x - nx * point["inner"], y - ny * point["inner"]))
        outer_boundary.append((x + nx * point["outer"], y + ny * point["outer"]))

    return inner_boundary, outer_boundary
