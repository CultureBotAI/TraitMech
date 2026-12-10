# PHB polymerization and granule organization in H16

This curation replaces the generic graph for `traitmech:000067` with a
representative mechanism in *Cupriavidus necator* H16, called *Ralstonia eutropha*
in the experimental papers. PHB is one PHA subclass. The graph does not assert
that every PHA-producing organism uses this synthase class, PhaM or the same
granule architecture. Definition, hierarchy, mapping status and legacy
record-level evidence remain unchanged.

## Polymer formation and activation

[Pfeiffer and Jendrossek 2014](https://doi.org/10.1128/AEM.02935-13) assayed
tagged H16 PhaC1 and PhaM after recombinant expression. Polymerization, chemical
substrate, polymer and physical inclusion are now separate nodes. The assay
used a racemic 3HB-CoA reagent; the R-specific substrate node does not imply
that both enantiomers were incorporated. Continuous DTNB exposure inhibited
the synthase, so the discontinuous assay matters for interpreting activity.

PhaM increased activity and shortened the lag; unrelated protein controls
did not reproduce that effect. PhaM is not indispensable for every
polymerization event. Complex formation supports activation, but the available
size resolution does not establish a unique stoichiometry. DNA was unnecessary
for activation in vitro. The in vivo overexpression experiment used a
phasin PhaP1-deficient `ΔphaP1` background and is not treated as unmodified wild type.

## Attachment and inheritance

[Bresan and Jendrossek 2017](https://doi.org/10.1128/AEM.00505-17) distinguishes
PhaM-dependent DNA attachment from activation. C-terminal perturbations alter
attachment while retaining synthase activation in the tested constructs.
Chromosomal fluorescent fusions and constitutively expressed plasmid variants
are separate experimental contexts. Catalytically inactive PhaC C319A can
still interact with PhaM; interaction alone does not establish polymerization.

Nucleoid association supports orderly granule inheritance during division.
PhaM-deficient cells can still make PHB, and a daughter cell receiving no
granule can subsequently form one when carbon remains available. The graph
does not prescribe a DNA recognition sequence or interpret fluorescence loss
from late granules as protein degradation. The proposed link between
detachment and cessation of granule growth remains unproven. Conflicting
residue wording in a figure legend is not propagated as an exact substitution.

## Surface and regulation boundaries

[Bresan et al. 2016](https://doi.org/10.1038/srep26612) found no detectable
native granule coating with a phospholipid-binding reporter in the tested
bacteria, with cell-membrane and magnetosome controls. The reporter favors
particular lipids; its negative signal is not chemical exclusion of every
lipid in every lineage. Some engineered or isolated granules behaved
differently. GO:0070088 includes a phospholipid monolayer in its definition, so the
physical H16 granule retains its descriptive identity with that grounding
explicitly declined.
The conflicting architecture makes the term unsuitable as an exact grounding
for this node.

[Santolin et al. 2024](https://doi.org/10.1016/j.jbc.2024.107523) used engineered
Re2058/pCB113 extracts and heterologous *E. coli* reporter assays alongside
binding experiments. Pull-down enrichment, direct DNA binding and reporter
effects are distinct evidence. Its proposed regulatory cycle is not a fully
tested native H16 mechanism. Generic nutrient-control, phasin/PhaR and
depolymerization edges have been replaced by an explicit research gap;
transcription is not equated with protein production or one depolymerase
reaction with every PhaZ enzyme.

## Identity and provenance

P23608 is the current reviewed H16 PhaC entry, version139/sequence1, locus
H16_A1437. Q0KFC8 is the current unreviewed H16 PhaM entry,
version86/sequence1, locus H16_A0141. Both belong to reference proteome
UP000008210 and taxon381666. These are native component references, not exact
sequences of the tags, fusions or mutants used in every experiment. Automatic
PhaM naming does not establish membrane localization.

InterPro IPR010963 identifies the class I PhaC family. IPR050026 and its
NCBIfam NF043076 member describe the PhaM N-terminal domain and cannot identify
the complete protein with its C-terminal DNA-binding region. The whole PhaM
node retains a justified label-only identity. CHEBI:15452 and CHEBI:131525
distinguish the R-specific substrate and polymer; the neutral substrate
representation is not a statement about all solution protonation states.

The source manifest records original bytes, hashes, acquisition timing and
actual shared-library receipts. Failed challenge responses and the unverified
NCBIfam static page are excluded. All four main scientific texts were read.
Selected Bresan2017 and Pfeiffer2014 figures and Bresan2016 PDF pages5–9 were
visually inspected; supplements and raw data were not reanalyzed. Research
used the LBNL access workflow, shared literature CLI, CBORG discovery tools
and web verification without launching paid deep-research jobs or contacting authors. This is curator
self-review, not independent review or human approval.
