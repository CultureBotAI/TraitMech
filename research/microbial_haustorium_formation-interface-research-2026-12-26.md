# Does the yeast penetration peg establish haustorium formation?

The two papers support a comparison and an observation of a peg. They leave open whether the structure forms the intimate interface with a living cell described by the [TraitMech definition](../data/traits/morphology/microbial_haustorium_formation.yaml).

## What each source establishes

| Source | Observation and limit |
| --- | --- |
| [Junker et al. (2019)](https://doi.org/10.1371/journal.ppat.1007692), Introduction, second paragraph | The authors use “haustoria-like” for pegs in the genus *Saccharomycopsis*. Their reference 16 names *S. fodiens* in its title. This comparison cannot establish the identity of the structure in *S. schoenii*. |
| [Rij et al. (2024)](https://doi.org/10.1371/journal.ppat.1012503), Figure 1, page 4 | The figure caption reports a localized wall constituent in a structure the authors call a penetration peg in *S. schoenii*. The XML and PDF agree. The observation concerns the peg itself and leaves its interface with the other cell unresolved. |
| [Passer et al. (2022)](https://doi.org/10.7554/eLife.79114), Introduction | The authors attribute the description of haustorial branches in a different fungus to [Ginns and Malloch](https://doi.org/10.1007/s11557-006-0051-6). The citation is a lead for further review. It supplies no independent observation here. |

The [existing field example](../data/traits/morphology/microbial_haustorium_formation.yaml) describes a micropore connecting *Tremella mesenterica* with its fungal host. That is one documented form of contact. Requiring a micropore in every case would exclude other kinds of haustorial interface. The [nutrition record](../data/traits/ecology/nutritional_fungal_mycoparasitism.yaml) asks a separate question about the source of nutrients.

## Why the vocabulary matters

In the archived Gene Ontology release of 26 July 2026, [GO:0075053](https://purl.obolibrary.org/obo/GO_0075053) refers to peg formation in a specific anatomical setting involving a cuticle and epidermal cell wall. The word “peg” in a yeast paper is insufficient for that assignment. [GO:0052094](https://purl.obolibrary.org/obo/GO_0052094) specifies haustorium formation for nutrient acquisition. Naming a structure cannot establish that purpose.

[GO:0085035](https://purl.obolibrary.org/obo/GO_0085035) and its child [GO:0085041](https://purl.obolibrary.org/obo/GO_0085041) are cellular components. Their relationship alone cannot settle the relationship between the organismal phenotypes of haustorium formation and [arbuscule formation](../data/traits/morphology/fungal_arbuscule_formation.yaml).

The [source inventory](microbial_haustorium_formation-interface-sources-2026-12-26.json) records the reused articles, ontology release and earlier checksums. The two references cited by the introductions were checked only as citations. The earlier field example remains unchanged. The reviewed descriptions do not explain what causes the defining interface to form.
