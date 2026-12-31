# PlumaPlot releases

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
- `preview()` and `compare()` return Matplotlib figures with the highlight shown separately.
- `recommend()` ranks measured seven-band heatmaps. The [benchmark](benchmarks/README.md) explains the stricter simulation filter.
- Public functions include type annotations. The installed package contains a `py.typed` marker.

## [0.6.0rc2](https://github.com/yeehawadvisory/plumaplot/releases/tag/v0.6.0rc2)

The founding collection includes 150 palettes, three discrete scales, continuous gradients, separate highlights and the experimental balanced maps.
