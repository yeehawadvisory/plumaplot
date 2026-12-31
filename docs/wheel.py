"""Build the clockwise index shared by the interactive and printable color wheels."""

import csv
import json
from pathlib import Path
import sys

from matplotlib.colors import to_rgb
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


def main():
    data = json.loads(
        (HERE.parent / "plumaplot/colors.json").read_text(encoding="utf-8")
    )
    rows = clockwise(data)
    with (HERE / "wheel.csv").open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            ["position", "id", "english", "hue_degrees", "rim_band", "rim_hex"]
        )
        for ix, (hue, key, name, swatch, colors) in enumerate(rows, 1):
            out.writerow([ix, key, name, f"{hue:.6f}", swatch + 1, colors[swatch]])


if __name__ == "__main__":
    main()
