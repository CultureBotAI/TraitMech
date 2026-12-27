# What carries material through a fusion pore in Paramecium?

A trichocyst is a secretory organelle in the cortex of a ciliate. In *Paramecium caudatum*, its compact contents can stretch into a needle. [Klauke and colleagues](https://doi.org/10.1016/S0143-4160(98)90030-6) observed the needles emerge from stimulated wild type cells. They also saw a state in which a marker outside the cell could reach compact material still inside a trichocyst.

The [exocytosis record](../data/traits/physiology/exocytosis.yaml) now separates two contributions to this rapid response. Fusion of the organelle membrane with the plasma membrane makes an exit available. Expansion of the matrix drives material through that exit. The [yeast graph](../research/exocytosis-causal-research-2026-12-15.md) describes a separate secretion route.

## Which observations support the two steps?

| Observation in the original article | Interpretation | Limit |
| --- | --- | --- |
| Figures 1 to 4, pp. 351–352 | In the transmitted light images, the authors identify expelled needles in wild type cells. The tnd1 cells also show a cortical signal in the paired color panels. | The signal alone cannot identify discharge. Many trichocysts remain inside responding wild type cells. |
| Tables 1 and 3, pp. 352–353 | Two wild type rows in Table 1 show release and marker binding together. A third shows neither. All three tnd1 rows show binding without release. All six paired comparisons in Table 3 show fusion in both groups and discharge only in the wild type. | Table 1 counts cells per row. Table 3 scores the fraction of trichocysts released. The authors infer fusion from marker binding, so the two columns share a measurement. |
| Figures 6 and 7, p. 354 | Bright points in the surface view of tnd1 cells mark retained tips that the external marker can reach. The wild type comparison lacks these persistent points. | The marker can bind material in either state. Its absence by itself would leave the fate of the contents uncertain. |
| Figure 9, p. 356 | Panels c and e show the continuity the authors identify between the two membranes. | These are untriggered mutant cells. The images cannot follow the fate of a particular pore in the live cells. |
| Results on p. 355 and Figure 10 on p. 357 | The isolated wild type organelles in panel b extend into needles. Mutant material in panel d stays compact. This comparison separates the ability to expand from motion of the cell. | Only the intact cell observations establish passage to the exterior. The authors did not measure the force exerted by an individual needle. |

The [trichocyst record](../data/traits/physiology/trichocyst_discharge.yaml) describes expansion of the matrix. The additional question for exocytosis is whether the contents pass through a connection between two membranes. The open, cargo-retaining state makes that distinction visible. In the [haptocyst study](../data/traits/physiology/haptocyst_discharge.yaml) the evidence places internal structures on another cell but leaves the cause of movement unresolved. The expansion mechanism here is specific to the trichocyst comparison.

## Why distinguish rapid release?

[Knoll and colleagues](https://pubmed.ncbi.nlm.nih.gov/7684653/) describe slower extrusion followed by resealing under other conditions. The present graph leaves that route open. The authors of the [Klauke study](https://pubmed.ncbi.nlm.nih.gov/9681197/) also allow for delayed loss of retained trichocysts. Neither finding implies that every open organelle releases a needle.

## Which terms fit the evidence?

[Trichocyst](https://amigo.geneontology.org/amigo/term/GO:0055039) identifies the organelle. [Membrane fusion](https://amigo.geneontology.org/amigo/term/GO:0061025) describes joining the two bilayers. The definition of [vesicle fusion to plasma membrane](https://amigo.geneontology.org/amigo/term/GO:0099500) already includes discharge. Applying it to the initial step would assume the outcome that the study tests.

The [source inventory](../research/exocytosis-trichocyst-sources-2026-12-27.json) links the article and its indexed abstract to the same DOI. The wild type example identifies a laboratory stock whose collection history remains unknown.
