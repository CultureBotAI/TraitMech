# Why are three Lamassu subclasses placed under type II?

- Review: 20261226T164836Z-lamassu-type-ii-hierarchy
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T16:41:09Z
- Finished UTC: 2026-12-26T16:48:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The component criterion explains all three direct child links. The same three definitions were already in place before type II became their parent. Two examples from one spreadsheet illustrate the classification. Functional questions remain open.

## Scope And Provenance

Check the direct parent and all three direct children of the type II record.

Selection: This class lacked a graph and its open discussion distinguishes several criteria that could be confused with the component classification.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 466eca8e4dbe4b72ae2fae00f03421db88bd13c8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000572 | data/traits/genomics/lamassu_type_ii_system.yaml | maintained | Lamassu type II system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000572 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000572 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000572 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000572 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000572 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000572 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000572 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000572 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000572 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000572 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000572 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000572 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000572 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000572 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000572 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000572 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000572 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000572 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000572 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000572 | The dashboard reflects the new curation timestamp and 954 records with graphs. |
| focused tests | passed | True | traitmech:000572 | All 431 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and six relevant record writers. |
| history recheck | passed | True | traitmech:000572 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000572 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000572 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000572 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000572 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The first draft reused one passage across four edges. The revised graph uses five distinct excerpts and passed the snippet audit. |
| source check | passed | True | traitmech:000572 | Compared the five passages with the corresponding fields at introduction and checked the three definitions before and after type II was introduced. The original articles and workbook were unavailable for direct comparison. |
| product comparison | passed | True | traitmech:000572 | The rendered page preserves the four relationships, their evidence and all five grounded classes. The open discussion links to the type II class. |
| qc | passed | True | traitmech:000572 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000572 | The 124 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What defines type II?

identity: supported. Targets: traitmech:000572.

The additional component identifies a class within Lamassu. A separate study uses the same name. Neither the gene count nor the length family defines this class.

### Are all three direct children accounted for?

graph: supported. Targets: traitmech:000572.

The current corpus contains exactly these three direct children. Before the parent was added, all three definitions included the component. The hierarchy change preserved those definitions.

### Does one paired module change the class criterion?

graph: supported. Targets: traitmech:000572.

The paired module shows why a fixed gene count would be misleading. The quotation identifies the pair. The parent link follows from the narrower definition and the published type II criterion.

### Does type II determine a length family?

scope: supported. Targets: traitmech:000572.

HNH retains a second parent for the short family. That restriction comes from its own definition. SMEK has no corresponding length restriction in its current definition.

### Do five excerpts represent five independent studies?

evidence: supported. Targets: traitmech:000572.

The two class citations come from different papers. The paired-module text and both spreadsheet extracts belong to a third study. Each spreadsheet example illustrates a single computational assignment. The original articles and cells could not be rechecked locally.

### What activity is established by these links?

scope: unknown. Targets: traitmech:000572.

The four links classify systems. Their presence establishes neither activity in a native host nor identical function across subclasses. The existing example remains a possession claim.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| parent | data/traits/genomics/lamassu_system.yaml; Parent class and identifier | supports | The broader Lamassu record is the direct parent of type II. |
| criterion | data/traits/genomics/lamassu_type_ii_system.yaml; Definition, evidence, example and discussion | supports | Payne and colleagues supply the component criterion. Li and colleagues use the same type name in a specific example. Neither excerpt names the three narrower TraitMech classes. |
| origin | history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml; Creation of the intermediate class | supports | The original review documents the checks of both published passages and the source of the example. |
| scope-change | history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml; Follow-up on type I and type II | supports | The clarification kept the definitions and parent links. It distinguishes an individual system from the repertoire of an organism. |
| paired | data/traits/genomics/lamassu_hydrolase_protease_system.yaml; Definition and first evidence item | supports | The phrase identifies the pair. The earlier curation notes describe Figure 1A. The definition includes the additional component and allows a paired module. |
| hnh | data/traits/genomics/lamassu_hnh_system.yaml; Definition, parent links and Dataset S1 rows 121 to 123 | supports | The definition includes the additional component and limits the class to the short family. The spreadsheet illustrates one computational assignment. |
| smek | data/traits/genomics/lamassu_smek_system.yaml; Definition, parent link and Dataset S1 rows 165 to 167 | supports | The definition includes the additional component without a length restriction. One computational assignment cannot settle the scope of the entire class. |
| paired-link | history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml; Change of direct parent | supports | The existing definition supported replacing the broad parent with the more specific type II class. |
| hnh-link | history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml; Addition of a second parent | supports | The type II link supplemented the earlier short-family link. |
| smek-link | history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml; Change of direct parent | supports | This change applied the component criterion while leaving the length question unresolved. |
| availability | Local search for three studies and the supplemental workbook; Literature catalog and archived source material | unknown | Five excerpts matched the committed records. The original papers and workbook were unavailable for a fresh comparison. |

## Limits And Additional Notes

- The five excerpts match the original committed records. The three articles, Figure 1A and the spreadsheet were unavailable for fresh local comparison.
- Type II membership follows from the definitions. The two dataset entries are computational illustrations from a single study. The graph cannot establish activity or assign a length family.
- The existing taxonomic example and source strain attribution were preserved without renewed taxonomic verification.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T164836Z-lamassu-type-ii-hierarchy
kind: record
repository: CultureBotAI/TraitMech
title: Why are three Lamassu subclasses placed under type II?
started_at: '2026-12-26T16:41:09Z'
finished_at: '2026-12-26T16:48:36Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the three prior definitions with their
    later versions, checked every recorded source passage against the original commit
    and compared the rendered graph with the YAML.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The component criterion explains all three direct child links. The same three
  definitions were already in place before type II became their parent. Two examples
  from one spreadsheet illustrate the classification. Functional questions remain
  open.
scope:
  description: Check the direct parent and all three direct children of the type II
    record.
  selection: This class lacked a graph and its open discussion distinguishes several
    criteria that could be confused with the component classification.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000572
  exclusions:
  - target: Full articles, the source workbook and renewed taxonomic resolution
    reason: The comparison used the preserved evidence and prior checks. The original
      articles and workbook were unavailable in the local material.
  - target: Biological activity and broader child reviews
    reason: The three child definitions served as evidence for the type II links.
      Their individual mechanisms and functional claims remain outside this review.
source:
  git_revision: 466eca8e4dbe4b72ae2fae00f03421db88bd13c8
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
    sha256: 751ee99ef9153584bbff2bdac1d89fe42129f1140a40df1b88b06b851529a179
    role: context
  - path: app/dashboard/priority.html
    sha256: 068072c3e548416c216f2a9b6899b31b9841332004282a3fa4199dd32389ead8
    role: context
  - path: app/dashboard/priority.json
    sha256: 3684caa7c6896530b3ca8edf7917edb7a69b1ad05578eecf0435d98a57c5f364
    role: context
  - path: app/discussions/data.js
    sha256: feb8fb19b1874876d9ce0f293aeb01182c28aa40a4c979d6f213599f420f8dab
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
  - path: dashboard/index.html
    sha256: 8b5de5fbe43980226f5559b9893e95a999eb6efdcaa6f4c5cbe27b0b0f942f82
    role: context
  - path: data/traits/genomics/lamassu_hnh_system.yaml
    sha256: ce03b1500bfd7e19b7c122a9222ce0f46073af4cf26e3e6560a5865513b1f273
    role: context
  - path: data/traits/genomics/lamassu_hydrolase_protease_system.yaml
    sha256: 8159361949372e39bcff86474dd4a389b69a827b47fa7936f93b876f69535ead
    role: context
  - path: data/traits/genomics/lamassu_smek_system.yaml
    sha256: 4d8df1f059b146bb9ca465a7f77b4689d9a813dcd338523caf4055ac376bceaf
    role: context
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_i_system.yaml
    sha256: 0e8758328a9ac178192034780feca8cc0341d9ec238a385ef960e3e9b45730da
    role: context
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 61d58e20dcdf651a9cdb9dcc4e743ffb06b108ebea3d02e508b92b8e06b64a33
    role: target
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
  - path: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
    sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml
    sha256: d20a90814d25bf25f0d0fa026481f75fd5a2e213e96479457d7f3e05e90479a4
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
    sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
    role: context
  - path: history/records/lamassu_hnh_system/2026-12-26T162526Z-codex-79ef53.yaml
    sha256: 8c3a0e8d14102271badcf9f5c6e3539f31579f19c6496db622800fa20b7337c1
    role: context
  - path: history/records/lamassu_hydrolase_protease_system/2026-10-03T093020Z-codex-1612cf.yaml
    sha256: ac903c9fbaeb39554bb59f95ba0a5d4a4250f69b46d547f323afb7d5c9823ad3
    role: context
  - path: history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml
    sha256: 779dfe1a891bc2019424c221786a02128de1fff3f9a3fc578bbb0bade77441f6
    role: context
  - path: history/records/lamassu_smek_system/2026-10-03T111700Z-codex-09d3d1.yaml
    sha256: 290e0006ce86836ff90d78c876bf6cd166a7c81f3167343f7c3f7ed8af202d6a
    role: context
  - path: history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml
    sha256: ce7eedd977346da638b30dd94418f8c248b3647895ebd82984bf485db486e58c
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
  - path: history/records/lamassu_type_ii_system/2026-12-26T164307Z-codex-2e3d59.yaml
    sha256: 7fc17bbe4e29d6ad4650e5383dca3f7cb3e6bcdf8f377beb19bdd2db25080f18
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
    sha256: 81a72b2e14d6f069b4006961f78db5cbc80bcc9ff26fdefcf65bb644ca7238b6
    role: context
  - path: pages/category/ecology.html
    sha256: 1d17a0e088a6e6235f2a4b7aee023ec1d14027b33da3891b2f104e9007f39aed
    role: context
  - path: pages/category/environment.html
    sha256: 3e61630d258c8886983aaac44137da2f1a661b288f9746224222df2ef497dca6
    role: context
  - path: pages/category/genomics.html
    sha256: 94ce93f04ab023e78d9d9c9069ad40104a03dc99b073773bc5ab45578fc94424
    role: context
  - path: pages/category/metabolism.html
    sha256: 4ea395fbc0015c1dce9416f2d923f1105ae90ccb312094c12164eaa97889e456
    role: context
  - path: pages/category/morphology.html
    sha256: 24ac11b0a9034c5bc054e1d8de14a0bf8e2dcb609b1443e74064104efff67263
    role: context
  - path: pages/category/observation.html
    sha256: d20b0e0ef41607f49f04de1efbb72fa0a842b176ae2fd92875c33d066084f666
    role: context
  - path: pages/category/other.html
    sha256: 9c1f4feae6d316355fc4e9bd7945a2f3e8c5c0882281e2d00f533bf9015e3fad
    role: context
  - path: pages/category/physiology.html
    sha256: f0247f545c043c53a662f16f01d93ff7abbfcd5ea81788875e86a00169453723
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 614a21466214215ef1b17104b3951a22facb65949cc8f39df4e92a81b6b3ebd4
    role: context
  - path: pages/category/upper.html
    sha256: 8e0fab2f5d437fd783344926f26705319b8c4f045617632ce0c63ba58aa2e7b5
    role: context
  - path: pages/data/traits.json
    sha256: 89067769875829b93abe0bb17f01144fc2086bc7f773f96cb475a9319a4ba06a
    role: context
  - path: pages/graph.html
    sha256: fa615fc1425a6a1215b9098daaa0d523b4d506a8695cf85ca5cdf0926f102836
    role: context
  - path: pages/index.html
    sha256: 2083bbda35616af493734936cc1de745b67470b4f059d53c24f9006124bc51c6
    role: context
  - path: pages/map.html
    sha256: 2fefcdcf64c308c7be005936f9d94eba77725c1407ba0c31f28391db64e7f9d4
    role: context
  - path: pages/sequence-map.html
    sha256: fca0e5fe4cf97b9cbf5c35dacfd4c06089a336301e2a9e22d4e37e7c4f55f24c
    role: context
  - path: pages/traits/genomics/lamassu_type_ii_system.html
    sha256: 2f5e731aaf2239f125795709f3171d16d88cc68ba925b45851829aaa31d43a2a
    role: context
  - path: pages/umap.html
    sha256: 139f55e1c5aa2090330c5be911bbb186c21620251a9147561891db40c8efdfd2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4cdff319f15001c973940c28df7cf3acc0bad8932585d67c8a2f5d786dc14643
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 61d23b3aae25978102697b97b7c1b7844a652e7ee4d7e06ea46ce17470d7b3fc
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
  - path: research/lamassu_hnh_system-classification-sources-2026-12-26.json
    sha256: 69370e3c319593d03d04b29fbc28c6533a706299995634c075bcc70b35d0ae83
    role: context
  - path: research/lamassu_type_i_system-classification-sources-2026-12-26.json
    sha256: ccced30b7071b04637bf5800705a5e3294e5c4389b46391b26df273f769101ad
    role: context
  - path: research/lamassu_type_ii_system-classification-research-2026-12-26.md
    sha256: b45ebd921599b4e17e2d462d08f1fac37c77f4ed4d0a748b4c671379310051d7
    role: context
  - path: research/lamassu_type_ii_system-classification-sources-2026-12-26.json
    sha256: 2105142dd5dfbb20a4f3718004f00d80e0ed75c4cd240e675a055a8094e4230e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_lamassu_hnh_system_trait.py
    sha256: d577b8bb6c983129e0e4a1f170c3b8799aec008d3301fcc7d2b4b834693b47bc
    role: context
  - path: scripts/add_lamassu_hydrolase_protease_system_trait.py
    sha256: 96cb2a1c5232b01f2e4af0c6a4b9ab0c00510fbd8c454bf71e71fe25978b7bd0
    role: context
  - path: scripts/add_lamassu_smek_system_trait.py
    sha256: 2f8537e705653b47a7d966fec14b57defa3f8fcaaebac67ac38859f647a28ed3
    role: context
  - path: scripts/add_lamassu_type_i_system_trait.py
    sha256: 6f50950149cb18d0622f89f4233061ec8d48f6edca4b356eea39dfa3c575e1b3
    role: context
  - path: scripts/add_lamassu_type_ii_system_trait.py
    sha256: 03e7df2675a900b91948fd7bbdead782b750ccc463b8d523021c0c9e7013b607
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
  - path: tests/test_add_lamassu_smek_system_trait.py
    sha256: 71f6a4e2d545e273ce1072bb5996dcf8b145ba4cba8bb7b60259b46e7b87eb69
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
  path: data/traits/genomics/lamassu_type_ii_system.yaml
  target_id: traitmech:000572
  label: Lamassu type II system
  ownership_note: Trace the three curated child classes of Lamassu type II to the
    definition of the parent. Distinguish each inferred relationship from a direct
    article claim.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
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
  - traitmech:000572
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000572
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
  - traitmech:000572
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
  - traitmech:000572
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 954 records with
    graphs.
  target_ids:
  - traitmech:000572
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 431 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and six relevant record writers.
  target_ids:
  - traitmech:000572
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_short_lamassu_system_trait.py tests/test_add_lamassu_type_i_system_trait.py
    tests/test_add_lamassu_type_ii_system_trait.py tests/test_add_long_lamassu_system_trait.py
    tests/test_add_lamassu_hnh_system_trait.py tests/test_add_lamassu_smek_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000572
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000572
  command: just validate-strict data/traits/genomics/lamassu_type_ii_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000572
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
  - traitmech:000572
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. The first draft reused
    one passage across four edges. The revised graph uses five distinct excerpts and
    passed the snippet audit.
  target_ids:
  - traitmech:000572
  command: .venv/bin/python .temp/causal-20261210/lamassu-type-ii-m5-v1693/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the five passages with the corresponding fields at introduction
    and checked the three definitions before and after type II was introduced. The
    original articles and workbook were unavailable for direct comparison.
  target_ids:
  - traitmech:000572
  command: .venv/bin/python .temp/causal-20261210/lamassu-type-ii-m5-v1693/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the four relationships, their evidence and
    all five grounded classes. The open discussion links to the type II class.
  target_ids:
  - traitmech:000572
  command: .venv/bin/python .temp/causal-20261210/lamassu-type-ii-m5-v1693/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000572
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 124 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000572
  command: .venv/bin/python .temp/causal-20261210/lamassu-type-ii-m5-v1693/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: parent
  kind: record_content
  reference: data/traits/genomics/lamassu_system.yaml
  locator: Parent class and identifier
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The broader Lamassu record is the direct parent of type II.
  snapshot_sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
- evidence_id: criterion
  kind: record_content
  reference: data/traits/genomics/lamassu_type_ii_system.yaml
  locator: Definition, evidence, example and discussion
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: Payne and colleagues supply the component criterion. Li and colleagues
    use the same type name in a specific example. Neither excerpt names the three
    narrower TraitMech classes.
  snapshot_sha256: 61d58e20dcdf651a9cdb9dcc4e743ffb06b108ebea3d02e508b92b8e06b64a33
- evidence_id: origin
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
  locator: Creation of the intermediate class
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The original review documents the checks of both published passages and
    the source of the example.
  snapshot_sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
- evidence_id: scope-change
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
  locator: Follow-up on type I and type II
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The clarification kept the definitions and parent links. It distinguishes
    an individual system from the repertoire of an organism.
  snapshot_sha256: ed88517df510ebe380c981d8774283b166fa45dc3df24943a2775a197c1966f0
- evidence_id: paired
  kind: record_content
  reference: data/traits/genomics/lamassu_hydrolase_protease_system.yaml
  locator: Definition and first evidence item
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The phrase identifies the pair. The earlier curation notes describe Figure
    1A. The definition includes the additional component and allows a paired module.
  snapshot_sha256: 8159361949372e39bcff86474dd4a389b69a827b47fa7936f93b876f69535ead
- evidence_id: hnh
  kind: record_content
  reference: data/traits/genomics/lamassu_hnh_system.yaml
  locator: Definition, parent links and Dataset S1 rows 121 to 123
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The definition includes the additional component and limits the class to
    the short family. The spreadsheet illustrates one computational assignment.
  snapshot_sha256: ce03b1500bfd7e19b7c122a9222ce0f46073af4cf26e3e6560a5865513b1f273
- evidence_id: smek
  kind: record_content
  reference: data/traits/genomics/lamassu_smek_system.yaml
  locator: Definition, parent link and Dataset S1 rows 165 to 167
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The definition includes the additional component without a length restriction.
    One computational assignment cannot settle the scope of the entire class.
  snapshot_sha256: 4d8df1f059b146bb9ca465a7f77b4689d9a813dcd338523caf4055ac376bceaf
- evidence_id: paired-link
  kind: record_content
  reference: history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml
  locator: Change of direct parent
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The existing definition supported replacing the broad parent with the more
    specific type II class.
  snapshot_sha256: 779dfe1a891bc2019424c221786a02128de1fff3f9a3fc578bbb0bade77441f6
- evidence_id: hnh-link
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
  locator: Addition of a second parent
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: The type II link supplemented the earlier short-family link.
  snapshot_sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
- evidence_id: smek-link
  kind: record_content
  reference: history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml
  locator: Change of direct parent
  accessed_at: '2026-12-26T16:48:36Z'
  support: supports
  summary: This change applied the component criterion while leaving the length question
    unresolved.
  snapshot_sha256: ce7eedd977346da638b30dd94418f8c248b3647895ebd82984bf485db486e58c
- evidence_id: availability
  kind: search
  reference: Local search for three studies and the supplemental workbook
  locator: Literature catalog and archived source material
  accessed_at: '2026-12-26T16:41:31Z'
  support: unknown
  summary: Five excerpts matched the committed records. The original papers and workbook
    were unavailable for a fresh comparison.
  snapshot_sha256: 4c6ef9e695f3ea6f55938eacec03af55c581d291aa28ebebf2804d0328de381b
  search_scope: Checked the local catalog digest and revalidated hashes for 4,966
    archived files and 1,464 other local objects from the earlier search, including
    ignored paths. The search included identifiers for all three papers. Also checked
    one large PDF and 68 files with failed PDF extraction. Unavailable objects and
    missing or incomplete text layers limit this result. No external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: What defines type II?
  outcome: supported
  summary: The additional component identifies a class within Lamassu. A separate
    study uses the same name. Neither the gene count nor the length family defines
    this class.
  target_ids:
  - traitmech:000572
  evidence_ids:
  - parent
  - criterion
  - origin
- assessment_id: children
  area: graph
  topic: Are all three direct children accounted for?
  outcome: supported
  summary: The current corpus contains exactly these three direct children. Before
    the parent was added, all three definitions included the component. The hierarchy
    change preserved those definitions.
  target_ids:
  - traitmech:000572
  evidence_ids:
  - criterion
  - paired
  - paired-link
  - hnh
  - hnh-link
  - smek
  - smek-link
- assessment_id: pair
  area: graph
  topic: Does one paired module change the class criterion?
  outcome: supported
  summary: The paired module shows why a fixed gene count would be misleading. The
    quotation identifies the pair. The parent link follows from the narrower definition
    and the published type II criterion.
  target_ids:
  - traitmech:000572
  evidence_ids:
  - paired
  - paired-link
  - criterion
- assessment_id: length
  area: scope
  topic: Does type II determine a length family?
  outcome: supported
  summary: HNH retains a second parent for the short family. That restriction comes
    from its own definition. SMEK has no corresponding length restriction in its current
    definition.
  target_ids:
  - traitmech:000572
  evidence_ids:
  - hnh
  - hnh-link
  - smek
  - smek-link
- assessment_id: sources
  area: evidence
  topic: Do five excerpts represent five independent studies?
  outcome: supported
  summary: The two class citations come from different papers. The paired-module text
    and both spreadsheet extracts belong to a third study. Each spreadsheet example
    illustrates a single computational assignment. The original articles and cells
    could not be rechecked locally.
  target_ids:
  - traitmech:000572
  evidence_ids:
  - criterion
  - origin
  - paired
  - hnh
  - smek
  - availability
- assessment_id: function
  area: scope
  topic: What activity is established by these links?
  outcome: unknown
  summary: The four links classify systems. Their presence establishes neither activity
    in a native host nor identical function across subclasses. The existing example
    remains a possession claim.
  target_ids:
  - traitmech:000572
  evidence_ids:
  - criterion
  - scope-change
  - availability
findings: []
actions: []
links:
- research/lamassu_type_ii_system-classification-sources-2026-12-26.json
- research/lamassu_type_ii_system-classification-research-2026-12-26.md
- history/records/lamassu_type_ii_system/2026-12-26T164307Z-codex-2e3d59.yaml
- history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
- history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
- history/records/lamassu_hydrolase_protease_system/2026-10-03T093020Z-codex-1612cf.yaml
- history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
- history/records/lamassu_smek_system/2026-10-03T111700Z-codex-09d3d1.yaml
- history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml
- history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
- history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml
limitations:
- The five excerpts match the original committed records. The three articles, Figure
  1A and the spreadsheet were unavailable for fresh local comparison.
- Type II membership follows from the definitions. The two dataset entries are computational
  illustrations from a single study. The graph cannot establish activity or assign
  a length family.
- The existing taxonomic example and source strain attribution were preserved without
  renewed taxonomic verification.
tags:
- microbiology
- classification
- genomics
```
