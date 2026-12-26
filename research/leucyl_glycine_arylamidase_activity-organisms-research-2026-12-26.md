# Which organisms have a measured Leu-Gly arylamidase activity?

The [trait record](../data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml) now identifies a marine type strain and a yeast preparation alongside the original diagnostic example. The evidence supports different levels of identification in each case.

## One marine isolate, three tests

[Mancuso Nichols and colleagues](https://doi.org/10.1099/ijs.0.63642-0) identify *Olleya marilimosa* CAM030 as the type strain on page 1560. ACAM 1065 and CIP 108537 are collection numbers for the same isolate. The [archived strain directory](https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv) groups them in one entry. [NCBI Taxonomy 1353276](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1353276) gives CAM030 strain rank below [species 272164](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=272164) and lists the CIP name as a synonym.

The species description lists separate positive tests for leucyl glycine arylamidase, leucine arylamidase and glycine arylamidase. Only the first directly supports this example. The other two leave open whether the same enzyme acted in more than one test. A [separate genome inventory](https://doi.org/10.1264/jsme2.me25018) lists CAM030 in Table S1. That row supplies no evidence about the enzyme responsible.

## What did the yeast control rule out?

[Watanabe and colleagues](https://doi.org/10.1248/cpb.38.246) name *Saccharomyces cerevisiae* IFO 1466 on page 246. The example retains the strain designation in the note and uses the [species identifier](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=4932). The assay used a partially purified preparation.

| Measurement on page 247 | What the result tells us |
| --- | --- |
| Table I gives 0.000 µmol/min for Arg-βNA in the final fraction. | This control addresses release of the reporter from arginine. |
| Table III gives 30.8% for Leu-Gly-βNA relative to Arg-Arg-βNA. | The preparation acted on the substrate named in the trait. |
| Table III gives 0% for Gly-Gly-βNA. | Replacing the first leucine with glycine changed the result. This substrate still has two residues. |

Removal of the first leucine would leave Gly-βNA. Neither control measures turnover of that single-residue intermediate. The authors report recovery of intact Arg-Arg from the Arg-Arg reporter. They give no corresponding product identification for Leu-Gly. The measurements therefore leave the order of cleavage open.

The [previous comparison](leucyl_glycine_arylamidase_activity-reporter-research-2026-12-26.md) traced the [Q08225 entry](https://www.uniprot.org/uniprotkb/Q08225/entry) to S288c. The [BY4741 study](https://doi.org/10.5562/cca2107) measured a different reporter. Neither assigns a protein to the IFO 1466 result. The [source inventory](leucyl_glycine_arylamidase_activity-organisms-sources-2026-12-26.json) records the archived studies, taxonomic checks and limitations.
