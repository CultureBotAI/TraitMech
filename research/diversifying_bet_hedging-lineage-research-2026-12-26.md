# What can a change in population composition tell us about bet hedging?

When slow-growing cells become less frequent, some may have switched state. Faster-growing neighbours may also have left more descendants. The [trait definition](../data/traits/physiology/diversifying_bet_hedging.yaml) requires reversible changes within a lineage before the environment changes. Two studies approach that question at different scales.

## Following yeast families

[Bagamery and colleagues](https://doi.org/10.1016/j.cub.2020.08.092) classified 2,702 cells by their responses to glucose withdrawal. They then assigned earlier states to relatives using the fewest switches consistent with those responses. This reconstruction supports switches in both directions. The estimate based on the proportions of cells in a culture relies on a separate assumption that those proportions had reached a steady state.

The researchers also measured how much area each family occupied as it grew. Before glucose withdrawal, slower growth was more common among families that subsequently recovered. The growth measurement concerns a family and the transporter signal records the later response of a cell. Neither identifies what made a cell change its state.

[Levy and colleagues](https://doi.org/10.1371/journal.pbio.1001325) found that Tsl1 helped yeast survive acute heat stress. [Li and colleagues](https://doi.org/10.1371/journal.pgen.1007744) found that the frequency of slow-growing cells depended on Msn4 even though variation in Tsl1 persisted without it. These studies separate protection from the frequency of slow growth. They leave open whether either protein governs the transitions inferred in the glucose study.

## Comparing two green forms of an alga

[Tang and colleagues](https://doi.org/10.1038/s41467-024-46297-6) compared growth of *Haematococcus pluvialis* populations in medium from a ten-day culture. In a separate comparison they followed populations in fresh medium. After ten days, non-mobile cells made up 20.1% of the population started with mobile cells and 17.6% of the one started with non-mobile cells. Figure 5b records the resulting mixtures. The arrows in Figure 5c illustrate the authors’ interpretation. The fractions alone cannot separate the effect of transfer from the effects of switching and subsequent growth.

Both forms of interest occur during the green stage of strain FACHB-712. In another strain, G1002, [Rudnicki and colleagues](https://doi.org/10.3390/pr14081230) show green vegetative cells and red aplanospores after stress in Figure 2. The red cells represent a later stage. Counting them as the non-mobile green cells would change the comparison.

The [source inventory](diversifying_bet_hedging-lineage-sources-2026-12-26.json) records the scope of each check. The missing link for a causal graph is evidence that a specific process changes the likelihood of switching in the same lineage, independently of environmental cues and differences in growth or survival.
