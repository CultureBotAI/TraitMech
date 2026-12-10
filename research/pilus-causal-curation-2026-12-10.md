# Type IV pilus: a PAO1 extension–retraction mechanism

Target: `traitmech:000175`, `data/traits/morphology/type_iv_pilus.yaml`.
This curation replaces the graph and its canonical strain anchor, adds native
protein examples and records remaining mechanism scope. The record definition,
parent, synonyms, record-level evidence and PROPOSED mapping status are preserved.
No paid provider call was made.

## Supported mechanism and corrections

The initial graph was a morphology sketch with no molecular nodes. Its dynamics
node used GO:0071972, which live QuickGO identifies as peptidoglycan
L,D-transpeptidase activity. That identifier is removed. Neither pilus assembly
(GO:0009297) nor pilus-dependent motility (GO:0043107) is substituted as an exact
identity for extension–retraction dynamics. The latter processes remain explicitly
named, without an asserted ontology match.

The revised graph supports a representative type IV-A system in Pseudomonas
aeruginosa PAO1 and its derivatives. PilA supplies the pilin-dependent filament
production branch, PilB supports extension, and PilT supports retraction.
Extension and retraction are components of the observed dynamic filament
phenotype. These edges do not imply that an extended filament automatically
retracts, that a dynamic pilus necessarily produces cell displacement, or that
these three proteins constitute the complete machine.

[Bertrand et al. 2010](https://doi.org/10.1128/JB.01390-09) identifies PAO1 ATCC
15692 in Methods and tests in-frame deletion and endogenous-locus complementation.
The Results, relevant Methods, Table 3 and Figure 2 were inspected. Figure 2
separates whole-cell PilA from sheared surface-associated material, with flagellin
controls. PilB deletion removes surface pili despite retention of intracellular
pilin, and complementation restores surface presentation and associated
phenotypes. Colony-zone measurements in defective strains include growth and
must not be treated as residual twitching. The PilB edge is supported by genetic
and assembly assays, not by a direct ATP-turnover measurement.

[Talà et al. 2019](https://doi.org/10.1038/s41564-019-0378-9) uses label-free
interferometric scattering microscopy to distinguish extracellular pili from
flagella and follow filament dynamics. Results, Methods, Figures 1 and 3 and the
relevant figure captions were inspected. PilA deletion eliminates the slender
filaments, while complementation restores them. Flagellin deletion distinguishes
helical flagella from pili. Most dynamics use fliC-deficient cells, with wild-type
comparisons; the authors discuss a loading-related selection effect when
interpreting apparent hyperpiliation. The PilA experiment supports filament
production, without resolving the kinetics of individual subunit insertion.
PilT-deficient cells lack detectable retraction during the observed timescale.
PilU-deficient cells retain retraction on glass in liquid, while higher-friction
conditions impose different requirements. No universal PilU dispensability,
contact-sensor identity, or atomic motor-coupling model is inferred.

Methods in Talà refer to Bertrand's strain series. The three native protein
examples are matched to PAO1 taxon NCBITaxon:208964 and proteome UP000002438:
P04739 PilA (entry 160, sequence 1), P22608 PilB (entry 152, sequence 2), and
P24559 PilT (entry 149, sequence 1). Live UniProt responses verify these identities;
the accessions are examples, not taxon-agnostic node groundings or deleted alleles.
Live InterPro verifies the pilin family IPR001082 and type IV-A PilB family
IPR013374. No universal helical stoichiometry is imported from the pilin database
summary. PilT remains reviewed label-only because its available broader family
cross-references do not provide an exact identity for the represented PilT scope.

## Unresolved scope and acquisition limits

The existing Roberge and Burrows 2024 review was inspected for introductory
architecture and source triage; it is context rather than replacement for the
selected primary experiments. The full PilMNOP/PilQ/PilC platform, regulatory
cofactors and mechanisms in other bacterial or archaeal systems remain separate
curation work. This is a representative supported graph, not an exhaustive
claim that every lineage uses the same machinery.

Valency and web search located the primary Chiang et al. 2008 ATPase paper
(DOI:10.1099/mic.0.2007/011320-0). Its abstract was accessible, but the selected
shared-library lookup/get, local full-text access ladder, publisher extraction
and publisher full-text endpoint did not yield verified Methods/full text.
The ladder's generic paywall classification does not establish that the paper
is paywalled: the publisher landing page marks it free, while the attempted
full-text endpoint returned HTTP 403. No author message was sent. The paper is
not used to assert strain-specific biochemical conditions or new graph edges.

Original PMC HTML, original API JSON and inspected figure JPEGs are retained in
private staging and registered through the literature CLI. The first UniProt
search artifact registration rejected a source URL containing a query; the
public query is retained in permitted provenance fields, with a query-free
source URL. The failed receipt is preserved. The source manifest records each
selected source hash and actual library publication receipt; pending items
must not be reported as shared. Derived text files are reading aids, not
misrepresented as original publisher files.

## Verification

The guarded writer produces a dry-run preview before mutation. All nine new
graph/protein quotations match acquired source text after whitespace and markup
normalization. The isolated schema, graph, predicate-domain, snippet and
protein-coverage checks pass for the preview. A first canary flagged three
reused excerpts; evidence was made traceable to the distinct relevant filament,
cycle and retraction observations. Raw movies and measurements were not
independently reanalyzed. Final native product checks and full repository QC
are recorded in the structured review when completed. Agent curation does not
confer human sign-off or close prior corpus-wide findings.
