# Why gamma hemolysis counts as a negative observation

The name can suggest that some lysis occurred. [Lee and colleagues](https://doi.org/10.3390/microorganisms12040776) give the scoring rule in section 2.9. The absence of a visible halo is the gamma category. In section 3.5 they report that result for *Limosilactobacillus mucosae* NK41 and *Bifidobacterium longum* NK46. They interpret it as no hemolytic activity in that comparison.

## A named example

[Jung and colleagues](https://doi.org/10.1099/ijsem.0.002327) use non-haemolysis and gamma haemolysis together to describe WiKim39. Page 2 prints the Greek letter γ. The PDF text layer gives a Latin g at the same position. The article XML agrees with the printed page. The superscript T after WiKim39 marks the type strain.

The species description gives KCTC 21077 and JCM 31938 as identifiers for WiKim39. The [taxonomy entry](https://www.uniprot.org/taxonomy/1847728) lists both alongside the original name *Lactobacillus allii* and the current name *Companilactobacillus allii*. The example in the [trait record](../data/traits/other/non_hemolytic.yaml) applies to that strain.

## Limits of the classification

The first relationship in the graph describes how Lee and colleagues scored an observation. The second records what the gamma category means in the independent species description. The two papers document the meaning of the result. Neither supplies a biological explanation for every strain with that result. In particular, absence of detectable lysis alone cannot establish which genes a strain carries or whether it is harmless.

[METPO](https://w3id.org/metpo/1005027) places the negative class under a parent defined by the ability to lyse red cells. TraitMech keeps the more general phenotype parent while this discrepancy remains open. The [source inventory](non_hemolytic-observation-sources-2026-12-26.json) separates the two studies, the alternative rendering of the Jung paper and the reference records. The previous Petjul quotation was outside the available primary material and supplies neither graph relationship.
