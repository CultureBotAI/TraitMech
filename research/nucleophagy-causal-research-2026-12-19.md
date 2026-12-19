# Two receptors support nuclear turnover in fission yeast

In *Schizosaccharomyces pombe*, either Epr1 or Npr1 could support autophagic processing of Pus1 from the nucleoplasm and Bqt4 from the inner nuclear membrane. [Ma and colleagues](https://doi.org/10.1038/s41467-026-71237-x) observed little processing of either reporter in cells missing both receptors. Restoring either receptor restored processing. Forms with impaired Atg8 interaction failed this test (Figure 3b and Supplementary Figure 3c).

The [nucleophagy record](../data/traits/physiology/nucleophagy.yaml) therefore gives each receptor its own edge to the same cargo adaptor activity. The two edges represent overlapping contributions. They do not require the receptors to form a complex. The [earlier assessment](nucleophagy-causal-research-2026-12-14.md) describes a separate Atg39 mechanism in budding yeast.

## How much of each reporter was processed?

The table gives mean processing percentages during nitrogen starvation. Each mean uses three measurements from the [article’s Source Data](https://pmc.ncbi.nlm.nih.gov/articles/PMC13201548/), sheet 7, Supplementary Figure 3a. Atg5 serves as the autophagy control. Free tag reports the processing of a particular protein. It cannot measure the proportion of the nucleus degraded.

| Reporter | Reference | Epr1 absent | Npr1 absent | Both absent | Atg5 absent |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pus1 | 49.11 | 30.38 | 40.48 | 3.08 | 2.41 |
| Bqt4 | 81.70 | 64.47 | 62.48 | 4.02 | 7.79 |
| Ker1 | 28.01 | 13.44 | 17.02 | 3.08 | 3.73 |
| Nup82 | 69.95 | 61.10 | 60.63 | 59.56 | 6.46 |

The pore protein Nup82 retained substantial processing when both receptors were absent. This comparison leaves the route unresolved. The data also warrant caution about treating the receptors as interchangeable. In cells missing only Epr1, the mean for the nucleolar reporter Ker1 was about half the reference mean.

The source ranges are D4:H6, D12:H14, D20:H22 and D28:H30. All 20 recomputed means and 20 sample standard deviations agree with the workbook to within 0.005 percentage points. H7 and G16 differ in the last stored digit. Two-sided Welch tests with fractional degrees of freedom reproduce three of the 16 printed p values to three decimals. Using the integer part of the degrees of freedom reproduces all 16. That pattern suggests a possible calculation convention. It does not establish how the authors computed the labels. The graph relies on the reporter comparisons and restoration evidence.

## What the images and protein records establish

In Figure 4g–h, 56 of 108 Npr1 puncta were followed by a protrusion of the nuclear envelope at the same site. Seeing a punctum does not establish release or degradation. Supplementary Figure 4o starts with a different population. Of the Atg8 puncta on the nuclear envelope, 40% coincided with protrusions in reference cells and 4% in cells missing both receptors.

The article identifies Npr1 at SPCC70.04c. [UniProtKB O74525](https://www.uniprot.org/uniprotkb/O74525/entry) uses that locus but retains an uncharacterized protein name. [O14213](https://www.uniprot.org/uniprotkb/O14213/entry) names Epr1 for its ER role. Both protein records describe strain 972. Supplementary Data 2 lists different laboratory strains for Pus1 and Bqt4, DY51166 and DY51168, respectively. Neither reporter identifies a strain 972 sequence.

The [source manifest](nucleophagy-causal-sources-2026-12-19.json) records the files, individual excerpts, calculations and limits. The XML, article PDF, supplementary figures and both workbooks all describe the same study.
