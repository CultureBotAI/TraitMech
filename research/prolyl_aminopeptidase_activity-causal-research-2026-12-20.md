# Which peptides release proline through prolyl aminopeptidase activity?

The order of the first two amino acids matters. In [Debaryomyces hansenii](https://pmc.ncbi.nlm.nih.gov/articles/PMC152443/), the enzyme acted on Pro–Gly and Pro–Leu. Reversing each pair put proline at the other end, and neither reversed peptide was cleaved. The authors describe release of the first residue as free proline.

The [PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/12513999/) confirms the requirement for proline at the amino terminus. The specific pairs and the statement about the released residue come from indexed passages in the results and discussion. The retained extract contains those passages only.

## How long can the peptide be?

The studies give different answers for different enzymes.

- [Lactobacillus helveticus PepI](https://pubmed.ncbi.nlm.nih.gov/9004508/) cleaved only dipeptides and tripeptides beginning with proline among the peptides tested.
- The [Lactobacillus delbrueckii subsp. bulgaricus CNRZ 397 enzyme](https://pubmed.ncbi.nlm.nih.gov/8012576/) likewise acted on short peptides and failed to cleave the longer ones tested.
- The [Propionibacterium freudenreichii ATCC 9614 enzyme](https://pubmed.ncbi.nlm.nih.gov/10795576/) also cleaved two longer fragments beginning with proline. The longer peptides tested with proline in an internal position resisted cleavage.

The graph therefore specifies the position of proline on the peptide input. Each length preference belongs with the enzyme and substrates examined in that study.

## Why PepI has a separate protein node

[UniProt P52278](https://www.uniprot.org/uniprotkb/P52278/entry) links the *L. helveticus* study and the same nucleotide accession, Z56283. The entry lists *pip* as the gene name and *pepI* as a synonym. Its family, [IPR005945](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005945/), differs from [IPR005944](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005944/) on the original node. IPR005945 also includes amidases. The activity assignment rests on the experiment with purified PepI.

The [source manifest](prolyl_aminopeptidase_activity-causal-sources-2026-12-20.json) records the evidence for each step and the limits of the comparisons.
