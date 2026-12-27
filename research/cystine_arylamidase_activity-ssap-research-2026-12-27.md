# Which cystine arylamide did the enzyme hydrolyze?

The strongest direct evidence for the bacterial enzyme comes from the wild-type columns in [Arima et al. (2006)](https://doi.org/10.1128/AEM.01460-06). Purified SSAP from *Streptomyces septatus* TH-2 released p-nitroaniline from cystinyl-pNA. This establishes turnover of an oxidized arylamide. It leaves two questions for the [cellular phenotype](../data/traits/physiology/cystine_arylamidase_activity.yaml). Which protein entry can represent the enzyme, and which observations apply to the diagnostic reagent?

## From the sequence to the measurement

[Arima et al. (2004)](https://doi.org/10.1016/j.bbrc.2004.03.082) name TH-2 and the Ssap gene. Their abstract reports 71% sequence identity to an aminopeptidase from *S. griseus*. That comparison distinguishes two proteins. The cached publisher XML contains metadata only. The abstract comes from Europe PMC.

The single [Q75V72](https://www.uniprot.org/uniprotkb/Q75V72/entry) result cites the 2004 paper for the nucleotide sequence and connects strain TH-2 to AB125216 and BAD16780.1. The 2006 paper and the entry both give MEROPS M28.019. The paper uses EC 3.4.11.10 and the BRENDA cross-reference gives 3.4.11.24. These labels cannot resolve the activity on a particular reporter. The 2006 paper describes a predicted structure. Entry 46, sequence 1 is unreviewed, with protein existence inferred from homology. Its AlphaFoldDB and SMR links supply no experimental structure. The entry has neither a PDB nor a Proteomes cross-reference.

## Reading the wild-type columns

| Source in the 2006 paper | Observation | What it establishes |
| --- | --- | --- |
| Methods and Table 1 | Leucine scores 100 and cystine 10 on the relative activity scale. | Wild-type SSAP hydrolyzes the cystine reporter. The assays used different pH values, which limits comparison of substrate preference. |
| Table 2 | Cystinyl-pNA has its own wild-type row. | The variant rows describe different proteins. |
| Table 3 | The wild-type rates in µmol/min/mg are 6.2 ± 0.2 for cystinyl-pNA and 0.18 ± 0.04 for the methyl ester. | The heading sets pNA to 1. Dividing 0.18 by 6.2 gives 0.029, which rounds to 0.03. The prose states the substrates in the reverse order. |

The reported product of the arylamide measurement is 4-nitroaniline (CHEBI:17064). The methyl ester comparison does not establish arylamide turnover by itself. These results come from publisher-derived text. The measurements do not tell us whether both arms of every oxidized molecule reacted.

## What the assay terms mean

The [earlier reagent review](cystine_arylamidase_activity-reagent-sources-2026-12-26.json) records the wording in row 8 of the 2009 API ZYM instructions. [MicrO](https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl) lists the same name, L-cystyl-2-naphthylamide, as a related synonym of the assay MICRO:0000674. The assay explicitly names L-cystine di-2-naphthylamide (CHEBI:90428) and tests the activity MICRO:0001254. A related synonym cannot settle whether a particular kit used that diamide or L-cystine mono-2-naphthylamide (CHEBI:90427).

There are two further limits on reusing these terms.

* MicrO places the assay under MICRO:0001000 and the activity under MICRO:0001253. Those terms concern L-cysteine 2-naphthylamide (CHEBI:90426). The reduced compound differs from the disulfide. The hierarchy cannot show that one protein acts on both.
* Both assays point to CHEBI:88330 through the product property MICRO:0001198. In ChEBI release 254 that identifier denotes N-(2-naphthyl)carboxamides. It cannot identify free 2-naphthylamine (CHEBI:27878) or establish how much of it the assay released.

## Decision for the causal graph

| Proposed relationship | Evidence and remaining limit |
| --- | --- |
| SSAP has an arylamide hydrolase function | The TH-2 studies support the assignment. The existing protein coverage audit rejected the isolated Q75V72 example because it lacks a qualifying proteome or experimental structure link. |
| The activity takes cystinyl-pNA as input and releases 4-nitroaniline | The wild-type measurements support this part of the reaction. Replacing the substrate with the API ZYM reagent would change the claim. |
| The enzyme explains a positive diagnostic isolate | No evidence in this comparison assigns SSAP to the positive isolate. The purified yeast enzyme also needs its own sequence evidence. |

Keep the graph open. A qualifying TH-2 protein record could support a mechanism confined to the nitroanilide reaction. Identifying the kit reagent or assigning a protein to a diagnostic isolate requires separate evidence. Neither the assay nor the molecular function is equivalent to the cell phenotype. The [source inventory](cystine_arylamidase_activity-ssap-sources-2026-12-27.json) records the comparison and the coverage result.
