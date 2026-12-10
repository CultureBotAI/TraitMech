# Gliding: separate secretion, surface motion and traction

Target: `METPO:1000706`, `data/traits/morphology/gliding.yaml`.
The revised graphs separate two bacterial lineages and their experimental
backgrounds. Definition, REVIEWED mapping status and record-level evidence are
preserved. The existing Falcon report supplied discovery leads; no paid
provider call was made.

## Flavobacterium branch

[Nakane et al. 2013](https://doi.org/10.1073/pnas.1219753110) explicitly identifies
UW101/ATCC 17061, its CJ1827 derivative and the CJ1922 sprB deletion strain.
Results, relevant Methods and Figure 2 were inspected. SprB deletion and
antibody perturbation support its role in surface movement and binding.
Live-cell trajectories distinguish adhesin motion from cell translocation:
SprB can move on a nontranslocating cell, whereas some rear-directed signals
remain nearly fixed relative to the substrate in a moving cell. Substrate
coupling therefore has its own contributing edge. The source's mechanical
model supports the interpretation of force transmission, but its rigid-track
assumptions are not presented as direct structural observations.

[Vincent et al. 2022](https://doi.org/10.1371/journal.pbio.3001443) uses CJ1827,
explicitly an rpsL2 derivative of UW101. Main Results, relevant Methods and
Figure 4 were inspected. Reversible CCCP/nigericin perturbations and GldM
protease accessibility support proton-dependent operation under the measured
conditions. These assays do not establish a universal rule that voltage
cannot contribute to gliding, or an isolated-motor proton stoichiometry.
GldL E49A loses surface SprB labeling and adherence; GldL E59A retains surface
SprB but loses adhesin motion. Nonadherent deletion/E49A cells do not have a
measured gliding velocity in the relevant assay. Surface presentation and
surface motion are separate processes, neither sufficient for displacement.
The study's peptide/NMR, heterologous interaction and tagged-protein assays
have distinct contexts. GldL and SprB do not follow the same trajectories;
a particular tread or cogwheel architecture remains a model.

The protein example A1E5U5 is native UW101 SprB, taxon NCBITaxon:376686,
proteome UP000006694, entry version 83 and sequence version 1 in the acquired
UniProt response. It is explicitly UNREVIEWED. This is the wild-type reference
example, not a mutant or fluorescent construct. SprB-repeat and type-B T9SS
cross-references do not identify the entire adhesin. GldLM is a protein complex
with no single accession substituted for the complete motor. PMF retains the
repository's proposal-backed METPO:1007500 mapping.

## Myxococcus branch

[Yang et al. 2004](https://doi.org/10.1128/JB.186.18.6168-6178.2004) supplies
the precise DK1622 anchor for AglZ. Table 1, deletion/complementation Methods,
the relevant Results and Figure 3 were inspected. A markerless deletion
eliminates observed isolated-cell movement, and aglZ-his6 complementation
restores it. Social motility persists; colony-spreading area alone is not
used to establish single-cell gliding. Native Q1D823 is not the complementing
His6 fusion or a fluorescent reporter. Its live UniProt entry is reviewed,
taxon NCBITaxon:246197/proteome UP000002402, entry 124/sequence 1. The former
entry-123 metadata is refreshed without changing sequence identity. Receiver
domain cross-references are not treated as identities for full-length AglZ.

[Islam et al. 2023](https://doi.org/10.1126/sciadv.abq0619) uses DZ2 in its
CglB studies. Main Results, relevant Methods and Figure 5 were inspected.
CglB deletion prevents productive substrate coupling while AglZ-YFP-marked
complexes still traffic. On hard agar, mutant clusters do not remain fixed
relative to the substrate; in chitosan-coated TIRF chambers, their speed and
lifetime remain similar. These surface contexts are kept distinct.
CglB antibody localization is used because the attempted fluorescent/tagged
CglB constructs were nonfunctional. Beads are transported on immobilized
wild-type cells but not the corresponding mutant; this is evidence for
coupling, not a cell-displacement measurement in that assay. The D56A result
supports the importance of a predicted adhesive domain, without proving a
specific ligand, metal-coordination state or atomistic activation cycle.

GltA/B/K-dependent CglB retention is represented separately from export.
The paper's triple-mutant/protease/immunolabeling observations show that
CglB can reach the surface without GltABH, leaving its export route unresolved.
The Glt platform is an aggregate protein node. Its heterologous pulldown
experiment supports complex association; full-length GltC was unstable and
detected as degradation products, so intact atomic contacts or stoichiometry
are not inferred. CglB accession candidates returned by the selected query
are DK1622-associated; no exact DZ2 sequence example is asserted. The native
DK1622 AglZ example anchors only its own experimental branch.

## Scope, provenance and checks

The former genome-complement prediction edge is removed from the causal
mechanism. A predicted capability does not establish expression or observed
movement. T9SS presence is likewise insufficient evidence for gliding.
Other microbial lineages and unresolved motor-to-adhesin hardware remain
explicit discussion topics. This is representative bacterial coverage,
not an exhaustive treatment of all gliding systems.

The shared catalog was checked for selected new primary sources and its get
workflow attempted before fallback acquisition. Valency and web search
confirmed the AglZ primary paper identity. Original PMC HTML, inspected
figure images and public API JSON are registered through the literature CLI;
derived text is only a reading aid. The source manifest records hashes,
rights and actual publication receipts. The Islam source has a verified
Drive publication receipt; other entries retain their individual pending or
shared status. Pending items are not reported as shared, and rights-retained
originals are not copied into the public repository.

The mutation defaults to a dry-run preview. Seventeen graph/protein excerpts
match the acquired text after normalization; isolated schema, graph,
predicate-domain, snippet and taxon-matched protein checks pass for both
graphs. The record receives a guarded curation event and append-only history
on application. Maintained regeneration and full QC are recorded in the
final structured review once completed. Raw movies, quantitative datasets,
NMR spectra and experimental structural data were not independently
reanalyzed. Agent review does not confer human sign-off or close unrelated
corpus findings.
