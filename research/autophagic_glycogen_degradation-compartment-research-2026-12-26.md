# What can vacuole counts tell us about glycogen loss?

The [trait](../data/traits/physiology/autophagic_glycogen_degradation.yaml) concerns glycogen that reaches a digestive compartment by autophagy. The key question is whether the cell breaks down that same material there.

## The size of a cell profile changes

[De Chastellier and Ryter](https://doi.org/10.1083/jcb.75.1.218) counted vacuoles in thin sections of *Dictyostelium discoideum*. In Figure 7 the average number of autophagic vacuoles per cell profile rises through the fourth hour. A profile is the part of a cell visible in a section. The authors caution on page 228 that changes in cell shape affect the comparison.

Table I on page 230 gives the average number of grid points over cytoplasm and nuclei per profile. Figure 8 follows the carbohydrate signal for the cells. The text on page 228 reports the decline in that signal relative to its starting value. The authors attribute most of the signal to glycogen.

| Hours | Mean grid points per profile | Decline in points from baseline | Decline in carbohydrate signal from baseline |
| --- | ---: | ---: | ---: |
| 0 | 37.65 | 0% | 0% |
| 1 | 28.03 | 25.6% | 28.4% |
| 5 | 25.34 | 32.7% | 57.5% |

The point declines above are calculated from the published means. The similarity between the first two declines at one hour does not justify converting profile counts to carbohydrate amounts. The point count describes sections, and the chemical measurement includes carbohydrate outside the vacuoles. Figure 5a and 5d show different sections. Digestion could explain the missing particles in 5d, but the authors could not follow the same particles from one view to the next.

## The yeast measurements answer separate questions

[Pugh and colleagues](https://pubmed.ncbi.nlm.nih.gov/2493265/) report glycogen cleavage by a yeast enzyme preparation. The evidence about where the activity occurs came from cells in a different physiological state. It leaves the delivery route open.

[Wang and colleagues](https://doi.org/10.1128/MCB.21.17.5742-5752.2001) observed a difference in glycogen retention late in stationary phase. Their account of separate glycogen pools is a model. The [earlier comparison](autophagic_glycogen_degradation-mechanism-followup-2026-12-19.md) identifies the repeated label for two groups in the Figure 4 caption. It leaves the single-mutant comparison intact. Resolving the label would still leave the location of glycogen breakdown open.

The [source inventory](autophagic_glycogen_degradation-compartment-sources-2026-12-26.json) records all six point means and the evidence behind each comparison. The cell profiles and the yeast enzyme measurements come from different organisms. They cannot supply successive steps in a single causal graph.
