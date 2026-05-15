from pathlib import Path
from typing import List, Dict, Optional
import matplotlib.pyplot as plt

from track_visualizer.geometry import compute_track_edges

_RACELINE_COLORS = ["#d62728", "#2ca02c", "#9467bd", "#8c564b", "#e377c2", "#17becf", "#bcbd22"]


def plot_track(
    track_points: List[Dict[str, float]],
    racelines: Optional[List[Dict]] = None,
    title: Optional[str] = None,
    output_path: Optional[Path] = None,
) -> None:
    """racelines: list of {"label": str, "points": [{x, y}, ...]}"""
    inner, outer = compute_track_edges(track_points)

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect("equal", adjustable="box")

    ax.plot([p[0] for p in inner], [p[1] for p in inner], color="#1f77b4", linewidth=0.75, label="inner boundary")
    ax.plot([p[0] for p in outer], [p[1] for p in outer], color="#ff7f0e", linewidth=0.75, label="outer boundary")
    ax.fill(
        [p[0] for p in outer] + [p[0] for p in reversed(inner)],
        [p[1] for p in outer] + [p[1] for p in reversed(inner)],
        color="#c7dbee",
        alpha=0.4,
        label="track surface",
    )

    if racelines:
        for i, raceline in enumerate(racelines):
            color = _RACELINE_COLORS[i % len(_RACELINE_COLORS)]
            label = raceline.get("label", f"raceline {i + 1}")
            points = raceline["points"]
            ax.plot(
                [p["x"] for p in points],
                [p["y"] for p in points],
                color=color,
                linewidth=1,
                label=label,
            )

    if title:
        ax.set_title(title)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend(loc="best")
    ax.grid(True, linestyle="--", alpha=0.4)

    if output_path:
        fig.tight_layout()
        fig.savefig(output_path, dpi=550)
        print(f"Saved visualization to {output_path}")
    else:
        plt.show()
