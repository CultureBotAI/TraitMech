# Aerobic growth and respiratory ATP production

[Growth in oxygen](../data/traits/environment/aerobic.yaml) includes two distinct cases. The [genome study of Micrococcus luteus](https://pubmed.ncbi.nlm.nih.gov/19948807/) calls it an obligate aerobe. [Escherichia coli](https://pubmed.ncbi.nlm.nih.gov/7747938/) can grow by aerobic respiration and can also grow without oxygen. The [earlier chapter citation](https://pubmed.ncbi.nlm.nih.gov/21413255/) reserves the term aerobes for organisms that require oxygen. Its respiratory description remains useful, but the additional restriction would exclude the second example.

## The growth comparison

[Gonzalez and colleagues](https://doi.org/10.1016/j.ymben.2016.11.003) report these results for *E. coli* in Table 1. The Methods give the name BW21135. The strain spelling is preserved here without assigning a different stock.

| Substrate | Growth with oxygen (h⁻¹) | Growth without oxygen (h⁻¹) | Biomass with oxygen (g dry weight/g) | Biomass without oxygen (g dry weight/g) |
| --- | ---: | ---: | ---: | ---: |
| Glucose | 0.70 ± 0.01 | 0.33 ± 0.02 | 0.44 ± 0.02 | 0.14 ± 0.01 |
| Xylose | 0.50 ± 0.02 | 0.13 ± 0.02 | 0.35 ± 0.03 | 0.08 ± 0.01 |

The ratios of the reported growth rates with and without oxygen are about 2.12 for glucose and 3.85 for xylose. These are descriptive ratios of the point estimates. The authors used pH control for the anaerobic comparison. The growth observations establish the phenotype but cannot identify a specific terminal oxidase.

The same paper estimated oxygen consumption from fluxes. It also estimated the contribution of oxidative phosphorylation to ATP production. With an assumed P/O ratio of 2.0, the respiratory shares were 68% on glucose and 70% on xylose. With a ratio of 1.5 they fell to 61% and 63%. Both calculations use the same cultures.

## What the respiratory measurements add

[Edwards and colleagues](https://doi.org/10.1111/j.1365-2958.2006.05411.x) measured oxygen consumption and the change in membrane potential after exposure to air. In Table 1, BT3401 and BT3403 both express Tsr and NDH-2. The table lists cytochrome bd for the first strain and bo for the second. Their H⁺ per electron ratios were 1.46 ± 0.18 and 2.33 ± 0.50. Their corresponding changes in membrane potential were −23.2 ± 8.2 and −42.9 ± 9.3 mV. The authors report similar respiration rates across the comparison. Membrane potential contributes to the proton motive force alongside the difference in proton concentration. The electrical response alone cannot give a growth rate or ATP yield.

An [oxidase comparison](https://pubmed.ncbi.nlm.nih.gov/38279276/) and the [bo₃ activity definition](https://www.ebi.ac.uk/QuickGO/term/GO:0009486) support oxygen reduction to water. [Meyrat and colleagues](https://doi.org/10.1038/s41598-019-38564-0) coupled quinol oxidation to ATP production in inverted membranes. Inhibiting the oxidase stopped ATP generation. Disrupting proton coupling reduced synthesis to less than 10% in that assay. [Deutschmann and colleagues](https://doi.org/10.1021/acssynbio.4c00487) also detected ATP production in liposomes with a respiratory chain. The two preparations used different quinone systems.

The [structural study](https://doi.org/10.7554/eLife.21598) places a catalytic site at the interface of the alpha and beta subunits. [AtpD](https://www.uniprot.org/uniprotkb/P0ABB4/entry) identifies the beta chain in K-12, a strain within the species used for the growth example. The structure study used modified protein. The current reference cannot certify a particular construct or culture.

## The link to growth

[Martinez and colleagues](https://doi.org/10.1073/pnas.0611470104) report inhibition of aerobic growth on succinate under conditions that interfere with proton coupling or ATP synthase. They also report an ATP gain with succinate in the dark without showing those data. Their Figure 3 examines light-driven ATP synthesis. Treating that figure as a growth curve would confuse two different observations. The [respiration record](../data/traits/metabolism/aerobic_respiration.yaml) describes the coupled reactions in greater chemical detail.

The [earlier synthesis](traits/environment/aerobic-deep-research-falcon.md) distinguishes oxygen tolerance from respiratory use of oxygen. Evidence for oxidative stress or its control would address a different part of the response. The [source inventory](aerobic-growth-coupling-sources-2026-12-28.json) accounts for all eleven prior edges, including seven missing excerpts and one noncontiguous quotation, and the earlier citations and examples.
