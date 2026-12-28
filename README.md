# <img src="docs/feather.svg" alt="" width="43" height="43"> PlumaPlot

**150 bird palettes of the Americas for Python and Matplotlib**

Created by **Federico Rubiano** · Published by **Yeehaw Advisory LLC**

How much of a pattern comes from the data, and how much comes from the colors? The two heatmaps below use exactly the same values. On the left, the Green Hermit’s seven colors draw sharp boundaries. On the right, a gradient reveals the variation inside each band.

![Green Hermit colormap applied to the same wave interference field in seven discrete bands and as a continuous gradient](examples/PlumaPlot-Green-Hermit.png)

[Run the notebook](examples/PlumaPlot-First-Plot.ipynb) · [Browse 150 palettes](docs/palettes.md) · [Compare with Viridis, Inferno and Cividis](benchmarks/README.md)

## Try PlumaPlot from source

Download the source ZIP and extract it. Open a terminal in the folder containing this README and run

```sh
conda create -n plumaplot python=3.13 numpy matplotlib-base
conda activate plumaplot
python -c "import plumaplot as pp; print(pp.__version__, len(pp.available()))"
```

The last command prints the version and the number of available palettes. Run the example below from the same directory. To install PlumaPlot for use from any directory, follow the [Conda build instructions](conda/README.md).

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

## Choose a scale

| Goal | Python |
| --- | --- |
| Get the seven colors as hex values | `pp.palette("FP043")` |
| Show 5, 7 or 33 ordered bands | `pp.cmap("FP043", n=5)` |
| Reverse a continuous gradient | `pp.cmap("FP043", reverse=True)` |
| Get a separate highlight for a marker | `pp.accent("FP043")` |
| Search the plotting keys | `pp.available()` |
| Look up common and regional names | `pp.names("FP043")` |
| Look up scientific names and scale data | `pp.info("FP043")` |
| Try experimental perceptual resampling | `pp.balanced("FP043")` |

Each bird supplies three discrete scales and one continuous gradient. The 150 families give you 600 standard plotting choices. Use an FP identifier when a regional name refers to more than one bird.

## Check the colors against the task

For ordered data, look for both distinguishable steps and consistent lightness. In a six-view numerical comparison of seven bands, **Green Hermit** and **Andean Avocet** had larger worst-case gaps between adjacent colors than Viridis, Inferno and Cividis. Cividis kept more even spacing. In the original display view, Viridis and Inferno separated their closest colors more widely than either bird.

The [benchmark](benchmarks/README.md) includes a grayscale control, simulations of color-vision deficiencies and a [table of all results](benchmarks/seven.csv). These model results cannot establish human reading accuracy or certify accessibility. For small markers, add an outline, a shape or a label.

## Credits and reuse

The [software license](LICENSE) covers the code. See [credits and data licenses](NOTICE.md) for the palette collection, AviList and IOC names. To build the package yourself, follow the [Conda build instructions](conda/README.md).
