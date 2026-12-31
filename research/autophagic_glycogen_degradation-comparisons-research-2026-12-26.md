# Which groups differ in ATG45 expression?

[Isoda et al. (2024)](https://doi.org/10.1016/j.isci.2024.109810) compared three groups of *Saccharomyces cerevisiae* cells at 12 hours. Figure 7C reports the amount of tagged Atg45 protein. Figure 7D reports ATG45 mRNA. Each panel gives three observations per group and reports Tukey comparisons after a one-way analysis of variance.

| Groups compared | Atg45-GFP protein, P | ATG45 transcript, P |
| --- | ---: | ---: |
| MATα and MATa/α | 0.0005 | 0.0342 |
| MATa/α and MATa/a | 0.0085 | 0.1069 |
| MATα and MATa/a | 0.0363 | 0.6504 |

The first row compares haploid and diploid cells. The MATa/α cells have more ATG45 mRNA than the MATα cells. Ploidy and mating type both differ, so the comparison cannot isolate the effect of mating type.

The second row holds ploidy constant. The MATa/α diploids have more tagged protein than the MATa/a diploids. For the transcript, the reported P value exceeds 0.05. This leaves the size of the transcript difference uncertain. Neither panel measures a change from baseline within a group.

This distinction clarifies the [earlier assessment of Figure 7D](../reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.yaml) and the [original history entry](../history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml). The group labels above follow the image and XML. Text extraction from the PDF renders some Greek letters incorrectly. The [source inventory](./autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json) preserves the six reported comparisons.

## Delivery and breakdown are different observations

In Figure 7A the authors locate glycogen in intact autophagic bodies and in the surrounding vacuolar fluid. Panel E follows glycogen in whole-cell lysates. After the early peak, glycogen declines faster in cells lacking Atg45. The authors suggest that delivery into the vacuole may preserve glycogen during this period. The lysate measurement combines the pools that this explanation distinguishes.

The discussion also considers breakdown near the prospore membrane. In [Lam et al. (2014), Figure 1A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC3957589/), the overlay shows partial overlap between a green fusion protein and the red Spo20 marker. The image labels the region and the red marker. Identifying the green protein as Sga1 depends on the caption, which was outside this image check. The image shows neither a glycogen pool nor a product of hydrolysis.

The [record](../data/traits/physiology/autophagic_glycogen_degradation.yaml) therefore keeps the site of breakdown open. A mechanism would need to connect delivery and cleavage of the polymer in the same biological context.
