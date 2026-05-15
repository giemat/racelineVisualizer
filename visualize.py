from pathlib import Path
from typing import Dict, List, Optional
import argparse
import yaml

from track_visualizer.io import load_track, load_raceline
from track_visualizer.plot import plot_track


def _load_params(params_path: Path) -> Dict:
    if params_path.exists():
        with params_path.open(encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    return {}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Visualize track bounds and racelines from CSV and JSON files."
    )
    parser.add_argument("--params", type=Path, default=Path("param.yaml"), help="Path to params YAML file.")
    parser.add_argument("--track", type=Path, default=None, help="Path to track CSV file.")
    parser.add_argument(
        "--raceline",
        type=Path,
        action="append",
        dest="racelines",
        default=None,
        metavar="PATH",
        help="Path to raceline file (.json or .csv). Repeatable for multiple racelines.",
    )
    parser.add_argument("--track-only", action="store_true", help="Visualize only track bounds.")
    parser.add_argument("--output", type=Path, default=None, help="Output image file path.")
    parser.add_argument("--title", type=str, default=None, help="Plot title.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    params = _load_params(args.params)

    track_path = args.track or Path(params.get("track", "circle_track.csv"))
    output_path = args.output or (Path(params["output"]) if params.get("output") else None)
    title = args.title or params.get("title") or None

    track_points = load_track(track_path)

    racelines: Optional[List[Dict]] = None
    if not args.track_only:
        raceline_specs = []
        if args.racelines:
            raceline_specs = [{"path": str(p)} for p in args.racelines]
        elif params.get("racelines"):
            raceline_specs = params["racelines"]

        if raceline_specs:
            racelines = []
            for spec in raceline_specs:
                path = Path(spec["path"])
                label = spec.get("label", path.stem)
                racelines.append({"label": label, "points": load_raceline(path)})

    if title is None:
        title = f"Track: {track_path.name}"
        if racelines:
            title += "  |  " + ", ".join(r["label"] for r in racelines)

    plot_track(track_points, racelines=racelines, title=title, output_path=output_path)


if __name__ == "__main__":
    main()
