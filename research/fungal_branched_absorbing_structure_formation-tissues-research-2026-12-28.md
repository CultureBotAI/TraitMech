# Which part of the fungus supplied the RNA?

[Wang et al.](https://doi.org/10.1111/pbi.14006) measured three fungal transcripts in mycelium outside roots. Can those measurements explain [how a cluster of fine branches forms on a runner](../data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml)? The answer depends first on which tissues the authors sampled.

## The choice of comparison changes the result

In [Figure S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10037146/), **Myc** denotes colonized *Medicago truncatula* roots and **Arb** denotes arbuscules in those roots. **ERM** denotes external mycelium from carrot root culture. Supporting Methods S1 gives the same assignments. The two ERM columns are labeled ERM-1 and ERM-3. The figure gives no value for ERM-2.

| Fungal transcript | Colonized roots (Myc) | Arbuscules (Arb) | External mycelium (ERM) |
| --- | ---: | ---: | ---: |
| RiSte11 | 4.23 | 2.77 | 3.20 |
| RiPbs2 | 7.80 | 6.73 | 6.95 |
| RiHog1 | 7.00 | 6.67 | 8.15 |

Each entry is the mean of the printed log₂(FPKM + 1) values, rounded here to two decimals. Myc and Arb have three columns each. ERM has two. The [source inventory](fungal_branched_absorbing_structure_formation-tissues-sources-2026-12-28.json) includes the individual readings and the sample labels.

For RiSte11 and RiPbs2, the external mean falls below the mean for colonized roots and above the mean for arbuscules. RiHog1 has a higher external mean in both comparisons. These differences describe the plotted values. Host plant and tissue both change between the internal and external samples, so the differences cannot be attributed to tissue alone.

## Where the protein evidence applies

The three accession labels in the figure identify reference sequences that match the three protein examples in the [arbuscule graph](../data/traits/morphology/fungal_arbuscule_formation.yaml). The evidence for that graph comes from [measurements of arbuscules inside roots](fungal_arbuscule_formation-compartments-research-2026-12-27.md).

The external samples provide no separate measurement for a runner tip, a cluster that is starting to branch or a mature cluster. Even with the protein identities resolved, the study leaves open what causes repeated forks into finer hyphae at one site on a runner.
