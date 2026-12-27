# What triggers the withdrawal of a heliozoan’s projections?

- Review: 20261227T154325Z-heliozoan-projection-withdrawal
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T15:34:39Z
- Finished UTC: 2026-12-27T15:43:25Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Disturbing the liquid around a living Raphidocystis contractilis cell can trigger withdrawal of the projections around its body. Short projections also appear after some preservation treatments. The new graph covers the physical trigger. It leaves the internal source of force and the earlier Stentor control question open.

## Scope And Provenance

Review the third graph, its species example and the distinction between live contraction and preservation effects.

Selection: The earlier parent review left axopodial shortening open. The more specific record identified a study comparing mechanical stimulation with gentle flow.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9bf602692e21f80210639062521f9cdbb0a5fd17.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000729 | data/traits/physiology/cellular_contraction.yaml | maintained | cell body or cytoplasmic projection contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000729 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000729 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000729 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000729 | The UniProt audit reported no findings for 635 uses. |
| ground nodes | passed | True | traitmech:000729 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000729 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000729 | The index now reports the calcium reference for the existing question. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000729 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000729 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000729 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000729 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000729 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000729 | All 432 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000729 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000729 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000729 | All 971 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000729 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000729 | The proposed graph passed. The validator rejected six variations that lacked an example, a valid driver, a causal path, a physical node type, the parent outcome or an excerpt. |
| source check | passed | True | traitmech:000729 | The three edge excerpts match the article. The earlier record excerpt and new calcium excerpt match the primary abstract. The live observation and fixation comparison support different conclusions. |
| rendered | passed | True | traitmech:000729 | The two existing graphs remain unchanged. The new graph shows two connected nodes, one edge and its three excerpts. The new example and updated discussion appear on the page. |
| taxonomy | passed | True | traitmech:000729 | All 971 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000729 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000729 | All 171 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000729 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000729 | Both versions give the same 20 recommendations for pH and salinity traits. Only the priority row for cellular contraction changed. Its recommended action stayed the same. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which part of the cell shortens?

scope: supported. Targets: traitmech:000729.

The living cell shortens its radial projections. That observation meets the parent definition without implying a change in the diameter of the cell body or the coiling of a stalk.

### Does the physical interaction explain the response?

graph: supported. Targets: traitmech:000729.

The authors induced withdrawal by disturbing the medium and found that gentle flow could leave the projections extended. The edge represents the trigger. It assigns neither the source of inward force nor a universal shear threshold.

### What can be read from the images?

evidence: supported. Targets: traitmech:000729.

Figure 1 supports coordinated shortening. The abstract gives 30 frames per second and the methods give 25. Neither describes the elapsed time between the onset and completion of a tracked contraction.

### Can tubulin redistribution establish the source of force?

evidence: supported. Targets: traitmech:000729.

Shortening during preservation can mimic the endpoint. The whole-cell images cover different depths, and the equatorial views each combine five sections. The fixed comparisons cannot establish which event began first.

### How far does the species identification extend?

provenance: supported. Targets: traitmech:000729.

The synonym supports species identity. The taxon cannot establish a shared culture or extend the calcium result to a particular step in the later study.

### Does the added projection example resolve the earlier question about body shortening?

consistency: concern. Targets: traitmech:000729.

The original Stentor graph still depends on the earlier manuscript assessment. The heliozoan observation cannot resolve the missing control comparison.

## Findings

### yan-original-asset-assessment: Figure 6 panels and supplementary controls still need review

major / open / confirmed; issue key: cellular-contraction-yan-original-asset-assessment.

The earlier assessment left the comparison between the Figure 6J caption and the plotted controls unresolved. The new projection example gives no evidence about the original Stentor panels, cross-depletion or antibody specificity.

## Recommended Actions And Acceptance Checks

### inspect-yan-original-assets

Inspect the published Figure 6 images and supplementary controls, then reassess both contributions.

- Match the files to the published study. Inspect Figure 6 alongside the caption and supplementary controls.
- Resolve or retain the Figure 6J discrepancy and document specificity, cross-depletion and replication limits. Preserve the distinction between reference sequences and assay stock.
- Save a linked review under the same issue key and predecessor identity. Use the guarded writer, history and regenerated products for any corrections.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| parent | data/traits/physiology/cellular_contraction.yaml; The three graphs and the cellular contraction mechanism discussion | supports | The parent definition includes active shortening of a projection. The first two graphs are unchanged. The new graph illustrates a physical stimulus for withdrawal of the axopodia. |
| child | data/traits/physiology/rapid_axopodial_contraction.yaml; Parent link and the physical graph for rapid axopodial contraction | supports | The specific record identifies the same response and its scope. The parent graph concerns how far the projections extend, without adopting a speed criterion. |
| live | DOI:10.4467/16890027AP.20.001.12157; Video microscopy, Results and Figure 1A–B on pages 3 and 4 | supports | The cell drew in long projections around its body after a disturbance of the medium. The Results report less than a tenth of the initial length. Some tips extend outside panel A. The fraction comes from the text. |
| flow | DOI:10.4467/16890027AP.20.001.12157; Pages 3 and 5, Figure 3 and Discussion on page 8 | supports | The authors identify fluid shear as the stimulus. Gentle flow did not elicit rapid withdrawal. Flow through the chamber does not measure the stress on a particular cell. |
| preservation | DOI:10.4467/16890027AP.20.001.12157; Results on page 5 and Figure 4A–D on page 6 | supports | Three preservation conditions left short projections. Panel D shows extended projections. A fixed cell with short axopodia is ambiguous without the live comparison. |
| structure | DOI:10.4467/16890027AP.20.001.12157; Figures 2B, 5 and 7 on pages 4, 7 and 9 | supports | A section shows a six-member microtubule bundle. The tubulin signal extends along the radiating projections before withdrawal and concentrates near the edge of the cell afterward. The whole-cell images combine 192 and 87 sections respectively. |
| calcium | DOI:10.2108/zsj.20.1367; PubMed 14624035, abstract, first two sentences | context_only | Khan et al. report induced contraction under the older species name and a requirement for extracellular calcium. The result pertains to that comparison. It does not establish a molecular step in the later flow study. |
| name | DOI:10.1111/j.1550-7408.1995.tb01581.x; Original species description, Crossref abstract | context_only | The authors describe a pond isolate and contraction during feeding. They gave the species the name Raphidiophrys contractilis. No evidence here connects the later culture to that stock. |
| taxon | source:uniprot:taxonomy-2792838-json; Archived species name and synonym, taxon 2792838 and genus 2126174 | supports | The taxonomy entry and local NCBI taxonomy agree on the species and genus. Both connect the historical name to Raphidocystis contractilis. |
| earlier | reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml; Open finding on Stentor, Figure 6 and supplementary controls | context_only | The earlier assessment left the control comparison and the agreement between the Figure 6J caption and original panel unresolved. This assessment concerns a different cell and measurement. |

## Limits And Additional Notes

- The numerical extent of withdrawal comes from the Results. The published frames do not display all tips or permit a speed estimate.
- The local stress at the surface was not measured. The trigger does not explain how the cell produces an inward force.
- The older species account and calcium comparison were checked at abstract level. A taxonomic synonym cannot identify a stock.
- The earlier Stentor image and control questions and the source of stalk force remain open.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.
- The four source files retain their earlier pending or unverified registration status. The physical driver has a descriptive label. The maintained mapping did not supply an exact identifier.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T154325Z-heliozoan-projection-withdrawal
kind: record
repository: CultureBotAI/TraitMech
title: What triggers the withdrawal of a heliozoan’s projections?
started_at: '2026-12-27T15:34:39Z'
finished_at: '2026-12-27T15:43:25Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source article, six original figures,
    two earlier abstracts, taxonomy and the rendered graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Disturbing the liquid around a living Raphidocystis contractilis cell can
  trigger withdrawal of the projections around its body. Short projections also appear
  after some preservation treatments. The new graph covers the physical trigger. It
  leaves the internal source of force and the earlier Stentor control question open.
scope:
  description: Review the third graph, its species example and the distinction between
    live contraction and preservation effects.
  selection: The earlier parent review left axopodial shortening open. The more specific
    record identified a study comparing mechanical stimulation with gentle flow.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000729
  exclusions:
  - target: New assessment of the Stentor and Vorticella mechanisms
    reason: These graphs and their sources retain their earlier assessment. The outstanding
      Stentor issue is carried forward.
  - target: Protein assignment or calculation of local stress
    reason: The observations establish a physical stimulus and a response. They cannot
      identify a force generator or calibrate the stress on a particular cell.
source:
  git_revision: 9bf602692e21f80210639062521f9cdbb0a5fd17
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
    sha256: d69245d6af3c860e5fc01572c9b28067765d3f76cb553869c87b8d57100156cc
    role: context
  - path: app/discussions/data.js
    sha256: 8aaffcc0b084df2e07eca9ff5602b92fcafecc32fb87f498baf84a5e3412fff4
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
  - path: dashboard/coverage.png
    sha256: 3f819cc121965c575dc51c1769ef8f18018db421a1eab77cd171cf19baa90cd7
    role: context
  - path: dashboard/index.html
    sha256: f9c02364e11640b5bf206cd148e72ffd54900a33614d45a4098c7abe102af978
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 5518c6d7d975a078e61160691573fb888bbf4e14de7beebb8bdbf24a011c7d75
    role: target
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
    role: context
  - path: data/traits/physiology/stalk_contraction.yaml
    sha256: abdb5e4362d1a3b26c0fd27d1afe8bb7547635cf7d985b24f22958f7a74944e2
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
  - path: history/records/cellular_contraction/2026-10-14T223936Z-codex-5fdb55.yaml
    sha256: c27d8cca7a482933849be9451b8be9407cebfca08ea5e0822254d2b0c3f76ea2
    role: context
  - path: history/records/cellular_contraction/2026-10-15T000059Z-codex-057ea1.yaml
    sha256: aa455dfb438d7f42f2c6e287d8faadde6eddcc4655906e69c17deb70d3eed6a8
    role: context
  - path: history/records/cellular_contraction/2026-10-15T035511Z-codex-f2de8f.yaml
    sha256: dfa02434c33fa78f18a6a0e2a4bbf11e6b42ae130cb6d491280e81a1277fd491
    role: context
  - path: history/records/cellular_contraction/2026-12-16T053540Z-codex-2b7a22.yaml
    sha256: d13651f32f895543ae23cd9de8d2bf928d106869456e6ffd5070cd3b5a7caad7
    role: context
  - path: history/records/cellular_contraction/2026-12-26T094952Z-codex-cbef26.yaml
    sha256: a27e7bee280e705464c9c62a0bf0f5d8dc2caa2214b49131b842a7291d3f6c41
    role: context
  - path: history/records/cellular_contraction/2026-12-27T153723Z-codex-e8cb6b.yaml
    sha256: 456c2f21b74d5bbf80b3a105646cdd80f0854277bb9a5e9c58f7e09fc3ede88a
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-08T145708Z-codex-2f9679.yaml
    sha256: 3888a98801b3ad44dc19ef29445f8d433af27a82fcf16d1e7470f19d131c031d
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-14T223943Z-codex-966313.yaml
    sha256: 410b41709cf405543a4acd60c075e0c4e5ad9c51546474f50bead509a6de01f6
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T084148Z-codex-71a579.yaml
    sha256: 5fd83215a683cf769b05bef93d9030ede0a212c9c247b8d693bb0ca34c043038
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T104109Z-codex-0a46c7.yaml
    sha256: 3bed6a9877f00875f0aede249396406c2ba22e1aa1db7ac5789c3c89d33b8a30
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T194131Z-codex-c9b959.yaml
    sha256: d6fd0829344e0abfa278ebac8673612f11335ef20baafc21b1e8b4c443e9dfc2
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T211534Z-codex-cc5873.yaml
    sha256: a3735a529b5b0c76a77e137e8a44014fa35b104b97ec8f5d697c4eded986c833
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
    sha256: 900a10ff0818637ee9e6c66cbb9989e83d9d280f4eda0347b6a68d619b585c60
    role: context
  - path: pages/category/ecology.html
    sha256: 0492980903aa1b4e10c64268a0607d5a94e113193cb130c7255cae1811b738fc
    role: context
  - path: pages/category/environment.html
    sha256: 828f41f85868ebdcdc2d5a855d2d9bdac49dc6ebd3aff42090a33c34071fd85b
    role: context
  - path: pages/category/genomics.html
    sha256: 3f3f2d08c271517f49bee2a363542cc8353b8f3f07f0e9ea19d90338c25b164b
    role: context
  - path: pages/category/metabolism.html
    sha256: f4f55357c7cfc1e28112c58829d33800b07e2df266ffa695fa303c9629944807
    role: context
  - path: pages/category/morphology.html
    sha256: afe4b57d5f0cfa81dfab19702bc6c0d2f386fcfc7459fa4ddb2822a14bf3957a
    role: context
  - path: pages/category/observation.html
    sha256: dc62443add25dc035c4240254318cb736f98f9dc5790617bfadae080a1d870cf
    role: context
  - path: pages/category/other.html
    sha256: a366d7b93732687601c1e400e8df00d114f6c7567f2d023eb1b2030d9f82c0cc
    role: context
  - path: pages/category/physiology.html
    sha256: 8d53bbe7d8adfc3dbe197a6cad21e94980ee658fe4cdf100512592dc7ba96541
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0ae6b7a4e603d25f402ca9a16bd0bcec8b8a025b990bc3b01f3e3ae3660e6d17
    role: context
  - path: pages/category/upper.html
    sha256: 2a2cd28eddf024db80a7d871dd915f13c207b0afbff0ff1496a848d8cf9083f1
    role: context
  - path: pages/data/traits.json
    sha256: eebe436181d51c69516eb6d4215f75a10067429009ab505cbd753beffec96faf
    role: context
  - path: pages/graph.html
    sha256: b1c0ba8d3284a7b92cf53154cc30a5a9170431058b664342865ba38b19330002
    role: context
  - path: pages/index.html
    sha256: 6459ba38cba1d8ff6e978e17a46ab45203a3f94368a3426a4cbc6ac13fb4cb8b
    role: context
  - path: pages/map.html
    sha256: 2f33ee5d936da09a746223454ed763532a598c7fa515d2871557cf500f395737
    role: context
  - path: pages/sequence-map.html
    sha256: 85e394e6f26c184ad70a7b080624bcf11aaeb032e22f719aeb906d534dc6c1e4
    role: context
  - path: pages/traits/physiology/cellular_contraction.html
    sha256: ef1c33f5ce5df1b075553640b86fb2fee065b5dd09fbc3c1b0d791bffdb52a6a
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: 67cfab5ddebe98a712fe568a9d88127171d5a3a4a71595d5b0c30b6ff143e0d5
    role: context
  - path: pages/umap.html
    sha256: faf40de9b6296deffa9e2e42e9f7ee1cc3256b2f3dabdf3631edd07f24a953b4
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ec3c14dfe525d0f28ec5958dd8a8fba2461ff1fa65fc488e40b47ffd9afdb88e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: fc237a1e35d0c1dfeb1d71585e8b3fc1b619ae386908316fc64612db45efa3c9
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 9d20d2e1eb0809744a21653deb01ad52807b36d13235dede034617bb13a25143
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5014aa80396c8e32a08a47f8ea7e1959a3baa97abc1e264432d1bbe12c9c1e86
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c2579da8c4d5356cd19fdfb0845b7c80076c7dfc6ef19d6e23a592f3d02eae05
    role: context
  - path: research/cellular_contraction-axopodia-research-2026-12-27.md
    sha256: 84077e0bfff510d99123e9231281471cb1d1ab23fb6da8fd05f0aa64c3ce22c3
    role: context
  - path: research/cellular_contraction-axopodia-sources-2026-12-27.json
    sha256: 1953f247d0eae0983aefefc97ea0438af2d06281f85870052cea385ebd3dd432
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-15.md
    sha256: ae55dcf3877cd6d23eed8474de7183455844379e69406a7c0e5eabcea1b76704
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-26.md
    sha256: 5b09b8ae16455b3629b5f9f865d4f00eece1d1815d2155e1f4f5a215e08b1875
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-26.json
    sha256: 6e4dd24fad515fb6d6a2ae04f706097f1353928665c104125bdfae3fa7641a1b
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-flow-research-2026-12-26.md
    sha256: a9a67f68f272fd13547770048e0cd85f4b7c96c0200d06b86d9797a4c8c37028
    role: context
  - path: research/rapid_axopodial_contraction-flow-sources-2026-12-26.json
    sha256: 7555cc555bc24891c4a3ed834fb21a118149d0d58de925f76ffcf5801cc80266
    role: context
  - path: research/rapid_axopodial_contraction-force-research-2026-12-26.md
    sha256: 02f25d998f6d2f8b338c9ca26b886e38668c1d0bfdf6293f74564ae9168464e2
    role: context
  - path: research/rapid_axopodial_contraction-force-sources-2026-12-26.json
    sha256: 089254031137007762dd0ac286303441880d0227cee077e33acf0c5bb71ae6cc
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
    sha256: 1492eba197d53f7b857ff473e9a4cfdcab596c9d11aced9cd7d901a0daafcc78
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7b81947e1f2be2ea20d31021b18407d961b986fd75a07c2438f0a5cc412e0992
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
    sha256: b4d4b7614389e269de003435ca97c35056900c1fef1705a69e9550b6a8ff905d
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.md
    sha256: 680852a11b0ae80d5c9df89cb22b22ad5d5384f39429e49a23cb3d72dbee4fdd
    role: context
  - path: research/rapid_axopodial_contraction-timing-research-2026-12-26.md
    sha256: 2f9f32abd9c69967e85dd1095451e906fe398b53de63c0c9a5ee8d4fb5247d17
    role: context
  - path: research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
    sha256: f899f6222111d04500593b37ba9c64d18f64086426f7370088d51cdc719a0d4f
    role: context
  - path: research/stalk_contraction-causal-research-2026-12-26.md
    sha256: fcaf4057d13a7005605127c16a7bd3bcc71fc1572e260654117f08c2b32d4d97
    role: context
  - path: research/stalk_contraction-causal-sources-2026-12-26.json
    sha256: 2796ae132173372952bd6fc907e92642e471890d5c5dc2500f7b7a775bab83fd
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.json
    sha256: b73d78cf74b14b12b58b92edc0632cfd29ec14b6af656578a4f37365cc13865c
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7ed7dad1f83539b18d2d14295e956441cdee55107c3139349d213f1361f29967
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.json
    sha256: 65d9887cd1573fccdfcc469689843038db580cc88808e28b09235a14e568b4de
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.md
    sha256: 5656b9fc27d49d52825bd471ec214b500b57dc2e6458172d129201965f8b4579
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.md
    sha256: 3e15e097a728547863c96bf4f0d1c899e093a562efc9416c281c4244daeb3402
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/stalk_contraction-source-verification.json
    sha256: a45de675886dc7e6d0063785230e3ed367c2224d0421ad13683470d264f0ad73
    role: context
  - path: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.md
    sha256: abaa31b2c22ee33d4ad1269e8fbc6be0c60ccc6bee61a6e7592cb4cf37cff8f7
    role: context
  - path: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml
    sha256: 95a1231eb200c81458a7a0f603be7f1cf71c17243093b61db419bcc7216cb011
    role: context
  - path: reviews/structured/20261226T070145Z-vorticella-stalk-coiling-and-drag/review.yaml
    sha256: 7370abf78cd8121dd62dc1238c12c544d10946509f49dc8a858e07501b83d145
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.md
    sha256: 6af6e8099054f81b6424e64745b61917c27fa2bb392cf4e713b17f8bf72e744d
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.yaml
    sha256: d3a232325ea2e5742ff0abae92fe0e57b60b60b1551e893e921e67fc81f7db21
    role: context
  - path: reviews/structured/20261226T095627Z-vorticella-projection-span/review.yaml
    sha256: e6c66178a2a96a3f07094d209dcceaa0572714f57ea1098ac3912590a133161f
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.md
    sha256: 08086bb8b5daa2f513a9ea051106d5578d3628fc963dfa5d47b2e30df19e9398
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
    sha256: 219c4edbc8ba51cdd3d0a94eae16576d352b156b6295161f8cb53c5424e6d8c7
    role: context
  - path: reviews/structured/20261226T194703Z-actinophrys-feeding/review.md
    sha256: 7fdb2a9c05e6703dea71ee2d79f0d660e08302da130f1d0836b08de89d89a83d
    role: context
  - path: reviews/structured/20261226T194703Z-actinophrys-feeding/review.yaml
    sha256: 345486050f9b313ec9a274153f4c8da74f7bbd8c6a5ea6be6a713ecd5488eca8
    role: context
  - path: reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml
    sha256: ea8806ae29cd4be2d61ad121f800f1adc34cba712b113de3a776894969eb7d56
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_axopodial_contraction_trait.py
    sha256: 2daf4026bfbe3bda9c5bf42a27c235eac1bd720e81ee93548a3e3d15b935ba64
    role: context
  - path: scripts/add_cellular_contraction_trait.py
    sha256: e924e40ae9145b59f7e6ec4a43c337ff64cf118c0b6f621abb83c4ceb98be5ee
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/refine_cellular_contraction_proposal.py
    sha256: fbb44f299bc654bfeaa6c01a17a3bc6d7505f732a828c5b195a591c10945f07b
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
  - path: tests/test_add_axopodial_contraction_trait.py
    sha256: a5fabdbd5b528f183a9cd3c2532e6f9c70d75937f1baeb0899bdaa9c797b29ae
    role: context
  - path: tests/test_add_cell_body_contraction_trait.py
    sha256: 6bc91e9fdb3db3d758ef7095a8e666d78c3d8157a0ba3dadac0cc2ec7539466b
    role: context
  - path: tests/test_add_cellular_contraction_trait.py
    sha256: c1033b542bd17f14ce7663a2af2de674613b7778798c3c9d3699df241e6e949c
    role: context
  - path: tests/test_add_stalk_contraction_trait.py
    sha256: 4264807c342d369a093abb058e6b814ab7093ef748e866c093a4925bf75fa64b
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
  - path: tests/test_refine_cellular_contraction_proposal.py
    sha256: 60ea993ea1c68b544a16b3abfc558046e0a10d027967a63206caa3e7395fbf66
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
  target_id: traitmech:000729
  path: data/traits/physiology/cellular_contraction.yaml
  label: cell body or cytoplasmic projection contraction
  ownership_note: Assess the physical stimulus for shortening of cytoplasmic projections
    in the heliozoan Raphidocystis contractilis. Compare the observed endpoint with
    stalk coiling and body contraction. Distinguish an external stimulus from the
    internal source of force.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 635 uses.
  target_ids:
  - traitmech:000729
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index now reports the calcium reference for the existing question.
    All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000729
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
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
  - traitmech:000729
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000729
  command: just validate data/traits/physiology/cellular_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000729
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 432 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000729
  command: uv run --offline pytest -q --tb=short tests/test_add_cellular_contraction_trait.py
    tests/test_refine_cellular_contraction_proposal.py tests/test_discussions_deep_links.py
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
  - traitmech:000729
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000729
  command: just validate-strict data/traits/physiology/cellular_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 971 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The proposed graph passed. The validator rejected six variations that lacked
    an example, a valid driver, a causal path, a physical node type, the parent outcome
    or an excerpt.
  target_ids:
  - traitmech:000729
  command: Validate one trial record and challenge the physical graph checks
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The three edge excerpts match the article. The earlier record excerpt and
    new calcium excerpt match the primary abstract. The live observation and fixation
    comparison support different conclusions.
  target_ids:
  - traitmech:000729
  command: Check the PDF, earlier abstracts, taxonomy and six original figures
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The two existing graphs remain unchanged. The new graph shows two connected
    nodes, one edge and its three excerpts. The new example and updated discussion
    appear on the page.
  target_ids:
  - traitmech:000729
  command: Compare the rendered graph and data with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 971 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000729
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000729
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 171 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the priority row for cellular contraction changed. Its recommended action
    stayed the same. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000729
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: parent
  kind: record_content
  reference: data/traits/physiology/cellular_contraction.yaml
  locator: The three graphs and the cellular contraction mechanism discussion
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: The parent definition includes active shortening of a projection. The first
    two graphs are unchanged. The new graph illustrates a physical stimulus for withdrawal
    of the axopodia.
  snapshot_sha256: 5518c6d7d975a078e61160691573fb888bbf4e14de7beebb8bdbf24a011c7d75
- evidence_id: child
  kind: record_content
  reference: data/traits/physiology/rapid_axopodial_contraction.yaml
  locator: Parent link and the physical graph for rapid axopodial contraction
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: The specific record identifies the same response and its scope. The parent
    graph concerns how far the projections extend, without adopting a speed criterion.
  snapshot_sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
- evidence_id: live
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Video microscopy, Results and Figure 1A–B on pages 3 and 4
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: The cell drew in long projections around its body after a disturbance of
    the medium. The Results report less than a tenth of the initial length. Some tips
    extend outside panel A. The fraction comes from the text.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: flow
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Pages 3 and 5, Figure 3 and Discussion on page 8
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: The authors identify fluid shear as the stimulus. Gentle flow did not elicit
    rapid withdrawal. Flow through the chamber does not measure the stress on a particular
    cell.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: preservation
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Results on page 5 and Figure 4A–D on page 6
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: Three preservation conditions left short projections. Panel D shows extended
    projections. A fixed cell with short axopodia is ambiguous without the live comparison.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: structure
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Figures 2B, 5 and 7 on pages 4, 7 and 9
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: A section shows a six-member microtubule bundle. The tubulin signal extends
    along the radiating projections before withdrawal and concentrates near the edge
    of the cell afterward. The whole-cell images combine 192 and 87 sections respectively.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: calcium
  kind: primary_source
  reference: DOI:10.2108/zsj.20.1367
  locator: PubMed 14624035, abstract, first two sentences
  accessed_at: '2026-12-27T15:43:25Z'
  support: context_only
  summary: Khan et al. report induced contraction under the older species name and
    a requirement for extracellular calcium. The result pertains to that comparison.
    It does not establish a molecular step in the later flow study.
  snapshot_sha256: f593a184330271a335cdf4c8de934254f80be97dfaa692959a6901024c7509da
- evidence_id: name
  kind: primary_source
  reference: DOI:10.1111/j.1550-7408.1995.tb01581.x
  locator: Original species description, Crossref abstract
  accessed_at: '2026-12-27T15:43:25Z'
  support: context_only
  summary: The authors describe a pond isolate and contraction during feeding. They
    gave the species the name Raphidiophrys contractilis. No evidence here connects
    the later culture to that stock.
  snapshot_sha256: ddc6fbce17e907a44f54dadfe1cceef402c0ec83c9469ee9c0c066b4dd114d23
- evidence_id: taxon
  kind: database
  reference: source:uniprot:taxonomy-2792838-json
  locator: Archived species name and synonym, taxon 2792838 and genus 2126174
  accessed_at: '2026-12-27T15:43:25Z'
  support: supports
  summary: The taxonomy entry and local NCBI taxonomy agree on the species and genus.
    Both connect the historical name to Raphidocystis contractilis.
  snapshot_sha256: 4cffba825c0a9cf3d44d0def3932f8ddcf9bbdbb677dfc9af2f0a3930780bdd8
- evidence_id: earlier
  kind: record_content
  reference: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml
  locator: Open finding on Stentor, Figure 6 and supplementary controls
  accessed_at: '2026-12-27T15:43:25Z'
  support: context_only
  summary: The earlier assessment left the control comparison and the agreement between
    the Figure 6J caption and original panel unresolved. This assessment concerns
    a different cell and measurement.
  snapshot_sha256: 95a1231eb200c81458a7a0f603be7f1cf71c17243093b61db419bcc7216cb011
assessments:
- assessment_id: extent
  area: scope
  topic: Which part of the cell shortens?
  outcome: supported
  summary: The living cell shortens its radial projections. That observation meets
    the parent definition without implying a change in the diameter of the cell body
    or the coiling of a stalk.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - parent
  - child
  - live
- assessment_id: trigger
  area: graph
  topic: Does the physical interaction explain the response?
  outcome: supported
  summary: The authors induced withdrawal by disturbing the medium and found that
    gentle flow could leave the projections extended. The edge represents the trigger.
    It assigns neither the source of inward force nor a universal shear threshold.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - live
  - flow
  - parent
- assessment_id: rate
  area: evidence
  topic: What can be read from the images?
  outcome: supported
  summary: Figure 1 supports coordinated shortening. The abstract gives 30 frames
    per second and the methods give 25. Neither describes the elapsed time between
    the onset and completion of a tracked contraction.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - live
  - flow
- assessment_id: tubulin
  area: evidence
  topic: Can tubulin redistribution establish the source of force?
  outcome: supported
  summary: Shortening during preservation can mimic the endpoint. The whole-cell images
    cover different depths, and the equatorial views each combine five sections. The
    fixed comparisons cannot establish which event began first.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - preservation
  - structure
  - live
- assessment_id: species
  area: provenance
  topic: How far does the species identification extend?
  outcome: supported
  summary: The synonym supports species identity. The taxon cannot establish a shared
    culture or extend the calcium result to a particular step in the later study.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - name
  - taxon
  - calcium
- assessment_id: coverage
  area: consistency
  topic: Does the added projection example resolve the earlier question about body
    shortening?
  outcome: concern
  summary: The original Stentor graph still depends on the earlier manuscript assessment.
    The heliozoan observation cannot resolve the missing control comparison.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - parent
  - earlier
findings:
- finding_id: yan-original-asset-assessment
  issue_key: cellular-contraction-yan-original-asset-assessment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Figure 6 panels and supplementary controls still need review
  description: The earlier assessment left the comparison between the Figure 6J caption
    and the plotted controls unresolved. The new projection example gives no evidence
    about the original Stentor panels, cross-depletion or antibody specificity.
  target_ids:
  - traitmech:000729
  field_paths:
  - causal_graphs[0]
  evidence_ids:
  - parent
  - earlier
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cellular_contraction.yaml
    role: authoritative trait record and source-assessment owner
  normalization_reason: The original images and control evidence are required to complete
    the scientific review. The supported contributions remain qualified pending that
    check.
actions:
- action_id: inspect-yan-original-assets
  description: Inspect the published Figure 6 images and supplementary controls, then
    reassess both contributions.
  finding_ids:
  - yan-original-asset-assessment
  target_ids:
  - traitmech:000729
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cellular_contraction.yaml
    role: authoritative trait record and source-assessment owner
  acceptance_checks:
  - Match the files to the published study. Inspect Figure 6 alongside the caption
    and supplementary controls.
  - Resolve or retain the Figure 6J discrepancy and document specificity, cross-depletion
    and replication limits. Preserve the distinction between reference sequences and
    assay stock.
  - Save a linked review under the same issue key and predecessor identity. Use the
    guarded writer, history and regenerated products for any corrections.
links:
- research/cellular_contraction-axopodia-sources-2026-12-27.json
- research/cellular_contraction-axopodia-research-2026-12-27.md
- history/records/cellular_contraction/2026-12-27T153723Z-codex-e8cb6b.yaml
- research/rapid_axopodial_contraction-flow-sources-2026-12-26.json
- research/cellular_contraction-causal-sources-2026-12-26.json
- data/traits/physiology/rapid_axopodial_contraction.yaml
- reviews/structured/20261226T095627Z-vorticella-projection-span/review.yaml
- reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml
- reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml
limitations:
- The numerical extent of withdrawal comes from the Results. The published frames
  do not display all tips or permit a speed estimate.
- The local stress at the surface was not measured. The trigger does not explain how
  the cell produces an inward force.
- The older species account and calcium comparison were checked at abstract level.
  A taxonomic synonym cannot identify a stock.
- The earlier Stentor image and control questions and the source of stalk force remain
  open.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
- The four source files retain their earlier pending or unverified registration status.
  The physical driver has a descriptive label. The maintained mapping did not supply
  an exact identifier.
tags:
- microbiology
- cellular-contraction
- axopodia
```
