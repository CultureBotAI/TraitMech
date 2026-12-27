# Which bond does the Naphthol AS-BI test report?

The [API ZYM reading table](https://labware.saccosystem.com/download-pdf/10729/l020673.pdf#page=6) identifies Naphthol AS-BI phosphate in test 12. The color alone cannot identify the enzyme or establish the structure of the released fragment.

| Reading table entry | Substrate | What distinguishes it |
| --- | --- | --- |
| 11 | 2-naphthyl phosphate | A simple phosphate ester. Its organic product after ester hydrolysis is 2-naphthol. |
| 12 | Naphthol AS-BI phosphate | The named reporter carries an additional amide group that survives a single phosphate ester cleavage. |
| 15 | Naphthol AS-BI glucuronide | A glycosidic bond links the reporter to glucuronic acid. A similar end color cannot distinguish that bond from the phosphate ester. |

## Why the phosphoamidase label is misleading

[MicrO](https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl) groups Naphthol AS-BI assay names under MICRO:0000670. Its formal restrictions point to N-phosphocreatine, water, creatine and phosphate. The linked [GO activity](https://release.geneontology.org/2026-08-05/ontology/go-basic.obo) GO:0050187 describes cleavage of a phosphorus–nitrogen bond (RHEA:12977). Test 12 concerns an oxygen-linked ester. The broader GO:0016791 class describes the relevant bond class but cannot establish specificity for this substrate or an exact match to the organism-level phenotype. The adjacent MICRO:0000671 entry describes the simpler reporter in test 11.

## What a single cleavage would leave

MicrO names a phosphate of 7-bromo-3-hydroxy-2-naphthoic-o-anisidide and proposes 7-bromo-2-naphthol as the product. Cleaving the phosphate alone would leave the amide and its methoxyphenyl substituent attached. Counting the atoms in that fragment gives **C18H14BrNO3**. A bromonaphthol contains only ten carbons and no nitrogen.

The structure of CHEBI:90145 in [ChEBI release 254](https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo) gives an independent check on the fragment. Adding water to the glucuronide and subtracting glucuronic acid (CHEBI:28860) leaves the same neutral formula. This is an atom balance for comparison. It does not identify a product in a sample. CHEBI:34466 has bromine at a different position from the proposed bromonaphthol. CHEBI:105921 illustrates that a different structure can have the same formula as the calculated fragment.

The [earlier band comparison](naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json) also leaves enzyme identity unresolved. A graph needs direct evidence tying an identified microbial protein to the specified substrate and products. No protein assignment, graph or new organism example follows from this comparison. The [source inventory](naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json) gives the version details, term identifiers, neutral atom balances and evidence locations.
