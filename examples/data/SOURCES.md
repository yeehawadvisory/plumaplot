# Data for the two heatmaps

Each notebook contains its input table. Once you have installed PlumaPlot and a Jupyter kernel, you can run the charts offline. The CSV files here contain the same values.

## Texas electricity demand, 2024

[U.S. Energy Information Administration, Form EIA-930, Hourly Electric Grid Monitor](https://www.eia.gov/electricity/930-content/about.html) · [EIA reuse terms](https://www.eia.gov/about/copyrights_reuse.php)

[ercot.csv](ercot.csv) summarizes all 8,784 reported hours for the grid managed by the Electric Reliability Council of Texas (ERCOT). The EIA balancing authority code is `ERCO`. For each month and local hour, divide `sum_mw` by `observations` and then by 1,000 to obtain the mean demand in gigawatts. Each outline marks the largest hourly mean for that month, calculated before rounding. August’s highest hourly mean was 80.48 GW at 4 p.m. The highest individual hour began at 5 p.m. on August 20 and averaged 85.544 GW.

For each month, compare the 24 means at full precision. Count the number of months won by each clock hour. The hour beginning at 4 p.m. Central leads seven times, from May through November. The hour beginning at 5 p.m. leads twice. The hours beginning at 7 a.m., 6 p.m. and 7 p.m. each lead once. There are no ties.

The last column in the chart subtracts that month’s 4 p.m. mean from the largest mean. January’s difference is (1,729,702 − 1,538,243) ÷ 31 ÷ 1,000 = 6.18 GW after rounding. These comparisons describe 2024. They do not forecast demand or measure customer savings.

The two files below were retrieved on December 30, 2026. EIA can revise past readings. These checksums identify the source files used for the chart.

| File | SHA-256 |
|---|---|
| [January through June](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2024_Jan_Jun.csv) | `26768c495c3ba987e29d79df2e40d4e741f9dbcff086f53c12ff774465756a10` |
| [July through December](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2024_Jul_Dec.csv) | `a602a8e577cfdd2fa3083413eaa4dd8ba7f0d2b26a2986f8f6d22917465ea49f` |

To reproduce the table, save both files under their original names in the same folder. From the directory containing [rebuild_grid.py](rebuild_grid.py), run this command with that folder and a new output filename. It requires Python 3.9 or later and an IANA time zone database. Install `tzdata` if your system lacks that database.

```sh
python -I rebuild_grid.py path/to/raw/files ercot-rebuilt.csv
```

The script selects reported demand in megawatts, subtracts one hour from each UTC end time and converts the start to `America/Chicago`. The March transition skips one 2 a.m. reading. Both occurrences of 1 a.m. count in November. The script checks for gaps, duplicates and revisions to the hourly series. The sum of hourly energy use is 463,617,712 MWh.

## Reading the bands

Each interval includes its lower bound and excludes its upper bound. The intervals have unequal widths. The notebooks keep these boundaries fixed when the palette changes.

| Chart | Boundaries |
|---|---|
| [Nesting areas](../PlumaPlot-Colonies.ipynb) | 0, 1, 10, 25, 50, 100, 250, 1,000 pairs |
| [Electricity demand](../PlumaPlot-Texas.ipynb) | 0, 40, 45, 50, 55, 60, 70, 100 GW |

The boundaries group the observed values for display. They have no regulatory or biological significance. The [palette comparison](../../benchmarks/README.md) measures color differences separately from these datasets.

## California least tern, 2019–2023

[California Department of Fish and Wildlife, reported in the U.S. Fish and Wildlife Service’s 2025 review, Table A-1, pages 82–83](https://ecosphere-documents-production-public.s3.amazonaws.com/sams/public_docs/species_nonpublish/30669.pdf#page=82)

[terns.csv](terns.csv) contains minimum estimates of breeding pairs for 34 nesting areas. Some areas include several sites. Mission Bay appears once as a total. The table preserves the source order and the five annual columns. It omits the average column. The chart uses shorter names and sorts by the 2023 estimate, keeping the original order for ties.

The survey reports 161 estimates, including 26 zeros. The nine blank cells have no reported estimate and appear as **NA** in the chart. The annual sums match the statewide minimum estimates in Table 5.

| Year | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---:|---:|---:|---:|---:|
| Breeding pairs | 3,169 | 2,670 | 3,553 | 3,351 | 2,716 |

The first two rows in 2023 total 596 + 425 = 1,021 pairs, or 37.6% of 2,716. Changes in estimates alone cannot tell us how many birds moved between areas.
