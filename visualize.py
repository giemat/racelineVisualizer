from pathlib import Path
import argparse

from track_visualizer.io import load_track, load_raceline
from track_visualizer.plot import plot_track


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Visualize track bounds and raceline from CSV and JSON files."
    )
    parser.add_argument(
        "--track",
        type=Path,
        default=Path("circle_track.csv"),
        help="Path to track CSV file.",
    )
    parser.add_argument(
        "--raceline",
        type=Path,
        default=Path("raceline.json"),
        help="Path to raceline JSON file.",
    )
    parser.add_argument(
        "--track-only",
        action="store_true",
        help="Visualize only the track bounds and skip the raceline.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional output image file path.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    track_points = load_track(args.track)
    raceline_points = None if args.track_only else load_raceline(args.raceline)
    title = f"Track: {args.track.name}"
    if not args.track_only:
        title += f"  Raceline: {args.raceline.name}"

    plot_track(
        track_points,
        raceline_points,
        title=title,
        output_path=args.output,
    )


if __name__ == "__main__":
    main()
