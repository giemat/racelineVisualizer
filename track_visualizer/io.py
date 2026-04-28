import csv
import json
from pathlib import Path
from typing import List, Dict


def load_track(path: Path) -> List[Dict[str, float]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return [
            {
                "x": float(row["x"]),
                "y": float(row["y"]),
                "inner": float(row["inner_width"]),
                "outer": float(row["outer_width"]),
            }
            for row in reader
        ]


def load_raceline(path: Path) -> List[Dict[str, float]]:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)

    waypoints = data.get("waypoints")
    if waypoints is None:
        raise ValueError(f"Raceline JSON missing 'waypoints': {path}")

    return [{"x": float(point["x"]), "y": float(point["y"])} for point in waypoints]
