# Actin at the base of a phagocytic cup

In *Dictyostelium discoideum*, losing ForB lowered the amount of filamentous actin at the base of a cup around a yeast particle. The mean rate of particle uptake stayed close to the control rate. The [phagocytosis graph](../data/traits/physiology/phagocytosis.yaml) now distinguishes these effects.

## Where the signal changed

Both studies measured fluorescence along the edge of a partly closed cup. Zero on the horizontal axis marks the base of the cup. The reported reductions compare the signal there with the control for the same plot.

| Study and panel | Protein absent | Control cups | Mutant cups | Reduction at the base |
| --- | --- | ---: | ---: | ---: |
| [2016, Figure 7B](https://doi.org/10.1073/pnas.1611024113), left | ForG | 25 | 25 | 47% |
| [2023, Figure 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10243128/figure/fig04/), left | ForB | 59 | 46 | About 18% |
| 2023, middle | ForG | 78 | 49 | About 54% |
| 2023, right | Both | 65 | 49 | Almost 70% |

The 2016 caption names ATTO488 and the methods name Alexa Fluor 488. Both describe phalloidin staining. The two estimates for ForG agree in direction. Differences in sampling and labeling make a pooled estimate hard to interpret.

## What came back when the authors restored each protein?

[Figure S7B–C](https://pmc-oa-opendata.s3.amazonaws.com/PMC10243128.1/pnas.2220825120.sapp.pdf#page=15) shows individual cups in cells that originally lacked both proteins. Near the base, the trace for each restored full-length protein lies above the trace for cells missing both proteins and below the control. The authors describe more recovery with ForG. The two plots share control comparisons. Panel C follows the cups shown in panel B, so the line scans cannot supply an independent estimate of average recovery.

The studies measured cups that had already formed. In the 2023 study the authors selected cups that surrounded 50–80% of a yeast particle. That percentage describes the stage of engulfment. It says nothing about a piece breaking away from a living cell, the distinction that matters for [trogocytosis](../data/traits/physiology/trogocytosis.yaml).

## What remains open

In the [separate particle uptake assay](phagocytosis-formins-research-2026-12-27.md), cells without ForB took up particles at 100.3% of the control rate on average. Removing ForB from cells already lacking ForG had a much larger effect. The fluorescence measurements establish a local effect of ForB even when ForG is present. They cannot tell us how much of the uptake effect depends on the amount of actin at that site.

The [source inventory](phagocytosis-cup-base-sources-2026-12-28.json) records the figure checks, protein references and limits of the comparison.
