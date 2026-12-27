# What do the measurements show about fungal absorbing branches?

The defining feature of [traitmech:000665](../data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml) is a cluster on a runner hypha outside the root. The branches divide repeatedly into finer pairs. The studies below distinguish three events that can look similar in a still image.

## What joins at a fork?

[Richter et al.](https://doi.org/10.1039/d3lc00859b) describe three to eight hyphae near a germination site in *Rhizophagus irregularis* MUCL 43194 (Figure 2b). In Figure 5e, the tip of one hypha joins the side of another. The two arms existed before the junction. For a tip division the order would be reversed. Neither passage follows the development of a cluster on a runner.

The strain matters here. Four [UniProtKB entries](https://rest.uniprot.org/uniprotkb/search?query=organism_name%3A%22Rhizophagus%20irregularis%22%20AND%20%28gene_exact%3AFAT1%20OR%20gene_exact%3AFAT2%20OR%20gene_exact%3ARiFAT1%20OR%20gene_exact%3ARiFAT2%20OR%20protein_name%3A%22fatty%20acid%20transport%22%20OR%20protein_name%3A%22long-chain-fatty-acid%22%20OR%2035285673%29&format=json&size=40) list MUCL 43194, DAOM 197198 and DAOM 181602 together under taxon 747089. [Sugiura et al.](https://doi.org/10.1073/pnas.2006948117) also identify the two DAOM numbers as vouchers for the same fungus. These names connect the studies to the record’s example. The observation of two branches emerging hours apart in Richter’s Figure 6 concerns another strain, MUCL 41833.

## What did the authors count?

Richter et al. grouped hyphae by length and divided their counts by the number of sites that germinated within 14 days. The two middle columns give the reported ratios of those counts on day 14 to day 7. The last column uses a different denominator. It includes all potential germination sites, even those where nothing emerged. The authors could not reliably identify those sites on plates.

| Culture | Chip ratio | Plate ratio | Germination on chip at day 14 |
| --- | ---: | ---: | ---: |
| *R. irregularis* MUCL 41833 | 1.082 | 1.263 | 90.9% |
| *R. irregularis* MUCL 43194 | 1.017 | 1.047 | 88.3% |
| *R. intraradices* MUCL 49410 | 1.437 | 1.549 | 92.5% |

For MUCL 43194 the counts changed little, even as hyphae continued to lengthen on plates. None of these numbers measures how often one tip divided or how the diameter changed from one division to the next.

## Does nutrient uptake precede branching?

Sugiura et al. propose that use of myristate promotes differentiation. In Figure 3A, a fluorescent fatty acid derivative appeared first at existing cluster tips and later in runners. Germ tubes also took up probes. Figure 3B measures transcript abundance. Figure 3C traces carbon from myristate into glucosamine from fungal walls. Those measurements support nutrient use but do not locate it at a future fork.

[Brands and Dörmann](https://doi.org/10.1094/MPMI-01-22-0026-R) report fatty acid uptake in yeast expressing RiFAT1 or RiFAT2 and compare expression in colonized roots and external mycelium. Their abstract leaves the role of either protein in branch formation open. [Kuga et al.](https://doi.org/10.1111/j.1469-8137.2007.02345.x) cite the original cluster study when discussing vacuoles. Their Figure 7 shows staining at existing branch points on germ tubes of *Gigaspora margarita*.

The [earlier comparison](fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json) and these [source details](fungal_branched_absorbing_structure_formation-measurements-sources-2026-12-27.json) leave a specific gap. A causal graph needs evidence linking an initiating event to repeated divisions and narrowing within an identified cluster. The evidence reviewed here does not establish that sequence.
