# PlumaPlot

Choose a bird to color a Matplotlib plot. The 150 palettes include 5, 7 or 33 discrete colors, continuous gradients and a separate accent. Created by **Federico Rubiano** and published by **Yeehaw Advisory LLC**.

![Green Hermit applied to the same intensity field with seven bands and a gradient](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/v0.6.0rc2/examples/PlumaPlot-Green-Hermit.png)

```python
import numpy as np
import matplotlib.pyplot as plt
import plumaplot as pp

y, x = np.mgrid[-2:2:401j, -4:4:801j]
d = np.hypot(x + 1.65, y) - np.hypot(x - 1.65, y)
waves = np.cos(np.pi * d) ** 2
plt.imshow(waves, cmap=pp.cmap("green_hermit", n=7), vmin=0, vmax=1)
plt.colorbar(label="Relative intensity")
plt.show()
```

Omit `n` for a continuous gradient. For a different palette, try `scarlet_macaw`, `FP076` or a regional name like `Relojero Andino`. Use `pp.search("macaw")` to find matching names and `pp.preview("FP066")` to see a palette in a notebook.

[Browse the collection](https://github.com/yeehawadvisory/plumaplot/blob/main/docs/palettes.md) · [Benchmarks and limitations](https://github.com/yeehawadvisory/plumaplot/tree/main/benchmarks) · [Credits and licenses](https://github.com/yeehawadvisory/plumaplot/blob/main/NOTICE.md)
