# How does Hachiman type II relate to the accepted type I class?

- Review: 20261226T174158Z-hachiman-type-ii-classification
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T17:34:36Z
- Finished UTC: 2026-12-26T17:41:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised discussion resolves the obsolete type I lead. Both types belong directly under Hachiman. The retained evidence supports these names and their hierarchy. Type II activity remains an open question.

## Scope And Provenance

Review the names, hierarchy and evidence boundaries of the Hachiman type II possession record.

Selection: The type II record lacked a graph and its discussion described type I both as a lead and as an accepted class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 535b3eccf0079f55378f95a59b09d62b1163a0d8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000574 | data/traits/genomics/hachiman_type_ii_system.yaml | maintained | Hachiman type II system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000574 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000574 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000574 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000574 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000574 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000574 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000574 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000574 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000574 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000574 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000574 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000574 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000574 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000574 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000574 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000574 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000574 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000574 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000574 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000574 | The dashboard reflects the new curation timestamp and 958 records with graphs. |
| focused tests | passed | True | traitmech:000574 | All 368 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and both Hachiman subtype writers. |
| history recheck | passed | True | traitmech:000574 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000574 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000574 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000574 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000574 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Four distinct recorded excerpts support three direct parent links. |
| source check | passed | True | traitmech:000574 | Matched four excerpts to their first committed versions. Checked the naming history, both direct children and the correction to the family definition. The original publications were unavailable for direct comparison. |
| product comparison | passed | True | traitmech:000574 | The rendered page preserves all three relationships, their evidence and all four grounded classes. The open discussion links to type II. |
| qc | passed | True | traitmech:000574 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000574 | The 107 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Is type I still a candidate name?

identity: supported. Targets: traitmech:000574.

The first version of the type II discussion described an earlier stage of curation. The later reference to traitmech:000575 records acceptance. The revised discussion now agrees with the family and type I records.

### How are the two types related?

graph: supported. Targets: traitmech:000574.

Both have Hachiman as their direct parent. The third link places Hachiman in its broader category. The order in which the names appeared does not establish an evolutionary sequence.

### Can the two classes be treated as mutually exclusive groups of organisms?

graph: supported. Targets: traitmech:000574.

Each definition concerns a locus. The classification alone cannot exclude an organism with different loci that satisfy the two definitions.

### What does the later citation add?

evidence: supported. Targets: traitmech:000574.

The recorded sentence from Payne and colleagues names both groups. Cui and colleagues credit the original classification. The four excerpts support the names and hierarchy. The later use of those names supplies no independent experiment on type II. Direct comparison with the papers remains unavailable.

### Can the family account establish type II function?

scope: unknown. Targets: traitmech:000574.

The earlier scope correction confines the functional observations to particular type I systems. The classification leaves the type II mechanism open.

### Does the example establish activity in the source organism?

scope: unknown. Targets: traitmech:000574.

The record distinguishes the source organism from the assay host. Activity in the former remains unresolved. The example is unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| second | data/traits/genomics/hachiman_type_ii_system.yaml; Definition, example, evidence notes and open discussion | supports | The record describes possession of a type II locus. The source organism in the example differs from the host of the reported assay. The discussion now identifies the separate type I class. |
| first | data/traits/genomics/hachiman_type_i_system.yaml; First two excerpts and parent assignment | supports | The first excerpt names both types in the same sentence. The second credits the original authors. Type I has the same parent as type II. |
| family | data/traits/genomics/hachiman_system.yaml; Definition, scope notes and final graph edge | supports | The broader class applies to the family. The functional statements on this record concern particular type I systems. |
| parent | data/traits/genomics/phage_defense_system.yaml; Identifier and label | supports | The broader parent named in the family record resolves to the phage defense system class. |
| origin | history/records/hachiman_system/2026-09-15T145054Z-codex-da4285.yaml; History of the original Hachiman record | supports | The family record predates the two subtype records. Its final graph link supplies the family classification. |
| correction | history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml; Change to the family definition | supports | The earlier correction removed an unsupported universal claim and confined the functional account to its studied scope. |
| crosslink | history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml; Update to the family discussion | supports | The family record acknowledges the separate type I record. |
| accepted | history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml; Creation of the type I class | supports | The curator accepted type I as a separate class and recorded the passages underlying the two names. |
| initial | history/records/hachiman_type_ii_system/2026-10-03T181202Z-codex-c9268f.yaml; Creation of the type II class | supports | The first type II record predates the type I record. At that point type I was a lead. |
| later | history/records/hachiman_type_ii_system/2026-10-03T184113Z-codex-60049e.yaml; Subsequent edit of the type II discussion | supports | The edit added a reference to the accepted type I class without removing the earlier description of it as a lead. |
| availability | Local search for the Payne and Cui publications cited on the Hachiman links; Archived files and local literature catalog | unknown | The names and publication identifiers yielded no matches in the local material checked. Each excerpt could be compared with the earlier version in Git. Neither article could be checked directly. |

## Limits And Additional Notes

- The four excerpts match the earlier committed records. Neither publication was available locally for fresh comparison.
- Cui and colleagues attribute the names to Payne and colleagues. Their terminology adds no independent experiment on type II.
- The example identifies the organism of origin. Activity in that organism and the role of the additional component remain open. No new taxonomic or protein verification was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T174158Z-hachiman-type-ii-classification
kind: record
repository: CultureBotAI/TraitMech
title: How does Hachiman type II relate to the accepted type I class?
started_at: '2026-12-26T17:34:36Z'
finished_at: '2026-12-26T17:41:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the initial and amended discussions, traced
    each excerpt to its earlier Git version and checked the rendered links against
    the parent assignments.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised discussion resolves the obsolete type I lead. Both types belong
  directly under Hachiman. The retained evidence supports these names and their hierarchy.
  Type II activity remains an open question.
scope:
  description: Review the names, hierarchy and evidence boundaries of the Hachiman
    type II possession record.
  selection: The type II record lacked a graph and its discussion described type I
    both as a lead and as an accepted class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000574
  exclusions:
  - target: Fresh publication and taxonomic checks
    reason: Neither paper was available for direct comparison. The existing example
      was preserved without renewed taxonomic resolution.
  - target: Functional interpretation and edits to related classes
    reason: The family, sibling and broader class served as context. The naming evidence
      does not resolve type II function.
source:
  git_revision: 535b3eccf0079f55378f95a59b09d62b1163a0d8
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
    sha256: 2fb0cfc43f2cbdd61f1a78b442fcc7e2508ce706ae90bf299d0c9c4a4eb5f799
    role: context
  - path: app/dashboard/priority.html
    sha256: 45d7ebaff52c0fc54d3e36d6ca0849bc7ea30c2619a2646d706b5d072c6bac80
    role: context
  - path: app/dashboard/priority.json
    sha256: 4bcc28073d197270bbd6bb61b00a70d07e41834fcbd4fdd47372f70663ef6dde
    role: context
  - path: app/discussions/data.js
    sha256: aaac6fb940e82ba3b26bffc097c2000b082aba425ed2f7cbcccf4ddbd4566154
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
    sha256: 7ff99a60563e694d05afca889f531f18eb9de354cc1d1c65bfd15180e25e2b2a
    role: context
  - path: dashboard/index.html
    sha256: 9b5784422d43d0f00d926e40eb516acaab593e541267e01ac332c5c91a943393
    role: context
  - path: data/traits/genomics/hachiman_system.yaml
    sha256: e2a8d9a722e0c52bf560662fb6c2277557ad1910c4ce4d18d32a63bee9185ba4
    role: context
  - path: data/traits/genomics/hachiman_type_i_system.yaml
    sha256: 0abedb1dcea6b34412adbabbe844b852c7c3ca1b18ad0b4dbf7248b1c614649c
    role: context
  - path: data/traits/genomics/hachiman_type_ii_system.yaml
    sha256: 1d4eddbabaf2cd0db9bf626aa5b43e791a324ae2685bfdc044c4634c958d8b9f
    role: target
  - path: data/traits/genomics/phage_defense_system.yaml
    sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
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
  - path: history/records/hachiman_system/2026-09-15T145054Z-codex-da4285.yaml
    sha256: 05060a704f73ac5bdcd36de4d99c5527326597417f715f4db579ffea7acecb40
    role: context
  - path: history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml
    sha256: b8e73198218e35f55fcdb55edbb7887614d39840728295fbbb1966c37d0440da
    role: context
  - path: history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml
    sha256: 4828ee5ce36ae5c38ae3e275be8fb631a81fcf98cdde43fca523a8d4a0012c77
    role: context
  - path: history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml
    sha256: 6383ca770331f53f314a5d8101ddef3a400cd4af73cd2dd541bb26d919deb7c6
    role: context
  - path: history/records/hachiman_type_ii_system/2026-10-03T181202Z-codex-c9268f.yaml
    sha256: e37141958873acea1aa8adcf255f72be1816739e01993163281dd5725f39eb45
    role: context
  - path: history/records/hachiman_type_ii_system/2026-10-03T184113Z-codex-60049e.yaml
    sha256: a4c9f6b540713ce48104047513d8863003a23320089c186ea4f418f964b22b4c
    role: context
  - path: history/records/hachiman_type_ii_system/2026-12-26T173624Z-codex-613d64.yaml
    sha256: 5444ddb972cf771d2c7eb142857c876b034518bdd9873f30d8a1a4f5c13c1e21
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
    sha256: 1678fac215883c37a43ef5ba4a1c41ec78f5c28c147ca860e9b655ed36c76c58
    role: context
  - path: pages/category/ecology.html
    sha256: 3876df93e976636c0b344430eaf048a73f56744904306eeb1f1c48785f4d7797
    role: context
  - path: pages/category/environment.html
    sha256: 00ea7b1765fcb77c5a1117f918272cd32312082ef156b277de82dcf263767041
    role: context
  - path: pages/category/genomics.html
    sha256: f3f4019f1d90df51be90c555cf7008d5bde316ccd963291eaee824296fe767d4
    role: context
  - path: pages/category/metabolism.html
    sha256: 88e05878d3ddfbfa747c4d1d8f033bd5f7ee4e56e0ec45751387b29de5a232a0
    role: context
  - path: pages/category/morphology.html
    sha256: cc0b1b7929ff337e5a54f5d253c2dc3c86f70852aaaddb475d1b6bde8694b246
    role: context
  - path: pages/category/observation.html
    sha256: e3243fe10668c12daac7df61d1464f299a3eb14b9ee4c88ce6bed3b428112cf0
    role: context
  - path: pages/category/other.html
    sha256: 3990d12983c78e7dc7ec829cc3da0a25037d30c612fea8b0fd7dfde936d35328
    role: context
  - path: pages/category/physiology.html
    sha256: 0d5a41f5d0b64e133ca5d76b606bbcf539b1c44ffc0547a4741f16c974ede045
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 453e44caf2d2898a0611ed863dd12d909b6ef5ced9b6695556debe7144b16118
    role: context
  - path: pages/category/upper.html
    sha256: 955022592ecc4ed67228d08fd62919fa6fced4b96d6a6a4147c2d9f8588d4948
    role: context
  - path: pages/data/traits.json
    sha256: 7c0fd1b29eadf38ac49a9c6cb71206642d4914cd84038510b5bf8350bd346ee3
    role: context
  - path: pages/graph.html
    sha256: e48bc08cf7c07158f6b37dff621059a4f9aae6bbc5d995e2fff06550a1846ffe
    role: context
  - path: pages/index.html
    sha256: 7eaf533207612c4ddd61dfe04933bc8822621f9e115e217a89976a925148084e
    role: context
  - path: pages/map.html
    sha256: e3d2a2482d4b313acb1cb19ecd657c1b24a34445cf3e4a5a9860fe4fc6597007
    role: context
  - path: pages/sequence-map.html
    sha256: fce271afcbc3fa6a8e3b75fddde92ddff00eb87dba3f1043e648c731a8b55d73
    role: context
  - path: pages/traits/genomics/hachiman_type_ii_system.html
    sha256: 6585153142e9b436de7f53ae48e13a585b04555dbfd59f6041dade99a21659e4
    role: context
  - path: pages/umap.html
    sha256: fbb6fb62d6c24ba6f8cbcf01eec6eba763c1e8167fa476327f1008cc60609838
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ab016b249a2d7e55f8d59a95f585bdd78f4e52461f56c1af20966976a96b66c8
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: caf504063ba1ca7102852d2d12c778946c528d6a928ae77b19b20343a5ecf52d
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
  - path: research/hachiman_type_ii_system-classification-research-2026-12-26.md
    sha256: d3fb93ad7abaa481963f069093647a73e2a71d8218d563c2da12d642f5f1e792
    role: context
  - path: research/hachiman_type_ii_system-classification-sources-2026-12-26.json
    sha256: 8c2db6762e4fa8ec63ac618952d7443a6ab1704575201d08e248552c7780c1be
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_hachiman_system_trait.py
    sha256: 8ef1ebdc4c8ac839059e60d73965f6850be37930775d29ae71180b4652d5079c
    role: context
  - path: scripts/add_hachiman_type_i_system_trait.py
    sha256: 0e72400d96ba72ae7c7bf087b8be9d9582cf04ceb9d2e659f7c235c565cb9fee
    role: context
  - path: scripts/add_hachiman_type_ii_system_trait.py
    sha256: 59cb9185f45a1941fbf56340788da802cde49a554634c309b320a3cd2bdfa31d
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
  - path: tests/test_add_hachiman_type_i_system_trait.py
    sha256: 177f0a8573c8cd9d96a6990cbd7286e0152c983b55692915317746aff729cf2d
    role: context
  - path: tests/test_add_hachiman_type_ii_system_trait.py
    sha256: 1fa0434f81da213fffa6654bee8ea5e28687c4b0f7e2151338611be94f7cde2b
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
  path: data/traits/genomics/hachiman_type_ii_system.yaml
  target_id: traitmech:000574
  label: Hachiman type II system
  ownership_note: Reconcile the two statements about the status of the type I name
    in the Hachiman type II record. Check what the original classification and its
    later usage support. Keep questions of function open.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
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
  - traitmech:000574
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000574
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
  - traitmech:000574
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
  - traitmech:000574
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 958 records with
    graphs.
  target_ids:
  - traitmech:000574
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 368 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and both Hachiman subtype writers.
  target_ids:
  - traitmech:000574
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_hachiman_type_i_system_trait.py
    tests/test_add_hachiman_type_ii_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000574
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000574
  command: just validate-strict data/traits/genomics/hachiman_type_ii_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000574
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
  - traitmech:000574
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Four distinct recorded
    excerpts support three direct parent links.
  target_ids:
  - traitmech:000574
  command: .venv/bin/python .temp/causal-20261210/hachiman-type-ii-m5-v1698/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched four excerpts to their first committed versions. Checked the naming
    history, both direct children and the correction to the family definition. The
    original publications were unavailable for direct comparison.
  target_ids:
  - traitmech:000574
  command: .venv/bin/python .temp/causal-20261210/hachiman-type-ii-m5-v1698/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves all three relationships, their evidence and
    all four grounded classes. The open discussion links to type II.
  target_ids:
  - traitmech:000574
  command: .venv/bin/python .temp/causal-20261210/hachiman-type-ii-m5-v1698/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000574
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 107 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000574
  command: .venv/bin/python .temp/causal-20261210/hachiman-type-ii-m5-v1698/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: second
  kind: record_content
  reference: data/traits/genomics/hachiman_type_ii_system.yaml
  locator: Definition, example, evidence notes and open discussion
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The record describes possession of a type II locus. The source organism
    in the example differs from the host of the reported assay. The discussion now
    identifies the separate type I class.
  snapshot_sha256: 1d4eddbabaf2cd0db9bf626aa5b43e791a324ae2685bfdc044c4634c958d8b9f
- evidence_id: first
  kind: record_content
  reference: data/traits/genomics/hachiman_type_i_system.yaml
  locator: First two excerpts and parent assignment
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The first excerpt names both types in the same sentence. The second credits
    the original authors. Type I has the same parent as type II.
  snapshot_sha256: 0abedb1dcea6b34412adbabbe844b852c7c3ca1b18ad0b4dbf7248b1c614649c
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/hachiman_system.yaml
  locator: Definition, scope notes and final graph edge
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The broader class applies to the family. The functional statements on this
    record concern particular type I systems.
  snapshot_sha256: e2a8d9a722e0c52bf560662fb6c2277557ad1910c4ce4d18d32a63bee9185ba4
- evidence_id: parent
  kind: record_content
  reference: data/traits/genomics/phage_defense_system.yaml
  locator: Identifier and label
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The broader parent named in the family record resolves to the phage defense
    system class.
  snapshot_sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
- evidence_id: origin
  kind: record_content
  reference: history/records/hachiman_system/2026-09-15T145054Z-codex-da4285.yaml
  locator: History of the original Hachiman record
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The family record predates the two subtype records. Its final graph link
    supplies the family classification.
  snapshot_sha256: 05060a704f73ac5bdcd36de4d99c5527326597417f715f4db579ffea7acecb40
- evidence_id: correction
  kind: record_content
  reference: history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml
  locator: Change to the family definition
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The earlier correction removed an unsupported universal claim and confined
    the functional account to its studied scope.
  snapshot_sha256: b8e73198218e35f55fcdb55edbb7887614d39840728295fbbb1966c37d0440da
- evidence_id: crosslink
  kind: record_content
  reference: history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml
  locator: Update to the family discussion
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The family record acknowledges the separate type I record.
  snapshot_sha256: 4828ee5ce36ae5c38ae3e275be8fb631a81fcf98cdde43fca523a8d4a0012c77
- evidence_id: accepted
  kind: record_content
  reference: history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml
  locator: Creation of the type I class
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The curator accepted type I as a separate class and recorded the passages
    underlying the two names.
  snapshot_sha256: 6383ca770331f53f314a5d8101ddef3a400cd4af73cd2dd541bb26d919deb7c6
- evidence_id: initial
  kind: record_content
  reference: history/records/hachiman_type_ii_system/2026-10-03T181202Z-codex-c9268f.yaml
  locator: Creation of the type II class
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The first type II record predates the type I record. At that point type
    I was a lead.
  snapshot_sha256: e37141958873acea1aa8adcf255f72be1816739e01993163281dd5725f39eb45
- evidence_id: later
  kind: record_content
  reference: history/records/hachiman_type_ii_system/2026-10-03T184113Z-codex-60049e.yaml
  locator: Subsequent edit of the type II discussion
  accessed_at: '2026-12-26T17:41:58Z'
  support: supports
  summary: The edit added a reference to the accepted type I class without removing
    the earlier description of it as a lead.
  snapshot_sha256: a4c9f6b540713ce48104047513d8863003a23320089c186ea4f418f964b22b4c
- evidence_id: availability
  kind: search
  reference: Local search for the Payne and Cui publications cited on the Hachiman
    links
  locator: Archived files and local literature catalog
  accessed_at: '2026-12-26T17:35:36Z'
  support: unknown
  summary: The names and publication identifiers yielded no matches in the local material
    checked. Each excerpt could be compared with the earlier version in Git. Neither
    article could be checked directly.
  snapshot_sha256: bc4a75a4028ede5b81193aace9aae987d8d42654af3f56ca808c72858dd02087
  search_scope: Searched 4,966 archived files including ignored paths and 1,486 additional
    library objects including 22 spreadsheets. Checked catalog metadata, one large
    PDF and raw files for 68 failed PDF extractions. Uncached objects, two binary
    images, unsupported formats and incomplete text layers limit coverage. No OCR
    or external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Is type I still a candidate name?
  outcome: supported
  summary: The first version of the type II discussion described an earlier stage
    of curation. The later reference to traitmech:000575 records acceptance. The revised
    discussion now agrees with the family and type I records.
  target_ids:
  - traitmech:000574
  evidence_ids:
  - second
  - first
  - initial
  - accepted
  - crosslink
  - later
- assessment_id: parents
  area: graph
  topic: How are the two types related?
  outcome: supported
  summary: Both have Hachiman as their direct parent. The third link places Hachiman
    in its broader category. The order in which the names appeared does not establish
    an evolutionary sequence.
  target_ids:
  - traitmech:000574
  evidence_ids:
  - first
  - second
  - family
  - parent
  - origin
- assessment_id: unit
  area: graph
  topic: Can the two classes be treated as mutually exclusive groups of organisms?
  outcome: supported
  summary: Each definition concerns a locus. The classification alone cannot exclude
    an organism with different loci that satisfy the two definitions.
  target_ids:
  - traitmech:000574
  evidence_ids:
  - first
  - second
- assessment_id: sources
  area: evidence
  topic: What does the later citation add?
  outcome: supported
  summary: The recorded sentence from Payne and colleagues names both groups. Cui
    and colleagues credit the original classification. The four excerpts support the
    names and hierarchy. The later use of those names supplies no independent experiment
    on type II. Direct comparison with the papers remains unavailable.
  target_ids:
  - traitmech:000574
  evidence_ids:
  - first
  - second
  - family
  - accepted
  - initial
  - availability
- assessment_id: activity
  area: scope
  topic: Can the family account establish type II function?
  outcome: unknown
  summary: The earlier scope correction confines the functional observations to particular
    type I systems. The classification leaves the type II mechanism open.
  target_ids:
  - traitmech:000574
  evidence_ids:
  - family
  - correction
  - second
- assessment_id: example
  area: scope
  topic: Does the example establish activity in the source organism?
  outcome: unknown
  summary: The record distinguishes the source organism from the assay host. Activity
    in the former remains unresolved. The example is unchanged.
  target_ids:
  - traitmech:000574
  evidence_ids:
  - second
  - initial
findings: []
actions: []
links:
- research/hachiman_type_ii_system-classification-sources-2026-12-26.json
- research/hachiman_type_ii_system-classification-research-2026-12-26.md
- history/records/hachiman_type_ii_system/2026-12-26T173624Z-codex-613d64.yaml
- history/records/hachiman_system/2026-09-15T145054Z-codex-da4285.yaml
- history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml
- history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml
- history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml
- history/records/hachiman_type_ii_system/2026-10-03T181202Z-codex-c9268f.yaml
- history/records/hachiman_type_ii_system/2026-10-03T184113Z-codex-60049e.yaml
limitations:
- The four excerpts match the earlier committed records. Neither publication was available
  locally for fresh comparison.
- Cui and colleagues attribute the names to Payne and colleagues. Their terminology
  adds no independent experiment on type II.
- The example identifies the organism of origin. Activity in that organism and the
  role of the additional component remain open. No new taxonomic or protein verification
  was performed.
tags:
- microbiology
- classification
- genomics
```
