# Which organism supplied the enzyme that cleaved cystinyl-pNA?

*Streptomyces septatus* TH-2 supplied the aminopeptidase SSAP. The [cystine arylamidase record](../data/traits/physiology/cystine_arylamidase_activity.yaml) now includes TH-2 as a biochemical example. The measurement applies to purified enzyme. Whether intact TH-2 cells give a positive result in the API ZYM test remains open.

## Two observations connect the strain to the reaction

| Question | Evidence |
| --- | --- |
| Does TH-2 make this enzyme? | [Arima et al. (2004)](https://pubmed.ncbi.nlm.nih.gov/15063790/) identify SSAP as an enzyme secreted by TH-2. Their abstract discusses the lysine reporter and distinguishes SSAP from a related enzyme in *S. griseus*. |
| Does the wild-type enzyme cleave the cystinyl reporter? | [Arima et al. (2006)](https://doi.org/10.1128/AEM.01460-06) identify the same source strain and cite the 2004 study. They measured activity after purifying recombinant SSAP produced in *Escherichia coli*. Table 2 has a wild-type row for cystinyl-pNA. In Table 3 that preparation released 6.2 ± 0.2 µmol of p-nitroaniline per minute per mg. |

The [2006 abstract](https://pubmed.ncbi.nlm.nih.gov/17028223/) highlights changes in substrate preference among variants. The wild-type rows establish the activity relevant here. The table check used text extracted from the publisher page. The [earlier comparison](cystine_arylamidase_activity-ssap-research-2026-12-27.md) explains how the reporter differs from the substrate in the diagnostic kit.

The [valine](../data/traits/physiology/valine_arylamidase_activity.yaml) and [pyrrolidonyl](../data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml) records also distinguish the organism that supplied the enzyme from the organism used to produce it for testing. The evidence for TH-2 includes a separate report of natural secretion. [NCBI Taxonomy](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=156648) identifies the species. The strain name comes from the papers.

## What the sequence record can establish

[UniProtKB Q75V72](https://www.uniprot.org/uniprotkb/Q75V72/entry) gives TH-2 in the strain comment attached to the nucleotide sequence citation. That citation points to the 2004 paper. The signal peptide and chain annotations both cite SignalP. The predicted boundary cannot establish the exact ends of the protein that the authors assayed.

The [source inventory](cystine_arylamidase_activity-source-sources-2026-12-27.json) compares two checks of the same protein candidate. Adding the source species changes the number of matching taxa from zero to one. In both checks the candidate fails the protein requirement. The archived entry is unreviewed and has no proteome or experimental structure link. The record therefore leaves the causal graph open.
