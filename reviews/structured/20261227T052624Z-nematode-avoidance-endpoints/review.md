# Does the movement measure show avoidance of a microbial cue?

- Review: 20261227T052624Z-nematode-avoidance-endpoints
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T05:21:48Z
- Finished UTC: 2026-12-27T05:26:24Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A count of animals at one location cannot distinguish reduced entry from increased departure. A second movement study measures orientation relative to salt. The two original citations have consistent verification records, but the available local evidence leaves the microbial cause of directional avoidance unresolved.

## Scope And Provenance

Check the behavioral meaning of the two record entries and the eligibility of additional locally available passages for a graph.

Selection: The class lacks a graph. Its original review and verification file survive separately from the primary articles.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a60249ef70587ffc208f33fa126be220b865b07d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000725 | data/traits/physiology/nematode_repelling_activity.yaml | maintained | nematode-repelling activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000725 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000725 | All 187 tests covering the original writer, examples, protein coverage and physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000725 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000725 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000725 | The corpus audit reported no new snippet findings. All 712 findings match the existing baseline. |
| Receipt and input comparison | passed | True | traitmech:000725 | All 69 inputs match the local Git revision. Both recorded excerpts match the historical verification rows. The two candidate source files match the archived checksums in their respective source inventories. |

## Scientific And Domain Assessments

### Which organism moves?

identity: supported. Targets: traitmech:000725.

The nematode moves. The microbial trait describes its ability to elicit that response. A movement protein in the recipient would describe the other side of the interaction.

### Why do the excerpt checks differ?

provenance: supported. Targets: traitmech:000725.

Both excerpts still match their verification rows exactly. Only the first comes from an abstract. The recorded outcome for the second excerpt gives no reason to reject a match located in the Discussion. This comparison checks the receipts only.

### What can a count at one location establish?

evidence: supported. Targets: traitmech:000725.

The number present at the end of an interval equals the starting count plus arrivals minus departures in a closed group. The same final count can result from fewer arrivals or more departures. The record describes initial entry and later departure separately. Neither a preference ranking nor greater distance traveled alone establishes movement away.

### Does the salt comparison measure repellence?

quantity: supported. Targets: traitmech:000725.

The contrast in Figure 4 uses the salt region and a control region. A smaller difference can reflect weaker attraction to salt. The formula does not say which direction an animal moved relative to the microorganism. The accompanying body bend count measures movement frequency.

### Can the archived evidence support a new causal edge?

graph: unknown. Targets: traitmech:000725.

The two reported articles have surviving source receipts. Their original passages and figures could not be checked again. Neither additional text match identifies a microbial cause of directed departure. The graph remains open.

## Findings

### movement: The source receipts leave the causal graph unresolved

major / open / confirmed; issue key: nematode-repellence-directional-evidence.

The record distinguishes several behavioral observations. The material available for this review cannot independently establish which microbial contribution explains movement away. The extra comparison measures a response to salt. This evidence gap concerns graph admission and leaves the historical phenotype assessment intact.

## Recommended Actions And Acceptance Checks

### check-direction

Keep the graph open. When the original reports are available locally, check each behavioral observation against its own comparison before assigning a causal relation.

- Distinguish movement away from lack of attraction, relative choice and changes in overall movement.
- Document which organism each observation concerns. Keep each claim linked to a verified primary passage and the correct biological example.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/nematode_repelling_activity.yaml; definition and discussions on scope and mechanism | supports | The trait concerns a microorganism that elicits movement away from itself or its products. The moving organism is the nematode. The record leaves the mechanism and the choice of examples open. |
| earlier | reviews/structured/20261014T095604Z-nematode-repelling-activity/review.yaml; Summary and source inputs | context_only | The original review passed with limitations. The hashes of the trait and its verification file still agree with those in the review. Its scope did not certify a causal graph. |
| first | research/traits/physiology/nematode_repelling_activity-source-verification.json; rows[0] and requests[0] | partial | The archived check places the first excerpt in the scientific abstract. It reports an abstract match. The record distinguishes leaving an area after entry from a brief change in direction. |
| second | research/traits/physiology/nematode_repelling_activity-source-verification.json; rows[1] and requests[9] | partial | The second excerpt came from the first paragraph of the Discussion. The abstract checker returned NOT_IN_ABSTRACT and the full text check recorded a match. These results concern different parts of the article. |
| objects | research/traits/physiology/nematode_repelling_activity-source-verification.json; requests, rows and limits | supports | Sixteen successful responses comprise four article representations, four metadata responses, six figures, one appendix and one review file. The two evidence rows each identify a specific article copy by its size and digest. Multiple representations of a paper count once. |
| salt | DOI:10.1271/bbb.120173; Yu et al., Results on page 4, Figure 4 caption on page 6 and discussion on page 7 | context_only | The printed formula compares the number of animals near a salt gradient with the number near a control. The authors discuss reversal as a possibility. The index lacks a term for movement away from a microbial source. |
| stress | DOI:10.1093/gbe/evaa052; Thind et al., discussion of reproductive maturity and the heat shock response | context_only | The word leaving introduces a consequence of reduced stress tolerance. It describes no change in position. |
| files | Local worktree and literature catalog; Exact hash comparison against the 16 recorded HTTP successes | context_only | Two files in the worktree matched a recorded size. Their digests differed. Neither the catalog nor the corresponding local object paths yielded a matching digest. |
| search | Local article and supplement text; Article identifiers, nematode names and words for directional behavior | context_only | The search returned two passages. One concerns a different directional cue and the other concerns vulnerability to heat stress. Neither supplies another observation of the endpoint. |

## Limits And Additional Notes

- The two original papers were unavailable for a fresh reading. The historical match results remain attributed to the earlier review.
- The text search omitted 209 unavailable library objects. Its terms may miss reports with other wording. The search cannot establish that a mechanism is absent.
- The figure inspection covered the definition of the movement index. The review does not infer a causal mechanism from the other measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T052624Z-nematode-avoidance-endpoints
kind: record
repository: CultureBotAI/TraitMech
title: Does the movement measure show avoidance of a microbial cue?
started_at: '2026-12-27T05:21:48Z'
finished_at: '2026-12-27T05:26:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent checked source availability, assessed the alternative
    passages and wrote this review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A count of animals at one location cannot distinguish reduced entry from
  increased departure. A second movement study measures orientation relative to salt.
  The two original citations have consistent verification records, but the available
  local evidence leaves the microbial cause of directional avoidance unresolved.
scope:
  description: Check the behavioral meaning of the two record entries and the eligibility
    of additional locally available passages for a graph.
  selection: The class lacks a graph. Its original review and verification file survive
    separately from the primary articles.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000725
  exclusions:
  - target: Original studies cited by the record
    reason: The two original texts and figures were unavailable for direct reassessment.
      Their historical verification rows were compared with the record.
  - target: Molecular and taxonomic assignments
    reason: The review addresses the movement endpoint only.
source:
  git_revision: a60249ef70587ffc208f33fa126be220b865b07d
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
  - path: README.md
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/dashboard/priority.json
    sha256: 58d2425a45162cdd34eea975aa93fb27a0a25937c83e5994604f5cf3b669be77
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: data/traits/physiology/nematode_attracting_activity.yaml
    sha256: 137684617d0e7f4d41fc77ba461f13f2213899a57a8ce2975282bf1b832fc746
    role: context
  - path: data/traits/physiology/nematode_repelling_activity.yaml
    sha256: f3d2243fb03220651479607c556f5d4e33c6defd6aa7dd56dcb5e12426eda82f
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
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
  - path: history/records/nematode_repelling_activity/2026-10-14T091602Z-codex-145498.yaml
    sha256: 059a4efea230964a99db696f3b4272a8c9d4d4a73adb746d258225945fc3a496
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 2c3e7e1a095d40d726ea17052354c2b13f2357c215ea11c12edad149d3216235
    role: context
  - path: pages/traits/physiology/nematode_repelling_activity.html
    sha256: 83db249cd081b340e9e4da2aa1531f1198fcf20faaa6b4a5c7dfc0d3f61df316
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ba935fdd380d2d2d897162bb981c820a43be7f2b291200a2f63e4a5e13590b7f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 63629f15eac97039b49f9d89341b98f7a8c96727480b4e0262b15fa8cbaa9def
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/autogamy-causal-sources-2026-12-16.json
    sha256: 3ee15cebed72dcf60133768e7e9c41c75596d9c7cee09a98c1042c9277ba286b
    role: context
  - path: research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
    sha256: ac2d4366af76ee32a0f1d72654cb80acbfd6557574fe012e26f277dd43c24ba5
    role: context
  - path: research/nematode_attracting_activity-movement-research-2026-12-26.md
    sha256: ea5dcb04de28b828020fae1116ba09b63175d316dc9365bc28e2d1bd23c801b7
    role: context
  - path: research/traits/physiology/nematode_repelling_activity-source-verification.json
    sha256: 4e3f2529c9123d3612d62775fb3d5e850cdc9cde88d871b7c0dc8c05f7d8c48b
    role: context
  - path: reviews/structured/20261014T095604Z-nematode-repelling-activity/review.md
    sha256: 360012398dd937a7c5340febec2a779a2601bbd7142df6feb7325d5238910e08
    role: context
  - path: reviews/structured/20261014T095604Z-nematode-repelling-activity/review.yaml
    sha256: 38ca24c1a621467d15fcd3e6063251b856a8007bee0e2abad4f46e7d28867b2f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_nematode_repelling_activity_trait.py
    sha256: c6ea8fc69f21b98efd581ad098c7888175becc412be14b87c630903c01e6e0e0
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_nematode_repelling_activity_trait.py
    sha256: eb846cc3150a93962c0acd8495012bff4d79bb625e7ce5d12672ac31452bacdd
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/nematode_repelling_activity.yaml
  target_id: traitmech:000725
  label: nematode-repelling activity
  ownership_note: Check whether the surviving records distinguish directional avoidance
    from occupancy, choice and undirected movement. Assess the limit for graph admission.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000725
  command: just validate-strict data/traits/physiology/nematode_repelling_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 187 tests covering the original writer, examples, protein coverage
    and physical mechanism requirements passed.
  target_ids:
  - traitmech:000725
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py tests/test_add_nematode_repelling_activity_trait.py
    tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py tests/test_audit_canonical_examples.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus graph audit reported no new blocking findings. The selected
    record has no graph to test.
  target_ids:
  - traitmech:000725
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The corpus audit checks existing graphs. It cannot detect whether a graphless
    record has sufficient scientific evidence.
  target_ids:
  - traitmech:000725
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: The corpus audit reported no new snippet findings. All 712 findings match
    the existing baseline.
  target_ids:
  - traitmech:000725
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: verification
  name: Receipt and input comparison
  status: passed
  required: true
  summary: All 69 inputs match the local Git revision. Both recorded excerpts match
    the historical verification rows. The two candidate source files match the archived
    checksums in their respective source inventories.
  target_ids:
  - traitmech:000725
  command: Offline comparison of record, request receipts, local text and committed
    inputs
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/nematode_repelling_activity.yaml
  locator: definition and discussions on scope and mechanism
  accessed_at: '2026-12-27T05:26:24Z'
  support: supports
  summary: The trait concerns a microorganism that elicits movement away from itself
    or its products. The moving organism is the nematode. The record leaves the mechanism
    and the choice of examples open.
  snapshot_sha256: f3d2243fb03220651479607c556f5d4e33c6defd6aa7dd56dcb5e12426eda82f
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261014T095604Z-nematode-repelling-activity/review.yaml
  locator: Summary and source inputs
  accessed_at: '2026-12-27T05:26:24Z'
  support: context_only
  summary: The original review passed with limitations. The hashes of the trait and
    its verification file still agree with those in the review. Its scope did not
    certify a causal graph.
  snapshot_sha256: 38ca24c1a621467d15fcd3e6063251b856a8007bee0e2abad4f46e7d28867b2f
- evidence_id: first
  kind: record_content
  reference: research/traits/physiology/nematode_repelling_activity-source-verification.json
  locator: rows[0] and requests[0]
  accessed_at: '2026-12-27T05:26:24Z'
  support: partial
  summary: The archived check places the first excerpt in the scientific abstract.
    It reports an abstract match. The record distinguishes leaving an area after entry
    from a brief change in direction.
  snapshot_sha256: 4e3f2529c9123d3612d62775fb3d5e850cdc9cde88d871b7c0dc8c05f7d8c48b
- evidence_id: second
  kind: record_content
  reference: research/traits/physiology/nematode_repelling_activity-source-verification.json
  locator: rows[1] and requests[9]
  accessed_at: '2026-12-27T05:26:24Z'
  support: partial
  summary: The second excerpt came from the first paragraph of the Discussion. The
    abstract checker returned NOT_IN_ABSTRACT and the full text check recorded a match.
    These results concern different parts of the article.
  snapshot_sha256: 4e3f2529c9123d3612d62775fb3d5e850cdc9cde88d871b7c0dc8c05f7d8c48b
- evidence_id: objects
  kind: record_content
  reference: research/traits/physiology/nematode_repelling_activity-source-verification.json
  locator: requests, rows and limits
  accessed_at: '2026-12-27T05:26:24Z'
  support: supports
  summary: Sixteen successful responses comprise four article representations, four
    metadata responses, six figures, one appendix and one review file. The two evidence
    rows each identify a specific article copy by its size and digest. Multiple representations
    of a paper count once.
  snapshot_sha256: 4e3f2529c9123d3612d62775fb3d5e850cdc9cde88d871b7c0dc8c05f7d8c48b
- evidence_id: salt
  kind: primary_source
  reference: DOI:10.1271/bbb.120173
  locator: Yu et al., Results on page 4, Figure 4 caption on page 6 and discussion
    on page 7
  accessed_at: '2026-12-27T05:26:24Z'
  support: context_only
  summary: The printed formula compares the number of animals near a salt gradient
    with the number near a control. The authors discuss reversal as a possibility.
    The index lacks a term for movement away from a microbial source.
  snapshot_sha256: 25a6de38dc02581d6b9b771d494fac3550fd36bb2d3a15bcb2a7fdc5498911df
- evidence_id: stress
  kind: primary_source
  reference: DOI:10.1093/gbe/evaa052
  locator: Thind et al., discussion of reproductive maturity and the heat shock response
  accessed_at: '2026-12-27T05:26:24Z'
  support: context_only
  summary: The word leaving introduces a consequence of reduced stress tolerance.
    It describes no change in position.
  snapshot_sha256: 0f821c86b0e39c48e76247f681cd8cb5625f42051805538bfd0dfe2e184ca6eb
- evidence_id: files
  kind: search
  reference: Local worktree and literature catalog
  locator: Exact hash comparison against the 16 recorded HTTP successes
  accessed_at: '2026-12-27T05:26:24Z'
  support: context_only
  summary: Two files in the worktree matched a recorded size. Their digests differed.
    Neither the catalog nor the corresponding local object paths yielded a matching
    digest.
  snapshot_sha256: 9fd2b4c6bdb0640836df6ab3818f21fb7aa36f503f6650e0b059189bbaa10457
  search_scope: Checked 151,204 regular files including hidden and ignored paths without
    following symlinks. Compared sizes and SHA-256 digests. Searched 2,051 local catalog
    entries and checked the paths of the requested digests. This test cannot identify
    a reformatted copy.
- evidence_id: search
  kind: search
  reference: Local article and supplement text
  locator: Article identifiers, nematode names and words for directional behavior
  accessed_at: '2026-12-27T05:26:24Z'
  support: context_only
  summary: The search returned two passages. One concerns a different directional
    cue and the other concerns vulnerability to heat stress. Neither supplies another
    observation of the endpoint.
  snapshot_sha256: 44ac899510c1a308dcb00cf2eb1104313f08902d8c12383af87c28006cd198f9
  search_scope: Read 8,853 text units from 6,266 distinct objects in the local source
    archive and library. The search included hidden and ignored source files. It omitted
    unavailable objects, images without text, oversized files and nested archives.
    It did not include optical character recognition.
assessments:
- assessment_id: bearer
  area: identity
  topic: Which organism moves?
  outcome: supported
  summary: The nematode moves. The microbial trait describes its ability to elicit
    that response. A movement protein in the recipient would describe the other side
    of the interaction.
  target_ids:
  - traitmech:000725
  evidence_ids:
  - record
  - earlier
- assessment_id: location
  area: provenance
  topic: Why do the excerpt checks differ?
  outcome: supported
  summary: Both excerpts still match their verification rows exactly. Only the first
    comes from an abstract. The recorded outcome for the second excerpt gives no reason
    to reject a match located in the Discussion. This comparison checks the receipts
    only.
  target_ids:
  - traitmech:000725
  evidence_ids:
  - record
  - objects
  - first
  - second
- assessment_id: movement
  area: evidence
  topic: What can a count at one location establish?
  outcome: supported
  summary: The number present at the end of an interval equals the starting count
    plus arrivals minus departures in a closed group. The same final count can result
    from fewer arrivals or more departures. The record describes initial entry and
    later departure separately. Neither a preference ranking nor greater distance
    traveled alone establishes movement away.
  target_ids:
  - traitmech:000725
  evidence_ids:
  - record
  - first
  - second
- assessment_id: axis
  area: quantity
  topic: Does the salt comparison measure repellence?
  outcome: supported
  summary: The contrast in Figure 4 uses the salt region and a control region. A smaller
    difference can reflect weaker attraction to salt. The formula does not say which
    direction an animal moved relative to the microorganism. The accompanying body
    bend count measures movement frequency.
  target_ids:
  - traitmech:000725
  evidence_ids:
  - salt
  - record
- assessment_id: eligible
  area: graph
  topic: Can the archived evidence support a new causal edge?
  outcome: unknown
  summary: The two reported articles have surviving source receipts. Their original
    passages and figures could not be checked again. Neither additional text match
    identifies a microbial cause of directed departure. The graph remains open.
  target_ids:
  - traitmech:000725
  evidence_ids:
  - first
  - second
  - objects
  - salt
  - stress
  - files
  - search
findings:
- finding_id: movement
  issue_key: nematode-repellence-directional-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The source receipts leave the causal graph unresolved
  description: The record distinguishes several behavioral observations. The material
    available for this review cannot independently establish which microbial contribution
    explains movement away. The extra comparison measures a response to salt. This
    evidence gap concerns graph admission and leaves the historical phenotype assessment
    intact.
  target_ids:
  - traitmech:000725
  field_paths:
  - causal_graphs
  - discussions#nematode-repelling-activity-source-and-mechanism-limits
  evidence_ids:
  - record
  - first
  - second
  - salt
  - files
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_repelling_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-direction
  description: Keep the graph open. When the original reports are available locally,
    check each behavioral observation against its own comparison before assigning
    a causal relation.
  finding_ids:
  - movement
  target_ids:
  - traitmech:000725
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_repelling_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish movement away from lack of attraction, relative choice and changes
    in overall movement.
  - Document which organism each observation concerns. Keep each claim linked to a
    verified primary passage and the correct biological example.
links:
- research/traits/physiology/nematode_repelling_activity-source-verification.json
- reviews/structured/20261014T095604Z-nematode-repelling-activity/review.yaml
- research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
- research/autogamy-causal-sources-2026-12-16.json
limitations:
- The two original papers were unavailable for a fresh reading. The historical match
  results remain attributed to the earlier review.
- The text search omitted 209 unavailable library objects. Its terms may miss reports
  with other wording. The search cannot establish that a mechanism is absent.
- The figure inspection covered the definition of the movement index. The review does
  not infer a causal mechanism from the other measurements.
tags:
- microbiology
- behavior
- evidence
```
