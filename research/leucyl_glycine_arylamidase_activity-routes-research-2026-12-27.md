# Which bond breaks first in the yeast Leu-Gly assay?

[Watanabe et al. (1990)](https://doi.org/10.1248/cpb.38.246) reported activity on a Leu-Gly reporter in a partially purified preparation from *Saccharomyces cerevisiae* IFO 1466. Their paper explains why release of the dye precursor alone cannot establish which bond broke first. The authors found evidence for two routes when they studied a different substrate in the same yeast extract.

## What the Arg-Arg comparison shows

Pages 246–247 give specific activities in the soluble fraction. The percentages below compare the two measurements for each substrate. Table III uses a different denominator.

| Reporter | Without bestatin (nmol/min/mg) | With bestatin (nmol/min/mg) | Activity remaining |
| --- | ---: | ---: | ---: |
| Arg | 22.6 | 0.14 | 0.62% |
| Arg-Arg | 1.94 | 1.02 | 52.58% |

The authors interpreted the contrast as evidence for sequential cleavage by an aminopeptidase and direct release of a dipeptide. Figure 1 separates the peaks. Its filled circles represent Arg-Arg turnover with bestatin. Open circles represent Arg turnover without it. The curves differ in both substrate and inhibitor exposure. Their heights cannot be used to estimate the contribution of each route.

In Table I the final preparation retained 0.28 of the starting 1.50 µmol/min on Arg-Arg, a yield of 18.7%. The final Arg value is printed as 0.000. The authors report detecting intact Arg-Arg by chromatography. They did not show the chromatogram. The preparation remained partially purified.

In Table III, Arg-Arg sets the scale at 100, Leu-Gly gives 30.8 and Gly-Gly gives zero. Gly-Gly still contains a peptide bond. It differs from the single glycine reporter that could occur during stepwise turnover of Leu-Gly. The paper gives no product identification for the Leu-Gly row.

## Two possible first products

For the chemical comparison, take [L-leucylglycine 2-naphthylamide](https://www.ebi.ac.uk/chebi/CHEBI:90741) as the starting material. The table lists possible hydrolysis reactions. Each row consumes one water molecule. The [source inventory](leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json) records the neutral molecular formulas and the atom counts for each balance.

| First bond cleaved | First products | What could happen next |
| --- | --- | --- |
| Between glycine and the reporter | Leu-Gly (CHEBI:74534) and 2-naphthylamine (CHEBI:27878) | Hydrolysis of free Leu-Gly could release leucine and glycine. |
| Between leucine and glycine | L-leucine (CHEBI:15603) and glycine 2-naphthylamide (CHEBI:90347) | Hydrolysis of the remaining arylamide could release glycine and 2-naphthylamine. |

Both first reactions balance at C18H25N3O3. After both bonds have been cleaved, either order yields leucine, glycine and 2-naphthylamine with the same net consumption of two waters. Even identifying all three final products would leave the order uncertain. Evidence for an early intermediate or an intact dipeptide would distinguish the routes. Neither complete hydrolysis nor the occurrence of either intermediate follows from the color reading.

## Which terms apply?

[MicrO](https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl) gives the Leu-Gly assay (MICRO:0000808) and the glycine assay (MICRO:0000812) separate substrates, CHEBI:90741 and CHEBI:90347. Both assays point to the same product class, N-(2-naphthyl)carboxamide (CHEBI:88330). ChEBI places **both substrates** in that class. This restriction cannot establish which product appeared. The free amine has a different identity.

MicrO places the Leu-Gly function (MICRO:0000330) under aminopeptidase activity. The [GO definition](https://amigo.geneontology.org/amigo/term/GO:0004177) concerns removal of one N-terminal residue from a polypeptide. [Dipeptidyl-peptidase activity](https://amigo.geneontology.org/amigo/term/GO:0008239) concerns release of a pair of residues. [Dipeptidase activity](https://amigo.geneontology.org/amigo/term/GO:0016805) could describe subsequent cleavage of the free dipeptide. These distinctions help interpret the possible reactions. None assigns the yeast reporter to an enzyme.

## Consequence for the graph

[Q08225](https://www.uniprot.org/uniprotkb/Q08225/entry) is a reviewed S288c entry with a direct assay annotation for GO:0008239 and a structure link to 3CSK. The [BY4741 study](https://doi.org/10.5562/cca2107) names YOL057W and reports Arg-Arg kinetics. Neither source identifies the catalyst of Leu-Gly hydrolysis in IFO 1466. The [existing glycine graph](../data/traits/physiology/glycine_arylamidase_activity.yaml) describes PepN acting on glycine p-nitroanilide. Its product is 4-nitroaniline. Transferring that graph to the proposed second step would change the reporter and the organism.

The [Leu-Gly record](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) therefore retains the four documented examples and leaves the protein and cleavage order open. The [previous reporter comparison](leucyl_glycine_arylamidase_activity-reporter-research-2026-12-26.md) explains why a database page heading cannot supply the missing sequence assignment.
