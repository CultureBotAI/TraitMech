# What does the reported percentage in the egg-hatching record measure?

- Review: 20261227T054945Z-hatch-counts-and-intervals
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T05:43:12Z
- Finished UTC: 2026-12-27T05:49:45Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The reported 5.9% describes the share of isolates meeting a study criterion. It gives neither the percentage of eggs that hatched nor the size of the hatching difference. A difference at one observation time can also arise when groups reach the same final proportion at different times. The mechanism remains unresolved.

## Scope And Provenance

Review the units, timing and source support for the microbial phenotype and the proposed scope of a causal explanation.

Selection: The record lacks a graph and shares a paper with the corresponding inhibition record. The companion receipt serves only to check source overlap.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fb5f8b0d3c0732cbc127a8aed5eb0461cc611404.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000724 | data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml | maintained | nematode egg-hatching stimulatory activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000724 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000724 | All 187 tests covering the original writer, examples, protein coverage and physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000724 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000724 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000724 | The corpus audit reported no new snippet findings. All 712 findings match the existing baseline. |
| Receipt and input comparison | passed | True | traitmech:000724 | All 73 inputs match the local Git revision. Both recorded excerpts match the historical verification rows. The shared PDF hash matches the companion receipt. Each additional reading was checked against its local file. |

## Scientific And Domain Assessments

### Whose trait is this?

identity: supported. Targets: traitmech:000724.

The microbial capability is defined by a difference in nematode emergence relative to a comparison group. An observation of hatching in a nematode genotype alone leaves the microbial contribution unspecified.

### What does 5.9% measure?

quantity: supported. Targets: traitmech:000724.

The numerator counts isolates that met a study criterion. The total of 253 comes from the notes. That total is consistent with the printed percentage, which cannot distinguish 253 from three other possible totals after rounding. Neither the fraction of eggs that hatched nor the size of a change in hatching can be read from 5.9%.

### Does a larger count at one time imply a larger final hatch proportion?

evidence: supported. Targets: traitmech:000724.

An earlier rise can produce a difference at the chosen time even if the two groups later reach the same proportion. The definition explicitly limits the comparison to an observation interval. The notes distinguish the timing of the count from the age of the material under study.

### Are the two records independent confirmations?

provenance: supported. Targets: traitmech:000724.

The stimulation and inhibition records cite the same PDF for different observations. Its typeset match was reported historically and the native text check remains unresolved. The second paper has its own abstract match. The archived checks have different scopes.

### Which other passages describe this endpoint?

scope: supported. Targets: traitmech:000724.

A report of reduced hatch has the opposite direction. Algal release concerns another organism. The host comparison measures emergence but does not compare the microbial influence. The records of these passages cannot be pooled.

### Can this evidence support a causal edge?

graph: unknown. Targets: traitmech:000724.

The original sources were unavailable for a new reading. The recorded percentages and study descriptions cannot distinguish competing explanations for the observed differences. The evidence supports retaining a time-limited definition while the mechanism remains open.

## Findings

### hatch: The evidence leaves the cause of the interval difference unresolved

major / open / confirmed; issue key: nematode-hatch-interval-evidence.

The earlier review documents the phenotype. The available material does not connect the observed difference to a particular microbial contribution. Neither an isolate percentage nor an endpoint measured at one time establishes the mechanism.

## Recommended Actions And Acceptance Checks

### check-interval

Leave the causal graph open. If the original texts become available locally, check the reported endpoints and the limits of each comparison before assessing a causal claim.

- Identify the unit and denominator of each reported percentage and preserve the observation interval.
- Keep the two papers and the observations in the companion record distinct. Require a verified primary passage for each proposed edge.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml; Definition and evidence notes | supports | The trait describes a microbial influence on the fraction of eggs that hatch within a stated interval. The notes distinguish the number of isolates in a category from the number of hatch events. |
| earlier | reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.yaml; Summary and source inputs | context_only | The author review passed with limitations. The hashes of the record and verification file still match. That review leaves the mechanism open. |
| first | research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json; First verification row and PDF receipt | partial | The earlier reading locates the passage on printed page 28. It records a visual match and a failed text-layer match at a word split across lines. The native result remains UNRESOLVED. |
| second | research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json; Second verification row and archive identifiers | partial | The historical check records a match to the abstract in publisher HTML and XML. The denominator in the associated assessment is the initial number of embryonated eggs. The notes describe variability across observations. |
| shared | research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json; First verification row, PDF digest and image list | context_only | Both records cite the same paper for opposite directions of change. The PDF and five retained source assets named in the stimulation record have matching hashes in the other verification file. These receipts do not supply an independent replication. |
| fractions | data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml; First evidence item and notes, integer denominator check | supports | The notes give a total of 253 isolates and a retested subset of 40. Dividing 15 by 253 gives 5.93% to two decimals. Using 40 instead gives 37.5%. At one decimal place, denominators 253 through 256 all yield 5.9%. The reported percentage alone cannot recover the count. |
| xu | DOI:10.3389/fmicb.2021.617710; Xu et al., second paragraph of the Introduction and reference B21 | context_only | The sentence about hatching describes a reduction in cited work. The other matching title is in the reference list. Its title alone cannot establish an effect. The extracted paragraph is a copy of the article text. |
| alga | DOI:10.1016/j.cub.2013.04.019; Opening account of the sporangium and the hatching paragraph in the Methods | context_only | The organism released from a sporangium is a daughter cell of Chlamydomonas. An occurrence of the word hatching in that account is unrelated to nematode eggs. |
| magazine | Infomusa, volume 15, issues 1–2; PDF page 45, passage on nematodes | context_only | The relevant passage describes reduced hatch. It does not document an increase over a control. |
| files | Local worktree, Git history and literature cache; Exact byte-length and SHA-256 comparison | context_only | The search checked 28 distinct hashes, including the PDF, extracted text, ten page images and alternate representations of the second paper. No match was found among 151,336 regular worktree files including hidden and ignored files, 586,089 reachable Git blobs or the checked local catalog and cache. |
| comparison | DOI:10.1038/s41556-024-01598-2; Chen et al., Results discussing Extended Data Figure 6g | context_only | The hatching comparison concerns differences between nematode genotypes. The measured outcome is relevant, but the comparison does not isolate a microbial contribution. |
| search | Local article and supplement text; Text from 6,268 objects including selected archive members | context_only | The proximity search returned four matches. One was a duplicate extraction. The broader search found 26 text units from 17 objects. Hatching terminology also occurred in citations, author names, unrelated species and discussions of developmental stages. The search supplies no new primary passage for an edge. |

## Limits And Additional Notes

- The recorded text matches, word split and figure checks for the original studies belong to the earlier review. The arithmetic uses the total recorded in the notes.
- The local text search covered PDF text layers and selected archive members. It omitted 211 catalog objects unavailable locally, oversized files and image-only content. Other wording or other editions could yield different results.
- The extra readings assess whether a passage addresses this record. They do not provide a general review of the other organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T054945Z-hatch-counts-and-intervals
kind: record
repository: CultureBotAI/TraitMech
title: What does the reported percentage in the egg-hatching record measure?
started_at: '2026-12-27T05:43:12Z'
finished_at: '2026-12-27T05:49:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent checked the available evidence, assessed the
    comparisons and wrote the review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The reported 5.9% describes the share of isolates meeting a study criterion.
  It gives neither the percentage of eggs that hatched nor the size of the hatching
  difference. A difference at one observation time can also arise when groups reach
  the same final proportion at different times. The mechanism remains unresolved.
scope:
  description: Review the units, timing and source support for the microbial phenotype
    and the proposed scope of a causal explanation.
  selection: The record lacks a graph and shares a paper with the corresponding inhibition
    record. The companion receipt serves only to check source overlap.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000724
  exclusions:
  - target: Original studies cited in the record
    reason: Only their earlier verification information was available for this review.
  - target: The companion trait
    reason: The source identity comparison does not assess the companion record as
      a target.
source:
  git_revision: fb5f8b0d3c0732cbc127a8aed5eb0461cc611404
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
    role: context
  - path: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
    sha256: c88e8b6c7b30ba6215ab23cd7e20fdf0349192a43ce2e210a711f8b981435c95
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
  - path: history/records/nematode_egg_hatching_stimulatory_activity/2026-10-14T060657Z-codex-b4a201.yaml
    sha256: 44e960c1627dce2f79b972485a5e72c1e0cf6fef6f930adf59993ec35d923d6b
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
  - path: pages/traits/physiology/nematode_egg_hatching_stimulatory_activity.html
    sha256: 28d3b9513b4944352c496331912b0546f6c07cccd7d64378df20b9699cbe542b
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
  - path: reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.md
    sha256: 550b621a98ac99a2aa0aefa4e89fdcf4cb97312bb3f677b06b1488559567821b
    role: context
  - path: reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.yaml
    sha256: 8883287d2c66dc7af8b80845e253047c19cbf74b1770a8f973bbb6d36262bb4e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_nematode_egg_hatching_stimulatory_activity_trait.py
    sha256: 916ebe2f0ec05a4f96fe1dc5463743b8ba16ddf0e4e0a1a63eae701b89c70909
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
  - path: tests/test_add_nematode_egg_hatching_stimulatory_activity_trait.py
    sha256: e1ebe583449c535916791b18b13fa06c73641450dc91e64137ac48a4149c407b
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
  target_id: traitmech:000724
  path: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
  label: nematode egg-hatching stimulatory activity
  ownership_note: Check the observation interval and the unit of each reported percentage.
    Distinguish the evidence for a difference at a particular time from evidence about
    final hatch and its mechanism.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000724
  command: just validate-strict data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 187 tests covering the original writer, examples, protein coverage
    and physical mechanism requirements passed.
  target_ids:
  - traitmech:000724
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py tests/test_add_nematode_egg_hatching_stimulatory_activity_trait.py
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
  - traitmech:000724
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
  - traitmech:000724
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
  - traitmech:000724
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: verification
  name: Receipt and input comparison
  status: passed
  required: true
  summary: All 73 inputs match the local Git revision. Both recorded excerpts match
    the historical verification rows. The shared PDF hash matches the companion receipt.
    Each additional reading was checked against its local file.
  target_ids:
  - traitmech:000724
  command: Offline comparison of record, request receipts, local text and committed
    inputs
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
  locator: Definition and evidence notes
  accessed_at: '2026-12-27T05:49:45Z'
  support: supports
  summary: The trait describes a microbial influence on the fraction of eggs that
    hatch within a stated interval. The notes distinguish the number of isolates in
    a category from the number of hatch events.
  snapshot_sha256: c88e8b6c7b30ba6215ab23cd7e20fdf0349192a43ce2e210a711f8b981435c95
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.yaml
  locator: Summary and source inputs
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The author review passed with limitations. The hashes of the record and
    verification file still match. That review leaves the mechanism open.
  snapshot_sha256: 8883287d2c66dc7af8b80845e253047c19cbf74b1770a8f973bbb6d36262bb4e
- evidence_id: first
  kind: record_content
  reference: research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
  locator: First verification row and PDF receipt
  accessed_at: '2026-12-27T05:49:45Z'
  support: partial
  summary: The earlier reading locates the passage on printed page 28. It records
    a visual match and a failed text-layer match at a word split across lines. The
    native result remains UNRESOLVED.
  snapshot_sha256: aa3d0c7d9fd9365e62fbe38552e1a112d0e36cee811090cdd2a681beddbc98ab
- evidence_id: second
  kind: record_content
  reference: research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
  locator: Second verification row and archive identifiers
  accessed_at: '2026-12-27T05:49:45Z'
  support: partial
  summary: The historical check records a match to the abstract in publisher HTML
    and XML. The denominator in the associated assessment is the initial number of
    embryonated eggs. The notes describe variability across observations.
  snapshot_sha256: aa3d0c7d9fd9365e62fbe38552e1a112d0e36cee811090cdd2a681beddbc98ab
- evidence_id: shared
  kind: record_content
  reference: research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json
  locator: First verification row, PDF digest and image list
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: Both records cite the same paper for opposite directions of change. The
    PDF and five retained source assets named in the stimulation record have matching
    hashes in the other verification file. These receipts do not supply an independent
    replication.
  snapshot_sha256: 7cf05642ba3d01c985cf524cd9c027ece482fc1c5934bcdcf832c678242b6993
- evidence_id: fractions
  kind: validation
  reference: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
  locator: First evidence item and notes, integer denominator check
  accessed_at: '2026-12-27T05:49:45Z'
  support: supports
  summary: The notes give a total of 253 isolates and a retested subset of 40. Dividing
    15 by 253 gives 5.93% to two decimals. Using 40 instead gives 37.5%. At one decimal
    place, denominators 253 through 256 all yield 5.9%. The reported percentage alone
    cannot recover the count.
  snapshot_sha256: c88e8b6c7b30ba6215ab23cd7e20fdf0349192a43ce2e210a711f8b981435c95
- evidence_id: xu
  kind: authority
  reference: DOI:10.3389/fmicb.2021.617710
  locator: Xu et al., second paragraph of the Introduction and reference B21
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The sentence about hatching describes a reduction in cited work. The other
    matching title is in the reference list. Its title alone cannot establish an effect.
    The extracted paragraph is a copy of the article text.
  snapshot_sha256: 4353e844f1ef549588558520026a2a863a259ab021f4ba1c5cc22ea5b712f8d3
- evidence_id: alga
  kind: primary_source
  reference: DOI:10.1016/j.cub.2013.04.019
  locator: Opening account of the sporangium and the hatching paragraph in the Methods
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The organism released from a sporangium is a daughter cell of Chlamydomonas.
    An occurrence of the word hatching in that account is unrelated to nematode eggs.
  snapshot_sha256: 149d72f52616c1a1b493a50d3f17b3ae606a8e7d30402fc18c99bdc32d122814
- evidence_id: magazine
  kind: authority
  reference: Infomusa, volume 15, issues 1–2
  locator: PDF page 45, passage on nematodes
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The relevant passage describes reduced hatch. It does not document an increase
    over a control.
  snapshot_sha256: 302e55298733c71bb64d3e81c9766124323c06e5b42ccd3c564b8fc75f0e9be1
- evidence_id: files
  kind: search
  reference: Local worktree, Git history and literature cache
  locator: Exact byte-length and SHA-256 comparison
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The search checked 28 distinct hashes, including the PDF, extracted text,
    ten page images and alternate representations of the second paper. No match was
    found among 151,336 regular worktree files including hidden and ignored files,
    586,089 reachable Git blobs or the checked local catalog and cache.
  snapshot_sha256: dd476fd7f15cfe246820a96aa7c446fe1418da3551831230c2a6b40de703da70
  search_scope: Checked all regular files under this worktree, including hidden and
    ignored paths, and Git blobs reachable from the recorded revision by size and
    SHA-256. Checked the local catalog and exact object paths. No symlink traversal.
    A different edition could have a different digest.
- evidence_id: comparison
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Chen et al., Results discussing Extended Data Figure 6g
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The hatching comparison concerns differences between nematode genotypes.
    The measured outcome is relevant, but the comparison does not isolate a microbial
    contribution.
  snapshot_sha256: aed981ef9b663a1af14807954b7c4bafa1a1610113a6412c448e51bf968ce7bf
- evidence_id: search
  kind: search
  reference: Local article and supplement text
  locator: Text from 6,268 objects including selected archive members
  accessed_at: '2026-12-27T05:49:45Z'
  support: context_only
  summary: The proximity search returned four matches. One was a duplicate extraction.
    The broader search found 26 text units from 17 objects. Hatching terminology also
    occurred in citations, author names, unrelated species and discussions of developmental
    stages. The search supplies no new primary passage for an edge.
  snapshot_sha256: bc48721d0adb526e0c05194ab8d43cef3c9ada684d70314028fd95461b962235
  search_scope: Checked article identifiers, hatching terms and nematode names in
    8,855 text units including hidden and ignored local source files and cached library
    content. Compared proximity with occurrence anywhere in each unit. Omitted unavailable
    objects, large files and nested archives. No optical character recognition.
assessments:
- assessment_id: bearer
  area: identity
  topic: Whose trait is this?
  outcome: supported
  summary: The microbial capability is defined by a difference in nematode emergence
    relative to a comparison group. An observation of hatching in a nematode genotype
    alone leaves the microbial contribution unspecified.
  target_ids:
  - traitmech:000724
  evidence_ids:
  - record
  - comparison
- assessment_id: fraction
  area: quantity
  topic: What does 5.9% measure?
  outcome: supported
  summary: The numerator counts isolates that met a study criterion. The total of
    253 comes from the notes. That total is consistent with the printed percentage,
    which cannot distinguish 253 from three other possible totals after rounding.
    Neither the fraction of eggs that hatched nor the size of a change in hatching
    can be read from 5.9%.
  target_ids:
  - traitmech:000724
  evidence_ids:
  - record
  - fractions
  - first
- assessment_id: time
  area: evidence
  topic: Does a larger count at one time imply a larger final hatch proportion?
  outcome: supported
  summary: An earlier rise can produce a difference at the chosen time even if the
    two groups later reach the same proportion. The definition explicitly limits the
    comparison to an observation interval. The notes distinguish the timing of the
    count from the age of the material under study.
  target_ids:
  - traitmech:000724
  evidence_ids:
  - record
  - first
  - second
- assessment_id: provenance
  area: provenance
  topic: Are the two records independent confirmations?
  outcome: supported
  summary: The stimulation and inhibition records cite the same PDF for different
    observations. Its typeset match was reported historically and the native text
    check remains unresolved. The second paper has its own abstract match. The archived
    checks have different scopes.
  target_ids:
  - traitmech:000724
  evidence_ids:
  - first
  - second
  - shared
  - earlier
- assessment_id: screen
  area: scope
  topic: Which other passages describe this endpoint?
  outcome: supported
  summary: A report of reduced hatch has the opposite direction. Algal release concerns
    another organism. The host comparison measures emergence but does not compare
    the microbial influence. The records of these passages cannot be pooled.
  target_ids:
  - traitmech:000724
  evidence_ids:
  - alga
  - xu
  - magazine
  - comparison
  - search
- assessment_id: eligible
  area: graph
  topic: Can this evidence support a causal edge?
  outcome: unknown
  summary: The original sources were unavailable for a new reading. The recorded percentages
    and study descriptions cannot distinguish competing explanations for the observed
    differences. The evidence supports retaining a time-limited definition while the
    mechanism remains open.
  target_ids:
  - traitmech:000724
  evidence_ids:
  - first
  - second
  - files
  - search
  - record
findings:
- finding_id: hatch
  issue_key: nematode-hatch-interval-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The evidence leaves the cause of the interval difference unresolved
  description: The earlier review documents the phenotype. The available material
    does not connect the observed difference to a particular microbial contribution.
    Neither an isolate percentage nor an endpoint measured at one time establishes
    the mechanism.
  target_ids:
  - traitmech:000724
  field_paths:
  - causal_graphs
  - discussions#nematode-egg-hatching-stimulation-source-and-mechanism-limits
  evidence_ids:
  - record
  - first
  - second
  - comparison
  - files
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-interval
  description: Leave the causal graph open. If the original texts become available
    locally, check the reported endpoints and the limits of each comparison before
    assessing a causal claim.
  finding_ids:
  - hatch
  target_ids:
  - traitmech:000724
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_egg_hatching_stimulatory_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the unit and denominator of each reported percentage and preserve the
    observation interval.
  - Keep the two papers and the observations in the companion record distinct. Require
    a verified primary passage for each proposed edge.
links:
- research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
- reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.yaml
- research/traits/physiology/nematode_egg_hatching_inhibitory_activity-source-verification.json
- research/egg-parasitism-causal-sources-2026-12-11.json
- research/palmelloid_formation-causal-sources-2026-12-16.json
- research/ribophagy-contacts-sources-2026-12-27.json
limitations:
- The recorded text matches, word split and figure checks for the original studies
  belong to the earlier review. The arithmetic uses the total recorded in the notes.
- The local text search covered PDF text layers and selected archive members. It omitted
  211 catalog objects unavailable locally, oversized files and image-only content.
  Other wording or other editions could yield different results.
- The extra readings assess whether a passage addresses this record. They do not provide
  a general review of the other organisms.
tags:
- microbiology
- measurement
- evidence
```
