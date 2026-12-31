# Which proteins contribute to fluid and particle uptake in amoebae?

- Review: 20261227T184553Z-endocytosis-amoebal-cups
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T18:36:47Z
- Finished UTC: 2026-12-27T18:45:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The ForG comparisons support two routes to endocytosis in Dictyostelium. The RasG evidence supports the fluid route. The role of the interaction between the proteins remains open.

## Scope And Provenance

Review all five new edges, the two protein examples, the taxon assignment and the scope of the new discussion.

Selection: The existing graph covers uptake in yeast. The amoeba studies measured two routes separately in the same organism.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 55440dd1d4d6d5525f365cd3e48fadba2db36a05.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000636 | data/traits/physiology/endocytosis.yaml | maintained | endocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000636 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000636 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000636 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000636 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000636 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000636 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000636 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000636 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000636 | The UniProt audit reported no findings for 640 uses. Two new rows match the archived Q1ZXK2 and P15064 responses. |
| ground nodes | passed | True | traitmech:000636 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000636 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000636 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000636 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000636 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000636 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000636 | The new discussion asks whether RasG acts through ForG. All 1,074 earlier discussions are unchanged. |
| validate history | passed | True | traitmech:000636 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000636 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000636 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000636 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000636 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000636 | All 450 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000636 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000636 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000636 | All 978 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000636 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000636 | The trial passed. The validator rejected missing entry status and missing taxon identifier in separate trials. |
| source check | passed | True | traitmech:000636 | Twelve new excerpts match archived sources. Figure 6H concerns RasB. The two lines in Table 1 have lower mean uptake than their parent. |
| rendered | passed | True | traitmech:000636 | All five edges retain their endpoints, predicates, descriptions and evidence. Both protein rows are present and all five nodes are connected. The other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000636 | All 978 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000636 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000636 | All 117 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000636 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000636 | Both versions give the same 20 recommendations for pH and salinity traits. Only the endocytosis row changed. It now reports nine nodes and eight edges across two components. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which organism exhibits the trait?

identity: supported. Targets: traitmech:000636.

The amoeba encloses fluid and yeast particles. The yeast particles are cargo in this experiment. The earlier example of uptake by yeast concerns a different study.

### Does ForG contribute to fluid entry?

graph: supported. Targets: traitmech:000636.

Both studies report lower uptake rates in the absence of ForG. Neither the late dextran plateau nor the growth comparison defines that rate. The graph preserves residual uptake.

### Does ForG also affect engulfment?

graph: supported. Targets: traitmech:000636.

The outcome is uptake of labelled yeast. The two comparisons use their own controls. The later SD of 16.0 percentage points applies to relative particle uptake. Bacterial clearance and digestion are outside this edge.

### How strong is the evidence for RasG?

evidence: supported. Targets: traitmech:000636.

The two Ax2 derivatives show the same direction of change. A separate plot also shows fewer new macropinosomes per unit time. The numerical uncertainty, earlier disagreement and patch comparison restrict the conclusion to a contribution in the tested backgrounds.

### Can the two proteins be placed in order?

graph: supported. Targets: traitmech:000636.

The fragment and fluorescence assays support association. They cannot establish what fraction of fluid uptake depends on that interaction. The particle measurement in Figure 6H tests RasB. Separate positive contributions to fluid uptake fit the evidence.

### Are the references and process terms appropriate?

grounding: supported. Targets: traitmech:000636.

The two accessions match the species and named loci. IPR020849 covers the Ras-type family. A domain match alone would be too broad for ForG. GO:0044351 covers fluid capture and GO:0006911 covers engulfment.

### Which results are independent?

provenance: supported. Targets: traitmech:000636.

Each primary article and its figure images count as one source of observations. Williams et al. include experimental results within a review and share authors with the Veltman study. The agreement does not establish independent laboratory replication.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/endocytosis.yaml; Definition, endocytosis_amoeba_cups and endocytosis-cup-contributions | supports | The new graph describes two ways to internalize cargo. Both branches lead to the same phenotype. The Sla2 graph is unchanged. |
| uptake | DOI:10.1073/pnas.1611024113; Results on Figures 1 and 3 and separate uptake methods | supports | The authors describe cup closure around fluid and particles. They report a reduction of 46% in fluid uptake rate. Yeast particle uptake reached 55% of the control rate. |
| curves | DOI:10.1073/pnas.1611024113; Original Figure 3B and E–G | supports | Each uptake panel reports four independent experiments. The two panels use separate tracers and time axes. The rescue comparison in B measures generation time. |
| interaction | DOI:10.1073/pnas.1611024113; Original Figure 6A–H and corresponding Results | supports | A fragment of ForG gives interaction signals with several Ras proteins. The particle uptake curve compares cells lacking RasB with controls. |
| rasg | DOI:10.7554/eLife.20085; Pages 3 and 5, Table 1 on page 8 and uptake methods on pages 18–19 | supports | HM1497 and HM1514 gave 55.3 and 67.6 nL per million cells per hour. The Ax2 parent gave 114.7. The reported counts for uptake differ from the generation time counts. The authors acknowledge an earlier conflicting result. |
| counts | DOI:10.1098/rstb.2018.0150; Original observations in a review, Figure 3, page 5 and key on page 3 | supports | The single RasG comparison has lower fluid uptake and fewer new macropinosomes. A single star in each panel denotes p below 0.1. Panel d gives p = 0.12 for the patch comparison. |
| later | DOI:10.1073/pnas.2220825120; Results for Figure 2F, H and I | supports | Cells lacking ForG took up fluid at 71% of the control rate and yeast at 62.9% of control. The 68% fluid value concerns cells lacking both ForB and ForG. |
| groups | DOI:10.1073/pnas.2220825120; Original Figure 2, F and H | supports | The fluid comparison has eight control experiments and three for cells lacking ForG. The particle comparison has eight and five. Panel I shows images for controls and cells lacking both formins. |
| forg | https://rest.uniprot.org/uniprotkb/Q1ZXK2.json; Q1ZXK2, entry 102, sequence 1 and domain cross-references | supports | The reviewed Dictyostelium discoideum reference has locus DDB_G0277175 and belongs to UP000002195. Its domain matches describe portions of ForG. |
| ras | https://rest.uniprot.org/uniprotkb/P15064.json; P15064, entry 180, sequence 1 and IPR020849 | supports | The reviewed RasG reference belongs to the same species and proteome and maps to DDB_G0293434. The InterPro match identifies the Ras-type family. |
| sources | research/endocytosis-cups-sources-2026-12-27.json; Source inventory, terms, uptake comparisons and excerpt hashes | supports | The inventory ties each of twelve excerpts to its archived representation. It separates the four articles from their figure files and database annotations. |

## Limits And Additional Notes

- The figures and relevant sections were inspected from local copies. Raw measurements, underlying movies and exact sequences in each assay stock were outside scope.
- The studies leave open whether RasG acts through ForG. The earlier conflicting fluid uptake study was not independently checked.
- The assessment covers the new amoebal graph. It checks preservation of the yeast graph and leaves its existing limitations in place.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T184553Z-endocytosis-amoebal-cups
kind: record
repository: CultureBotAI/TraitMech
title: Which proteins contribute to fluid and particle uptake in amoebae?
started_at: '2026-12-27T18:36:47Z'
finished_at: '2026-12-27T18:45:53Z'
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
summary: The ForG comparisons support two routes to endocytosis in Dictyostelium.
  The RasG evidence supports the fluid route. The role of the interaction between
  the proteins remains open.
scope:
  description: Review all five new edges, the two protein examples, the taxon assignment
    and the scope of the new discussion.
  selection: The existing graph covers uptake in yeast. The amoeba studies measured
    two routes separately in the same organism.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000636
  exclusions:
  - target: Earlier yeast study assessment
    reason: The yeast graph remains unchanged. The review checks its preservation
      without repeating the original literature review.
source:
  git_revision: 55440dd1d4d6d5525f365cd3e48fadba2db36a05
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
    sha256: aa3fbb6f99e593841c4c09ffd519f07d51c65c8196cfd4d191568590c9d85966
    role: context
  - path: app/discussions/data.js
    sha256: de990ba1201d10212484c0db7518b14ad06648d00d4322ddeab35152fae84212
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: cf7204eb4b7f5116fa1a9c4555b83e74eec5e6892755e759566b6a7c934f33ca
    role: context
  - path: data/traits/physiology/endocytosis.yaml
    sha256: 6a39b1a6b99cb73f43020ff7e56b287d4bd420da87dad57ddd956a46627346a0
    role: target
  - path: data/traits/physiology/galvanotaxis.yaml
    sha256: c5266cb8002527be20f7bea31623c322cc109e0349b5c08d661ae96d289cc51e
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: 1d69eb8ba6c7bf500a42e5a98b13dab31d5cc88800d8faae038621ded884d633
    role: context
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
  - path: history/records/endocytosis/2026-10-06T065044Z-codex-9f1db4.yaml
    sha256: c5c1245907f0210e25891f986e2e8c29dbf2ef1be1890ee9367b1be5f127240e
    role: context
  - path: history/records/endocytosis/2026-12-14T072803Z-codex-5eda9e.yaml
    sha256: f836d441f80f09a56f9b77ef681871004664a9edb43c1577524f770c9919e9b7
    role: context
  - path: history/records/endocytosis/2026-12-27T183919Z-codex-95c53d.yaml
    sha256: 811e7e585d7244a4a28e9f574068a03b68bd33475b931c483a1918bff6b8fe52
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: cfbdc880c23f3ea442076b03d70b11d0105ef6bbba433f38e2394f75dea04a5c
    role: context
  - path: pages/category/ecology.html
    sha256: 52cc1a9f536173124d6c7aac5046d67611d15ae01ec9ce4c21ad915ead05fbf7
    role: context
  - path: pages/category/environment.html
    sha256: 9929fbc846a994ad739d2a8e94dcfa93bcdf24d8834a14875ad7b5d3d72b4230
    role: context
  - path: pages/category/genomics.html
    sha256: 86d90edeecb45488f5b1699e7097f90891f414f99e14bf03416a6fae663d3934
    role: context
  - path: pages/category/metabolism.html
    sha256: 3f318e275675f5f6725b717447e3c27e3072ca57d3555a45226ba7d763b38dd1
    role: context
  - path: pages/category/morphology.html
    sha256: 014267745805cd8d56069003ed6840e216c471c389815ee88b6bf5caf63d263b
    role: context
  - path: pages/category/observation.html
    sha256: e5e992f9184a1a4b7f34b3489ea13b9d5b4a94b6aa38da018c3d2d11832b508f
    role: context
  - path: pages/category/other.html
    sha256: c0ee2cce99ba72102b3419e36bf8334f51d8f9cc9af71989cac4607bd7e2775b
    role: context
  - path: pages/category/physiology.html
    sha256: 2bea060996a35c0c8ce61cc1640bc0f13b854ac72f8a5689ab907f2daa541d7b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 4d96c3e244210141edf18bf5924a162763959f24beff8c39057dce57de93edaa
    role: context
  - path: pages/category/upper.html
    sha256: 3f261f45959e9a0422a3fab1b916f105c6bf182c5d761a6761abe6222c2c23fe
    role: context
  - path: pages/data/traits.json
    sha256: 7f7805f3a192d9d308beaddf239c0434de6962f37be89f0a7f87574692308ae7
    role: context
  - path: pages/graph.html
    sha256: a99d97e14e138828512bcb855e9b6d843a941a121cdfab2811833dadc6961220
    role: context
  - path: pages/index.html
    sha256: 58fb933716e088364f5eb2274ec048e0c583171e37b9c0e0fd05fb52e7999e35
    role: context
  - path: pages/map.html
    sha256: a800dfd3142dba7564a03547c09880e086340798a0688f54253be345eb6f6ab8
    role: context
  - path: pages/sequence-map.html
    sha256: c60ca9f1d6b290e1caec2a9050f7084246b3d61702798c38afbaa801e45b1a8e
    role: context
  - path: pages/traits/physiology/endocytosis.html
    sha256: b9307cf125273f0fa5b99361730e3956d44db72e0850b377f41cfbcf583d5232
    role: context
  - path: pages/umap.html
    sha256: f95aec70be314f37aff390404c96199c53337daa11de1e2248d02883569335c1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c9f721e83ad8f241fa55946eae13df0121f3e7f52201f3b53e3a2e38c49e8f5e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f066b74d8e5deb212dbe1b4eb48e7c32f903375cc2d60f5f20f6aec067350ec5
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 03a98aaf7e6488e2130100f05b584f6314bfb93b12118ff4558874b61c2523cc
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 53ba94fde086e716d7e9b35c4351a58690c80ca3f3fc24f9077783d675d49c66
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 39fee70dd57d27d655293d6846d1edf350d6fd9a8ce283c39973590d44c83ee1
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: edb0ecc20c66a43b6aa6166c7cb638b15b25c59d732f5728b6e02b854efaa610
    role: context
  - path: research/endocytosis-causal-research-2026-12-14.md
    sha256: 63a4fb75a955efa683b565097b9f01d21fb8fbaa7e4c22d0bb397644fde29e6e
    role: context
  - path: research/endocytosis-causal-sources-2026-12-14.json
    sha256: 01e7d778ffed9e33642dce2e80546058934d1b67454e5f4ee57a6df14a5d2934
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
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/phagocytosis-causal-sources-2026-12-14.json
    sha256: ed3a1d7fed73fe99ec14364e4c46d056d4abad8cf2cc00811b2d1a16acd060e6
    role: context
  - path: research/phagocytosis-formins-sources-2026-12-27.json
    sha256: 2f882ae8b20e01181153aebab3e81b0fb61c1ad165bdfa96e6399d5eb11c102f
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
    role: context
  - path: reviews/structured/20261214T074642Z-endocytosis-sla2-pip2-uptake/review.md
    sha256: 6614033edbf16feae84cf7378ecc34c870c1e38a53ac6c485f077ba200b010c8
    role: context
  - path: reviews/structured/20261214T074642Z-endocytosis-sla2-pip2-uptake/review.yaml
    sha256: 150d41bc13ca1c1732e31fd43d0078f2ef4f3acb4778be6716859b58bab37807
    role: context
  - path: reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
    sha256: 9a97aa1b6f4e06b2c1fcf14c62ea2d8972ae2674d0bf8fa2a3a17f3640c91099
    role: context
  - path: reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.yaml
    sha256: 6837744fd68b1df7bb8481f25b89daace56935c29f24dc32591e9f6bfb502814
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
  target_id: traitmech:000636
  path: data/traits/physiology/endocytosis.yaml
  label: endocytosis
  ownership_note: Assess fluid uptake and particle engulfment in Dictyostelium as
    separate examples of endocytosis. Check which processes each protein comparison
    supports.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 640 uses. Two new rows match
    the archived Q1ZXK2 and P15064 responses.
  target_ids:
  - traitmech:000636
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The new discussion asks whether RasG acts through ForG. All 1,074 earlier
    discussions are unchanged.
  target_ids:
  - traitmech:000636
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000636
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
  - traitmech:000636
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
  - traitmech:000636
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000636
  command: just validate data/traits/physiology/endocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000636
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
  - traitmech:000636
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
  - traitmech:000636
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000636
  command: just validate-strict data/traits/physiology/endocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 978 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000636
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
  - traitmech:000636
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
  - traitmech:000636
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Twelve new excerpts match archived sources. Figure 6H concerns RasB. The
    two lines in Table 1 have lower mean uptake than their parent.
  target_ids:
  - traitmech:000636
  command: Compare the two studies of ForG with two measurements of RasG function
    and the protein entries
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All five edges retain their endpoints, predicates, descriptions and evidence.
    Both protein rows are present and all five nodes are connected. The other 1,129
    records are unchanged.
  target_ids:
  - traitmech:000636
  command: Compare the embedded graph and both protein examples with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 978 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000636
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000636
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 117 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000636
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
  - traitmech:000636
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the endocytosis row changed. It now reports nine nodes and eight edges across
    two components. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000636
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/endocytosis.yaml
  locator: Definition, endocytosis_amoeba_cups and endocytosis-cup-contributions
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The new graph describes two ways to internalize cargo. Both branches lead
    to the same phenotype. The Sla2 graph is unchanged.
  snapshot_sha256: 6a39b1a6b99cb73f43020ff7e56b287d4bd420da87dad57ddd956a46627346a0
- evidence_id: uptake
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Results on Figures 1 and 3 and separate uptake methods
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The authors describe cup closure around fluid and particles. They report
    a reduction of 46% in fluid uptake rate. Yeast particle uptake reached 55% of
    the control rate.
  snapshot_sha256: 19e84337dcc9dc9815b085067111f6842159d381b8902651b54d5fe9f9bb11b8
- evidence_id: curves
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Original Figure 3B and E–G
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: Each uptake panel reports four independent experiments. The two panels
    use separate tracers and time axes. The rescue comparison in B measures generation
    time.
  snapshot_sha256: 9ef7489b4f7c806cfb16ad28e38e89c498c2729bd3d12b617f7459b04c01dfff
- evidence_id: interaction
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Original Figure 6A–H and corresponding Results
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: A fragment of ForG gives interaction signals with several Ras proteins.
    The particle uptake curve compares cells lacking RasB with controls.
  snapshot_sha256: 003b88168202389b58c3b6ce39ff35d7927194ba41b04dd8d0eabf558af710a7
- evidence_id: rasg
  kind: primary_source
  reference: DOI:10.7554/eLife.20085
  locator: Pages 3 and 5, Table 1 on page 8 and uptake methods on pages 18–19
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: HM1497 and HM1514 gave 55.3 and 67.6 nL per million cells per hour. The
    Ax2 parent gave 114.7. The reported counts for uptake differ from the generation
    time counts. The authors acknowledge an earlier conflicting result.
  snapshot_sha256: 2a199496c218ddd555c07b829da4f072d151883c26b9f4827707d8480c544e1f
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.1098/rstb.2018.0150
  locator: Original observations in a review, Figure 3, page 5 and key on page 3
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The single RasG comparison has lower fluid uptake and fewer new macropinosomes.
    A single star in each panel denotes p below 0.1. Panel d gives p = 0.12 for the
    patch comparison.
  snapshot_sha256: 74b98f1b3fc37fde454fa96cb298a4fcafbffe72113ca9b463feaeef8b6b64e3
- evidence_id: later
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Results for Figure 2F, H and I
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: Cells lacking ForG took up fluid at 71% of the control rate and yeast at
    62.9% of control. The 68% fluid value concerns cells lacking both ForB and ForG.
  snapshot_sha256: 976f4088485ee490e615cb5bdc54e382338b9a7b2da39e7c0253bc4bd303d8ed
- evidence_id: groups
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Original Figure 2, F and H
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The fluid comparison has eight control experiments and three for cells
    lacking ForG. The particle comparison has eight and five. Panel I shows images
    for controls and cells lacking both formins.
  snapshot_sha256: a7c3ff82c6fab4952480f43757a7876f8b1f1acf994dca3cd31a5428a3415532
- evidence_id: forg
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q1ZXK2.json
  locator: Q1ZXK2, entry 102, sequence 1 and domain cross-references
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The reviewed Dictyostelium discoideum reference has locus DDB_G0277175
    and belongs to UP000002195. Its domain matches describe portions of ForG.
  snapshot_sha256: 672d7c5f9965f45180d66af64d869b8b789ea72f24d5a687c51ebe8f7d20cf99
- evidence_id: ras
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P15064.json
  locator: P15064, entry 180, sequence 1 and IPR020849
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The reviewed RasG reference belongs to the same species and proteome and
    maps to DDB_G0293434. The InterPro match identifies the Ras-type family.
  snapshot_sha256: cab925ae7a49c025aebf23173511247efa96fb57f99f29c98707b921628ec5c6
- evidence_id: sources
  kind: record_content
  reference: research/endocytosis-cups-sources-2026-12-27.json
  locator: Source inventory, terms, uptake comparisons and excerpt hashes
  accessed_at: '2026-12-27T18:45:53Z'
  support: supports
  summary: The inventory ties each of twelve excerpts to its archived representation.
    It separates the four articles from their figure files and database annotations.
  snapshot_sha256: 9232f7413f154979760dbe1b2ede997a668a82f9427cf74ef00db685fb751668
assessments:
- assessment_id: identity
  area: identity
  topic: Which organism exhibits the trait?
  outcome: supported
  summary: The amoeba encloses fluid and yeast particles. The yeast particles are
    cargo in this experiment. The earlier example of uptake by yeast concerns a different
    study.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - record
  - uptake
  - curves
- assessment_id: fluid
  area: graph
  topic: Does ForG contribute to fluid entry?
  outcome: supported
  summary: Both studies report lower uptake rates in the absence of ForG. Neither
    the late dextran plateau nor the growth comparison defines that rate. The graph
    preserves residual uptake.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - record
  - uptake
  - curves
  - later
  - groups
- assessment_id: particle
  area: graph
  topic: Does ForG also affect engulfment?
  outcome: supported
  summary: The outcome is uptake of labelled yeast. The two comparisons use their
    own controls. The later SD of 16.0 percentage points applies to relative particle
    uptake. Bacterial clearance and digestion are outside this edge.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - record
  - uptake
  - curves
  - groups
  - later
- assessment_id: rasg
  area: evidence
  topic: How strong is the evidence for RasG?
  outcome: supported
  summary: The two Ax2 derivatives show the same direction of change. A separate plot
    also shows fewer new macropinosomes per unit time. The numerical uncertainty,
    earlier disagreement and patch comparison restrict the conclusion to a contribution
    in the tested backgrounds.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - rasg
  - counts
  - record
- assessment_id: order
  area: graph
  topic: Can the two proteins be placed in order?
  outcome: supported
  summary: The fragment and fluorescence assays support association. They cannot establish
    what fraction of fluid uptake depends on that interaction. The particle measurement
    in Figure 6H tests RasB. Separate positive contributions to fluid uptake fit the
    evidence.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - interaction
  - uptake
  - rasg
  - counts
- assessment_id: grounding
  area: grounding
  topic: Are the references and process terms appropriate?
  outcome: supported
  summary: The two accessions match the species and named loci. IPR020849 covers the
    Ras-type family. A domain match alone would be too broad for ForG. GO:0044351
    covers fluid capture and GO:0006911 covers engulfment.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - forg
  - ras
  - sources
  - record
- assessment_id: scope
  area: provenance
  topic: Which results are independent?
  outcome: supported
  summary: Each primary article and its figure images count as one source of observations.
    Williams et al. include experimental results within a review and share authors
    with the Veltman study. The agreement does not establish independent laboratory
    replication.
  target_ids:
  - traitmech:000636
  evidence_ids:
  - sources
  - counts
  - rasg
  - curves
  - groups
findings: []
actions: []
links:
- research/endocytosis-cups-sources-2026-12-27.json
- research/endocytosis-cups-research-2026-12-27.md
- history/records/endocytosis/2026-12-27T183919Z-codex-95c53d.yaml
- research/endocytosis-causal-sources-2026-12-14.json
- research/endocytosis-causal-research-2026-12-14.md
- research/macropinocytosis-causal-sources-2026-12-14.json
- research/phagocytosis-causal-sources-2026-12-14.json
- data/traits/physiology/pinocytosis.yaml
- data/traits/physiology/phagocytosis.yaml
- data/traits/physiology/macropinocytosis.yaml
- reviews/structured/20261214T074642Z-endocytosis-sla2-pip2-uptake/review.yaml
- reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
- reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.yaml
limitations:
- The figures and relevant sections were inspected from local copies. Raw measurements,
  underlying movies and exact sequences in each assay stock were outside scope.
- The studies leave open whether RasG acts through ForG. The earlier conflicting fluid
  uptake study was not independently checked.
- The assessment covers the new amoebal graph. It checks preservation of the yeast
  graph and leaves its existing limitations in place.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- amoebae
- endocytosis
```
