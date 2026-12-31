# Which prey nucleus does a daughter ciliate inherit?

- Review: 20261226T075637Z-mesodinium-prey-nuclear-fate
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:54:36Z
- Finished UTC: 2026-12-26T07:56:37Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The studies support retention and transcriptional use of prey nuclei. The Danish population counts constrain how many nuclei persist. They cannot identify which nucleus a daughter inherits. The record remains unchanged.

## Scope And Provenance

Review the current excerpts and example, physical inheritance model and evidence of nuclear function.

Selection: This graphless record has archived evidence for acquisition, use and several possible routes through cell division.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 68befcf2f4d49f8c5743e22b815a7a23f701f5cd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000630 | data/traits/physiology/karyoklepty.yaml | maintained | karyoklepty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000630 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000630 | All 38 tests covering the karyoklepty record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000630 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000630 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000630 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article and input verification | passed | True | traitmech:000630 | All 57 inspected repository files match their Git blobs. The eleven archived inputs match their recorded checksums. The three existing excerpts match the article text or the respective scientific abstracts. |

## Scientific And Domain Assessments

### What establishes nuclear use?

identity: supported. Targets: traitmech:000630.

The existing definition requires retention and use. Transcription from retained nuclei supports use. DNA detection or plastid retention alone would leave that question open. The first two record excerpts preserve this distinction.

### Which observations belong to the example?

grounding: supported. Targets: traitmech:000630.

The 2017 Methods link MBL-DK2009 to prey K-0434. The species identifiers agree with the two archived taxonomy entries. The study supports the additional prey nuclei described in evidence[2]. The later transcription experiment used another prey strain.

### Does the nuclear count establish inheritance?

graph: concern. Targets: traitmech:000630.

As prey declined, the combined count of extra and centered prey nuclei per unit volume stayed relatively stable. This constrains net change in the population. It cannot tell whether a particular daughter received the parental centered nucleus or acquired a new centered nucleus from a peripheral one. Figure 9 combines an explicit model with snapshots at different times.

### Can the accounts of enlargement be combined?

scope: supported. Targets: traitmech:000630.

The Danish authors report no observed fusion between extra and centered nuclei among more than 2,100 extra and 600 centered nuclei. Rare events could be missed. The Korean observations concern a different isolate and do not resolve inheritance in the Danish one.

### Does a close count match imply transmission of an intact pair?

evidence: supported. Targets: traitmech:000630.

The supplement records numbers of distinguishable organelles per cell. Even a perfect match of counts would not identify individual organelles in descendants. The day 21 mean has only two observations. The article, figure and supplement represent a single study in another host.

## Findings

### nuclear-fate: The origin of a daughter cell’s centered prey nucleus remains unresolved

major / open / confirmed; issue key: karyoklepty-origin-of-centered-prey-nuclei-in-daughters.

The evidence supports selective retention and transcription. The images and counts do not distinguish transfer of an existing centered nucleus from replacement by another prey nucleus in an individual daughter. The expression measurements do not establish a causal role for a particular protein in either route.

## Recommended Actions And Acceptance Checks

### verify-nuclear-fate

Look for evidence linking an identified prey nucleus to its fate in a specified host and donor pair.

- For an inheritance claim, distinguish continuity of the parental nucleus from replacement, fusion or division. Preserve the host and prey strain identities.
- For a molecular route, require a functional link to nuclear retention or use and an independently verified protein assignment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| prey2017xml | DOI:10.3389/fmicb.2017.00423; 2017 study, culture identity, fixed-cell microscopy, Results for Figure 5D–F, Figure 9 caption and discussion of prey nucleus division. | partial | In the Danish isolate, the fraction of hosts with a centered prey nucleus rose from below 10% to above 80% by day four after refeeding. The authors saw no sign of division among more than 600 centered nuclei. They distinguish the proposed transfer to one daughter from images of different fixed cells. |
| rubrum | source:uniprot:taxonomy-704171-json; Archived UniProt Taxonomy entry 704171, scientific name. | supports | The host species is Mesodinium rubrum. |
| teleaulax | source:uniprot:taxonomy-77931-json; Archived UniProt Taxonomy entry 77931, scientific name. | supports | The donor species is Teleaulax amphioxeia. |
| johnson2007med | DOI:10.1038/nature05496; Johnson et al., PMID 17251979, abstract. | supports | The authors report transcription from retained cryptophyte nuclei and a dependence of plastid performance on repeated acquisition in the system studied. |
| expression2015xml | DOI:10.1186/s12864-015-2052-9; 2015 transcriptome study, Background, Antarctic strain identifiers and discussion of replication. | supports | The article names the process and compares expression in an Antarctic host and Geminigera prey. The authors report a lack of biological replicates. |
| control2021pdf | DOI:10.1038/s41396-020-00830-9; 2021 study, abstract and culture identities on PDF pages 1–2. | context_only | The Danish host code recurs with prey K-1837. The light response of transcripts in free prey changed after sequestration. The prey strain differs from K-0434 in the 2017 study. |
| fusionpub | DOI:10.1016/j.hal.2016.09.002; Ultrastructural study of the Korean isolate, indexed abstract. | partial | An increase in nuclear size accompanied a fall in number. The authors suggest fusion in Mesodinium cf. rubrum. The abstract does not trace a merger of two labeled nuclei. |
| arraypub | DOI:10.1016/j.hal.2015.12.004; Microarray time series, indexed abstract on transcription and division. | partial | The authors report transcription over 13 weeks and loosely synchronized division of prey nuclei and plastids with the host. The abstract does not identify every dividing nucleus as a centered one. |
| chamae2026 | DOI:10.1093/ismejo/wrag204; 2026 study, host NRMC-1802, Figure 1 caption and discussion of organelle loss. | context_only | The ciliate Mesodinium chamaeleon retains prey nuclei and plastids together. The authors discuss loss by digestion, removal or dilution during host division. |
| chamafigs | DOI:10.1093/ismejo/wrag204; Same 2026 study, page 5, Figure 1 caption. | context_only | The caption identifies a series of observations across feeding states. It does not document a parent and its two daughters. |
| chamasupp | DOI:10.1093/ismejo/wrag204; Same study, original supplementary Figure S1A–B in FigS1_final_wrag204.png. | context_only | Panel A reports a mean of one prey nucleus on day 21 from two cells. In panel B the counts cluster near the line of equality, with some departures. The fitted line has R² of 0.966. This association does not specify how the organelles pass to daughters. |

## Limits And Additional Notes

- The 2007, Korean and microarray accounts were assessed through abstracts. The 2017 observations were reviewed through text and captions. The actual count plot examined here was Figure S1 from the 2026 study.
- The observations span multiple host and prey strains. A conclusion specific to one pair cannot resolve a different pair. No new taxonomy or protein lookup was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T075637Z-mesodinium-prey-nuclear-fate
kind: record
repository: CultureBotAI/TraitMech
title: Which prey nucleus does a daughter ciliate inherit?
started_at: '2026-12-26T07:54:36Z'
finished_at: '2026-12-26T07:56:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the prior assessments with archived articles,
    abstracts, taxonomy entries and the original supplementary count plot.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The studies support retention and transcriptional use of prey nuclei. The
  Danish population counts constrain how many nuclei persist. They cannot identify
  which nucleus a daughter inherits. The record remains unchanged.
scope:
  description: Review the current excerpts and example, physical inheritance model
    and evidence of nuclear function.
  selection: This graphless record has archived evidence for acquisition, use and
    several possible routes through cell division.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Other systems and molecular assignments
    reason: A count or expression change alone cannot establish a general mechanism
      or identify a causal protein.
  - target: Sequence transfer and ontology hierarchy
    reason: The review concerns the fate of an acquired nucleus within its host.
source:
  git_revision: 68befcf2f4d49f8c5743e22b815a7a23f701f5cd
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
    sha256: 1266ffe09b230b1b47e691d43d57eea41ec3445fb9341c58813ecb5b736bbc6d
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
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 117f62a3300097a6f49a7366d4d929bb0b45366b01a5d78ee861c240e7781d24
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 6a4656b459e606af5accc36d52cc9f21f1d8f361a3b5319b9293eb57886c1cd0
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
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
  - path: pages/traits/physiology/karyoklepty.html
    sha256: b1435de50226e517e8067a6cf1707323cb6b916430800772d1b541180659641d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a77e21c105a3fd86ce990ab2bede6a014565eab78bc76400517d95e31af2ae8a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4fdf3e3d4ebf8c35147cefb71a6b099f319724fef5a89bbc07753e4e74d56545
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b523084dff04ba09c0a32614f39ad2a7b1bf0ebb7e4a2888c13065d801635b5a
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
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.json
    sha256: 708761069f6109a45f025e151154f60963d5c5d3c4fcbc43ac1cc2d3530e8b88
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.md
    sha256: 5c5fd8187424c0504355fc50db544cd423e7abed57795097b5d80e4752b575d4
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.json
    sha256: f6c01ad58ef00a151da1f6e4c8b49083c07f7582dcf42885302139461214b1c0
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.md
    sha256: 5350cc0dcc82d73170a5a61d06a9b469b150d8cbd9b210ef17cafe4e3bad5497
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  - path: tests/test_add_karyoklepty_trait.py
    sha256: deacce0ec5d527abbb5ee9dd7599aaa9dd486fbce917c13cb74c8cc6554b7b21
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/karyoklepty.yaml
  target_id: traitmech:000630
  label: karyoklepty
  ownership_note: Check which observations support retention and function of a prey
    nucleus. Distinguish serial acquisition from nuclear fusion and transmission through
    division.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 38 tests covering the karyoklepty record and the physical mechanism
    requirements passed.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_add_karyoklepty_trait.py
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 57 inspected repository files match their Git blobs. The eleven archived
    inputs match their recorded checksums. The three existing excerpts match the article
    text or the respective scientific abstracts.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/nucleus-m5-v1638/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: prey2017xml
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: 2017 study, culture identity, fixed-cell microscopy, Results for Figure
    5D–F, Figure 9 caption and discussion of prey nucleus division.
  accessed_at: '2026-12-26T07:56:37Z'
  support: partial
  summary: In the Danish isolate, the fraction of hosts with a centered prey nucleus
    rose from below 10% to above 80% by day four after refeeding. The authors saw
    no sign of division among more than 600 centered nuclei. They distinguish the
    proposed transfer to one daughter from images of different fixed cells.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: rubrum
  kind: database
  reference: source:uniprot:taxonomy-704171-json
  locator: Archived UniProt Taxonomy entry 704171, scientific name.
  accessed_at: '2026-12-26T07:56:37Z'
  support: supports
  summary: The host species is Mesodinium rubrum.
  snapshot_sha256: 99a77397df2f4cb9b9fd536505569e06dd9c081beed018a1a957086b5602ce1c
- evidence_id: teleaulax
  kind: database
  reference: source:uniprot:taxonomy-77931-json
  locator: Archived UniProt Taxonomy entry 77931, scientific name.
  accessed_at: '2026-12-26T07:56:37Z'
  support: supports
  summary: The donor species is Teleaulax amphioxeia.
  snapshot_sha256: 4bc6f2ca019329f2a9d84b762457cff4ccf46655a2d7176cb194b017ecf2fbd5
- evidence_id: johnson2007med
  kind: primary_source
  reference: DOI:10.1038/nature05496
  locator: Johnson et al., PMID 17251979, abstract.
  accessed_at: '2026-12-26T07:56:37Z'
  support: supports
  summary: The authors report transcription from retained cryptophyte nuclei and a
    dependence of plastid performance on repeated acquisition in the system studied.
  snapshot_sha256: 9340baaf8737bb6c0a2546e56dcbbec51d24b35263950942f9ccedaba46510ea
- evidence_id: expression2015xml
  kind: primary_source
  reference: DOI:10.1186/s12864-015-2052-9
  locator: 2015 transcriptome study, Background, Antarctic strain identifiers and
    discussion of replication.
  accessed_at: '2026-12-26T07:56:37Z'
  support: supports
  summary: The article names the process and compares expression in an Antarctic host
    and Geminigera prey. The authors report a lack of biological replicates.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: control2021pdf
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: 2021 study, abstract and culture identities on PDF pages 1–2.
  accessed_at: '2026-12-26T07:56:37Z'
  support: context_only
  summary: The Danish host code recurs with prey K-1837. The light response of transcripts
    in free prey changed after sequestration. The prey strain differs from K-0434
    in the 2017 study.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: fusionpub
  kind: primary_source
  reference: DOI:10.1016/j.hal.2016.09.002
  locator: Ultrastructural study of the Korean isolate, indexed abstract.
  accessed_at: '2026-12-26T07:56:37Z'
  support: partial
  summary: An increase in nuclear size accompanied a fall in number. The authors suggest
    fusion in Mesodinium cf. rubrum. The abstract does not trace a merger of two labeled
    nuclei.
  snapshot_sha256: dc903d1ed5c9a73f88d579099c36a6124be9b156ad59af5640268aca3b1f75bd
- evidence_id: arraypub
  kind: primary_source
  reference: DOI:10.1016/j.hal.2015.12.004
  locator: Microarray time series, indexed abstract on transcription and division.
  accessed_at: '2026-12-26T07:56:37Z'
  support: partial
  summary: The authors report transcription over 13 weeks and loosely synchronized
    division of prey nuclei and plastids with the host. The abstract does not identify
    every dividing nucleus as a centered one.
  snapshot_sha256: baf63904f6aef365054a0106f22bf75b73022846282168abda3b8458131b418e
- evidence_id: chamae2026
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: 2026 study, host NRMC-1802, Figure 1 caption and discussion of organelle
    loss.
  accessed_at: '2026-12-26T07:56:37Z'
  support: context_only
  summary: The ciliate Mesodinium chamaeleon retains prey nuclei and plastids together.
    The authors discuss loss by digestion, removal or dilution during host division.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: chamafigs
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Same 2026 study, page 5, Figure 1 caption.
  accessed_at: '2026-12-26T07:56:37Z'
  support: context_only
  summary: The caption identifies a series of observations across feeding states.
    It does not document a parent and its two daughters.
  snapshot_sha256: 6c5b58d8cfd81602c0e771c87a8f7e586e31c8d3f850a7ba30b86a360ebbef0e
- evidence_id: chamasupp
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Same study, original supplementary Figure S1A–B in FigS1_final_wrag204.png.
  accessed_at: '2026-12-26T07:56:37Z'
  support: context_only
  summary: Panel A reports a mean of one prey nucleus on day 21 from two cells. In
    panel B the counts cluster near the line of equality, with some departures. The
    fitted line has R² of 0.966. This association does not specify how the organelles
    pass to daughters.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
assessments:
- assessment_id: endpoint
  area: identity
  topic: What establishes nuclear use?
  outcome: supported
  summary: The existing definition requires retention and use. Transcription from
    retained nuclei supports use. DNA detection or plastid retention alone would leave
    that question open. The first two record excerpts preserve this distinction.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - johnson2007med
  - expression2015xml
  - control2021pdf
- assessment_id: example
  area: grounding
  topic: Which observations belong to the example?
  outcome: supported
  summary: The 2017 Methods link MBL-DK2009 to prey K-0434. The species identifiers
    agree with the two archived taxonomy entries. The study supports the additional
    prey nuclei described in evidence[2]. The later transcription experiment used
    another prey strain.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - rubrum
  - teleaulax
  - prey2017xml
  - control2021pdf
- assessment_id: conservation
  area: graph
  topic: Does the nuclear count establish inheritance?
  outcome: concern
  summary: As prey declined, the combined count of extra and centered prey nuclei
    per unit volume stayed relatively stable. This constrains net change in the population.
    It cannot tell whether a particular daughter received the parental centered nucleus
    or acquired a new centered nucleus from a peripheral one. Figure 9 combines an
    explicit model with snapshots at different times.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - prey2017xml
  - arraypub
- assessment_id: fusion
  area: scope
  topic: Can the accounts of enlargement be combined?
  outcome: supported
  summary: The Danish authors report no observed fusion between extra and centered
    nuclei among more than 2,100 extra and 600 centered nuclei. Rare events could
    be missed. The Korean observations concern a different isolate and do not resolve
    inheritance in the Danish one.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - prey2017xml
  - fusionpub
- assessment_id: correlation
  area: evidence
  topic: Does a close count match imply transmission of an intact pair?
  outcome: supported
  summary: The supplement records numbers of distinguishable organelles per cell.
    Even a perfect match of counts would not identify individual organelles in descendants.
    The day 21 mean has only two observations. The article, figure and supplement
    represent a single study in another host.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - chamae2026
  - chamafigs
  - chamasupp
findings:
- finding_id: nuclear-fate
  issue_key: karyoklepty-origin-of-centered-prey-nuclei-in-daughters
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The origin of a daughter cell’s centered prey nucleus remains unresolved
  description: The evidence supports selective retention and transcription. The images
    and counts do not distinguish transfer of an existing centered nucleus from replacement
    by another prey nucleus in an individual daughter. The expression measurements
    do not establish a causal role for a particular protein in either route.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - prey2017xml
  - control2021pdf
  - arraypub
  - chamasupp
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: verify-nuclear-fate
  description: Look for evidence linking an identified prey nucleus to its fate in
    a specified host and donor pair.
  finding_ids:
  - nuclear-fate
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - For an inheritance claim, distinguish continuity of the parental nucleus from
    replacement, fusion or division. Preserve the host and prey strain identities.
  - For a molecular route, require a functional link to nuclear retention or use and
    an independently verified protein assignment.
links:
- research/karyoklepty-mechanism-assessment-2026-12-17.md
- research/karyoklepty-mechanism-followup-2026-12-19.md
limitations:
- The 2007, Korean and microarray accounts were assessed through abstracts. The 2017
  observations were reviewed through text and captions. The actual count plot examined
  here was Figure S1 from the 2026 study.
- The observations span multiple host and prey strains. A conclusion specific to one
  pair cannot resolve a different pair. No new taxonomy or protein lookup was made.
tags:
- microbiology
- ciliates
- karyoklepty
```
