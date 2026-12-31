# Does more free GFP mean more glycogen was digested?

In budding yeast unable to make glycogen, [Isoda et al.](https://doi.org/10.1016/j.isci.2024.109810) observed **more** free GFP from tagged Gsy2 than in wild type. The reporter follows a protein that helps make glycogen. It can reach the vacuole and undergo proteolysis even in the absence of its usual carbohydrate partner.

## Reading Figure 1D

The authors compared wild type with cells lacking both glycogenins, Glg1 and Glg2. Each bar shows free GFP as a fraction of the combined free and intact fusion signal. These estimates come from the heights of the bars on [PDF page 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11145338/#fig1). The [source inventory](./autophagy-gsy2-control-sources-2026-12-27.json) records the axis calibration and all thirty readings, including the starting points.

| Tagged protein | Wild type, 8 h | Without glycogenins, 8 h | Wild type, 24 h | Without glycogenins, 24 h |
| --- | ---: | ---: | ---: | ---: |
| Pgk1 | 0.11 | 0.17 | 0.26 | 0.29 |
| Gsy2 | 0.01 | 0.08 | 0.03 | 0.18 |
| Glc3 | 0.01 | 0.05 | 0.04 | 0.12 |
| Gph1 | 0.02 | 0.10 | 0.05 | 0.24 |
| Trp4 | 0.06 | 0.06 | 0.12 | 0.14 |

At 24 hours the difference for Gsy2 is about 0.15 on a scale from zero to one. The corresponding differences for the soluble controls Pgk1 and Trp4 are about 0.03 or less. At eight hours the two Pgk1 means also differ visibly. The authors describe the soluble reporters as unchanged. The graph makes no claim of equality. The caption reports three observations per group and standard deviations. The panel gives no statistical test comparing the differences across reporters.

The labels above the blots in panels A and D, the diagram in B and the Results identify Glc3. The captions for A and D instead say Glc2. The table follows the panel labels. The Gsy2 comparison is unambiguous.

## Where does the effect arise?

Figure 1C shows Gsy2 in the pellet in wild type and predominantly in the supernatant in the glycogen-deficient comparison. The shift supports association with glycogen. The blots cannot establish direct binding or distinguish a change in capture from a later change in processing.

In [Figure 2D and E](https://pmc.ncbi.nlm.nih.gov/articles/PMC11145338/#fig2), loss of Atg2 or Atg17 reduces processing of both Gsy2 and Pgk1 at 48 hours. Each panel scales the wild-type mean to one. A value of 0.2 in panel D therefore means one fifth of the wild-type readout. The numbers in Figure 1D are fractions on a different scale. The comparison with Pgk1 argues against assigning either protein a role specific to glycogen recognition.

Figure 2C counts the fraction of autophagic bodies containing visible glycogen in each cell. The 48-hour plot says 55 cells and its caption says 52. This conflict also appears in the [earlier source assessment](./autophagic_glycogen_degradation-causal-sources-2026-12-13.json). Neither number enters the calculations above. The microscopy describes how often bodies contain glycogen. It cannot measure the amount hydrolyzed.

## Consequence for the two records

The [autophagy graph](../data/traits/physiology/autophagy.yaml) now represents the negative effect of [glycogen synthesis](https://amigo.geneontology.org/amigo/term/GO:0005978) on Gsy2 processing during the first day of starvation. The association between glycogen and Gsy2 makes sequestration a possible explanation. The experiment also changes the presence of both glycogenins, leaving room for indirect effects.

The [glycogen degradation record](../data/traits/physiology/autophagic_glycogen_degradation.yaml) concerns the fate of the carbohydrate after delivery. Figure 1D provides a direct check on the use of free GFP as a proxy. The signal can rise even when the polymer is absent. Establishing the site of hydrolysis requires a measurement that follows the carbohydrate itself.
