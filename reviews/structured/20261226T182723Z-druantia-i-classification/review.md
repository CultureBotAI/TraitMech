# What variation does the name Druantia type I allow?

- Review: 20261226T182723Z-druantia-i-classification
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T18:20:02Z
- Finished UTC: 2026-12-26T18:27:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The first table entry illustrates one form of Druantia type I. The original prose allows variation. The later study supplies the name for the feature in question. The example stays limited to possession in the named source strain.

## Scope And Provenance

Check the record for agreement between the original table entry, the accompanying qualification, later terminology and the hierarchy.

Selection: The type I record lacked a graph and its evidence notes omitted the figure locator retained in the proposal.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f3aa8e0b6e389a308fb7a85b3ed62daf392de6be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000578 | data/traits/genomics/druantia_type_i_system.yaml | maintained | Druantia type I system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000578 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000578 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000578 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000578 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000578 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000578 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000578 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000578 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000578 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000578 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000578 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000578 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000578 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000578 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000578 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000578 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000578 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000578 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000578 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000578 | The dashboard reflects the new curation timestamp and 961 records with graphs. |
| focused tests | passed | True | traitmech:000578 | All 386 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes proposal citations and the three Druantia subtype writers. |
| history recheck | passed | True | traitmech:000578 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000578 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000578 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000578 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000578 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Four distinct excerpts support the two parent links. |
| source check | passed | True | traitmech:000578 | Matched four excerpts against the original record revisions. Checked the figure locator against the original proposal and the terminology against the family review. The local search returned a bibliographic reference only. |
| product comparison | passed | True | traitmech:000578 | The rendered page preserves both parent links, their evidence and all three grounded classes. The open discussion links to type I. |
| qc | passed | True | traitmech:000578 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000578 | The 117 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does the first entry in Table 1 define a fixed composition?

identity: supported. Targets: traitmech:000578.

The prose qualifies the table entry. It allows variation within one type. The earlier review places the named feature inside the form shown in the figure. The current definition already captures this distinction.

### Which parent links apply to the type I class?

graph: supported. Targets: traitmech:000578.

Type I belongs directly to Druantia. The family belongs to the phage defense system category. Both links follow the recorded hierarchy. No additional sibling class is needed to express the qualification.

### What was checked about the original figure?

evidence: supported. Targets: traitmech:000578.

The earlier proposal supplies the figure number and page numbers. The table and narrative are separate passages from that same publication. The text was compared with retained record excerpts. The figure itself was unavailable for a fresh check.

### Does the article list count as independent confirmation?

evidence: supported. Targets: traitmech:000578.

The registry identifies the family publication by title and DOI. Its entry provides bibliographic support only.

### Which role does the source organism play?

scope: unknown. Targets: traitmech:000578.

The two records cite the same study and name the same strains. A shared species identifier cannot distinguish those roles. The example establishes possession in the source strain. Its activity there remains unresolved.

### Do the links explain the activity of every type I system?

scope: unknown. Targets: traitmech:000578.

The links classify possession. Earlier reviews also leave the molecular mechanism and generality of the functional evidence open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| first | data/traits/genomics/druantia_type_i_system.yaml; Definition, first two excerpts and discussion | supports | The original wording qualifies the table entry. The second study supplies the feature name. The definition permits the reported variation. |
| family | data/traits/genomics/druantia_system.yaml; Opening table row, first link and example | supports | The family record preserves the type I entry and its qualification. The example has the same source and species identifier as the one on the type I record. |
| parent | data/traits/genomics/phage_defense_system.yaml; Label and identifier | supports | The parent of Druantia resolves to the phage defense system class. |
| catalog | data/traits/genomics/druantia_iii_system.yaml; Fourth excerpt, family article list | supports | The article list maps the family to the Doron publication. The cited row covers the family. |
| proposal | proposals/metpo_traitmech_v455/proposal.md; Scope, paragraph on the earlier figure review | supports | The earlier curator recorded manuscript page 19 and PDF page 21 for Figure 2C. The figure shows one form. The qualification in the text concerns variation within the type. |
| original | history/records/druantia_system/2026-09-16T003600Z-codex-4f8b08.yaml; Initial family record | supports | The family record preserves the original table wording used for the first link. |
| correction | history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml; Family definition revision | supports | This prior correction withdrew a universal mechanistic claim. |
| crosslink | history/records/druantia_system/2026-10-03T202701Z-codex-27ec2e.yaml; Type I entry in the family history | supports | The parent record replaced the discovery lead with the new type I class. |
| initial | history/records/druantia_type_i_system/2026-10-03T202658Z-codex-bd566d.yaml; Creation of the type I record | supports | The original record and its history distinguish the two organisms in the study and keep the scope of the example narrow. |
| scope | history/records/druantia_system/2026-12-26T171458Z-codex-6d095f.yaml; Latest family classification review | supports | The family review also documents variation within type I and keeps broader functional claims open. |
| availability | Local search for Druantia and cited source identifiers; Retained sources and literature catalog | unknown | The one text match was a bibliographic citation of the original study. It supplied no table or figure. Each selected excerpt was checked against the earlier record. The publications and article list were not checked afresh. |

## Limits And Additional Notes

- The four excerpts match previously committed records. The original publications and registry were not reopened.
- The figure attribution comes from the earlier review in proposal v455. The figure and table describe the same study. Neither counts as independent replication.
- The example concerns the source of the locus. No fresh taxonomic lookup was performed. Activity in the source organism and a mechanism for all type I systems remain unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T182723Z-druantia-i-classification
kind: record
repository: CultureBotAI/TraitMech
title: What variation does the name Druantia type I allow?
started_at: '2026-12-26T18:20:02Z'
finished_at: '2026-12-26T18:27:23Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the table and prose with earlier Git revisions,
    traced the figure attribution to the original proposal and verified the rendered
    parent links.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The first table entry illustrates one form of Druantia type I. The original
  prose allows variation. The later study supplies the name for the feature in question.
  The example stays limited to possession in the named source strain.
scope:
  description: Check the record for agreement between the original table entry, the
    accompanying qualification, later terminology and the hierarchy.
  selection: The type I record lacked a graph and its evidence notes omitted the figure
    locator retained in the proposal.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000578
  exclusions:
  - target: Fresh figure comparison and external identifiers
    reason: The review used retained excerpts and documented figure attribution. No
      source retrieval or taxonomic lookup was performed.
  - target: Molecular interpretation and edits to related records
    reason: The related records provided context. The evidence does not explain activity
      in all type I systems.
source:
  git_revision: f3aa8e0b6e389a308fb7a85b3ed62daf392de6be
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
    sha256: c352941339d69ad8e14e6e344131131c348b93ebdb8e9b5a9e8d273c9a416c9e
    role: context
  - path: app/dashboard/priority.html
    sha256: 8fa7caa6360ff524f0dcaf4a0cfd1fedb8cd1d78bc7692a8be7e3819b3de5235
    role: context
  - path: app/dashboard/priority.json
    sha256: 9f6f9310904a497f44c75b2d8c8fe7363446852287a983bea973f3c9c2e46ed1
    role: context
  - path: app/discussions/data.js
    sha256: a5697bce8f73df60ab35c3de2c46fe2735777cf5e671651d2bc384ddb7cbeb19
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
    sha256: 2539a7983344e953bd0fbde9beb500e1ada3cc1dbb2ce2ae0bbcf92d9d853b64
    role: context
  - path: dashboard/index.html
    sha256: c2df39e918e84d7863c92e41b572d7250b3f7310092f37cc86de06376b556f9c
    role: context
  - path: data/traits/genomics/druantia_iii_system.yaml
    sha256: 298ca60ed8e3b1fc79cfcbb7a06eeb598b017e7f50703b9a5da7f560abbcf661
    role: context
  - path: data/traits/genomics/druantia_system.yaml
    sha256: d1bac0953b5e7393308f71113e753861c4d1c2aaf711d935bd1846577095d2fe
    role: context
  - path: data/traits/genomics/druantia_type_i_system.yaml
    sha256: bd1c45d1213967fd395503c5cb44534bb39923d45fe9257f0d429880aca089e0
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
  - path: history/records/druantia_iii_system/2026-10-03T012414Z-claude-code-47813a.yaml
    sha256: adf3641dbfe2083c74a50d9839b34ef16060be8d382826e54d85ccb8f50b91e2
    role: context
  - path: history/records/druantia_system/2026-09-16T003600Z-codex-4f8b08.yaml
    sha256: c275436ca6fbff41bb30ccc7ef912e8ed1d4905fdcc05f154ea609dcaa7325bd
    role: context
  - path: history/records/druantia_system/2026-10-03T012415Z-claude-code-31aa76.yaml
    sha256: 7c1c2a5d146652735ea08c55db8685bbf7c51663042d0658b7dc5ec4e6ae5ba0
    role: context
  - path: history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml
    sha256: db28657f7fba402fa40f34823cc753eb00275467cea2163d451815698bda103f
    role: context
  - path: history/records/druantia_system/2026-10-03T202701Z-codex-27ec2e.yaml
    sha256: 947081afce6553183bd1909e058b4991366d2fec4204bedec637b1dcc2d390ab
    role: context
  - path: history/records/druantia_system/2026-10-03T212555Z-codex-582105.yaml
    sha256: 90c24bc185179562e3de7ae2bc375bf15c293dda3041cc6ef952dea5c9293014
    role: context
  - path: history/records/druantia_system/2026-12-26T171458Z-codex-6d095f.yaml
    sha256: ffefe519637f33f67d13be824442ae3a8b617bdec43c9aae746d475c6da83197
    role: context
  - path: history/records/druantia_type_i_system/2026-10-03T202658Z-codex-bd566d.yaml
    sha256: 59b178e76f386dde13bf516e4adcd27b0d38c88c1ad589be6fce422e49a486d7
    role: context
  - path: history/records/druantia_type_i_system/2026-12-26T182152Z-codex-13a6be.yaml
    sha256: c7702a85b3413c98c54d6c88e1fede2eb686664c31c850c3b9fbfdc4435f872a
    role: context
  - path: history/records/phage_defense_system/2026-09-15T074927Z-codex-477d57.yaml
    sha256: 01f2f4f9b9c1dde2132d5688e80667a2fb0f42e17211cb93e5535a44dcde5bba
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
    sha256: 6d7c898992d91a4ec5d2f21108fd74594be77fe9405d1859dca5deb24fca5a52
    role: context
  - path: pages/category/ecology.html
    sha256: c8597b9bac9618b7c2f733f8d221869a98ff81f7dd1e9db5b695aeccb96b2b63
    role: context
  - path: pages/category/environment.html
    sha256: 9c484a3a93e598486f43ad46717e9cd1a4a0a3b9405445a056173624763d69d7
    role: context
  - path: pages/category/genomics.html
    sha256: 587bf33622719aa4e94e7517203841200fe95e5b0148a66cf52b7bc1766fa4a3
    role: context
  - path: pages/category/metabolism.html
    sha256: 7260fa7d0c780ac9b0ad4f5333be0f5c206ef26bccb349f47ca5accdf1cd2737
    role: context
  - path: pages/category/morphology.html
    sha256: 0f5f2bede65032de6008434049a956e78d597205ea787ba24000a74eecf9691d
    role: context
  - path: pages/category/observation.html
    sha256: fb6273947ab76d6f48872ca22a11b6e6f900fc0c21c7e407c2102271f55cced3
    role: context
  - path: pages/category/other.html
    sha256: a2556d354b0dad5cff6335cf2ae8fc8d53a461aa6ebabfaa7166e8326551c1a3
    role: context
  - path: pages/category/physiology.html
    sha256: e361a56159ee15f458fd97e0e0ddd3f5eebc8bb649d56392713b48fa01e2f4c5
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 922dfffeed974181b212787449a81502ababde8e4b81c4d78b0485637849a6d7
    role: context
  - path: pages/category/upper.html
    sha256: 6e57130fee5e18e7371dbe1981ec1505027d76fbff83142dd7d2be5d31ac24cb
    role: context
  - path: pages/data/traits.json
    sha256: b777f39298c193035a13f8c01b79b86ce74e244e6645be201f8e9dc6d2a650e8
    role: context
  - path: pages/graph.html
    sha256: 6863c0eee2965b92289c4c912747fdcc2103077750223152342cf7cf24460f2f
    role: context
  - path: pages/index.html
    sha256: 13b42b55df748baaf116d61b7ce3a3154ca4bb49012cc74abe49a4ac674d4b15
    role: context
  - path: pages/map.html
    sha256: f013f2d7419fa3b70b9e4515cbd9ec2c267ac949f4f38a888c9d4269ffbce26f
    role: context
  - path: pages/sequence-map.html
    sha256: 268544f6041acfff73ad5cac1723ae80dc4d61891181897c83929152947e8f5f
    role: context
  - path: pages/traits/genomics/druantia_type_i_system.html
    sha256: 2774f4ecf736b5c2d5112de0f1ec10829c81551cf5268f15dbabd1eb86414579
    role: context
  - path: pages/umap.html
    sha256: bf7b807a7f1840ea48c431edaef00e6187b7af7941ebabf287b791d409a0c965
    role: context
  - path: proposals/metpo_traitmech_v455/proposal.md
    sha256: 8480af3757d426af61bdd5b198fde12f9a660f86313ad52cfac0656f94b93d91
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f9dde1a5ae5ac9d0c2f39c468ea8c41a23daca7956714650c9480a9c256656fd
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 52d62d2d8d37e6f63a463a4c754a0e8598c2923947669c8b6a634884a2c856f9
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
  - path: research/druantia_system-classification-research-2026-12-26.md
    sha256: 8214b177b70c38f5fc037fe3eda66d7bb79fd6333500196b7e052523dde38fb4
    role: context
  - path: research/druantia_system-classification-sources-2026-12-26.json
    sha256: d54a04f3f8886bcac134a23f3e0edd77a046bc285fcc5bb4dcfad92b077d933f
    role: context
  - path: research/druantia_type_i_system-classification-research-2026-12-26.md
    sha256: b6a566960921ba9f3ad9699f0ab8b86dfc278b77eebc523ffbc93a7744f04335
    role: context
  - path: research/druantia_type_i_system-classification-sources-2026-12-26.json
    sha256: 57995727cc71cb3263ef716bfe900c19b3a300f0721d0ab71f1da72a28430f95
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_druantia_iii_system_trait.py
    sha256: ecc3e12a23f578bafb91f370966a54b22beeda6df705ec62c51b75a5d2d13660
    role: context
  - path: scripts/add_druantia_system_trait.py
    sha256: 20327b9da11fd4f53e7861dbb5f9e944f3fb0d8e2e50185cf58f3ce5391be94b
    role: context
  - path: scripts/add_druantia_type_i_system_trait.py
    sha256: 8b64b5a2fbecf037b34f59889050d4b9eb1e77fae2a92247650797dbc1dc666c
    role: context
  - path: scripts/add_druantia_type_ii_system_trait.py
    sha256: 1bafd330b49714355cf60773286ee6c6f4bcaee318dc58bab3a05e5ec91ac9dd
    role: context
  - path: scripts/add_druantia_type_iv_system_trait.py
    sha256: 9f47e53f68dfbca3f597da3e39b61e02d1777044cf961f137c8f0bffcd25a371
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
  - path: tests/test_add_druantia_type_i_system_trait.py
    sha256: 7c2743f4a94f8a6984654ecffd88fa2163122dbb0c45a786ee15f47bb4dd4679
    role: context
  - path: tests/test_add_druantia_type_ii_system_trait.py
    sha256: e272e90cd086966809c837e786d3d8f6c55bf3a1bedbf405f05655882f51eba9
    role: context
  - path: tests/test_add_druantia_type_iv_system_trait.py
    sha256: 0f7d41b6fcd89d7e6875ba354ff9ac04ea8a0a000063efc6e897fc33d6f1231c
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
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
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
  path: data/traits/genomics/druantia_type_i_system.yaml
  target_id: traitmech:000578
  label: Druantia type I system
  ownership_note: Check how the first Druantia entry in Table 1 relates to the original
    prose and figure attribution. Review the scope of the possession class and the
    source of the example.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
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
  - traitmech:000578
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000578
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
  - traitmech:000578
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
  - traitmech:000578
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 961 records with
    graphs.
  target_ids:
  - traitmech:000578
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 386 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    proposal citations and the three Druantia subtype writers.
  target_ids:
  - traitmech:000578
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_druantia_type_i_system_trait.py
    tests/test_add_druantia_type_iv_system_trait.py tests/test_audit_proposals.py
    tests/test_add_druantia_type_ii_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000578
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000578
  command: just validate-strict data/traits/genomics/druantia_type_i_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000578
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
  - traitmech:000578
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Four distinct excerpts
    support the two parent links.
  target_ids:
  - traitmech:000578
  command: .venv/bin/python .temp/causal-20261210/druantia-i-naming-m5-v1702/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched four excerpts against the original record revisions. Checked the
    figure locator against the original proposal and the terminology against the family
    review. The local search returned a bibliographic reference only.
  target_ids:
  - traitmech:000578
  command: .venv/bin/python .temp/causal-20261210/druantia-i-naming-m5-v1702/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves both parent links, their evidence and all three
    grounded classes. The open discussion links to type I.
  target_ids:
  - traitmech:000578
  command: .venv/bin/python .temp/causal-20261210/druantia-i-naming-m5-v1702/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000578
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 117 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000578
  command: .venv/bin/python .temp/causal-20261210/druantia-i-naming-m5-v1702/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: first
  kind: record_content
  reference: data/traits/genomics/druantia_type_i_system.yaml
  locator: Definition, first two excerpts and discussion
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The original wording qualifies the table entry. The second study supplies
    the feature name. The definition permits the reported variation.
  snapshot_sha256: bd1c45d1213967fd395503c5cb44534bb39923d45fe9257f0d429880aca089e0
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/druantia_system.yaml
  locator: Opening table row, first link and example
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The family record preserves the type I entry and its qualification. The
    example has the same source and species identifier as the one on the type I record.
  snapshot_sha256: d1bac0953b5e7393308f71113e753861c4d1c2aaf711d935bd1846577095d2fe
- evidence_id: parent
  kind: record_content
  reference: data/traits/genomics/phage_defense_system.yaml
  locator: Label and identifier
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The parent of Druantia resolves to the phage defense system class.
  snapshot_sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
- evidence_id: catalog
  kind: record_content
  reference: data/traits/genomics/druantia_iii_system.yaml
  locator: Fourth excerpt, family article list
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The article list maps the family to the Doron publication. The cited row
    covers the family.
  snapshot_sha256: 298ca60ed8e3b1fc79cfcbb7a06eeb598b017e7f50703b9a5da7f560abbcf661
- evidence_id: proposal
  kind: record_content
  reference: proposals/metpo_traitmech_v455/proposal.md
  locator: Scope, paragraph on the earlier figure review
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The earlier curator recorded manuscript page 19 and PDF page 21 for Figure
    2C. The figure shows one form. The qualification in the text concerns variation
    within the type.
  snapshot_sha256: 8480af3757d426af61bdd5b198fde12f9a660f86313ad52cfac0656f94b93d91
- evidence_id: original
  kind: record_content
  reference: history/records/druantia_system/2026-09-16T003600Z-codex-4f8b08.yaml
  locator: Initial family record
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The family record preserves the original table wording used for the first
    link.
  snapshot_sha256: c275436ca6fbff41bb30ccc7ef912e8ed1d4905fdcc05f154ea609dcaa7325bd
- evidence_id: correction
  kind: record_content
  reference: history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml
  locator: Family definition revision
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: This prior correction withdrew a universal mechanistic claim.
  snapshot_sha256: db28657f7fba402fa40f34823cc753eb00275467cea2163d451815698bda103f
- evidence_id: crosslink
  kind: record_content
  reference: history/records/druantia_system/2026-10-03T202701Z-codex-27ec2e.yaml
  locator: Type I entry in the family history
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The parent record replaced the discovery lead with the new type I class.
  snapshot_sha256: 947081afce6553183bd1909e058b4991366d2fec4204bedec637b1dcc2d390ab
- evidence_id: initial
  kind: record_content
  reference: history/records/druantia_type_i_system/2026-10-03T202658Z-codex-bd566d.yaml
  locator: Creation of the type I record
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The original record and its history distinguish the two organisms in the
    study and keep the scope of the example narrow.
  snapshot_sha256: 59b178e76f386dde13bf516e4adcd27b0d38c88c1ad589be6fce422e49a486d7
- evidence_id: scope
  kind: record_content
  reference: history/records/druantia_system/2026-12-26T171458Z-codex-6d095f.yaml
  locator: Latest family classification review
  accessed_at: '2026-12-26T18:27:23Z'
  support: supports
  summary: The family review also documents variation within type I and keeps broader
    functional claims open.
  snapshot_sha256: ffefe519637f33f67d13be824442ae3a8b617bdec43c9aae746d475c6da83197
- evidence_id: availability
  kind: search
  reference: Local search for Druantia and cited source identifiers
  locator: Retained sources and literature catalog
  accessed_at: '2026-12-26T18:21:05Z'
  support: unknown
  summary: The one text match was a bibliographic citation of the original study.
    It supplied no table or figure. Each selected excerpt was checked against the
    earlier record. The publications and article list were not checked afresh.
  snapshot_sha256: 41add0c3ff039709005778823188d75c4cb23553198ea202eda92b2b22c3be8b
  search_scope: Checked 4,966 archived files including ignored paths and 1,486 additional
    library objects including 22 spreadsheets. Also checked catalog metadata, one
    large PDF and raw files for 68 failed PDF extractions. Uncached objects, two binary
    files, unsupported formats and incomplete text layers limit coverage. No OCR or
    external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Does the first entry in Table 1 define a fixed composition?
  outcome: supported
  summary: The prose qualifies the table entry. It allows variation within one type.
    The earlier review places the named feature inside the form shown in the figure.
    The current definition already captures this distinction.
  target_ids:
  - traitmech:000578
  evidence_ids:
  - first
  - family
  - proposal
  - initial
- assessment_id: parents
  area: graph
  topic: Which parent links apply to the type I class?
  outcome: supported
  summary: Type I belongs directly to Druantia. The family belongs to the phage defense
    system category. Both links follow the recorded hierarchy. No additional sibling
    class is needed to express the qualification.
  target_ids:
  - traitmech:000578
  evidence_ids:
  - first
  - family
  - parent
  - crosslink
  - catalog
- assessment_id: attribution
  area: evidence
  topic: What was checked about the original figure?
  outcome: supported
  summary: The earlier proposal supplies the figure number and page numbers. The table
    and narrative are separate passages from that same publication. The text was compared
    with retained record excerpts. The figure itself was unavailable for a fresh check.
  target_ids:
  - traitmech:000578
  evidence_ids:
  - first
  - original
  - family
  - proposal
  - availability
- assessment_id: catalogue
  area: evidence
  topic: Does the article list count as independent confirmation?
  outcome: supported
  summary: The registry identifies the family publication by title and DOI. Its entry
    provides bibliographic support only.
  target_ids:
  - traitmech:000578
  evidence_ids:
  - catalog
  - family
  - parent
- assessment_id: example
  area: scope
  topic: Which role does the source organism play?
  outcome: unknown
  summary: The two records cite the same study and name the same strains. A shared
    species identifier cannot distinguish those roles. The example establishes possession
    in the source strain. Its activity there remains unresolved.
  target_ids:
  - traitmech:000578
  evidence_ids:
  - first
  - family
  - initial
  - proposal
- assessment_id: function
  area: scope
  topic: Do the links explain the activity of every type I system?
  outcome: unknown
  summary: The links classify possession. Earlier reviews also leave the molecular
    mechanism and generality of the functional evidence open.
  target_ids:
  - traitmech:000578
  evidence_ids:
  - first
  - scope
  - correction
findings: []
actions: []
links:
- research/druantia_type_i_system-classification-sources-2026-12-26.json
- research/druantia_type_i_system-classification-research-2026-12-26.md
- history/records/druantia_type_i_system/2026-12-26T182152Z-codex-13a6be.yaml
- proposals/metpo_traitmech_v455/proposal.md
- history/records/druantia_system/2026-09-16T003600Z-codex-4f8b08.yaml
- history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml
- history/records/druantia_system/2026-10-03T202701Z-codex-27ec2e.yaml
- history/records/druantia_type_i_system/2026-10-03T202658Z-codex-bd566d.yaml
- history/records/druantia_iii_system/2026-10-03T012414Z-claude-code-47813a.yaml
- history/records/druantia_system/2026-12-26T171458Z-codex-6d095f.yaml
limitations:
- The four excerpts match previously committed records. The original publications
  and registry were not reopened.
- The figure attribution comes from the earlier review in proposal v455. The figure
  and table describe the same study. Neither counts as independent replication.
- The example concerns the source of the locus. No fresh taxonomic lookup was performed.
  Activity in the source organism and a mechanism for all type I systems remain unresolved.
tags:
- microbiology
- classification
- genomics
```
