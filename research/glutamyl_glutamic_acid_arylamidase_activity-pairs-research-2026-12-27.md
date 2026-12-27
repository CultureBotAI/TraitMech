# Does a positive Leu-Gly test predict a positive Glu-Glu test?

No. In the last column of Table 3 in [Srinivasan et al.](https://doi.org/10.1099/ijsem.0.006017), *Fastidiosipila sanguinis* CCUG 47711 gave a positive Leu-Gly result and a negative Glu-Glu result. The two reactions agree in all five columns of Table 1 in [Na et al.](https://doi.org/10.1371/journal.pone.0251791). The contrast shows why the [Glu-Glu record](../data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml) needs evidence for its own substrate.

| Study and row | Positive columns | Negative columns |
| --- | --- | --- |
| Na, Glu-Glu | 1, 2, 5 | 3, 4 |
| Na, Leu-Gly | 1, 2, 5 | 3, 4 |
| Srinivasan, Glu-Glu | 1–4 | 5 |
| Srinivasan, Leu-Gly | 1–5 | None |

Both studies also report uniformly negative results for pyroglutamic acid arylamidase. Na et al. give that result in a footnote. Srinivasan et al. give it a separate row. The weak readings in columns 4 and 5 of the first paper and the variable reading in column 2 of the second belong to glutamic acid decarboxylase, a different activity.

## Which strains support the two examples?

In Na et al., column 1 is *Pseudoprevotella muciniphila* E39. The species description in that paper also lists the reaction. KCTC 15717 and JCM 32621 are two deposits of E39.

In Srinivasan et al., the first two species headings each span two columns. Columns 3 and 4 are *Amygdalobacter nucleatus*. Both are positive. Column 3 prints KA000274. The abstract and type strain description use KA00274. The [archived strain directory](https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv) lists the shorter code alongside DSM 112988 and ATCC TSD-275. The example rests on ACE 1-034E1-9 in column 4, whose designation agrees with the abstract. The three labels for the type strain do not add three further observations.

## What remains unknown?

The disagreement in a single study suffices to rule out substituting the Leu-Gly result for the Glu-Glu result. It reveals neither the number of enzymes involved nor the order of bond cleavage. The [earlier analysis](glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md) explains the separate problem of identifying the linkage. The [source inventory](glutamyl_glutamic_acid_arylamidase_activity-pairs-sources-2026-12-27.json) records the individual readings, table headings and type strain checks.
