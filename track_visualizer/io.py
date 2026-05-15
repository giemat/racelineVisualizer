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


def load_raceline_csv(path: Path) -> List[Dict[str, float]]:
    points = []
    header = None
    delim = None
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped:
                continue
            if stripped.startswith("#"):
                header_str = stripped.lstrip("#").strip()
                delim = "," if "," in header_str else None
                header = [col.strip() for col in header_str.split(",")] if delim else header_str.split()
                continue
            parts = [p.strip() for p in stripped.split(",")] if delim else stripped.split()
            if header:
                row = dict(zip(header, parts))
                points.append({"x": float(row["x_m"]), "y": float(row["y_m"])})
            else:
                points.append({"x": float(parts[0]), "y": float(parts[1])})
    return points


def load_raceline(path: Path) -> List[Dict[str, float]]:
    if path.suffix == ".csv":
        return load_raceline_csv(path)

    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)

    waypoints = data.get("waypoints")
    if waypoints is None:
        raise ValueError(f"Raceline JSON missing 'waypoints': {path}")

    return [{"x": float(point["x"]), "y": float(point["y"])} for point in waypoints]
