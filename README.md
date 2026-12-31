# <img src="docs/feather.svg" alt="" width="43" height="43"> PlumaPlot

## Choose a palette by color

PlumaPlot gives you 150 Matplotlib palettes inspired by birds of the Americas. Pick a spoke to see the bird, copy its seven colors or get the Python code.

**[Open the interactive wheel](https://yeehawadvisory.github.io/plumaplot/#FP076)** · [Install from GitHub](#try-a-palette) · [Scripts and agents](#scripts-and-agents)

<a href="https://yeehawadvisory.github.io/plumaplot/#FP076">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel-dark.png">
    <img src="https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel.png" alt="Open the interactive wheel of 150 palettes. Barranquero andino (Andean Motmot, FP076) sits in the center. Each spoke has seven colors and its FP ID at the rim.">
  </picture>
</a>

[Browse all 150 birds](docs/palettes.md) · [Full size (light)](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel.png) · [Full size (dark)](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel-dark.png) · [Wheel index (CSV)](docs/wheel.csv)

## Try a palette

To use the names and colors on the wheel, install the current GitHub source with Python 3.9 or later.

```sh
python -m pip install https://github.com/yeehawadvisory/plumaplot/archive/refs/heads/main.zip
```

Try the [Hooded Grebe](https://yeehawadvisory.github.io/plumaplot/#FP150) palette in a notebook.

```python
import plumaplot as pp

cmap = pp.cmap("FP150", n=7)
pp.preview("FP150")
```

Use `ax.imshow(data, cmap=cmap)` to apply the colors to your data. For a smooth gradient, omit `n=7`.

**Find a bird by name.** `Andean Motmot`, `Barranquero andino` and `FP076` select the same palette. You can also use the scientific name, `Momotus aequatorialis`. Capitalization and accents are optional.

```python
colors = pp.palette("Momotus aequatorialis")
for bird in pp.search("motmot"):
    print(bird["id"], bird["english"], bird["name"])
```

Use `pp.names("FP076")` for regional names and `pp.catalog()` for the full list of birds. For a shared name like `Flamenco`, use `pp.search("Flamenco")` and choose one of the returned IDs.

<details>
<summary>Python reference</summary>

| Task | Python |
| --- | --- |
| Get seven hex colors | `pp.palette("FP043")` |
| Make a gradient | `pp.cmap("FP043")` |
| Make a five-color scale (also accepts 7 or 33) | `pp.cmap("FP043", n=5)` |
| Reverse the gradient | `pp.cmap("FP043", reverse=True)` |
| Get the separate accent color | `pp.accent("FP043")` |
| Preview a palette in a notebook | `pp.preview("FP066")` |
| List plotting keys | `pp.available()` |
| Look up regional names | `pp.names("FP043")` |
| Inspect the species and its scales | `pp.info("FP043")` |
| Try experimental resampling | `pp.balanced("FP043")` |

`pp.preview()` and `pp.compare()` return Matplotlib figures. In Jupyter, put the call on the last line of a cell to display it. In a script, use `pp.preview("FP066").savefig("scarlet-macaw.png")`.

[Compare bands and gradients](examples/PlumaPlot-First-Plot.ipynb)

</details>

## Scripts and agents

Get the top-ranked palette for a seven-color heatmap and print its ID, package version and hex colors as JSON.

```python
import json
import plumaplot as pp

pick = pp.recommend(plot="heatmap", colors=7, limit=1)[0]
print(json.dumps({
    "id": pick["id"],
    "version": pp.__version__,
    "colors": pp.palette(pick["id"]),
}))
```

[Color records (JSON)](plumaplot/colors.json) · [Measurements (CSV)](plumaplot/seven.csv) · [How the ranking works](benchmarks/README.md)

## When does electricity demand peak in Texas?

You manage a fleet of electric vans in Texas. Before you set the chargers to start at 4 p.m., you ask an analyst at your electric company how often demand on the grid peaks at that hour.

Each cell shows average demand for one hour of the day in a given month. The [2024 records from the U.S. Energy Information Administration](examples/data/SOURCES.md) cover the grid managed by the Electric Reliability Council of Texas (ERCOT).

<picture>
  <source media="(max-width: 640px)" srcset="examples/PlumaPlot-Texas-mobile.png">
  <img src="examples/PlumaPlot-Texas.png" alt="Monthly averages on the ERCOT grid in 2024. Peak demand shifted from 7 a.m. in January to 4 p.m. from May through November. Times are Central.">
</picture>

**Average demand peaked at 4 p.m. in seven of the twelve months**, from May through November. In January, the peak came at 7 a.m. All times are Central. To set a charging schedule, compare those hours with the depot’s electricity rates and the vans’ departure times.

**Why [Hooded Grebe](https://yeehawadvisory.github.io/plumaplot/#FP150) (`FP150`)?** Gold and cream mark the hours with the highest demand. Of the 150 palettes, Hooded Grebe had the [largest minimum gap between adjacent colors](benchmarks/README.md) across the original colors and five color vision simulations. The outlines mark the monthly peaks, even when two hours share the same color.

[Try the Texas notebook](examples/PlumaPlot-Texas.ipynb)

## Where did California least terns nest?

Which two of the [34 nesting areas in the survey](examples/data/SOURCES.md) had the most breeding pairs in 2023?

![California least tern survey, 2019 to 2023. In 2023, Coronado had 596 breeding pairs and Camp Pendleton had 425. Hatched cells indicate missing estimates.](examples/PlumaPlot-Colonies.png)

**Coronado had 596 pairs and Camp Pendleton had 425.** Together they accounted for 37.6% of the statewide minimum estimate of 2,716 pairs.

**Why [Green Hermit](https://yeehawadvisory.github.io/plumaplot/#FP080) (`FP080`)?** The scale runs from near black to pale blue and white. The lightest band marks sites with at least 250 pairs. Read the counts to compare sites in the same band. At Anaheim Lake, stripes mark a missing estimate in 2022. The darkest shade marks a reported zero in 2023.

[Try the survey notebook](examples/PlumaPlot-Colonies.ipynb)

---

To reproduce charts made with **0.6.0**, use the download below. Four palettes and some Spanish names have [changed since that release](CHANGELOG.md).

## Install PlumaPlot

[PlumaPlot 0.6.0 on GitHub](https://github.com/yeehawadvisory/plumaplot/releases/tag/v0.6.0)

```sh
python -m pip install "https://github.com/yeehawadvisory/plumaplot/releases/download/v0.6.0/plumaplot-0.6.0-py3-none-any.whl#sha256=599de253ccddaa8e67079148ae8a90e96aa711f89a70a68c7ee3217c941d469f"
```

## Credits

Created by **Federico Rubiano** · Published by [Yeehaw Advisory LLC](https://yeehawadvisory.com/)

[Pluma](https://github.com/yeehawadvisory/pluma) · [Code license](LICENSE) · [Palette and illustration credits](NOTICE.md) · [Data](examples/data/SOURCES.md) · [Release notes](CHANGELOG.md)
