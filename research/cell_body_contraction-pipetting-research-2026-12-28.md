# How often does Stentor respond to a mechanical disturbance?

[Yan and colleagues](https://doi.org/10.1016/j.cub.2026.06.062) observed shortening in 86.7% of control cells and 24.3% of cells depleted of Sfi1-1 during pipetting. Each cell contributed one observation. The comparison supports a role for Sfi1-1 in the likelihood of a response. It leaves open how quickly a responding cell can finish shortening.

The [graph](../data/traits/physiology/cell_body_contraction.yaml) separates that observation from a second mechanical experiment. The authors filmed cells after a tap on the slide and timed the movement itself. They report 55.5 milliseconds in controls and 152.44 milliseconds in the Sfi1-1 group. The [earlier review](cell_body_contraction-endpoints-research-2026-12-27.md) explains why that interval excludes the wait for movement to start.

## Can the percentages settle how many trials there were?

The Results give four trials with about 50 cells. The Figure 6B caption gives three independent trials and states a count of 50 for each condition. I tested one reading of that count, with exactly 50 cells per trial. Each responding cell would add two percentage points to its trial. The mean percentage across three trials could then change only in steps of two thirds of a point. Across four trials the step would be half a point.

| Group | Responding (%) | Reported spread | Possible totals responding in 3 trials of 50 | Possible totals responding in 4 trials of 50 |
| --- | ---: | ---: | ---: | ---: |
| Control | 86.7 | 4.5 | 130 | None |
| Sfi1-1 | 24.3 | 8.4 | None | None |
| Sfi1-2 | 46.3 | 3.4 | None | None |
| Sfi1-3 | 72 | 10.4 | 108 | 143–145 |

The totals use only the displayed percentages in the Results, including a half-point allowance on either side of the whole number 72. The caption prints that last proportion as “0;72”. I used the value in the Results throughout.

The caption identifies the error bars as standard errors of the mean (SEM). Even the 130 possible control responses across three trials cannot be divided among those trials to give an SEM that rounds to 4.5 points. I checked each possible division using the sample standard deviation of trial percentages divided by the square root of the number of trials.

Allowing **49 to 51 cells per trial** changes the result. For each group separately, at least one combination of trial proportions gives both the reported mean and SEM within rounding under **either** trial count. The percentages therefore cannot distinguish three trials from four. The combinations are hypothetical.

## Do the reported tests resolve the discrepancy?

The Methods mention Student’s t test. Assuming independent trials with equal variance and interpreting the spreads as SEMs, I calculated two-sided comparisons with the control. These calculations use the summaries directly and allow trial sizes to vary.

| Comparison | Reported p | Calculated p with 3 trials per group | Calculated p with 4 trials per group |
| --- | ---: | ---: | ---: |
| Sfi1-1 | 0.0015 | 0.00281 | 0.000607 |
| Sfi1-2 | 0.00026 | 0.00201 | 0.000374 |
| Sfi1-3 | 0.11 | 0.264 | 0.242 |

Neither column reproduces the printed values, even allowing for rounding. Both give the same decisions at 0.05. The study reports that depleting Sfi1-2 also affected Sfi1-3 and vice versa. The comparison with Sfi1-1 provides the clearest evidence for an individual protein.

The [source inventory and calculations](cell_body_contraction-pipetting-sources-2026-12-28.json) give the rounding intervals and checks. I used the archived manuscript and captions. The original Figure 6 image, supplementary controls, trial counts for individual groups and details of any pairing remain unavailable. The graph keeps the direction of the observed effect and leaves the statistical discrepancy open.
