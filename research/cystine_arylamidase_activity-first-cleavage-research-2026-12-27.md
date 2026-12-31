# What does one cleavage of the cystinyl reporter release?

[Arima and colleagues](https://doi.org/10.1128/AEM.01460-06) monitored the release of 4-nitroaniline at 405 nm. Two molecules cut once each can release as much amine as one molecule cut twice. The optical reading alone cannot establish that the enzyme released free cystine.

## Which measurements belong to the wild type?

The authors describe cystinyl-pNA as the oxidized form of cysteine-pNA. In Table 1, two variant rows use the notation **pNA-CysCys-pNA**. This identifies a reporter with two arms. The rates in those two rows belong to the variants. The wild-type measurements come from separate cells of the tables.

| Location | Wild-type SSAP on cystinyl-pNA | Interpretation |
| --- | --- | --- |
| Table 1 | 10 on a scale with Leu-pNA at 100 | The pH differed between the two assays. |
| Table 2 | Turnover number 3.71 ± 1.2 s⁻¹ and Michaelis constant 0.11 ± 0.01 mM | The authors fit the kinetic model to three experiments. |
| Table 3 | 6.2 ± 0.2 µmol/min/mg | The wild-type column for the nitroanilide is separate from that for the methyl ester. |

Table 2 reports a catalytic efficiency of 32.9 mM⁻¹ s⁻¹. Dividing the displayed central values gives 33.73. Rounding could explain the difference. For example, 3.71 divided by 32.9 gives 0.112766 mM, which rounds to 0.11 mM. The underlying fit cannot be recovered from these values.

## Balance for one cut

[Cystine](https://www.ebi.ac.uk/chebi/CHEBI:17376) contains two carboxyl groups joined through a backbone that includes a disulfide. Forming an amide with [4-nitroaniline](https://www.ebi.ac.uk/chebi/CHEBI:17064) removes the atoms of one [water](https://www.ebi.ac.uk/chebi/CHEBI:15377) per arm. Reversing the calculation gives these neutral atom balances, assuming the disulfide stays intact.

| Step | Inputs | Products |
| --- | --- | --- |
| First cut | Bis-amide C18H20N6O6S2 + H2O | Monoamide C12H16N4O5S2 + 4-nitroaniline C6H6N2O2 |
| Possible second cut | Monoamide C12H16N4O5S2 + H2O | Cystine C6H12N2O4S2 + 4-nitroaniline C6H6N2O2 |

A second calculation starts from the formulas for the cystine [mono](https://www.ebi.ac.uk/chebi/CHEBI:90427) and [bis](https://www.ebi.ac.uk/chebi/CHEBI:90428) naphthylamides. Subtract one [2-naphthylamine](https://www.ebi.ac.uk/chebi/CHEBI:27878) per arm and add one 4-nitroaniline per arm. Both results agree with the table. This checks the arithmetic. The naphthylamide identifiers cannot identify the nitroanilides or establish which reagent a diagnostic kit contained.

## What the proposed graph can represent

The [source inventory and proposed graph](cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json) cover the first cut only. The amine has an optical readout. The monoamide follows from the proposed structure and the balance. Neither isolation of that intermediate nor further hydrolysis was demonstrated by this measurement.

[GO:0004177](https://amigo.geneontology.org/amigo/term/GO:0004177) describes the removal of an N-terminal residue from a polypeptide. In this reporter the leaving group is an aromatic amine. The proposal uses [GO:0016811](https://amigo.geneontology.org/amigo/term/GO:0016811) for hydrolysis of the non-peptide amide bond. This is a classification of the reaction under study. It does not change the enzyme's registry annotations.

[The sequence study](https://doi.org/10.1016/j.bbrc.2004.03.082) and [Q75V72](https://www.uniprot.org/uniprotkb/Q75V72/entry) identify *Streptomyces septatus* TH-2. The archived entry places SSAP in the SGAP-like M28 family. The seven-node proposal passed the structural and citation checks in isolation. The protein audit matched the taxon but rejected the unreviewed entry because it has neither a qualifying proteome nor an experimental structure link. This leaves the [trait record](../data/traits/physiology/cystine_arylamidase_activity.yaml) without an accepted graph. A qualifying reference would still leave the fate of the second arm and the identity of the enzyme in a diagnostic isolate open.
