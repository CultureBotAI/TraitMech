# Where ATP forms during arginine breakdown

The [arginine dihydrolase record](../data/traits/physiology/arginine_dihydrolase_activity.yaml) describes a pathway. The same name also appears under [EC 3.5.3.6](https://iubmb.qmul.ac.uk/enzyme/EC3/5/3/6.html) for its first enzyme. ATP forms at the third step.

| Step | Reaction in the direction of arginine breakdown | Evidence |
| --- | --- | --- |
| ArcA, arginine deiminase | L-argininium + water → L-citrulline + ammonium | [O53088](https://www.uniprot.org/uniprotkb/O53088/entry) |
| ArcB, ornithine carbamoyltransferase | L-citrulline + hydrogenphosphate + a proton → L-ornithinium + carbamoyl phosphate | [O53089](https://www.uniprot.org/uniprotkb/O53089/entry) |
| ArcC, carbamate kinase | Carbamoyl phosphate + ADP → ATP + carbamate | [EC 2.7.2.2, reaction 1a](https://iubmb.qmul.ac.uk/enzyme/EC2/7/2/2.html) |
| Spontaneous reaction | Carbamate + water + a proton → ammonium + hydrogencarbonate | [EC 2.7.2.2, reaction 1b](https://iubmb.qmul.ac.uk/enzyme/EC2/7/2/2.html) |

[O53090](https://www.uniprot.org/uniprotkb/O53090/entry) reports the combined equation for the last two rows in the opposite direction. Separating the rows identifies carbamate as the immediate product alongside ATP. The graph uses the ionic forms in the [source inventory](arginine_dihydrolase_activity-causal-sources-2026-12-26.json). All four rows balance for atoms and charge. The two protons in the overall balance reflect the choice of ionic forms.

## What the measurements establish

[Zúñiga and colleagues](https://pubmed.ncbi.nlm.nih.gov/9696763/) distinguished the three genes. The reviewed protein records cite that paper and identify *Latilactobacillus sakei*. [Rimaux and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC3416364/) describe the same functional assignments for CTC 494. The shared assignments do not establish identical sequences in that strain.

[The CTC 494 study](https://doi.org/10.1016/j.fm.2010.11.016) reports citrulline and ornithine. [The later study](https://doi.org/10.1016/j.resmic.2012.11.004) describes citrulline leaving the cell and returning. The equations predict **one ATP for each completed conversion**. The amount of citrulline outside a cell cannot tell us how many conversions reached the kinase step.

## Ontology corrections

GO:0008792 describes decarboxylation. The first step here is deimination, GO:0016990. GO:0019546 is obsolete. Its replacement, GO:0006527, covers L-arginine catabolism generally. The graph places the specific deiminase route under that broader process. Each enzyme has its own InterPro family.
