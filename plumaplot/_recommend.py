"""Rank measured seven-band heatmap palettes using the packaged benchmark."""
import csv
from importlib.resources import files
from typing import TypedDict


class Recommendation(TypedDict):
    """A plot-ready palette identifier and its seven-band simulation results."""

    key: str
    id: str
    english: str
    colors: int
    min_gap: float
    gap_view: str
    min_ok_gap: float
    max_cv_pct: float
    min_L_step: float
    max_drops: int
    lead_and_order: bool
    caveat: str


def recommend(plot: str = "heatmap", colors: int = 7, colorblind_safe: bool = False,
              *, limit: int = 5) -> list[Recommendation]:
    """Rank seven-band heatmaps with no lightness drops across six modeled views.

    The largest minimum CAM02-UCS gap ranks first. Ties prefer lower worst
    step variation and then FP ID. With colorblind_safe=True, require the
    benchmark's stricter lead_and_order test across models and rounding:
    no lightness drops and larger minimum gaps than Viridis, Inferno and
    Cividis in both CAM02-UCS and OKLab. Simulation cannot certify accessibility.

    Apply results with cmap(result["key"], n=result["colors"]). The ranking
    does not extend to continuous gradients or other band counts.
    """
    from . import info

    if plot != "heatmap" or type(colors) is not int or colors != 7:
        raise ValueError("The benchmark covers only plot='heatmap' with colors=7.")
    if type(colorblind_safe) is not bool:
        raise TypeError("colorblind_safe must be True or False.")
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer.")

    ranked: list[Recommendation] = []
    with files(__package__).joinpath("seven.csv").open("r", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            code = row["key"]
            if not code.startswith("FP") or row["lead_and_order"] not in ("True", "False"):
                continue
            strict = row["lead_and_order"] == "True"
            if row["max_drops"] != "0" or (colorblind_safe and not strict):
                continue
            try:
                bird = info(code)
            except KeyError:
                continue
            if bird["id"] != code or bird["english"] != row["name"]:
                continue
            ranked.append(Recommendation(
                key=bird["key"], id=code, english=bird["english"], colors=colors,
                min_gap=float(row["min_gap"]), gap_view=row["gap_view"],
                min_ok_gap=float(row["min_ok_gap"]), max_cv_pct=float(row["max_cv_pct"]),
                min_L_step=float(row["min_L_step"]), max_drops=int(row["max_drops"]),
                lead_and_order=strict,
                caveat="Seven-band simulations only. No accessibility guarantee or reader testing.",
            ))
    ranked.sort(key=lambda r: (-r["min_gap"], r["max_cv_pct"], r["id"]))
    return ranked[:limit]
