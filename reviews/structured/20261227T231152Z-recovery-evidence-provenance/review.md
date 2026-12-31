# What the two citations establish about recovery of movement

- Review: 20261227T231152Z-recovery-evidence-provenance
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T23:07:47Z
- Finished UTC: 2026-12-27T23:11:52Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Both URL citations trace to earlier manual checks. The first paper distinguishes initial immobility from subsequent group counts. The second reports recovery with conflicting wording about the final interval. These observations leave the cause unresolved.

## Scope And Provenance

Review source identity, the evidence for recovery and support for a causal graph.

Selection: This class lacks a graph and both paper references were skipped by the automatic verifier.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 84746a9ec2d25bea3a866e182400a0d694722a30.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000722 | data/traits/physiology/reversible_nematode_paralyzing_activity.yaml | maintained | reversible nematode-paralyzing activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000722 | The trait passed closed-schema validation. |
| tests | passed | True | traitmech:000722 | All 187 focused tests passed, including the original writer, citation checks and graph requirements. |
| graphs | passed | True | traitmech:000722 | The structural audit reported 11 previously recorded findings and no new findings. |
| coverage | passed | True | traitmech:000722 | The coverage audit passed for existing graphs. This record has no graph. |
| snippets | passed | True | traitmech:000722 | All 706 findings were on the existing baseline. The automatic text check does not verify the cited URLs. |
| history | passed | True | traitmech:000722 | All 2,033 history links passed validation. |
| Repository checks | passed | True | traitmech:000722 | The repository quality checks passed at the reviewed revision. |
| Citation continuity and limits of aggregate counts | passed | True | traitmech:000722 | All 64 inputs match the reviewed commit. Both URLs, excerpts and historical article digests agree across records. Enumerating 87,380 pairs of subsets of groups of size one to eight confirmed the overlap bounds for all 284 combinations of group size and marginal counts. |

## Scientific And Domain Assessments

### Which observation defines the trait?

identity: supported. Targets: traitmech:000722.

The trait belongs to the microorganism. It requires a reported return of active movement in the affected organism after exposure ends. An initial loss of movement alone leaves reversibility unknown.

### Why do two citations yield zero automatic verification rows?

provenance: supported. Targets: traitmech:000722.

Both citations use URLs. The article landing page and the download link in the first row represent one paper. The second row identifies a different paper. The automatic verifier skipped both references. The archived review provides the link from each URL to its previously inspected paper.

### Can group counts identify individual recoveries?

quantity: supported. Targets: traitmech:000722.

In a fixed group of N observed twice, let I count those initially immobile and A those active later. Between max(0, I + A − N) and min(I, A) individuals meet both conditions. At most N can belong to the union and the overlap cannot exceed either count. For example, when N is eight and both counts are four, the overlap can be any value from zero to four. This illustration uses no study values. Without linked observations the identities remain unknown.

### Do the archived checks establish a universal time limit?

evidence: supported. Targets: traitmech:000722.

The earlier reader checked the printed result where the text layer differs. The disagreement about the endpoint between the summary and results remains. The reported recovery does not establish a general cutoff.

### Can the historical readings be repeated locally?

provenance: unknown. Targets: traitmech:000722.

The retained excerpts and checks agree. The source search did not recover the original pages or an alternate text. A fresh reading of the figures remains outstanding.

### What causal relation can the local evidence support?

graph: unknown. Targets: traitmech:000722.

The evidence describes a change in movement over time. It leaves the intervening microbial cause unresolved. Repeating the observations as successive nodes would add no explanation. Neither a specific molecular role nor a directly measured physical mechanism is established.

## Findings

### mechanism: The available evidence describes recovery but leaves the causal step open

major / open / confirmed; issue key: reversible-movement-causal-evidence.

The original review and source checks distinguish the two outcomes. They do not establish what caused the change. Neither original article was available for fresh verification.

## Recommended Actions And Acceptance Checks

### check-primary

Keep the causal graph open. If the original papers become available locally, check the reported endpoints and the evidence for any proposed causal relation separately.

- Identify which observations concern recovery and whether the data link individual outcomes. Preserve unresolved differences between the summary and the results.
- Require direct support for each proposed causal step. A time sequence or an untested explanation is insufficient.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/reversible_nematode_paralyzing_activity.yaml; Definition, evidence notes and two open discussions | supports | The defining observation is recovery of active movement once exposure ends. The first evidence note distinguishes initial observations from later group counts. Neither note assigns a mechanism. |
| prior | reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.yaml; Source entries source-0 and source-1 and the recorded input hashes | context_only | The October review identifies the two papers by URL and SHA-256. Its input hashes still match the trait and the verification file. The paper hashes identify the files previously read. |
| first | research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json; Row 0, Kilama et al. (2007), abstract on page 215 and retained notes on Figure 1 and Table 2 | supports | The earlier assessment reports a match to the publisher abstract and the PDF. Figure 1 concerns initial immobility. The results and Table 2 address recovery. The observations are group counts. |
| second | research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json; Row 1, Cayrol et al. (1989), Results on page 335 and retained notes on Figure 3 | supports | The saved check reports a visual match on the printed page. The extracted text misreads one word. The summary and results differ about inclusion of the final interval. The record preserves that difference. |
| verification | research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json; Native verification report and both row verdicts | context_only | The URL references produced zero native report rows. Both row verdicts record a skipped URL. The excerpts have a separate history of manual checks. |
| files | Local worktree, reachable Git history and offline literature catalog; Recorded byte lengths and SHA-256 digests for two papers and 30 related files | context_only | None of the 32 digests matched the files checked. Both original paper hashes remain available as historical identifiers only. |
| text | Local article text and supplements; Citation URLs, author and year combinations, distinctive phrases and wording about recovery | context_only | The search found no alternate text matching the two citations or the selected wording. |

## Limits And Additional Notes

- The evidence about the papers comes from the retained excerpts, previous review and verification rows. The old article digests cannot substitute for reading the original pages.
- The text search excluded 757 catalog objects unavailable locally. Other editions, variant wording or image-only text could escape detection.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T231152Z-recovery-evidence-provenance
kind: record
repository: CultureBotAI/TraitMech
title: What the two citations establish about recovery of movement
started_at: '2026-12-27T23:07:47Z'
finished_at: '2026-12-27T23:11:52Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent compared the saved source checks, examined the
    limits of group counts and prepared this review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Both URL citations trace to earlier manual checks. The first paper distinguishes
  initial immobility from subsequent group counts. The second reports recovery with
  conflicting wording about the final interval. These observations leave the cause
  unresolved.
scope:
  description: Review source identity, the evidence for recovery and support for a
    causal graph.
  selection: This class lacks a graph and both paper references were skipped by the
    automatic verifier.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000722
  exclusions:
  - target: Fresh reading of the published papers
    reason: The original papers and page images were unavailable in the local sources
      checked.
source:
  git_revision: 84746a9ec2d25bea3a866e182400a0d694722a30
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
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.json
    sha256: b4952b51e4f3353dc674ce9f9351580ad886bf81fb4ab1fd4c9209e9c98f91d5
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
  - path: data/traits/physiology/reversible_nematode_paralyzing_activity.yaml
    sha256: 8d362ad979cb65d806f2a76958753147f832caf656246469a206390a85d8362a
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
  - path: history/records/reversible_nematode_paralyzing_activity/2026-10-14T010522Z-codex-860a55.yaml
    sha256: 0246961184457578292805f765821673a71acb150e1b0a34093ddec857d1ac96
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
    sha256: bd36bd4c4ecb79c424aaffba2ec41a4360dbd7737f9231ed2d1a2696786630c8
    role: context
  - path: pages/traits/physiology/reversible_nematode_paralyzing_activity.html
    sha256: 7058dde1960db090771f674f6303c7d996177a9e23f9876e3752a9e9f7c174ac
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9fef2650cfcccf5d0ca46e0b85853aadb0c800a9adf767131333378aead84e02
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a5d1e907ccce62769833ed1879e0e296fe20bc9be8558cf0caf0b026f013ab76
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 437748489b542bd80291fc6505a7e0a56c73803bde820c793e832f1ef72f769b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json
    sha256: de073e94fa60e666a9668732a5da275ae64089f585aacdca7ccb3990c3cf2bd6
    role: context
  - path: reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.md
    sha256: 913e30e26cfcd42efe484142f66fdd333a492d3002260e21063f4853f2e09ac0
    role: context
  - path: reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.yaml
    sha256: fc0b20f79d5028505aacfc0df4b6902832c10151261754f474919f88caf6f896
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_reversible_nematode_paralyzing_activity_trait.py
    sha256: 47e34753322adf36973eca5888dc524fd587b611d55a4d2899f8998a4306fc48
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
  - path: tests/test_add_reversible_nematode_paralyzing_activity_trait.py
    sha256: 267c0df4dc59f140e94f0bdd959f3d91d5de9c266b7eb3417a6f1baccb0bd984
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
  target_id: traitmech:000722
  path: data/traits/physiology/reversible_nematode_paralyzing_activity.yaml
  label: reversible nematode-paralyzing activity
  ownership_note: Check the two URL citations and their retained source identities.
    Distinguish recovery of active movement from an observation of immobility and
    assess what the record can support causally.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The trait passed closed-schema validation.
  target_ids:
  - traitmech:000722
  command: just validate-strict data/traits/physiology/reversible_nematode_paralyzing_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 187 focused tests passed, including the original writer, citation checks
    and graph requirements.
  target_ids:
  - traitmech:000722
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py tests/test_add_reversible_nematode_paralyzing_activity_trait.py
    tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py tests/test_audit_canonical_examples.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The structural audit reported 11 previously recorded findings and no new
    findings.
  target_ids:
  - traitmech:000722
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The coverage audit passed for existing graphs. This record has no graph.
  target_ids:
  - traitmech:000722
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: All 706 findings were on the existing baseline. The automatic text check
    does not verify the cited URLs.
  target_ids:
  - traitmech:000722
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: history
  status: passed
  required: true
  summary: All 2,033 history links passed validation.
  target_ids:
  - traitmech:000722
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Repository checks
  status: passed
  required: true
  summary: The repository quality checks passed at the reviewed revision.
  target_ids:
  - traitmech:000722
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: Citation continuity and limits of aggregate counts
  status: passed
  required: true
  summary: All 64 inputs match the reviewed commit. Both URLs, excerpts and historical
    article digests agree across records. Enumerating 87,380 pairs of subsets of groups
    of size one to eight confirmed the overlap bounds for all 284 combinations of
    group size and marginal counts.
  target_ids:
  - traitmech:000722
  command: Offline comparison of the inspection, verification rows, prior review and
    exhaustive set intersections for group sizes one through eight
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/reversible_nematode_paralyzing_activity.yaml
  locator: Definition, evidence notes and two open discussions
  accessed_at: '2026-12-27T23:11:52Z'
  support: supports
  summary: The defining observation is recovery of active movement once exposure ends.
    The first evidence note distinguishes initial observations from later group counts.
    Neither note assigns a mechanism.
  snapshot_sha256: 8d362ad979cb65d806f2a76958753147f832caf656246469a206390a85d8362a
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.yaml
  locator: Source entries source-0 and source-1 and the recorded input hashes
  accessed_at: '2026-12-27T23:11:52Z'
  support: context_only
  summary: The October review identifies the two papers by URL and SHA-256. Its input
    hashes still match the trait and the verification file. The paper hashes identify
    the files previously read.
  snapshot_sha256: fc0b20f79d5028505aacfc0df4b6902832c10151261754f474919f88caf6f896
- evidence_id: first
  kind: record_content
  reference: research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json
  locator: Row 0, Kilama et al. (2007), abstract on page 215 and retained notes on
    Figure 1 and Table 2
  accessed_at: '2026-12-27T23:11:52Z'
  support: supports
  summary: The earlier assessment reports a match to the publisher abstract and the
    PDF. Figure 1 concerns initial immobility. The results and Table 2 address recovery.
    The observations are group counts.
  snapshot_sha256: de073e94fa60e666a9668732a5da275ae64089f585aacdca7ccb3990c3cf2bd6
- evidence_id: second
  kind: record_content
  reference: research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json
  locator: Row 1, Cayrol et al. (1989), Results on page 335 and retained notes on
    Figure 3
  accessed_at: '2026-12-27T23:11:52Z'
  support: supports
  summary: The saved check reports a visual match on the printed page. The extracted
    text misreads one word. The summary and results differ about inclusion of the
    final interval. The record preserves that difference.
  snapshot_sha256: de073e94fa60e666a9668732a5da275ae64089f585aacdca7ccb3990c3cf2bd6
- evidence_id: verification
  kind: record_content
  reference: research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json
  locator: Native verification report and both row verdicts
  accessed_at: '2026-12-27T23:11:52Z'
  support: context_only
  summary: The URL references produced zero native report rows. Both row verdicts
    record a skipped URL. The excerpts have a separate history of manual checks.
  snapshot_sha256: de073e94fa60e666a9668732a5da275ae64089f585aacdca7ccb3990c3cf2bd6
- evidence_id: files
  kind: search
  reference: Local worktree, reachable Git history and offline literature catalog
  locator: Recorded byte lengths and SHA-256 digests for two papers and 30 related
    files
  accessed_at: '2026-12-27T23:11:52Z'
  support: context_only
  summary: None of the 32 digests matched the files checked. Both original paper hashes
    remain available as historical identifiers only.
  snapshot_sha256: db3490c44ec302848331beaf0914bee0ba0d25f3a61f0729f2f4dab41b716beb
  search_scope: Compared lengths and candidate hashes across 158,704 regular files
    including hidden and ignored files, 588,053 Git blobs reachable from the reviewed
    revision and 1,840 local library objects. Excluded symlink traversal, other checkouts
    and remote storage.
- evidence_id: text
  kind: search
  reference: Local article text and supplements
  locator: Citation URLs, author and year combinations, distinctive phrases and wording
    about recovery
  accessed_at: '2026-12-27T23:11:52Z'
  support: context_only
  summary: The search found no alternate text matching the two citations or the selected
    wording.
  snapshot_sha256: b2f2be20eb93f86ae924432007f6320833b55995173746bb19e042ed599696c4
  search_scope: Searched 8,862 text units in 6,275 distinct local objects, including
    selected ZIP members, hidden files and ignored sources. Used searchable text layers
    without optical character recognition. Excluded unavailable objects, files over
    48 MiB, members over 16 MiB, nested archives and unsupported formats.
assessments:
- assessment_id: scope
  area: identity
  topic: Which observation defines the trait?
  outcome: supported
  summary: The trait belongs to the microorganism. It requires a reported return of
    active movement in the affected organism after exposure ends. An initial loss
    of movement alone leaves reversibility unknown.
  target_ids:
  - traitmech:000722
  evidence_ids:
  - record
  - first
  - second
- assessment_id: provenance
  area: provenance
  topic: Why do two citations yield zero automatic verification rows?
  outcome: supported
  summary: Both citations use URLs. The article landing page and the download link
    in the first row represent one paper. The second row identifies a different paper.
    The automatic verifier skipped both references. The archived review provides the
    link from each URL to its previously inspected paper.
  target_ids:
  - traitmech:000722
  evidence_ids:
  - prior
  - verification
  - first
  - second
- assessment_id: overlap
  area: quantity
  topic: Can group counts identify individual recoveries?
  outcome: supported
  summary: In a fixed group of N observed twice, let I count those initially immobile
    and A those active later. Between max(0, I + A − N) and min(I, A) individuals
    meet both conditions. At most N can belong to the union and the overlap cannot
    exceed either count. For example, when N is eight and both counts are four, the
    overlap can be any value from zero to four. This illustration uses no study values.
    Without linked observations the identities remain unknown.
  target_ids:
  - traitmech:000722
  evidence_ids:
  - record
  - first
- assessment_id: wording
  area: evidence
  topic: Do the archived checks establish a universal time limit?
  outcome: supported
  summary: The earlier reader checked the printed result where the text layer differs.
    The disagreement about the endpoint between the summary and results remains. The
    reported recovery does not establish a general cutoff.
  target_ids:
  - traitmech:000722
  evidence_ids:
  - record
  - prior
  - second
- assessment_id: access
  area: provenance
  topic: Can the historical readings be repeated locally?
  outcome: unknown
  summary: The retained excerpts and checks agree. The source search did not recover
    the original pages or an alternate text. A fresh reading of the figures remains
    outstanding.
  target_ids:
  - traitmech:000722
  evidence_ids:
  - files
  - text
  - verification
- assessment_id: mechanism
  area: graph
  topic: What causal relation can the local evidence support?
  outcome: unknown
  summary: The evidence describes a change in movement over time. It leaves the intervening
    microbial cause unresolved. Repeating the observations as successive nodes would
    add no explanation. Neither a specific molecular role nor a directly measured
    physical mechanism is established.
  target_ids:
  - traitmech:000722
  evidence_ids:
  - record
  - first
  - second
  - prior
findings:
- finding_id: mechanism
  issue_key: reversible-movement-causal-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The available evidence describes recovery but leaves the causal step open
  description: The original review and source checks distinguish the two outcomes.
    They do not establish what caused the change. Neither original article was available
    for fresh verification.
  target_ids:
  - traitmech:000722
  field_paths:
  - causal_graphs
  - discussions#reversible-nematode-paralysis-source-and-mechanism-limits
  evidence_ids:
  - record
  - prior
  - first
  - second
  - verification
  - files
  - text
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/reversible_nematode_paralyzing_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-primary
  description: Keep the causal graph open. If the original papers become available
    locally, check the reported endpoints and the evidence for any proposed causal
    relation separately.
  finding_ids:
  - mechanism
  target_ids:
  - traitmech:000722
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/reversible_nematode_paralyzing_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify which observations concern recovery and whether the data link individual
    outcomes. Preserve unresolved differences between the summary and the results.
  - Require direct support for each proposed causal step. A time sequence or an untested
    explanation is insufficient.
links:
- research/traits/physiology/reversible_nematode_paralyzing_activity-source-verification.json
- reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.yaml
limitations:
- The evidence about the papers comes from the retained excerpts, previous review
  and verification rows. The old article digests cannot substitute for reading the
  original pages.
- The text search excluded 757 catalog objects unavailable locally. Other editions,
  variant wording or image-only text could escape detection.
tags:
- microbiology
- evidence
```
