# Raceline Visualizer

Python project to visualize a racing track with inner/outer bounds and one or more racelines.

## Files

- `tracks/*.csv` — track centerline CSVs with width values.
- `racelines/*.json` — raceline waypoint files.
- `visualize.py` — command-line runner.
- `param.yaml` — default config for track, racelines, output, and title.
- `helper/skidpad_generator.py` — generates FSG skidpad track CSV.
- `helper/yamlToCsv.py` — converts YAML cone map + boundary files to track CSV.
- `track_visualizer/io.py` — data loading helpers.
- `track_visualizer/geometry.py` — boundary computation.
- `track_visualizer/plot.py` — plotting routines.

## Install

```bash
python -m pip install -r requirements.txt
```

## Track CSV format

CSV with header row and columns:

- `x` — center point x coordinate.
- `y` — center point y coordinate.
- `inner_width` — half width from centerline to inner boundary.
- `outer_width` — half width from centerline to outer boundary.

```csv
x,y,inner_width,outer_width
0.0,0.0,0.8,1.0
10.0,0.0,0.8,1.0
```

## Raceline formats

**JSON** — object with a top-level `waypoints` array:

```json
{
  "waypoints": [
    {"x": 8.642267, "y": -1.037302},
    {"x": 9.414271, "y": -0.584792}
  ]
}
```

Extra fields (`s`, `yaw_rad`, `kappa_1pm`, etc.) are ignored.

**CSV** — comment-header format used by optimization tools:

```
# x_m, y_m
8.642, -1.037
9.414, -0.584
```

## Configuration via param.yaml

All CLI defaults come from `param.yaml`:

```yaml
track: tracks/my_track.csv

racelines:
  - path: racelines/line_a.json
    label: "Line A"
  - path: racelines/line_b.json
    label: "Line B"

output: visualizations/result.png  # null for interactive window

title: null  # auto-generated if null
```

## Usage

Run with defaults from `param.yaml`:

```bash
python visualize.py
```

Override track and raceline via CLI:

```bash
python visualize.py --track tracks/spa.csv --raceline racelines/spa.json
```

Multiple racelines:

```bash
python visualize.py --track tracks/spa.csv --raceline racelines/line_a.json --raceline racelines/line_b.json
```

Track only (no raceline):

```bash
python visualize.py --track-only
```

Save to file:

```bash
python visualize.py --output visualizations/result.png
```

Use a different params file:

```bash
python visualize.py --params other_params.yaml
```

## Helper scripts

### skidpad_generator.py

Generates an FSG-regulation skidpad track CSV (`fsg_skidpad_full_run.csv`).

```bash
python helper/skidpad_generator.py
```

Produces centerline with entry/exit straights, two clockwise right-circle laps, two counter-clockwise left-circle laps.

### yamlToCsv.py

Converts cone map + boundary YAML files (e.g. from a perception pipeline) to track CSV.

```bash
python helper/yamlToCsv.py <track_number>
```

Expects `track_dataset/boundaries_<N>.yaml` and `track_dataset/cone_map_<N>.yaml`, writes `track_dataset/centerline_<N>.csv`.

## Notes

- CLI `--track` / `--raceline` / `--output` / `--title` override `param.yaml` values.
- Multiple `--raceline` flags stack; each gets a legend label from its filename stem unless overridden in `param.yaml`.
- Plot uses equal aspect ratio so geometry preserves scale.
