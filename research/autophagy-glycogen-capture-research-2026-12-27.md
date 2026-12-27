# What enters an autophagosome, and what gets degraded?

The [yeast autophagy graph](../data/traits/physiology/autophagy.yaml) now separates the capture of glycogen from the processing of Gsy2, a protein associated with glycogen. [Isoda and colleagues](https://doi.org/10.1016/j.isci.2024.109810) observed both in *Saccharomyces cerevisiae*. The measurements answer different questions.

## Atg24 and protein turnover

In Figure 2D and E, the authors measured the fraction of GFP released from each tagged protein after 48 hours of nitrogen starvation. They scaled each reporter to its own wild-type mean. Without Atg24, the mean for Gsy2 falls below 0.3 on that scale, while the mean for the soluble protein Pgk1 remains above 0.8. These bounds come from the plotted bars. Each group has three observations. The panels do not report a statistical test comparing the effects across reporters.

Loss of Atg2 or Atg17 reduces both signals substantially. Loss of Atg11 also reduces both. The larger difference between reporters for Atg24 supports a contribution to Gsy2 processing. It leaves open whether Atg24 recognizes cargo directly or affects another step. The study calls this protein Snx4 as well as Atg24. A broad sorting nexin identifier would conflate distinct proteins, so the graph retains the specific name without assigning an accession.

In Figure 4C every group has elevated Atg45. The free GFP signal remains weak in the absence of Atg24. This supports the same direction of effect in another background. It cannot establish the order in which the two proteins act. The Results refer back to Figure 2B, which shows microscopy. The earlier reporter comparisons appear in Figure 2D and E.

## Atg45 and glycogen capture

In Figure 4D both groups lack Atg15, allowing autophagic bodies to persist. The Results call the comparator wild type. The panel labels and caption show that the comparison concerns the level of Atg45 in a shared Atg15-deficient background.

After six hours the authors report glycogen in about 40% of autophagic bodies at elevated Atg45, compared with less than 10% at the usual level. The plot summarizes percentages calculated **per cell**, with 30 cells per group and a Wilcoxon rank-sum P < 0.0001. These percentages describe how often a body contains visible glycogen. They give neither the fraction of cellular glycogen captured nor its rate of breakdown.

The stain can detect several polysaccharides. The glycogen-deficient comparison in Figure 1E supports the identity of the stained structures. Figure 4E shows glycogen in autophagosomes. Its distribution led the authors to propose increased membrane affinity, which remains a hypothesis.

## Why the separate degradation record stays open

The authors caution that unbound Gsy2 can weaken the correspondence between the reporter and glycogen. Images of enclosed cargo and cleavage of a protein tag cannot tell us where the carbohydrate itself is hydrolyzed. [GO:0061723](https://amigo.geneontology.org/amigo/term/GO:0061723) includes selective degradation. [GO:0000045](https://amigo.geneontology.org/amigo/term/GO:0000045) covers assembly of the compartment. Neither term specifically identifies the observed capture of glycogen. The graph describes that step explicitly and leaves [autophagic glycogen degradation](../data/traits/physiology/autophagic_glycogen_degradation.yaml) unchanged.

The [source inventory](autophagy-glycogen-capture-sources-2026-12-27.json) records both representations of this study and all six new excerpts. The [earlier assessment](autophagy-gsy2-research-2026-12-27.md) covers the receptor and its relationship to Atg8.
