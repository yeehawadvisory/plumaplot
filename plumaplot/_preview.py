"""Inspect the same color maps used by Matplotlib plots."""
from __future__ import annotations

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from matplotlib.figure import Figure


def preview(bird: str, n: Optional[int] = 7, *, reverse: bool = False) -> Figure:
    """Return one palette and its separate accent as a Matplotlib figure.

    Use 5, 7 or 33 bands, or n=None for the continuous gradient.
    Display the returned figure in a notebook or call its savefig method.
    """
    return _render((bird,), n, reverse)


def compare(*birds: str, n: Optional[int] = 7, reverse: bool = False) -> Figure:
    """Return two or more palettes in input order on a shared visual scale.

    For example, compare("scarlet_macaw", "FP076", n=None) compares gradients.
    The accent stays separate and unchanged when you reverse the scale.
    """
    if len(birds) < 2:
        raise ValueError("Pass at least two birds to compare() or use preview() for one.")
    return _render(birds, n, reverse)


def _render(birds: tuple[str, ...], n: Optional[int], reverse: bool) -> Figure:
    from . import cmap, info

    records = [info(bird) for bird in birds]
    maps = [cmap(row["id"], n, reverse=reverse) for row in records]

    from matplotlib.colors import to_hex
    from matplotlib.figure import Figure
    from matplotlib.patches import Rectangle

    fig = Figure(figsize=(8, 1.35 * len(records)))
    axes = fig.subplots(len(records), 1, squeeze=False)[:, 0]
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0, top=1, hspace=0)
    for ax, row, cm in zip(axes, records, maps):
        ax.set(xlim=(0, 1), ylim=(0, 1))
        ax.set_axis_off()
        ax.text(0, 0.81, f"{row['id']}  ·  {row['english']}", va="center", fontsize=11)
        ax.text(0.94, 0.81, "Accent", ha="center", va="center", fontsize=9)
        # Render one sample per LUT entry, preserving the discrete band boundaries.
        width = 0.85
        ax.imshow([range(cm.N)], cmap=cm, vmin=0, vmax=cm.N - 1,
                  extent=(0, width, 0.30, 0.66), aspect="auto", interpolation="nearest")
        ax.add_patch(Rectangle((0.88, 0.30), 0.12, 0.36, facecolor=row["accent"]))
        if n in (5, 7):
            ticks = [(width * (i + 0.5) / cm.N, i, "center") for i in range(cm.N)]
        else:
            ticks = [(0, 0, "left"), (width, cm.N - 1, "right")]
            ax.text(width / 2, 0.16, "Continuous" if n is None else f"{n} bands",
                    ha="center", va="center", fontsize=9)
        for x, i, align in ticks:
            ax.text(x, 0.16, to_hex(cm(i)).upper(), ha=align, va="center",
                    family="monospace", fontsize=9)
        ax.text(0.94, 0.16, row["accent"], ha="center", va="center",
                family="monospace", fontsize=9)
    return fig
