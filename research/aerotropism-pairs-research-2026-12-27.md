# Which way is away from a neighboring spore?

A germ tube that emerges toward an opening may also point away from a neighboring cell. In [Robinson’s study of *Geotrichum candidum*](https://doi.org/10.1111/j.1469-8137.1973.tb02113.x), the position of the spore determines whether the two explanations predict the same site.

## Two spores in line with the opening

In the diagram above Table 2, spore A lies between the opening and spore B. The free end of A faces the opening. All 50 observations of A in each row fall at this end. For B, growing away from the neighbor means starting at the end farther from the opening. The corners next to A lie on the side nearer the opening.

| Row in print | Single spore at nearer end, of 100 | A at free end, of 50 | B at a corner beside A, of 50 | Both at free ends, of 50 pairs |
| --- | ---: | ---: | ---: | ---: |
| 1 | 99 | 50 | 37 | 13 |
| 2 | 97 | 50 | 30 | 20 |
| 3 | 85 | 50 | 8 | 42 |
| 4 | 49 | 50 | 0 | 50 |
| 5 | 48 | 50 | 1 | 49 |

Rows run from highest to lowest density in Tables 1 and 2. The final column assumes that A and B describe the same 50 pairs in each row. Because every A used its free end, the count of pairs using both free ends equals the count of B spores using the far end. This calculation requires no assumption of independence between partners.

In the first row, emergence beside A accounts for 37 of 50 observations of B. In the last it accounts for one. The shift is inconsistent with a rule that a tube always emerges at the end away from its neighbor. It leaves the identity of the competing cue open.

## Two spores aligned along a tangent

For pairs aligned tangentially, each free end has a corner facing the opening. Robinson reports emergence at the free ends throughout the comparison. The count at their nearer corners changes from 94 of 100 spores in the first row to 33 of 100 in the last. Here a preference for the nearer corners can coexist with [negative autotropism](../data/traits/physiology/negative_autotropism.yaml). The table gives no count of pairs in which both spores used those corners.

## Why the third row for B needs care

The footnotes name the last row as the reference and give a probability of 0.001. The third row for B has no asterisk. The counts at the free end and the contact corners are 42 and 8, compared with 49 and 1 in the last row.

* Using 49 and 1 as fixed expected counts gives a Pearson χ² of 50. An expected count of one makes this approximation unreliable.
* Treating the two rows as samples gives expected counts of 45.5 and 4.5 in each. The uncorrected Pearson χ² is 5.983 with one degree of freedom. A two-sided Fisher exact calculation with the margins fixed gives a nominal P of 0.031. Both P values exceed 0.001.

Using 0.001 as a cutoff, the two-sample Pearson calculation matches all 11 marked and five unmarked comparisons with the reference in the four varying columns. The fixed calculation disagrees only for B in row three. This check cannot recover Robinson’s procedure or establish independence among spores from the same plate. The [source inventory](aerotropism-pairs-sources-2026-12-27.json) gives the arithmetic and assumptions.

The [earlier reading of the tables](aerotropism-orientation-research-2026-12-26.md) distinguishes emergence from subsequent turning. Figure 2 illustrates possible directions. Figure 3 proposes a gradient in oxygen availability and a difference in respiration across the cell. Neither the diagrams nor the counts measure that gradient. The [aerotropism record](../data/traits/physiology/aerotropism.yaml) leaves the cause of the directional response open.
