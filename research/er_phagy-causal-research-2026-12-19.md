# How fission yeast recruits and encloses ER cargo

The [ER-phagy record](../data/traits/physiology/er_phagy.yaml) now covers two yeast examples. Budding yeast Atg40 combines receptor and membrane remodeling functions. In fission yeast, the evidence separates two contributions. Epr1 helps recruit the autophagy machinery. Hva22 helps the cell enclose ER material for degradation.

[Zhao and colleagues](https://doi.org/10.1016/j.molcel.2020.07.019) report that Epr1 couples Atg8 to ER membrane proteins of the VAP family during ER stress. An alternative physical link could take over this role. [Fukuda and colleagues](https://doi.org/10.1080/15548627.2023.2214029) found that Hva22 could contribute to turnover without binding Atg8. The graph gives each protein its own contribution. It does not require a direct interaction between them.

## Why distinguish recruitment from enclosure?

In [Zou and colleagues’ study](https://doi.org/10.1371/journal.pbio.3002372), Epr1 and Atg8 still came together in early puncta when cells lacked Yep1, another name for Hva22. Figure S3C follows Rtn1, a cortical ER marker. During nitrogen starvation some Rtn1 signal was protected inside vacuoles in the reference group. Cells lacking Yep1 accumulated exposed puncta. The comparison supports a defect in enclosure, but it leaves open whether the protein remodels the ER cargo, the surrounding membrane or both.

Figure 1F measures processing of an Rtn1 reporter. Figure 1G follows Ish1 at the nuclear envelope. These are different compartments. The table shows mean free GFP as a percentage of total GFP, with the sample standard deviation in parentheses. Each group has three measurements from [S1 Data](https://doi.org/10.1371/journal.pbio.3002372.s012), range E2:H4 in each tab.

| Marker | Condition | Reference | Without Yep1 |
| --- | --- | ---: | ---: |
| Rtn1 | ER stress | 14.71 (2.30) | 0.83 (0.93) |
| Rtn1 | Nitrogen starvation | 52.67 (2.73) | 0.31 (0.11) |
| Ish1 | ER stress | 15.98 (2.02) | 0.83 (0.78) |
| Ish1 | Nitrogen starvation | 60.02 (13.00) | 0.70 (0.76) |

The percentages describe reporter processing. They cannot tell us what fraction of ER volume was degraded. The images and biochemical assays also use different reporters and observation times.

## Which comparisons remain uncertain?

Figures 1D and 1E both show recovery of Erg11 processing when Yep1 returns. The treatment labels in the images and caption are reversed. The worksheets identify time alone, so neither comparison was assigned to a particular stimulus. The [strain list](https://doi.org/10.1371/journal.pbio.3002372.s010) contains compatible reporters without a direct key from stock to panel.

[Wang and colleagues](https://doi.org/10.1038/s41467-023-40530-4) call the same protein Rop1. They report a defect in ER turnover using **Yop1** as the marker. Yop1 is a separate protein. Their cytosolic reporters and proteomic comparisons also suggest a broader defect than the one reported by Zou and colleagues. The latter study retained substantial processing of CFP-Atg8 in Figure 1J, although the corresponding workbook row says GFP. The cause of the difference between studies remains open.

The [Hva22 entry](https://www.uniprot.org/uniprotkb/O14355/entry) links all three names to SPBC30D10.09c. It and the [Epr1 entry](https://www.uniprot.org/uniprotkb/O14213/entry) identify strain 972 reference proteins. The experiments do not establish the exact sequence of each reporter stock.

The [definition paper](https://doi.org/10.15252/embj.2019102586) also covers microautophagy. Both graphs describe macroautophagic routes. The [source manifest](er_phagy-causal-sources-2026-12-19.json) distinguishes abstract checks from full articles, records each excerpt and calculation, and lists the library status of each file.
