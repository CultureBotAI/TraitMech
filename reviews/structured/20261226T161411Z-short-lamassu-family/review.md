# How does the short Lamassu family relate to its HNH child?

- Review: 20261226T161411Z-short-lamassu-family
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T16:07:36Z
- Finished UTC: 2026-12-26T16:14:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two subclass edges follow the recorded phylogenetic classification and the narrower HNH definition. Type II describes a separate feature. A mechanism shared by the whole family remains unverified.

## Scope And Provenance

Review the structural family classification and the evidence behind each link.

Selection: This class lacked a graph. Its documented parent and child provide a direct test of how to distinguish structural families from component classifications.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4ae384230fd61d41f7b3960cd7ae92a90fca7e64.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000570 | data/traits/genomics/short_lamassu_system.yaml | maintained | short Lamassu system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000570 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000570 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000570 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000570 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000570 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000570 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000570 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000570 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000570 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000570 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000570 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000570 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000570 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000570 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000570 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000570 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000570 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000570 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000570 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000570 | The dashboard reflects the new curation timestamp and 950 records with graphs. |
| focused tests | passed | True | traitmech:000570 | All 382 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and the three relevant record writers. |
| history recheck | passed | True | traitmech:000570 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000570 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000570 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000570 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000570 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Both graph relationships follow existing parent links. |
| source check | passed | True | traitmech:000570 | Compared the recorded paper passages with the same fields at introduction. Traced both changes of parent for the HNH class and checked the earlier source verification notes. No original paper was retrieved. |
| product comparison | passed | True | traitmech:000570 | The rendered page preserves the two relationships, their evidence and all three grounded classes. The earlier question is linked to the short family. |
| qc | passed | True | traitmech:000570 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000570 | The 114 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does short designate?

identity: supported. Targets: traitmech:000570.

The records distinguish two families by their relative coiled-coil lengths in the phylogeny. A fixed cutoff for a single observation would require additional evidence.

### Why include the HNH child?

graph: supported. Targets: traitmech:000570.

Its definition requires the short form. The paper excerpt assigns HNH to short Lamassu. The edge is limited to the curated definition.

### Why point from the short family to Lamassu?

graph: supported. Targets: traitmech:000570.

The shared parent of the short and long classes is the broader Lamassu class. The two-clade comparison explains this direction. The graph contains only subclass relations.

### How does the type II classification relate to this branch?

scope: supported. Targets: traitmech:000570.

The child has two parents because it meets two different criteria. A shared child does not entail an equivalence or a subclass relation between the parents.

### What was verified directly?

evidence: supported. Targets: traitmech:000570.

Both excerpts match the recorded text at the original commits. The historical checks cover the citations. The withdrawn taxonomic passage is absent from both edges.

### Can the same function be assigned across the family?

scope: unknown. Targets: traitmech:000570.

Class membership alone supplies no such evidence. The question about function and ambiguous placements stays open. The article and figures could not be rechecked directly.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| child | data/traits/genomics/lamassu_hnh_system.yaml; Definition, first evidence item, parents and discussion | supports | The curated definition specifically places this class in the short family. The first excerpt explicitly associates HNH with that family. The discussion documents a difference between the biological class and a broader detector label. |
| family | data/traits/genomics/short_lamassu_system.yaml; Definition, first evidence item and open discussion | supports | The excerpt describes two clades distinguished mainly by coiled-coil length. The accompanying note places the comparison in the LmuB phylogeny. The definition identifies short Lamassu as one of those families. |
| long | data/traits/genomics/long_lamassu_system.yaml; Definition and first evidence item | supports | The other family shares the same parent and cites the same comparison. Repetition of this quotation supplies no independent replication. |
| component | history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml; History of the second parent | supports | The second parent was added while retaining the original short family parent. The component criterion and the structural family criterion apply independently. |
| hnh-source | history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml; Original evidence verification | supports | The earlier curation history reports checking all eight excerpts against their sources. The first excerpt is still identical to the one recorded at introduction. |
| family-source | history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml; History of the excerpt correction | supports | A redundant taxonomic excerpt was removed after a concern about text boundaries. Five excerpts remained. The two-clade comparison is unchanged and does not rely on the removed excerpt. |
| availability | DOI:10.1073/pnas.2519643122; Local literature catalog and worktree source archive | unknown | The available text search did not identify an original article copy. The two recorded excerpts are from a single publication. This review checks their provenance and application to the class hierarchy. |

## Limits And Additional Notes

- The two edge excerpts come from prior curation of one paper. This review checked the recorded text and its Git history. The article and its figures were unavailable for a fresh comparison in the searched local sources.
- The class definitions determine the direction of each relationship. A detector label or a length estimate alone cannot assign a borderline case.
- The existing example, historical source attribution and taxonomic identifiers were retained without a new primary or database check. The graph makes no functional prediction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T161411Z-short-lamassu-family
kind: record
repository: CultureBotAI/TraitMech
title: How does the short Lamassu family relate to its HNH child?
started_at: '2026-12-26T16:07:36Z'
finished_at: '2026-12-26T16:14:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the record history with the older paper
    excerpts, checked the scope of both parents and inspected the rendered graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two subclass edges follow the recorded phylogenetic classification and
  the narrower HNH definition. Type II describes a separate feature. A mechanism shared
  by the whole family remains unverified.
scope:
  description: Review the structural family classification and the evidence behind
    each link.
  selection: This class lacked a graph. Its documented parent and child provide a
    direct test of how to distinguish structural families from component classifications.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000570
  exclusions:
  - target: Independent paper, figure and taxon verification
    reason: The original study was unavailable in the searched material. The existing
      example and historical attribution were preserved.
  - target: Functional predictions and ambiguous family assignments
    reason: The scope is limited to established relationships between curated classes.
source:
  git_revision: 4ae384230fd61d41f7b3960cd7ae92a90fca7e64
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
    sha256: 862bba1a18a058960fa57b475aa55e3478d33a0083946a78bfd8ba76463e502e
    role: context
  - path: app/dashboard/priority.html
    sha256: 542b4ab5d342a88bd58be4c7e476538c79ca3b30e21ab58b519a40678b9c8082
    role: context
  - path: app/dashboard/priority.json
    sha256: b4b20a7e589835b23a133c2af7bb97e89df6647ca4f1b9e91d3289d3a83565ea
    role: context
  - path: app/discussions/data.js
    sha256: ef0f410729fd3d8553ee9fa95eee3b210002fb54d5b541c70c34733701c14bd2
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
    sha256: 72bd0c65b85986c115ab496a71bbd02e5031ae37b480b2914c0ea347775587cb
    role: context
  - path: dashboard/index.html
    sha256: bd6c75bc0cd030e6227274e75ba910e44e83212ee767b9dfde74ff0717d924f5
    role: context
  - path: data/traits/genomics/lamassu_fmo_system.yaml
    sha256: 3bd0e8d15cf27980300c8fc955ac847179283e5654b79ceb4c28874a624ba9ff
    role: context
  - path: data/traits/genomics/lamassu_hnh_system.yaml
    sha256: e39d6cc6e7b9ceafe9f9a453bcbe0a097f65fd9e2138a1fbb8d09d9ed3090c7c
    role: context
  - path: data/traits/genomics/lamassu_smek_system.yaml
    sha256: 4d8df1f059b146bb9ca465a7f77b4689d9a813dcd338523caf4055ac376bceaf
    role: context
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_i_system.yaml
    sha256: 24bd7dddaad02674d17aabab9807d81fe6419606898393738daff203ebb2cdf0
    role: context
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 108c96bbece6b2f36fb36edc0fdeb8f8b07634cad295a11a982630fc48dc6a68
    role: context
  - path: data/traits/genomics/long_lamassu_system.yaml
    sha256: e04e8ac028d8681ce39e820eebb09c04cc0cace74a926b2dac7d1d063801ae80
    role: context
  - path: data/traits/genomics/short_lamassu_system.yaml
    sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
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
  - path: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
    sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml
    sha256: d20a90814d25bf25f0d0fa026481f75fd5a2e213e96479457d7f3e05e90479a4
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
    sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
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
    sha256: 7fb78e38904174bb6fbd5f83b048b54ade24bcbc46d51ac4152c2b617c195a2c
    role: context
  - path: pages/category/ecology.html
    sha256: 6c9b1a69d73011cf88c2f2e9879fe0b3b2d4882e4ca9149c57e56dbb4ce92b3d
    role: context
  - path: pages/category/environment.html
    sha256: f2d59b9ecacbb2b656d42c59f56cffcd8873fa6d6d53a55cf3d7f83d1aaa2da6
    role: context
  - path: pages/category/genomics.html
    sha256: c02c329029e6beb6b89e7d78b27c530567fca8af1bf55f67bf4429e11fe49cb0
    role: context
  - path: pages/category/metabolism.html
    sha256: a3ced44cccfb6fea0dabaa5bdc567b1dd3fcf5bb2126819e2946c95350d0629e
    role: context
  - path: pages/category/morphology.html
    sha256: ae99ed6f457167afba0a9eedcd9dbec3c81366fcf7ca7044f55090921b58188f
    role: context
  - path: pages/category/observation.html
    sha256: 752ba606847947fd2491b6a6be61da1575c3ca2da3ae556444d07da28aebc0ab
    role: context
  - path: pages/category/other.html
    sha256: d18099ce45ef8252ceaf66366b914f0f0866bd6d79dd0910918a06be8041926b
    role: context
  - path: pages/category/physiology.html
    sha256: 4918a3ffd1d875772c4b06f9015151e085568c504a10b20c2132a44757678f10
    role: context
  - path: pages/category/quantitative_property.html
    sha256: cecbce159c23b8768e857c9aa70cfb4d967875881f3b4400b05705b55c475041
    role: context
  - path: pages/category/upper.html
    sha256: cec0ced3a9e2c47fd1149411e9ee9779ebfe0fa991b865e162d596b07ba23542
    role: context
  - path: pages/data/traits.json
    sha256: 3ec43ed689cc3f600e60f94cbd760e3ec03005998d0fcfa20f101870645a2785
    role: context
  - path: pages/graph.html
    sha256: 81a6ac813e472e98a366a369e5bad0dbecce4d715c05899ab4054ee743a70227
    role: context
  - path: pages/index.html
    sha256: 4bbb5e7c67bff2539af1fc80e2323f7be843c9167e53e9958d2047daf9e202cb
    role: context
  - path: pages/map.html
    sha256: 6b8040c3a9a5a672f73091a46ef2515effb462e0b833793e153f95fbd21c1748
    role: context
  - path: pages/sequence-map.html
    sha256: dfaef85794f4200f09622a27776ea5e78d08541ea476d7e3316237bc270f235b
    role: context
  - path: pages/traits/genomics/short_lamassu_system.html
    sha256: d8cf016e93db3e176efc9e8709c77a9d6bde49d0724f756d99ccacabf5f86d1d
    role: context
  - path: pages/umap.html
    sha256: ff58de3ddc241f1a4844f31529c02bc97196715d43db9d8f9165e8ab28adf077
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0279102640fe595fe63e1ffe9a84c9aaba17aa52f2c0d2c5d869ba978a8dd474
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 772f2ea352362da45c7bf2b36c30f95a972f237f1dcb79cf175b5a58cac69eeb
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
  - path: research/short_lamassu_system-classification-research-2026-12-26.md
    sha256: 4bf9fe69780c7cc796e643c3dca88015f3e3652ab2a19d3ca7f5891d947f1d04
    role: context
  - path: research/short_lamassu_system-classification-sources-2026-12-26.json
    sha256: 31c7d75e2f713ebfeeed072a5d4ecfd65b626a479a6d9abf9cdf64ab34926d46
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_lamassu_hnh_system_trait.py
    sha256: d577b8bb6c983129e0e4a1f170c3b8799aec008d3301fcc7d2b4b834693b47bc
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
  - path: tests/test_add_lamassu_hnh_system_trait.py
    sha256: d9a790d868e11f107bf56f68fa25505ea2158e6f65853b713fbbe8ee6b38ef24
    role: context
  - path: tests/test_add_lamassu_type_ii_system_trait.py
    sha256: 4fa3c3fb61e3dbe764d5576782a7c4624e3a44c8281f01cf4bd57b3e6469cc86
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
  path: data/traits/genomics/short_lamassu_system.yaml
  target_id: traitmech:000570
  label: short Lamassu system
  ownership_note: Review short Lamassu as a family classification. Check the scope
    of its child and parent against the recorded paper excerpts and the history of
    both records.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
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
  - traitmech:000570
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000570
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
  - traitmech:000570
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
  - traitmech:000570
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 950 records with
    graphs.
  target_ids:
  - traitmech:000570
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 382 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and the three relevant record writers.
  target_ids:
  - traitmech:000570
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_short_lamassu_system_trait.py tests/test_add_lamassu_hnh_system_trait.py
    tests/test_add_lamassu_type_ii_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000570
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000570
  command: just validate-strict data/traits/genomics/short_lamassu_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000570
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
  - traitmech:000570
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
  - traitmech:000570
  command: .venv/bin/python .temp/causal-20261210/short-family-m5-v1689/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the recorded paper passages with the same fields at introduction.
    Traced both changes of parent for the HNH class and checked the earlier source
    verification notes. No original paper was retrieved.
  target_ids:
  - traitmech:000570
  command: .venv/bin/python .temp/causal-20261210/short-family-m5-v1689/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the two relationships, their evidence and all
    three grounded classes. The earlier question is linked to the short family.
  target_ids:
  - traitmech:000570
  command: .venv/bin/python .temp/causal-20261210/short-family-m5-v1689/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000570
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 114 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000570
  command: .venv/bin/python .temp/causal-20261210/short-family-m5-v1689/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: child
  kind: record_content
  reference: data/traits/genomics/lamassu_hnh_system.yaml
  locator: Definition, first evidence item, parents and discussion
  accessed_at: '2026-12-26T16:14:11Z'
  support: supports
  summary: The curated definition specifically places this class in the short family.
    The first excerpt explicitly associates HNH with that family. The discussion documents
    a difference between the biological class and a broader detector label.
  snapshot_sha256: e39d6cc6e7b9ceafe9f9a453bcbe0a097f65fd9e2138a1fbb8d09d9ed3090c7c
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/short_lamassu_system.yaml
  locator: Definition, first evidence item and open discussion
  accessed_at: '2026-12-26T16:14:11Z'
  support: supports
  summary: The excerpt describes two clades distinguished mainly by coiled-coil length.
    The accompanying note places the comparison in the LmuB phylogeny. The definition
    identifies short Lamassu as one of those families.
  snapshot_sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
- evidence_id: long
  kind: record_content
  reference: data/traits/genomics/long_lamassu_system.yaml
  locator: Definition and first evidence item
  accessed_at: '2026-12-26T16:14:11Z'
  support: supports
  summary: The other family shares the same parent and cites the same comparison.
    Repetition of this quotation supplies no independent replication.
  snapshot_sha256: e04e8ac028d8681ce39e820eebb09c04cc0cace74a926b2dac7d1d063801ae80
- evidence_id: component
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
  locator: History of the second parent
  accessed_at: '2026-12-26T16:14:11Z'
  support: supports
  summary: The second parent was added while retaining the original short family parent.
    The component criterion and the structural family criterion apply independently.
  snapshot_sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
- evidence_id: hnh-source
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
  locator: Original evidence verification
  accessed_at: '2026-12-26T16:14:11Z'
  support: supports
  summary: The earlier curation history reports checking all eight excerpts against
    their sources. The first excerpt is still identical to the one recorded at introduction.
  snapshot_sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
- evidence_id: family-source
  kind: record_content
  reference: history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml
  locator: History of the excerpt correction
  accessed_at: '2026-12-26T16:14:11Z'
  support: supports
  summary: A redundant taxonomic excerpt was removed after a concern about text boundaries.
    Five excerpts remained. The two-clade comparison is unchanged and does not rely
    on the removed excerpt.
  snapshot_sha256: 4f683a10eaff10b4aa836b217dea455a6fd577bb88a799eec28f23189ca034b7
- evidence_id: availability
  kind: search
  reference: DOI:10.1073/pnas.2519643122
  locator: Local literature catalog and worktree source archive
  accessed_at: '2026-12-26T16:07:39.053779Z'
  support: unknown
  summary: The available text search did not identify an original article copy. The
    two recorded excerpts are from a single publication. This review checks their
    provenance and application to the class hierarchy.
  snapshot_sha256: ff582e61ad2cf84db9ad21d7bd169811951910808e33e27530c1bfc76cad8623
  search_scope: The search included ignored paths and looked for the family name,
    publication identifiers and terminology in 4,966 local source files and 1,464
    additional catalog objects. Short text layers, images, unavailable objects and
    unsupported formats limit the search. No external retrieval.
assessments:
- assessment_id: rank
  area: identity
  topic: What does short designate?
  outcome: supported
  summary: The records distinguish two families by their relative coiled-coil lengths
    in the phylogeny. A fixed cutoff for a single observation would require additional
    evidence.
  target_ids:
  - traitmech:000570
  evidence_ids:
  - family
  - long
- assessment_id: inclusion
  area: graph
  topic: Why include the HNH child?
  outcome: supported
  summary: Its definition requires the short form. The paper excerpt assigns HNH to
    short Lamassu. The edge is limited to the curated definition.
  target_ids:
  - traitmech:000570
  evidence_ids:
  - child
  - family
  - hnh-source
- assessment_id: relation
  area: graph
  topic: Why point from the short family to Lamassu?
  outcome: supported
  summary: The shared parent of the short and long classes is the broader Lamassu
    class. The two-clade comparison explains this direction. The graph contains only
    subclass relations.
  target_ids:
  - traitmech:000570
  evidence_ids:
  - family
  - long
  - family-source
- assessment_id: criteria
  area: scope
  topic: How does the type II classification relate to this branch?
  outcome: supported
  summary: The child has two parents because it meets two different criteria. A shared
    child does not entail an equivalence or a subclass relation between the parents.
  target_ids:
  - traitmech:000570
  evidence_ids:
  - child
  - component
  - family
- assessment_id: history
  area: evidence
  topic: What was verified directly?
  outcome: supported
  summary: Both excerpts match the recorded text at the original commits. The historical
    checks cover the citations. The withdrawn taxonomic passage is absent from both
    edges.
  target_ids:
  - traitmech:000570
  evidence_ids:
  - family-source
  - hnh-source
  - availability
- assessment_id: function
  area: scope
  topic: Can the same function be assigned across the family?
  outcome: unknown
  summary: Class membership alone supplies no such evidence. The question about function
    and ambiguous placements stays open. The article and figures could not be rechecked
    directly.
  target_ids:
  - traitmech:000570
  evidence_ids:
  - family
  - child
  - availability
findings: []
actions: []
links:
- research/short_lamassu_system-classification-sources-2026-12-26.json
- research/short_lamassu_system-classification-research-2026-12-26.md
- history/records/short_lamassu_system/2026-12-26T160833Z-codex-1c17a5.yaml
- history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml
- history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
- history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
limitations:
- The two edge excerpts come from prior curation of one paper. This review checked
  the recorded text and its Git history. The article and its figures were unavailable
  for a fresh comparison in the searched local sources.
- The class definitions determine the direction of each relationship. A detector label
  or a length estimate alone cannot assign a borderline case.
- The existing example, historical source attribution and taxonomic identifiers were
  retained without a new primary or database check. The graph makes no functional
  prediction.
tags:
- microbiology
- classification
- genomics
```
