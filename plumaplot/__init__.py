"""Bird-inspired sequential color scales by Federico Rubiano."""
from __future__ import annotations

from copy import deepcopy
from functools import lru_cache
from typing import TYPE_CHECKING, Optional

from ._names import (
    AmbiguousNameError, Bird, _KEYS, _load, catalog, describe as _describe,
    list_palettes, lookup as _lookup, names, search,
)
from ._recommend import recommend

if TYPE_CHECKING:
    from matplotlib.colors import Colormap, ListedColormap
    from matplotlib.figure import Figure

__version__ = "1.0.0"
__all__ = ("AmbiguousNameError", "available", "list_palettes", "catalog", "search",
           "info", "names", "palette", "accent", "cmap", "balanced", "preview",
           "compare", "recommend")

_COLORS = _load("colors.json")


class PaletteInfo(Bird):
    """Public metadata plus swatches, accent and plumage detail."""

    accent: str
    mark: str
    scales: dict[str, list[str]]


def available() -> tuple[str, ...]:
    """Alias for list_palettes(). Use catalog() for labels and permanent IDs."""
    return list_palettes()


def info(bird: str) -> PaletteInfo:
    """Return one independent, JSON-ready record including the canonical key."""
    k = _lookup(bird)
    item = _COLORS[k]
    return PaletteInfo(**_describe(k), accent=item["accent"], mark=item["mark"],
                       scales=deepcopy(item["scales"]))


def accent(bird: str) -> str:
    """Return the separate plumage highlight, outside the ordered scale."""
    return _COLORS[_lookup(bird)]["accent"]


def _scale(key: str, n: int, reverse: bool) -> tuple[str, ...]:
    if type(n) is not int or n not in (5, 7, 33):
        raise ValueError("Choose 5, 7 or 33 colors.")
    seq = tuple(_COLORS[key]["scales"][str(n)])
    return seq[::-1] if reverse else seq


def palette(bird: str, n: int = 7, *, reverse: bool = False) -> tuple[str, ...]:
    """Return 5, 7 or 33 hexadecimal sRGB colors, dark to light by default."""
    return _scale(_lookup(bird), n, reverse)


def _label(key: str, suffix: str, reverse: bool) -> str:
    return f"plumaplot_{_KEYS[key]}{suffix}" + ("_r" if reverse else "")


def cmap(bird: str, n: Optional[int] = None, *, reverse: bool = False) -> Colormap:
    """Make a Matplotlib gradient or a discrete map with exactly n bands."""
    key = _lookup(bird)
    stops = _scale(key, 33 if n is None else n, reverse)
    from matplotlib.colors import LinearSegmentedColormap, ListedColormap
    label = _label(key, "" if n is None else f"_{n}", reverse)
    if n is None:
        return LinearSegmentedColormap.from_list(label, stops, N=257)
    return ListedColormap(stops, name=label)


@lru_cache(maxsize=1)
def _tables() -> dict:
    return _load("balanced.json")


def balanced(bird: str, *, reverse: bool = False) -> ListedColormap:
    """Experimental 257-sample map with CAM02-UCS spacing along the same path."""
    key = _lookup(bird)
    from matplotlib.colors import ListedColormap
    rgb = _tables()[key]
    return ListedColormap([tuple(row) for row in (reversed(rgb) if reverse else rgb)],
                          name=_label(key, "_balanced", reverse))


def preview(bird: str, n: Optional[int] = 7, *, reverse: bool = False) -> Figure:
    """Return one palette and its separate accent as a Matplotlib figure.

    Use 5, 7 or 33 bands, or n=None for the continuous gradient.
    Display the figure in a notebook or call its savefig method in a script.
    """
    from ._preview import _render

    return _render((bird,), n, reverse)


def compare(*birds: str, n: Optional[int] = 7, reverse: bool = False) -> Figure:
    """Return two or more palettes in input order on a shared visual scale.

    For example, compare("scarlet_macaw", "FP076", n=None) compares gradients.
    The accent stays separate and unchanged when you reverse the scale.
    """
    if len(birds) < 2:
        raise ValueError("Pass at least two birds to compare() or use preview() for one.")
    from ._preview import _render

    return _render(birds, n, reverse)
