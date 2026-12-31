# PlumaPlot releases

## 1.0.0

### Two heatmaps with real data

The [Texas electricity demand notebook](examples/PlumaPlot-Texas.ipynb) uses Hooded Grebe to compare a fixed reporting hour with the peak for each month. The [California least tern survey](examples/PlumaPlot-Colonies.ipynb) uses Green Hermit to show changes within a color band. Both notebooks include their data. Each compares a bird palette with Cividis using identical intervals. The [wave example](examples/PlumaPlot-First-Plot.ipynb) compares discrete and continuous scales.

The [color wheel](https://yeehawadvisory.github.io/plumaplot/#FP076) opens on Barranquero andino (FP076). The interactive wheel and both full-size images show all 150 IDs around the rim. The [clockwise index](docs/wheel.csv) gives the position, bird name and swatch used to order each spoke.

### Four palettes change and Hooded Grebe ranks first

`pp.recommend()` now returns Hooded Grebe (FP150) first for seven-band heatmaps. To choose Green Hermit directly, use `pp.cmap("FP080", n=7)`.

The four revised palettes have 19 changes across their seven-band scales. Positions count from the dark end. The table shows the smallest distance between adjacent colors in CAM02-UCS units. The changes also affect the five- and 33-color scales, continuous gradients and experimental balanced maps.

| ID | Bird | Changed positions | Smallest gap over six views, 0.6.0 → 1.0.0 |
| --- | --- | --- | ---: |
| FP066 | Scarlet Macaw | 2, 3, 5, 6 | 8.10 → 10.82 |
| FP080 | Green Hermit | 2–6 | 14.62 → 16.24 |
| FP138 | Andean Avocet | 2–6 | 12.40 → 15.00 |
| FP150 | Hooded Grebe | 2–6 | 12.10 → 18.07 |

The other 146 palettes are unchanged. All 150 birds keep their IDs, keys, endpoints and accents. The feather, three palette plates and the [Green Hermit notebook](examples/PlumaPlot-First-Plot.ipynb) use the revised colors.

The stricter [seven-band test](benchmarks/README.md) ranks FP150, FP080 and FP138 in that order. The ranking rule and the Python API are unchanged.

To reproduce the previous colors or ranking, use PlumaPlot 0.6.0.

### Spanish names in Pluma

The palette guide and `pp.info()` now use the same Spanish names as [Pluma](https://yeehawadvisory.com/plumaplot/) for all 150 birds. For 22 species, `pp.names()` lists a different name first. Both names still work. For example, `Mirlo cinchado` and `Zorzal pinto` select FP005.

Each name returned by `pp.names()` selects one palette. Exact searches for `Tángara sietecolores` and `Colibrí colirrojo` return FP116 and FP126, respectively.

Six shared names work only with `pp.search()`. They are `Azulejo`, `Flamenco`, `Guacamayo rojo`, `Guacamaya roja`, `Gallito de las rocas` and `Sietecolores`. Select a result by its full name or FP ID.

## 0.6.0 · 30 December 2026

The 150 FP identifiers, scientific identities, swatches, accents, gradients and regional spellings are unchanged. For notebooks written against 0.6.0rc2, check the changes below before updating.

### Updating a notebook

- Use `pp.list_palettes()` or `pp.available()` for full English keys such as `scarlet_macaw`. Both return an alphabetized tuple. Save the FP ID when you want to reuse a selection. The order and the generated Matplotlib colormap names have changed.
- For the original Scarlet Macaw, replace `pp.cmap("macaw")` with `pp.cmap("scarlet_macaw")` or `pp.cmap("FP066")`. Search for `macaw` to compare all five species.
- Exact regional names stay available. When a name fits several species, `AmbiguousNameError` exposes matching `.ids` and `.candidates` in corresponding order. This includes “Colibrí colirrojo” and “Tangará Sietecolores”, which previously hid one match each.
- Unique abbreviated keys such as `bee` temporarily emit a `FutureWarning` with their replacement. They are absent from the public key list. Use full names now to prepare for removal in a future release.

### Short keys that now require a choice

To reproduce an older plot, use the FP ID or full key in this table.

| Input in rc2 | Original ID | Full key |
| --- | --- | --- |
| `golden` | `FP095` | `golden_tanager` |
| `inca` | `FP145` | `inca_tern` |
| `macaw` | `FP066` | `scarlet_macaw` |
| `mountain` | `FP103` | `blue_winged_mountain_tanager` |
| `mountain_gem` | `FP062` | `purple_throated_mountaingem` |
| `multicolor` | `FP092` | `multicolored_tanager` |
| `painted` | `FP019` | `painted_bunting` |
| `rufous` | `FP001` | `rufous_hummingbird` |
| `rupicola` | `FP097` | `andean_cock_of_the_rock` |
| `swallow` | `FP127` | `swallow_tailed_hummingbird` |
| `toco` | `FP110` | `toco_toucan` |

### New in this release

- `catalog()` and `search()` return JSON-compatible records including names, family and native range. Geographic results are text matches.
- `preview()` and `compare()` display palettes in a fresh notebook and return Matplotlib figures with the highlight shown separately.
- `AmbiguousNameError` preserves the matching keys and IDs when a worker process returns the error.
- `recommend()` ranks measured seven-band heatmaps. The [benchmark](benchmarks/README.md) explains the stricter simulation filter.
- Public functions include type annotations. The installed package contains a `py.typed` marker.

## [0.6.0rc2](https://github.com/yeehawadvisory/plumaplot/releases/tag/v0.6.0rc2)

The founding collection includes 150 palettes, three discrete scales, continuous gradients, separate highlights and the experimental balanced maps.
