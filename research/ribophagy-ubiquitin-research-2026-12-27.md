# How does ubiquitin on Rpl25 affect turnover of yeast ribosomes?

Yeast lacking Ubp3 processed two large-subunit reporters more slowly during nitrogen starvation. Removing Ltn1 as well relieved that delay. With Ubp3 present, loss of Ltn1 alone had little detectable effect. The [ribophagy record](../data/traits/physiology/ribophagy.yaml) places those conditional effects in a separate graph from the Rpl12 adaptor mechanism.

## Which measurements support the mechanism?

* [Ossareh-Nazari et al. (2014), Figure 1](https://doi.org/10.1083/jcb.201308139) follows Rpl5 and Rpl25. Panels A and C divide cleaved GFP by full-length fusion protein. This ratio can exceed one. Panels B and D count cells by the location of the signal. The two measurements support recovery of processing and vacuolar localization.
* Figure 2 shows a modified Rpl25 band that depends on Ltn1 and its RING domain. The band persisted longer without Ubp3. The Rpl5 comparison in Figure S2 lacks the same dependence even though processing of the Rpl5 reporter also changed. A reporter can track subunit turnover without carrying the relevant mark itself.
* Figure 3 tests K74 and K75 together. The substitutions reduced the modified band and partly relieved the processing delay in cells lacking Ubp3. Residual signal leaves the precise site open. In panel E the authors compared endogenous Rpl3 and Mex67 with each protein’s own starting abundance. Mex67 also declined. Figure S3A places three experiments beside the four-experiment series from Figure 3C. Counting the shared series twice would overstate replication.

## How selective is this effect?

[Ossareh-Nazari et al. (2010), Figure 3C–D](https://doi.org/10.1038/embor.2010.74) compares Rpl25 processing with turnover of cytosolic Hog1. The authors report no significant effect on Hog1 in the single mutants. The main figure shows a blot for Hog1 and a quantitative plot for Rpl25. Figure S1A of the 2014 study tests a different control, GFP-Atg8 in cells lacking Ltn1. Neither control establishes the fate of every cytosolic cargo. [Huang et al.](https://doi.org/10.15252/embj.201489083) describe a bulk route for RNA degradation that can coexist with selective turnover.

[Kraft et al.](https://doi.org/10.1038/ncb1723) connect the cellular phenotype to Ubp3–Bre5 activity. [Bostelmann-Arp et al.](https://doi.org/10.1016/j.jmb.2026.170136) report that isolated Ubp3 can cleave substrates without Bre5. These observations leave open how Bre5 contributes to substrate recognition in cells. The genetic comparisons cannot establish direct cleavage of ubiquitin from native Rpl25. The [source inventory](ribophagy-ubiquitin-sources-2026-12-27.json) identifies the abstract-only readings, experimental panels and reference proteins.
