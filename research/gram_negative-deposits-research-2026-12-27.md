# Why does loss of the surface stain tell us so little?

[Beveridge and Davies](https://doi.org/10.1128/jb.156.2.846-858.1983) followed two deposits of a crystal violet marker by electron microscopy. The exposed deposit disappeared from both species. The difference lay in what happened to the material inside the cell boundary.

| Species | Surface deposit | Inner deposit |
| --- | --- | --- |
| *Escherichia coli* | Lost | Lost. In some cells the authors saw the complex and debris leaking through gaps in the wall and plasma membrane. |
| *Bacillus subtilis* | Lost | Retained. The authors attributed this to the cell wall. |

The [Gram-negative graph](../data/traits/morphology/gram_negative.yaml) traces one physical route out of the cell. Each leak removed some marker. The authors saw openings only occasionally, so the abstract leaves the fraction lost by that route unknown. The outer membrane also detached. The study summary gives no evidence that its detachment made the openings.

The [parent graph](../data/traits/morphology/gram_stain.yaml) describes the same openings and leakage. The negative reaction adds the loss of the surface deposit. This contributes to decolorization but cannot account for the contrast with the [positive reaction](../data/traits/morphology/gram_positive.yaml).

## Limits of the comparison

[Davies and colleagues](https://doi.org/10.1128/jb.156.2.837-845.1983) used a platinum salt to form a visible analogue of the usual precipitate. An inner deposit in that comparison does not establish that free crystal violet crossed the plasma membrane. [Wilhelm and colleagues](https://doi.org/10.1021/acschembio.5b00042) tracked the dye optically and found it trapped in the peptidoglycan mesh during staining.

[Ward and Claus](https://doi.org/10.1128/jb.114.1.378-389.1973) described negatively staining rods with a wall of the type usually associated with a positive reaction. Color alone cannot establish that another species lost marker through the same openings. The existing classification graph describes the counterstain separately.

The [source inventory](gram_negative-deposits-sources-2026-12-27.json) records the four indexed abstracts and the species check. The five excerpts in the new graph come from a single comparison. This review did not examine the original micrographs.
