# Silica amount and valve bridges in Thalassiosira pseudonana

- Review: 20261219T164529Z-diatom-frustule-silica-and-valve-bridges
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T15:44:03Z
- Finished UTC: 2026-12-19T16:45:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The article and source measurements support a contribution of Sin1 to silica deposition and bridge formation. The raw per-cell measurements resolve a discrepancy in the worksheet densities. The bridge counts do not identify a direct molecular mechanism.

## Scope And Provenance

Review all four graph edges and their citations. Recalculate the published per-cell silica summaries, area-normalized densities and valve bridge medians.

Selection: The prior assessment left the source workbooks unchecked. The earlier edge cited a general conclusion about silica deposition.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 27410eec9dae5412ecc6d44e04725bd86e24f4f1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000691 | data/traits/physiology/diatom_frustule_production.yaml | maintained | diatom frustule production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000691 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000691 | All nine quotations matched their source XML. The group means, standard deviations and bridge medians agreed with the paper. Independent division using the correct group means reproduced the four published wall densities. |
| candidate | passed | True | traitmech:000691 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000691 | The rendered evidence matches the record. The protein identities, ontology mappings and all other search entries are unchanged. |
| committed-inputs | passed | True | traitmech:000691 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000691 | Three passages matched Europe PMC abstracts. All six other quotations matched the full text. |

## Scientific And Domain Assessments

### Frustule production

identity: supported. Targets: traitmech:000691.

The trait concerns new siliceous wall elements. An inherited valve or a separate silica scale would not demonstrate this process.

### How much silica remains?

graph: supported. Targets: traitmech:000691.

The three lines retained about 65 to 68 percent of the wild-type mean per cell. This supports a contribution to deposition. It leaves both the rate and the molecular step open.

### What changes in the valve?

graph: supported. Targets: traitmech:000691.

Short bridges join the ribs of the valve. The medians from 20 valves per group fall from 10.6 per square micrometre in the wild type to 0.9, 2.6 and 0.8 in the three lines. The observations support a contribution to bridge formation without distinguishing a direct patterning role from the effect of less silica.

### Reconcile the density figures

evidence: supported. Targets: traitmech:000691.

W99, AG99 and AQ99 all contain 110.7. Their calculated densities exceed the wild-type value. Dividing each group mean by its own area reproduces the lower published values of 0.56, 0.61 and 0.65 fmol Si per square micrometre. The graph excludes the inconsistent worksheet results.

### What is the unit of observation?

evidence: supported. Targets: traitmech:000691.

The number of TEM images describes sampled valves. The authors excluded images with overlying girdle bands and explicitly described the comparison as unreplicated. The analysis makes no claim about independent cultures from these counts.

### How specific are the graph nodes?

grounding: supported. Targets: traitmech:000691.

The original protein example remains attached to the generic Sin1 node. The new process names a particular feature of a valve. The GO comparison supports a descriptive label pending an exact match.

### Which evidence was checked again?

provenance: supported. Targets: traitmech:000691.

The original XML files and the supplementary archive match the registered objects. The two source workbooks reproduce the per-cell and image summaries. The discrepancy in the derived densities is documented separately.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| gorlich2019xml | doi:10.1038/s42003-019-0436-0; https://doi.org/10.1038/s42003-019-0436-0 — Results, Table 1 and Figures 2 and 3a | supports | All three lines retained substantial silica. Valve bridge density was lower in each of the three lines than in the wild type. |
| gorlichassets | source:pmc:PMC6599040:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6599040/supplementaryFiles — Supplementary Data 1 B3:E22 and Data 5 C3:F8, rows 97–101. Supplementary Table 2. Reporting summary, page 2. | supports | The worksheet repeats the wild-type amount in three knockout columns. Group-specific amounts reproduce the densities in the supplementary table. The authors report that counting the bridges was not replicated. |
| bedoshvili2018abstract | doi:10.1007/s00709-017-1199-4; https://doi.org/10.1007/s00709-017-1199-4 — Abstract, frustule morphogenesis | supports | The definition concerns the formation of a wall. Possession of an older valve alone would not establish production. |
| aram2024xml | doi:10.1038/s41467-024-52211-x; https://doi.org/10.1038/s41467-024-52211-x — Description of cell wall elements | supports | Valves and girdle bands are distinct parts of the cell wall. Their presence need not indicate simultaneous synthesis. |
| kotzsch2017xml | doi:10.1186/s12915-017-0400-8; https://doi.org/10.1186/s12915-017-0400-8 — Accession statement and description of developing valves in sibling cells | supports | The article identifies the reference protein and provides direct evidence of new valve deposition in the represented diatom. |
| earlier | reviews/structured/20261216T031244Z-diatom-frustule-sin1/review.yaml; Earlier review of the protein identity and imaging evidence | supports | The earlier review recorded an outstanding check of the source workbooks. The present review preserves the protein identity and checks the silica and cross-connection measurements. |
| go | Gene Ontology; Pinned GO labels and synonyms searched for frustule formation, diatom valve bridges and silicification | supports | The comparison did not establish a GO class with the exact meaning of silica bridge formation between valve ribs. |

## Limits And Additional Notes

- The measurements establish endpoint differences. They do not resolve whether Sin1 directly controls the positions of the bridges or whether the structural difference follows from lower overall deposition.
- Individual images and worksheet entries cannot be counted as independent cultures. The comparison of bridge densities was not replicated.
- The analysis does not use the affected worksheet densities or their error estimates. It leaves the original supplement and prior assessments unchanged.
- The previously reviewed protein example is unchanged. See the earlier assessment for sequence provenance and the limits of that comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T164529Z-diatom-frustule-silica-and-valve-bridges
kind: record
repository: culturebotai/TraitMech
title: Silica amount and valve bridges in Thalassiosira pseudonana
started_at: '2026-12-19T15:44:03Z'
finished_at: '2026-12-19T16:45:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator independently recalculated the published summaries.
    No separate scientific reviewer signed off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The article and source measurements support a contribution of Sin1 to silica
  deposition and bridge formation. The raw per-cell measurements resolve a discrepancy
  in the worksheet densities. The bridge counts do not identify a direct molecular
  mechanism.
source:
  git_revision: 27410eec9dae5412ecc6d44e04725bd86e24f4f1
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: c5de892315522f4dea85f1f1843be9191be70bfa508e5c7eef2799c92a27ce81
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: data/traits/physiology/diatom_frustule_production.yaml
    sha256: 10015519230a106777c26fd9f16201eea0f97adf709a451a4a54ed06702a0f0e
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
  - path: history/records/diatom_frustule_production/2026-12-19T154453Z-codex-ce5f3d.yaml
    sha256: b39610b4d649da4f2199d67ee331565da6d3b6e15be059b5bf5313de550340c0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 72e02dd43841119579fa79ab951273064b9ab9a732d75332db49edb83c2dbb71
    role: context
  - path: pages/category/physiology.html
    sha256: 7f3423a6ff4e3ba653e9bdb4548feb2aa88714d8001dad71868d8801fea616c5
    role: context
  - path: pages/data/traits.json
    sha256: 1e14c6b6191cca3ba9b6a2a4d67e234e0cde75221c11474ba9502b4acb55fe8b
    role: context
  - path: pages/traits/physiology/diatom_frustule_production.html
    sha256: 922780503df6bba21f2d3e23bf396b0c7e9939f1a707e059fa977961362326a2
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bba9f2209f48417af917a3ed0b1d7a0a54a9b3f2e7d9aa905e607fc9681d6bc7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ccb190ed6a4123cf1c821699dcc5eaf44c770255daf164d2f8a550cd22c8778f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be2dffd4421fb2702338733aea2fe3f862d0f3dc55ea1fa6da056f08a8702e6f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f4bde5d906e985de7853ac7aa89a56d0b0f43418fea735b66f7a1a0902460dad
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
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
  - path: research/diatom_frustule_production-causal-research-2026-12-15.md
    sha256: 894224908df08b00e0a1fe1f2b306ca655650f19efd3522c0d4270585d8c3f88
    role: context
  - path: research/diatom_frustule_production-causal-research-2026-12-19.md
    sha256: 61a86109cb474473f5b5b2e6235eebe8e7c80cc9769ae5f13e08ac3af88ab632
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-15.json
    sha256: 9b4de683e76cb2e3667da561ac8cc46f7b143c03fd1bee6260d07f2360d6546f
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-19.json
    sha256: eac0f3636c22ac7554d1a47c3fd8cb03eafea08617436ff948715aa5b37f38b2
    role: context
  - path: reviews/structured/20261216T031244Z-diatom-frustule-sin1/review.yaml
    sha256: 5d62185de8c7fc0fb4a04ed74e8f1e12975ccda029988f0654b8b80e9ac9fd6a
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/diatom_frustule_production.yaml
  target_id: traitmech:000691
  label: diatom frustule production
  ownership_note: Recheck the silica measurements and the valve bridge comparison
    independently. Preserve the protein and the limits on direct mechanistic inference.
scope:
  description: Review all four graph edges and their citations. Recalculate the published
    per-cell silica summaries, area-normalized densities and valve bridge medians.
  selection: The prior assessment left the source workbooks unchecked. The earlier
    edge cited a general conclusion about silica deposition.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000691
  exclusions:
  - target: Mechanical tests, growth curves and protein localization images
    reason: The new calculations concern the silica and bridge measurements. Earlier
      assessments remain linked for these other results.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000691
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All nine quotations matched their source XML. The group means, standard
    deviations and bridge medians agreed with the paper. Independent division using
    the correct group means reproduced the four published wall densities.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/verify_valveribs_sources_v234.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/check_frustulestats_candidates_v234.py
    frustulestats check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered evidence matches the record. The protein identities, ontology
    mappings and all other search entries are unchanged.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/verify_frustulestats_products_v1.py
    frustulestats v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/inspect_frustulestats_final_v1.py
    frustulestats v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Three passages matched Europe PMC abstracts. All six other quotations matched
    the full text.
  target_ids:
  - traitmech:000691
  command: just verify-snippets --record .temp/causal-20261210/valveribs-record-draft.yaml
    --out .temp/causal-20261210/valveribs-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: gorlich2019xml
  kind: primary_source
  reference: doi:10.1038/s42003-019-0436-0
  locator: https://doi.org/10.1038/s42003-019-0436-0 — Results, Table 1 and Figures
    2 and 3a
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: All three lines retained substantial silica. Valve bridge density was lower
    in each of the three lines than in the wild type.
  snapshot_sha256: 4db334be9a7fba67544ac3eee445749af61a43cca99d2a8b6324e2029e845102
- evidence_id: gorlichassets
  kind: primary_source
  reference: source:pmc:PMC6599040:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6599040/supplementaryFiles
    — Supplementary Data 1 B3:E22 and Data 5 C3:F8, rows 97–101. Supplementary Table
    2. Reporting summary, page 2.
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: The worksheet repeats the wild-type amount in three knockout columns. Group-specific
    amounts reproduce the densities in the supplementary table. The authors report
    that counting the bridges was not replicated.
  snapshot_sha256: d0021e79e7fde0727d2021beef674c919cc0b01e65b761b2f965da425495de60
- evidence_id: bedoshvili2018abstract
  kind: primary_source
  reference: doi:10.1007/s00709-017-1199-4
  locator: https://doi.org/10.1007/s00709-017-1199-4 — Abstract, frustule morphogenesis
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: The definition concerns the formation of a wall. Possession of an older
    valve alone would not establish production.
  snapshot_sha256: d4e16cd71ecf5a8b0c2c2902d827ede8866a588a89e2b2b6ea39e361c0567bfe
- evidence_id: aram2024xml
  kind: primary_source
  reference: doi:10.1038/s41467-024-52211-x
  locator: https://doi.org/10.1038/s41467-024-52211-x — Description of cell wall elements
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: Valves and girdle bands are distinct parts of the cell wall. Their presence
    need not indicate simultaneous synthesis.
  snapshot_sha256: 7621599f1b24d49735667b034c7009199ba6f818871cee7d87de87544d4ac39d
- evidence_id: kotzsch2017xml
  kind: primary_source
  reference: doi:10.1186/s12915-017-0400-8
  locator: https://doi.org/10.1186/s12915-017-0400-8 — Accession statement and description
    of developing valves in sibling cells
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: The article identifies the reference protein and provides direct evidence
    of new valve deposition in the represented diatom.
  snapshot_sha256: 36d0860e50b9c8f0d9225ed617629c00071f481f28bda1afec3b675e8b4c6c06
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261216T031244Z-diatom-frustule-sin1/review.yaml
  locator: Earlier review of the protein identity and imaging evidence
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: The earlier review recorded an outstanding check of the source workbooks.
    The present review preserves the protein identity and checks the silica and cross-connection
    measurements.
  snapshot_sha256: 5d62185de8c7fc0fb4a04ed74e8f1e12975ccda029988f0654b8b80e9ac9fd6a
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: Pinned GO labels and synonyms searched for frustule formation, diatom valve
    bridges and silicification
  accessed_at: '2026-12-19T15:44:03Z'
  support: supports
  summary: The comparison did not establish a GO class with the exact meaning of silica
    bridge formation between valve ribs.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Frustule production
  outcome: supported
  summary: The trait concerns new siliceous wall elements. An inherited valve or a
    separate silica scale would not demonstrate this process.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - bedoshvili2018abstract
  - aram2024xml
  - kotzsch2017xml
- assessment_id: amount
  area: graph
  topic: How much silica remains?
  outcome: supported
  summary: The three lines retained about 65 to 68 percent of the wild-type mean per
    cell. This supports a contribution to deposition. It leaves both the rate and
    the molecular step open.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - gorlich2019xml
  - gorlichassets
- assessment_id: bridges
  area: graph
  topic: What changes in the valve?
  outcome: supported
  summary: Short bridges join the ribs of the valve. The medians from 20 valves per
    group fall from 10.6 per square micrometre in the wild type to 0.9, 2.6 and 0.8
    in the three lines. The observations support a contribution to bridge formation
    without distinguishing a direct patterning role from the effect of less silica.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - gorlich2019xml
  - gorlichassets
- assessment_id: area
  area: evidence
  topic: Reconcile the density figures
  outcome: supported
  summary: W99, AG99 and AQ99 all contain 110.7. Their calculated densities exceed
    the wild-type value. Dividing each group mean by its own area reproduces the lower
    published values of 0.56, 0.61 and 0.65 fmol Si per square micrometre. The graph
    excludes the inconsistent worksheet results.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - gorlichassets
  - gorlich2019xml
- assessment_id: nested
  area: evidence
  topic: What is the unit of observation?
  outcome: supported
  summary: The number of TEM images describes sampled valves. The authors excluded
    images with overlying girdle bands and explicitly described the comparison as
    unreplicated. The analysis makes no claim about independent cultures from these
    counts.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - gorlichassets
- assessment_id: identity-protein
  area: grounding
  topic: How specific are the graph nodes?
  outcome: supported
  summary: The original protein example remains attached to the generic Sin1 node.
    The new process names a particular feature of a valve. The GO comparison supports
    a descriptive label pending an exact match.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - kotzsch2017xml
  - earlier
  - go
- assessment_id: archive
  area: provenance
  topic: Which evidence was checked again?
  outcome: supported
  summary: The original XML files and the supplementary archive match the registered
    objects. The two source workbooks reproduce the per-cell and image summaries.
    The discrepancy in the derived densities is documented separately.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - earlier
  - gorlichassets
  - gorlich2019xml
findings: []
actions: []
links:
- research/diatom_frustule_production-causal-sources-2026-12-19.json
- research/diatom_frustule_production-causal-research-2026-12-19.md
- history/records/diatom_frustule_production/2026-12-19T154453Z-codex-ce5f3d.yaml
- research/diatom_frustule_production-causal-sources-2026-12-15.json
- reviews/structured/20261216T031244Z-diatom-frustule-sin1/review.yaml
limitations:
- The measurements establish endpoint differences. They do not resolve whether Sin1
  directly controls the positions of the bridges or whether the structural difference
  follows from lower overall deposition.
- Individual images and worksheet entries cannot be counted as independent cultures.
  The comparison of bridge densities was not replicated.
- The analysis does not use the affected worksheet densities or their error estimates.
  It leaves the original supplement and prior assessments unchanged.
- The previously reviewed protein example is unchanged. See the earlier assessment
  for sequence provenance and the limits of that comparison.
tags:
- microbiology
- diatoms
- biomineralization
```
