# How do bacterial and archaeal structures produce movement?

- Review: 20261227T144100Z-motility-overview
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T14:25:27Z
- Finished UTC: 2026-12-27T14:41:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 15 edges in the motility overview now carry evidence that distinguishes a structure or control from the movement it affects. The revised process identity resolves the twitching type conflict. The separate algal graph and canonical examples remain intact.

## Scope And Provenance

Review the bacterial and archaeal motility overview, the controls on movement and the connection to the parent phenotype.

Selection: The earlier review identified six missing excerpts and a conflict between a twitching process and a trait.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base efd056583fbb369e41119405ae3838419907840a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000701 | data/traits/morphology/motility.yaml | maintained | motility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000701 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000701 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000701 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000701 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | METPO:1000701 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000701 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000701 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000701 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000701 | The regenerated discussion data are unchanged. |
| validate history | passed | True | METPO:1000701 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000701 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000701 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000701 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000701 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000701 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000701 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000701 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000701 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000701 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000701 | The validator rejected a missing edge reference, an invalid support code and an invalid node type. The candidate passed the guarded writer and the graph, predicate, snippet and anchor checks. |
| source check | passed | True | METPO:1000701 | All 18 excerpts match their sources. Hashes of both dissertation page renderings reproduced. The two abstracts in one archive object match distinct PMIDs and DOIs. |
| rendered | passed | True | METPO:1000701 | The local HTML renders the same 16 nodes, 15 edges and 18 evidence entries as the overview. The separate algal graph is unchanged. Only the motility record changed in the export. Its node and edge totals changed in the priority table. |
| taxonomy | passed | True | METPO:1000701 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | METPO:1000701 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000701 | All 134 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000701 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000701 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. Only the motility node and edge counts changed. Both failures occurred on the same lines in both revisions. |

## Scientific And Domain Assessments

### What does the common endpoint mean?

identity: supported. Targets: METPO:1000701.

The trait describes the capacity for self-propelled movement. The four branches describe alternative ways to exercise it in different organisms. No cell is assumed to combine all the systems.

### What connects energy, direction and forward movement?

graph: supported. Targets: METPO:1000701.

Proton motive force supplies the E. coli motor. Rotation of a bundle propels the cell. The switch influences direction. Retaining separate links avoids treating chemotaxis as the energy source.

### How general is inhibition by c-di-GMP?

evidence: supported. Targets: METPO:1000701.

The indexed studies agree on reduced motility through YcgR. They describe different interacting proteins. This supports a limited effect on flagellar swimming and leaves the exact combination of contacts open.

### Which events explain displacement during twitching?

graph: supported. Targets: METPO:1000701.

A pilus extends, attaches and shortens. The cell can move during shortening. Distinguishing these events avoids equating one displacement with the spread of a whole colony. The broad GO process includes the narrower twitching example.

### What connects an adhesin to whole-cell movement?

graph: supported. Targets: METPO:1000701.

The observed position of the cell changed relative to an apparent SprB contact. This supports the adhesin-mediated example. The mixed Gld and Spr system has no single family assignment here.

### How should the historical flagellar description be read?

nomenclature: supported. Targets: METPO:1000701.

In H. salinarum the appendage is an archaellum. The first three panels and the counts of swimming cells support propulsion. The two detached structures cannot establish swimming, and the counts alone cannot establish a time budget.

### What remains outside the comparison?

scope: supported. Targets: METPO:1000701.

The algal evidence still supports the inner arm contribution to propulsion. The earlier waveform and speed measurements cannot by themselves quantify how a particular change in stroke shape alters speed. The overview stays separate from this lineage-specific mechanism.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/motility.yaml; Both causal graphs and the canonical examples | supports | The overview separates four modes of movement. The algal graph retains its dynein example. The taxonomy comparison found no changes in canonical examples. |
| earlier | reviews/structured/20261226T102033Z-algal-swimming-inner-arm/review.yaml; Previous graph assessment and limitations | context_only | The earlier review concentrated on the algal inner arm and left the bacterial and archaeal overview for a separate check. |
| inventory | research/motility-overview-sources-2026-12-27.json; Source hashes, evidence occurrences and ontology terms | supports | The 18 field locators cover 15 edges. The two abstracts have separate publication identifiers but share a single archived response. |
| gabel2003 | DOI:10.1073/pnas.1533395100; Abstract | supports | The speed of proton-driven E. coli motors follows the proton motive force at both high and low loads. |
| darnton2007 | DOI:10.1128/JB.01501-06; Abstract | supports | The study measures bundle rotation and swimming speed in the same system. Rotation of a flagellar bundle can propel a run. |
| sarkar2010 | DOI:10.1073/pnas.1000935107; Abstract | supports | Direction changes depend on the flagellar switch. The study places this effect in the context of E. coli chemotaxis. |
| paul | DOI:10.1016/j.molcel.2010.03.001; Abstract (PMID 20346719) | supports | The authors describe YcgR-dependent inhibition and contacts with proteins in the switch complex. Only the indexed abstract was used. |
| boehm | DOI:10.1016/j.cell.2010.01.018; Abstract (PMID 20303158) | supports | The E. coli abstract describes contact with MotA and reduced motor output. This supports an effect on speed. |
| ohara2024 | DOI:10.1128/msphere.00390-24; Abstract | supports | The definition links twitching to type IV pili. The paper also describes colony expansion as a readout. |
| roberge2024 | DOI:10.1128/jb.00359-24; Introduction, paragraph on filament assembly | supports | The review distinguishes extension driven by PilB from shortening driven by PilT in type IVa systems. |
| bertrand2010 | DOI:10.1128/JB.01390-09; Abstract / Introduction | supports | The authors distinguish extension and retraction and describe how attachment connects those steps in the twitching cycle. |
| tala2019 | DOI:10.1038/s41564-019-0378-9; Abstract / Results, Figure 3e | supports | The authors distinguish tension from displacement. Similar motion per retraction was compatible with a difference in colony spread. |
| nakane2013 | DOI:10.1073/pnas.1219753110; Abstract | supports | In F. johnsoniae, cells translated and rotated relative to apparent contacts made by SprB. |
| staudinger | DOI:10.5282/edoc.9276; Results, printed p. 96, Table 3.10 (PDF p. 110) / Results, Figure 3.6A–C, printed p. 58 (PDF p. 72) | supports | The three images of cells came from swimming videos. The table records 455 clockwise and 405 counterclockwise observations for the wild type. Dual bundles complicate the inference of direction. The study calls the archaeal structures flagella. |
| terms | Gene Ontology release 2026-07-26; GO:0043107, GO:0044096, GO:0071977, GO:0071980, GO:0097589, GO:0097590, GO:0120100 and GO:1902021 | supports | GO treats twitching as a narrower synonym of type IV pilus-dependent motility. It distinguishes an archaellum from the movement it enables and describes adhesin-mediated gliding separately. |
| pilb | InterPro:IPR013374; InterPro metadata, entry name, accession and type | supports | The family identifies the PilB assembly ATPase. The archive does not warrant a strain-specific accession for this overview. |
| messenger | ChEBI release 254; CHEBI:49537 | supports | The preferred label c-di-GMP matches the messenger used in the two indexed abstracts. |
| states | mappings/node_grounding.tsv; Proton motive force, STATE | supports | The proposed METPO:1007500 entry represents a gradient. It is absent from the pinned release used for the lexical check. |
| twitch | data/traits/morphology/twitching_motility.yaml; Trait identity and causal process | supports | The motility process has a GO identifier. A separate trait node carries the identity of the capacity for twitching. |
| relations | mappings/predicate_grounding.tsv; Mappings for powers, enables, regulates, inhibits, contributes to and confers | supports | The mappings distinguish energetic input to a motor, the process a structure enables and the phenotype that movement confers. Powers and confers carry proposal identifiers. |
| report | reports/graph_protein_taxon_coverage.tsv; Both rows for METPO:1000701 | supports | The overview has three grounded protein or complex nodes and two reviewed labels. The independent algal graph passes with a taxon-matched example. |

## Limits And Additional Notes

- The branches describe different organisms and conditions.
- The cyclic di-GMP comparison used two indexed abstracts.
- Projections of the swimming bundle can make the assignment of direction ambiguous.
- The separate algal study does not establish a quantitative relation between waveform and speed.
- The lexical audit lacks a direct InterPro source and the pinned ontology lacks the proposed proton motive force identifier.
- Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T144100Z-motility-overview
kind: record
repository: CultureBotAI/TraitMech
title: How do bacterial and archaeal structures produce movement?
started_at: '2026-12-27T14:25:27Z'
finished_at: '2026-12-27T14:41:00Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared each revised edge with the archived source,
    checked the two dissertation pages visually and compared the rendered overview
    with the record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All 15 edges in the motility overview now carry evidence that distinguishes
  a structure or control from the movement it affects. The revised process identity
  resolves the twitching type conflict. The separate algal graph and canonical examples
  remain intact.
scope:
  description: Review the bacterial and archaeal motility overview, the controls on
    movement and the connection to the parent phenotype.
  selection: The earlier review identified six missing excerpts and a conflict between
    a twitching process and a trait.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000701
  exclusions:
  - target: A fresh review of the algal experiments and a complete survey of motility
      systems
    reason: The previous review addresses the algal graph. The archive check here
      concerns the distinct mechanisms represented in the overview.
source:
  git_revision: efd056583fbb369e41119405ae3838419907840a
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
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: 00f74fe77a65b0552b8b33881540d4993480977869dbec1d3a63c30e56063731
    role: context
  - path: app/discussions/data.js
    sha256: dae8d8ba75eb02c5620d164d677d28018957f7ba5220d899019d43c12e8a07a8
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
    sha256: 69e9354395873b3555ab34d3bc2b986b6bbe2800fe3d8cce98dbf3a315cf2ca6
    role: context
  - path: data/traits/morphology/motile.yaml
    sha256: 30a0170e8c345d8cff5af44132079765d6b1315a8529a0c8113ce6b996b14c0a
    role: context
  - path: data/traits/morphology/motility.yaml
    sha256: b4e0cee8f5683f3221f21abb46aa728933323c57ada74121a346f500ccbc5692
    role: target
  - path: data/traits/morphology/swimming_motility.yaml
    sha256: 9c18275bc484797071c332d273b5ca67f5691e0cf8b873f260bac51fc85cac50
    role: context
  - path: data/traits/morphology/twitching_motility.yaml
    sha256: 2f05f72c1d5cf4456cd99d595b5174bfd96f29e53c636333c63a883dc369be65
    role: context
  - path: data/traits/physiology/gravitaxis.yaml
    sha256: ff19ad3baa656304bf730eeabf64c90f198e7e17938b7bbd2da9de03ba118198
    role: context
  - path: data/traits/physiology/viscotaxis.yaml
    sha256: c4c43c7199bd098ed1fc2f0845521a24d735a7b538569d1b37d9fb5047effb08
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
  - path: history/records/motility/2026-12-26T101439Z-codex-081a4d.yaml
    sha256: 7c7f4503ecfa9a46112441816c269cbf4258ccc180d94fa982104c45a3c92005
    role: context
  - path: history/records/motility/2026-12-27T143419Z-codex-f42369.yaml
    sha256: dc4e28c8a5455b8c4e25ed1a5091a916c97fd86f08fbcaf7a49b1fbd7ccd613d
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
    sha256: 19c36ffbf4f07b0d85ce27b9383bde24485300e79151d6e700c4097a38867347
    role: context
  - path: pages/category/ecology.html
    sha256: f20620775abca4a7b7cbb8aaabb81b56c0aacecc3a9f0cbbbc4fbdea7fa9c04b
    role: context
  - path: pages/category/environment.html
    sha256: 7d4ae6ff8f208044d1443115fa66d9421ef6d388496f6da7b18930bdc4f65644
    role: context
  - path: pages/category/genomics.html
    sha256: d4410c31701e4761a3a7e1e5f36d40211715a7901d2043bbc605c2f14583ac0b
    role: context
  - path: pages/category/metabolism.html
    sha256: 6c6695b97908715ef4ecfa34256db296a320a606d3a4f9503b3d5ff80256f66a
    role: context
  - path: pages/category/morphology.html
    sha256: 4a4fb1ded8d5f72bf0f21211dac60257b8dcd68e90e088ae271f8514af1d0579
    role: context
  - path: pages/category/observation.html
    sha256: 188f80516ace054046162d3a6f104771b5a847b518ad7e48998d65b542286db1
    role: context
  - path: pages/category/other.html
    sha256: e16fb37ea8454eef40e7bbd692e9a171a001c26dcf108d967f476ebc25350e2a
    role: context
  - path: pages/category/physiology.html
    sha256: dbd174f2437ca81f253bada0d759b49cbd492f33ed8db07aff7e8b0baa625441
    role: context
  - path: pages/category/quantitative_property.html
    sha256: daed6fb5bc5f3b4545541ba5b86508a983950a6ae0223b4822462683a9b77ec8
    role: context
  - path: pages/category/upper.html
    sha256: 77db09eb8921c8b6cfecc356897d8728d8b88518ebea0b18ad888e2e1281145c
    role: context
  - path: pages/data/traits.json
    sha256: 3067e4d7ac5ca906d0f74ead1aad214372569fe7032366d243ff062bea58b1e2
    role: context
  - path: pages/graph.html
    sha256: 09f45a4f1a4336e04814895205bbeb6dc808b3b300024471cf5b29214c527e31
    role: context
  - path: pages/index.html
    sha256: ddf5588045911963708905770030999e87767e57d91be9827c849b21f2be0552
    role: context
  - path: pages/map.html
    sha256: cbc5b666f2e8e452937071e9197ce072a20122131c18b42245ffb05cefa1718f
    role: context
  - path: pages/sequence-map.html
    sha256: b2a9fde221ba1b5bb91aeda8598cf181e46c1b4fa922a69624190697f368d56e
    role: context
  - path: pages/traits/morphology/motility.html
    sha256: 4ec3065126cfa146043dd6e7969e3fe7ccac67a1c83bc0edbef65d21542a5c53
    role: context
  - path: pages/umap.html
    sha256: 8b6113b8119958ad78a7e31b6a431950c2a4ed7d855e7090355dd5789ba1a9b5
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 59f875d55b9b8ebc391ddfecba17083b1d17aaf6286fb68e8ac5bc081ad5e725
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6935ef3ed283a8cdd794afde4ab68485146687cf04d2e88ab737712f7a87662c
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1b7932183e55ce4f4301953b1eb84f1f9af70bb5b3b812271f194f31731d94e8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/gravitaxis-causal-research-2026-12-16.md
    sha256: ee44816809abf7b7ca3a6e2028b063d80174da8f4bddf4e36a40e51d4688bc2f
    role: context
  - path: research/gravitaxis-causal-research-2026-12-20.md
    sha256: e6c16abbb3e2b851fe707a0bf5f2449faaa29fc8e6ddfc858a414597bfaee424
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-20.json
    sha256: 5b91c8b42227509dc89e4eb6ce65d1ba16db770d6b5e74d024e1e12ac4d00be6
    role: context
  - path: research/motile-causal-curation-2026-12-10.md
    sha256: 9e90ad17902760deaf25021423800af3a850162130ddd3a0a5d8f5cc3a8b4e56
    role: context
  - path: research/motile-causal-sources-2026-12-10.json
    sha256: 0dcc4ebd25ca2da7eabf10c6db502255e39bfeb6d1694560aa8e727dcc74d270
    role: context
  - path: research/motility-causal-research-2026-12-26.md
    sha256: be3481ef0930c5d370f120a025579bef9c1d823d8b5330815f40ace60b7002db
    role: context
  - path: research/motility-causal-sources-2026-12-26.json
    sha256: 524a53d2d0756fe3b17b2bf0770bf32fbe3f3818b4437d1e1202d2c01fb86815
    role: context
  - path: research/motility-overview-research-2026-12-27.md
    sha256: 82236824ef0750eeef61da35c8dac8156877a14ea2add3edb9b9086401f2141a
    role: context
  - path: research/motility-overview-sources-2026-12-27.json
    sha256: 7dc3c678626e45f18860ce90e4f4d73603f54dae4f221206634d60386e7c3144
    role: context
  - path: research/photokinesis-causal-sources-2026-12-12.json
    sha256: a6fa8bf1cd5f18f7f973dd93a4739aaab9d16c9ae8e06d8a39b0c1548c17b8cd
    role: context
  - path: research/pilus-and-twitching-causal-sources-2026-12-10.json
    sha256: 73c1afd4cd0b17015790cf89ce27a59ff95dc4027d9b58c6f851f09ef53e7b12
    role: context
  - path: research/swimming-causal-sources-2026-12-10.json
    sha256: 4a4cbbe825d919d2bb9b587283a11e4127d28e910c0dff1d11305f30f7532e67
    role: context
  - path: research/traits/morphology/motility-deep-research-falcon.md
    sha256: e0081bd216a228f3729811a7d3af0eb13c5c62eb33b889980221e366fd289fbb
    role: context
  - path: research/twitching-causal-curation-2026-12-10.md
    sha256: c5145f056692b8a6c3761a2a1e34edcfc798c09604a3e0ccef2c794e6934812c
    role: context
  - path: research/viscotaxis-causal-research-2026-12-16.md
    sha256: 06a3f85049c40ecdb8361f594a817825a793cc213062fd72bbd88f377d2bc0e0
    role: context
  - path: research/viscotaxis-causal-sources-2026-12-16.json
    sha256: a827cc5f3ac1d73378a22f582824286637f9a2ecdf603e98d5f43989da7c9b98
    role: context
  - path: reviews/structured/20261226T102033Z-algal-swimming-inner-arm/review.md
    sha256: 01532c3ab6f207d0980b9caa5f75039047fca270e4837ab3c1d2c5aff772941a
    role: context
  - path: reviews/structured/20261226T102033Z-algal-swimming-inner-arm/review.yaml
    sha256: 2ace6f4bcfeefdbb9a0789ca1a9776c88287696377cb14ef2b54cce22a0c7a27
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_morphology_motility_exemplars.py
    sha256: 2e908ab31cac7092e80b8e7a9a9092786075851e7073c942faaed02ce3b96035
    role: context
  - path: scripts/add_swimming_motility_trait.py
    sha256: 517ce4f20c14210cd0b639cd8c3dc42a53f037189b66d67e629239283a7540b5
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
  - path: tests/test_add_swimming_motility_trait.py
    sha256: 76ea1368232a9c5711d7486ddc79d0b916c6442124cf1295f3808fe9c7d35076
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
  target_id: METPO:1000701
  path: data/traits/morphology/motility.yaml
  label: motility
  ownership_note: Recheck the cross-lineage motility overview, especially six missing
    evidence excerpts, the identity of twitching and the scope of motor control. Preserve
    the independent algal graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - METPO:1000701
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The regenerated discussion data are unchanged.
  target_ids:
  - METPO:1000701
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000701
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
  - METPO:1000701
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
  - METPO:1000701
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000701
  command: just validate data/traits/morphology/motility.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000701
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
  - METPO:1000701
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
  - METPO:1000701
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000701
  command: just validate-strict data/traits/morphology/motility.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000701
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
  - METPO:1000701
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected a missing edge reference, an invalid support code
    and an invalid node type. The candidate passed the guarded writer and the graph,
    predicate, snippet and anchor checks.
  target_ids:
  - METPO:1000701
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 18 excerpts match their sources. Hashes of both dissertation page renderings
    reproduced. The two abstracts in one archive object match distinct PMIDs and DOIs.
  target_ids:
  - METPO:1000701
  command: Check the cited texts, compare the two abstracts and inspect the dissertation
    figures
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The local HTML renders the same 16 nodes, 15 edges and 18 evidence entries
    as the overview. The separate algal graph is unchanged. Only the motility record
    changed in the export. Its node and edge totals changed in the priority table.
  target_ids:
  - METPO:1000701
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - METPO:1000701
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000701
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 134 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000701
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
  - METPO:1000701
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. Only the motility node and edge
    counts changed. Both failures occurred on the same lines in both revisions.
  target_ids:
  - METPO:1000701
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/motility.yaml
  locator: Both causal graphs and the canonical examples
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The overview separates four modes of movement. The algal graph retains
    its dynein example. The taxonomy comparison found no changes in canonical examples.
  snapshot_sha256: b4e0cee8f5683f3221f21abb46aa728933323c57ada74121a346f500ccbc5692
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261226T102033Z-algal-swimming-inner-arm/review.yaml
  locator: Previous graph assessment and limitations
  accessed_at: '2026-12-27T14:40:59Z'
  support: context_only
  summary: The earlier review concentrated on the algal inner arm and left the bacterial
    and archaeal overview for a separate check.
  snapshot_sha256: 2ace6f4bcfeefdbb9a0789ca1a9776c88287696377cb14ef2b54cce22a0c7a27
- evidence_id: inventory
  kind: record_content
  reference: research/motility-overview-sources-2026-12-27.json
  locator: Source hashes, evidence occurrences and ontology terms
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The 18 field locators cover 15 edges. The two abstracts have separate publication
    identifiers but share a single archived response.
  snapshot_sha256: 7dc3c678626e45f18860ce90e4f4d73603f54dae4f221206634d60386e7c3144
- evidence_id: gabel2003
  kind: primary_source
  reference: DOI:10.1073/pnas.1533395100
  locator: Abstract
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The speed of proton-driven E. coli motors follows the proton motive force
    at both high and low loads.
  snapshot_sha256: 050e6b6fcfb9505dc10f7a0edf92d259ce077f4c3646bc16b47f4c1212c91b97
- evidence_id: darnton2007
  kind: primary_source
  reference: DOI:10.1128/JB.01501-06
  locator: Abstract
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The study measures bundle rotation and swimming speed in the same system.
    Rotation of a flagellar bundle can propel a run.
  snapshot_sha256: 9f7fe627914684ce322b920c0265990c5b9d31c3b9e568ab626cd97eab462a2d
- evidence_id: sarkar2010
  kind: primary_source
  reference: DOI:10.1073/pnas.1000935107
  locator: Abstract
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: Direction changes depend on the flagellar switch. The study places this
    effect in the context of E. coli chemotaxis.
  snapshot_sha256: 88ad417a967e15b350ebe342d7a59679bd3c3f655a88782a96cd9e9ed6e1483e
- evidence_id: paul
  kind: database
  reference: DOI:10.1016/j.molcel.2010.03.001
  locator: Abstract (PMID 20346719)
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The authors describe YcgR-dependent inhibition and contacts with proteins
    in the switch complex. Only the indexed abstract was used.
  snapshot_sha256: f136ce0f46adc370155d3ddcc663cafa04227af75a1b865a8a9959135f54bb9d
- evidence_id: boehm
  kind: database
  reference: DOI:10.1016/j.cell.2010.01.018
  locator: Abstract (PMID 20303158)
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The E. coli abstract describes contact with MotA and reduced motor output.
    This supports an effect on speed.
  snapshot_sha256: f136ce0f46adc370155d3ddcc663cafa04227af75a1b865a8a9959135f54bb9d
- evidence_id: ohara2024
  kind: primary_source
  reference: DOI:10.1128/msphere.00390-24
  locator: Abstract
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The definition links twitching to type IV pili. The paper also describes
    colony expansion as a readout.
  snapshot_sha256: 2922915c5400ab2d3f170e060456283057d728468ef836474512ffbadcce5599
- evidence_id: roberge2024
  kind: authority
  reference: DOI:10.1128/jb.00359-24
  locator: Introduction, paragraph on filament assembly
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The review distinguishes extension driven by PilB from shortening driven
    by PilT in type IVa systems.
  snapshot_sha256: 7c6c12fe1c6dc88e0a15a550e071bf3e6b16ef09781b37d4fe0095e874e9743d
- evidence_id: bertrand2010
  kind: primary_source
  reference: DOI:10.1128/JB.01390-09
  locator: Abstract / Introduction
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The authors distinguish extension and retraction and describe how attachment
    connects those steps in the twitching cycle.
  snapshot_sha256: 1dd7146d6f27d06d7339d187cb80fa6738d120eb33304907cc44f4b6a9b90709
- evidence_id: tala2019
  kind: primary_source
  reference: DOI:10.1038/s41564-019-0378-9
  locator: Abstract / Results, Figure 3e
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The authors distinguish tension from displacement. Similar motion per retraction
    was compatible with a difference in colony spread.
  snapshot_sha256: 24e9d0c9f22fbfe70072a32367796ea46a34b961307125fd154e69cf343a5cb1
- evidence_id: nakane2013
  kind: primary_source
  reference: DOI:10.1073/pnas.1219753110
  locator: Abstract
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: In F. johnsoniae, cells translated and rotated relative to apparent contacts
    made by SprB.
  snapshot_sha256: 93af52f1c65c31a94bfff2b6618f1aa3584c6912dd4e429a4178c87549f91baf
- evidence_id: staudinger
  kind: primary_source
  reference: DOI:10.5282/edoc.9276
  locator: Results, printed p. 96, Table 3.10 (PDF p. 110) / Results, Figure 3.6A–C,
    printed p. 58 (PDF p. 72)
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The three images of cells came from swimming videos. The table records
    455 clockwise and 405 counterclockwise observations for the wild type. Dual bundles
    complicate the inference of direction. The study calls the archaeal structures
    flagella.
  snapshot_sha256: 1397dff6f50dbe2e862ee84c14ed3f0735e83b8108920316b3a3410f7cd214cd
- evidence_id: terms
  kind: authority
  reference: Gene Ontology release 2026-07-26
  locator: GO:0043107, GO:0044096, GO:0071977, GO:0071980, GO:0097589, GO:0097590,
    GO:0120100 and GO:1902021
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: GO treats twitching as a narrower synonym of type IV pilus-dependent motility.
    It distinguishes an archaellum from the movement it enables and describes adhesin-mediated
    gliding separately.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: pilb
  kind: authority
  reference: InterPro:IPR013374
  locator: InterPro metadata, entry name, accession and type
  accessed_at: '2026-12-27T14:40:59Z'
  support: supports
  summary: The family identifies the PilB assembly ATPase. The archive does not warrant
    a strain-specific accession for this overview.
  snapshot_sha256: 07da94ef6948e3d83f34d6c6655e6c09bdbdcbdd1c8d0026fe9c5740edad5a69
- evidence_id: messenger
  kind: authority
  reference: ChEBI release 254
  locator: CHEBI:49537
  accessed_at: '2026-12-27T14:41:00Z'
  support: supports
  summary: The preferred label c-di-GMP matches the messenger used in the two indexed
    abstracts.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: states
  kind: record_content
  reference: mappings/node_grounding.tsv
  locator: Proton motive force, STATE
  accessed_at: '2026-12-27T14:41:00Z'
  support: supports
  summary: The proposed METPO:1007500 entry represents a gradient. It is absent from
    the pinned release used for the lexical check.
  snapshot_sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
- evidence_id: twitch
  kind: record_content
  reference: data/traits/morphology/twitching_motility.yaml
  locator: Trait identity and causal process
  accessed_at: '2026-12-27T14:41:00Z'
  support: supports
  summary: The motility process has a GO identifier. A separate trait node carries
    the identity of the capacity for twitching.
  snapshot_sha256: 2f05f72c1d5cf4456cd99d595b5174bfd96f29e53c636333c63a883dc369be65
- evidence_id: relations
  kind: record_content
  reference: mappings/predicate_grounding.tsv
  locator: Mappings for powers, enables, regulates, inhibits, contributes to and confers
  accessed_at: '2026-12-27T14:41:00Z'
  support: supports
  summary: The mappings distinguish energetic input to a motor, the process a structure
    enables and the phenotype that movement confers. Powers and confers carry proposal
    identifiers.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: report
  kind: validation
  reference: reports/graph_protein_taxon_coverage.tsv
  locator: Both rows for METPO:1000701
  accessed_at: '2026-12-27T14:41:00Z'
  support: supports
  summary: The overview has three grounded protein or complex nodes and two reviewed
    labels. The independent algal graph passes with a taxon-matched example.
  snapshot_sha256: 6935ef3ed283a8cdd794afde4ab68485146687cf04d2e88ab737712f7a87662c
assessments:
- assessment_id: identity
  area: identity
  topic: What does the common endpoint mean?
  outcome: supported
  summary: The trait describes the capacity for self-propelled movement. The four
    branches describe alternative ways to exercise it in different organisms. No cell
    is assumed to combine all the systems.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - record
  - inventory
  - earlier
  - report
- assessment_id: swimming
  area: graph
  topic: What connects energy, direction and forward movement?
  outcome: supported
  summary: Proton motive force supplies the E. coli motor. Rotation of a bundle propels
    the cell. The switch influences direction. Retaining separate links avoids treating
    chemotaxis as the energy source.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - gabel2003
  - darnton2007
  - sarkar2010
  - states
  - relations
- assessment_id: brake
  area: evidence
  topic: How general is inhibition by c-di-GMP?
  outcome: supported
  summary: The indexed studies agree on reduced motility through YcgR. They describe
    different interacting proteins. This supports a limited effect on flagellar swimming
    and leaves the exact combination of contacts open.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - paul
  - boehm
  - messenger
  - record
- assessment_id: surface
  area: graph
  topic: Which events explain displacement during twitching?
  outcome: supported
  summary: A pilus extends, attaches and shortens. The cell can move during shortening.
    Distinguishing these events avoids equating one displacement with the spread of
    a whole colony. The broad GO process includes the narrower twitching example.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - ohara2024
  - bertrand2010
  - roberge2024
  - tala2019
  - terms
  - twitch
  - pilb
- assessment_id: gliding
  area: graph
  topic: What connects an adhesin to whole-cell movement?
  outcome: supported
  summary: The observed position of the cell changed relative to an apparent SprB
    contact. This supports the adhesin-mediated example. The mixed Gld and Spr system
    has no single family assignment here.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - nakane2013
  - terms
  - record
- assessment_id: archaea
  area: nomenclature
  topic: How should the historical flagellar description be read?
  outcome: supported
  summary: In H. salinarum the appendage is an archaellum. The first three panels
    and the counts of swimming cells support propulsion. The two detached structures
    cannot establish swimming, and the counts alone cannot establish a time budget.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - staudinger
  - terms
  - record
- assessment_id: scope
  area: scope
  topic: What remains outside the comparison?
  outcome: supported
  summary: The algal evidence still supports the inner arm contribution to propulsion.
    The earlier waveform and speed measurements cannot by themselves quantify how
    a particular change in stroke shape alters speed. The overview stays separate
    from this lineage-specific mechanism.
  target_ids:
  - METPO:1000701
  evidence_ids:
  - earlier
  - inventory
  - report
  - record
findings: []
actions: []
links:
- research/motility-overview-sources-2026-12-27.json
- research/motility-overview-research-2026-12-27.md
- history/records/motility/2026-12-27T143419Z-codex-f42369.yaml
- research/motile-causal-sources-2026-12-10.json
- research/pilus-and-twitching-causal-sources-2026-12-10.json
- research/photokinesis-causal-sources-2026-12-12.json
- data/traits/morphology/motile.yaml
- data/traits/morphology/twitching_motility.yaml
- data/traits/morphology/swimming_motility.yaml
- reviews/structured/20261226T102033Z-algal-swimming-inner-arm/review.yaml
- research/swimming-causal-sources-2026-12-10.json
limitations:
- The branches describe different organisms and conditions.
- The cyclic di-GMP comparison used two indexed abstracts.
- Projections of the swimming bundle can make the assignment of direction ambiguous.
- The separate algal study does not establish a quantitative relation between waveform
  and speed.
- The lexical audit lacks a direct InterPro source and the pinned ontology lacks the
  proposed proton motive force identifier.
- Two optional priority assertions failed on both revisions.
tags:
- microbiology
- motility
- swimming
- twitching
- gliding
```
