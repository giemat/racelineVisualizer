# Raceline Visualizer

Python project to visualize a racing track with inner/outer bounds and an optional raceline.

## Files

- `circle_track.csv` — track centerline points with width values.
- `raceline.json` — ordered raceline waypoint data.
- `visualize.py` — command-line runner.
- `track_visualizer/io.py` — data loading helpers.
- `track_visualizer/geometry.py` — boundary computation.
- `track_visualizer/plot.py` — plotting routines.

## Install

```bash
python -m pip install -r requirements.txt
```

## Track CSV format

The track file must be a CSV with header row and these columns:

- `x` — center point x coordinate.
- `y` — center point y coordinate.
- `inner_width` — half width from centerline to inner boundary.
- `outer_width` — half width from centerline to outer boundary.

Example:

```csv
x,y,inner_width,outer_width
0.0,0.0,0.8,1.0
10.0,0.0,0.8,1.0
```

The code computes normal vectors along the centerline and offsets each center point by the inner/outer widths to draw the track boundaries.

## Raceline JSON format

The raceline file must be a JSON object with a top-level `waypoints` array. Each waypoint object must contain:

- `x` — raceline point x coordinate.
- `y` — raceline point y coordinate.

The loader ignores additional properties, so the raceline file can also include metadata such as `s`, `yaw_rad`, or `kappa_1pm`.

Example:

```json
{
  "metadata": {
    "track_name": "circle_track.csv"
  },
  "waypoints": [
    {"s": 0.0, "x": 8.642267, "y": -1.037302, "yaw_rad": 0.530174},
    {"s": 0.894849, "x": 9.414271, "y": -0.584792, "yaw_rad": 0.531346}
  ]
}
```

## Usage

Visualize track and raceline:

```bash
python visualize.py --track circle_track.csv --raceline raceline.json
```

Visualize track only:

```bash
python visualize.py --track circle_track.csv --track-only
```

Save plot to file:

```bash
python visualize.py --track circle_track.csv --raceline raceline.json --output raceline_plot.png
```

## Notes

- If `--track-only` is used, the raceline file is not loaded.
- The plot uses equal aspect ratio so track geometry preserves scale.
