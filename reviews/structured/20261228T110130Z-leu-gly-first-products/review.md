# What can the products of Leu-Gly cleavage reveal about the first reaction?

- Review: 20261228T110130Z-leu-gly-first-products
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T10:46:32Z
- Finished UTC: 2026-12-28T11:01:30Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

An intermediate can identify one route under the stated assumptions. Even when both intermediates remain, the completed reactions may have followed either path. The yeast study gives relative activity without the products or protein needed for a causal assignment.

## Scope And Provenance

Evaluate the two proposed routes for the yeast Leu-Gly reporter and the relevance of generic reaction annotations.

Selection: One class with an archived yeast assay and two possible first cleavages.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 99ff594a3b4a9a05ece30cbee08e323388796b59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000178 | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml | maintained | leucyl glycine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate | passed | True | traitmech:000178 | LinkML found no issues in the maintained record. |
| validate strict | passed | True | traitmech:000178 | Strict validation of the record reported zero errors. |
| focused tests | passed | True | traitmech:000178 | All 337 tests in the 14 selected files passed. These checks preceded the research note. The record and tested software are unchanged. |
| reaction search | passed | True | traitmech:000178 | Checked the archived Rhea 142 equations, ChEBI 254 identifiers and Q08225 catalytic activity. The search recovered both amino acids in zwitterionic form. |
| reactive parts | passed | True | traitmech:000178 | Followed both generic components of Rhea 84791 to their reactive parts and checked the broader set of 14,261 distinct ChEBI links. |
| reaction balances | passed | True | traitmech:000178 | Reproduced the inspected page from the original PDF. Verified the structure and atom balances and enumerated 10,626 combinations of reaction counts. The formula matched all 1,771 distinct sets of remaining quantities. |
| qc | passed | True | traitmech:000178 | Repository QC passed on the research commit. The scientific attribution remains open. |

## Scientific And Domain Assessments

### What does 30.8 measure?

quantity: supported. Targets: traitmech:000178.

The reference is the measured activity on another reporter. The reading gives no fraction of molecules following either route.

### Which intermediate would indicate a particular first cut?

identity: supported. Targets: traitmech:000178.

With only the four stated reactions, free Leu-Gly requires D1 and glycine 2-naphthylamide requires S1. Either intermediate could then be consumed.

### Can all current concentrations settle the first-cut proportions?

consistency: supported. Targets: traitmech:000178.

In the closed model, the possible amount undergoing D1 starts at the remaining free Leu-Gly and extends by the amount of free glycine. The two bounds coincide if free glycine is zero. A single remaining intermediate does not establish exclusive use of its route when free glycine is present.

### Do the two generic reactions identify a route for the reporter?

grounding: unknown. Targets: traitmech:000178.

Neither comparison identifies a specific product of the intact reporter. The absence of an explicit identifier cannot exclude a reaction covered by a generic description or missing from the release.

### Which protein acts on the Leu-Gly substrate in the yeast fraction?

graph: unknown. Targets: traitmech:000178.

The S288c annotation and the product analysis on Arg-Arg answer different questions. Neither identifies the protein and first products for this substrate. The chemical possibilities cannot support asserted edges.

## Findings

### protein-and-cleavage-gap: Reporter turnover remains unassigned to a protein and first cut

major / open / confirmed; issue key: leucyl-glycine-arylamidase-protein-and-cleavage-gap.

The yeast table measures relative activity. The generic reactions leave the reporter unspecified, and mixed routes could yield identical product quantities. The first cleavage and the catalyst in the preparation remain open.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-cleavage

Check direct evidence for one route in an identified organism and protein before adding a graph.

- Verify the intact reporter and products of its first cleavage in the source. Keep the Arg-Arg result separate.
- Link the activity to an identified protein in the studied material. A class annotation alone cannot establish substrate specificity.
- Distinguish evidence for the presence of one route from a claim about its share of total activity. Account for other possible sources and losses of the measured products.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml; Definition, first evidence item and discussion on the missing causal graph | supports | The phenotype requires enzyme activity toward a Leu-Gly arylamide. The open discussion describes two possible orders of cleavage. |
| measurement | DOI:10.1248/cpb.38.246; Page 247, Table III and footnote, and the paragraph above Catalytic Properties | supports | Leu-Gly has relative activity 30.8 on the Arg-Arg scale of 100. In the product analysis the authors report release of intact Arg-Arg. The Leu-Gly row provides no identification of its first products. |
| fragments | https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo; Release 254, structures and formulas of CHEBI:90741, 74534, 90347, 15603, 15428, 27878 and 15377 | supports | Cutting the reporter linkage first leaves free Leu-Gly. Cutting the peptide bond first leaves glycine 2-naphthylamide. Both subsequent hydrolyses can yield free glycine. These statements describe chemical structures. |
| peptide | https://www.rhea-db.org/rhea/84791; Release 142, both reaction sides, GENERIC:20437 and GENERIC:9780 and their reactive parts | context_only | Rhea represents removal of leucine from a peptide. The generic participants leave the other substituents unspecified. CHEBI:83556 and CHEBI:78597 do not identify the glycine reporter. |
| dipeptide | https://www.rhea-db.org/rhea/48940; Release 142, left side and CHEBI:77460, with the ChEBI 254 structure | context_only | The substrate is a dipeptide with a terminal carboxylate. The starting reporter has an amide linkage at that position. The equation gives no substrate-specific measurement of free Leu-Gly cleavage. |
| protein | https://rest.uniprot.org/uniprotkb/Q08225.json; Taxon field and EC 3.4.14.4 catalytic activity comment | context_only | The S288c entry describes activity on a class of dipeptidyl reporters. It cannot identify the active component of the IFO 1466 fraction. |
| model | research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json; conditional_model, steps and illustrative_example | supports | Both sets of counts give one intact molecule, one of each intermediate, one glycine, two leucines and two amines after consumption of four waters. The two allocations differ in the identity of the first bond cleaved in the molecule that went to completion. |
| screen | research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json; rhea_screen, candidate identifiers and control matches | supports | The screen includes alternate identifiers and terms sharing a first InChIKey block. None of the candidate identifiers matched, although water and both zwitterionic amino acids were recovered. |
| prior | reviews/structured/20261228T100916Z-yeast-peptidase-iaa-comparison/review.yaml; Open finding on protein identity and cleavage | context_only | The comparison of inhibitor responses could not identify a catalyst specific to this reporter. |

## Limits And Additional Notes

- The four reactions and their extents are hypotheses. The measured relative activity gives no route fractions.
- The screen covers the cited releases, identifiers and patterns. The two generic Rhea reactions do not specify the arylamide. No primary paper linked only by Rhea was used as assay evidence.
- The S288c entry cannot identify a protein in the IFO 1466 preparation.
- This self-review used archived evidence, including ignored local source objects. The indicated private analysis scripts implement the checks described in the source inventory. The numerical example is illustrative. There were no new biological samples.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T110130Z-leu-gly-first-products
kind: record
repository: CultureBotAI/TraitMech
title: What can the products of Leu-Gly cleavage reveal about the first reaction?
started_at: '2026-12-28T10:46:32Z'
finished_at: '2026-12-28T11:01:30Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original table and chemical entries,
    derived the bounds and reviewed the resulting note.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: An intermediate can identify one route under the stated assumptions. Even
  when both intermediates remain, the completed reactions may have followed either
  path. The yeast study gives relative activity without the products or protein needed
  for a causal assignment.
scope:
  description: Evaluate the two proposed routes for the yeast Leu-Gly reporter and
    the relevance of generic reaction annotations.
  selection: One class with an archived yeast assay and two possible first cleavages.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: Other diagnostic panels
    reason: Their substrates and preparations cannot be assumed identical to the yeast
      reporter and fraction.
source:
  git_revision: 99ff594a3b4a9a05ece30cbee08e323388796b59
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 57835c991cbe74ec4c79833c8c470b3ca54202e35ae1367bb9cb5fb693694225
    role: context
  - path: app/discussions/data.js
    sha256: 95eae33bbb5dcdd62ef2aa97894598d556a25334f21517b476b82e6631aa6a83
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
    sha256: 52a1f432e5eaf04c544c40cb9f1e06c4d1e2b31ba8d830de9c85010ffd21d6f2
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 230218bb09e717b46085533db5ba892651ba11a6d9975efe0a96b984d8df1ec1
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 9533cf923cf7ef532054d9371a1c9a0090eed3cdeaa7b2ecad7ec61f8a03c89a
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: f258078eeb1470d28e747193748067afe383ae767d0228efb02b36914dc3c9fd
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 8e34852ceb8dc3ffff0b965aec19b5e4e2ab3c1acf31fb335320ff4772941548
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-09-14T005330Z-codex-18466b.yaml
    sha256: c2ec6c433016b711e1d4534d7c28b2f242a42a14c1568ec3cb33a9442ae6d221
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-13T150055Z-codex-66c5a7.yaml
    sha256: 8ca7db375f35ca79ed7a763730eb120c825b86269e3d80958ff3fbd20d297e38
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-26T133047Z-codex-94feba.yaml
    sha256: df7a224af4898dea0dfad7efd2328d12b0c3204ba7345f23648191bf6333c9b2
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-26T200500Z-codex-5eed11.yaml
    sha256: da73f139039ec323acd1c7a5959d72cea905bcc4aa0439b736cf7ebd4bb677f7
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-27T024733Z-codex-75599f.yaml
    sha256: 7b1a3f9b3d36e4cbecd26c0019db73aa6bf818292cc785b5b24aee34a35b13fb
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-27T135456Z-codex-18a404.yaml
    sha256: 49a495e356e026e72d8531772ed72aeb1bfbf5e85233e2f8f57a6b322b9bde26
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-27T174435Z-codex-61e46c.yaml
    sha256: a5b91665498c0df5def91e255235cbe350ffcd5f337c1136d1238662459f04b5
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-28T100240Z-codex-e73933.yaml
    sha256: b529fe2b6d6b73a82c207feb614f5d498e5b80cf363e1a0344b160b3d5a8e0c5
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
    sha256: 07683e9132a66771a084ec10b299441c7649ed41b55638349d0451a3e4c9de85
    role: context
  - path: pages/category/ecology.html
    sha256: 7203c4488c2ddb935a050f257626be58f6c77ae62bdd216d0ea5ddcdae9d5504
    role: context
  - path: pages/category/environment.html
    sha256: e3ee8ac8cfdf8ce36024cb351be14503ba3cca303c8d62288263552b48c37d6d
    role: context
  - path: pages/category/genomics.html
    sha256: 9daffc7c403440b25d6f0d2c45059597186f0ab966d5e86f2622d2b7b09f4738
    role: context
  - path: pages/category/metabolism.html
    sha256: 49dac3bcf84fbeebb02703e856661c9b08f78e06cf09a9f702df559774aa3c11
    role: context
  - path: pages/category/morphology.html
    sha256: 0402cb285fe4bdbb55490637da088f0f72c540754b20ee48884371c47bad7bb8
    role: context
  - path: pages/category/observation.html
    sha256: 7c8d6d7b3d6c8acc6dc52b5bd8d6daac01a5212ef11de97f9852d01787846d58
    role: context
  - path: pages/category/other.html
    sha256: 90648c4d6a8ac7ac7ee7d20829cd942a2ad3038815d0f9b5c3a95cfac9756f01
    role: context
  - path: pages/category/physiology.html
    sha256: c760886c2396f1676b05d0b24d4bbd2bb5291f2c222c52bf203981ca029e0149
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e8b2e3baf7058f86f806622473b4cbe51653036dadd8f4a63811b7b4ac5ae7af
    role: context
  - path: pages/category/upper.html
    sha256: 89aa3bfe75a6fc535733a88020ce627727536ef2489926e195f34a8b2d907028
    role: context
  - path: pages/data/traits.json
    sha256: 344adb7c3328bb4e9f3e4e1191940169c9291f25f7049b0d8d161716bb01bdea
    role: context
  - path: pages/graph.html
    sha256: 95201f5731161a94d3af57afb4c33fbf807154f68406fed849d2cf6795ef73a2
    role: context
  - path: pages/index.html
    sha256: c6e05796d36124f7def13ca04b45c2c649398a68c73928bdd797f8a7d6a6a674
    role: context
  - path: pages/map.html
    sha256: ff200ae853cd217eb5eab0f79e78993ca304dcfc4c6e1f92b8a98f2f38d394b9
    role: context
  - path: pages/sequence-map.html
    sha256: 78de87cf7cf09427200452b855cb212af379c28751da71894eabe0ebc8cdc1e5
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: d0fd57b74b3ce8dc96254521e17da335a5f297730cd05e03915855b11dae7d76
    role: context
  - path: pages/umap.html
    sha256: 54c39bee5eeacdac7203229ddaeaadc7ffba96756848063e8199a39ec6916d0d
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 870f0c84faf28e4abbe0af295373dd81f785e7c5723c4cf5ccf5d5ba1a13725f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e56a39bf195d4846fe2fce25a8224bf6ec43a5f6d6d5f9b05d730474bb01f6a2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
    sha256: 71f454cfe5a1efc745ff5f69039f91e1d55abe7abb1830d92bbb4bea7f85e4f8
    role: context
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8a088ae0f92264067619988dd8d1d98eaaaa06d18589e51a21df1795ffb807e6
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: ccc1dfbc8ef30e3ef2ae4cb52538a7c3925a5dc5899ce1630b4f1255de686527
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: e5beb3716f47ea66e31adcb3ab21323d42f03725bb443bb874acdb636624d726
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-inhibitor-research-2026-12-28.md
    sha256: aafe58c9185eb06db14d77a723e986791a1e5812fe7ba212f6a0ece9499d4450
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-inhibitor-sources-2026-12-28.json
    sha256: 259ee4c3c423f6d9860a31ae887a20f60526d1f6dda0c9bbb7e0a91fb5a4a2a1
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 93c536501178748a5b2b9d88979bef279eb605cf0bf527b4bfb1f1f809c11000
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: ab1523c0fcc02fd0d1c569782452403c1efe9f5c5cd72a4853fb514f38648dd5
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md
    sha256: 7e35cfa1c88c1bb6b4936325880d3ca2b47c88a58e70d6391f332c0a13e77155
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-sources-2026-12-26.json
    sha256: 1b20b84bf38b95222bce55646509ac6b45d5f0650e59d2924319d3f0a435df00
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-partition-research-2026-12-28.md
    sha256: e1567bb74cb3cd99912ea12ca25b425def5e7a7d602690cbb82f3f13cfea748a
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json
    sha256: ad3e6553c3b0ac745803a445afa447bf376b96ae5cc279571500e23fdbda0375
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 8a705a6c75e12c020aeaba5ca66d1b03ff7dbc95f63f440c0ac5aa05373af0ed
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 1d83f6565d72104f4c43bad49c9810198635d65a42ebf907ea3f98af1a9041c6
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
    sha256: 8570525ba5195b8cc7929d05cf27750dcfa63d6ac7025bf80c8e69f54742623a
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-research-2026-12-27.md
    sha256: 6a67ade9128f650869b343ea803116a5ed157b3aa1f89488fee998d18442a5df
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json
    sha256: e85124623b623a9e84637b61fe3460a18deec9eada11a0683bbf09d1bfcf3d50
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-yeast-research-2026-12-27.md
    sha256: 2718ed93771b393b7388a023123dc25ba194d49073828214fd2892a41d56fb81
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json
    sha256: 35aca633282fc0ae1d25d4eee2dc883d1e5ebb8cfd6bd4879209cc645e8a2a81
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-panel-sources-2026-12-28.json
    sha256: 9dc14a5ff4522de6e34e6ba15268f18d61b4b6c1618315d665f0b29b9bc77831
    role: context
  - path: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
    sha256: a3d1cd48e3c2b76b7997d4beaec5df343324cba8ebd1b45ca79d61388eb15e62
    role: context
  - path: reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
    sha256: 9e91df0c13161b862a7d5441ae5805425a743120c662c17ce0bc71d38f3b1613
    role: context
  - path: reviews/structured/20261227T025448Z-leu-gly-single-residue-tests/review.md
    sha256: b3e0446a4b4a5cf0e111e98a6f5d5c81ebdc8f3b98b5b2398b082dc7b0d72b98
    role: context
  - path: reviews/structured/20261227T025448Z-leu-gly-single-residue-tests/review.yaml
    sha256: e7c5fb56818b0cf1e02d32bf1d098cbdbededf1894c4fc330e31d87a1c7d3fad
    role: context
  - path: reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.md
    sha256: 0f9160bf7c2c256c1539da1bed04df13897b72fd8715f30d7455e791bc8989b7
    role: context
  - path: reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.yaml
    sha256: 81914d59c02e2493cc06af6b2730cb9a6458c060490482c714927ae58097ed83
    role: context
  - path: reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.md
    sha256: b5d1d58032732e3ba0a9a625f9d8225f7e4e711aba24e87d0d80f0dfe7404c35
    role: context
  - path: reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.yaml
    sha256: e43bf388edda5bddc63e7f6adf2a52f5e61433bd7f42e7b79425afdb2d285fb4
    role: context
  - path: reviews/structured/20261228T100916Z-yeast-peptidase-iaa-comparison/review.md
    sha256: 9fca4ffed8f0f3ccb052cfa5065efcf46ba0ff7be07c881b43eb82e8fce95d24
    role: context
  - path: reviews/structured/20261228T100916Z-yeast-peptidase-iaa-comparison/review.yaml
    sha256: a33d3457b9793e4075994d28a847aacc3f5d9ad5c99ab50667c472cf5bade5e8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_leucyl_glycine_arylamidase_activity_trait.py
    sha256: e39f1e705c7398bd00f9c4aa2a5e4c7e7b51be89cec0b494a6e129f02e2a964e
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/run_trait_graph_audit.py
    sha256: ed4d1d36057c5b0278f410cb83fdcccd864c28e895fdc4a711dbb06a71472d7c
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000178
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  label: leucyl glycine arylamidase activity
  ownership_note: Inspect the exact chemical participants, reaction identifiers and
    enzyme references for the Leu-Gly reporter. Check for evidence distinguishing
    first products and the protein responsible for the yeast observation.
checks:
- check_id: validate
  name: validate
  status: passed
  required: true
  summary: LinkML found no issues in the maintained record.
  target_ids:
  - traitmech:000178
  command: just validate data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: Strict validation of the record reported zero errors.
  target_ids:
  - traitmech:000178
  command: just validate-strict data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 337 tests in the 14 selected files passed. These checks preceded the
    research note. The record and tested software are unchanged.
  target_ids:
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_validate_strict.py tests/test_audit_uniprot_grounding.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_predicate_domains.py
    tests/test_audit_discussion_anchors.py tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py
    tests/test_audit_causal_graphs.py tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py
    tests/test_audit_canonical_examples.py tests/test_write_validated_round_trip.py
    tests/test_curation_event.py
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-search
  name: reaction search
  status: passed
  required: true
  summary: Checked the archived Rhea 142 equations, ChEBI 254 identifiers and Q08225
    catalytic activity. The search recovered both amino acids in zwitterionic form.
  target_ids:
  - traitmech:000178
  command: python "$REVIEW_WORK/reactions.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reactive-parts
  name: reactive parts
  status: passed
  required: true
  summary: Followed both generic components of Rhea 84791 to their reactive parts
    and checked the broader set of 14,261 distinct ChEBI links.
  target_ids:
  - traitmech:000178
  command: python "$REVIEW_WORK/decision.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reaction-balances
  name: reaction balances
  status: passed
  required: true
  summary: Reproduced the inspected page from the original PDF. Verified the structure
    and atom balances and enumerated 10,626 combinations of reaction counts. The formula
    matched all 1,771 distinct sets of remaining quantities.
  target_ids:
  - traitmech:000178
  command: python "$REVIEW_WORK/hypotheses.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Repository QC passed on the research commit. The scientific attribution
    remains open.
  target_ids:
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  locator: Definition, first evidence item and discussion on the missing causal graph
  accessed_at: '2026-12-28T11:01:30Z'
  support: supports
  summary: The phenotype requires enzyme activity toward a Leu-Gly arylamide. The
    open discussion describes two possible orders of cleavage.
  snapshot_sha256: 8e34852ceb8dc3ffff0b965aec19b5e4e2ab3c1acf31fb335320ff4772941548
- evidence_id: measurement
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Page 247, Table III and footnote, and the paragraph above Catalytic Properties
  accessed_at: '2026-12-28T11:01:30Z'
  support: supports
  summary: Leu-Gly has relative activity 30.8 on the Arg-Arg scale of 100. In the
    product analysis the authors report release of intact Arg-Arg. The Leu-Gly row
    provides no identification of its first products.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: fragments
  kind: primary_source
  reference: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo
  locator: Release 254, structures and formulas of CHEBI:90741, 74534, 90347, 15603,
    15428, 27878 and 15377
  accessed_at: '2026-12-28T11:01:30Z'
  support: supports
  summary: Cutting the reporter linkage first leaves free Leu-Gly. Cutting the peptide
    bond first leaves glycine 2-naphthylamide. Both subsequent hydrolyses can yield
    free glycine. These statements describe chemical structures.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: peptide
  kind: primary_source
  reference: https://www.rhea-db.org/rhea/84791
  locator: Release 142, both reaction sides, GENERIC:20437 and GENERIC:9780 and their
    reactive parts
  accessed_at: '2026-12-28T11:01:30Z'
  support: context_only
  summary: Rhea represents removal of leucine from a peptide. The generic participants
    leave the other substituents unspecified. CHEBI:83556 and CHEBI:78597 do not identify
    the glycine reporter.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
- evidence_id: dipeptide
  kind: primary_source
  reference: https://www.rhea-db.org/rhea/48940
  locator: Release 142, left side and CHEBI:77460, with the ChEBI 254 structure
  accessed_at: '2026-12-28T11:01:30Z'
  support: context_only
  summary: The substrate is a dipeptide with a terminal carboxylate. The starting
    reporter has an amide linkage at that position. The equation gives no substrate-specific
    measurement of free Leu-Gly cleavage.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
- evidence_id: protein
  kind: primary_source
  reference: https://rest.uniprot.org/uniprotkb/Q08225.json
  locator: Taxon field and EC 3.4.14.4 catalytic activity comment
  accessed_at: '2026-12-28T11:01:30Z'
  support: context_only
  summary: The S288c entry describes activity on a class of dipeptidyl reporters.
    It cannot identify the active component of the IFO 1466 fraction.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: model
  kind: record_content
  reference: research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json
  locator: conditional_model, steps and illustrative_example
  accessed_at: '2026-12-28T11:01:30Z'
  support: supports
  summary: Both sets of counts give one intact molecule, one of each intermediate,
    one glycine, two leucines and two amines after consumption of four waters. The
    two allocations differ in the identity of the first bond cleaved in the molecule
    that went to completion.
  snapshot_sha256: ad3e6553c3b0ac745803a445afa447bf376b96ae5cc279571500e23fdbda0375
- evidence_id: screen
  kind: record_content
  reference: research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json
  locator: rhea_screen, candidate identifiers and control matches
  accessed_at: '2026-12-28T11:01:30Z'
  support: supports
  summary: The screen includes alternate identifiers and terms sharing a first InChIKey
    block. None of the candidate identifiers matched, although water and both zwitterionic
    amino acids were recovered.
  snapshot_sha256: ad3e6553c3b0ac745803a445afa447bf376b96ae5cc279571500e23fdbda0375
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261228T100916Z-yeast-peptidase-iaa-comparison/review.yaml
  locator: Open finding on protein identity and cleavage
  accessed_at: '2026-12-28T11:01:30Z'
  support: context_only
  summary: The comparison of inhibitor responses could not identify a catalyst specific
    to this reporter.
  snapshot_sha256: a33d3457b9793e4075994d28a847aacc3f5d9ad5c99ab50667c472cf5bade5e8
assessments:
- assessment_id: scale
  area: quantity
  topic: What does 30.8 measure?
  outcome: supported
  summary: The reference is the measured activity on another reporter. The reading
    gives no fraction of molecules following either route.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - measurement
  - record
- assessment_id: chemistry
  area: identity
  topic: Which intermediate would indicate a particular first cut?
  outcome: supported
  summary: With only the four stated reactions, free Leu-Gly requires D1 and glycine
    2-naphthylamide requires S1. Either intermediate could then be consumed.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - fragments
  - model
- assessment_id: ambiguity
  area: consistency
  topic: Can all current concentrations settle the first-cut proportions?
  outcome: supported
  summary: In the closed model, the possible amount undergoing D1 starts at the remaining
    free Leu-Gly and extends by the amount of free glycine. The two bounds coincide
    if free glycine is zero. A single remaining intermediate does not establish exclusive
    use of its route when free glycine is present.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - fragments
  - model
  - measurement
- assessment_id: classification
  area: grounding
  topic: Do the two generic reactions identify a route for the reporter?
  outcome: unknown
  summary: Neither comparison identifies a specific product of the intact reporter.
    The absence of an explicit identifier cannot exclude a reaction covered by a generic
    description or missing from the release.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - screen
  - peptide
  - dipeptide
  - fragments
- assessment_id: mechanism
  area: graph
  topic: Which protein acts on the Leu-Gly substrate in the yeast fraction?
  outcome: unknown
  summary: The S288c annotation and the product analysis on Arg-Arg answer different
    questions. Neither identifies the protein and first products for this substrate.
    The chemical possibilities cannot support asserted edges.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - record
  - measurement
  - protein
  - model
  - prior
findings:
- finding_id: protein-and-cleavage-gap
  issue_key: leucyl-glycine-arylamidase-protein-and-cleavage-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Reporter turnover remains unassigned to a protein and first cut
  description: The yeast table measures relative activity. The generic reactions leave
    the reporter unspecified, and mixed routes could yield identical product quantities.
    The first cleavage and the catalyst in the preparation remain open.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - measurement
  - fragments
  - peptide
  - dipeptide
  - screen
  - model
  - protein
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-cleavage
  description: Check direct evidence for one route in an identified organism and protein
    before adding a graph.
  finding_ids:
  - protein-and-cleavage-gap
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the intact reporter and products of its first cleavage in the source. Keep
    the Arg-Arg result separate.
  - Link the activity to an identified protein in the studied material. A class annotation
    alone cannot establish substrate specificity.
  - Distinguish evidence for the presence of one route from a claim about its share
    of total activity. Account for other possible sources and losses of the measured
    products.
links:
- research/leucyl_glycine_arylamidase_activity-partition-sources-2026-12-28.json
- research/leucyl_glycine_arylamidase_activity-partition-research-2026-12-28.md
- research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json
- reviews/structured/20261228T100916Z-yeast-peptidase-iaa-comparison/review.yaml
limitations:
- The four reactions and their extents are hypotheses. The measured relative activity
  gives no route fractions.
- The screen covers the cited releases, identifiers and patterns. The two generic
  Rhea reactions do not specify the arylamide. No primary paper linked only by Rhea
  was used as assay evidence.
- The S288c entry cannot identify a protein in the IFO 1466 preparation.
- This self-review used archived evidence, including ignored local source objects.
  The indicated private analysis scripts implement the checks described in the source
  inventory. The numerical example is illustrative. There were no new biological samples.
tags:
- microbiology
- yeast
- arylamidase
```
