# Where does a Caulobacter filament exceed 0.9 µm in width?

A filament can pass the [large width threshold](https://w3id.org/metpo/1000890) at a bulge while both ends remain thin. [Harris, Dye and Theriot](https://doi.org/10.1111/mmi.12811) describe bulges that often grew beyond **1 µm across** in a *Caulobacter* strain with altered MreB during FtsZ depletion.

## What changed as the cells grew?

In Figure 1 the parent strain CB15N maintained a width of about 0.7 µm as it elongated. A cell with altered MreB gave rise to two daughters with different shapes. The thin daughter developed wide regions. The wide daughter grew thin extensions. Both lineages came to include a mixture of widths.

This comparison implicates MreB in maintaining uniform width. The authors saw little tagged MreB in an expanding bulge. Expansion continued during FtsZ depletion, and even a thin cell could form a new bulge. The authors infer that growth there can proceed independently of both proteins. Their proposal that expansion compensates for growth elsewhere in the cell remains a hypothesis.

[UniProtKB A0A0H3C7V4](https://www.uniprot.org/uniprotkb/A0A0H3C7V4/entry) identifies native MreB in the reference strain. The article calls the strain *Caulobacter crescentus* CB15N. UniProt lists *Caulobacter vibrioides* NA1000 / CB15N. The variant protein and the fluorescent reporter differ from that reference sequence.

## Which measurements support the category?

The authors divided the cell outline into short segments along the long axis. For each segment they divided its projected area by its thickness along the axis to estimate the width across the cell.

| Evidence | What it establishes | Limit |
| --- | --- | --- |
| Figure 1 and its legend | Width changes with position and time. | The authors use 0.7 µm as the comparison here. The maps have separate color scales. |
| Figure 3 and its legend | The plots include 5,780 segments from 143 reference cells and 8,672 from 166 variant cells. | Longer cells can contribute more segments. These counts cannot give the proportion of cells above 0.9 µm. |
| Results for Figure 5B–C and the Discussion | Bulges appeared in initially thin filaments. The authors explicitly report local widths above 1 µm. | This reading uses the text and captions. I inspected the images for Figures 1 and 3 only. |

The reported local values exceed 0.9 µm under either reading of the boundary in METPO. A bulge alone cannot establish the mean width of the filament. In cells of the variant that continued dividing, the widest parts usually measured less than 1 µm. That upper limit still allows widths between 0.9 and 1 µm.

## A separate observation in a marine isolate

The [species description of *Marinobacterium lacunae*](https://doi.org/10.1007/s00203-023-03627-4) reports a width of 1.0 to 1.5 µm for cells of strain AK27. It gives no evidence that these cells acquired their width through the same pattern of growth.

The [source inventory](cell_width_large-bulge-sources-2026-12-27.json) identifies the archived article, figures, protein, family, taxonomy and species records.
