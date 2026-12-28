# What would division alone do to the prey nuclei?

A dividing ciliate can give some of its prey nuclei to each daughter. This would lower the average number per host even if every nucleus survived. [Jacobs and colleagues](https://doi.org/10.1093/ismejo/wrag204) offer this explanation alongside digestion and removal for *Mesodinium chamaeleon*. The distinction matters for [karyoklepty](../data/traits/physiology/karyoklepty.yaml). A count per cell cannot identify what happened to an individual nucleus.

## Compare the two measurements

The Methods report clearance of free *Storeatula major* on day 4. I compared that day with day 7, the last day with both measures. Figure S2 labels the ratio in its bottom panel as prey per host. The supplementary caption agrees. The Methods reverse the species names when describing the decline. The plotted ratio starts near ten prey per host and approaches zero, consistent with the feeding description.

| Quantity read from the supplement | Day 4 | Day 7 |
| --- | ---: | ---: |
| Prey nuclei per ciliate, Figure S1A | 3.25 | 2.20 |
| Ciliates examined, Figure S1A | 4 | 5 |
| Host density in thousands per mL, Figure S2, top | 19.9 | 26.8 |

The microscopy and population experiments **used different samples**. The comparison below asks what the microscopy counts would look like if that population grew at the rate in Figure S2. It cannot recover an observed number of prey nuclei per milliliter.

## How much growth would explain the drop?

Suppose the total number of retained prey nuclei stays fixed in a constant volume. Division distributes that pool among more hosts. A decline from 3.25 to 2.20 nuclei per host would then require the host population to grow by a factor of 3.25 / 2.20, or about **1.48**.

The two density points give a factor of about **1.35**. At that growth rate, division alone would predict about **2.41 nuclei per host** on day 7. This exceeds the plotted mean by about 0.21. The day 7 bar extends from about 1.47 to 2.93. Pairing the low day 7 density with the high day 4 density gives a growth factor of about 1.12. Pairing the opposite ends gives about 1.63. The required factor lies between them.

The captions describe standard errors. Combining the ends of the bars checks how sensitive the calculation is to the plotted values. It gives no confidence interval or test of whether the pool stayed constant. The [source inventory](karyoklepty-dilution-sources-2026-12-28.json) records the tick positions, marker centers and bar ends. I used a linear scale for Figure S1A and a logarithmic scale for the unevenly spaced density ticks in Figure S2. Values in the table are rounded after reading the plots.

## What the images show

Figure 1 distinguishes prey nuclei after the centrin outline of the prey covering disappears. Loss of that outline leaves the fate of the covering open. Figure S1B plots counts of nuclei against counts of distinguishable plastids. The counts track each other closely, with some points off the dotted equality line. Even perfect agreement within each cell would leave the distribution of organelles between daughters unresolved.

The images and counts therefore support persistence of prey nuclei in the population. They cannot distinguish partition at division from digestion or expulsion. The [earlier RNA comparison](karyoklepty-chamaeleon-research-2026-12-26.md) explains the separate evidence for nuclear activity.
