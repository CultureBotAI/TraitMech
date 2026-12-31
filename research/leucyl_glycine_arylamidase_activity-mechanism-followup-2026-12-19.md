# What links the two yeast peptidase studies?

[Watanabe and colleagues (1990)](https://doi.org/10.1248/cpb.38.246) measured hydrolysis of a Leu-Gly naphthylamide reporter in a partially purified preparation from *Saccharomyces cerevisiae* IFO 1466. Table III on page 247 gives **30.8%** relative to the Arg-Arg reporter. The product check described in the left column concerns Arg-Arg. It leaves open whether the Leu-Gly assay released the intact dipeptide.

## Which substrates overlap?

[Jajčanin Jozić’s dissertation](https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf) identifies the yeast DPP III gene as *YOL057W*. The specificity results on printed page 71 cover four reporters. Only two appear in both comparisons.

| Reporter | Watanabe et al., Table III | Jajčanin Jozić, page 71 |
| --- | ---: | ---: |
| Arg-Arg | 100% | 100% |
| Ala-Ala | 45.2% | About 67% |
| Leu-Gly | 30.8% | Unreported |

Each column uses its own Arg-Arg measurement as the denominator. The other two reporters in the dissertation were Ala-Phe and His-Ser. The discussion on page 94 cites Watanabe when comparing the preference for Arg-Arg over Ala-Ala. That agreement in rank cannot identify the enzyme that turned over the Leu-Gly reporter.

## What can be assigned to a protein?

[UniProt Q08225](https://www.uniprot.org/uniprotkb/Q08225/entry) identifies the *YOL057W* product in reference strain S288c. The [earlier assessment](leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md) explains why that reference sequence cannot be assigned to the IFO 1466 preparation from its enzyme name alone.

The [BRENDA entry for yeast DPP III](https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4) includes Q08225 in its page title. The individual reaction rows distinguish the evidence. The Leu-Gly row cites Watanabe (reference 586911) and shows a dash in the UniProt column. The six rows that name Q08225 cite references 707596 and 732012 and cover other reporters. The Leu-Gly row lists the expected products, but the database entry supplies no independent product measurement.

The [trait](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) has direct activity evidence. Attribution to an identified protein remains open. A missing value in the dissertation gives no information about whether that enzyme could act on the reporter.

The [source assessment](leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.json) records the measurements, identifiers and limits of each source.
