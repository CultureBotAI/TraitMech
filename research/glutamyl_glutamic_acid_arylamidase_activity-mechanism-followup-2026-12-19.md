# What does the Glu-Glu reporter establish?

The [Glu-Glu arylamidase record](../data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml) concerns the ability to hydrolyze a reporter. A chemical structure specifies the bonds in that reporter. An enzyme assignment also requires evidence about which protein cleaves which bond.

## Read the two parts of the name separately

[ChEBI 90727](https://www.ebi.ac.uk/chebi/CHEBI:90727) represents a dipeptide with an alpha peptide bond between the two glutamate residues. Both side-chain carboxyl groups are free. The second residue carries the 2-naphthylamide group at its terminal carboxyl. The beta in the older name refers to the position of the substituent on the naphthalene ring. [ChEBI 27878](https://www.ebi.ac.uk/chebi/CHEBI:27878) records beta-naphthylamine as a synonym for 2-naphthylamine. It gives no information about which carboxyl group of the first glutamate formed the peptide bond.

In [van Winkelhoff and colleagues](https://doi.org/10.1007/BF00429320), Table 2 on page 166 names the Glu-Glu reporter in row 57. The authors explicitly mark an alpha linkage for a different substrate in row 39. Row 57 lacks that qualifier. ChEBI supplies a reference structure consistent with the name, but matching the name cannot authenticate the material used in that study.

| Table 2 row | Reference compound | ChEBI identifier | InChIKey |
| --- | --- | --- | --- |
| 37 | Leu-Gly 2-naphthylamide | [90741](https://www.ebi.ac.uk/chebi/CHEBI:90741) | `REBHTGLALGGOMA-INIZCTEOSA-N` |
| 57 | Glu-Glu 2-naphthylamide | [90727](https://www.ebi.ac.uk/chebi/CHEBI:90727) | `FISYZJITBVGXRR-HOTGVXAUSA-N` |

The [Leu-Gly record](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) provides a useful comparison. In both registry structures the reporter group is attached at the carboxyl terminus. The amino acid sequences differ. A result with one compound cannot identify an enzyme for the other.

## Why the mechanism remains open

Color release alone would be compatible with cleavage of the terminal arylamide bond in the intact reporter. It would also be compatible with removal of the first residue followed by cleavage of the remaining arylamide. Resolving the alternatives requires product evidence tied to the same reporter and attribution to the responsible protein. The [previous assessment](glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md) documents the limits of the available enzyme studies.

The [source comparison](glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json) links the printed table to both registry entries and records the comparison with ChEBI release 254.
