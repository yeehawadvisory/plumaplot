# <img src="docs/feather.svg" alt="" width="43" height="43"> PlumaPlot

**150 bird palettes of the Americas for Python and Matplotlib**

Created by **Federico Rubiano** · Published by **Yeehaw Advisory LLC**

How much of a pattern comes from the data, and how much comes from the colors? The two heatmaps below use exactly the same values. On the left, the Green Hermit’s seven colors draw sharp boundaries. On the right, a gradient reveals the variation inside each band.

![Green Hermit colormap applied to the same wave interference field in seven discrete bands and as a continuous gradient](examples/PlumaPlot-Green-Hermit.png)

[Run the notebook](examples/PlumaPlot-First-Plot.ipynb) · [Browse 150 palettes](docs/palettes.md) · [Compare with Viridis, Inferno and Cividis](benchmarks/README.md)

## Install with Conda

On Windows, open Anaconda Prompt. On macOS or Linux, use a terminal with Conda available. Run each line in order.

```sh
conda create -n plumaplot python=3.13 yeehawadvisory::plumaplot
conda activate plumaplot
python -I -c "import plumaplot as pp; print(pp.__version__, len(pp.available()))"
```

The [Yeehaw channel](https://anaconda.org/yeehawadvisory/plumaplot) currently offers `0.6.0rc2`. To reproduce a notebook with that release, use `yeehawadvisory::plumaplot=0.6.0rc2` in the create command. In Jupyter, select a Python kernel from the environment containing PlumaPlot.

The [candidate changes](CHANGELOG.md) below require `0.6.0rc3`. To try this checkout before release, run the following from its root. Keep this directory as the working directory for Python.

```sh
conda create -n plumaplot-preview python=3.13 numpy matplotlib-base
conda activate plumaplot-preview
python -c "import plumaplot as pp; print(pp.__version__)"
```

## Make a heatmap

Choose a bird in the `cmap` argument. Here the center of the pattern stays bright because both waves travel the same distance to reach it.

```python
import numpy as np
import matplotlib.pyplot as plt
import plumaplot as pp

x, y = np.meshgrid(np.linspace(-4, 4, 901), np.linspace(-2.8, 2.8, 631))
difference = np.hypot(x + 1.65, y) - np.hypot(x - 1.65, y)
intensity = np.cos(np.pi * difference) ** 2

plt.imshow(intensity, cmap=pp.cmap("FP080", n=7), vmin=0, vmax=1)
plt.colorbar(label="Relative intensity")
plt.show()
```

For a continuous gradient use `pp.cmap("FP080")`. To switch birds, try `pp.cmap("Andean Motmot")` or its regional name `pp.cmap("Relojero Andino")`.

## Find a palette in 0.6.0rc3

```python
import plumaplot as pp

for bird in pp.search("macaw"):
    print(bird["id"], bird["key"], bird["english"])

pp.compare("scarlet_macaw", "andean_motmot").savefig("palettes.png")
```

Use `pp.preview("Relojero Andino")` in a notebook for a single palette. Pass `n=None` for a gradient. The same bird resolves by name, `andean_motmot`, scientific name or `FP076`.

### Choose a key in a script or agent

1. Inspect `pp.catalog()` or `pp.search("hummingbird")`. Both return lists of dictionaries that can be serialized to JSON. Search results include `matched_on`. For example, `pp.search("blue")` searches text, and `pp.search("Colombia")` includes explicit range mentions. A country checklist needs additional data.
2. Use an exact key or FP ID. If several birds fit, show the options and ask which one to use. A lookup of an ambiguous label raises `pp.AmbiguousNameError`, a subclass of `KeyError`. Inspect its `ids` and `candidates` and request a selection.
3. Save the FP ID, `pp.__version__`, band count and reversal setting with the plot. For example, `pp.cmap("FP066", n=7)` returns the Scarlet Macaw's seven-band map.

For a seven-band heatmap, `pp.recommend(plot="heatmap", colors=7, colorblind_safe=True)` selects palettes that passed the [stricter simulation checks](benchmarks/README.md). No model can certify accessibility. Check each result’s `caveat` and evaluate the chart with readers.

## Choose a scale

| Goal | Python |
| --- | --- |
| Get the seven colors as hex values | `pp.palette("FP043")` |
| Show 5, 7 or 33 ordered bands | `pp.cmap("FP043", n=5)` |
| Reverse a continuous gradient | `pp.cmap("FP043", reverse=True)` |
| Get a separate highlight for a marker | `pp.accent("FP043")` |
| List the plotting keys | `pp.available()` |
| Look up common and regional names | `pp.names("FP043")` |
| Look up scientific names and scale data | `pp.info("FP043")` |
| Try experimental perceptual resampling | `pp.balanced("FP043")` |

Each bird supplies three discrete scales and one continuous gradient. The 150 families give you 600 standard plotting choices. Use an FP identifier when a regional name refers to more than one bird.

## Check the colors against the task

For ordered data, look for both distinguishable steps and consistent lightness. In a six-view numerical comparison of seven bands, **Green Hermit** and **Andean Avocet** had larger worst-case gaps between adjacent colors than Viridis, Inferno and Cividis. Cividis kept more even spacing. In the original display view, Viridis and Inferno separated their closest colors more widely than either bird.

The [benchmark](benchmarks/README.md) includes a grayscale control, simulations of color-vision deficiencies and a [table of all results](plumaplot/seven.csv). These model results cannot establish human reading accuracy or certify accessibility. For small markers, add an outline, a shape or a label.

## Credits and reuse

The [software license](LICENSE) covers the code. See [credits and data licenses](NOTICE.md) for the palette collection, AviList and IOC names. To build the package yourself, follow the [Conda build instructions](conda/README.md).
