# Which Stentor responses count as cellular contraction?

A cell that draws its body in partway already meets the [definition of contraction](../data/traits/physiology/cellular_contraction.yaml). In [Yan et al.](https://doi.org/10.1016/j.cub.2026.06.062), the caption to Figure 6F distinguishes cells that shorten partway after an electrical pulse from cells that stay extended. The full-response count groups those two outcomes together. The length comparison retains the first group and excludes the second.

The graph now gives partial shortening its own path from electrical stimulation to the trait. The Sfi1 and centrin 3 comparisons concern **full** responses. They cannot establish how often cells shortened partway or identify a protein responsible for that outcome. The [bounds on any shortening](cellular_contraction-responses-research-2026-12-27.md) still apply. The record treats shortening of the body, coiling of a stalk and withdrawal of axopodia separately.

## What the three stimuli establish

- During pipetting, 86.7% of controls and 24.3% of cells depleted of Sfi1-1 contracted. The paper reports one observation per cell. It does not say how the observers classified partial responses here. The [trial counts disagree](cell_body_contraction-pipetting-research-2026-12-28.md).
- After a tap, the authors timed movement from onset to completion. They report 55.5 ms in controls and 152.44 ms in the Sfi1-1 comparison. The [timing analysis](cell_body_contraction-endpoints-research-2026-12-27.md) explains why these values leave the wait for onset open.
- After a pulse, fewer cells in the comparisons below shortened fully. Panel D uses the control in the same medium. I omitted panel J because its printed control conflicts with the direction described in the caption. Cross-depletion limits attribution of the Sfi1-2 result to that protein alone.

## How much do the electrical comparisons depend on the analysis?

The captions label the spreads as standard errors of the mean (SEMs). I used the stated numbers of independent units for two-sided t tests on group percentages. Panel D reports four biological replicates for controls and six per Sfi1 comparison. E gives three trials per group. I gives three biological replicates, each with three technical repeats. I counted each biological replicate once.

| Panel | Comparison | Full in controls | Full in comparison | Reported p | Equal variances | Welch | Lower bound on paired p |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D | Sfi1-1 | 97% | 84% | 0.005 | 0.1895 | 0.134 | — |
| D | Sfi1-2 | 97% | 76% | 0.006 | 0.2041 | 0.1439 | — |
| E | Sfi1-1 | 93% | 70% | 0.015 | 0.05559 | 0.06178 | 0.001732 |
| E | Sfi1-2 | 93% | 72% | 0.025 | 0.2508 | 0.2739 | 0.06699 |
| I | centrin 3 | 96% | 59% | 0.0000053 | 0.03152 | 0.06919 | 0.0323 |

The equal-variance and Welch columns use independent groups. For the equal-variance test I converted each SEM to a standard deviation by multiplying by the square root of the replicate count. Welch’s test allows different variances. For centrin 3 the choice changes which side of 0.05 the result falls on. The direction of the difference is the same.

**Rounding cannot explain the five discrepancies under either independent model.** I allowed each percentage and SEM to vary by half a percentage point. To bound the smallest possible p, I increased the difference by one point and reduced each SEM by half a point. For Welch’s test I also allowed the largest possible degrees of freedom, the sum of the two replicate counts minus two. Even these lower bounds exceed the upper rounding limits of the printed p values.

The last column allows pairing wherever the group sizes agree. Even with perfect positive correlation, the SEM of paired differences is at least the absolute difference between the group SEMs. For centrin 3, the displayed SEMs are 3 and 11 points. Allowing for rounding leaves a gap of at least 7 points and a mean difference of at most 38. With two degrees of freedom, a t statistic no larger than 38/7 gives p of at least 0.032. The same reasoning rules out the printed value for Sfi1-2 in E. It leaves the value for Sfi1-1 in E possible. The captions do not establish pairing.

The [source inventory and calculations](cellular_contraction-stimuli-sources-2026-12-28.json) record the assumptions and bounds. The original observations, weighting, analysis units, Figure 6 images, movies and supplementary controls remain unverified. The graph preserves the observed direction and leaves the strength of statistical support open.
