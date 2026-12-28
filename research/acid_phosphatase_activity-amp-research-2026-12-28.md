# Which AMP bond does AphA hydrolyze?

The class B acid phosphatase from *Escherichia coli* K-12 hydrolyzes both 3′-AMP and 5′-AMP. [Passariello et al.](https://doi.org/10.1016/j.bbapap.2005.08.028) tested each isomer separately. The [graph](../data/traits/physiology/acid_phosphatase_activity.yaml) gives each its own reaction so that the inputs identify the position of the phosphate. Neither reaction requires the other isomer.

## What identifies the reaction?

In Table 2 the authors report adenosine and inorganic phosphate for 5′-AMP at 0.5 and 5 mM and for 3′-AMP at 5 mM. Section 2.2.2 describes how they checked the identity of the nucleoside by chromatography with added standards and a blank at time zero. Section 2.3 describes a separate assay for released phosphate. Neither measurement determines the protonation state of the phosphate.

| Phosphate position | Reference input | Activity represented in the graph | Products in both reactions |
| --- | --- | --- | --- |
| 5′ | [CHEBI:456215](https://www.ebi.ac.uk/chebi/CHEBI:456215) | [GO:0008253](https://amigo.geneontology.org/amigo/term/GO:0008253) | Adenosine and hydrogenphosphate |
| 3′ | [CHEBI:60880](https://www.ebi.ac.uk/chebi/CHEBI:60880) | [GO:0008254](https://amigo.geneontology.org/amigo/term/GO:0008254) | Adenosine and hydrogenphosphate |

Each AMP dianion has formula C₁₀H₁₂N₅O₇P²⁻. Adding one water molecule balances adenosine and HPO₄²⁻. This balance checks the composition but cannot distinguish the two isomers. Their different structures and the identities of the substrates in the table establish the distinction. Water consumption follows from hydrolysis.

Under the conditions in section 3.2, the authors did not detect a nucleotide with phosphate at another position. They observed transfer **to** adenosine in separate tests with a phosphate donor in Table 3. The transfer experiment cannot show interconversion of the two inputs in Table 2. Table 1 also distinguishes linear AMP from cyclic AMP, for which the authors detected no hydrolysis under their test conditions.

## Which rates can be compared?

| Substrate | Table 1 turnover (s⁻¹) | Table 1 concentration (µM) | Quotient of displayed values (M⁻¹ s⁻¹) | Efficiency in the archived table (M⁻¹ s⁻¹) |
| --- | ---: | ---: | ---: | ---: |
| 5′-AMP | 23 | 3.0 | 7.67 × 10⁶ | 7.6 × 10⁶ |
| 3′-AMP | 33 | 0.9 | 3.67 × 10⁷ | 4.1 × 10⁷ |

Both concentrations lie below the authors’ 80 µM cutoff. For these entries the table gives inhibition constants from competition with p-nitrophenyl phosphate in the Michaelis constant column. The 3′-AMP quotient differs from the displayed efficiency. The archived extraction cannot establish whether the difference arose in the analysis, the printed table or the extraction.

At 5 mM substrate, Table 2 gives activities of 3.9 and 23.4 µmol of product per minute per nmol of enzyme for 5′-AMP and 3′-AMP, respectively. Converting the units alone gives 65 and 390 s⁻¹. Section 2.3 counts enzyme monomers for the kinetic assays. Table 2 leaves the counting convention unclear. The tables describe different measurements and give different ratios. Both report means of three independent measurements. The paper does not identify three independent cultures for these comparisons. The graph makes no numerical claim about relative efficiency.

## Which organism and which reporter?

[Thaller et al.](https://doi.org/10.1111/j.1574-6968.1997.tb10192.x) identify the gene in MG1655. The pinned taxonomy places that substrain under *E. coli* K-12. The [P0AE22](https://www.uniprot.org/uniprotkb/P0AE22/entry) record identifies K-12 MG1655 in the strain comments for both publications. DH5α was the expression host in the later study. Neither the purified enzyme nor the reference sequence measures nucleotide use by growing cells.

[Mekonnen et al.](https://doi.org/10.1155/2021/8888641) describe positive results for both acid phosphatase and the AS-BI test in three soil isolates. Table 2 preserves a difference in strength. Isolates 3, 7 and 11 each have a plus for acid phosphatase and a W for the row printed as *Naphtanol-AS-BI_phosphohydrolase*. The table defines W as weakly positive. These are results from a selected panel. They cannot identify AphA as the enzyme responsible for either signal. Passariello et al. used p-nitrophenyl phosphate for the competition assay. That result leaves the [Naphthol AS-BI reaction](../data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml) open.

The [source inventory](acid_phosphatase_activity-amp-sources-2026-12-28.json) identifies the archived article extraction, the indexed 1997 abstract, the soil study in XML, the protein record and the two ontology releases. The two overlapping text responses represent one paper. The original pages and raw measurements of the 2006 study were unavailable locally.
