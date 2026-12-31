# Silica amount and bridge formation in a diatom valve

Three *Thalassiosira pseudonana* lines lacking functional Sin1 retained about two-thirds of the wild-type amount of silica per cell. They also formed fewer silica bridges between the ribs of their valves. Those are separate observations. The comparison does not resolve whether Sin1 affects the position of bridges directly or whether less silica is available to build them.

## Independent check of the measurements

The following values come from [Görlich and colleagues](https://doi.org/10.1038/s42003-019-0436-0), Supplementary Data 5 and 1. The per-cell values are means and sample standard deviations. Each bridge density is the median of 20 valve images from distinct cells.

| Group | Numeric entries | Silica per cell (fmol Si) | Silica per wall area (fmol Si/µm²) | Bridges per µm² |
| --- | ---: | ---: | ---: | ---: |
| Wild type | 6 | 110.7 ± 12.9 | 0.84 | 10.6 |
| Knockout 1 | 4 | 72.0 ± 11.0 | 0.56 | 0.9 |
| Knockout 2 | 3 | 75.8 ± 6.6 | 0.61 | 2.6 |
| Knockout 3 | 3 | 74.0 ± 6.9 | 0.65 | 0.8 |

For each group I used the numeric values in Sheet1, C3:F8 of Supplementary Data 5 and omitted the dashes. The means and sample standard deviations reproduce Table 1 after rounding. The number of entries alone cannot establish the number of independent cultures. The values describe accumulated silica per cell. They do not measure the rate of deposition.

## Why two sets of density values disagree

In Supplementary Data 5, cells M99, W99, AG99 and AQ99 all contain 110.7, the rounded wild-type mean. Formulas W101, AG101 and AQ101 divide that same amount by the three knockout groups’ respective areas from row 97. They return 0.86, 0.90 and 0.98 fmol Si/µm² after rounding.

I divided each group’s own unrounded mean by its corresponding area in row 97. The results reproduce all four densities in Supplementary Table 2 to two decimal places. The mistaken numerator in the worksheet changes the direction of the comparison. The table and the recalculated values both show less silica per area in the three knockout lines. I excluded the affected worksheet densities and their error estimates.

## What the valve images establish

In Figure 2 the costae are the ribs that extend toward the rim of the valve. Short silica bridges connect neighboring ribs. The rib pattern persists in the three knockout lines. The bridge densities in Supplementary Data 1, Sheet1 B3:E22, reproduce the medians reported with Figure 3a. On page 2 of the reporting summary, the authors say they excluded images in which girdle bands partly obscured the valve. They also report that the bridge counts were not replicated. The measurements characterize the sampled valves and do not establish variation between independent cultures.

The [original assessment](diatom_frustule_production-causal-research-2026-12-15.md) describes the protein identity, localization and residual wall formation. The [source manifest](diatom_frustule_production-causal-sources-2026-12-19.json) records the file hashes, worksheet cells and calculations for this revision. The original workbooks remain unchanged.
