from pathlib import Path
from typing import List, Dict, Optional
import matplotlib.pyplot as plt

from track_visualizer.geometry import compute_track_edges


def plot_track(
    track_points: List[Dict[str, float]],
    raceline_points: Optional[List[Dict[str, float]]] = None,
    title: Optional[str] = None,
    output_path: Optional[Path] = None,
) -> None:
    inner, outer = compute_track_edges(track_points)

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect("equal", adjustable="box")

    ax.plot([p[0] for p in inner], [p[1] for p in inner], color="#1f77b4", linewidth=2, label="inner boundary")
    ax.plot([p[0] for p in outer], [p[1] for p in outer], color="#ff7f0e", linewidth=2, label="outer boundary")
    ax.fill(
        [p[0] for p in outer] + [p[0] for p in reversed(inner)],
        [p[1] for p in outer] + [p[1] for p in reversed(inner)],
        color="#c7dbee",
        alpha=0.4,
        label="track surface",
    )

    if raceline_points:
        ax.plot(
            [point["x"] for point in raceline_points],
            [point["y"] for point in raceline_points],
            color="#d62728",
            linewidth=2.5,
            label="raceline",
        )

    if title:
        ax.set_title(title)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend(loc="best")
    ax.grid(True, linestyle="--", alpha=0.4)

    if output_path:
        fig.tight_layout()
        fig.savefig(output_path, dpi=150)
        print(f"Saved visualization to {output_path}")
    else:
        plt.show()
