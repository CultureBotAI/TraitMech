# Can grouping spores explain where both germ tubes start?

[Robinson (1973)](https://doi.org/10.1111/j.1469-8137.1973.tb02113.x) counted where *Geotrichum candidum* spores began to grow near an opening. In the first three rows of his tables, fewer radial pairs had both starts on the side nearer the opening than **any** grouping of the single-spore results would allow. The difference depends on how the spores lie relative to the opening.

## A worked example from the third row

In Table 1, 85 of 100 single radial spores started at the end nearer the opening. Imagine grouping the scores into 50 pairs. The 15 other scores can occupy at most 15 different pairs. That leaves at least 35 pairs with two nearer starts. At most 42 such pairs are possible because each needs two of the 85 scores.

In Table 2, the nearer member of each radial pair always started at the end facing the opening. Only eight of the 50 farther members used a corner facing the opening, beside the nearer member. If the two columns describe the same 50 complete pairs, **eight pairs** had both starts on the nearer side. That is at least 27 fewer than the single-spore comparison permits.

## All five rows

Figure 2 and the diagrams in Tables 1 and 2 distinguish two arrangements. Radial pairs lie in line with the opening. Tangential pairs lie across that line. Each cell of the table below counts pairs with **two** nearer starts out of 50. The counts of individual spores are in the [source inventory](aerotropism-joint-sources-2026-12-28.json).

| Printed row | Radial singles regrouped | Radial pairs | Tangential singles regrouped | Tangential pairs |
| --- | ---: | ---: | ---: | ---: |
| 1 | 49 | 37 | 47–48 | 44–47 |
| 2 | 47–48 | 30 | 45–47 | 46–48 |
| 3 | 35–42 | 8 | 28–39 | 25–37 |
| 4 | 0–24 | 0 | 0–17 | 0–18 |
| 5 | 0–24 | 1 | 0–15 | 0–16 |

The calculation assumes that each group of 100 paired spores comprises 50 complete pairs and that each spore contributes one score. Robinson pooled the two members of tangential pairs. With *k* nearer starts, the smallest possible number of double starts is the larger of zero and *k* minus 50. The largest is half of *k* rounded down. Every integer in between is possible. These are limits on the missing joint counts. No independence assumption or estimate of sampling error enters the calculation.

The tangential intervals overlap in every row. A tangential spore can start at a free corner that faces both away from its neighbor and toward the opening. For the farther radial spore, the corners nearest the opening lie next to its partner. The [earlier analysis](aerotropism-pairs-research-2026-12-27.md) explains how the two cues can point to different sites.

## What remains open

The comparison preserves the recorded scores. It does not move real spores or follow a spore from isolation into a pair. In particular, the radial comparison scores the nearer end for a single spore and the adjacent corners for the farther partner. The diagrams show different available sites. The samples and sites differ, so the arithmetic cannot establish a causal effect of contact, coordination between partners or oxygen sensing.

The [aerotropism record](../data/traits/physiology/aerotropism.yaml) distinguishes emergence from [later bending](aerotropism-orientation-research-2026-12-26.md). The tables give no turning frequencies. The proposed oxygen gradient remains unmeasured in this comparison.
