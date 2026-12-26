# How do Lamassu types I and II relate to their parent class?

- Review: 20261226T163904Z-lamassu-type-i-classification
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T16:32:33Z
- Finished UTC: 2026-12-26T16:39:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate passages name types I and II within Lamassu. The graph describes composition at the level of each system. Missing data cannot establish type I, and an organism could carry systems of both types.

## Scope And Provenance

Review the two component classes shown in the type I record and their direct links to Lamassu.

Selection: The type I record lacked a graph and already documented the risk of inferring composition from missing data.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e028423719380ceee6a434d80a07693dea9a0b28.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000573 | data/traits/genomics/lamassu_type_i_system.yaml | maintained | Lamassu type I system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000573 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000573 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000573 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000573 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000573 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000573 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000573 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000573 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000573 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000573 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000573 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000573 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000573 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000573 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000573 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000573 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000573 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000573 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000573 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000573 | The dashboard reflects the new curation timestamp and 953 records with graphs. |
| focused tests | passed | True | traitmech:000573 | All 419 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and the four relevant record writers. |
| history recheck | passed | True | traitmech:000573 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000573 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000573 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000573 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000573 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Both graph relationships follow existing parent links. |
| source check | passed | True | traitmech:000573 | Compared the recorded paper passages with the same fields at introduction. Compared both component classes and confirmed the earlier verification notes for each passage. The original papers were unavailable for a fresh comparison. |
| product comparison | passed | True | traitmech:000573 | The rendered page preserves the two relationships, their evidence and all three grounded classes. The earlier question is linked to the type I class. |
| qc | passed | True | traitmech:000573 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000573 | The 114 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What supports the type I label?

identity: supported. Targets: traitmech:000573.

The preserved passage names type I within Lamassu. The record requires evidence for the stated composition. A missing annotation leaves that classification unresolved.

### Why does type II share the same parent?

graph: supported. Targets: traitmech:000573.

The type II definition and the passage from Payne and colleagues both identify a second component class within Lamassu. The graph preserves both direct parent links.

### How many distinct studies are represented?

evidence: supported. Targets: traitmech:000573.

Each graph edge uses a separate paper. A third paper by Li and colleagues supplies the same passage in both records and counts once. The passages match the original records. The primary articles could not be rechecked locally.

### Does the observation in one clade classify the whole short family?

scope: supported. Targets: traitmech:000573.

The first passage applies to the reported clade. The short and long families describe a separate comparison. No equivalence between the two classifications follows.

### Can both possession traits apply to one organism?

scope: supported. Targets: traitmech:000573.

The classification describes individual systems. An organism could carry systems of both types. The two parent links express no exclusion between organisms.

### What remains unresolved?

scope: unknown. Targets: traitmech:000573.

The terms alone establish no biological activity. The historical example and its taxonomic attribution remain unchanged, and the discussion of organism names remains open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| first | data/traits/genomics/lamassu_type_i_system.yaml; Definition, evidence, existing example and discussion | supports | The first excerpt names type I in one clade. The definition requires a specific component composition. The discussion leaves both the organism name and functional claims open. |
| second | data/traits/genomics/lamassu_type_ii_system.yaml; Definition, evidence and discussion | supports | The second class is defined by the presence of an additional component. Its first excerpt explicitly names type II. Its second passage is identical to the comparison in the type I record. |
| short | data/traits/genomics/short_lamassu_system.yaml; Definition and parent link | supports | The short family uses a structural comparison. Membership alone does not assign a system to type I. |
| parent | data/traits/genomics/lamassu_system.yaml; Identifier and scope | supports | Both system records use this Lamassu class as their direct parent. |
| first-origin | history/records/lamassu_type_i_system/2026-10-03T160119Z-codex-401411.yaml; Original type I review history | supports | The earlier review documents direct checks of the recorded excerpts. The graph preserves the passage identifying type I. |
| second-origin | history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml; Original type II review history | supports | The review documents full-text and abstract checks. The passage naming type II matches the committed record. |
| scope-change | history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml; Clarification of the relationship between the two classes | supports | The distinction applies to individual systems. The update leaves open the possibility of both possession traits in a single organism and distinguishes missing data from evidence of absence. |
| availability | Local search for the three cited studies; Local literature catalog and archived source text | unknown | The passages survive in the original committed records. The searchable local material did not yield the articles. |

## Limits And Additional Notes

- Both graph passages and the separate comparison match previously committed excerpts. The full papers were unavailable for direct local verification.
- The component distinction does not determine membership in a length family. A missing annotation alone cannot establish absence.
- The original example, its taxonomic identifier and the difference between historical and current source names were outside this review. No biological activity is inferred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T163904Z-lamassu-type-i-classification
kind: record
repository: CultureBotAI/TraitMech
title: How do Lamassu types I and II relate to their parent class?
started_at: '2026-12-26T16:32:33Z'
finished_at: '2026-12-26T16:39:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared both definitions and the earlier scope
    clarification in Git, traced the passages to the original records and checked
    the rendered links.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Separate passages name types I and II within Lamassu. The graph describes
  composition at the level of each system. Missing data cannot establish type I, and
  an organism could carry systems of both types.
scope:
  description: Review the two component classes shown in the type I record and their
    direct links to Lamassu.
  selection: The type I record lacked a graph and already documented the risk of inferring
    composition from missing data.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000573
  exclusions:
  - target: Fresh article and taxon checks
    reason: The original articles were unavailable in the searched local sources.
      The existing example and attribution were preserved.
  - target: Functional claims
    reason: The cited classification passages address the names and scope of each
      class. Questions of activity remain open.
source:
  git_revision: e028423719380ceee6a434d80a07693dea9a0b28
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
    sha256: 50649a9a51c2191768ed9e0b973ba1dabb45c71e62f24b2a4d268056e7020cde
    role: context
  - path: app/dashboard/priority.html
    sha256: 4fb65321562800677a312bb43cb4ce012897b612cad25cb345910a93a00bbb30
    role: context
  - path: app/dashboard/priority.json
    sha256: 3bc5b54c8ff1d400e2a9d97c91e73ac6e4a8dcee3db7cad47e179821ea1bb487
    role: context
  - path: app/discussions/data.js
    sha256: 515293f35a32aabcaa1e6b958c35205ddec2d30a5c434ce7f3510436e910326b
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
    sha256: f2933e4ec41f188d45b024f22ee91de2a944d28771954650084c736089fb1201
    role: context
  - path: dashboard/index.html
    sha256: 58bdd080e2f417765f4ce6d33219e901bb4a821c01e992594fe70e2e89b6d05e
    role: context
  - path: data/traits/genomics/lamassu_hnh_system.yaml
    sha256: ce03b1500bfd7e19b7c122a9222ce0f46073af4cf26e3e6560a5865513b1f273
    role: context
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_i_system.yaml
    sha256: 0e8758328a9ac178192034780feca8cc0341d9ec238a385ef960e3e9b45730da
    role: target
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 108c96bbece6b2f36fb36edc0fdeb8f8b07634cad295a11a982630fc48dc6a68
    role: context
  - path: data/traits/genomics/long_lamassu_system.yaml
    sha256: 14632da7817cca36c528036276d0da2492f7476e5da1a7d8c669ecf1da30666f
    role: context
  - path: data/traits/genomics/short_lamassu_system.yaml
    sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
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
  - path: history/records/lamassu_type_i_system/2026-10-03T160119Z-codex-401411.yaml
    sha256: 1662ed39bf37298a6df42065fe33b13c0e54c17b7578067102a7e370abd68a77
    role: context
  - path: history/records/lamassu_type_i_system/2026-12-26T163333Z-codex-e5d777.yaml
    sha256: f68ba86c9e19bc91132d9366d609ee2babfba1f3b2bd8687389ccc38bc120818
    role: context
  - path: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
    sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
    role: context
  - path: history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
    sha256: ed88517df510ebe380c981d8774283b166fa45dc3df24943a2775a197c1966f0
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T123955Z-codex-03d7dc.yaml
    sha256: 61140a9b5649396c71cb8f885ffa5d8fff15f291d71b2dafbb06027366d3c7ca
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T131935Z-codex-e20e84.yaml
    sha256: 6a4bc465fa8e3cb2da9e3d4d4d10ebb58c2b61cbce82bb81239589fad5c16c42
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml
    sha256: 4f683a10eaff10b4aa836b217dea455a6fd577bb88a799eec28f23189ca034b7
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T135828Z-codex-e2b8c0.yaml
    sha256: 3084c7a1bcf25ffa405b0fec1210eed808b8a0d62d948ed9f6348c87f5182ad2
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T160130Z-codex-fe8783.yaml
    sha256: 7cf4db7af57cfccb1c13e9abd42b584153acec14df8c5c7da3b2a565d21ee42f
    role: context
  - path: history/records/short_lamassu_system/2026-12-26T160833Z-codex-1c17a5.yaml
    sha256: 6cbfbf2491bb156cc5ea567308a8d3838481fbb90c5e0717f7ed649b916b90e4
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
    sha256: 8cda2c01c35145747eb9502ddddb61f21394c3063124528c6d6d8002a83d18b2
    role: context
  - path: pages/category/ecology.html
    sha256: 233efd6900473566a7947e7e76eef43fa69864f8ad08557e59848d6a3f382933
    role: context
  - path: pages/category/environment.html
    sha256: aa7507747d8815ce61cb0715ac54cf8b95d3ea7fe625fdb90146e42915ee2020
    role: context
  - path: pages/category/genomics.html
    sha256: 47c3a1d1d25c5a3c12bc0d8317748f9bb35bcfe609a794a6b07258a6c4cdd7d4
    role: context
  - path: pages/category/metabolism.html
    sha256: 26235f9ec9a7cbadd734290d95c32b71082d53f5ddf6f3769bcbe2862bf08c5a
    role: context
  - path: pages/category/morphology.html
    sha256: 3287a6ba32129f41fd256bfb9f57560f9a31c1c1d61e8b88d33c63904a8fc7e1
    role: context
  - path: pages/category/observation.html
    sha256: 074ae5005c3dfce298b9526f681b320d1ec5d93a219fc31d7f417f57fc7151d3
    role: context
  - path: pages/category/other.html
    sha256: a382b17cf682968ed7fd524cdf24c1e19fd6625d12f06bfe054cf3811413d741
    role: context
  - path: pages/category/physiology.html
    sha256: 08490d3367a36284e2192f407a4414928d559f807b638f63b79a038b7fb7af18
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 9542ec3a422ac05c1ee14f3c6eee864b35cb14e7b578c9309f2169d7bb42987e
    role: context
  - path: pages/category/upper.html
    sha256: 8ca0a167c6072265b538e3497d2f3a7b5115132c7a088b72313875c2511b1a1f
    role: context
  - path: pages/data/traits.json
    sha256: 9934b88139a8cca7e121068b12e93c8df0c283daeec62521d801d3680dfc70ff
    role: context
  - path: pages/graph.html
    sha256: b7178927b1cb3a664be87e0c4a50e0b3acc06671332a21b4f4492c59e950e729
    role: context
  - path: pages/index.html
    sha256: eb8506fdf7410249189670575df29b61785a9c0100ed4a2239b46db997189bc1
    role: context
  - path: pages/map.html
    sha256: b6ade4ad8585e74c3b11d693072aaeb333c018dfe98063bd5d02c8e7c339d56b
    role: context
  - path: pages/sequence-map.html
    sha256: e962eebb1240c020b17200e4b3bcc9f59bf1decb69f3ec11905a724eea9d0934
    role: context
  - path: pages/traits/genomics/lamassu_type_i_system.html
    sha256: c205463dd58336cfae6f6945cc7f9c4f85b5f8861fe7a01ae72c4e21cc3ef7c0
    role: context
  - path: pages/umap.html
    sha256: eaf731dbdeff17ce138ac0558d85ca579865ab46fbd99394b507ae96a94bc2fc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0e47cbe2b1aeee9753fd6acdd1fd81c4f5fd868ad2455ba012a551c2abd04ff0
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 4cdc85fa3c1e061701403d605cef77ec4d854487a84bb710e43f58cd8dba8107
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/lamassu_type_i_system-classification-research-2026-12-26.md
    sha256: 27bd6b1edaf67d0069755c9b1746ef081aa8a470b0f1b3ddc459d1b02d070050
    role: context
  - path: research/lamassu_type_i_system-classification-sources-2026-12-26.json
    sha256: ccced30b7071b04637bf5800705a5e3294e5c4389b46391b26df273f769101ad
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_lamassu_type_i_system_trait.py
    sha256: 6f50950149cb18d0622f89f4233061ec8d48f6edca4b356eea39dfa3c575e1b3
    role: context
  - path: scripts/add_lamassu_type_ii_system_trait.py
    sha256: 03e7df2675a900b91948fd7bbdead782b750ccc463b8d523021c0c9e7013b607
    role: context
  - path: scripts/add_short_lamassu_system_trait.py
    sha256: 31882f3d720022f968a65b1c9b6222bf3ed3e6e9227d2a927ef2550859d95dfb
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
  - path: tests/test_add_lamassu_type_i_system_trait.py
    sha256: 5a486a7ae2f5a87620c96b1bf01716417959af8edcb71614809f8b54fc1fbd12
    role: context
  - path: tests/test_add_lamassu_type_ii_system_trait.py
    sha256: 4fa3c3fb61e3dbe764d5576782a7c4624e3a44c8281f01cf4bd57b3e6469cc86
    role: context
  - path: tests/test_add_long_lamassu_system_trait.py
    sha256: 14dcf3aca990909900b6d2ad794f49f93235b688274af6e60bb5a895592f807a
    role: context
  - path: tests/test_add_short_lamassu_system_trait.py
    sha256: ccdd304617d2a4d73ae5384094fb287975e39df6b9fd5690cfb76f024159db56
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
  path: data/traits/genomics/lamassu_type_i_system.yaml
  target_id: traitmech:000573
  label: Lamassu type I system
  ownership_note: Check the classification of Lamassu type I alongside type II. Verify
    which distinctions apply to individual systems and preserve the limits on organism-level
    inference.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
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
  - traitmech:000573
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000573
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
  - traitmech:000573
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
  - traitmech:000573
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 953 records with
    graphs.
  target_ids:
  - traitmech:000573
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 419 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and the four relevant record writers.
  target_ids:
  - traitmech:000573
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_short_lamassu_system_trait.py tests/test_add_lamassu_type_i_system_trait.py
    tests/test_add_lamassu_type_ii_system_trait.py tests/test_add_long_lamassu_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000573
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000573
  command: just validate-strict data/traits/genomics/lamassu_type_i_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000573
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
  - traitmech:000573
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Both graph relationships
    follow existing parent links.
  target_ids:
  - traitmech:000573
  command: .venv/bin/python .temp/causal-20261210/lamassu-composition-m5-v1692/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the recorded paper passages with the same fields at introduction.
    Compared both component classes and confirmed the earlier verification notes for
    each passage. The original papers were unavailable for a fresh comparison.
  target_ids:
  - traitmech:000573
  command: .venv/bin/python .temp/causal-20261210/lamassu-composition-m5-v1692/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the two relationships, their evidence and all
    three grounded classes. The earlier question is linked to the type I class.
  target_ids:
  - traitmech:000573
  command: .venv/bin/python .temp/causal-20261210/lamassu-composition-m5-v1692/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000573
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 114 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000573
  command: .venv/bin/python .temp/causal-20261210/lamassu-composition-m5-v1692/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: first
  kind: record_content
  reference: data/traits/genomics/lamassu_type_i_system.yaml
  locator: Definition, evidence, existing example and discussion
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: The first excerpt names type I in one clade. The definition requires a
    specific component composition. The discussion leaves both the organism name and
    functional claims open.
  snapshot_sha256: 0e8758328a9ac178192034780feca8cc0341d9ec238a385ef960e3e9b45730da
- evidence_id: second
  kind: record_content
  reference: data/traits/genomics/lamassu_type_ii_system.yaml
  locator: Definition, evidence and discussion
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: The second class is defined by the presence of an additional component.
    Its first excerpt explicitly names type II. Its second passage is identical to
    the comparison in the type I record.
  snapshot_sha256: 108c96bbece6b2f36fb36edc0fdeb8f8b07634cad295a11a982630fc48dc6a68
- evidence_id: short
  kind: record_content
  reference: data/traits/genomics/short_lamassu_system.yaml
  locator: Definition and parent link
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: The short family uses a structural comparison. Membership alone does not
    assign a system to type I.
  snapshot_sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
- evidence_id: parent
  kind: record_content
  reference: data/traits/genomics/lamassu_system.yaml
  locator: Identifier and scope
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: Both system records use this Lamassu class as their direct parent.
  snapshot_sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
- evidence_id: first-origin
  kind: record_content
  reference: history/records/lamassu_type_i_system/2026-10-03T160119Z-codex-401411.yaml
  locator: Original type I review history
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: The earlier review documents direct checks of the recorded excerpts. The
    graph preserves the passage identifying type I.
  snapshot_sha256: 1662ed39bf37298a6df42065fe33b13c0e54c17b7578067102a7e370abd68a77
- evidence_id: second-origin
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
  locator: Original type II review history
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: The review documents full-text and abstract checks. The passage naming
    type II matches the committed record.
  snapshot_sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
- evidence_id: scope-change
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
  locator: Clarification of the relationship between the two classes
  accessed_at: '2026-12-26T16:39:04Z'
  support: supports
  summary: The distinction applies to individual systems. The update leaves open the
    possibility of both possession traits in a single organism and distinguishes missing
    data from evidence of absence.
  snapshot_sha256: ed88517df510ebe380c981d8774283b166fa45dc3df24943a2775a197c1966f0
- evidence_id: availability
  kind: search
  reference: Local search for the three cited studies
  locator: Local literature catalog and archived source text
  accessed_at: '2026-12-26T16:32:52Z'
  support: unknown
  summary: The passages survive in the original committed records. The searchable
    local material did not yield the articles.
  snapshot_sha256: 8bc56aaca805b9c16740538930c044ee9be7a6851b94d6699d9f11ec08c3fedb
  search_scope: Checked the catalog digest and revalidated hashes for 4,966 archived
    files and 1,464 other local objects from the earlier search, including ignored
    paths. Also checked one large PDF and 68 files with unsuccessful PDF text extraction.
    Objects without readable text remain a limitation. No OCR or external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: What supports the type I label?
  outcome: supported
  summary: The preserved passage names type I within Lamassu. The record requires
    evidence for the stated composition. A missing annotation leaves that classification
    unresolved.
  target_ids:
  - traitmech:000573
  evidence_ids:
  - first
  - first-origin
  - scope-change
- assessment_id: composition
  area: graph
  topic: Why does type II share the same parent?
  outcome: supported
  summary: The type II definition and the passage from Payne and colleagues both identify
    a second component class within Lamassu. The graph preserves both direct parent
    links.
  target_ids:
  - traitmech:000573
  evidence_ids:
  - first
  - second
  - second-origin
  - parent
- assessment_id: citations
  area: evidence
  topic: How many distinct studies are represented?
  outcome: supported
  summary: Each graph edge uses a separate paper. A third paper by Li and colleagues
    supplies the same passage in both records and counts once. The passages match
    the original records. The primary articles could not be rechecked locally.
  target_ids:
  - traitmech:000573
  evidence_ids:
  - first
  - second
  - first-origin
  - second-origin
  - availability
- assessment_id: family
  area: scope
  topic: Does the observation in one clade classify the whole short family?
  outcome: supported
  summary: The first passage applies to the reported clade. The short and long families
    describe a separate comparison. No equivalence between the two classifications
    follows.
  target_ids:
  - traitmech:000573
  evidence_ids:
  - first
  - first-origin
  - short
- assessment_id: possession
  area: scope
  topic: Can both possession traits apply to one organism?
  outcome: supported
  summary: The classification describes individual systems. An organism could carry
    systems of both types. The two parent links express no exclusion between organisms.
  target_ids:
  - traitmech:000573
  evidence_ids:
  - first
  - second
  - scope-change
- assessment_id: limits
  area: scope
  topic: What remains unresolved?
  outcome: unknown
  summary: The terms alone establish no biological activity. The historical example
    and its taxonomic attribution remain unchanged, and the discussion of organism
    names remains open.
  target_ids:
  - traitmech:000573
  evidence_ids:
  - first
  - availability
findings: []
actions: []
links:
- research/lamassu_type_i_system-classification-sources-2026-12-26.json
- research/lamassu_type_i_system-classification-research-2026-12-26.md
- history/records/lamassu_type_i_system/2026-12-26T163333Z-codex-e5d777.yaml
- history/records/lamassu_type_i_system/2026-10-03T160119Z-codex-401411.yaml
- history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
- history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
limitations:
- Both graph passages and the separate comparison match previously committed excerpts.
  The full papers were unavailable for direct local verification.
- The component distinction does not determine membership in a length family. A missing
  annotation alone cannot establish absence.
- The original example, its taxonomic identifier and the difference between historical
  and current source names were outside this review. No biological activity is inferred.
tags:
- microbiology
- classification
- genomics
```
