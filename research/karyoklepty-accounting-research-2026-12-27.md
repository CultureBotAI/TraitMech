# How many descendants keep a prey nucleus?

In [Kim et al. (2017)](https://doi.org/10.3389/fmicb.2017.00423), the answer depends on what the authors counted. Figure 9 follows three nuclei through an imagined family tree. Figures 5–7 describe samples of a population. The difference matters when interpreting [karyoklepty](../data/traits/physiology/karyoklepty.yaml), the selective retention and use of prey nuclei.

## The three nuclei in Figure 9

The authors start with a *Mesodinium rubrum* cell that has acquired three nuclei from *Teleaulax amphioxeia*. One moves to the center, leaving two in the periphery. After division, a daughter that receives a peripheral nucleus can move it to the center. The illustration keeps the total at three.

| Rounds of division | Hosts | Central nuclei | Peripheral nuclei | Hosts with a central nucleus |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 2 | 100% |
| 1 | 2 | 2 | 1 | 100% |
| 2 | 4 | 3 | 0 | 75% |
| 3 | 8 | 3 | 0 | 37.5% |

The caption assigns the accompanying micrographs to days 0, 1, 4, 8, 13 and 19. The fixed samples show different cells at different times. The prediction that three of eight descendants carry a central nucleus follows from the model. The authors did not follow one founder into eight descendants in those images.

## What the samples can establish

In the group with the most prey, the authors report that more than 80% of hosts had a central prey nucleus from day 4 to day 13, over five divisions. Extending the illustration to five rounds with no new nuclei would give at most three hosts with a central nucleus among 32 descendants. That calculation assumes the same three starting nuclei, no nuclear division and no further acquisition. None of those assumptions follows from the population percentage.

The authors report prey below detection on day 16 in that group. On day 10, the Results compare prey abundance with its initial value. The stars in Figure 5 compare prey with the number of hosts at the same time. Both descriptions use 1%, with different denominators. The authors also diluted the cultures on day 10. Counts from before and after that dilution need to be distinguished.

## Counting nuclei and counting hosts

Figure 7 estimates nuclei per milliliter by multiplying host density by the mean number of nuclei per host. Just after dilution, about half of the retained nuclei in the high prey group were peripheral. Six days later the authors detected none in that category, while total nuclear density had changed little.

If total density stayed exactly constant and the peripheral share fell from one half to zero, the number of central nuclei per milliliter would double. With at most one central nucleus per host, the fraction of hosts carrying one would stay the same if host density doubled. It would halve if host density quadrupled. These examples illustrate the effect of the denominator. The [source inventory](karyoklepty-accounting-sources-2026-12-27.json) records the calculations and assumptions.

The counts are consistent with movement of peripheral nuclei to the center. Gains and losses could also offset each other. The [earlier inheritance assessment](karyoklepty-inheritance-research-2026-12-27.md) considers nuclear division. The [size comparison](karyoklepty-nuclear-size-research-2026-12-27.md) considers fusion. None of these counts shows how a particular prey nucleus escapes digestion or how the ciliate uses it.

I checked the archived article and captions for the Danish isolate MBL-DK2009. This pass did not include a fresh inspection of the original figure images or individual cell trajectories.
