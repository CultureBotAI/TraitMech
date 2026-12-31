# Does growth in salt tell us how much salt a microbe prefers?

The [non-halophilic record](../data/traits/environment/non_halophilic.yaml) uses the [METPO definition](https://w3id.org/metpo/releases/2026-06-12/metpo.owl). An organism in this class neither requires nor prefers elevated salt concentrations for growth. It can still grow in salty media.

## Three ways to describe growth

| Observation | What it tells us |
| --- | --- |
| [*Flavobacterium riviphilum* TAPY6](https://pubmed.ncbi.nlm.nih.gov/30320544/) grew best in the absence of NaCl. | The optimum is explicit. The abstract leaves the upper limit open. |
| [*Sphingomonas oligoaromativorans* SY-6](https://pubmed.ncbi.nlm.nih.gov/24523444/) grew at 0–0.5% NaCl by weight per volume. Its optimum was 0.01%. | Growth at zero can coexist with a small positive optimum. The upper endpoint is 50 times the optimum. |
| [*Escherichia coli* BW25113](https://pmc.ncbi.nlm.nih.gov/articles/PMC8415458/) had the highest viable count at 24 hours in the group without added NaCl. | Figure 2B compares supplements of 0%, 1%, 3.5% and 5%. The caption reports three independent replicates. The result ranks those conditions at one time. It leaves the sodium content of the base medium and the maximum growth rate open. |

The [description of the marine isolate QX-1](https://pubmed.ncbi.nlm.nih.gov/33860341/) supplies an explicit test of requirement. The organism failed to grow without NaCl and grew best at 7%. In contrast, [Table 1 for *Kytococcus sedentarius* 541](https://pmc.ncbi.nlm.nih.gov/articles/PMC3035214/) describes the strain as nonhalophilic and reports growth up to 10% NaCl. The table credits reference 1. It does not locate an optimum at 10%.

## Which numerical cutoff applies?

[BactoTraits, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12966283/) uses a boundary of 1% inclusive for the non-halophilic preference class. Its table gives the optimum, preference and range separate entries. [Mekonnen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8286177/) use an optimum below 2% NaCl in their Discussion. The two conventions can disagree for a value between 1% and 2%. The METPO definition gives no fixed threshold.

The latter study also illustrates a units problem. Its detailed Methods list concentrations ending at 5.0 g/L, equivalent to 0.5 g per 100 mL. The Results report an upper value of 5% by weight per volume, ten times as much. The authors describe one isolate after 48 hours and the other two after 24 hours. The NaCl caption belongs to Figure 6, while the Discussion refers to Figure 5, the temperature comparison. The record leaves the dose series unresolved.

## What does osmotic protection explain?

[Zaprasis et al.](https://pubmed.ncbi.nlm.nih.gov/23144141/) report that *Bacillus subtilis* can obtain proline by importing peptides and digesting them. Protection varied with the amount of free proline that accumulated. The study also distinguishes substrates whose protective effects persisted when the two peptidases were impaired. The earlier example cited a [genome paper](https://pubmed.ncbi.nlm.nih.gov/9384377/). Its title was checked in the bibliography of [UniProtKB O34645](https://www.uniprot.org/uniprotkb/O34645/entry). Neither that metadata nor the osmoprotection abstract supplies a growth optimum.

[Schwibbert et al.](https://pubmed.ncbi.nlm.nih.gov/20849449/) describe ectoine accumulation in the halophile *Halomonas elongata*. [Tafer et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6563132/) describe fungi that tolerate salt while growing best without it. The solute response alone cannot distinguish these growth preferences.

The [source inventory](non_halophilic-growth-sources-2026-12-28.json) locates 30 excerpts and records the decisions for the ten earlier edges. The two graphs separate measured growth from evidence about osmotic protection. The cellular basis of the optima in TAPY6 and SY-6 remains open.
