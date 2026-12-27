# Which proteins bind Rpl12 during yeast ribophagy?

[Chen et al.](https://doi.org/10.1038/s41556-024-01598-2) found that yeast Rpl12 binds both Atg8 and the scaffold Atg11. The [ribophagy graph](../data/traits/physiology/ribophagy.yaml) represents these contacts separately. The experiments leave open whether one ribosomal protein can engage both partners at once.

## What the protein lists show

The publisher identifies the bait for each sheet of the [supplementary workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41556-024-01598-2/MediaObjects/41556_2024_1598_MOESM2_ESM.xlsx). The same Rpl12 entry appears in all three lists.

| Table | Bait | Protein row | Peptides | Peptide-spectrum matches | Residues covered out of 165 | Coverage |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | GST control | 596 | 2 | 3 | 24 | 15% |
| 2 | GST–Atg8 | 1343 | 8 | 40 | 97 | 59% |
| 3 | GST–Atg8 Y49A/L50A | 823 | 4 | 8 | 55 | 33% |

I matched each peptide to the [S288c Rpl12a sequence](https://www.uniprot.org/uniprotkb/P0CX53/entry), counted overlapping positions once and rounded each percentage to the nearest integer. The eight peptides and 59% coverage in Extended Data Figure 1a match Table 2. Since the control and variant also yielded peptides, presence in the list cannot distinguish specific binding from background. These counts give no binding affinity. The authors report identical protein products for RPL12A and RPL12B. The peptide matches cannot tell those products apart.

## How the authors tested binding

**Atg8.** In Figure 1i–k, the P3N/E21L substitutions in Rpl12 reduce association with Atg8 across different tag configurations. In panel j, untagged Atg8 binds the wild-type fusion. The peptide pair in Extended Data Figure 1n maps to Rpl12a residues 17–40 and [Atg8](https://www.uniprot.org/uniprotkb/P38182/entry) residues 36–47. The first span contains E21. The second ends before Y49 and L50. This comparison locates the peptides without assigning a bond to those particular side chains.

The Results describe the cells in Figure 1e as lacking endogenous Atg8. Table 5 lists the corresponding constructs under YT2 and YT3 without that deletion. Panel k raises a separate caution. YT5, which carries the variant Rpl12 and GFP–Atg8, is listed with an ATG11 deletion. The table leaves uncertain which strains were paired in that panel. The purified protein comparisons stand independently of those stock assignments.

**Atg11.** Figure 1f and g support association in cells. Extended Data Figure 1c–e compares regions of [Atg11](https://www.uniprot.org/uniprotkb/Q12527/entry) and identifies contact with CC4. Table 5 lists the full-length and deletion constructs under YT6–YT10. The authors report weaker cellular association for Rpl12 S79A/S101A but retained binding to isolated CC4. This difference leaves open how phosphorylation affects the cellular interaction.

The [earlier assessment](ribophagy-causal-research-2026-12-14.md) covers the separate turnover assays. The [source inventory](ribophagy-contacts-sources-2026-12-27.json) records the six excerpt checks, exact workbook rows and limits of the present review.
