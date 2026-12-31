# Did a retained prey nucleus divide with its host?

[Kim and colleagues (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5359308/) saw dividing *Mesodinium rubrum* cells. They saw no sign of division in **723 central prey nuclei**. The distinction matters for [karyoklepty](../data/traits/physiology/karyoklepty.yaml). Each observation shows a nucleus at one time. It does not reveal which daughter later received it.

## Where the counts come from

The [earlier assessment](karyoklepty-inheritance-research-2026-12-27.md) correctly added the diameter rows in Table 1 but left the authors’ larger count unexplained. The two Results sections supply the numbers used in the Discussion.

| What the authors counted | First experiment | Second experiment | Sum |
| --- | ---: | ---: | ---: |
| Central prey nuclei examined for division | 388 | 335 after refeeding | 723 |
| Central prey nuclei in the diameter table | 255 | 8 at baseline, then 293 and 42 | 598 |
| Extra prey nuclei examined for fusion | 181 | 1,959 | 2,140 |

In the first experiment the diameter row covers days 0–11. The Results give 133 more observations for the division check. The methods say that the last sample of the first experiment, on day 29, supplies the baseline of the second. Table 1 includes eight central nuclei at that baseline. The second division check starts on day 0.5. Its count equals the sum of the two post-refeeding diameter rows, 293 + 42.

This accounts for the difference between the totals, 133 − 8 = 125. The paper gives no identifiers to match individual observations across the two counts. The arithmetic leaves their precise overlap unknown.

The authors also looked for extra prey nuclei fusing with each other or with a central nucleus. They saw no such event. Table 1 and the Results agree on the two counts. The second Results section transposes the letters in EPN, the abbreviation for extra prey nucleus.

## How informative is a zero count?

Consider an illustration in which every fixed observation has the same independent chance *p* of showing division. With *n* observations the probability of seeing none is (1 − *p*)ⁿ. Setting that probability to 0.05 gives a one-sided 95% upper limit of 1 − 0.05^(1/*n*).

| Hypothetical sample | Upper limit on the fraction visibly dividing |
| --- | ---: |
| 388 observations | 0.769% |
| 335 observations | 0.890% |
| 723 observations with one common probability | 0.413% |

These calculations illustrate the assumptions needed to interpret a snapshot count. Cells share a sampling time and culture. The two experiments also differ in feeding history. Independence and constant visibility are unverified. Even with those assumptions, a brief visible stage could make division hard to catch. The percentages cannot bound the chance that a nucleus divides during a host generation.

## Which inheritance routes remain possible?

[Kim et al. (2016)](https://pubmed.ncbi.nlm.nih.gov/28073468/) report division of cryptophyte nuclei without distinguishing central and peripheral positions in the abstract. [Nam et al. (2016)](https://pubmed.ncbi.nlm.nih.gov/28073503/) suggest fusion from changes in size and number in a Korean isolate identified as *M. cf. rubrum*. These accounts concern different observations. The latter retains a tentative species identification.

In the Danish isolate MBL-DK2009, the 2017 authors propose that one daughter inherits the central nucleus and that an extra nucleus can take its place in the other daughter. Fixed samples do not trace either inheritance or relocation in that lineage. Both links remain open. The [source inventory](karyoklepty-division-sources-2026-12-28.json) records the original count locations, the conditional calculation and its limits.
