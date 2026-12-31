# Pyrrolidonyl arylamidase: representative bacterial Pcp hydrolysis

- Review: 20261213T104700Z-pyrrolidonyl-arylamidase-pcp-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T09:52:45Z
- Finished UTC: 2026-12-13T10:47:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the bounded recombinant Pcp arylamide reaction supported by primary indexed abstracts, with native protein identity and explicitly inferred net chemical products. Keep unavailable full-paper methods and diagnostic-isolate gene attribution outside the supported mechanism.

## Scope And Provenance

Complete maintained record and all seven nodes and six edges, exact protein reference, canonical examples, discussions, history and affected products. Experimental review is bounded to the available native abstracts and diagnostic full text.

Selection: One microbial enzyme-activity record. All selected source objects were inspected; unacquired 1992 full papers are excluded rather than treated as validated methods.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 40a82c4f1802e5f01c05412d702a5ade24e098f4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000155 | data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml | maintained | pyrrolidonyl arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000155 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000155 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000155 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000155 | Rendered scientific fields agree; clarified definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000155 | Twelve native original objects and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000155 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000155 | Current P28618 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular arylamide capacity versus broad peptidase function

identity: supported. Targets: traitmech:000155.

The clarified cellular definition matches the directly named L-pyroglutamyl-beta-naphthylamide substrate. GO:0016920 concerns peptide/protein cleavage and has both EC 3.4.19.3 and EC 3.4.19.6 as narrower matches. IUBMB reconciles the older EC 3.4.11.8 label. Neither is an exact organism-level phenotype xref; the ontology discussion remains open.

### Experimentally characterized Pcp reference

graph: supported. Targets: traitmech:000155.

Edge 0 uses the native primary purification abstract to establish recombinant Bacillus Pcp activity after expression in E. coli. The abstract explicitly names the arylamide and reports Km 1.04 mM. The substrate claim does not depend on peptide-release nomenclature alone. The apparent tetramer and antibody cross-reactivity are not treated as obligatory activity requirements or proof of another species’ exact enzyme.

### Versioned protein and narrower family identity

evidence: supported. Targets: traitmech:000155.

Reviewed P28618 entry 155/sequence 1 is a 215-residue Pcp/BSU02650 reference, taxon 224308, proteome UP000001570, with protein-level evidence. Native reference metadata links Awade1992 to strain 168 and Gonzales1992 to N-terminal residues 1–18 and characterization. The historical full construct was not independently verified. IPR029762 is the bacterial/archaeal-type subfamily of IPR000816; membership does not establish every homolog’s reporter specificity. By-similarity active sites and predicted structures are not experimental claims.

### Exact substrate and inferred balanced net reaction

graph: supported. Targets: traitmech:000155.

Edges 1–4 model L-pyroglutamyl-beta-naphthylamide and water yielding free 5-oxo-L-proline and 2-naphthylamine. Native structures balance C15H16N2O3 and zero net charge on each side. The reporter amide is cleaved while the lactam ring remains intact. Water consumption, explicit free products and neutral protonation are chemical interpretations, not separately quantified outputs. No ring-opened glutamate, attached residue, diagnostic-kit formulation or physiological proton flux is inferred.

### Expressed enzyme capacity and separate diagnostic observations

graph: supported. Targets: traitmech:000155.

Edge 5 connects recombinant protein production and purified-enzyme turnover to a representative biochemical basis for the phenotype. This is not a native strain-168 API result. Native Collins1999 full text supports six positive C. auriscanis dog isolates, with API Coryne enzyme reactions read after 24 h at 37 C and additional API ZYM tests. Its Table 1 has no PYR column; the positive claim comes from Results and species description. The study does not identify an exact causal gene or reporter structure.

### Available evidence supports only the bounded reaction

completeness: supported. Targets: traitmech:000155.

The two 1992 primary indexed abstracts were inspected completely. Their original full papers remain unavailable after the legal-access ladder and publisher attempt; no assay pH, temperature, fitting, detection chemistry or replicate detail is claimed. Collins1999 main text, Methods, Table 1 text and species description were inspected in native PMC HTML. The native InterPro structural-fold citation with unrelated flavivirus metadata is excluded. No uninspected source is required for a modeled atomic mechanism because no such mechanism is asserted.

### Verified originals and exact-commit validation

provenance: supported. Targets: traitmech:000155.

Twelve native selected objects and thirteen exact short evidence occurrences verify locally. Eleven new registrations and one reverified water object remain pending Drive publication. Failed catalog retrievals do not establish remote absence. Guarded writer and history, maintained products, focused live P28618 audit and exact-source-commit full QC passed. The preceding leucine CBORG probes failed with budget errors; no fresh pyrrolidonyl probe or successful CBORG result is claimed. No paid calls, independent sign-off or status promotion occurred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/0378-4347(92)80014-h; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1362573&amp;retmode=xml | supports | Complete native indexed identity, abstract, author and journal metadata, identifier list and subject headings inspected. This is an abstract, not the original full paper or its experimental tables. |
| source-2 | doi:10.1016/0014-5793(92)80656-2; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1353026&amp;retmode=xml | supports | Complete indexed native identity, abstract, authors, journal, identifiers, subject headings and GenBank accession list inspected; original full paper remains separate. |
| source-3 | source:uniprot:P28618-json; https://rest.uniprot.org/uniprotkb/P28618.json | context_only | Complete native UniProt entry including sequence, taxonomy, literature references, features, cross-references, evidence codes and proteome inspected. |
| source-4 | doi:10.1128/jcm.37.11.3443-3447.1999; https://pmc.ncbi.nlm.nih.gov/articles/PMC85662/ | supports | Native PMC HTML identity, abstract, full main text, Methods, Results, Table 1 text and species description inspected. Figure captions were read; original PDF and figure pixels were not inspected. |
| source-5 | source:ols:GO0016920-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0016920 | context_only | Native term identity, active status, definition, molecular-function namespace and both narrower EC matches inspected. |
| source-6 | source:iubmb:EC3.4.19.3-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/3.html | context_only | Complete native nomenclature entry, reaction, synonyms, comments, cited references and EC history inspected. |
| source-7 | source:interpro:IPR000816-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000816/ | context_only | Native family identity, hierarchy, member signatures, descriptive scope, reference metadata, representative structure and cross-references inspected. |
| source-8 | source:interpro:IPR029762-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR029762/ | context_only | Native family identity, hierarchy, member signatures, descriptive scope, reference metadata, representative structure and cross-references inspected. |
| source-9 | source:chebi:CHEBI90601-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/90601/ | context_only | Native accession, label, definition, synonyms, formula, neutral charge, stereochemical SMILES/InChI and ontology relationships inspected. |
| source-10 | source:chebi:CHEBI18183-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/18183/ | context_only | Native accession, label, definition, synonyms, formula, neutral charge, stereochemical SMILES/InChI and ontology relationships inspected. |
| source-11 | source:chebi:CHEBI27878-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/27878/ | context_only | Native accession, label, definition, synonyms, formula, neutral charge, stereochemical SMILES/InChI and ontology relationships inspected. |
| source-12 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water accession, formula, neutral charge, definition and standard InChI rechecked for arylamide hydrolysis. Original retrieval timestamp remains unknown. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, status promotion, PR, merge or outbound message.
- The 1992 Gonzales purification study and Awade cloning study were inspected as complete native indexed abstracts and identity records, not complete original papers. The legal full-text ladder found the Awade publisher PDF link, but native download returned HTTP 403. The bounded Gonzales access attempt found no usable full text. Original Methods, tables/figures, replicate counts, kinetic fitting, assay pH/temperature, product detection and complete constructs remain uninspected.
- The primary purification abstract directly identifies L-pyroglutamyl-beta-naphthylamide and Km 1.04 mM for recombinant B. subtilis Pcp expressed in E. coli. Neither the abstract specificity wording nor antibody cross-reactivity establishes universal specificity or exact function in another species. An apparent tetramer is not made an obligatory causal requirement.
- Native reviewed P28618 entry 155/sequence 1 is a 215-residue Pcp/BSU02650 reference with protein-level evidence, taxon 224308 and proteome UP000001570. Its reference metadata links the cloning study to strain 168 and the purification study to sequencing of residues 1–18 and characterization. The full historical construct, genome coordinates and unrelated genome papers were not independently verified.
- P28618 active-site positions 81, 144 and 168 carry by-similarity evidence, and its AlphaFold/SMR links are not experimental structures. No atom-resolved catalytic cycle or experimentally demonstrated residue requirement is inferred for this exact protein.
- Native GO:0016920 is broader than Pcp-I and has both EC 3.4.19.3 and EC 3.4.19.6 as narrower matches. Native IUBMB reconciles the historical EC 3.4.11.8 label. The cellular arylamidase phenotype is not an exact synonym of either the GO function or EC class.
- IPR029762 is the bacterial/archaeal-type subfamily of IPR000816 and is linked by native P28618. Family membership alone does not prove reporter specificity for every homolog. The native InterPro structural-fold citation PUB00076955 contains unrelated flavivirus cell-culture metadata and is not used as mechanistic evidence. Representative structures belong to other taxa.
- Native ChEBI:90601, CHEBI:18183, CHEBI:27878 and the reverified water record define neutral net hydrolysis bookkeeping. Water consumption, free-product identity and protonation are chemical interpretations; the unavailable original reporter assay was not inspected for independent product measurements. The cleaved bond joins the pyroglutamyl carboxyl group to the aromatic amine; the lactam ring remains intact. No exact diagnostic-kit formulation, physiological proton flux or natural substrate is established.
- The native Collins1999 PMC HTML was acquired and read after the XML endpoint returned HTTP 500. Main text, Methods, Table 1 text and species description were inspected; original PDF and figure pixels were not. Six dog isolates showed the diagnostic phenotype, with API Coryne enzyme reactions read after 24 h at 37 C and additional API ZYM reactions. Table 1 does not contain a PYR column. No exact causal gene or synthetic reporter structure is identified there.
- The Bacillus canonical example identifies the source of the characterized protein expressed in E. coli. It does not establish native strain-168 API positivity or assign the Bacillus enzyme to C. auriscanis isolates. Secretion, uptake, peptide nutrition and growth benefit remain outside the graph.
- Twelve selected native objects and thirteen short evidence occurrences verify locally. Eleven new registrations and one reverified water reuse remain pending Drive publication. Failed list/get retrievals do not prove remote absence. The original water retrieval timestamp is unknown; no library pins, timeouts or allowlists were altered.
- The preceding leucine Valency, Tavily and Context7 probes returned budget errors. No fresh pyrrolidonyl probe or successful CBORG result is claimed. Web discovery, native public sources, the maintained LBNL legal-access ladder and the configured literature CLI supplied the bounded evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T104700Z-pyrrolidonyl-arylamidase-pcp-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Pyrrolidonyl arylamidase: representative bacterial Pcp hydrolysis'
started_at: '2026-12-13T09:52:45Z'
finished_at: '2026-12-13T10:47:00Z'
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
summary: Assess the bounded recombinant Pcp arylamide reaction supported by primary
  indexed abstracts, with native protein identity and explicitly inferred net chemical
  products. Keep unavailable full-paper methods and diagnostic-isolate gene attribution
  outside the supported mechanism.
source:
  git_revision: 40a82c4f1802e5f01c05412d702a5ade24e098f4
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: b4d82af466f87b1c4dfe26c473fa57b755a442f6a8fd1aca218706f54bd888ac
    role: context
  - path: app/dashboard/priority.json
    sha256: df83c26bb45d1866088e85456b9c6f789caecde20ccdd1c5c726466cd0759cb6
    role: context
  - path: app/discussions/data.js
    sha256: 43208dcd1ebf4c70556c6a38ff8370b8897d7f146c2e969386a6fac21e6cba19
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml
    sha256: 38e8b96fe5202e27966e7dbc4ace8f710cd1ed06cf7dbab27f064a2f20733f34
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
  - path: history/records/pyrrolidonyl_arylamidase_activity/2026-12-13T102448Z-codex-1bd247.yaml
    sha256: d0bdfadd761e6ea1717ebb37730551e4ea472bfe6764917566d1519aaee0c73d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4ba2a24619fadae9110a77d93bceafdf2f64c90b5b18bbd1f4252d0f6e8554c5
    role: context
  - path: pages/category/physiology.html
    sha256: 7c0e4c3ccc084933b568dc8a9b776f9ecf1b099ade91b09008210f2b76910d3b
    role: context
  - path: pages/data/traits.json
    sha256: ca0f57d0fbb75a68cce9f56ce4d4982feda32dbe87c64f8d1ff1a56163dbaf72
    role: context
  - path: pages/traits/physiology/pyrrolidonyl_arylamidase_activity.html
    sha256: 70857b7d8819a42ee034c4db0d703ece5ecaf0c86aceb37b03f6cf5349d3dda4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 695957de61f5a14bdca53d16cafd0276c12e66ccb97d6a9fdf486a3039b51e6a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b62b0e0f4771da0e5edbd796f9f39c482d19555f49d380c8e2417f2936486ef8
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0a5f424eb3f22b6b3049a8c257b0e2da768d02f555220e8091c4370322d6075a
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
    sha256: b0cb386118ce5162cc490d47c51dfb289ee64f522a8a8d33695c65175f9e22b7
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 588f8481ee1835f740372f6dc579553f3882143f936fbeed7c57d20398e0a800
    role: context
  - path: research/pyrrolidonyl_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 0a937f38c94a4105e7087de24f9ed1957eaf976ed028c20f667bdf39e8768784
    role: context
  - path: research/pyrrolidonyl_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 953ae9d6d95f18af3d5abe01f53da787437416318107fff715ff36ae3cdae997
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
- target_id: traitmech:000155
  path: data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml
  label: pyrrolidonyl arylamidase activity
  kind: maintained
  ownership_note: Guarded curation and append-only history; definition clarified to
    arylamide capacity with a direct substrate-study source. Identifier, hierarchy
    and PROPOSED disposition retained.
scope:
  description: Complete maintained record and all seven nodes and six edges, exact
    protein reference, canonical examples, discussions, history and affected products.
    Experimental review is bounded to the available native abstracts and diagnostic
    full text.
  selection: One microbial enzyme-activity record. All selected source objects were
    inspected; unacquired 1992 full papers are excluded rather than treated as validated
    methods.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000155
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Unavailable or uninspected original material
    reason: Complete original 1992 papers, assay conditions, kinetic fitting, replicate
      counts, detection reagents, full historic constructs and original figure pixels;
      Collins1999 PDF/figure pixels; raw sequences and structural coordinates.
  - target: Unestablished physiology and detailed mechanism
    reason: Native Bacillus API positivity, causal enzyme identity in the Corynebacterium
      isolates, universal family specificity, residue requirements, obligatory oligomer
      state, secretion, uptake, peptide nutrition and growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000155
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000155
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000155
  command: uv run --offline python .temp/causal-20261210/inspect_pyra_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; clarified definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000155
  command: uv run --offline python .temp/causal-20261210/verify_pyra_products_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve native original objects and thirteen exact evidence occurrences
    verify locally; publication remains pending.
  target_ids:
  - traitmech:000155
  command: uv run --offline python .temp/causal-20261210/verify_pyra_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000155
  command: uv run --offline python .temp/causal-20261210/check_pyra_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P28618 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000155
  command: uv run --offline python .temp/causal-20261210/run_pyra_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/0378-4347(92)80014-h
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1362573&retmode=xml
  accessed_at: '2026-12-13T09:54:32.039531Z'
  support: supports
  summary: Complete native indexed identity, abstract, author and journal metadata,
    identifier list and subject headings inspected. This is an abstract, not the original
    full paper or its experimental tables.
  snapshot_sha256: a45ba9efd9897783a3430810c8afe75a67a25a73579a53070512aeccd7b491e9
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/0014-5793(92)80656-2
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1353026&retmode=xml
  accessed_at: '2026-12-13T10:00:40.637036Z'
  support: supports
  summary: Complete indexed native identity, abstract, authors, journal, identifiers,
    subject headings and GenBank accession list inspected; original full paper remains
    separate.
  snapshot_sha256: 26918f8b619c315658675a3c18d0c21e57c09f5b24c44da6dece37fd9c06bc1f
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P28618-json
  locator: https://rest.uniprot.org/uniprotkb/P28618.json
  accessed_at: '2026-12-13T10:00:40.372219Z'
  support: context_only
  summary: Complete native UniProt entry including sequence, taxonomy, literature
    references, features, cross-references, evidence codes and proteome inspected.
  snapshot_sha256: abf249c865ad3a62b672f40475551ae2f37b03703b50aa86e9334d9ce2e468df
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/jcm.37.11.3443-3447.1999
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC85662/
  accessed_at: '2026-12-13T10:06:09.753851Z'
  support: supports
  summary: Native PMC HTML identity, abstract, full main text, Methods, Results, Table
    1 text and species description inspected. Figure captions were read; original
    PDF and figure pixels were not inspected.
  snapshot_sha256: c97defb7d2d2f0cd27acb4f62439d73f20bc9c5408bb3984ccff33448d1e386a
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0016920-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0016920
  accessed_at: '2026-12-13T10:06:10.070328Z'
  support: context_only
  summary: Native term identity, active status, definition, molecular-function namespace
    and both narrower EC matches inspected.
  snapshot_sha256: 822135a9ec551eb795c019ebb49951b5f230278ef4b695e5b362b92d5b12fbab
- evidence_id: source-6
  kind: database
  reference: source:iubmb:EC3.4.19.3-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/19/3.html
  accessed_at: '2026-12-13T10:06:10.423779Z'
  support: context_only
  summary: Complete native nomenclature entry, reaction, synonyms, comments, cited
    references and EC history inspected.
  snapshot_sha256: ddbf28d66fa9cbdb86cd883984f0b49eceffe32106b153ccbfbb3350ca0ff1b0
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR000816-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000816/
  accessed_at: '2026-12-13T10:06:10.833462Z'
  support: context_only
  summary: Native family identity, hierarchy, member signatures, descriptive scope,
    reference metadata, representative structure and cross-references inspected.
  snapshot_sha256: e9802aff8b7f6e099b46a5421910d02b04972e5ed323bd10b67adcbafa8371dd
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR029762-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR029762/
  accessed_at: '2026-12-13T10:06:11.249859Z'
  support: context_only
  summary: Native family identity, hierarchy, member signatures, descriptive scope,
    reference metadata, representative structure and cross-references inspected.
  snapshot_sha256: 808cda3f47449e06b1dd9027a9bc4cddde4d95841c4564fbf331bd4e535d6b80
- evidence_id: source-9
  kind: database
  reference: source:chebi:CHEBI90601-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/90601/
  accessed_at: '2026-12-13T10:06:11.581351Z'
  support: context_only
  summary: Native accession, label, definition, synonyms, formula, neutral charge,
    stereochemical SMILES/InChI and ontology relationships inspected.
  snapshot_sha256: 022593583da55e788ea1659b5c18460e7bf629fe63331946a5e48613d57bb80c
- evidence_id: source-10
  kind: database
  reference: source:chebi:CHEBI18183-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/18183/
  accessed_at: '2026-12-13T10:06:11.913125Z'
  support: context_only
  summary: Native accession, label, definition, synonyms, formula, neutral charge,
    stereochemical SMILES/InChI and ontology relationships inspected.
  snapshot_sha256: 75fd6b21c0dc3ab1333f7cb671f53f11ec688bddf4a15e7247eb3c1e17270a17
- evidence_id: source-11
  kind: database
  reference: source:chebi:CHEBI27878-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/27878/
  accessed_at: '2026-12-13T10:06:12.213248Z'
  support: context_only
  summary: Native accession, label, definition, synonyms, formula, neutral charge,
    stereochemical SMILES/InChI and ontology relationships inspected.
  snapshot_sha256: 39d58fd30ac105e72f624cf39a5a911b298ea86901dc437056f17902e25fd3fb
- evidence_id: source-12
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T10:04:45.496680Z'
  support: context_only
  summary: Native water accession, formula, neutral charge, definition and standard
    InChI rechecked for arylamide hydrolysis. Original retrieval timestamp remains
    unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular arylamide capacity versus broad peptidase function
  outcome: supported
  summary: The clarified cellular definition matches the directly named L-pyroglutamyl-beta-naphthylamide
    substrate. GO:0016920 concerns peptide/protein cleavage and has both EC 3.4.19.3
    and EC 3.4.19.6 as narrower matches. IUBMB reconciles the older EC 3.4.11.8 label.
    Neither is an exact organism-level phenotype xref; the ontology discussion remains
    open.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-1
  - source-5
  - source-6
- assessment_id: protein-function
  area: graph
  topic: Experimentally characterized Pcp reference
  outcome: supported
  summary: Edge 0 uses the native primary purification abstract to establish recombinant
    Bacillus Pcp activity after expression in E. coli. The abstract explicitly names
    the arylamide and reports Km 1.04 mM. The substrate claim does not depend on peptide-release
    nomenclature alone. The apparent tetramer and antibody cross-reactivity are not
    treated as obligatory activity requirements or proof of another species’ exact
    enzyme.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-1
  - source-2
- assessment_id: sequence
  area: evidence
  topic: Versioned protein and narrower family identity
  outcome: supported
  summary: Reviewed P28618 entry 155/sequence 1 is a 215-residue Pcp/BSU02650 reference,
    taxon 224308, proteome UP000001570, with protein-level evidence. Native reference
    metadata links Awade1992 to strain 168 and Gonzales1992 to N-terminal residues
    1–18 and characterization. The historical full construct was not independently
    verified. IPR029762 is the bacterial/archaeal-type subfamily of IPR000816; membership
    does not establish every homolog’s reporter specificity. By-similarity active
    sites and predicted structures are not experimental claims.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-3
  - source-2
  - source-1
  - source-8
  - source-7
- assessment_id: chemistry
  area: graph
  topic: Exact substrate and inferred balanced net reaction
  outcome: supported
  summary: Edges 1–4 model L-pyroglutamyl-beta-naphthylamide and water yielding free
    5-oxo-L-proline and 2-naphthylamine. Native structures balance C15H16N2O3 and
    zero net charge on each side. The reporter amide is cleaved while the lactam ring
    remains intact. Water consumption, explicit free products and neutral protonation
    are chemical interpretations, not separately quantified outputs. No ring-opened
    glutamate, attached residue, diagnostic-kit formulation or physiological proton
    flux is inferred.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-1
  - source-9
  - source-12
  - source-10
  - source-11
  - source-6
- assessment_id: phenotype
  area: graph
  topic: Expressed enzyme capacity and separate diagnostic observations
  outcome: supported
  summary: Edge 5 connects recombinant protein production and purified-enzyme turnover
    to a representative biochemical basis for the phenotype. This is not a native
    strain-168 API result. Native Collins1999 full text supports six positive C. auriscanis
    dog isolates, with API Coryne enzyme reactions read after 24 h at 37 C and additional
    API ZYM tests. Its Table 1 has no PYR column; the positive claim comes from Results
    and species description. The study does not identify an exact causal gene or reporter
    structure.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-1
  - source-4
  - source-3
- assessment_id: source-boundaries
  area: completeness
  topic: Available evidence supports only the bounded reaction
  outcome: supported
  summary: The two 1992 primary indexed abstracts were inspected completely. Their
    original full papers remain unavailable after the legal-access ladder and publisher
    attempt; no assay pH, temperature, fitting, detection chemistry or replicate detail
    is claimed. Collins1999 main text, Methods, Table 1 text and species description
    were inspected in native PMC HTML. The native InterPro structural-fold citation
    with unrelated flavivirus metadata is excluded. No uninspected source is required
    for a modeled atomic mechanism because no such mechanism is asserted.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-7
  - source-8
- assessment_id: provenance
  area: provenance
  topic: Verified originals and exact-commit validation
  outcome: supported
  summary: Twelve native selected objects and thirteen exact short evidence occurrences
    verify locally. Eleven new registrations and one reverified water object remain
    pending Drive publication. Failed catalog retrievals do not establish remote absence.
    Guarded writer and history, maintained products, focused live P28618 audit and
    exact-source-commit full QC passed. The preceding leucine CBORG probes failed
    with budget errors; no fresh pyrrolidonyl probe or successful CBORG result is
    claimed. No paid calls, independent sign-off or status promotion occurred.
  target_ids:
  - traitmech:000155
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-12
findings: []
actions: []
links:
- research/pyrrolidonyl_arylamidase_activity-causal-sources-2026-12-13.json
- research/pyrrolidonyl_arylamidase_activity-causal-research-2026-12-13.md
- history/records/pyrrolidonyl_arylamidase_activity/2026-12-13T102448Z-codex-1bd247.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  status promotion, PR, merge or outbound message.
- The 1992 Gonzales purification study and Awade cloning study were inspected as complete
  native indexed abstracts and identity records, not complete original papers. The
  legal full-text ladder found the Awade publisher PDF link, but native download returned
  HTTP 403. The bounded Gonzales access attempt found no usable full text. Original
  Methods, tables/figures, replicate counts, kinetic fitting, assay pH/temperature,
  product detection and complete constructs remain uninspected.
- The primary purification abstract directly identifies L-pyroglutamyl-beta-naphthylamide
  and Km 1.04 mM for recombinant B. subtilis Pcp expressed in E. coli. Neither the
  abstract specificity wording nor antibody cross-reactivity establishes universal
  specificity or exact function in another species. An apparent tetramer is not made
  an obligatory causal requirement.
- Native reviewed P28618 entry 155/sequence 1 is a 215-residue Pcp/BSU02650 reference
  with protein-level evidence, taxon 224308 and proteome UP000001570. Its reference
  metadata links the cloning study to strain 168 and the purification study to sequencing
  of residues 1–18 and characterization. The full historical construct, genome coordinates
  and unrelated genome papers were not independently verified.
- P28618 active-site positions 81, 144 and 168 carry by-similarity evidence, and its
  AlphaFold/SMR links are not experimental structures. No atom-resolved catalytic
  cycle or experimentally demonstrated residue requirement is inferred for this exact
  protein.
- Native GO:0016920 is broader than Pcp-I and has both EC 3.4.19.3 and EC 3.4.19.6
  as narrower matches. Native IUBMB reconciles the historical EC 3.4.11.8 label. The
  cellular arylamidase phenotype is not an exact synonym of either the GO function
  or EC class.
- IPR029762 is the bacterial/archaeal-type subfamily of IPR000816 and is linked by
  native P28618. Family membership alone does not prove reporter specificity for every
  homolog. The native InterPro structural-fold citation PUB00076955 contains unrelated
  flavivirus cell-culture metadata and is not used as mechanistic evidence. Representative
  structures belong to other taxa.
- Native ChEBI:90601, CHEBI:18183, CHEBI:27878 and the reverified water record define
  neutral net hydrolysis bookkeeping. Water consumption, free-product identity and
  protonation are chemical interpretations; the unavailable original reporter assay
  was not inspected for independent product measurements. The cleaved bond joins the
  pyroglutamyl carboxyl group to the aromatic amine; the lactam ring remains intact.
  No exact diagnostic-kit formulation, physiological proton flux or natural substrate
  is established.
- The native Collins1999 PMC HTML was acquired and read after the XML endpoint returned
  HTTP 500. Main text, Methods, Table 1 text and species description were inspected;
  original PDF and figure pixels were not. Six dog isolates showed the diagnostic
  phenotype, with API Coryne enzyme reactions read after 24 h at 37 C and additional
  API ZYM reactions. Table 1 does not contain a PYR column. No exact causal gene or
  synthetic reporter structure is identified there.
- The Bacillus canonical example identifies the source of the characterized protein
  expressed in E. coli. It does not establish native strain-168 API positivity or
  assign the Bacillus enzyme to C. auriscanis isolates. Secretion, uptake, peptide
  nutrition and growth benefit remain outside the graph.
- Twelve selected native objects and thirteen short evidence occurrences verify locally.
  Eleven new registrations and one reverified water reuse remain pending Drive publication.
  Failed list/get retrievals do not prove remote absence. The original water retrieval
  timestamp is unknown; no library pins, timeouts or allowlists were altered.
- The preceding leucine Valency, Tavily and Context7 probes returned budget errors.
  No fresh pyrrolidonyl probe or successful CBORG result is claimed. Web discovery,
  native public sources, the maintained LBNL legal-access ladder and the configured
  literature CLI supplied the bounded evidence.
tags:
- microbiology
- pyrrolidonyl-arylamidase
- pcp
- hydrolysis
```
