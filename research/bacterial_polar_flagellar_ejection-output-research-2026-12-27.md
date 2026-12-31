# What connects PleD activity to flagellar release?

The [developmental ejection graph](../data/traits/physiology/bacterial_polar_flagellar_ejection.yaml) describes a *Caulobacter* cell losing its polar flagellum as it develops a stalk. The enzyme experiments and the cell images answer different parts of that question.

## What the enzyme does

[Paul and colleagues](https://doi.org/10.1101/gad.289504) show a product accumulating in the four PleD lanes of Figure 5B. The four lanes without protein lack the corresponding spot. The main peak in Figure 5C is labelled *m/z* 689. The authors identify the product as c-di-GMP.

The [reference protein](https://www.uniprot.org/uniprotkb/B8GZM2/entry) links that study to [RHEA:24898](https://www.rhea-db.org/rhea/24898), also cited by [GO:0052621](https://amigo.geneontology.org/amigo/term/GO:0052621). The reaction uses two GTP molecules. Its ChEBI references supply the ion forms for the substrate and product. The mass spectrum alone cannot determine the charge of the nucleotide inside the cell.

Figure 7A reports relative initial velocities. I compared the plotted bar heights with the PleD control. The [source inventory](bacterial_polar_flagellar_ejection-output-sources-2026-12-27.json) records the pixel readings. Changes within two pixels of the baseline are unresolved. Repeated readings of the plot provide no additional biological replicates.

| Comparison | Reading of Figure 7A |
| --- | --- |
| PleD with DivJ or ATP separately | Both bars fall close to the control. |
| PleD with both | About 2.6 times the control. |
| D53N with both | Close to the control. |
| Two variants of the GGDEF motif | Both bars meet the baseline. |

Figure 7B uses a logarithmic scale and different reaction conditions. Its bars cannot be compared directly by height with panel A. In Figure 2 the authors infer phosphate transfer partly from loss of label on the donor. They could barely detect phosphorylated PleD. Together the comparisons support stimulation through Asp53 while allowing basal activity. The Results and caption for Figure 6A also describe inhibition by added c-di-GMP. That finding supports feedback in the purified system. The images for Figures 2 and 6 were outside this check.

## Which cells retain a flagellum?

[Aldridge and Jenal](https://doi.org/10.1046/j.1365-2958.1999.01358.x) identify the restored control in Figure 4D in the panel key and on page 383. The last sentence of the caption cites C instead. The key assigns C to the same motif deletion as B. The arrows in B, C, E and F mark poles with intact flagella. The agreement between the panel key and Results supports using D for the restored control. The comparison connects impairment of the output motif to retention. It leaves the specific role of c-di-GMP in release inferred across experiments.

[Kaplan and colleagues (2021)](https://doi.org/10.1016/j.jmb.2021.167004) counted the structures remaining at the poles. Table 1 distinguishes stalks, tomograms and remnants containing the P and L rings.

| Sample | Tomograms | Stalks | Remnants on stalked poles | Remnants on other poles |
| --- | ---: | ---: | ---: | ---: |
| Wild type | 201 | 18 | 17 | 18 |
| PleD deficient, lower density | 159 | 41 | 0 | 1 |
| PleD deficient, higher density | 100 | 29 | 2 | 0 |

The one remnant in the lower-density sample came from a lysed cell. These observations cannot give an ejection rate. Figure 1J labels a plug in the averaged structure. The density leaves its molecular identity open in this experiment.

## Why the same explanation cannot be assigned to inward movement

In [*Bdellovibrio*](https://doi.org/10.1038/s41564-023-01401-2) the authors describe the P ring with the displaced motor while the L ring still surrounds the filament at the junction with the sheath. The two rings have separated. This differs from the paired remnant in *Caulobacter*. The authors propose that incorporation of the sheath into the outer membrane could drive the filament inward. The static views leave the force unresolved, so the [internalization record](../data/traits/physiology/bacterial_flagellar_filament_internalization.yaml) receives no edge from the ejection study.
