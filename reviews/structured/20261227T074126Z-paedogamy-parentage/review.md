# Do the observed diatom gametes come from one gametangium?

- Review: 20261227T074126Z-paedogamy-parentage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T07:29:10Z
- Finished UTC: 2026-12-27T07:41:26Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Four single-clone cultures produced auxospores. Their cellular parentage remains unknown. The illustrated fusion pair came from different gametangia. The proposed role of WDR55 rests on expression timing and analogy. Neither study explains the fusion of two gametes from one gametangium.

## Scope And Provenance

Assess parentage and the proposed cause of gamete fusion in the open diatom mechanism discussion.

Selection: Paedogamy lacks a causal graph. Two archived studies bear on parentage and a candidate protein.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1070e165448829fbcb242905b94dc2056933130f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000624 | data/traits/physiology/paedogamy.yaml | maintained | paedogamy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000624 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000624 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000624 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000624 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000624 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000624 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000624 | Only the paedogamy mechanism discussion changed in the index. It now includes four excerpts from two studies. |
| validate history | passed | True | traitmech:000624 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000624 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000624 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000624 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000624 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000624 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000624 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000624 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000624 | All 966 examples passed structural checks. Live taxon resolution was disabled. No example changed. |
| discussion and provenance tests | passed | True | traitmech:000624 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000624 | The trial preserved the parent, the single canonical example and the original excerpts. The graph, anchor and snippet audits found no new issues. |
| source check | passed | True | traitmech:000624 | All four excerpts matched the archived text. The printed table and two XML versions agree on all 14 controls. The grouped expression stages appear in Figure 3 of the HAL manuscript. |
| rendered | passed | True | traitmech:000624 | Only paedogamy changed among 1,130 exported traits. One of 1,069 discussion rows changed. The priority files were identical to the previous revision. |
| qc | passed | True | traitmech:000624 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000624 | All 133 recorded inputs match the local source commit. |

## Scientific And Domain Assessments

### Which parentage criterion defines paedogamy?

identity: supported. Targets: traitmech:000624.

A single gametangium supplies both gametes. A clone can contain many gametangia. The existing definition retains the necessary distinction.

### What do the examples establish about fusion?

scope: supported. Targets: traitmech:000624.

The Nitzschia excerpt describes protoplast fusion. The Neidium abstract places nuclear fusion after expansion begins. Neither account warrants a common timeline for the two taxa.

### Which results can be traced to the diagonal of Table 3?

provenance: supported. Targets: traitmech:000624.

Among 14 Plagiogramma tsawwassen clones, four produced auxospores and three produced gametes only. Seven entries carry an asterisk. The prose lists just two of the three gamete-only clones in one passage. The table and a later passage identify Van4:7 as the third.

### Can the images establish the origin of the four intraclonal outcomes?

evidence: unknown. Targets: traitmech:000624.

Figure 3G and H show two views of one pair from separate gametangia. They leave the cellular parentage of the four intraclonal outcomes unresolved.

### Does WDR55 expression distinguish pairing from fusion?

evidence: unknown. Targets: traitmech:000624.

Sampling grouped gametes and zygotes. The authors propose roles in pairing or fusion by analogy with a plant protein. The expression evidence cannot separate these possibilities or assign a causal role in paedogamy.

### Can a causal edge explain fusion between gametes from one cell?

graph: unknown. Targets: traitmech:000624.

The observations establish parts of the reproductive sequence. They do not link a physical or molecular cause to fusion between gametes of a verified single gametangium. The graph remains open.

## Findings

### cause: The cause of fusion between gametes of one gametangium remains unresolved

major / open / confirmed; issue key: gamete-parentage-and-fusion.

The single-clone counts leave cellular parentage open. The images show distinct parents and the transcript measurements combine reproductive stages. These observations cannot establish a causal edge for paedogamy.

## Recommended Actions And Acceptance Checks

### check-origin

Reassess the mechanism when primary evidence connects verified gamete parentage to an observed cause of fusion.

- Establish that the two gametes arise from one gametangium. Distinguish the fusion of protoplasts from later nuclear events.
- Require direct support for the proposed causal step in the stated taxon. Keep expression associations and analogies separate from demonstrated function.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/paedogamy.yaml; Definition, canonical example and open mechanism discussion | supports | The definition requires both gametes to originate in the same gametangium. The discussion now separates that criterion from evidence of intraclonal reproduction. |
| prior | reviews/structured/20261226T091328Z-paedogamy-cell-partners/review.yaml; Earlier paedogamy assessment and remaining evidence gap | context_only | The prior review separated protoplast fusion from later events involving the nuclei. It left the causal graph open. |
| termsweb | DOI:10.1080/0269249X.2013.791344; Section 5.2.1, indexed excerpt | supports | The two fusing gametes form in a single gametangium. Only the stored clause was available. |
| legacyweb | DOI:10.3390/d14121133; Results 3.3, indexed Nitzschia excerpt | partial | The authors describe fusion of protoplasts. This excerpt gives no time for nuclear fusion. |
| neidiummed | doi:10.1007/s12223-008-0018-x; Indexed abstract, PMID 18500631 | partial | Nuclear fusion followed the onset of auxospore expansion in Neidium cf. ampliatum. |
| bandsxml | doi:10.1371/journal.pone.0181413; Results on mating, Table 3 and Figure 3 caption | partial | Fourteen Plagiogramma tsawwassen controls include four with auxospores and three with only gametes. Parentage was unresolved in the four. The male and female partners in Figure 3 came from distinct gametangia. |
| bandspdf | doi:10.1371/journal.pone.0181413; Printed pp. 10–11, 15 and 18–20. Visual check of pp. 11 and 18–20. | partial | Figure 3G and H show one pair. The third gamete-only control appears in the Table 3 diagonal and in the paragraph continued on page 20. |
| diatom2017plos | doi:10.1371/journal.pone.0181413; Publisher XML, Table 3 | partial | The header labels and every matrix entry agree with the archived PMC XML for this same paper. |
| chronug | https://hal.science/hal-04526238; HAL manuscript hal-04526238, lines 153–155, 381–385 and 549–554, Figure 3A and C. Visual check of PDF pp. 1, 20, 21 and 29. | partial | Samples representing gametes and zygotes share a time point. The authors propose a role for WDR55 in pairing or fusion. The graph question concerns two gametes from one gametangium. |
| chronmed | doi:10.1111/mec.17320; Article abstract, PMID 38506152 | partial | The published abstract describes a comparison of gene expression across stages in two diatoms. The WDR55 proposal was read in the archived manuscript. |
| local | Local publication catalog and archived research; Diatom parentage, paedogamy, gamete fusion and named taxa | context_only | The search returned 23 text matches. Eight archived objects from five publications were checked. Multiple versions of a study supply one line of evidence. |

## Limits And Additional Notes

- Only the retained definition and Nitzschia excerpts and the Neidium abstract were rechecked for the three original claims.
- The two images of fusion have no demonstrated link to any of the four clones with intraclonal auxospores.
- The expression comparison used the HAL manuscript and the published abstract. Figure S7 and the underlying measurements were outside this review.
- Only local evidence with readable text was screened. Live taxon resolution and external retrieval were disabled.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T074126Z-paedogamy-parentage
kind: record
repository: CultureBotAI/TraitMech
title: Do the observed diatom gametes come from one gametangium?
started_at: '2026-12-27T07:29:10Z'
finished_at: '2026-12-27T07:41:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent edited the record and checked the archived passages,
    counts, illustrations and rendered page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Four single-clone cultures produced auxospores. Their cellular parentage
  remains unknown. The illustrated fusion pair came from different gametangia. The
  proposed role of WDR55 rests on expression timing and analogy. Neither study explains
  the fusion of two gametes from one gametangium.
scope:
  description: Assess parentage and the proposed cause of gamete fusion in the open
    diatom mechanism discussion.
  selection: Paedogamy lacks a causal graph. Two archived studies bear on parentage
    and a candidate protein.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000624
  exclusions:
  - target: Yeast conjugation and higher-level classification
    reason: The question concerns diatom gametes that share a parent cell. The earlier
      review addresses the separate yeast usage.
source:
  git_revision: 1070e165448829fbcb242905b94dc2056933130f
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
    sha256: b77a0cf8588aea4b4580ca37de0a1fe02e0ad58f1932c46e3280a0a44ef183dc
    role: context
  - path: app/dashboard/priority.json
    sha256: 288cb703f818d77494d2e3d9ce8a14618cbbe9d1a6cab0bf33f2c2b67f877e52
    role: context
  - path: app/discussions/data.js
    sha256: f355083471e91e3fdf6c075676d849c57e98fa0add59abf88f9a8a005e14e366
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
    sha256: 224d1da05464e864dba7e67c92de9ef19878034eca1ad8d4386b032c838c95c1
    role: context
  - path: data/traits/physiology/anisogamy.yaml
    sha256: 87500455584bd16e93c9e654d676e76277868c6bbebcce5785c883d8691a99a0
    role: context
  - path: data/traits/physiology/autogamy.yaml
    sha256: df86937dc8bf18f8f107ff1faaac17e227ce672583c72773baedf61fd41a1208
    role: context
  - path: data/traits/physiology/automixis.yaml
    sha256: d8addd2cb1293c1d00761b9b5e6b7f38e4d5ed2c106e28f4e945e678a58f3079
    role: context
  - path: data/traits/physiology/oogamy.yaml
    sha256: 631cad57e6980c9a414aa69ab0aca3008d55615433710e7ec8fcf639138194e5
    role: context
  - path: data/traits/physiology/paedogamy.yaml
    sha256: ad75580729ba4ae0f8bb094c5b867f8ca72fa6876338fc21a140f3e4c55497a7
    role: target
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
  - path: history/records/paedogamy/2026-10-05T171614Z-codex-1ec85b.yaml
    sha256: 1f80e8f055ee3c7dc4744bbc2c0f3598a8900c58d8dba53cf8bab92e5a939730
    role: context
  - path: history/records/paedogamy/2026-10-05T182235Z-codex-1c816d.yaml
    sha256: 097010e63c9bd970a4a20de9bc822d66ba3d117ede30b4c81a78001a35aa364e
    role: context
  - path: history/records/paedogamy/2026-12-26T090805Z-codex-4e9f64.yaml
    sha256: d7a6335d7d94e6289fb3e3b3d88a479df3508362cb4cbacfce55a40fd2ebf70a
    role: context
  - path: history/records/paedogamy/2026-12-27T073401Z-codex-d8a93d.yaml
    sha256: 1969c9c1537243702bafc9cedb1d5e9913e8a4f59d3fc146a3a8f90f6d8e0215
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
    sha256: 3eaba95459ca66eb38b6c90cf382ea5da560bcf74ea5719273c75ecb0228d135
    role: context
  - path: pages/category/ecology.html
    sha256: d1d2cf6d29d2e9794264dd8f2ded8ad4cddb32e43a0e309b06040608d7129366
    role: context
  - path: pages/category/environment.html
    sha256: a9d309920598564f8372417b9b8378693237cd1ff876e3a2550457b1d21b8c43
    role: context
  - path: pages/category/genomics.html
    sha256: 08faae4d73242540bd8175ca3d042ba1974894b701dc8b8559b1f00368d5fb16
    role: context
  - path: pages/category/metabolism.html
    sha256: 390f26082e03699e760ce00a72d52a8349f756069193f2cc7dc2f3029158ea7f
    role: context
  - path: pages/category/morphology.html
    sha256: c5c29f2c94028470988e583e44beec51f98a6a72cbb8a95e97e98cc70933fcb0
    role: context
  - path: pages/category/observation.html
    sha256: 84e18442e060d26a9a094d7429aaaf54278965000291b35087afc631d2c675f4
    role: context
  - path: pages/category/other.html
    sha256: 675d269a4a9ebda1571243d373b42bd7f529a42e150326c205af6da9331a47fa
    role: context
  - path: pages/category/physiology.html
    sha256: c912b7a8efaddbce74269ed82c87bdd8613fd1e618b73f6fe82a0e9ce419528c
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 26f42fe4ccce89e6bc3491a47b968eef0e0db844e6965f6e62218063e45fab37
    role: context
  - path: pages/category/upper.html
    sha256: 6c1dde28caddd73da7ad17ee215aec59cb893ae2fb0249c8c5385b6e283bdc7a
    role: context
  - path: pages/data/traits.json
    sha256: 628472e4132891e23f9fd1948504a9762e398036963336b2cf2124af5455e346
    role: context
  - path: pages/graph.html
    sha256: 9336ecafd9862aada4a6163857ba7dd25d008240ae7a29be6b922c9ad2b1f96d
    role: context
  - path: pages/index.html
    sha256: 3abe37573fd9eb765d3e9ef4094134c67052d6a4f3d9201e81a9812b25c198cd
    role: context
  - path: pages/map.html
    sha256: 4fb79aefd9b944fb0d021eb8688974a042eb3085768adf24331d27f41f0fc6ac
    role: context
  - path: pages/sequence-map.html
    sha256: 11f69432426479f2b431e5e227864cf5f94f56fa4283a0e4280fd89918f25388
    role: context
  - path: pages/traits/physiology/paedogamy.html
    sha256: 0a9828f8f29a833cba33490c0d9e83c8ae23f58d4f41386cc0b098fe727a8239
    role: context
  - path: pages/umap.html
    sha256: 0b91c53b05d8c172e86814b86a60b22eff9c45eb78c72fdd3c84f74e907cd481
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
    sha256: bea3f4005f3f0693f874fc035f0b8324b0284d11e612fa806b417409c8ac6352
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6fc407f9b7aefea6ca787a5aaf110d54874038fd0bbcc3ac4d0003e8701a24f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 14660b073be560eedfc82bec10a71e8e4bdbb09f97375adfc86c2bd7c3376b0a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1c64b83bada6840b60de2c92eb2592bb7419509e1d78a6e5a45692cfa4feb751
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/anisogamy-causal-sources-2026-12-16.json
    sha256: 6871b06c9eed98a68ffb75208b87d80a265dcb15d2c8176076de08e86cc8ed76
    role: context
  - path: research/automixis-causal-sources-2026-12-16.json
    sha256: 6a21ad81181e0ac3c2b8e673701954323ea10abb9625dfc53161e427727443a1
    role: context
  - path: research/diatom_perizonium_production-layer-sources-2026-12-26.json
    sha256: 01281a9e5a03c292c895d136934b4458cec972806cf6aabbf51dea1c414ec087
    role: context
  - path: research/diatom_perizonium_production-mechanism-assessment-2026-12-17.json
    sha256: 605b15334bce48b3721e9cec88b33a6f7530a2815891a1fdbbff873122b46f4c
    role: context
  - path: research/diatom_perizonium_production-mechanism-followup-2026-12-18.json
    sha256: 81f6e5219bc138bc65c542066bde9d48e0255914bbe549b389822cd2e855e28e
    role: context
  - path: research/diatom_perizonium_production-seam-sources-2026-12-26.json
    sha256: fd61b70701e9829888b784254858365661e5836286f5a17afee5eb547eabb18d
    role: context
  - path: research/diatom_perizonium_production-taxa-sources-2026-12-26.json
    sha256: af19424e743bfac136b2d696f74d489e1d945243503365eb5cc7f60cb3c0d05b
    role: context
  - path: research/oogamy-causal-sources-2026-12-16.json
    sha256: b372a467f8b40135b229205ff791160e650bf81b6c06215bd1ddebc1b7211a42
    role: context
  - path: research/paedogamy-evidence-research-2026-12-26.md
    sha256: 0e18678ae856b4b84baf54c19c4bc0ee6f91ff372c18b948a0fb8d28b9c25c7f
    role: context
  - path: research/paedogamy-evidence-sources-2026-12-26.json
    sha256: f4589d5bd48c646fc172244ade713a156156a628dd168fa3112a9f25c6eb22e9
    role: context
  - path: research/paedogamy-mechanism-assessment-2026-12-17.json
    sha256: 62878707a2ddfb78fbc53af1a2145508c3d1fe57ccac621618b10d015a01dbf3
    role: context
  - path: research/paedogamy-mechanism-assessment-2026-12-17.md
    sha256: 982865635f5c4ec39121bf4731dec1f51ab9dee3413efff1801fa7fee7ca9e23
    role: context
  - path: research/paedogamy-parentage-research-2026-12-27.md
    sha256: ea061e06261512f3cba7bb7f6ad3f06fb611484ffa66a51aadf188d8d3b155f2
    role: context
  - path: research/paedogamy-parentage-sources-2026-12-27.json
    sha256: 06c8c1f2bdc531e613a07b8c8398f7e0bb8bb2e23e305cfd03463d035664f300
    role: context
  - path: reviews/structured/20261226T091328Z-paedogamy-cell-partners/review.md
    sha256: 59bbe8125417e5fde828874e31f2c6c52001baba8b292108d4b95c5a53cfb97f
    role: context
  - path: reviews/structured/20261226T091328Z-paedogamy-cell-partners/review.yaml
    sha256: 2a5108a8a39f5ce20cd6127eb5b4c36b97b5485e729c27ac06aa45d5d861bc93
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_paedogamy_trait.py
    sha256: e5f3fdedf8413d4de1de61cb7abfd2a2827175b1fe91f3db0aea8b776cbad9b1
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
  - path: tests/test_add_paedogamy_trait.py
    sha256: c6cb1fde17028ba6e9d3eca3ce1198e8bae090811487a89495718dc12d34e10d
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
  target_id: traitmech:000624
  path: data/traits/physiology/paedogamy.yaml
  label: paedogamy
  ownership_note: Test whether the local diatom studies explain the mechanism of fusion
    between gametes from one gametangium. Check partner identity, physical interaction,
    and which observations date nuclear fusion.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000624
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: Only the paedogamy mechanism discussion changed in the index. It now includes
    four excerpts from two studies.
  target_ids:
  - traitmech:000624
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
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
  - traitmech:000624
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
  - traitmech:000624
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000624
  command: just validate data/traits/physiology/paedogamy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000624
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000624
  command: uv run --offline pytest -q --tb=short tests/test_add_paedogamy_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000624
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000624
  command: just validate-strict data/traits/physiology/paedogamy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 966 examples passed structural checks. Live taxon resolution was disabled.
    No example changed.
  target_ids:
  - traitmech:000624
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
  - traitmech:000624
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial preserved the parent, the single canonical example and the original
    excerpts. The graph, anchor and snippet audits found no new issues.
  target_ids:
  - traitmech:000624
  command: Guarded trial write and evidence audit
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All four excerpts matched the archived text. The printed table and two
    XML versions agree on all 14 controls. The grouped expression stages appear in
    Figure 3 of the HAL manuscript.
  target_ids:
  - traitmech:000624
  command: Compare the four excerpts with archived text, read the figures and recount
    the diagonal in Table 3
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only paedogamy changed among 1,130 exported traits. One of 1,069 discussion
    rows changed. The priority files were identical to the previous revision.
  target_ids:
  - traitmech:000624
  command: Compare the generated page, discussion index, trait data and priority outputs
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000624
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 133 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000624
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/paedogamy.yaml
  locator: Definition, canonical example and open mechanism discussion
  accessed_at: '2026-12-27T07:41:26Z'
  support: supports
  summary: The definition requires both gametes to originate in the same gametangium.
    The discussion now separates that criterion from evidence of intraclonal reproduction.
  snapshot_sha256: ad75580729ba4ae0f8bb094c5b867f8ca72fa6876338fc21a140f3e4c55497a7
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T091328Z-paedogamy-cell-partners/review.yaml
  locator: Earlier paedogamy assessment and remaining evidence gap
  accessed_at: '2026-12-27T07:41:26Z'
  support: context_only
  summary: The prior review separated protoplast fusion from later events involving
    the nuclei. It left the causal graph open.
  snapshot_sha256: 2a5108a8a39f5ce20cd6127eb5b4c36b97b5485e729c27ac06aa45d5d861bc93
- evidence_id: termsweb
  kind: authority
  reference: DOI:10.1080/0269249X.2013.791344
  locator: Section 5.2.1, indexed excerpt
  accessed_at: '2026-12-27T07:41:26Z'
  support: supports
  summary: The two fusing gametes form in a single gametangium. Only the stored clause
    was available.
  snapshot_sha256: a0bf4346a120c71c4bdefbb8bd8fcbee13c1f7efd2b94da615681b66cd5ef319
- evidence_id: legacyweb
  kind: primary_source
  reference: DOI:10.3390/d14121133
  locator: Results 3.3, indexed Nitzschia excerpt
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: The authors describe fusion of protoplasts. This excerpt gives no time
    for nuclear fusion.
  snapshot_sha256: 4e2ab5f14df0099012965711debc40f9a8f814c166f3058c4388905d31978aa4
- evidence_id: neidiummed
  kind: primary_source
  reference: doi:10.1007/s12223-008-0018-x
  locator: Indexed abstract, PMID 18500631
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: Nuclear fusion followed the onset of auxospore expansion in Neidium cf.
    ampliatum.
  snapshot_sha256: 17cf900ad17d7ba43643482c8d187a74cfcf887f015a63633599e4a6ec12acd5
- evidence_id: bandsxml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0181413
  locator: Results on mating, Table 3 and Figure 3 caption
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: Fourteen Plagiogramma tsawwassen controls include four with auxospores
    and three with only gametes. Parentage was unresolved in the four. The male and
    female partners in Figure 3 came from distinct gametangia.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: bandspdf
  kind: primary_source
  reference: doi:10.1371/journal.pone.0181413
  locator: Printed pp. 10–11, 15 and 18–20. Visual check of pp. 11 and 18–20.
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: Figure 3G and H show one pair. The third gamete-only control appears in
    the Table 3 diagonal and in the paragraph continued on page 20.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: diatom2017plos
  kind: primary_source
  reference: doi:10.1371/journal.pone.0181413
  locator: Publisher XML, Table 3
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: The header labels and every matrix entry agree with the archived PMC XML
    for this same paper.
  snapshot_sha256: 52ecb008ada82f923591a2f90e539d9820644259355f99ca06bfc937cccbed70
- evidence_id: chronug
  kind: primary_source
  reference: https://hal.science/hal-04526238
  locator: HAL manuscript hal-04526238, lines 153–155, 381–385 and 549–554, Figure
    3A and C. Visual check of PDF pp. 1, 20, 21 and 29.
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: Samples representing gametes and zygotes share a time point. The authors
    propose a role for WDR55 in pairing or fusion. The graph question concerns two
    gametes from one gametangium.
  snapshot_sha256: a56123635fe2f5de93b9177e857c8d7f0491a687ffb5a5acd4306ec84e9360fa
- evidence_id: chronmed
  kind: primary_source
  reference: doi:10.1111/mec.17320
  locator: Article abstract, PMID 38506152
  accessed_at: '2026-12-27T07:41:26Z'
  support: partial
  summary: The published abstract describes a comparison of gene expression across
    stages in two diatoms. The WDR55 proposal was read in the archived manuscript.
  snapshot_sha256: 7639710f7cd50c94b152e3a44488c37c22adeb99829339f96e7354154435035e
- evidence_id: local
  kind: search
  reference: Local publication catalog and archived research
  locator: Diatom parentage, paedogamy, gamete fusion and named taxa
  accessed_at: '2026-12-27T07:41:26Z'
  support: context_only
  summary: The search returned 23 text matches. Eight archived objects from five publications
    were checked. Multiple versions of a study supply one line of evidence.
  snapshot_sha256: 8dfc3156c651bb7bfd4690d30a9dd9e821e2aaa1539ab8036210dce13887e055
  search_scope: Screened 2,071 catalog rows and 8,856 text units in 6,269 objects.
    The screen could not read 226 objects and skipped 13 oversized files and five
    oversized members. Text layers only. Included hidden and ignored paths under sources
    and cached catalog objects by digest. Skipped acquisition metadata files, symlinks
    in the source archive, files above 48 MiB and members above 16 MiB. Selected ZIP
    text members only. No OCR, nested archives, raw sequence analysis or retrieval.
assessments:
- assessment_id: trait
  area: identity
  topic: Which parentage criterion defines paedogamy?
  outcome: supported
  summary: A single gametangium supplies both gametes. A clone can contain many gametangia.
    The existing definition retains the necessary distinction.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - record
  - termsweb
- assessment_id: stage
  area: scope
  topic: What do the examples establish about fusion?
  outcome: supported
  summary: The Nitzschia excerpt describes protoplast fusion. The Neidium abstract
    places nuclear fusion after expansion begins. Neither account warrants a common
    timeline for the two taxa.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - legacyweb
  - neidiummed
  - prior
- assessment_id: counts
  area: provenance
  topic: Which results can be traced to the diagonal of Table 3?
  outcome: supported
  summary: Among 14 Plagiogramma tsawwassen clones, four produced auxospores and three
    produced gametes only. Seven entries carry an asterisk. The prose lists just two
    of the three gamete-only clones in one passage. The table and a later passage
    identify Van4:7 as the third.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - bandsxml
  - bandspdf
  - diatom2017plos
- assessment_id: parent
  area: evidence
  topic: Can the images establish the origin of the four intraclonal outcomes?
  outcome: unknown
  summary: Figure 3G and H show two views of one pair from separate gametangia. They
    leave the cellular parentage of the four intraclonal outcomes unresolved.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - bandsxml
  - bandspdf
  - diatom2017plos
- assessment_id: expression
  area: evidence
  topic: Does WDR55 expression distinguish pairing from fusion?
  outcome: unknown
  summary: Sampling grouped gametes and zygotes. The authors propose roles in pairing
    or fusion by analogy with a plant protein. The expression evidence cannot separate
    these possibilities or assign a causal role in paedogamy.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - chronug
  - chronmed
- assessment_id: gap
  area: graph
  topic: Can a causal edge explain fusion between gametes from one cell?
  outcome: unknown
  summary: The observations establish parts of the reproductive sequence. They do
    not link a physical or molecular cause to fusion between gametes of a verified
    single gametangium. The graph remains open.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - record
  - legacyweb
  - neidiummed
  - bandsxml
  - chronug
  - local
findings:
- finding_id: cause
  issue_key: gamete-parentage-and-fusion
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of fusion between gametes of one gametangium remains unresolved
  description: The single-clone counts leave cellular parentage open. The images show
    distinct parents and the transcript measurements combine reproductive stages.
    These observations cannot establish a causal edge for paedogamy.
  target_ids:
  - traitmech:000624
  field_paths:
  - causal_graphs
  - discussions#paedogamy-mechanism-and-coverage
  evidence_ids:
  - record
  - bandsxml
  - bandspdf
  - chronug
  - legacyweb
  - neidiummed
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/paedogamy.yaml
    role: authoritative trait record
actions:
- action_id: check-origin
  description: Reassess the mechanism when primary evidence connects verified gamete
    parentage to an observed cause of fusion.
  finding_ids:
  - cause
  target_ids:
  - traitmech:000624
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/paedogamy.yaml
    role: authoritative trait record
  acceptance_checks:
  - Establish that the two gametes arise from one gametangium. Distinguish the fusion
    of protoplasts from later nuclear events.
  - Require direct support for the proposed causal step in the stated taxon. Keep
    expression associations and analogies separate from demonstrated function.
links:
- research/paedogamy-parentage-sources-2026-12-27.json
- research/paedogamy-parentage-research-2026-12-27.md
- history/records/paedogamy/2026-12-27T073401Z-codex-d8a93d.yaml
- research/paedogamy-mechanism-assessment-2026-12-17.json
- research/paedogamy-evidence-sources-2026-12-26.json
limitations:
- Only the retained definition and Nitzschia excerpts and the Neidium abstract were
  rechecked for the three original claims.
- The two images of fusion have no demonstrated link to any of the four clones with
  intraclonal auxospores.
- The expression comparison used the HAL manuscript and the published abstract. Figure
  S7 and the underlying measurements were outside this review.
- Only local evidence with readable text was screened. Live taxon resolution and external
  retrieval were disabled.
tags:
- microbiology
- physiology
- evidence
```
