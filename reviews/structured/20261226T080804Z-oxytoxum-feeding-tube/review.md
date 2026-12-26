# What moves prey contents through the feeding tube of Oxytoxum?

- Review: 20261226T080804Z-oxytoxum-feeding-tube
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T08:06:26Z
- Finished UTC: 2026-12-26T08:08:04Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Currents carry prey to the feeding region. Cryptophyte plastids deform as material passes through the peduncle. These observations distinguish prey delivery and passage, leaving the cause of inward transfer unresolved. The trait remains unchanged.

## Scope And Provenance

Review the physical evidence for aspiration in the Oxytoxum example and compare the reports of transfer through a tube and ingestion of entire cells.

Selection: The two archived primary studies address different stages of feeding by the same species.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6b51075c8a7105b8c38aa5ea18f8860fa8e04f59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000631 | data/traits/physiology/myzocytosis.yaml | maintained | myzocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000631 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000631 | All 39 tests covering the myzocytosis record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000631 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000631 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000631 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article and input verification | passed | True | traitmech:000631 | All 55 repository inputs matched their Git blobs. Both article files matched the prior source inventory. The second record excerpt matched the original Results. The archived 2012 citation has no article body, and the 2023 abstract remains unchecked. |

## Scientific And Domain Assessments

### How can uptake through the tube be recognized?

identity: supported. Targets: traitmech:000631.

The passage of cryptophyte material through the peduncle supports the definition. The authors observed more nearly intact cells of other prey inside food vacuoles after engulfment at the same site. The epitype study shows why disappearance of all visible prey is also ambiguous. The route of entry distinguishes these observations.

### Which isolate supplied the images?

grounding: supported. Targets: traitmech:000631.

The culture description assigns the imaging to SPMC98 and molecular data to SPMC100. The Figure 1 and Figure 2 captions name SPMC98. The independent images of K-AC-E10 come from a different isolate. The existing qualification of the canonical example should stand.

### Does the current that brings prey to the feeder also extract its contents?

graph: concern. Targets: traitmech:000631.

The reported current carries prey to the front of the cell. The report describes contact and then transfer, but does not trace that external current through the feeding tube. The observation of the longitudinal flagellum touching prey leaves its role open. A causal path from prey delivery to aspiration would require another observation linking these events.

### Does deformation account for the inward movement?

evidence: supported. Targets: traitmech:000631.

The authors describe two continuous parts of the peduncle, the inner one next to the food vacuole. Plastids deform during transit. The observation constrains the shape of the cargo in the passage. It cannot establish that this deformation drives the movement. The independent report of feeding through a tube also leaves the driving process open.

## Findings

### inward-transfer: The driver of transfer after attachment remains unresolved

major / open / confirmed; issue key: myzocytosis-driving-process-after-attachment.

The feeding accounts establish delivery, attachment and passage. The studies do not identify a physical process that draws the material in or a protein that drives transfer in the imaged isolate. An edge from narrowing to aspiration would reverse the evidence for deformation during transit.

## Recommended Actions And Acceptance Checks

### review-transfer-driver

Check for direct evidence linking a physical or molecular driver to inward movement in a named feeder.

- Distinguish transport after attachment from the encounter current and from whole-prey engulfment at the same site.
- For a molecular claim, verify the protein identity and its functional role in the same feeder. Keep the imaging and molecular isolates distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| oxypmc | DOI:10.1111/jeu.13050; Cooney et al., Maintenance cultures, Figures 1 and 2 captions, peduncle description, Nutrition and feeding behavior and discussion of feeding modes. | partial | The transverse flagellum creates currents that carry prey to the front of the cell. The authors report that cryptophytes shrank over 20–40 seconds while material passed through the peduncle. Plastids changed shape during passage. The same region also serves as a site of whole-cell uptake for other prey. |
| epipmc | DOI:10.1038/s41598-024-56848-y; Gottschling et al., General morphology and behaviour, Figure 1Y–Z caption and account of the seven feeding observations. | partial | The authors saw attachment followed by transfer through an extended tube. No visible prey remnants remained. The figure caption identifies K-AC-E10 and Rhodomonas salina. The paper reports the path and duration of uptake without measuring the force that drives it. |

## Limits And Additional Notes

- The archived article text and captions were available. The supplementary image of SPMC98 and the video of K-AC-E10 were not independently checked in this review.
- Only the Oxytoxum excerpt in evidence[1] was verified here. The 2012 archive lacked the article body and the 2023 abstract was outside the available source pair. No new taxonomy check was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T080804Z-oxytoxum-feeding-tube
kind: record
repository: CultureBotAI/TraitMech
title: What moves prey contents through the feeding tube of Oxytoxum?
started_at: '2026-12-26T08:06:26Z'
finished_at: '2026-12-26T08:08:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the two archived primary articles, their
    figure captions and the isolate assignments against the previous assessment.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Currents carry prey to the feeding region. Cryptophyte plastids deform as
  material passes through the peduncle. These observations distinguish prey delivery
  and passage, leaving the cause of inward transfer unresolved. The trait remains
  unchanged.
scope:
  description: Review the physical evidence for aspiration in the Oxytoxum example
    and compare the reports of transfer through a tube and ingestion of entire cells.
  selection: The two archived primary studies address different stages of feeding
    by the same species.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000631
  exclusions:
  - target: Other organisms and the feeding hierarchy
    reason: The review addresses the two Oxytoxum studies and the canonical example.
  - target: Sequence-based functional assignment
    reason: The molecular data came from a different isolate and the two studies do
      not establish a force-generating protein.
source:
  git_revision: 6b51075c8a7105b8c38aa5ea18f8860fa8e04f59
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
    sha256: edf2ef68a7a754bc0b05db5b71ad92ab65934aa1a2a20f0b929644f461fe13b7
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
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: f19a51c942d6a585ef44252829d84ff18d18fc95337b6264bfed9b44d31d2ef7
    role: target
  - path: data/traits/physiology/pallium_feeding.yaml
    sha256: 250ddde1d434dd852d78b4e3ca49aba47828af5241940ff070db3e3a5aa7e27d
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phagotrophy.yaml
    sha256: 18e485fd9bbadfd4331ae729ca7506b4e87f5bbbce1ca1e3376605616a54831a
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
  - path: history/records/myzocytosis/2026-10-06T005010Z-codex-1b70ed.yaml
    sha256: 0b5034b34755472339248b0e4e5439be324c655c7103b8fe645d1a68b80b1422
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
  - path: pages/traits/physiology/myzocytosis.html
    sha256: 31a1dd920fb238b62b02b6a2da89e2bbed712fb615214cf6f5e8c49c843b72de
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e5204b137f103e5bd5afe93ffda616b69388df1e446a906bab78891c4730ff71
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1c55efb05fe3a16498e6bcc4b9d321ad7fa70574aee3f9acdbcd17399e1f5591
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b0074e7956dda3629b8902d8c4c98a7306c1c4ad5c6c074ab0a5b3df4466f08e
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.json
    sha256: b4c671d3b252d8616271d2e623fc93192821fb61bec112adec6dabec4f60d9d4
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.md
    sha256: 4ff7b2641c1b0630a6bda84be1c6321134767fade88d1b6072dee6d797a91a65
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_myzocytosis_trait.py
    sha256: 764fedf8cb1123c5db31a849169b462efe7117495666912f77800d6309f28f59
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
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
  - path: tests/test_add_myzocytosis_trait.py
    sha256: a2840515d12cef53bf66784b77c78fd4fb0025fb39b49468f51165c5d43dcb0a
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/myzocytosis.yaml
  target_id: traitmech:000631
  label: myzocytosis
  ownership_note: Compare uptake through a feeding tube with engulfment. Check direct
    evidence from a free-living marine dinoflagellate and distinguish the tube from
    the force moving the prey contents.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000631
  command: just validate-strict data/traits/physiology/myzocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 39 tests covering the myzocytosis record and the physical mechanism
    requirements passed.
  target_ids:
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_add_myzocytosis_trait.py
    tests/test_physical_mechanism.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus graph audit reported no new blocking findings. The selected
    record has no graph to test.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: The corpus audit reported no new snippet findings. All 759 findings match
    the existing baseline.
  target_ids:
  - traitmech:000631
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 55 repository inputs matched their Git blobs. Both article files matched
    the prior source inventory. The second record excerpt matched the original Results.
    The archived 2012 citation has no article body, and the 2023 abstract remains
    unchecked.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/peduncle-m5-v1640/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: oxypmc
  kind: primary_source
  reference: DOI:10.1111/jeu.13050
  locator: Cooney et al., Maintenance cultures, Figures 1 and 2 captions, peduncle
    description, Nutrition and feeding behavior and discussion of feeding modes.
  accessed_at: '2026-12-26T08:08:04Z'
  support: partial
  summary: The transverse flagellum creates currents that carry prey to the front
    of the cell. The authors report that cryptophytes shrank over 20–40 seconds while
    material passed through the peduncle. Plastids changed shape during passage. The
    same region also serves as a site of whole-cell uptake for other prey.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: epipmc
  kind: primary_source
  reference: DOI:10.1038/s41598-024-56848-y
  locator: Gottschling et al., General morphology and behaviour, Figure 1Y–Z caption
    and account of the seven feeding observations.
  accessed_at: '2026-12-26T08:08:04Z'
  support: partial
  summary: The authors saw attachment followed by transfer through an extended tube.
    No visible prey remnants remained. The figure caption identifies K-AC-E10 and
    Rhodomonas salina. The paper reports the path and duration of uptake without measuring
    the force that drives it.
  snapshot_sha256: 6290ce61e2c2e61bb1d31e5c3e71a445551c6a1cc0d7db49622e30206614559b
assessments:
- assessment_id: route
  area: identity
  topic: How can uptake through the tube be recognized?
  outcome: supported
  summary: The passage of cryptophyte material through the peduncle supports the definition.
    The authors observed more nearly intact cells of other prey inside food vacuoles
    after engulfment at the same site. The epitype study shows why disappearance of
    all visible prey is also ambiguous. The route of entry distinguishes these observations.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxypmc
  - epipmc
- assessment_id: isolate
  area: grounding
  topic: Which isolate supplied the images?
  outcome: supported
  summary: The culture description assigns the imaging to SPMC98 and molecular data
    to SPMC100. The Figure 1 and Figure 2 captions name SPMC98. The independent images
    of K-AC-E10 come from a different isolate. The existing qualification of the canonical
    example should stand.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxypmc
  - epipmc
- assessment_id: delivery
  area: graph
  topic: Does the current that brings prey to the feeder also extract its contents?
  outcome: concern
  summary: The reported current carries prey to the front of the cell. The report
    describes contact and then transfer, but does not trace that external current
    through the feeding tube. The observation of the longitudinal flagellum touching
    prey leaves its role open. A causal path from prey delivery to aspiration would
    require another observation linking these events.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxypmc
- assessment_id: deformation
  area: evidence
  topic: Does deformation account for the inward movement?
  outcome: supported
  summary: The authors describe two continuous parts of the peduncle, the inner one
    next to the food vacuole. Plastids deform during transit. The observation constrains
    the shape of the cargo in the passage. It cannot establish that this deformation
    drives the movement. The independent report of feeding through a tube also leaves
    the driving process open.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxypmc
  - epipmc
findings:
- finding_id: inward-transfer
  issue_key: myzocytosis-driving-process-after-attachment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The driver of transfer after attachment remains unresolved
  description: The feeding accounts establish delivery, attachment and passage. The
    studies do not identify a physical process that draws the material in or a protein
    that drives transfer in the imaged isolate. An edge from narrowing to aspiration
    would reverse the evidence for deformation during transit.
  target_ids:
  - traitmech:000631
  field_paths:
  - causal_graphs
  - discussions#myzocytosis-native-feeding-mechanism
  evidence_ids:
  - oxypmc
  - epipmc
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
actions:
- action_id: review-transfer-driver
  description: Check for direct evidence linking a physical or molecular driver to
    inward movement in a named feeder.
  finding_ids:
  - inward-transfer
  target_ids:
  - traitmech:000631
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish transport after attachment from the encounter current and from whole-prey
    engulfment at the same site.
  - For a molecular claim, verify the protein identity and its functional role in
    the same feeder. Keep the imaging and molecular isolates distinct.
links:
- research/myzocytosis-mechanism-assessment-2026-12-17.md
limitations:
- The archived article text and captions were available. The supplementary image of
  SPMC98 and the video of K-AC-E10 were not independently checked in this review.
- Only the Oxytoxum excerpt in evidence[1] was verified here. The 2012 archive lacked
  the article body and the 2023 abstract was outside the available source pair. No
  new taxonomy check was made.
tags:
- microbiology
- dinoflagellates
- myzocytosis
```
