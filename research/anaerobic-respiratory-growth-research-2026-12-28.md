# Growth without oxygen

The [anaerobic record](../data/traits/environment/anaerobic.yaml) describes a capacity to grow without molecular oxygen. Oxygen sensitivity is a separate observation. The [chapter abstract](https://pubmed.ncbi.nlm.nih.gov/21413255/) uses *anaerobes* in the narrower sense of organisms that cannot grow in oxygen. The distinction matters when classifying a bacterium that can grow under either condition.

## Two routes to growth

[Kevbrin and colleagues](https://doi.org/10.1007/s00792-005-0479-7) reported doubling times on glucose of 34 minutes with oxygen and 40 minutes without it for strain JW/VK-KG4. They also identified lactate as the main product of anaerobic glucose fermentation. Both doubling times describe this isolate. Its other designation, DSM 14988, links the original *Anoxybacillus kamchatkensis* report to the [later species comparison](https://doi.org/10.1007/s00203-022-03201-4). The name now falls under *A. ayderensis*. The other type strain in the comparison, AB04, is a different isolate.

In contrast, the title of the [Lake Constance species account](https://doi.org/10.1016/j.syapm.2021.126225) describes *Pelorhabdus rhamnosifermentans* as strictly anaerobic. Its abstract lists fermentation products. The [eleven isolates described by Sinclair and Stokes](https://doi.org/10.1128/jb.87.3.562-565.1964) grew only in the complete absence of oxygen. These observations distinguish strict anaerobiosis from the broader capacity.

A [review of facultative metabolism](https://doi.org/10.1007/BF00871629) distinguishes fermentation from respiration with electron acceptors other than oxygen. The chapter and these five publications were checked at the level of indexed titles and abstracts. The respiratory case below also has a full article and the original figures.

## What the MR-1 growth curves show

[Gralnick and colleagues](https://doi.org/10.1073/pnas.0505959103) followed growth of *Shewanella oneidensis* MR-1 by optical density with dimethyl sulfoxide (DMSO) as the sole anaerobic electron acceptor. Figure 2A compares gene expression. Figure 2B gives the growth curves.

| Figure 2B series | Reading |
| --- | --- |
| Squares, MR-1 | The culture reaches the highest optical density. |
| Upward triangles, nonpolar loss of DmsE | The curve rises but stays below MR-1 later in the comparison. |
| Diamonds, nonpolar loss of DmsB | Little growth is visible relative to MR-1. |
| Downward triangles, polar disruption at the DmsE locus | This curve also stays low. Effects on neighboring genes prevent attribution to DmsE alone. |

The error bars show the range of duplicate cultures. The curves cannot supply individual cell counts or an ATP yield. The authors report no corresponding growth defect with fumarate. They also report partial recovery with tagged DmsB and growth comparable to MR-1 with an untagged copy. The fumarate and tagged-protein plots were unavailable for independent inspection. The authors describe the untagged comparison without showing data.

## Why enzyme activity alone is insufficient

In the strain lacking DmsE, reductase activity with an artificial donor was about 3.5 times the parental value even though growth was lower. The authors also report higher transcription of neighboring reductase genes. Figure 5 illustrates a possible path for electrons during respiration. The results do not identify the rate of transfer between individual partners in living cells.

The [respiration record](../data/traits/metabolism/dimethyl_sulfoxide_respiration.yaml) addresses the DMSO system itself. Here the outcome is growth without oxygen. The references for [DmsA](https://www.uniprot.org/uniprotkb/Q8EH03/entry), [DmsB](https://www.uniprot.org/uniprotkb/Q8EH02/entry) and [DmsE](https://www.uniprot.org/uniprotkb/Q8EH05/entry) exactly match the translations for SO_1429, SO_1430 and SO_1427 in [AE014299.2](https://www.ncbi.nlm.nih.gov/nuccore/AE014299.2). All three entries are unreviewed. The study tests a contribution of DmsB directly. DmsA is assigned through its role in the reductase. Exact reference matches do not verify the experimental stocks.

## Scope of the revision

The [earlier synthesis](traits/environment/anaerobic-deep-research-falcon.md) discusses oxygen injury, antioxidant defenses and differences between survival and growth. The old graph combined those topics with anaerobic energy conservation. One node grouped anoxia and hypoxia. Six of its ten edges had no excerpt. The [source inventory](anaerobic-respiratory-growth-sources-2026-12-28.json) records the decision on each earlier edge, citation and example. The two open questions retain the distinction between oxygen injury and anaerobic growth and the uncertainty about the electron path in MR-1.
