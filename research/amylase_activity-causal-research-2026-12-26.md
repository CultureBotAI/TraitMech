# Which sugars did the amylases release?

The [amylase activity graph](../data/traits/physiology/amylase_activity.yaml) records a cell’s ability to produce an active starch-degrading enzyme. Alpha-amylases cut internal alpha-1,4 bonds in glucan chains. The products depend on the substrate and enzyme.

| Observation | What the study measured | What the graph records |
| --- | --- | --- |
| [Soluble starch](https://doi.org/10.1021/bp060057a) | Bravo Rodríguez and colleagues followed starch loss with an iodine assay. | A commercial *Bacillus licheniformis* enzyme hydrolyzed soluble starch. The assay leaves the individual products unidentified. |
| [Nine-unit chain](https://doi.org/10.1016/j.febslet.2013.12.032) | Tran and colleagues compared products from chains of different lengths. | The main pair from maltononaose was maltotriose and maltohexaose. The eight-unit chain gave different pairs. |
| [Extracellular enzyme](https://doi.org/10.1007/s00018-023-04812-w) | Brown and colleagues compared BoGH13ASus products across substrates in Figure 2. | This *Bacteroides ovatus* enzyme released maltose and larger oligosaccharides. Granular potato starch resisted cleavage. |

## What the protein entry establishes

[UniProtKB P06278](https://www.uniprot.org/uniprotkb/P06278/entry) identifies the *B. licheniformis* enzyme AmyS. The reviewed entry cites the [gene comparison](https://doi.org/10.1128/jb.166.2.635-643.1986) and links the catalytic reaction to [cleavage measurements on modified short chains](https://pubmed.ncbi.nlm.nih.gov/11997021/). The accession belongs on the enzyme example. The commercial preparation and the nine-unit chain study identify their enzymes less precisely.

[Sidar and colleagues](https://doi.org/10.3389/fbioe.2020.00871) distinguish internal cleavage from later reactions that remove sugars from chain ends. The graph leaves uptake and growth outside its scope. The separate [starch degradation record](../data/traits/metabolism/starch_degradation.yaml) covers a broader process.

The [evidence inventory](amylase_activity-causal-sources-2026-12-26.json) records the local source versions, individual excerpt checks and limits on interpretation. The chemical terms for the three- and six-unit products allow different forms of the reducing end. The nine-unit substrate retains its common name because the study does not specify that form.
