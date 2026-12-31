# Separating plastid capture from photosynthetic use

The [kleptoplasty record](../data/traits/physiology/kleptoplasty.yaml) describes keeping a plastid after digesting or discarding other parts of algal prey. [The definition and an example from a foraminifer](https://doi.org/10.1038/s41598-018-28455-1) distinguish sequestration from the fate of the carbon that the plastid fixes. In [a different foraminifer](https://doi.org/10.1111/1462-2920.14433), the authors detected plastids but found no measurable photosynthetic carbon assimilation or oxygen production in their light comparison.

## Which event did the experiment test?

In [the 2023 imaging study](https://doi.org/10.1073/pnas.2220100120), *Rapaza viridis* NIES-4477 separated the plastid from other material after ingesting *Tetraselmis* sp. NIES-4478. Figures 1 and 2 document the separation and subdivision of plastid material. The authors observed distribution to daughter cells. The origin of the surrounding membranes remains a model. The NIES identifiers retain the roles assigned in the paper without resolving the conflicting ATCC aliases.

[The 2026 study](https://doi.org/10.1038/s41467-026-70516-x) tests what happens after capture. In Figure 3, a tagged host protein called RvRbcS-like overlaps the plastid signal. In Figure 4, cells lacking that protein produced less oxygen in the light, stored less carbohydrate and grew poorly. Those observations support a contribution to photosynthetic use. They leave open which host proteins recognize the plastid and keep it inside the cell.

## What the deposited records resolve

The [four nucleotide records](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=LC877979,LC877980,LC877981,LC877982&rettype=gb&retmode=text) belong to NIES-4477. BGG98004.1 and BGG98005.1 give the same 942-residue RvRbcS-like translation. BGG98006.1 and BGG98007.1 give the same 542-residue RvRca-like translation. The [host species record](https://rest.uniprot.org/taxonomy/1112050.json) resolves the taxon. The retained [UniProt search](https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1112050&format=json&size=500) returned three unrelated proteins. Assigning one of those accessions to the captured plastid would misidentify the protein.

The [source assessment](kleptoplasty-mechanism-assessment-2026-12-17.json) lists the observations and limits for each source.
