# Chemotaxis: connect signaling to behavioral bias

Target: `traitmech:000086`, `data/traits/physiology/chemotaxis.yaml`.
The graph is a representative E. coli attractant mechanism. It distinguishes
native CheY, cellular phosphorylation state, motor switching and behavior.
Definition, mapping status and record-level evidence are preserved. The prior
Falcon report supplied leads; no paid research call was made.

## Coupled phosphorylation and adaptation

[Borkovich et al. 1989](https://doi.org/10.1073/pnas.86.4.1208) reconstitutes
Tar-dependent signaling with CheA, CheW, CheY and CheZ. All five original
page scans, including Methods, Figures 1-4 and Tables 1-2, were inspected.
Tar-containing membranes come from a receptor-deletion KO607 background
overexpressing wild-type, smooth or tumble Tar alleles. The CheA/CheW/Tar
node represents an experimentally coupled assembly; no exact stoichiometry,
complete structural architecture or component accession is asserted for it.
CheY supplies a substrate rather than the kinase. Component omission and
titration support the coupled reaction; ATP and Mg are required.
Aspartate inhibits the wild-type Tar reaction but not the tumble-mutant
reaction. Receptor abundance and membrane amounts differ between preparations.
Glycerol prevents a useful repellent test. CheZ addition reduces the
phosphorylated pool; later decreases in a time course do not alone identify
the dephosphorylation route. The paper explicitly could not demonstrate
receptor-enhanced CheA autophosphorylation in the absence of CheY, so its
coupled measurements are not promoted to that stronger claim.

[Sourjik and Berg 2002](https://doi.org/10.1073/pnas.011589998) measures
CheY-YFP/CheZ-CFP FRET during temporal MeAsp and NiCl2 steps. Relevant Methods,
data analysis, Results, Discussion and Figure 1 were inspected. The RP437/
RP2893-derived backgrounds called wild type carry fluorescent complementation
constructs. Cells are attached to polylysine-coated coverslips; this assay
does not measure spatial navigation. A CheR/CheB double mutant fails to adapt.
The graph represents this functional requirement and recovery of output,
without treating it as direct evidence for each methyl-transfer reaction or
for CheB phosphorylation. FRET is a proxy for phosphorylation-dependent
CheY/CheZ interaction and receptor-complex activity under stated kinetic and
near-steady-state assumptions. It is not absolute phosphorylation occupancy.
Fitted receptor affinities and amplification estimates retain model dependence.

## Motor response and swimming behavior

[Sarkar et al. 2010](https://doi.org/10.1073/pnas.1000935107) tests engineered
FliM-CheY and GST-FliN binding, phosphorylation dependence and full-length
FliM mutant phenotypes. Relevant Results, Methods, strain table and Figure 3
were inspected. RP3098 is used for binding experiments; DFB228 is used for
the motor/motility series. A D57A control and acetyl-phosphate dependence
support phosphorylation-dependent interaction. Full-length FliM E10W cells
swim smoothly and rotate exclusively CCW in the separate tethering assay,
while the tested FliM-CheY binding remains detectable. These observations
support switching competence as a contributor to run-and-tumble dynamics.
They do not establish exact rotor conformational trajectories, atomic
contacts or a simultaneous measurement of every motor and a free trajectory.
Soft-agar spreading is kept distinct from the reported liquid behavior.

[Berg and Brown 1972](https://doi.org/10.1038/239500a0) directly tracks AW405
and mutant E. coli K-12 cells. All five scanned publication pages (500-504),
including the complete relevant article, were visually inspected. The final
page also begins an unrelated article; that content is not used. At 32 C in
the stated low-density, viscous tracking medium, capillary-generated
serine/aspartate gradients prolong up-gradient runs relative to concentration
controls. Down-gradient runs remain near control in the tested regime.
Serine has a separate concentration-dependent effect; the aspartate control
contains attractant. Table 1 and Figures 1-4 characterize baseline run and
reorientation behavior; Tables 2-3 and Figure 6 support directional run bias.
The observed turns do not establish steering toward the gradient. Concentrations
are reconstructed from diffusion, and proposed drift rates depend on an assumed
angular run-length relation that the authors could not determine accurately.
Those estimates are not represented as directly measured population drift.
The pre-molecular mechanism discussion is not used to establish CheA/CheY
biochemistry. The K-12 canonical example now cites this explicit behavioral
and lineage anchor.

The graph combines distinct experiments and strains. An experienced increase
in attractant requires the appropriate movement direction; a spatial gradient
alone does not imply that temporal sign. A motor response or gene complement
alone does not establish navigation. Alternative microbial taxis systems,
phosphatases and adaptation routes remain outside this representative graph.

## Grounding and sequence identity

Live InterPro originals were inspected for the six former protein-family
assignments. IPR000673 and IPR000780 are domain entries, so they cannot identify
whole CheB/CheR proteins or the aggregate adaptation node. IPR004090,
IPR039315 and IPR051315 are component families, not identifiers for the complete
Tar-CheW-CheA assembly. The IPR051315 description is flagged machine-generated
and unchecked; it is not primary evidence. CheZ retains its verified family
IPR007439. Aggregate and CheY nodes retain reviewed label-only scope rather
than substituting partial domains or cellular compartments.

Native CheY P0AE67 is reviewed K-12 taxon 83333, proteome UP000000625,
entry version 162 and sequence version 2 in the acquired UniProt response.
It is not an engineered FliM-CheY, D57A or fluorescent construct, and is not
asserted to be the exact allele of every derivative used in the source papers.
The earlier metadata refresh is preserved; the new evidence clarifies scope.

## Provenance and validation

Shared-catalog lookup and literature get preceded fallback acquisition.
Valency, CBORG Tavily and web search established source identity and located
primary material. The legal-access ladder did not retrieve the tracking paper;
an old lab PDF route and FAU link failed. A public scholarly PDF copy was then
located through a microscopy blog link, downloaded, identified and inspected.
The blog and broken URLs are discovery provenance, not biological evidence.
The PMC Borkovich landing page contains abstract and scan links, so its stored
representation is correctly classified as abstract. A PDF-download challenge
was preserved as HTML and not solved; the openly linked page scans supplied
the full text. No author request was sent.

All selected originals are registered through the literature CLI. The manifest
records their individual rights, hashes and actual publication receipts;
pending Drive publication is not described as shared. Original payloads stay
private. OCR and HTML-derived text are reading aids; five short Borkovich
excerpts were checked visually against the page scans. Context7 supplied
Tesseract/MuPDF documentation, not biological evidence.

The private mutator defaults to dry run and uses the guarded writer and a
curation event on explicit application. Fifteen graph/protein excerpts were
verified. Isolated schema, graph structure, predicate domains and protein/taxon
coverage pass. An initial overly broad snippet assertion failed on the unchanged
record-level review citation DOI:10.1038/nrmicro2505. Its exact baseline finding
and unchanged evidence bytes were verified; no new graph/protein snippet
finding remains. The existing record-level citation limitation is retained,
not silently closed. Maintained regeneration and full QC are captured in the
final structured review after application. Raw experimental datasets were not
reanalyzed, and curator self-review is not independent or human sign-off.
