"""Shared Python and Conda lookup for stable IDs, primary names and aliases."""
import json
import re
import unicodedata
from importlib.resources import files


def _normalize(value):
    text = unicodedata.normalize("NFKD", value.casefold())
    return re.sub("[^a-z0-9]", "", text)


_DATA = json.loads(files(__package__).joinpath("names.json").read_text(encoding="utf-8"))
_PRIMARY, _OTHER = {}, {}
for _key, _row in _DATA.items():
    for _name in (_key, _row["id"], _row["species"], *_row["names"][:2]):
        if _name and _PRIMARY.setdefault(_normalize(_name), _key) != _key:
            raise ValueError(f"Ambiguous primary name {_name}")
    for _name in _row["names"][2:]:
        _OTHER.setdefault(_normalize(_name), set()).add(_key)


def lookup(bird):
    if not isinstance(bird, str):
        raise TypeError("Use a bird key, name or FP identifier.")
    tag = _normalize(bird)
    if tag in _PRIMARY:
        return _PRIMARY[tag]
    choices = _OTHER.get(tag)
    if not choices:
        raise KeyError(f"Unknown bird {bird!r}. Use available() to list the keys.")
    if len(choices) > 1:
        raise KeyError(f"Ambiguous name {bird!r}. Choose a key from {sorted(choices)}")
    return next(iter(choices))


def names(bird):
    """Return all distinct common names, including regional names and spelling variants."""
    return tuple(_DATA[lookup(bird)]["names"])
