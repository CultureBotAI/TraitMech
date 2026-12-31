# How budding yeast selects mitochondria for degradation

In *Saccharomyces cerevisiae*, the outer membrane receptor Atg32 connects mitochondrial cargo to the autophagy machinery. The scaffold Atg11 helps initiate sequestration. The strongest evidence for selectivity comes from comparing mitochondrial turnover with other kinds of autophagy in comparable yeast backgrounds. The graph covers one macroautophagic route. The [fission yeast Atg43 mechanism](https://doi.org/10.7554/eLife.61245) remains separate.

## What do the two proteins contribute?

[Kanki and colleagues](https://pubmed.ncbi.nlm.nih.gov/19619495/) linked Atg32 to mitochondrial selection and recruitment of Atg11. [Okamoto and colleagues](https://pubmed.ncbi.nlm.nih.gov/19619494/) reported selective transport of mitochondria to the vacuole in respiratory cultures after logarithmic growth. [Kondo-Okamoto and colleagues](https://pubmed.ncbi.nlm.nih.gov/22308029/) showed that an Atg32 peptide binds Atg8. In cells, impaired association with Atg11 compromised mitochondrial degradation. The proteins could associate before an isolation membrane formed.

[Aoki and colleagues](https://doi.org/10.1091/mbc.E11-02-0145) separated receptor localization from turnover. An Atg32 variant still localized to mitochondria and interacted with Atg8 in a two-hybrid assay. It showed little association with Atg11 and lost detectable processing of a mitochondrial reporter. This links recruitment to vacuolar degradation.

## How much signal remains without Atg11?

[Matscheko and colleagues](https://doi.org/10.1371/journal.pbio.3000377) describe a loss of detectable mitophagy in one comparison. Their [source workbook](https://doi.org/10.1371/journal.pbio.3000377.s010) shows why a reduced response best describes the measurements. At four hours the mitochondrial signal without Atg11 stayed close to its own starting value while the control rose sharply. At 24 hours the signal without Atg11 had also risen.

| Reporter | Observation | Control | Without Atg11 |
| --- | --- | ---: | ---: |
| Mitochondrial | Vegetative | 100.00 (0.00) | 74.76 (10.66) |
| Mitochondrial | 4 hours | 413.40 (89.44) | 78.69 (18.04) |
| Mitochondrial | 24 hours | 1223.27 (431.72) | 191.02 (17.33) |
| Cytosolic | Vegetative | 100.00 (0.00) | 108.26 (18.26) |
| Cytosolic | 4 hours | 597.90 (76.17) | 339.22 (43.78) |

Values are mean relative activities with sample standard deviations in parentheses. For each reporter, activity in its own vegetative control is set to 100. Each group has three measurements. Recalculation from the protein-normalized values in the *Fig1, S1* sheet reproduced all 22 means and sample standard deviations in panels S1C and S1D. A value of 100 represents the baseline activity. It does not mean all mitochondria were degraded.

The cytosolic response was also smaller without Atg11. The larger effect on the mitochondrial response supports a selective contribution. The study also describes nonselective turnover in a separate comparison. The late signal cannot distinguish these contributions. An [earlier yeast study](https://pubmed.ncbi.nlm.nih.gov/17377488/) reported successive selective and nonselective phases with preferential microautophagy in its experimental setting. That observation limits how far this graph applies.

## What can model membranes establish?

Matscheko and colleagues observed vesicle tethering with Atg11 and a modified soluble Atg32 fragment. The Figure 5 legend and the *Fig5* sheet place the membrane counts in panel C. A reference to panel D in the Results points instead to the crosslinking experiment. From three pools, the average fraction classed as tethered was 37.05% with the fragment and 0% with Atg11 alone. Cell N24 uses AVEDEV, so the reported spread of 12.05 percentage points is the mean absolute deviation despite the SDV heading.

[Andhare and colleagues](https://pubmed.ncbi.nlm.nih.gov/40899612/) observed vesicle clustering on artificial cargo surfaces and a delay in the formation of initiation sites in yeast after perturbing Atg11. These experiments support membrane recruitment. They leave the size of the native complex and the timing of a complete membrane bridge open.

## Which proteins do the names identify?

[SGD S000001408](https://www.yeastgenome.org/locus/S000001408) and [UniProt P40458](https://www.uniprot.org/uniprotkb/P40458/entry) agree on ATG32 and YIL146C. SGD gives ECM37, consistent with Kanki and colleagues. The inspected UniProt gene synonym field gives ECM17. The graph uses the primary name. [IPR063962](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR063962/) covers only the middle domain of Atg32. [IPR040040](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR040040/) identifies the family of the [Atg11 scaffold](https://www.uniprot.org/uniprotkb/Q12527/entry). The S288c references identify the proteins without assigning exact reference sequences to the laboratory stocks.

The [source manifest](mitophagy-causal-sources-2026-12-19.json) distinguishes full articles, abstracts, registry records and the workbook. It gives each excerpt a location and records the library status at review time.
