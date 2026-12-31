# Facultative growth and the fate of nitrate

The [record](../data/traits/environment/facultative_oxygen_preference.yaml) asks whether one organism can grow both with and without oxygen. [Escherichia coli](https://doi.org/10.1007/BF00871629) can use oxygen, respire with other electron acceptors or ferment. The word *facultative* leaves open which conditions favor growth. For example, the authors of the [Anoxybacillus K1 study](https://doi.org/10.1099/ijs.0.02643-0) reported aerobic growth and a preference for anaerobic growth.

## Why nitrate disappearance is ambiguous

[Olaya-Abril and colleagues](https://doi.org/10.3389/fmicb.2018.01137) compared *Paracoccus denitrificans* Pd1222 under different oxygen conditions. Table 1 gives the following means for cultures with nitrate as the sole nitrogen source.

| Culture | Absorbance at 600 nm | Nitrate consumed (mM) | Dinitrogen produced (mM) |
| --- | ---: | ---: | ---: |
| Den-N, anaerobic | 0.30 | 19.2 | 7.3 |
| Den-N, anaerobic | 0.91 | 30 | 14.2 |
| Aer-N, aerobic | 0.30 | 1.2 | 0 |
| Aer-N, aerobic | 0.91 | 10 | 0 |

Both cultures grew and consumed nitrate. Only the anaerobic comparison yielded measurable dinitrogen. The authors attributed aerobic nitrate use to nitrogen assimilation. Starting nitrate differed between the two conditions, so the table cannot isolate an oxygen effect on growth rate. The Results call the later sample stationary and the table note calls it late exponential. Absorbance identifies it unambiguously.

## What each terminal enzyme explains

The [oxidase comparison](https://doi.org/10.1111/j.1365-2958.1994.tb00414.x) describes three terminal oxidases. [P08305](https://www.uniprot.org/uniprotkb/P08305/entry) represents one form of subunit I of the aa₃ enzyme, encoded by *ctaDI*. The *ctaDII* product can also supply that function. The [oxidase study](https://doi.org/10.1073/pnas.1100950108) relates oxygen reduction to generation of a proton gradient. The [oxidase record](../data/traits/physiology/oxidase_activity.yaml) distinguishes the assembled enzyme from the activity and its catalytic subunit.

In the [denitrification pathway](../data/traits/metabolism/denitrification.yaml), [NosZ](https://www.uniprot.org/uniprotkb/Q51705/entry) catalyzes the final conversion of nitrous oxide to dinitrogen. [Bergaust and colleagues](https://doi.org/10.1099/mic.0.054148-0) reported nitrous oxide accumulation when this step was lost. The affected strain still had a positive estimated anoxic growth rate. A different final gas therefore indicates a change in how far denitrification proceeded.

Table 2 gives wild-type DSM413 growth estimates of 0.218 per hour with oxygen and 0.126 per hour without oxygen. The authors inferred rates from changes in oxygen reduction and gas production. For the NosZ-deficient strain they used nitrous oxide accumulation. That strain came from the Pd1222 background. These differences limit quantitative comparisons with DSM413.

The [earlier synthesis](traits/environment/facultative_oxygen_preference-deep-research-falcon.md) distinguishes growth from survival. The [previous Bacillus citation](https://doi.org/10.3390/ijms25021277) concerns *E. coli*. It cannot support the former organism assignment. The [source inventory](facultative_oxygen_preference-respiration-sources-2026-12-28.json) accounts for all eight earlier edges, two citations and both examples.
