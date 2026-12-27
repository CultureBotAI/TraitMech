# How do amoebae take up fluid and particles?

A surface cup can close around a drop of liquid or a yeast particle. In *Dictyostelium discoideum*, both routes depend in part on the formin ForG. Experiments with the small GTPase RasG give a second line of evidence for fluid uptake. The [endocytosis record](../data/traits/physiology/endocytosis.yaml) now shows these contributions alongside the earlier yeast example.

## Two measurements of ForG function

[Junemann and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC5127317/#fig03) compared AX2-214 amoebae with cells lacking ForG. Figure 3E shows where the tracers accumulated. Panels F and G follow uptake over time in separate assays, each with four independent experiments. The authors quenched extracellular fluorescence and normalized the signal to protein content.

| Cargo | Junemann et al., Figure 3 | Körber et al., Figure 2 |
| --- | --- | --- |
| Dextran in fluid | Rate fell by 46%, leaving 54% of control | 71% of control |
| Yeast particles | 55% of control | 62.9% of control, SD 16.0 percentage points |

The [later study](https://doi.org/10.1073/pnas.2220825120) reports eight control experiments in each panel. For cells lacking ForG, panel F reports three experiments and H reports five. Each study measured rates against its own controls. The numbers support the same direction of change. They cannot establish that ForG affects the two routes equally.

The first study also reports a decrease of about a third in the dextran plateau. As tracer accumulates, cells can release it again. The plateau and the uptake rate therefore answer different questions. The recovery experiment in Figure 3B measured growth.

## What the RasG comparisons add

[Veltman et al., Table 1](https://doi.org/10.7554/eLife.20085.011) give both generation time and fluid uptake. The last column reports uptake in nanolitres per million cells per hour. The authors measured dextran fluorescence by flow cytometry while uptake was linear. The counts below come from the uptake column.

| Line | Mean ± standard error | Count | Percent of parental mean |
| --- | ---: | ---: | ---: |
| Ax2 parent | 114.7 ± 10.8 | 9 | 100 |
| HM1497, lacking RasG | 55.3 ± 8.4 | 3 | 48.2 |
| HM1514, lacking RasG | 67.6 ± 1.9 | 3 | 58.9 |

The percentages use the published rounded means. Both lines took up less fluid, although the table gives no p-values for the contrasts. On pages 3 and 5 the authors acknowledge disagreement with earlier work. They suggest genetic background and compensation by other Ras proteins as possible explanations.

[Williams et al., Figure 3](https://doi.org/10.1098/rstb.2018.0150) report their own measurements in a review. In the single RasG comparison the mean fluid signal fell in panel a, and the mean number of macropinosomes formed per cell per minute fell in panel c. Each comparison carries one star. The key on page 3 sets this threshold at p below 0.1. Neither symbol establishes p below 0.05. Panel b uses a separate denominator for each strain. Panel d reports p = 0.12 for the number of patches per cell section. The data leave open which step limits uptake.

## Does RasG act through ForG?

[Figure 6 of the ForG study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5127317/#fig06) gives a reason to consider this possibility. In panel A an N-terminal fragment of ForG interacted with active forms of several Ras proteins. Panel E shows fluorescence complementation with RasG. The authors could not purify the soluble fragment for a separate binding test. The probe in panel C detects multiple Ras proteins. Panels G and H test **RasB** in particle uptake.

The graph therefore connects RasG and ForG separately to fluid uptake. Only ForG also connects to engulfment. [P15064](https://www.uniprot.org/uniprotkb/P15064/entry) and [Q1ZXK2](https://www.uniprot.org/uniprotkb/Q1ZXK2/entry) identify the reference proteins. The [source inventory](endocytosis-cups-sources-2026-12-27.json) records the archived versions, evidence locations and limits on assigning those sequences to experimental stocks.
