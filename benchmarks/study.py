"""Reproduce the PlumaPlot seven-band comparison and continuous spacing checks."""

import argparse
import csv
from pathlib import Path
import sys

import matplotlib as mpl
import numpy as np

from vision import cam, encode, lightness, oklab, simulate

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import plumaplot as pp

BIRDS = sorted(pp.info(key)["id"] for key in pp.available())
REFS = ["viridis", "inferno", "cividis"]
PRIMARY = ("original", "protan50", "protan100", "deutan50", "deutan100", "tritan")
FULL = ("original", "protan100", "deutan100", "tritan")
ALTERNATE = ("original", "protan", "deutan", "tritan")
REFERENCE = slice(len(BIRDS), len(BIRDS) + len(REFS))


def neutral():
    """Seven evenly spaced L* levels, from full black to full white."""
    levels = np.linspace(0, 100, 7)
    y = np.where(levels > 8, ((levels + 16) / 116) ** 3, levels / (29 / 3) ** 3)
    return encode(np.repeat(y[:, None], 3, axis=1))


def steps(rgb, space):
    return np.linalg.norm(np.diff(space(rgb), axis=-2), axis=-1)


def cv(distances):
    return 100 * distances.std(axis=-1) / distances.mean(axis=-1)


def round8(rgb):
    return np.rint(rgb * 255) / 255


def measure(rgb, views, quantize=None):
    """Return per-map extrema over views and neighboring pairs, independently."""
    seen = np.stack([simulate(rgb, v) for v in views])
    if quantize:
        seen = quantize(seen)
    gaps = steps(seen, cam)
    light = lightness(seen)
    dl = np.diff(light, axis=-1)
    return {
        "original_gap": gaps[0].min(axis=-1),
        "min_gap": gaps.min(axis=(0, 2)),
        "gap_view": np.array(views)[gaps.min(axis=2).argmin(axis=0)],
        "max_cv_pct": cv(gaps).max(axis=0),
        "min_ok_gap": steps(seen, oklab).min(axis=(0, 2)),
        "min_L_span": (light[..., -1] - light[..., 0]).min(axis=0),
        "min_L_step": dl.min(axis=(0, 2)),
        "max_drops": (dl < -1e-9).sum(axis=2).max(axis=0),
    }


def seven():
    """Compare the original seven-band palettes to equal-position references."""
    maps = [pp.cmap(k, n=7) for k in BIRDS] + [mpl.colormaps[k] for k in REFS]
    rgb = np.stack([m(np.linspace(0, 1, 7))[:, :3] for m in maps] + [neutral()])
    primary = measure(rgb, PRIMARY)
    checks = [
        primary,
        measure(rgb, PRIMARY, round8),
        measure(rgb, PRIMARY, lambda x: np.floor(x * 255) / 255),
    ]
    for views in (FULL, ALTERNATE):
        checks.extend([measure(rgb, views), measure(round8(rgb), views, round8)])

    # Compare each map's own worst case to the best of the references' worst cases.
    survives = np.ones(len(rgb), dtype=bool)
    for result in checks:
        for field in ("min_gap", "min_ok_gap"):
            values = result[field]
            survives &= values > values[REFERENCE].max()
        survives &= result["max_drops"] == 0
    lead = primary["min_gap"] > primary["min_gap"][REFERENCE].max()
    print(f"Seven bands · {lead[:len(BIRDS)].sum()} birds lead on primary gap")
    print("Lead with lightness order across checks ·", *np.array(BIRDS)[survives[:len(BIRDS)]])

    names = [pp.info(k)["english"] for k in BIRDS] + [k.title() for k in REFS]
    rows = []
    for i, key in enumerate(BIRDS + REFS + ["neutral"]):
        row = {"key": key, "name": names[i] if i < len(names) else "Equal L* gray"}
        for field, values in primary.items():
            value = values[i]
            row[field] = f"{value:.5f}" if isinstance(value, np.floating) else str(value)
        row["lead_and_order"] = str(bool(survives[i])) if i < len(BIRDS) else ""
        rows.append(row)
    return rows


def continuous(label, maps):
    """Native steps, then fixed positions along each native sRGB path."""
    table = np.stack([m(np.arange(m.N))[:, :3] for m in maps])
    light = lightness(round8(table))
    drops = np.any(np.diff(light, axis=1) < -1e-9, axis=1).sum()
    xs = np.linspace(0, 1, table.shape[1])
    target = np.linspace(0, 1, 33)
    matched = np.array([[np.interp(target, xs, col) for col in rgb.T] for rgb in table])
    matched = matched.transpose(0, 2, 1)
    fields = [
        cv(steps(table, cam)),
        cv(steps(table, oklab)),
        measure(table, PRIMARY)["max_cv_pct"],
        measure(matched, PRIMARY)["max_cv_pct"],
    ]
    print(f"{label:<15}", *(f"{np.median(v):9.3f}" for v in fields), f"{drops:8d}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Replace plumaplot/seven.csv with this run")
    args = parser.parse_args()
    print(f"PlumaPlot {pp.__version__} · NumPy {np.__version__} · Matplotlib {mpl.__version__}")
    np.testing.assert_allclose(lightness(neutral()), np.linspace(0, 100, 7), atol=1e-9)
    np.testing.assert_allclose(cam(np.eye(3))[0], [60.04824046, 38.68937993, 24.31941579])
    rows = seven()
    print("\nContinuous CV (%) · medians for bird groups · drop counts after 8-bit rounding")
    print("Group             CAM orig   OK orig CAM worst  33 worst    Drops")
    continuous("Standard", [pp.cmap(k) for k in BIRDS])
    continuous("Balanced", [pp.balanced(k) for k in BIRDS])
    for key in REFS:
        continuous(key.title(), [mpl.colormaps[key]])

    path = HERE.parent / "plumaplot" / "seven.csv"
    if args.write:
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    else:
        with path.open(newline="", encoding="utf-8") as f:
            expected = list(csv.DictReader(f))
        if len(expected) != len(rows):
            raise SystemExit("Unexpected row count in seven.csv")
        for new, old in zip(rows, expected):
            if new != old:
                raise SystemExit(f"Results differ for {new['key']}. Check versions and inputs.")
        print(f"Verified {len(rows)} rows in seven.csv")


if __name__ == "__main__":
    main()
