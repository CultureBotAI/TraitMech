# Why does a Caulobacter cell bend in a circular chamber?

- Review: 20261227T111020Z-caulobacter-chamber-curvature
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T11:02:19Z
- Finished UTC: 2026-12-27T11:10:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The growing rod began to bend on reaching the wall. The bend remained after release and gradually diminished if growth continued. The distribution of new wall material in the confined cells remains unknown.

## Scope And Provenance

Assess the physical origin of bending during confinement and what can be inferred from the release comparison.

Selection: The existing graph describes crescentin. The same paper reports an independent physical constraint on growth in cells without crescentin.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d485a2d16361d39d133fd1f91f8b72b5d45acf11.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000670 | data/traits/morphology/curved_shaped.yaml | maintained | curved shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000670 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000670 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000670 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000670 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000670 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000670 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000670 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000670 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000670 | The UniProt audit reported no findings for 630 uses. |
| ground nodes | passed | True | METPO:1000670 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000670 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000670 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000670 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000670 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000670 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000670 | The new discussion links to the contact graph and asks why the bend persists after release. |
| validate history | passed | True | METPO:1000670 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000670 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000670 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000670 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000670 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000670 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000670 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000670 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000670 | All 969 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000670 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000670 | Six negative controls failed as expected. The physical graph has a directed path from each node to its grounded trait. The preexisting molecular graph is unchanged. |
| source check | passed | True | METPO:1000670 | All five excerpts match the article. The reported onset of bending and the separate release comparisons appear in the Results accompanying Figure 4. The caption identifies the derivative. |
| rendered | passed | True | METPO:1000670 | The page matches both graphs with ten node occurrences and eight edges. The discussion links to the new graph. The original molecular graph is unchanged in the rendered data. |
| taxonomy | passed | True | METPO:1000670 | All 969 examples resolved. The strain label now agrees with the taxonomy. The other 89 label differences were present before the change. |
| qc | passed | True | METPO:1000670 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000670 | All 221 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000670 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000670 | Both versions give the same 20 recommendations for pH and salinity traits. Only the curvature row changed. The priority tool counts the two distinct graphs as two components. The connectivity report finds one component within each graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What shape did the authors observe?

identity: supported. Targets: METPO:1000670.

The rod bent along its length in the chamber. Following an arc need not produce a closed ring. The trait definition covers the bend.

### What connects the boundary to the bend?

evidence: supported. Targets: METPO:1000670.

The rod first lengthened and only began to bend when it touched the wall. The direction of bending generally followed the wall. The authors ascribe this behavior to confinement.

### Did the two graphs describe the same cells?

scope: supported. Targets: METPO:1000670.

The graphs refer to one lineage. The chamber experiment used CJW1819, a derivative that lacks crescentin. The physical explanation applies to these elongating cells. It makes no claim that unconstrained CB15N cells require contact to bend.

### How specific are the growth and contact terms?

grounding: supported. Targets: METPO:1000670.

GO:0009826 represents growth along an axis. PATO:0001961 denotes physical contact. Both nodes lead to METPO:1000670. The record and paper identify what touches what and under which conditions.

### Does the cell straighten immediately on release?

evidence: supported. Targets: METPO:1000670.

The authors report gradual straightening in growing cells. The persistence during growth arrest argues against immediate elastic recoil and ties loss of the bend to growth over the observed period.

### How does the chamber change growth on opposite sides of the cell?

evidence: unknown. Targets: METPO:1000670.

A change in local wall extension could account for persistence. The Figure 3 measurements cannot supply a spatial profile for the confined cells in Figure 4. The paper gives no direct measurement of that profile in the chamber.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/curved_shaped.yaml; Crescentin graph, chamber contact graph and release discussion | supports | One graph concerns ordinary curvature in the parental lineage. The second concerns the bend acquired during confinement. The discussion separates recovery after release from the onset of bending. |
| prior | reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml; Longitudinal curvature and unequal extension | context_only | The earlier review examined the parent and the Figure 3 comparison. The wall measurements do not concern the rods in the chamber experiment. |
| contact | DOI:10.1038/emboj.2009.61; Cabeen et al. (2009), Results on growth under confinement and Figure 4A caption | supports | The cells lacked crescentin and continued to elongate. The authors observed bending when the rod reached the boundary and describe its usual direction along the wall. |
| release | DOI:10.1038/emboj.2009.61; Results for Figure 4B and C, caption and Microchamber experiments | supports | Cells kept their bend immediately after release. Continuing growth accompanied gradual straightening. The bend persisted under growth arrest. The caption identifies observations at two and four hours for growth and at one and 9.5 hours for arrest. |
| interpretation | DOI:10.1038/emboj.2009.61; Discussion of the mechanical model and Figure 3 comparison | context_only | The authors propose a growth gradient for curvature. Measurements of wall insertion on opposite faces came from a separate comparison. A contact force and a local growth gradient were not measured in the confined cells. |
| strain | UniProtKB:A0A0H3CD98; Organism name, strain labels and taxonomy identifier | supports | CB15N and NA1000 refer to the parent. Figure 4 of the paper identifies CJW1819 as its derivative. |
| elongation | GO:0009826; Unidimensional cell growth | supports | The term covers an increase in size along one axis. Elongation brings the rod to the chamber boundary. |
| contact-term | PATO:0001961; In contact with | supports | The quality describes one entity touching another. The node description names the elongating cell and the chamber boundary. The causal interpretation comes from the primary study. |
| inventory | research/curved_shaped-confinement-sources-2026-12-27.json; Article passages, taxon and terminology | supports | The inventory gives the five excerpts and distinguishes the original study from the strain authority. All observations of confined cells come from one study. |

## Limits And Additional Notes

- Reviewed the primary article text and caption. The original Figure 4 images and Supplementary Movie 2 were not inspected.
- The study reports bending at the wall and compares cells after release. Direct measurements of contact force and of insertion along opposite sides of these particular rods are lacking.
- This graph concerns CJW1819 under confinement. It makes no claim about ring closure or the cause of ordinary curvature in the CB15N parent.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T111020Z-caulobacter-chamber-curvature
kind: record
repository: CultureBotAI/TraitMech
title: Why does a Caulobacter cell bend in a circular chamber?
started_at: '2026-12-27T11:02:19Z'
finished_at: '2026-12-27T11:10:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the primary text and caption with the strain
    authority, the previous review and the rendered graphs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The growing rod began to bend on reaching the wall. The bend remained after
  release and gradually diminished if growth continued. The distribution of new wall
  material in the confined cells remains unknown.
scope:
  description: Assess the physical origin of bending during confinement and what can
    be inferred from the release comparison.
  selection: The existing graph describes crescentin. The same paper reports an independent
    physical constraint on growth in cells without crescentin.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000670
  exclusions:
  - target: Quantitative force and growth profiles
    reason: The reported chamber experiment did not measure these quantities.
source:
  git_revision: d485a2d16361d39d133fd1f91f8b72b5d45acf11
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
    sha256: 0a5e5e19653df3b6371640151706062de27aae7956219ba3de4d444cd6a3711e
    role: context
  - path: app/dashboard/priority.json
    sha256: 7c939f521f249a0a29cef5df9a20c61939dc5fec787bb50584de8a6fc593b5c9
    role: context
  - path: app/discussions/data.js
    sha256: 74938c01442de694fd55a307e05ee19855ec9310dae7042a9329cc751dc6615a
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/coverage.png
    sha256: 3f819cc121965c575dc51c1769ef8f18018db421a1eab77cd171cf19baa90cd7
    role: context
  - path: dashboard/index.html
    sha256: f40bdd685b94e60e6fb044dfc309ca8e7726f70293b1fd831af99fcce1ce42a3
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/bacillus_shaped.yaml
    sha256: d7df1bcb6ed0d0e7003b9f7281b590001f2df73dea53230abf6476c5a68e0868
    role: context
  - path: data/traits/morphology/branched_shaped.yaml
    sha256: c1cde43d5f71cf6df947cf1c403d67dad69e8d7209ec85a8a030f5067f4bd649
    role: context
  - path: data/traits/morphology/cell_shape.yaml
    sha256: 114d69bcf7fae118acbf3693c1c7111bf775c0d5108f9edb78d16ae06d241b22
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: data/traits/morphology/crescent_shaped.yaml
    sha256: 35e0fe4fbed38e7711ded3c3d7aed5fefbdbfe369824777f70a684c08b82d084
    role: context
  - path: data/traits/morphology/curved_shaped.yaml
    sha256: cc61e57190259f4d7211ed13ee4dd8feae178af3d474c7c3e108b433f5703c0e
    role: target
  - path: data/traits/morphology/filament_shaped.yaml
    sha256: 16c398203b83135f7d7857960290e5688f9b53d753c69d7f2e0638d77468925c
    role: context
  - path: data/traits/morphology/mycelial_growth.yaml
    sha256: 541aa739f6c217ec385d8b5689e4d6431aebec21f555859c2a11b24994f1e797
    role: context
  - path: data/traits/morphology/ring_shaped.yaml
    sha256: 825971067085c060456f14e1f4bd9ba3e925e16ccb032c7e7ac6270083b07184
    role: context
  - path: data/traits/morphology/rod_shaped.yaml
    sha256: 4980dd983ae38e9630caef91da4d5cea72143c76bd3c50579ca825b4607ab261
    role: context
  - path: data/traits/morphology/vibrio_shaped.yaml
    sha256: 639c0e2485b81957cb2cba8ff5f3a5b975b6a77ccf777c2209dedb0b33dd96e1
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
  - path: history/infrastructure/backfill_canonical_examples_444/2026-12-17T152248Z-codex-e9681c.yaml
    sha256: 3daa007b02022839b79d04a6e38ed78bda839e6c6d71b4ac2756c723b602bf6b
    role: context
  - path: history/records/curved_shaped/2026-12-18T125407Z-codex-6f113d.yaml
    sha256: a5c40324f74bf2c550a51e049e283b69be8ea2f5565f45a3fdad2e1f76c6d449
    role: context
  - path: history/records/curved_shaped/2026-12-27T110412Z-codex-9759dc.yaml
    sha256: 438d359981c2f818cdfe54accdfdcf5f0aa0c5340997e55c4dfcefd2474af3bd
    role: context
  - path: history/records/filament_shaped/2026-09-15T062301Z-codex-0958c4.yaml
    sha256: 8aef423c3ca72f6214ee025f1c80273dc77b092eef5b070c502157113e770683
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 7e93d48a3b306c725166f6f739a03b47dcf2e44e1532f17e3bfb8f49e7c849e0
    role: context
  - path: pages/category/ecology.html
    sha256: 8d021f9f1de178debbe40d40dada137bcc19626b82ac67832c3032e20ea2856c
    role: context
  - path: pages/category/environment.html
    sha256: 84eb9bed8ace883efb4d501650d8ef1aa825ec0da2c3626f63d364f7311218e2
    role: context
  - path: pages/category/genomics.html
    sha256: 8a440f6a122c093b3cb22a32acfc247333b17e26c431b0b2c967df8d648932d6
    role: context
  - path: pages/category/metabolism.html
    sha256: b332205ebdd3fac1c8959dc3c8661b8180bd190d9f05dac5449075469909338b
    role: context
  - path: pages/category/morphology.html
    sha256: 533b6ebe3a4b9b41d09edde4af711619c0f04515a9c9dd3af552d1e0fd3fe8d2
    role: context
  - path: pages/category/observation.html
    sha256: 8ad58cc10b22e2cef039589ecd845e1c45a28c26c87d54b19b90d4efbe8707e6
    role: context
  - path: pages/category/other.html
    sha256: 0de3a546e62a3c6918dab57cfeff843af16dad1c1b89f9e09237428ac0dbd97f
    role: context
  - path: pages/category/physiology.html
    sha256: 20bc63a29700f610483f05828a787bfd45f21c57d3e7f504e3ec85a7606da70a
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 02ba03b2c4ba5205366205a7bcc2cb9d47e96aa13816b9ded5dffe074b824b4c
    role: context
  - path: pages/category/upper.html
    sha256: 146d6486dd137eb9fc090b9c3f332ef887188daaac5bcdfcf0eca641611430c9
    role: context
  - path: pages/data/traits.json
    sha256: 9296e807aa676f3cfa51a46a7a5a97699fa08fff29ac619bc1977fa625074dac
    role: context
  - path: pages/graph.html
    sha256: 0ed278f76e551c6b08151470304fb009e1c50b4becdea33fb69cc178aecd6860
    role: context
  - path: pages/index.html
    sha256: 7062af4b5e91e45488c76d22b3b1a545ae652520bc592b167990c1c2bc584309
    role: context
  - path: pages/map.html
    sha256: 5cb4dfb12a431faac900eeefe82b3b93e7534c7d68df35e79237e3486338bbfa
    role: context
  - path: pages/sequence-map.html
    sha256: 75320368e373ad3a311b6ba3067a41ca7c287a6ba10168c21bd6fa76e887c455
    role: context
  - path: pages/traits/morphology/curved_shaped.html
    sha256: 682fb9f9e78bb8a45993ab37a623d14c3a2aff7960f29436b618f145a70b95cf
    role: context
  - path: pages/umap.html
    sha256: c1268b4e1980d9ebb4992ebefae49ea2da26d469aeb0a84f2b4f33ba88fa3504
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 63c14ea1c5be945bd753a34701ae44f64736517e20c644770a2da9233ddb6420
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 06fbe8788a0c98f2ac8432de8bc5137863872ec3e0fdaea8555f3e5cdedb9a2c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 06216eb1c1301e8c40ea0b2fc27c2a27820c0b62749745b7d6f689d2187efda3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4a4d457137ea160fb979ded2cd1ec6580a4278136c8b2b734286b0e5a6cdfc48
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
    sha256: 6ad5d41b9f5da81926c30e2a0fced7a3347126f4df921417e1079dd8dbef1651
    role: context
  - path: research/acetoclastic-causal-sources-2026-12-11.json
    sha256: 8220ef045331be213be8033f30bd9971715136694a6f9be3758130a0f86a5a5a
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
    sha256: 6a04d693baebbf84d22085f4959638860006075aba0087c358225a6678f26fc8
    role: context
  - path: research/cell_width-causal-research-2026-12-17.md
    sha256: 47f3c4c6456de5f0847b66d239ab90deb78c4491962df01292e824fa182b54c9
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/crescent_shaped-causal-research-2026-12-17.md
    sha256: 3b682f01e45a7fbfe9703f9792e5af476d8cca829d4f10f77b0704d4c3a19029
    role: context
  - path: research/crescent_shaped-causal-sources-2026-12-17.json
    sha256: 6a456c12e71d3f631726a3b5e3fb2d35d54311b9f9899eb929e6b7b96e47edca
    role: context
  - path: research/curved_shaped-causal-research-2026-12-18.md
    sha256: de369ebef95918fc475957ab343b8e843aa37e2f1a806148fb631856c2a772fe
    role: context
  - path: research/curved_shaped-causal-sources-2026-12-18.json
    sha256: 6aafb8191e09c97adcf930a26de07ff3a1ba054c75a845cc591dabb5866e191e
    role: context
  - path: research/curved_shaped-confinement-research-2026-12-27.md
    sha256: 3c51ce6fc9aa11a858179430a185a9c1d7c39509241a68e7a0717a276026031a
    role: context
  - path: research/curved_shaped-confinement-sources-2026-12-27.json
    sha256: 15a7097785a30070561682fe665754f649653ad31a69448f3d5dc7722a3c2224
    role: context
  - path: research/egg-parasitism-causal-research-2026-12-11.md
    sha256: 36f6cf5b0b2e914e518e1a11103ffea78949dba9fb5ffd2e00ec5b709834d50d
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-research-2026-12-13.md
    sha256: 871e66d90add767b2eb1ae7d476f636700c9c8ba8c0f671e9e0541319c5ca410
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-sources-2026-12-13.json
    sha256: 450e9d6e4b7c4fbfeb514f13715213f4bbb9ed688da23baee46abaa3b564917b
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: research/fungal_sclerotium_formation-causal-sources-2026-12-14.json
    sha256: aaee6e7b85b0fad970730e845726ccf9bfa9c1c708f336cabdd112cdd6d06c1a
    role: context
  - path: research/ph_tropism-causal-sources-2026-12-15.json
    sha256: 4af9655c7f4794c2ec528d1c7dbb8fb8fcd4de75512a54b316c69c3d8509a1bc
    role: context
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/tailed_shaped-causal-sources-2026-12-17.json
    sha256: f267deedd5940d58bda942b1836a8b96888a047d738dd1f267b70ad264023092
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/branched_shaped-deep-research-falcon.md
    sha256: 54a36024522e01f7e19e671aff69ac3494e3d4ec0c50ebcb1e7fd9e84cd6f29d
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_medium-deep-research-falcon.md
    sha256: e448b3c7b036d10353825d73e59478db816bac9d4cefd6850dc022419003f06c
    role: context
  - path: research/traits/morphology/cell_width_small-deep-research-falcon.md
    sha256: 42b0011b954ec79a7f08453ad97cd1cf8754c96a682eb1902b1ef97bd2cbcace
    role: context
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/coccobacillus_shaped-deep-research-falcon.md
    sha256: dc3785ad5f126d2e3dc9839ce566eaf44d5e8421fc346bf4516d0dbe62118d09
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/crescent_shaped-deep-research-falcon.md
    sha256: 7be7b459661d321727d8000fa47f87dcba284695b3dff2a2c3a7fd757f884f1d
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
  - path: research/traits/morphology/gram_negative-deep-research-falcon.md
    sha256: 9fb19e9d1299538218d2de9f3bc92c5469c20a84216b7798370d21336396227b
    role: context
  - path: research/traits/morphology/helical_shaped-deep-research-falcon.md
    sha256: 3f688e0def506cf3a98799f366800b0e41b6f8f3d9f5a6e50f05d8140f7896d8
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/mycelial_growth-deep-research-falcon.md
    sha256: 01c32a0215146cd24ec8a90f4591957d62c9a9f29a2c2d41aaa9e7d29042c932
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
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
  - path: research/traits/morphology/spirochete_shaped-deep-research-falcon.md
    sha256: 77b2be9e88631d4d0a0dfa857b2aa0bbfebd92e21db45408813ee3d1a2a49176
    role: context
  - path: research/traits/morphology/spore_shaped-deep-research-falcon.md
    sha256: 86eb00d4c6011bc30d54e9ced9d75013d2d27fdb049bdea8b5ae621bab696f36
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/staphylococcus_arrangement-deep-research-falcon.md
    sha256: 83d2d64b73f406681ef309cc7f24f0c5e8de474d000eb598efd77df90c4e3731
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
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
  - path: research/traits/morphology/vibrio_shaped-deep-research-falcon.md
    sha256: 0c3e0c0cb3a894dbfb60309623affde2f0742736ddc4e52190f0addf71b24d59
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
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
  - path: reviews/structured/20261025T130000Z-cycle4-stage5-remediated-records-review/review.yaml
    sha256: 0087f8dc82f87dd7b35ff332ba23bee3dfd476dd3ff6bad11a533ed359339612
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
  - path: reviews/structured/20261104T232500Z-cycle10-stage5-remediated-records-review/review.yaml
    sha256: 2d6e1d9765a881cb78681230f83e9c59de0e669ccf7d700224f028201409795b
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.md
    sha256: da3707b72074217ea261dca9a38359c16d8dada5a745a6232862eada5feda769
    role: context
  - path: reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml
    sha256: 1da4493c2d78067ca0dbd24b50f2d19eb52a7e85965336013f33d004f705c912
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_adhesive_column_trait.py
    sha256: c80ea2ef0d9c43c6e6d8c0466cd874c20f9beb2d4afa235fd69b4f6e1e547729
    role: context
  - path: scripts/add_adhesive_knob_trait.py
    sha256: c3db7e4c15b388943ee52ba5e532551a163013165a1e8c1b7cdf095cd8edc859
    role: context
  - path: scripts/add_adhesive_net_trait.py
    sha256: ad6bd9ab13449fb7adb74db66650278bbaf74c1110d69e6c066a2c88e279c63d
    role: context
  - path: scripts/add_coenobium_formation_trait.py
    sha256: f5a158fcc7be20ee0dca037427c5f34562715d789cbaaa9f3c276b95c2659f38
    role: context
  - path: scripts/add_false_branching_trait.py
    sha256: 12dd727917e410e92e21006506926a6b51560e9ef0711623e905626ac851b3e5
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
    role: context
  - path: scripts/add_fungal_conidiation_trait.py
    sha256: ff77e2db95478e2119db2b5f2602e981ed72d5fc7d5f6753102be0c2c34fc972
    role: context
  - path: scripts/add_fungal_hartig_net_formation_trait.py
    sha256: 836d708804e9bf18f8e91d6aede36c5b1f4d9b673b0f3e00092ca688e49214a9
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
    role: context
  - path: scripts/add_fungal_nematode_trap_formation_trait.py
    sha256: df8b984d5368094578dade6774595a8cf7c62583b2820dc9054fd91b5b4e0892
    role: context
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
    role: context
  - path: scripts/add_fungal_rhizomorph_formation_trait.py
    sha256: c3cb9a12507133e3cc2c43eec9bc3830f6ce6964a9a0dbf48b2f579522e969b9
    role: context
  - path: scripts/add_fungal_sclerotium_formation_trait.py
    sha256: 26d84dbf01ff3ea10c835aa6831441a6742097a1c8ea877d6e49b7e0dbeac7a9
    role: context
  - path: scripts/add_holdfast_trait.py
    sha256: 662a17a23260c18f77649d09a45582a433fb357795b906ca1ae205f9ac551de6
    role: context
  - path: scripts/add_hormogonium_formation_trait.py
    sha256: eb4081d388127fe1e048b60742f73b7d5ef495d335c849356d80af8e4c063956
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
    role: context
  - path: scripts/add_palmelloid_formation_trait.py
    sha256: 451f36e0648aa1f7d0a82010cba249b17479c370ad51d0f64f3da8d60b54b6bf
    role: context
  - path: scripts/add_pseudohyphal_growth_trait.py
    sha256: 17bc335a28e9a47687b096d29443b1d272717b0c3a9a51a5a641dee6934df26e
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
    role: context
  - path: scripts/add_sos_response_trait.py
    sha256: 75b01e4ad8065f723c9210652d85755145e45cb05f6f62bea449b5ecc0f5bbe2
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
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
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/migrate_uniprot_instance_groundings.py
    sha256: 07d2a5405cff5857239757e0a3791f411b1d25709a5760c1e49553eed066993d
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
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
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
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: ea54832420148f6a6d7eea903e6149676dde30f99991138841b6568adf42d25d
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
  target_id: METPO:1000670
  path: data/traits/morphology/curved_shaped.yaml
  label: curved shaped
  ownership_note: Check the observed onset and persistence of bending under confinement
    in Caulobacter. Keep contact with the chamber separate from the crescentin pathway
    and ring closure.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 630 uses.
  target_ids:
  - METPO:1000670
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The new discussion links to the contact graph and asks why the bend persists
    after release.
  target_ids:
  - METPO:1000670
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000670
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
  - METPO:1000670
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
  - METPO:1000670
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000670
  command: just validate data/traits/morphology/curved_shaped.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000670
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
  - METPO:1000670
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
  - METPO:1000670
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000670
  command: just validate-strict data/traits/morphology/curved_shaped.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 969 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000670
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
  - METPO:1000670
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Six negative controls failed as expected. The physical graph has a directed
    path from each node to its grounded trait. The preexisting molecular graph is
    unchanged.
  target_ids:
  - METPO:1000670
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All five excerpts match the article. The reported onset of bending and
    the separate release comparisons appear in the Results accompanying Figure 4.
    The caption identifies the derivative.
  target_ids:
  - METPO:1000670
  command: Recheck the primary article, strain identity and terminology
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page matches both graphs with ten node occurrences and eight edges.
    The discussion links to the new graph. The original molecular graph is unchanged
    in the rendered data.
  target_ids:
  - METPO:1000670
  command: Compare the rendered page, discussion index, priority table and trait export
    against the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 969 examples resolved. The strain label now agrees with the taxonomy.
    The other 89 label differences were present before the change.
  target_ids:
  - METPO:1000670
  command: Compare canonical examples with the local July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000670
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 221 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000670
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
  - METPO:1000670
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the curvature row changed. The priority tool counts the two distinct graphs
    as two components. The connectivity report finds one component within each graph.
    The two assertions failed on the same lines for both revisions.
  target_ids:
  - METPO:1000670
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/curved_shaped.yaml
  locator: Crescentin graph, chamber contact graph and release discussion
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: One graph concerns ordinary curvature in the parental lineage. The second
    concerns the bend acquired during confinement. The discussion separates recovery
    after release from the onset of bending.
  snapshot_sha256: cc61e57190259f4d7211ed13ee4dd8feae178af3d474c7c3e108b433f5703c0e
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml
  locator: Longitudinal curvature and unequal extension
  accessed_at: '2026-12-27T11:10:20Z'
  support: context_only
  summary: The earlier review examined the parent and the Figure 3 comparison. The
    wall measurements do not concern the rods in the chamber experiment.
  snapshot_sha256: 1da4493c2d78067ca0dbd24b50f2d19eb52a7e85965336013f33d004f705c912
- evidence_id: contact
  kind: primary_source
  reference: DOI:10.1038/emboj.2009.61
  locator: Cabeen et al. (2009), Results on growth under confinement and Figure 4A
    caption
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: The cells lacked crescentin and continued to elongate. The authors observed
    bending when the rod reached the boundary and describe its usual direction along
    the wall.
  snapshot_sha256: 4302b881f434f7633cccbcff93cdada97aab54130e7325ae24f6e24fc862f237
- evidence_id: release
  kind: primary_source
  reference: DOI:10.1038/emboj.2009.61
  locator: Results for Figure 4B and C, caption and Microchamber experiments
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: Cells kept their bend immediately after release. Continuing growth accompanied
    gradual straightening. The bend persisted under growth arrest. The caption identifies
    observations at two and four hours for growth and at one and 9.5 hours for arrest.
  snapshot_sha256: 4302b881f434f7633cccbcff93cdada97aab54130e7325ae24f6e24fc862f237
- evidence_id: interpretation
  kind: primary_source
  reference: DOI:10.1038/emboj.2009.61
  locator: Discussion of the mechanical model and Figure 3 comparison
  accessed_at: '2026-12-27T11:10:20Z'
  support: context_only
  summary: The authors propose a growth gradient for curvature. Measurements of wall
    insertion on opposite faces came from a separate comparison. A contact force and
    a local growth gradient were not measured in the confined cells.
  snapshot_sha256: 4302b881f434f7633cccbcff93cdada97aab54130e7325ae24f6e24fc862f237
- evidence_id: strain
  kind: authority
  reference: UniProtKB:A0A0H3CD98
  locator: Organism name, strain labels and taxonomy identifier
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: CB15N and NA1000 refer to the parent. Figure 4 of the paper identifies
    CJW1819 as its derivative.
  snapshot_sha256: 5f4e26e630d22d08a60c94ebccdb1a1ab4a1baa96c57bfb39cb0be46c6603649
- evidence_id: elongation
  kind: authority
  reference: GO:0009826
  locator: Unidimensional cell growth
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: The term covers an increase in size along one axis. Elongation brings the
    rod to the chamber boundary.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: contact-term
  kind: authority
  reference: PATO:0001961
  locator: In contact with
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: The quality describes one entity touching another. The node description
    names the elongating cell and the chamber boundary. The causal interpretation
    comes from the primary study.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: inventory
  kind: record_content
  reference: research/curved_shaped-confinement-sources-2026-12-27.json
  locator: Article passages, taxon and terminology
  accessed_at: '2026-12-27T11:10:20Z'
  support: supports
  summary: The inventory gives the five excerpts and distinguishes the original study
    from the strain authority. All observations of confined cells come from one study.
  snapshot_sha256: 15a7097785a30070561682fe665754f649653ad31a69448f3d5dc7722a3c2224
assessments:
- assessment_id: identity
  area: identity
  topic: What shape did the authors observe?
  outcome: supported
  summary: The rod bent along its length in the chamber. Following an arc need not
    produce a closed ring. The trait definition covers the bend.
  target_ids:
  - METPO:1000670
  evidence_ids:
  - record
  - contact
- assessment_id: driver
  area: evidence
  topic: What connects the boundary to the bend?
  outcome: supported
  summary: The rod first lengthened and only began to bend when it touched the wall.
    The direction of bending generally followed the wall. The authors ascribe this
    behavior to confinement.
  target_ids:
  - METPO:1000670
  evidence_ids:
  - contact
  - contact-term
  - elongation
- assessment_id: strain-scope
  area: scope
  topic: Did the two graphs describe the same cells?
  outcome: supported
  summary: The graphs refer to one lineage. The chamber experiment used CJW1819, a
    derivative that lacks crescentin. The physical explanation applies to these elongating
    cells. It makes no claim that unconstrained CB15N cells require contact to bend.
  target_ids:
  - METPO:1000670
  evidence_ids:
  - contact
  - strain
  - prior
- assessment_id: terms
  area: grounding
  topic: How specific are the growth and contact terms?
  outcome: supported
  summary: GO:0009826 represents growth along an axis. PATO:0001961 denotes physical
    contact. Both nodes lead to METPO:1000670. The record and paper identify what
    touches what and under which conditions.
  target_ids:
  - METPO:1000670
  evidence_ids:
  - elongation
  - contact-term
  - record
  - inventory
- assessment_id: recovery
  area: evidence
  topic: Does the cell straighten immediately on release?
  outcome: supported
  summary: The authors report gradual straightening in growing cells. The persistence
    during growth arrest argues against immediate elastic recoil and ties loss of
    the bend to growth over the observed period.
  target_ids:
  - METPO:1000670
  evidence_ids:
  - release
  - contact
- assessment_id: growth-profile
  area: evidence
  topic: How does the chamber change growth on opposite sides of the cell?
  outcome: unknown
  summary: A change in local wall extension could account for persistence. The Figure
    3 measurements cannot supply a spatial profile for the confined cells in Figure
    4. The paper gives no direct measurement of that profile in the chamber.
  target_ids:
  - METPO:1000670
  evidence_ids:
  - release
  - interpretation
  - prior
findings: []
actions: []
links:
- research/curved_shaped-confinement-sources-2026-12-27.json
- research/curved_shaped-confinement-research-2026-12-27.md
- history/records/curved_shaped/2026-12-27T110412Z-codex-9759dc.yaml
- research/curved_shaped-causal-sources-2026-12-18.json
- research/curved_shaped-causal-research-2026-12-18.md
- reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml
limitations:
- Reviewed the primary article text and caption. The original Figure 4 images and
  Supplementary Movie 2 were not inspected.
- The study reports bending at the wall and compares cells after release. Direct measurements
  of contact force and of insertion along opposite sides of these particular rods
  are lacking.
- This graph concerns CJW1819 under confinement. It makes no claim about ring closure
  or the cause of ordinary curvature in the CB15N parent.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- morphology
- physical-mechanism
```
