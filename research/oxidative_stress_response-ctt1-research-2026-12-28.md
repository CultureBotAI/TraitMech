# When does catalase T contribute to the yeast peroxide response?

[Martins and English](https://pubmed.ncbi.nlm.nih.gov/24563848/) compared two measurements in budding yeast. One measured catalase activity. The other measured cell viability after exposure to hydrogen peroxide. The distinction matters because a change in protein abundance alone cannot establish either outcome.

| Comparison | Enzyme activity | Cell response |
| --- | --- | --- |
| Nutrient-rich medium | Activity attributable to catalase T increased. The authors did not find the same induction for catalase A. | Cells lacking catalase T were more sensitive than the parent and cells lacking catalase A. |
| Buffer | The authors report suppression of the activity response. | All three groups had similar sensitivity. |

These results support the conditional mechanism in the [oxidative stress response record](../data/traits/physiology/oxidative_stress_response.yaml). They leave open why the activity differs between the two media. The protein abundance estimate at the start of the abstract describes an earlier observation.

## Which catalase?

[Zimniak and colleagues](https://pubmed.ncbi.nlm.nih.gov/795666/) distinguished two proteins during adaptation to oxygen. [Hartig and Ruis](https://pubmed.ncbi.nlm.nih.gov/3536508/) identified the structural gene for catalase T as CTT1 and reported a product of 562 amino acids. [UniProtKB P06115](https://www.uniprot.org/uniprotkb/P06115/entry) gives that gene symbol, the locus YGR088W and the same length for S288c. The entry cites the sequence study. The opening comparison in the 2014 abstract spells the gene CCT1, while the later comparisons use ctt1. The sequence study resolves the name. It leaves the strain in the peroxide experiment unspecified.

The entry assigns a direct assay code to catalase activity and an ancestry inference code to the two process annotations. A sequence rule supplies the net equation. The [reaction study](https://pubmed.ncbi.nlm.nih.gov/19653683/) describes the same chemistry. It modeled other enzymes and cannot establish the intracellular reaction rate in this yeast comparison.

## Which source contains the earlier excerpt?

The archived [NCBI domain description](https://www.ncbi.nlm.nih.gov/Structure/cdd/smart01060) contains the exact wording about water, molecular oxygen and protection. A search of the [review abstract](https://pubmed.ncbi.nlm.nih.gov/14745498/) found no match. That abstract discusses variation in the regulation of microbial catalases. The revised record cites each source for the statement it supports.

The [source inventory](oxidative_stress_response-ctt1-sources-2026-12-28.json) identifies the extracts and their limits. The earlier bacterial graph retains its five edges. This assessment did not recheck their supporting papers.
