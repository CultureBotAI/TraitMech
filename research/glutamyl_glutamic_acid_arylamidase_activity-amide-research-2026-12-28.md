# Which glutamyl amide would remain after the first cut?

For [L-glutamyl-L-glutamic acid 2-naphthylamide](https://www.ebi.ac.uk/chebi/CHEBI:90727), the answer depends on which bond breaks. The [previous assessment](glutamyl_glutamic_acid_arylamidase_activity-bonds-research-2026-12-27.md) calculated the composition of a possible single-residue product. The structure identifies which of two isomers would retain the original bond.

| First bond broken | Predicted products of one hydrolysis |
|---|---|
| Between the two glutamates | L-glutamic acid and [N-(alpha-L-glutamyl)-2-naphthylamine](https://www.ebi.ac.uk/chebi/CHEBI:90440) |
| Between the second glutamate and the aromatic amine | [Glu-Glu](https://www.ebi.ac.uk/chebi/CHEBI:5390) and [2-naphthylamine](https://www.ebi.ac.uk/chebi/CHEBI:27878) |

The two glutamate side chains in the reference substrate end in free carboxyl groups. Removing the first residue leaves the amide on the **alpha carboxyl** of the second. The [gamma isomer](https://www.ebi.ac.uk/chebi/CHEBI:90444) would pass the same atom balance. It places the amide on the side chain, which would require a change at a second site. Both neutral forms have formula C15H16N2O3. The [glutamine compound](https://www.ebi.ac.uk/chebi/CHEBI:90446) has a different formula, C15H17N3O2.

## Which compound does each assay start with?

[MicrO](https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl) identifies the substrate through MICRO:0001197. Its product restriction, MICRO:0001198, points to the broad class of N-(2-naphthyl)carboxamides in all five entries. The dipeptide substrate itself belongs to that class.

| MicrO assay | ChEBI substrate | Interpretation |
|---|---|---|
| MICRO:0000814 | CHEBI:90727 | Glu-Glu with an aromatic amide |
| MICRO:0000856 and MICRO:0000939 | CHEBI:90439 | Conjugate base of the predicted alpha amide, CHEBI:90440 |
| MICRO:0000857 | CHEBI:90444 | Gamma amide of one glutamate |
| MICRO:0000865 | CHEBI:90446 | Glutamine amide |

An assay that starts with the alpha compound cannot show that a cell produced it from Glu-Glu. Both proposed routes can eventually yield two glutamates and one aromatic amine. Identifying the first products would distinguish them.

## What does the enzyme annotation establish?

The three reactions linked to [E. coli K-12 Ggt](https://www.uniprot.org/uniprotkb/P18956/entry) cover [5-glutamyl transfer](https://www.rhea-db.org/rhea/23904), [glutathione hydrolysis](https://www.rhea-db.org/rhea/28807) and [hydrolysis of a substituted glutathione](https://www.rhea-db.org/rhea/59468). None specifies this arylamide.

A search by connectivity also finds [RHEA:35623](https://www.rhea-db.org/rhea/35623) for a gamma-linked dipeptide. Its [D,D product](https://www.ebi.ac.uk/chebi/CHEBI:71681) and the [L,L comparison compound](https://www.ebi.ac.uk/chebi/CHEBI:73705) share the first block of their InChIKeys. They differ at both stereocentres. This reaction cannot identify a protein for the Glu-Glu reporter.

The [source inventory](glutamyl_glutamic_acid_arylamidase_activity-amide-sources-2026-12-28.json) records the structures, five atom balances and assay restrictions. The historical reagents, the first observed products and the enzyme responsible remain open.
