# When does ForB contribute to particle uptake?

An amoeba can take up yeast particles at the usual rate even when it lacks ForB. The contribution of this formin becomes clear in cells that also lack ForG. In the [phagocytosis graph](../data/traits/physiology/phagocytosis.yaml), both proteins contribute to engulfment. The edge for ForB specifies the background in which the authors detected its effect.

## What the recovery experiment shows

[Körber et al. (2023)](https://doi.org/10.1073/pnas.2220825120) compared uptake of fluorescent yeast particles in four groups of *Dictyostelium discoideum* cells. The numbers below come from the Results and [Figure 2H](https://pmc.ncbi.nlm.nih.gov/articles/PMC10243128/figure/fig02/). The authors set the control mean to 100%.

| Amoebae | Mean uptake as a percentage of control | Independent experiments |
| --- | ---: | ---: |
| Control | 100 | 8 |
| Without ForB | 100.3 | 3 |
| Without ForG | 62.9 | 5 |
| Without either protein | 26.5 | 6 |

The last two means differ by 36.4 percentage points. The panel does not mark a separate pairwise test for that contrast. [Supplementary Figure S4D](https://pmc-oa-opendata.s3.amazonaws.com/PMC10243128.1/pnas.2220825120.sapp.pdf#page=12) provides the crucial additional comparison. When cells lacking both proteins regained full-length tagged ForB, their uptake curve approached the curve for cells lacking ForG. The authors report recovery to that level. The curves do not establish statistical equivalence.

The neighboring panel S4C measures the area of a feeding plaque. That outcome includes growth. [The 2016 study](https://doi.org/10.1073/pnas.1611024113) reported 55% of control uptake without ForG in Figure 3G. Each study used its own control. The two percentages agree on the direction of the change.

## Why the cup profiles cannot explain the whole effect

[Figure 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10243128/figure/fig04/) follows filamentous actin around a partly closed cup. Zero on the horizontal axis marks the base. The authors resampled each contour to 100 positions. The three comparisons use different numbers of control cups, respectively 59, 78 and 65. These counts describe cups that the authors could measure. They found very few cups in cells lacking both proteins.

Figure 4C counts cells containing yeast particles at one time. In the group lacking both formins, more than 77% of cells contained none. Panel D counts cells with phagosomes at different stages of engulfment. Only 2.4% of that group met this criterion. A cell can already contain a particle without having a cup around another one. Neither percentage is the rate in Figure 2H.

Supplementary Figure S7C shows profiles from the cups in S7B. Restoring either protein increased the signal at the base in these examples. The images do not isolate a change in actin assembly as the cause of the uptake difference. The authors also describe movement of closed phagosomes deeper into the cell. That movement follows internalization.

## What the purified fragments did

The main text refers to S5C for filament elongation. The axes and caption on [page 13 of the supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10243128.1/pnas.2220825120.sapp.pdf#page=13) distinguish two measurements. Panel C counts filaments and gives P = 0.0501 for the ForB comparison. Panel D reports elongation with profilin. Mean rates were 12.8 subunits per second in the control, 16.9 with ForB-2P and 51.7 with ForG-3P. Panel A also shows increased bulk assembly with ForB-2P. The graph keeps the biochemical activity separate from the cellular uptake result.

The supplement identifies the full-length protein by locus DDB_G0282297 and length 1,126 residues. Both match [UniProtKB Q54SP2](https://www.uniprot.org/uniprotkb/Q54SP2/entry). This identifies a reference protein while leaving the exact sequence in the assay cells open. The [source inventory](phagocytosis-formins-sources-2026-12-27.json) records the figures, protein versions and five new excerpts.
