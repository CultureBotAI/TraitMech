# Does the hemolysis class include absence?

- Review: 20261227T063729Z-hemolysis-class-hierarchy
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T06:29:34Z
- Finished UTC: 2026-12-27T06:37:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

METPO describes the ability to lyse red blood cells and cites the OMP term for presence. The new graph traces the positive child through hemolysis to phenotype. The local negative record keeps its existing parent. The conflicting source hierarchy and the separate question about biological cause remain open.

## Scope And Provenance

Review the meaning, class relationships, definition source and boundaries of the nonmechanistic graph for METPO:1005025.

Selection: The parent lacked a graph. The source lists both positive and negative children, while only the positive child retains that parent in TraitMech.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b787ca997b60e46a8b5324e29a3728d9b142d699.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1005025 | data/traits/other/hemolysis.yaml | maintained | hemolysis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1005025 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1005025 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1005025 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1005025 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1005025 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1005025 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1005025 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1005025 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1005025 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | METPO:1005025 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1005025 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1005025 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1005025 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1005025 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1005025 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1005025 | The index retains the original question with a narrower anchor and adds the separate parent question. |
| validate history | passed | True | METPO:1005025 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1005025 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1005025 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1005025 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1005025 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1005025 | All 387 focused tests passed. They cover deep links, discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1005025 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1005025 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1005025 | All 966 examples passed structural checks. Live taxon resolution was disabled. No example changed. |
| discussion and provenance tests | passed | True | METPO:1005025 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1005025 | The trial preserved the parent and original evidence. No unsupported graph, anchor or snippet change was introduced. |
| source check | passed | True | METPO:1005025 | Both subclass assertions matched the named OWL classes. The excerpts match two METPO definitions and four OMP definitions. OMP places presence, absence and an altered result under the general test. |
| rendered | passed | True | METPO:1005025 | Only this trait changed among 1,130 records in both data exports. The page shows two connected edges and their citations. One of the original 1,068 discussion rows changed its anchor. The new row links to the hierarchy question. |
| qc | passed | True | METPO:1005025 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1005025 | All 123 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1005025 | 39 tests passed. Two assertions expect zero recommendations to combine records and a dashboard message saying so. Both assertions also fail on the preceding revision. |
| priority comparison | passed | True | METPO:1005025 | Both versions have the same 20 recommendations for pH and salinity. The same assertions fail at lines 96 and 148. The only change in the priority table concerns the hemolysis class. |

## Scientific And Domain Assessments

### Does the class denote a capability or a general test?

identity: supported. Targets: METPO:1005025.

The METPO definition, related synonym and OMP definition source all support a positive meaning. OMP assigns a separate identifier to the general test.

### Which direct relationships are shared by both hierarchies?

graph: supported. Targets: METPO:1005025.

The positive child points to hemolysis, and hemolysis points to phenotype. The two explicit subclass statements support both graph edges. The graph makes no claim that one biological event causes another.

### Why leave the negative class outside the graph?

scope: supported. Targets: METPO:1005025.

The definition of the negative class conflicts with a parent that requires presence. The local negative record preserves its broader parent. The new discussion records both views and the decision that remains open.

### Which annotations support the terminology?

provenance: supported. Targets: METPO:1005025.

The definition and the synonym have distinct attributions. Neither is a formal equivalence. The obsolete identifier belongs to the replacement history.

### What does the example contribute?

evidence: supported. Targets: METPO:1005025.

The taxonomic check supports the retained identifier and label. The previous example citation was outside this review. The graph relies on the ontology assertions alone.

### Does the child have a narrower definition?

scope: unknown. Targets: METPO:1005025.

METPO states the hierarchy but gives no further criterion for separating the positive child from its parent. Both identifiers are preserved without asserting equivalence or introducing an unsupported distinction.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/other/hemolysis.yaml; Definition, synonym, parent, hierarchy graph and discussions | supports | The graph uses the positive class as its middle node. The existing question about the biological cause is now anchored there. A separate question tracks the parent conflict. |
| definition | https://w3id.org/metpo/1005025; METPO, 12 June 2026, class 1005025 and both annotation axioms | supports | The class describes an ability and has phenotype as its direct parent. The definition cites OMP:0005117. A separate axiom attributes the related synonym to MetaTraits. |
| child | https://w3id.org/metpo/1005026; METPO, 12 June 2026, class 1005026 and rdfs:subClassOf | supports | The source places the adjective under hemolysis. The two definitions describe the same ability in very similar terms. Neither source class asserts an equivalence between them. |
| conflict | https://w3id.org/metpo/1005027; METPO, 12 June 2026, class 1005027 and its immediate superclass | context_only | The source also puts the negative class below 1005025. Its own definition denies the ability required by that parent. This is a conflict in meaning. No formal inconsistency check is implied. |
| test | http://purl.obolibrary.org/obo/OMP_0000099; OMP, 25 March 2024, definition and the direct is_a links to term 0000099 | supports | The test asks whether the phenotype occurs. Presence, absence and an altered result are three separate children of this term. |
| presence | http://purl.obolibrary.org/obo/OMP_0005117; OMP definition, name and is_a relationship | supports | The term that METPO cites for the definition denotes presence. Its parent is the more general test. |
| comparison | http://purl.obolibrary.org/obo/OMP_0000206; OMP definition and direct parents of altered hemolysis test result | supports | An altered result compares an observation with a designated control. The class also falls under altered differential test result. This makes a general test broader than a simple assertion of presence. |
| absence | data/traits/other/non_hemolytic.yaml; Parent and open discussion non-hemolytic-parent-gap | context_only | The local negative record uses phenotype as its parent. Its discussion identifies the missing neutral parent and explains why the source hierarchy was not copied. |
| positive | data/traits/other/hemolytic.yaml; Parent, definition and classification graph | supports | The positive record retains 1005025 as its parent. Its own graph describes a particular reading. The parent graph only records the relationship between classes. |
| retired | https://w3id.org/metpo/1000155; Obsolescence marker and replacement annotation | context_only | The earlier identifier is deprecated and points to class 1005025. It provides no alternative parent. |
| example | NCBITaxon:1280; Archived NCBI Taxonomy, 12 July 2026, class label and deprecation status | context_only | The example identifier is active and its label matches. This confirms identity only. Neither subclass assertion uses this example as evidence. |

## Limits And Additional Notes

- Only the two subclass assertions shared by METPO and the current records are graphed. The ontology places the negative child under the positive class. The local negative record keeps its broader parent pending review.
- An attribution on a definition does not establish equivalence. No cross-ontology mapping was added.
- The citation for the original example was retained without a fresh reading. The archived taxonomy entry was checked for identity only. No biological cause was assigned.
- The optional priority suite retains two baseline failures concerning pH and salinity recommendations. The reviewed record is outside those families.
- Only local source snapshots were used. No live source verification was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T063729Z-hemolysis-class-hierarchy
kind: record
repository: CultureBotAI/TraitMech
title: Does the hemolysis class include absence?
started_at: '2026-12-27T06:29:34Z'
finished_at: '2026-12-27T06:37:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent who curated the record also parsed the OWL axioms
    and OBO terms, compared both local outcomes and checked the generated data and
    page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: METPO describes the ability to lyse red blood cells and cites the OMP term
  for presence. The new graph traces the positive child through hemolysis to phenotype.
  The local negative record keeps its existing parent. The conflicting source hierarchy
  and the separate question about biological cause remain open.
scope:
  description: Review the meaning, class relationships, definition source and boundaries
    of the nonmechanistic graph for METPO:1005025.
  selection: The parent lacked a graph. The source lists both positive and negative
    children, while only the positive child retains that parent in TraitMech.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1005025
  exclusions:
  - target: Reassessment of the original biological example and its cause
    reason: The two graph relationships are direct ontology assertions. The retained
      example citation was outside the review of those assertions.
  - target: Changing the source ontology and neighboring records
    reason: The negative parent decision remains open. No source release or other
      record was modified.
source:
  git_revision: b787ca997b60e46a8b5324e29a3728d9b142d699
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
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: b77a0cf8588aea4b4580ca37de0a1fe02e0ad58f1932c46e3280a0a44ef183dc
    role: context
  - path: app/dashboard/priority.json
    sha256: e388896b66001bf66e1bc04c3b4e56eb670455404ee7377566bf04090ee64030
    role: context
  - path: app/discussions/data.js
    sha256: ee57fd4790ca8e0a50561d2486236412a1a0fdc64bda2b7e186ea2f5acf3448d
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
    sha256: 92ca0b0d14f91f9964c005608153f487e8c945de59776cd4024b40032c41b4f9
    role: context
  - path: dashboard/index.html
    sha256: f541fb41655ee86da30bfc861e61ac07cdc3dcca55e0f784cb96d6b5ff5e7483
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/other/hemolysis.yaml
    sha256: 9b4a72880eaf6c8d135d038e0f73c692f2c29fdb7d482f92a2b8e85b84da93a1
    role: target
  - path: data/traits/other/hemolytic.yaml
    sha256: 36744ccff8403f20e27b0edc28d4b3183faf50af700bf580f1a7b5e464227f2e
    role: context
  - path: data/traits/other/non_hemolytic.yaml
    sha256: 7e431730f312289c9139b4768bf430aacdff359ad23a07eb1804d54f27638fcb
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
  - path: history/records/hemolysis/2026-09-11T060500Z-codex-9b81ce.yaml
    sha256: 3544cc556821ead8f5fc9866da4a13638ac5907ab995417d2f1c4009a33c9f47
    role: context
  - path: history/records/hemolysis/2026-12-27T063130Z-codex-e8b480.yaml
    sha256: 32f0783a2282fd659888669b2c2db1ec9c9cc44c467b3bc674d615c50764bee4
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
    sha256: 5e59f846ea23147f743eb3c1d1535f686117ca2479c65a2353b22ed931a1a3b5
    role: context
  - path: pages/category/ecology.html
    sha256: b18f8e2393f7abee28b83c5af10d9dc08628db4df0f4161f1660e73d9e14d0d0
    role: context
  - path: pages/category/environment.html
    sha256: b5882f66212745fd53ecc12f60da16d168badb4f25c06eb3b55b5448bcdc03cf
    role: context
  - path: pages/category/genomics.html
    sha256: dcc9225d95a001736f6af3c28f49d80037cdfadf6e3a0de80d006132cf6d3e80
    role: context
  - path: pages/category/metabolism.html
    sha256: dea8a004f078c76fec66eaeb8cdae91ed28eea67f2bb50027d8f37184ef2becb
    role: context
  - path: pages/category/morphology.html
    sha256: 4717f36ddb640ad4dd56de1c0fa79217a2472366f4ef199b2455451f7bb80267
    role: context
  - path: pages/category/observation.html
    sha256: 374fa42d3bf2a0f47db97bd835fa203d1315c76ecc88cd3de56e7a46eb111754
    role: context
  - path: pages/category/other.html
    sha256: 0486bb24010948cd485f9e044509f89ae5d5f5d470906e440b44e2ec46d43424
    role: context
  - path: pages/category/physiology.html
    sha256: e53b77cb78c35a3df22e2e5ace2736d8952ab9d0f1439f439e4d5ba74948f14b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: dad0b7c575525f5768d3919acb75e4530814d7d7aff413ff45c158ede8d837f9
    role: context
  - path: pages/category/upper.html
    sha256: 55d74bfcbe7228856618df8fbc8e18e6d157ca1356b22cb563c3306591b6e6e3
    role: context
  - path: pages/data/traits.json
    sha256: 69730eddeb12435f495e46ae2e09a49407f5db43354ef1d9859f93e2dcc2629f
    role: context
  - path: pages/graph.html
    sha256: 524f04df373738e9785ce1c3b50d747348490b8e869ce5e434201bfb211563e4
    role: context
  - path: pages/index.html
    sha256: b67fd5c570a29a752f0b25f1fc43855af167a1d5c10eacdca4062490829eb870
    role: context
  - path: pages/map.html
    sha256: f4260cf3685c9f83caa4378cc3b9f46476e176d92d85195483cc43341a941245
    role: context
  - path: pages/sequence-map.html
    sha256: 1bf5aa80a6b782029cf8c9954abe269d677cdbe616aaf6e48a23c843f0078bf8
    role: context
  - path: pages/traits/other/hemolysis.html
    sha256: fbbe0e696d19ac6a9e516dec54a0431f5403ffbc340d9337d55cb415f5930a7c
    role: context
  - path: pages/umap.html
    sha256: 8b7c8c2d859dd3ae0554d760a4a88c694648e82723d0c74fae8cbb09a268f607
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 59cf81f52785efe822bb7a1f650c5e4534005acf483d42b8b4720b592df19709
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6db5656d6ca0113cad01cc980f8ca71e0607c35e557aeda5a21da35b809b11d8
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/metpo_2026_06_12_release_delta.tsv
    sha256: afe858d2aa0ade08322c7808d5917ff370e069ba02c2642d483342db8e9323ac
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 26aa0db2461e5c6998c570d879cac581636c3dfd78694c512601a1a14465646b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/hemolysis-classification-research-2026-12-27.md
    sha256: 995acb00f99aa72bb7d395722aab673c76900607402afef32de0ac5c804f7873
    role: context
  - path: research/hemolysis-classification-sources-2026-12-27.json
    sha256: 7c14531b2fc6ec8f4dee8418d1a9a3623127439ffaa893f997aa273f744824d1
    role: context
  - path: research/hemolytic-positive-reading-research-2026-12-27.md
    sha256: dfcb15f1641cfd2e947b0f4b8b105246c93887f3d857f0712a173843267bd789
    role: context
  - path: research/hemolytic-positive-reading-sources-2026-12-27.json
    sha256: b7137d061298eb2f94b0a750ca36f046dd0ae690e46bccca1c6e09183de2c6e0
    role: context
  - path: research/non_hemolytic-observation-research-2026-12-26.md
    sha256: 7a8ba7d2394871809b028d8f863b2ce65076fb340f74eab7396df6bc80389be8
    role: context
  - path: research/non_hemolytic-observation-sources-2026-12-26.json
    sha256: 237dbadba0a70b0d70306297db072803ef88a83d799ad24620adccaf4a2fb2a4
    role: context
  - path: reviews/structured/20261226T155238Z-gamma-reading-and-type-strain/review.md
    sha256: 6e125955a37912c3a46c75ba1662cdd7e7b962ce85ce9b06791eb794edd053a5
    role: context
  - path: reviews/structured/20261226T155238Z-gamma-reading-and-type-strain/review.yaml
    sha256: ab5b374921c9345e47a3e67ee741e4ac4495573ada42916f7213b8b7110a7515
    role: context
  - path: reviews/structured/20261227T062607Z-positive-hemolytic-reading/review.md
    sha256: bb06bbe59f2027972bf07d134e668f920f5a43d44bebb3ba9ddc2caf5b776b0d
    role: context
  - path: reviews/structured/20261227T062607Z-positive-hemolytic-reading/review.yaml
    sha256: a99622db9761c02c20fcdd6c532b41d61e6138d310c30a9e83974e058ccb6ae2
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/enrich_hemolysis_trait.py
    sha256: a5e8d7f6a5279e9e3004c5a51ff8057c8058ef3a5c71dcee88b65c51980f6ce1
    role: context
  - path: scripts/enrich_hemolytic_trait.py
    sha256: 2844959e1586812f04e56bf487baca1e68e5668093752122d5bb4ad1ab91f87b
    role: context
  - path: scripts/enrich_non_hemolytic_trait.py
    sha256: 6e6905ec7a3f478f05b596e088ae0ac68cc8199fa30cc18f28dfba7b0eff0c63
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  target_id: METPO:1005025
  path: data/traits/other/hemolysis.yaml
  label: hemolysis
  ownership_note: Adjudicate the position and polarity of the parent in the phenotype
    hierarchy. Compare the asserted class relationships to the definition source and
    to both local outcome records.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - METPO:1005025
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index retains the original question with a narrower anchor and adds
    the separate parent question.
  target_ids:
  - METPO:1005025
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005025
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
  - METPO:1005025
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
  - METPO:1005025
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1005025
  command: just validate data/traits/other/hemolysis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1005025
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover deep links, discussion anchors,
    snippets, guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1005025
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
  - METPO:1005025
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1005025
  command: just validate-strict data/traits/other/hemolysis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 966 examples passed structural checks. Live taxon resolution was disabled.
    No example changed.
  target_ids:
  - METPO:1005025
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
  - METPO:1005025
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial preserved the parent and original evidence. No unsupported graph,
    anchor or snippet change was introduced.
  target_ids:
  - METPO:1005025
  command: Guarded trial write and evidence audit
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both subclass assertions matched the named OWL classes. The excerpts match
    two METPO definitions and four OMP definitions. OMP places presence, absence and
    an altered result under the general test.
  target_ids:
  - METPO:1005025
  command: Parse the two ontology releases and compare all six excerpts and two direct
    subclass assertions
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only this trait changed among 1,130 records in both data exports. The page
    shows two connected edges and their citations. One of the original 1,068 discussion
    rows changed its anchor. The new row links to the hierarchy question.
  target_ids:
  - METPO:1005025
  command: Compare the generated page, discussion index, trait data and priority outputs
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1005025
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 123 recorded inputs match the local source commit.
  target_ids:
  - METPO:1005025
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. Two assertions expect zero recommendations to combine
    records and a dashboard message saying so. Both assertions also fail on the preceding
    revision.
  target_ids:
  - METPO:1005025
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-comparison
  name: priority comparison
  status: passed
  required: true
  summary: Both versions have the same 20 recommendations for pH and salinity. The
    same assertions fail at lines 96 and 148. The only change in the priority table
    concerns the hemolysis class.
  target_ids:
  - METPO:1005025
  command: Recompute both priority tables from the Git baseline and revised corpus
    and compare the two failed assertions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/other/hemolysis.yaml
  locator: Definition, synonym, parent, hierarchy graph and discussions
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: The graph uses the positive class as its middle node. The existing question
    about the biological cause is now anchored there. A separate question tracks the
    parent conflict.
  snapshot_sha256: 9b4a72880eaf6c8d135d038e0f73c692f2c29fdb7d482f92a2b8e85b84da93a1
- evidence_id: definition
  kind: authority
  reference: https://w3id.org/metpo/1005025
  locator: METPO, 12 June 2026, class 1005025 and both annotation axioms
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: The class describes an ability and has phenotype as its direct parent.
    The definition cites OMP:0005117. A separate axiom attributes the related synonym
    to MetaTraits.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: child
  kind: authority
  reference: https://w3id.org/metpo/1005026
  locator: METPO, 12 June 2026, class 1005026 and rdfs:subClassOf
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: The source places the adjective under hemolysis. The two definitions describe
    the same ability in very similar terms. Neither source class asserts an equivalence
    between them.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: conflict
  kind: authority
  reference: https://w3id.org/metpo/1005027
  locator: METPO, 12 June 2026, class 1005027 and its immediate superclass
  accessed_at: '2026-12-27T06:37:29Z'
  support: context_only
  summary: The source also puts the negative class below 1005025. Its own definition
    denies the ability required by that parent. This is a conflict in meaning. No
    formal inconsistency check is implied.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: test
  kind: authority
  reference: http://purl.obolibrary.org/obo/OMP_0000099
  locator: OMP, 25 March 2024, definition and the direct is_a links to term 0000099
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: The test asks whether the phenotype occurs. Presence, absence and an altered
    result are three separate children of this term.
  snapshot_sha256: d31f1a993c392ef038278b1f3ed98689d32e0c7b67db8591a238e7a927997061
- evidence_id: presence
  kind: authority
  reference: http://purl.obolibrary.org/obo/OMP_0005117
  locator: OMP definition, name and is_a relationship
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: The term that METPO cites for the definition denotes presence. Its parent
    is the more general test.
  snapshot_sha256: d31f1a993c392ef038278b1f3ed98689d32e0c7b67db8591a238e7a927997061
- evidence_id: comparison
  kind: authority
  reference: http://purl.obolibrary.org/obo/OMP_0000206
  locator: OMP definition and direct parents of altered hemolysis test result
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: An altered result compares an observation with a designated control. The
    class also falls under altered differential test result. This makes a general
    test broader than a simple assertion of presence.
  snapshot_sha256: d31f1a993c392ef038278b1f3ed98689d32e0c7b67db8591a238e7a927997061
- evidence_id: absence
  kind: record_content
  reference: data/traits/other/non_hemolytic.yaml
  locator: Parent and open discussion non-hemolytic-parent-gap
  accessed_at: '2026-12-27T06:37:29Z'
  support: context_only
  summary: The local negative record uses phenotype as its parent. Its discussion
    identifies the missing neutral parent and explains why the source hierarchy was
    not copied.
  snapshot_sha256: 7e431730f312289c9139b4768bf430aacdff359ad23a07eb1804d54f27638fcb
- evidence_id: positive
  kind: record_content
  reference: data/traits/other/hemolytic.yaml
  locator: Parent, definition and classification graph
  accessed_at: '2026-12-27T06:37:29Z'
  support: supports
  summary: The positive record retains 1005025 as its parent. Its own graph describes
    a particular reading. The parent graph only records the relationship between classes.
  snapshot_sha256: 36744ccff8403f20e27b0edc28d4b3183faf50af700bf580f1a7b5e464227f2e
- evidence_id: retired
  kind: authority
  reference: https://w3id.org/metpo/1000155
  locator: Obsolescence marker and replacement annotation
  accessed_at: '2026-12-27T06:37:29Z'
  support: context_only
  summary: The earlier identifier is deprecated and points to class 1005025. It provides
    no alternative parent.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: example
  kind: authority
  reference: NCBITaxon:1280
  locator: Archived NCBI Taxonomy, 12 July 2026, class label and deprecation status
  accessed_at: '2026-12-27T06:37:29Z'
  support: context_only
  summary: The example identifier is active and its label matches. This confirms identity
    only. Neither subclass assertion uses this example as evidence.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
assessments:
- assessment_id: meaning
  area: identity
  topic: Does the class denote a capability or a general test?
  outcome: supported
  summary: The METPO definition, related synonym and OMP definition source all support
    a positive meaning. OMP assigns a separate identifier to the general test.
  target_ids:
  - METPO:1005025
  evidence_ids:
  - record
  - definition
  - presence
  - test
- assessment_id: edges
  area: graph
  topic: Which direct relationships are shared by both hierarchies?
  outcome: supported
  summary: The positive child points to hemolysis, and hemolysis points to phenotype.
    The two explicit subclass statements support both graph edges. The graph makes
    no claim that one biological event causes another.
  target_ids:
  - METPO:1005025
  evidence_ids:
  - definition
  - child
  - record
  - positive
- assessment_id: absence-scope
  area: scope
  topic: Why leave the negative class outside the graph?
  outcome: supported
  summary: The definition of the negative class conflicts with a parent that requires
    presence. The local negative record preserves its broader parent. The new discussion
    records both views and the decision that remains open.
  target_ids:
  - METPO:1005025
  evidence_ids:
  - conflict
  - test
  - absence
  - comparison
- assessment_id: attribution
  area: provenance
  topic: Which annotations support the terminology?
  outcome: supported
  summary: The definition and the synonym have distinct attributions. Neither is a
    formal equivalence. The obsolete identifier belongs to the replacement history.
  target_ids:
  - METPO:1005025
  evidence_ids:
  - definition
  - retired
  - presence
- assessment_id: limits
  area: evidence
  topic: What does the example contribute?
  outcome: supported
  summary: The taxonomic check supports the retained identifier and label. The previous
    example citation was outside this review. The graph relies on the ontology assertions
    alone.
  target_ids:
  - METPO:1005025
  evidence_ids:
  - example
  - definition
  - child
- assessment_id: boundary
  area: scope
  topic: Does the child have a narrower definition?
  outcome: unknown
  summary: METPO states the hierarchy but gives no further criterion for separating
    the positive child from its parent. Both identifiers are preserved without asserting
    equivalence or introducing an unsupported distinction.
  target_ids:
  - METPO:1005025
  evidence_ids:
  - definition
  - child
  - positive
findings: []
actions: []
links:
- research/hemolysis-classification-sources-2026-12-27.json
- research/hemolysis-classification-research-2026-12-27.md
- history/records/hemolysis/2026-12-27T063130Z-codex-e8b480.yaml
- data/traits/other/hemolytic.yaml
- data/traits/other/non_hemolytic.yaml
- data/traits/upper/phenotype.yaml
- research/hemolytic-positive-reading-sources-2026-12-27.json
- research/filamentous_colony-causal-sources-2026-12-13.json
limitations:
- Only the two subclass assertions shared by METPO and the current records are graphed.
  The ontology places the negative child under the positive class. The local negative
  record keeps its broader parent pending review.
- An attribution on a definition does not establish equivalence. No cross-ontology
  mapping was added.
- The citation for the original example was retained without a fresh reading. The
  archived taxonomy entry was checked for identity only. No biological cause was assigned.
- The optional priority suite retains two baseline failures concerning pH and salinity
  recommendations. The reviewed record is outside those families.
- Only local source snapshots were used. No live source verification was performed.
tags:
- microbiology
- classification
- ontology
```
