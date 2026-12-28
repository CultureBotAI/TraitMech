# Do the host and the retained prey nucleus regulate each other?

In [Mesodinium chamaeleon](../data/traits/physiology/karyoklepty.yaml), the host macronucleus and a nucleus retained from its prey both contribute RNA. [Jacobs and colleagues](https://doi.org/10.1093/ismejo/wrag204) found that the share of RNA reads assigned to nitrogen metabolism varied in similar ways in the two compartments. They also highlighted DNA replication. A common response to feeding could produce either pattern.

## How many observations support each comparison?

The Methods describe RNA sequencing from three replicates per treatment. Five groups appear in the two plots in [Figure S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13592161/#supplementary-materials). Each plot shows three markers for the starved group, three each for days 1, 2 and 4 after feeding, and two for day 7. Figure S3 also shows two day 7 symbols. The plots leave open why that group has two visible observations.

Table S1 lists 117 correlations. I compared the spreadsheet with the table in the supplementary document. The pathway names and the counts of KEGG Orthology groups agreed in every row. I then calculated the two-sided Pearson p-value for each reported correlation, trying integer sample counts from 3 through 30.

Only **14 paired observations** reproduced all 117 p-values to within 0.00000005. The largest absolute difference was about 0.000000032 with 14 pairs and 0.020 with 15. This is a check on the reported statistics. It does not recover the individual pairs, establish that they were independent or identify the number of host cells.

## Which associations stand out?

| Pathway label in Table S1 | Correlation | Host groups | Prey groups |
| --- | ---: | ---: | ---: |
| Gap junction | 0.938 | 12 | 22 |
| Nitrogen metabolism | 0.925 | 6 | 11 |
| DNA replication | 0.888 | 21 | 27 |
| Pyruvate metabolism | −0.709 | 13 | 36 |
| Ribosome | −0.658 | 84 | 109 |

The last two columns count expressed KEGG Orthology groups. The highest positive correlation belongs to the category called *Gap junction*. That label describes an annotation group. Its presence in the table cannot establish that the ciliate formed a gap junction.

As a sensitivity check, I treated all 117 pathways as one family of comparisons. At a threshold of 0.05, 44 reported p-values fell below the threshold, 27 did so after Benjamini–Hochberg adjustment and 12 after Bonferroni adjustment. Nitrogen metabolism and DNA replication passed both adjustments. Pyruvate metabolism and ribosome passed only the first. These calculations use published summary values. They cannot correct for two compartments following the same feeding schedule.

The microscopy came from a separate experiment. Even close agreement in RNA abundance across samples cannot tell us which host cells used a particular prey nucleus, whether that nucleus replicated or how the host spared it during digestion. The [earlier assessment](karyoklepty-chamaeleon-research-2026-12-26.md) covers retention and the origin of the reads. The [source inventory](karyoklepty-correlations-sources-2026-12-28.json) records the table rows, calculations, figure identities and limits.
