# What reaches the yeast vacuole during sporulation?

In *Saccharomyces cerevisiae*, Atg45 helps deliver both glycogen and the associated enzyme Gsy2 to the vacuole. The evidence for what happens next differs for the two cargoes. Vacuolar proteases cleave the Gsy2 reporter, releasing free GFP. Glycogen can persist in the vacuolar fluid after its enclosing membrane breaks down.

[Isoda et al. (2024)](https://doi.org/10.1016/j.isci.2024.109810) studied sporulating yeast in the SEY6210/SEY6211 background. The article’s XML and PDF are two copies of the same study. The [source inventory](autophagy-vacuolar-delivery-sources-2026-12-27.json) links each new excerpt to its location in the article and in the [autophagy record](../data/traits/physiology/autophagy.yaml).

## Reading Figure 7

| Panel | Observation | Inference and limit |
| --- | --- | --- |
| 7A | At 12 hours the authors found less glycogen in vacuoles of MATa/α cells lacking Atg45 than in wild-type MATa/α cells. In the wild type, the arrowhead marks a body within the vacuole and the arrow marks an autophagosome. | The sections support a role in delivery. Most vacuolar glycogen was already in the fluid, with some still inside intact bodies. A single time point leaves the rate of entry open. |
| 7B | Within the long exposure, wild-type MATa/α cells have stronger free GFP bands at 24 and 36 hours than the corresponding cells lacking Atg45. A faint signal remains in the latter group. | Atg45 promotes processing of Gsy2-GFP. The rows use different exposures, so their intensities cannot yield a cleavage fraction. |
| 7E | Total glycogen per unit of optical density peaks at 12 hours in both groups. Cells lacking Atg45 retain less at 24, 48 and 72 hours. | The early accumulation in both groups helps interpret the microscopy. The plot measures whole-cell lysates with n = 2 and cannot locate hydrolysis. |

The clearest comparison in Figure 7B keeps mating type and ploidy constant. The other lanes include MATa/a diploids and MATα haploids. The main text describes vacuolar fluorescence in Figure S7 and explains how vacuolar proteolysis releases free GFP. This review used the authors’ account of the supplementary panels. It did not inspect the supplementary images or strain table.

## Scope of the graph

Figure 4D concerns nitrogen starvation. Both groups in that comparison lack Atg15. The sporulation comparison in Figure 7A uses wild type and cells lacking Atg45. The graph keeps these conditions distinct.

The protein localization step precedes cleavage of the tagged protein. Some Gsy2 may travel independently of glycogen. The carbohydrate transport step therefore ends at delivery and leaves the site and rate of [glycogen degradation](../data/traits/physiology/autophagic_glycogen_degradation.yaml) open.
