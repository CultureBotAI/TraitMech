# What pushes material out of a mucocyst?

A mucocyst stores material in a compact crystal. In *Tetrahymena thermophila*, that crystal normally expands rapidly during secretion. [Kumar, Briguglio and Turkewitz (2015)](https://doi.org/10.1128/EC.00058-15) found that cells lacking Cth4p could still assemble crystals. During release, the cores failed to expand in the usual direction and the cells extruded them inefficiently. The authors attribute the poor extrusion to the expansion defect.

The [physical mechanism](../data/traits/physiology/mucocyst_discharge.yaml) describes how this change of shape helps expel the contents. It leaves open how much cargo can escape without normal expansion. The cells also processed their cargo abnormally. Changes to catalytic residues gave similar defects, so neither comparison isolates expansion from every other step in maturation. The two archived abstracts agree. They report one study and give no measurements of force.

## Where does the docking protein sit?

[Kuppannan et al. (2022)](https://doi.org/10.1371/journal.pgen.1010194) asked a different question. In Figure 3D the green signal for tagged Mdl1p lies near an end of the elongated magenta signal for Grl3p. Panel H shows Mdl1p with a different marker, Grt1p, on undocked mucocysts in MN173. The authors selected organelles with favorable orientations. These fixed images show that Mdl1p can occupy the tip without prior docking. They cannot tell us when it arrived there or whether it caused the core to expand.

### How many measurements underlie Figure 3?

The Figure 3G caption reports 32 speckles from six cells. The first sheet of S1 Dataset contains 51 numeric rows in each column. Each measured angle has an accompanying distance between the centers of the two signals. The authors divided the distance by half the length of the Grl3p signal. A value of one places the second center a half length from the first. The angle indicates whether the displacement lies along the long axis.

| Measurement | Median in the observed column | Median in the randomized column |
| --- | ---: | ---: |
| Angle from the long axis | 13.39° | 32.57° |
| Normalized distance | 0.993 | 0.935 |

Grouping the 51 observed angles in 15° intervals from 0° to 90° gives 30, 10, 5, 3, 2 and 1. Grouping the 51 distances into ten equal intervals from 0.20 to 1.80 gives 2, 2, 0, 5, 18, 15, 6, 0, 1 and 2. These counts reproduce the visible bars in panels F and G. The [source inventory](mucocyst_discharge-expansion-sources-2026-12-27.json) gives the reconstructed bin edges and workbook ranges.

The sheet has no cell identifiers. The agreement with the plots leaves the caption discrepancy unresolved. I used the rows to describe the distribution and drew no inference about independent cells. The [earlier review of Mdl1p](mucocyst_discharge-causal-research-2026-12-15.md) describes the genetic evidence for docking and the limitations of measuring bulk secretion.
