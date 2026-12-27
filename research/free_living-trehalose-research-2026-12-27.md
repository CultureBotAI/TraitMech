# Trehalose and the osmotic response outside a host

The [free-living record](../data/traits/ecology/free_living.yaml) describes an ecological relationship. A bacterium can live outside a host and also associate with a plant during part of its life. The osmotic response is one observation about cells in the free-living phase. It cannot establish host independence.

## What the comparisons show

[Ledermann et al. (2021)](https://doi.org/10.1128/mBio.00390-21) studied *Bradyrhizobium diazoefficiens*. Three observations explain why the revised graph separates synthesis, cellular trehalose and transport.

| Evidence | Observation | Interpretation |
| --- | --- | --- |
| Figure 2, printed page 5 | Cells lacking the trehalose synthesis route showed reduced viability under ionic and nonionic osmotic stress. The alkaline and oxidative comparisons differed. | The result supports a contribution to the osmotic response. A general role in resistance to all stresses would go beyond this comparison. |
| Results, text citing Figures S4 and S5A | Cells that broke down trehalose failed to accumulate it and resembled cells deficient in synthesis under osmotic stress. | The results implicate the intracellular pool. |
| Results, printed page 7, text citing Figure S5A | With external trehalose, cells lacking OtsA approached wild-type tolerance. Two groups lacking otsCB showed no improvement. | The authors infer uptake. The graph represents an association because these observations do not directly measure transport. |

I checked Figure 2 visually and read the recovery comparison in the article text. Figure 3 concerns symbiosis with a plant. The image for supplemental Figure S5A was outside this review. The archived PDF and XML describe one experiment series.

## What the terms represent

The introduction specifies two glucose units joined through their anomeric carbons in the alpha configuration. This identifies alpha,alpha-trehalose (CHEBI:16551), a child of trehalose (CHEBI:27082). GO:0005992 describes formation of the sugar. GO:0015771 covers transport in either direction. The case for uptake in these cells comes from the comparison above.

The [Paracoccus study](https://doi.org/10.1371/journal.pone.0287947) surveyed genes in six type strain genomes. Gene content cannot tell us whether two solutes substitute for each other under a particular stress. The combined pathway node preserves that survey context. Its PathwayMech link illustrates synthesis in *Escherichia coli*. The two records refer to different organisms.

## Scope of the earlier evidence

The [2026-08-31 history entry](../history/records/free_living/2026-08-31T204506Z-claude-code-ca81b1.yaml) and commit `5d7ef4b88b04891b5421c25985eb6a45b22e5d75` document the earlier review of the salt comparison in [Sugawara et al. (2010)](https://doi.org/10.1128/AEM.02483-09). The wording of the excerpt remains unchanged. Reference 48 in the 2021 paper supplies the DOI, PMID 20023090 and PMC2820964. Its five mentions in two paragraphs establish the citation. The original 2010 passage still needs independent verification. The revised interpretation of recovery rests on the 2021 observations.

The [source manifest](free_living-trehalose-sources-2026-12-27.json) distinguishes 12 passages checked against two articles from one retained historical passage. The local search included ignored files, 2,336 catalog entries and 7,400 archived objects checked by hash. Uncached items, size limits, unexamined archive members and image-only text limit this search. No new material was retrieved or registered.
