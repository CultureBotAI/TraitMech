# Which reaction did the marine isolate show?

[Mancuso Nichols and colleagues](https://doi.org/10.1099/ijs.0.63642-0) described *Olleya marilimosa* CAM030 from material collected in the Southern Ocean. On page 1560 they list two collection numbers for the type strain, ACAM 1065 and CIP 108537. These are names for the same isolate. The [strain directory](https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv) groups both with CAM030. The [taxonomy entry](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1353276) identifies CAM030 at strain rank.

## Reading the two lists on page 1560

The authors give each list its sign at the end of the sentence. Glutamyl glutamic acid arylamidase appears near the end of the positive list. Pyroglutamic acid arylamidase closes the negative list. The distinction matters because both names refer to glutamate derivatives. The same positive list includes [leucyl glycine arylamidase](leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md).

| Test in CAM030 | Reported result | What the result contributes |
| --- | --- | --- |
| Glutamyl glutamic acid arylamidase | Positive | Direct evidence for the [Glu-Glu example](../data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml) |
| Pyroglutamic acid arylamidase | Negative | A different substrate tested in the same strain |
| Leucyl glycine arylamidase | Positive | A second positive reaction whose catalyst remains unidentified |

## What the comparison leaves open

A negative response to the pyroglutamic acid substrate cannot show whether the two glutamates left the Glu-Glu reporter together or one at a time. Nor does a positive response to both dipeptide reporters identify a shared enzyme. Resolving either question would require evidence about the products or the catalyst in this strain.

The [earlier comparison of substrate names](glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md) explains why the inter-residue linkage remains open. The [source inventory](glutamyl_glutamic_acid_arylamidase_activity-marine-sources-2026-12-26.json) identifies the pages, the strain directory and the taxonomy release.
