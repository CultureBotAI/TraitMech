# When do dynein arm defects stop a cell from swimming?

- Review: 20261227T151344Z-algal-flagellar-paralysis
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T15:03:35Z
- Finished UTC: 2026-12-27T15:13:44Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

In the green alga Chlamydomonas reinhardtii, cells lacking I1 or the outer dynein arms alone still swam. Cells missing both had short, paralyzed flagella. Partial I1 assembly accompanied recovery of swimming even though E2 and G4 scored negative for phototaxis. Three earlier bacterial citations remain open.

## Scope And Provenance

Review the new mechanism of flagellar paralysis and its boundary with slow swimming, defective phototaxis and failure to extend flagella.

Selection: The earlier graph explains failed extension. Table I of the paper cited for slow swimming also contains a group with paralysis and groups that recovered swimming. Review that comparison within this record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b8d66976bbaa35fe52d24ce0eb0888c9751dacc0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000703 | data/traits/morphology/non_motile.yaml | maintained | non motile |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000703 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000703 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000703 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000703 | The UniProt audit reported no findings for 635 uses. |
| ground nodes | passed | True | METPO:1000703 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000703 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000703 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000703 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000703 | The regenerated discussion data are unchanged. |
| validate history | passed | True | METPO:1000703 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000703 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000703 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000703 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000703 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000703 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000703 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000703 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000703 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000703 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000703 | The validator rejected a missing edge reference, an invalid support code and an invalid node type. The candidate passed the guarded writer and the graph, predicate, snippet and anchor checks. |
| source check | passed | True | METPO:1000703 | Eight excerpts match the 1997 abstract or the 1999 article. The two table readings and the Figure 8 image agreed with the limits recorded in the source inventory. The article and protein entry share AJ243806. |
| rendered | passed | True | METPO:1000703 | Both earlier graphs are unchanged. All five new nodes, four edges and the protein example match the new graph. The export and priority table change a single record. |
| taxonomy | passed | True | METPO:1000703 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | METPO:1000703 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000703 | All 138 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000703 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000703 | Both versions give the same 20 recommendations for pH and salinity traits. Only the nonmotility row changed. Its score fell from 15 to 6 as the graph count rose from two to three. Its recommended action stayed the same. Both failures occurred on the same lines in both revisions. |

## Scientific And Domain Assessments

### What counted as nonmotility?

scope: supported. Targets: METPO:1000703.

The selected cells could not swim in liquid. Sinking alone cannot establish loss of self-propulsion. The study also describes paralyzed flagella and immotile progeny. No claim extends to the normal motility of the species.

### What does the accession identify?

grounding: supported. Targets: METPO:1000703.

The accession identifies the intact alpha chain. The alternate locus names, published sequence record and assignment of the subunit agree. A shared motor domain cannot distinguish the two heavy chains. The GO process describes assembly.

### Why does assembly have a protective edge?

graph: supported. Targets: METPO:1000703.

When the outer arms are absent, even partial I1 assembly can prevent the simultaneous absence of both groups of arms. The comparison of swimmers with the paralyzed group and the inheritance of recovery support the direction of the contribution. The effects of length and beat remain linked.

### Can a negative response to light identify a cell that cannot swim?

evidence: supported. Targets: METPO:1000703.

Three rows with negative phototaxis scores have positive mean swimming speeds. The graph uses a direct observation of immobility. It does not infer zero speed from a missing table cell.

### Which groups supplied the structural images?

consistency: supported. Targets: METPO:1000703.

The +OA groups in Figure 8 retain outer arms. They also occupy separate rows in the speed table. The graph uses the structural finding only to explain the partial complex.

### How much of the earlier record was checked?

provenance: concern. Targets: METPO:1000703.

The new mechanism and evidence have direct source checks. The definition citation, the first passage and two inherited examples await a comparison with the cited texts.

## Findings

### earlier-sources: The original bacterial citations still need a source check

minor / open / confirmed; issue key: non-motile-legacy-example-sources.

The earlier review left the definition reference, first excerpt and first two examples outside its scope. The available local evidence did not resolve them. This gap does not concern the observed swimming phenotypes of the alga.

## Recommended Actions And Acceptance Checks

### verify-sources

Compare the first description of nonmotility and the two early species examples with their original sources.

- Check the exact excerpt and the scope of the cited description in DOI 10.3389/fmicb.2025.1514643.
- Verify the two organism examples against NBK519004 and PMID 34779760. Keep the algal mechanism separate from these observations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/non_motile.yaml; causal_graphs[2] and the two earlier graphs | supports | The new graph has one five-node path to METPO:1000703. An assembly contribution has a protective effect against the combined defect. Both preceding graphs and all four canonical examples remain intact. |
| earlier | reviews/structured/20261226T103452Z-nonmotile-alga-passive-spreading/review.yaml; Limits on primary sources and interpretation of motility | context_only | The earlier assessment distinguished passive displacement, failed flagellar extension and slow swimming. Its first three inherited citations still require source checks. |
| manifest | research/non_motile-dynein-sources-2026-12-27.json; Graph identity, source hashes, evidence fields and reading limits | supports | Eight short passages match the 1997 abstract or the 1999 article. The XML and PDF are two representations of the latter study. All four snapshots carry forward pending registration states. |
| protein | source:uniprot:Q9SMH3-json; Reviewed entry 129, sequence 1, taxon 3055, aliases, EMBL and GO cross-references | supports | The intact protein belongs to Chlamydomonas reinhardtii. PF9 and IDA1 refer to DHC1. AJ243806 also appears in the Figure 2 caption. This supports the reference identity without assigning its full sequence to E2 or G4. |
| process | Gene Ontology release 2026-07-26; GO:0036159 and GO:0036156 | supports | GO:0036159 describes assembly of an inner arm. GO:0036156 denotes the component. Neither identifies its alpha chain. |
| chain | DOI:10.1091/mbc.8.4.607; Indexed abstract, PMID 9247642, immunoblot assignment and assembly phenotype | supports | The authors identified the I1 alpha heavy chain and found that the pf9-3 cells failed to assemble I1. The separate comparison involving both arm defects used pf9-2. |
| motors | DOI:10.1083/jcb.146.4.801; Abstract and Results on I1 components, including the passage citing Figure 6C | supports | The authors found I1 components in cells that recovered swimming. Shorter alpha chains could participate in partial assembly. The alpha motor domain and assembly of the rest of I1 have distinguishable contributions. |
| marker | DOI:10.1083/jcb.146.4.801; Figure 6 on p. 810, left group of lanes in panels B and C and the caption | supports | The IC140 band in panel C is visible in pf28, E2 and G4. The adjacent lane marked pf9pf28 lacks a comparable band. The E2 and G4 signals in panel B lie below the intact alpha chain in pf28. The caption reports a tubulin control without showing it. This comparison is qualitative. |
| observations | DOI:10.1083/jcb.146.4.801; Table I, page 804, strain names through the E2 and G4 rows | supports | The pf9-2 and pf9-2 arg2 rows both describe slow, smooth swimming. The pf28 row describes slow, jerky swimming. Short, paralyzed flagella distinguish the row with both defects. The E2 and G4 rows describe slow swimming with partial I1 and no outer arms. |
| inheritance | DOI:10.1083/jcb.146.4.801; Results on the three groups of progeny from E2 and G4 | supports | Two classes swam and one had short, immotile flagella. The return of the original phenotype supports the authors’ attribution of swimming recovery to Dhc1. The comparison concerns selected lines. |
| speed | DOI:10.1083/jcb.146.4.801; Table II, page 808, speed, beat frequency and phototaxis columns | supports | E2 and G4 swam at mean speeds of 36.1 and 41.2 µm/s and both scored negative for phototaxis. The pf9-2 and pf28 rows give 73.4 and 51.5 µm/s. There is no speed entry for the group with paralysis. |
| structure | DOI:10.1083/jcb.146.4.801; Figure 8 on page 812, panels a through h, with Results on I1 structure | supports | The authors attribute three missing lobes to pf9-3 and one to G4+OA and E2+OA. The difference plots compare the latter two lines with wild type in the presence of outer arms. These images cannot stand in for the cells with paralysis. |
| old-fields | data/traits/morphology/non_motile.yaml; definition_source, evidence[0] and canonical_examples[0:2] | context_only | The first passage cites DOI 10.3389/fmicb.2025.1514643. The two early examples cite the book entry NBK519004 and PMID 34779760. The graph makes no claim about the mechanism in those species. |
| search | Local literature catalog and archived evidence; Inherited DOI, book identifier, PMID and wording of the first excerpt | context_only | The search checked 2,349 catalog entries and 7,401 objects by hash. It did not identify a match. Uncached objects, size limits, skipped archive members and image-only text limit this result. |

## Limits And Additional Notes

- The 1997 paper was available as an abstract. The PDF and XML of the 1999 paper describe one study.
- Table II has no speed for the immotile cells. Length and beat failure are not separated in these cells.
- Figure 8 images concern other cells. The observations of recovery concern selected swimmers and do not estimate how often recovery occurs in nature.
- Earlier definition evidence and two bacterial examples remain outside this comparison. The original registration states are carried forward.
- Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T151344Z-algal-flagellar-paralysis
kind: record
repository: CultureBotAI/TraitMech
title: When do dynein arm defects stop a cell from swimming?
started_at: '2026-12-27T15:03:35Z'
finished_at: '2026-12-27T15:13:44Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the graph against the article text, original
    printed tables, structural panels and archived protein record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: In the green alga Chlamydomonas reinhardtii, cells lacking I1 or the outer
  dynein arms alone still swam. Cells missing both had short, paralyzed flagella.
  Partial I1 assembly accompanied recovery of swimming even though E2 and G4 scored
  negative for phototaxis. Three earlier bacterial citations remain open.
scope:
  description: Review the new mechanism of flagellar paralysis and its boundary with
    slow swimming, defective phototaxis and failure to extend flagella.
  selection: The earlier graph explains failed extension. Table I of the paper cited
    for slow swimming also contains a group with paralysis and groups that recovered
    swimming. Review that comparison within this record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000703
  exclusions:
  - target: Full reassessment of the older bacterial descriptions and IFT88 results
    reason: The two other graphs are unchanged. The original bacterial citations remain
      outside the identified primary material.
source:
  git_revision: b8d66976bbaa35fe52d24ce0eb0888c9751dacc0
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
    sha256: 9015e8d277aa1c19555ee42e288cfc19edf02689168720bf9259e598ae8c4938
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
    sha256: 92081876efb74f6bd46a8cabd754c6097620c4916c8ce91e936f66c6a7040bbc
    role: context
  - path: data/traits/morphology/motile.yaml
    sha256: 30a0170e8c345d8cff5af44132079765d6b1315a8529a0c8113ce6b996b14c0a
    role: context
  - path: data/traits/morphology/motility.yaml
    sha256: b4e0cee8f5683f3221f21abb46aa728933323c57ada74121a346f500ccbc5692
    role: context
  - path: data/traits/morphology/non_motile.yaml
    sha256: 0a82e4828daf5089860d302e3d1917816a494a44312031fa7ef38c09942f1797
    role: target
  - path: data/traits/morphology/palmelloid_formation.yaml
    sha256: 8f7b4430f6c3cc7fe84e6a8983bbfb20c8eee24469a5b4a33e052ef1358a1635
    role: context
  - path: data/traits/morphology/swimming_motility.yaml
    sha256: 9c18275bc484797071c332d273b5ca67f5691e0cf8b873f260bac51fc85cac50
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_resorption.yaml
    sha256: 65957644e830b10ed89319357145f7d113920bd2a61d642bc3e8f27927c6b8b2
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
  - path: history/records/non_motile/2026-12-26T102851Z-codex-0354c5.yaml
    sha256: cfb537cca7df3a39ab027e5fc524ed0e6bdc915a3c1bf3addcc9da612ad0a44d
    role: context
  - path: history/records/non_motile/2026-12-27T150653Z-codex-87201f.yaml
    sha256: ad5be782d0f4d2d7f7c5f00b3a959c6ed2d78cb34e397f45d2142578f4a63036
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
    sha256: 2f1c35a0b73f559de7965ad09af4a2cac6ce40617c759dc245a0717f28363b3c
    role: context
  - path: pages/category/ecology.html
    sha256: 07d7d4bf596b69de410422ca1d8d613a55cf08ba580bb0eb1d61c62bd982cad9
    role: context
  - path: pages/category/environment.html
    sha256: 0370df2e011c383c853f9a0a09424a964c843bc795aba6467878b727c787c798
    role: context
  - path: pages/category/genomics.html
    sha256: 0772885218a764c11ecff032dec5e1f400972cdc3035157fb68b20fe3a975a89
    role: context
  - path: pages/category/metabolism.html
    sha256: 833ce528faa20cda5a9e546205f9f73650543b8100719977b28b123cc536bffa
    role: context
  - path: pages/category/morphology.html
    sha256: b8631a60a51a50f50497dffd1a66a8f4e83ec420bb04973aa7f2b02507d06de3
    role: context
  - path: pages/category/observation.html
    sha256: ab9ac3afd067cb07851ab7ca0fb04a38082f731a73e752a5dccfd47d9bd0472e
    role: context
  - path: pages/category/other.html
    sha256: 5c15cbcfae265f31c74fb3c4759a9897d1f987bd497e22ec02fad706f5d0a2d9
    role: context
  - path: pages/category/physiology.html
    sha256: 4af524c0d2bf17e07a0a9fce1cfd6837883392902d178b02ec1e4b209f5e7b32
    role: context
  - path: pages/category/quantitative_property.html
    sha256: c447b85e9fce2a9067f8901f75da9af3f1df1e9be2de1045b06d60696ac0beb9
    role: context
  - path: pages/category/upper.html
    sha256: 887d587bfe206a432e77522178c5ec3822e151903b6f3a2ccf02d798bb038341
    role: context
  - path: pages/data/traits.json
    sha256: 4b5aee2703b9b5c64dc428509eddf67214f0fd58717a3efcf772e0b447a20c31
    role: context
  - path: pages/graph.html
    sha256: bc27944f8630f4f4a65c184c9fc75444ac1192df03cccce08c76e661209f287a
    role: context
  - path: pages/index.html
    sha256: 3546beb71619ad143405f44703dcd54a532cbfeae457ce99dd63af674dab1693
    role: context
  - path: pages/map.html
    sha256: 17468ae3e68d252e1e0cad00514c517a27aac90b1942d6da20ee0fd55b1cb978
    role: context
  - path: pages/sequence-map.html
    sha256: 5bd4329d7fd87559751d434a572111a102f1c9840cdd12fbba3bf97768c371fb
    role: context
  - path: pages/traits/morphology/motility.html
    sha256: 4ec3065126cfa146043dd6e7969e3fe7ccac67a1c83bc0edbef65d21542a5c53
    role: context
  - path: pages/traits/morphology/non_motile.html
    sha256: 83e02bab90ef7fc5c9c8723241981a3f2dd229290b2b99804390f458930214df
    role: context
  - path: pages/umap.html
    sha256: 65c0948b6207dcbbc918903a8df029079c66db47c9c4db48c66498c23a5ffdf4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 18fbf3e37baa3a352b8215ffa47b86610aebea7d8bcb39e04b9be7fe459b91c4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8c8f6edc8709aee4a448478509eaca85b7834a83878219acd8dd315636532438
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6567deb201286bb38b82a3c6f358f8f5f16fb201c34137e73841e6caa17f0371
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6acfbe51683cea0edac5a7fd9a42c8bcc37057379f64f5ceb8c8989aafaf2bda
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c2579da8c4d5356cd19fdfb0845b7c80076c7dfc6ef19d6e23a592f3d02eae05
    role: context
  - path: research/gravitaxis-causal-research-2026-12-16.md
    sha256: ee44816809abf7b7ca3a6e2028b063d80174da8f4bddf4e36a40e51d4688bc2f
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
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
  - path: research/non_motile-causal-research-2026-12-26.md
    sha256: 5ab7431bd9b2eb90b11ea70ab1b6dbb5485d47be21e7d0437e3258e71fe25179
    role: context
  - path: research/non_motile-causal-sources-2026-12-26.json
    sha256: 6bd404c63164d79d2251ba82edb2fbd5483add40cdafa33023b4d1991dabb2f4
    role: context
  - path: research/non_motile-dynein-research-2026-12-27.md
    sha256: aea807b8451ab694b3f19cc635eef86fcacc2e08769054520d96f420626534db
    role: context
  - path: research/non_motile-dynein-sources-2026-12-27.json
    sha256: a7a476f0331eebcdeb1d492dfa91b7dfe19ff38f4f1d053391265eaba3ac3a4b
    role: context
  - path: research/palmelloid_formation-causal-research-2026-12-16.md
    sha256: cf9a3749a6ea440ef02873a93a2aa478030c8ae329941c5faf9f9e4afd5043aa
    role: context
  - path: research/palmelloid_formation-causal-sources-2026-12-16.json
    sha256: 34aef382ba3fc09d6bcb23a38c71eb8d4772b4152845a72ae21b746bb0833bf7
    role: context
  - path: research/traits/morphology/non_motile-deep-research-falcon.md
    sha256: d1639479ba94e14f1006fc4d66650f4acd1ab19daa84e0eecac33c544cd4f8a6
    role: context
  - path: research/viscotaxis-causal-research-2026-12-16.md
    sha256: 06a3f85049c40ecdb8361f594a817825a793cc213062fd72bbd88f377d2bc0e0
    role: context
  - path: reviews/structured/20261226T103452Z-nonmotile-alga-passive-spreading/review.yaml
    sha256: ab258004b5d7d02d77dbe35ea4c55c1ef1661eb8e8308285553051133c2aeea4
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_morphology_motility_exemplars.py
    sha256: 2e908ab31cac7092e80b8e7a9a9092786075851e7073c942faaed02ce3b96035
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/check_pathway_links.py
    sha256: 208abc567fe7036a181eea579ae0e4c686949af2c7f11f09547111791cf5ad4a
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
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_expansion_driven_sliding_motility_trait.py
    sha256: 0ee382e20161a69418d33ba64bd7833bebe7f2c3fbc53b732f3ff312d31bd1d0
    role: context
  - path: tests/test_add_palmelloid_formation_trait.py
    sha256: 29aa6a6101aaa361b739b906e64fdeda7c0a39939b47bced49cd13e3046b67c2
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
  target_id: METPO:1000703
  path: data/traits/morphology/non_motile.yaml
  label: non motile
  ownership_note: Compare loss of swimming with slower swimming in Chlamydomonas.
    Check the motor and assembly evidence separately, with particular attention to
    the two genetic backgrounds in the primary paper. Retain the earlier bacterial
    source questions.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 635 uses.
  target_ids:
  - METPO:1000703
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The regenerated discussion data are unchanged.
  target_ids:
  - METPO:1000703
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000703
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
  - METPO:1000703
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
  - METPO:1000703
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000703
  command: just validate data/traits/morphology/non_motile.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000703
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
  - METPO:1000703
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
  - METPO:1000703
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000703
  command: just validate-strict data/traits/morphology/non_motile.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000703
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
  - METPO:1000703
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
  - METPO:1000703
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Eight excerpts match the 1997 abstract or the 1999 article. The two table
    readings and the Figure 8 image agreed with the limits recorded in the source
    inventory. The article and protein entry share AJ243806.
  target_ids:
  - METPO:1000703
  command: Compare the primary text, Tables I and II, Figure 8 and the archived protein
    entry
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both earlier graphs are unchanged. All five new nodes, four edges and the
    protein example match the new graph. The export and priority table change a single
    record.
  target_ids:
  - METPO:1000703
  command: Compare the rendered graphs, protein example and evidence with the validated
    record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - METPO:1000703
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000703
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 138 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000703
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
  - METPO:1000703
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the nonmotility row changed. Its score fell from 15 to 6 as the graph count
    rose from two to three. Its recommended action stayed the same. Both failures
    occurred on the same lines in both revisions.
  target_ids:
  - METPO:1000703
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/non_motile.yaml
  locator: causal_graphs[2] and the two earlier graphs
  accessed_at: '2026-12-27T15:13:43Z'
  support: supports
  summary: The new graph has one five-node path to METPO:1000703. An assembly contribution
    has a protective effect against the combined defect. Both preceding graphs and
    all four canonical examples remain intact.
  snapshot_sha256: 0a82e4828daf5089860d302e3d1917816a494a44312031fa7ef38c09942f1797
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261226T103452Z-nonmotile-alga-passive-spreading/review.yaml
  locator: Limits on primary sources and interpretation of motility
  accessed_at: '2026-12-27T15:13:43Z'
  support: context_only
  summary: The earlier assessment distinguished passive displacement, failed flagellar
    extension and slow swimming. Its first three inherited citations still require
    source checks.
  snapshot_sha256: ab258004b5d7d02d77dbe35ea4c55c1ef1661eb8e8308285553051133c2aeea4
- evidence_id: manifest
  kind: record_content
  reference: research/non_motile-dynein-sources-2026-12-27.json
  locator: Graph identity, source hashes, evidence fields and reading limits
  accessed_at: '2026-12-27T15:13:43Z'
  support: supports
  summary: Eight short passages match the 1997 abstract or the 1999 article. The XML
    and PDF are two representations of the latter study. All four snapshots carry
    forward pending registration states.
  snapshot_sha256: a7a476f0331eebcdeb1d492dfa91b7dfe19ff38f4f1d053391265eaba3ac3a4b
- evidence_id: protein
  kind: database
  reference: source:uniprot:Q9SMH3-json
  locator: Reviewed entry 129, sequence 1, taxon 3055, aliases, EMBL and GO cross-references
  accessed_at: '2026-12-27T15:13:43Z'
  support: supports
  summary: The intact protein belongs to Chlamydomonas reinhardtii. PF9 and IDA1 refer
    to DHC1. AJ243806 also appears in the Figure 2 caption. This supports the reference
    identity without assigning its full sequence to E2 or G4.
  snapshot_sha256: 00ef23a156b891dbf6d8ee098bb8158ea51beaeb2d239f626ceccbee509357c6
- evidence_id: process
  kind: authority
  reference: Gene Ontology release 2026-07-26
  locator: GO:0036159 and GO:0036156
  accessed_at: '2026-12-27T15:13:43Z'
  support: supports
  summary: GO:0036159 describes assembly of an inner arm. GO:0036156 denotes the component.
    Neither identifies its alpha chain.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chain
  kind: primary_source
  reference: DOI:10.1091/mbc.8.4.607
  locator: Indexed abstract, PMID 9247642, immunoblot assignment and assembly phenotype
  accessed_at: '2026-12-27T15:13:43Z'
  support: supports
  summary: The authors identified the I1 alpha heavy chain and found that the pf9-3
    cells failed to assemble I1. The separate comparison involving both arm defects
    used pf9-2.
  snapshot_sha256: 83ebff660ddf9b762159c1c0c7470580f4224ea9e61b773cf88dc919ed68a92b
- evidence_id: motors
  kind: primary_source
  reference: DOI:10.1083/jcb.146.4.801
  locator: Abstract and Results on I1 components, including the passage citing Figure
    6C
  accessed_at: '2026-12-27T15:13:43Z'
  support: supports
  summary: The authors found I1 components in cells that recovered swimming. Shorter
    alpha chains could participate in partial assembly. The alpha motor domain and
    assembly of the rest of I1 have distinguishable contributions.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: marker
  kind: primary_source
  reference: DOI:10.1083/jcb.146.4.801
  locator: Figure 6 on p. 810, left group of lanes in panels B and C and the caption
  accessed_at: '2026-12-27T15:13:44Z'
  support: supports
  summary: The IC140 band in panel C is visible in pf28, E2 and G4. The adjacent lane
    marked pf9pf28 lacks a comparable band. The E2 and G4 signals in panel B lie below
    the intact alpha chain in pf28. The caption reports a tubulin control without
    showing it. This comparison is qualitative.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: observations
  kind: primary_source
  reference: DOI:10.1083/jcb.146.4.801
  locator: Table I, page 804, strain names through the E2 and G4 rows
  accessed_at: '2026-12-27T15:13:44Z'
  support: supports
  summary: The pf9-2 and pf9-2 arg2 rows both describe slow, smooth swimming. The
    pf28 row describes slow, jerky swimming. Short, paralyzed flagella distinguish
    the row with both defects. The E2 and G4 rows describe slow swimming with partial
    I1 and no outer arms.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: inheritance
  kind: primary_source
  reference: DOI:10.1083/jcb.146.4.801
  locator: Results on the three groups of progeny from E2 and G4
  accessed_at: '2026-12-27T15:13:44Z'
  support: supports
  summary: Two classes swam and one had short, immotile flagella. The return of the
    original phenotype supports the authors’ attribution of swimming recovery to Dhc1.
    The comparison concerns selected lines.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: speed
  kind: primary_source
  reference: DOI:10.1083/jcb.146.4.801
  locator: Table II, page 808, speed, beat frequency and phototaxis columns
  accessed_at: '2026-12-27T15:13:44Z'
  support: supports
  summary: E2 and G4 swam at mean speeds of 36.1 and 41.2 µm/s and both scored negative
    for phototaxis. The pf9-2 and pf28 rows give 73.4 and 51.5 µm/s. There is no speed
    entry for the group with paralysis.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: structure
  kind: primary_source
  reference: DOI:10.1083/jcb.146.4.801
  locator: Figure 8 on page 812, panels a through h, with Results on I1 structure
  accessed_at: '2026-12-27T15:13:44Z'
  support: supports
  summary: The authors attribute three missing lobes to pf9-3 and one to G4+OA and
    E2+OA. The difference plots compare the latter two lines with wild type in the
    presence of outer arms. These images cannot stand in for the cells with paralysis.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: old-fields
  kind: record_content
  reference: data/traits/morphology/non_motile.yaml
  locator: definition_source, evidence[0] and canonical_examples[0:2]
  accessed_at: '2026-12-27T15:13:44Z'
  support: context_only
  summary: The first passage cites DOI 10.3389/fmicb.2025.1514643. The two early examples
    cite the book entry NBK519004 and PMID 34779760. The graph makes no claim about
    the mechanism in those species.
  snapshot_sha256: 0a82e4828daf5089860d302e3d1917816a494a44312031fa7ef38c09942f1797
- evidence_id: search
  kind: search
  reference: Local literature catalog and archived evidence
  locator: Inherited DOI, book identifier, PMID and wording of the first excerpt
  accessed_at: '2026-12-27T15:13:44Z'
  support: context_only
  summary: The search checked 2,349 catalog entries and 7,401 objects by hash. It
    did not identify a match. Uncached objects, size limits, skipped archive members
    and image-only text limit this result.
  snapshot_sha256: 528875ae29f3d22c8dee3a9bb02b873fafa72ab625703bf10a3ef27f3025db59
  search_scope: Included ignored source paths, local cache objects and catalog metadata.
    Examined text and PDF extractions and selected ZIP and Office members. Limits
    were 64 MiB per object and 16 MiB per member. Excluded acquisition logs.
assessments:
- assessment_id: phenotype
  area: scope
  topic: What counted as nonmotility?
  outcome: supported
  summary: The selected cells could not swim in liquid. Sinking alone cannot establish
    loss of self-propulsion. The study also describes paralyzed flagella and immotile
    progeny. No claim extends to the normal motility of the species.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - record
  - observations
  - inheritance
  - earlier
- assessment_id: identity
  area: grounding
  topic: What does the accession identify?
  outcome: supported
  summary: The accession identifies the intact alpha chain. The alternate locus names,
    published sequence record and assignment of the subunit agree. A shared motor
    domain cannot distinguish the two heavy chains. The GO process describes assembly.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - protein
  - chain
  - process
  - manifest
- assessment_id: direction
  area: graph
  topic: Why does assembly have a protective edge?
  outcome: supported
  summary: When the outer arms are absent, even partial I1 assembly can prevent the
    simultaneous absence of both groups of arms. The comparison of swimmers with the
    paralyzed group and the inheritance of recovery support the direction of the contribution.
    The effects of length and beat remain linked.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - observations
  - marker
  - motors
  - inheritance
  - record
- assessment_id: assays
  area: evidence
  topic: Can a negative response to light identify a cell that cannot swim?
  outcome: supported
  summary: Three rows with negative phototaxis scores have positive mean swimming
    speeds. The graph uses a direct observation of immobility. It does not infer zero
    speed from a missing table cell.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - speed
  - observations
- assessment_id: panels
  area: consistency
  topic: Which groups supplied the structural images?
  outcome: supported
  summary: The +OA groups in Figure 8 retain outer arms. They also occupy separate
    rows in the speed table. The graph uses the structural finding only to explain
    the partial complex.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - structure
  - speed
  - motors
- assessment_id: earlier-claims
  area: provenance
  topic: How much of the earlier record was checked?
  outcome: concern
  summary: The new mechanism and evidence have direct source checks. The definition
    citation, the first passage and two inherited examples await a comparison with
    the cited texts.
  target_ids:
  - METPO:1000703
  evidence_ids:
  - earlier
  - old-fields
  - search
findings:
- finding_id: earlier-sources
  issue_key: non-motile-legacy-example-sources
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The original bacterial citations still need a source check
  description: The earlier review left the definition reference, first excerpt and
    first two examples outside its scope. The available local evidence did not resolve
    them. This gap does not concern the observed swimming phenotypes of the alga.
  target_ids:
  - METPO:1000703
  field_paths:
  - definition_source
  - evidence
  - canonical_examples
  evidence_ids:
  - earlier
  - old-fields
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/non_motile.yaml
    role: authoritative trait record
actions:
- action_id: verify-sources
  description: Compare the first description of nonmotility and the two early species
    examples with their original sources.
  finding_ids:
  - earlier-sources
  target_ids:
  - METPO:1000703
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/non_motile.yaml
    role: authoritative trait record
  acceptance_checks:
  - Check the exact excerpt and the scope of the cited description in DOI 10.3389/fmicb.2025.1514643.
  - Verify the two organism examples against NBK519004 and PMID 34779760. Keep the
    algal mechanism separate from these observations.
links:
- research/non_motile-dynein-sources-2026-12-27.json
- research/non_motile-dynein-research-2026-12-27.md
- history/records/non_motile/2026-12-27T150653Z-codex-87201f.yaml
- research/non_motile-causal-sources-2026-12-26.json
- research/gravitaxis-causal-sources-2026-12-16.json
- research/motility-causal-sources-2026-12-26.json
- reviews/structured/20261226T103452Z-nonmotile-alga-passive-spreading/review.yaml
limitations:
- The 1997 paper was available as an abstract. The PDF and XML of the 1999 paper describe
  one study.
- Table II has no speed for the immotile cells. Length and beat failure are not separated
  in these cells.
- Figure 8 images concern other cells. The observations of recovery concern selected
  swimmers and do not estimate how often recovery occurs in nature.
- Earlier definition evidence and two bacterial examples remain outside this comparison.
  The original registration states are carried forward.
- Two optional priority assertions failed on both revisions.
tags:
- microbiology
- motility
- flagella
- dynein
```
