"""Rebuild wheel.png and wheel.csv from this checkout with Python and Matplotlib."""

import csv
import json
from pathlib import Path
import sys

from matplotlib.colors import to_rgb
from matplotlib.figure import Figure
from matplotlib.patches import Wedge
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "benchmarks"))
from vision import oklab


def clockwise(data):
    """Order by the hue of the highest-chroma swatch. Resolve hue ties by FP ID."""
    result = []
    for record in data.values():
        colors = record["scales"]["7"]
        _, a, b = oklab(np.array([to_rgb(c) for c in colors])).T
        swatch = np.hypot(a, b).argmax()
        hue = np.degrees(np.arctan2(b[swatch], a[swatch])) % 360
        result.append((hue, record["id"], record["english"], swatch, colors))
    return sorted(result)


def draw(rows):
    ink, paper = "#14273A", "#FBFAF6"
    fig = Figure(figsize=(12, 12), facecolor=paper)
    ax = fig.add_axes([0, 0, 1, 1], aspect="equal", xlim=(-1, 1), ylim=(-1, 1))
    ax.set_axis_off()
    step = 360 / len(rows)
    for i, (_, key, _, swatch, colors) in enumerate(rows):
        mid = 90 - (i + 0.5) * step
        half = 0.478 * step
        for band, color in enumerate(colors):
            radius = 0.225 + (band + 1) * 0.087
            ax.add_patch(
                Wedge(
                    (0, 0),
                    radius,
                    mid - half,
                    mid + half,
                    width=0.086,
                    facecolor=color,
                    edgecolor="none",
                )
            )
        ax.add_patch(
            Wedge(
                (0, 0),
                0.872,
                mid - half,
                mid + half,
                width=0.025,
                facecolor=colors[swatch],
                edgecolor="none",
            )
        )
        angle = np.deg2rad(mid)
        rotation = mid + 180 if mid < -90 else mid
        ax.text(
            0.930 * np.cos(angle),
            0.930 * np.sin(angle),
            key,
            rotation=rotation,
            ha="center",
            va="center",
            family="DejaVu Sans",
            fontsize=9.4,
            color=ink,
        )
    ax.text(
        0,
        0.022,
        "PlumaPlot",
        ha="center",
        va="center",
        family="DejaVu Serif",
        fontsize=23,
        color=ink,
    )
    ax.text(
        0,
        -0.044,
        f"{len(rows)}  P A L E T T E S",
        ha="center",
        va="center",
        family="DejaVu Sans",
        fontsize=9,
        weight="bold",
        color="#465F6A",
    )
    fig.savefig(
        HERE / "wheel.png",
        dpi=220,
        metadata={
            "Title": "PlumaPlot palettes in clockwise order by hue",
            "Author": "Federico Rubiano",
        },
    )


def main():
    data = json.loads(
        (HERE.parent / "plumaplot/colors.json").read_text(encoding="utf-8")
    )
    rows = clockwise(data)
    draw(rows)
    with (HERE / "wheel.csv").open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            ["position", "id", "english", "hue_degrees", "rim_band", "rim_hex"]
        )
        for ix, (hue, key, name, swatch, colors) in enumerate(rows, 1):
            out.writerow([ix, key, name, f"{hue:.6f}", swatch + 1, colors[swatch]])


if __name__ == "__main__":
    main()
