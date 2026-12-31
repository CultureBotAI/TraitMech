# How common are slow growers in a yeast clone?

Two transcription factors, Msn2 and Msn4, help explain why some parts of the yeast growth rate distribution are more populated than others. How often a particular cell changes its growth rate is a separate question. The [trait record](../data/traits/physiology/diversifying_bet_hedging.yaml) now distinguishes those two observations.

## Reading the two panels of Figure 6

[Li and colleagues](https://doi.org/10.1371/journal.pgen.1007744) compared microcolonies in the FY4 background. In panel A the height of each cumulative curve gives the fraction of microcolonies at or below a given growth rate. The vertical scale follows a square root, which makes the low end easier to see. Over that part of the graph, the FY4 curve lies above the other three curves. The curves cross elsewhere.

| Figure 6A group | Microcolonies | Skew compared with FY4 |
| --- | ---: | --- |
| FY4 | 14,470 | Reference |
| Msn2 comparison | 14,899 | Fewer slow growers |
| Msn4 comparison | 11,729 | Fewer slow growers |
| Combined comparison | 11,894 | Fewer slow growers |

The authors used the medcouple, a measure of skew that resists outliers. Their tests distinguished each group from FY4. The pairwise tests among the three remaining groups did not detect a difference. This leaves the size of any additional effect uncertain. The counts in the table refer to microcolonies. They give neither the number of independent cultures nor the number of changes within families.

Panel B compares five groups and measures fluorescence from a Tsl1 reporter. Fluorescence remained higher in slower growers in the Msn4 comparison but stayed near background across growth rates in the Msn2 comparison. A difference in the fraction of slow growers can therefore coexist with a persistent relationship between fluorescence and growth.

[Levy and colleagues](https://doi.org/10.1371/journal.pbio.1001325) observed growth changes in both directions among relatives. The [earlier assessment](../research/diversifying_bet_hedging-survival-research-2026-12-26.md) covers the trade-off between growth and survival. Together these findings explain why variation within this clone matters for risk spreading. The Msn2 and Msn4 comparisons alone cannot establish risk spreading, the cause of a transition or an advantage over many environmental changes.

## Which proteins do the entries identify?

[Wang and colleagues](https://doi.org/10.1371/journal.pbio.1002041) identify FY4 as a haploid from the S288C lineage. [P33748](https://www.uniprot.org/uniprotkb/P33748/entry) and [P33749](https://www.uniprot.org/uniprotkb/P33749/entry) identify the S288c reference products of *MSN2* (YMR037C) and *MSN4* (YKL062W), respectively. They share all three InterPro annotations in the archived entries. The locus distinguishes the two proteins. The study does not verify each FY4 sequence.

## What the two green algal populations show

[Tang and colleagues](https://doi.org/10.1038/s41467-024-46297-6) checked the separation of the two green forms of *Haematococcus pluvialis* by microscopy. If a closed population starts with only one form and descendants always inherit that form, differences in growth alone cannot introduce the other one. Seeing both forms again therefore matters, provided the initial separation and scoring were accurate. A rare undetected cell would weaken that inference.

After ten days the mean fraction of non-mobile cells was 20.1% among populations started with mobile cells and 17.6% among those started with non-mobile cells. The difference of 2.5 percentage points concerns population composition. A two-sided Welch test on triplicate groups gave P > 0.05. This leaves equivalence unproven. Once both forms exist, growth can change their proportions. The authors also leave open whether non-mobile cells reproduce directly.

Figure 5b reports the endpoint. The dashed arrow in Figure 5c depicts an interpretation. Neither establishes which cells changed or whether transfer to fresh medium elicited the change. The [source inventory](../research/diversifying_bet_hedging-distribution-sources-2026-12-27.json) records the text and figure checks and keeps this question open.
