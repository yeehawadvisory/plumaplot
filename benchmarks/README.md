# How evenly do the colors change?

A map can put plenty of distance between its colors and still imply the wrong order. In the seven-band Fiery-throated Hummingbird palette, the smallest gap was the largest of all 150 birds. Yet two transitions became darker as the values rose under one protan simulation. For an ordered heatmap, check both separation and lightness.

## Seven ordered bands

[Results for every palette](../plumaplot/seven.csv) compare the same seven positions on each scale. A **larger minimum gap** means more distance between the closest neighbors in the model. Gap and CV columns use CAM02-UCS unless labeled otherwise. A **lower step CV** means the distances are more even. The worst case for each column can occur under a different view.

| Palette | Original gap | Smallest gap over six views | Highest step CV | Smallest OKLab gap | Smallest L* step |
|---|---:|---:|---:|---:|---:|
| FP080 Green Hermit | 15.38 | 14.62 | 16.73% | 10.93 | 12.37 |
| FP138 Andean Avocet | 12.80 | 12.40 | 19.58% | 11.68 | 13.35 |
| FP061 Fiery-throated Hummingbird | 16.12 | 15.35 | 47.71% | 13.35 | −3.91 |
| Viridis | 19.89 | 9.07 | 29.86% | 8.11 | 8.90 |
| Inferno | 22.73 | 9.55 | 27.39% | 8.42 | 9.94 |
| Cividis | 12.81 | 11.68 | 11.49% | 10.60 | 11.18 |
| Equal L* gray | 14.59 | 14.59 | 8.39% | 14.37 | 16.67 |

The median of the 150 birds was **10.03** for the smallest gap and **30.99%** for the highest CV. Eleven birds exceeded all three colored references on the smallest CAM02-UCS gap. **Green Hermit and Andean Avocet** retained a lead in both color spaces with no lightness drops across the additional checks.

The choice depends on what matters in the chart. In original sRGB, Viridis and Inferno both had wider minimum gaps than these two birds. Cividis had more even worst-case spacing. Seven equally spaced lightness steps from black to white came close to Green Hermit in CAM02-UCS and exceeded both birds in OKLab. These results cannot isolate the effect of hue from the effect of lightness range.

### Choose a seven-band heatmap

Starting in PlumaPlot 0.6.0rc3, `pp.recommend()` returns up to five measured palettes with no lightness drops across the six primary views. It ranks the largest minimum CAM02-UCS gap first, breaking ties by lower worst-case step CV and then FP ID.

```python
import plumaplot as pp

choices = pp.recommend(plot="heatmap", colors=7, colorblind_safe=True, limit=5)
for row in choices:
    print(row["id"], row["english"], row["min_gap"])
cmap = pp.cmap(choices[0]["key"], n=7)
```

The optional `colorblind_safe=True` filter requires `lead_and_order=True` across the additional checks below. Only FP080 and FP138 qualify in this edition. Simulations cannot certify accessibility. These rankings apply only to seven-band heatmaps.

## Continuous gradients

For each map we measured step variation across its full lookup table, then repeated the comparison at 33 matched positions. The two bird rows report medians over all 150 birds.

| Map | Original CAM02-UCS CV | Original OKLab CV | Highest CAM02-UCS CV | Highest CV at 33 positions |
|---|---:|---:|---:|---:|
| Standard PlumaPlot | 19.29% | 15.66% | 25.63% | 25.32% |
| Experimental balanced PlumaPlot | 0.27% | 8.57% | 14.31% | 13.64% |
| Viridis | 1.16% | 7.28% | 41.90% | 40.06% |
| Inferno | 1.08% | 18.63% | 32.66% | 32.26% |
| Cividis | 5.50% | 11.36% | 12.81% | 10.78% |

The experimental `pp.balanced()` map optimizes CAM02-UCS spacing directly. OKLab shows a smaller gain. Rounding the original maps to 8-bit RGB introduced at least one lightness drop in 25 standard and 36 balanced bird maps. Check your final rendering at the size readers will see. The size of a numerical reversal matters as well as its count.

## Reproduce the comparison

Run from the repository root in a Python environment with NumPy and Matplotlib. The script imports the local PlumaPlot package and runs offline. The reference run used PlumaPlot 0.6.0rc2, Python 3.9.6, NumPy 2.0.2 and Matplotlib 3.9.4.

```sh
python -B benchmarks/study.py
```

This checks two color conversions, recomputes the seven-band results, prints the continuous comparison and verifies all 154 rows in [seven.csv](../plumaplot/seven.csv). The `--write` option replaces `plumaplot/seven.csv`, the same table that supplies recommendations. The study compares unrounded values. The CSV retains five decimal places.

### Measurement choices

1. Take each bird's seven supplied colors and sample each Matplotlib reference at seven equally spaced positions including both ends. For continuous maps use 257 native PlumaPlot entries or 256 native reference entries. The matched comparison linearly interpolates the sRGB tables along their indices at 33 evenly spaced positions.
2. Measure original sRGB plus five simulations. These are Machado protan and deutan at settings 50 and 100, and Brettel tritan. Apply each projection in linear RGB, clip to the display gamut and re-encode sRGB. The model settings do not describe a particular person's vision.
3. Compute Euclidean distances between neighbors in CAM02-UCS with D65, average surround, Yb = 20 and LA = 64/(5π). Step CV is 100 times the population standard deviation divided by the mean distance. Repeat the distance calculation in OKLab with coordinates scaled by 100. Compare distances within one space at a time.
4. Find the minimum gap and maximum CV over the six views independently. The CSV also records the view of the weakest gap, minimum endpoint lightness span, minimum adjacent CIELAB L* step and maximum number of drops in a single view. A drop is a step below −10⁻⁹.
5. For the seven-band sensitivity check, repeat the six views with nearest rounding and truncation to 8 bits after projection. Separately test original plus full-strength protan, deutan and tritan, using either Machado or Brettel for the red-green projections and Brettel for tritan. Run both variants in floating point and with input and output rounded to 8 bits. A bird earns `lead_and_order=True` only if every check preserves lightness order and its minimum gap exceeds the best of the three colored references' minimum gaps in each color space. The gray control is a separate baseline.

This is an exploratory comparison of one collection. Selecting the strongest results among 150 palettes favors extremes. These simulations cannot establish reader accuracy, response time or accessibility. Validate those outcomes with people using the intended chart, display and task.

### Methods and sources

- [Machado, Oliveira and Fernandes](https://doi.org/10.1109/TVCG.2009.113) and the [matrix values in R colorspace](https://rdrr.io/cran/colorspace/src/R/cvd.R).
- [Brettel, Viénot and Mollon](https://pubmed.ncbi.nlm.nih.gov/9316278/) and the two-plane projection coefficients from [libDaltonLens](https://github.com/DaltonLens/libDaltonLens/blob/master/libDaltonLens.c).
- [Luo, Cui and Li on CAM02-UCS](https://doi.org/10.1002/col.20227), [Ottosson on OKLab](https://bottosson.github.io/posts/oklab/), [Matplotlib's colormap guide](https://matplotlib.org/stable/users/explain/colors/colormaps.html) and [Nuñez, Anderton and Renslow on Cividis](https://doi.org/10.1371/journal.pone.0199239).
