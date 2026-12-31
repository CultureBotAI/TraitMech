# How a rod maintains its width as it grows

Two measurements answer different questions. The first traces width
along one cell as it grows. The second compares diameters across
groups of cells.

## Width along a single cell

In [the Caulobacter time series](https://doi.org/10.1111/mmi.12811),
the body of wild-type CB15N stayed close to 0.7 µm across as it
lengthened. A cell with altered MreB could develop thin and wide
regions at the same time. The comparison supports a role for MreB
in keeping the growing rod uniform. It leaves open what sets the
absolute diameter.

The authors divided each cell image into short segments. Projected
area divided by segment thickness gives an estimate of the local
width. In Figure 3, 5,780 segments came from 143 cells in one group
and 8,672 from 166 cells in the other. Treating each segment as an
independent cell would exaggerate the sample size.

The paper calls the bacterium *Caulobacter crescentus*.
[UniProt](https://www.uniprot.org/uniprotkb/A0A0H3C7V4/entry)
identifies the native MreB of CB15N under *Caulobacter vibrioides*.
The localization images follow tagged proteins.

## Diameter across groups

In [*Bacillus subtilis*](https://doi.org/10.1038/s41564-019-0439-0),
a greater contribution from the Rod complex favored narrower cells.
The contribution from class A penicillin-binding proteins had the
opposite effect. Changing both together could preserve the diameter.

The reference group in Figure 1b was strain PY79. Supplementary
Table 6a gives a mean of 754.70 nm, a standard deviation of 81.19 nm
and a median of 749.6 nm across 466 measurements. This comparison
is separate from the changes in expression shown in panels c to e.

## When the parent category is more informative

The [cell width definition](https://w3id.org/metpo/1000882) concerns
the shorter dimension in a planar view. A whole profile, a range
that touches two categories or a value with substantial variation
can be difficult to assign to one interval.

* [*Oceanimonas pelagia*](https://doi.org/10.1007/s10482-024-01948-y)
  measured approximately 0.5–0.6 µm wide. Two adjacent categories
  include 0.5 µm.
* [*Allocellulophaga tsushimaensis*](https://doi.org/10.1007/s10482-026-02275-0)
  measured 0.55 ± 0.17 µm across. The detailed description includes
  the spread around the central value. The abbreviated account
  omits it.

The [source manifest](cell_width-causal-sources-2026-12-17.json) records the evidence for each step and the limits of the comparisons.
