# When did yeast cells lose glycogen faster?

[Isoda and colleagues](https://doi.org/10.1016/j.isci.2024.109810) report faster use of glycogen in budding yeast cells lacking Atg45 during sporulation. The timing matters. In [Figure 7E](https://pmc.ncbi.nlm.nih.gov/articles/PMC11145338/#fig7) these cells show a larger drop just after the peak. Late in the series the wild type shows the larger drop, even though it still contains more glycogen.

## Reading the time course

The vertical axis gives micrograms of glycogen per unit of optical density at 600 nm. The horizontal axis gives hours in sporulation medium. The values below are approximate readings from the lines in the published plot.

| Hours | Wild type | Cells lacking Atg45 |
| ---: | ---: | ---: |
| 0 | 2 | 3 |
| 12 | 59 | 60 |
| 24 | 35 | 21 |
| 48 | 19 | 7 |
| 72 | 14 | 6 |

The amounts in the table and the changes below were rounded separately. From 12 to 24 hours the drop was about 24 μg per OD600 unit in wild type and 40 in cells lacking Atg45. From 48 to 72 hours the corresponding drops were about 5 and 1. Each comparison uses the same interval for both groups. The first interval lasted 12 hours and the last lasted 24.

I read the line vertices using both outlines of the plotting frame in the [original PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11145338.1/PMC11145338.1.pdf), printed page 11. Both calibrations give the same ordering. The caption and the vertical axis show μg. The XML confirms that unit. A plain text extraction rendered it as mg and also lost the Greek letters in the strain labels.

## Checking the individual points

The caption gives n = 2. The two orange points at 72 hours overlap. I checked both marker paths in the figure. To see whether the comparison depends on an individual point, I picked one marker at each end of an interval for each group. Two choices at each of four positions give 16 combinations.

All 16 give the larger drop in cells lacking Atg45 from 12 to 24 hours. All 16 give the larger drop in wild type from 48 to 72 hours. For 24 to 48 hours either ordering is possible. These choices test the reading of the plot. They do not identify paired observations, provide confidence limits or establish statistical significance. Panels C and D report separate tests of protein and transcript abundance.

## What happened to the material inside the vacuole?

At 12 hours, panel A shows glycogen in vacuolar fluid and inside intact autophagic bodies. Panel B follows processing of a tagged protein. For panel E the investigators measured glucose after adding an enzyme to lysates. This last measurement combines material from different parts of the cell. A fall in the amount remaining cannot distinguish where the breakdown occurred or how much synthesis continued during that interval.

The [trait record](../data/traits/physiology/autophagic_glycogen_degradation.yaml) therefore leaves the fate of the delivered glycogen open. The [earlier review of Sga1](autophagic_glycogen_degradation-sga1-research-2026-12-27.md) considers the enzyme evidence. The [source inventory](autophagic_glycogen_degradation-time-course-sources-2026-12-28.json) records the two representations of this study, the figure readings and the checks on their interpretation.
