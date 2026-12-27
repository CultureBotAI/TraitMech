# What do the yeast Sga1 annotations tell us about glycogen breakdown?

Cells with impaired autophagy lost glycogen stores. Cells lacking the enzyme Sga1 retained more glycogen very late in stationary phase. [Wang et al.](https://doi.org/10.1128/MCB.21.17.5742-5752.2001) proposed that different enzymes might act on separate pools of glycogen. The two observations leave open which pool reached the vacuole and where the cells consumed it.

## Four annotations trace back to three studies

The [Sga1 reference for yeast strain S288c](https://www.uniprot.org/uniprotkb/P08019/entry) uses the name SGA1, the synonym SGA and the locus YIL099W. Its Gene Ontology cross-references identify the papers behind the Saccharomyces Genome Database annotations.

| Annotation | Evidence | What the study measured |
| --- | --- | --- |
| [Glucan 1,4-alpha-glucosidase activity](https://amigo.geneontology.org/amigo/term/GO:0004339) | Direct assay | [Pugh et al.](https://pubmed.ncbi.nlm.nih.gov/2493265/) measured activity on glycogen in an enzyme preparation from sporulating cells. |
| [Fungal vacuole](https://amigo.geneontology.org/amigo/term/GO:0000324) | Direct assay | The same study measured the distribution of activity among fractions of vegetatively growing cells. Activity was enriched with vacuolar enzymes. |
| [Prospore membrane](https://amigo.geneontology.org/amigo/term/GO:0005628) | High-throughput direct assay | [Lam et al.](https://doi.org/10.1128/EC.00333-13) examined protein localization during sporulation. |
| [Glycogen catabolism](https://amigo.geneontology.org/amigo/term/GO:0005980) | Mutant phenotype | [Wang et al.](https://pubmed.ncbi.nlm.nih.gov/11486014/) reported the late difference in glycogen stores. |

The two assays in Pugh et al. concern different cell states. Combining them would assign the reaction to a compartment during sporulation without observing it there. The process annotation also leaves the route open. [Glycophagy](https://amigo.geneontology.org/amigo/term/GO:0061723) is a narrower term that requires selective degradation by macroautophagy.

## Can the citation identify the green signal?

Both Sga1 and [Sec3](https://www.uniprot.org/uniprotkb/P33332/entry) have the same annotation for the prospore membrane. Both cite Lam et al. with the same evidence code. Neither entry names a figure panel.

In [Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e982/3957589/4835e2a34f55/zek9990942400001.jpg), panels A–C illustrate the membrane and panels S–U illustrate the cytosol of the developing spore. The column headings identify RFP-Spo20 and a green fusion protein. The image alone leaves the identity of that fusion open. The comparison with Sec3 tests the specificity of the citation. It provides no evidence that Sec3 acts on glycogen.

[Isoda et al.](https://doi.org/10.1016/j.isci.2024.109810) used the SEY6210/SEY6211 background to study sporulation. They found glycogen in vacuolar fluid and inside intact autophagic bodies. Their whole-cell measurements are consistent with storage. The [trait](../data/traits/physiology/autophagic_glycogen_degradation.yaml) requires evidence of breakdown after delivery. The [source inventory](autophagic_glycogen_degradation-sga1-sources-2026-12-27.json) distinguishes the six archived sources, the assays and the limits of this comparison.
