"""Map user-facing names to stable data records, keeping collisions visible."""
from __future__ import annotations

import difflib
import json
import re
import unicodedata
import warnings
from importlib.resources import files
from typing import TypedDict


class Bird(TypedDict):
    """Searchable public metadata. The FP id is independent of naming revisions."""

    id: str
    key: str
    english: str
    name: str
    species: str
    names: list[str]
    family: str
    native_range: str


class SearchResult(Bird):
    matched_on: list[str]


def _ascii(value: str) -> str:
    return unicodedata.normalize("NFKD", value.casefold()).encode("ascii", "ignore").decode()


def _slug(english: str) -> str:
    return re.sub("[^a-z0-9]+", "_", _ascii(english).replace("'", "")).strip("_")


def _normalize(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("Use a bird key, name or FP identifier.")
    return re.sub("[^a-z0-9]", "", _ascii(value))


def _words(value: str) -> str:
    return _slug(value).replace("_", " ")


def _tag(value: str) -> str:
    text = _normalize(value)
    if re.fullmatch(r"fp[0-9]{1,2}", text):
        return "fp" + text[2:].zfill(3)
    return text


def _load(name: str) -> dict:
    return json.loads(files(__package__).joinpath(name).read_text(encoding="utf-8"))


# The JSON files retain their original internal join keys and approved order.
_DATA = _load("names.json")
_TAXA = _load("ranges.json")
_KEYS = {k: _slug(row["names"][1]) for k, row in _DATA.items()}
_ORDER = sorted(_DATA, key=lambda k: int(_DATA[k]["id"][2:]))
_LEGACY = {_normalize(k): k for k in _DATA}
_INDEX: dict[str, set[str]] = {}
_WORDS: dict[str, set[str]] = {}
for _k, _row in _DATA.items():
    for _value in (_row["id"], _KEYS[_k], _row["species"], *_row["names"]):
        _INDEX.setdefault(_normalize(_value), set()).add(_k)
        _WORDS.setdefault(_words(_value), set()).add(_k)
for _k in _DATA:
    for _value in (_KEYS[_k], _DATA[_k]["id"], _DATA[_k]["species"]):
        if not _value or _INDEX[_normalize(_value)] != {_k}:
            raise ValueError(f"Non-unique catalog identifier {_value!r}")


class AmbiguousNameError(KeyError):
    """Multiple matches. Pick a full key from candidates or search by FP id."""

    def __init__(self, query: str, choices: set[str]) -> None:
        ordered = sorted(choices, key=_KEYS.__getitem__)
        self._query = query
        self._choices = tuple(ordered)
        self.candidates = tuple(_KEYS[k] for k in ordered)
        self.ids = tuple(_DATA[k]["id"] for k in ordered)
        options = ", ".join(f"{key} ({code})" for key, code in zip(self.candidates, self.ids))
        super().__init__(f"Ambiguous name {query!r}. Choose one of {options}")

    def __reduce__(self):
        """Preserve the lookup arguments when returning errors from a worker."""
        return type(self), (self._query, set(self._choices))


def list_palettes() -> tuple[str, ...]:
    """Return the canonical full English snake_case keys in alphabetical order."""
    return tuple(sorted(_KEYS.values()))


def _name_matches(query: str) -> set[str]:
    # Compact spelling applies to exact aliases. Keep word boundaries for
    # partial names so "toco" never matches the middle of "…to común".
    term = " " + _words(query)
    tag = _tag(query)
    matches = set(_INDEX.get(tag, ()))
    for name, records in _WORDS.items():
        if term in " " + name or " " + tag in " " + name:
            matches.update(records)
    return matches


def lookup(bird: str) -> str:
    """Resolve an explicit name. Never silently select among several species."""
    tag = _tag(bird)
    choices = _INDEX.get(tag, set())
    if len(choices) > 1:
        raise AmbiguousNameError(bird, choices)
    if choices:
        return next(iter(choices))
    if tag in _LEGACY:
        k = _LEGACY[tag]
        possible = _name_matches(bird) | {k}
        if len(possible) > 1:
            raise AmbiguousNameError(bird, possible)
        warnings.warn(f"Short key {bird!r} is deprecated. Use {_KEYS[k]!r} or {_DATA[k]['id']}.",
                      FutureWarning, stacklevel=3)
        return k
    near = difflib.get_close_matches(tag, _INDEX, n=1, cutoff=0.76)
    hint = ""
    if near:
        hint = " Possible keys: " + ", ".join(sorted(_KEYS[k] for k in _INDEX[near[0]])) + "."
    raise KeyError(f"Unknown bird {bird!r}.{hint} Try search() or list_palettes().")


def names(bird: str) -> tuple[str, ...]:
    """Return common names, regional names and spelling variants in source order."""
    return tuple(_DATA[lookup(bird)]["names"])


def describe(k: str) -> Bird:
    row = _DATA[k]
    taxon = _TAXA[row["id"]]
    return Bird(id=row["id"], key=_KEYS[k], species=row["species"],
                name=row["names"][0], english=row["names"][1], names=list(row["names"]),
                family=taxon["family"], native_range=taxon["native_range"])


def catalog() -> list[Bird]:
    """Return independent, JSON-ready records in permanent FP order."""
    return [describe(k) for k in _ORDER]


def search(query: str) -> list[SearchResult]:
    """Find names, IDs, families and text from native-range descriptions.

    Search is accent-insensitive. A geographic word matches published text,
    not a complete country checklist. Empty queries return no matches.
    """
    tag = _tag(query)
    if not tag:
        return []
    results = []
    name_matches = _name_matches(query)
    term = " " + _words(query)
    for k in _ORDER:
        row = describe(k)
        hits = []
        if k in name_matches:
            hits.append("id" if tag == _normalize(row["id"]) else "name")
        if (tag in _normalize(row["family"]) or
                (row["family"] == "Trochilidae" and tag in {"hummingbird", "hummingbirds", "colibri", "colibries"})):
            hits.append("family")
        if term + " " in " " + _words(row["native_range"]) + " ":
            hits.append("native_range")
        if hits:
            results.append(SearchResult(**row, matched_on=hits))
    return results
