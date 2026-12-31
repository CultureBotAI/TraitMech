# Gas-vesicle architecture and cellular buoyancy — 2026-12-10

Two representative graphs distinguish the gas-vesicle organelle from its
physiological contribution to flotation. The morphology graph has ten nodes
and eleven edges; the physiology graph has eight nodes and seven edges. Both
retain the existing trait identities, definitions, hierarchy and mapping status.
Their scope identifies the organisms and the steps inferred across experiments.

## Structural evidence

[Huber et al. 2023](https://doi.org/10.1016/j.cell.2023.01.041) resolves the
GvpA2/GvpB shell of a selected narrow population of *B. megaterium* vesicles
produced from a heterologous operon in *E. coli*. This is not a demonstration
that purified GvpA alone builds an organelle. Native cyanobacterial vesicles
provide comparative two-dimensional views. Thin-ice deformation and selection
for a particular helical geometry constrain the structural sample.

Luminal hydrophobic residues and computed openings provide a physical
explanation for water exclusion and passive gas exchange. They are not new
direct permeability measurements, and the static pores do not fully explain
passage of larger gas molecules. The graph does not imply gas pumping or an
oxygen-specific lumen. Whole-organelle geometry, the seam, the proposed
ratcheting mechanism and nucleation remain models with unresolved details.

GvpC removal and recombinant re-addition, including repeat-substitution
variants, support shell reinforcement in the cyanobacterial preparation.
Original Figures 6 and S6 distinguish the measured pressure curves and
purification controls from docking models. Binding direction and atomic
contacts are not uniquely resolved. Three independent re-additions support
the assay result; fitted uncertainty is not a universal natural collapse
threshold. The *B. megaterium* preparation lacks GvpC, so GvpC is not asserted
to be universally necessary for organelle formation.

## Correction of the former strain attribution

[Mlouka et al. 2004](https://doi.org/10.1128/JB.186.8.2355-2365.2004) studies
*Microcystis* PCC 7806 and PCC 9354. The former NIES-843 protein example was
not supported by that strain-specific experiment. Current
[B0JPK6](https://rest.uniprot.org/uniprotkb/B0JPK6.json) remains a valid
NIES-843 reference, reviewed entry 78/sequence 1, taxon 449447 and proteome
UP000001510. Its database identity and the incorrect experimental attribution
are separate issues. The new graph removes that attribution and qualifies
the species-level canonical example.

The original genetic and microscopy evidence also limits mechanistic claims.
The *gvpN* insertion suppresses downstream *gvpJ/gvpX* expression, preventing
an isolated GvpN assignment. Other mutants retain *gvpA* transcripts while
losing detectable protein and organelles; they do not distinguish translation
from degradation. The study does not supply complementation. Different
immunoblot loading for enriched vesicles and extracts prevents quantitative
comparison of band intensity. Cryopreservation-associated mutant enrichment
may reflect differential survival. Universal accessory requirements and the
previous unqualified GvpD branch are not retained.

## Direct flotation evidence and physical interpretation

[Ramsay et al. 2011](https://doi.org/10.1073/pnas.1109169108) compares native
strain 39006 with a gas-vesicle-locus deletion. The deletion sediments while
the wild type remains buoyant; microscopy identifies abundant vesicles in
surface cells. A heterologous locus/vector comparison in W3110 strengthens
the organelle-level attribution without isolating any single protein.
Reduced aeration increases the expression reporter conditionally on growth
phase and regulatory background. Oxygen concentration and the molecular
sensor were not directly established.

Density reduction is the explicit physical interpretation connecting the
hollow structure to flotation; it was not directly measured in these assays.
Net buoyancy also depends on cell mass and the surrounding medium. Surface
retention is not a single-cell velocity measurement, and pellicle-like
appearance does not establish a biofilm matrix or field ecological advantage.
Pressure-induced loss of phase-bright structures supports the consequence of
collapse; residual small vesicles may resist pressure or reform. The new
graphs keep these limits distinct from the cyanobacterial pressure assay.
Quorum, RsmA, individual paralogue regulation and ecological competition are
not expanded into additional causal branches here.

## Native reference identity and ontology scope

The structural study explicitly names
[P10397](https://rest.uniprot.org/uniprotkb/P10397.json) for the GvpA model and
[P09413](https://rest.uniprot.org/uniprotkb/P09413.json) for recombinant GvpC
design. Current reviewed versions are 88/3 and 83/1, respectively; both use
taxon 1166, *Dolichospermum flosaquae*. Neither current entry supplies a
reference proteome. These references do not independently sequence CCAP
1403/13F, and the GvpC tag, linker and repeat substitutions are experimental
modifications. The structural reference in the buoyancy graph is not
misrepresented as a Serratia protein or its direct flotation measurement.

[IPR047870](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR047870/) is a
full GvpA family and occurs in the native entry. The inspected IPR000638
family is broader and includes accessory GvpA-like proteins. Despite its
protein-like short label,
[IPR002003](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR002003/) is
explicitly a repeat. It cannot identify the whole GvpC protein. The latter
therefore retains a documented reviewed label-only identity.

## Inspection, validation and provenance

Original main Methods, Results and Discussion were inspected for all three
papers. The selected original images were Mlouka Figures 5–6, Huber Figures
2, 6 and S6, and Ramsay Figures 2–3. Ramsay Figure 3 is a small original image;
it supports qualitative comparisons, while numeric claims come from the main
text. Other supplemental images, raw data, maps, coordinates and videos were
not independently analyzed. The earlier Falcon report supplied discovery
leads and did not certify any mechanism.

The manifest verifies sixteen originals against their library hashes and
receipts: three articles, seven images, three UniProt responses and three
InterPro responses. All sixteen have durable local imports with Drive
publication pending. No pending object is called shared. An initial Mlouka
registration returned an opaque failure; the failed receipt is retained and
the later retry completed with exit 2. Exact-DOI local catalog checks were
empty and retrieval returned generic failures, which do not prove global
absence from Drive. Public originals were acquired without access bypass.

Twenty-four new graph/protein excerpts are verified against original text or
native fields. An initial canary identified three short snippets; expanded
exact phrases passed. Isolated graph, predicate, protein and unapplied-grounding
checks pass. One unchanged old record-level review citation in the morphology
record lacks an excerpt; no new excerpt warning remains. Guarded application,
append-only histories, maintained regeneration, full QC and native self-review
are required before completion. This is curator self-review, not independent
review or human approval. No paid research or author contact was used.
