# What does it mean for a Stentor cell to contract more slowly?

[Yan et al.](https://doi.org/10.1016/j.cub.2026.06.062) measured the interval from the first visible shortening to the end of contraction. A cell can start moving promptly and still take longer to finish. The [cell-body contraction graph](../data/traits/physiology/cell_body_contraction.yaml) now separates mechanical and electrical responses so this timing result stays with the experiment that measured it.

## What the observers counted

| Observation | Quantity | Interpretation |
| --- | --- | --- |
| Mechanical disturbance, Figure 6B | Fraction of cells that contracted | The Results give four trials and the caption gives three. |
| Mechanical tap, Figure 6C | Duration and final length divided by initial length | The authors report longer durations for both comparisons. They did not time the delay from the stimulus to the first movement. |
| Electrical response, Figure 6D–F and I–J | Fraction that contracted fully | Partial and absent responses both fell outside the numerator. The control value printed in J conflicts with the stated direction. The centrin3 edge relies on panel I for that direction. |
| Electrical response, Figure 6G–H and K–L | Final length divided by initial length among responders | The authors included complete and partial responses and excluded cells that did not shorten. The recordings could not resolve duration. |

The distinction affects how to read the graph. Sfi1 contributes to timely completion in the mechanical comparison and to the fraction of full responses in the electrical comparison. The centrin3 result concerns electrical responses. The graph makes no claim about a centrin3 effect on the duration of mechanically evoked shortening. Both paths could share machinery.

## A check on the spread values in Figure 6C

The caption reports differences in duration and describes both comparisons of length ratios as nonsignificant. It gives values after a ± sign without identifying those values as standard deviations (SD) or standard errors of the mean (SEM). The panel B description of error bars applies to a different plot.

I calculated two-sided, independent, equal-variance t tests from the displayed values, treating the centres as means and using the listed counts of 14 controls, 15 cells in the first comparison and 13 in the second. Under the SEM assumption I converted each spread to an SD by multiplying by the square root of its group size. These are conditional calculations from the caption.

| Quantity compared with control | Group | Calculated p if SD | Calculated p if SEM |
| --- | --- | ---: | ---: |
| Duration | Sfi1-1 | 7.75e-05 | 0.237 |
| Duration | Sfi1-2 | 5.78e-06 | 0.128 |
| Length ratio | Sfi1-1 | 0.174 | 0.717 |
| Length ratio | Sfi1-2 | 0.000391 | 0.283 |

The SD interpretation reproduces the reported timing thresholds but gives a small p value for the second length comparison. The SEM interpretation yields two nonsignificant length comparisons and loses both timing differences. Using Welch’s test or checking the corners of the displayed rounding intervals preserved this pattern at the 0.05 level. The [source inventory](cell_body_contraction-endpoints-sources-2026-12-27.json) includes the inputs, assumptions and calculations.

The paper could have used different conventions for the two quantities or different analysis units. These checks cannot determine which convention the authors used. The graph retains the reported direction of the timing effect and leaves the comparison of final lengths open. A nonsignificant result alone cannot establish equal shortening.

## Which video shows the response?

The electrical assay description refers to Video S1 for a full response. The supplementary list describes S1 as a localization series for Figure 3. It describes S2, S3 and S4 as full, partial and delayed responses to mechanical stimulation. Replacing S1 with S2 would still leave a mismatch in stimulus.

I checked the archived manuscript text and captions. The original Figure 6 image, control panels and movies were unavailable for inspection. The [earlier comparison](cell_body_contraction-spirostomum-research-2026-12-27.md) covers the two trial counts and the separate observations in *Spirostomum*.
