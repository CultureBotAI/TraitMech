# Phototaxis causal-graph curation — 2026-12-10

The proposed graph covers a representative Synechocystis PCC-M Tax1 branch.
It separates reconstituted phosphotransfer, cellular genetic requirements and
dosage-dependent changes in movement direction. It does not supply an invented
continuous light-receptor-to-motor pathway. The existing definition, mapping
status, canonical exemplar, citations and optical-parameter discrepancies stay
unchanged.

## Primary experiments

[Han et al. 2024](https://doi.org/10.1093/femsml/uqae012) was read in original
Europe PMC XML, with original Figures 1–5 and supplement pages 3–11 visually
inspected. The original publication PDF and supplement were recovered from the
documented PMC Cloud Service and checked against its advertised object digests.
The native experimental background is motile PCC-M. Agar colony assays,
single-cell tracking on agarose, purified-protein assays, yeast two-hybrid
experiments and fluorescence localization are distinct measurements.

The positive biochemical experiments use N-terminal His-PixLDeltaREC residues
1–1253, not the native full-length kinase. Purified full-length PixL shows no
stable autophosphorylation or substantial transfer under the tested conditions
(supplement S3). The isolated receiver segment is transiently phosphorylated
(S4). Wild-type PixG and PixH accept label in the truncated-kinase assay, while
D326A and D52A substitutions do not. Coomassie controls confirm protein presence;
they do not prove identical folding. The graph's two phosphorylation-state
nodes name these biochemical outputs, not simultaneously measured native
cellular intermediates.

PixH labeling decays faster than PixG in the replicate time courses. ATP-chase
and tripartite assays support reduced labeled PixG output in the presence of
phosphorylation-competent PixH. They do not uniquely establish a native phosphate
sink or exclude altered kinase turnover and regulator-to-regulator transfer.
The graph uses a bounded modulation edge and leaves this exact route unresolved.

Full-length FLAG-PixL complements the deletion in cells; REC deletion and D1326A
do not. Native-locus wild-type PixG/PixH complementation restores positive
orientation, whereas either regulator's phosphoacceptor substitution produces
negative migration. These are changes of direction, not universal losses of
motility or of phototaxis. Induced phosphorylation-competent PixH-eYFP can also
reverse movement. The graph therefore separates native-locus contribution from
the elevated-abundance state rather than assigning a universal inhibitory sign
to PixH.

Directional migration is supported by single-cell trajectories relative to the
light source, with dark-versus-lateral-red-light context in the fluorescence
experiment. Cells came from moving colony fronts; track-duration, displacement
and speed thresholds exclude some cells. Track counts are not treated as
independent biological replicates. Colony spread and speed alone do not serve
as the trait anchor. Main-text versus supplement numbering and the discrepant
DeltaPixD+PixG directional statistic are retained in the private inspection
notes; no disputed numeric result is copied into the graph.

## Motor handoff and identity limits

[Han et al. 2022](https://doi.org/10.1111/mmi.14872) was retrieved through the
configured Wiley TDM adapter after public routes failed. Original pages 1–10,
including relevant Methods, Results, Discussion and Figures 1–4, were visually
inspected. This study maps PixG/PixH to sll0038/sll0039 and tests interactions
with motor components and isolated domains. PATAN-only PixE can change
macroscopic orientation, but it is a different regulator and not evidence that
an isolated PixG PATAN domain suffices. Membrane localization persists without
PilB1 or PilC; those components are not established as sole membrane anchors.

The 2024 yeast two-hybrid result is not a direct comparison of purified
phosphorylated versus unphosphorylated PixG: the authors consider PixG unlikely
to be phosphorylated in yeast. D326A can alter basal affinity or conformation.
Tagged PixG localization correlates with movement, but both wild-type-background
tagged strains retain positive phototaxis because their native components
remain. Direct recruitment versus binding to already-polarized PilB1 and ATPase
activation remain unresolved. These interactions and localization results are
context, not fabricated causal motor-activation edges. Figure 6 is a model and
does not directly establish PixJ activation of PixL, Tax3 sensing chemistry or
the initial polarity mechanism.

The three native UniProt examples are unreviewed Kazusa references:
Q55443/sll0043/PixL, Q55448/sll0038/PixG and Q55447/sll0039/PixH, all taxon
1111708/proteome UP000001425. Individual live entry responses verify lengths
1402/402/119, entry versions 171/139/139 and sequence version 1. The primary
gene/locus mapping is checked against Figure 1A and the earlier paper's Methods.
Exact allele equality to PCC-M has not been established. Their roles explicitly
identify reference homologs; they are not engineered constructs, and no Kazusa
phototaxis exemplar is added. Broad kinase, receiver and PATAN domains are not
used as exact whole-protein groundings. Three nodes remain reviewed label-only.

## Acquisition and validation

Shared-catalog lookup and literature get preceded fallback acquisition.
Valency, CBORG Tavily and web search supplied identity and access leads. The
original PMC challenge was preserved without bypassing it. Official PMC cloud
documentation supplied an independent public distribution route after Context7
returned no matching PMC-specific documentation. Publisher and PMC licenses
are preserved. No paid call or author request was made.

Selected source copies are registered through the literature CLI; actual
publication receipts, object hashes and representations belong in the final
manifest. The first two artifact registration attempts failed with a generic refusal.
An unknown dataset version was corrected from null to the documented empty
string, and that provenance passed the installed read-only validator. A retry
uses the filesystem access required for the configured external library; failed
receipts are retained without claiming a verified import. Pending publication
must not be called shared. Raw experimental data were not independently
reanalyzed, and derived PDF text is only a reading aid.

The private writer defaults to preview and uses the guarded writer and a
curation event on application. The ten-node, twelve-edge draft has fifteen
exact graph/protein excerpts. Isolated schema, graph, predicate, snippet and
protein/taxon checks pass. Maintained regeneration, full QC and a final native
review must follow application. Curator self-review is neither independent
review nor human sign-off.

The first repository-history scaffold retained its default actor name despite
recording the Codex agent tool. An append-only correction identifies Codex as
the actual curator and preserves the original history. Scientific content and
the trait-level curation event are unchanged by this provenance correction.
