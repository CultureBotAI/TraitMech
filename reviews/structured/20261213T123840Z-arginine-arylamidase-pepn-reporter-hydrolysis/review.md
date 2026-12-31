# Arginine arylamidase: corrected PepN reporter hydrolysis

- Review: 20261213T123840Z-arginine-arylamidase-pepn-reporter-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T11:43:55Z
- Finished UTC: 2026-12-13T12:38:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the replacement of an obsolete, mislabelled enzyme grounding with a source-backed seven-node PepN arginyl-reporter graph. Distinguish measured AMC release, inferred coproducts, current protein reference, historical constructs and separate diagnostic-isolate phenotypes.

## Scope And Provenance

Complete maintained record, all seven nodes and six edges, versioned protein example, evidence, canonical examples, discussions, history and regenerated products.

Selection: One microbial arginine arylamidase record; shared PepN evidence does not merge substrate-specific traits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 236a9e91dc19de9d6323844afe3c1e6417a5fbda.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000167 | data/traits/physiology/arginine_arylamidase_activity.yaml | maintained | arginine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000167 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000167 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000167 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000167 | Rendered scientific fields agree; clarified definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000167 | Twelve objects, including two derived primary-text representations, and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000167 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000167 | Current P04825 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular arginyl-arylamide capacity and corrected enzyme function

identity: supported. Targets: traitmech:000167.

The revised definition concerns production of enzymes capable of L-arginyl arylamide hydrolysis. GO:0004177 supplies broad molecular function; IPR012779 supplies the PepN family. The removed GO:0004178 is obsolete leucyl aminopeptidase activity, not its old aminopeptidase B label. The exact external organism-level xref gap remains open. Identifier, hierarchy, graph ID, related synonyms and PROPOSED disposition are retained.

### Versioned PepN reference and experimental preparation

graph: supported. Targets: traitmech:000167.

Edge 0 is supported by purified E. coli PepN activity. P04825 entry 218/sequence 2 is the reviewed 870-residue K-12 reference, taxon 83333 and UP000000625, with native GO evidence citing PMID14663077. The experimental preparation was DH5alpha/pBM15; separate K-12 RV/9218 and DH5alpha/delta-pepN assays are distinguished. The complete historical clone is not independently authenticated. Structural amino-acid binding is not substituted for the direct reporter assay.

### Direct L-Arg-AMC turnover

evidence: supported. Targets: traitmech:000167.

Readable primary Methods name L-Arg-AMC and describe 20 mM phosphate pH 8.0, 37 C, 1 mM substrate, 7.5 ng enzyme and one hour. Results and Table 1 support reporter cleavage; free AMC standards, excitation 370 nm/emission 430 nm and control subtraction support the optical readout. Corrupted kinetic values and unseen individual mutant bars are excluded. Broad knockout/complementation does not establish an individual arginyl fold change.

### Exact reporter and inferred net coproduct

graph: supported. Targets: traitmech:000167.

Edges 1–4 specify neutral L-Arg-AMC PubChem:196428 and water, with L-arginine CHEBI:16467 and AMC CHEBI:51771 outputs. Native structures balance C16H23N5O4 and zero charge. Free AMC release is measured; water consumption and free arginine are inferred. Neutral bookkeeping is separate from assay-pH speciation, salt formulation, reagent lot and kit equivalence.

### Representative capacity without assigning diagnostic genes

graph: supported. Targets: traitmech:000167.

Edge 5 uses a microbial protein produced in bacterial cells and assayed after purification to explain cellular capacity. It does not establish native kit positivity in every K-12 strain, universal gene necessity, PepN causality in the diagnostic isolates, native nutrition or growth. Atomic catalysis, obligatory metal, membrane orientation and secretion remain outside the graph.

### Separate commercial panels and isolate observations

evidence: supported. Targets: traitmech:000167.

Amygdalobacter native Table 3 places arginine positivity under API Rapid32A and reports duplicate biochemical tests. Wang publisher Methods identify API Campy, and the species description reports XJK30-2 and CPD2-1 positive for L-arginine arylamidase. Exact kit reporter, reaction incubation, threshold and causal enzyme are not established. Wang extraction limitations and failed Hall opens within its saved tool bundle remain explicit.

### Aminopeptidase B remains related context

identity: supported. Targets: traitmech:000167.

IUBMB EC 3.4.11.6 covers Arg/Lys peptide and arylamide cleavage. Retained synonyms are related names, not exact cellular-phenotype equivalences or an assignment of this EC to E. coli PepN. Mammalian localization and chloride activation in the nomenclature entry are not transferred to the bacterial assay.

### Verified source representations and exact-commit validation

provenance: supported. Targets: traitmech:000167.

Twelve selected objects comprise ten native originals and two derived primary-text representations; thirteen short evidence occurrences verify locally. Six registrations and six reuses remain pending Drive publication. Native-PDF and figure limitations, current-reference versus historical-clone limits and failed retrievals are retained. Guarded writer/history, maintained regeneration, focused live protein audit and exact-source QC passed. Cohort Tavily/Valency and historical Context7 failures are recorded; no paid call or independent sign-off is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:web:chandu2003-pepn-author-fulltext; https://www.researchgate.net/publication/8970155_PepN_is_the_major_aminopeptidase_in_Escherichia_coli_insights_on_substrate_specificity_and_role_during_sodium-salicylate-induced_stress | supports | Read the author-uploaded primary article as web-tool text windows: identity and abstract, Methods, reporter Results and Table 1, relevant Discussion and figure captions. Encoding artifacts affect units, decimals, Greek letters and table columns. Native PDF, figure pixels, raw data and historical full construct sequence remain uninspected. No quantitative table transcription or substrate-specific bar height is accepted from this representation. |
| source-2 | doi:10.1099/mic.0.26518-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14663077&amp;retmode=xml | supports | Complete native PubMed XML title, abstract, authors, journal, identifiers, publication types, indexing and history inspected. Original methods, figures, substrate identities and tables remain uninspected. |
| source-3 | source:pubchem:CID196428-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/196428/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native CID, IUPAC name, molecular formula, formal charge, InChI and InChIKey inspected. |
| source-4 | source:ols:CHEBI:16467-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16467 | context_only | Native active identity, label, definition, synonyms, formula, formal charge and complete InChI/structure annotations inspected. Listed publications were not independently assessed. |
| source-5 | source:web:wang2023-helicobacter-publisher-fulltext; https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1240581/full | supports | Read actual publisher-text windows for biochemical Methods, isolate context, Discussion and formal species description. Genomic/AMR claims, original table/figure pixels and exact commercial reagent identity were not used for the arylamidase graph. |
| source-6 | source:iubmb:EC3_4_11_6-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/11/6.html | context_only | Complete native entry including reaction, other names, comments and bibliography read; linked original mammalian papers not independently inspected. |
| source-7 | source:uniprot:P04825-json; https://rest.uniprot.org/uniprotkb/P04825.json | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-8 | source:interpro:IPR012779-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/ | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-9 | source:ols:GO:0004177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177 | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-10 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-11 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |
| source-12 | source:ols:CHEBI:51771-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A51771 | context_only | Native identity and selected cohort claim boundaries rechecked against the preserved original. Earlier acquisition details and limitations remain attached. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, status promotion, PR, merge or outbound message.
- Chandu and Nandi 2003 is a preserved primary author-text extraction with native PubMed metadata. Native PDFs, original figure pixels, raw data and the full historical construct remain unavailable. Readable Methods, qualitative Results and Table 1 support the named L-Arg-AMC reaction. Corrupted kinetic numerics and individual substrate-specific mutant bar heights are excluded.
- Purified E. coli DH5alpha/pBM15 PepN was assayed in 20 mM phosphate pH 8.0, 37 C, 1 mM reporter, 7.5 ng enzyme and one hour. Free AMC standards, excitation 370 nm/emission 430 nm and control subtraction support reporter release. Separate K-12 RV/9218 and DH5alpha/delta-pepN comparisons do not establish an individual arginyl mutant fold change without the original bars.
- Reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 reference, taxon 83333 and proteome UP000000625, whose native GO evidence cites PMID14663077. It does not independently authenticate the complete historical DH5alpha construct. IPR012779 is a family, and active GO:0004177 is a broad function; neither implies universal substrate specificity.
- The previous GO:0004178 grounding is obsolete leucyl aminopeptidase activity, not the aminopeptidase B label assigned to it. The replacement uses GO:0004177 and explicit reporter chemistry. IUBMB EC 3.4.11.6 covers a broader Arg/Lys peptide-and-arylamide enzyme class; its related names are preserved without an exact trait equivalence, PepN EC assignment, mammalian localization or chloride-activation claim.
- Neutral PubChem:196428 plus water balances to free L-arginine CHEBI:16467 and AMC CHEBI:51771. Water consumption and free amino acid are chemical interpretations; optical reporter release is measured. Exact reagent lot, diagnostic-kit equivalence and dominant assay-pH protonation remain unverified. No atomic catalytic cycle, obligatory metal, membrane orientation, secretion, native nutrition, stress response or growth benefit is inferred.
- Native Amygdalobacter Table 3 places arginine positivity under API Rapid32A, with duplicate biochemical tests. The Wang2023 publisher Methods identify API Campy and the species description reports XJK30-2 and CPD2-1 positive for L-arginine arylamidase. The latter is a captured publisher extraction, not an acquired native PDF; the saved tool bundle also retains failed Hall retrievals. Exact kit reporter, reaction incubation, threshold and causal gene remain unidentified. Unrelated genomic and resistance claims are outside scope.
- Twelve distinct source objects comprise ten native originals and two tool-derived primary-text representations. Thirteen short evidence occurrences verify locally. Six new registrations and six reuses remain pending Drive publication, not shared. Failed get operations do not prove remote absence; original water retrieval time remains unknown.
- The retained cohort Valency and Tavily probes returned budget errors. The arginine workflow uses the historical failed Context7 result for unchanged APIs. Web search, primary public sources, the LBNL legal-access ladder and the literature CLI supplied evidence. Library pins, timeouts, allowlists and credentials were unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T123840Z-arginine-arylamidase-pepn-reporter-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Arginine arylamidase: corrected PepN reporter hydrolysis'
started_at: '2026-12-13T11:43:55Z'
finished_at: '2026-12-13T12:38:40Z'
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
summary: Assess the replacement of an obsolete, mislabelled enzyme grounding with
  a source-backed seven-node PepN arginyl-reporter graph. Distinguish measured AMC
  release, inferred coproducts, current protein reference, historical constructs and
  separate diagnostic-isolate phenotypes.
source:
  git_revision: 236a9e91dc19de9d6323844afe3c1e6417a5fbda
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
    sha256: 50be068ddb68607509aea680c9a8fbd56556dac77a1d22ff8acfa505bf2fdfc2
    role: context
  - path: app/discussions/data.js
    sha256: 0d5a0d72bffc92ca5e5fec8d5b8ba404801fa0ebde0806d2efd432e270eabfee
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/arginine_arylamidase_activity.yaml
    sha256: 24f029ea934f94cf50b476e4ce1c8fbadddfa68f202ec75320f4b596c597f35f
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
  - path: history/records/arginine_arylamidase_activity/2026-12-13T121804Z-codex-fd6743.yaml
    sha256: 3c93fe91663bb55f8039bcb984ec093bf516bf15e70ecf3087b65c93b99b5978
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 80546b3c2b4b3679e11aed3e0677f168d908b923be91bf653d1767d53926d74c
    role: context
  - path: pages/category/physiology.html
    sha256: e0da8df36f6ada3fa2e5da1a9aa4c7f102a8e9145d42270525504a93903fbe53
    role: context
  - path: pages/data/traits.json
    sha256: 4357e225e0cbeca56b736b8bb5ac0e63a16662dceaab05ab64771710684c7dd5
    role: context
  - path: pages/traits/physiology/arginine_arylamidase_activity.html
    sha256: 86d8da842c6ba15ce2532c65a8d0101fc7ada3a84e09551866a860d238f0d8d3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 33efffbc8380187397c09d413116ae4fd36527a754f8e9d96da0f058818c1833
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 47c4c7d5ce2bbb1d29604521535c64137a79e65877b74cf558aed1b7f95e8f64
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
    sha256: e09ea98f0dd05dbec2bfa3c8e2051b4ab775725d61e2278169da0bd6600747a7
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3768f490edb38cae1e00bdfbd5559a5cbe706324079e413d28ee3516943a4d41
    role: context
  - path: research/arginine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: ba65597f7f303494f363ae5ce771dc5e00c2c2c50eea3056edf578bad87a5d13
    role: context
  - path: research/arginine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 779fc936cfc71a7bb0eba525d9339237493d2f92be70bfc8267aa266c67fccae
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
- target_id: traitmech:000167
  path: data/traits/physiology/arginine_arylamidase_activity.yaml
  label: arginine arylamidase activity
  kind: maintained
  ownership_note: Guarded curation and append-only history. Graph ID, trait identifier,
    hierarchy, related synonyms, prior history and PROPOSED disposition retained;
    cellular arylamide scope clarified.
scope:
  description: Complete maintained record, all seven nodes and six edges, versioned
    protein example, evidence, canonical examples, discussions, history and regenerated
    products.
  selection: One microbial arginine arylamidase record; shared PepN evidence does
    not merge substrate-specific traits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000167
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Chandu native PDF, original figure pixels, raw assays and complete historical
      constructs; Wang native PDF and original figure pixels; Amygdalobacter PDF and
      supplements.
  - target: Unestablished physiology
    reason: Individual arginyl mutant fold change, universal PepN necessity or specificity,
      causal PepN in diagnostic isolates, atomic catalysis, obligatory metal, secretion,
      native nutrition or growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000167
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000167
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000167
  command: uv run --offline python .temp/causal-20261210/inspect_arg_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; clarified definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000167
  command: uv run --offline python .temp/causal-20261210/verify_arg_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve objects, including two derived primary-text representations, and
    thirteen exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000167
  command: uv run --offline python .temp/causal-20261210/verify_arg_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000167
  command: uv run --offline python .temp/causal-20261210/check_arg_candidate.py check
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
  - traitmech:000167
  command: uv run --offline python .temp/causal-20261210/run_arg_protein_check.py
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
  reference: source:pubchem:CID196428-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/196428/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T11:31:47.706872Z'
  support: context_only
  summary: Complete native CID, IUPAC name, molecular formula, formal charge, InChI
    and InChIKey inspected.
  snapshot_sha256: b43b6ff0c02f8d7ea652c1eeab3097a973f09b098a0d4d453cdb76ab6261f897
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI:16467-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16467
  accessed_at: '2026-12-13T11:32:04.156419Z'
  support: context_only
  summary: Native active identity, label, definition, synonyms, formula, formal charge
    and complete InChI/structure annotations inspected. Listed publications were not
    independently assessed.
  snapshot_sha256: f445491cac2c5780139757729fa353fc8511f949f3dd09d6eece77da0df05a29
- evidence_id: source-5
  kind: primary_source
  reference: source:web:wang2023-helicobacter-publisher-fulltext
  locator: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1240581/full
  accessed_at: '2026-12-13T11:42:09.683822Z'
  support: supports
  summary: Read actual publisher-text windows for biochemical Methods, isolate context,
    Discussion and formal species description. Genomic/AMR claims, original table/figure
    pixels and exact commercial reagent identity were not used for the arylamidase
    graph.
  snapshot_sha256: 657b166934fa94312e826bf21630813f0caa5bcda3e0807df6a0e04acfd941f8
- evidence_id: source-6
  kind: database
  reference: source:iubmb:EC3_4_11_6-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/11/6.html
  accessed_at: '2026-12-13T11:38:28.521731Z'
  support: context_only
  summary: Complete native entry including reaction, other names, comments and bibliography
    read; linked original mammalian papers not independently inspected.
  snapshot_sha256: 7255a876f8d7f03862fe2bd7abb5e49a7ce464874e402d80054dcb386e6ca223
- evidence_id: source-7
  kind: database
  reference: source:uniprot:P04825-json
  locator: https://rest.uniprot.org/uniprotkb/P04825.json
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 2835dc196836bae24427fa5f2e5c13ed055dfa2712f9e7668c987b4c889cfba9
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR012779-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 618e8f2177d3ba687e51655ed4743a8312f47ad90ee54604bccbcbbba58eeb6e
- evidence_id: source-9
  kind: database
  reference: source:ols:GO:0004177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 61b8c055c6409d97031fc35187adff238bd9155561a4a4e8355f62af11b23605
- evidence_id: source-10
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: supports
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI:51771-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A51771
  accessed_at: '2026-12-13T11:39:29.464299Z'
  support: context_only
  summary: Native identity and selected cohort claim boundaries rechecked against
    the preserved original. Earlier acquisition details and limitations remain attached.
  snapshot_sha256: 75c39b49d3800297bbd3213782764a61c153d8a19e9522d1f911659d173bc864
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular arginyl-arylamide capacity and corrected enzyme function
  outcome: supported
  summary: The revised definition concerns production of enzymes capable of L-arginyl
    arylamide hydrolysis. GO:0004177 supplies broad molecular function; IPR012779
    supplies the PepN family. The removed GO:0004178 is obsolete leucyl aminopeptidase
    activity, not its old aminopeptidase B label. The exact external organism-level
    xref gap remains open. Identifier, hierarchy, graph ID, related synonyms and PROPOSED
    disposition are retained.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-1
  - source-9
  - source-8
  - source-6
- assessment_id: protein
  area: graph
  topic: Versioned PepN reference and experimental preparation
  outcome: supported
  summary: Edge 0 is supported by purified E. coli PepN activity. P04825 entry 218/sequence
    2 is the reviewed 870-residue K-12 reference, taxon 83333 and UP000000625, with
    native GO evidence citing PMID14663077. The experimental preparation was DH5alpha/pBM15;
    separate K-12 RV/9218 and DH5alpha/delta-pepN assays are distinguished. The complete
    historical clone is not independently authenticated. Structural amino-acid binding
    is not substituted for the direct reporter assay.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - source-8
- assessment_id: assay
  area: evidence
  topic: Direct L-Arg-AMC turnover
  outcome: supported
  summary: Readable primary Methods name L-Arg-AMC and describe 20 mM phosphate pH
    8.0, 37 C, 1 mM substrate, 7.5 ng enzyme and one hour. Results and Table 1 support
    reporter cleavage; free AMC standards, excitation 370 nm/emission 430 nm and control
    subtraction support the optical readout. Corrupted kinetic values and unseen individual
    mutant bars are excluded. Broad knockout/complementation does not establish an
    individual arginyl fold change.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-1
  - source-2
- assessment_id: chemistry
  area: graph
  topic: Exact reporter and inferred net coproduct
  outcome: supported
  summary: Edges 1–4 specify neutral L-Arg-AMC PubChem:196428 and water, with L-arginine
    CHEBI:16467 and AMC CHEBI:51771 outputs. Native structures balance C16H23N5O4
    and zero charge. Free AMC release is measured; water consumption and free arginine
    are inferred. Neutral bookkeeping is separate from assay-pH speciation, salt formulation,
    reagent lot and kit equivalence.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-10
  - source-12
- assessment_id: phenotype
  area: graph
  topic: Representative capacity without assigning diagnostic genes
  outcome: supported
  summary: Edge 5 uses a microbial protein produced in bacterial cells and assayed
    after purification to explain cellular capacity. It does not establish native
    kit positivity in every K-12 strain, universal gene necessity, PepN causality
    in the diagnostic isolates, native nutrition or growth. Atomic catalysis, obligatory
    metal, membrane orientation and secretion remain outside the graph.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-1
  - source-7
  - source-11
  - source-5
- assessment_id: diagnostics
  area: evidence
  topic: Separate commercial panels and isolate observations
  outcome: supported
  summary: Amygdalobacter native Table 3 places arginine positivity under API Rapid32A
    and reports duplicate biochemical tests. Wang publisher Methods identify API Campy,
    and the species description reports XJK30-2 and CPD2-1 positive for L-arginine
    arylamidase. Exact kit reporter, reaction incubation, threshold and causal enzyme
    are not established. Wang extraction limitations and failed Hall opens within
    its saved tool bundle remain explicit.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-11
  - source-5
- assessment_id: nomenclature
  area: identity
  topic: Aminopeptidase B remains related context
  outcome: supported
  summary: IUBMB EC 3.4.11.6 covers Arg/Lys peptide and arylamide cleavage. Retained
    synonyms are related names, not exact cellular-phenotype equivalences or an assignment
    of this EC to E. coli PepN. Mammalian localization and chloride activation in
    the nomenclature entry are not transferred to the bacterial assay.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-6
  - source-1
  - source-7
- assessment_id: provenance
  area: provenance
  topic: Verified source representations and exact-commit validation
  outcome: supported
  summary: Twelve selected objects comprise ten native originals and two derived primary-text
    representations; thirteen short evidence occurrences verify locally. Six registrations
    and six reuses remain pending Drive publication. Native-PDF and figure limitations,
    current-reference versus historical-clone limits and failed retrievals are retained.
    Guarded writer/history, maintained regeneration, focused live protein audit and
    exact-source QC passed. Cohort Tavily/Valency and historical Context7 failures
    are recorded; no paid call or independent sign-off is claimed.
  target_ids:
  - traitmech:000167
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-7
  - source-10
findings: []
actions: []
links:
- research/arginine_arylamidase_activity-causal-sources-2026-12-13.json
- research/arginine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/arginine_arylamidase_activity/2026-12-13T121804Z-codex-fd6743.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  status promotion, PR, merge or outbound message.
- Chandu and Nandi 2003 is a preserved primary author-text extraction with native
  PubMed metadata. Native PDFs, original figure pixels, raw data and the full historical
  construct remain unavailable. Readable Methods, qualitative Results and Table 1
  support the named L-Arg-AMC reaction. Corrupted kinetic numerics and individual
  substrate-specific mutant bar heights are excluded.
- Purified E. coli DH5alpha/pBM15 PepN was assayed in 20 mM phosphate pH 8.0, 37 C,
  1 mM reporter, 7.5 ng enzyme and one hour. Free AMC standards, excitation 370 nm/emission
  430 nm and control subtraction support reporter release. Separate K-12 RV/9218 and
  DH5alpha/delta-pepN comparisons do not establish an individual arginyl mutant fold
  change without the original bars.
- Reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 reference, taxon 83333
  and proteome UP000000625, whose native GO evidence cites PMID14663077. It does not
  independently authenticate the complete historical DH5alpha construct. IPR012779
  is a family, and active GO:0004177 is a broad function; neither implies universal
  substrate specificity.
- The previous GO:0004178 grounding is obsolete leucyl aminopeptidase activity, not
  the aminopeptidase B label assigned to it. The replacement uses GO:0004177 and explicit
  reporter chemistry. IUBMB EC 3.4.11.6 covers a broader Arg/Lys peptide-and-arylamide
  enzyme class; its related names are preserved without an exact trait equivalence,
  PepN EC assignment, mammalian localization or chloride-activation claim.
- Neutral PubChem:196428 plus water balances to free L-arginine CHEBI:16467 and AMC
  CHEBI:51771. Water consumption and free amino acid are chemical interpretations;
  optical reporter release is measured. Exact reagent lot, diagnostic-kit equivalence
  and dominant assay-pH protonation remain unverified. No atomic catalytic cycle,
  obligatory metal, membrane orientation, secretion, native nutrition, stress response
  or growth benefit is inferred.
- Native Amygdalobacter Table 3 places arginine positivity under API Rapid32A, with
  duplicate biochemical tests. The Wang2023 publisher Methods identify API Campy and
  the species description reports XJK30-2 and CPD2-1 positive for L-arginine arylamidase.
  The latter is a captured publisher extraction, not an acquired native PDF; the saved
  tool bundle also retains failed Hall retrievals. Exact kit reporter, reaction incubation,
  threshold and causal gene remain unidentified. Unrelated genomic and resistance
  claims are outside scope.
- Twelve distinct source objects comprise ten native originals and two tool-derived
  primary-text representations. Thirteen short evidence occurrences verify locally.
  Six new registrations and six reuses remain pending Drive publication, not shared.
  Failed get operations do not prove remote absence; original water retrieval time
  remains unknown.
- The retained cohort Valency and Tavily probes returned budget errors. The arginine
  workflow uses the historical failed Context7 result for unchanged APIs. Web search,
  primary public sources, the LBNL legal-access ladder and the literature CLI supplied
  evidence. Library pins, timeouts, allowlists and credentials were unchanged.
tags:
- microbiology
- arginine-arylamidase
- pepn
- reporter-hydrolysis
- grounding-correction
```
