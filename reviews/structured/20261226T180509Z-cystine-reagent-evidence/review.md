# What does the cystine arylamidase reagent name establish?

- Review: 20261226T180509Z-cystine-reagent-evidence
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T17:58:07Z
- Finished UTC: 2026-12-26T18:05:09Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The manufacturer confirms the naphthylamide name. A fungal enzyme article lists Cys-pNA among the exceptions to hydrolysis. Neither source supplies a protein assignment for positive cystinyl turnover.

## Scope And Provenance

Review the assay name, sign of the reported measurement and evidence needed for a molecular graph.

Selection: The previous review identified a protein gap and an ambiguous diagnostic reporter. A local search identified the original manufacturer table and a fungal comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 527645e355a01f253458946bd944b1f195bc48e5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000147 | data/traits/physiology/cystine_arylamidase_activity.yaml | maintained | cystine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000147 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000147 | The incremental audit reused the checked inventory. The discussion introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard reflects the new curation timestamp and 959 records with graphs. |
| focused tests | passed | True | traitmech:000147 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes proposal citations and page rendering. |
| history recheck | passed | True | traitmech:000147 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000147 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000147 | The structural canonical example audit passed with live resolution disabled. Both prior examples were preserved. |
| discussion and provenance tests | passed | True | traitmech:000147 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000147 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Both new quotations match the original printed text after normalization of column spacing and one line break. |
| source check | passed | True | traitmech:000147 | Checked the English table row, article identifiers and the text in the right column. The printed label on the original figure corroborates the negative result. |
| product comparison | passed | True | traitmech:000147 | The page and discussion show the new evidence in the appropriate sections. Only the manufacturer insert enters the proposal citation count. The priority, examples and graph coverage are unchanged. |
| qc | passed | True | traitmech:000147 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000147 | The 105 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the commercial test name establish?

identity: supported. Targets: traitmech:000147.

The manufacturer table and the later diagnostic table agree on the substrate name. They document an assay for the activity. They do not identify the protein that gave a positive signal in a particular isolate.

### Which chemical form did this edition use?

evidence: unknown. Targets: traitmech:000147.

The row has no registry identifier or structural formula. A choice between the two retained alternatives would go beyond the printed name.

### What did the fungal preparation do with Cys-pNA?

evidence: supported. Targets: traitmech:000147.

The word except governs the entire list across the line break. Figure 4B marks the same entry n.d. Both locations describe one negative result.

### Does the fungal result contradict the two positive studies?

scope: supported. Targets: traitmech:000147.

The oxidation state of the abbreviated reporter is unspecified. A negative finding for one enzyme on that reporter cannot overturn positive measurements on the named cystinyl reporter with different preparations.

### Do either of the two documents warrant a new organism example?

scope: supported. Targets: traitmech:000147.

One document describes the product and the other reports an exception. Neither establishes a new positive organism example. Both previous examples retain their original limits.

### Can a verified protein be linked to positive turnover?

graph: unknown. Targets: traitmech:000147.

The two documents do not assign a sequence to the active yeast preparation or close the earlier bacterial protein gap. The positive diagnostic readout has no enzyme attribution here.

## Findings

### protein: Positive turnover still lacks an eligible sequence assignment

major / open / confirmed; issue key: cystine-arylamidase-protein-and-reporter-gap.

The manufacturer confirms the name of the reagent. The fungal paper records a negative result for a reporter of unclear oxidation state. Neither supplies the missing link between a verified protein and positive turnover of a defined substrate.

## Recommended Actions And Acceptance Checks

### verify-positive

Review direct evidence linking the exact protein to a positive measurement with an identified cystinyl reporter.

- Verify the measured protein sequence and source taxon against a qualifying accession and the positive primary observation.
- Limit the reaction to demonstrated cleavage. Require independent evidence before assigning the commercial substrate structure or explaining activity in diagnostic isolates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cystine_arylamidase_activity.yaml; Definition, diagnostic evidence, examples and protein question | supports | The record defines an enzyme activity. Its examples concern a diagnostic result and a purified yeast preparation. The evidence keeps those observations separate. |
| previous | reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.yaml; Prior finding on the identity of the active enzyme | supports | The earlier review distinguishes the yeast preparation from similarly named enzymes and records the missing support for the bacterial entry. |
| inventory | research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json; Earlier yeast and chemical reference inventory | supports | The retained evidence covers the yeast reporter and two chemical alternatives for a diagnostic reagent. The comparison left its exact structure open. |
| history | history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml; Previous change to the record | supports | The earlier edit added the yeast example without assigning the sequence or equating the two reporter types. |
| current | research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json; Two documents and two excerpt locations | supports | The insert contributes the positive identification of the reagent name. The paper contributes a negative assay comparison in the open discussion. |
| insert | https://labware.saccosystem.com/download-pdf/10729/l020673.pdf; English reading table, row 8, PDF page 6, revision 07883E | supports | The enzyme and substrate columns pair cystine arylamidase with L-cystyl-2-naphthylamide. The row gives no structure or registry number. |
| text | DOI:10.1007/s10068-020-00813-8; Page 1494, right column, paragraph referring to Figure 4 | supports | The exception list crosses a line break. Cys-pNA is the last of the three exceptions for An-APa. |
| figure | DOI:10.1007/s10068-020-00813-8; Page 1497, Figure 4B, bottom entry | supports | The Cys-pNA entry bears the mark n.d. The adjacent text on page 1494 establishes that it belongs among the exceptions. Neither location specifies a cystinyl disulfide. |
| search | Local review of cystinyl and cystyl reporter terms, enzyme aliases and identifiers; Local source archives and catalog objects | unknown | The manufacturer insert confirms the reagent name. The other thirteen matching library objects describe activity lists or test comparisons. The fungal comparison supplies no positive sequence assignment. The search cannot establish that no such assignment exists. |

## Limits And Additional Notes

- The manufacturer table names the diagnostic reagent in one edition. It gives no structural identifier that distinguishes the monoamide from the diamide.
- The fungal paper lists Cys-pNA among the exceptions and leaves its oxidation state unclear. Its result cannot predict turnover of a different reporter.
- The verified protein for the active yeast preparation and the catalyst in the diagnostic isolates remain unresolved. The earlier bacterial protein record lacks the required proteome or experimental structure link. There was no fresh protein or taxonomic lookup.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T180509Z-cystine-reagent-evidence
kind: record
repository: CultureBotAI/TraitMech
title: What does the cystine arylamidase reagent name establish?
started_at: '2026-12-26T17:58:07Z'
finished_at: '2026-12-26T18:05:09Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the printed columns in the original instructions
    and compared the original article text with Figure 4B. The earlier protein attribution
    finding was checked against that evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The manufacturer confirms the naphthylamide name. A fungal enzyme article
  lists Cys-pNA among the exceptions to hydrolysis. Neither source supplies a protein
  assignment for positive cystinyl turnover.
scope:
  description: Review the assay name, sign of the reported measurement and evidence
    needed for a molecular graph.
  selection: The previous review identified a protein gap and an ambiguous diagnostic
    reporter. A local search identified the original manufacturer table and a fungal
    comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Fresh registry checks and prior assay reconstruction
    reason: The review retains the earlier protein and chemical assessments. No live
      taxonomy, protein or chemistry resolution.
  - target: Other assay rows and other enzymes
    reason: Only the matching row and the reported fungal comparison bear on the current
      question.
source:
  git_revision: 527645e355a01f253458946bd944b1f195bc48e5
  state: git_commit
  inputs:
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
    sha256: 1d2863537a2e57623f1ab6acfd62ada3fb7de889897383fcd7d5db572cdad449
    role: context
  - path: app/discussions/data.js
    sha256: d3a02376af76fd998adaa5c9754c3b71d6fe146dc84983ca634b46c7c99efc48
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
    sha256: 3033c54e7ed34302dcd35f16cc97198ef32e175283c88d7b3c367e16f42b88ac
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 47039c6a1b9add96f70f04eb11a26ee0b3f7c5cb8b50bb079a1eb271010a43ff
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
  - path: history/records/cystine_arylamidase_activity/2026-09-11T192027Z-codex-d3c55e.yaml
    sha256: 01001bd758dbef51c6afb1c6bfe81c3ca239a1e60c5018251b285c591daa6aba
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
    sha256: dd64b864f85bc94ba76df1415be1c758a28f5748ba1b5c2b029ff09a804f342d
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
    sha256: bc26aee15bcdcba8330b76f5b91b2c9d621582c4dcc1f0a936d9b7046b185438
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T175944Z-codex-cf76aa.yaml
    sha256: 2792ba80a1f9506058d74df3c8c83bd9ad0e2e3c3189e58a4015d275ddda886f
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
    sha256: c32df31ad5fcfd5d6ec74351dd7bf60b720c65c0c6064c9fcf8d568a7ed9037e
    role: context
  - path: pages/category/ecology.html
    sha256: 034f1e77a692945685b0ccb6b643ddac42b3bdeb6ac98573b3993acf28704716
    role: context
  - path: pages/category/environment.html
    sha256: 005f5217c46945b9d1191e51de8663da951922b08795e4086243da8c9f889cd6
    role: context
  - path: pages/category/genomics.html
    sha256: 3d103d2214a0884e1d2a50998af1c2879374ea019d043ced47dbfa8951229e97
    role: context
  - path: pages/category/metabolism.html
    sha256: 21034ef67c5d8e2c1369583638f78920a68a32b4a96046768d371b77da35368d
    role: context
  - path: pages/category/morphology.html
    sha256: f94ae76518f4401278786c829d52340c0a624fdac7027366ca6a9f829f568daa
    role: context
  - path: pages/category/observation.html
    sha256: f1b0f3c26f096ee159ed20a470898a60c308763b470dbc0f78140be494b30e86
    role: context
  - path: pages/category/other.html
    sha256: 103ce9d896476d36f646af91013d33291524470885b73fe62c1b918035e0e929
    role: context
  - path: pages/category/physiology.html
    sha256: 23e0cb3196ea8caf9fb0ad69b2d9d9393ebf4fdcb790940c1d0e8ba0572c9d4f
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b8365c153b515006068c18262e9f4f0f08989a1ed22e521051d26f593f6b2ff7
    role: context
  - path: pages/category/upper.html
    sha256: 72dbe9ec7553e95628797cc1ffb265c48be3e472851fa95ceb99ab51778044fe
    role: context
  - path: pages/data/traits.json
    sha256: 5b4f1de84355e4ad66f99e232dfc35ee2c15d5ce0756c9ec43a02c451525115f
    role: context
  - path: pages/graph.html
    sha256: 5063a78df79b76a0d5749837ebacd2ac674aa70343848a0a651ae1d55bc4f7d3
    role: context
  - path: pages/index.html
    sha256: e929349ecda0331dd751c0228f27bebe3abab3a620989c5b0f80400aae737176
    role: context
  - path: pages/map.html
    sha256: e75dfc607b0c0da5567d236953776122ad3335dfe774ccc013d0f908aa6cbda1
    role: context
  - path: pages/sequence-map.html
    sha256: ad3078001fe6f1d6eb3263f8dccbd69911e9c238d207e21845d00e565f37e4c9
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: be26c8f36abe89c07efc4163cdb10774728e0e89450d5a1f15b5ab77d13a5b4d
    role: context
  - path: pages/umap.html
    sha256: 82c06d1e2c038d5b3c0e10744b2f406834d7e600457f8718866587d9ad266681
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d83f520f24b4951ef6cfeb81c51695904550a456fe1b4597bdec865283c3a220
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 52de1471505fdee715baecb8d5d019334709ea80312b75ee60424782696e4078
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: eda0e1291661d826abbc27b7705e07aab61eec5074c80da8dd369f6740f1a3d5
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 157dc3b1464d16acde478ef211cc8fd4e4dd88e18232106e0433d9e150a7cfee
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: c6ed05527c0ee355fbcfd6bcd0cc5d575c8c934f55a7806a093c494db735685f
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 3741845c6cbc8157662c08908eee487edfc88970435e29e5ff6760155ea6f111
    role: context
  - path: research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 3e2d3c65cfae3f9464de13e07dd037fee1d716cc928d39021cee795f2418fce6
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.md
    sha256: 1caae1426243d708e90e68b03faca05e2e58b89587d37ca3ac09e38d19ba88be
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
    sha256: e93f41f6bbdc7e0effabded259804dd01ed350f10432c63bd8bc0aa681c3d4fb
    role: context
  - path: reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.md
    sha256: 658a8f7eb4a9a8e19dc6fa043f0a71c33d68d2eff26eb596702c423c2620c40d
    role: context
  - path: reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.yaml
    sha256: 47ed481647f96c633fc8dbee1cf85e347ea53c455306969cfca6df18a218629f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_cystine_arylamidase_activity_trait.py
    sha256: e14b298a0e556211b04811b1e3b5483c91f10b69ea87e72edbf8882ae9795a39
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  target_id: traitmech:000147
  label: cystine arylamidase activity
  ownership_note: Check the manufacturer name for the diagnostic reporter against
    the prior evidence. Determine whether the fungal paper supplies an independent
    positive protein assignment.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The discussion introduces
    no new protein or accession.
  target_ids:
  - traitmech:000147
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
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
  - traitmech:000147
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 959 records with
    graphs.
  target_ids:
  - traitmech:000147
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    proposal citations and page rendering.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000147
  command: just validate-strict data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    Both prior examples were preserved.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Both new quotations
    match the original printed text after normalization of column spacing and one
    line break.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-insert-m5-v1700/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the English table row, article identifiers and the text in the
    right column. The printed label on the original figure corroborates the negative
    result.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-insert-m5-v1700/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page and discussion show the new evidence in the appropriate sections.
    Only the manufacturer insert enters the proposal citation count. The priority,
    examples and graph coverage are unchanged.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-insert-m5-v1700/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 105 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-insert-m5-v1700/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cystine_arylamidase_activity.yaml
  locator: Definition, diagnostic evidence, examples and protein question
  accessed_at: '2026-12-26T18:05:09Z'
  support: supports
  summary: The record defines an enzyme activity. Its examples concern a diagnostic
    result and a purified yeast preparation. The evidence keeps those observations
    separate.
  snapshot_sha256: 47039c6a1b9add96f70f04eb11a26ee0b3f7c5cb8b50bb079a1eb271010a43ff
- evidence_id: previous
  kind: record_content
  reference: reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.yaml
  locator: Prior finding on the identity of the active enzyme
  accessed_at: '2026-12-26T18:05:09Z'
  support: supports
  summary: The earlier review distinguishes the yeast preparation from similarly named
    enzymes and records the missing support for the bacterial entry.
  snapshot_sha256: 47ed481647f96c633fc8dbee1cf85e347ea53c455306969cfca6df18a218629f
- evidence_id: inventory
  kind: record_content
  reference: research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
  locator: Earlier yeast and chemical reference inventory
  accessed_at: '2026-12-26T18:05:09Z'
  support: supports
  summary: The retained evidence covers the yeast reporter and two chemical alternatives
    for a diagnostic reagent. The comparison left its exact structure open.
  snapshot_sha256: 3e2d3c65cfae3f9464de13e07dd037fee1d716cc928d39021cee795f2418fce6
- evidence_id: history
  kind: record_content
  reference: history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
  locator: Previous change to the record
  accessed_at: '2026-12-26T18:05:09Z'
  support: supports
  summary: The earlier edit added the yeast example without assigning the sequence
    or equating the two reporter types.
  snapshot_sha256: bc26aee15bcdcba8330b76f5b91b2c9d621582c4dcc1f0a936d9b7046b185438
- evidence_id: current
  kind: record_content
  reference: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
  locator: Two documents and two excerpt locations
  accessed_at: '2026-12-26T18:05:09Z'
  support: supports
  summary: The insert contributes the positive identification of the reagent name.
    The paper contributes a negative assay comparison in the open discussion.
  snapshot_sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
- evidence_id: insert
  kind: primary_source
  reference: https://labware.saccosystem.com/download-pdf/10729/l020673.pdf
  locator: English reading table, row 8, PDF page 6, revision 07883E
  accessed_at: '2026-12-26T17:58:50Z'
  support: supports
  summary: The enzyme and substrate columns pair cystine arylamidase with L-cystyl-2-naphthylamide.
    The row gives no structure or registry number.
  snapshot_sha256: 08b1cd32eb5d45802e4acff88fa3a062cd2f71dee15f6c13b8314e75c9d66488
- evidence_id: text
  kind: primary_source
  reference: DOI:10.1007/s10068-020-00813-8
  locator: Page 1494, right column, paragraph referring to Figure 4
  accessed_at: '2026-12-26T17:58:50Z'
  support: supports
  summary: The exception list crosses a line break. Cys-pNA is the last of the three
    exceptions for An-APa.
  snapshot_sha256: 17b5a9ea0c318723ceeb82b9335392112e522cfab2435ab0373d77f5e633d060
- evidence_id: figure
  kind: primary_source
  reference: DOI:10.1007/s10068-020-00813-8
  locator: Page 1497, Figure 4B, bottom entry
  accessed_at: '2026-12-26T17:58:50Z'
  support: supports
  summary: The Cys-pNA entry bears the mark n.d. The adjacent text on page 1494 establishes
    that it belongs among the exceptions. Neither location specifies a cystinyl disulfide.
  snapshot_sha256: 17b5a9ea0c318723ceeb82b9335392112e522cfab2435ab0373d77f5e633d060
- evidence_id: search
  kind: search
  reference: Local review of cystinyl and cystyl reporter terms, enzyme aliases and
    identifiers
  locator: Local source archives and catalog objects
  accessed_at: '2026-12-26T17:58:50Z'
  support: unknown
  summary: The manufacturer insert confirms the reagent name. The other thirteen matching
    library objects describe activity lists or test comparisons. The fungal comparison
    supplies no positive sequence assignment. The search cannot establish that no
    such assignment exists.
  snapshot_sha256: b6da9dddfa279cd477b767eb114efac263d7740fe89e76b8c15600fe4e38d119
  search_scope: Scanned text from 4,966 archived sources including ignored paths and
    1,486 additional library objects. There were 29 matching files and 14 matching
    library objects. Inspected table and figure images in the two selected originals.
    Also checked metadata, 68 raw files after extraction failures and one large document.
    Incomplete text layers, unsupported formats and 160 uncached objects limit coverage.
assessments:
- assessment_id: identity
  area: identity
  topic: What does the commercial test name establish?
  outcome: supported
  summary: The manufacturer table and the later diagnostic table agree on the substrate
    name. They document an assay for the activity. They do not identify the protein
    that gave a positive signal in a particular isolate.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - insert
  - current
- assessment_id: form
  area: evidence
  topic: Which chemical form did this edition use?
  outcome: unknown
  summary: The row has no registry identifier or structural formula. A choice between
    the two retained alternatives would go beyond the printed name.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - insert
  - inventory
- assessment_id: sign
  area: evidence
  topic: What did the fungal preparation do with Cys-pNA?
  outcome: supported
  summary: The word except governs the entire list across the line break. Figure 4B
    marks the same entry n.d. Both locations describe one negative result.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - text
  - figure
- assessment_id: transfer
  area: scope
  topic: Does the fungal result contradict the two positive studies?
  outcome: supported
  summary: The oxidation state of the abbreviated reporter is unspecified. A negative
    finding for one enzyme on that reporter cannot overturn positive measurements
    on the named cystinyl reporter with different preparations.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - previous
  - text
  - figure
- assessment_id: example
  area: scope
  topic: Do either of the two documents warrant a new organism example?
  outcome: supported
  summary: One document describes the product and the other reports an exception.
    Neither establishes a new positive organism example. Both previous examples retain
    their original limits.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - insert
  - text
  - history
- assessment_id: cause
  area: graph
  topic: Can a verified protein be linked to positive turnover?
  outcome: unknown
  summary: The two documents do not assign a sequence to the active yeast preparation
    or close the earlier bacterial protein gap. The positive diagnostic readout has
    no enzyme attribution here.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - previous
  - inventory
  - insert
  - text
  - figure
  - search
findings:
- finding_id: protein
  issue_key: cystine-arylamidase-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Positive turnover still lacks an eligible sequence assignment
  description: The manufacturer confirms the name of the reagent. The fungal paper
    records a negative result for a reporter of unclear oxidation state. Neither supplies
    the missing link between a verified protein and positive turnover of a defined
    substrate.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - previous
  - insert
  - text
  - figure
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: verify-positive
  description: Review direct evidence linking the exact protein to a positive measurement
    with an identified cystinyl reporter.
  finding_ids:
  - protein
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the measured protein sequence and source taxon against a qualifying accession
    and the positive primary observation.
  - Limit the reaction to demonstrated cleavage. Require independent evidence before
    assigning the commercial substrate structure or explaining activity in diagnostic
    isolates.
links:
- research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
- research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
- history/records/cystine_arylamidase_activity/2026-12-26T175944Z-codex-cf76aa.yaml
- research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
- research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
- reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.yaml
- history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
limitations:
- The manufacturer table names the diagnostic reagent in one edition. It gives no
  structural identifier that distinguishes the monoamide from the diamide.
- The fungal paper lists Cys-pNA among the exceptions and leaves its oxidation state
  unclear. Its result cannot predict turnover of a different reporter.
- The verified protein for the active yeast preparation and the catalyst in the diagnostic
  isolates remain unresolved. The earlier bacterial protein record lacks the required
  proteome or experimental structure link. There was no fresh protein or taxonomic
  lookup.
tags:
- microbiology
- enzyme-activity
- reporter
- physiology
```
