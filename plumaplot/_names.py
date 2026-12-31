"""Resolve exact palette names and search the bird catalog."""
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
_INDEX: dict[str, str] = {}
_WORDS: dict[str, set[str]] = {}
_SEARCH: dict[str, set[str]] = {}
for _k, _row in _DATA.items():
    for _value in (_row["id"], _KEYS[_k], _row["species"], *_row["names"]):
        _key = _tag(_value)
        if not _key or _INDEX.setdefault(_key, _k) != _k:
            raise ValueError(f"Non-unique palette name or identifier {_value!r}")
        _WORDS.setdefault(_words(_value), set()).add(_k)
    for _term in _row.get("search_terms", ()):
        _SEARCH.setdefault(_tag(_term), set()).add(_k)
        _WORDS.setdefault(_words(_term), set()).add(_k)
if _INDEX.keys() & _SEARCH.keys():
    raise ValueError("A search term conflicts with a palette name")


class AmbiguousNameError(KeyError):
    """A search term or short key matches more than one bird."""

    def __init__(self, query: str, choices: set[str]) -> None:
        ordered = sorted(choices, key=_KEYS.__getitem__)
        self._query = query
        self._choices = tuple(ordered)
        self.candidates = tuple(_KEYS[k] for k in ordered)
        self.ids = tuple(_DATA[k]["id"] for k in ordered)
        options = ", ".join(f"{key} ({code})" for key, code in zip(self.candidates, self.ids))
        super().__init__(f"Ambiguous name {query!r}. Choose a full name or FP ID from {options}.")

    def __reduce__(self):
        """Preserve the lookup arguments when returning errors from a worker."""
        return type(self), (self._query, set(self._choices))


def list_palettes() -> tuple[str, ...]:
    """Return the canonical full English snake_case keys in alphabetical order."""
    return tuple(sorted(_KEYS.values()))


def _name_matches(query: str) -> set[str]:
    # Match word starts so "toco" never matches the middle of "…to común".
    term = " " + _words(query)
    tag = _tag(query)
    matches = set(_SEARCH.get(tag, ()))
    for name, records in _WORDS.items():
        if term in " " + name or " " + tag in " " + name:
            matches.update(records)
    return matches


def lookup(bird: str) -> str:
    """Resolve an explicit name. Never silently select among several species."""
    tag = _tag(bird)
    if tag in _INDEX:
        return _INDEX[tag]
    if tag in _SEARCH:
        raise AmbiguousNameError(bird, _name_matches(bird))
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
        hint = f" Possible key: {_KEYS[_INDEX[near[0]]]}."
    raise KeyError(f"Unknown bird {bird!r}.{hint} Try search() or list_palettes().")


def names(bird: str) -> tuple[str, ...]:
    """Return the Spanish and English names followed by accepted aliases."""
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

    An exact name, key or ID returns one bird. Broader queries match words
    in names, families and range descriptions. Accents and case are optional.
    """
    tag = _tag(query)
    if not tag:
        return []
    if tag in _INDEX:
        row = describe(_INDEX[tag])
        field = "id" if tag == _tag(row["id"]) else "name"
        return [SearchResult(**row, matched_on=[field])]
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
