# What does a negative coagulase result establish?

- Review: 20261226T152751Z-negative-coagulase-result
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T15:19:49Z
- Finished UTC: 2026-12-26T15:27:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The negative test outcome now has a classification graph. The review identifies overlapping features in different genera. The record keeps a separate question open about the molecular basis in a particular isolate.

## Scope And Provenance

Verify the test classification, the three graph edges and the limits on taxonomic and molecular inference.

Selection: The class lacked a graph. Its open discussion treated evidence of missing genes as a prerequisite for representing a test result.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2ae523cd70ea6f7d511a52209f0818ec70c9cf71.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007091 | data/traits/other/coagulase_negative.yaml | maintained | coagulase negative |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1007091 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1007091 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1007091 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1007091 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1007091 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1007091 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1007091 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1007091 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1007091 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | METPO:1007091 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1007091 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1007091 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1007091 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1007091 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1007091 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1007091 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1007091 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1007091 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1007091 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1007091 | The dashboard reflects the new curation timestamp and 948 records with graphs. |
| focused tests | passed | True | METPO:1007091 | The initial run found an outdated README table. The counts were recomputed from the YAML corpus. All 321 tests passed on rerun, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | METPO:1007091 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1007091 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1007091 | The structural canonical example audit passed with live resolution disabled. The previous example is unchanged. The original source for that example remains outside this check. |
| discussion and provenance tests | passed | True | METPO:1007091 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1007091 | All three graph excerpts matched the archived article. The record passed the guarded round trip and the checks for graphs, predicates, species examples, excerpts and discussion anchors. |
| source check | passed | True | METPO:1007091 | Checked the ontology definition, class, parent and exact synonyms. Verified the review identifiers and the distinct passages on the readout, cell appearance and confusion between genera. |
| product comparison | passed | True | METPO:1007091 | Checked the rendered graph and discussion anchor. The classification is connected. Its four nodes and three edges are present. The existing example remains in place. |
| qc | passed | True | METPO:1007091 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1007091 | The 103 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the class record?

identity: supported. Targets: METPO:1007091.

The METPO class defines the result of a test. Both synonyms and the parent match the pinned ontology. The parent describes activity, so the inherited hierarchy alone cannot support a positive activity claim for this observation.

### What supports the defining edge?

evidence: supported. Targets: METPO:1007091.

In the cultural characteristics section, the authors describe a usual negative reaction for both bound and free coagulase. Mannitol is a separate item in the same sentence. The statement applies to the example in the review.

### Which observations can be shared?

scope: supported. Targets: METPO:1007091.

The abstract describes similar cell morphology. The section on identification describes confusion between Kocuria and coagulase-negative staphylococci on the basis of several features. The contribution of the test alone is unresolved.

### Why use a classification graph?

graph: supported. Targets: METPO:1007091.

The first edge relates an observed quality to a defined test outcome. The other two express associations with uncertain genus assignment. The class spans organisms with potentially different underlying biology. There is no claim about a gene, a shared causal process or the frequency of an error.

### What does the earlier species attribution contribute?

evidence: unknown. Targets: METPO:1007091.

The existing label and citation are unchanged. They identify a previously reported example. All graph edges rely on distinct passages from the same separately checked article. The two older quotations retain their previous provenance.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| metpo | METPO:1007091; https://w3id.org/metpo/1007091 — METPO release of 12 June 2026, class 1007091, definition, parent and exact synonyms. | supports | The record matches a test outcome in the ontology. The ontology distinguishes the result from an organism to enzyme relation. The local parent describes coagulase activity. The inherited hierarchy does not supply evidence of that activity in a negative sample. |
| kocuria | doi:10.7759/cureus.731; https://pmc-oa-opendata.s3.amazonaws.com/PMC5017880.1/PMC5017880.1.xml — Abstract, Cultural characteristics of Kocuria and Laboratory identification of Kocuria spp. | supports | The review describes a usual negative result for bound and free coagulase, a resemblance between cocci, and a risk of misidentification. The authors describe variability in other biochemical reactions. The comparison cannot assign a genetic cause. |
| earlier | DOI:10.3390/microorganisms9040830 and NBK563240; Local literature catalog and archived worktree sources | unknown | The earlier citations and quotations remain in the record. No original for either was identified in the checked text. Neither citation supports an edge in the new graph. |

## Limits And Additional Notes

- The graph classifies a reported result. The single review supplies three distinct passages. It provides no estimate of how often one test accounts for an identification error.
- The two earlier quotations and the Staphylococcus epidermidis example retain their original references. The source texts for those quotations were outside the available evidence checked here. They do not support any of the three new edges. No current taxonomic verification is claimed.
- The METPO parent link is unchanged. Its interpretation as an activity may need separate ontology review. The cause of a negative result in an individual isolate remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T152751Z-negative-coagulase-result
kind: record
repository: CultureBotAI/TraitMech
title: What does a negative coagulase result establish?
started_at: '2026-12-26T15:19:49Z'
finished_at: '2026-12-26T15:27:51Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared two representations of the same ontology
    release, checked the review text for each edge and checked the rendered graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The negative test outcome now has a classification graph. The review identifies
  overlapping features in different genera. The record keeps a separate question open
  about the molecular basis in a particular isolate.
scope:
  description: Verify the test classification, the three graph edges and the limits
    on taxonomic and molecular inference.
  selection: The class lacked a graph. Its open discussion treated evidence of missing
    genes as a prerequisite for representing a test result.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1007091
  exclusions:
  - target: Earlier species citation and original group description
    reason: The earlier texts were unavailable in the checked local sources. These
      quotations were excluded from the graph evidence.
  - target: Isolate-specific genetic cause
    reason: Neither the class definition nor the review of overlapping phenotypes
      identifies such a cause.
source:
  git_revision: 2ae523cd70ea6f7d511a52209f0818ec70c9cf71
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
    sha256: 78ad681428067c72d4ff2632404d96aae3235edfc25c22eb19aa2d1dbba38afb
    role: context
  - path: app/dashboard/priority.html
    sha256: 6c5657ffea9ffc72425daf1b9e8acba70c265a19079b3b028230392730fedd21
    role: context
  - path: app/dashboard/priority.json
    sha256: 53f848fbd52febcf06e8463a89e62ca170ac41ee4b9905ecbe65f3cc50055fb1
    role: context
  - path: app/discussions/data.js
    sha256: 41bf824c2621b6e1dcd7bbeef836af24038be7675c74640dacf058d23bcda9ef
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
  - path: dashboard/coverage.png
    sha256: f6b89e6825f1586c7915d2287e2181d33bcc84e6ee2df0c7ba6714154da109fc
    role: context
  - path: dashboard/index.html
    sha256: 59f0b44810c467c62d31077bf4ee7d7d91c4803158237f57ef5874e366b30ed4
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/other/coagulase_negative.yaml
    sha256: 16f27f062fce06dbc14f302a93b58077c585a71ead2940991ec2c347601e7b7c
    role: target
  - path: data/traits/other/coagulase_positive.yaml
    sha256: 7bb034748f807f4c3368cf12f18a00df6e878415a362dbd7a985fb32f09eb2c1
    role: context
  - path: data/traits/physiology/coagulase_activity.yaml
    sha256: 1250e39d1cb314830475a824bc5d00146432fbb73c3823c4ddbde0c5874c6b3b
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
  - path: history/records/coagulase_negative/2026-09-11T095631Z-codex-0e6871.yaml
    sha256: 6f555d65fdcb178f65e9a1570ff106eb0da0ea964827248ade08b148913638a2
    role: context
  - path: history/records/coagulase_negative/2026-12-26T152106Z-codex-3d2c0e.yaml
    sha256: a21d4a9f8e520c4731f966bb0d7891522eb4ed3b006fb712dcf16f6f65bd73ee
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
  - path: pages/browse.html
    sha256: 39b7022d3224de5ed61ee679d5f96cf8be448e2e867630873e9af2fc566a2bfd
    role: context
  - path: pages/category/ecology.html
    sha256: 8a7604cba242937a314262e11d1edc202de16cf28cfc76817be28cadcca6ee22
    role: context
  - path: pages/category/environment.html
    sha256: 31e316ff5e078377505a02e64b430bd0893efebb34adb12c751d02c9f80ec9c6
    role: context
  - path: pages/category/genomics.html
    sha256: 264ea583a37b90f8d813f0bee429b4151707b400627de78ecaf0817c33bf800e
    role: context
  - path: pages/category/metabolism.html
    sha256: 772958aada3f490bfbd63307a1615c0bce551c9e6b343f358621e558c2ff19d9
    role: context
  - path: pages/category/morphology.html
    sha256: 4c18337aa61e1df8b6e0e27f8b510d6086359c613af5d229bcb85d90dfe2af44
    role: context
  - path: pages/category/observation.html
    sha256: c6e6be1e6fc4fc844a928e2ce68b3285ccf7d809f7d1423ae154b5b408e6c918
    role: context
  - path: pages/category/other.html
    sha256: 66aab2f5c75b3aff7adc1e46a10d50d9d8121a9b520df15a26d3a832c9709961
    role: context
  - path: pages/category/physiology.html
    sha256: fc70041667b6296505339d022976c29a865535033de03485ba07389206f764b1
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 9a7a897d52b5ab1fdc9803285fdfeff29032ccc6a1ebef57313cebe9a3ba0e8b
    role: context
  - path: pages/category/upper.html
    sha256: c63cf9e28b6acd544282d794af5332a141ce817f72b898c65be500de74dab4b0
    role: context
  - path: pages/data/traits.json
    sha256: 690839c47d5a12f5f36402c8fe404eee008d0f09e2c278d03d33865c2b61ea7a
    role: context
  - path: pages/graph.html
    sha256: 0b0404ef6e78f7dad14254310f2cbe5255d3f86628e20ef54d94b4748d507592
    role: context
  - path: pages/index.html
    sha256: 056205032020afa40db99cc34a413d4e47807f87716fecd7e7a55cf66041707a
    role: context
  - path: pages/map.html
    sha256: 15d6454b421fef2203a5a29824b12c9c1395c8cc8b715ded5045228e623c910d
    role: context
  - path: pages/sequence-map.html
    sha256: f56fb8223934f246c5956dd3f7e5b32971fad6e12685f87f75f5d2d4fd2bda24
    role: context
  - path: pages/traits/other/coagulase_negative.html
    sha256: 54bd0791992f015b6635dfa182bc95684267a6b202d16e8321cb55f350499916
    role: context
  - path: pages/umap.html
    sha256: c132fef10844905219cefa68e5bb60d9f3acb35dd9791d65a95fe73f5e409be3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3a3f73ac2a15a7d7bc9b2ff41a60af0514b0fb39a2676507009ad1fb83e4c9e4
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b4daba818d829dc5e86f9f3281bfa13afeccdb7a2c812a1d55124d326c90b3e9
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: cdbccca71b076558ae3b75c8fba691f8656acbee287602b91f7fcb928dc7bc24
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/coagulase_negative-outcome-research-2026-12-26.md
    sha256: 9b68f3073d871a7f39e817ce65efb5bd61334cac8c04df093e835503380b43dc
    role: context
  - path: research/coagulase_negative-outcome-sources-2026-12-26.json
    sha256: 34e05803e124d9ee8e6037cbab750ac2e7d3dd09d51c023dda36e54ef4e59b42
    role: context
  - path: research/staphylococcus_arrangement-causal-sources-2026-12-19.json
    sha256: 45b67d89a61f931225f346a969f32352e3b8388f52de06e5c82eeb1e765974c4
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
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
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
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
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/enrich_coagulase_negative_trait.py
    sha256: dcdbad88e4e2e9fc3ae9c8919a4022c10fe94ba3160f282a01b1fd6249838595
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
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
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/other/coagulase_negative.yaml
  target_id: METPO:1007091
  label: coagulase negative
  ownership_note: Review the meaning of the negative test outcome and the limits of
    genus and gene inferences.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The classification
    introduces no new protein or accession.
  target_ids:
  - METPO:1007091
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - METPO:1007091
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1007091
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 948 records with
    graphs.
  target_ids:
  - METPO:1007091
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: The initial run found an outdated README table. The counts were recomputed
    from the YAML corpus. All 321 tests passed on rerun, including UniProt grounding,
    graph connectivity, predicate domains, evidence, protein examples, strict validation
    and guarded writes.
  target_ids:
  - METPO:1007091
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1007091
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1007091
  command: just validate-strict data/traits/other/coagulase_negative.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The previous example is unchanged. The original source for that example remains
    outside this check.
  target_ids:
  - METPO:1007091
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - METPO:1007091
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All three graph excerpts matched the archived article. The record passed
    the guarded round trip and the checks for graphs, predicates, species examples,
    excerpts and discussion anchors.
  target_ids:
  - METPO:1007091
  command: .venv/bin/python .temp/causal-20261210/coagulase-result-m5-v1685/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the ontology definition, class, parent and exact synonyms. Verified
    the review identifiers and the distinct passages on the readout, cell appearance
    and confusion between genera.
  target_ids:
  - METPO:1007091
  command: .venv/bin/python .temp/causal-20261210/coagulase-result-m5-v1685/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered graph and discussion anchor. The classification is
    connected. Its four nodes and three edges are present. The existing example remains
    in place.
  target_ids:
  - METPO:1007091
  command: .venv/bin/python .temp/causal-20261210/coagulase-result-m5-v1685/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - METPO:1007091
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 103 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1007091
  command: .venv/bin/python .temp/causal-20261210/coagulase-result-m5-v1685/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: metpo
  kind: authority
  reference: METPO:1007091
  locator: https://w3id.org/metpo/1007091 — METPO release of 12 June 2026, class 1007091,
    definition, parent and exact synonyms.
  accessed_at: '2026-12-26T15:19:50Z'
  support: supports
  summary: The record matches a test outcome in the ontology. The ontology distinguishes
    the result from an organism to enzyme relation. The local parent describes coagulase
    activity. The inherited hierarchy does not supply evidence of that activity in
    a negative sample.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: kocuria
  kind: prior_review
  reference: doi:10.7759/cureus.731
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5017880.1/PMC5017880.1.xml
    — Abstract, Cultural characteristics of Kocuria and Laboratory identification
    of Kocuria spp.
  accessed_at: '2026-12-26T15:19:50Z'
  support: supports
  summary: The review describes a usual negative result for bound and free coagulase,
    a resemblance between cocci, and a risk of misidentification. The authors describe
    variability in other biochemical reactions. The comparison cannot assign a genetic
    cause.
  snapshot_sha256: 9586043fe6151eb600aa1b3b4a1ae9d485ef25b18c49ed99168bbb43ea2da75b
- evidence_id: earlier
  kind: search
  reference: DOI:10.3390/microorganisms9040830 and NBK563240
  locator: Local literature catalog and archived worktree sources
  accessed_at: '2026-12-26T15:17:38Z'
  support: unknown
  summary: The earlier citations and quotations remain in the record. No original
    for either was identified in the checked text. Neither citation supports an edge
    in the new graph.
  snapshot_sha256: 0450bc26fc50b9592376e13539b3cef242c586620f359458bfbf4b501319cbbc
  search_scope: Targeted query of archived text and PDF text layers including hidden
    and ignored paths. Separate search of 1,541 locally available catalog objects
    in supported formats by direct hash. Nineteen text layers were short. No OCR,
    remote resolution or search of unavailable objects.
assessments:
- assessment_id: result
  area: identity
  topic: What does the class record?
  outcome: supported
  summary: The METPO class defines the result of a test. Both synonyms and the parent
    match the pinned ontology. The parent describes activity, so the inherited hierarchy
    alone cannot support a positive activity claim for this observation.
  target_ids:
  - METPO:1007091
  evidence_ids:
  - metpo
- assessment_id: reading
  area: evidence
  topic: What supports the defining edge?
  outcome: supported
  summary: In the cultural characteristics section, the authors describe a usual negative
    reaction for both bound and free coagulase. Mannitol is a separate item in the
    same sentence. The statement applies to the example in the review.
  target_ids:
  - METPO:1007091
  evidence_ids:
  - kocuria
  - metpo
- assessment_id: overlap
  area: scope
  topic: Which observations can be shared?
  outcome: supported
  summary: The abstract describes similar cell morphology. The section on identification
    describes confusion between Kocuria and coagulase-negative staphylococci on the
    basis of several features. The contribution of the test alone is unresolved.
  target_ids:
  - METPO:1007091
  evidence_ids:
  - kocuria
- assessment_id: genus
  area: graph
  topic: Why use a classification graph?
  outcome: supported
  summary: The first edge relates an observed quality to a defined test outcome. The
    other two express associations with uncertain genus assignment. The class spans
    organisms with potentially different underlying biology. There is no claim about
    a gene, a shared causal process or the frequency of an error.
  target_ids:
  - METPO:1007091
  evidence_ids:
  - metpo
  - kocuria
- assessment_id: example
  area: evidence
  topic: What does the earlier species attribution contribute?
  outcome: unknown
  summary: The existing label and citation are unchanged. They identify a previously
    reported example. All graph edges rely on distinct passages from the same separately
    checked article. The two older quotations retain their previous provenance.
  target_ids:
  - METPO:1007091
  evidence_ids:
  - earlier
findings: []
actions: []
links:
- research/coagulase_negative-outcome-sources-2026-12-26.json
- research/coagulase_negative-outcome-research-2026-12-26.md
- history/records/coagulase_negative/2026-12-26T152106Z-codex-3d2c0e.yaml
- research/staphylococcus_arrangement-causal-sources-2026-12-19.json
limitations:
- The graph classifies a reported result. The single review supplies three distinct
  passages. It provides no estimate of how often one test accounts for an identification
  error.
- The two earlier quotations and the Staphylococcus epidermidis example retain their
  original references. The source texts for those quotations were outside the available
  evidence checked here. They do not support any of the three new edges. No current
  taxonomic verification is claimed.
- The METPO parent link is unchanged. Its interpretation as an activity may need separate
  ontology review. The cause of a negative result in an individual isolate remains
  open.
tags:
- microbiology
- classification
- coagulase
```
