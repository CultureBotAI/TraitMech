# Can a fruiting culture identify the mating types that contributed to the spores?

- Review: 20261226T223720Z-saprobic-fungi-fruiting-and-parentage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T22:28:10Z
- Finished UTC: 2026-12-26T22:37:20Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors favor a sexual cycle in Huntiella and discuss another route to spores. Three routes to a basidium in Phaffia illustrate why a fruiting structure alone cannot establish parentage. Both questions remain open.

## Scope And Provenance

Review the evidence about fruiting and genetic contribution in the two open discussions of unisexual reproduction.

Selection: The previous review identified a gap between the observation of one mating type and proof of its contribution to offspring.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 599c0617d4c94f0b7cb298849c8bac9d3df5a75b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000613 | data/traits/physiology/unisexual_reproduction.yaml | maintained | unisexual reproduction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000613 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000613 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000613 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000613 | The incremental audit reused the checked inventory. The revised observations introduce no protein or accession. |
| ground nodes | passed | True | traitmech:000613 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000613 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000613 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000613 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000613 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000613 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000613 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000613 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000613 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000613 | The structural canonical example audit passed with live resolution disabled. No example changed. |
| discussion and provenance tests | passed | True | traitmech:000613 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000613 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. Both discussion questions stay open. No example or graph was added. |
| source check | passed | True | traitmech:000613 | Checked the original abstract, the discussion of haploid fruiting, and the legend of S1 Figure against the diagram. Verified the species labels in the terminology comparison. |
| product comparison | passed | True | traitmech:000613 | The rendered page and discussion index match the source record. Only the two discussions of this record gained evidence. The graph and protein audits stayed unchanged. |
| qc | passed | True | traitmech:000613 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000613 | The 105 recorded inputs matched their Git blobs. |
| Corpus priority tests | failed | False | traitmech:000613 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000613 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. All priority rows are unchanged. The record still needs a causal graph. |

## Scientific And Domain Assessments

### What does a count of one mating type establish?

identity: supported. Targets: traitmech:000613.

The count applies to the material examined in a culture. Demonstrating unisexual reproduction requires evidence about genetic contributions to offspring. The count alone leaves the route open.

### Why do the authors favor a sexual cycle in Huntiella?

evidence: supported. Targets: traitmech:000613.

The authors cite the appearance of the reproductive structures and the expression of mating genes. Haploid fruiting could also explain the spores. Comparisons among species do not distinguish the origin of those spores.

### Can the shape of a basidium identify the cells that gave rise to it?

scope: supported. Targets: traitmech:000613.

All three drawings show the same endpoint. Calling one route common still leaves two alternatives. The example illustrates the limits of morphology without extending the trait to every primarily homothallic yeast.

### Which species does the mating type label describe?

grounding: supported. Targets: traitmech:000613.

Wilson and colleagues attribute the MAT1-2 observation to Huntiella moniliformis. Secondary sources associate Neurospora africana with mat A and MAT1-1. The ambiguous comparison does not justify transferring a label between species.

### Which process establishes the genetic contribution to these offspring?

graph: unknown. Targets: traitmech:000613.

The reviewed evidence does not resolve the ancestry of individual spores. It also cannot establish that a particular protein determined the reproductive route. A causal graph would imply more than the observations show.

## Findings

### contribution: The source of genetic material in individual spores remains unresolved

major / open / confirmed; issue key: unisexual-reproduction-mating-type-contribution.

The Huntiella papers leave haploid fruiting open. The drawings for Phaffia illustrate how several routes can produce the same structure. Neither comparison traces the contributions of mating types to sexual offspring.

## Recommended Actions And Acceptance Checks

### review-offspring

Review direct evidence of the route to offspring for a documented saprobic isolate before assigning this trait or a mechanism.

- Verify the identity of the isolate, evidence for a sexual cycle and the mating types that contributed genetic material to offspring.
- Distinguish observations of parentage from inferences based on morphology or gene expression. Require direct support for the function and identity of any proposed protein.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/unisexual_reproduction.yaml; Definition and evidence in both open discussions | supports | The definition concerns the mating types that contribute genetic material. The discussions now distinguish a fruiting structure from evidence about who contributed to offspring. |
| previous | reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.yaml; Huntiella evidence assessment | context_only | The earlier review traces the claim about a fertile isolate to the 2015 comparison. Later studies cite that result. |
| sapfirst | DOI:10.1016/j.fgb.2015.04.008; Abstract, comparison of species | partial | Wilson and colleagues describe fertile cultures of Huntiella moniliformis with one mating type and interpret the spores as sexual offspring. The abstract does not trace the genetic material of individual spores. |
| saptext | DOI:10.1371/journal.pone.0192517; Introduction on the source of the earlier classification and Discussion on haploid fruiting and limitations of transcript measurements | partial | The authors favor a sexual cycle on the basis of similar structures in a related fungus and patterns of expression. They explicitly consider haploid fruiting as another explanation for spore production. |
| saplater | DOI:10.1186/s12864-023-09355-9; Abstract, comparison across species and conclusion | context_only | The abstract reports differences across species. That comparison cannot establish shared parentage or confirm a particular reproductive event. |
| david2016xml | DOI:10.1371/journal.pgen.1006110; Introduction on routes to a basidium, Results on mating types, Discussion of natural populations and S1 Figure legend | partial | The article describes primary homothallism in Phaffia rhodozyma. The population comparison found no evidence for cryptic mating types. Counts of signaling gene clusters cannot substitute for counts of mating types. |
| lifecycles1 | DOI:10.1371/journal.pgen.1006110; S1 Figure, all three rows under sexual reproduction | partial | S1 Figure shows a mother with its bud, two independent cells, and a single cell without conjugation. All three routes end with spores on a basidium. The drawing illustrates the article and contributes no separate lineage observation. |
| bellora2016xml | DOI:10.1186/s12864-016-3244-7; Introduction on the sexual stage | context_only | The introduction calls the mother and bud route common. Its frequency cannot identify the route for a particular spore. |
| terminology2015cloudxml | DOI:10.5598/imafungus.2015.06.01.13; Discussion of Neurospora africana and subsequent comparison with Huntiella | context_only | The review maps mat A to MAT1-1 for Neurospora africana. A later comparison with Huntiella mentions MAT-2 near the name of the first species. That sentence alone leaves the referent unclear. |
| klix2010pdf | DOI:10.1128/ec.00019-10; Page 895, Figure 1 legend in the PDF text layer | context_only | The Figure 1 legend groups Neurospora africana with fungi carrying MAT1-1. This paper supplies a secondary account for that species. |
| matapmc | DOI:10.1534/genetics.111.131458; Introduction, comparison with self-fertile Neurospora africana | context_only | The introduction associates mat A with self-fertile Neurospora africana and cites earlier work. This is further evidence of how authors use the name. It does not independently verify parentage. |
| inventory | Local document inventory; Species, terminology and article identifiers | context_only | The two searches returned 21 and 17 text matches respectively. No additional primary account of the 1994 Neurospora observations was identified within the material checked. |
| terminology | Local document inventory; Neurospora africana, mating types and historical citations | context_only | The inventory includes the two background accounts and the terminology review. Their use here is limited to how each identifies the mating type. |
| library | Local library catalog; Cached documents outside the worktree inventory | context_only | Six matches in the main search. The second search found no additional Neurospora result. Document counts can include duplicate reports of one study. |

## Limits And Additional Notes

- The 2015 experimental paper and 2023 comparison were available as abstracts. Their figures and supplements were outside this assessment.
- The 2018 article supports the authors’ interpretation and gives an alternative. RNA abundance cannot identify the genetic contributors to individual spores.
- The Phaffia drawing describes three routes. It is neither a record of a particular lineage nor independent replication of the article.
- The Neurospora comparison uses secondary sources. The cited 1994 originals were unavailable for this check.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T223720Z-saprobic-fungi-fruiting-and-parentage
kind: record
repository: CultureBotAI/TraitMech
title: Can a fruiting culture identify the mating types that contributed to the spores?
started_at: '2026-12-26T22:28:10Z'
finished_at: '2026-12-26T22:37:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the excerpts, the diagram and the species
    comparisons against the cited documents. No independent human review took place.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The authors favor a sexual cycle in Huntiella and discuss another route to
  spores. Three routes to a basidium in Phaffia illustrate why a fruiting structure
  alone cannot establish parentage. Both questions remain open.
scope:
  description: Review the evidence about fruiting and genetic contribution in the
    two open discussions of unisexual reproduction.
  selection: The previous review identified a gap between the observation of one mating
    type and proof of its contribution to offspring.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000613
  exclusions:
  - target: Other reproductive systems
    reason: The current assessment covers the saprobic comparisons. It does not resolve
      other cases in the record.
  - target: Historical primary observations in Neurospora
    reason: Only secondary accounts were available for the comparison of terminology.
source:
  git_revision: 599c0617d4c94f0b7cb298849c8bac9d3df5a75b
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/discussions/data.js
    sha256: 53ff8bd830f8b1cb4f80a4ebb5c186df8f1af853c491768eab6ad4db6edbc747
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
    sha256: 3d9a57a4f4dcceec1638c3f072357b23e8543642d80f2c404d83e27dc063fdaf
    role: context
  - path: data/traits/physiology/homothallism.yaml
    sha256: c9efcbf7fbc470987c5abbd811cf9292e4f5b7d49542f57cc43ce25be8856abb
    role: context
  - path: data/traits/physiology/parasexuality.yaml
    sha256: de21f7f2940efdf2e7f86b362ab96b38d237a679895298a59df13a8ff278919a
    role: context
  - path: data/traits/physiology/primary_homothallism.yaml
    sha256: d300db7a0f308f5cd63b0530126586f0de4bbab4e8ac63b9ca3d4165c0796543
    role: context
  - path: data/traits/physiology/pseudohomothallism.yaml
    sha256: 1aa60107619a223663411c2ef94883791c61ca6ec9296509a766c37b92613147
    role: context
  - path: data/traits/physiology/unisexual_reproduction.yaml
    sha256: 51c053214b9014d75f30a1e9ab9a9dd96df2bfcac472666686a06a0e85c5a411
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
  - path: history/records/unisexual_reproduction/2026-10-05T044954Z-codex-86f6d0.yaml
    sha256: 4bc140452bbca6bb486d9cc23dfee66b139c6aa04bcaa1ed654ca16ad2ae0695
    role: context
  - path: history/records/unisexual_reproduction/2026-10-05T050532Z-codex-d05aa9.yaml
    sha256: 702a02d4e88340154125a6d948e8c7e58398ef7ea73376d519db630eacd05e63
    role: context
  - path: history/records/unisexual_reproduction/2026-12-26T223107Z-codex-d3995d.yaml
    sha256: ff0a4ac3d7455335a9f2b1deee1a2ab4f3b3df7b9e643ea632ca4d99ca689783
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
    sha256: 0fe012f4acd546eb40639a66e5307996de0a0752f6c579de7c3010d0a1415748
    role: context
  - path: pages/category/ecology.html
    sha256: d5bd2c076d86966d2af7dcd662b6a5c94992c314d8e0b3f31021da532da031b8
    role: context
  - path: pages/category/environment.html
    sha256: af5937d0477d679a372cb732a2c683a2f093d53a10bc06c2f9322ad052af76ee
    role: context
  - path: pages/category/genomics.html
    sha256: a0bebe6def592b513517311562b7c448b3a98772d89f93c1c2e0a8c2e0de0aa8
    role: context
  - path: pages/category/metabolism.html
    sha256: 29946b4f3ffa0346d70142881a6aac819d5fb0bc52f95339197bd24dc8635dae
    role: context
  - path: pages/category/morphology.html
    sha256: 14e90abe1eb786ec97381f1ee537bb58eb85371863449429ca95d2f624b7c06e
    role: context
  - path: pages/category/observation.html
    sha256: 0b401874df5d84fbf08f2010e66ae8d8fdddacf33841a469f70bb824b06b9275
    role: context
  - path: pages/category/other.html
    sha256: 83e1908e8bb1c71b03011e0b3e65d298064934bc42f614d34a260b517800ac6b
    role: context
  - path: pages/category/physiology.html
    sha256: f72ce56f6f104faeb2c5f8b4aea21658ec91124c7276123693fd49fa33397508
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 89027dbbe860571a869c84de7b60da8625ad5592893265cef633ced9ddb35a47
    role: context
  - path: pages/category/upper.html
    sha256: c03ddb69c6d9a2678466d513a0cc69c62b872b9bccfda05425e62da951af8446
    role: context
  - path: pages/data/traits.json
    sha256: c7942231308d230a12850d46c29ed7b67fda58952f39a3eecf9bc383a64e4766
    role: context
  - path: pages/graph.html
    sha256: e406d6d6df202009d79cfe362b370d62def3710305b8f3ebb4d04e8247cdfa74
    role: context
  - path: pages/index.html
    sha256: afdbbd3c0ed19fce3f9c7dc1f7b4893ffc32586cac13f2ff0f90cad76ef04f5a
    role: context
  - path: pages/map.html
    sha256: 23a49e295145a67b8953674393cd2bc52004a7133561f575e1b885196a9d1d50
    role: context
  - path: pages/sequence-map.html
    sha256: 48f0eabc08fd6f8ad098df2b55859591710e40b749a77e6f38172d5edb4e0d60
    role: context
  - path: pages/traits/physiology/unisexual_reproduction.html
    sha256: c64f0f8d14d810af7c98ab4f7781b616c6b244d63719f802fdf66b31fe3ed719
    role: context
  - path: pages/umap.html
    sha256: bb47760fe1392d2ac6215f0e5f0296bdeb7e993b44d8294c68a92a169477063a
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 46a20755ede800046f3b0a285c77ed266bc716b39a6059dcae3adb71db642fd7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 97a9ec0156192b45ac7b39280875279f84247ec54a48c9b7d1f2be854b56b28c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 27c09ed2ada9520fb2021c8ae0bac298dd612b4031e528f0717658e15fbf5e63
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 37c8a391655754623145dd7740a065f66a3d0fd29c16b331c77f43667641ab15
    role: context
  - path: research/paedogamy-evidence-research-2026-12-26.md
    sha256: 0e18678ae856b4b84baf54c19c4bc0ee6f91ff372c18b948a0fb8d28b9c25c7f
    role: context
  - path: research/paedogamy-evidence-sources-2026-12-26.json
    sha256: f4589d5bd48c646fc172244ade713a156156a628dd168fa3112a9f25c6eb22e9
    role: context
  - path: research/primary_homothallism-causal-research-2026-12-16.md
    sha256: 86f966989d1c56e23f9b8543cadb46d36eba13fd0f73b85f72bb515043dd85f9
    role: context
  - path: research/primary_homothallism-causal-sources-2026-12-16.json
    sha256: efd648dec207288eb97d36c12cfa9dcf94f6e75711493138496732ffe198ea7b
    role: context
  - path: research/unisexual_reproduction-mechanism-followup-2026-12-19.json
    sha256: 55b115b7756aa02457d21f0ec28ead92140a174b766d36a1c88e7a078774d692
    role: context
  - path: research/unisexual_reproduction-mechanism-followup-2026-12-19.md
    sha256: 0b0de969d7d2c2645ffb75f2361f74679702cd8a5c1ab112acc1d48c0e15e263
    role: context
  - path: research/unisexual_reproduction-parentage-research-2026-12-26.md
    sha256: db69b417697094312dbebcea7044b5d80a012bf755e9e66d1fde9a8e9d1a79ad
    role: context
  - path: research/unisexual_reproduction-parentage-sources-2026-12-26.json
    sha256: ecef9828b44e4bb2a03200f73ff6ce85236622b9a6be5f1ea1e1ddf1ff7406bc
    role: context
  - path: reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.md
    sha256: 844488210c61284cab377c225beb01747d8fbb6706d3d985f2af8270726cbd66
    role: context
  - path: reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.yaml
    sha256: f02e0421c32c24ad99a169a8c6fc1157ca0ed6e781b3a8213c3eecbdcd4f9257
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_unisexual_reproduction_trait.py
    sha256: 706cda98405516993d94c3317ad67c874c997b24e30220ff1b6e30a6d2ee51a1
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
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
  - path: tests/test_add_unisexual_reproduction_trait.py
    sha256: 4a94983369bea5eb5586cf88ad53dfce8489051be449a19dc54ae8732f509974
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/unisexual_reproduction.yaml
  target_id: traitmech:000613
  label: unisexual reproduction
  ownership_note: Check the published natural history of saprobic Huntiella and Phaffia.
    Distinguish self-fertility in an isolate from evidence of a single mating type
    contributing to sexual progeny.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The revised observations
    introduce no protein or accession.
  target_ids:
  - traitmech:000613
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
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
  - traitmech:000613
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
  - traitmech:000613
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000613
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000613
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000613
  command: just validate-strict data/traits/physiology/unisexual_reproduction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    No example changed.
  target_ids:
  - traitmech:000613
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
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. Both discussion questions stay open. No
    example or graph was added.
  target_ids:
  - traitmech:000613
  command: .venv/bin/python .temp/causal-20261210/saprobe-parentage-m5-v1727/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the original abstract, the discussion of haploid fruiting, and
    the legend of S1 Figure against the diagram. Verified the species labels in the
    terminology comparison.
  target_ids:
  - traitmech:000613
  command: .venv/bin/python .temp/causal-20261210/saprobe-parentage-m5-v1727/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page and discussion index match the source record. Only the
    two discussions of this record gained evidence. The graph and protein audits stayed
    unchanged.
  target_ids:
  - traitmech:000613
  command: .venv/bin/python .temp/causal-20261210/saprobe-parentage-m5-v1727/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000613
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 105 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000613
  command: .venv/bin/python .temp/causal-20261210/saprobe-parentage-m5-v1727/inspect_final.py
    --apply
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
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. All priority rows are unchanged. The record still needs a
    causal graph.
  target_ids:
  - traitmech:000613
  command: .venv/bin/python .temp/causal-20261210/saprobe-parentage-m5-v1727/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/unisexual_reproduction.yaml
  locator: Definition and evidence in both open discussions
  accessed_at: '2026-12-26T22:37:20Z'
  support: supports
  summary: The definition concerns the mating types that contribute genetic material.
    The discussions now distinguish a fruiting structure from evidence about who contributed
    to offspring.
  snapshot_sha256: 51c053214b9014d75f30a1e9ab9a9dd96df2bfcac472666686a06a0e85c5a411
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.yaml
  locator: Huntiella evidence assessment
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The earlier review traces the claim about a fertile isolate to the 2015
    comparison. Later studies cite that result.
  snapshot_sha256: f02e0421c32c24ad99a169a8c6fc1157ca0ed6e781b3a8213c3eecbdcd4f9257
- evidence_id: sapfirst
  kind: primary_source
  reference: DOI:10.1016/j.fgb.2015.04.008
  locator: Abstract, comparison of species
  accessed_at: '2026-12-26T22:37:20Z'
  support: partial
  summary: Wilson and colleagues describe fertile cultures of Huntiella moniliformis
    with one mating type and interpret the spores as sexual offspring. The abstract
    does not trace the genetic material of individual spores.
  snapshot_sha256: 3d3a988620f48de5d5b631da52630aba41dbd584503f2ed24fc72d47bb34e39b
- evidence_id: saptext
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0192517
  locator: Introduction on the source of the earlier classification and Discussion
    on haploid fruiting and limitations of transcript measurements
  accessed_at: '2026-12-26T22:37:20Z'
  support: partial
  summary: The authors favor a sexual cycle on the basis of similar structures in
    a related fungus and patterns of expression. They explicitly consider haploid
    fruiting as another explanation for spore production.
  snapshot_sha256: 687d0e64315dc53ecf4d82167bffcb1c9188caca7842ba9739dce55430505d99
- evidence_id: saplater
  kind: primary_source
  reference: DOI:10.1186/s12864-023-09355-9
  locator: Abstract, comparison across species and conclusion
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The abstract reports differences across species. That comparison cannot
    establish shared parentage or confirm a particular reproductive event.
  snapshot_sha256: f4050124ef15d499e14a9fd3d920146f59d982d2a960df14eb28a8287d6ec586
- evidence_id: david2016xml
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1006110
  locator: Introduction on routes to a basidium, Results on mating types, Discussion
    of natural populations and S1 Figure legend
  accessed_at: '2026-12-26T22:37:20Z'
  support: partial
  summary: The article describes primary homothallism in Phaffia rhodozyma. The population
    comparison found no evidence for cryptic mating types. Counts of signaling gene
    clusters cannot substitute for counts of mating types.
  snapshot_sha256: b60434518b69f9a3c5b89f27c69c449adedeb8ee18f65df69efc957dbbf035ae
- evidence_id: lifecycles1
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1006110
  locator: S1 Figure, all three rows under sexual reproduction
  accessed_at: '2026-12-26T22:37:20Z'
  support: partial
  summary: S1 Figure shows a mother with its bud, two independent cells, and a single
    cell without conjugation. All three routes end with spores on a basidium. The
    drawing illustrates the article and contributes no separate lineage observation.
  snapshot_sha256: 5c2325b494e067cbeb8d2eef96d555a0c54bb5516901a8b1ddd489f454c09265
- evidence_id: bellora2016xml
  kind: primary_source
  reference: DOI:10.1186/s12864-016-3244-7
  locator: Introduction on the sexual stage
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The introduction calls the mother and bud route common. Its frequency cannot
    identify the route for a particular spore.
  snapshot_sha256: 4c33af4f530f1f51fb558d97a65fafcb730047adef66a1623d0290e6bf91b4ad
- evidence_id: terminology2015cloudxml
  kind: primary_source
  reference: DOI:10.5598/imafungus.2015.06.01.13
  locator: Discussion of Neurospora africana and subsequent comparison with Huntiella
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The review maps mat A to MAT1-1 for Neurospora africana. A later comparison
    with Huntiella mentions MAT-2 near the name of the first species. That sentence
    alone leaves the referent unclear.
  snapshot_sha256: d5fe6f50195584a1f15ab1c7344f58bcd149eaf5ce7aabb5c88118fdf6d13f8f
- evidence_id: klix2010pdf
  kind: primary_source
  reference: DOI:10.1128/ec.00019-10
  locator: Page 895, Figure 1 legend in the PDF text layer
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The Figure 1 legend groups Neurospora africana with fungi carrying MAT1-1.
    This paper supplies a secondary account for that species.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: matapmc
  kind: primary_source
  reference: DOI:10.1534/genetics.111.131458
  locator: Introduction, comparison with self-fertile Neurospora africana
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The introduction associates mat A with self-fertile Neurospora africana
    and cites earlier work. This is further evidence of how authors use the name.
    It does not independently verify parentage.
  snapshot_sha256: 8f1e782d451bfe8ac941d7ff208f7c7fc85277d6f1e4710e14b13f637b7ecb7f
- evidence_id: inventory
  kind: search
  reference: Local document inventory
  locator: Species, terminology and article identifiers
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The two searches returned 21 and 17 text matches respectively. No additional
    primary account of the 1994 Neurospora observations was identified within the
    material checked.
  snapshot_sha256: fc882f302924640b7255c702d8cd757faa7cba95d7c27461a05481a17800fbac
  search_scope: Searched 4,966 local text layers including hidden and ignored files.
    Checked article identifiers and names separately. Text extraction may miss figures
    and scans.
- evidence_id: terminology
  kind: search
  reference: Local document inventory
  locator: Neurospora africana, mating types and historical citations
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: The inventory includes the two background accounts and the terminology
    review. Their use here is limited to how each identifies the mating type.
  snapshot_sha256: e59d1e629146732f3e7cf2d9ae26cb89704a906c61e3787b0792695d286211df
  search_scope: Second search of the same local inventory with terms specific to Neurospora.
    No external access or optical character recognition.
- evidence_id: library
  kind: search
  reference: Local library catalog
  locator: Cached documents outside the worktree inventory
  accessed_at: '2026-12-26T22:37:20Z'
  support: context_only
  summary: Six matches in the main search. The second search found no additional Neurospora
    result. Document counts can include duplicate reports of one study.
  snapshot_sha256: 03a7dfd221b1917807d9affbad36797f15889cc16c0b50acb47e1f22dba728c1
  search_scope: Checked the text of 1,487 other local objects. Uncached files and
    unsupported formats are outside the scope.
assessments:
- assessment_id: identity
  area: identity
  topic: What does a count of one mating type establish?
  outcome: supported
  summary: The count applies to the material examined in a culture. Demonstrating
    unisexual reproduction requires evidence about genetic contributions to offspring.
    The count alone leaves the route open.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - record
  - previous
  - sapfirst
- assessment_id: cycle
  area: evidence
  topic: Why do the authors favor a sexual cycle in Huntiella?
  outcome: supported
  summary: The authors cite the appearance of the reproductive structures and the
    expression of mating genes. Haploid fruiting could also explain the spores. Comparisons
    among species do not distinguish the origin of those spores.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - sapfirst
  - saptext
  - saplater
- assessment_id: structure
  area: scope
  topic: Can the shape of a basidium identify the cells that gave rise to it?
  outcome: supported
  summary: All three drawings show the same endpoint. Calling one route common still
    leaves two alternatives. The example illustrates the limits of morphology without
    extending the trait to every primarily homothallic yeast.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - david2016xml
  - lifecycles1
  - bellora2016xml
- assessment_id: species
  area: grounding
  topic: Which species does the mating type label describe?
  outcome: supported
  summary: Wilson and colleagues attribute the MAT1-2 observation to Huntiella moniliformis.
    Secondary sources associate Neurospora africana with mat A and MAT1-1. The ambiguous
    comparison does not justify transferring a label between species.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - sapfirst
  - terminology2015cloudxml
  - klix2010pdf
  - matapmc
  - terminology
- assessment_id: contribution
  area: graph
  topic: Which process establishes the genetic contribution to these offspring?
  outcome: unknown
  summary: The reviewed evidence does not resolve the ancestry of individual spores.
    It also cannot establish that a particular protein determined the reproductive
    route. A causal graph would imply more than the observations show.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - record
  - saptext
  - lifecycles1
  - inventory
  - library
findings:
- finding_id: contribution
  issue_key: unisexual-reproduction-mating-type-contribution
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The source of genetic material in individual spores remains unresolved
  description: The Huntiella papers leave haploid fruiting open. The drawings for
    Phaffia illustrate how several routes can produce the same structure. Neither
    comparison traces the contributions of mating types to sexual offspring.
  target_ids:
  - traitmech:000613
  field_paths:
  - causal_graphs
  - discussions#unisexual-reproduction-scope-and-hierarchy
  - discussions#unisexual-reproduction-mechanism-and-examples
  evidence_ids:
  - sapfirst
  - saptext
  - saplater
  - david2016xml
  - lifecycles1
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/unisexual_reproduction.yaml
    role: authoritative trait record
actions:
- action_id: review-offspring
  description: Review direct evidence of the route to offspring for a documented saprobic
    isolate before assigning this trait or a mechanism.
  finding_ids:
  - contribution
  target_ids:
  - traitmech:000613
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/unisexual_reproduction.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the identity of the isolate, evidence for a sexual cycle and the mating
    types that contributed genetic material to offspring.
  - Distinguish observations of parentage from inferences based on morphology or gene
    expression. Require direct support for the function and identity of any proposed
    protein.
links:
- research/unisexual_reproduction-parentage-sources-2026-12-26.json
- research/unisexual_reproduction-parentage-research-2026-12-26.md
- history/records/unisexual_reproduction/2026-12-26T223107Z-codex-d3995d.yaml
- reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.yaml
- research/unisexual_reproduction-mechanism-followup-2026-12-19.md
limitations:
- The 2015 experimental paper and 2023 comparison were available as abstracts. Their
  figures and supplements were outside this assessment.
- The 2018 article supports the authors’ interpretation and gives an alternative.
  RNA abundance cannot identify the genetic contributors to individual spores.
- The Phaffia drawing describes three routes. It is neither a record of a particular
  lineage nor independent replication of the article.
- The Neurospora comparison uses secondary sources. The cited 1994 originals were
  unavailable for this check.
tags:
- microbiology
- physiology
- fungi
- reproduction
```
