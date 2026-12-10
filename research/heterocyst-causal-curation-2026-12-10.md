# HetR, synthetic PatS peptides and heterocyst development

This curation assesses the causal graph of `traitmech:000073`, the heterocyst
morphology trait. It replaces the broad microoxia sketch with a representative
PCC 7120 mechanism supported by direct binding experiments and genetic
differentiation assays. The graph identifier is retained for stable anchors.
Its seven nodes and eight edges do not claim to describe all heterocyst
maturation, oxygen protection or nitrogen fixation.

The definition, hierarchy, canonical example and record-level evidence remain
unchanged. The legacy Herrero evidence still has a visible missing-snippet
warning; this graph-focused review does not certify those unchanged fields.

## Experimental support and boundaries

[Hu et al. 2015](https://doi.org/10.1038/srep16470) resolve a PCC 7120
HetR–DNA complex and an isolated hood domain bound to synthetic PatS6
(ERGSGR). DNA-sequence variants and peptide-sensitivity mutants provide
functional checks alongside the structures. The graph separates HetR,
DNA-binding activity, peptide-binding activity and the chemical ligand.
PatS6 recognition inhibits the tested DNA-binding activity. Full-length
protein and isolated hood differ substantially in affinity; the latter is
not a full-length ternary protein–DNA–peptide complex. Simulation and
fluorescence experiments motivate a possible allosteric mechanism but do
not establish the exact trajectory in cells.

[Huang et al. 2004](https://doi.org/10.1073/pnas.0400429101) supply a separate
synthetic PatS5 (RGSGR) perturbation: added peptide suppresses the observed
heterocyst phenotype and inhibits a purified-protein DNA shift. The
amino-acid-mixture control retains binding. The graph does not transfer
the PatS5 culture dose to PatS6 or identify either reagent as the mature
physiological signal. Their processing, abundance and movement in a filament
require distinct evidence.

[Orozco et al. 2006](https://doi.org/10.1128/JB.188.5.1808-1816.2006) compare
clean deletions and genetic combinations. The hetR-null strain lacks
heterocysts, including backgrounds that otherwise over-differentiate.
This supports a causal contribution of HetR to differentiation without
proving a direct contact with every downstream factor. PatS loss and
conditional HetN depletion have different temporal effects; they cannot
be collapsed into an identical molecular mechanism. Some coexpression and
double-mutant observations are reported without displayed data.

[Risser and Callahan 2007](https://doi.org/10.1128/JB.01241-06) provide a
critical contradiction check. Clean chromosomal C48A and S152A replacements
retain differentiation; C48A also retains DNA binding under their assay
conditions. This challenges earlier essential-disulfide and protease-site
interpretations. Other alleles affect binding, turnover or both, so the
graph does not assert that one uniquely isolated DNA-binding defect explains
every developmental phenotype. Genetic contribution and direct molecular
activities are represented separately.

[Kim et al. 2011](https://doi.org/10.1073/pnas.1106840108) provide comparative
structural context. The crystallized protein is from Fischerella MV11,
although it complements an Anabaena mutant. Its cysteine geometry is
incompatible with the proposed interchain disulfide in that conformation.
The DNA/peptide docking and proposed recruitment of transcription partners
are models, not observed complexes. The graph's protein reference remains
the PCC 7120 entry.

## Identity and representation

The native [P27709 record](https://rest.uniprot.org/uniprotkb/P27709.json)
was inspected on 2026-12-10: reviewed entry 122, sequence version 3,
taxon 103690, proteome UP000002483, 299 residues, `hetR`/`alr2339`.
It links the Hu primary citation to PDB 4YRV and 4YNL. This identifies
a reference sequence, not independent sequencing of the assayed stocks.
The source organism, E. coli expression hosts, full-length tagged construct
and isolated hood construct remain distinct. The original genome-sequencing
citation is not used as the sole protein mechanism evidence.

[InterPro IPR005319](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005319/)
is a family, unlike the separate HetR domains or homologous superfamily.
Its description still repeats disputed early protease/disulfide claims;
family identity does not transfer those claims into the graph. Native
QuickGO definitions and active status were checked for heterocyst
development (GO:0043158), DNA binding (GO:0003677) and peptide binding
(GO:0042277). Protein binding (GO:0005515) was inspected as a broader
comparison and was not selected for the hexapeptide-binding activity.

The process-to-trait edge interprets the observed differentiated morphology.
It does not measure oxygen concentration, envelope permeability or
nitrogenase flux. The two synthetic-chemical inhibitory edges use
`biolink:affects`, with their inhibitory direction explicit in the label
and description. The PatS6 binding-to-DNA-binding relation connects two
activities and uses the process regulation predicate.

## Inspection and provenance

All five primary papers' main text, available main tables and figure
captions were read. Seven original figure images were inspected:
Hu Figures 2/3, Huang Figures 3/8, Orozco Figure 1, and Risser Figures 1/5.
No raw-data reanalysis or supplementary-file review is claimed; Kim's
detailed supplementary methods were not inspected.

The existing provider research report supplied leads only. Valency and
web search supplied discovery; attempted Tavily PubMed extraction failed.
The shared library was checked before acquisition. The pinned library
diagnostic reported an active Drive transfer lock. Failed and timed-out
retrieval attempts were preserved, and public originals were identity
checked before registration. No lock, credential or deployment pin was
changed. The initial invalid HetR `get --kind source` invocation is retained
separately from the corrected artifact retrieval attempt.

The [source manifest](heterocyst-causal-sources-2026-12-10.json) records
original hashes, actual acquisition timestamps and literal publication
receipts for 18 selected originals. Pending publication denotes a durable
local import, not a verified shared copy. Original source files and private
receipts remain in durable staging; licensed or raw source content is not
included in this public note. No paid research or author contact was used.

The open record discussion retains upstream nitrogen sensing, natural
PatS/HetN signals, transcriptional separation of function, envelope assembly,
respiration, photosystem changes, metabolite exchange and nitrogen-fixation
branches for separate primary-source curation. This bounded representative
mechanism is not a claim of full pathway or whole-corpus completion.
