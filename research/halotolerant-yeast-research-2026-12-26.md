# How does glycerol synthesis contribute to growth in salt?

The [halotolerance record](../data/traits/environment/halotolerant.yaml) asks whether an organism grows at elevated salinity and can also grow without a high salt requirement. The distinction matters when reading a growth curve. A [comparison of fungi](https://doi.org/10.3390/genes10050381) describes organisms that tolerate high salinity even though they grow best in the absence of salt.

## What did the yeast study measure?

[Stratford and colleagues](https://doi.org/10.3389/fmicb.2018.03238) compared budding yeast strain BY4741 with a derivative lacking Gpd1. The left panel of Figure 6A shows colony formation across NaCl concentrations, relative to a control without added NaCl. At the high end, some cells of the parent strain still formed colonies where the comparison strain no longer did.

[Supplementary Table S2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333755/#SM2) reports glycerol per cell in separate cultures. The investigators give means and standard deviations from duplicate cultures.

| NaCl comparison | Parent strain | Strain lacking Gpd1 |
| --- | ---: | ---: |
| No added salt | 1.57 ± 0.17 | 1.51 ± 0.19 |
| Intermediate salt | 6.44 ± 0.97 | 3.32 ± 0.08 |
| Highest salt | 35.99 ± 27.47 | No value reported |

The units are pmol per cell as printed. The blank cells supply no estimate. These measurements support a contribution from glycerol production to sustained growth. They cannot establish how much glycerol any one cell contained before it formed a colony.

Figure 7 asks whether cells retained the ability to form colonies after brief exposure. The authors did not find the same dependence on Gpd1 for that outcome. The exposure medium also differed between the assays, so the study cannot attribute the contrast to time alone. The glucose arm of Figure 6A informs the separate [osmotic tolerance record](../data/traits/other/osmotic_tolerance.yaml).

## Which protein and which strain?

[Albertyn and colleagues](https://doi.org/10.1128/mcb.14.6.4135-4144.1994) identify the product of GPD1 and report less glycerol in yeast lacking that enzyme. Gpd1 supplies glycerol 3-phosphate, an intermediate in glycerol synthesis. The [reviewed entry for Q00055](https://www.uniprot.org/uniprotkb/Q00055/entry) names YDL022W, the same locus that Stratford and colleagues identify in the Methods. The sequence represents S288c. The growth comparison used BY4741.

[NCYC 87](https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-87) is a separate distillery isolate. Table S1 on page 9 lists an NaCl minimum inhibitory concentration of 2.4 M for NCYC 87 and 2.3 M for BY4741. These values identify the first tested concentrations at which the authors detected no growth. The table specifies two weeks and the main broth Methods specify 28 days. Neither value supplies a precise upper growth limit.

## Why change the bacterial example?

The [review cited for Halobacillus halophilus](https://pubmed.ncbi.nlm.nih.gov/18442383/) describes a moderate halophile. An [earlier study](https://doi.org/10.1128/AEM.64.10.3813-3817.1998) measured how growth depended on external chloride and examined alternative anions. Neither abstract establishes both parts of the definition. The record retains this comparison in a discussion and uses the yeast study as its example.

The [broader review](https://doi.org/10.1093/femsre/fuy009) describes organic solutes in several groups of microbes. The old overview remains separate from the yeast mechanism. The [source inventory](halotolerant-yeast-sources-2026-12-26.json) links the observations to their articles and distinguishes the figures and supplements from independent studies.
