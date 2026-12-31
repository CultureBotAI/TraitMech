# Facultatively aerobic growth and the fate of propionate

The [record](../data/traits/environment/facultatively_aerobic.yaml) uses two observations together. The same organism grows with oxygen and can also grow without it. [Anoxybacillus strain JW/VK-KG4](https://doi.org/10.1007/s00792-005-0479-7) doubled on glucose in 34 minutes with oxygen and 40 minutes without it. The authors found lactate and acetate even with oxygen. The [later taxonomic study](https://doi.org/10.1007/s00203-022-03201-4) places this strain in *A. ayderensis*.

## When did the extra growth occur?

[Dank and colleagues](https://doi.org/10.1111/1462-2920.15532) followed *Propionibacterium freudenreichii* DSM 20271 through successive changes in the carbon source. Table 1 gives cumulative biomass yield in grams of cell dry weight per mole of lactate. Each row below gives the yield reached by the end of that phase.

| Oxygen supply | Carbon source being consumed | Maximum growth rate per hour | Cumulative yield |
| --- | --- | ---: | ---: |
| Anaerobic | Lactate | 0.078 | 8.6 |
| Microaerobic | Lactate | 0.100 | 11.6 |
| Microaerobic | Propionate | 0.008 | 20.5 |
| Microaerobic | Acetate | Unreported | 20.3 |

For the microaerobic growth rate on lactate the Results report ±0.002 and Table 1 reports ±0.001. Both give the same mean. Comparing 20.5 with 8.6 includes growth on previously secreted propionate. The comparison at lactate depletion is 11.6 against 8.6. Optical density rose during propionate consumption and then levelled off as acetate disappeared.

[Loivamaa and colleagues](https://doi.org/10.1128/msystems.00615-24) compared aerobic and anaerobic cultures of the same strain. At 72 hours the aerobic cultures had 3.2 times the optical density and 1.4 times the viable count of the anaerobic cultures. Yet the anaerobic cultures depleted lactate in 32 hours and the aerobic cultures in 52 hours. Final cell density and time to consume lactate answer different questions. The two studies used different oxygen conditions, so the timing of the propionate phase cannot be transferred between them.

## Which protein supports this interpretation?

The [enzyme structure](https://doi.org/10.1093/emboj/cdg244) resolves methylmalonyl-CoA bound to the 12S core of transcarboxylase. The core transfers a carboxyl group to biotin on the 1.3S carrier. The 5S component transfers that group to pyruvate. Together these reactions form propionyl-CoA and oxaloacetate. The [fermentation record](../data/traits/metabolism/propionic_acid_fermentation.yaml) traces the subsequent transfer of CoA.

[Q8GBW6](https://www.uniprot.org/uniprotkb/Q8GBW6/entry) identifies a 12S reference from the shermanii subspecies. The DSM 20271 studies independently detected the cycle proteins and identified expression of the transcarboxylase cluster. Those results support the propionate-forming pathway. They leave the direction of the cycle during propionate consumption unresolved. CydA detection likewise leaves open how much oxygen this oxidase consumed.

The [source inventory](facultatively_aerobic-propionate-sources-2026-12-28.json) covers all ten earlier edges and the original citations and example. The [earlier research](traits/environment/facultatively_aerobic-deep-research-falcon.md) discussed oxygen-responsive regulation. The [terminal acceptor paper](https://doi.org/10.1128/jb.00389-22) addressed concurrent respiratory capacities in a different organism. Neither growth comparison establishes an obligatory FNR or ArcAB switch.
