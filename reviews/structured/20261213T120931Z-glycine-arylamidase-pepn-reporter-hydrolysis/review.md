# Glycine arylamidase: representative PepN reporter hydrolysis

- Review: 20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T11:43:52Z
- Finished UTC: 2026-12-13T12:09:31Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the new seven-node bacterial PepN glycyl-reporter graph, measured aromatic-reporter release, inferred water/free-glycine balance and separate diagnostic-isolate phenotypes. Preserve current-reference, historical-construct and source-representation limits.

## Scope And Provenance

Complete maintained record, all seven nodes and six edges, source evidence, versioned protein example, canonical examples, discussions, history and affected products.

Selection: One microbial arylamidase record. Shared PepN evidence does not merge glycine with other substrate-specific cellular traits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 717e613b3194147378798eca036693a9d03a283f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000170 | data/traits/physiology/glycine_arylamidase_activity.yaml | maintained | glycine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000170 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000170 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000170 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000170 | Rendered scientific fields agree; clarified definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000170 | Eleven source objects, including one derived primary-text representation, and eleven exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000170 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000170 | Current P04825 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular glycyl-reporter capacity and broad enzyme function

identity: supported. Targets: traitmech:000170.

The definition preserves organism-level enzyme-production capacity and identifies a directly assayed glycyl arylamide example. GO:0004177 denotes broad aminopeptidase function, not an exact cellular phenotype; IPR012779 denotes the taxon-agnostic PepN family. The external-xref gap remains open and PROPOSED disposition is retained.

### Versioned PepN reference and experimental preparation

graph: supported. Targets: traitmech:000170.

Edge 0 is supported by purified E. coli PepN activity. P04825 entry 218/sequence 2 is a reviewed 870-residue K-12 reference, taxon 83333, UP000000625, with native GO evidence citing PMID14663077. The paper purified DH5alpha/pBM15 PepN and separately compared K-12 RV/9218 and DH5alpha/delta-pepN. The complete historical allele is not authenticated, and family membership is not universal reporter specificity.

### Direct qualitative glycyl reporter turnover

evidence: supported. Targets: traitmech:000170.

Readable primary Methods name L-Gly-pNA and describe 20 mM phosphate pH 8.0, 37 C, 1 mM aminopeptidase substrate, 7.5 ng enzyme and one hour. Results and Table 1 directly support glycine-reporter cleavage. Free aromatic reporter is measured at 410 nm against standards with control subtraction. Corrupted kinetic numerics and unseen individual substrate bars are excluded; the broad knockout/complementation result is not an individual glycyl fold change.

### Exact covalent reporter and net hydrolysis products

graph: supported. Targets: traitmech:000170.

Edges 1–4 specify neutral PubChem:3738367 and water as inputs, free glycine CHEBI:15428 and 4-nitroaniline CHEBI:17064 as outputs. Native structures balance C8H11N3O4 and zero formal charge. The achiral glycyl reporter is distinct from a salt, leucylglycyl substrate or ester. Optical reporter release is measured; free glycine and net water are inferred. Dominant assay-pH protonation, exact reagent lot and kit equivalence are not asserted.

### Representative production capacity without native-growth inference

graph: supported. Targets: traitmech:000170.

Edge 5 uses a protein produced in bacterial cells and assayed after purification to explain the cellular capacity. It does not claim native diagnostic positivity in every K-12 strain, universal gene necessity, a causal PepN allele in Amygdalobacter or A. cardiffensis, native peptide nutrition or growth benefit. Metal requirement, atomic catalytic sequence, membrane orientation and secretion are outside the graph.

### Distinct commercial panels and isolate observations

evidence: supported. Targets: traitmech:000170.

Native Amygdalobacter Table 3 puts glycine positivity under API Rapid 32A, with both A. indicium isolates positive and duplicate biochemical testing. Hall original page 3428 confirms all eight historical A. cardiffensis isolates positive in API rapid ID32A. Its separate rapid 32S combined arylamidase result is not this row. Preculture and unrelated-test conditions are not assigned to kit reactions; exact reporter, threshold and causal enzyme remain unidentified.

### Supported representation with explicit uninspected material

completeness: supported. Targets: traitmech:000170.

Chandu is a preserved primary author-text extraction, not a native PDF. Readable exact substrate names, qualitative results and optical Methods support the bounded reaction; corrupted table numerics and figure bars do not. The native abstract independently verifies identity and broad Arg/Ala/Lys/Gly activity. All five Hall pages were read as extracted text and the key diagnostic page was viewed. Amygdalobacter native full text and the selected table were rechecked.

### Verified source objects and exact-commit validation

provenance: supported. Targets: traitmech:000170.

Eleven objects comprise ten native originals and one derived primary-text representation, plus a linked local Hall PDF text extraction. Eleven exact short evidence occurrences verify locally. Five new registrations and six reuses remain pending Drive publication; failed retrievals do not establish remote absence. Guarded writer/history, maintained regeneration, focused live P04825 audit and exact-source full QC passed. The retained cohort Tavily/Valency probes failed; the glycine workflow uses the historical Context7 result for unchanged APIs. No paid call or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:web:chandu2003-pepn-author-fulltext; https://www.researchgate.net/publication/8970155_PepN_is_the_major_aminopeptidase_in_Escherichia_coli_insights_on_substrate_specificity_and_role_during_sodium-salicylate-induced_stress | supports | Read the author-uploaded primary article as web-tool text windows: identity and abstract, Methods, reporter Results and Table 1, relevant Discussion and figure captions. Encoding artifacts affect units, decimals, Greek letters and table columns. Native PDF, figure pixels, raw data and historical full construct sequence remain uninspected. No quantitative table transcription or substrate-specific bar height is accepted from this representation. |
| source-2 | doi:10.1099/mic.0.26518-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14663077&amp;retmode=xml | supports | Complete native PubMed XML title, abstract, authors, journal, identifiers, publication types, indexing and history inspected. Original methods, figures, substrate identities and tables remain uninspected. |
| source-3 | source:pubchem:CID3738367-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/3738367/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native CID, IUPAC name, molecular formula, formal charge, InChI and InChIKey inspected. |
| source-4 | source:ols:CHEBI:15428-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15428 | context_only | Native active identity, label, definition, synonyms, formula, formal charge and complete InChI/structure annotations inspected. Listed publications were not independently assessed. |
| source-5 | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf | supports | Read all five pages of local Poppler text and visually inspected original page2 containing the diagnostic result. Figure pixels on pages3/4 and table pixels on page5 were not inspected or used as graph evidence. |
| source-6 | source:uniprot:P04825-json; https://rest.uniprot.org/uniprotkb/P04825.json | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-7 | source:interpro:IPR012779-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/ | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-8 | source:ols:GO:0004177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177 | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-9 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-10 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-11 | source:ols:CHEBI:17064-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064 | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, status promotion, PR, merge or outbound message.
- Chandu and Nandi 2003 was read as captured primary author-text windows through the web tool, supported by native PubMed identity and abstract metadata. Native publisher and author PDFs were unavailable after bounded attempts. Original figure pixels, raw data and the complete historical construct were not inspected. Readable Methods, qualitative Results and Table 1 support glycyl reporter turnover; corrupted kinetic numerics and individual mutant bar heights are excluded.
- The selected purified enzyme came from E. coli DH5alpha/pBM15. Assays used 20 mM phosphate pH 8.0, 37 C, 1 mM aminopeptidase substrate, 7.5 ng enzyme and one hour. Reporter release was monitored at 410 nm with free-product standards and control subtraction. Separate K-12 RV/9218 and DH5alpha/delta-pepN comparisons, and broad complementation, do not establish an individual glycyl mutant fold change without the original figure bars.
- Reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 reference, taxon 83333, proteome UP000000625; its native GO evidence cites PMID14663077. It does not independently authenticate the entire historical DH5alpha construct. Protein-level and genome reference metadata are separate from each experimental preparation.
- IPR012779 is a taxon-agnostic PepN family and GO:0004177 is a broad aminopeptidase function. Neither defines an exact cellular glycine phenotype or universal substrate specificity. No atomic catalytic cycle, metal requirement, obligatory localization, secretion, native peptide nutrition or growth benefit is inferred.
- Neutral PubChem:3738367 plus water balances to free glycine CHEBI:15428 and 4-nitroaniline CHEBI:17064. The achiral covalent reporter is distinct from a salt formulation, leucylglycyl substrate or nitrophenyl ester. Water consumption and free glycine are chemical interpretations; the selected assay measures aromatic reporter release. Dominant assay-pH protonation, exact reagent lot and diagnostic-kit substrate equivalence remain unverified.
- Native Amygdalobacter Table 3 places glycine positivity under API Rapid 32A. Both A. indicium isolates are positive; the biochemical tests were duplicated. Exact panel incubation, threshold, reporter chemistry and causal gene are not specified. Incubation conditions for separate tests are not transferred.
- The original Hall 2002 PDF was acquired from an observed public Researcher.life copy. All five pages of extracted text were read; original page 2 containing the API rapid ID32A result was visually checked. All eight historical A. cardiffensis isolates were glycine-positive. Anaerobic 37 C preculture on Columbia agar with horse blood is distinct from unspecified kit-reaction conditions. The separate rapid 32S combined arylamidase test is not this substrate row. Other figure and table pixels were not used.
- Eleven distinct source objects comprise ten native originals and one tool-derived primary-text extraction. The local Hall PDF text extraction retains its parent hash and is not counted as another original. Five new registrations and six reuses verify locally; all remain pending Drive publication, not shared. List-zero/get-one is not proof of remote absence; original water retrieval time remains unknown.
- The actual cohort Valency and Tavily probes returned budget errors. Context7 was not retried for unchanged APIs; its retained failed probe is historical. Web search, primary public sources, the LBNL legal-access ladder and the configured literature CLI supplied the evidence. No library pin, timeout, allowlist or credential was changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T120931Z-glycine-arylamidase-pepn-reporter-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Glycine arylamidase: representative PepN reporter hydrolysis'
started_at: '2026-12-13T11:43:52Z'
finished_at: '2026-12-13T12:09:31Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess the new seven-node bacterial PepN glycyl-reporter graph, measured
  aromatic-reporter release, inferred water/free-glycine balance and separate diagnostic-isolate
  phenotypes. Preserve current-reference, historical-construct and source-representation
  limits.
source:
  git_revision: 717e613b3194147378798eca036693a9d03a283f
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 3044a0fdafc11ed224a9a9001e50fcd308b652e952a36a806635d1ff0003ef4b
    role: context
  - path: app/dashboard/priority.json
    sha256: 6e1df7193979a1df2ab58eb2a70881fb759a88a383ad50a4af2d487ed84d3d43
    role: context
  - path: app/discussions/data.js
    sha256: e69f601d3c0d16c3a8814fd8a2439558fbe17423a0731f3631745139d1a3b795
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/glycine_arylamidase_activity/2026-12-13T114758Z-codex-9d2fcc.yaml
    sha256: cd8381dfb1428c49cd329ad7ca6e0dbc9ea88e15ac0042dc0d4935060a7ac991
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 32d36d133caafe273989942a4e7b41b7568e7dc898e26a7a32995530a3fa620b
    role: context
  - path: pages/category/physiology.html
    sha256: 53ba353429b0a0426a20781e395a53ed4c591041d8114ee7a613fb59963dc056
    role: context
  - path: pages/data/traits.json
    sha256: ecbac398fc53d5b9d355a5bdd7fe349be4b959210c6c813108ca644535a5daad
    role: context
  - path: pages/traits/physiology/glycine_arylamidase_activity.html
    sha256: 1afe368eba6217c11b408aebff351215c1a7eb76ad88c4deac2c4bf7ff55fde8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f40ec8485a8bf8cbe8c9c9fc81b576efb9d354ef2480f4ae39520acbd273823a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 64200e0dd02469a9257e221abff8133927307304ca408a869aefd35f6810276d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c5acbf0ddf8563f71b01aef39945160075367dfff29f68ce1a0843a31226efb5
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 5025a14160d57b7c74727cb4e1a23a28612d1dde1caed365f8fcd553e80c4b5d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f73bc8317ab965c4bd3f7bb99035fd1e99bdc0b7be52a316c3cefadf29a342da
    role: context
  - path: research/glycine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: e135bbe725a0ffd5335cab010581a79147d424bd234d3661bd8b9ce60fd82fac
    role: context
  - path: research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8a088ae0f92264067619988dd8d1d98eaaaa06d18589e51a21df1795ffb807e6
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000170
  path: data/traits/physiology/glycine_arylamidase_activity.yaml
  label: glycine arylamidase activity
  kind: maintained
  ownership_note: Guarded curation and append-only history. The same cellular phenotype
    is clarified with direct reporter evidence; identity, hierarchy, related synonym
    and PROPOSED disposition are retained.
scope:
  description: Complete maintained record, all seven nodes and six edges, source evidence,
    versioned protein example, canonical examples, discussions, history and affected
    products.
  selection: One microbial arylamidase record. Shared PepN evidence does not merge
    glycine with other substrate-specific cellular traits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000170
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Chandu original PDF and figure pixels, raw assays and complete historical
      constructs; Hall original figure/table pixels apart from diagnostic-result page
      2; Amygdalobacter PDF/figure pixels and supplements.
  - target: Unestablished physiology
    reason: Individual glycyl mutant fold change, universal PepN necessity or homolog
      specificity, native K-12 kit positivity, causal PepN in diagnostic isolates,
      atomic catalysis, required metal, secretion, native nutrition or growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000170
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000170
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000170
  command: uv run --offline python .temp/causal-20261210/inspect_gly_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; clarified definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000170
  command: uv run --offline python .temp/causal-20261210/verify_gly_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eleven source objects, including one derived primary-text representation,
    and eleven exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000170
  command: uv run --offline python .temp/causal-20261210/verify_gly_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000170
  command: uv run --offline python .temp/causal-20261210/check_gly_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P04825 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000170
  command: uv run --offline python .temp/causal-20261210/run_gly_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:web:chandu2003-pepn-author-fulltext
  locator: https://www.researchgate.net/publication/8970155_PepN_is_the_major_aminopeptidase_in_Escherichia_coli_insights_on_substrate_specificity_and_role_during_sodium-salicylate-induced_stress
  accessed_at: '2026-12-13T11:14:04.895460Z'
  support: supports
  summary: 'Read the author-uploaded primary article as web-tool text windows: identity
    and abstract, Methods, reporter Results and Table 1, relevant Discussion and figure
    captions. Encoding artifacts affect units, decimals, Greek letters and table columns.
    Native PDF, figure pixels, raw data and historical full construct sequence remain
    uninspected. No quantitative table transcription or substrate-specific bar height
    is accepted from this representation.'
  snapshot_sha256: 048a7a374afd1198118144ca0ba2c42282411e0016bff9fca2fa4bd17617b373
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1099/mic.0.26518-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14663077&retmode=xml
  accessed_at: '2026-12-13T11:05:01.295893Z'
  support: supports
  summary: Complete native PubMed XML title, abstract, authors, journal, identifiers,
    publication types, indexing and history inspected. Original methods, figures,
    substrate identities and tables remain uninspected.
  snapshot_sha256: 424e55f67d3d4096767ec9ba03c093d1da614434f861ea4a9224a44573b5beb5
- evidence_id: source-3
  kind: database
  reference: source:pubchem:CID3738367-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/3738367/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T11:31:48.137691Z'
  support: context_only
  summary: Complete native CID, IUPAC name, molecular formula, formal charge, InChI
    and InChIKey inspected.
  snapshot_sha256: 0b85d2232f52b8f334f8d1fb6ac60c69037b5a2e481cdf9d023b5ecfc785cde3
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI:15428-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15428
  accessed_at: '2026-12-13T11:32:03.879729Z'
  support: context_only
  summary: Native active identity, label, definition, synonyms, formula, formal charge
    and complete InChI/structure annotations inspected. Listed publications were not
    independently assessed.
  snapshot_sha256: e1b8bdcf68e632cb94baff0cb232f2b3bc229088b8b19fd1415b9a90ce8d5f95
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/jcm.40.9.3427-3431.2002
  locator: https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf
  accessed_at: '2026-12-13T11:42:09.464660Z'
  support: supports
  summary: Read all five pages of local Poppler text and visually inspected original
    page2 containing the diagnostic result. Figure pixels on pages3/4 and table pixels
    on page5 were not inspected or used as graph evidence.
  snapshot_sha256: d36954c65c0f8f12729d10a87be9517848bffc7df4bbade9d37394724f55b0ec
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P04825-json
  locator: https://rest.uniprot.org/uniprotkb/P04825.json
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 2835dc196836bae24427fa5f2e5c13ed055dfa2712f9e7668c987b4c889cfba9
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR012779-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 618e8f2177d3ba687e51655ed4743a8312f47ad90ee54604bccbcbbba58eeb6e
- evidence_id: source-8
  kind: database
  reference: source:ols:GO:0004177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 61b8c055c6409d97031fc35187adff238bd9155561a4a4e8355f62af11b23605
- evidence_id: source-9
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: supports
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI:17064-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 81a91307e2ec25be14d8068188d5d630f7900de3accdec6027eecd56a35ad50a
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular glycyl-reporter capacity and broad enzyme function
  outcome: supported
  summary: The definition preserves organism-level enzyme-production capacity and
    identifies a directly assayed glycyl arylamide example. GO:0004177 denotes broad
    aminopeptidase function, not an exact cellular phenotype; IPR012779 denotes the
    taxon-agnostic PepN family. The external-xref gap remains open and PROPOSED disposition
    is retained.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-8
  - source-7
  - source-10
- assessment_id: protein
  area: graph
  topic: Versioned PepN reference and experimental preparation
  outcome: supported
  summary: Edge 0 is supported by purified E. coli PepN activity. P04825 entry 218/sequence
    2 is a reviewed 870-residue K-12 reference, taxon 83333, UP000000625, with native
    GO evidence citing PMID14663077. The paper purified DH5alpha/pBM15 PepN and separately
    compared K-12 RV/9218 and DH5alpha/delta-pepN. The complete historical allele
    is not authenticated, and family membership is not universal reporter specificity.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-7
- assessment_id: assay
  area: evidence
  topic: Direct qualitative glycyl reporter turnover
  outcome: supported
  summary: Readable primary Methods name L-Gly-pNA and describe 20 mM phosphate pH
    8.0, 37 C, 1 mM aminopeptidase substrate, 7.5 ng enzyme and one hour. Results
    and Table 1 directly support glycine-reporter cleavage. Free aromatic reporter
    is measured at 410 nm against standards with control subtraction. Corrupted kinetic
    numerics and unseen individual substrate bars are excluded; the broad knockout/complementation
    result is not an individual glycyl fold change.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-2
- assessment_id: chemistry
  area: graph
  topic: Exact covalent reporter and net hydrolysis products
  outcome: supported
  summary: Edges 1–4 specify neutral PubChem:3738367 and water as inputs, free glycine
    CHEBI:15428 and 4-nitroaniline CHEBI:17064 as outputs. Native structures balance
    C8H11N3O4 and zero formal charge. The achiral glycyl reporter is distinct from
    a salt, leucylglycyl substrate or ester. Optical reporter release is measured;
    free glycine and net water are inferred. Dominant assay-pH protonation, exact
    reagent lot and kit equivalence are not asserted.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-9
  - source-11
- assessment_id: phenotype
  area: graph
  topic: Representative production capacity without native-growth inference
  outcome: supported
  summary: Edge 5 uses a protein produced in bacterial cells and assayed after purification
    to explain the cellular capacity. It does not claim native diagnostic positivity
    in every K-12 strain, universal gene necessity, a causal PepN allele in Amygdalobacter
    or A. cardiffensis, native peptide nutrition or growth benefit. Metal requirement,
    atomic catalytic sequence, membrane orientation and secretion are outside the
    graph.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-6
  - source-10
  - source-5
- assessment_id: diagnostic-scope
  area: evidence
  topic: Distinct commercial panels and isolate observations
  outcome: supported
  summary: Native Amygdalobacter Table 3 puts glycine positivity under API Rapid 32A,
    with both A. indicium isolates positive and duplicate biochemical testing. Hall
    original page 3428 confirms all eight historical A. cardiffensis isolates positive
    in API rapid ID32A. Its separate rapid 32S combined arylamidase result is not
    this row. Preculture and unrelated-test conditions are not assigned to kit reactions;
    exact reporter, threshold and causal enzyme remain unidentified.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-10
  - source-5
- assessment_id: source-scope
  area: completeness
  topic: Supported representation with explicit uninspected material
  outcome: supported
  summary: Chandu is a preserved primary author-text extraction, not a native PDF.
    Readable exact substrate names, qualitative results and optical Methods support
    the bounded reaction; corrupted table numerics and figure bars do not. The native
    abstract independently verifies identity and broad Arg/Ala/Lys/Gly activity. All
    five Hall pages were read as extracted text and the key diagnostic page was viewed.
    Amygdalobacter native full text and the selected table were rechecked.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Verified source objects and exact-commit validation
  outcome: supported
  summary: Eleven objects comprise ten native originals and one derived primary-text
    representation, plus a linked local Hall PDF text extraction. Eleven exact short
    evidence occurrences verify locally. Five new registrations and six reuses remain
    pending Drive publication; failed retrievals do not establish remote absence.
    Guarded writer/history, maintained regeneration, focused live P04825 audit and
    exact-source full QC passed. The retained cohort Tavily/Valency probes failed;
    the glycine workflow uses the historical Context7 result for unchanged APIs. No
    paid call or independent sign-off is claimed.
  target_ids:
  - traitmech:000170
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - source-9
findings: []
actions: []
links:
- research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
- research/glycine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/glycine_arylamidase_activity/2026-12-13T114758Z-codex-9d2fcc.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  status promotion, PR, merge or outbound message.
- Chandu and Nandi 2003 was read as captured primary author-text windows through the
  web tool, supported by native PubMed identity and abstract metadata. Native publisher
  and author PDFs were unavailable after bounded attempts. Original figure pixels,
  raw data and the complete historical construct were not inspected. Readable Methods,
  qualitative Results and Table 1 support glycyl reporter turnover; corrupted kinetic
  numerics and individual mutant bar heights are excluded.
- The selected purified enzyme came from E. coli DH5alpha/pBM15. Assays used 20 mM
  phosphate pH 8.0, 37 C, 1 mM aminopeptidase substrate, 7.5 ng enzyme and one hour.
  Reporter release was monitored at 410 nm with free-product standards and control
  subtraction. Separate K-12 RV/9218 and DH5alpha/delta-pepN comparisons, and broad
  complementation, do not establish an individual glycyl mutant fold change without
  the original figure bars.
- Reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 reference, taxon 83333,
  proteome UP000000625; its native GO evidence cites PMID14663077. It does not independently
  authenticate the entire historical DH5alpha construct. Protein-level and genome
  reference metadata are separate from each experimental preparation.
- IPR012779 is a taxon-agnostic PepN family and GO:0004177 is a broad aminopeptidase
  function. Neither defines an exact cellular glycine phenotype or universal substrate
  specificity. No atomic catalytic cycle, metal requirement, obligatory localization,
  secretion, native peptide nutrition or growth benefit is inferred.
- Neutral PubChem:3738367 plus water balances to free glycine CHEBI:15428 and 4-nitroaniline
  CHEBI:17064. The achiral covalent reporter is distinct from a salt formulation,
  leucylglycyl substrate or nitrophenyl ester. Water consumption and free glycine
  are chemical interpretations; the selected assay measures aromatic reporter release.
  Dominant assay-pH protonation, exact reagent lot and diagnostic-kit substrate equivalence
  remain unverified.
- Native Amygdalobacter Table 3 places glycine positivity under API Rapid 32A. Both
  A. indicium isolates are positive; the biochemical tests were duplicated. Exact
  panel incubation, threshold, reporter chemistry and causal gene are not specified.
  Incubation conditions for separate tests are not transferred.
- The original Hall 2002 PDF was acquired from an observed public Researcher.life
  copy. All five pages of extracted text were read; original page 2 containing the
  API rapid ID32A result was visually checked. All eight historical A. cardiffensis
  isolates were glycine-positive. Anaerobic 37 C preculture on Columbia agar with
  horse blood is distinct from unspecified kit-reaction conditions. The separate rapid
  32S combined arylamidase test is not this substrate row. Other figure and table
  pixels were not used.
- Eleven distinct source objects comprise ten native originals and one tool-derived
  primary-text extraction. The local Hall PDF text extraction retains its parent hash
  and is not counted as another original. Five new registrations and six reuses verify
  locally; all remain pending Drive publication, not shared. List-zero/get-one is
  not proof of remote absence; original water retrieval time remains unknown.
- The actual cohort Valency and Tavily probes returned budget errors. Context7 was
  not retried for unchanged APIs; its retained failed probe is historical. Web search,
  primary public sources, the LBNL legal-access ladder and the configured literature
  CLI supplied the evidence. No library pin, timeout, allowlist or credential was
  changed.
tags:
- microbiology
- glycine-arylamidase
- pepn
- reporter-hydrolysis
```
