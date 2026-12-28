"""Sequential color scales for 150 birds of the Americas, by Federico Rubiano."""
import json
from copy import deepcopy
from functools import lru_cache
from importlib.resources import files

from ._names import lookup as _lookup, names

__version__ = "0.6.0rc2"
__all__ = ("available", "info", "names", "palette", "accent", "cmap", "balanced")


def _load(name):
    return json.loads(files(__package__).joinpath(name).read_text(encoding="utf-8"))


_COLORS = _load("colors.json")


def available():
    """Return the 150 plotting keys in alphabetical order."""
    return tuple(sorted(_COLORS))


def info(bird):
    """Return an independent copy of the bird's labels, ID, scales and accent."""
    return deepcopy(_COLORS[_lookup(bird)])


def accent(bird):
    """Return the separate plumage highlight, outside the ordered scale."""
    return _COLORS[_lookup(bird)]["accent"]


def palette(bird, n=7, *, reverse=False):
    """Return a tuple of 5, 7 or 33 hexadecimal sRGB colors, dark to light."""
    if type(n) is not int or n not in (5, 7, 33):
        raise ValueError("Choose 5, 7 or 33 colors.")
    seq = tuple(_COLORS[_lookup(bird)]["scales"][str(n)])
    return seq[::-1] if reverse else seq


def _label(key, suffix, reverse):
    return f"plumaplot_{key}{suffix}" + ("_r" if reverse else "")


def cmap(bird, n=None, *, reverse=False):
    """Make a Matplotlib gradient or a discrete map with exactly n bands."""
    key = _lookup(bird)
    stops = palette(key, 33 if n is None else n, reverse=reverse)
    from matplotlib.colors import LinearSegmentedColormap, ListedColormap
    label = _label(key, "" if n is None else f"_{n}", reverse)
    if n is None:
        return LinearSegmentedColormap.from_list(label, stops, N=257)
    return ListedColormap(stops, name=label)


@lru_cache(maxsize=1)
def _tables():
    return _load("balanced.json")


def balanced(bird, *, reverse=False):
    """Experimental 257-sample map with CAM02-UCS spacing along the same path."""
    key = _lookup(bird)
    from matplotlib.colors import ListedColormap
    rgb = _tables()[key]
    return ListedColormap([tuple(row) for row in (reversed(rgb) if reverse else rgb)],
                          name=_label(key, "_balanced", reverse))
