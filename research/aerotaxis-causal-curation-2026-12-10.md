# Aerotaxis causal-graph curation — 2026-12-10

The proposed representative E. coli graph connects Aer-bound FAD state to
CheA/CheY phosphotransfer, motor switching and oxygen-dependent behavior. Tsr
contributes a parallel genetically supported response. The existing definition,
mapping status, record-level evidence and qualified Burkholderia example remain
unchanged. A temporal motor response alone is not directional migration.

## Primary behavioral and biochemical evidence

[Rebbapragada et al. 1997](https://doi.org/10.1073/pnas.94.20.10541) tests
RP437/MM335-derived Aer and Tsr single mutants, a double mutant and plasmid
complementation. Relevant Methods, Results, Tables 1–2, Discussion and original
Figure 2 were inspected. Single mutants retain distinct oxygen responses;
the double mutant lacks the tested oxygen responses while retaining other
chemotaxis responses reported without displayed data. Capillary gradients
depend on cellular respiration; temporal oxygen steps do not. The motion
analysis and band assays are separate, not simultaneous measurements of a
single-cell oxygen trajectory. Overexpression prolongs responses and is not
normal receptor stoichiometry. The tabulated residual quinone response bounds
the paper's broader energy-taxis wording; this graph focuses on oxygen.

[Bibikov et al. 1997](https://doi.org/10.1128/jb.179.12.4075-4079.1997) was read
in the original author-hosted five-page publication PDF, including all figures.
RP437-derived UU1117 carries an in-frame Aer deletion; plasmid rescue restores
the tested behavior. Bubble and soft-agar phenotypes do not establish universal
Aer necessity against the residual Tsr responses in the companion study.
Membrane overexpression, extraction and spectroscopy support FAD association;
this does not independently establish purified binding stoichiometry, the
physiological electron partner or the proposed signaling architecture.

[Samanta et al. 2016](https://doi.org/10.1074/jbc.C116.757492) supplies direct
biochemical evidence. Relevant Methods, Results, Discussion and original
Figure 3 were inspected. N-terminal His-tagged Aer expressed in BL21(DE3) is
purified in DDM and reconstituted into E. coli polar-lipid/MSP1E3D1 nanodiscs.
The phosphotransfer mixture contains CheA, CheW, Aer, CheY, ATP and Mg. Oxidized
Aer supports radiolabeled CheY production; dithionite-generated anionic
semiquinone reduces output. Aerobic reoxidation recovers a majority, not all,
of activity; dithionite alone has little effect on CheA. The graph represents
coupled phosphotransfer rather than a separately resolved autophosphorylation
cycle. Hydroquinone was not obtained under the reported reducing conditions.
Loading-dependent activity suggests higher-order organization but does not
prove every native complex has a specified trimer architecture. This experiment
does not establish the sign of an in vivo oxygen-to-Aer redox response.

[Sarkar et al. 2010](https://doi.org/10.1073/pnas.1000935107) provides the
motor branch, reusing the preserved source bundle from the chemotaxis curation.
Relevant binding, mutant, liquid-swimming and tethered-motor Results and Methods
were checked again. Phosphorylation-dependent FliM-CheY/GST-FliN binding and a
D57A control distinguish signaling from total protein abundance. Full-length
FliM mutations impair switching while the tested CheY-FliM binding can remain.
Binding strains, motor strains, engineered fusions, soft-agar assays and liquid
behavior are kept distinct. The graph does not claim exact atomic movements
or simultaneous measurement of all motors and cell trajectories.

## Mechanistic boundaries

[Edwards et al. 2006](https://doi.org/10.1111/j.1365-2958.2006.05411.x) compares
respiratory mutants and separate Aer/Tsr routes. Relevant Methods, Results,
Discussion, tables and original Figures 3 and 5 were inspected. Bioenergetic
measurements use glycerol minimal medium while behavioral measurements use
LB-grown cells. The TPP measurement at pH 7.6 treats delta-pH as negligible;
the proton-extrusion assay uses different conditions. Tsr response duration
tracks the PMF jump across the tested genotypes, but this is not direct proton
binding or simultaneous PMF/trajectory measurement. The tsr-7021 allele also
deletes flanking sequence; an in-frame control distinguishes its growth effect.
NDH1 enhances Aer responses without being absolutely required for all band
formation; cytochrome-dependent Tsr band differences do not abolish every
temporal response. No universal respiratory-complex requirement is encoded.

[Maschmann et al. 2022](https://doi.org/10.1016/j.jbc.2022.102598) was first read through
CBORG Tavily after direct HTML/PDF and licensed-adapter attempts failed. The
original publication was subsequently recovered from the documented PMC Cloud
Service, with its advertised object digest verified. Key redox Results, Table 2,
Methods and original Figure 5 were checked against the PDF and figure. The
experiments distinguish
full-length WT nanodiscs, BL21/DE3 overexpression ENDOR and a truncated PAS
S28G/A65V/A99V mutant. The crystal structure is experimentally determined with
an AlphaFold-derived molecular-replacement probe, not a native full-length
structure.
The approximately -290 mV bound-FAD couple constrains proposed electron
partners; a physiological donor and third signaling state remain unassigned
in this graph. A Y111C numerical disagreement between prose and table is not
propagated. The newer structural preprint surfaced by Valency is not used to
assert detailed domain movements or a general absence of later structures.

## Identity and provenance

Native Aer P50466 and Tsr P02942 are reviewed K12 taxon 83333/proteome
UP000000625 references, with entry versions 186/210 and sequence versions 1/2.
Rebbapragada explicitly identifies P50466. These references do not identify
every experimental derivative allele, deletion, tagged protein or PAS mutant.
IPR004090 is a broad receptor family and does not identify Aer or Tsr
specifically. The five protein/assembly nodes retain reviewed label-only scope.
The added K12 canonical anchor is qualified accordingly; the existing unnamed
Burkholderia isolate remains unresolved at species level.

Shared-catalog lookups and literature get preceded public fallback acquisition.
Valency, CBORG Tavily and web search established identities and source routes.
Original challenge pages and failed retrieval receipts are preserved privately;
no challenge was bypassed, author contacted or paid call made. The manifest
contains only verified payload hashes and actual library receipts. Pending
Drive publication is not described as shared. The Maschmann MCP response is
truthfully labeled as extracted text alongside the subsequently recovered original
publication and figure. CC-BY-4.0 rights and official cloud metadata are retained.
Context7 had no matching PMC-cloud documentation; the official PMC documentation
and bucket README supplied the current public access route. Derived text/OCR is a reading aid.

The private writer defaults to preview and uses guarded validation and a
curation event on application. Fifteen graph/protein excerpts match the sources.
An initially uninformative Tsr excerpt failed the snippet audit and was replaced
with the source's explicit transducer statement; the failed receipt is retained.
Isolated schema, graph, predicate, snippet and protein/taxon checks then passed.
Maintained regeneration, full QC and the final native review must follow
application. Curator self-review is neither independent review nor human sign-off.

The first corpus graph audit caught a node-ID type collision: chey_p denotes
a protein occurrence elsewhere, while this graph represents a phosphorylation
pool state. The new node now uses the existing curated chemotaxis identifier
chey_phosphorylation_state. A guarded curation event records the alignment;
no other record was retyped. The failed preparation receipt is retained.
