# How does osmotic stress change Gpd1 activity in budding yeast?

A cell can make more of an enzyme or change the activity of molecules it already has. The [stress response record](../data/traits/physiology/stress_response.yaml) now describes how both processes contribute to glycerol production in *Saccharomyces cerevisiae*.

## Two routes to a change in activity

[Albertyn and colleagues](https://pubmed.ncbi.nlm.nih.gov/8196651/) found that cells lacking Hog1 failed to show the usual increase in GPD1 transcript and dehydrogenase activity under osmotic stress. Even those cells accumulated some additional glycerol. The comparison implicates HOG signaling in induction and leaves other routes open.

[Lee and colleagues](https://pubmed.ncbi.nlm.nih.gov/22988299/) describe a second response. Removal of phosphate activates Gpd1. The authors report that this change works together with increased expression to support continued growth. The two abstracts establish the authors’ conclusions. They give no basis for assigning a fraction of the response to each route.

The [S288c protein entry](https://www.uniprot.org/uniprotkb/Q00055/entry) identifies Gpd1 as the product of YDL022W. Its reaction supplies a glycerol phosphate intermediate. The [yeast colony study](https://doi.org/10.3389/fmicb.2018.03238) identifies that locus in its BY4741 comparison. The protein entry and the abstract it cites share experimental evidence.

## Which benefit requires Gpd1?

[Stratford and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6333755/) measured two different outcomes in the same laboratory background.

| Readout | What the study shows |
| --- | --- |
| Colony formation while salt remains present, Figure 6B | Prior exposure shifted the parent curve to the right. Cells lacking Gpd1 lost that benefit. Cells lacking Tps1 retained it. |
| Viability after a brief exposure, Figure 7C | The Results report that prior exposure still helped cells lacking Gpd1. The symbol assignments conflict, so the graph uses no numerical estimates from this panel. |

On page 10 the key beside Figure 7C labels open symbols as pretreated. The caption calls those cultures untreated. The article XML repeats the caption. These are versions of the same study. The experiments also differ in exposure medium, so duration alone cannot explain the contrast.

The [source inventory](stress_response-yeast-sources-2026-12-28.json) connects the new evidence to the individual claims. The original bacterial graph retains all ten edges. Its alarmone and RpoS citations still need separate verification.
