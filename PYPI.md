# PlumaPlot

**Choose a color scale for a heatmap in Python.** PlumaPlot gives you 150 Matplotlib palettes from birds of the Americas. Compare how far apart the colors are, then try them on the same data.

## Which hour should a Texas electricity report highlight?

On the ERCOT grid, which serves much of Texas, **4 p.m.** had the highest average demand from May through November 2024. No other hour led as often. A report that marked 4 p.m. every month would still have missed **5 of 12 monthly peaks**.

![Average electricity demand on the ERCOT grid in Texas in 2024, in gigawatts. Peaks began at 7 a.m. in January, 7 p.m. in February, 5 p.m. in March and April, 4 p.m. from May through November and 6 p.m. in December. All times are Central.](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/v1.0.0/examples/PlumaPlot-Texas.png)

**For a monthly report, find the peak before rounding.** In January, demand averaged 55.80 GW at 7 a.m. and 55.77 GW at 8 a.m. Both round to 55.8 and share a color. The outline marks 7 a.m., when demand averaged 6.18 GW more than at 4 p.m.

**For the busiest hour of the year, check the individual readings.** August’s highest hourly average was 80.48 GW at 4 p.m. The year’s highest single reading was 85.54 GW at 5 p.m. on August 20.

The chart uses **Hooded Grebe (FP150)**. [Open the Texas notebook](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/examples/PlumaPlot-Texas.ipynb) to try Cividis on the same 8,784 hours of data. [Data sources and calculations](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/examples/data/SOURCES.md)

## Choose a palette by color

Read each spoke from dark to light, starting at the center. The rim repeats the swatch with the highest chroma. Look for **FP150** near two o’clock to find Hooded Grebe.

![PlumaPlot color wheel with 150 labeled palettes, each with seven colors. The outer ring follows hue clockwise, starting at the top.](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/v1.0.0/docs/wheel.png)

[Enlarge the wheel](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/docs/wheel.png) · [Find a bird in English or Spanish](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/docs/palettes.md) · [Wheel order as CSV](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/docs/wheel.csv)

In Jupyter, replace `FP150` with the ID at the tip of any spoke to see its seven colors.

```python
import plumaplot as pp

print(*pp.palette("FP150"))
pp.preview("FP150")
```

## Plot January and August

These are the [ERCOT sums](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/examples/data/ercot.csv) for three hours in each month. January and August each supply 31 observations per hour. Divide by 31 to get the average and by 1,000 to convert megawatts to gigawatts. Keep the seven intervals fixed when you change palettes.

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

The bold label marks the highest mean in each row. The [full notebook](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/examples/PlumaPlot-Texas.ipynb) compares all 24 hours in each month.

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

Without Python, match the `id` inside each [color record](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/plumaplot/colors.json) to the `key` in the [measurement table](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/plumaplot/seven.csv). Read `scales["7"]` in order. The separate `accent` is for highlights.

## California least terns

At Coronado, the minimum estimate fell from 972 breeding pairs in 2021 to 596 in 2023. Both years fall in the same color band. The labels show the difference.

![Green Hermit colors show five years of estimates for 34 California nesting areas. Coronado and Camp Pendleton lead in 2023.](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/v1.0.0/examples/PlumaPlot-Colonies.png)

[Open the survey notebook](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/examples/PlumaPlot-Colonies.ipynb) to compare Green Hermit with Cividis using the same intervals.

Omit `n` for a continuous gradient. The [wave example](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/examples/PlumaPlot-First-Plot.ipynb) shows both scales side by side.

Use `pp.search("macaw")` to find matching birds. To see the Scarlet Macaw palette in Jupyter, put `pp.preview("FP066")` on the last line of a cell. In a script, use `pp.preview("FP066").savefig("scarlet-macaw.png")`.

Created by **Federico Rubiano** · Published by **Yeehaw Advisory LLC**

[Browse the collection](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/docs/palettes.md) · [Benchmarks and limitations](https://github.com/yeehawadvisory/plumaplot/tree/v1.0.0/benchmarks) · [Credits and licenses](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/NOTICE.md) · [Release notes](https://github.com/yeehawadvisory/plumaplot/blob/v1.0.0/CHANGELOG.md)
