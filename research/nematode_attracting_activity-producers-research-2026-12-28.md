# Which microbes did the nematodes approach?

Two independent studies support examples of [nematode-attracting activity](../data/traits/physiology/nematode_attracting_activity.yaml). The examples identify the organisms that produced the cues. Neither study establishes that every isolate elicits the same response.

| Behavioral evidence | Name used in the study | Species in the record |
| --- | --- | --- |
| [Hsueh et al.](https://doi.org/10.7554/eLife.20023), scientific abstract and Figure 1B,D. Nematodes moved toward fungal volatiles. The response varied with species and developmental stage. | *Arthrobotrys oligospora*, recorded as CBS 115.81 | [*Orbilia oligospora*](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=2813651) |
| [Choi et al.](https://doi.org/10.1038/ismej.2015.134), Discussion and the earlier review of the medium comparisons. Adult *C. elegans* responded to bacterial cultures on citrate or yuzu medium. | *Lactobacillus paracasei* YSM0385 | [*Lacticaseibacillus paracasei*](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1597) |

I matched both behavioral excerpts and original document hashes to the [source verification record](traits/physiology/nematode_attracting_activity-source-verification.json) and [first review](../reviews/structured/20261013T233841Z-nematode-attracting-activity/review.md). The original XML and publisher HTML were unavailable for a fresh read. The earlier observations supply the culture and assay details. The present comparison checks the names separately.

## How the names connect

[UniProt proteome UP000008784](https://www.uniprot.org/proteomes/UP000008784) lists ATCC 24927, CBS 115.81 and DSM 1491 for the same fungal strain. Its taxon identifier leads to [NCBI strain 756982](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=756982), whose parent is *Orbilia oligospora*. [Zhang et al.](https://doi.org/10.1038/s41598-019-40493-x) report obtaining CBS115.81 for a separate trap study. Their statement documents their own culture. It cannot establish how Hsueh and colleagues obtained theirs.

The July 2026 NCBITaxon release lists the bacterial name used by Choi and colleagues as a related synonym of *Lacticaseibacillus paracasei*. This resolves the reported species name. It does not provide an independent identification of YSM0385. The separate wild isolate Y091 was identified only to genus.

## Which observations could explain attraction?

The graphs for [fungal traps](../data/traits/morphology/fungal_nematode_trap_formation.yaml), [adhesive nets](../data/traits/morphology/fungal_adhesive_net_trap_formation.yaml) and [fungal feeding](../data/traits/ecology/fungal_nematophagy.yaml) all use a protein example from strain 756982. Their ten edges concern trap development, immobilization, colonization or feeding. None links a process in the producer to the animal’s choice of direction.

The destination matters. In [Yu et al.](https://doi.org/10.1271/bbb.120173), the Results on page 4 and Figure 4 on page 6 describe a change in orientation toward salt. That observation cannot establish movement toward the fungus or its protein. [Chen et al.](https://doi.org/10.1128/spectrum.01872-22) describe animals passing through fungal rings. Passage alone leaves open whether the animals preferentially approached a ring. The [previous review of ring entry](nematode_attracting_activity-movement-research-2026-12-26.md) explains this distinction.

[Lin et al.](https://doi.org/10.1371/journal.pbio.3002400) cite Hsueh in their introduction. A [separate bibliography](https://doi.org/10.1016/j.isci.2023.107404) points to [PMID 34526503](https://pubmed.ncbi.nlm.nih.gov/34526503/). Only the citation was verified here. The [source inventory](nematode_attracting_activity-producers-sources-2026-12-28.json) distinguishes the documents read from the earlier observations. A causal graph still needs evidence connecting a microbial process with directed movement toward its producer or its products.
