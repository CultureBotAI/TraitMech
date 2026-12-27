# What did the yeast vacuole break down?

[Isoda et al.](https://doi.org/10.1016/j.isci.2024.109810) followed a fluorescent fusion of Gsy2, a yeast glycogen synthase. The vacuole breaks down the protein portion of the reporter and releases relatively stable GFP. This is evidence for [autophagy](../data/traits/physiology/autophagy.yaml) of a protein. It leaves the fate of the glucose polymer open.

## Why the glycogen background matters

In Figure 1C, Gsy2 partitions into the pellet with endogenous glycogen. The soluble control Pgk1 largely remains in the supernatant. Figure 5A shows recovery of Gsy2 and the receptor Atg45 with added glycogen in separate samples. The N-terminal region of Atg45 also sediments with glycogen. Neither isolated half of the receptor reproduces the effect of the full protein on reporter processing in Figure 5B.

Figure 3D compares Gsy2 processing at 48 hours. Each pair has its own reference set to one. The plotted values are relative measurements, so the heights in different pairs cannot establish absolute rates.

| Background | Effect of losing Atg45 on the Gsy2 reporter | Reported P |
| --- | --- | --- |
| Glycogen-producing | Less free GFP relative to the reference | 0.0250 |
| Glycogen-deficient | No clear difference from the reference | 0.2837 |

The paper reports three observations per group and separate Welch tests. A difference between the two P values is insufficient to establish a statistical interaction. Figure 4B provides a complementary observation. With more Atg45, the reporter releases free GFP earlier.

## What connects the receptor to autophagy?

Figure 5C shows that tagged Atg45 accompanies GFP-Atg8 in a precipitate. Recovery is weaker for the altered Atg8-interacting motif. In the separate assay in Figure 5D the same motif change reduces Gsy2 processing, with residual activity. Figure 6D also implicates the C-terminal region. The graph records an interaction without assuming that purified proteins bind directly or that this motif explains all activity.

Figure 2D shows impaired turnover of Gsy2 in the absence of Atg2 or Atg17. The comparison with Pgk1 in Figure 2E helps distinguish broader defects from the stronger effect on Gsy2 seen with loss of Atg24. The carbohydrate images in Figures 2B and 4D–E used cells lacking Atg15 to preserve autophagic structures. These preparations cannot demonstrate subsequent carbohydrate hydrolysis. For Figure 2C, the final sample size reads 55 on the plot and 52 in the caption. This assessment does not use that count.

The [separate glycogen degradation record](../data/traits/physiology/autophagic_glycogen_degradation.yaml) still needs evidence that connects vacuolar delivery with breakdown of the polymer. The [source inventory](autophagy-gsy2-sources-2026-12-27.json) records the original panels, excerpt locations, reference protein and limits of this reading.
