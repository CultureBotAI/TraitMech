# Which evidence connects PnbA to carboxylesterase activity?

[Zock and colleagues](https://pubmed.ncbi.nlm.nih.gov/7828905/) linked **pnbA** to an esterase in *Bacillus subtilis*. The enzyme split para-nitrobenzyl esters into the corresponding free acid and para-nitrobenzyl alcohol. The abstract identifies the species. [UniProtKB P37967](https://www.uniprot.org/uniprotkb/P37967/entry) lists NRRL B8079 for that paper, although the entry itself describes the protein from strain 168.

[Qiao and colleagues](https://doi.org/10.1039/d3ra00490b) explicitly name strain 168 as the source of their parent enzyme. Table 3 reports activity for the purified parent protein separately from a variant. The methods name para-nitrophenyl butyrate and the table footnote names para-nitrobenzyl butyrate. These are distinct compounds. The [trait record](../data/traits/physiology/carboxylesterase_activity.yaml) uses the paper to establish the strain and activity of its protein. It assigns no rate to either compound or to native cells.

## What does the reaction predict?

[EC 3.1.1.1](https://iubmb.qmul.ac.uk/enzyme/EC3/1/1/1.html) describes ester hydrolysis. The equation in [GO:0106435](https://www.ebi.ac.uk/QuickGO/term/GO:0106435) accounts for the proton released when the acid is represented as a carboxylate.

| Participant | Formula | Charge |
| --- | --- | ---: |
| Ester | R–C(=O)–O–R′ | 0 |
| Water | H₂O | 0 |
| Alcohol | R′–OH | 0 |
| Carboxylate | R–COO⁻ | −1 |
| Proton | H⁺ | +1 |

R stays with the acyl group. R′ appears in the alcohol. With those groups held fixed, each side has one carbon, two hydrogens and three oxygens, and a net charge of zero. The [source inventory](carboxylesterase_activity-causal-sources-2026-12-26.json) records the balance from ChEBI. This is a convention for writing the reaction and gives no measurement of cellular pH.

## How specific is the evidence?

P37967 belongs to the [type-B carboxylesterase/lipase family](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR050309/). Its electronic cholinesterase annotation and the carboxylesterase term share a broader GO parent. The observed products support the choice of carboxylesterase activity for this example. Family membership alone cannot identify the substrates of other proteins.

In a separate study, [Otsuka and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC1233995/) reported positive C4 and C8 tests in *Corynebacterium resistens*. The tests establish an activity phenotype. The responsible proteins remain unidentified.
