# What counts as growth across a wide range of salinities?

The [euryhaline record](../data/traits/environment/euryhaline.yaml) describes the breadth of salinity tolerance. The [ecological definition](https://doi.org/10.1186/s40168-024-01817-w) applies to organisms that can accommodate wide fluctuations in salinity. One way to test that description is to ask whether the same population grows at widely separated salinities. Its growth rate can change substantially along the way.

## Two ways to observe breadth

The authors of a [study of Synechococcus](https://doi.org/10.1111/1758-2229.70273) explicitly describe WH5701 as euryhaline. Figure 1b shows positive growth at all seven salinities tested, from 1.5 to 50 PSU. The higher curve stays close to 1.8 per day through 25 PSU. At 50 PSU the two means are 0.55 and 0.28 per day. The plot key gives 28 and 20 °C. The caption and Results give 30 and 15 °C for WH5701. The evidence for growth across the salinity series holds for both curves without resolving that discrepancy.

The [Halomonas elongata abstract](https://pubmed.ncbi.nlm.nih.gov/10721487/) gives a background growth range of 0.05 to 5.2 M salt on complex media. It describes cultures grown at 0.05, 1.37 and 4.3 M NaCl in the comparison itself. These observations illustrate a wide interval in a moderate halophile. The study describes growth at the three concentrations separately from the response to radiation.

A [study of H. campisalis](https://pubmed.ncbi.nlm.nih.gov/17651393/) makes the distinction between breadth and preference especially clear. It reports growth across 0 to 260 g/L NaCl and optima of 20 and 30 g/L under the two respiratory conditions. Each study uses its own units. Pooling those ranges would require assumptions about the medium.

## What changes the width of the yeast response?

[Stratford and colleagues](https://doi.org/10.3389/fmicb.2018.03238) measured the fraction of budding yeast cells that formed colonies while salt was present. Read the green circles and blue squares in the left panel of Figure 6A against the no-added-NaCl control.

| Added NaCl | BY4741 parent | Strain lacking Gpd1 |
| --- | --- | --- |
| 0.5 M | Close to control | Close to control |
| 1 M | About 80% of control | Near the plotted baseline |

These approximate readings illustrate how the curves separate. The parent retained a fraction of cells capable of growth as salt increased. The comparison strain lost almost all colony formation over a narrower interval. The baseline gives no precise limit of detection. Figure 7 measured survival after brief exposure and found a different dependence on Gpd1. The exposure media also differed.

[Albertyn and colleagues](https://pubmed.ncbi.nlm.nih.gov/8196651/) linked the cytosolic enzyme Gpd1 to glycerol production. Gpd1 supplies glycerol 3-phosphate, an intermediate. [Q00055](https://www.uniprot.org/uniprotkb/Q00055/entry) identifies the reference protein in S288c. The colony study names the same locus, YDL022W, in BY4741.

[Supplementary Table S2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333755/#SM2) reports mean glycerol contents of 1.57 and 1.51 pmol per cell without added salt for the parent and the strain lacking Gpd1, respectively. At 0.8 M the values were 6.44 and 3.32. The table gives no value for the comparison strain at 1.4 M. These averages come from separate cultures. They support a role for glycerol production without showing which cells founded colonies.

The [halotolerance record](../data/traits/environment/halotolerant.yaml) addresses growth at high salt without a high salt requirement. Here the question concerns how colony formation changes across the series. Applying that comparison to salinity breadth is a curatorial interpretation. The authors did not classify BY4741 as euryhaline. The bacterial observations carry no implication that those organisms use the yeast mechanism.

## What changed in the earlier graph?

The earlier sketch combined several responses to osmotic stress. For example, [H. elongata produces ectoine](https://pubmed.ncbi.nlm.nih.gov/20849449/), but that abstract alone cannot tell us how much of the growth range depends on it. The [source inventory](euryhaline-breadth-sources-2026-12-28.json) accounts for each former edge, distinguishes direct observations from background ranges, and identifies the original figures and supplementary data from the same studies.
