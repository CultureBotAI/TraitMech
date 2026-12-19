# Whi5 retention and division timing in aging yeast mothers

- Review: 20261219T190737Z-whi5-retention-division-timing
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T18:04:59Z
- Finished UTC: 2026-12-19T19:07:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The partition and timing measurements support the contribution of Whi5 to slower late divisions. Young lineages provide a distinct observation about proliferative performance. They do not establish the same change in G1.

## Scope And Provenance

Review the full graph, retained evidence, young colony comparison and the limits of the phase and lifetime measurements.

Selection: The previous graph connected Whi5 directly to G1 and relied on a general quotation for the last division. The new study allows a comparison with young lineages.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 99eea74505fa92d101f955c5414cd46bcc214098.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000709 | data/traits/physiology/replicative_aging.yaml | maintained | replicative aging with functional decline |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000709 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000709 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000709 | All eleven quotations matched the original XML or publisher PDF. The late-life graph uses the article that measured the protein and timing. |
| founders | passed | True | traitmech:000709 | All 96 ages match the table formula. Restricting the rows to the caption’s size bins leaves 94 colonies and preserves the order of median sizes. |
| candidate | passed | True | traitmech:000709 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000709 | The rendered evidence matches the record. The protein identities, ontology mappings and all other search entries are unchanged. |
| committed-inputs | passed | True | traitmech:000709 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000709 | Four excerpts matched Europe PMC abstracts and the other seven matched the full texts. |

## Scientific And Domain Assessments

### What declines with age?

identity: supported. Targets: traitmech:000709.

The relevant decline in this graph is in the rate of producing daughters. Lifespan and the stage of arrest do not measure that rate. The broader definition still admits other forms of decline.

### Where does Whi5 go at division?

graph: supported. Targets: traitmech:000709.

As the mothers aged they retained a larger share of the tagged protein. The measured partition concerns 18 mothers and omits two others whose signals stayed below the cutoff before death. The partitioning mechanism remains open.

### Why does the amount increase?

graph: supported. Targets: traitmech:000709.

Preferential retention contributes to accumulation. The estimate that synthesis during longer cycles accounts for most of the rise is model dependent.

### How far does the timing evidence reach?

graph: supported. Targets: traitmech:000709.

The depletion comparison supports a contribution to measured G1 duration. G1 and the rest of the last completed cycle both lengthened. The tagged signal doubles as the phase marker, which limits quantitative interpretation.

### Do young mothers show the same delay?

evidence: supported. Targets: traitmech:000709.

The cohort enriched for young mothers entered S earlier and left G2/M at a similar time. The effects of Whi5 expression on colony size cannot establish a late-life G1 delay in young cells.

### How sensitive are the colony measurements to the count range?

evidence: supported. Targets: traitmech:000709.

All 96 founder ages agree with the formula. The median counts were 24.5, 20 and 12. The two rows outside the 5–64 range both had newborn founders. Their exclusion changes the first median to 23.5. The table cannot identify which 93 colonies received growth-pattern labels.

### What do the new nodes name?

grounding: supported. Targets: traitmech:000709.

The protein example remains the original Whi5 reference. The mother’s relative share at division and the rise in her total signal over time are separately observed quantities. A protein accession alone cannot describe either observation.

### Which files support the revision?

provenance: supported. Targets: traitmech:000709.

The prior study, figures and other quoted sources were rechecked. The new article and its supplementary table are recorded separately with their original hashes and the calculations.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| lapinska2019xml | doi:10.1098/rstb.2018.0442; https://pmc-oa-opendata.s3.amazonaws.com/PMC6792439.1/PMC6792439.1.xml — Division times over generations | supports | The observed increase in division time supports a definition based on declining performance. |
| ackermann2007xml | doi:10.1186/1471-2148-7-126; https://pmc-oa-opendata.s3.amazonaws.com/PMC2174458.1/PMC2174458.1.xml — Definition of aging | supports | Reproductive decline and an increased risk of death are distinguishable outcomes. |
| spivey2017xml | doi:10.7554/elife.20340; https://pmc-oa-opendata.s3.amazonaws.com/PMC5332158.1/PMC5332158.1.xml — Fission yeast division histories | supports | Cell death need not follow a progressive decline in division rate. |
| horkai2023xml | doi:10.1371/journal.pbio.3002245; https://pmc-oa-opendata.s3.amazonaws.com/PMC10464975.1/PMC10464975.1.xml — Yeast performance and lifespan comparisons | supports | A change in performance can occur without a corresponding increase in lifespan. |
| whi2019xml | doi:10.1016/j.tma.2019.10.002; https://pmc-oa-opendata.s3.amazonaws.com/PMC7080187.1/PMC7080187.1.xml — Replicative lifespan in deletion comparisons | supports | The deletion comparison in a different background does not establish the time spent in G1. |
| whi2018xml | doi:10.1101/gad.312140.118; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.xml — Results on cell cycle timing, Whi5 accumulation and depletion | supports | The authors distinguish the increased maternal share, the rise in total signal, the G1 delay and the persisting defects after depletion. |
| whi2018pdf | doi:10.1101/gad.312140.118; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.pdf — Page 1080, Figures 5 and 6 | supports | The mother and daughter signals were compared after nuclear import. The time in G1 fell after depletion in old cells. |
| whi2018s1 | source:pmc:PMC6075151-Figure_S1-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S1.pdf — Supplemental Figure S1A–C | supports | G1 and the combined remainder of the cycle took longer in the last completed division than in divisions 2 through 5. |
| whi2018s6 | source:pmc:PMC6075151-Figure_S6-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S6.pdf — Supplemental Figure S6 | supports | The authors report the two exclusions. The contribution of continued synthesis was assessed in a simulation. |
| whi2018s7 | source:pmc:PMC6075151-Figure_S7-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S7.pdf — Supplemental Figure S7 | supports | Depleting the tagged protein also affects a phase marker. Other defects persisted. |
| youngpdf | doi:10.1098/rsob.250249; https://idus.us.es/server/api/core/bitstreams/e979e355-de27-4993-a6d1-12f712167db1/content — Figures 2 to 4 and section 4.8 | supports | Founder age was associated with colony size. The phase comparison in young mothers showed earlier entry into S with similar exit from G2/M. |
| youngtable | doi:10.6084/m9.figshare.30931515.v1; https://ndownloader.figshare.com/files/60545493 — Page 1, Table S1, and Figures S1 and S9 | supports | The 96 founder ages can be recalculated. Colonies 8 and 11 exceed the upper cell count in the main figure. The feedback across generations appears in a model. |
| earlier | reviews/structured/20261216T110421Z-replicative-aging-whi5/review.yaml; Prior review of the species, strains and Whi5 attribution | supports | The reviewed protein identity is retained with the original strain caveats. |
| go | Gene Ontology; Comparison with asymmetric division and asymmetric protein localization during cell fate determination | supports | The timing and partition observations have narrower meanings than generic cell division and do not establish cell fate determination. |

## Limits And Additional Notes

- Two of 20 mothers were excluded from the partition analysis because their signal did not meet the cutoff before death. The partition and phase studies used different strains.
- The estimate of the relative contribution of continued synthesis comes from a simulation. The depletion comparison changes a signal used to mark G1.
- The lineage size, founder age and cell cycle comparisons in young mothers cannot establish prolonged G1 or predict the lifespan of an individual founder.
- Table S1 has no column for growth pattern. The 94 rows with 5 to 64 cells cannot identify which 93 colonies appear in Figure 2C.
- The medians are descriptive calculations from the reported table. The selected small colonies are not a random sample of all lineages.
- The authors describe exclusions and corrections in section 4.8. This calculation uses their final table without rescoring the raw images.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T190737Z-whi5-retention-division-timing
kind: record
repository: culturebotai/TraitMech
title: Whi5 retention and division timing in aging yeast mothers
started_at: '2026-12-19T18:04:59Z'
finished_at: '2026-12-19T19:07:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reviewed the figures and recalculated the tabulated
    measurements. No independent reviewer signed off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The partition and timing measurements support the contribution of Whi5 to
  slower late divisions. Young lineages provide a distinct observation about proliferative
  performance. They do not establish the same change in G1.
source:
  git_revision: 99eea74505fa92d101f955c5414cd46bcc214098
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
    sha256: bf064b5ad13c4757f45fe371eff764872ea31d2f0daed60e26a04e53eb3c4e13
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: data/traits/physiology/replicative_aging.yaml
    sha256: 2872a5caec67f791461d31a103ac494d4a39b3ec11be2a4732984526ca2f1257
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
  - path: history/records/replicative_aging/2026-12-19T180550Z-codex-c026cf.yaml
    sha256: 3198364367689e07678fb7b1cb5aa7bcc4602143b138e42c55a2775683db1fe0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: ee90448a78243786df8f1ed541bfdd798329939d9d6fb22f12e756844ec6657f
    role: context
  - path: pages/category/physiology.html
    sha256: 96da65781bd15c20c7df358b30d8bece6951ac178fcbe2261c8e80145e4d1675
    role: context
  - path: pages/data/traits.json
    sha256: 75d1b19a878ca2b9c80982eaf39d771d21ab368166dd4830d1712f173b4dd385
    role: context
  - path: pages/traits/physiology/replicative_aging.html
    sha256: d3b30081e131b81eaf064ac9b70607843b86b591f608bea89d5012311f2f6e3d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bb6af074fa42e80f3f621ef3f0cac5be2a2a0c0bf1eb36c1f96e1e057e14b710
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 83b35dc1415f1f0ad49d6b084a63473d2f836bdcd20d2d80f6cca3229d662b0b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be2dffd4421fb2702338733aea2fe3f862d0f3dc55ea1fa6da056f08a8702e6f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 11b143c410e47f91891a9c0a9085148af109c3a60619a9a37f1f52f73d029699
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 3dee9200e1fe6b40dfcba9dcfd37a975872fe2def08815e742e5e4befc62efcb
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
  - path: research/replicative_aging-causal-research-2026-12-16.md
    sha256: 279b7fe8a6eee75067dec5289dbfc9a5e527e8c981f82bc9ec98be3cf3ac528f
    role: context
  - path: research/replicative_aging-causal-research-2026-12-19.md
    sha256: 57e70a190f5581255cdfb9e82e8760557cc4c61b581dc0f6742770769d66d996
    role: context
  - path: research/replicative_aging-causal-sources-2026-12-16.json
    sha256: 2d3154965119e5df0f8b37d96dfe2a43ecfa43477ceccdefb23d2aa7b09b8f24
    role: context
  - path: research/replicative_aging-causal-sources-2026-12-19.json
    sha256: cda08cb5c0b1ae22f868b9ff9db125335f6c19fccc40478ddb118d5da0ea9eca
    role: context
  - path: reviews/structured/20261216T110421Z-replicative-aging-whi5/review.yaml
    sha256: 238e157dbbdc74a6ada0960c28d6539040749387feb2befcba724b4ca81d79ea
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
  path: data/traits/physiology/replicative_aging.yaml
  target_id: traitmech:000709
  label: replicative aging with functional decline
  ownership_note: Review the evidence for Whi5 partition and accumulation, the timing
    of late divisions and the separate observations in young lineages.
scope:
  description: Review the full graph, retained evidence, young colony comparison and
    the limits of the phase and lifetime measurements.
  selection: The previous graph connected Whi5 directly to G1 and relied on a general
    quotation for the last division. The new study allows a comparison with young
    lineages.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000709
  exclusions:
  - target: New scoring of microscopy images
    reason: The calculations use the counts in the authors’ final table. The available
      table cannot assign growth patterns to individual colonies.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000709
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All eleven quotations matched the original XML or publisher PDF. The late-life
    graph uses the article that measured the protein and timing.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/verify_whimother_sources_v236.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: founders
  name: founders
  status: passed
  required: true
  summary: All 96 ages match the table formula. Restricting the rows to the caption’s
    size bins leaves 94 colonies and preserves the order of median sizes.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/assess_earlytables_v236.py
    read youngtable --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/check_whiphases_candidates_v236.py
    whiphases check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered evidence matches the record. The protein identities, ontology
    mappings and all other search entries are unchanged.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/verify_whiphases_products_v1.py
    whiphases v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/inspect_whiphases_final_v1.py
    whiphases v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Four excerpts matched Europe PMC abstracts and the other seven matched
    the full texts.
  target_ids:
  - traitmech:000709
  command: just verify-snippets --record .temp/causal-20261210/whimother-record-draft.yaml
    --out .temp/causal-20261210/whimother-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: lapinska2019xml
  kind: primary_source
  reference: doi:10.1098/rstb.2018.0442
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6792439.1/PMC6792439.1.xml
    — Division times over generations
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The observed increase in division time supports a definition based on declining
    performance.
  snapshot_sha256: b7b8a08fb1f50425c5bc07b5ab7ce80d6bbda3e1ab3816dfe3bc803068f87213
- evidence_id: ackermann2007xml
  kind: primary_source
  reference: doi:10.1186/1471-2148-7-126
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2174458.1/PMC2174458.1.xml
    — Definition of aging
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: Reproductive decline and an increased risk of death are distinguishable
    outcomes.
  snapshot_sha256: 0799b06dccef0361378375a1bcbd48217c365dc63aa38571453efa8100b26caf
- evidence_id: spivey2017xml
  kind: primary_source
  reference: doi:10.7554/elife.20340
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5332158.1/PMC5332158.1.xml
    — Fission yeast division histories
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: Cell death need not follow a progressive decline in division rate.
  snapshot_sha256: 35a29a4e13eff404d7d7bc40d8eccd218e1cca7178e585d142730a7497538dbd
- evidence_id: horkai2023xml
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002245
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10464975.1/PMC10464975.1.xml
    — Yeast performance and lifespan comparisons
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: A change in performance can occur without a corresponding increase in lifespan.
  snapshot_sha256: 9bc657d0eecfc35892d93ab567f006e41fa2a0c770e0fdeda18f67f1368ec762
- evidence_id: whi2019xml
  kind: primary_source
  reference: doi:10.1016/j.tma.2019.10.002
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7080187.1/PMC7080187.1.xml
    — Replicative lifespan in deletion comparisons
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The deletion comparison in a different background does not establish the
    time spent in G1.
  snapshot_sha256: ba31fa22df39ecc6f295164438d68b3c09e98eccee71368c69af73bbbb0bdbe9
- evidence_id: whi2018xml
  kind: primary_source
  reference: doi:10.1101/gad.312140.118
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.xml
    — Results on cell cycle timing, Whi5 accumulation and depletion
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The authors distinguish the increased maternal share, the rise in total
    signal, the G1 delay and the persisting defects after depletion.
  snapshot_sha256: d0852c16d07cf9d3228feef8ae4bf3321a65b6beb27c2b09975d200a04d241f4
- evidence_id: whi2018pdf
  kind: primary_source
  reference: doi:10.1101/gad.312140.118
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.pdf
    — Page 1080, Figures 5 and 6
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The mother and daughter signals were compared after nuclear import. The
    time in G1 fell after depletion in old cells.
  snapshot_sha256: a098a980abdb77daa4d4b7b9d66554512badc40ee855bb992c741f2655c0e758
- evidence_id: whi2018s1
  kind: primary_source
  reference: source:pmc:PMC6075151-Figure_S1-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S1.pdf
    — Supplemental Figure S1A–C
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: G1 and the combined remainder of the cycle took longer in the last completed
    division than in divisions 2 through 5.
  snapshot_sha256: 97730d936d37ff6cb5278a7bee5d9c07cc056727c693874d34824945dedf572e
- evidence_id: whi2018s6
  kind: primary_source
  reference: source:pmc:PMC6075151-Figure_S6-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S6.pdf
    — Supplemental Figure S6
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The authors report the two exclusions. The contribution of continued synthesis
    was assessed in a simulation.
  snapshot_sha256: 894744a56342547e780d7cded9790d07bc90c9e1daabd92758de3128e93ba9cb
- evidence_id: whi2018s7
  kind: primary_source
  reference: source:pmc:PMC6075151-Figure_S7-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S7.pdf
    — Supplemental Figure S7
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: Depleting the tagged protein also affects a phase marker. Other defects
    persisted.
  snapshot_sha256: 7c3d51eebf1beff164e196348756b456cf079f447d88610b636e85628d1fbf20
- evidence_id: youngpdf
  kind: primary_source
  reference: doi:10.1098/rsob.250249
  locator: https://idus.us.es/server/api/core/bitstreams/e979e355-de27-4993-a6d1-12f712167db1/content
    — Figures 2 to 4 and section 4.8
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: Founder age was associated with colony size. The phase comparison in young
    mothers showed earlier entry into S with similar exit from G2/M.
  snapshot_sha256: 0b8ba65b88566521ffc67cf191bfc80a9d12471ca883a78fd32495f337525a63
- evidence_id: youngtable
  kind: primary_source
  reference: doi:10.6084/m9.figshare.30931515.v1
  locator: https://ndownloader.figshare.com/files/60545493 — Page 1, Table S1, and
    Figures S1 and S9
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The 96 founder ages can be recalculated. Colonies 8 and 11 exceed the upper
    cell count in the main figure. The feedback across generations appears in a model.
  snapshot_sha256: 3fbe57e9235a8fa248ace6ae2de0dbd0f36699146e796f1ee5e9ded9aa315548
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261216T110421Z-replicative-aging-whi5/review.yaml
  locator: Prior review of the species, strains and Whi5 attribution
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The reviewed protein identity is retained with the original strain caveats.
  snapshot_sha256: 238e157dbbdc74a6ada0960c28d6539040749387feb2befcba724b4ca81d79ea
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: Comparison with asymmetric division and asymmetric protein localization
    during cell fate determination
  accessed_at: '2026-12-19T18:04:59Z'
  support: supports
  summary: The timing and partition observations have narrower meanings than generic
    cell division and do not establish cell fate determination.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: What declines with age?
  outcome: supported
  summary: The relevant decline in this graph is in the rate of producing daughters.
    Lifespan and the stage of arrest do not measure that rate. The broader definition
    still admits other forms of decline.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - lapinska2019xml
  - ackermann2007xml
  - spivey2017xml
  - horkai2023xml
  - whi2019xml
- assessment_id: partition
  area: graph
  topic: Where does Whi5 go at division?
  outcome: supported
  summary: As the mothers aged they retained a larger share of the tagged protein.
    The measured partition concerns 18 mothers and omits two others whose signals
    stayed below the cutoff before death. The partitioning mechanism remains open.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - whi2018xml
  - whi2018pdf
  - whi2018s6
- assessment_id: accumulation
  area: graph
  topic: Why does the amount increase?
  outcome: supported
  summary: Preferential retention contributes to accumulation. The estimate that synthesis
    during longer cycles accounts for most of the rise is model dependent.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - whi2018xml
  - whi2018pdf
  - whi2018s6
- assessment_id: timing
  area: graph
  topic: How far does the timing evidence reach?
  outcome: supported
  summary: The depletion comparison supports a contribution to measured G1 duration.
    G1 and the rest of the last completed cycle both lengthened. The tagged signal
    doubles as the phase marker, which limits quantitative interpretation.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - whi2018pdf
  - whi2018s1
  - whi2018s7
  - whi2018xml
- assessment_id: young
  area: evidence
  topic: Do young mothers show the same delay?
  outcome: supported
  summary: The cohort enriched for young mothers entered S earlier and left G2/M at
    a similar time. The effects of Whi5 expression on colony size cannot establish
    a late-life G1 delay in young cells.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - youngpdf
  - youngtable
  - whi2018s1
- assessment_id: table
  area: evidence
  topic: How sensitive are the colony measurements to the count range?
  outcome: supported
  summary: All 96 founder ages agree with the formula. The median counts were 24.5,
    20 and 12. The two rows outside the 5–64 range both had newborn founders. Their
    exclusion changes the first median to 23.5. The table cannot identify which 93
    colonies received growth-pattern labels.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - youngpdf
  - youngtable
- assessment_id: grounding
  area: grounding
  topic: What do the new nodes name?
  outcome: supported
  summary: The protein example remains the original Whi5 reference. The mother’s relative
    share at division and the rise in her total signal over time are separately observed
    quantities. A protein accession alone cannot describe either observation.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - earlier
  - go
  - whi2018pdf
- assessment_id: archive
  area: provenance
  topic: Which files support the revision?
  outcome: supported
  summary: The prior study, figures and other quoted sources were rechecked. The new
    article and its supplementary table are recorded separately with their original
    hashes and the calculations.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - earlier
  - whi2018xml
  - youngpdf
  - youngtable
findings: []
actions: []
links:
- research/replicative_aging-causal-sources-2026-12-19.json
- research/replicative_aging-causal-research-2026-12-19.md
- history/records/replicative_aging/2026-12-19T180550Z-codex-c026cf.yaml
- research/replicative_aging-causal-sources-2026-12-16.json
- reviews/structured/20261216T110421Z-replicative-aging-whi5/review.yaml
limitations:
- Two of 20 mothers were excluded from the partition analysis because their signal
  did not meet the cutoff before death. The partition and phase studies used different
  strains.
- The estimate of the relative contribution of continued synthesis comes from a simulation.
  The depletion comparison changes a signal used to mark G1.
- The lineage size, founder age and cell cycle comparisons in young mothers cannot
  establish prolonged G1 or predict the lifespan of an individual founder.
- Table S1 has no column for growth pattern. The 94 rows with 5 to 64 cells cannot
  identify which 93 colonies appear in Figure 2C.
- The medians are descriptive calculations from the reported table. The selected small
  colonies are not a random sample of all lineages.
- The authors describe exclusions and corrections in section 4.8. This calculation
  uses their final table without rescoring the raw images.
tags:
- microbiology
- yeast
- replicative-aging
```
