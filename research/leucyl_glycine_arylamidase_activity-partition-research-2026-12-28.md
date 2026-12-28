# Can a mixture of Leu-Gly products identify the first cut?

**An intermediate can show that one route occurred. It cannot by itself show that every molecule followed that route.** This distinction matters when assessing a possible mechanism for [leucyl glycine arylamidase activity](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml).

[Watanabe et al.](https://doi.org/10.1248/cpb.38.246) report relative activity of 30.8 for Leu-Gly on a scale where Arg-Arg is 100 (p. 247, Table III). The product analysis in the left column concerns Arg-Arg. The table gives neither a percentage of Leu-Gly molecules processed nor a breakdown by route.

## Two routes can operate in the same sample

Take [L-leucylglycine 2-naphthylamide](https://www.ebi.ac.uk/chebi/CHEBI:90741) and water as the only starting materials. Suppose that only the following irreversible cuts occur and that all products remain in the sample. Each cut consumes one water molecule. The [structure checks](leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json) match each pair of products to the two fragments of the substrate after hydrolysis, including the configuration at leucine. These are chemical possibilities.

| Step | Bond cleaved | Products |
| --- | --- | --- |
| D1 | Reporter linkage in the starting material | Leu-Gly and 2-naphthylamine |
| D2 | Peptide bond in free Leu-Gly | Leucine and glycine |
| S1 | Peptide bond in the starting material | Leucine and glycine 2-naphthylamide |
| S2 | Reporter linkage in glycine 2-naphthylamide | Glycine and 2-naphthylamine |

For example, start with four reporter molecules. Suppose one remains intact and the sample contains one molecule each of Leu-Gly, glycine 2-naphthylamide and free glycine. Two different sets of reaction counts give **all** of those quantities, two molecules each of free leucine and 2-naphthylamine and the same consumption of four waters.

| Which route went to completion on one molecule? | D1 | D2 | S1 | S2 |
| --- | ---: | ---: | ---: | ---: |
| Reporter linkage cleaved first | 2 | 1 | 1 | 0 |
| Peptide bond cleaved first | 1 | 0 | 2 | 1 |

The counts illustrate the ambiguity. They are independent of the measured activity in yeast.

## What one measurement can establish

Let **x** be the amount of free Leu-Gly, **y** the amount of glycine 2-naphthylamide and **z** the amount of free glycine, all in the same molar units. Only D2 and S2 release free glycine. If D2 supplied an amount **k**, S2 supplied **z − k**. The amounts that took the first steps were therefore **x + k** through D1 and **y + z − k** through S1. Any **k** from zero to **z** satisfies these balances.

The amount that took D1 lies between **x** and **x + z**. Measuring the amine (**x + z**) and free leucine (**y + z**) adds checks on the model, but cannot narrow that interval. It collapses when no free glycine has formed. Even if only one intermediate remains, the other may already have been consumed. Other sources or losses of these compounds would invalidate the calculation.

## Do annotated reactions settle the choice?

[Rhea 84791](https://www.rhea-db.org/rhea/84791) describes removal of an N-terminal leucine from a peptide. Its generic participants specify reactive groups and leave the remaining chain open. They identify neither the starting reporter nor the glycine arylamide in S1. [Rhea 48940](https://www.rhea-db.org/rhea/48940) describes hydrolysis of a dipeptide with a free carboxylate. That end is attached to the reporter in the starting material. The reaction resembles D2 but does not identify Leu-Gly as a measured substrate.

The Rhea 142 search recovered the zwitterions of leucine and glycine. It found no specific entry for the starting reporter, either intermediate or the released amine among the checked identifiers and names. A missing entry gives no evidence against turnover. The [S288c protein Q08225](https://www.uniprot.org/uniprotkb/Q08225/entry) has a general annotation for dipeptidyl 2-naphthylamides. The [yeast evidence](leucyl_glycine_arylamidase_activity-yeast-research-2026-12-27.md) still leaves the catalyst in the IFO 1466 preparation open.

A graph for a single route needs evidence linking an identified microbial protein to turnover of this reporter and identifying the relevant first products. That finding could support one route without assigning the rest of a mixture to it.
