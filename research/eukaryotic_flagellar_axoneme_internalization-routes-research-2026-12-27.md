# How does an intact axoneme enter a zoospore?

[Venard and colleagues](https://doi.org/10.1002/cm.21637) describe three ways that *Spizellomyces punctatus* DAOM BR117 brings its axoneme inside. All three can end with no external cilium. So can severing, which leaves the cell without the detached part. The [graph](../data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml) follows the fate of the assembled core.

## Three routes in the live observations

| Mode in Figure 1 | What the authors observed | Completed events in Table 2 | Mean time in seconds |
| --- | --- | ---: | ---: |
| Reeling in, panel d | The external portion gradually shortened. The authors group retractions with and without cortical rotation under this term. | 9 | 113.07 |
| Ciliary compartment loss, panel f | The membrane expanded at the base and the separate ciliary compartment disappeared. | 19 | 88.21 |
| Lash-around, panel e | The cilium wrapped around the cell and the membranes appeared to merge. | 4 | 64.27 |

The authors describe cortical rotation explicitly for *Rhizoclosmatium globosum*. They give no separate count of rotating *S. punctatus* cells in Table 2. In fixed cells the authors found internal axonemes with nine outer doublets and a central pair. The core lay exposed to cytoplasm without a surrounding ciliary membrane. Some axonemes lay near the cortex and others farther inside. The sections in Figure 2 cannot assign a particular position to a route in Figure 1. Nor do the images resolve a mechanism for membrane fusion. The term [axoneme](https://amigo.geneontology.org/amigo/term/GO:0005930) describes the existing structure in its new location. Subsequent disassembly is a separate event.

## Two ways of counting

**Cells examined at ten minutes.** In Figure 3i–j the authors report a lower fraction of cells with retracted axonemes and a higher fraction with an external cilium after actin disruption. The two reported P values are 0.02673 and 0.03787, respectively. The caption gives six experiments for this fungus, with 53–202 cells per condition in each experiment. Crawling also changed. A delay could account for the smaller fraction at ten minutes.

**Completed events in movies.** A cell that retained its cilium throughout the movie could never enter Tables 3 and 4. These tables describe which routes were seen and how long they took when withdrawal finished. The counts below come from the footnote to Table 4. The comparison with Figure 1 checks the arithmetic of a separate series.

| Series | Reeling in | Compartment loss | Lash-around | Total | Time in seconds, mean ± SD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Figure 1, Tables 1–2 | 9 | 19 | 4 | 32 | 92.21 ± 51.80 |
| Figure S2, control | 39 | 24 | 18 | 81 | 75.27 ± 47.00 |
| Figure S2, actin perturbation | 38 | 28 | 25 | 91 | 62.33 ± 68.17 |

Weighting each route mean by its event count reproduces the overall mean in each series. Combining the variation within routes and the differences between route means reproduces all three standard deviations to the displayed precision. The control percentages in Table 4 sum to 99.9% and the treated percentages to 100.1% because of rounding. The [source inventory](./eukaryotic_flagellar_axoneme_internalization-routes-sources-2026-12-27.json) gives the inputs and calculations.

The shorter mean among completed events cannot establish that actin disruption speeds up withdrawal. The ten-minute comparison includes cells that could be missing from the movies. All three routes still occur among the selected events. These observations support a contribution by the [actin cytoskeleton](https://amigo.geneontology.org/amigo/term/GO:0015629) to timely withdrawal. The study leaves open which step depends on the network. The [strain reference](https://www.uniprot.org/uniprotkb/A0A0L0HD30/entry) maps one predicted sequence to two loci. The experiment did not distinguish their products.

## Why the bacterial observation stays separate

[Kaplan and colleagues](https://doi.org/10.1038/s41564-023-01401-2) locate an assembled bacterial flagellar filament in the periplasm. The [bacterial record](../data/traits/physiology/bacterial_flagellar_filament_internalization.yaml) concerns a different structure and compartment. The authors propose an explanation for inward motion. The positions in frozen cells cannot establish the driving force, and the chytrid actin comparison cannot supply it.

This assessment used the [archived manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC7944584/) text, tables and captions. The available listing for that version contained no separate images or movies. The three routes follow the authors’ interpretation. Their observations of the structures and the timing measurements came from different methods.
