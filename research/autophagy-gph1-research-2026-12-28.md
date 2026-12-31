# When yeast breaks down Gph1, what happens to glycogen?

Gph1 helps yeast draw on its glycogen reserves. The cell can also digest Gph1 itself. The [autophagy graph](../data/traits/physiology/autophagy.yaml) now distinguishes the protein that enters the vacuolar turnover pathway from the carbohydrate that serves as its substrate.

## Following the protein

[Isoda and colleagues](https://doi.org/10.1016/j.isci.2024.109810) followed Gph1 tagged with GFP in *Saccharomyces cerevisiae*. Vacuolar proteolysis releases relatively resistant GFP. The plotted fraction divides the free GFP signal by the sum of free and intact signals. Each entry below estimates a mean from the fourth group of bars. The [source inventory](autophagy-gph1-sources-2026-12-28.json) gives both axis calibrations.

| Time | Wild type in Figure 1A | Wild type in Figure 1D | Without both glycogenins in Figure 1D |
| --- | ---: | ---: | ---: |
| Start | 0.005 | 0.022 | 0.022 |
| 8 hours | 0.020 | 0.018 | 0.101 |
| 24 hours | 0.051 | 0.048 | 0.242 |

The starting values differ between panels, so the comparison uses the wild type in **panel D**. At 24 hours the difference between groups is about 0.19 for Gph1. The corresponding differences for the soluble proteins Pgk1 and Trp4 are about 0.025 each. The caption reports standard deviations and three observations per group. The panel gives no statistical test comparing these differences across proteins.

Panel A also gives a four-hour value, about 0.014 for Gph1. The captions for A and D call the third reporter Glc2, while the labels above the blots say Glc3. Both captions and both blots agree on Gph1 in fourth position. Panel C follows Gsy2 and Pgk1. It cannot establish whether Gph1 binds directly to glycogen. The [earlier comparison](autophagy-gsy2-control-research-2026-12-27.md) gives the five reporter series from panel D.

## Following the carbohydrate

[Wang and colleagues](https://doi.org/10.1128/MCB.21.17.5742-5752.2001) studied glycogen stores during stationary phase. Cells with impaired autophagy could initially accumulate glycogen. Later they made less and lost more. Loss of Gph1 partly reversed the decline. The authors also reported an effect of losing Sga1 very late in stationary phase. Their abstract presents separate glycogen pools as a possible explanation.

The graph gives the two processes different inputs. Gph1 is a protein substrate of [vacuolar protein breakdown](https://amigo.geneontology.org/amigo/term/GO:0007039). It participates as an enzyme in [glycogen breakdown](https://amigo.geneontology.org/amigo/term/GO:0005980). The two studies do not establish that digesting the protein changed glycogen consumption. They also leave open whether the glycogen consumed had reached the vacuole by [autophagy](../data/traits/physiology/autophagic_glycogen_degradation.yaml).
