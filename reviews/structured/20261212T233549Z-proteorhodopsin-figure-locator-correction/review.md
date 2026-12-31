# Proteorhodopsin: correction of three evidence locators

- Review: 20261212T233549Z-proteorhodopsin-figure-locator-correction
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T22:51:29Z
- Finished UTC: 2026-12-12T23:35:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Correct source locators for retinal reconstitution, light-driven proton transport and vesicle potential. Verify that the three notes refer to the relevant original experiments while preserving all graph biology and historical review observations.

## Scope And Provenance

Three evidence notes at causal_graphs[0].edges[1,3,4].evidence[0], their original source figures and methods, exact record preservation and affected products.

Selection: A bounded follow-up to the retained full proteorhodopsin graph review.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5c9f412a57fc4fe4d19dc945a5330ddb40f1fd81.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000036 | data/traits/metabolism/proteorhodopsin_phototrophy.yaml | maintained | proteorhodopsin phototrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000036 | Maintained corpus validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000036 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000036 | Public corrective inputs match the exact committed blobs. |
| bounded-products | passed | True | traitmech:000036 | Only three evidence notes and one appended curation event differ; graph/search products match, unrelated records, mappings, protein audits and historical artifacts are preserved. |
| source-reuse | passed | True | traitmech:000036 | Original PDF, local content-addressed object and immutable library record match their retained hashes; three retained evidence snippets match the extracted text. Publication remains pending. |

## Scientific And Domain Assessments

### Retinal reconstitution and optical characterization

evidence: supported. Targets: traitmech:000036.

Edge 1 now directs readers to Figures 3–4 and Methods notes 17/20. Figure 3 documents retinal reconstitution, and Figure 4 distinguishes protein/retinal-dependent transport. The corrected note preserves the distinction between spectral support and unmeasured detailed residue assignments.

### Transport and motive-force assays

graph: supported. Targets: traitmech:000036.

Edges 3 and 4 correctly locate cellular acidification and vesicle TPP uptake in Figure 4A/B. Figure 5 concerns flash-photolysis kinetics, not these transport readouts. The function/process decomposition and conditional membrane-potential interpretation remain unchanged; no new independent measurement or complete PMF budget is inferred.

### Exact correction and retained historical context

provenance: supported. Targets: traitmech:000036.

The comparison restores the prior record exactly after reverting three notes and removing the appended event. Nodes, edges, evidence quotations, identities and examples are preserved. The original source manifest already distinguished Figures 4 and 5 correctly; it and the prior review remain immutable. Maintained products and full QC passed at the corrective source commit.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| beja2000 | doi:10.1126/science.289.5486.1902; Original PDF pages 3–4 (journal pages 1904–1905), Figures 3–5 and Methods notes 17/20; full PDF retained. | supports | Original PDF pages 3 and 4 re-inspected visually for Figures 3, 4 and 5 and Methods notes 17/20; full original PDF was inspected in the prior curation. No new reassessment of unchanged ATP, Blh or MED134 branches. |

## Limits And Additional Notes

- Library publication remains pending.
- Self-review; no independent scientific sign-off.
- Historical review and source artifacts remain immutable.
- Partial record scope: passing this bounded correction is not a new full-record scientific assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T233549Z-proteorhodopsin-figure-locator-correction
kind: record
repository: culturebotai/TraitMech
title: 'Proteorhodopsin: correction of three evidence locators'
started_at: '2026-12-12T22:51:29Z'
finished_at: '2026-12-12T23:35:49Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review of a bounded correction; no independent scientific
    sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Correct source locators for retinal reconstitution, light-driven proton transport
  and vesicle potential. Verify that the three notes refer to the relevant original
  experiments while preserving all graph biology and historical review observations.
source:
  git_revision: 5c9f412a57fc4fe4d19dc945a5330ddb40f1fd81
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
    sha256: 8ad8644a99c7b2e900b4b69ec321b0e152f38710309c251b9a71faedab9fa709
    role: context
  - path: app/dashboard/priority.json
    sha256: 3d9dcfccf9b8720393153a0091a611a3b488f8d81826da1b8d48b6c76328aea9
    role: context
  - path: app/discussions/data.js
    sha256: 47935d6b5a8b638c7f7180a051451396e1c4db838c8d5c6c0d49a9081c92a44f
    role: context
  - path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
    sha256: 1685341ab41ad76de53e3e43a2b9a54abe0835a2e50a44c459ba23ede660afd3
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
  - path: history/records/proteorhodopsin_phototrophy/2026-12-12T231237Z-codex-73e2e9.yaml
    sha256: dfc60a4a211f808c73b3503d4b2f37229e85343d2cf758dec8966ffad774cf7c
    role: context
  - path: pages/data/traits.json
    sha256: 8bd6aec6ce82ffa62ed7ce0061199c5070092d7f515a994eaa589a24cdb5bcd8
    role: context
  - path: pages/traits/metabolism/proteorhodopsin_phototrophy.html
    sha256: f2696c0a62f7ff3202fd18b191607cb6df01daf11e1cad96bda0a10c73e2f7c8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f3aa03d36b4ea8fd0bd4f2845c3c71435a91ffaae4b9e6bc34f2a86edb9a1f62
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: aa87f19e0475608dec4bf7c36aa3288c28e4e72a701714875549c1f933c75927
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: fcac38a1877bf8b6cd0191613cef2619a834eb84f87ab11ae9ad4003f2302274
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9fda5cf2bed387c57faa36ab90aa01061a296a5b7e6fc9250cc73eba22e3026b
    role: context
  - path: research/proteorhodopsin-figure-locators-2026-12-12.json
    sha256: 03e888cc41fac2ed978aff505914f4192db51b6317905e5f2df418d3f440d643
    role: context
  - path: research/proteorhodopsin-figure-locators-2026-12-12.md
    sha256: 1fdbf998acf6e2c3caeac5d8fa2971913e4d2752ad6fa6b5804ea3da60b9ab0a
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-research-2026-12-12.md
    sha256: 19fd73e9f7e7d5c2559ebf673112302de56b4ae765efd40d41f22e2052fb4f8b
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
    role: context
  - path: reviews/structured/20261212T143520Z-proteorhodopsin-energy-transduction/review.md
    sha256: 16da4acb6459bbf71b7fc391e597e8a7f9392b3217d2d31a9cbe26eabfb463b3
    role: context
  - path: reviews/structured/20261212T143520Z-proteorhodopsin-energy-transduction/review.yaml
    sha256: a94f78d950206d3824b6194529e053eb277a1797df7bf6b028a45685e32d4b6c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000036
  path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
  label: proteorhodopsin phototrophy
  kind: maintained
  ownership_note: Maintained evidence notes are the correction owner; identity and
    status are preserved.
scope:
  description: Three evidence notes at causal_graphs[0].edges[1,3,4].evidence[0],
    their original source figures and methods, exact record preservation and affected
    products.
  selection: A bounded follow-up to the retained full proteorhodopsin graph review.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000036
  exclusions:
  - target: Unchanged ATP, Blh and MED134 mechanism branches
    reason: Not newly reauthenticated in this correction; retain the prior full review
      and its source limitations.
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained corpus validation or regeneration completed successfully.
  target_ids:
  - traitmech:000036
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000036
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public corrective inputs match the exact committed blobs.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/inspect_prloc_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: bounded-products
  name: bounded-products
  status: passed
  required: true
  summary: Only three evidence notes and one appended curation event differ; graph/search
    products match, unrelated records, mappings, protein audits and historical artifacts
    are preserved.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/verify_prloc_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-reuse
  name: source-reuse
  status: passed
  required: true
  summary: Original PDF, local content-addressed object and immutable library record
    match their retained hashes; three retained evidence snippets match the extracted
    text. Publication remains pending.
  target_ids:
  - traitmech:000036
  command: uv run --offline python .temp/causal-20261210/prloc_lifecycle.py provenance
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: beja2000
  kind: primary_source
  reference: doi:10.1126/science.289.5486.1902
  locator: Original PDF pages 3–4 (journal pages 1904–1905), Figures 3–5 and Methods
    notes 17/20; full PDF retained.
  accessed_at: '2026-12-12T22:52:04Z'
  support: supports
  summary: Original PDF pages 3 and 4 re-inspected visually for Figures 3, 4 and 5
    and Methods notes 17/20; full original PDF was inspected in the prior curation.
    No new reassessment of unchanged ATP, Blh or MED134 branches.
  snapshot_sha256: a6c0a622bd0b97836b28a3c7cac914b05b3b4d5e9274f100c5c890a2d4d9986c
assessments:
- assessment_id: retinal-locator
  area: evidence
  topic: Retinal reconstitution and optical characterization
  outcome: supported
  summary: Edge 1 now directs readers to Figures 3–4 and Methods notes 17/20. Figure
    3 documents retinal reconstitution, and Figure 4 distinguishes protein/retinal-dependent
    transport. The corrected note preserves the distinction between spectral support
    and unmeasured detailed residue assignments.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - beja2000
- assessment_id: transport-locators
  area: graph
  topic: Transport and motive-force assays
  outcome: supported
  summary: Edges 3 and 4 correctly locate cellular acidification and vesicle TPP uptake
    in Figure 4A/B. Figure 5 concerns flash-photolysis kinetics, not these transport
    readouts. The function/process decomposition and conditional membrane-potential
    interpretation remain unchanged; no new independent measurement or complete PMF
    budget is inferred.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - beja2000
- assessment_id: bounded-preservation
  area: provenance
  topic: Exact correction and retained historical context
  outcome: supported
  summary: The comparison restores the prior record exactly after reverting three
    notes and removing the appended event. Nodes, edges, evidence quotations, identities
    and examples are preserved. The original source manifest already distinguished
    Figures 4 and 5 correctly; it and the prior review remain immutable. Maintained
    products and full QC passed at the corrective source commit.
  target_ids:
  - traitmech:000036
  evidence_ids:
  - beja2000
findings: []
actions: []
links:
- research/proteorhodopsin-figure-locators-2026-12-12.json
- research/proteorhodopsin-figure-locators-2026-12-12.md
- reviews/structured/20261212T143520Z-proteorhodopsin-energy-transduction/review.yaml
- research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
- history/records/proteorhodopsin_phototrophy/2026-12-12T231237Z-codex-73e2e9.yaml
limitations:
- Library publication remains pending.
- Self-review; no independent scientific sign-off.
- Historical review and source artifacts remain immutable.
- 'Partial record scope: passing this bounded correction is not a new full-record
  scientific assessment.'
tags:
- microbiology
- proteorhodopsin
- evidence-locators
- corrective-review
```
