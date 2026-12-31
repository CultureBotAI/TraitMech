# Can an acid phosphatase result predict the Naphthol AS-BI reaction?

The two tests can disagree in either direction. The [trait record](../data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml) now includes two bacterial examples with a positive Naphthol AS-BI result. The comparison below keeps each result with the strain that produced it.

| Strain | Acid phosphatase | Naphthol AS-BI phosphohydrolase |
| --- | --- | --- |
| *Geminicoccus flavidas* CPCC 101082ᵀ | Negative | Positive |
| *Geminicoccus harenae* CPCC 101083ᵀ | Weak | Positive |
| *Geminicoccus roseus* DSM 18922ᵀ | Positive | Positive |
| H-12ᵀ, described as *Amylibacter cionae* | Positive | Negative |
| *Amylibacter marinus* 2-3ᵀ | Left open here | Positive |

## Reading the two tables

[Jiang et al. (2022)](https://doi.org/10.3389/fmicb.2022.1034816) put the acid phosphatase results in Table 1 and list the common Naphthol response in the table note. The note spells the reporter AS-B1. The description of CPCC 101082ᵀ uses AS-BI. The original descriptions repeat the same KCTC number for two strains. The [correction](https://doi.org/10.3389/fmicb.2023.1285950) assigns KCTC 62854ᵀ to CPCC 101083ᵀ. KCTC 62853ᵀ belongs with CPCC 101082ᵀ.

In [Wang et al. (2017)](https://doi.org/10.1099/ijsem.0.002140), the printed row on page 3463 shows a minus for H-12ᵀ and a plus for 2-3ᵀ. The minus disappears in the extracted text. The asterisk on the API ZYM section confirms that the authors measured the comparison strain themselves. Page 3465 gives the acid phosphatase result for H-12ᵀ and confirms its negative Naphthol result. The taxonomy release lists *Amylibacter cionae* as a related name of *Neptunicoccus cionae*. The negative strain serves only as a comparison.

## The reporter matters

The [manufacturer’s English reading table](https://labware.saccosystem.com/download-pdf/10729/l020673.pdf) on PDF page 6 assigns 2-naphthyl phosphate to acid phosphatase in row 11. Row 12 repeats the pH of 5.4 but changes the substrate to Naphthol AS-BI phosphate. Row 15 also gives a blue response, this time with a glucuronide. Reading by color or pH alone would conflate different reactions.

These findings rule out using one panel result as a substitute for the other. The comparisons cannot tell us whether the same enzyme acts on both substrates in a given strain. The [source inventory](naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json) records the readings, the name checks and the remaining limits on a causal graph.
