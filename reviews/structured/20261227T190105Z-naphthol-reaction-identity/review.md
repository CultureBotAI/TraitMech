# Which reaction does the Naphthol AS-BI phosphate test support?

- Review: 20261227T190105Z-naphthol-reaction-identity
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T18:49:27Z
- Finished UTC: 2026-12-27T19:01:05Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The phosphoamidase term points to phosphocreatine. Removing only the phosphate from the named AS-BI ester would preserve the amide. The proposed bromonaphthol lacks that group. The product assignment and the microbial enzyme remain open.

## Scope And Provenance

Check whether the assay term, substrate structures and candidate products justify a causal graph for Naphthol AS-BI phosphohydrolase activity.

Selection: The previous band review left the catalyst and both products unresolved.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 39c38e066802654925440224e16f07969d4828ee.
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
| audit uniprot | passed | True | traitmech:000174 | The UniProt audit reported no findings for 640 uses. |
| ground nodes | passed | True | traitmech:000174 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000174 | Both open discussions distinguish the chemical identity of the reporter from the ontology labels. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000174 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000174 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000174 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000174 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000174 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000174 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000174 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000174 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000174 | All 978 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000174 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000174 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000174 | Five cited excerpts were checked against the originals. The terms distinguish the creatine reaction from the two phosphate esters. Four neutral atom balances were checked. |
| rendered | passed | True | traitmech:000174 | Both discussions and their supporting excerpts appear on the trait page. The four examples and the other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000174 | All 978 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000174 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000174 | All 145 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000174 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000174 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows were identical. Naphthol AS-BI phosphohydrolase activity still lacks a causal graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which entry represents the phosphate reporter?

consistency: supported. Targets: traitmech:000174.

The 2009 table assigns it to test 12. Test 11 uses the simpler ester. Test 15 changes the linkage while retaining a related reporter.

### Does the assay synonym establish an exact match?

grounding: concern. Targets: traitmech:000174.

The formal definition points to the creatine reaction. The phosphorus–nitrogen bond in that reaction differs from the ester linkage. The shared assay names cannot justify assigning GO:0050187 to the phenotype.

### Can a single phosphate cleavage account for the stated organic product?

evidence: concern. Targets: traitmech:000174.

The named substrate has a substituted amide. Hydrolysis limited to the phosphate ester retains the amide. Producing a ten-carbon bromonaphthol would require additional chemistry.

### What does the glucuronide comparison establish?

evidence: supported. Targets: traitmech:000174.

The elemental composition of its implied organic fragment agrees with the count from the anisidide name. This agreement gives a check on the calculation. It cannot identify a product in the phosphate test.

### Is a formula enough to assign the product?

grounding: supported. Targets: traitmech:000174.

Matching a formula cannot settle connectivity or substitution position. The comparison entries cannot be substituted for either proposed structure.

### Which mechanism remains open?

graph: unknown. Targets: traitmech:000174.

A named catalyst and verified products for the exact phosphate reporter are still missing. The activity bands and the broad phosphatase annotation do not supply that link.

## Findings

### catalyst: The catalyst and products of the AS-BI phosphate reaction remain unresolved

major / open / confirmed; issue key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap.

The ontology describes a separate phosphocreatine reaction. Its proposed bromonaphthol cannot account for the amide-bearing group after a single phosphate ester cleavage. The reviewed sources do not identify a microbial enzyme and verify both products for the exact reporter.

## Recommended Actions And Acceptance Checks

### check-products

Check for a source that assigns this reaction to an identified microbial protein and establishes the products.

- Verify that the identified protein came from the organism supplying the activity evidence.
- Check the exact reporter substrate and the evidence for each product.
- Check that the named substrate, observed products and claimed bond cleavage account for the atoms in the amide group. Distinguish a color reading from a product identification.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml; Both open discussions and the four canonical examples | supports | The record preserves four examples and keeps the graph question open. Five additional excerpts address the bond type and the claimed product. |
| insert | https://labware.saccosystem.com/download-pdf/10729/l020673.pdf; API ZYM, June 2009, English table on PDF page 6, rows 11, 12 and 15 | supports | The table separates 2-naphthyl phosphate, Naphthol AS-BI phosphate and Naphthol AS-BI glucuronide. Reading a similar end color does not establish substrate identity. |
| names | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MICRO:0000670, synonyms and definition | supports | The phosphoamidase assay includes Naphthol AS-BI names. The definition names a phosphate of an anisidide as a substrate and suggests 7-bromo-2-naphthol as the product. |
| restriction | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MICRO:0000670 and MICRO:0000650, equivalent class restrictions | supports | The formal inputs are N-phosphocreatine and water. The outputs are creatine and phosphate. The linked activity is GO:0050187. The parent refers to the broader GO:0016791. |
| adjacent | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MICRO:0000671, equivalent class | supports | The neighboring entry refers to CHEBI:91043 and CHEBI:10432, which describe the simpler 2-naphthyl phosphate and 2-naphthol pair. |
| bond | https://release.geneontology.org/2026-08-05/ontology/go-basic.obo; GO:0050187, GO:0016825, GO:0016791, July 26 header | supports | The phosphoamidase term points to RHEA:12977 and the class for phosphorus–nitrogen bond hydrolysis. A phosphoric monoester falls under a different activity. |
| structures | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo; CHEBI:90145 and CHEBI:28860, definitions and formulas | supports | The AS-BI glucuronide retains an aryl carboxamide. Adding water to the glucuronide and subtracting glucuronic acid leaves C18H14BrNO3. |
| isomers | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo; CHEBI:34466 and CHEBI:105921 | supports | The former has a different bromine position from the proposed product. The latter has a different molecular structure despite the same formula as the calculated fragment. |
| water | https://raw.githubusercontent.com/EnvironmentOntology/envo/v2026-06-26/envo.obo; ENVO:00002006 | supports | This term supplies the identity of the second input, liquid water, in the formal expression. |
| balance | research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json; Four neutral atom balances and retained groups | supports | Cleaving just the phosphate from the named anisidide retains 18 carbons and one nitrogen. A bromonaphthol could not be the only organic product of that single cut. |
| prior | reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.yaml; Previous review of Aspergillus niger 1617 activity bands | context_only | The bands localize activity in a preparation. Their identities and the products of the reaction were unresolved. |

## Limits And Additional Notes

- Neutral formulas are conditional on the named structure and a single cleavage. They do not establish the composition of a kit lot or the products of a sample.
- The local text search included ignored sources and nested archives. It could miss image-only text, unrecognized formats, uncached sources and members above 96 MiB.
- The GO file has a July 26 release header despite the August 5 request path. The inventory records both.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T190105Z-naphthol-reaction-identity
kind: record
repository: CultureBotAI/TraitMech
title: Which reaction does the Naphthol AS-BI phosphate test support?
started_at: '2026-12-27T18:49:27Z'
finished_at: '2026-12-27T19:01:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the assay table, followed the formal ontology
    restrictions and counted retained atoms from two structures.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The phosphoamidase term points to phosphocreatine. Removing only the phosphate
  from the named AS-BI ester would preserve the amide. The proposed bromonaphthol
  lacks that group. The product assignment and the microbial enzyme remain open.
scope:
  description: Check whether the assay term, substrate structures and candidate products
    justify a causal graph for Naphthol AS-BI phosphohydrolase activity.
  selection: The previous band review left the catalyst and both products unresolved.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000174
  exclusions:
  - target: Native substrate and physiological role
    reason: A diagnostic reporter alone establishes neither.
source:
  git_revision: 39c38e066802654925440224e16f07969d4828ee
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
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: aa3fbb6f99e593841c4c09ffd519f07d51c65c8196cfd4d191568590c9d85966
    role: context
  - path: app/discussions/data.js
    sha256: 961e502276ee1764ace987f43d75ee2050452c2af8d6cc8022bf48b6509a0d9b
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
    sha256: 9a0f2cba7e99e40ae638b6acbfa95325ce334ef349d2508cb8700a157fb45a20
    role: context
  - path: data/traits/physiology/acid_phosphatase_activity.yaml
    sha256: 46b352bd695c358c3ad5a966ac51a5796b64c749ddc50d42a534834f22cfe81f
    role: context
  - path: data/traits/physiology/alkaline_phosphatase_activity.yaml
    sha256: f7ea077a2c105edb73eb6276dc2d013b7321858eacedfc7fcc23e9f36ad91ada
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 84e7a2ddb65be05defc929a99db27b307c7abf8b9312ee7a0fd75d391dfd821a
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: 5f31c64fc585a4f7f29b999f37051fc91e899204f11d2dd700b7b03b488213c7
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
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
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T090608Z-codex-d972cf.yaml
    sha256: d852b3cbd0cf09e10ccb88aac5093c90b798bccce8a4ed36307a8ef1988615a8
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T185316Z-codex-c11be6.yaml
    sha256: d0029d12f0954ad31f8e3d79535d023546959fff879c3362abe44405d9169c1e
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
    sha256: 81bf24cbb7d90689a2f3227c0a753ae20d0b1890c6513af180d55485af79d68a
    role: context
  - path: pages/category/ecology.html
    sha256: 6aa9d7a7c8cb30cee7098030b93fd7c60903aedfb3d5de945e914fc1336d3054
    role: context
  - path: pages/category/environment.html
    sha256: ec0a23e8cae8452b76cfec4160d2182c26bc2f988172d05322f4f743ed06713b
    role: context
  - path: pages/category/genomics.html
    sha256: 04d5191ec53e2cf29cac1245203cfbd398c3d2523c1198bc7fd464e6068d0194
    role: context
  - path: pages/category/metabolism.html
    sha256: 5e297a6dd40a1e82e64788e6a4e0357eceb37dede3c1ebb63bbdccf15102ebbb
    role: context
  - path: pages/category/morphology.html
    sha256: 0afb3315aa84133812b6353fc05aaec264fb95c55c038c16f3d325d1511c2ede
    role: context
  - path: pages/category/observation.html
    sha256: f4df732b73434418e9f6fa5070012fa437e762cfcc422277a85bbf145bff14cf
    role: context
  - path: pages/category/other.html
    sha256: a1e32b2c563b33e54862b631ddcc1ca31d70dcd91cb409ec77cae6d762900d7e
    role: context
  - path: pages/category/physiology.html
    sha256: 808278dfcd023949e156ba0c6977eade7970d54df5b085c78d51217bb1efccc8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d2111b76ea94279fff9c26aa6770b63e3197e300f5955910c2d2bece79465ed0
    role: context
  - path: pages/category/upper.html
    sha256: 1a09177065812daf596a3f19bb52d62d04d721033a07101581fa6dfdeb812e5e
    role: context
  - path: pages/data/traits.json
    sha256: 3afe44d04d1277399209c3abd202f9e6eb1cb3e5cd77304c50fb15cac37f4e35
    role: context
  - path: pages/graph.html
    sha256: 2f3f553740cfb70c682332341ca5a7ad0b8ba987f90ae57e779da84d284d1303
    role: context
  - path: pages/index.html
    sha256: 44bd05d9327446d17976ef9cbe771184349241ffadc2c85fae59163cd55e9314
    role: context
  - path: pages/map.html
    sha256: 59392f146ff5f55248755e525d1475e538e1e1d05d59351accb5b18e5cb7241d
    role: context
  - path: pages/sequence-map.html
    sha256: 7a7d63b19a1d9f0e8f6d1d684beb6da24011dd005e093bc2112b8128b0350cf5
    role: context
  - path: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
    sha256: 635fc5b82b3d3a60175a2591f4a1524583a196c29e9d72d13e41c28161034dd5
    role: context
  - path: pages/umap.html
    sha256: 178b15c2999e8f1f0e6ade80978a4481b351f915b125fe1b95eec9cd18215a38
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c9f721e83ad8f241fa55946eae13df0121f3e7f52201f3b53e3a2e38c49e8f5e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f066b74d8e5deb212dbe1b4eb48e7c32f903375cc2d60f5f20f6aec067350ec5
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 03a98aaf7e6488e2130100f05b584f6314bfb93b12118ff4558874b61c2523cc
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 39fee70dd57d27d655293d6846d1edf350d6fd9a8ce283c39973590d44c83ee1
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: edb0ecc20c66a43b6aa6166c7cb638b15b25c59d732f5728b6e02b854efaa610
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: e5beb3716f47ea66e31adcb3ab21323d42f03725bb443bb874acdb636624d726
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 1d83f6565d72104f4c43bad49c9810198635d65a42ebf907ea3f98af1a9041c6
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-research-2026-12-27.md
    sha256: a7d5fe0e90b0256191c1e0a97e24895692e46047f6ffad66a3e5ce2a4908ca77
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
    sha256: bcf0b305060af1759a67e777e47f6da5083d1bdc1ef8866278c6708c2526816d
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-research-2026-12-27.md
    sha256: 423ce5d9fe9eec874fdf5a443b78db73a71e1dd287e2ffd016737d430add7d42
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
    sha256: c74ece1aac7e01463aaf41593e481bc7aea1bc56e5b7e43d89ed70953ebb1514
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
  - path: reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.md
    sha256: 5ef9c7a0c4f6e2269c1f3872f63b6622ec345e8347af53c43cee819187e1475d
    role: context
  - path: reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.yaml
    sha256: a6f66d050d4daa23690a2268ac2dea0fa0cdb24fab584b483c8cdc6a2c40b19b
    role: context
  - path: reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.md
    sha256: 55e1aaec82e5d08d08394d4f47e48b23db1046ef3c29af994bef356eabf81132
    role: context
  - path: reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.yaml
    sha256: e6417ec48bb901c114f04d2b4c02370c740c8839aa8af213ac360c5cbae6d232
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
  target_id: traitmech:000174
  path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  label: naphthol-AS-BI-phosphohydrolase activity
  ownership_note: Check whether archived assay terms and reporter observations identify
    the bond, products and catalyst of the Naphthol AS-BI phosphate reaction. Recheck
    text missed in prior archive searches.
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
  summary: The UniProt audit reported no findings for 640 uses.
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
  summary: Both open discussions distinguish the chemical identity of the reporter
    from the ontology labels. All 1,073 other discussions are unchanged.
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
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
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
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000174
  command: just validate data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000174
  command: just validate-strict data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 978 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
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
  summary: The trial passed. The validator rejected a missing source reference and
    an invalid support value.
  target_ids:
  - traitmech:000174
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Five cited excerpts were checked against the originals. The terms distinguish
    the creatine reaction from the two phosphate esters. Four neutral atom balances
    were checked.
  target_ids:
  - traitmech:000174
  command: Compare the assay table, formal restrictions and elemental counts with
    the record
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both discussions and their supporting excerpts appear on the trait page.
    The four examples and the other 1,129 records are unchanged.
  target_ids:
  - traitmech:000174
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 978 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000174
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000174
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 145 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows were identical. Naphthol AS-BI phosphohydrolase activity still
    lacks a causal graph. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000174
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  locator: Both open discussions and the four canonical examples
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The record preserves four examples and keeps the graph question open. Five
    additional excerpts address the bond type and the claimed product.
  snapshot_sha256: 5f31c64fc585a4f7f29b999f37051fc91e899204f11d2dd700b7b03b488213c7
- evidence_id: insert
  kind: primary_source
  reference: https://labware.saccosystem.com/download-pdf/10729/l020673.pdf
  locator: API ZYM, June 2009, English table on PDF page 6, rows 11, 12 and 15
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The table separates 2-naphthyl phosphate, Naphthol AS-BI phosphate and
    Naphthol AS-BI glucuronide. Reading a similar end color does not establish substrate
    identity.
  snapshot_sha256: 08b1cd32eb5d45802e4acff88fa3a062cd2f71dee15f6c13b8314e75c9d66488
- evidence_id: names
  kind: database
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MICRO:0000670, synonyms and definition
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The phosphoamidase assay includes Naphthol AS-BI names. The definition
    names a phosphate of an anisidide as a substrate and suggests 7-bromo-2-naphthol
    as the product.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: restriction
  kind: database
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MICRO:0000670 and MICRO:0000650, equivalent class restrictions
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The formal inputs are N-phosphocreatine and water. The outputs are creatine
    and phosphate. The linked activity is GO:0050187. The parent refers to the broader
    GO:0016791.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: adjacent
  kind: database
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MICRO:0000671, equivalent class
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The neighboring entry refers to CHEBI:91043 and CHEBI:10432, which describe
    the simpler 2-naphthyl phosphate and 2-naphthol pair.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: bond
  kind: database
  reference: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  locator: GO:0050187, GO:0016825, GO:0016791, July 26 header
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The phosphoamidase term points to RHEA:12977 and the class for phosphorus–nitrogen
    bond hydrolysis. A phosphoric monoester falls under a different activity.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: structures
  kind: database
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo
  locator: CHEBI:90145 and CHEBI:28860, definitions and formulas
  accessed_at: '2026-12-27T19:01:04Z'
  support: supports
  summary: The AS-BI glucuronide retains an aryl carboxamide. Adding water to the
    glucuronide and subtracting glucuronic acid leaves C18H14BrNO3.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: isomers
  kind: database
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo
  locator: CHEBI:34466 and CHEBI:105921
  accessed_at: '2026-12-27T19:01:05Z'
  support: supports
  summary: The former has a different bromine position from the proposed product.
    The latter has a different molecular structure despite the same formula as the
    calculated fragment.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: water
  kind: database
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/v2026-06-26/envo.obo
  locator: ENVO:00002006
  accessed_at: '2026-12-27T19:01:05Z'
  support: supports
  summary: This term supplies the identity of the second input, liquid water, in the
    formal expression.
  snapshot_sha256: 7f5a6580d1b59166da07a54f9aa907a76f86079b7082e089192f04df91fd7d5b
- evidence_id: balance
  kind: record_content
  reference: research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
  locator: Four neutral atom balances and retained groups
  accessed_at: '2026-12-27T19:01:05Z'
  support: supports
  summary: Cleaving just the phosphate from the named anisidide retains 18 carbons
    and one nitrogen. A bromonaphthol could not be the only organic product of that
    single cut.
  snapshot_sha256: c74ece1aac7e01463aaf41593e481bc7aea1bc56e5b7e43d89ed70953ebb1514
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.yaml
  locator: Previous review of Aspergillus niger 1617 activity bands
  accessed_at: '2026-12-27T19:01:05Z'
  support: context_only
  summary: The bands localize activity in a preparation. Their identities and the
    products of the reaction were unresolved.
  snapshot_sha256: e6417ec48bb901c114f04d2b4c02370c740c8839aa8af213ac360c5cbae6d232
assessments:
- assessment_id: number
  area: consistency
  topic: Which entry represents the phosphate reporter?
  outcome: supported
  summary: The 2009 table assigns it to test 12. Test 11 uses the simpler ester. Test
    15 changes the linkage while retaining a related reporter.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - insert
  - adjacent
  - structures
- assessment_id: identity
  area: grounding
  topic: Does the assay synonym establish an exact match?
  outcome: concern
  summary: The formal definition points to the creatine reaction. The phosphorus–nitrogen
    bond in that reaction differs from the ester linkage. The shared assay names cannot
    justify assigning GO:0050187 to the phenotype.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - names
  - restriction
  - water
  - bond
- assessment_id: hydrolysis
  area: evidence
  topic: Can a single phosphate cleavage account for the stated organic product?
  outcome: concern
  summary: The named substrate has a substituted amide. Hydrolysis limited to the
    phosphate ester retains the amide. Producing a ten-carbon bromonaphthol would
    require additional chemistry.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - names
  - structures
  - balance
- assessment_id: control
  area: evidence
  topic: What does the glucuronide comparison establish?
  outcome: supported
  summary: The elemental composition of its implied organic fragment agrees with the
    count from the anisidide name. This agreement gives a check on the calculation.
    It cannot identify a product in the phosphate test.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - insert
  - structures
  - balance
- assessment_id: identifiers
  area: grounding
  topic: Is a formula enough to assign the product?
  outcome: supported
  summary: Matching a formula cannot settle connectivity or substitution position.
    The comparison entries cannot be substituted for either proposed structure.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - isomers
  - balance
- assessment_id: graph
  area: graph
  topic: Which mechanism remains open?
  outcome: unknown
  summary: A named catalyst and verified products for the exact phosphate reporter
    are still missing. The activity bands and the broad phosphatase annotation do
    not supply that link.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - prior
  - insert
  - bond
  - balance
findings:
- finding_id: catalyst
  issue_key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The catalyst and products of the AS-BI phosphate reaction remain unresolved
  description: The ontology describes a separate phosphocreatine reaction. Its proposed
    bromonaphthol cannot account for the amide-bearing group after a single phosphate
    ester cleavage. The reviewed sources do not identify a microbial enzyme and verify
    both products for the exact reporter.
  target_ids:
  - traitmech:000174
  field_paths:
  - causal_graphs
  - discussions#naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - insert
  - names
  - restriction
  - bond
  - balance
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Check for a source that assigns this reaction to an identified microbial
    protein and establishes the products.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000174
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that the identified protein came from the organism supplying the activity
    evidence.
  - Check the exact reporter substrate and the evidence for each product.
  - Check that the named substrate, observed products and claimed bond cleavage account
    for the atoms in the amide group. Distinguish a color reading from a product identification.
links:
- research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
- research/naphthol_as_bi_phosphohydrolase_activity-bonds-research-2026-12-27.md
- history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T185316Z-codex-c11be6.yaml
- research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
- research/naphthol_as_bi_phosphohydrolase_activity-bands-research-2026-12-27.md
- research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
- research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
- data/traits/upper/phenotype.yaml
- reviews/structured/20261227T091211Z-naphthol-bands-and-substrates/review.yaml
- reviews/structured/20261227T022847Z-naphthol-and-acid-phosphatase/review.yaml
limitations:
- Neutral formulas are conditional on the named structure and a single cleavage. They
  do not establish the composition of a kit lot or the products of a sample.
- The local text search included ignored sources and nested archives. It could miss
  image-only text, unrecognized formats, uncached sources and members above 96 MiB.
- The GO file has a July 26 release header despite the August 5 request path. The
  inventory records both.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- phosphatases
- assay
```
