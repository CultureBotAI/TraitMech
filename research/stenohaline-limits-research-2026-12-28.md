# What evidence supports a narrow salinity range?

The [stenohaline record](../data/traits/environment/stenohaline.yaml) covers organisms with a narrow tolerance for salinity. Two kinds of evidence occur under this name. A culture study can follow growth at different salinities. A field survey can ask where a genome is most abundant. The two graphs keep these measurements separate.

## A difference at 13 ppt

[Xia and colleagues](https://doi.org/10.1128/msystems.01106-22) compared two *Synechococcus* strains. The values below are approximate readings of optical density at 440 nm from the final points in [Figure S3](https://doi.org/10.1128/msystems.01106-22.3).

| Strain | Panel | Last day shown | 13 ppt | 32 ppt |
| --- | --- | ---: | ---: | ---: |
| YX04-3 | A | 9 | 0.06 | 0.51 |
| HK05 | B | 10 | 0.91 | 0.65 |

At 13 ppt the YX04-3 curve stays close to its early value while the HK05 curve rises. The authors report that YX04-3 failed to survive. The plotted measurement cannot tell us how many cells could recover. The two points on the salinity scale leave the full growth interval open. Panels C through E concern HK05 alone.

The authors propose that differences in mechanosensitive channels help explain the contrast. They compare gene inventories across clades that also differ in other respects. That comparison cannot identify the effect of a particular channel in YX04-3.

## A narrow interval and a peak in a broad interval

[Han and colleagues](https://doi.org/10.1099/ijs.0.052894-0) report growth of *Sphingomonas oligoaromativorans* SY-6 from 0 to 0.5% NaCl by weight per volume. The width is 0.5 percentage points. The optimum is 0.01%. The [low NaCl delta class](../data/traits/environment/nacl_delta_low.yaml) describes the width. Applying the ecological term to this growth interval is a curatorial interpretation. Survival after a change in salinity remains open.

[Escribano-Gómez and colleagues](https://doi.org/10.1111/1758-2229.70273) observed a pronounced peak for the marine strain RS9907. At 28 °C the population grew at 2.16 per day at 36 PSU. It still grew at 1.17 per day at 15 PSU and 1.93 per day at 50 PSU. Figure 1a gives eight observations across that series. In panel c the photochemical yield stays low from 15 to 25 PSU even as the growth rate increases.

For the [euryhaline comparison](../data/traits/environment/euryhaline.yaml), WH5701 grew at all seven salinities tested. Panel b shows positive rates at 50 PSU for both curves. The authors report unstable growth at 50 PSU in the cold condition when they sought material for RNA analysis. They used 42 PSU instead for that comparison. The key gives 28 and 20 °C for WH5701, while the caption and Results give 30 and 15 °C. The two series support a wide range under either reading.

## Where was each genome most abundant?

[Wu and colleagues](https://doi.org/10.1186/s40168-024-01817-w) expressed the relative abundance of each metagenome-assembled genome as genome copies per million reads. They assigned a genome to one salinity group when its mean relative abundance there exceeded that in the other groups by an order of magnitude.

| Station salinity | Stations | Genomes classified as stenohaline |
| --- | ---: | ---: |
| Below 10‰ | 4 | 33 |
| 10‰ to 30‰ | 3 | 36 |
| Above 30‰ | 4 | 44 |

The counts give 113 stenohaline genomes. The other 14 bring the total to 127. The overall decline in relative abundance of the water channel gene group COG0580 with salinity did not carry through to the stenohaline subset. The authors describe opposite trends in two phyla. That observation cautions against assigning the distribution of all 113 genomes to a common water transport mechanism.

The [source inventory](stenohaline-limits-sources-2026-12-28.json) links the evidence to its passages and records the decisions for all 16 edges of the earlier graph.
