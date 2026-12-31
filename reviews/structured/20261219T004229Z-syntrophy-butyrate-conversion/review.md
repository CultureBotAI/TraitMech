# The butyrate conversion in the syntrophy graph

- Review: 20261219T004229Z-syntrophy-butyrate-conversion
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T23:54:14Z
- Finished UTC: 2026-12-19T00:42:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The existing conversion from butyrate to butyryl-CoA now carries RO:0001001. The mapping, reaction evidence and regenerated graph agree.

## Scope And Provenance

One relation identifier in the syntrophic butyrate oxidation example.

Selection: The repository grounding check flagged a chemical conversion lacking its identifier.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b098841bbba04f5e79c8035c5e6c583f9cc3e076.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1002006 | data/traits/metabolism/syntrophy.yaml | maintained | Syntrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1002006 | The maintained check or regeneration completed successfully. |
| qc | passed | True | METPO:1002006 | Full QC passed at the source commit. |
| mapping-change | passed | True | METPO:1002006 | The mapping applies once to the original record. Repeating it on the corrected graph assigns no additional identifiers. |
| products | passed | True | METPO:1002006 | The rendered graph carries the identifier. The exactness table gains one use of the mapped relation. The other records remain unchanged. |
| committed-inputs | passed | True | METPO:1002006 | The inspected files match the source commit. |

## Scientific And Domain Assessments

### Follow the four-carbon group during activation

graph: supported. Targets: METPO:1002006.

The butyrate carbon skeleton is retained in the butyryl group of butyryl-CoA. The existing substrate-to-product direction is appropriate for this relation. The edge describes one material contribution to the product. It does not represent the full stoichiometry.

### Apply the mapped relation between two chemical entities

grounding: supported. Targets: METPO:1002006.

Both nodes are chemicals. The mapped relation describes a transformation of material. The enzyme is not the subject of this edge.

### Keep the prior evidence and scientific assessment intact

provenance: supported. Targets: METPO:1002006.

Removing the new identifier and the appended curation event reproduces the complete prior record. Its evidence, protein example, graph structure and definition are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| mapping | mappings/predicate_grounding.tsv; Row for derives into, with chemical subject and object | supports | The mapping assigns RO:0001001 when both endpoints denote chemical entities. |
| substrate | DOI:10.1371/journal.pone.0056905; Full article, paragraph on butyrate activation by a CoA transferase | supports | The source describes activation of butyrate by a CoA transferase in the pathway for butyrate oxidation. |
| prior | reviews/structured/20261218T071247Z-product-removal-and-syntrophic-butyrate-oxidation/review.yaml; Reviewed syntrophy graph before the identifier change | supports | The earlier review covers the surrounding mechanism. Its source commit retains the original predicate label and both endpoints. |

## Limits And Additional Notes

- The relation traces a material contribution. It leaves the donor of CoA and the other product unspecified.
- This review concerns one relation. The previous scientific review remains the basis for the other edges.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T004229Z-syntrophy-butyrate-conversion
kind: record
repository: culturebotai/TraitMech
title: The butyrate conversion in the syntrophy graph
started_at: '2026-12-18T23:54:14Z'
finished_at: '2026-12-19T00:42:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author checked this correction. No independent sign-off
    is claimed.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The existing conversion from butyrate to butyryl-CoA now carries RO:0001001.
  The mapping, reaction evidence and regenerated graph agree.
source:
  git_revision: b098841bbba04f5e79c8035c5e6c583f9cc3e076
  state: git_commit
  inputs:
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
    sha256: d4c0a08015d7d7c93bad8473a2b1b30abe521e213b6478e3142e7375814f00fb
    role: context
  - path: app/dashboard/priority.json
    sha256: d81859765e937960688a1800a49e0d3ce0b63fd1c58d15c83022bdd16c931ced
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: data/traits/metabolism/syntrophy.yaml
    sha256: e35c05dad4f79abb65e58d73dc8a0195e227c758e49b157c007bf8ffc5b03dc8
    role: target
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
  - path: history/records/syntrophy/2026-12-18T055301Z-codex-3026ca.yaml
    sha256: 0ac6a79f4fa79e05f76c2fe4c585bb2aa255ee6e569ad164c8f64bde810ca5ba
    role: context
  - path: history/records/syntrophy/2026-12-18T235509Z-codex-814e15.yaml
    sha256: 8e5f9717621d7eff1adfb6f2409aa9fa87303cb840736a2dee2063c51c377979
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a6dafcff24a4717492553045c93e9a9c1d0fe9d1e1f08fe5b0c9db9320d769ce
    role: context
  - path: pages/category/metabolism.html
    sha256: 825e98729287c76e02b2093bf77153ea340eaaaee35435b8a35cefd315062f79
    role: context
  - path: pages/data/traits.json
    sha256: ebfd237f1ee444fbfef2d406c8029df518cfd9c7fb8c38764731afcd4dba9f08
    role: context
  - path: pages/traits/metabolism/syntrophy.html
    sha256: 2b33da771bace33ae76c1fe4dbdaa3b26693ee23a02400abf42fd2b69dcf1d1a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 7e03cdd0003b693407bd5336e50dd3749022c253b08e0246c699b6a78d300fc2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f7baaa3a36351f5ffb900a187776f0e1975446498ce30f2130b9645604261545
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 926106b8d007e7c5f9f4471f4a43d9ba096df9e9d9f35c105e2d99fe77527d2e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 71f4722ae145cc22a947b2b6ef0bf0fac9929c8a0170ef85382c7eeb6e2751b5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 75f16a05bd3605efc4894c7da93fe8576b362438dc60c63f1ae0d46a45ce9495
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/syntrophy-causal-research-2026-12-18.md
    sha256: 86220ced61674dc9949c523c35a84269e3423a2b5f9cb2acae509b4f8c85ca5f
    role: context
  - path: research/syntrophy-causal-sources-2026-12-18.json
    sha256: feb7cfaee2a5359182c70aafdd75652ea92c0632f798f806c514226f889e9e28
    role: context
  - path: reviews/structured/20261218T071247Z-product-removal-and-syntrophic-butyrate-oxidation/review.md
    sha256: 0036c46e3d2a53145b50760ce5d21bdfdbfa134d7e67d92786b2e8df753aa534
    role: context
  - path: reviews/structured/20261218T071247Z-product-removal-and-syntrophic-butyrate-oxidation/review.yaml
    sha256: 7960c4e71eaaa103d406333fee269bc3ec06c0987e2ee71e98d15d9e9fbbb008
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/metabolism/syntrophy.yaml
  target_id: METPO:1002006
  label: Syntrophy
  ownership_note: Check the identifier for the existing butyrate conversion and preserve
    its evidence and chemical endpoints.
scope:
  description: One relation identifier in the syntrophic butyrate oxidation example.
  selection: The repository grounding check flagged a chemical conversion lacking
    its identifier.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1002006
  exclusions:
  - target: Other reactions and the partner organism
    reason: Those claims are unchanged and remain covered by the earlier review.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - METPO:1002006
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - METPO:1002006
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: mapping-change
  name: mapping-change
  status: passed
  required: true
  summary: The mapping applies once to the original record. Repeating it on the corrected
    graph assigns no additional identifiers.
  target_ids:
  - METPO:1002006
  command: uv run --offline python .temp/causal-20261210/verify_linkbutyrate_mapping_v169.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered graph carries the identifier. The exactness table gains one
    use of the mapped relation. The other records remain unchanged.
  target_ids:
  - METPO:1002006
  command: uv run --offline python .temp/causal-20261210/verify_syntrophygrounding_products_v1.py
    syntrophygrounding v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - METPO:1002006
  command: uv run --offline python .temp/causal-20261210/inspect_syntrophygrounding_final_v1.py
    syntrophygrounding v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: mapping
  kind: authority
  reference: mappings/predicate_grounding.tsv
  locator: Row for derives into, with chemical subject and object
  accessed_at: '2026-12-18T23:54:14Z'
  support: supports
  summary: The mapping assigns RO:0001001 when both endpoints denote chemical entities.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: substrate
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0056905
  locator: Full article, paragraph on butyrate activation by a CoA transferase
  accessed_at: '2026-12-18T23:54:14Z'
  support: supports
  summary: The source describes activation of butyrate by a CoA transferase in the
    pathway for butyrate oxidation.
  snapshot_sha256: 06b04fcdb304ac5fed31a21bdbad880590ab4450c2611201041a6b0c9ea25515
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T071247Z-product-removal-and-syntrophic-butyrate-oxidation/review.yaml
  locator: Reviewed syntrophy graph before the identifier change
  accessed_at: '2026-12-18T23:54:14Z'
  support: supports
  summary: The earlier review covers the surrounding mechanism. Its source commit
    retains the original predicate label and both endpoints.
  snapshot_sha256: 7960c4e71eaaa103d406333fee269bc3ec06c0987e2ee71e98d15d9e9fbbb008
assessments:
- assessment_id: direction
  area: graph
  topic: Follow the four-carbon group during activation
  outcome: supported
  summary: The butyrate carbon skeleton is retained in the butyryl group of butyryl-CoA.
    The existing substrate-to-product direction is appropriate for this relation.
    The edge describes one material contribution to the product. It does not represent
    the full stoichiometry.
  target_ids:
  - METPO:1002006
  evidence_ids:
  - substrate
  - prior
- assessment_id: mapping-scope
  area: grounding
  topic: Apply the mapped relation between two chemical entities
  outcome: supported
  summary: Both nodes are chemicals. The mapped relation describes a transformation
    of material. The enzyme is not the subject of this edge.
  target_ids:
  - METPO:1002006
  evidence_ids:
  - mapping
  - substrate
- assessment_id: scope
  area: provenance
  topic: Keep the prior evidence and scientific assessment intact
  outcome: supported
  summary: Removing the new identifier and the appended curation event reproduces
    the complete prior record. Its evidence, protein example, graph structure and
    definition are unchanged.
  target_ids:
  - METPO:1002006
  evidence_ids:
  - prior
  - mapping
findings: []
actions: []
links:
- research/syntrophy-causal-sources-2026-12-18.json
- reviews/structured/20261218T071247Z-product-removal-and-syntrophic-butyrate-oxidation/review.yaml
- history/records/syntrophy/2026-12-18T235509Z-codex-814e15.yaml
- mappings/predicate_grounding.tsv
limitations:
- The relation traces a material contribution. It leaves the donor of CoA and the
  other product unspecified.
- This review concerns one relation. The previous scientific review remains the basis
  for the other edges.
tags:
- microbiology
- syntrophy
- grounding
```
