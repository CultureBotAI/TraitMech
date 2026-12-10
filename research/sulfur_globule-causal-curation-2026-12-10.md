# Sulfur-globule formation and compartment architecture

The curated graph distinguishes SQR-driven cytoplasmic sulfur deposition from
the periplasmic envelope architecture of a phototrophic model. These branches
represent the same broad morphology without asserting a universal pathway,
sulfur allotrope or protein coat. Trait identity, hierarchy and mapping status
remain unchanged.

## Primary evidence and scope

[Wang et al. 2022](https://doi.org/10.1128/aem.01941-21) expressed
*Cupriavidus pinatubonensis* JMP134 SQR in *E. coli* MG1655 and compared it with
an empty-vector control. Native *Corynebacterium vitaeruminis* DSM20294 also
formed cytoplasmic sulfur-rich inclusions after sulfide oxidation. Unstained
electron microscopy, elemental mapping, fluorescence accessibility and
chromatographic/mass-spectrometric measurements support the represented S8-rich
inclusions. The native Corynebacterium experiment does not isolate the roles
of its two annotated SQR genes.

Membrane fractions containing SQR produced polysulfidic intermediates and S8.
The graph captures that net chemical model. Derivatization changes which chain
lengths are recovered; the paper's alternative spontaneous chain-extension
sequences are not represented as separately proven reactions. The preparation
is a membrane fraction, not purified SQR. Glutathione changes product timing
and composition, and its chemistry cannot simply be transferred to the
mycothiol-containing native comparator. S8 is a fraction of cellular sulfane
sulfur. Carbon near a globule edge does not identify an Sgp coat, and growth
lag does not establish an isolated benefit or cost of the inclusion.

[Kümpel et al. 2023](https://doi.org/10.3390/microorganisms11071792) studied
*Allochromatium vinosum* Rif50, a DSM180 derivative. Full-length SgpD-mCherry
localized around sulfur deposits and remained associated with isolated globules;
signal-peptide-only mCherry was broadly periplasmic. The gene deletion retained
globule formation and consumption under the tested conditions. The graph
therefore represents a structural association, with no essentiality or
enzymatic claim. Reporter maturation after oxygen exposure does not imply
aerobic globule formation. Predicted coiled coils and AlphaFold models are not
treated as experimental structures. Conflicting sulfide-dose and localization
wording in figure legends is not propagated.

[Rudenko et al. 2024](https://doi.org/10.3390/ijms252010962) characterized
recombinant Beggiatoa PDO and measured native expression during sulfur use.
Its proposed route from stored globules to PDO substrate is not established by
a native deletion/rescue or flux experiment. Oxygen uptake with a GSH/S8
substrate mixture is distinct from direct measurement of native globule
mobilization. Proteomic nondetection does not exclude a competing pathway.
The former edge pointing PDO oxidation at sulfite, its product, has been removed
with the unsupported universal formation linkage. Mobilization remains an
explicit research gap. The starvation medium contains sulfate, nitrate and
trace supplements; it is not described as absolutely sulfur- or carbon-free.

## Identity decisions

GO:0070224 grounds the SQR activity. The protein family uses InterPro:IPR015904,
whose current family identity is also linked in the archived donor entry.
CHEBI:29385 identifies cyclooctasulfur; CHEBI:26833 identifies a sulfur atom.
The inclusion and organism-level trait are separate nodes.

SgpD D3RP35 is an active unreviewed reference for Alvin_2515, taxon 572477,
reference proteome UP000001441, entry 53/sequence 1. The native reference and the
experimental fluorescent construct remain distinct. No exact whole-protein
family identifier was found in the inspected native cross-references; its
reviewed label-only disposition is bounded to those inspected data.

CpSQR Q46V88 is deleted because it is outside a reference proteome. UniSave
entry 123/sequence 1 and UniParc UPI000045FA0F retain Reut_B3588/AAZ62946.1 from
JMP134, taxon 264198, with an exact full-sequence match. Selected
[Xin et al. 2020 identity context](https://doi.org/10.1128/AEM.01835-20) explicitly
identifies AAZ62946.1 as SQR. It is preserved as archive provenance, not an active
protein example. For Beggiatoa, the sequence shared by archived D402 and current
D401 references does not erase the strain distinction. Empty bounded searches
do not establish global absence.

## Acquisition and review limits

The LBNL access workflow, shared literature CLI, CBORG discovery tools and web
search supported source discovery and identity checks. The accompanying manifest
records each validated object's hash and actual library publication status.
Sources include original article HTML, publisher PDF, six original figures,
native/archive database responses and one clearly labeled web extraction of
selected Xin identity context. The Rudenko text layer contains overlapping
manuscript text; rendered pages resolved it. Invalid PMC challenge responses
are excluded. The Prange 2004 primary genetics paper remains abstract-only and
does not support new detailed SgpABC edges. No paid research or author contact
was used.

This is curator self-review, not independent or human approval. All new graph
and protein excerpts are checked against the inspected sources. One unchanged
record-level Greening/Lithgow evidence item lacks a snippet; it is outside the
new mechanism evidence and remains explicitly reported. Source acquisition,
structural checks and this representative graph do not establish corpus-wide
scientific completion.
