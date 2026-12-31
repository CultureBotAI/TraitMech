# Which arylamidase reactions did Olleya marilimosa CAM030 show?

- Review: 20261226T234816Z-glu-glu-marine-strain
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T23:40:06.742876Z
- Finished UTC: 2026-12-26T23:48:16Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

CAM030 tested positive for glutamyl glutamic acid arylamidase and negative for pyroglutamic acid arylamidase. The two collection numbers identify the same strain. The different responses leave the mechanism of Glu-Glu cleavage open.

## Scope And Provenance

Review the added marine example and the Glu-Glu and pyroglutamic acid results. Evaluate the evidence for a protein-level graph.

Selection: The record already cited the marine type strain. The original species description preserves both test lists and the statement identifying the strain.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ae8cd6a150edde1ba0cd2d07f467589c380db4c6.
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
| canonical structure | passed | True | traitmech:000173 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the example. |
| discussion and provenance tests | passed | True | traitmech:000173 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000173 | The private candidate and its validated file round trip passed checks for taxon identity, evidence excerpts and discussion anchors. The only scientific edits add one example and explain the comparator in one evidence note. The graph question stays open. |
| source check | passed | True | traitmech:000173 | Checked the identity, sign and placement of the two arylamidase tests, the type strain numbers and the distinction between the three test panels. |
| product comparison | passed | True | traitmech:000173 | The new example and evidence note match the rendered page. The graph reports, protein report, other records and discussion index are unchanged. |
| qc | passed | True | traitmech:000173 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000173 | The 117 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000173 | All 954 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. The new strain label, parent species and alternate collection number match the local ontology. |
| Corpus priority tests | failed | False | traitmech:000173 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000173 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Glu-Glu example count changed. Its priority remains to build a causal graph. |

## Scientific And Domain Assessments

### Which test was positive?

identity: supported. Targets: traitmech:000173.

The species description places glutamyl glutamic acid arylamidase in the list that ends with a positive result. Pyroglutamic acid arylamidase ends the negative list. Reading the two names without their sentence endings could reverse the interpretation.

### Do the three names represent separate observations?

grounding: supported. Targets: traitmech:000173.

The type strain statement links CAM030 with ACAM 1065 and CIP 108537. The directory and local taxonomy agree on the strain. These designations give one observation and one canonical example.

### What can the strip methods establish?

scope: supported. Targets: traitmech:000173.

The study describes three panels on page 1558. It separates their reading times and directs the reader to the species description. The positive result belongs to the strain. The authors give no independent chemical analysis of the reporter.

### Can the negative result serve as a control for a single glutamate?

evidence: supported. Targets: traitmech:000173.

Pyroglutamic acid arylamidase is a different test. A negative response on that substrate leaves open whether an enzyme acting on Glu-Glu released the dipeptide intact or removed its residues successively.

### What does the second positive arylamidase result tell us?

consistency: supported. Targets: traitmech:000173.

The study reports Leu-Gly arylamidase separately. Coexistence of two activities in the same strain does not establish whether they share a catalyst.

### Can a specific protein explain this result?

graph: concern. Targets: traitmech:000173.

The panel establishes a positive strain phenotype. Neither the sign of the other test nor a reference structure establishes the linkage of the tested substrate. The inspected observations leave the responsible enzyme and cleavage products unresolved.

## Findings

### catalyst: The Glu-Glu result lacks a verified catalyst and cleavage sequence

major / open / confirmed; issue key: glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap.

CAM030 supplies a strain-level observation. The panel name and the different response to pyroglutamic acid leave the Glu-Glu linkage, product identity and protein assignment open.

## Recommended Actions And Acceptance Checks

### check-products

Review a molecular assignment when primary evidence connects the exact Glu-Glu reporter and its products to an identified enzyme in a verified organism.

- Verify the substrate linkage and the enzyme identity against the activity measurement.
- Check whether product evidence distinguishes intact dipeptide release from successive cleavage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml; evidence[1], canonical_examples[1] and the open graph discussion | supports | The new example refers to the positive Glu-Glu reaction in Olleya marilimosa CAM030. Its note keeps the separate negative result in the same strain. |
| prior | reviews/structured/20261226T132702Z-glutamyl-linkage/review.yaml; Linkage and substrate evidence for the same trait | context_only | The previous review distinguished the historical panel reagent from a reference compound and left both linkage and cleavage order open. |
| methods | DOI:10.1099/ijs.0.63642-0; PDF page 2, printed page 1558, phenotypic methods | supports | The study distinguishes Rapid ID 32A from the API 20E and 20NE panels. The species description gives the phenotype results. |
| methods-page | DOI:10.1099/ijs.0.63642-0; Page image 1558 | supports | The printed page gives three panel names. |
| marine | DOI:10.1099/ijs.0.63642-0; PDF page 4, printed page 1560, right column under Description of Olleya marilimosa | supports | The species description gives the positive and negative lists and then identifies the type strain and its two collection numbers. |
| marine-page | DOI:10.1099/ijs.0.63642-0; Page image 1560 | supports | The final words of the two sentences establish the result for each substrate. The superscript T marks CAM030 and both collection numbers as the type strain. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:1353276 and NCBITaxon:272164 | supports | The strain entry for Olleya marilimosa CAM030 has the species as its parent and lists the CIP name as a related synonym. |
| directory | https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv; LPSN_ID 784542, Strain column | context_only | CAM030, ACAM 1065 and CIP 108537 occur in one strain field. The directory supports identity only. |
| manifest | research/glutamyl_glutamic_acid_arylamidase_activity-marine-sources-2026-12-26.json; Four passage checks and the strain entry | context_only | The four locators cover the panel methods, the positive and negative lists, and the type strain statement. Each points to a passage in the same paper. |
| archives | Cached library formats and supplementary files; Species names, collection numbers, study identifier and Glu-Glu arylamide terms | context_only | The archived records include the same Olleya description, references to the strain in other species descriptions and results involving other compounds. No matching record establishes the enzyme or the order of cleavage in CAM030. |

## Limits And Additional Notes

- The authors report a panel result for a single named type strain. The two collection numbers identify the same isolate.
- The species description supplies a list of results. It gives no structure for the Glu-Glu reporter, no measurement of an intact dipeptide product and no assignment of the reaction to a protein.
- A negative test for pyroglutamic acid arylamidase cannot resolve the linkage of the Glu-Glu reporter or the order of cleavage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T234816Z-glu-glu-marine-strain
kind: record
repository: CultureBotAI/TraitMech
title: Which arylamidase reactions did Olleya marilimosa CAM030 show?
started_at: '2026-12-26T23:40:06.742876Z'
finished_at: '2026-12-26T23:48:16Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the printed pages, archived text, strain
    list, taxonomy and rendered record. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: CAM030 tested positive for glutamyl glutamic acid arylamidase and negative
  for pyroglutamic acid arylamidase. The two collection numbers identify the same
  strain. The different responses leave the mechanism of Glu-Glu cleavage open.
scope:
  description: Review the added marine example and the Glu-Glu and pyroglutamic acid
    results. Evaluate the evidence for a protein-level graph.
  selection: The record already cited the marine type strain. The original species
    description preserves both test lists and the statement identifying the strain.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000173
  exclusions:
  - target: Full reassessment of all historical panel isolates
    reason: The change concerns the CAM030 observation. The preceding linkage review
      covers the historical panel.
  - target: New biochemical data
    reason: The source lacks direct product analysis for this reaction. New experiments
      were outside the review.
source:
  git_revision: ae8cd6a150edde1ba0cd2d07f467589c380db4c6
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
    sha256: 498dc27f0f3351a9c35baba760e3a229774f95aa21ccdb2a727f67d2e2389734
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
    sha256: 36d8430b869a985ffbff76d00251b89d75c5b60a66b26d456e52b074897edaf1
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 55db09c605042e3ea8ac6aee4beac99f4a6f3d34960068bdcba53d9b94858056
    role: context
  - path: data/traits/physiology/gamma_glutamyltransferase_activity.yaml
    sha256: 30dab510d2b069e4c03d8434d8b18c91537bd3a5fc4f2cd0a140feaa2484b8a2
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: ba6bb088d87809f93940b822256137fa091d2eea15d017d0cc89ea7246ff8156
    role: target
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: cd5da41d6340f9c5c562d938fbe3dcd34c6bf9f2899f645c9a0cead5a1e29c12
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
    sha256: 1d97aa80f89b8e775a9783275bc29fa44165cd855f029853afa97f5597fae82e
    role: context
  - path: pages/category/ecology.html
    sha256: d6a46e5011f0493eede66445367a3a2cffdc4aa036d2121b2d74e3729e6a4e25
    role: context
  - path: pages/category/environment.html
    sha256: 5f8f240401097503e73c3495cc8ac458201b2d3862b0fffa3324945a0da4bcb0
    role: context
  - path: pages/category/genomics.html
    sha256: aa70464de1c31ab01b65a26a439ddf92b43115829c93ff94c6682f7b9d2c6fc5
    role: context
  - path: pages/category/metabolism.html
    sha256: 877f223a1648f65057442e1cf281ee182deb3ffeefce522b8b7c3ecfa268c8a0
    role: context
  - path: pages/category/morphology.html
    sha256: 187d86858f778cc4aee98482a2a144bd68490d523c2cdf2ef9246dc59a95b9f0
    role: context
  - path: pages/category/observation.html
    sha256: 0da2a51a30614be1474fab254930ccf47af05b104d468a0b75cd401d5d108959
    role: context
  - path: pages/category/other.html
    sha256: cd0ba6af871bd0dcd6f19e0943f7b0f85dc3fdd16d904b9c3728bcfd0e2e8856
    role: context
  - path: pages/category/physiology.html
    sha256: 02dd34acb62ade064a46788b469e52ca1f202a0d8c82a73cf485e0a75e2eb1f8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 485588b1ec93d4c24b9cb362f1f3f078b9a625b06236f742c56ebe11cf6d5713
    role: context
  - path: pages/category/upper.html
    sha256: 58915bad69664c7078133a4a3cdf32f925ff8bcf33593fdeb53a5d1bea0bc3ef
    role: context
  - path: pages/data/traits.json
    sha256: ecfbd096452429c12dafab8faed9de9dfa61246d80f8f0210b83d7e26a3c5826
    role: context
  - path: pages/graph.html
    sha256: 7379b69ab12fe08d654898cab98360ee3b488eece3b3e658c45948f0ed6b1a7e
    role: context
  - path: pages/index.html
    sha256: 928eca1815649ec6f02b8a4229141e1a2cb4f3752801b50e69de767199340f67
    role: context
  - path: pages/map.html
    sha256: 3c9833cd1790bf760c4c661a0fe62a6038f8c9f8d9f9d678b7b7f17dae286890
    role: context
  - path: pages/sequence-map.html
    sha256: a8fa1186bd24262abd73c34b5ffa81db95e3b6f013058da94bcff0fd2492053c
    role: context
  - path: pages/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.html
    sha256: 01c75d8d6e72d34a06bf597e7a762a5d16e004272bda72e5222bf7637f984c1f
    role: context
  - path: pages/umap.html
    sha256: 8f74062ffb22d5cec0c4ce259ae1613961cbb3526fa5dcb0b51cd612f680f680
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4c35e85c73ec6647914842b6053c95c917503108f47bd30394c1def9d86522e1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8ae1683bd7bef94cb10024011308ef72f63bbeabef97f3ec926729d82e13c7ac
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c1c5452288c80100b34509ef4db8f378f96ed8ad3c9a46c425bebb274e864eb7
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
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
  - path: research/leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md
    sha256: 7e35cfa1c88c1bb6b4936325880d3ca2b47c88a58e70d6391f332c0a13e77155
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-sources-2026-12-26.json
    sha256: 1b20b84bf38b95222bce55646509ac6b45d5f0650e59d2924319d3f0a435df00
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
  ownership_note: Check for direct enzyme and product evidence specific to the tandem
    glutamate arylamide. Distinguish the alpha and gamma linkages and do not transfer
    a result from a single amino acid reporter.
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
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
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
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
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
    The separate local taxonomy check verifies the example.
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
  summary: The private candidate and its validated file round trip passed checks for
    taxon identity, evidence excerpts and discussion anchors. The only scientific
    edits add one example and explain the comparator in one evidence note. The graph
    question stays open.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/diglutamyl-marine-m5-v1737/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the identity, sign and placement of the two arylamidase tests,
    the type strain numbers and the distinction between the three test panels.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/diglutamyl-marine-m5-v1737/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The new example and evidence note match the rendered page. The graph reports,
    protein report, other records and discussion index are unchanged.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/diglutamyl-marine-m5-v1737/verify_products.py
    --apply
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
  summary: The 117 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/diglutamyl-marine-m5-v1737/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 954 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. The new strain label, parent
    species and alternate collection number match the local ontology.
  target_ids:
  - traitmech:000173
  command: .venv/bin/python .temp/causal-20261210/diglutamyl-marine-m5-v1737/resolve.py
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
  command: .venv/bin/python .temp/causal-20261210/diglutamyl-marine-m5-v1737/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
  locator: evidence[1], canonical_examples[1] and the open graph discussion
  accessed_at: '2026-12-26T23:48:16Z'
  support: supports
  summary: The new example refers to the positive Glu-Glu reaction in Olleya marilimosa
    CAM030. Its note keeps the separate negative result in the same strain.
  snapshot_sha256: ba6bb088d87809f93940b822256137fa091d2eea15d017d0cc89ea7246ff8156
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T132702Z-glutamyl-linkage/review.yaml
  locator: Linkage and substrate evidence for the same trait
  accessed_at: '2026-12-26T23:48:16Z'
  support: context_only
  summary: The previous review distinguished the historical panel reagent from a reference
    compound and left both linkage and cleavage order open.
  snapshot_sha256: 1c178cc0d10cd5769fc8dfec50a7adfdf55711cd6cc9efc9f4d69c3c4fffbdc5
- evidence_id: methods
  kind: primary_source
  reference: DOI:10.1099/ijs.0.63642-0
  locator: PDF page 2, printed page 1558, phenotypic methods
  accessed_at: '2026-12-26T23:48:16Z'
  support: supports
  summary: The study distinguishes Rapid ID 32A from the API 20E and 20NE panels.
    The species description gives the phenotype results.
  snapshot_sha256: b23ca3d4a4215d60cbe389c92dc7b9127c60dd92dee911547109133b5f5b0e17
- evidence_id: methods-page
  kind: primary_source
  reference: DOI:10.1099/ijs.0.63642-0
  locator: Page image 1558
  accessed_at: '2026-12-26T23:48:16Z'
  support: supports
  summary: The printed page gives three panel names.
  snapshot_sha256: 72419e3aa1e06f40b10ef9c4c84b787a11573a2dcb2d744bc4414972b841f7f2
- evidence_id: marine
  kind: primary_source
  reference: DOI:10.1099/ijs.0.63642-0
  locator: PDF page 4, printed page 1560, right column under Description of Olleya
    marilimosa
  accessed_at: '2026-12-26T23:48:16Z'
  support: supports
  summary: The species description gives the positive and negative lists and then
    identifies the type strain and its two collection numbers.
  snapshot_sha256: b23ca3d4a4215d60cbe389c92dc7b9127c60dd92dee911547109133b5f5b0e17
- evidence_id: marine-page
  kind: primary_source
  reference: DOI:10.1099/ijs.0.63642-0
  locator: Page image 1560
  accessed_at: '2026-12-26T23:48:16Z'
  support: supports
  summary: The final words of the two sentences establish the result for each substrate.
    The superscript T marks CAM030 and both collection numbers as the type strain.
  snapshot_sha256: 29dc2237b50391a80167369dc0fba6232360f21f7e259a196ae09e8ce775daae
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:1353276 and NCBITaxon:272164
  accessed_at: '2026-12-26T23:48:16Z'
  support: supports
  summary: The strain entry for Olleya marilimosa CAM030 has the species as its parent
    and lists the CIP name as a related synonym.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: directory
  kind: database
  reference: https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv
  locator: LPSN_ID 784542, Strain column
  accessed_at: '2026-12-26T23:48:16Z'
  support: context_only
  summary: CAM030, ACAM 1065 and CIP 108537 occur in one strain field. The directory
    supports identity only.
  snapshot_sha256: 647f629834ed3f7397434d41f9b57ce66320153d52fcbbd6ada61e1de54a6097
- evidence_id: manifest
  kind: record_content
  reference: research/glutamyl_glutamic_acid_arylamidase_activity-marine-sources-2026-12-26.json
  locator: Four passage checks and the strain entry
  accessed_at: '2026-12-26T23:48:16Z'
  support: context_only
  summary: The four locators cover the panel methods, the positive and negative lists,
    and the type strain statement. Each points to a passage in the same paper.
  snapshot_sha256: 82ece9cff20a4dfd525e7784e9746b52eb0c691cdda6db38990387933585e778
- evidence_id: archives
  kind: search
  reference: Cached library formats and supplementary files
  locator: Species names, collection numbers, study identifier and Glu-Glu arylamide
    terms
  accessed_at: '2026-12-26T23:48:16Z'
  support: context_only
  summary: The archived records include the same Olleya description, references to
    the strain in other species descriptions and results involving other compounds.
    No matching record establishes the enzyme or the order of cleavage in CAM030.
  snapshot_sha256: fa5fc0066575a4f70f88df1df6215192225cc6c6602d52b7a03ed025706f7384
  search_scope: Searched 1,909 readable units from the previously excluded file formats
    and new catalog entries for this class. Thirteen units matched. One new item was
    unavailable. No remote access or OCR. The search excluded images, large archive
    members and additional formats documented in the local receipt.
assessments:
- assessment_id: test
  area: identity
  topic: Which test was positive?
  outcome: supported
  summary: The species description places glutamyl glutamic acid arylamidase in the
    list that ends with a positive result. Pyroglutamic acid arylamidase ends the
    negative list. Reading the two names without their sentence endings could reverse
    the interpretation.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - marine
  - marine-page
  - record
- assessment_id: strain
  area: grounding
  topic: Do the three names represent separate observations?
  outcome: supported
  summary: The type strain statement links CAM030 with ACAM 1065 and CIP 108537. The
    directory and local taxonomy agree on the strain. These designations give one
    observation and one canonical example.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - marine
  - marine-page
  - taxonomy
  - directory
- assessment_id: panel
  area: scope
  topic: What can the strip methods establish?
  outcome: supported
  summary: The study describes three panels on page 1558. It separates their reading
    times and directs the reader to the species description. The positive result belongs
    to the strain. The authors give no independent chemical analysis of the reporter.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - methods
  - methods-page
  - marine
  - manifest
- assessment_id: contrast
  area: evidence
  topic: Can the negative result serve as a control for a single glutamate?
  outcome: supported
  summary: Pyroglutamic acid arylamidase is a different test. A negative response
    on that substrate leaves open whether an enzyme acting on Glu-Glu released the
    dipeptide intact or removed its residues successively.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - marine-page
  - marine
  - prior
- assessment_id: other
  area: consistency
  topic: What does the second positive arylamidase result tell us?
  outcome: supported
  summary: The study reports Leu-Gly arylamidase separately. Coexistence of two activities
    in the same strain does not establish whether they share a catalyst.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - record
  - marine-page
- assessment_id: attribution
  area: graph
  topic: Can a specific protein explain this result?
  outcome: concern
  summary: The panel establishes a positive strain phenotype. Neither the sign of
    the other test nor a reference structure establishes the linkage of the tested
    substrate. The inspected observations leave the responsible enzyme and cleavage
    products unresolved.
  target_ids:
  - traitmech:000173
  evidence_ids:
  - record
  - prior
  - marine
  - archives
findings:
- finding_id: catalyst
  issue_key: glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The Glu-Glu result lacks a verified catalyst and cleavage sequence
  description: CAM030 supplies a strain-level observation. The panel name and the
    different response to pyroglutamic acid leave the Glu-Glu linkage, product identity
    and protein assignment open.
  target_ids:
  - traitmech:000173
  field_paths:
  - causal_graphs
  - discussions#glutamyl-glutamic-acid-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - prior
  - marine
  - marine-page
  - archives
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Review a molecular assignment when primary evidence connects the exact
    Glu-Glu reporter and its products to an identified enzyme in a verified organism.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000173
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the substrate linkage and the enzyme identity against the activity measurement.
  - Check whether product evidence distinguishes intact dipeptide release from successive
    cleavage.
links:
- research/glutamyl_glutamic_acid_arylamidase_activity-marine-sources-2026-12-26.json
- research/glutamyl_glutamic_acid_arylamidase_activity-marine-research-2026-12-26.md
- history/records/glutamyl_glutamic_acid_arylamidase_activity/2026-12-26T234150Z-codex-81eae8.yaml
- reviews/structured/20261226T132702Z-glutamyl-linkage/review.yaml
limitations:
- The authors report a panel result for a single named type strain. The two collection
  numbers identify the same isolate.
- The species description supplies a list of results. It gives no structure for the
  Glu-Glu reporter, no measurement of an intact dipeptide product and no assignment
  of the reaction to a protein.
- A negative test for pyroglutamic acid arylamidase cannot resolve the linkage of
  the Glu-Glu reporter or the order of cleavage.
tags:
- microbiology
- arylamidase
- taxonomy
```
