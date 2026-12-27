# Which yeast reactions support the Q08225 annotation?

The direct assay annotation for [Q08225](https://rest.uniprot.org/uniprotkb/Q08225.json) names a dipeptidyl-peptidase function. It does not name the Leu-Gly reporter. The evidence attached to GO:0008239 identifies [PMID 19825391](https://pubmed.ncbi.nlm.nih.gov/19825391/). That is also the paper cited by four reaction rows on the [yeast BRENDA page](https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4). Counting those rows and the annotation as independent studies would overstate the evidence.

| BRENDA reference | PubMed ID | Protein on the reaction rows | Dipeptides on the 2-naphthylamide reporters |
| --- | --- | --- | --- |
| 707596 | 19825391 | Q08225 | Ala-Ala, Ala-Phe, Arg-Arg, His-Ser |
| 732012 | 24136327 | Q08225 | Ala-Ala, Arg-Arg, both with explicit L stereochemistry |
| 586911 | 2186875 | Unspecified | Ala-Ala, Ala-Arg, Arg-Arg, Leu-Gly, Lys-Ala |

These are the eleven substrate and product rows in the archived view. The first two assignments come from the database. The full texts of those two papers were unavailable for this comparison.

## How much of the original table survives in the database?

[Watanabe et al.](https://doi.org/10.1248/cpb.38.246) give ten readings in Table III. BRENDA lists five under reference 586911. The five omitted reporters are informative. Gly-Gly, Gly-Phe, Gly-Pro and Cbz-Arg-Arg each gave zero. **Ser-Tyr gave 0.02** on the scale where Arg-Arg was 100. A missing row can therefore conceal a low positive reading or a zero. The missing Leu-Gly row for Q08225 gives no basis for declaring that the protein cannot act on this substrate.

## Which measurements can be compared?

The [dissertation](https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf) lists Gly-Phe among the materials on page 24. The specificity results on page 71 give four values for tagged yeast DPP III. They concern exactly the four reporters indexed under 707596. A reagent listing alone cannot extend that comparison to a fifth measured activity.

The dissertation distinguishes the untagged enzyme from the tagged enzyme in Table 4.2. Its wild-type control in Table 4.5 and the wild-type row of [Table 2 in the 2012 paper](https://doi.org/10.5562/cca2107) both concern Arg-Arg. Both give a Michaelis constant of 15.18 ± 3.03 µM. Dividing the paper’s turnover number of 14.916 ± 3.36 per minute by 60 gives 0.2486 ± 0.056 per second, matching Table 4.5. The numerical agreement cannot establish whether the observations are independent. Neither value measures Leu-Gly turnover.

The [trait record](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) keeps the IFO 1466 measurement separate from the BY4741 study and the S288c reference sequence. Assigning a protein requires a direct link between an identified enzyme and turnover of the Leu-Gly reporter. The [first products](./leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md) would also distinguish the two proposed cleavage orders. The [source inventory](leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json) records the evidence links and the full comparison.
