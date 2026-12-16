# Actin and the entry of an intact axoneme in a chytrid

- Review: 20261216T121815Z-axoneme-internalization-actin
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T04:32:42Z
- Finished UTC: 2026-12-16T12:18:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Actin disruption reduced the proportion of Spizellomyces punctatus zoospores with a withdrawn axoneme at ten minutes. The record preserves the timing, species and assay limits. The data do not identify an actin motor or an essential isoform.

## Scope And Provenance

Entire record, including all nodes and edges, the organism and protein examples, evidence, history, discussions and generated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4a1ef0916a51d5b4261a8a802ac72b13d47b4dd0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000734 | data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml | maintained | eukaryotic flagellar axoneme internalization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000734 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000734 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000734 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000734 | Both rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000734 | The paired check verified 18 native files and 14 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000734 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000734 | The live reference check passed for UniProtKB:A0A0L0HD30. |
| live-abstract-snippets | passed | False | traitmech:000734 | One excerpt matched an abstract and five were checked in full text. |

## Scientific And Domain Assessments

### Withdrawal of a still assembled axoneme

identity: supported. Targets: traitmech:000734.

Live observation shows entry into the cell body. Separate internal sections show the axoneme still assembled. This distinguishes the phenotype from shedding, progressive shortening and later breakdown.

### Contribution of the actin network

graph: supported. Targets: traitmech:000734.

The treated group showed actin disruption, fewer retracted axonemes and more external cilia at ten minutes than the vehicle group. The six experiments and the concurrent loss of crawling support a qualified network contribution. The result cannot establish the source of mechanical force.

### Fixed endpoint and completed events

graph: supported. Targets: traitmech:000734.

The movie analysis conditions on completed withdrawals. The 81 and 91 events cannot estimate the likelihood of initiating or completing retraction. A delayed response could account for the fixed-time result.

### Taxon and representation limits

evidence: supported. Targets: traitmech:000734.

The comparison in Rhizoclosmatium did not resolve an effect. The experiments do not demonstrate a difference between species. The archive listing documents the representations returned for this manuscript version. Earlier image and video checks are historical.

### Actin sequence in DAOM BR117

grounding: supported. Targets: traitmech:000734.

A0A0L0HD30 is an unreviewed cytoplasmic actin example linked to two gene models. The network perturbation does not resolve them. Actin-related proteins sharing broader family annotations cannot be substituted without evidence.

### Source coverage and record history

provenance: supported. Targets: traitmech:000734.

Six excerpts matched native text. The manifest covers 7 files, with 5 locally imported with publication pending, 2 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:645134-actin-SPPG02938-json; https://rest.uniprot.org/uniprotkb/search — A0A0L0HD30 | context_only | This unreviewed cytoplasmic actin is 375 residues long. Sequence version 1 and entry version 45 map to SPPG_05993 and SPPG_07715 and RefSeq proteins XP_016604925.1 and XP_016607082.1. The entry carries the actin signature IPR004001 and belongs to UP000053201. |
| source-2 | doi:10.1083/jcb.201701074; https://pmc-oa-opendata.s3.amazonaws.com/PMC5461030.1/PMC5461030.1.xml — Discussion section s11 | context_only | The authors describe coiling of an entire axoneme into the cell. The retained passage is an observation of withdrawal. The study of actin-based motility cannot on its own assign a molecular mechanism to withdrawal. |
| source-3 | doi:10.1091/mbc.e24-12-0577; https://pmc-oa-opendata.s3.amazonaws.com/PMC12659703.2/PMC12659703.2.xml — Results and Figure 4B–D | context_only | The retained discussion excerpt appears in the paragraph describing coiling of the cilium–centriole complex, axonemal fraying and separation of centrioles that persist and shorten. A centrin linkage is interpretive. These stages in R. globosum JEL800 concern what follows retraction. |
| source-4 | source:uniprot:UP000053201-json; https://rest.uniprot.org/proteomes/UP000053201.json — UP000053201 | context_only | The strain matches taxon 645134 and the reference assembly is GCA_000182565.2. The capture lists 9,267 proteins. |
| source-5 | source:uniprot:taxonomy-645134-json; https://rest.uniprot.org/taxonomy/645134.json — Lineage and strain names | context_only | UniProt lists the active strain taxon 645134 for DAOM BR117 within Spizellomyces punctatus 109760. |
| source-6 | doi:10.1002/cm.21637; https://pmc-oa-opendata.s3.amazonaws.com/PMC7944584.1/PMC7944584.1.xml — Results on axoneme localization and Figure 2 | supports | Cross-sections show internal 9 + 2 axonemes without a surrounding ciliary membrane. The finding supports withdrawal of a still assembled structure. Separate fixed sections cannot trace an entire withdrawal or identify the motor. |
| source-7 | source:pmc:PMC7944584-cloud-listing; https://pmc-oa-opendata.s3.amazonaws.com/ — Version-specific inventory | context_only | The complete prefix response lists JSON, plain text and XML. The JATS file size agrees with the assessed manuscript. This response did not list separate original figures, a PDF or supplementary videos. |

## Limits And Additional Notes

- The perturbation affected cell crawling as well as withdrawal. The endpoint cannot identify a motor or distinguish a delay in onset from an enduring block.
- The sequence example rests on homology. The study implicates a network and does not distinguish the functions of individual actin genes.
- The current assessment used manuscript text and captions. The archive listing for that version did not supply a separate set of images or movies. Earlier visual checks keep their historical attribution.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T121815Z-axoneme-internalization-actin
kind: record
repository: culturebotai/TraitMech
title: Actin and the entry of an intact axoneme in a chytrid
started_at: '2026-12-16T04:32:42Z'
finished_at: '2026-12-16T12:18:15Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Actin disruption reduced the proportion of Spizellomyces punctatus zoospores
  with a withdrawn axoneme at ten minutes. The record preserves the timing, species
  and assay limits. The data do not identify an actin motor or an essential isoform.
source:
  git_revision: 4a1ef0916a51d5b4261a8a802ac72b13d47b4dd0
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
  - path: app/dashboard/priority.html
    sha256: 9be9b0981a83142b148a9b16a12d9a05a1a40a67d12d03e383477a47ec07ebc1
    role: context
  - path: app/dashboard/priority.json
    sha256: 7f3ae640ca407c29a0cbe9b4b8bf25214396d73190b11090f642b90e278bdb40
    role: context
  - path: app/discussions/data.js
    sha256: 441cd71803ea2455f25d5d41611a8f8e4896e2c3470be5a69c18bf8f372bc8ed
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 14df64a3e57454d8b5fb66d8318a36d7bd54cf9f7773fc650a330028f275577d
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
    sha256: c3d56405229243c6ba64086ab15b68ee83ab1317c66f70d3ac2294b5d551c077
    role: target
  - path: data/traits/physiology/proteaphagy.yaml
    sha256: 4de03be653eaec9a96c731301886890ba02ace9061817d5cf450e9a073b08371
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
  - path: history/records/eukaryotic_flagellar_axoneme_internalization/2026-12-16T112125Z-codex-c99dbb.yaml
    sha256: 8ba90a5900a54f5cf2b191ab80036b6cb9453c940ca6b71094564d859aa14865
    role: context
  - path: history/records/proteaphagy/2026-10-06T153355Z-codex-93d2b2.yaml
    sha256: 908de8bf05929b40f131927761935f1e01593e464a2959b6bee6a12d2149b52a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 92f367481e72ae1b978b07fef85bf15a46886d5ffc39f45b65328372e9b40061
    role: context
  - path: pages/category/physiology.html
    sha256: 5d66f53ccb140245075480429fcf6e201a7d87ab19ca5806b9b3766434a5a01d
    role: context
  - path: pages/data/traits.json
    sha256: 9c8a1322b8694617efdc635da4bd810b425095a9361c4522efd3178753f73de5
    role: context
  - path: pages/traits/physiology/eukaryotic_flagellar_axoneme_internalization.html
    sha256: f5f791c03d49ed96ca227d1df195afc2c871ce505f1a8873d8fe799ed278376f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 84867e808e2bae2b01929c3ef32e4629190259d0deff30c09faaac11af06cefd
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 05942a3ca5d005687a65b855da076a8f42ffcefea2ea5bf699b68910933b71d6
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5ca9dcc145972db2cc9b9bfb133ae6ce7fde2d58831021b12501920a9be556d9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e7db278645694a7b4198683aa15fdb4b5c87e6107163b7ab515c3f53b083de27
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d72e38b07aa48b1ded6fffbee06e4b8e375ca7fa60fc813267455895bd2026ae
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-causal-research-2026-12-16.md
    sha256: 82e9cda2f4bbee8d746d4d88103b77b873cd4a9c4c1ab98174056791b2dd0379
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-causal-sources-2026-12-16.json
    sha256: f1012fd502db2680a0d4c6792a425bafa58d50d9cf58439e723aba21a3f4d1c4
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_axoneme_internalization-source-verification.json
    sha256: 36ac8e5dfecfdf07e8090c334334277fe84754e6269008aebe364323e97ad49b
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_proteaphagy_trait.py
    sha256: 809d77a3c6541adc2cd69a4c2b8638b822c297a08d4b0845fdec88bcf3f25a09
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
  target_id: traitmech:000734
  label: eukaryotic flagellar axoneme internalization
  ownership_note: Distinguish intact axoneme withdrawal from shedding and resorption.
    Separate the frequency assay from scoring among selected events.
scope:
  description: Entire record, including all nodes and edges, the organism and protein
    examples, evidence, history, discussions and generated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000734
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: A mechanical motor, necessity of a particular isoform, persistence of
      the effect and a species interaction remain untested. The archive listing did
      not provide an independent review of original movie frames.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000734
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000734
  command: uv run --offline python .temp/causal-20261210/inspect_turnover_final_v1.py
    turnover v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000734
  command: uv run --offline python .temp/causal-20261210/verify_turnover_products_v1.py
    turnover v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 18 native files and 14 excerpt occurrences across
    the two records.
  target_ids:
  - traitmech:000734
  command: uv run --offline python .temp/causal-20261210/verify_turnover_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000734
  command: uv run --offline python .temp/causal-20261210/check_turnover_candidates_v1.py
    turnover check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A0L0HD30.
  target_ids:
  - traitmech:000734
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/axoin-canary --out .temp/causal-20261210/axoin-canary-uniprot.tsv
    --accession A0A0L0HD30
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: live-abstract-snippets
  status: passed
  required: false
  summary: One excerpt matched an abstract and five were checked in full text.
  target_ids:
  - traitmech:000734
  command: just verify-snippets --record .temp/causal-20261210/axoin-record-draft.yaml
    --out .temp/causal-20261210/axoin-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:645134-actin-SPPG02938-json
  locator: https://rest.uniprot.org/uniprotkb/search — A0A0L0HD30
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: This unreviewed cytoplasmic actin is 375 residues long. Sequence version
    1 and entry version 45 map to SPPG_05993 and SPPG_07715 and RefSeq proteins XP_016604925.1
    and XP_016607082.1. The entry carries the actin signature IPR004001 and belongs
    to UP000053201.
  snapshot_sha256: ae8fb1de12bef6bb536b01957d353dea111c4674e03bcd39ee82d805f3295c4d
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1083/jcb.201701074
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5461030.1/PMC5461030.1.xml
    — Discussion section s11
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The authors describe coiling of an entire axoneme into the cell. The retained
    passage is an observation of withdrawal. The study of actin-based motility cannot
    on its own assign a molecular mechanism to withdrawal.
  snapshot_sha256: 8f4da6dfd92c5416491cba57300d632fdaac3cc86ff5265ff78c8b56c56c3438
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1091/mbc.e24-12-0577
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12659703.2/PMC12659703.2.xml
    — Results and Figure 4B–D
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The retained discussion excerpt appears in the paragraph describing coiling
    of the cilium–centriole complex, axonemal fraying and separation of centrioles
    that persist and shorten. A centrin linkage is interpretive. These stages in R.
    globosum JEL800 concern what follows retraction.
  snapshot_sha256: d151438dc85b512ac062dc7e247a510f23af22a5c8c57d8896f503721561c2a6
- evidence_id: source-4
  kind: database
  reference: source:uniprot:UP000053201-json
  locator: https://rest.uniprot.org/proteomes/UP000053201.json — UP000053201
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The strain matches taxon 645134 and the reference assembly is GCA_000182565.2.
    The capture lists 9,267 proteins.
  snapshot_sha256: f99c5f3ddb48287d4bad23cd9379bb412d00588ef533fa7c7786fb0533f19399
- evidence_id: source-5
  kind: database
  reference: source:uniprot:taxonomy-645134-json
  locator: https://rest.uniprot.org/taxonomy/645134.json — Lineage and strain names
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: UniProt lists the active strain taxon 645134 for DAOM BR117 within Spizellomyces
    punctatus 109760.
  snapshot_sha256: 0ffdfe8bf86cd67edfe62309cdbee2096dbadbd98518c6cba32d32b6203a2e5a
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1002/cm.21637
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7944584.1/PMC7944584.1.xml
    — Results on axoneme localization and Figure 2
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: supports
  summary: Cross-sections show internal 9 + 2 axonemes without a surrounding ciliary
    membrane. The finding supports withdrawal of a still assembled structure. Separate
    fixed sections cannot trace an entire withdrawal or identify the motor.
  snapshot_sha256: b3b438396ab5bd620f3078c69e6dd3c0c87c29bdfc8d6e09a4da3c151676cd1a
- evidence_id: source-7
  kind: database
  reference: source:pmc:PMC7944584-cloud-listing
  locator: https://pmc-oa-opendata.s3.amazonaws.com/ — Version-specific inventory
  accessed_at: '2026-12-16T11:20:37.981885Z'
  support: context_only
  summary: The complete prefix response lists JSON, plain text and XML. The JATS file
    size agrees with the assessed manuscript. This response did not list separate
    original figures, a PDF or supplementary videos.
  snapshot_sha256: 4dab32ddb9d8f8b2d31a86beaf1ddaf05953fef6bb13a394c116c31260af88ef
assessments:
- assessment_id: endpoint
  area: identity
  topic: Withdrawal of a still assembled axoneme
  outcome: supported
  summary: Live observation shows entry into the cell body. Separate internal sections
    show the axoneme still assembled. This distinguishes the phenotype from shedding,
    progressive shortening and later breakdown.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - source-6
  - source-2
  - source-3
- assessment_id: network
  area: graph
  topic: Contribution of the actin network
  outcome: supported
  summary: The treated group showed actin disruption, fewer retracted axonemes and
    more external cilia at ten minutes than the vehicle group. The six experiments
    and the concurrent loss of crawling support a qualified network contribution.
    The result cannot establish the source of mechanical force.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - source-6
- assessment_id: selection
  area: graph
  topic: Fixed endpoint and completed events
  outcome: supported
  summary: The movie analysis conditions on completed withdrawals. The 81 and 91 events
    cannot estimate the likelihood of initiating or completing retraction. A delayed
    response could account for the fixed-time result.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - source-6
- assessment_id: scope
  area: evidence
  topic: Taxon and representation limits
  outcome: supported
  summary: The comparison in Rhizoclosmatium did not resolve an effect. The experiments
    do not demonstrate a difference between species. The archive listing documents
    the representations returned for this manuscript version. Earlier image and video
    checks are historical.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - source-6
  - source-7
- assessment_id: reference
  area: grounding
  topic: Actin sequence in DAOM BR117
  outcome: supported
  summary: A0A0L0HD30 is an unreviewed cytoplasmic actin example linked to two gene
    models. The network perturbation does not resolve them. Actin-related proteins
    sharing broader family annotations cannot be substituted without evidence.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - source-1
  - source-4
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Six excerpts matched native text. The manifest covers 7 files, with 5 locally
    imported with publication pending, 2 awaiting receipt verification. Each record
    has its own event history and a linked source revision. The check compared generated
    pages and search entries with the written records.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
findings: []
actions: []
links:
- research/eukaryotic_flagellar_axoneme_internalization-causal-sources-2026-12-16.json
- research/eukaryotic_flagellar_axoneme_internalization-causal-research-2026-12-16.md
- history/records/eukaryotic_flagellar_axoneme_internalization/2026-12-16T112125Z-codex-c99dbb.yaml
limitations:
- The perturbation affected cell crawling as well as withdrawal. The endpoint cannot
  identify a motor or distinguish a delay in onset from an enduring block.
- The sequence example rests on homology. The study implicates a network and does
  not distinguish the functions of individual actin genes.
- The current assessment used manuscript text and captions. The archive listing for
  that version did not supply a separate set of images or movies. Earlier visual checks
  keep their historical attribution.
tags:
- microbiology
- cell-biology
- chytrids
- primary-evidence
```
