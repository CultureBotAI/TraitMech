# Representative Myxococcus collective predation

Target: `traitmech:000701`, collective bacterial predation. The maintained graph
contains nine nodes and nine contribution edges. It separates coordinated group
movement, contact-dependent prey killing, prey lysis and prey-supported predator
growth. These are complementary requirements of the represented phenotype;
none is asserted to confer it alone. The graph is a synthesis of distinct
laboratory assays, not an uninterrupted pathway measured in one strain.

The definition, hierarchy, original record evidence and first scope discussion
are preserved. Mapping status remains `PROPOSED`. The updated open discussion
retains unresolved nutrient transport, toxin identity, individual benefits and
mechanism breadth. The qualified species example openly identifies laboratory
material. The playbook's natural/unperturbed requirement for quantitative
measurements does not prohibit a cited qualitative reference taxon.

## Group organization and its limits

[Rombouts et al. 2023](https://doi.org/10.1038/s41467-023-41193-x) supports the
A- and S-motility contributions to efficient group predation. The actual strain
table identifies the A-defective DZ2 derivative as GltJ DNterm222, not the
`aglQ` deletion used by other studies. Its reporter-specific `pilA` backgrounds
also differ. A-motility contributes to directional movement in isolated and
grouped cells; S-motility contributes to cohesion. Scout, loner and swarm are
changing analysis categories rather than fixed cell types. Trail overlap does
not identify a chemical signal or demonstrate its sensing mechanism.

Figure 5 measures loss of prey HU-mCherry fluorescence relative to an uninvaded
zone. It is not a nutrient-assimilation assay. WT differs from either motility
mutant, whereas the mutant-to-mutant comparison is not significant. CF contains
casitone and citrate. The WT has six independent experiments, each motility
mutant four; tracked cells are not additional biological replicates.

[Zhang et al. 2020](https://doi.org/10.1128/AEM.02286-19) provides boundary
evidence: DK1622 can kill and lyse prey as individual cells. The `aglZ` dataset
also includes pairs or triples. Thus group feeding and solitary killing can
coexist. Fragment disappearance does not establish assimilation, and no toxin
or pore is identified. The graph does not impose obligatory cooperative attack
or equal fitness benefits.

[Morgan et al. 2010](https://doi.org/10.1128/AEM.00414-10) adds natural-isolate
breadth: sixteen natural M. xanthus isolates were compared with laboratory GJV1
and three other Myxococcus predators against twelve prey. Five temporal blocks
are distinct from radial measurements within each plate. Swarm distance is a
performance measure interpreted partly through growth, not selective predator
CFU. These results are context for breadth, not a molecular mechanism or direct
nutritional proof for every isolate.

## Killing, lysis and feeding

[Thiery et al. 2022](https://doi.org/10.1016/j.celrep.2022.111340) supports exact
DK1622 `MXAN_3106`/KilC and `MXAN_2442`/SctN contributions. KilC deletion reduces
viable-prey loss and contact-associated killing; complementation supports the
genetic attribution. The KilF and KilD strains in this paper are plasmid
insertions, not clean deletions. Rich-medium motility controls limit a general
motility-defect interpretation.

SctN deletion permits many dead but unlysed E. coli cells. WT SctN restores
lysis, whereas Walker-A K172A does not. This supports an ATPase-related
requirement without measuring purified ATP turnover or identifying an exported
toxin. WT-background fluorescent fusion expression is not a mutant-rescue
experiment. The main-text double-mutant description and Figure 2 labels differ;
claims use the actual panel-specific genotype. The study also contains a
T6SS-locus discrepancy, which is not propagated into the graph.

Figure 6 compares nutrient-free TPM, casitone, live prey and sonicated E. coli.
Pre-lysed prey restores expansion in mutants impaired on live prey, placing
those defects upstream of resource use. Four-day radius change measures
expansion, not direct assimilation or predator biomass. Gram-positive prey show
a different dependence on T3SS*. The screening CF recipe printed in this paper
also differs from the CF recipes in the other studies; they are not silently
interchanged.

[Seef et al. 2021](https://doi.org/10.7554/eLife.72409) supplies a complementary
growth observation. WT cells elongate and divide during prey invasion; the
`kilACF` mutant shortens without observed division. The 16 WT and 20 mutant
cells span two biological replicates. Rich-medium growth and motility controls
are informative, but CF contains other nutrients and is not a sole-prey-carbon
experiment. Methods/captions describe five hours whereas the prose says six.
Fixed-cell flow fractions are not viable CFU. Motility-deficient cells can kill
when contact is imposed; contact machinery is distinct from reaching prey.

[Mendes-Soares and Velicer 2013](https://doi.org/10.1007/s00248-012-0135-6)
provides selective predator/prey CFU evidence in GJV2, a rifampicin-resistant
laboratory descendant of GJV1. All nine tested prey support predator growth.
The 24–60-hour growth interval excludes initial residual growth on prey-free
medium. The nonexpanding lawn assay differs from the swarm assay, and growth
and swarm performance do not generally track one another. This supports the
feeding component while cautioning against diameter as a universal proxy.
It does not establish the molecular uptake route or organization of each cell.

## Newer mechanism constraints and protein identity

[Herrou et al. 2025](https://doi.org/10.1038/s41467-025-58967-0) revises the older
mechanism model. KilP is the major pilin; KilK and KilO act as adapters. KilP
A96C fails to complement alone and is imaged in a merodiploid context. Kil
assembly can persist without T3SS*, while T3SS* recruitment depends on Kil.
Tips1–3 require T3SS* for the tested intoxication function; Tip4 can support
killing without lysis. Therefore neither universal assembly interdependence nor
universal independence of killing from T3SS* is encoded.

The structural complexes, pilus architecture and cross-species comparisons in
this work include AlphaFold models. They are not resolved experimental
structures or direct evidence of penetration, toxin transport or all-homolog
function. Complementation depends on prey ratio and background; Tip2 rescue
uses C. crescentus after weak E. coli rescue. These limits remain distinct from
the selected DK1622 protein examples.

Native UniProt identifies KilC `Q1D7R4` (482 residues, entry 101/sequence 1) and
SctN `Q1D9L1` (437 residues, entry 134/sequence 1) at the exact loci used in the
2022 study. Both are unreviewed members of reference proteome `UP000002402`,
DK1622, `NCBITaxon:246197`, beneath species `NCBITaxon:34`. The sequence records
do not certify study stocks, tagged constructs or DZ2 sequences. SctN is
assigned the checked whole-protein family `InterPro:IPR013380`. KilC remains
reviewed label-only because `IPR001775` and `IPR050810` are broader channel
families. The latter's description is marked machine-generated and unchecked;
it is not used as experimental causal evidence.

## Inspection and provenance

Seven original scientific texts and their Methods/captions were read. Actual
main figures inspected: Rombouts 1–5, Zhang 1–6, Morgan 1–4, Mendes-Soares 1–3,
Seef 1–6, Herrou 1–7 and Thiery 1–6. Additional actual material inspected:

- Rombouts supplementary PDF page 12, the strain table; other pages were not
  visually reviewed.
- Seef supplements 2/2, 2/6, 3/3, 4/1, 4/2, 5/1 and 5/2. The attempted
  supplementary strain DOCX returned an invalid container and remains a failed
  acquisition. Figure 7, raw movies and source datasets were not reviewed.
- Herrou supplementary pages 2, 13, 14, 15 and 17, including reporter and
  complementation controls. Other supplementary pages were not fully reviewed.
  The S14 panel's `aglA` label differs from the surrounding `aglQ` descriptions.
- Thiery original PDF pages 4–9, 13–15, 18, 20–21 and 27–29 were visually
  inspected. Main text and Methods were read, with selected supplementary
  tables/captions. Remaining supplementary figures and raw data were not reviewed.

The companion manifest records 54 selected original articles, figures,
supplements and native metadata snapshots, with actual acquisition times,
checksums and verified library receipts. Pending publication is not described
as shared. Extracted text and rendered pages are working derivatives, not
additional original sources. No copyrighted originals are committed here.

The guarded writer appended a per-record event and a repository history record.
Isolated schema, graph, predicate, snippet, mapping and protein-coverage checks
passed, and the two protein entries passed a live UniProt audit. Committed-source QC and the final scientific assessment are recorded separately
in the retained review bundle. These checks establish this bounded curation scope; they do not
complete the corpus-wide goal or constitute independent human sign-off.
