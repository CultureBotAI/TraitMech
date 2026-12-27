# Can the Leu-Gly result stand in for a Glu-Glu test?

- Review: 20261227T031819Z-glu-glu-panel-pairs
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T03:10:10Z
- Finished UTC: 2026-12-27T03:18:19Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The two dipeptide tests agree in one five-strain panel but disagree for F. sanguinis in a second study. Two additional species have positive Glu-Glu readings. The mechanism remains open.

## Scope And Provenance

Review the Glu-Glu reaction, the separate control rows and two positive species examples in the bacterial panels.

Selection: The two tables report reactions with both dipeptide substrates and pyroglutamic acid for the same strains within each study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3ca638da3396a04d0aa9e80f1d8bc50e6ffa91bf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000173 | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml | maintained | glutamyl glutamic acid arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000173 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000173 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000173 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000173 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000173 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000173 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000173 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000173 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000173 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000173 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000173 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000173 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000173 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000173 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000173 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies both added species. |
| discussion and provenance tests | passed | True | traitmech:000173 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000173 | The candidate passed validation, round trip, taxon, snippet and discussion checks. The direct panel evidence supports two additional species. The question of cleavage order remains open. |
| source check | passed | True | traitmech:000173 | Verified five passages against two archived XML articles. Checked the activity rows, headers, sign definitions, type strain discrepancy and species descriptions against the directory entries. |
| product comparison | passed | True | traitmech:000173 | Verified the two additional examples, the new evidence, the discussion text and the citation audit. The graph and protein reports remain unchanged. |
| qc | passed | True | traitmech:000173 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000173 | The 128 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000173 | All 964 examples resolved against the local NCBI Taxonomy release. The 91 existing label warnings were identical and involved other records. Both new species labels and parent genera agree with the release. |
| Corpus priority tests | failed | False | traitmech:000173 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000173 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Glu-Glu example count changed. Its priority remains to build a causal graph. |

## Scientific And Domain Assessments

### Which assay supplies the evidence?

identity: supported. Targets: traitmech:000173.

The Glu-Glu row and species description support the two examples. Weak or variable readings in the decarboxylase row concern a different reaction.

### Does the extra zero affect the species assignment?

grounding: supported. Targets: traitmech:000173.

The species heading spans two positive columns. The second of these, ACE 1-034E1-9, supports the example without depending on an interpretation of the first code. E39 is counted once.

### Do matching Glu-Glu and Leu-Gly results establish equivalence?

evidence: supported. Targets: traitmech:000173.

Agreement in the first table is compatible with several mechanisms. The last strain in the second study is a direct counterexample to using a positive Leu-Gly result to predict a positive Glu-Glu result.

### Does the pyroglutamic acid reaction distinguish the two outcomes?

consistency: supported. Targets: traitmech:000173.

Both studies report a uniform negative result for this reaction, with positive and negative Glu-Glu results in each study. The negative result cannot discriminate between the two signs.

### How broadly do the readings apply?

scope: supported. Targets: traitmech:000173.

The table signs concern the reported strains. They do not estimate prevalence, identify a threshold common to both studies or establish identical chemistry across different panels.

### Which enzyme releases the reporter?

graph: concern. Targets: traitmech:000173.

The strain comparisons identify no specific catalyst or product sequence. The linkage between glutamates and the order of cleavage remain uncertain.

## Findings

### catalyst: The catalyst and cleavage route for the combined substrate remain unresolved

major / open / confirmed; issue key: glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap.

A positive Leu-Gly result accompanies both signs for Glu-Glu. Neither substrate comparison identifies a protein responsible for release of the Glu-Glu reporter or distinguishes direct from sequential cleavage.

## Recommended Actions And Acceptance Checks

### check-products

Review evidence that assigns Glu-Glu arylamide turnover and its products to an identified microbial protein.

- Verify that the protein and exact substrate belong to the same activity study.
- Check evidence that distinguishes intact dipeptide release from a sequence of cleavage steps.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml; Glu-Glu readings, species examples and open mechanism question | supports | The record has four examples and keeps the question of the catalytic protein and cleavage sequence open. |
| prior | reviews/structured/20261226T234816Z-glu-glu-marine-strain/review.yaml; Olleya marilimosa and the two dipeptide reactions | supports | The earlier assessment documents positive readings for both dipeptides and a negative pyroglutamic acid test. It does not identify a shared catalyst. |
| columns | DOI:10.1371/journal.pone.0251791; Table 1, order of five strains and adjacent activity rows | supports | The Glu-Glu and Leu-Gly rows are positive in columns 1, 2 and 5. Their two negative results also agree. Weak results in columns 4 and 5 belong to glutamic acid decarboxylase. |
| shared | DOI:10.1371/journal.pone.0251791; Table 1 footnote and legend | supports | Pyroglutamic acid arylamidase was negative for all five strains. The legend distinguishes negative, weak and undetermined readings. |
| species | DOI:10.1371/journal.pone.0251791; Description of Pseudoprevotella muciniphila | supports | The positive Glu-Glu reaction and negative pyroglutamic acid reaction agree with Table 1. KCTC 15717 and JCM 32621 are deposits of E39. |
| comparison | DOI:10.1099/ijsem.0.006017; Table 3, API Rapid 32A rows, spanning headings and footnote | supports | The two Amygdalobacter species occupy four columns. The last column is Fastidiosipila sanguinis CCUG 47711. That strain gave a negative Glu-Glu reaction despite a positive Leu-Gly reaction. All five pyroglutamic acid readings were negative. |
| description | DOI:10.1099/ijsem.0.006017; Abstract and description of Amygdalobacter nucleatus | supports | The species description includes Glu-Glu activity. The type strain code KA00274 agrees with the abstract. Table 3 instead prints KA000274. Both the abstract and table name ACE 1-034E1-9, which is positive in column 4. |
| directory | source:microbedecoder:lpsn-organisms-ff90e9aa; Archived species directory in MicrobeDecoder, rows with LPSN_ID 21118 and 2917 | supports | The deposit numbers in the two descriptions agree with the directory. The A. nucleatus entry uses KA00274 with DSM 112988 and ATCC TSD-275. This supports the spelling without authenticating the assayed material. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:2133944 and NCBITaxon:3029274 | supports | The species names and respective parent genera agree with the two papers. The notes identify particular positive strains. |
| inventory | research/glutamyl_glutamic_acid_arylamidase_activity-pairs-sources-2026-12-27.json; Column order, strain labels and source hashes | supports | The inventory separates the two article files and the directory. It retains the two different spellings of the type strain and the panel signs. |

## Limits And Additional Notes

- The two studies report panel signs. They do not establish matching sensitivity or chemical identity of the reagents across studies.
- A shared sign does not identify a shared enzyme. The separate tests do not track products during cleavage of the Glu-Glu reporter.
- The KA code in Table 3 has one more zero than the type strain description. The second isolate supports the example without resolving the source of this discrepancy. The archived directory records names and deposits, without independent stock authentication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T031819Z-glu-glu-panel-pairs
kind: record
repository: CultureBotAI/TraitMech
title: Can the Leu-Gly result stand in for a Glu-Glu test?
started_at: '2026-12-27T03:10:10Z'
finished_at: '2026-12-27T03:18:19Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the original tables, footnotes, strain
    descriptions, taxonomy and rendered record. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The two dipeptide tests agree in one five-strain panel but disagree for F.
  sanguinis in a second study. Two additional species have positive Glu-Glu readings.
  The mechanism remains open.
scope:
  description: Review the Glu-Glu reaction, the separate control rows and two positive
    species examples in the bacterial panels.
  selection: The two tables report reactions with both dipeptide substrates and pyroglutamic
    acid for the same strains within each study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000173
  exclusions:
  - target: Earlier observations in other organisms and independent authentication
      of the cultures
    reason: The comparison covers the selected published bacterial results and both
      species descriptions. Previous reviews retain their original evidence limits.
source:
  git_revision: 3ca638da3396a04d0aa9e80f1d8bc50e6ffa91bf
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
  - path: app/dashboard/priority.json
    sha256: 441fccc927dddc9b276d81b92533db9f90690d2c8d84b9278eca8ded87e0c820
    role: context
  - path: app/discussions/data.js
    sha256: 7f6fd42780a279f32181ac0abdf1b7d9068102a2efd54956401d29e331b8bf92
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
    sha256: 565fd75c3bac6a8578f2d2ac6da24618078d227d72f0f501cef51d9117e37a52
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 55db09c605042e3ea8ac6aee4beac99f4a6f3d34960068bdcba53d9b94858056
    role: context
  - path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
    sha256: 30dab510d2b069e4c03d8434d8b18c91537bd3a5fc4f2cd0a140feaa2484b8a2
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 339b301a60f52eb8b9b26445c3362f814706e01475244eb728a25c679054fbe1
    role: target
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 119e2778ad43c9869a440540f9760b79350e131fd64e34b62a7bae36efa48209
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
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-09-12T142358Z-codex-3c7c84.yaml
    sha256: fc85bae88b6911eb100b9f7fb20c83c1988d813d635b2f8e7ac89402680cb15b
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-13T142901Z-codex-1e46c3.yaml
    sha256: f87691b035bbe9e7c033aeacbab197ac9f698f0ea46ec20bb96a8b3e07371895
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T132128Z-codex-69e78a.yaml
    sha256: dcc5f614304210678f66d1c81471c3076d89d5c11458ca05491b17f4f6baf45e
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T234150Z-codex-81eae8.yaml
    sha256: b4cae7231c885cba7383a741dc078a5a41e5e60bfbbf75afc539f8d9fb2f08ec
    role: context
  - path: history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-27T031144Z-codex-e913c2.yaml
    sha256: f6b07f7ebcaa1dad2524c2e8e3c88bb60778682e11db97ff04a3ed0c894f91b6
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
    sha256: de9ee68d814e4e0b1b52941f25f0af95620fa67b45d3b2f28cfebbf366626a49
    role: context
  - path: pages/category/ecology.html
    sha256: 1255ea4a5791e4172e97b1aeac9a396c0e26a6885b488496492b607690d51c0f
    role: context
  - path: pages/category/environment.html
    sha256: 5a315cc948998a3f13a4c0d1a1e87f90581dbafe9505c0d4488f925e3e648863
    role: context
  - path: pages/category/genomics.html
    sha256: 9c6b2c7a75282dac6e41219982b97eb9b19e71f6ad7100402be311c3ec06ac77
    role: context
  - path: pages/category/metabolism.html
    sha256: 10690e5d808b6af24fae681434c7e784a84682a90ba42d051b7a11fe931979ea
    role: context
  - path: pages/category/morphology.html
    sha256: 2f29d02f0fbcf9237cc4c410a3351393c8c59f2e7b9c01a1792ed9718f897154
    role: context
  - path: pages/category/observation.html
    sha256: 5fbd6b7079837878696166469b0088a7c32affeb59ab0e362944334e972d460b
    role: context
  - path: pages/category/other.html
    sha256: 2bee656d1ba98a6c78d5f02687b7397423151fd7a2c42b4a3bcf4702c1e56fca
    role: context
  - path: pages/category/physiology.html
    sha256: 46bafdbbe10bab1d9358a1bb8c87c08c34cdec0f9083c78037fd6b0d67c04821
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6bceb062995275b5e77238d537a07a62408ac8238ea1a9237c5edafece558f82
    role: context
  - path: pages/category/upper.html
    sha256: 13a6f71616a403db63a5d65b8e8f0080da77d67e0cb3fb938fc756817a301197
    role: context
  - path: pages/data/traits.json
    sha256: 308d5e7352168fb4ab273f2b4b6761faf926d52f68f1095b719f9ce900eab840
    role: context
  - path: pages/graph.html
    sha256: ae73d6683fd0441ddb1c53852a8fa73591d0d78af3395c67852cbd567b8930b2
    role: context
  - path: pages/index.html
    sha256: 7202aa969b997e82df4d86c4cfdf1ec641b813dde37612ff1c3e0743a05fd3f6
    role: context
  - path: pages/map.html
    sha256: 50341726e1eb2e97b1695d38d8ea950c6363697f551d42d14aff34aacc9000dd
    role: context
  - path: pages/sequence-map.html
    sha256: 4d27dda0c3630e2eacdb18d826cc90705c9619385937f7f54b3bdf9f6b1cb28c
    role: context
  - path: pages/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.html
    sha256: 43c3e6178a04d120bb0f282bd0c2b38a17794ebc8314fd23f69a4f6e70e23dee
    role: context
  - path: pages/umap.html
    sha256: 92ae6792578be8ede2545bfa946d68717af66a20402036ad16629accf17d2411
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d25877e135059c99ddaa11e12526dd5279f38ca419b9c3c2ff5dcc59f0caa4a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 89c739c358957442a3e38b8b3df52c2b810f5e4dbf779fd0070ed2bdab2c1b35
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c6f81be5091f5dedee89562ead2544a3c4dada2db88ef35d0c2810666bfb50a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 988a20690dee37bfbc01701d0c8ed8ce53d3642c786b5f93ab5e3d218d04e56d
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-research-2026-12-26.md
    sha256: de436932bd45b7a52bc9ded40568a0aa5f79496459897e1b2cb0f12028f355bb
    role: context
  - path: research/gamma_glutamyltransferase_activity-causal-sources-2026-12-26.json
    sha256: 4c0c942ccf420d427685a1633f4c639648982ca968da6e2886c88a8be2f22da8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 48f55e2355887609c5e79d1a0be2850fa35fa195058bd4106baa591293ee09b9
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 2ca451dd746a07b6810782c32359b93ef18da60f73ce0601288ba62a7096d932
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md
    sha256: 081ac47006373c8e4f9693b2e5731f5bc400749ea9aa6fe818a254817e125cb8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
    sha256: 88d7a1a0ab46a538cc731c86e78fcda375705a171e934ccd2de58451bad10f74
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-marine-research-2026-12-26.md
    sha256: 40948479cd21b52b3ab9ad20696f3c9968e8f0cc6364a83d7840f23bab1e0823
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-marine-sources-2026-12-26.json
    sha256: 82ece9cff20a4dfd525e7784e9746b52eb0c691cdda6db38990387933585e778
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 970b802c11df55b886d9373379566d18e9992f4505cd8c7c5ee2a452cc8aebab
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: 09f1848a7a3aa794120fe909d569e6abf34bf908cae922c240ea18c5be3ececc
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-pairs-research-2026-12-27.md
    sha256: 4f5539dbc75c80922ce0e2c646a69b7a2f78b4bfc71f82c1a8dd317cccd68a1d
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-pairs-sources-2026-12-27.json
    sha256: 50284dba5993e53e584781cec3781e58bbd9f0204f21cb9778e2211a2d408d95
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md
    sha256: 7e35cfa1c88c1bb6b4936325880d3ca2b47c88a58e70d6391f332c0a13e77155
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-sources-2026-12-26.json
    sha256: 1b20b84bf38b95222bce55646509ac6b45d5f0650e59d2924319d3f0a435df00
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-research-2026-12-27.md
    sha256: 6a67ade9128f650869b343ea803116a5ed157b3aa1f89488fee998d18442a5df
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json
    sha256: e85124623b623a9e84637b61fe3460a18deec9eada11a0683bbf09d1bfcf3d50
    role: context
  - path: reviews/structured/20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap/review.md
    sha256: db757559c643338bd44f4608ff354069188785e2ba064711811e77127ea7473a
    role: context
  - path: reviews/structured/20261213T145016Z-glutamyl-glutamate-arylamidase-mechanism-gap/review.yaml
    sha256: 92b4241e4890121a11736a6c60efeb78d4e3fd96bd6cb2b7815b547c13810a7f
    role: context
  - path: reviews/structured/20261226T132702Z-glutamyl-linkage/review.md
    sha256: 18f8ee9c3ee3888913c9b0783b52ceb6482a41430b1f97432a87317072049348
    role: context
  - path: reviews/structured/20261226T132702Z-glutamyl-linkage/review.yaml
    sha256: 1c178cc0d10cd5769fc8dfec50a7adfdf55711cd6cc9efc9f4d69c3c4fffbdc5
    role: context
  - path: reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
    sha256: 9e91df0c13161b862a7d5441ae5805425a743120c662c17ce0bc71d38f3b1613
    role: context
  - path: reviews/structured/20261226T234816Z-glu-glu-marine-strain/review.md
    sha256: 943e9d5494d38361588b7bcb5873d7154a72b3aff2e02153b2cb8d078d72a933
    role: context
  - path: reviews/structured/20261226T234816Z-glu-glu-marine-strain/review.yaml
    sha256: 3849f9f34335797cbfcb37cc5ecf17a16b2f8abca6132a1dd320f65abb545a1a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_glutamyl_glutamic_acid_arylamidase_activity_trait.py
    sha256: df66579cea6763854f1753aeb527ae7745eef2c7e524d50f696d760222dda1b9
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
  path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  target_id: traitmech:000173
  label: glutamyl glutamic acid arylamidase activity
  ownership_note: Compare Glu-Glu readings with Leu-Gly and pyroglutamic acid reactions.
    Verify the species, column order and type strain spellings in the two studies.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
  target_ids:
  - traitmech:000173
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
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
  - traitmech:000173
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000173
  command: just validate-strict data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies both added species.
  target_ids:
  - traitmech:000173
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
  - traitmech:000173
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed validation, round trip, taxon, snippet and discussion
    checks. The direct panel evidence supports two additional species. The question
    of cleavage order remains open.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified five passages against two archived XML articles. Checked the activity
    rows, headers, sign definitions, type strain discrepancy and species descriptions
    against the directory entries.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the two additional examples, the new evidence, the discussion
    text and the citation audit. The graph and protein reports remain unchanged.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000173
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 128 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 964 examples resolved against the local NCBI Taxonomy release. The
    91 existing label warnings were identical and involved other records. Both new
    species labels and parent genera agree with the release.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python $REVIEW_WORK/resolve.py --apply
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
  - traitmech:000173
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Glu-Glu example count changed. Its priority remains
    to build a causal graph.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  locator: Glu-Glu readings, species examples and open mechanism question
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The record has four examples and keeps the question of the catalytic protein
    and cleavage sequence open.
  snapshot_sha256: 339b301a60f52eb8b9b26445c3362f814706e01475244eb728a25c679054fbe1
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T234816Z-glu-glu-marine-strain/review.yaml
  locator: Olleya marilimosa and the two dipeptide reactions
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The earlier assessment documents positive readings for both dipeptides
    and a negative pyroglutamic acid test. It does not identify a shared catalyst.
  snapshot_sha256: 3849f9f34335797cbfcb37cc5ecf17a16b2f8abca6132a1dd320f65abb545a1a
- evidence_id: columns
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0251791
  locator: Table 1, order of five strains and adjacent activity rows
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The Glu-Glu and Leu-Gly rows are positive in columns 1, 2 and 5. Their
    two negative results also agree. Weak results in columns 4 and 5 belong to glutamic
    acid decarboxylase.
  snapshot_sha256: 157b92ee8a462017453c0367deaa553ea740d75dee9185163b5c0671b5daa683
- evidence_id: shared
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0251791
  locator: Table 1 footnote and legend
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: Pyroglutamic acid arylamidase was negative for all five strains. The legend
    distinguishes negative, weak and undetermined readings.
  snapshot_sha256: 157b92ee8a462017453c0367deaa553ea740d75dee9185163b5c0671b5daa683
- evidence_id: species
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0251791
  locator: Description of Pseudoprevotella muciniphila
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The positive Glu-Glu reaction and negative pyroglutamic acid reaction agree
    with Table 1. KCTC 15717 and JCM 32621 are deposits of E39.
  snapshot_sha256: 157b92ee8a462017453c0367deaa553ea740d75dee9185163b5c0671b5daa683
- evidence_id: comparison
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.006017
  locator: Table 3, API Rapid 32A rows, spanning headings and footnote
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The two Amygdalobacter species occupy four columns. The last column is
    Fastidiosipila sanguinis CCUG 47711. That strain gave a negative Glu-Glu reaction
    despite a positive Leu-Gly reaction. All five pyroglutamic acid readings were
    negative.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: description
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.006017
  locator: Abstract and description of Amygdalobacter nucleatus
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The species description includes Glu-Glu activity. The type strain code
    KA00274 agrees with the abstract. Table 3 instead prints KA000274. Both the abstract
    and table name ACE 1-034E1-9, which is positive in column 4.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: directory
  kind: database
  reference: source:microbedecoder:lpsn-organisms-ff90e9aa
  locator: Archived species directory in MicrobeDecoder, rows with LPSN_ID 21118 and
    2917
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The deposit numbers in the two descriptions agree with the directory. The
    A. nucleatus entry uses KA00274 with DSM 112988 and ATCC TSD-275. This supports
    the spelling without authenticating the assayed material.
  snapshot_sha256: 647f629834ed3f7397434d41f9b57ce66320153d52fcbbd6ada61e1de54a6097
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:2133944 and NCBITaxon:3029274
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The species names and respective parent genera agree with the two papers.
    The notes identify particular positive strains.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/glutamyl_glutamic_acid_arylamidase_activity-pairs-sources-2026-12-27.json
  locator: Column order, strain labels and source hashes
  accessed_at: '2026-12-27T03:18:19Z'
  support: supports
  summary: The inventory separates the two article files and the directory. It retains
    the two different spellings of the type strain and the panel signs.
  snapshot_sha256: 50284dba5993e53e584781cec3781e58bbd9f0204f21cb9778e2211a2d408d95
assessments:
- assessment_id: reaction
  area: identity
  topic: Which assay supplies the evidence?
  outcome: supported
  summary: The Glu-Glu row and species description support the two examples. Weak
    or variable readings in the decarboxylase row concern a different reaction.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - columns
  - species
  - comparison
  - description
- assessment_id: strain
  area: grounding
  topic: Does the extra zero affect the species assignment?
  outcome: supported
  summary: The species heading spans two positive columns. The second of these, ACE
    1-034E1-9, supports the example without depending on an interpretation of the
    first code. E39 is counted once.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - species
  - taxonomy
  - directory
  - comparison
  - description
- assessment_id: prediction
  area: evidence
  topic: Do matching Glu-Glu and Leu-Gly results establish equivalence?
  outcome: supported
  summary: Agreement in the first table is compatible with several mechanisms. The
    last strain in the second study is a direct counterexample to using a positive
    Leu-Gly result to predict a positive Glu-Glu result.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - columns
  - comparison
  - prior
- assessment_id: comparison
  area: consistency
  topic: Does the pyroglutamic acid reaction distinguish the two outcomes?
  outcome: supported
  summary: Both studies report a uniform negative result for this reaction, with positive
    and negative Glu-Glu results in each study. The negative result cannot discriminate
    between the two signs.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - shared
  - comparison
- assessment_id: limits
  area: scope
  topic: How broadly do the readings apply?
  outcome: supported
  summary: The table signs concern the reported strains. They do not estimate prevalence,
    identify a threshold common to both studies or establish identical chemistry across
    different panels.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - species
  - description
  - inventory
- assessment_id: mechanism
  area: graph
  topic: Which enzyme releases the reporter?
  outcome: concern
  summary: The strain comparisons identify no specific catalyst or product sequence.
    The linkage between glutamates and the order of cleavage remain uncertain.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - prior
  - record
  - columns
  - shared
  - comparison
findings:
- finding_id: catalyst
  issue_key: glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The catalyst and cleavage route for the combined substrate remain unresolved
  description: A positive Leu-Gly result accompanies both signs for Glu-Glu. Neither
    substrate comparison identifies a protein responsible for release of the Glu-Glu
    reporter or distinguishes direct from sequential cleavage.
  target_ids:
  - traitmech:000173
  field_paths:
  - causal_graphs
  - discussions#glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - prior
  - columns
  - shared
  - comparison
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Review evidence that assigns Glu-Glu arylamide turnover and its products
    to an identified microbial protein.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000173
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that the protein and exact substrate belong to the same activity study.
  - Check evidence that distinguishes intact dipeptide release from a sequence of
    cleavage steps.
links:
- research/glutamyl_glutamic_acid_arylamidase_activity-pairs-sources-2026-12-27.json
- research/glutamyl_glutamic_acid_arylamidase_activity-pairs-research-2026-12-27.md
- history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-27T031144Z-codex-e913c2.yaml
- reviews/structured/20261226T234816Z-glu-glu-marine-strain/review.yaml
limitations:
- The two studies report panel signs. They do not establish matching sensitivity or
  chemical identity of the reagents across studies.
- A shared sign does not identify a shared enzyme. The separate tests do not track
  products during cleavage of the Glu-Glu reporter.
- The KA code in Table 3 has one more zero than the type strain description. The second
  isolate supports the example without resolving the source of this discrepancy. The
  archived directory records names and deposits, without independent stock authentication.
tags:
- microbiology
- arylamidase
- taxonomy
```
