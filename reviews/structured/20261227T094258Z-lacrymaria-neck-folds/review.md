# How does Lacrymaria olor display a flask outline?

- Review: 20261227T094258Z-lacrymaria-neck-folds
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T09:31:36Z
- Finished UTC: 2026-12-27T09:42:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

As surface folds open, the slender neck of Lacrymaria olor extends from a broad body. The difference in widths gives the active cell its flask outline. What sets the width of the neck remains open.

## Scope And Provenance

Assess how an existing neck changes the outline of a single ciliate as it extends.

Selection: The prior graph combined the anatomical description and movement cycle. Evidence for reversible unfolding and direct views of the cell support a separate physical explanation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 982a04781a2c967e9fae91163b2051b9237a673b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000675 | data/traits/morphology/flask_shaped.yaml | maintained | flask shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000675 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000675 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000675 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000675 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000675 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000675 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000675 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000675 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000675 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | METPO:1000675 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000675 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000675 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000675 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000675 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000675 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000675 | The new discussion points to the neck extension graph and asks what sets the width of the neck. |
| validate history | passed | True | METPO:1000675 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000675 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000675 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000675 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000675 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000675 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000675 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000675 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000675 | All 968 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000675 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000675 | The physical audit rejected eight negative controls. Each node in each graph has a directed path to its own trait node, and all original evidence excerpts remain in the two graphs. |
| source check | passed | True | METPO:1000675 | All 11 selected passages match the source text. Figures 1A and 2A–B show cell outlines and cortical folds at different states of extension. The inventories distinguish the same paper in two formats from separate studies. |
| rendered | passed | True | METPO:1000675 | The exports match the two graphs, all 14 node occurrences and 13 edges. The new discussion links to the physical graph. Only the flask shaped record changed in the priority table. |
| taxonomy | passed | True | METPO:1000675 | All 968 examples resolve. The 91 label warnings on other records are identical to those before the change. The Lacrymaria olor example is unchanged. |
| qc | passed | True | METPO:1000675 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000675 | All 211 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000675 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000675 | Both versions give the same 20 recommendations for pH and salinity traits. The updated record retains its score. Its two graphs share the cell cortex node. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which part of the cell defines the outline?

identity: supported. Targets: METPO:1000675.

A distinct, narrow neck projects from one end of a broader cell. The species account and the image agree. The same organism can have a compact outline when resting.

### How does the outline appear?

graph: supported. Targets: METPO:1000675.

Opening the folds of an existing neck lets it project far beyond the body. Its small width next to the wider body makes the two regions distinct. The physical explanation presupposes the difference in width.

### What can be read from the panels?

evidence: supported. Targets: METPO:1000675.

Figure 1A shows the whole outline. Figure 2A–B shows the organization of the cortex. These are comparisons of states. The report of tracking single cells provides the separate evidence for repeated changes in reach.

### What does slender describe?

grounding: supported. Targets: METPO:1000675.

PATO:0002212 describes the extended neck. The ratio of neck reach to body length is a different comparison and remains a described state. The trait remains grounded to METPO:1000675.

### Does extension explain how a neck first develops?

scope: supported. Targets: METPO:1000675.

The observations concern repeated movement in a cell with an existing neck. The claim ends at the appearance of the extended cell. A classification that covers other organisms does not imply that they share these folds.

### What sets the width of the neck?

evidence: unknown. Targets: METPO:1000675.

The reported increase in diameter during contraction accompanies helical folding. How much each set of folds contributes to width during extension remains open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/flask_shaped.yaml; Movement graph and physical graph for Lacrymaria olor | supports | The first graph relates anatomy to extension and retraction. The second follows the opening of surface folds through to the outline of the extended cell. |
| prior | reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml; Flask outline and ciliate neck movement | context_only | The earlier review distinguished an existing neck that changes length from the first formation of a neck. |
| layers | DOI:10.1126/science.adk5511; Flaum and Prakash, abstract on hyperextension | supports | The authors attribute repeated extension of a necklike projection to folding and unfolding of a layered cortex and membrane. Their descriptions of traveling geometric features concern physical models. |
| reach | DOI:10.1016/j.cub.2019.09.034; Coyle et al., abstract on tracking individual cells | supports | The neck is slender and can extend more than seven times the length of the body. This length comparison alone cannot determine the width of the base. |
| states | DOI:10.1016/j.cub.2024.09.003; Qin et al., Figure 1A, page 4870 and key resources table | supports | The active cell has a long fine neck extending from a wider body. A shorter projection remains in the contracting cell. The resting cell has a compact outline. The table identifies the organism as Lacrymaria olor. |
| folds | DOI:10.1016/j.cub.2024.09.003; Qin et al., Figure 2A–B and discussion of two scales of folding, page 4872 | supports | The neck widens during helical folding. Small local bends in fibers occur at a second scale. The images compare states and leave the separate effects on width unresolved. |
| atlas | https://www.nies.go.jp/chiiki1/protoz/morpho/ciliopho/lacrymar.htm; NIES genus account and the description under Lacrymaria olor | supports | The account identifies a flask shape with an extensible anterior neck. It describes a range of appearances in the same genus. |
| quality | PATO:0002212; PATO release of 14 May 2025, entries 0002212, 0001154, 0005002 and 0001500 | supports | Slender describes small width in proportion to length. A taper can occur without a distinct neck. The relative widths of adjoining body regions require separate observation. |
| inventory | research/flask_shaped-deployment-sources-2026-12-27.json; Publication formats, selected passages and ontology versions | supports | The PDF and one of the abstracts report the same Qin et al. study. The source list also identifies the two other primary reports and the atlas. |

## Limits And Additional Notes

- The Qin et al. PDF includes the original panels. For the other two research articles the inspection covered the abstracts only. Movies and supplements were outside the review.
- The panels compare different states. They cannot give the change in diameter of one marked segment over a whole cycle.
- The geometric explanation assumes an existing slender neck. Its development, the forces that open the folds and the sharing of motion between the two scales of folding remain open.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T094258Z-lacrymaria-neck-folds
kind: record
repository: CultureBotAI/TraitMech
title: How does Lacrymaria olor display a flask outline?
started_at: '2026-12-27T09:31:36Z'
finished_at: '2026-12-27T09:42:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original figures, indexed abstracts,
    species description and ontology definitions with both rendered graphs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: As surface folds open, the slender neck of Lacrymaria olor extends from a
  broad body. The difference in widths gives the active cell its flask outline. What
  sets the width of the neck remains open.
scope:
  description: Assess how an existing neck changes the outline of a single ciliate
    as it extends.
  selection: The prior graph combined the anatomical description and movement cycle.
    Evidence for reversible unfolding and direct views of the cell support a separate
    physical explanation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000675
  exclusions:
  - target: Neck development and molecular control of the folds
    reason: The observations cover reversible extension. They leave the first formation
      of the neck and the contributions of particular molecular interactions unresolved.
source:
  git_revision: 982a04781a2c967e9fae91163b2051b9237a673b
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: d8398491a249241b5938bf205edb01cb609f57e30af77a6d881b17b86b646b96
    role: context
  - path: app/dashboard/priority.json
    sha256: fb23ba96d848ef443336baa24ca8e2db164bdfee72f739d51d9d3c676a1ca28a
    role: context
  - path: app/discussions/data.js
    sha256: 7a0c1affdb6d2ca47766a5e0be65a9e6f394dd5ae51bbcf45264e76b8f9b26f9
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/coverage.png
    sha256: d050038bc7ccd1ec8f333ad099063a801df58422c0452751a6b8dda48411eb5c
    role: context
  - path: dashboard/index.html
    sha256: 9e170a1063e3a1397c55d70885f7379a8681c26de1393eaacbaeea7136aaceda
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/coccobacillus_shaped.yaml
    sha256: 3df4610da2d76b6a1e00ea320f325dbee9d0e8ded9e09b050f928efa2002745e
    role: context
  - path: data/traits/morphology/coccus_shaped.yaml
    sha256: 56e0c9ccc375be6b54c5f7c48014029bb43b070cff613ace57f52387ebab2971
    role: context
  - path: data/traits/morphology/disc_shaped.yaml
    sha256: 1ac248b3a79cb2d52c89794e7daf8154c80a7eaa028f1fe4d1283c06375d5ec4
    role: context
  - path: data/traits/morphology/dumbbell_shaped.yaml
    sha256: 8d385ed30fa09e4863d6a9522844fe486fff5b9a3883f8fa87be0c04fb4f6a31
    role: context
  - path: data/traits/morphology/ellipsoidal.yaml
    sha256: 29aa2573cc24292918d6f48a4fa92c3b1e01a2b31bbbd297c710dd1129b86b55
    role: context
  - path: data/traits/morphology/flask_shaped.yaml
    sha256: 5a11da34f9d6bb3e3df06ec4fdf54798e911c0ede4b20a42f229d8d4a69c5abc
    role: target
  - path: data/traits/morphology/fusiform_shaped.yaml
    sha256: 8a89d6b94ce6e9f72141d57c0854e117fab969b28c1a7a444552ccc83800ffc6
    role: context
  - path: data/traits/morphology/irregular_shaped.yaml
    sha256: 6236ac76133147d4815e9b6a7134b9ae8f3b39c0bc9f464cba88b9fa63c6b326
    role: context
  - path: data/traits/morphology/pleomorphic_shaped.yaml
    sha256: f6a7c47b427271629d61295d9f94641ef78934c44519aedf000ee1ecdf6cea44
    role: context
  - path: data/traits/morphology/ring_shaped.yaml
    sha256: 825971067085c060456f14e1f4bd9ba3e925e16ccb032c7e7ac6270083b07184
    role: context
  - path: data/traits/morphology/sphere_shaped.yaml
    sha256: 8620f33b2dbea1c608bea4ad39fd21b8a2c149a97f1cf7226c737ebac4343c2e
    role: context
  - path: data/traits/morphology/spindle_shaped.yaml
    sha256: 61199acd03a2d25629a9af448bc85f78ce3b3cd6a81978a24024d34be6a5f1bc
    role: context
  - path: data/traits/morphology/star_shaped.yaml
    sha256: 81ad65e50f616946424e7c2b3c39799beaecfec979f2987129d1fe914053d0cf
    role: context
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b69e05a49828df0d98d40a32268705aecf0534954683c82f9ee55c59243058f7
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
  - path: history/records/dumbbell_shaped/2026-08-03T230903Z-claude-code-90a277.yaml
    sha256: b7e24af45b29278753dadb97864eb29d72cc41a8fb22ca592b37109eb46af5e9
    role: context
  - path: history/records/flask_shaped/2026-12-18T215614Z-codex-96789f.yaml
    sha256: 1c3b8bcdb0c6ee794601f21aed80e1baef62c5bfa0811b391274509713ebd074
    role: context
  - path: history/records/flask_shaped/2026-12-27T093433Z-codex-677be6.yaml
    sha256: 0584d3343d5d10c2398fa93d9406946d8c497c3ee4b4ef1c11904f39cbb64291
    role: context
  - path: history/records/ring_shaped/2026-09-04T062000Z-codex-37b20b.yaml
    sha256: 3196a963767e28bdea81871945d544d38e37f3f5d2aa126263eed5f0f59444d8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: ee804044f9f7d5cec8874a810df2cf70a2e522391f1ffdce94da069f8b6c2e9f
    role: context
  - path: pages/category/ecology.html
    sha256: 7c6e4cfd02d388a424849bd3f638b6ad3139c5a981d3a891fd14cfc92eb9e188
    role: context
  - path: pages/category/environment.html
    sha256: bb427361e067068058291a800838d2938ad508a36f1915dfe1784633415519ff
    role: context
  - path: pages/category/genomics.html
    sha256: 06126998347812a76e6c76d6ae77a8294bcd29cb8ce53b192d0b7d37d093ca32
    role: context
  - path: pages/category/metabolism.html
    sha256: 96bef26e0fbbc75915c9496eed6f123d866ebfb23adeec306aac437c311d0b67
    role: context
  - path: pages/category/morphology.html
    sha256: b914311a79555df0448391ada531414186902537dc20d366cb969cac9495c135
    role: context
  - path: pages/category/observation.html
    sha256: 49f947e496d3e3bd5ae86d8fa8a4dfb5438cc0cd6c222a33389682dfeba78435
    role: context
  - path: pages/category/other.html
    sha256: 49f959d8a50bd2d30cc9635b1a33df71839d08fdab66e35417b8348b996c3a12
    role: context
  - path: pages/category/physiology.html
    sha256: 701d3ade196c68d302ba2ffc0c26cc8caf6fafe08e2306df5e0386555b78f28e
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 4575a8f2933c1685c08006fd15003533dbbe14804fc29e33c4484c232b8ec7ad
    role: context
  - path: pages/category/upper.html
    sha256: 4f09c100c6302869637d37496bcd34e25ba3006fe2baf9d39dae4abfd7ff388b
    role: context
  - path: pages/data/traits.json
    sha256: 7b9a9ffa70fe252eef09193bb626e882762c694a1937077e00bac3be0231ad70
    role: context
  - path: pages/graph.html
    sha256: 89caa516a27db2bbc9b569bffb7b406c3c8a428516bcbddde81c9d07e4ff4621
    role: context
  - path: pages/index.html
    sha256: 61aa34a40b0d12b6d1458c273911a6cf7763cb6d228570dc1a09cdcac813f056
    role: context
  - path: pages/map.html
    sha256: 780fd26ffc0b8a1224b5fe4e136abed8d559c5cbcce83387ad68eca60ba75e9b
    role: context
  - path: pages/sequence-map.html
    sha256: e26ca690eee9d8b16fdc1ee55cbdb481097f0afe574d498d7209f71705df52f6
    role: context
  - path: pages/traits/morphology/flask_shaped.html
    sha256: b75fae9b2386cbb40b0c477362556d3ff49cec79517e8ca3b53d22a540c75827
    role: context
  - path: pages/umap.html
    sha256: c9098b2e123c6f8c08c4b8bff742b9f1edb8db7f7551df4b678c9ec35850f70e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a977abed18256b96da701bc155bf99a0e2c6d451a4c0170b03d8b299de9f0407
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6b32014fdabe23f8f69c6bbeca18acb69942a6d4ed6628ac45c63495416f539
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2bd8df5ecc99a4dd35f57d82118cffdd0c66d1a8ce0a1cbdf96401c4c99f75e2
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c5179fbdff178056110f681b0822dfcd71a5adaf23fadb60c692b9ad1aefddee
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/autogamy-causal-research-2026-12-16.md
    sha256: 718f8c07d0ba5f19f570226e0348f7de698e20edfb2277362ec269bbf98f7160
    role: context
  - path: research/autogamy-causal-sources-2026-12-16.json
    sha256: 3ee15cebed72dcf60133768e7e9c41c75596d9c7cee09a98c1042c9277ba286b
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/disc_shaped-causal-research-2026-12-17.md
    sha256: b8c41889824196417bb98c3780b16a5e0aec384aa43eb5e2b4958081aeabf37a
    role: context
  - path: research/disc_shaped-causal-sources-2026-12-17.json
    sha256: 8eefb8d7196796d3131f4d9075b86cd7751eb4d5d3264c958d37c1e11e3325e6
    role: context
  - path: research/flask_shaped-causal-research-2026-12-18.md
    sha256: b426a8a7b5b4d4036156bf5e7e29337af154ae7a3b91b751f4bccf64244af385
    role: context
  - path: research/flask_shaped-causal-sources-2026-12-18.json
    sha256: de66552096f5369aa114aa95307fee621b3984645863a5a7266d02f4424dd71a
    role: context
  - path: research/flask_shaped-deployment-research-2026-12-27.md
    sha256: 79cea69c427da6567ada020a7f80c7177e08b6756386339af355f6a9084a054b
    role: context
  - path: research/flask_shaped-deployment-sources-2026-12-27.json
    sha256: d1e41cfcd06cee954cf35a433d0370559b34204103cd0dc012ae974b398842d1
    role: context
  - path: research/oxygenic-photosynthesis-causal-research-2026-12-12.md
    sha256: 85680805805b759251efc37fd58cee4279d0a1bf65b8f39ab49baba51c2586d7
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/photoautotrophic-causal-sources-2026-12-12.json
    sha256: 597d88b7103a9c995d6eeb129019b5754f19cccb6bf2c63af3eafe0a66d6c282
    role: context
  - path: research/photolithoautotrophic-causal-sources-2026-12-12.json
    sha256: c6c18dc960b674f66c5498a0608502e154004366d589b7b0b77d5f0722f8434a
    role: context
  - path: research/photosynthesis-causal-sources-2026-12-12.json
    sha256: 8c33072795dbebfa4aecf7dcfc083a7c763010de59a375f5d007eee00a175b97
    role: context
  - path: research/phototrophy-causal-sources-2026-12-12.json
    sha256: e54b8323954aa7663975960b83f77e160abb78af0eb9250d25630244951d4bd4
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
    role: context
  - path: research/square_shaped-causal-sources-2026-12-17.json
    sha256: b8296bef1354914827b23b6ea80d5d497a6e246c57a5c85f06934c378bd0e3b3
    role: context
  - path: research/tailed_shaped-causal-research-2026-12-17.md
    sha256: cdd53313818def660e23af2211f2b1363fcc2d2d155ec1093cf0093e8dc730f7
    role: context
  - path: research/tailed_shaped-causal-sources-2026-12-17.json
    sha256: f267deedd5940d58bda942b1836a8b96888a047d738dd1f267b70ad264023092
    role: context
  - path: research/traits/environment/cobalt_tolerant-deep-research-falcon.md
    sha256: d5bde78cd1ff2680d77b559f94d77869ed8ae812a63588cf28f6fc81492ecb74
    role: context
  - path: research/traits/environment/extremely_halophilic-deep-research-falcon.md
    sha256: 945bd08b3b501de2b1b25e735ed16ed6f0dcab38b2e72c9b143a8b8ed648e709
    role: context
  - path: research/traits/environment/nacl_delta-deep-research-falcon.md
    sha256: d9eac78ee213a4dc9648fbcbf8fb49730701eabdddbff5baf4459e1a7e89cfda
    role: context
  - path: research/traits/environment/ph_delta_low-deep-research-falcon.md
    sha256: dcf1920a4c3c9d77ae345348ad321d0e00d6238feb9e630377cf84765c9c9d69
    role: context
  - path: research/traits/environment/ph_range_mid2-deep-research-falcon.md
    sha256: 818762a6354e978793885d5abcbbe25c256d8f731ce98265cbdb64a217e1f98d
    role: context
  - path: research/traits/environment/stenohaline-deep-research-falcon.md
    sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
    role: context
  - path: research/traits/genomics/ploidy-deep-research-falcon.md
    sha256: 24b187e63342be9dee90100bfb6a270184fe137d74229ed1d4d059c3ec19adaa
    role: context
  - path: research/traits/metabolism/oxygenic_photosynthesis-deep-research-falcon.md
    sha256: 4de8bdf6a0e46c1d3e9bb7c244447fd9b91809963ce69756e3fd727e45324cd2
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/cell_length_medium-deep-research-falcon.md
    sha256: bceb3fa0237bcf7ba56683cfb671ca26cdae44af462388d8b8658646402f74f0
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_large-deep-research-falcon.md
    sha256: 30ad7f8aaf774c5c5695966da270a79deab1cf18a7cdd57c75cf195444b97744
    role: context
  - path: research/traits/morphology/cell_width_medium-deep-research-falcon.md
    sha256: e448b3c7b036d10353825d73e59478db816bac9d4cefd6850dc022419003f06c
    role: context
  - path: research/traits/morphology/cell_width_small-deep-research-falcon.md
    sha256: 42b0011b954ec79a7f08453ad97cd1cf8754c96a682eb1902b1ef97bd2cbcace
    role: context
  - path: research/traits/morphology/coccobacillus_shaped-deep-research-falcon.md
    sha256: dc3785ad5f126d2e3dc9839ce566eaf44d5e8421fc346bf4516d0dbe62118d09
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/curved_shaped-deep-research-falcon.md
    sha256: f536ca9a5f284ddd173788dedbaae2a0afa6a2f25285797badf54dc617ccd26c
    role: context
  - path: research/traits/morphology/diplococcus_shaped-deep-research-falcon.md
    sha256: 3a779e39e0c81d6b7ff9c4dfcdfbc28efa829aa0e955450ed3e2db99a3eae8f0
    role: context
  - path: research/traits/morphology/disc_shaped-deep-research-falcon.md
    sha256: aed74fd4a52bab7789766ffa58dca7754674b43e56f84317eea5d32f284a7b8b
    role: context
  - path: research/traits/morphology/dumbbell_shaped-deep-research-falcon.md
    sha256: de1eec9c1cd53665aec1fae24a0f2adbfe4c7bdbf064fb23ce16adfb81284ac6
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/filament_shaped-deep-research-falcon.md
    sha256: 95ad9008d00d46aab05e9f127b69091ff0f40936df21a7035654a2ccc98d49ed
    role: context
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/gas_vesicle-deep-research-falcon.md
    sha256: a81fd08fc3f7459db4dba16a542ec449adf2e068b7c8dc36895aaab4bcb48d6d
    role: context
  - path: research/traits/morphology/gram_variable-deep-research-falcon.md
    sha256: 13eeccd3c59ca1623cbe0062b48be99cbb39415f520f9f27ba07b4b304297e40
    role: context
  - path: research/traits/morphology/helical_shaped-deep-research-falcon.md
    sha256: 3f688e0def506cf3a98799f366800b0e41b6f8f3d9f5a6e50f05d8140f7896d8
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/lophotrichous-deep-research-falcon.md
    sha256: aca55c2e2f4ed8013f63abd07d831cd99bcd38935ec70949011b7eddf4871cf1
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
    role: context
  - path: research/traits/morphology/polyphosphate_granule-deep-research-falcon.md
    sha256: 65aa95188edbc181aac1056c2df4dfb5a3e3e1f9adc72543154cc2897c918bf4
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/rod_shaped-deep-research-falcon.md
    sha256: 446d4610556aaf1bea541f9d57d243666514e2b493ac4a5a5964101fed3c3790
    role: context
  - path: research/traits/morphology/s_layer-deep-research-falcon.md
    sha256: 56263bb29c78d81e81ffbeb24f4428294d8a49dadac09480007f61fb2abe3736
    role: context
  - path: research/traits/morphology/sarcina_arrangement-deep-research-falcon.md
    sha256: 256871716702086ff57deeb8bd891de0190dc30e1a096e8136a9522fe925b7dd
    role: context
  - path: research/traits/morphology/sphere_shaped-deep-research-falcon.md
    sha256: eecbf85c308c10fa6b7a6126f1e7bbce11b26599cf95a447f6075430a6c009dc
    role: context
  - path: research/traits/morphology/spindle_shaped-deep-research-falcon.md
    sha256: fa6c14fd2fbc14bfbc763c6f5255d0cde588f54930c9b39cab06235f4fa0bdb8
    role: context
  - path: research/traits/morphology/spiral_shaped-deep-research-falcon.md
    sha256: d11c01b60d18f4b4776ff7e6a35eebc775277b9da6c407ef289a031050a66122
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/tailed_shaped-deep-research-falcon.md
    sha256: 68f1a3f1b914adc5ff21404818ffe2ac40fb07c08b65fd1167911196af983818
    role: context
  - path: research/traits/morphology/tetrad_arrangement-deep-research-falcon.md
    sha256: d323c5c3b809407b58058e887119a8a47f4231f3ad0a7899effbab8032810004
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
    role: context
  - path: research/traits/physiology/autotrophic-deep-research-falcon.md
    sha256: e8b2d51357f6121f37ef0a720f32d6fda59b4b27d6e50d498b846c18666e8a6f
    role: context
  - path: research/traits/physiology/autotrophic-edison-literature-meta.yaml
    sha256: 844d38459783dc5c867b316385112f2dfd31c17ad5851286667461b6b76e5d78
    role: context
  - path: research/traits/physiology/oligotrophic-deep-research-falcon.md
    sha256: e6fa641f2fec5ce37472fe6d534987ce913991311d6b66526b822d806d9c07f0
    role: context
  - path: research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
    sha256: db2484fede3c7fb2440df1b5e2d64a2f628814b3e1c9462d7c4711fcff6b9886
    role: context
  - path: research/traits/physiology/photoautotrophic-deep-research-falcon.md
    sha256: f199d810479d08ff8f4718f97c03799e35429472340f09d76afb9903fd9976e5
    role: context
  - path: research/traits/physiology/photoheterotrophic-deep-research-falcon.md
    sha256: 50952fdef6b1c63e9694827e080f18edc59f9d26e484ad245e50d7d3aa809446
    role: context
  - path: research/traits/physiology/phototrophic-deep-research-falcon.md
    sha256: b2128f1d1d27e45e043898112f839ec28162cdf0f4afd5af8b25e186ceedde85
    role: context
  - path: research/triangular_shaped-causal-sources-2026-12-17.json
    sha256: 8c312f0566932a99a6ffe131dd415806c2874a27162814e3bcd8efaa658e6ead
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
  - path: reviews/structured/20261217T104639Z-caulobacter-polar-growth-and-the-stalk/review.yaml
    sha256: 7e23d35c6f52e13e828f649f8f93910f0355dbe760f654cd7616e5fe0a86d9f0
    role: context
  - path: reviews/structured/20261217T122409Z-haloferax-disc-formation-and-maintenance/review.yaml
    sha256: f4959a03a002da3840c46905d25906ac56a75f9c2ce7d404b2f9fd611d1b2056
    role: context
  - path: reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.md
    sha256: e0ef8bd88ac38d6ea60e91b4c86653b2499c88790a885bdd1f7fd7d21868b121
    role: context
  - path: reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml
    sha256: 5ffd7ff589be3505f3bd8d5b4a061005681883c7f996c72a2fcff5758f7247b7
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_constricting_ring_trait.py
    sha256: 3862275b91d6ddc79eba5b31a7211c2985d35eb8b9ed085961bd3729211ac274
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
    role: context
  - path: scripts/add_phototaxis_trait.py
    sha256: c13aa0a8d85f43fc8b20a44b38e7b92255e236b3c1e0d595e4c8f2439b7e5fd7
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/enrich_subpolar_flagellation_trait.py
    sha256: 3c088222a206670e05ae748f8a775695fec516498281efda91c7e85b77f3a586
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/migrate_disposition_typing.py
    sha256: ebafdd145fc0729d32f3b8a45f570d97a8e001838afadd698e2b246cb8950714
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/new_history_record.py
    sha256: 9de876ee7355618cfb3be6204c77cb435d2d09defd7b2c05645b41182230a641
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_cell_length_small_graph_183.py
    sha256: 5a8fe18f0b914ff04aa9a21e25c4eb061fa64c1483ccadc129ff80f9af148553
    role: context
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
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
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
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
  target_id: METPO:1000675
  path: data/traits/morphology/flask_shaped.yaml
  label: flask shaped
  ownership_note: Check how Lacrymaria olor exposes a slender neck by unfolding its
    surface. Distinguish a reversible change of outline from neck development and
    from proposed molecular models.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - METPO:1000675
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The new discussion points to the neck extension graph and asks what sets
    the width of the neck.
  target_ids:
  - METPO:1000675
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000675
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
  - METPO:1000675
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
  - METPO:1000675
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000675
  command: just validate data/traits/morphology/flask_shaped.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000675
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1000675
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - METPO:1000675
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000675
  command: just validate-strict data/traits/morphology/flask_shaped.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 968 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000675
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
  - METPO:1000675
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The physical audit rejected eight negative controls. Each node in each
    graph has a directed path to its own trait node, and all original evidence excerpts
    remain in the two graphs.
  target_ids:
  - METPO:1000675
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 11 selected passages match the source text. Figures 1A and 2A–B show
    cell outlines and cortical folds at different states of extension. The inventories
    distinguish the same paper in two formats from separate studies.
  target_ids:
  - METPO:1000675
  command: Recheck the three abstracts, the Qin et al. article and figures, the atlas
    and terminology
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The exports match the two graphs, all 14 node occurrences and 13 edges.
    The new discussion links to the physical graph. Only the flask shaped record changed
    in the priority table.
  target_ids:
  - METPO:1000675
  command: Compare the page, discussion index, priority table and exported traits
    to the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 968 examples resolve. The 91 label warnings on other records are identical
    to those before the change. The Lacrymaria olor example is unchanged.
  target_ids:
  - METPO:1000675
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000675
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 211 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000675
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
  - METPO:1000675
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    The updated record retains its score. Its two graphs share the cell cortex node.
    The two assertions failed on the same lines for both revisions.
  target_ids:
  - METPO:1000675
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/flask_shaped.yaml
  locator: Movement graph and physical graph for Lacrymaria olor
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The first graph relates anatomy to extension and retraction. The second
    follows the opening of surface folds through to the outline of the extended cell.
  snapshot_sha256: 5a11da34f9d6bb3e3df06ec4fdf54798e911c0ede4b20a42f229d8d4a69c5abc
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml
  locator: Flask outline and ciliate neck movement
  accessed_at: '2026-12-27T09:42:58Z'
  support: context_only
  summary: The earlier review distinguished an existing neck that changes length from
    the first formation of a neck.
  snapshot_sha256: 5ffd7ff589be3505f3bd8d5b4a061005681883c7f996c72a2fcff5758f7247b7
- evidence_id: layers
  kind: primary_source
  reference: DOI:10.1126/science.adk5511
  locator: Flaum and Prakash, abstract on hyperextension
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The authors attribute repeated extension of a necklike projection to folding
    and unfolding of a layered cortex and membrane. Their descriptions of traveling
    geometric features concern physical models.
  snapshot_sha256: 9a3eefad4b7e014e31a35c1df5470daa18d760f06dbad65623a1f4d6beafb19f
- evidence_id: reach
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.09.034
  locator: Coyle et al., abstract on tracking individual cells
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The neck is slender and can extend more than seven times the length of
    the body. This length comparison alone cannot determine the width of the base.
  snapshot_sha256: f58f95e7cd385b839ea94729734dfd3002e165a7b9c51023a51f9a3ce92837f1
- evidence_id: states
  kind: primary_source
  reference: DOI:10.1016/j.cub.2024.09.003
  locator: Qin et al., Figure 1A, page 4870 and key resources table
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The active cell has a long fine neck extending from a wider body. A shorter
    projection remains in the contracting cell. The resting cell has a compact outline.
    The table identifies the organism as Lacrymaria olor.
  snapshot_sha256: 24df7d20bdb382de5e090cf7dbc56c2dbd7b96a70657346f4141cb106ba70a63
- evidence_id: folds
  kind: primary_source
  reference: DOI:10.1016/j.cub.2024.09.003
  locator: Qin et al., Figure 2A–B and discussion of two scales of folding, page 4872
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The neck widens during helical folding. Small local bends in fibers occur
    at a second scale. The images compare states and leave the separate effects on
    width unresolved.
  snapshot_sha256: 24df7d20bdb382de5e090cf7dbc56c2dbd7b96a70657346f4141cb106ba70a63
- evidence_id: atlas
  kind: authority
  reference: https://www.nies.go.jp/chiiki1/protoz/morpho/ciliopho/lacrymar.htm
  locator: NIES genus account and the description under Lacrymaria olor
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The account identifies a flask shape with an extensible anterior neck.
    It describes a range of appearances in the same genus.
  snapshot_sha256: 2d51970b8e99fcd519a658f48578edc2b5316fb4f49de17bdf89d52e4c1588e4
- evidence_id: quality
  kind: authority
  reference: PATO:0002212
  locator: PATO release of 14 May 2025, entries 0002212, 0001154, 0005002 and 0001500
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: Slender describes small width in proportion to length. A taper can occur
    without a distinct neck. The relative widths of adjoining body regions require
    separate observation.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: inventory
  kind: record_content
  reference: research/flask_shaped-deployment-sources-2026-12-27.json
  locator: Publication formats, selected passages and ontology versions
  accessed_at: '2026-12-27T09:42:58Z'
  support: supports
  summary: The PDF and one of the abstracts report the same Qin et al. study. The
    source list also identifies the two other primary reports and the atlas.
  snapshot_sha256: d1e41cfcd06cee954cf35a433d0370559b34204103cd0dc012ae974b398842d1
assessments:
- assessment_id: shape
  area: identity
  topic: Which part of the cell defines the outline?
  outcome: supported
  summary: A distinct, narrow neck projects from one end of a broader cell. The species
    account and the image agree. The same organism can have a compact outline when
    resting.
  target_ids:
  - METPO:1000675
  evidence_ids:
  - atlas
  - states
  - record
- assessment_id: extension
  area: graph
  topic: How does the outline appear?
  outcome: supported
  summary: Opening the folds of an existing neck lets it project far beyond the body.
    Its small width next to the wider body makes the two regions distinct. The physical
    explanation presupposes the difference in width.
  target_ids:
  - METPO:1000675
  evidence_ids:
  - layers
  - reach
  - states
  - record
- assessment_id: images
  area: evidence
  topic: What can be read from the panels?
  outcome: supported
  summary: Figure 1A shows the whole outline. Figure 2A–B shows the organization of
    the cortex. These are comparisons of states. The report of tracking single cells
    provides the separate evidence for repeated changes in reach.
  target_ids:
  - METPO:1000675
  evidence_ids:
  - reach
  - states
  - folds
- assessment_id: grounding
  area: grounding
  topic: What does slender describe?
  outcome: supported
  summary: PATO:0002212 describes the extended neck. The ratio of neck reach to body
    length is a different comparison and remains a described state. The trait remains
    grounded to METPO:1000675.
  target_ids:
  - METPO:1000675
  evidence_ids:
  - quality
  - reach
  - inventory
- assessment_id: scope
  area: scope
  topic: Does extension explain how a neck first develops?
  outcome: supported
  summary: The observations concern repeated movement in a cell with an existing neck.
    The claim ends at the appearance of the extended cell. A classification that covers
    other organisms does not imply that they share these folds.
  target_ids:
  - METPO:1000675
  evidence_ids:
  - layers
  - prior
  - atlas
  - states
- assessment_id: diameter
  area: evidence
  topic: What sets the width of the neck?
  outcome: unknown
  summary: The reported increase in diameter during contraction accompanies helical
    folding. How much each set of folds contributes to width during extension remains
    open.
  target_ids:
  - METPO:1000675
  evidence_ids:
  - folds
  - layers
findings: []
actions: []
links:
- research/flask_shaped-deployment-sources-2026-12-27.json
- research/flask_shaped-deployment-research-2026-12-27.md
- history/records/flask_shaped/2026-12-27T093433Z-codex-677be6.yaml
- research/flask_shaped-causal-sources-2026-12-18.json
- research/flask_shaped-causal-research-2026-12-18.md
- reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml
limitations:
- The Qin et al. PDF includes the original panels. For the other two research articles
  the inspection covered the abstracts only. Movies and supplements were outside the
  review.
- The panels compare different states. They cannot give the change in diameter of
  one marked segment over a whole cycle.
- The geometric explanation assumes an existing slender neck. Its development, the
  forces that open the folds and the sharing of motion between the two scales of folding
  remain open.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- morphology
- physical-mechanism
```
