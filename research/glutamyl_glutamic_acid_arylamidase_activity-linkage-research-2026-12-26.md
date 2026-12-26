# Which bond does the Glu-Glu test identify?

The [trait record](../data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml) describes a positive reaction with a Glu-Glu arylamide. The historical panel lists a separate test for gamma-glutamyl transfer. The distinction matters because the two substrates differ in both the number of residues and the position of the bond to the reporter.

## Three substrates in the same table

[Van Winkelhoff and colleagues](https://doi.org/10.1007/BF00429320) identify the substrates in Table 2 on page 166. The original image resolves the Greek letters that the text extraction misreads.

| Row | Substrate as interpreted from the table | What the name specifies |
| --- | --- | --- |
| 36 | Gamma-glutamyl beta-naphthylamide | A single glutamate carries the reporter at its side-chain carboxyl. |
| 39 | Alpha-glutamyl histidine beta-naphthylamide | The first glutamate uses its alpha carboxyl to join histidine. |
| 57 | Glutamyl glutamic acid beta-naphthylamide | Two glutamates are named. The authors do not specify the linkage between them. |

In [CHEBI:90727](https://www.ebi.ac.uk/chebi/CHEBI:90727), the peptide bond joins the alpha carboxyl of the first glutamate to the amino group of the second. Both side chains retain free carboxyls. The terminal carboxyl of the second glutamate carries the reporter. The name beta-naphthylamine identifies [2-naphthylamine](https://www.ebi.ac.uk/chebi/CHEBI:27878). It says nothing about the bond between the glutamates. The archived registry entry and ontology release 254 agree on the reference structure. Neither identifies the material in row 57.

## What the scores establish

Table 4 on page 168 reports results for substrate 57 in its penultimate column. The legend applies each of the three observed symbols to all members of the corresponding group.

| Score | Printed group sizes | Isolates |
| --- | --- | ---: |
| Strong positive | 1 + 8 + 1 + 6 + 4 + 1 + 2 | 23 |
| Weak positive | 6 + 14 | 20 |
| Negative | 10 | 10 |
| Total | Ten groups | 53 |

These sums use the rows that appear in the table. Column 36 is absent. Footnote b says that omitted tests were uniform across the strains and allows either sign. Assigning a negative result to 36 would go beyond the table. The later [diagnostic panel](https://doi.org/10.1099/ijsem.0.006017) supports the existing example in the trait record. It provides no basis for carrying the historical substrate identity across panels.

## What was tested with Ggt?

[Suzuki and colleagues](https://pubmed.ncbi.nlm.nih.gov/2877974/) report two donors for transfer by *Escherichia coli* K-12 Ggt. Glutathione has a gamma-glutamyl bond. Gamma-glutamyl-p-nitroanilide contains one glutamate and a different reporter. [Okada and colleagues](https://pubmed.ncbi.nlm.nih.gov/16618936/) observed a gamma-glutamyl intermediate with glutathione. [UniProtKB P18956](https://www.uniprot.org/uniprotkb/P18956/entry) cites both papers.

These results leave the catalyst for row 57 unresolved. Color release alone would be compatible with either release of the intact dipeptide or removal of the first residue before the chromophore is released. Identifying the coproduct would distinguish those interpretations. The [source inventory](glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json) records the underlying counts and the scope of the checks.
