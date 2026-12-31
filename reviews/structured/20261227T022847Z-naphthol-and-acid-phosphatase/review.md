# Can the acid phosphatase test predict Naphthol AS-BI activity?

- Review: 20261227T022847Z-naphthol-and-acid-phosphatase
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T02:21:26Z
- Finished UTC: 2026-12-27T02:28:47Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The phosphatase tests give different results in both directions. Geminicoccus flavidas CPCC 101082 and Amylibacter marinus 2-3 provide positive Naphthol examples. The catalyst and products remain unresolved.

## Scope And Provenance

Review the two new bacterial examples, opposite activity patterns and the implications for assigning a mechanistic graph.

Selection: The manufacturer table and primary articles distinguish two tests that share the same nominal pH. The table and text comparisons directly address whether the better characterized activity can serve as a proxy.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2f4d91875f9f0b8241cbd7a2a2b07cd194b42201.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000174 | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml | maintained | naphthol-AS-BI-phosphohydrolase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000174 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000174 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000174 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000174 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000174 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000174 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000174 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000174 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000174 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000174 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000174 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies both added examples. |
| discussion and provenance tests | passed | True | traitmech:000174 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000174 | The private candidate and its validated file round trip passed checks for taxon identity, evidence excerpts and discussion anchors. The edit adds two positive examples and records both directions of disagreement between the two phosphatase tests. The graph question stays open. |
| source check | passed | True | traitmech:000174 | Verified six excerpts against archived sources. Compared the microbiology articles with the kit table. The printed minus sign for H-12 is missing in the extracted text. The species description confirms this reading. |
| product comparison | passed | True | traitmech:000174 | Verified both positive examples, the new evidence, the discussion text and the citation audit. The graph and protein reports remain unchanged. |
| qc | passed | True | traitmech:000174 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000174 | The 119 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000174 | All 961 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. Both added species labels and parent genera match the local ontology. The strain designations come from the primary articles. |
| Corpus priority tests | failed | False | traitmech:000174 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000174 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Naphthol AS-BI example count changed. Its priority remains to build a causal graph. |

## Scientific And Domain Assessments

### Which test measures this trait?

identity: supported. Targets: traitmech:000174.

Row 12 identifies the phosphate ester of Naphthol AS-BI. The same nominal pH occurs in row 11 with a different substrate. Blue color alone also cannot distinguish the phosphate ester from the glucuronide in row 15.

### Which strains gave positive results?

grounding: supported. Targets: traitmech:000174.

The species labels for CPCC 101082 and 2-3 agree with the archived taxonomy. The corrected deposit distinguishes the neighboring Geminicoccus strain. H-12 has a different current name and was excluded from the positive examples.

### Can the positive Naphthol result occur with a negative acid phosphatase reading?

evidence: supported. Targets: traitmech:000174.

The strain in the first column of the Geminicoccus table has that combination. Its species account provides the AS-BI spelling. The negative sign applies to acid phosphatase.

### What confirms the reverse combination?

consistency: supported. Targets: traitmech:000174.

The H-12 description identifies both signs. The printed Naphthol row gives the positive to the reference strain 2-3. The missing negative sign in the extracted table would leave column one ambiguous if read alone.

### What can be compared across the two studies?

scope: supported. Targets: traitmech:000174.

Each comparison uses readings within one study. The evidence rules out treating the panel results as interchangeable. The data cannot establish rates across laboratories or determine how many proteins produced either signal.

### Can the reaction be assigned to an enzyme?

graph: concern. Targets: traitmech:000174.

The tests distinguish activities. They supply no sequence-specific assignment or independent measurement of both products. No causal graph is warranted from these comparisons.

## Findings

### catalyst: The enzyme responsible for the Naphthol AS-BI reaction remains unidentified

major / open / confirmed; issue key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap.

The two panel readings disagree in both directions. The reports identify the positive strains but give no direct assignment of the reporter reaction to one sequence-defined protein with verified products.

## Recommended Actions And Acceptance Checks

### check-products

Review evidence linking an identified microbial protein to cleavage of the exact reporter and to the observed products.

- Verify the protein identity in the organism that supplied the activity evidence.
- Check which products were established for Naphthol AS-BI phosphate itself.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml; Bacterial reporter evidence and open mechanism discussion | supports | Two strain-specific examples and the supporting comparisons identify positive signals on the named reporter. The graph question remains open. |
| prior | reviews/structured/20261227T011058Z-utex635-reporter-controls/review.yaml; Earlier algal example | context_only | The previous assessment distinguished Naphthol AS-BI staining from a biochemical assay on another substrate. It did not establish a molecular catalyst. |
| reagents | https://labware.saccosystem.com/download-pdf/10729/l020673.pdf; Manufacturer reading table on PDF page 6, rows 2, 11, 12 and 15 | supports | Rows 11 and 12 share nominal pH but list different substrates and positive colors. Row 15 also gives a blue result and uses the glucuronide instead of the phosphate ester. |
| desert | DOI:10.3389/fmicb.2022.1034816; Table 1 including the common responses and the individual species descriptions | supports | The first column has a negative acid phosphatase result. All three strains show the common positive Naphthol result. The full description of CPCC 101082 spells the reporter AS-BI. The shared note prints AS-B1. |
| deposit | DOI:10.3389/fmicb.2023.1285950; Explanation of error and corrected description | supports | The corrected KCTC number of CPCC 101083 is 62854. This isolate retains a weak acid phosphatase reading. The correction concerns G. harenae and leaves KCTC 62853 with CPCC 101082. |
| marine | DOI:10.1099/ijsem.0.002140; Page 3463, Table 1, strain headings and API ZYM section | supports | The printed sign is negative in column one and positive in column two. The asterisk assigns the comparison data for Amylibacter marinus to this study. The paper reports a change to sample preparation. |
| negative | DOI:10.1099/ijsem.0.002140; Page 3465, description of Amylibacter cionae | supports | H-12 is positive for acid phosphatase and negative for the Naphthol test. The prose also recovers the missing minus sign in the extracted table. Both readings originate from the same study. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:2506407, NCBITaxon:1475483 and NCBITaxon:2035344 | supports | The positive examples resolve at species rank. The taxonomy records the name Amylibacter cionae under Neptunicoccus cionae. Culture codes come from the papers. |
| inventory | research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json; Source identities, evidence occurrences and taxonomy | supports | The four sources include two studies, one correction and the kit insert. The source inventory preserves their distinct roles. |

## Limits And Additional Notes

- The manufacturer table identifies the substrates in one edition. The two papers do not identify the precise kit lots used. Wang et al. report a change to sample preparation.
- The signs are within-study readings. They give neither comparable rates across studies nor direct evidence of separate proteins. A weak response remains distinct from a negative result.
- The taxonomy release verifies names and species ranks. It does not authenticate culture stocks. H-12 is a negative comparison only.
- The observations distinguish the reporter activities. They do not link the exact reaction to a sequence-defined enzyme or independently identify both hydrolysis products.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T022847Z-naphthol-and-acid-phosphatase
kind: record
repository: CultureBotAI/TraitMech
title: Can the acid phosphatase test predict Naphthol AS-BI activity?
started_at: '2026-12-27T02:21:26Z'
finished_at: '2026-12-27T02:28:47Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the original tables, publisher correction,
    substrate list, taxonomy and rendered record. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The phosphatase tests give different results in both directions. Geminicoccus
  flavidas CPCC 101082 and Amylibacter marinus 2-3 provide positive Naphthol examples.
  The catalyst and products remain unresolved.
scope:
  description: Review the two new bacterial examples, opposite activity patterns and
    the implications for assigning a mechanistic graph.
  selection: The manufacturer table and primary articles distinguish two tests that
    share the same nominal pH. The table and text comparisons directly address whether
    the better characterized activity can serve as a proxy.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000174
  exclusions:
  - target: Earlier observations in other organisms and independent authentication
      of the cultures
    reason: The comparison covers the selected published bacterial results and the
      kit reading table. Previous reviews retain their original evidence limits.
source:
  git_revision: 2f4d91875f9f0b8241cbd7a2a2b07cd194b42201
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
    sha256: df5789d100cb06c7f2abe1751aaee6787bb693b1a94d5cb01bc7e11459ba6755
    role: context
  - path: app/discussions/data.js
    sha256: ce52ff681265b0cd766a366a69db7b2738f648c3dba97f7602241c97fa5b291c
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
    sha256: 413690ac5afed534b9521add543ce77b0dd4e7acbe09d1d060c83abfb2dc5c99
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 55db09c605042e3ea8ac6aee4beac99f4a6f3d34960068bdcba53d9b94858056
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: 0c82873307463476f62335d4fa561acc56de1dfc0ad95d233957a809ca796a73
    role: target
  - path: data/traits/physiology/valine_arylamidase_activity.yaml
    sha256: 285a67a225912d9e5856a459e1717fad69b104bce2f43e4a6e1c674c43305506
    role: context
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
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-09-12T150952Z-codex-886c4b.yaml
    sha256: d9b9797cb2aacea297456dcd2defed81053b67ae5ab49cb04de678b86431c956
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-13T152510Z-codex-ed008b.yaml
    sha256: 740160bd0da82f41262872af21f6ca92935c408b0acddde62c28cfe22d061916
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-26T121119Z-codex-177159.yaml
    sha256: 30de6e1c9f0a554431dead17fe9172973d1f7288fc8847c32f7f1b64bf821b10
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T010458Z-codex-057ff7.yaml
    sha256: 3e1e49892c14f865bb31008fa54871af143843ecc477c18ec81b8d6e18dc910d
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T022244Z-codex-d80133.yaml
    sha256: 169417c9a8bbfbe552c791f19af27db639498977bfc8680bf01c089f2a1c1ff9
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
    sha256: d68714b9078535e751697976d21798997e10942b970071e7afed329711db8e3c
    role: context
  - path: pages/category/ecology.html
    sha256: 289c7aaa44b6fc6314793aaba5a874f5887169c28ca9c6d2ebb2727defaab2c4
    role: context
  - path: pages/category/environment.html
    sha256: 1b8141a579d0ed7c7d14d6ce81d4f3b1c20bd36c758dfd00083d907747f00f1f
    role: context
  - path: pages/category/genomics.html
    sha256: 6540e6f0c082139fb01d2b2aa756e3dfc4c9d259e8f073cd0e50b186b41c4123
    role: context
  - path: pages/category/metabolism.html
    sha256: f064dd169e82f812b0924b285b3d867d6c8a6d133125068ecafcd3a003f7a0a4
    role: context
  - path: pages/category/morphology.html
    sha256: 714459a3b577262f127529d4b7e5ac1b91fc0c793ecde3bbfe7ec0eea94623f6
    role: context
  - path: pages/category/observation.html
    sha256: 6feb13093b2752f17767b0420608e0a97eb08aad23c78e77a41deba5a9eba38c
    role: context
  - path: pages/category/other.html
    sha256: d745774c305118ed2fc8ce081c6ab4919a68b451c813ffad859d9c1a2e5f82f8
    role: context
  - path: pages/category/physiology.html
    sha256: 6843cea908b4679d99d8fac9e6058a3c14cc6aae5bb6901e1b4f9d49f590536f
    role: context
  - path: pages/category/quantitative_property.html
    sha256: df3839b0176df156de51efcb260eedad4c5a338c8610c9ece77dbee3c9565d3d
    role: context
  - path: pages/category/upper.html
    sha256: 9fd4e158b3a617f125dd45a1095d06e9b116c645e9f511ebd54a1d475a72e598
    role: context
  - path: pages/data/traits.json
    sha256: b39cd9e1a2f5eb8cbf7bc30d90d988b5d989bd6e903b4cb2f602c40c5834166a
    role: context
  - path: pages/graph.html
    sha256: 599b0b64b72ad17230c47c5391c5ce7a3c82d27e1e9ff3cf1f3bc9ea1fbee52d
    role: context
  - path: pages/index.html
    sha256: 3fb7a8fe4a0dd5f26fe70106ca8724c7bbd2f168b06272fd5b644c8fa2972f50
    role: context
  - path: pages/map.html
    sha256: 61308ed029022444c6cbe0bc5bfac23ec1481f61a9bd84d836dd32e929f6e7c6
    role: context
  - path: pages/sequence-map.html
    sha256: 98e0cf79c8b10eafd2bde7e6a6a54b42c58542e59aeaead174b02a7b3cd84578
    role: context
  - path: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
    sha256: 927222682e4c42ab0f3ae468fbc079ac9dad10dfa587cec6008e0e368e81167e
    role: context
  - path: pages/umap.html
    sha256: ad01ac3ba1eccadcb384bf63260c6514c101e7175cf03b9691c3710b4eb3c9f1
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b5cf88e46b55d3fd5224e406813dec520204b0636a0912384129f7fedc62be0d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0f89f16676e8f00a0ca2c4f6bb5accc509a704c445c5f03ecb006af76de171d6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: dfe8946a00396a0c0312909b6de82d4d69a9c32cdcc83ff591800a139a936afb
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 56cbd2e2ed623b7a888b0f7c583c2ad0a3b95de5ac73495c3c0a3768900979c8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d0bd655ebf4ac2b9ec53170e18d3bed72a158621b6febc7d402296168cc95da4
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-research-2026-12-13.md
    sha256: 5289070de834fdeb98bb01ef08501d79d9bc3b0901bbee75228fb2a7376eb132
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-sources-2026-12-13.json
    sha256: f913e68c20a37df9970bdadc2295ad7e1b69c6442f4745607a453678183be5d9
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.json
    sha256: 58e4e30b33a3f0d445e5890cf34bb61c4ce4f271e3a998dd931240117ee29cf0
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.md
    sha256: 66a61c2344663717245936144c8a5c5c0775895bb7da14767fe27b4d9a247011
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-research-2026-12-26.md
    sha256: f07397f3d6e5e648cd187af5b36abf869a5625932cd51434165e0ff6f66fe44e
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
    sha256: 396584c3b8281986aca5e9a0b988a2de0067f7dc536d0ed1957cdb6e7c7173db
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-specificity-research-2026-12-27.md
    sha256: bc1404d631d50e5912fd4e851831955d12065c5ca7a41d38a954565370cb8c07
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
    sha256: 4d2beb89532ac8530a53a2a7699e9340e823510ea3d609bd916a767c1531ae22
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-research-2026-12-27.md
    sha256: d9c606c445a89c229c4b909ae9ac1e2b318b83db6b9b3dd3e60eaab509eaf624
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json
    sha256: 1169fb59456ae7e1c4efb66f23e0826cc54e93493d8334ab19f48a413b33e471
    role: context
  - path: research/valine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: ee23a71e1398bab82e0e6cecb444364fb7cd4dcdb1f0c70c86331caab74fb8c2
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.md
    sha256: 104840cd716b132c0845d0568bdb69c3dfcfe48d085657dc8b82cdaa7308bd51
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.yaml
    sha256: ebcd6065df48f1b573a507b585e870c1517f110db046431c8bb6c9bb6e9209ea
    role: context
  - path: reviews/structured/20261226T121704Z-naphthol-stains/review.md
    sha256: 5c7311c7cbe7af9534e6948e6cf5faf1ced24f0c174d6f0955e29b2ace1a02ba
    role: context
  - path: reviews/structured/20261226T121704Z-naphthol-stains/review.yaml
    sha256: 9472b20e35c7d20eb64fa26f2a3311091ee1e9ad76933602fa8f6c2dc31b7913
    role: context
  - path: reviews/structured/20261227T011058Z-utex635-reporter-controls/review.md
    sha256: 83aa69e4c06aae851dee720b0c6bb26ebd8bf534b0dc31c74cc8bc7e89e13158
    role: context
  - path: reviews/structured/20261227T011058Z-utex635-reporter-controls/review.yaml
    sha256: d287d359517092c02d556c6d746851fd812eb863248dcc34b33cbc06e8b2de3b
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_naphthol_as_bi_phosphohydrolase_activity_trait.py
    sha256: 6fb5427921f09c6774187ac7dd2c1dd6114efb3711515ef829dc0f4091584296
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
  path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  target_id: traitmech:000174
  label: naphthol-AS-BI-phosphohydrolase activity
  ownership_note: Check whether the two phosphatase readings can substitute for each
    other when assigning the catalyst for Naphthol AS-BI phosphate hydrolysis.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000174
  command: just validate-strict data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies both added examples.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate and its validated file round trip passed checks for
    taxon identity, evidence excerpts and discussion anchors. The edit adds two positive
    examples and records both directions of disagreement between the two phosphatase
    tests. The graph question stays open.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified six excerpts against archived sources. Compared the microbiology
    articles with the kit table. The printed minus sign for H-12 is missing in the
    extracted text. The species description confirms this reading.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified both positive examples, the new evidence, the discussion text
    and the citation audit. The graph and protein reports remain unchanged.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000174
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 119 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 961 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. Both added species labels and
    parent genera match the local ontology. The strain designations come from the
    primary articles.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Naphthol AS-BI example count changed. Its priority
    remains to build a causal graph.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  locator: Bacterial reporter evidence and open mechanism discussion
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: Two strain-specific examples and the supporting comparisons identify positive
    signals on the named reporter. The graph question remains open.
  snapshot_sha256: 0c82873307463476f62335d4fa561acc56de1dfc0ad95d233957a809ca796a73
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T011058Z-utex635-reporter-controls/review.yaml
  locator: Earlier algal example
  accessed_at: '2026-12-27T02:28:47Z'
  support: context_only
  summary: The previous assessment distinguished Naphthol AS-BI staining from a biochemical
    assay on another substrate. It did not establish a molecular catalyst.
  snapshot_sha256: d287d359517092c02d556c6d746851fd812eb863248dcc34b33cbc06e8b2de3b
- evidence_id: reagents
  kind: primary_source
  reference: https://labware.saccosystem.com/download-pdf/10729/l020673.pdf
  locator: Manufacturer reading table on PDF page 6, rows 2, 11, 12 and 15
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: Rows 11 and 12 share nominal pH but list different substrates and positive
    colors. Row 15 also gives a blue result and uses the glucuronide instead of the
    phosphate ester.
  snapshot_sha256: 08b1cd32eb5d45802e4acff88fa3a062cd2f71dee15f6c13b8314e75c9d66488
- evidence_id: desert
  kind: primary_source
  reference: DOI:10.3389/fmicb.2022.1034816
  locator: Table 1 including the common responses and the individual species descriptions
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: The first column has a negative acid phosphatase result. All three strains
    show the common positive Naphthol result. The full description of CPCC 101082
    spells the reporter AS-BI. The shared note prints AS-B1.
  snapshot_sha256: ac8c89d26aad4351a18632210a0bbe99ef62f1c448b9b7df4ff5827c35ec7290
- evidence_id: deposit
  kind: primary_source
  reference: DOI:10.3389/fmicb.2023.1285950
  locator: Explanation of error and corrected description
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: The corrected KCTC number of CPCC 101083 is 62854. This isolate retains
    a weak acid phosphatase reading. The correction concerns G. harenae and leaves
    KCTC 62853 with CPCC 101082.
  snapshot_sha256: 5cf73933c9f4b368a4b926329c3c11a46a2c1a13e2b1a2fc210f704ab4fb07fa
- evidence_id: marine
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.002140
  locator: Page 3463, Table 1, strain headings and API ZYM section
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: The printed sign is negative in column one and positive in column two.
    The asterisk assigns the comparison data for Amylibacter marinus to this study.
    The paper reports a change to sample preparation.
  snapshot_sha256: 8be9df5abf2ec0cb39cedf804664b41f9d49437ef0a565a7b95e18100db17cb7
- evidence_id: negative
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.002140
  locator: Page 3465, description of Amylibacter cionae
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: H-12 is positive for acid phosphatase and negative for the Naphthol test.
    The prose also recovers the missing minus sign in the extracted table. Both readings
    originate from the same study.
  snapshot_sha256: 8be9df5abf2ec0cb39cedf804664b41f9d49437ef0a565a7b95e18100db17cb7
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:2506407, NCBITaxon:1475483 and NCBITaxon:2035344
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: The positive examples resolve at species rank. The taxonomy records the
    name Amylibacter cionae under Neptunicoccus cionae. Culture codes come from the
    papers.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
  locator: Source identities, evidence occurrences and taxonomy
  accessed_at: '2026-12-27T02:28:47Z'
  support: supports
  summary: The four sources include two studies, one correction and the kit insert.
    The source inventory preserves their distinct roles.
  snapshot_sha256: 4d2beb89532ac8530a53a2a7699e9340e823510ea3d609bd916a767c1531ae22
assessments:
- assessment_id: reaction
  area: identity
  topic: Which test measures this trait?
  outcome: supported
  summary: Row 12 identifies the phosphate ester of Naphthol AS-BI. The same nominal
    pH occurs in row 11 with a different substrate. Blue color alone also cannot distinguish
    the phosphate ester from the glucuronide in row 15.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - reagents
  - record
- assessment_id: strain
  area: grounding
  topic: Which strains gave positive results?
  outcome: supported
  summary: The species labels for CPCC 101082 and 2-3 agree with the archived taxonomy.
    The corrected deposit distinguishes the neighboring Geminicoccus strain. H-12
    has a different current name and was excluded from the positive examples.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - taxonomy
  - deposit
  - desert
  - marine
  - negative
- assessment_id: direction
  area: evidence
  topic: Can the positive Naphthol result occur with a negative acid phosphatase reading?
  outcome: supported
  summary: The strain in the first column of the Geminicoccus table has that combination.
    Its species account provides the AS-BI spelling. The negative sign applies to
    acid phosphatase.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - desert
  - deposit
  - reagents
- assessment_id: reverse
  area: consistency
  topic: What confirms the reverse combination?
  outcome: supported
  summary: The H-12 description identifies both signs. The printed Naphthol row gives
    the positive to the reference strain 2-3. The missing negative sign in the extracted
    table would leave column one ambiguous if read alone.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - marine
  - negative
- assessment_id: scope
  area: scope
  topic: What can be compared across the two studies?
  outcome: supported
  summary: Each comparison uses readings within one study. The evidence rules out
    treating the panel results as interchangeable. The data cannot establish rates
    across laboratories or determine how many proteins produced either signal.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - reagents
  - desert
  - marine
  - inventory
- assessment_id: assignment
  area: graph
  topic: Can the reaction be assigned to an enzyme?
  outcome: concern
  summary: The tests distinguish activities. They supply no sequence-specific assignment
    or independent measurement of both products. No causal graph is warranted from
    these comparisons.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - prior
  - record
  - inventory
  - reagents
findings:
- finding_id: catalyst
  issue_key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The enzyme responsible for the Naphthol AS-BI reaction remains unidentified
  description: The two panel readings disagree in both directions. The reports identify
    the positive strains but give no direct assignment of the reporter reaction to
    one sequence-defined protein with verified products.
  target_ids:
  - traitmech:000174
  field_paths:
  - causal_graphs
  - discussions#naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - prior
  - reagents
  - desert
  - marine
  - negative
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Review evidence linking an identified microbial protein to cleavage
    of the exact reporter and to the observed products.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000174
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the protein identity in the organism that supplied the activity evidence.
  - Check which products were established for Naphthol AS-BI phosphate itself.
links:
- research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
- research/naphthol_as_bi_phosphohydrolase_activity-specificity-research-2026-12-27.md
- history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T022244Z-codex-d80133.yaml
- reviews/structured/20261227T011058Z-utex635-reporter-controls/review.yaml
limitations:
- The manufacturer table identifies the substrates in one edition. The two papers
  do not identify the precise kit lots used. Wang et al. report a change to sample
  preparation.
- The signs are within-study readings. They give neither comparable rates across studies
  nor direct evidence of separate proteins. A weak response remains distinct from
  a negative result.
- The taxonomy release verifies names and species ranks. It does not authenticate
  culture stocks. H-12 is a negative comparison only.
- The observations distinguish the reporter activities. They do not link the exact
  reaction to a sequence-defined enzyme or independently identify both hydrolysis
  products.
tags:
- microbiology
- phosphatase
- taxonomy
```
