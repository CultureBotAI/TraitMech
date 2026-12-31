# How diatom valves acquire their pore pattern

In *Thalassiosira pseudonana*, three dAnk proteins help pattern small openings in the thin silica between valve ribs. These cribrum pores form as silica fills most of the space between ribs. Their arrangement differs from the [short silica bridges linked to Silicanin-1](diatom_frustule_production-causal-research-2026-12-19.md). The [trait graph](../data/traits/physiology/diatom_frustule_production.yaml) connects both features to deposition of silica in the cell wall.

## How do the proteins differ?

[Heintze and colleagues](https://doi.org/10.1073/pnas.2211549119) compared intact valves, pore positions and densities. The wild-type mean was 105.4 pores per square micrometre. Loss of each protein reduced average pore diameter, but the density changes went in different directions.

| Protein | Reference accession | Dataset S01 row | Mean pores per µm² after loss | Observation |
| --- | --- | ---: | ---: | --- |
| dAnk1 | [B8C482](https://www.uniprot.org/uniprotkb/B8C482/entry) | 365 | 65.3 | A single central row often replaces the two rows near the ribs. |
| dAnk2 | [B8C237](https://www.uniprot.org/uniprotkb/B8C237/entry) | 969 | 147.2 | Density rises despite smaller pores. |
| dAnk3 | [B8BSB4](https://www.uniprot.org/uniprotkb/B8BSB4/entry) | 258 | 48.8 | Gaps interrupt otherwise regularly spaced rows. |

The names in the Results match individual loci in the supplementary workbook. The 1,090 rows contain 1,132 distinct accessions after splitting groups. Each dAnk locus has its own row and a signal in both biological replicates. The reference entries are unreviewed. Protein naming and the evidence for a role in patterning come from the study.

In Figure 3B, the authors compare three knockout and three rescue lines per gene. Rescue groups approached the wild-type pattern, with variation among individual lines. The box centers show medians. The table above uses the means from the text. Panels A and B give the density unit that resolves the missing minus sign in the dAnk3 result. The authors scored 50 wild-type valves and 13 to 19 valves per modified line. Those counts refer to valves.

## What changes when silicate is limited?

[Aram and colleagues](https://doi.org/10.1038/s42003-026-10583-4) reexamined the earlier single mutants. They also found that long gaps between ribs were more common in a dAnk1 and dAnk3 double mutant under silicate limitation. Figure 2B shows some gaps even under ample silicate. The text and graph differ on the percentage for the dAnk1 single mutant, so the record omits that percentage.

During recovery, 14 of 23 mature-valve datasets showed gaps. The other nine showed few or no pores. Among the 14, five showed gaps alone, five also had additional silica layers, one had an abnormal vesicle and three had both additional features. These counts in Figure 6 concern the double mutant.

Figure 3B gives soluble silica per cell. Figure 3C and the Methods show that the authors divided insoluble silica per cell by the square of cell diameter. The study detected no significant genotype difference in either measure under the tested conditions. This leaves the total amount of silica and its redistribution across individual valves unresolved.

## Limits of the mechanism

Figure 4 in the earlier paper separates micrographs of developmental stages from diagrams of a proposed droplet model. The observations support patterning during deposition. They leave the underlying physical template, any membrane receptor, a direct interaction with Sin1 and the mechanism of silicate dependence open.

The [source assessment](diatom_frustule_production-causal-sources-2026-12-19-pores.json) records the original files, exact excerpt locations, figure checks and reference protein assignments. All 21 excerpts match the original XML. Three also matched the supplementary abstract check.
