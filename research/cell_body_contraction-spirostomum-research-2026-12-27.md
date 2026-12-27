# What triggers body shortening in ciliates?

In *Stentor coeruleus*, either a mechanical disturbance or an electrical pulse can elicit shortening. The [cell-body contraction graph](../data/traits/physiology/cell_body_contraction.yaml) now connects both stimuli to the same response. The two protein contributions concern *Stentor* alone. The experiments leave open how the cell converts either signal into force.

## What the Stentor assays measured

[Yan et al.](https://doi.org/10.1016/j.cub.2026.06.062) used different stimuli to ask different questions. The distinction matters when a cell starts to shorten but stops partway.

| Observation | What counted |
| --- | --- |
| Pipetting, Figure 6B | About 87% of control cells contracted. The Results give four trials and the caption gives three. The trial count remains unresolved. |
| Mechanical tap, Figure 6C | Timing began when the cell started shortening and ended when it finished. A slower completion time says nothing about the delay between the tap and the first movement. |
| Electrical pulse, Figure 6D–G | Only complete contractions counted toward the response fraction. Both complete and partial responders contributed to the length comparison. Cells that did not shorten were absent from that comparison. |

The manuscript text and captions support the two triggers. The original Figure 6 images and supplemental controls still need review. In particular, the descriptions of antibody specificity and effects on other transcripts remain author reports.

## How a local change could shorten a long cell

[Lannan et al.](https://doi.org/10.1073/pnas.2601408123) compared fixed *Spirostomum ambiguum* cells from Carolina Biological item 131590. The elongated group averaged 884 µm in length and 89 µm in diameter across seven cells. The contracted group averaged 306 µm and 117 µm across twelve cells. Figure 1A uses different image scales. The ratios of the reported means are 0.346 for length and 1.315 for diameter.

In Figure 1D, the authors averaged repeated measurements of the mesh within each cell before comparing eight cells per group. A separate measurement in Figure 1B follows the angle of the surface helices. The angles change in opposite directions.

| Measurement | Elongated group | Contracted group |
| --- | ---: | ---: |
| Lateral side of a mesh unit | 3.6 µm | 2.8 µm |
| Longitudinal side | 3.7 µm | 2.8 µm |
| Angle between sides | 58.8° | 68.4° |
| Helix pitch angle | 64° | 34° |

Relative to the elongated means, the lateral difference is (3.6 − 2.8) / 3.6, or 22.2%. The text reports 30%. Even allowing half a unit in the last decimal place for each mean gives about 19.7% to 24.7%. The longitudinal difference of 24.3% agrees with the reported 24%. These calculations compare group means. They cannot recover a trajectory for any one cell.

The authors propose that small changes in bundle length add along the cell axis, while bundles arranged in parallel around the circumference combine their forces. Figure 2 tests this idea by imposing shorter resting lengths in two model meshes. Both give shorter sides. The model with intersecting helices also reproduces the observed fall in pitch angle. The alternative predicts a rise. Supplemental Figure S4 and Table S2 describe model choices. Figure 6C illustrates the proposed mechanism. These comparisons help distinguish geometries but leave the source and timing of force unresolved.

## Which observations belong together?

[Zhang et al.](https://doi.org/10.1126/sciadv.add6550) identified a separate *Spirostomum minus* isolate from East Lake in Wuhan. Figure 1A shows both body shapes, and the Results describe contraction in viable cells. The tubulin image in Figure 1B does not establish a spring mechanism.

[Floyd et al.](https://doi.org/10.1073/pnas.2217737120) measured the length of a living *Spirostomum* along its curved midline. One end began to contract before the other. The dashed simulation in Figure 4 is separate from the observed motion. This genus-level observation cannot identify which named species was imaged or show how its individual mesh units moved.

The [source inventory](cell_body_contraction-spirostomum-sources-2026-12-27.json) records the article locations and calculations. The [earlier review](../reviews/structured/20261215T223331Z-cell-body-contraction-stentor-contributions/review.md) documents the remaining questions about the *Stentor* experiments.
