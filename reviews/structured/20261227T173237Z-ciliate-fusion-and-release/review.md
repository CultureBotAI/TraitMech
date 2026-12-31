# What drives rapid exocytosis through an open trichocyst?

- Review: 20261227T173237Z-ciliate-fusion-and-release
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T17:23:03Z
- Finished UTC: 2026-12-27T17:32:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Membrane fusion makes the trichocyst matrix accessible to the exterior. In wild type Paramecium caudatum the compact matrix stretches into a needle and drives rapid release. The comparison with retained material distinguishes access from discharge.

## Scope And Provenance

Review the additional physical graph, the laboratory species example, the change to the open discussion and preservation of the yeast graph.

Selection: The existing graph covered yeast. The same paper used for the ciliate comparison also reports positive wild type responses and expansion in isolated organelles.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b0166543e61e671d1ff3879f22d9e58fdca078b5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000637 | data/traits/physiology/exocytosis.yaml | maintained | exocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000637 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000637 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000637 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000637 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000637 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000637 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000637 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000637 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000637 | The UniProt audit reported no findings for 637 uses. |
| ground nodes | passed | True | traitmech:000637 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000637 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000637 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000637 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000637 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000637 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000637 | The open discussion distinguishes external access from outward release. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000637 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000637 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000637 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000637 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000637 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000637 | All 480 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000637 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000637 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000637 | All 975 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000637 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000637 | The trial passed. The validator rejected a missing reference, invalid driver type, missing ciliate example, protein node in the physical graph, broken causal path and invalid support value. |
| source check | passed | True | traitmech:000637 | Eleven passages matched their archived sources, including all seven new graph excerpts. The article and the indexed abstract describe one study. |
| rendered | passed | True | traitmech:000637 | Five nodes and four edges match their evidence in the new graph. The rendered yeast graph and all other 1,129 exported records are unchanged. |
| taxonomy | passed | True | traitmech:000637 | All 975 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000637 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000637 | All 153 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000637 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000637 | Both versions give the same 20 recommendations for pH and salinity traits. Only the exocytosis row changed. The two connected graphs represent independent routes. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which cells demonstrate exocytosis?

identity: supported. Targets: traitmech:000637.

The transmitted light images and release scores support wild type Paramecium caudatum. Only those cells serve as the ciliate example. The tnd1 cells retain condensed material.

### What does the fusion step establish?

graph: supported. Targets: traitmech:000637.

The trichocyst membrane joins the plasma membrane. The external marker then has access to condensed material. The membrane views in the mutant and the live comparison come from separate cells.

### What physically drives rapid expulsion?

graph: supported. Targets: traitmech:000637.

The isolated wild type matrix lengthens. The intact cell images show expelled needles. The comparison strain can open a pore yet fail to extend the material. Together these observations support expansion as the driver of this rapid route.

### Are binding and fusion independent measurements?

evidence: supported. Targets: traitmech:000637.

Table 1 uses external marker binding to infer membrane fusion. The number of cells in that table differs in meaning from the fraction of trichocysts released in Table 3. The paired scores establish a distinction between access and discharge.

### Which terms separate the membrane event from secretion?

grounding: supported. Targets: traitmech:000637.

Trichocyst identifies the compartment. Membrane fusion describes the bilayer merger. Exposure and expansion retain descriptive labels because neither the compartment nor the complete release event accurately denotes these intermediate observations.

### How broadly does the rapid route apply?

scope: supported. Targets: traitmech:000637.

The rapid mechanism covers a specific laboratory comparison. It leaves the slower response, the molecular defect and the source of the initial signal open. The yeast mechanism retains its own experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/exocytosis.yaml; Two routes for cargo release | supports | The new graph pairs the state of an open trichocyst with the change in shape that expels the matrix. An independent yeast graph retains its original protein evidence. |
| intact | DOI:10.1016/s0143-4160(98)90030-6; Page 351, Figures 1 to 4 and shared caption | supports | In the transmitted light rows, the authors mark expelled material with a lower case t in the wild type images. The false color images show a cortical signal in both groups. The authors caution that the bright stationary spots are unrelated to the changes they measured. Many trichocysts remain in the wild type cells. |
| fusion | DOI:10.1016/s0143-4160(98)90030-6; Page 352, Table 1 and Results | supports | Two wild type rows show both release and marker binding. A third shows neither. The three tnd1 rows show binding without release. Rows have distinct cell counts. The authors distinguish the long needles from shorter curved cilia. |
| score | DOI:10.1016/s0143-4160(98)90030-6; Page 353, Table 3 and notes | supports | The six pairs of suspension conditions each show fusion in both groups. Wild type discharge falls in two positive ranges. The fractions concern trichocysts. The tnd1 discharge score is zero throughout. The marker indicates access after membrane fusion. |
| access | DOI:10.1016/s0143-4160(98)90030-6; Page 354, Figures 6 and 7 | supports | The mutant series shows cortical material that still binds an external marker. In Figure 7c bright points mark retained tips. The wild type comparison lacks the corresponding retained tips. Absence of persistent labeling alone would be ambiguous without the direct observation of release. |
| continuity | DOI:10.1016/s0143-4160(98)90030-6; Page 356, Figure 9 | supports | The authors identify continuity in panels c and e of an untriggered mutant. These images support an accessible opening in cells that retain material. They are separate from the live wild type observations. |
| expansion | DOI:10.1016/s0143-4160(98)90030-6; Pages 355 and 357, Results and Figure 10 | supports | In the isolated organelle comparison, panel b shows wild type material extending into long needles and panel d shows the compact mutant form. This separates expansion of the matrix from movement of the cell. Release across the cell surface is observed in Figures 1 and 2. |
| slow | PMID:7684653; Knoll et al., indexed abstract | context_only | Slow extrusion followed by resealing under different conditions limits the rapid mechanism to its observed setting. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:5885, NCBITaxon:4932 and NCBITaxon:559292 | supports | The ciliate name resolves to Paramecium caudatum. The yeast reference strain is a descendant of the species used for the existing example. Neither a strain accession for the ciliate nor a field origin is inferred. |
| terms | obo:go/releases/2026-07-26/extensions/go-plus.ofn; GO:0055039, GO:0061025, GO:0099500, GO:0006906 and GO:0090174 | supports | The organelle and the bilayer merger have separate identifiers. The definition of vesicle fusion to plasma membrane includes cargo release. Exposure with retained material is a distinct state. |
| archive | research/exocytosis-trichocyst-sources-2026-12-27.json; Source objects and passage locators | supports | The primary PDF and the PubMed abstract share a DOI. The inventory records the passages for all four new edges and the separate check of the yeast protein identity. |
| prior | reviews/structured/20261215T203959Z-exocytosis-sec3-snare/review.yaml; Previous yeast secretion review | context_only | The earlier source review established a role for Sec3 and Sso2 in yeast. This review preserves that graph and its limitations. The trichocyst comparison adds an independent route. |

## Limits And Additional Notes

- The trichocyst experiment establishes a laboratory example. The collection history of the wild type stock and the precise molecular defect in tnd1 remain unresolved.
- The live cell, isolated organelle and electron microscopy observations come from different preparations. They establish neither the force generated nor the lifetime of an individual pore.
- The comparison by Knoll et al. comes from the indexed abstract. The cells and conditions cannot be assumed to match the wild type stock in Klauke et al.
- The retained yeast mechanism and its experimental limitations follow the previous review. Its graph, protein example and species example are unchanged.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T173237Z-ciliate-fusion-and-release
kind: record
repository: CultureBotAI/TraitMech
title: What drives rapid exocytosis through an open trichocyst?
started_at: '2026-12-27T17:23:03Z'
finished_at: '2026-12-27T17:32:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the proposed steps with the article tables
    and figures, checked negative cases and verified the unchanged yeast graph against
    the earlier revision.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Membrane fusion makes the trichocyst matrix accessible to the exterior. In
  wild type Paramecium caudatum the compact matrix stretches into a needle and drives
  rapid release. The comparison with retained material distinguishes access from discharge.
scope:
  description: Review the additional physical graph, the laboratory species example,
    the change to the open discussion and preservation of the yeast graph.
  selection: The existing graph covered yeast. The same paper used for the ciliate
    comparison also reports positive wild type responses and expansion in isolated
    organelles.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000637
  exclusions:
  - target: Fresh review of the yeast experiments
    reason: The yeast graph, example and protein evidence are unchanged. The earlier
      review covers those sources.
  - target: Separate discharge records
    reason: The related records inform the boundary of the added route and remain
      unchanged.
source:
  git_revision: b0166543e61e671d1ff3879f22d9e58fdca078b5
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
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: e335795e50fe18e0bc858d8ecf77d1ca341ed40d6ec505e50b3c36f5df0c2216
    role: context
  - path: app/discussions/data.js
    sha256: 8f36335d69d77994a688bd29d626da5c2e2d6ab0d0d08a788565e8652d1e1fa9
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
    sha256: f3845219f534249aec52eb4c6162bdcd2bcc13ae41a1541e5aa575d2398b9673
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: e0c6d858b8676566655b64c2a8b1ebcfdf69d8c7051c1ce46ab0a7550ef9a9d7
    role: target
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 383b287210445fa7e77db4d9d02770800b2d6b8dd8d08289663c362a0eb49597
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 7dfaf1a798036eb1e2c08972b9447937768fd57f4064e76d18f6a95873ce7140
    role: context
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 43d0d85f753adc9bd8e384ec838f328f42e9493431973506203b83e74ddc8280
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
  - path: history/records/exocytosis/2026-12-15T195729Z-codex-e05332.yaml
    sha256: 1c106f71de11f23b656a33e67e31d501eac0f62a92f5cba2e38110aca7eb29ce
    role: context
  - path: history/records/exocytosis/2026-12-27T172559Z-codex-5032e6.yaml
    sha256: 70e1e36f18a7e6349f16f000230db02171158e206002f0fe6b334b6b6be19896
    role: context
  - path: history/records/trichocyst_discharge/2026-10-08T160607Z-codex-c3f17a.yaml
    sha256: 6fbb1ef51c3a385f22fec96afa3f6ab3d8ce513e7053f2cf3419a4b32f59b588
    role: context
  - path: history/records/trichocyst_discharge/2026-12-16T075803Z-codex-dee983.yaml
    sha256: 9b5c14c87ab08d5fec0c8d04410616268f39aa331ae906f7d78edb9aa2c47ce9
    role: context
  - path: history/records/trichocyst_discharge/2026-12-27T045854Z-codex-0381f8.yaml
    sha256: 4cdfb59266ea8e69bf6bd0ffe3aa9b9a5983d5a1b7b76f77b692a6947b1ec28b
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
    sha256: c1a47ea1c25b11a35080e73d8eb6c43b95026e4e367c5dbcc7908d36b2aa31ca
    role: context
  - path: pages/category/ecology.html
    sha256: 05486b7022a0013b958f1f50687125119febdc6a26d23f6378c418eba5d5ce90
    role: context
  - path: pages/category/environment.html
    sha256: 2d05474ccbafe3aac4f5a32fb112c4b20205157b616680ee0a6a0c34ed885a94
    role: context
  - path: pages/category/genomics.html
    sha256: 82ad860d0adaad1bdf582004c152ef4213260eea1e384e47db8bf97a486a84f4
    role: context
  - path: pages/category/metabolism.html
    sha256: 6abd3aedaf6bdd42aa961d6c58c7c32107699f4e7ea232409af78e6491b03137
    role: context
  - path: pages/category/morphology.html
    sha256: b721301092eb98633681bdfc1a121a5e2efc041c6c8f2d173c248f9f41475c16
    role: context
  - path: pages/category/observation.html
    sha256: f864734bf10baf4f5a317079a913c7e7ee44dd4934ff7c6dba97136616a9fbf6
    role: context
  - path: pages/category/other.html
    sha256: 05f4fa88042b41265592acdf7b4b5310a111c0deeee5be92a58d00f1f8c8dad9
    role: context
  - path: pages/category/physiology.html
    sha256: aa050ee4aabd5b987e2b7a1e89460d5d376e2089884bd300f00e5431c81275f0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: ab398d6e47b9f7103f08ced0ee69c4d0c60da61bbfbb2a0ad50bdd0b3f559afc
    role: context
  - path: pages/category/upper.html
    sha256: 52cceb6420307cdf301e4d973f3dddd3b3445c008d722a8b8782b5ce74114688
    role: context
  - path: pages/data/traits.json
    sha256: 4fa95421475018fc103d4d9b19db8673aa411a6bdedfa7a7325d7df58393c40c
    role: context
  - path: pages/graph.html
    sha256: 847118d18d12e0dfc5b29a9008a6370e5c296347d2b968816fbe20609ca7dd3d
    role: context
  - path: pages/index.html
    sha256: d24b60249e0ca1532e2ead9da4b2d0cfc2d1e37483007ca29f4a146d8033d3aa
    role: context
  - path: pages/map.html
    sha256: 8cc9073c5a7be7b22353ab03769ddd20007e92369acdd9f771b205f8172b968a
    role: context
  - path: pages/sequence-map.html
    sha256: 733d28ad651cd8b583c6c35ffe92279e0ad05577d7f236ee1a61f6908034df62
    role: context
  - path: pages/traits/physiology/exocytosis.html
    sha256: cf9fd4fdfff5203861c5f3150130e8c0861e5ce2b23a7db1b233178bbebadd26
    role: context
  - path: pages/traits/physiology/trichocyst_discharge.html
    sha256: f53adecedc5883885a00cd5d3f05a8aded5df6da7af6a20e8153c3156483c582
    role: context
  - path: pages/umap.html
    sha256: f2c870b7fc140bbb3711a2854d962001aedd82b95618a7756ea6ffd5cec83af4
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2d16aff7eacdb91d44716456d193fa065e6850c3146bfa572cd549efe4f93402
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 46e23791f60b1c9f935caab56fd538206074598c4bc2693ca750769fe5c996a3
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 391a69992c912d19d9f3fc872a512b1966c7bcfea1783bf2c171e22676224e16
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9bbed35a719519821467962446b11fd51c284b86fb6be536afb03c437cd34ba2
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 446fe9482673515406b2e0aaf45f874caa092da2b8671aadd452dfce2b556b81
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/er_phagy-causal-sources-2026-12-14.json
    sha256: 1a9a5d81b13f0ca0babebc6dc7732dd3e5fba72173e6f184ac5c837074f52776
    role: context
  - path: research/exocytosis-causal-research-2026-12-15.md
    sha256: 319ab675aa9c07cd0831b7bbacac12d6896aabfd33bc3d938bf53083bd4de6fb
    role: context
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/exocytosis-trichocyst-research-2026-12-27.md
    sha256: 0608c83cf5ca712e7a8b1d7791194d488a4be66714300f5c0a202fb3092a8cca
    role: context
  - path: research/exocytosis-trichocyst-sources-2026-12-27.json
    sha256: 65e2171e5e3008433f2325cf45e0ffe47e256b26eb0b3a443c7074402dc526e2
    role: context
  - path: research/extracellular_membrane_vesicle_production-causal-sources-2026-12-13.json
    sha256: cae703f5fc60716c52b7dfdf97944f1a2e463ea382d2306611ac8783138aeebb
    role: context
  - path: research/gravikinesis-causal-sources-2026-12-16.json
    sha256: df348dc77eb0f864c939496006fb01302c0bcfb2bdbc65851925e0a94e50cffb
    role: context
  - path: research/haptocyst_discharge-access-sources-2026-12-27.json
    sha256: 7f363f0db7ab062a26a8f5810ceba5377e213c3fc9fda08a5d357e5d8d2a36bd
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
    sha256: d848dbf291413795036cf1fc361bcaf10bf36d985fbeeb7df8a136f75df1743b
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
    role: context
  - path: research/trichocyst_discharge-causal-research-2026-12-15.md
    sha256: bec363a3d24a12218a11215eab07f19f0211ca4cebb022df6e9cf1c3cc714487
    role: context
  - path: research/trichocyst_discharge-causal-sources-2026-12-15.json
    sha256: d6a56a1c3fe5aed3d8e1d49c7e0128063cbc21fb5756408d31ddb00c4176dbc6
    role: context
  - path: research/trichocyst_discharge-expansion-research-2026-12-27.md
    sha256: 949f85b3b876bf24307de39dab0e1d79ad01a1247d9ae253a3aed0ae9410e4f5
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261215T203959Z-exocytosis-sec3-snare/review.yaml
    sha256: 09d1a929b2334e1f760fa8a342da0d58320c9ec3d5562335086f45b90dc009e7
    role: context
  - path: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.md
    sha256: e03fbfa9793bb6dfc859efbe0559d92d298a825b8cb37a234bf9816a8c0a187a
    role: context
  - path: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.yaml
    sha256: aadc279a51aeca9c10c5dc63a95574629632ccef8d76ae9d5b2df70fed5f2131
    role: context
  - path: reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml
    sha256: f71801a1531793faf1c3b762d402884ae7f4c0b1a34729da932278af9017c018
    role: context
  - path: reviews/structured/20261227T171953Z-ephelota-external-material/review.yaml
    sha256: 38c2e7f43c66c7206c617516f329d7a7ac611551a4c63db2c3b489a42efdfd26
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_exocytosis_trait.py
    sha256: 37db3f74563302dd73d8445aa042f0421f43b3b7813dd71f2c6f8622b98ef5e2
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
    role: context
  - path: scripts/add_trichocyst_discharge_trait.py
    sha256: 90f90e8441bae24805e992012a2414c4e21dd0b8973c1011692b8a51681b213a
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_exocytosis_trait.py
    sha256: 4de4b7f54128ff3748aa81daf7e5209f81c777957dc767f727a99d1e0d2445d7
    role: context
  - path: tests/test_add_haptocyst_discharge_trait.py
    sha256: 735e222166e40c6dc37ba483be5b90043391aa8f69a52ee4414a50c75c0330c1
    role: context
  - path: tests/test_add_mucocyst_discharge_trait.py
    sha256: 2a472a1197715d1dfe90582bfcf84dd40576572ad473642704a47c9a6f32274a
    role: context
  - path: tests/test_add_trichocyst_discharge_trait.py
    sha256: 3c9c89a57afb27931acf05f460b60575430c4caf155304e6c2ab2e2991efbde7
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
  target_id: traitmech:000637
  path: data/traits/physiology/exocytosis.yaml
  label: exocytosis
  ownership_note: Check how a wild type ciliate releases cargo through a fusion pore.
    Keep the membrane transition separate from cargo expansion and preserve the existing
    yeast graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 637 uses.
  target_ids:
  - traitmech:000637
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The open discussion distinguishes external access from outward release.
    All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000637
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000637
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
  - traitmech:000637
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
  - traitmech:000637
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000637
  command: just validate data/traits/physiology/exocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000637
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 480 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000637
  command: uv run --offline pytest -q --tb=short tests/test_add_exocytosis_trait.py
    tests/test_add_trichocyst_discharge_trait.py tests/test_add_mucocyst_discharge_trait.py
    tests/test_add_haptocyst_discharge_trait.py tests/test_discussions_deep_links.py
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
  - traitmech:000637
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000637
  command: just validate-strict data/traits/physiology/exocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 975 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000637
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
  - traitmech:000637
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing reference, invalid driver
    type, missing ciliate example, protein node in the physical graph, broken causal
    path and invalid support value.
  target_ids:
  - traitmech:000637
  command: Validate a trial record and check six invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Eleven passages matched their archived sources, including all seven new
    graph excerpts. The article and the indexed abstract describe one study.
  target_ids:
  - traitmech:000637
  command: Compare the archived summaries, primary tables, figure panels and captions
    with the cited passages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Five nodes and four edges match their evidence in the new graph. The rendered
    yeast graph and all other 1,129 exported records are unchanged.
  target_ids:
  - traitmech:000637
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 975 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000637
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000637
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 153 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000637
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
  - traitmech:000637
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the exocytosis row changed. The two connected graphs represent independent
    routes. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000637
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/exocytosis.yaml
  locator: Two routes for cargo release
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The new graph pairs the state of an open trichocyst with the change in
    shape that expels the matrix. An independent yeast graph retains its original
    protein evidence.
  snapshot_sha256: e0c6d858b8676566655b64c2a8b1ebcfdf69d8c7051c1ce46ab0a7550ef9a9d7
- evidence_id: intact
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 351, Figures 1 to 4 and shared caption
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: In the transmitted light rows, the authors mark expelled material with
    a lower case t in the wild type images. The false color images show a cortical
    signal in both groups. The authors caution that the bright stationary spots are
    unrelated to the changes they measured. Many trichocysts remain in the wild type
    cells.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: fusion
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 352, Table 1 and Results
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: Two wild type rows show both release and marker binding. A third shows
    neither. The three tnd1 rows show binding without release. Rows have distinct
    cell counts. The authors distinguish the long needles from shorter curved cilia.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: score
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 353, Table 3 and notes
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The six pairs of suspension conditions each show fusion in both groups.
    Wild type discharge falls in two positive ranges. The fractions concern trichocysts.
    The tnd1 discharge score is zero throughout. The marker indicates access after
    membrane fusion.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: access
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 354, Figures 6 and 7
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The mutant series shows cortical material that still binds an external
    marker. In Figure 7c bright points mark retained tips. The wild type comparison
    lacks the corresponding retained tips. Absence of persistent labeling alone would
    be ambiguous without the direct observation of release.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: continuity
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 356, Figure 9
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The authors identify continuity in panels c and e of an untriggered mutant.
    These images support an accessible opening in cells that retain material. They
    are separate from the live wild type observations.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: expansion
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Pages 355 and 357, Results and Figure 10
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: In the isolated organelle comparison, panel b shows wild type material
    extending into long needles and panel d shows the compact mutant form. This separates
    expansion of the matrix from movement of the cell. Release across the cell surface
    is observed in Figures 1 and 2.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: slow
  kind: primary_source
  reference: PMID:7684653
  locator: Knoll et al., indexed abstract
  accessed_at: '2026-12-27T17:32:37Z'
  support: context_only
  summary: Slow extrusion followed by resealing under different conditions limits
    the rapid mechanism to its observed setting.
  snapshot_sha256: 1773e536b9661f1b7df754e923d13ad57b9053d566547065eb4289a6e874cc42
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:5885, NCBITaxon:4932 and NCBITaxon:559292
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The ciliate name resolves to Paramecium caudatum. The yeast reference strain
    is a descendant of the species used for the existing example. Neither a strain
    accession for the ciliate nor a field origin is inferred.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: terms
  kind: database
  reference: obo:go/releases/2026-07-26/extensions/go-plus.ofn
  locator: GO:0055039, GO:0061025, GO:0099500, GO:0006906 and GO:0090174
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The organelle and the bilayer merger have separate identifiers. The definition
    of vesicle fusion to plasma membrane includes cargo release. Exposure with retained
    material is a distinct state.
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
- evidence_id: archive
  kind: record_content
  reference: research/exocytosis-trichocyst-sources-2026-12-27.json
  locator: Source objects and passage locators
  accessed_at: '2026-12-27T17:32:37Z'
  support: supports
  summary: The primary PDF and the PubMed abstract share a DOI. The inventory records
    the passages for all four new edges and the separate check of the yeast protein
    identity.
  snapshot_sha256: 65e2171e5e3008433f2325cf45e0ffe47e256b26eb0b3a443c7074402dc526e2
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261215T203959Z-exocytosis-sec3-snare/review.yaml
  locator: Previous yeast secretion review
  accessed_at: '2026-12-27T17:32:37Z'
  support: context_only
  summary: The earlier source review established a role for Sec3 and Sso2 in yeast.
    This review preserves that graph and its limitations. The trichocyst comparison
    adds an independent route.
  snapshot_sha256: 09d1a929b2334e1f760fa8a342da0d58320c9ec3d5562335086f45b90dc009e7
assessments:
- assessment_id: example
  area: identity
  topic: Which cells demonstrate exocytosis?
  outcome: supported
  summary: The transmitted light images and release scores support wild type Paramecium
    caudatum. Only those cells serve as the ciliate example. The tnd1 cells retain
    condensed material.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - record
  - intact
  - score
  - taxonomy
- assessment_id: access
  area: graph
  topic: What does the fusion step establish?
  outcome: supported
  summary: The trichocyst membrane joins the plasma membrane. The external marker
    then has access to condensed material. The membrane views in the mutant and the
    live comparison come from separate cells.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - fusion
  - access
  - continuity
- assessment_id: force
  area: graph
  topic: What physically drives rapid expulsion?
  outcome: supported
  summary: The isolated wild type matrix lengthens. The intact cell images show expelled
    needles. The comparison strain can open a pore yet fail to extend the material.
    Together these observations support expansion as the driver of this rapid route.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - intact
  - score
  - access
  - expansion
- assessment_id: measures
  area: evidence
  topic: Are binding and fusion independent measurements?
  outcome: supported
  summary: Table 1 uses external marker binding to infer membrane fusion. The number
    of cells in that table differs in meaning from the fraction of trichocysts released
    in Table 3. The paired scores establish a distinction between access and discharge.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - fusion
  - score
  - archive
- assessment_id: terms
  area: grounding
  topic: Which terms separate the membrane event from secretion?
  outcome: supported
  summary: Trichocyst identifies the compartment. Membrane fusion describes the bilayer
    merger. Exposure and expansion retain descriptive labels because neither the compartment
    nor the complete release event accurately denotes these intermediate observations.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - record
  - terms
- assessment_id: scope
  area: scope
  topic: How broadly does the rapid route apply?
  outcome: supported
  summary: The rapid mechanism covers a specific laboratory comparison. It leaves
    the slower response, the molecular defect and the source of the initial signal
    open. The yeast mechanism retains its own experimental scope.
  target_ids:
  - traitmech:000637
  evidence_ids:
  - record
  - slow
  - taxonomy
  - prior
findings: []
actions: []
links:
- research/exocytosis-trichocyst-sources-2026-12-27.json
- research/exocytosis-trichocyst-research-2026-12-27.md
- history/records/exocytosis/2026-12-27T172559Z-codex-5032e6.yaml
- research/exocytosis-causal-sources-2026-12-15.json
- research/exocytosis-causal-research-2026-12-15.md
- research/trichocyst_discharge-expansion-sources-2026-12-27.json
- research/haptocyst_discharge-access-sources-2026-12-27.json
- data/traits/upper/phenotype.yaml
- data/traits/physiology/trichocyst_discharge.yaml
- data/traits/physiology/mucocyst_discharge.yaml
- data/traits/physiology/haptocyst_discharge.yaml
- reviews/structured/20261215T203959Z-exocytosis-sec3-snare/review.yaml
- reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml
- reviews/structured/20261227T171953Z-ephelota-external-material/review.yaml
limitations:
- The trichocyst experiment establishes a laboratory example. The collection history
  of the wild type stock and the precise molecular defect in tnd1 remain unresolved.
- The live cell, isolated organelle and electron microscopy observations come from
  different preparations. They establish neither the force generated nor the lifetime
  of an individual pore.
- The comparison by Knoll et al. comes from the indexed abstract. The cells and conditions
  cannot be assumed to match the wild type stock in Klauke et al.
- The retained yeast mechanism and its experimental limitations follow the previous
  review. Its graph, protein example and species example are unchanged.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- exocytosis
```
