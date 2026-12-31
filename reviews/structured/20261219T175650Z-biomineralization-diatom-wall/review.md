# Diatom frustule production as an example of microbial biomineralization

- Review: 20261219T175650Z-biomineralization-diatom-wall
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T16:54:17Z
- Finished UTC: 2026-12-19T17:56:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The measurements support a contribution of Sin1 to cellular silica in one diatom. The wall elements place the resulting phenotype under biomineralization. Other mineral examples support the broad definition without extending this protein claim.

## Scope And Provenance

Review the definition, other mineral examples, the contribution of Sin1, production of the frustule and the parent relation. Check each quotation and supporting measurements.

Selection: The prior assessment left two source workbooks unchecked and the graph did not name the narrower trait.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b1e2ce23763162988f10e118bd6d516479bb542d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000690 | data/traits/physiology/biomineralization.yaml | maintained | biomineralization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000690 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000690 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000690 | All ten quotations matched original PDFs or XML. The group means, standard deviations and bridge medians agreed with the paper. Independent division using the correct group means reproduced the four published wall densities. |
| candidate | passed | True | traitmech:000690 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000690 | The rendered evidence matches the record. The protein identities, ontology mappings and all other search entries are unchanged. |
| committed-inputs | passed | True | traitmech:000690 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000690 | Europe PMC matched four quotations, lacked five passages in the abstracts and could not resolve the definition paper. All six remaining passages match the original full texts. |

## Scientific And Domain Assessments

### Which observations qualify?

identity: supported. Targets: traitmech:000690.

The record requires the formation of a mineral phase. New silica in diatom walls, bacterial carbonate precipitation, calcitic coccoliths and newly made silica scales fit the definition. An attached particle or an inherited wall alone would not establish formation.

### How much silica remains?

graph: supported. Targets: traitmech:000690.

The three lines retained about 65 to 68 percent of the wild-type mean per cell. This supports a contribution of Sin1 to silica deposition. The rate and the molecular step remain open.

### What does the deposition produce?

graph: supported. Targets: traitmech:000690.

The cell forms valves and girdle bands from silica. The second edge therefore ends at production of a diatom frustule. The formation of a new valve in a sibling cell supplies direct evidence.

### Why is the last edge a classification?

graph: supported. Targets: traitmech:000690.

Formation of these silica elements meets the definition of biomineralization. The final edge does not imply a further biochemical event or assign Sin1 to other mineralizing organisms.

### Which densities agree with the source data?

evidence: supported. Targets: traitmech:000690.

W99, AG99 and AQ99 repeat the wild-type amount. Dividing each group mean by its own area gives 0.84, 0.56, 0.61 and 0.65 fmol Si per square micrometre, in agreement with Supplementary Table 2. The comparison of bridge counts is unreplicated.

### Where does the evidence apply?

grounding: supported. Targets: traitmech:000690.

The protein example remains specific to Thalassiosira pseudonana. The new trait node uses the identifier of the existing frustule record, whose parent is the focal trait.

### What was checked again?

provenance: supported. Targets: traitmech:000690.

The definition and other earlier quotations match the retained originals. The two new passages and the measurements are traceable to the registered articles and their supplementary archive.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| benzerara2011pdf | doi:10.1016/j.crte.2010.09.002; https://doi.org/10.1016/j.crte.2010.09.002 — Definition of microbial biomineralization | supports | The definition includes mineral formation mediated by microbes. |
| rodriguez2012pdf | doi:10.1128/AEM.07044-11; https://doi.org/10.1128/AEM.07044-11 — Bacterial precipitation of calcium carbonate | supports | The tested bacteria illustrate formation of another mineral. The diatom protein claim does not extend to them. |
| sviben2016xml | doi:10.1038/ncomms11228; https://doi.org/10.1038/ncomms11228 — Intracellular calcite formation | supports | Coccoliths illustrate formation of calcite in a unicellular alga. |
| nomura2016abstract | doi:10.1016/j.protis.2016.05.002; https://doi.org/10.1016/j.protis.2016.05.002 — Abstract, silica scales | supports | The abstract describes the formation of individual scales. A scale alone does not establish a diatom frustule. |
| gorlich2019xml | doi:10.1038/s42003-019-0436-0; https://doi.org/10.1038/s42003-019-0436-0 — Results, Table 1 and Figures 2 and 3a | supports | All three lines retained substantial silica. The measurements identify a contribution to silica accumulation. |
| kotzsch2017xml | doi:10.1186/s12915-017-0400-8; https://doi.org/10.1186/s12915-017-0400-8 — Background on mineralized wall elements, accession statement and formation of new valves | supports | The cell deposits new silica in the structures that constitute its wall. The protein example concerns this diatom. |
| gorlichassets | source:pmc:PMC6599040:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6599040/supplementaryFiles — Supplementary Data 1 B3:E22 and Data 5 C3:F8, rows 97–101. Supplementary Table 2. Reporting summary, page 2. | supports | The three columns repeat the wild-type amount. Group means reproduce the published density values. The authors did not replicate the image comparison. |
| earlier | reviews/structured/20261216T052638Z-microbial-biomineralization-sin1/review.yaml; Earlier review of the definition, protein evidence and scope | supports | The initial assessment documented residual silica and the limits of the protein example. The original measurements are checked here. |
| child | data/traits/physiology/diatom_frustule_production.yaml; identifier, label and parent_traits | supports | The existing record explicitly places diatom frustule production under biomineralization. |

## Limits And Additional Notes

- The direct evidence for the protein contribution concerns T. pseudonana. The is a edge classifies this phenotype. It does not transfer the protein mechanism to other examples.
- A per-cell total cannot identify a deposition rate. The source data do not distinguish a direct effect on bridge formation from the effect of lower overall deposition.
- The worksheet densities using the repeated wild-type numerator and their error estimates are excluded. The authors describe the bridge counts as unreplicated.
- The older review covers the retained protein evidence. No additional protein or sequence claims are made here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T175650Z-biomineralization-diatom-wall
kind: record
repository: culturebotai/TraitMech
title: Diatom frustule production as an example of microbial biomineralization
started_at: '2026-12-19T16:54:17Z'
finished_at: '2026-12-19T17:56:50Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original files and calculations. No
    separate scientific reviewer signed off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The measurements support a contribution of Sin1 to cellular silica in one
  diatom. The wall elements place the resulting phenotype under biomineralization.
  Other mineral examples support the broad definition without extending this protein
  claim.
source:
  git_revision: b1e2ce23763162988f10e118bd6d516479bb542d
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
    sha256: 8b267841ba70323026aabd153b5a5c7793b4482fa38c4ee2d60183919fea6546
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: data/traits/physiology/biomineralization.yaml
    sha256: 6860ad8d4ea9635bc5fd9d7bcc2090c5903c0a46c2bce0db18fa358dccf4f55d
    role: target
  - path: data/traits/physiology/diatom_frustule_production.yaml
    sha256: 10015519230a106777c26fd9f16201eea0f97adf709a451a4a54ed06702a0f0e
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
  - path: history/records/biomineralization/2026-12-19T165457Z-codex-bd0e21.yaml
    sha256: 52566f7b43acf176e645d65a4a0956e0bd921201c15393c46f1c981a5daf552c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: ee02dd4c46a80757f5cd57ca90f8757b890c84832a9d29b99b64521b2ef93ebb
    role: context
  - path: pages/category/physiology.html
    sha256: 88582c0cd3e2612ff7026ab54d2add9d7adb471b11e49ed66f30bdf6b79882b8
    role: context
  - path: pages/data/traits.json
    sha256: f6149d7d0b0e1105bb5296834163b6ed3ce02b17173aef6d204a7715fdfe31b5
    role: context
  - path: pages/traits/physiology/biomineralization.html
    sha256: 9111323d6052168f72e8a2722a686e3e2e0020e8738ebb80d57a94635c73774a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 23ed7c246865310fd398e1e50422a7f1cbb297cad4431bd5be0e845e415ff44f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9e30ad114a7d67453e7fdb4410811c527166a65fa70795d647f92a7f7f17e7fa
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
  - path: research/biomineralization-causal-research-2026-12-15.md
    sha256: 8a988340b47c79bdd058e17d5d7dbb3b0b79ee95ab1350a809461d0f1f42e8a4
    role: context
  - path: research/biomineralization-causal-research-2026-12-19.md
    sha256: 37e39c055a6e32118ac5d967ff377c09785671ec495e5ba66e6e86f30352b48a
    role: context
  - path: research/biomineralization-causal-sources-2026-12-15.json
    sha256: 433e80a3366c62237aa39bfdac07453712a3e8d6ce38661ef2a222d5322b8882
    role: context
  - path: research/biomineralization-causal-sources-2026-12-19.json
    sha256: 49e5778f94e25b3e12b8159efe224c9f0f19d3b8936dff7e16f055efe71f3a92
    role: context
  - path: research/diatom_frustule_production-causal-research-2026-12-19.md
    sha256: 61a86109cb474473f5b5b2e6235eebe8e7c80cc9769ae5f13e08ac3af88ab632
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-19.json
    sha256: eac0f3636c22ac7554d1a47c3fd8cb03eafea08617436ff948715aa5b37f38b2
    role: context
  - path: reviews/structured/20261216T052638Z-microbial-biomineralization-sin1/review.yaml
    sha256: de1e021c3451902007604dc762dc1fe5b1b3e28416d359edee5247e51aad714a
    role: context
  - path: reviews/structured/20261219T164529Z-diatom-frustule-silica-and-valve-bridges/review.yaml
    sha256: 200b18872fc523606cd03ddb06e1a4fc8e8d9d700ae6d0f5f19594da24b355b4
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
  path: data/traits/physiology/biomineralization.yaml
  target_id: traitmech:000690
  label: biomineralization
  ownership_note: Confirm the diatom example and the distinction between forming a
    frustule and the broader mineralization phenotype. Reconcile the quantitative
    evidence with the child record.
scope:
  description: Review the definition, other mineral examples, the contribution of
    Sin1, production of the frustule and the parent relation. Check each quotation
    and supporting measurements.
  selection: The prior assessment left two source workbooks unchecked and the graph
    did not name the narrower trait.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000690
  exclusions:
  - target: New protein assignments in other lineages
    reason: The other mineral examples document the scope of the definition. They
      require separate evidence for molecular mechanisms.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000690
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All ten quotations matched original PDFs or XML. The group means, standard
    deviations and bridge medians agreed with the paper. Independent division using
    the correct group means reproduced the four published wall densities.
  target_ids:
  - traitmech:000690
  command: uv run --offline python .temp/causal-20261210/verify_mineralroute_sources_v235.py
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
  - traitmech:000690
  command: uv run --offline python .temp/causal-20261210/check_mineralbranch_candidates_v235.py
    mineralbranch check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered evidence matches the record. The protein identities, ontology
    mappings and all other search entries are unchanged.
  target_ids:
  - traitmech:000690
  command: uv run --offline python .temp/causal-20261210/verify_mineralbranch_products_v1.py
    mineralbranch v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000690
  command: uv run --offline python .temp/causal-20261210/inspect_mineralbranch_final_v1.py
    mineralbranch v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Europe PMC matched four quotations, lacked five passages in the abstracts
    and could not resolve the definition paper. All six remaining passages match the
    original full texts.
  target_ids:
  - traitmech:000690
  command: just verify-snippets --record .temp/causal-20261210/mineralroute-record-draft.yaml
    --out .temp/causal-20261210/mineralroute-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: benzerara2011pdf
  kind: authority
  reference: doi:10.1016/j.crte.2010.09.002
  locator: https://doi.org/10.1016/j.crte.2010.09.002 — Definition of microbial biomineralization
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The definition includes mineral formation mediated by microbes.
  snapshot_sha256: a960dc4a0125f849f57a1a7bb66fd6e015a1d35686791dd5084665fb4b31175c
- evidence_id: rodriguez2012pdf
  kind: primary_source
  reference: doi:10.1128/AEM.07044-11
  locator: https://doi.org/10.1128/AEM.07044-11 — Bacterial precipitation of calcium
    carbonate
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The tested bacteria illustrate formation of another mineral. The diatom
    protein claim does not extend to them.
  snapshot_sha256: 86dd1e758d47629a59eb8b94b36ece35054f02470b5aab8798ab933a7ec431bc
- evidence_id: sviben2016xml
  kind: primary_source
  reference: doi:10.1038/ncomms11228
  locator: https://doi.org/10.1038/ncomms11228 — Intracellular calcite formation
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: Coccoliths illustrate formation of calcite in a unicellular alga.
  snapshot_sha256: 86aa41e328b3fc24b62eeb1a4ded969885426fb6adc2a794f7a809b95b58ccce
- evidence_id: nomura2016abstract
  kind: primary_source
  reference: doi:10.1016/j.protis.2016.05.002
  locator: https://doi.org/10.1016/j.protis.2016.05.002 — Abstract, silica scales
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The abstract describes the formation of individual scales. A scale alone
    does not establish a diatom frustule.
  snapshot_sha256: 0845209d109f7e29bc3bb780451c93eb4b6dfcd2af05e2cb921075ca1347ccda
- evidence_id: gorlich2019xml
  kind: primary_source
  reference: doi:10.1038/s42003-019-0436-0
  locator: https://doi.org/10.1038/s42003-019-0436-0 — Results, Table 1 and Figures
    2 and 3a
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: All three lines retained substantial silica. The measurements identify
    a contribution to silica accumulation.
  snapshot_sha256: 4db334be9a7fba67544ac3eee445749af61a43cca99d2a8b6324e2029e845102
- evidence_id: kotzsch2017xml
  kind: primary_source
  reference: doi:10.1186/s12915-017-0400-8
  locator: https://doi.org/10.1186/s12915-017-0400-8 — Background on mineralized wall
    elements, accession statement and formation of new valves
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The cell deposits new silica in the structures that constitute its wall.
    The protein example concerns this diatom.
  snapshot_sha256: 36d0860e50b9c8f0d9225ed617629c00071f481f28bda1afec3b675e8b4c6c06
- evidence_id: gorlichassets
  kind: primary_source
  reference: source:pmc:PMC6599040:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6599040/supplementaryFiles
    — Supplementary Data 1 B3:E22 and Data 5 C3:F8, rows 97–101. Supplementary Table
    2. Reporting summary, page 2.
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The three columns repeat the wild-type amount. Group means reproduce the
    published density values. The authors did not replicate the image comparison.
  snapshot_sha256: d0021e79e7fde0727d2021beef674c919cc0b01e65b761b2f965da425495de60
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261216T052638Z-microbial-biomineralization-sin1/review.yaml
  locator: Earlier review of the definition, protein evidence and scope
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The initial assessment documented residual silica and the limits of the
    protein example. The original measurements are checked here.
  snapshot_sha256: de1e021c3451902007604dc762dc1fe5b1b3e28416d359edee5247e51aad714a
- evidence_id: child
  kind: authority
  reference: data/traits/physiology/diatom_frustule_production.yaml
  locator: identifier, label and parent_traits
  accessed_at: '2026-12-19T16:54:17Z'
  support: supports
  summary: The existing record explicitly places diatom frustule production under
    biomineralization.
  snapshot_sha256: 10015519230a106777c26fd9f16201eea0f97adf709a451a4a54ed06702a0f0e
assessments:
- assessment_id: identity
  area: identity
  topic: Which observations qualify?
  outcome: supported
  summary: The record requires the formation of a mineral phase. New silica in diatom
    walls, bacterial carbonate precipitation, calcitic coccoliths and newly made silica
    scales fit the definition. An attached particle or an inherited wall alone would
    not establish formation.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - benzerara2011pdf
  - rodriguez2012pdf
  - sviben2016xml
  - nomura2016abstract
  - kotzsch2017xml
- assessment_id: amount
  area: graph
  topic: How much silica remains?
  outcome: supported
  summary: The three lines retained about 65 to 68 percent of the wild-type mean per
    cell. This supports a contribution of Sin1 to silica deposition. The rate and
    the molecular step remain open.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - gorlich2019xml
  - gorlichassets
- assessment_id: wall
  area: graph
  topic: What does the deposition produce?
  outcome: supported
  summary: The cell forms valves and girdle bands from silica. The second edge therefore
    ends at production of a diatom frustule. The formation of a new valve in a sibling
    cell supplies direct evidence.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - kotzsch2017xml
  - gorlich2019xml
- assessment_id: class
  area: graph
  topic: Why is the last edge a classification?
  outcome: supported
  summary: Formation of these silica elements meets the definition of biomineralization.
    The final edge does not imply a further biochemical event or assign Sin1 to other
    mineralizing organisms.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - child
  - kotzsch2017xml
  - benzerara2011pdf
- assessment_id: area
  area: evidence
  topic: Which densities agree with the source data?
  outcome: supported
  summary: W99, AG99 and AQ99 repeat the wild-type amount. Dividing each group mean
    by its own area gives 0.84, 0.56, 0.61 and 0.65 fmol Si per square micrometre,
    in agreement with Supplementary Table 2. The comparison of bridge counts is unreplicated.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - gorlichassets
  - gorlich2019xml
- assessment_id: scope
  area: grounding
  topic: Where does the evidence apply?
  outcome: supported
  summary: The protein example remains specific to Thalassiosira pseudonana. The new
    trait node uses the identifier of the existing frustule record, whose parent is
    the focal trait.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - child
  - earlier
  - kotzsch2017xml
- assessment_id: archive
  area: provenance
  topic: What was checked again?
  outcome: supported
  summary: The definition and other earlier quotations match the retained originals.
    The two new passages and the measurements are traceable to the registered articles
    and their supplementary archive.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - earlier
  - benzerara2011pdf
  - kotzsch2017xml
  - gorlich2019xml
  - gorlichassets
findings: []
actions: []
links:
- research/biomineralization-causal-sources-2026-12-19.json
- research/biomineralization-causal-research-2026-12-19.md
- history/records/biomineralization/2026-12-19T165457Z-codex-bd0e21.yaml
- research/biomineralization-causal-sources-2026-12-15.json
- reviews/structured/20261216T052638Z-microbial-biomineralization-sin1/review.yaml
- data/traits/physiology/diatom_frustule_production.yaml
- research/diatom_frustule_production-causal-research-2026-12-19.md
limitations:
- The direct evidence for the protein contribution concerns T. pseudonana. The is
  a edge classifies this phenotype. It does not transfer the protein mechanism to
  other examples.
- A per-cell total cannot identify a deposition rate. The source data do not distinguish
  a direct effect on bridge formation from the effect of lower overall deposition.
- The worksheet densities using the repeated wild-type numerator and their error estimates
  are excluded. The authors describe the bridge counts as unreplicated.
- The older review covers the retained protein evidence. No additional protein or
  sequence claims are made here.
tags:
- microbiology
- diatoms
- biomineralization
```
