# What does a reduction in nematode egg hatching measure?

- Review: 20261227T055800Z-nematode-hatch-reduction
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T05:52:46Z
- Finished UTC: 2026-12-27T05:58:00Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A relative reduction in hatch depends on the control hatch proportion. It cannot establish the fraction of eggs that died. A second study reports a time absent from its figure legend. Neither the saved checks nor the additional local passages resolve the microbial cause.

## Scope And Provenance

Assess the denominator, observation interval, developmental stage and eligibility of local evidence for a causal graph.

Selection: This class lacks a graph and shares articles with records describing other outcomes.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a240c5840f3aa971b80b9eb19d2f51c274c59f05.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000723 | data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml | maintained | nematode egg-hatching inhibitory activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000723 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000723 | All 187 tests covering the original writer, examples, protein coverage and physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000723 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000723 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000723 | The corpus audit reported no new snippet findings. All 712 findings match the existing baseline. |
| Provenance and denominator checks | passed | True | traitmech:000723 | All 74 inputs match the reviewed commit. Both excerpts match their saved verification rows. Exact fraction arithmetic confirmed the conversion between relative and percentage-point differences for 1,750 pairs of proportions with positive control hatch. |

## Scientific And Domain Assessments

### What observation defines inhibition?

identity: supported. Targets: traitmech:000723.

Fewer eggs hatch by the stated observation time relative to a comparable control. This leaves open whether hatching was delayed or ultimately prevented.

### How does the reported reduction relate to the hatch proportion?

quantity: supported. Targets: traitmech:000723.

The first study divides the number hatched by the starting egg count. If control hatch is C and exposed hatch is E, a relative reduction r equals (C − E) / C for C above zero. The difference in percentage points is 100 × r × C. Without C the reported reduction determines neither absolute hatch proportion.

### Can the maximum be assigned to a day in the legend?

evidence: supported. Targets: traitmech:000723.

The second record note places the reported maximum at 120 hours, or day 5. The legend lists days 2, 4, 6, 8 and 10. Day 5 falls between two listed observations. Assigning the maximum to either day or interpolating it would add unsupported precision.

### Do these observations establish egg mortality?

evidence: supported. Targets: traitmech:000723.

A juvenile counted at hatch remains in the numerator regardless of movement. The condition of an unhatched egg cannot be inferred from that count, an image of deformation or a recovery observation on juveniles.

### Do the neighboring records add independent studies?

provenance: supported. Targets: traitmech:000723.

The two articles are distinct. Each appears again under a different outcome with matching source bytes. Those additional citations provide context for the measurements and add no independent replication.

### Can a microbial causal step be assigned?

graph: unknown. Targets: traitmech:000723.

The two historical checks support the interpretation of the reported endpoint. The additional local passages do not establish a specific microbial cause. A change in the fraction hatched alone cannot resolve the mechanism.

## Findings

### mechanism: The evidence establishes a hatch endpoint and leaves its cause open

major / open / confirmed; issue key: nematode-hatch-reduction-causal-evidence.

The original verification rows preserve two comparisons. The archived material available for this review does not support a causal step beyond the measured outcome. One report also leaves the time of the maximum unresolved.

## Recommended Actions And Acceptance Checks

### check-primary

Keep the graph open. When primary material is available locally, check the reported comparisons and any proposed causal relation against the original passages and figure labels.

- Identify the denominator, control and observation interval for each comparison. Leave the disputed maximum unassigned unless the source reconciles the times.
- Require independent support for any claim about egg viability and direct evidence for each proposed microbial causal step.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml; Definition, evidence notes and both open discussions | supports | The endpoint is a reduction in nematode egg hatching over a specified interval compared with an unexposed control. The record leaves egg viability and the microbial mechanism open. |
| prior | reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.yaml; Verdict and input hashes for the trait and verification file | context_only | The earlier review passed with limitations. Its recorded working tree hashes still match both files. That agreement establishes continuity of the record. |
| meyer | research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json; Row 0, Meyer et al. (2004), Results, printed page 28, PDF page 6 | partial | The historical visual comparison recorded a match on the typeset page. Text extraction lost a ligature and the native result remains UNRESOLVED. The record counts both moving and immobile juveniles as hatched. |
| saharan | research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json; Row 1, Saharan et al. (2023), Results, egg-hatching paragraph | partial | The historical check located the excerpt in the publisher HTML. NOT_IN_ABSTRACT describes the scope of the automated check. The record flags a discrepancy between Results and the Figure 3 legend. |
| companion | research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json; Meyer et al. source checksum and excerpt | context_only | The companion record cites a different passage in the same PDF. Its proportion of isolates has a different denominator from the fraction of eggs that hatched. |
| stage | research/traits/physiology/lethal_nematicidal_activity-source-verification.json; Saharan et al. source checksum and excerpt | context_only | The separate assessment of juvenile mortality shares the publisher HTML checksum. The excerpt and the developmental stage differ from those in the egg record. |
| xu | DOI:10.3389/fmicb.2021.617710; Xu et al., Introduction, second paragraph, and references B8 and B21 | context_only | The introduction credits the hatching comparison to Chen et al. (2012). The extracted paragraph repeats the same account. Another hit occurs in a reference title. Neither passage gives a new primary observation for a causal step. |
| host | Infomusa, volume 15, issues 1–2; PDF page 45, discussion of banana resistance | context_only | The passage discusses differences among banana varieties and secondary metabolites. It does not establish a microbial cause for the change in hatch. |
| files | Local worktree, Git history and literature catalog; Exact size and SHA-256 comparison for 28 distinct objects | context_only | The historical receipts identify the two articles and related materials, including page images. No matching bytes were found among 151,371 regular worktree files, 586,091 reachable Git blobs or the checked local literature objects. |
| text | Local article and supplement text; Identifiers, nematode names and terms for hatching, reduction or delay | context_only | Eleven text units matched. They included a duplicate paragraph, a cited result, a discussion of host resistance and unrelated uses of hatching terminology. None supplied a primary passage linking a microbial mechanism to this outcome. |

## Limits And Additional Notes

- This review relies on the earlier checks of the two cited papers for their printed and online text.
- The local search excluded 211 unavailable objects. Alternate wording, different editions and material without a text layer may escape the search.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T055800Z-nematode-hatch-reduction
kind: record
repository: CultureBotAI/TraitMech
title: What does a reduction in nematode egg hatching measure?
started_at: '2026-12-27T05:52:46Z'
finished_at: '2026-12-27T05:58:00Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent checked the historical source records, reviewed
    local passages and prepared this assessment.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A relative reduction in hatch depends on the control hatch proportion. It
  cannot establish the fraction of eggs that died. A second study reports a time absent
  from its figure legend. Neither the saved checks nor the additional local passages
  resolve the microbial cause.
scope:
  description: Assess the denominator, observation interval, developmental stage and
    eligibility of local evidence for a causal graph.
  selection: This class lacks a graph and shares articles with records describing
    other outcomes.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000723
  exclusions:
  - target: Fresh comparison with the two original articles
    reason: The historical checks were available locally. The original pages and figures
      could not be recovered for a new reading.
source:
  git_revision: a240c5840f3aa971b80b9eb19d2f51c274c59f05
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
    sha256: 811b97fa0d722b01f377293b42077d3420cda2fd9dd7d7e2f9c8f177e42e477b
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
  - path: data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml
    sha256: a81169517b303921c51a46feaf81257c7acf8eeaddaf40271c794e3ff360596a
    role: target
  - path: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
    sha256: c88e8b6c7b30ba6215ab23cd7e20fdf0349192a43ce2e210a711f8b981435c95
    role: context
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
  - path: history/records/nematode_egg_hatching_inhibitory_activity/2026-10-14T031430Z-codex-f597d7.yaml
    sha256: ae365d285cf93c9e74a42e0b8f5c18e33cb9fb664765d97e5dd74162a285d61c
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
    sha256: f3a7536d39e550669d69aa39a7c0a8b87123ccb7a44d0f73bc1e6c7ef464a31b
    role: context
  - path: pages/traits/physiology/nematode_egg_hatching_inhibitory_activity.html
    sha256: b2c1d16531a79e9b209b28c907dc70375d543f79c3fa0c5d8d59f6183194518f
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 71a0aad9f1b04a0d133d77a946d5412babb294220b372482cf78f8a473847602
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
  - path: research/egg-parasitism-causal-sources-2026-12-11.json
    sha256: 2c991fda2237d1a307f83189aded46dd66a15b624189f2a2c836e731748731cc
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-sources-2026-12-13.json
    sha256: 450e9d6e4b7c4fbfeb514f13715213f4bbb9ed688da23baee46abaa3b564917b
    role: context
  - path: research/palmelloid_formation-causal-sources-2026-12-16.json
    sha256: 34aef382ba3fc09d6bcb23a38c71eb8d4772b4152845a72ae21b746bb0833bf7
    role: context
  - path: research/ribophagy-contacts-sources-2026-12-27.json
    sha256: ead958f083cbe04188a55cfd1bafffedb70e93f121d249f4f1d5d65e5a3c2d31
    role: context
  - path: research/traits/physiology/lethal_nematicidal_activity-source-verification.json
    sha256: 7ad1e8d7c558e0e695cb9e942509eb7ae1f560ba6409e458dada4b696bfea78b
    role: context
  - path: research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json
    sha256: 7cf05642ba3d01c985cf524cd9c027ece482fc1c5934bcdcf832c678242b6993
    role: context
  - path: research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
    sha256: aa3d0c7d9fd9365e62fbe38552e1a112d0e36cee811090cdd2a681beddbc98ab
    role: context
  - path: reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.md
    sha256: e9404e1da78c49d72f21f5ce86587b55f17b8fc3b47f7b52f2217a7e09dc3925
    role: context
  - path: reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.yaml
    sha256: fdcc6a8a8bb5c131eb9f7d007d652e90fdc72e7db4b8dffb3c544b1b7626699b
    role: context
  - path: reviews/structured/20261227T054945Z-hatch-counts-and-intervals/review.md
    sha256: 42b0b07d6b919d087a0059960e595a47dbd8355e45ac4c5c525987e303a0bbaa
    role: context
  - path: reviews/structured/20261227T054945Z-hatch-counts-and-intervals/review.yaml
    sha256: 4835becdcaaa3fdfb197d3c5dec235da4813c9d237f2364abaebfe341175f7b4
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_nematode_egg_hatching_inhibitory_activity_trait.py
    sha256: cbd66286213231e7da3ad2b5bc8605f24a6552231c375718c77b0728c4bd333f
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
  - path: tests/test_add_nematode_egg_hatching_inhibitory_activity_trait.py
    sha256: f6f8c0c9baff9314fda4bb169f70e59744de382691d609e0e09bcb23c84e42bf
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
  target_id: traitmech:000723
  path: data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml
  label: nematode egg-hatching inhibitory activity
  ownership_note: Check what was counted, which denominator was used, and whether
    the cited observations distinguish fewer hatch events from losses or changes in
    juvenile movement. Evaluate support for a causal explanation.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000723
  command: just validate-strict data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 187 tests covering the original writer, examples, protein coverage
    and physical mechanism requirements passed.
  target_ids:
  - traitmech:000723
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py tests/test_add_nematode_egg_hatching_inhibitory_activity_trait.py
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
  - traitmech:000723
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
  - traitmech:000723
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
  - traitmech:000723
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: verification
  name: Provenance and denominator checks
  status: passed
  required: true
  summary: All 74 inputs match the reviewed commit. Both excerpts match their saved
    verification rows. Exact fraction arithmetic confirmed the conversion between
    relative and percentage-point differences for 1,750 pairs of proportions with
    positive control hatch.
  target_ids:
  - traitmech:000723
  command: Offline comparison of committed inputs, archived source checks and exact
    fractions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml
  locator: Definition, evidence notes and both open discussions
  accessed_at: '2026-12-27T05:58:00Z'
  support: supports
  summary: The endpoint is a reduction in nematode egg hatching over a specified interval
    compared with an unexposed control. The record leaves egg viability and the microbial
    mechanism open.
  snapshot_sha256: a81169517b303921c51a46feaf81257c7acf8eeaddaf40271c794e3ff360596a
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.yaml
  locator: Verdict and input hashes for the trait and verification file
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: The earlier review passed with limitations. Its recorded working tree hashes
    still match both files. That agreement establishes continuity of the record.
  snapshot_sha256: fdcc6a8a8bb5c131eb9f7d007d652e90fdc72e7db4b8dffb3c544b1b7626699b
- evidence_id: meyer
  kind: record_content
  reference: research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json
  locator: Row 0, Meyer et al. (2004), Results, printed page 28, PDF page 6
  accessed_at: '2026-12-27T05:58:00Z'
  support: partial
  summary: The historical visual comparison recorded a match on the typeset page.
    Text extraction lost a ligature and the native result remains UNRESOLVED. The
    record counts both moving and immobile juveniles as hatched.
  snapshot_sha256: 7cf05642ba3d01c985cf524cd9c027ece482fc1c5934bcdcf832c678242b6993
- evidence_id: saharan
  kind: record_content
  reference: research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json
  locator: Row 1, Saharan et al. (2023), Results, egg-hatching paragraph
  accessed_at: '2026-12-27T05:58:00Z'
  support: partial
  summary: The historical check located the excerpt in the publisher HTML. NOT_IN_ABSTRACT
    describes the scope of the automated check. The record flags a discrepancy between
    Results and the Figure 3 legend.
  snapshot_sha256: 7cf05642ba3d01c985cf524cd9c027ece482fc1c5934bcdcf832c678242b6993
- evidence_id: companion
  kind: record_content
  reference: research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
  locator: Meyer et al. source checksum and excerpt
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: The companion record cites a different passage in the same PDF. Its proportion
    of isolates has a different denominator from the fraction of eggs that hatched.
  snapshot_sha256: aa3d0c7d9fd9365e62fbe38552e1a112d0e36cee811090cdd2a681beddbc98ab
- evidence_id: stage
  kind: record_content
  reference: research/traits/physiology/lethal_nematicidal_activity-source-verification.json
  locator: Saharan et al. source checksum and excerpt
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: The separate assessment of juvenile mortality shares the publisher HTML
    checksum. The excerpt and the developmental stage differ from those in the egg
    record.
  snapshot_sha256: 7ad1e8d7c558e0e695cb9e942509eb7ae1f560ba6409e458dada4b696bfea78b
- evidence_id: xu
  kind: authority
  reference: DOI:10.3389/fmicb.2021.617710
  locator: Xu et al., Introduction, second paragraph, and references B8 and B21
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: The introduction credits the hatching comparison to Chen et al. (2012).
    The extracted paragraph repeats the same account. Another hit occurs in a reference
    title. Neither passage gives a new primary observation for a causal step.
  snapshot_sha256: 4353e844f1ef549588558520026a2a863a259ab021f4ba1c5cc22ea5b712f8d3
- evidence_id: host
  kind: authority
  reference: Infomusa, volume 15, issues 1–2
  locator: PDF page 45, discussion of banana resistance
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: The passage discusses differences among banana varieties and secondary
    metabolites. It does not establish a microbial cause for the change in hatch.
  snapshot_sha256: 302e55298733c71bb64d3e81c9766124323c06e5b42ccd3c564b8fc75f0e9be1
- evidence_id: files
  kind: search
  reference: Local worktree, Git history and literature catalog
  locator: Exact size and SHA-256 comparison for 28 distinct objects
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: The historical receipts identify the two articles and related materials,
    including page images. No matching bytes were found among 151,371 regular worktree
    files, 586,091 reachable Git blobs or the checked local literature objects.
  snapshot_sha256: e5fb0820f611de904c5aae1adaf01077fe71d8dd1b185764b0b2d01f49ce7d43
  search_scope: Included hidden and ignored regular files under this worktree, Git
    blobs reachable from the reviewed commit, the local catalog and cache paths for
    the recorded digests. Excluded symlink traversal and other checkouts. Different
    versions may have other hashes.
- evidence_id: text
  kind: search
  reference: Local article and supplement text
  locator: Identifiers, nematode names and terms for hatching, reduction or delay
  accessed_at: '2026-12-27T05:58:00Z'
  support: context_only
  summary: Eleven text units matched. They included a duplicate paragraph, a cited
    result, a discussion of host resistance and unrelated uses of hatching terminology.
    None supplied a primary passage linking a microbial mechanism to this outcome.
  snapshot_sha256: bd3314b2cec09be7c2af1ec81037e007f49370bab3260c60f067f21908cd2c5d
  search_scope: Searched 8,855 text units from 6,268 objects in the local source archive
    and literature cache, including hidden and ignored files and selected ZIP members.
    Used article identifiers and proximity searches. Skipped unavailable files, files
    above 48 MiB, members above 16 MiB and nested archives. No optical character recognition.
assessments:
- assessment_id: scope
  area: identity
  topic: What observation defines inhibition?
  outcome: supported
  summary: Fewer eggs hatch by the stated observation time relative to a comparable
    control. This leaves open whether hatching was delayed or ultimately prevented.
  target_ids:
  - traitmech:000723
  evidence_ids:
  - record
  - prior
- assessment_id: scale
  area: quantity
  topic: How does the reported reduction relate to the hatch proportion?
  outcome: supported
  summary: The first study divides the number hatched by the starting egg count. If
    control hatch is C and exposed hatch is E, a relative reduction r equals (C −
    E) / C for C above zero. The difference in percentage points is 100 × r × C. Without
    C the reported reduction determines neither absolute hatch proportion.
  target_ids:
  - traitmech:000723
  evidence_ids:
  - record
  - meyer
  - companion
- assessment_id: time
  area: evidence
  topic: Can the maximum be assigned to a day in the legend?
  outcome: supported
  summary: The second record note places the reported maximum at 120 hours, or day
    5. The legend lists days 2, 4, 6, 8 and 10. Day 5 falls between two listed observations.
    Assigning the maximum to either day or interpolating it would add unsupported
    precision.
  target_ids:
  - traitmech:000723
  evidence_ids:
  - record
  - saharan
- assessment_id: survival
  area: evidence
  topic: Do these observations establish egg mortality?
  outcome: supported
  summary: A juvenile counted at hatch remains in the numerator regardless of movement.
    The condition of an unhatched egg cannot be inferred from that count, an image
    of deformation or a recovery observation on juveniles.
  target_ids:
  - traitmech:000723
  evidence_ids:
  - record
  - meyer
  - saharan
  - stage
- assessment_id: reuse
  area: provenance
  topic: Do the neighboring records add independent studies?
  outcome: supported
  summary: The two articles are distinct. Each appears again under a different outcome
    with matching source bytes. Those additional citations provide context for the
    measurements and add no independent replication.
  target_ids:
  - traitmech:000723
  evidence_ids:
  - prior
  - meyer
  - saharan
  - companion
  - stage
- assessment_id: mechanism
  area: graph
  topic: Can a microbial causal step be assigned?
  outcome: unknown
  summary: The two historical checks support the interpretation of the reported endpoint.
    The additional local passages do not establish a specific microbial cause. A change
    in the fraction hatched alone cannot resolve the mechanism.
  target_ids:
  - traitmech:000723
  evidence_ids:
  - record
  - meyer
  - saharan
  - xu
  - host
  - files
  - text
findings:
- finding_id: mechanism
  issue_key: nematode-hatch-reduction-causal-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The evidence establishes a hatch endpoint and leaves its cause open
  description: The original verification rows preserve two comparisons. The archived
    material available for this review does not support a causal step beyond the measured
    outcome. One report also leaves the time of the maximum unresolved.
  target_ids:
  - traitmech:000723
  field_paths:
  - causal_graphs
  - discussions#nematode-egg-hatching-inhibition-source-and-mechanism-limits
  evidence_ids:
  - record
  - meyer
  - saharan
  - stage
  - xu
  - host
  - files
  - text
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-primary
  description: Keep the graph open. When primary material is available locally, check
    the reported comparisons and any proposed causal relation against the original
    passages and figure labels.
  finding_ids:
  - mechanism
  target_ids:
  - traitmech:000723
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_egg_hatching_inhibitory_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the denominator, control and observation interval for each comparison.
    Leave the disputed maximum unassigned unless the source reconciles the times.
  - Require independent support for any claim about egg viability and direct evidence
    for each proposed microbial causal step.
links:
- research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json
- reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.yaml
- research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
- research/traits/physiology/lethal_nematicidal_activity-source-verification.json
- research/egg-parasitism-causal-sources-2026-12-11.json
limitations:
- This review relies on the earlier checks of the two cited papers for their printed
  and online text.
- The local search excluded 211 unavailable objects. Alternate wording, different
  editions and material without a text layer may escape the search.
tags:
- microbiology
- evidence
```
