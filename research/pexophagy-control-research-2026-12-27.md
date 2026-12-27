# Why can a modified receptor persist when peroxisome turnover falls?

The yeast receptor Atg36 links peroxisomes to the machinery of selective autophagy. [Yu and colleagues](https://doi.org/10.7554/eLife.74531) asked how the peroxisomal exportomer restrains that process. Two experiments distinguish the effect of its Pex1/6 ATPase on the receptor from the role of the scaffold Atg11 in processing the cargo.

## Which reaction did the ATPase affect?

In Figure 3F, the kinase Hrr25 transferred phosphate to Atg36. The authors report that adding Pex1/6 reduced the signal by about 70%. The reduction was small with a different ATPase, Cdc48, even though the two enzymes had similar basal ATPase activities in Figure 3 supplement 2D. The Walker B variant of Pex1/6 also lost the inhibitory effect.

The most informative comparison puts two kinase substrates in the same reaction. In Figure 3G, labeling of Atg36 fell in the presence of Pex1/6 while labeling of Atg19 continued. Hrr25 could still act on another receptor. The study leaves open how Pex1/6 limits phosphorylation of Atg36.

## Which effect required Atg11?

Figure 4C measures the percentage of cleaved GFP from a peroxisomal membrane reporter, Pex11-GFP. The bars show means from three independent experiments with standard errors. [Supplementary File 1](https://doi.org/10.7554/eLife.74531#additional-files) identifies the BY4741 derivatives in this comparison.

| Lanes | Strains | Observation |
| --- | --- | --- |
| 1 and 2 | VDY5859 and VDY5862 | The receptor deletion gives a low cleavage signal. |
| 3 and 4 | VDY5863 and VDY5864 | Both lanes show modified receptor. The rise in cleavage with the shortened receptor largely disappears when Atg11 is absent. |
| 5 and 6 | VDY5865 and VDY5866 | A Pex15 segment that restores contact through Pex6 reduces cleavage. The L22S change reverses that effect. |

The table labels the receptor in VDY5864 as Atg36∆30. The figure identifies the deletion as N-terminal. These lanes address a different question from the nitrogen starvation time course in Figure 1D. Comparing the heights of the bars across the two experiments would mix different growth conditions.

[Motley and colleagues](https://doi.org/10.1038/emboj.2012.151) found that Atg11 copurified with Atg36 during starvation. In Figure 7B–C, the fraction of cells showing proximity between peroxisomes and Atg11 puncta fell from over 65% to under 15% in the absence of Atg36. Both groups lacked Atg1, blocking further autophagosome formation. That experiment locates the cargo. Figure 1 separately follows membrane and matrix reporters into the vacuole and tests the role of vacuolar proteases.

The [regulatory graph](../data/traits/physiology/pexophagy.yaml) therefore keeps phosphorylation, scaffold association and turnover distinct. A cytosolic form of Pex3 also allowed Atg36 phosphorylation while processing remained defective, according to the Results in Yu et al. The [source inventory](pexophagy-control-sources-2026-12-27.json) lists the panels examined and the limits of that comparison.
