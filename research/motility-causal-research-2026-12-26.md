# How an inner dynein arm helps a green alga swim

*Chlamydomonas reinhardtii* moves through water by beating its two flagella. [Coppola and Kantsler](https://doi.org/10.1038/s41598-020-79887-7) recorded wild-type swimming speeds after the pump stopped (Figure 2a). The individual paths in Figure 3 show what the [motility record](../data/traits/morphology/motility.yaml) describes at the level of a cell. The ability to swim is distinct from the direction a swimmer takes at a viscosity boundary.

## What the arm contributes

[Myster and colleagues](https://doi.org/10.1091/mbc.8.4.607) identified the product of DHC1 as the alpha heavy chain of inner dynein arm I1. Cells lacking this chain failed to assemble I1. In a [follow-up study](https://doi.org/10.1083/jcb.146.4.801), a shortened chain lacking its motor domain still assembled with the beta chain and other subunits. [Toba and colleagues](https://doi.org/10.1091/mbc.E10-10-0806) confirmed the presence of intermediate and light chains in such complexes. Their Table 2 credits the earlier paper for a swimming speed used in the comparison.

Table II on page 808 of the follow-up study lets us compare cells with outer dynein arms present.

| Cells | Mean swimming speed (µm/s) | Mean beat frequency (Hz) |
| --- | ---: | ---: |
| Wild type | 150.3 | 61.1 |
| pf9-3, missing I1 | 72.3 | 60.8 |

The two groups beat their flagella at nearly the same frequency, yet the cells without I1 swam at less than half the wild-type speed. Cells with a shortened alpha chain recovered much of that speed. G4+OA and E2+OA averaged 136.9 and 136.7 µm/s. The authors report group means with different sample counts for speed and beat frequency. The values cannot establish how far any one cell moved per beat.

## What remains open

[Wilson and colleagues](https://doi.org/10.1002/cm.21252) observed a shorter recovery stroke in cells lacking I1 (Figure 12). The cells in that comparison had a single flagellum and rotated in place. We cannot tell from these observations how much the shorter stroke explains the speed difference between swimming cells. [Minoura and Kamiya](https://doi.org/10.1002/cm.970310205) estimated propulsive force from swimming velocity, so the estimate provides no independent measure of the force produced by the alpha chain.

[UniProtKB Q9SMH3](https://www.uniprot.org/uniprotkb/Q9SMH3/entry) represents the intact protein in the species. The strain annotations in the entry and the strain labels in Table I do not establish a single shared stock across these experiments. The [source inventory](motility-causal-sources-2026-12-26.json) identifies each archived version and the evidence used for each step. The earlier overview of microbial locomotion remains unchanged.
