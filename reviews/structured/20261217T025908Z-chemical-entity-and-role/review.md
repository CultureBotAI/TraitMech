# What a chemical entity contributes to a metabolic assertion

- Review: 20261217T025908Z-chemical-entity-and-role
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T18:31:00Z
- Finished UTC: 2026-12-17T02:59:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The molecular entity class is included in the broader chemical class. A molecule may participate in a metabolic process. This does not assign a substrate role or a particular metabolic capacity to every chemical.

## Scope And Provenance

Definition and source, parent and term identity, every class relationship and excerpt, curation history and regenerated pages.

Selection: The review covers the entire record and the scope of its ontology and biological evidence.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 05865c7e8029bb7021dc3c20dfd7799ec86b2f72.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000526 | data/traits/upper/chemical_entity.yaml | maintained | chemical entity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000526 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000526 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000526 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000526 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000526 | The source check verified 2 retained files and 7 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000526 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000526 | 2 absent from abstracts. The abstract check covers DOI excerpts only. Ontology annotations and class links were checked against the pinned releases. Text absent from an abstract was checked in its originating source. |

## Scientific And Domain Assessments

### Scope of the class

identity: supported. Targets: METPO:1000526.

The OLS definition agrees with the pinned ChEBI release and covers the same material scope as METPO.

### Corrected definition source

evidence: supported. Targets: METPO:1000526.

The class definition comes from the ontology. The release article supplies the distinction between an entity and a role.

### Metabolic participation

graph: supported. Targets: METPO:1000526.

The graph allows a molecule to participate in metabolism without assigning that role universally.

### Hierarchy and inherited range

grounding: supported. Targets: METPO:1000526.

The pinned ChEBI hierarchy places molecular entity under chemical entity. The METPO hierarchy separately supplies the material parent and the range of chemical interactions.

### Source coverage and record history

provenance: supported. Targets: METPO:1000526.

All 7 excerpt occurrences matched the retained sources. The manifest covers 2 external files and 3 pinned ontology releases. The external file counts are 2 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/nar/gkv1031; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4702775/fullTextXML — Abstract | supports | The collection includes metabolites from E. coli and yeast. |
| source-2 | source:ols:chebi-24431; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_24431 — iri, obo_id, label and is_obsolete | supports | The current response identifies chemical entity as CHEBI:24431 and marks it active. |
| release-metpo | METPO 2026-06-12; metpo.owl — [['METPO:2000001', 'domain', 'METPO:1000525'], ['METPO:2000001', 'range', 'METPO:1000526'], ['METPO:2000006', 'subPropertyOf', 'METPO:2000001'], ['METPO:2000009', 'subPropertyOf', 'METPO:2000001'], ['METPO:1000526', 'subClassOf', 'METPO:1000186']] | supports | The asserted hierarchy establishes the material parent and the organism relations used to place this term. |
| release-go | GO releases/2026-07-26; go.obo — GO:0008152 | supports | The pinned process or function terms distinguish what happens from the entity involved. |
| release-chebi | CHEBI 254; chebi.obo — ['CHEBI:23367', 'is_a', 'CHEBI:24431'] | supports | The release confirms the chemical entity definition and its relationship to molecular entity. |

## Limits And Additional Notes

- The paper was checked in a distinct Europe PMC XML representation. The digest differed from a listed library object whose retrieval failed.
- The class can occur in an assertion without specifying the identity of a particular reaction partner or its role in every organism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T025908Z-chemical-entity-and-role
kind: record
repository: culturebotai/TraitMech
title: What a chemical entity contributes to a metabolic assertion
started_at: '2026-12-16T18:31:00Z'
finished_at: '2026-12-17T02:59:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The molecular entity class is included in the broader chemical class. A molecule
  may participate in a metabolic process. This does not assign a substrate role or
  a particular metabolic capacity to every chemical.
source:
  git_revision: 05865c7e8029bb7021dc3c20dfd7799ec86b2f72
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
    sha256: 1181020d333b15463dc69dc742ee577cfd11c1812d2f369b0ff8f1af143612fe
    role: context
  - path: app/dashboard/priority.json
    sha256: a7ddd6cc244d70fdd84a4920fc51bb84a5be2aa39dc57350be1315323cee4cd0
    role: context
  - path: app/discussions/data.js
    sha256: d9cd8c894536d056239caa2d3cd26ea016edc96be904bbd934ec0e3f42c03922
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/upper/chemical_entity.yaml
    sha256: 446ee788ebfc1090e63cdc8402a269ac60b90d947861b849106cf9b6849ecb25
    role: target
  - path: data/traits/upper/enzyme.yaml
    sha256: 659608c53aecc7558ea414ff4ded5f0c3ffecf50bc208c48b6791c78eb5721f7
    role: context
  - path: data/traits/upper/material_entity.yaml
    sha256: 6c114247286bbfe64a3f8dd97dcd70f4363ef54adcc11c356530142a0e26686e
    role: context
  - path: data/traits/upper/microbe.yaml
    sha256: b4e181e566bb10d20fcb859381af5f68298572e60cf06d79f485b85940bb6a62
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/chemical_entity/2026-12-17T015318Z-codex-80de31.yaml
    sha256: 87af52f8c97d696737ccc43040fc44470298f3390656cde589fe532c3c0c48ff
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: fe8acf8d6a46266b0667bceac588561d1f0ef3804d9295d3a687555a4041ef45
    role: context
  - path: pages/category/physiology.html
    sha256: 3a44052a328e92892f58e6af1a20463edf969a094701f17465d112bf49228320
    role: context
  - path: pages/data/traits.json
    sha256: 51fae734b9eec57cefa58f6f576c4509ec99fb1254e4d9cc23838271f71237bb
    role: context
  - path: pages/traits/upper/chemical_entity.html
    sha256: e4ed84fbf3447a618fdbd4c8ab0c8e4e2f0ea82ffd73a7ac6a9712cfc30ab41a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 08c94cde6f1b17d43d8775791f56a1a37cdb05a42fb28feaddf9e286db639ecc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ebd7f002e9d954fc465f64192a69b2ef90a46726046ce640a3555043949276f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 42dde0d48cdb6cd20d72efbe09a7a81022554d88bf15e0674f10ca7b43bca95f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 30ddf82c153c88725b2a710703a68c640bf1c7ca903262bade695e3155e805d2
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e2581d27536e0630e8cd91273fe7f7ba53999fb6cea52f76000384c22f212fa9
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6f4dec928f80d18c256f02c365f832eda38a38642c69258321820fdb102a6529
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f01475804fe8d10545d0400d4aab3e5037def0cfe424b85a55fc6d38dfaf7dc3
    role: context
  - path: research/chemical_entity-causal-research-2026-12-17.md
    sha256: 75fb691bf0f7dc1e4983f2a6f94719b2a1e3ee000ed5a5f50f1f8953dd619e95
    role: context
  - path: research/chemical_entity-causal-sources-2026-12-17.json
    sha256: df021eae9d421b509da22d6b3e536542ba519b8588c325e27b14db4ba20ca422
    role: context
  - path: research/traits/environment/aerobic-deep-research-falcon.md
    sha256: 21a412b2e75d51fa1fd36e2ca20c2358bf95232bf8431c10ff22185f8ffbbfbc
    role: context
  - path: research/traits/environment/aerobic-edison-literature-meta.yaml
    sha256: d5de366248da3237e4cb85e9aab0a3919f4a03436e224ac08526a4d59c97384b
    role: context
  - path: research/traits/environment/anaerobic-deep-research-falcon.md
    sha256: 88d19a671c32cb835159227abc0f17de7a8c531be56afa45717d35f79012fdea
    role: context
  - path: research/traits/environment/facultatively_aerobic-deep-research-falcon.md
    sha256: 47b1718ab68925a26210ba01a3016f36b15ae6fa60d6f818d635bc14b532387a
    role: context
  - path: research/traits/environment/oxygen_preference-deep-research-falcon.md
    sha256: 7652f996d6e0d4e3df5588844ec6858738265684d5ac3024a95b820d595c524a
    role: context
  - path: research/traits/upper/material_entity-deep-research-falcon.md
    sha256: f7389b15e1f468504adec828b586473a199722b78cb1c74c9779e6611db7ba82
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
- kind: maintained
  path: data/traits/upper/chemical_entity.yaml
  target_id: METPO:1000526
  label: chemical entity
  ownership_note: Check the material class of chemical participants independently
    of their roles in microbial metabolism.
scope:
  description: Definition and source, parent and term identity, every class relationship
    and excerpt, curation history and regenerated pages.
  selection: The review covers the entire record and the scope of its ontology and
    biological evidence.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000526
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The review makes no assertion about a specific metabolic reaction, phenotype
      or organism.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000526
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000526
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000526
  command: uv run --offline python .temp/causal-20261210/inspect_upperclasses_final_v1.py
    upperclasses v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000526
  command: uv run --offline python .temp/causal-20261210/verify_upperclasses_products_v2.py
    upperclasses v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 2 retained files and 7 excerpt occurrences for
    this record.
  target_ids:
  - METPO:1000526
  command: uv run --offline python .temp/causal-20261210/verify_upperclasses_material_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - METPO:1000526
  command: uv run --offline python .temp/causal-20261210/check_upperclasses_candidates_v1.py
    upperclasses check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 absent from abstracts. The abstract check covers DOI excerpts only. Ontology
    annotations and class links were checked against the pinned releases. Text absent
    from an abstract was checked in its originating source.
  target_ids:
  - METPO:1000526
  command: just verify-snippets --record .temp/causal-20261210/upperchem-record-draft.yaml
    --out .temp/causal-20261210/upperchem-live-snippets.tsv --delay 100
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1093/nar/gkv1031
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4702775/fullTextXML
    — Abstract
  accessed_at: '2026-12-17T01:48:17.829733Z'
  support: supports
  summary: The collection includes metabolites from E. coli and yeast.
  snapshot_sha256: b58e1735b07183acda3e1a5e92da77ea08f8838c8e284bb3c561092341d40627
- evidence_id: source-2
  kind: authority
  reference: source:ols:chebi-24431
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_24431
    — iri, obo_id, label and is_obsolete
  accessed_at: '2026-12-17T01:48:17.829733Z'
  support: supports
  summary: The current response identifies chemical entity as CHEBI:24431 and marks
    it active.
  snapshot_sha256: 5e271ac261a7b2cedec5e4c51b84e190e71d053aebe0e3073c43a35579bbe5be
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — [['METPO:2000001', 'domain', 'METPO:1000525'], ['METPO:2000001',
    'range', 'METPO:1000526'], ['METPO:2000006', 'subPropertyOf', 'METPO:2000001'],
    ['METPO:2000009', 'subPropertyOf', 'METPO:2000001'], ['METPO:1000526', 'subClassOf',
    'METPO:1000186']]
  accessed_at: '2026-12-17T01:48:17.829733Z'
  support: supports
  summary: The asserted hierarchy establishes the material parent and the organism
    relations used to place this term.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0008152
  accessed_at: '2026-12-17T01:48:17.829733Z'
  support: supports
  summary: The pinned process or function terms distinguish what happens from the
    entity involved.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-chebi
  kind: authority
  reference: CHEBI 254
  locator: chebi.obo — ['CHEBI:23367', 'is_a', 'CHEBI:24431']
  accessed_at: '2026-12-17T01:48:17.829733Z'
  support: supports
  summary: The release confirms the chemical entity definition and its relationship
    to molecular entity.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: meaning
  area: identity
  topic: Scope of the class
  outcome: supported
  summary: The OLS definition agrees with the pinned ChEBI release and covers the
    same material scope as METPO.
  target_ids:
  - METPO:1000526
  evidence_ids:
  - source-2
  - release-metpo
  - release-go
  - release-chebi
- assessment_id: sources
  area: evidence
  topic: Corrected definition source
  outcome: supported
  summary: The class definition comes from the ontology. The release article supplies
    the distinction between an entity and a role.
  target_ids:
  - METPO:1000526
  evidence_ids:
  - source-2
  - source-1
- assessment_id: function
  area: graph
  topic: Metabolic participation
  outcome: supported
  summary: The graph allows a molecule to participate in metabolism without assigning
    that role universally.
  target_ids:
  - METPO:1000526
  evidence_ids:
  - source-1
  - release-metpo
  - release-go
  - release-chebi
- assessment_id: parent
  area: grounding
  topic: Hierarchy and inherited range
  outcome: supported
  summary: The pinned ChEBI hierarchy places molecular entity under chemical entity.
    The METPO hierarchy separately supplies the material parent and the range of chemical
    interactions.
  target_ids:
  - METPO:1000526
  evidence_ids:
  - source-2
  - source-1
  - release-metpo
  - release-go
  - release-chebi
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 7 excerpt occurrences matched the retained sources. The manifest covers
    2 external files and 3 pinned ontology releases. The external file counts are
    2 awaiting receipt verification. Each record has its own event history and a linked
    source revision. The check compared generated pages and search entries with the
    written records.
  target_ids:
  - METPO:1000526
  evidence_ids:
  - source-1
  - source-2
  - release-metpo
  - release-go
  - release-chebi
findings: []
actions: []
links:
- research/chemical_entity-causal-sources-2026-12-17.json
- research/chemical_entity-causal-research-2026-12-17.md
- history/records/chemical_entity/2026-12-17T015318Z-codex-80de31.yaml
limitations:
- The paper was checked in a distinct Europe PMC XML representation. The digest differed
  from a listed library object whose retrieval failed.
- The class can occur in an assertion without specifying the identity of a particular
  reaction partner or its role in every organism.
tags:
- microbiology
- microbial-ontology
- chemical_entity
- definition-evidence
```
