# <img src="docs/feather.svg" alt="" width="43" height="43"> PlumaPlot

**Choose a color scale for a heatmap in Python.** PlumaPlot gives you 150 Matplotlib palettes from birds of the Americas. Compare how far apart the colors are, then try them on the same data.

[Open the Texas notebook](examples/PlumaPlot-Texas.ipynb) · [Color wheel](#choose-a-palette-by-color) · [Install PlumaPlot](#install-plumaplot) · [Scripts and agents](#select-a-scale-in-a-script-or-agent) · [Open Pluma](https://yeehawadvisory.com/plumaplot/)

## Which hour should a Texas electricity report highlight?

On the ERCOT grid, which serves much of Texas, **4 p.m.** had the highest average demand from May through November 2024. No other hour led as often. A report that marked 4 p.m. every month would still have missed **5 of 12 monthly peaks**.

<picture>
  <source media="(max-width: 640px)" srcset="examples/PlumaPlot-Texas-mobile.png">
  <img src="examples/PlumaPlot-Texas.png" alt="Average electricity demand on the ERCOT grid in Texas in 2024, in gigawatts. Peaks began at 7 a.m. in January, 7 p.m. in February, 5 p.m. in March and April, 4 p.m. from May through November and 6 p.m. in December. All times are Central.">
</picture>

**For a monthly report, find the peak before rounding.** In January, demand averaged 55.80 GW at 7 a.m. and 55.77 GW at 8 a.m. Both round to 55.8 and share a color. The outline marks 7 a.m., when demand averaged 6.18 GW more than at 4 p.m.

**For the busiest hour of the year, check the individual readings.** August’s highest hourly average was 80.48 GW at 4 p.m. The year’s highest single reading was 85.54 GW at 5 p.m. on August 20.

Why **Hooded Grebe**? For each palette, PlumaPlot measures how close two neighboring colors get across [six modeled views](benchmarks/README.md). Hooded Grebe kept the widest separation. The test can’t tell you which chart people will read more accurately.

Use the same seven bands in Matplotlib with [PlumaPlot installed](#install-plumaplot).

```python
import plumaplot as pp

cmap = pp.cmap("FP150", n=7)
```

[Try a different hour or palette in the Texas notebook](examples/PlumaPlot-Texas.ipynb) · [8,784 hourly readings from the U.S. Energy Information Administration](examples/data/SOURCES.md)

## Choose a palette by color

Read each spoke from dark to light, starting at the center. The rim repeats the swatch with the highest chroma. Look for **FP150** near two o’clock to find Hooded Grebe.

![PlumaPlot color wheel with 150 labeled palettes, each with seven colors. The outer ring follows hue clockwise, starting at the top.](docs/wheel.png)

[Enlarge the wheel](docs/wheel.png) · [Find a bird in English or Spanish](docs/palettes.md) · [Wheel order as CSV](docs/wheel.csv)

In Jupyter, replace `FP150` with the ID at the tip of any spoke to see its seven colors.

```python
import plumaplot as pp

print(*pp.palette("FP150"))
pp.preview("FP150")
```

## Install PlumaPlot

PlumaPlot 1.0 requires Python 3.9 or later.

**Conda** · [Yeehaw Advisory channel](https://anaconda.org/yeehawadvisory/plumaplot)

```sh
conda create -n plumaplot -c conda-forge python=3.13 yeehawadvisory::plumaplot
conda activate plumaplot
```

**pip**

```sh
python -m pip install plumaplot
```

Each notebook includes its data. To run one, download the notebook and open it in Jupyter with a kernel that has PlumaPlot installed. For this release the version and palette count should read `1.0.0 150`.

```python
import plumaplot as pp

print(pp.__version__, len(pp.available()))
```

## Plot January and August

These are the [ERCOT sums](examples/data/ercot.csv) for three hours in each month. January and August each supply 31 observations per hour. Divide by 31 to get the average and by 1,000 to convert megawatts to gigawatts. Keep the seven intervals fixed when you change palettes.

```python
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm
import numpy as np
import plumaplot as pp

hours = ["7 am", "8 am", "4 pm"]
sums = np.array([[1729702, 1728807, 1538243], [1691543, 1791393, 2494952]])
gw = sums / 31 / 1000
edges = [0, 40, 45, 50, 55, 60, 70, 100]
cmap = pp.cmap("FP150", n=7)

fig, ax = plt.subplots(figsize=(7, 2.5), layout="constrained")
ax.imshow(gw, cmap=cmap, norm=BoundaryNorm(edges, cmap.N), aspect="auto")
ax.set_xticks(range(3), hours)
ax.set_yticks([0, 1], ["January", "August"])
ax.set_title("ERCOT demand in 2024 · Mean GW by hour, Central time")
for row, values in enumerate(gw):
    for col, value in enumerate(values):
        weight = "bold" if col == values.argmax() else "normal"
        ax.text(col, row, f"{value:.2f}", ha="center", va="center", weight=weight,
                bbox=dict(facecolor="white", edgecolor="none", pad=2), color="black")
plt.show()
```

The bold label marks the highest mean in each row. The [full notebook](examples/PlumaPlot-Texas.ipynb) compares all 24 hours in each month.

## Select a scale in a script or agent

For a seven-band heatmap, get the ranked candidates and keep the selected ID with the package version. That lets you reproduce the choice if the rankings change.

```python
import plumaplot as pp

choices = pp.recommend(plot="heatmap", colors=7, colorblind_safe=True)
pick = choices[0]
print(pp.__version__, pick["id"], pick["english"])
print(*pp.palette(pick["id"]))
print(pick["caveat"])
```

In 1.0.0 the first result is **FP150, Hooded Grebe**. The filter checks color spacing and order in simulations. It cannot certify accessibility or predict how accurately people will read your chart.

Without Python, match the `id` inside each [color record](plumaplot/colors.json) to the `key` in the [measurement table](plumaplot/seven.csv). Read `scales["7"]` in order. The separate `accent` is for highlights.

## Why do 972 and 596 breeding pairs share a color?

At Coronado, the minimum estimate for California least terns fell from **972 breeding pairs in 2021 to 596 in 2023**. The lightest band on this chart covers 250 to 999 pairs. The numbers show the drop of 376 pairs.

![Minimum estimates for 34 California nesting areas, 2019–2023. Coronado and Camp Pendleton lead in 2023 with 596 and 425 breeding pairs. NA marks missing estimates.](examples/PlumaPlot-Colonies.png)

In 2023, Coronado and Camp Pendleton accounted for **37.6%** of California’s estimated minimum of 2,716 breeding pairs. The [survey notebook](examples/PlumaPlot-Colonies.ipynb) compares Green Hermit with Cividis using the same seven intervals. A reported zero has its own color. Missing estimates appear as **NA**.

## How far apart are the colors?

Among the 150 palettes, **Hooded Grebe (FP150)** had the largest minimum gap between adjacent bands across six modeled views. Its closest pair was 18.07 CAM02-UCS units apart. **Andean Avocet (FP138)** had the most even spacing, with a smaller minimum gap of 15.00.

[Compare the 150 palettes with Viridis, Inferno and Cividis](benchmarks/README.md). The tests measure color differences. They don’t establish how accurately people read a chart.

For a continuous scale, omit `n`. The [wave example](examples/PlumaPlot-First-Plot.ipynb) compares seven bands with a gradient on the same simulated field.

## Find a palette by name

`Andean Motmot`, `Relojero Andino` and `FP076` all identify the same bird. A name like `macaw` matches several species.

```python
import plumaplot as pp

for bird in pp.search("macaw"):
    print(bird["id"], bird["key"], bird["english"])

pp.compare("scarlet_macaw", "andean_motmot").savefig("palettes.png")
```

`pp.catalog()` and `pp.search()` return JSON-compatible records. Search results include `matched_on`. For example, `pp.search("Colombia")` finds mentions of Colombia in the catalog. Some species that occur there may be missing from those results.

If a name is ambiguous, `pp.AmbiguousNameError` exposes the matching `ids` and `candidates`. Use the FP ID to select a particular bird, even if its name or ranking changes.

## Palette reference

| Task | Python |
| --- | --- |
| Get seven hex colors | `pp.palette("FP043")` |
| Make a gradient | `pp.cmap("FP043")` |
| Make a five-band map (also accepts 7 or 33) | `pp.cmap("FP043", n=5)` |
| Reverse the gradient | `pp.cmap("FP043", reverse=True)` |
| Get the separate accent color | `pp.accent("FP043")` |
| Preview a palette in a notebook | `pp.preview("FP066")` |
| List plotting keys | `pp.available()` |
| Look up regional names | `pp.names("FP043")` |
| Inspect the species and its scales | `pp.info("FP043")` |
| Try experimental resampling | `pp.balanced("FP043")` |

`pp.preview()` and `pp.compare()` return Matplotlib figures. In Jupyter, put the call on the last line of a cell to display it. In a script, use `pp.preview("FP066").savefig("scarlet-macaw.png")`.

## The bird behind the palette

[Open the Andean motmot in Pluma](https://yeehawadvisory.com/plumaplot/#FP076) to compare its illustration with three photographs. [Pluma on GitHub](https://github.com/yeehawadvisory/pluma) explains why the red of its eye sits outside the seven-color scale.

## Credits and reuse

Created by **Federico Rubiano** · Published by [Yeehaw Advisory LLC](https://yeehawadvisory.com/)

[Software license](LICENSE) · [Palette and data credits](NOTICE.md) · [Example data](examples/data/SOURCES.md) · [All benchmark results](plumaplot/seven.csv) · [Release notes](CHANGELOG.md) · [Build from source](conda/README.md)
