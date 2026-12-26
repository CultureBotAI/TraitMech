# Growth and survival in a yeast lineage

In a benign environment, a fast-growing yeast cell can leave many descendants. If conditions change abruptly, a smaller family can have the better chance of leaving any descendants at all. The [graph](../data/traits/physiology/diversifying_bet_hedging.yaml) describes two contributions to this form of risk spreading.

## How can one family occupy different growth states?

[Levy, Ziv and Siegal](https://doi.org/10.1371/journal.pbio.1001325) observed variation in wild-type populations and followed individual families carrying a fluorescent marker. The arrows in Figure 2B point to bright, slowly dividing cells in expanding colonies. In [Video S3](https://doi.org/10.1371/journal.pbio.1001325.s016), dimmer cells multiply beside a small bright group on the right. The two observations illustrate changes in opposite directions before heat stress. The movie begins with several cells already present, so it cannot supply a complete pedigree.

The authors interpret changes within the same culture conditions as evidence for switching independent of the prevailing environment. They excluded closely spaced colonies from the analysis. They could not rule out every local cue. Their interpretation in Box 1 leaves the evolutionary advantage of the distribution open.

## What does Tsl1 explain?

Figure 3C asks whether at least one cell in each microcolony survived. Across both genotypes, colonies that had grown more slowly were more likely to have a survivor. The authors compared models that included growth rate, TSL1 genotype and their interaction. Removing either main effect worsened the fit. Adding the interaction gave no significant improvement. That distinction determines where the protein belongs in the graph.

| Claim | What the comparison establishes |
| --- | --- |
| Tsl1 helps yeast survive heat stress | The genotype comparison supports a contribution after accounting for growth rate. Figure 3D gives separate evidence at the population level. |
| Tsl1 provides a greater benefit to slow growers | The model comparison leaves this open. |
| Tsl1 controls entry into slow growth | The survival measurements do not measure switching. |

[Li et al.](https://doi.org/10.1371/journal.pgen.1007744) also observed the relationship between prior growth and survival in the wild-type reporter background in Figure 9. [Arabaciyan et al.](https://doi.org/10.3389/fcell.2021.607628) used a different fluorescent tag and sorted cells by initial fluorescence. Which group grew faster varied among replicates. Fluorescence alone is an unreliable guide to what sets a cell’s growth rate across those assays.

The species example covers the reported observations in *Saccharomyces cerevisiae*. [P38427](https://www.uniprot.org/uniprotkb/P38427/entry) identifies the S288c reference subunit. The experimental reporter attaches GFP to Tsl1. The graph attributes neither the decision to switch nor direct sugar synthesis to the subunit.

The [earlier comparison](diversifying_bet_hedging-lineage-research-2026-12-26.md) asks what initiates a change of state. That question remains open. The [source inventory](diversifying_bet_hedging-survival-sources-2026-12-26.json) records the evidence for the narrower survival claim and the limits of each comparison.
