# How evenly do the colors change?

**Hooded Grebe (FP150)** ranks first for seven-band heatmaps. Across six modeled views, its smallest gap between neighboring colors was 18.07 CAM02-UCS units. In every view, each band was lighter than the one before it.

**Andean Avocet (FP138)** has the lowest worst-case step variation of all 150 birds at 2.35%. Its minimum gap is 15.00. Fiery-throated Hummingbird (FP061) has a slightly larger gap of 15.35, but two steps get darker in one protan simulation. That reversal excludes it from the ranking.

## Seven ordered bands

[Results for every palette](../plumaplot/seven.csv) compare the same seven positions on each scale. A **larger minimum gap** means more distance between the closest neighbors in the model. Gap and CV columns use CAM02-UCS unless labeled otherwise. A **lower step CV** means the distances are more even. The worst case for each column can occur under a different view.

| Palette | Original gap | Smallest gap over six views | Highest step CV | Smallest OKLab gap | Smallest L* step |
|---|---:|---:|---:|---:|---:|
| FP150 Hooded Grebe | 23.05 | 18.07 | 9.68% | 11.86 | 11.16 |
| FP080 Green Hermit | 17.27 | 16.24 | 10.37% | 12.54 | 13.92 |
| FP138 Andean Avocet | 15.80 | 15.00 | 2.35% | 13.01 | 15.08 |
| FP066 Scarlet Macaw | 16.32 | 10.82 | 44.80% | 8.96 | 3.51 |
| FP061 Fiery-throated Hummingbird | 16.12 | 15.35 | 47.71% | 13.35 | −3.91 |
| Viridis | 19.89 | 9.07 | 29.86% | 8.11 | 8.90 |
| Inferno | 22.73 | 9.55 | 27.39% | 8.42 | 9.94 |
| Cividis | 12.81 | 11.68 | 11.49% | 10.60 | 11.18 |
| Equal L* gray | 14.59 | 14.59 | 8.39% | 14.37 | 16.67 |

Across 150 birds, the median minimum gap was **10.05** and the median worst-case step CV was **30.99%**. Eleven birds exceeded all three colored references on the six-view minimum CAM02-UCS gap. Three also surpassed them in both color spaces and preserved lightness order across all the additional checks.

The four revised palettes were tuned using these measurements. This comparison describes their performance on the same tests used to refine them. Hooded Grebe’s original-view lead over Inferno is 0.32 units at the default sample positions. Different sampling can change that ordering. The gray control exceeds all three strict qualifiers on minimum OKLab gap. Hue and lightness range both vary in this comparison.

### Choose a seven-band heatmap

By default, `pp.recommend()` returns up to five measured palettes with no lightness drops across the six primary views. It ranks the largest minimum CAM02-UCS gap first, breaking ties by lower worst-case step CV and then FP ID.

```python
import plumaplot as pp

choices = pp.recommend(plot="heatmap", colors=7, colorblind_safe=True, limit=5)
for row in choices:
    print(row["id"], row["english"], row["min_gap"])
cmap = pp.cmap(choices[0]["key"], n=7)
```

The optional `colorblind_safe=True` filter requires `lead_and_order=True` across the additional checks below. The strict ranking is **FP150, FP080, FP138**. These are also the first three default results. The study script lists qualifying IDs in catalog order. Use `pp.recommend()` for ranked output. Simulations cannot certify accessibility. These rankings apply only to seven-band heatmaps.

## Continuous gradients

For each map we measured step variation across its full lookup table, then repeated the comparison at 33 matched positions. The two bird rows report medians over all 150 birds.

| Map | Original CAM02-UCS CV | Original OKLab CV | Highest CAM02-UCS CV | Highest CV at 33 positions |
|---|---:|---:|---:|---:|
| Standard PlumaPlot | 19.07% | 15.52% | 25.49% | 25.26% |
| Experimental balanced PlumaPlot | 0.27% | 8.57% | 14.21% | 13.52% |
| Viridis | 1.16% | 7.28% | 41.90% | 40.06% |
| Inferno | 1.08% | 18.63% | 32.66% | 32.26% |
| Cividis | 5.50% | 11.36% | 12.81% | 10.78% |

The experimental `pp.balanced()` map optimizes CAM02-UCS spacing directly. OKLab shows a smaller gain. Rounding the original maps to 8-bit RGB introduced at least one lightness drop in 25 standard and 35 balanced bird maps. These counts give the number of maps with a reversal. They do not measure the size or visibility of each reversal.

## Reproduce the comparison

Run from the repository root in a Python environment with NumPy and Matplotlib. The script imports the local PlumaPlot package and runs offline. The reference run used PlumaPlot 1.0.0, Python 3.13.18, NumPy 2.5.5 and Matplotlib 3.11.2.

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
