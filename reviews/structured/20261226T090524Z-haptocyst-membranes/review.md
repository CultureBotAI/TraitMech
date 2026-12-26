# Which membranes become continuous during haptocyst discharge?

- Review: 20261226T090524Z-haptocyst-membranes
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:04:27Z
- Finished UTC: 2026-12-26T09:05:24Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Benwitz describes continuity between the haptocyst and tentacle membranes. The internal structures reach the prey surface. The observations in Acineta establish attachment. Neither summary resolves the cause of release in a verified natural example.

## Scope And Provenance

Check the release claim, identify both membranes, and distinguish the evidence for discharge from that for attachment and ingestion.

Selection: Both existing citations have archived summaries. The graphless record raises a question about the physical route of release.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 36f1774eaba78529b532728c3dd92d0a4a5926ea.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000686 | data/traits/physiology/haptocyst_discharge.yaml | maintained | haptocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000686 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000686 | All 47 tests covering the haptocyst record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000686 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000686 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000686 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article and input verification | passed | True | traitmech:000686 | All 55 inspected inputs match their Git blobs. The two archived summaries match their recorded checksums. Both existing excerpts match after whitespace normalization. The NIES copy identifies Benwitz by author, title, journal, pages and year. It does not print the DOI. |

## Scientific And Domain Assessments

### What shows that material reached the exterior?

identity: supported. Targets: traitmech:000686.

The Benwitz abstract connects discharge after contact with the presence of internal haptocyst structures at the surface of the prey. Their position supports the release phenotype. Identifying resting organelles alone would leave release unresolved.

### Which membrane pair becomes continuous?

evidence: supported. Targets: traitmech:000686.

Both membranes belong to the suctorian. One encloses the organelle and the other bounds its tentacle. The perforation is in the prey pellicle. It is a separate opening from any pore connecting the haptocyst lumen to the exterior. Benwitz explicitly excludes fusion of the two cells.

### Which claim does the second species support?

scope: supported. Targets: traitmech:000686.

Bardele and Grell connect the organelle with attachment in Acineta. The proposed lining of the inner tube concerns the passage of cytoplasm during feeding. This study does not independently show how haptocyst contents leave the tentacle. The observations cannot establish the fusion pore required for the broader exocytosis placement across the class.

### How precisely can the observations be assigned?

grounding: supported. Targets: traitmech:000686.

The two summaries name separate species. Only the Ephelota summary documents release at the prey interface. The archived summaries provide no collection history for an assay culture. There is no verified natural example to anchor a graph in these inputs.

### What makes the contents move out of the organelle?

graph: concern. Targets: traitmech:000686.

Membrane continuity and the exposed internal structures distinguish the two sides of the event. These summaries leave open how the contents move and whether a particular physical change drives release. Contact precedes discharge in the description. The attachment result in Acineta cannot supply that missing cause in Ephelota.

## Findings

### release-driver: The reported change in membrane continuity leaves the cause of discharge open

major / open / confirmed; issue key: haptocyst-discharge-release-evidence.

The available summaries establish the destination of released structures and a separate attachment observation. They do not identify a physical driver or a protein with a causal role in release in a verified natural example.

## Recommended Actions And Acceptance Checks

### check-release

Check the original discharge observations and the provenance of the observed organism together.

- Tie direct evidence of release to a taxonomically verified natural example from the same study.
- Distinguish a change responsible for release from attachment to the prey and the later ingestion step. Require functional evidence and verified identity for any protein assignment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| benabs | DOI:10.1515/znc-1984-7-821; Benwitz (1984), reproduced English abstract, NIES reference 4538, https://www.nies.go.jp/chiiki1/protoz/refere/id4999/4538.htm. Definition and evidence[0]. | supports | In Ephelota gemmipara the organelle membrane becomes continuous with the plasma membrane of the feeding tentacle. Inner structures attach to the perforated surface of the prey. The author specifically excludes fusion between the plasma membranes of the two organisms in this observation. |
| grellabs | DOI:10.1007/BF00331480; Bardele and Grell (1967), publisher Summary, points 1–3 and corresponding German summary. Record evidence[1]. | context_only | In Acineta tuberosa the authors identify haptocysts at the tentacle tip and attribute attachment to them. They present an explanation of the inner tube during ingestion as a hypothesis. |

## Limits And Additional Notes

- The Benwitz DOI follows the earlier source assessment. The NIES reproduction supplies bibliographic details and the abstract but omits the DOI. No independent DOI lookup was made.
- No culture accession or taxonomy was independently verified. No full paper, figure or protein assignment was assessed.
- The review concerns the two archived summaries. The trait remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T090524Z-haptocyst-membranes
kind: record
repository: CultureBotAI/TraitMech
title: Which membranes become continuous during haptocyst discharge?
started_at: '2026-12-26T09:04:27Z'
finished_at: '2026-12-26T09:05:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the existing evidence, the archived Benwitz
    abstract and the publisher summary of Bardele and Grell.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Benwitz describes continuity between the haptocyst and tentacle membranes.
  The internal structures reach the prey surface. The observations in Acineta establish
  attachment. Neither summary resolves the cause of release in a verified natural
  example.
scope:
  description: Check the release claim, identify both membranes, and distinguish the
    evidence for discharge from that for attachment and ingestion.
  selection: Both existing citations have archived summaries. The graphless record
    raises a question about the physical route of release.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000686
  exclusions:
  - target: Original figures and methods
    reason: The two retained sources contain an abstract and an article summary.
  - target: Class-wide parentage and nomenclature
    reason: The observations concern two species and address different parts of feeding.
source:
  git_revision: 36f1774eaba78529b532728c3dd92d0a4a5926ea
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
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
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: bb52b273be59f347628c18aebfbd4ce2a9811eeab9188dd1964a4646633b4e49
    role: target
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: 1c64bf19f9b8386a8d465bb374c1d171e6f4c81ef73fe77cc0d0b43d0b4b1683
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 01fa93d47af8678cb058c0b4e4218978b7efc8c487bd2ce4c8ca29aa36038bd4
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
  - path: history/records/haptocyst_discharge/2026-10-10T015213Z-codex-64152c.yaml
    sha256: 67045a9cc54ada58810e93c5ec2f93819adf70c59a59a40c576b18fa68abd66c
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
  - path: pages/traits/physiology/haptocyst_discharge.html
    sha256: 07cedb4e0a04a63300ebb1a08a53ea8ee0083b86e6686881ebf35d341208ea73
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 970c527f3bc3b98d4e1425f093a3e1a54da05cba9ebdf60bbb0df3ea4b30d990
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cdfaa62211da33eccc87eef0fdea4d35785014f4cd01bff6e748be09c7e04794
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3d7c9a454d06ae52c8663a37acfa04e16c463737bc21c23f8ca8aa10bb2de12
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
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 24c4f8584f36846aa667d1b67a486a5f89f3f24ff6a1912f191d075db044ce5c
    role: context
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.md
    sha256: 1178286b5700554a6881ceaa95c14fdaf79e56ccf1b2bca5f8c38a3749fff00d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_haptocyst_discharge_trait.py
    sha256: cd235348e5768c1b651b28eefe00a9e9db3646ca22b3313262f0d6c4c44bed7c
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
  - path: tests/test_add_haptocyst_discharge_trait.py
    sha256: 735e222166e40c6dc37ba483be5b90043391aa8f69a52ee4414a50c75c0330c1
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/haptocyst_discharge.yaml
  target_id: traitmech:000686
  label: haptocyst discharge
  ownership_note: Review contact, release and attachment separately in suctorian ciliates.
    Distinguish observations of the prey interface from evidence about the protein
    that controls discharge.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000686
  command: just validate-strict data/traits/physiology/haptocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 47 tests covering the haptocyst record and the physical mechanism requirements
    passed.
  target_ids:
  - traitmech:000686
  command: uv run --offline pytest -q --tb=short tests/test_add_haptocyst_discharge_trait.py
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
  - traitmech:000686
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
  - traitmech:000686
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
  - traitmech:000686
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 55 inspected inputs match their Git blobs. The two archived summaries
    match their recorded checksums. Both existing excerpts match after whitespace
    normalization. The NIES copy identifies Benwitz by author, title, journal, pages
    and year. It does not print the DOI.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-m5-v1647/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: benabs
  kind: primary_source
  reference: DOI:10.1515/znc-1984-7-821
  locator: Benwitz (1984), reproduced English abstract, NIES reference 4538, https://www.nies.go.jp/chiiki1/protoz/refere/id4999/4538.htm.
    Definition and evidence[0].
  accessed_at: '2026-12-26T09:04:30Z'
  support: supports
  summary: In Ephelota gemmipara the organelle membrane becomes continuous with the
    plasma membrane of the feeding tentacle. Inner structures attach to the perforated
    surface of the prey. The author specifically excludes fusion between the plasma
    membranes of the two organisms in this observation.
  snapshot_sha256: 07392bb9d5b8d34d6567f010635cbf325becb3d65de80c4a3a46d8911dc1a6be
- evidence_id: grellabs
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: Bardele and Grell (1967), publisher Summary, points 1–3 and corresponding
    German summary. Record evidence[1].
  accessed_at: '2026-12-26T09:04:32Z'
  support: context_only
  summary: In Acineta tuberosa the authors identify haptocysts at the tentacle tip
    and attribute attachment to them. They present an explanation of the inner tube
    during ingestion as a hypothesis.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
assessments:
- assessment_id: event
  area: identity
  topic: What shows that material reached the exterior?
  outcome: supported
  summary: The Benwitz abstract connects discharge after contact with the presence
    of internal haptocyst structures at the surface of the prey. Their position supports
    the release phenotype. Identifying resting organelles alone would leave release
    unresolved.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - benabs
- assessment_id: interface
  area: evidence
  topic: Which membrane pair becomes continuous?
  outcome: supported
  summary: Both membranes belong to the suctorian. One encloses the organelle and
    the other bounds its tentacle. The perforation is in the prey pellicle. It is
    a separate opening from any pore connecting the haptocyst lumen to the exterior.
    Benwitz explicitly excludes fusion of the two cells.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - benabs
- assessment_id: comparison
  area: scope
  topic: Which claim does the second species support?
  outcome: supported
  summary: Bardele and Grell connect the organelle with attachment in Acineta. The
    proposed lining of the inner tube concerns the passage of cytoplasm during feeding.
    This study does not independently show how haptocyst contents leave the tentacle.
    The observations cannot establish the fusion pore required for the broader exocytosis
    placement across the class.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - grellabs
  - benabs
- assessment_id: organism
  area: grounding
  topic: How precisely can the observations be assigned?
  outcome: supported
  summary: The two summaries name separate species. Only the Ephelota summary documents
    release at the prey interface. The archived summaries provide no collection history
    for an assay culture. There is no verified natural example to anchor a graph in
    these inputs.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - benabs
  - grellabs
- assessment_id: mechanism
  area: graph
  topic: What makes the contents move out of the organelle?
  outcome: concern
  summary: Membrane continuity and the exposed internal structures distinguish the
    two sides of the event. These summaries leave open how the contents move and whether
    a particular physical change drives release. Contact precedes discharge in the
    description. The attachment result in Acineta cannot supply that missing cause
    in Ephelota.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - benabs
  - grellabs
findings:
- finding_id: release-driver
  issue_key: haptocyst-discharge-release-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The reported change in membrane continuity leaves the cause of discharge
    open
  description: The available summaries establish the destination of released structures
    and a separate attachment observation. They do not identify a physical driver
    or a protein with a causal role in release in a verified natural example.
  target_ids:
  - traitmech:000686
  field_paths:
  - causal_graphs
  - canonical_examples
  - discussions#haptocyst-discharge-provenance-and-mechanism
  evidence_ids:
  - benabs
  - grellabs
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/haptocyst_discharge.yaml
    role: authoritative trait record
actions:
- action_id: check-release
  description: Check the original discharge observations and the provenance of the
    observed organism together.
  finding_ids:
  - release-driver
  target_ids:
  - traitmech:000686
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/haptocyst_discharge.yaml
    role: authoritative trait record
  acceptance_checks:
  - Tie direct evidence of release to a taxonomically verified natural example from
    the same study.
  - Distinguish a change responsible for release from attachment to the prey and the
    later ingestion step. Require functional evidence and verified identity for any
    protein assignment.
links:
- research/haptocyst_discharge-mechanism-assessment-2026-12-17.json
- research/haptocyst_discharge-mechanism-assessment-2026-12-17.md
limitations:
- The Benwitz DOI follows the earlier source assessment. The NIES reproduction supplies
  bibliographic details and the abstract but omits the DOI. No independent DOI lookup
  was made.
- No culture accession or taxonomy was independently verified. No full paper, figure
  or protein assignment was assessed.
- The review concerns the two archived summaries. The trait remains unchanged.
tags:
- microbiology
- ciliates
- haptocysts
```
