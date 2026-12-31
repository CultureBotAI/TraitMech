# Which yeast spores contributed to the restored diploid?

- Review: 20261227T211533Z-automixis-sibling-fusion
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T21:04:40Z
- Finished UTC: 2026-12-27T21:15:33Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

One spore budded and later mated with a sibling in its own tetrad. Its identity supports automixis. The yeast life cycle explains cell and nuclear fusion. A separate comparison shows why finding a diploid alone cannot establish sibling origin.

## Scope And Provenance

Review the entire budding yeast graph, its examples, cited passages, discussion, history and rendered products for automixis.

Selection: The earlier graph described the union of cells and nuclei in one mating node. The revision separates these processes and checks the evidence for the identity of both partners.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8db22b29473ad6d1d0e98ff3e8dd7980c5e9a06d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000625 | data/traits/physiology/automixis.yaml | maintained | automixis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000625 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000625 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000625 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000625 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000625 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000625 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000625 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000625 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000625 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000625 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000625 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000625 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000625 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000625 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000625 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000625 | The discussion now distinguishes evidence about partner identity from evidence of diploidy. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000625 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000625 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000625 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000625 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000625 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000625 | All 406 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000625 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000625 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000625 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000625 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000625 | The validator accepted the proposed edit and rejected a missing reference, invalid discussion support, an out-of-scope physical driver and an invalid node type. |
| source check | passed | True | traitmech:000625 | The 11 existing passages and eight additions match their source representations. This includes a saved publisher abstract extract for the definition. The protein accession, gene, taxon and versions match the saved UniProt record. |
| rendered | passed | True | traitmech:000625 | All eight nodes, eight edges, edge citations and three new discussion passages are accounted for. Only the automixis entry changed in the full export. |
| taxonomy | passed | True | traitmech:000625 | The local database has the recorded file identity and ontology version. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000625 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000625 | All 151 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000625 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000625 | Only the automixis row changed. With eight edges its action moved from deepening the graph to reviewing the root. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### What makes this example automictic?

identity: supported. Targets: traitmech:000625.

The same meiosis supplies both nuclear contributions to a restored diploid. The broader record also covers routes that compensate for reduction without cell fusion.

### What can the plaque evidence explain?

graph: supported. Targets: traitmech:000625.

A continuous membrane partitions meiotic products into spores. The protein reference identifies a plaque component. Its role in making spores leaves the identity of the eventual partners open.

### Does a first bud rule out sibling mating?

evidence: supported. Targets: traitmech:000625.

No. The fourth frame of panel E identifies the early spore mating within its own tetrad in its next cycle. The first action in panel D and the time measured in panel F cannot substitute for a later partner observation.

### How do the two fusion events contribute?

graph: supported. Targets: traitmech:000625.

Cell fusion gives the nuclei a common cytoplasm. Their union restores diploidy. The enabling relationship follows from the life cycle and the process definitions. The time series cannot measure an interval between the two events.

### Does the final ploidy identify a sibling pair?

evidence: supported. Targets: traitmech:000625.

The two hybrid pools both yielded diploids. Heterozygosity helps distinguish their origins. In the separate population assay the fraction retaining the markers cannot supply individual pair identities.

### Does cytogamy have the same meaning in both records?

grounding: supported. Targets: traitmech:000625.

GO:0000755 describes cytoplasmic union. In the ciliate trait the partners keep their gametic nuclei. The yeast node refers to the GO process.

### Can the observation supply a diatom mechanism?

graph: supported. Targets: traitmech:000625.

The tracked partners are germinated products of a yeast tetrad. Their lineage leaves the formation and union of two gametes in a single diatom gametangium unexplained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/automixis.yaml; Definition, examples, graph and discussion | supports | The budding yeast graph follows two compatible products of one meiosis. It preserves the broader definition of automixis. |
| definition | source:web:mogie-1986-automixis-abstract-json; Mogie (1986), archived extract of the publisher abstract | supports | The abstract groups several reproductive processes by descent from one or more products of a single meiotically dividing cell. |
| ascus | doi:10.1186/s13059-021-02521-w; Saccharomycodes ludwigii study, Introduction | supports | This example illustrates the narrower case of mating between products of the same meiosis. |
| plaque | doi:10.1093/emboj/19.14.3657; Knop and Strasser (2000), abstract | supports | The meiotic plaque contributes to assembly of a continuous membrane. This evidence concerns spore formation. |
| protein | source:uniprot:Q08550-json; Reviewed UniProt entry Q08550, version 157 | supports | The MPC54 protein example describes the S288c reference strain. The mating observations concern other strains. |
| frames | doi:10.1091/mbc.E18-08-0528; McClure et al. (2018), p. 3122, Figure 2B–F | supports | The tetrads illustrate immediate mating, budding and a spore that mated later. The isolated spore endpoint in F is the first visible bud. |
| partners | doi:10.1091/mbc.E18-08-0528; Figure 2E caption | supports | The authors identify the early spore itself as the partner in its second cycle. Its daughter is a different cell. |
| union | doi:10.1091/mbc.E18-08-0528; Introduction, account of mating and the paragraph on germinating spores | supports | The account connects successful mating to fusion of the cells and nuclei. It explicitly includes an available sibling among potential partners. |
| populations | doi:10.1083/jcb.200507168; Taxis et al. (2005), page 634, Figure 7B–C | supports | Panel B is a calculation. The assay in C measures marker combinations in a population of diploids. |
| pools | doi:10.1083/jcb.200507168; Results, Figure 7 and the subsequent comparison of hybrid pools | supports | The marker result applies to 75–80% of the scored cells while all were diploid. In a separate comparison, single spores and dyads both gave rise to diploids with different degrees of heterozygosity. |
| process | https://purl.obolibrary.org/obo/go.obo; Release 2026-07-26, GO:0000747, GO:0000755 and GO:0000742 | supports | Both kinds of fusion are parts of conjugation with cellular fusion. The nuclear fusion term describes the union of nuclei after cytoplasmic union. |
| ciliate | data/traits/physiology/cytogamy.yaml; Definition of the ciliate phenotype | context_only | Paired cells undergo internal selfing without exchanging gametic nuclei. The shared label has another meaning here. |
| diatom | data/traits/physiology/paedogamy.yaml; Definition and discussion of paedogamy | context_only | The gametes come from within a single gametangium. Mating between sibling yeast spores cannot establish this route. |

## Limits And Additional Notes

- This review concerns the budding yeast graph. The time series, separate population endpoints and life cycle have different evidentiary roles. The studies do not resolve the cause of partner choice or other mechanisms of automixis.
- The review reused local source files. The definition rests on a saved abstract extract. The earlier work documents how the stock example was identified. The reference strain differs from the strains in the mating series.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T211533Z-automixis-sibling-fusion
kind: record
repository: CultureBotAI/TraitMech
title: Which yeast spores contributed to the restored diploid?
started_at: '2026-12-27T21:04:40Z'
finished_at: '2026-12-27T21:15:33Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the printed panels with the native text,
    rechecked each passage and verified the rendered graph against the saved record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: One spore budded and later mated with a sibling in its own tetrad. Its identity
  supports automixis. The yeast life cycle explains cell and nuclear fusion. A separate
  comparison shows why finding a diploid alone cannot establish sibling origin.
scope:
  description: Review the entire budding yeast graph, its examples, cited passages,
    discussion, history and rendered products for automixis.
  selection: The earlier graph described the union of cells and nuclei in one mating
    node. The revision separates these processes and checks the evidence for the identity
    of both partners.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000625
  exclusions:
  - target: Other routes to automixis
    reason: Evidence about the yeast partners cannot resolve other reproductive routes.
source:
  git_revision: 8db22b29473ad6d1d0e98ff3e8dd7980c5e9a06d
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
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
    sha256: 4e6bd652192e9723b228d78dfddc5b47a1d5b6d6f2db56e06fdd1e7c51268083
    role: context
  - path: app/dashboard/priority.json
    sha256: 3f632e77c702fa713e5ff7ae7c30f7aeb42d0cd3f1c79d75411b7a3cb3ad02e7
    role: context
  - path: app/discussions/data.js
    sha256: bcdd21bea1fbe7e1f7ace9bc05ab9029be5d1e9fb1fe7bbe64dca2167a48af8a
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 5a22f024116a72432ee9a9f77f87c18cbdf56b6858275013e02290b1ccac55fe
    role: context
  - path: data/traits/physiology/anisogamy.yaml
    sha256: 87500455584bd16e93c9e654d676e76277868c6bbebcce5785c883d8691a99a0
    role: context
  - path: data/traits/physiology/autogamy.yaml
    sha256: df86937dc8bf18f8f107ff1faaac17e227ce672583c72773baedf61fd41a1208
    role: context
  - path: data/traits/physiology/automixis.yaml
    sha256: ecbd603b74b75dade0986acb47623b04e81a196e7c02152dc3a3f74fedc7cdd3
    role: target
  - path: data/traits/physiology/cytogamy.yaml
    sha256: 60da5b5e1c4541ec0ffb3c79bc3cbe5e27edd2f30e4101232f8c60e21cb32f2b
    role: context
  - path: data/traits/physiology/heterothallism.yaml
    sha256: b9037b8fdbb778659e1a7cdaf333cfd6de6043149ad13f46ec4644f06df7dc8e
    role: context
  - path: data/traits/physiology/isogamy.yaml
    sha256: b3ceea7ae0ca74edb7155f3f85a475f04f22fe2093e49ee914dc998951c6ee0e
    role: context
  - path: data/traits/physiology/oogamy.yaml
    sha256: 631cad57e6980c9a414aa69ab0aca3008d55615433710e7ec8fcf639138194e5
    role: context
  - path: data/traits/physiology/paedogamy.yaml
    sha256: ad75580729ba4ae0f8bb094c5b867f8ca72fa6876338fc21a140f3e4c55497a7
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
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
  - path: history/records/anisogamy/2026-10-05T125635Z-codex-9fccb1.yaml
    sha256: c7fd4d340749176bcffa5cf4015a1db2789fe4d48e6bcd770fc75bf2bd2730bd
    role: context
  - path: history/records/anisogamy/2026-10-05T132012Z-codex-a6b92e.yaml
    sha256: b7a8f6d4f3aff03d5ada82404e36ee69535b820e3e1dee8f86a714807e2b0930
    role: context
  - path: history/records/anisogamy/2026-10-05T141605Z-codex-9dccf9.yaml
    sha256: 63d1841d3870e9fc93b6d09ef5adc3ccc3306a7e56a6f6711477ea65f8e14742
    role: context
  - path: history/records/autogamy/2026-10-05T151935Z-codex-0c4e3d.yaml
    sha256: 5d3f1b66b7af7a0042147a2be97f048802c66e2bbc1956326d3619b71b499d6a
    role: context
  - path: history/records/autogamy/2026-10-05T161647Z-codex-0a479d.yaml
    sha256: 6327c30a35d373142622b37d9a2147f4e16c62241696497bf387515292e874ea
    role: context
  - path: history/records/autogamy/2026-10-05T171617Z-codex-f0e552.yaml
    sha256: ab31d05ab58c2f565962142f2fad21df4fd29431a3c3f170f25ee53d2a5de382
    role: context
  - path: history/records/autogamy/2026-10-05T171931Z-codex-6fd05f.yaml
    sha256: fc7b37d3997745de9393bb80e358262dc9abde0e3460632453bf99c6d765021a
    role: context
  - path: history/records/autogamy/2026-10-05T182229Z-codex-828a43.yaml
    sha256: 95747ef26eff98045d3b9353e3d9441d95d2198a8d6145507a380d86f54d20d8
    role: context
  - path: history/records/automixis/2026-10-05T182225Z-codex-0c73f0.yaml
    sha256: 0d40a5436abc81b799ee199de2637f91b7c446dffb19b125b747045de9a8c02b
    role: context
  - path: history/records/automixis/2026-12-16T145444Z-codex-2dae85.yaml
    sha256: 8a323896ba9f3f06caa2839bf1f8dd2f90b47f3bef466e5334b594cffad1d24c
    role: context
  - path: history/records/automixis/2026-12-27T210928Z-codex-259816.yaml
    sha256: 076a4421a4934a96dfc27a8845ae9c817f1ffe324809379465cc13fc57298904
    role: context
  - path: history/records/cytogamy/2026-10-05T161646Z-codex-52aa0c.yaml
    sha256: f5f3be19a933f6bcd6c0699a22854636cd33fdead2a832a5509a1de7bac4e8dd
    role: context
  - path: history/records/cytogamy/2026-10-05T162100Z-codex-ce8b1e.yaml
    sha256: 99a4c86c6ccab0b4f35e72a4dda854ab82a7edd27a348354ea0d67b35d950b02
    role: context
  - path: history/records/cytogamy/2026-10-05T182232Z-codex-44352d.yaml
    sha256: b215dd0e051c7342ba32da1f3eeb5b3d09123922765f9f1ad557cf46f4a982de
    role: context
  - path: history/records/heterothallism/2026-10-05T021135Z-codex-15cdd6.yaml
    sha256: b9128591c540e12a09a31a01830d56896d9aa53782cf3a1d770b29fd44744961
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 56f394c74e10b9455aa06e027b90f9394fd12c81ee5068c28c2b7fda33630136
    role: context
  - path: pages/category/ecology.html
    sha256: 0f4830c01a10d624b7d98408feec1a65ce60a3579a196eab83a9946efcf26d53
    role: context
  - path: pages/category/environment.html
    sha256: 29cefae064589fea76b943f34dd6d7ee39462ea0f9aa608610e87d94e392140b
    role: context
  - path: pages/category/genomics.html
    sha256: 30905c20b95492f6e64862a7f6907799fbcba04267aa7ff64398da26bb42fe2e
    role: context
  - path: pages/category/metabolism.html
    sha256: e2c980454ea8789c47cc099a39d3b0e2cff14e771ba8915cac5f7fa6335f5458
    role: context
  - path: pages/category/morphology.html
    sha256: de78ffc7048a765bf4753f829ebb76f1decda583efb027e0ab3f3be47f2a66ed
    role: context
  - path: pages/category/observation.html
    sha256: 799469f79430cec2c7d03e8c5beccc897ce90677671b0089572a979ae6d34a1f
    role: context
  - path: pages/category/other.html
    sha256: 1418a59f505ab10b5e16c6f88ef85f2b20c83a4c2aab2142065ac4c6dc588191
    role: context
  - path: pages/category/physiology.html
    sha256: 7314760f66d29730535fc9c969a480924b67b3b15a0f58a2db5cb1e94e3057c6
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2b9de64ceb6a80f007165971b2e717ce8c32eed51405de0465e731aa2a95fced
    role: context
  - path: pages/category/upper.html
    sha256: 9126026c5705b11eb3035343398baf6a124a4d733bb2ae87b2d81677ecc0c5f9
    role: context
  - path: pages/data/traits.json
    sha256: f62f41e70a75dd936b0a58284c233ab7efb9464bb8ee981126cfb82b5b88d098
    role: context
  - path: pages/graph.html
    sha256: e710c4872a2d141df5705b662fe8dda3d04d7fc7d270f90053dad018632cc170
    role: context
  - path: pages/index.html
    sha256: ee1c54d1d77707cf927879efe5eb8854eeb39af57df83dbc301d7516da062681
    role: context
  - path: pages/map.html
    sha256: 9135692a15abbe447adf93ca6ddc79b625c8d943ea684f2076db5911bb6df1a3
    role: context
  - path: pages/sequence-map.html
    sha256: ddb93e1ca167927e94215d728c62aa4b6e41fb50360a1c3703976c54fc102a4e
    role: context
  - path: pages/traits/physiology/automixis.html
    sha256: aa4c9ac1566238cb1542d60c21a2f390e38a155d7530eb451f367e58380a592a
    role: context
  - path: pages/umap.html
    sha256: 30fbf03c84647138aa324a20056eb44d19f51d6d4d2ea813b4d123574fc6978f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ff6830849e93fccd213907a8f1cfa9e6b52d7ff05aba99514d8cfcb621458b7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 79eff9b23f1602853bcf3fb7b340143075f8093b4dda360d8a391fd34c345fc5
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1046b30fb137de954acaf898f58eb3e0042c15cbdbeeaaa0aad08ae42b73749c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/automixis-causal-research-2026-12-16.md
    sha256: 9cf8262d4c7e283ce6683f7fe9c1c099cbeac34ebcdb08c8ed8a5cd5b1649e83
    role: context
  - path: research/automixis-causal-sources-2026-12-16.json
    sha256: 6a21ad81181e0ac3c2b8e673701954323ea10abb9625dfc53161e427727443a1
    role: context
  - path: research/automixis-fusion-research-2026-12-27.md
    sha256: addc0d4e248cedf9ef77162500b4a8e7d5911c163d8c197931df87a6c682126a
    role: context
  - path: research/automixis-fusion-sources-2026-12-27.json
    sha256: 54ffb638435806eb0a1adcd334c010005733f7d1c03295dc2b93cc99f0ad058f
    role: context
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/paedogamy-parentage-sources-2026-12-27.json
    sha256: 06c8c1f2bdc531e613a07b8c8398f7e0bb8bb2e23e305cfd03463d035664f300
    role: context
  - path: research/pseudobipolar_mating_system-causal-sources-2026-12-15.json
    sha256: af752b3a8352ac4ae8a4a7c54105a05e42a6a1d4088865afc5c2f34a24029f95
    role: context
  - path: research/thigmotropism-causal-sources-2026-12-15.json
    sha256: 7c57dbfde3a9a8d8736c2c066e3a9fe84c5169cf01d72edfd80bb6fced6105bc
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261216T154942Z-automixis-sibling-mating/review.md
    sha256: 1125ff70e8e1b0382444a517e7d57aa50bd5ba00d374be181e7b9e758794e740
    role: context
  - path: reviews/structured/20261216T154942Z-automixis-sibling-mating/review.yaml
    sha256: 1e696a25770f7333827cef5ca7466c4535ea6a760384097b44baa3af2f6affc2
    role: context
  - path: reviews/structured/20261227T074126Z-paedogamy-parentage/review.md
    sha256: 0cafb06d67a38ac54b2497811198aab124a8c937407ed821ae33e1e98e163230
    role: context
  - path: reviews/structured/20261227T074126Z-paedogamy-parentage/review.yaml
    sha256: 6545fe8a7aa1bc28dde2dcc2d1bbd47003f865c8cdfd60f0500209da638cd063
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_anisogamy_trait.py
    sha256: 32a5b060d78847f2121b68dd07bc075b0543f39e721688593fc629afb309d192
    role: context
  - path: scripts/add_autogamy_trait.py
    sha256: 60f47b470ebf81e7974a383741565254bb6dbbec80dc08f5042d1008eb9604a5
    role: context
  - path: scripts/add_automixis_trait.py
    sha256: 72cc2408bcf655a5bef12f0e2cdec7392a2d9b92e2ed1db1ac8615707eea8b41
    role: context
  - path: scripts/add_cytogamy_trait.py
    sha256: 11f7be9bcdef251a549db16b237420b26502e48b9fab22c73a745b5b9ca18fe4
    role: context
  - path: scripts/add_heterothallism_trait.py
    sha256: 38f78895989e5fba9af23499b0ea406c2ef20ba29030c60d3d95a3aec22dcfbe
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/qualify_anisogamy_scope.py
    sha256: d893409e18f6ef98b9ea6c73216f1e5fc073653415a3ff0105e34b8af3208f7e
    role: context
  - path: scripts/qualify_autogamy_nuclear_origin.py
    sha256: 2c5608e2e7eb2a986e260aca07e4821eaf58f1d501947b4737371a9ccf93ae05
    role: context
  - path: scripts/qualify_cytogamy_scope.py
    sha256: 037d10d187fdc398408e62b4a14e16ca0b8d616f3742750169f62fd888db9151
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_automixis_trait.py
    sha256: 0eb4790bba7b7554b201ce21f88aaa78e5ffe600c839d3048235e1b6bb623a9a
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
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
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
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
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
  target_id: traitmech:000625
  path: data/traits/physiology/automixis.yaml
  label: automixis
  ownership_note: Distinguish a sibling pair observed within a yeast tetrad from a
    pair of gametes formed inside one diatom gametangium. Check what supports cell
    fusion and nuclear fusion during automixis.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000625
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion now distinguishes evidence about partner identity from evidence
    of diploidy. All 1,075 other discussions are unchanged.
  target_ids:
  - traitmech:000625
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000625
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000625
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000625
  command: just validate data/traits/physiology/automixis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000625
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 406 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000625
  command: uv run --offline pytest -q --tb=short tests/test_add_automixis_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000625
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000625
  command: just validate-strict data/traits/physiology/automixis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000625
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000625
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator accepted the proposed edit and rejected a missing reference,
    invalid discussion support, an out-of-scope physical driver and an invalid node
    type.
  target_ids:
  - traitmech:000625
  command: Validate the proposed graph and discussion and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The 11 existing passages and eight additions match their source representations.
    This includes a saved publisher abstract extract for the definition. The protein
    accession, gene, taxon and versions match the saved UniProt record.
  target_ids:
  - traitmech:000625
  command: Compare all 19 evidence passages with archived text and check the protein
    entry
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All eight nodes, eight edges, edge citations and three new discussion passages
    are accounted for. Only the automixis entry changed in the full export.
  target_ids:
  - traitmech:000625
  command: Compare the graph, discussion and full export against the current record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 979 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000625
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000625
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 151 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000625
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000625
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the automixis row changed. With eight edges its action moved from
    deepening the graph to reviewing the root. The same two assertions failed on the
    preceding revision, which also recommended combining 20 pH and salinity records.
  target_ids:
  - traitmech:000625
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/automixis.yaml
  locator: Definition, examples, graph and discussion
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The budding yeast graph follows two compatible products of one meiosis.
    It preserves the broader definition of automixis.
  snapshot_sha256: ecbd603b74b75dade0986acb47623b04e81a196e7c02152dc3a3f74fedc7cdd3
- evidence_id: definition
  kind: authority
  reference: source:web:mogie-1986-automixis-abstract-json
  locator: Mogie (1986), archived extract of the publisher abstract
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The abstract groups several reproductive processes by descent from one
    or more products of a single meiotically dividing cell.
  snapshot_sha256: 1a792f641c29847c4275497a82aca618a89d563cb794e0d3d70ea730352d358f
- evidence_id: ascus
  kind: primary_source
  reference: doi:10.1186/s13059-021-02521-w
  locator: Saccharomycodes ludwigii study, Introduction
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: This example illustrates the narrower case of mating between products of
    the same meiosis.
  snapshot_sha256: 577dc82d95f0a92a7089835112234aa39d47af71f2e96ad2ced26250b7ba05d8
- evidence_id: plaque
  kind: primary_source
  reference: doi:10.1093/emboj/19.14.3657
  locator: Knop and Strasser (2000), abstract
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The meiotic plaque contributes to assembly of a continuous membrane. This
    evidence concerns spore formation.
  snapshot_sha256: b294116839cdf43cc2377d81a2f0715908345a3d75dbe9541742c7e2e005b73c
- evidence_id: protein
  kind: database
  reference: source:uniprot:Q08550-json
  locator: Reviewed UniProt entry Q08550, version 157
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The MPC54 protein example describes the S288c reference strain. The mating
    observations concern other strains.
  snapshot_sha256: aaa4539891f6b3004f95bf18b2c86a4485e15175faa807245fc80ba7d8e4696c
- evidence_id: frames
  kind: primary_source
  reference: doi:10.1091/mbc.E18-08-0528
  locator: McClure et al. (2018), p. 3122, Figure 2B–F
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The tetrads illustrate immediate mating, budding and a spore that mated
    later. The isolated spore endpoint in F is the first visible bud.
  snapshot_sha256: 443d3da05a72e5bbee75b22c32a2c618f89e1bd351a79265975781319855195b
- evidence_id: partners
  kind: primary_source
  reference: doi:10.1091/mbc.E18-08-0528
  locator: Figure 2E caption
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The authors identify the early spore itself as the partner in its second
    cycle. Its daughter is a different cell.
  snapshot_sha256: 6745dfcd5d6baaf19abf63517941d6c37e021479a991de5c89f5156e39fec745
- evidence_id: union
  kind: primary_source
  reference: doi:10.1091/mbc.E18-08-0528
  locator: Introduction, account of mating and the paragraph on germinating spores
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The account connects successful mating to fusion of the cells and nuclei.
    It explicitly includes an available sibling among potential partners.
  snapshot_sha256: 6745dfcd5d6baaf19abf63517941d6c37e021479a991de5c89f5156e39fec745
- evidence_id: populations
  kind: primary_source
  reference: doi:10.1083/jcb.200507168
  locator: Taxis et al. (2005), page 634, Figure 7B–C
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: Panel B is a calculation. The assay in C measures marker combinations in
    a population of diploids.
  snapshot_sha256: 83210aa88f9d70c2df93dc631a62eb26bdf1cd204544ca9541bb5f53e6d488b7
- evidence_id: pools
  kind: primary_source
  reference: doi:10.1083/jcb.200507168
  locator: Results, Figure 7 and the subsequent comparison of hybrid pools
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: The marker result applies to 75–80% of the scored cells while all were
    diploid. In a separate comparison, single spores and dyads both gave rise to diploids
    with different degrees of heterozygosity.
  snapshot_sha256: ff8a63f911932c25ecf76fab6f7880c8440ce5a437e16ab6ca747d4f3fba9834
- evidence_id: process
  kind: database
  reference: https://purl.obolibrary.org/obo/go.obo
  locator: Release 2026-07-26, GO:0000747, GO:0000755 and GO:0000742
  accessed_at: '2026-12-27T21:15:33Z'
  support: supports
  summary: Both kinds of fusion are parts of conjugation with cellular fusion. The
    nuclear fusion term describes the union of nuclei after cytoplasmic union.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: ciliate
  kind: record_content
  reference: data/traits/physiology/cytogamy.yaml
  locator: Definition of the ciliate phenotype
  accessed_at: '2026-12-27T21:15:33Z'
  support: context_only
  summary: Paired cells undergo internal selfing without exchanging gametic nuclei.
    The shared label has another meaning here.
  snapshot_sha256: 60da5b5e1c4541ec0ffb3c79bc3cbe5e27edd2f30e4101232f8c60e21cb32f2b
- evidence_id: diatom
  kind: record_content
  reference: data/traits/physiology/paedogamy.yaml
  locator: Definition and discussion of paedogamy
  accessed_at: '2026-12-27T21:15:33Z'
  support: context_only
  summary: The gametes come from within a single gametangium. Mating between sibling
    yeast spores cannot establish this route.
  snapshot_sha256: ad75580729ba4ae0f8bb094c5b867f8ca72fa6876338fc21a140f3e4c55497a7
assessments:
- assessment_id: lineage
  area: identity
  topic: What makes this example automictic?
  outcome: supported
  summary: The same meiosis supplies both nuclear contributions to a restored diploid.
    The broader record also covers routes that compensate for reduction without cell
    fusion.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - definition
  - record
  - ascus
  - union
- assessment_id: supply
  area: graph
  topic: What can the plaque evidence explain?
  outcome: supported
  summary: A continuous membrane partitions meiotic products into spores. The protein
    reference identifies a plaque component. Its role in making spores leaves the
    identity of the eventual partners open.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - plaque
  - protein
  - record
- assessment_id: bud
  area: evidence
  topic: Does a first bud rule out sibling mating?
  outcome: supported
  summary: No. The fourth frame of panel E identifies the early spore mating within
    its own tetrad in its next cycle. The first action in panel D and the time measured
    in panel F cannot substitute for a later partner observation.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - frames
  - partners
- assessment_id: parts
  area: graph
  topic: How do the two fusion events contribute?
  outcome: supported
  summary: Cell fusion gives the nuclei a common cytoplasm. Their union restores diploidy.
    The enabling relationship follows from the life cycle and the process definitions.
    The time series cannot measure an interval between the two events.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - process
  - union
  - frames
- assessment_id: ploidy
  area: evidence
  topic: Does the final ploidy identify a sibling pair?
  outcome: supported
  summary: The two hybrid pools both yielded diploids. Heterozygosity helps distinguish
    their origins. In the separate population assay the fraction retaining the markers
    cannot supply individual pair identities.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - populations
  - pools
  - partners
- assessment_id: homonym
  area: grounding
  topic: Does cytogamy have the same meaning in both records?
  outcome: supported
  summary: GO:0000755 describes cytoplasmic union. In the ciliate trait the partners
    keep their gametic nuclei. The yeast node refers to the GO process.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - ciliate
  - process
  - record
- assessment_id: transfer
  area: graph
  topic: Can the observation supply a diatom mechanism?
  outcome: supported
  summary: The tracked partners are germinated products of a yeast tetrad. Their lineage
    leaves the formation and union of two gametes in a single diatom gametangium unexplained.
  target_ids:
  - traitmech:000625
  evidence_ids:
  - diatom
  - partners
findings: []
actions: []
links:
- research/automixis-fusion-sources-2026-12-27.json
- research/automixis-fusion-research-2026-12-27.md
- history/records/automixis/2026-12-27T210928Z-codex-259816.yaml
- research/automixis-causal-sources-2026-12-16.json
- research/paedogamy-parentage-sources-2026-12-27.json
- data/traits/physiology/paedogamy.yaml
- data/traits/physiology/cytogamy.yaml
- data/traits/physiology/autogamy.yaml
- reviews/structured/20261216T154942Z-automixis-sibling-mating/review.yaml
limitations:
- This review concerns the budding yeast graph. The time series, separate population
  endpoints and life cycle have different evidentiary roles. The studies do not resolve
  the cause of partner choice or other mechanisms of automixis.
- The review reused local source files. The definition rests on a saved abstract extract.
  The earlier work documents how the stock example was identified. The reference strain
  differs from the strains in the mating series.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- automixis
```
