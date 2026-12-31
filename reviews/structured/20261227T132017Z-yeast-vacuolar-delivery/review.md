# What reaches the yeast vacuole during sporulation?

- Review: 20261227T132017Z-yeast-vacuolar-delivery
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T13:09:27Z
- Finished UTC: 2026-12-27T13:20:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Atg45 contributes to vacuolar delivery of glycogen and Gsy2 in sporulating yeast. Cleavage of the tagged protein releases free GFP. Some glycogen remains in intact bodies and much of it accumulates in the vacuolar fluid. The study leaves the site of glycogen hydrolysis unresolved.

## Scope And Provenance

Review two new process nodes and five new edges of the second autophagy graph, including the distinction between starvation and sporulation.

Selection: The sporulation observations inform the autophagy record and help define the evidence still needed for the narrower glycogen degradation trait.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8a2c03a8506e5b9405c81022e0c3a669e864ddc8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000638 | data/traits/physiology/autophagy.yaml | maintained | autophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000638 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000638 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000638 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000638 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000638 | The regenerated discussion index is byte-identical to the previous version. |
| validate history | passed | True | traitmech:000638 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000638 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000638 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000638 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000638 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000638 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000638 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000638 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000638 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000638 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000638 | The validator rejected an edge missing its evidence and an excerpt missing its reference. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000638 | Ten distinct excerpts match the main article. The PDF and XML describe one study. The main text reports the supplementary observations. |
| rendered | passed | True | traitmech:000638 | Both graphs match the export, including evidence and inputs. The second graph has ten connected nodes and fourteen edges. Only the parent’s graph counts changed in the priority table. |
| taxonomy | passed | True | traitmech:000638 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000638 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000638 | All 147 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000638 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000638 | Both versions give the same 20 recommendations for pH and salinity traits. Only the node and edge counts for autophagy changed. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which record can represent this evidence?

scope: supported. Targets: traitmech:000638.

The autophagy graph can describe cargo delivery and protein turnover. The site and rate of glycogen breakdown remain open in the narrower trait.

### Does Atg45 promote vacuolar delivery of glycogen?

graph: supported. Targets: traitmech:000638.

The sections show a difference in vacuolar contents at a time when both groups have accumulated glycogen. This supports the authors’ transport interpretation. The images cannot measure flux or establish the fate of each particle.

### What does the protein reporter measure?

graph: supported. Targets: traitmech:000638.

The study reports vacuolar localization. The comparison of MATa/α diploids keeps mating type and ploidy constant. The graph assigns Gsy2 to the protein localization step without requiring every copy to bind glycogen.

### Why does only one branch lead to proteolysis?

graph: supported. Targets: traitmech:000638.

The assay depends on cleavage of the fusion after delivery to the vacuole. The blot supports reduced processing in cells lacking Atg45. The two exposures cannot give a cleavage fraction. Glycogen is a separate cargo.

### Do the added process terms fit the observations?

identity: supported. Targets: traitmech:000638.

The graph narrows vacuolar transport to incoming glycogen. The protein term avoids assuming a targeting sequence in Gsy2. Neither term requires a claim about where glycogen is hydrolysed.

### Which observations could be checked directly?

provenance: supported. Targets: traitmech:000638.

The main figures and text were available for comparison. The supplementary fluorescence observations are attributed to the article text. The inventory preserves the distinction.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagy.yaml; autophagy_glycogen_associated_gsy2 and its five new edges | supports | The two processes take different inputs. Glycogen enters the vacuole and Gsy2 undergoes proteolysis after delivery. Both have an upstream contribution from Atg45. |
| conditions | DOI:10.1016/j.isci.2024.109810; Figures 4D and 7A, printed pages 7 and 11 | supports | The starvation comparison holds the loss of Atg15 constant and changes Atg45 abundance. The sporulation comparison uses wild type and cells lacking Atg45, both MATa/α. |
| sections | DOI:10.1016/j.isci.2024.109810; Figure 7A and Results, 12 hours | supports | The authors identify less vacuolar glycogen in cells lacking Atg45. The arrowhead points to an autophagic body and the arrow to an autophagosome. The text reports that most vacuolar glycogen is in the fluid. |
| blot | DOI:10.1016/j.isci.2024.109810; Figure 7B, lanes for the second and fourth groups | supports | At 24 and 36 hours the long exposure shows stronger free GFP bands in wild-type MATa/α cells than in the corresponding group lacking Atg45. A faint signal remains in the latter. The exposures differ between rows. |
| reporter | DOI:10.1016/j.isci.2024.109810; Results on GFP cleavage, account of Figures S7A–C and limitations | partial | The authors describe vacuolar delivery of Gsy2-GFP, loss of detectable accumulation with Atg45 absent and release of protease-resistant GFP. Some Gsy2 may travel without glycogen. The supplementary images were outside this review. |
| lysates | DOI:10.1016/j.isci.2024.109810; Figure 7E, Results and measurement of glycogen | supports | Glycogen per unit of optical density reaches a similar peak at 12 hours in both groups. At 24, 48 and 72 hours the wild type retains more. Measurements use whole-cell lysates and the caption gives n = 2. |
| child | data/traits/physiology/autophagic_glycogen_degradation.yaml; Definition and discussion of the site of breakdown | context_only | The narrower trait requires degradation of the glycogen polymer. Its discussion addresses the limitations of localization and whole-cell measurements. |
| terms | GO:0072665; Gene Ontology definitions of protein localization to vacuole, GO:0071211, GO:0007034 and GO:0061723 | supports | Protein localization covers arrival or retention. The more specific targeting term requires a signal within the protein. Vacuolar transport covers movement of a substance, while glycophagy includes its degradation. |
| roles | RO:0004032; Relation Ontology definitions for positive effect, RO:0002233 and RO:0002411 | supports | The graph distinguishes a positive contribution from the input to a process and from the causal ordering of two processes. The positive effect leaves direct recognition open. |
| provenance | research/autophagy-vacuolar-delivery-sources-2026-12-27.json; Comparisons, ontology entries and ten excerpts | supports | All ten excerpts match the article text and map to the five new edges. The XML and PDF are two representations of one publication. |
| local | Local document catalog and archived sources; Supplementary PDF and strain workbook for PMC11145338 | context_only | No exact file match for either supplement appeared in the documents checked. A reformatted copy could have a different checksum. |

## Limits And Additional Notes

- The XML and PDF represent a single publication. Only the main article’s account of Figures S7A–C was available for this review. The supplementary strain table was outside the review.
- The images show where glycogen accumulated. The GFP cleavage assay measures processing of an associated protein. Neither locates glycogen hydrolysis.
- The plot shows total cellular glycogen, with two observations per group and time point.
- Two optional priority tests fail on both revisions. They concern the existing recommendations for combining pH and salinity records.
- Local archived material only. No live taxon resolution or external retrieval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T132017Z-yeast-vacuolar-delivery
kind: record
repository: CultureBotAI/TraitMech
title: What reaches the yeast vacuole during sporulation?
started_at: '2026-12-27T13:09:27Z'
finished_at: '2026-12-27T13:20:17Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent who edited the graph also checked the published panels,
    article text, ontology snapshots and generated products.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Atg45 contributes to vacuolar delivery of glycogen and Gsy2 in sporulating
  yeast. Cleavage of the tagged protein releases free GFP. Some glycogen remains in
  intact bodies and much of it accumulates in the vacuolar fluid. The study leaves
  the site of glycogen hydrolysis unresolved.
scope:
  description: Review two new process nodes and five new edges of the second autophagy
    graph, including the distinction between starvation and sporulation.
  selection: The sporulation observations inform the autophagy record and help define
    the evidence still needed for the narrower glycogen degradation trait.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000638
  exclusions:
  - target: First graph and existing yeast example
    reason: The earlier review covers the first graph. The graph and yeast example
      are unchanged.
  - target: Curation of traitmech:000647
    reason: The observations do not locate hydrolysis of glycogen.
source:
  git_revision: 8a2c03a8506e5b9405c81022e0c3a669e864ddc8
  state: git_commit
  inputs:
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
    sha256: 0b399da73fe93bab3e0cf0993084bc758e04a6380e578fe4d49b099cbc4c6c44
    role: context
  - path: app/discussions/data.js
    sha256: e29e37de3141b5ff9a8619a49db491ae0207f76f5f2b94e249164fe810e5a11d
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
    sha256: 3182388c4753e65bac70ce32f5f011427e19465e56008702e6ecc8ea4ff301e9
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 6ca350437207980b0de300ba74342262e831066eb8c37481a2c97c34547a8974
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: fb32dc93925fae5f42b5a85cc3e109ed39c6026ba3274f1c55979d99219d4df8
    role: target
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
  - path: history/records/autophagy/2026-10-06T090606Z-codex-00941a.yaml
    sha256: 71a11e453da5e67fbcd335cc6a79f498d394cccc6a230e86e62abfc749ca3138
    role: context
  - path: history/records/autophagy/2026-10-06T133812Z-codex-a9b1dc.yaml
    sha256: 080914fc91767fd96e3b07f149b763842e0a4b58272f9463fb01df683793e212
    role: context
  - path: history/records/autophagy/2026-12-14T024402Z-codex-48dfe4.yaml
    sha256: 7891f4daa52a501256e2a4a74d07ad2aaf74ffa8fa4fd276e5a95ca1b366037e
    role: context
  - path: history/records/autophagy/2026-12-27T012949Z-codex-9ec616.yaml
    sha256: 7d94e38559b27b30d62939238cf648ee4316f607e5724bb8bbb8f9fc3961cf69
    role: context
  - path: history/records/autophagy/2026-12-27T015622Z-codex-149a8f.yaml
    sha256: 85f25aef6d808239572858a48c030919a2bf80d1c2a06f703db0f34c218d14c5
    role: context
  - path: history/records/autophagy/2026-12-27T070045Z-codex-7e24e7.yaml
    sha256: e07bbfd1159644e8f6f37b6b60c14ed2de9c23f66119047791fd1412bbca60d8
    role: context
  - path: history/records/autophagy/2026-12-27T131404Z-codex-808938.yaml
    sha256: b92a457e071f50ad1c357075dd4828d775521f8e4f74b3bc2815d0542517420c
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
    sha256: 969523e71c7dc671dfb4b48151939c70d630474aec116c3a3f36b0f32c08a243
    role: context
  - path: pages/category/ecology.html
    sha256: 8b92106d09242fe8e1d131f267f1c387e154ce899c18912f0bfbb4a3d15bf06d
    role: context
  - path: pages/category/environment.html
    sha256: ab88da8eead392fbbc7777b9da0d391ced59fc8d0e33a67a4bb0598b4104dc71
    role: context
  - path: pages/category/genomics.html
    sha256: 81738ddeda5d970a8606f3daec4c3d9c2df22f7bc636cb66413bd748fc5464a9
    role: context
  - path: pages/category/metabolism.html
    sha256: fc4f82daec60a421dde3aeac43df26bb07b9a3430876008b4e3dc51454fa6d3f
    role: context
  - path: pages/category/morphology.html
    sha256: 9f5ca79ee3f142710b43985c35137f0ae506d5368f44fb2a218800318a9b81a5
    role: context
  - path: pages/category/observation.html
    sha256: e4710960433e5db7b63bd7ea4774c440b3f381c968567dd9d0f0bc2949efcb35
    role: context
  - path: pages/category/other.html
    sha256: f56c4e09bedf49e45666c4a50232156b3b5dcf7463e3699561937a805fe447a4
    role: context
  - path: pages/category/physiology.html
    sha256: ec86361da9b8b8e49ce9039d72f2e53ff4823d609d7b3f44895617d08d0fe907
    role: context
  - path: pages/category/quantitative_property.html
    sha256: de598d195d9c574a94e4eda8c41076eeab9c854f2c54d7b07ea30f268af82dd7
    role: context
  - path: pages/category/upper.html
    sha256: 053587b882243d2f83044cafaed0d5e724202170bda1831e89a22644484d4f85
    role: context
  - path: pages/data/traits.json
    sha256: d1a66103c96620fd459f27b19fa7c637f33f3b67f710c1c20984dbcc5b418259
    role: context
  - path: pages/graph.html
    sha256: fe84ad498b1a8bb60c22a6d7b1a94dd12f11117bf56976aa803f39042c3f8d75
    role: context
  - path: pages/index.html
    sha256: 960ecfb55e31668ffa61a64f38790d859e03b47d9ca71d1d5df36c2614ec3f09
    role: context
  - path: pages/map.html
    sha256: 6302a65d36baa802b7cf11815f8b3f9a40db2da4247c5b794ca41f04a7683554
    role: context
  - path: pages/sequence-map.html
    sha256: fc1d0925bd9eff8d024335653dcf1a1f65194dd283f3e1e25fecaad104e15841
    role: context
  - path: pages/traits/physiology/autophagy.html
    sha256: 76c1719fd8f77e4a5f6730c9e839b83179ebcbfd4bd5760509d6b99d4e5a6971
    role: context
  - path: pages/umap.html
    sha256: 77b2bad7343b8cda79434806d6377724e7a5598189dd8ad64220a4071b98163c
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e860df69c14493379f3da74099bb2af3a34cbeb2b3abef4e3655f68f2067f49
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1ff7e46a99cd17ab3c0d5e18151c2959ac32d376f7c0adfb3e5b882576b63d3c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
    sha256: cab5bb39d58cd1ba9f1fa15fe7e80b2772ed0106b1be73451d6b8a73331d4ddd
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
    sha256: 0a883ee1b9b4fa0225ea5bfca4dcbebd4571f355045d4962b6931bb21b58f3b5
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json
    sha256: dc661a59f7c798de4e8f8af1646448993c3021d5abd13b77e05b8b8d47794dd2
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-research-2026-12-26.md
    sha256: 53c70fc7ca42d544531d619a511d536939954c3e88206c47db16e8f8397fc367
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-sources-2026-12-26.json
    sha256: 04cde3ad781f54d03565ce819b0461b0a6ecea7f13451d6ee6eea884a9ccebb2
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.json
    sha256: 7f59c09f9e0d4c06f39bf0db4835b6c0c06986a70683d543c430db16dec8e93c
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.md
    sha256: 862e1d6007a55728b338dd82b50719c0d0cb205b8bfc30e0700b15e9f958ea6e
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.json
    sha256: 359c58e3cd22fd48839e47ed9c2dc976bb88fc957ada12a1f214eb15f7da3359
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.md
    sha256: 92d03dfaa8e113829d743d8c10e4af97d3604d633dabbe76f6eaaf6a6279336a
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.json
    sha256: 4786eef39d5342c12e81af9f2ca77e5ad899c3bc85fe856cedf70530e6e96dc5
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.md
    sha256: 73236ab174cd4a748aaa5a5eb817d22f5dde0a1ee2f45acd5e05f3efd323e6bb
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
    sha256: 2921a20cd956005c1a9d1a3c1af0ffec5e08094f4d797cf7ed7d03bfe53f5971
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-sources-2026-12-27.json
    sha256: cdf1e367affd0932743b3c98ae93c92b3cdbaa1a122fd4611770cd449120110d
    role: context
  - path: research/autophagy-activation-research-2026-12-27.md
    sha256: 5d3feb6888754b3ca269ad78f8fa2d6a9633827ad2e21c365f779da236531c80
    role: context
  - path: research/autophagy-activation-sources-2026-12-27.json
    sha256: 187568e75c03ae3e09c9644bc875c8b172221b592e429355899979b4898e6170
    role: context
  - path: research/autophagy-causal-research-2026-12-13.md
    sha256: e9dd66232a489401a5c489d45f30604988c94df3d8491867594b5840df11f300
    role: context
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
    role: context
  - path: research/autophagy-glycogen-capture-research-2026-12-27.md
    sha256: 93f03da17b687d7819ee5023bd0df4c5b2d38d50e676c3a7000d19205540f856
    role: context
  - path: research/autophagy-glycogen-capture-sources-2026-12-27.json
    sha256: dc0d23a1fca9513b1fa161b48c6510e8cc75165cf4896148d1f762a760a756fe
    role: context
  - path: research/autophagy-gsy2-research-2026-12-27.md
    sha256: 03c37d747d377d04202a2369b70cb3ea81a0830984d523fffd2e46f2f78932a4
    role: context
  - path: research/autophagy-gsy2-sources-2026-12-27.json
    sha256: e6d47d1a8d3bc59938146a02be80d42313cc87e878fdd694431135206d68b1cc
    role: context
  - path: research/autophagy-vacuolar-delivery-research-2026-12-27.md
    sha256: 6d3124ded08e90b85d5a787b2e2854b03c38faedb0df53a3c90a45c7f32d35b0
    role: context
  - path: research/autophagy-vacuolar-delivery-sources-2026-12-27.json
    sha256: ba3befa1109373d58b767da6d76f0509ee9342bcd246dbc6effc4b1d26958815
    role: context
  - path: reviews/structured/20261227T020300Z-gsy2-protein-turnover/review.yaml
    sha256: f5f5fb2dfcf2714193fad4400d8fd4bd8b97ea6b749fff819293a51582541d5c
    role: context
  - path: reviews/structured/20261227T070750Z-yeast-glycogen-capture/review.md
    sha256: c93951e63d5abb2619309f6448077cf2e6af6d86b9155f0ca0f9dab7c613e7f6
    role: context
  - path: reviews/structured/20261227T070750Z-yeast-glycogen-capture/review.yaml
    sha256: 19211df0a6075205274c962182c25bdb516adda9269e219a01001ba72bc6f6f9
    role: context
  - path: reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.yaml
    sha256: b3edcd50a6396a5aa54b6ea026f3b62fb6712c608498e9594a13276b798246a0
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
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
  - path: tests/test_add_autophagic_glycogen_degradation_trait.py
    sha256: d0ee54e4e650fcb895665ed70a785535bb0599c4135daa903b6a291b94c7af1f
    role: context
  - path: tests/test_add_autophagy_trait.py
    sha256: 26c68cab4cefb548ef8d80924c5e622673dd6d2033a7675c28087014a1dd6527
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
  target_id: traitmech:000638
  path: data/traits/physiology/autophagy.yaml
  label: autophagy
  ownership_note: Distinguish the delivery of glycogen and processing of its associated
    protein during yeast sporulation. Check Figure 7 and the primary text against
    the autophagy graph and the open question in traitmech:000647.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - traitmech:000638
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The regenerated discussion index is byte-identical to the previous version.
  target_ids:
  - traitmech:000638
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000638
  command: just validate data/traits/physiology/autophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000638
  command: just validate-strict data/traits/physiology/autophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected an edge missing its evidence and an excerpt missing
    its reference. The candidate passed the writer and the checks for snippets, anchors
    and graph integrity.
  target_ids:
  - traitmech:000638
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Ten distinct excerpts match the main article. The PDF and XML describe
    one study. The main text reports the supplementary observations.
  target_ids:
  - traitmech:000638
  command: Trace the statements to the original article and compare Figures 4D, 7A,
    7B and 7E
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both graphs match the export, including evidence and inputs. The second
    graph has ten connected nodes and fourteen edges. Only the parent’s graph counts
    changed in the priority table.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 147 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the node and edge counts for autophagy changed. The two assertions failed
    on the same lines for both revisions.
  target_ids:
  - traitmech:000638
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: autophagy_glycogen_associated_gsy2 and its five new edges
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: The two processes take different inputs. Glycogen enters the vacuole and
    Gsy2 undergoes proteolysis after delivery. Both have an upstream contribution
    from Atg45.
  snapshot_sha256: fb32dc93925fae5f42b5a85cc3e109ed39c6026ba3274f1c55979d99219d4df8
- evidence_id: conditions
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figures 4D and 7A, printed pages 7 and 11
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: The starvation comparison holds the loss of Atg15 constant and changes
    Atg45 abundance. The sporulation comparison uses wild type and cells lacking Atg45,
    both MATa/α.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: sections
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7A and Results, 12 hours
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: The authors identify less vacuolar glycogen in cells lacking Atg45. The
    arrowhead points to an autophagic body and the arrow to an autophagosome. The
    text reports that most vacuolar glycogen is in the fluid.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: blot
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7B, lanes for the second and fourth groups
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: At 24 and 36 hours the long exposure shows stronger free GFP bands in wild-type
    MATa/α cells than in the corresponding group lacking Atg45. A faint signal remains
    in the latter. The exposures differ between rows.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: reporter
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Results on GFP cleavage, account of Figures S7A–C and limitations
  accessed_at: '2026-12-27T13:20:17Z'
  support: partial
  summary: The authors describe vacuolar delivery of Gsy2-GFP, loss of detectable
    accumulation with Atg45 absent and release of protease-resistant GFP. Some Gsy2
    may travel without glycogen. The supplementary images were outside this review.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: lysates
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7E, Results and measurement of glycogen
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: Glycogen per unit of optical density reaches a similar peak at 12 hours
    in both groups. At 24, 48 and 72 hours the wild type retains more. Measurements
    use whole-cell lysates and the caption gives n = 2.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: child
  kind: record_content
  reference: data/traits/physiology/autophagic_glycogen_degradation.yaml
  locator: Definition and discussion of the site of breakdown
  accessed_at: '2026-12-27T13:20:17Z'
  support: context_only
  summary: The narrower trait requires degradation of the glycogen polymer. Its discussion
    addresses the limitations of localization and whole-cell measurements.
  snapshot_sha256: 6ca350437207980b0de300ba74342262e831066eb8c37481a2c97c34547a8974
- evidence_id: terms
  kind: authority
  reference: GO:0072665
  locator: Gene Ontology definitions of protein localization to vacuole, GO:0071211,
    GO:0007034 and GO:0061723
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: Protein localization covers arrival or retention. The more specific targeting
    term requires a signal within the protein. Vacuolar transport covers movement
    of a substance, while glycophagy includes its degradation.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: roles
  kind: authority
  reference: RO:0004032
  locator: Relation Ontology definitions for positive effect, RO:0002233 and RO:0002411
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: The graph distinguishes a positive contribution from the input to a process
    and from the causal ordering of two processes. The positive effect leaves direct
    recognition open.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: provenance
  kind: record_content
  reference: research/autophagy-vacuolar-delivery-sources-2026-12-27.json
  locator: Comparisons, ontology entries and ten excerpts
  accessed_at: '2026-12-27T13:20:17Z'
  support: supports
  summary: All ten excerpts match the article text and map to the five new edges.
    The XML and PDF are two representations of one publication.
  snapshot_sha256: ba3befa1109373d58b767da6d76f0509ee9342bcd246dbc6effc4b1d26958815
- evidence_id: local
  kind: search
  reference: Local document catalog and archived sources
  locator: Supplementary PDF and strain workbook for PMC11145338
  accessed_at: '2026-12-27T13:20:17Z'
  support: context_only
  summary: No exact file match for either supplement appeared in the documents checked.
    A reformatted copy could have a different checksum.
  snapshot_sha256: 241dbe66513b8819bda8b1edd343d5ebe780845c527531126f523be04e503982
  search_scope: Searched the local catalog and archived sources including ignored
    files. Compared the provider checksums with 1,218 PDF and 339 ZIP-format objects,
    including selected first-level archive members. Three oversized files were skipped.
    Uncached objects and nested archives were outside scope.
assessments:
- assessment_id: selection
  area: scope
  topic: Which record can represent this evidence?
  outcome: supported
  summary: The autophagy graph can describe cargo delivery and protein turnover. The
    site and rate of glycogen breakdown remain open in the narrower trait.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - record
  - child
  - lysates
  - terms
- assessment_id: transport
  area: graph
  topic: Does Atg45 promote vacuolar delivery of glycogen?
  outcome: supported
  summary: The sections show a difference in vacuolar contents at a time when both
    groups have accumulated glycogen. This supports the authors’ transport interpretation.
    The images cannot measure flux or establish the fate of each particle.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - conditions
  - sections
  - lysates
  - roles
- assessment_id: localization
  area: graph
  topic: What does the protein reporter measure?
  outcome: supported
  summary: The study reports vacuolar localization. The comparison of MATa/α diploids
    keeps mating type and ploidy constant. The graph assigns Gsy2 to the protein localization
    step without requiring every copy to bind glycogen.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - blot
  - reporter
  - record
  - terms
- assessment_id: processing
  area: graph
  topic: Why does only one branch lead to proteolysis?
  outcome: supported
  summary: The assay depends on cleavage of the fusion after delivery to the vacuole.
    The blot supports reduced processing in cells lacking Atg45. The two exposures
    cannot give a cleavage fraction. Glycogen is a separate cargo.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - blot
  - reporter
  - roles
  - sections
- assessment_id: grounding
  area: identity
  topic: Do the added process terms fit the observations?
  outcome: supported
  summary: The graph narrows vacuolar transport to incoming glycogen. The protein
    term avoids assuming a targeting sequence in Gsy2. Neither term requires a claim
    about where glycogen is hydrolysed.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - terms
  - record
  - child
- assessment_id: sources
  area: provenance
  topic: Which observations could be checked directly?
  outcome: supported
  summary: The main figures and text were available for comparison. The supplementary
    fluorescence observations are attributed to the article text. The inventory preserves
    the distinction.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - provenance
  - reporter
  - local
  - sections
findings: []
actions: []
links:
- research/autophagy-vacuolar-delivery-sources-2026-12-27.json
- research/autophagy-vacuolar-delivery-research-2026-12-27.md
- history/records/autophagy/2026-12-27T131404Z-codex-808938.yaml
- data/traits/physiology/autophagic_glycogen_degradation.yaml
- research/autophagy-glycogen-capture-sources-2026-12-27.json
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
- reviews/structured/20261227T070750Z-yeast-glycogen-capture/review.yaml
limitations:
- The XML and PDF represent a single publication. Only the main article’s account
  of Figures S7A–C was available for this review. The supplementary strain table was
  outside the review.
- The images show where glycogen accumulated. The GFP cleavage assay measures processing
  of an associated protein. Neither locates glycogen hydrolysis.
- The plot shows total cellular glycogen, with two observations per group and time
  point.
- Two optional priority tests fail on both revisions. They concern the existing recommendations
  for combining pH and salinity records.
- Local archived material only. No live taxon resolution or external retrieval.
tags:
- microbiology
- physiology
- autophagy
```
