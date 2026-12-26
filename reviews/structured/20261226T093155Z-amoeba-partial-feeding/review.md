# Was the target alive when the amoeba took a piece?

- Review: 20261226T093155Z-amoeba-partial-feeding
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:30:46Z
- Finished UTC: 2026-12-26T09:31:55Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The historical review describes feeding on a living cell. The first primary abstract describes the feeding cup in Amoeba and Chaos. The second describes Dictyostelium taking pieces of another cell. These summaries leave the cause and timing of fragment removal unresolved. The record remains unchanged.

## Scope And Provenance

Assess the free-living amoeba examples in the previous source assessment. Check the species, target state and evidence of partial ingestion separately.

Selection: A review table and its narrative refer to two studies with primary abstracts in the local archive.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a1f41c98e9fda2be17120cad908146e96660bf9a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000633 | data/traits/physiology/trogocytosis.yaml | maintained | trogocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000633 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000633 | All 39 tests covering the trogocytosis record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000633 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000633 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000633 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article identity and citation checks | passed | True | traitmech:000633 | All 55 inspected inputs match their Git blobs. The three archived sources agree with their recorded checksums and article identifiers. References 5 and 7 in the review match the two primary abstracts. The historical download labeled as a PDF contained HTML and was excluded. |

## Scientific And Domain Assessments

### Which observations would satisfy the definition?

identity: supported. Targets: traitmech:000633.

The same feeding event must connect direct contact, removal and uptake of a discrete portion, and a target still alive at that time. A feeding cup by itself is consistent with ordinary engulfment. A smaller portion alone cannot distinguish feeding on a live cell from scavenging.

### Which references describe each amoeba?

evidence: supported. Targets: traitmech:000633.

Table 1 assigns references 3 and 4 to Amoeba proteus and reference 5 to Chaos carolinensis. The narrative attributes the later observations to both species. The abstract of reference 5 confirms that both were examined. The table therefore cannot be used as an exhaustive list of the species in that study.

### What establishes that the target was alive?

scope: concern. Targets: traitmech:000633.

The historical review explicitly calls the cell alive. The available abstract of the same microscopy paper focuses on cup structure and omits that observation. The slime mold abstract supports feeding in pieces, but the timing of target death remains unresolved there. The two primary abstracts concern different organisms.

### Can the filament network identify a molecular actor?

grounding: concern. Targets: traitmech:000633.

The microscopy abstract describes shape and position. It does not establish the molecular identity of the filaments. A protein assignment based on the appearance of the network would exceed the evidence.

### Does the structure of the cup explain how a fragment separates?

graph: concern. Targets: traitmech:000633.

The differences across the cup surface identify a region of interest. The abstract does not show that those differences detach part of a living cell. The observation of feeding in pieces in Dictyostelium cannot supply a causal step for Amoeba or Chaos.

## Findings

### living-target: The available primary summaries leave target viability during fragment removal unresolved

major / open / confirmed; issue key: free-living-amoebae-uptake.

The historical account adds a claim about a living target. The primary abstracts establish cup structure in two free-living amoebae and partial feeding in a slime mold. These observations cannot be combined into a mechanism in any one of the three species.

## Recommended Actions And Acceptance Checks

### trace-event

Evaluate each species against the original feeding observations before adding a graph for a free-living amoeba.

- Link partial uptake to a living target during the same observed event. Distinguish historical interpretation from what the original images and text establish.
- Verify a cause of separation in that species independently of the appearance of a feeding cup. Check the identity and provenance of any proposed example.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| reviewpmc | doi:10.3390/cells10112975; Nakada-Tsukui and Nozaki, historical account of free-living amoebae, Table 1 and references 3 to 7. https://pmc-oa-opendata.s3.amazonaws.com/PMC8616307.1/PMC8616307.1.xml | context_only | The review distinguishes early illustrations of partial feeding from later microscopy. The authors describe nibbling of a live cell in the later work. The table cites different papers for Amoeba proteus and Chaos carolinensis. |
| jeonref | doi:10.1111/j.1550-7408.1983.tb01416.x; Jeon and Jeon (1983), abstract in the Crossref record, reference 5 of the historical account. https://api.crossref.org/works/10.1111/j.1550-7408.1983.tb01416.x | supports | The microscopy abstract names both Amoeba proteus and Chaos carolinensis. The walls of feeding cups facing the prey contain a prominent network of thin filaments and a more condensed surface coat. The authors describe phagocytosis. |
| cavmed | doi:10.1016/s0014-4827(85)80006-9; Waddell and Vogel (1985), PubMed abstract, reference 7 of the historical account. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=4029272&amp;retmode=xml | supports | Dictyostelium caveatum begins feeding on other amoebae of equal or greater size by taking pieces. The abstract does not report the state of the target at the instant each piece is taken. |

## Limits And Additional Notes

- The early illustrations and the original microscopy images were unavailable in the checked materials. The statement about the living target is attributed to the review.
- The two primary comparisons use abstracts. No new species identifiers or protein assignments were verified. The offline catalog returned no entries for the three identifiers.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T093155Z-amoeba-partial-feeding
kind: record
repository: CultureBotAI/TraitMech
title: Was the target alive when the amoeba took a piece?
started_at: '2026-12-26T09:30:46Z'
finished_at: '2026-12-26T09:31:55Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the historical narrative, its table and
    bibliography against two archived abstracts.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The historical review describes feeding on a living cell. The first primary
  abstract describes the feeding cup in Amoeba and Chaos. The second describes Dictyostelium
  taking pieces of another cell. These summaries leave the cause and timing of fragment
  removal unresolved. The record remains unchanged.
scope:
  description: Assess the free-living amoeba examples in the previous source assessment.
    Check the species, target state and evidence of partial ingestion separately.
  selection: A review table and its narrative refer to two studies with primary abstracts
    in the local archive.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000633
  exclusions:
  - target: The existing example and both record excerpts
    reason: Their sources concern a different organism. The review is confined to
      the three free-living amoebae.
  - target: Other examples in the historical review
    reason: Only the passages, rows and citations relevant to the free-living amoebae
      were assessed.
source:
  git_revision: a1f41c98e9fda2be17120cad908146e96660bf9a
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
  - path: data/traits/physiology/endocytosis.yaml
    sha256: d600b7807bb86ec53f9e6f4ad94f8cdf2c558796b4aecccaefd9c86ea73b60c1
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: f19a51c942d6a585ef44252829d84ff18d18fc95337b6264bfed9b44d31d2ef7
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/trogocytosis.yaml
    sha256: 4216391d2fa2e78d1e0231da46349ba760c7307822f28bf4b473105984ef818d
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
  - path: history/records/trogocytosis/2026-10-06T031704Z-codex-65c8f7.yaml
    sha256: cbe4162a395af6c15c58065abc0eea5581fef3d962e187e311646a10f89f8559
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
  - path: pages/traits/physiology/trogocytosis.html
    sha256: 5f1e9729b15763c8f74f1ba7d338bb2c8efb63833e752b5a0da03eab284c3138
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
  - path: research/trogocytosis-mechanism-assessment-2026-12-17.json
    sha256: 651f762b0e539dfb26272f45631138187686a913e8629f7f24f0d2259cf4e842
    role: context
  - path: research/trogocytosis-mechanism-assessment-2026-12-17.md
    sha256: 353050f42897d83e0d6387e7956c2173374e2b27c1607fb7b325170af8901507
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_trogocytosis_trait.py
    sha256: 5d76b1809db8cb267befa0efe8ef6b7f5b8e8c22bb9074406faa3ec4a10a2888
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
  - path: tests/test_add_trogocytosis_trait.py
    sha256: 7cbcf5f9ea3c192ff94f085addfc768cb764dd6808059e423c83381095b29ddc
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/trogocytosis.yaml
  target_id: traitmech:000633
  label: trogocytosis
  ownership_note: Examine observations of partial ingestion of living ciliates by
    free-living amoebae. Distinguish direct observations, historical interpretation
    and molecular evidence in the species described.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000633
  command: just validate-strict data/traits/physiology/trogocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 39 tests covering the trogocytosis record and the physical mechanism
    requirements passed.
  target_ids:
  - traitmech:000633
  command: uv run --offline pytest -q --tb=short tests/test_add_trogocytosis_trait.py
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
  - traitmech:000633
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
  - traitmech:000633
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
  - traitmech:000633
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article identity and citation checks
  status: passed
  required: true
  summary: All 55 inspected inputs match their Git blobs. The three archived sources
    agree with their recorded checksums and article identifiers. References 5 and
    7 in the review match the two primary abstracts. The historical download labeled
    as a PDF contained HTML and was excluded.
  target_ids:
  - traitmech:000633
  command: .venv/bin/python .temp/causal-20261210/amoebae-m5-v1652/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: reviewpmc
  kind: authority
  reference: doi:10.3390/cells10112975
  locator: Nakada-Tsukui and Nozaki, historical account of free-living amoebae, Table
    1 and references 3 to 7. https://pmc-oa-opendata.s3.amazonaws.com/PMC8616307.1/PMC8616307.1.xml
  accessed_at: '2026-12-26T09:30:54Z'
  support: context_only
  summary: The review distinguishes early illustrations of partial feeding from later
    microscopy. The authors describe nibbling of a live cell in the later work. The
    table cites different papers for Amoeba proteus and Chaos carolinensis.
  snapshot_sha256: 34d56943119688d49bf514fc512c4ba5d8b2d085036baf1316cd5025cad8352a
- evidence_id: jeonref
  kind: primary_source
  reference: doi:10.1111/j.1550-7408.1983.tb01416.x
  locator: Jeon and Jeon (1983), abstract in the Crossref record, reference 5 of the
    historical account. https://api.crossref.org/works/10.1111/j.1550-7408.1983.tb01416.x
  accessed_at: '2026-12-26T09:30:55Z'
  support: supports
  summary: The microscopy abstract names both Amoeba proteus and Chaos carolinensis.
    The walls of feeding cups facing the prey contain a prominent network of thin
    filaments and a more condensed surface coat. The authors describe phagocytosis.
  snapshot_sha256: 0d175e749f7e52f9d42a4c4b0cb070d6a9879a106e4369320608ef17f6d14155
- evidence_id: cavmed
  kind: primary_source
  reference: doi:10.1016/s0014-4827(85)80006-9
  locator: Waddell and Vogel (1985), PubMed abstract, reference 7 of the historical
    account. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=4029272&retmode=xml
  accessed_at: '2026-12-26T09:30:57Z'
  support: supports
  summary: Dictyostelium caveatum begins feeding on other amoebae of equal or greater
    size by taking pieces. The abstract does not report the state of the target at
    the instant each piece is taken.
  snapshot_sha256: 7c4813a13dd54f81b2f9973cf2017b284c35547423d311a39161d1e75fec644b
assessments:
- assessment_id: definition
  area: identity
  topic: Which observations would satisfy the definition?
  outcome: supported
  summary: The same feeding event must connect direct contact, removal and uptake
    of a discrete portion, and a target still alive at that time. A feeding cup by
    itself is consistent with ordinary engulfment. A smaller portion alone cannot
    distinguish feeding on a live cell from scavenging.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - reviewpmc
  - jeonref
  - cavmed
- assessment_id: mapping
  area: evidence
  topic: Which references describe each amoeba?
  outcome: supported
  summary: Table 1 assigns references 3 and 4 to Amoeba proteus and reference 5 to
    Chaos carolinensis. The narrative attributes the later observations to both species.
    The abstract of reference 5 confirms that both were examined. The table therefore
    cannot be used as an exhaustive list of the species in that study.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - reviewpmc
  - jeonref
- assessment_id: timing
  area: scope
  topic: What establishes that the target was alive?
  outcome: concern
  summary: The historical review explicitly calls the cell alive. The available abstract
    of the same microscopy paper focuses on cup structure and omits that observation.
    The slime mold abstract supports feeding in pieces, but the timing of target death
    remains unresolved there. The two primary abstracts concern different organisms.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - reviewpmc
  - jeonref
  - cavmed
- assessment_id: grounding
  area: grounding
  topic: Can the filament network identify a molecular actor?
  outcome: concern
  summary: The microscopy abstract describes shape and position. It does not establish
    the molecular identity of the filaments. A protein assignment based on the appearance
    of the network would exceed the evidence.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - jeonref
- assessment_id: force
  area: graph
  topic: Does the structure of the cup explain how a fragment separates?
  outcome: concern
  summary: The differences across the cup surface identify a region of interest. The
    abstract does not show that those differences detach part of a living cell. The
    observation of feeding in pieces in Dictyostelium cannot supply a causal step
    for Amoeba or Chaos.
  target_ids:
  - traitmech:000633
  evidence_ids:
  - jeonref
  - cavmed
findings:
- finding_id: living-target
  issue_key: free-living-amoebae-uptake
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The available primary summaries leave target viability during fragment removal
    unresolved
  description: The historical account adds a claim about a living target. The primary
    abstracts establish cup structure in two free-living amoebae and partial feeding
    in a slime mold. These observations cannot be combined into a mechanism in any
    one of the three species.
  target_ids:
  - traitmech:000633
  field_paths:
  - causal_graphs
  - discussions#trogocytosis-native-mechanism
  evidence_ids:
  - reviewpmc
  - jeonref
  - cavmed
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/trogocytosis.yaml
    role: authoritative trait record
actions:
- action_id: trace-event
  description: Evaluate each species against the original feeding observations before
    adding a graph for a free-living amoeba.
  finding_ids:
  - living-target
  target_ids:
  - traitmech:000633
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/trogocytosis.yaml
    role: authoritative trait record
  acceptance_checks:
  - Link partial uptake to a living target during the same observed event. Distinguish
    historical interpretation from what the original images and text establish.
  - Verify a cause of separation in that species independently of the appearance of
    a feeding cup. Check the identity and provenance of any proposed example.
links:
- research/trogocytosis-mechanism-assessment-2026-12-17.json
- research/trogocytosis-mechanism-assessment-2026-12-17.md
limitations:
- The early illustrations and the original microscopy images were unavailable in the
  checked materials. The statement about the living target is attributed to the review.
- The two primary comparisons use abstracts. No new species identifiers or protein
  assignments were verified. The offline catalog returned no entries for the three
  identifiers.
tags:
- microbiology
- amoebae
- feeding
```
