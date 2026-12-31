# PlumaPlot

## Choose a palette by color

PlumaPlot gives you 150 Matplotlib palettes inspired by birds of the Americas. Pick a spoke to see the bird, copy its seven colors or get the Python code.

**[Open the interactive wheel](https://yeehawadvisory.github.io/plumaplot/#FP076)** · [Install from GitHub](https://github.com/yeehawadvisory/plumaplot#try-a-palette) · [Scripts and agents](https://github.com/yeehawadvisory/plumaplot#scripts-and-agents)

[![Open the interactive wheel of 150 palettes. Barranquero andino (Andean Motmot, FP076) sits in the center. Each spoke has seven colors and its FP ID at the rim.](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel.png)](https://yeehawadvisory.github.io/plumaplot/#FP076)

[Browse all 150 birds](https://github.com/yeehawadvisory/plumaplot/blob/main/docs/palettes.md) · [Full size (light)](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel.png) · [Full size (dark)](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel-dark.png) · [Wheel index (CSV)](https://github.com/yeehawadvisory/plumaplot/blob/main/docs/wheel.csv)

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

[Color records (JSON)](https://github.com/yeehawadvisory/plumaplot/blob/main/plumaplot/colors.json) · [Measurements (CSV)](https://github.com/yeehawadvisory/plumaplot/blob/main/plumaplot/seven.csv) · [How the ranking works](https://github.com/yeehawadvisory/plumaplot/blob/main/benchmarks/README.md)

## When does electricity demand peak in Texas?

You manage a fleet of electric vans in Texas. Before you set the chargers to start at 4 p.m., you ask an analyst at your electric company how often demand on the grid peaks at that hour.

Each cell shows average demand for one hour of the day in a given month. The [2024 records from the U.S. Energy Information Administration](https://github.com/yeehawadvisory/plumaplot/blob/main/examples/data/SOURCES.md) cover the grid managed by the Electric Reliability Council of Texas (ERCOT).

![Monthly averages on the ERCOT grid in 2024. Peak demand shifted from 7 a.m. in January to 4 p.m. from May through November. Times are Central.](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/examples/PlumaPlot-Texas.png)

**Average demand peaked at 4 p.m. in seven of the twelve months**, from May through November. In January, the peak came at 7 a.m. All times are Central. To set a charging schedule, compare those hours with the depot’s electricity rates and the vans’ departure times.

**Why [Hooded Grebe](https://yeehawadvisory.github.io/plumaplot/#FP150) (`FP150`)?** Gold and cream mark the hours with the highest demand. Of the 150 palettes, Hooded Grebe had the [largest minimum gap between adjacent colors](https://github.com/yeehawadvisory/plumaplot/blob/main/benchmarks/README.md) across the original colors and five color vision simulations. The outlines mark the monthly peaks, even when two hours share the same color.

[Try the Texas notebook](https://github.com/yeehawadvisory/plumaplot/blob/main/examples/PlumaPlot-Texas.ipynb)

## Where did California least terns nest?

Which two of the [34 nesting areas in the survey](https://github.com/yeehawadvisory/plumaplot/blob/main/examples/data/SOURCES.md) had the most breeding pairs in 2023?

![California least tern survey, 2019 to 2023. In 2023, Coronado had 596 breeding pairs and Camp Pendleton had 425. Hatched cells indicate missing estimates.](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/examples/PlumaPlot-Colonies.png)

**Coronado had 596 pairs and Camp Pendleton had 425.** Together they accounted for 37.6% of the statewide minimum estimate of 2,716 pairs.

**Why [Green Hermit](https://yeehawadvisory.github.io/plumaplot/#FP080) (`FP080`)?** The scale runs from near black to pale blue and white. The lightest band marks sites with at least 250 pairs. Read the counts to compare sites in the same band. At Anaheim Lake, stripes mark a missing estimate in 2022. The darkest shade marks a reported zero in 2023.

[Try the survey notebook](https://github.com/yeehawadvisory/plumaplot/blob/main/examples/PlumaPlot-Colonies.ipynb)

---

Created by **Federico Rubiano** · Published by [Yeehaw Advisory LLC](https://yeehawadvisory.com/)

[Pluma](https://github.com/yeehawadvisory/pluma) · [Code license](https://github.com/yeehawadvisory/plumaplot/blob/main/LICENSE) · [Palette and illustration credits](https://github.com/yeehawadvisory/plumaplot/blob/main/NOTICE.md) · [Data](https://github.com/yeehawadvisory/plumaplot/blob/main/examples/data/SOURCES.md) · [Release notes](https://github.com/yeehawadvisory/plumaplot/blob/main/CHANGELOG.md)
