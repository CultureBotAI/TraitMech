# How do RasG and IqgC affect fluid uptake in amoebae?

- Review: 20261227T191428Z-iqgc-and-rasg-uptake
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T19:03:46Z
- Finished UTC: 2026-12-27T19:14:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

RasG helps recruit IqgC to the cup and promotes net uptake. Cells lacking IqgC accumulated more tracer and formed larger vesicles. The biochemical assay leaves the cellular contribution of catalysis open.

## Scope And Provenance

Review all seven new edges, the two protein examples, the taxon assignment and the scope of the new discussion.

Selection: The ForG graph leaves regulation of cup size open. The studies report separate measurements of vesicle dimensions, uptake and localization.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 577f9f5e85de39b4fcf9df8441e5e01a7d68fc8f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000634 | data/traits/physiology/macropinocytosis.yaml | maintained | macropinocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000634 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000634 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000634 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000634 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000634 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000634 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000634 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000634 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000634 | The UniProt audit reported no findings for 642 uses. Two new rows match the archived Q54I64 and P15064 responses. |
| ground nodes | passed | True | traitmech:000634 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000634 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000634 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000634 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000634 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000634 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000634 | The new discussion asks how catalysis contributes to vesicle size. All 1,075 earlier discussions are unchanged. |
| validate history | passed | True | traitmech:000634 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000634 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000634 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000634 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000634 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000634 | All 450 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000634 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000634 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000634 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000634 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000634 | The trial passed. The validator rejected missing entry status and missing taxon identifier in separate trials. |
| source check | passed | True | traitmech:000634 | Thirteen new excerpts match the archives. The original figures distinguish rescue from overexpression and vesicle size from frequency. |
| rendered | passed | True | traitmech:000634 | All seven edges retain their endpoints, predicates, descriptions and evidence. Both protein rows are present and all seven nodes are connected. The other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000634 | All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000634 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000634 | All 121 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000634 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000634 | Both versions give the same 20 recommendations for pH and salinity traits. Only the macropinocytosis row changed. It now reports eleven nodes and ten edges across two components. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which observations establish macropinocytosis?

identity: supported. Targets: traitmech:000634.

Parental DdB cells take up fluid tracer and form macropinosomes measured at closure. The two earlier examples concern separate experiments. No claim of a universal size threshold follows.

### How does IqgC affect uptake?

graph: supported. Targets: traitmech:000634.

In both backgrounds cells without IqgC accumulated more tracer and closed larger vesicles. The DdB experiment also compared exocytosis. The negative effect concerns whole-cell fluid uptake. A single axis cannot measure the amount captured in one event.

### How closely did rescue reproduce the parent?

consistency: supported. Targets: traitmech:000634.

The DdB rescue reversed the increase and its median fell below that of the parent. Their bracket gives p &lt; 0.05. The AX2 overexpression series has a different control and shows no significant difference from the parent in the corresponding size contrast.

### Does the interaction explain the location of IqgC?

graph: supported. Targets: traitmech:000634.

The RasG comparison and the nonbinding variants support recruitment to a specific part of the plasma membrane. Signal elsewhere on the membrane can persist without cup enrichment. These observations support separate edges for interaction, recruitment and location.

### Does stimulation of GTP hydrolysis account for the change in size?

graph: supported. Targets: traitmech:000634.

The purified assay establishes GTPase activation. The cell comparisons leave catalysis and recruitment coupled. The graph therefore leaves a direct causal link between catalytic activity and the cellular phenotype open.

### Why does RasG have a positive effect despite recruiting IqgC?

graph: supported. Targets: traitmech:000634.

Loss of RasG reduces net uptake in the lines examined. A separate observation is that RasG helps localize a negative regulator. Their relative contributions and the order of action with ForG remain unresolved.

### Which claims do the reference proteins support?

grounding: supported. Targets: traitmech:000634.

Both accessions match Dictyostelium discoideum and their archived versions. The locus identifies IqgC. The Ras-type family grounds the RasG node. Neither sequence authenticates a laboratory stock.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/macropinocytosis.yaml; Definition, macropinocytosis_iqgc_rasg and macropinocytosis-iqgc-recruitment-and-size | supports | The new graph separates IqgC localization, stimulation of hydrolysis and whole-cell effects. The earlier ForG graph and its two examples are intact. |
| ax | DOI:10.1073/pnas.1810268116; Figure 7A, C–E, page 1294, and preceding Results | supports | The median major axis at closure rose from 2.0 to 2.2 µm in AX2 cells lacking IqgC. The parental and overexpression groups have a non-significant bracket. The three-group comparison of event frequency gave p = 0.1258. |
| catalysis | DOI:10.1073/pnas.1810268116; Figure 6A–C, page 1293 | supports | Panel A concerns H-Ras. With wild-type RasG the signal from residual GTP decreased in the presence of IqgC. The comparison in panel C shows the difference for wild-type RasG and no corresponding effect on Q61L. |
| interaction | DOI:10.1073/pnas.1810268116; Figures 3–5, page 1292 and Figure 7F–G, page 1294 | supports | Two-hybrid and fluorescence complementation data support a RasG interaction. The active Ras probe at cups is less specific. It fades before the IqgC signal, which can persist beyond closure. |
| ddb | DOI:10.1098/rsob.230372; Figure 1b–e and its brackets on page 3, uptake normalization on page 13 and major axis measurement on page 15 | supports | At closure the medians were 1.3 µm in the parent, 1.6 µm without IqgC and 1.1 µm in the rescue line. The outer bracket in panel c has one star. The authors report similar release kinetics for the parent and cells lacking IqgC. |
| recruitment | DOI:10.1098/rsob.230372; Figure 2a–d, page 5 and section 2.2 | supports | Cells lacking RasG lost the sharp IqgC signal outlining the forming cup. Three full-length variants also failed to concentrate there. Panel e concerns particle engulfment. |
| control | https://ndownloader.figshare.com/files/50862555; Publisher supplement, version 3, pages 2–3, S1D and S2A–C | supports | S1D distinguishes the tagged rescue protein. In S2A only the wild-type pair shows clear growth on the selective row. In S2C the shortened protein marks the surrounding membrane but excludes the cup. |
| rasg | DOI:10.7554/eLife.20085; Table 1 and Results on pages 3 and 5, methods on page 19 | supports | Fluid uptake was lower in two lines lacking RasG than in their Ax2 parent. The means were 55.3 and 67.6 versus 114.7 nL per million cells per hour. The authors discuss a discrepancy with earlier work. |
| iqref | https://rest.uniprot.org/uniprotkb/Q54I64.json; Q54I64, entry 107, sequence 1 and dictyBase cross-reference | supports | The unreviewed 817-residue entry identifies DDB_G0288977 with symbol iqgC in dictyBase. The entry lists predicted protein existence. Experimental activity comes from the primary studies. |
| rasref | https://rest.uniprot.org/uniprotkb/P15064.json; P15064, entry 180, sequence 1 and IPR020849 | supports | The reviewed rasG reference is DDB_G0293434. Its Ras-type family assignment does not extend the measured uptake effect to every family member. |
| sources | research/macropinocytosis-volume-sources-2026-12-27.json; Evidence occurrences, archived versions, terms, and quantitative comparison | supports | The two studies measured a single axis and used different third groups. The inventory distinguishes the cup as a site from recruitment to that site and records the two controls separately. |

## Limits And Additional Notes

- The measurements are from laboratory Dictyostelium discoideum. AX2 and DdB differ in NF1 status. Rates and dimensions were compared within studies.
- The figures and published summaries support the comparisons. Raw observations, movies and exact stock sequences were unavailable for this assessment.
- The earlier ForG graph was checked for preservation. No new causal order with ForG is assigned.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T191428Z-iqgc-and-rasg-uptake
kind: record
repository: CultureBotAI/TraitMech
title: How do RasG and IqgC affect fluid uptake in amoebae?
started_at: '2026-12-27T19:03:46Z'
finished_at: '2026-12-27T19:14:28Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the recorded edges with the primary observations,
    quantitative panels and archived protein entries.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: RasG helps recruit IqgC to the cup and promotes net uptake. Cells lacking
  IqgC accumulated more tracer and formed larger vesicles. The biochemical assay leaves
  the cellular contribution of catalysis open.
scope:
  description: Review all seven new edges, the two protein examples, the taxon assignment
    and the scope of the new discussion.
  selection: The ForG graph leaves regulation of cup size open. The studies report
    separate measurements of vesicle dimensions, uptake and localization.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000634
  exclusions:
  - target: Earlier ForG study assessment
    reason: The ForG graph remains unchanged. The review checks its preservation without
      repeating the original literature review.
source:
  git_revision: 577f9f5e85de39b4fcf9df8441e5e01a7d68fc8f
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: cb09ad288cec8a552b860d3e6c42410b0b2593617adec3ac8dcb49c09d31e42a
    role: context
  - path: app/discussions/data.js
    sha256: ef75cbfd804e4b84d5b4568248306951e5425be52a702e79b57275f1d8f1cda3
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 902fb9d8dd3b7e39189afa7fab9afa2ac36dae1daea009fb6b18be416f0c5fa2
    role: context
  - path: data/traits/physiology/endocytosis.yaml
    sha256: 6a39b1a6b99cb73f43020ff7e56b287d4bd420da87dad57ddd956a46627346a0
    role: context
  - path: data/traits/physiology/galvanotaxis.yaml
    sha256: c5266cb8002527be20f7bea31623c322cc109e0349b5c08d661ae96d289cc51e
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: eb637867d659edc30da9253dbe2a43e62d1c0f90b3dc53931559306cce7c0616
    role: target
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 930e7383840d17107e4da5aade25f77d0f331b122e5517c3e785aa6fc9ca85b1
    role: context
  - path: data/traits/physiology/pinocytosis.yaml
    sha256: 9c69583cb028a1837fe3a60ccbc1c0266910466e0b34e64654d287efe409bbc7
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
  - path: history/records/macropinocytosis/2026-10-06T044007Z-codex-975616.yaml
    sha256: 0eb88f0cb13310acb17052d6cfc8b073e2e88bfe0e7d233e016d641c71c8c218
    role: context
  - path: history/records/macropinocytosis/2026-10-06T053541Z-codex-f0fe58.yaml
    sha256: 127b3154549f0f9bc15d3ca743cdc16c500ad2ae2ea54602389db84af6a80753
    role: context
  - path: history/records/macropinocytosis/2026-12-14T090109Z-codex-04ff84.yaml
    sha256: 87bf314d6a182524b812ba307848d7d697f6b1a9a25791ad40dfb1c1c90fab19
    role: context
  - path: history/records/macropinocytosis/2026-12-14T091114Z-codex-7bea6f.yaml
    sha256: 41f2990f5f468e4dbd9317cd6c40c383d09eacff3809ffedc5c7bee9fa567e31
    role: context
  - path: history/records/macropinocytosis/2026-12-27T190754Z-codex-a13cde.yaml
    sha256: 00c5f64795843deb559c8c7398ce8c6c6365b63b270000a0aa0478402a1e7419
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 344d1ac1c429b8e76873dd21a535a44257a67798bf6bcc2b9d04175a94dcd59c
    role: context
  - path: pages/category/ecology.html
    sha256: a54386950fb0d5f546f714c3bdfcab7ac377fb749de3dcdc3be3572324ba1820
    role: context
  - path: pages/category/environment.html
    sha256: 38a4320ed7182fb2a0aec8ad877887cd11d427699b18e074ae8a0d43d2d4200b
    role: context
  - path: pages/category/genomics.html
    sha256: 22d11d461aa16e5717aa657c1bdbbb4300995404deba7283878d89b804d8569e
    role: context
  - path: pages/category/metabolism.html
    sha256: 88857b93a408939987284a9124056f7a85190ebd5992536b7f4f1cd87fe2ab66
    role: context
  - path: pages/category/morphology.html
    sha256: 0d420bda165572ad061a041e59a0d2508e248abb6d7f57afe0031027e2fbf507
    role: context
  - path: pages/category/observation.html
    sha256: 59c580ad9bf47b911fa042bd9d7ff2fca4ad66deeb62f1269f21f2a879c90945
    role: context
  - path: pages/category/other.html
    sha256: 519251afae4ecb6e03bd366b61713dc2aebf8bf6812afc0d0b526b2d088277aa
    role: context
  - path: pages/category/physiology.html
    sha256: c548751c34789ffd6138d4befb37c427b314235f5475af6a765fb4ca107f7149
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 56eb19263cee83083469df924d321af868329f676b54d2ded618950994f38be2
    role: context
  - path: pages/category/upper.html
    sha256: 35ef111bfc07e0577c7d2c15bfa478a193c32a1d049b06746d3208e65601e6eb
    role: context
  - path: pages/data/traits.json
    sha256: ffaa51fea06e74457fb793f3c07161491827da6a6e63015f50956855d7d85dae
    role: context
  - path: pages/graph.html
    sha256: 33dcdbdf10ff5601e0da49350f69b44c7b22ca775e7b04e1a03b09f832dcf4a7
    role: context
  - path: pages/index.html
    sha256: 09e344373584901fb41a6f922637b7e37c2eca3a329b839ec68f457ea4e819c3
    role: context
  - path: pages/map.html
    sha256: 28d860f4b89c075ca05ff8b82b057afa1af8d2f23e9aa35a45a7c1f3747c017b
    role: context
  - path: pages/sequence-map.html
    sha256: 156987d6abcc5a892658fe07578f49f4856fee9cc8aa78082d40f9d3e00e38c6
    role: context
  - path: pages/traits/physiology/macropinocytosis.html
    sha256: adf4e0658f414e8bc716eaa7b7b00746e6109fff9e81a43cf45c108f7ed2d17f
    role: context
  - path: pages/umap.html
    sha256: baa7af98f6bd884b24ec57536d5127a87c807117fd354c6a3057517acb8897d1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4f6366799c56b01a54f40a99a7d5b77511a5fcff321d2e7039273dd8538ae5de
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b716a55e57bc9cf5c4106b639be21bcd9f9bdcb6732c79bf1ee070a80ab2d88b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 58a2e89d55841a113fcce60896f148e25cbadce830c0022792f46a539fb87f31
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e03b641a232209dd86772e09b3d968d599c515c10d3208b3d730e66352b2addf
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
  - path: research/endocytosis-cups-research-2026-12-27.md
    sha256: 440a9ff6c8e235e174afb2a65206c3b43bf1b5b08ba0cdbd59436b8c3123f8fd
    role: context
  - path: research/endocytosis-cups-sources-2026-12-27.json
    sha256: 9232f7413f154979760dbe1b2ede997a668a82f9427cf74ef00db685fb751668
    role: context
  - path: research/galvanotaxis-causal-sources-2026-12-20.json
    sha256: 070cf68d36bf5e44b97ac6196aa4cba6ce4f7a54c7c97de62dcd581d42ab4716
    role: context
  - path: research/macropinocytosis-causal-research-2026-12-14.md
    sha256: d9d29513a40b41b162c78d317a7ca3d7dca3e8cc81f04acc978f954c5d2012a9
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/macropinocytosis-volume-research-2026-12-27.md
    sha256: 70951500710a00f817600fd1d41e02065b8fb721c7f180ce098be348360f3200
    role: context
  - path: research/macropinocytosis-volume-sources-2026-12-27.json
    sha256: 37017a58e4aabb1d5fe5423b858de74e8ee7500ec079886fb7497f2f3be3b5ca
    role: context
  - path: research/phagocytosis-causal-sources-2026-12-14.json
    sha256: ed3a1d7fed73fe99ec14364e4c46d056d4abad8cf2cc00811b2d1a16acd060e6
    role: context
  - path: research/phagocytosis-formins-sources-2026-12-27.json
    sha256: 2f882ae8b20e01181153aebab3e81b0fb61c1ad165bdfa96e6399d5eb11c102f
    role: context
  - path: research/pinocytosis-causal-research-2026-12-14.md
    sha256: 194e21777a12c884b0e5995d96b4fbb90bf73de243cec1b3128e3d896aff1d74
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
    role: context
  - path: reviews/structured/20261214T085518Z-pinocytosis-iqgc-fluid-uptake/review.yaml
    sha256: ec0021fc5b3f6166b5eea7d1f8430679aa1c4f8e506daf49aeb7d900cd60c9e1
    role: context
  - path: reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.md
    sha256: 4364d387fbf20caebb069f1da43e983284fc592a29596a1d8ba171018127546c
    role: context
  - path: reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
    sha256: 9a97aa1b6f4e06b2c1fcf14c62ea2d8972ae2674d0bf8fa2a3a17f3640c91099
    role: context
  - path: reviews/structured/20261227T184553Z-endocytosis-amoebal-cups/review.yaml
    sha256: 70d97c1dfb00cf2eec663deee1f6973ebb18ce384c147239bac8ec51cea55a80
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_endocytosis_trait.py
    sha256: fb069a29dd7bb340002a86014bd18338620fee91f680a8002c161dee8901aa7a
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_endocytosis_trait.py
    sha256: 1c083f2998be3e08dc616eaca40c9ae94eff81c4ea1b547015e5e1dec941383f
    role: context
  - path: tests/test_add_macropinocytosis_trait.py
    sha256: 8b8983b1f90bddbf1d22dad36ec2d0f1f423c3cc9ddf0d5080fb7bab68f09b4e
    role: context
  - path: tests/test_add_phagocytosis_trait.py
    sha256: f733765f53d23dd93462e274f534e907dab9342ea26f49660c8b9683da575895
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
  target_id: traitmech:000634
  path: data/traits/physiology/macropinocytosis.yaml
  label: macropinocytosis
  ownership_note: Assess which RasG and IqgC effects account for fluid uptake in Dictyostelium.
    Distinguish the frequency of new macropinosomes from their size, and check strain
    dependence and the biochemical readout.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses. Two new rows match
    the archived Q54I64 and P15064 responses.
  target_ids:
  - traitmech:000634
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The new discussion asks how catalysis contributes to vesicle size. All
    1,075 earlier discussions are unchanged.
  target_ids:
  - traitmech:000634
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000634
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
  - traitmech:000634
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
  - traitmech:000634
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000634
  command: just validate data/traits/physiology/macropinocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000634
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 450 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000634
  command: uv run --offline pytest -q --tb=short tests/test_add_phagocytosis_trait.py
    tests/test_add_endocytosis_trait.py tests/test_add_macropinocytosis_trait.py tests/test_discussions_deep_links.py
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
  - traitmech:000634
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000634
  command: just validate-strict data/traits/physiology/macropinocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000634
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
  - traitmech:000634
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected missing entry status and missing
    taxon identifier in separate trials.
  target_ids:
  - traitmech:000634
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Thirteen new excerpts match the archives. The original figures distinguish
    rescue from overexpression and vesicle size from frequency.
  target_ids:
  - traitmech:000634
  command: Compare the source images, binding controls and protein entries with each
    new edge
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All seven edges retain their endpoints, predicates, descriptions and evidence.
    Both protein rows are present and all seven nodes are connected. The other 1,129
    records are unchanged.
  target_ids:
  - traitmech:000634
  command: Compare the embedded graph and both protein examples with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 979 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000634
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000634
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 121 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000634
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
  - traitmech:000634
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the macropinocytosis row changed. It now reports eleven nodes and ten edges
    across two components. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000634
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/macropinocytosis.yaml
  locator: Definition, macropinocytosis_iqgc_rasg and macropinocytosis-iqgc-recruitment-and-size
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: The new graph separates IqgC localization, stimulation of hydrolysis and
    whole-cell effects. The earlier ForG graph and its two examples are intact.
  snapshot_sha256: eb637867d659edc30da9253dbe2a43e62d1c0f90b3dc53931559306cce7c0616
- evidence_id: ax
  kind: primary_source
  reference: DOI:10.1073/pnas.1810268116
  locator: Figure 7A, C–E, page 1294, and preceding Results
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: The median major axis at closure rose from 2.0 to 2.2 µm in AX2 cells lacking
    IqgC. The parental and overexpression groups have a non-significant bracket. The
    three-group comparison of event frequency gave p = 0.1258.
  snapshot_sha256: 2b310de20e0271b99775f85b3c530113d4a6c63ff9d0bc45ccf186f292e075df
- evidence_id: catalysis
  kind: primary_source
  reference: DOI:10.1073/pnas.1810268116
  locator: Figure 6A–C, page 1293
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: Panel A concerns H-Ras. With wild-type RasG the signal from residual GTP
    decreased in the presence of IqgC. The comparison in panel C shows the difference
    for wild-type RasG and no corresponding effect on Q61L.
  snapshot_sha256: 2b310de20e0271b99775f85b3c530113d4a6c63ff9d0bc45ccf186f292e075df
- evidence_id: interaction
  kind: primary_source
  reference: DOI:10.1073/pnas.1810268116
  locator: Figures 3–5, page 1292 and Figure 7F–G, page 1294
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: Two-hybrid and fluorescence complementation data support a RasG interaction.
    The active Ras probe at cups is less specific. It fades before the IqgC signal,
    which can persist beyond closure.
  snapshot_sha256: 2b310de20e0271b99775f85b3c530113d4a6c63ff9d0bc45ccf186f292e075df
- evidence_id: ddb
  kind: primary_source
  reference: DOI:10.1098/rsob.230372
  locator: Figure 1b–e and its brackets on page 3, uptake normalization on page 13
    and major axis measurement on page 15
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: At closure the medians were 1.3 µm in the parent, 1.6 µm without IqgC and
    1.1 µm in the rescue line. The outer bracket in panel c has one star. The authors
    report similar release kinetics for the parent and cells lacking IqgC.
  snapshot_sha256: 4e71c21f447d8c900422ce1b8683f67147cc8f9bf6bd01cd045dc6d535399261
- evidence_id: recruitment
  kind: primary_source
  reference: DOI:10.1098/rsob.230372
  locator: Figure 2a–d, page 5 and section 2.2
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: Cells lacking RasG lost the sharp IqgC signal outlining the forming cup.
    Three full-length variants also failed to concentrate there. Panel e concerns
    particle engulfment.
  snapshot_sha256: 4e71c21f447d8c900422ce1b8683f67147cc8f9bf6bd01cd045dc6d535399261
- evidence_id: control
  kind: primary_source
  reference: https://ndownloader.figshare.com/files/50862555
  locator: Publisher supplement, version 3, pages 2–3, S1D and S2A–C
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: S1D distinguishes the tagged rescue protein. In S2A only the wild-type
    pair shows clear growth on the selective row. In S2C the shortened protein marks
    the surrounding membrane but excludes the cup.
  snapshot_sha256: 06f5d120b08c2c4275962e37ee99832e6a3272e436b77b4ad6556646c55f4100
- evidence_id: rasg
  kind: primary_source
  reference: DOI:10.7554/eLife.20085
  locator: Table 1 and Results on pages 3 and 5, methods on page 19
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: Fluid uptake was lower in two lines lacking RasG than in their Ax2 parent.
    The means were 55.3 and 67.6 versus 114.7 nL per million cells per hour. The authors
    discuss a discrepancy with earlier work.
  snapshot_sha256: 2a199496c218ddd555c07b829da4f072d151883c26b9f4827707d8480c544e1f
- evidence_id: iqref
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q54I64.json
  locator: Q54I64, entry 107, sequence 1 and dictyBase cross-reference
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: The unreviewed 817-residue entry identifies DDB_G0288977 with symbol iqgC
    in dictyBase. The entry lists predicted protein existence. Experimental activity
    comes from the primary studies.
  snapshot_sha256: c0e63e2db30983ebf3e57737839ab9c81d711c3fee8ac184da4f61d9e7404abc
- evidence_id: rasref
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P15064.json
  locator: P15064, entry 180, sequence 1 and IPR020849
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: The reviewed rasG reference is DDB_G0293434. Its Ras-type family assignment
    does not extend the measured uptake effect to every family member.
  snapshot_sha256: cab925ae7a49c025aebf23173511247efa96fb57f99f29c98707b921628ec5c6
- evidence_id: sources
  kind: record_content
  reference: research/macropinocytosis-volume-sources-2026-12-27.json
  locator: Evidence occurrences, archived versions, terms, and quantitative comparison
  accessed_at: '2026-12-27T19:14:28Z'
  support: supports
  summary: The two studies measured a single axis and used different third groups.
    The inventory distinguishes the cup as a site from recruitment to that site and
    records the two controls separately.
  snapshot_sha256: 37017a58e4aabb1d5fe5423b858de74e8ee7500ec079886fb7497f2f3be3b5ca
assessments:
- assessment_id: identity
  area: identity
  topic: Which observations establish macropinocytosis?
  outcome: supported
  summary: Parental DdB cells take up fluid tracer and form macropinosomes measured
    at closure. The two earlier examples concern separate experiments. No claim of
    a universal size threshold follows.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - record
  - ddb
  - sources
- assessment_id: size
  area: graph
  topic: How does IqgC affect uptake?
  outcome: supported
  summary: In both backgrounds cells without IqgC accumulated more tracer and closed
    larger vesicles. The DdB experiment also compared exocytosis. The negative effect
    concerns whole-cell fluid uptake. A single axis cannot measure the amount captured
    in one event.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - ax
  - ddb
  - record
- assessment_id: rescue
  area: consistency
  topic: How closely did rescue reproduce the parent?
  outcome: supported
  summary: The DdB rescue reversed the increase and its median fell below that of
    the parent. Their bracket gives p < 0.05. The AX2 overexpression series has a
    different control and shows no significant difference from the parent in the corresponding
    size contrast.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - ddb
  - control
  - ax
- assessment_id: binding
  area: graph
  topic: Does the interaction explain the location of IqgC?
  outcome: supported
  summary: The RasG comparison and the nonbinding variants support recruitment to
    a specific part of the plasma membrane. Signal elsewhere on the membrane can persist
    without cup enrichment. These observations support separate edges for interaction,
    recruitment and location.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - interaction
  - recruitment
  - control
- assessment_id: catalysis
  area: graph
  topic: Does stimulation of GTP hydrolysis account for the change in size?
  outcome: supported
  summary: The purified assay establishes GTPase activation. The cell comparisons
    leave catalysis and recruitment coupled. The graph therefore leaves a direct causal
    link between catalytic activity and the cellular phenotype open.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - catalysis
  - recruitment
  - ax
  - record
- assessment_id: net
  area: graph
  topic: Why does RasG have a positive effect despite recruiting IqgC?
  outcome: supported
  summary: Loss of RasG reduces net uptake in the lines examined. A separate observation
    is that RasG helps localize a negative regulator. Their relative contributions
    and the order of action with ForG remain unresolved.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - rasg
  - recruitment
  - ddb
- assessment_id: examples
  area: grounding
  topic: Which claims do the reference proteins support?
  outcome: supported
  summary: Both accessions match Dictyostelium discoideum and their archived versions.
    The locus identifies IqgC. The Ras-type family grounds the RasG node. Neither
    sequence authenticates a laboratory stock.
  target_ids:
  - traitmech:000634
  evidence_ids:
  - iqref
  - rasref
  - sources
findings: []
actions: []
links:
- research/macropinocytosis-volume-sources-2026-12-27.json
- research/macropinocytosis-volume-research-2026-12-27.md
- history/records/macropinocytosis/2026-12-27T190754Z-codex-a13cde.yaml
- research/macropinocytosis-causal-sources-2026-12-14.json
- research/macropinocytosis-causal-research-2026-12-14.md
- research/endocytosis-cups-sources-2026-12-27.json
- research/phagocytosis-causal-sources-2026-12-14.json
- data/traits/physiology/pinocytosis.yaml
- research/pinocytosis-causal-sources-2026-12-14.json
- data/traits/physiology/phagocytosis.yaml
- data/traits/physiology/endocytosis.yaml
- reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
- reviews/structured/20261214T085518Z-pinocytosis-iqgc-fluid-uptake/review.yaml
- reviews/structured/20261227T184553Z-endocytosis-amoebal-cups/review.yaml
limitations:
- The measurements are from laboratory Dictyostelium discoideum. AX2 and DdB differ
  in NF1 status. Rates and dimensions were compared within studies.
- The figures and published summaries support the comparisons. Raw observations, movies
  and exact stock sequences were unavailable for this assessment.
- The earlier ForG graph was checked for preservation. No new causal order with ForG
  is assigned.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- amoebae
- macropinocytosis
```
