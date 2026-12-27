# Can the leucine and glycine tests predict Leu-Gly activity?

- Review: 20261227T025448Z-leu-gly-single-residue-tests
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T02:46:12Z
- Finished UTC: 2026-12-27T02:54:48Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

All five strains shared two negative single-residue results, but their Leu-Gly results differed. Pseudoprevotella muciniphila E39 is a positive example. The panel cannot identify the sequence of cleavage or the catalyst.

## Scope And Provenance

Review the Leu-Gly readings in two bacterial panels, the single-residue controls and the identity of the E39 type strain.

Selection: The first study reports independent signs for the combined substrate and both single-residue tests within the same panel. The second study distinguishes two separate leucine tests.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fca6def870933e839f9487f064b93c981758935c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000178 | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml | maintained | leucyl glycine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000178 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000178 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000178 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000178 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000178 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000178 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000178 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000178 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000178 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000178 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000178 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000178 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the new example. |
| discussion and provenance tests | passed | True | traitmech:000178 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000178 | The candidate passed validation, round trip, taxon, snippet and discussion checks. The direct panel evidence adds one type strain. The question of cleavage order remains open. |
| source check | passed | True | traitmech:000178 | Verified four excerpts in two archived XML articles. Compared the header, measured signs, shared negative results and species descriptions. Checked which section of Table 3 supplies each leucine result. |
| product comparison | passed | True | traitmech:000178 | Verified the added example, the new evidence, the discussion text and the citation audit. The graph and protein reports remain unchanged. |
| qc | passed | True | traitmech:000178 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000178 | The 123 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000178 | All 962 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. The new label and its parent genus match the local ontology. The culture codes come from the species description. |
| Corpus priority tests | failed | False | traitmech:000178 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000178 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Leu-Gly example count changed. Its priority remains to build a causal graph. |

## Scientific And Domain Assessments

### Which result supports the record?

identity: supported. Targets: traitmech:000178.

The positive Leu-Gly reaction reported for E39 directly supports the phenotype. Neither result from a separate single-residue assay supplies that observation.

### How many positive examples does the new strain add?

grounding: supported. Targets: traitmech:000178.

The two culture deposits designate the same strain. One species identifier and a strain-specific note capture that observation. The evidence does not establish the prevalence of the activity within the species.

### Can the two individual tests predict Leu-Gly activity?

evidence: supported. Targets: traitmech:000178.

The two tests were negative for every strain in the first study, yet the Leu-Gly result varied. The discrepancy occurs within one table and does not require any comparison of thresholds across laboratories.

### How do the Amygdalobacter results fit?

consistency: supported. Targets: traitmech:000178.

All three Rapid 32A readings were positive for both A. indicium strains. The API ZYM leucine row is separate. The observations are compatible with multiple combinations of substrate responses.

### What do the observed signs measure?

scope: supported. Targets: traitmech:000178.

A positive or negative panel reading identifies a response under the conditions used. Different substrates can have different sensitivities. The signs cannot establish relative rates or a common reporter chemistry across studies.

### Does a negative glycine result exclude sequential cleavage?

graph: concern. Targets: traitmech:000178.

The separate test cannot identify an intermediate in the Leu-Gly reaction. The article gives no direct link to a particular protein or a measured intact Leu-Gly product.

## Findings

### catalyst: The catalyst and cleavage route for the combined substrate remain unresolved

major / open / confirmed; issue key: leucyl-glycine-arylamidase-activity-causal-graph-source-gap.

Both signs for Leu-Gly occur with the same pair of negative single-residue readings. The strain-level results leave open whether a single cleavage releases intact Leu-Gly or successive steps release the reporter.

## Recommended Actions And Acceptance Checks

### check-products

Review evidence that assigns Leu-Gly arylamide turnover and its products to an identified microbial protein.

- Verify that the protein and exact substrate belong to the same activity study.
- Check evidence that distinguishes intact dipeptide release from a sequence of cleavage steps.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml; Leu-Gly evidence, example and open discussion | supports | One bacterial strain provides an example in which neither single-residue panel test was positive. The graph question remains open. |
| prior | reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml; Marine isolate and yeast preparation | context_only | The earlier assessment describes separate positive test results for the marine isolate. The partially purified yeast preparation leaves the route of cleavage open. |
| columns | DOI:10.1371/journal.pone.0251791; Table 1, strain key, activity section and Leu-Gly row | supports | The table places E39 in the first column. Columns 1, 2 and 5 are positive and 3 and 4 are negative. The authors mark these enzyme results as their own observations. |
| shared | DOI:10.1371/journal.pone.0251791; Table 1, shared reactions and symbol key | supports | All strains are negative for the leucine and glycine tests. The authors distinguish a negative result from an undetermined one. |
| species | DOI:10.1371/journal.pone.0251791; Description of Pseudoprevotella muciniphila sp. nov. | supports | The species account confirms all three signs and identifies E39, KCTC 15717 and JCM 32621 as the same type strain. |
| comparison | DOI:10.1099/ijsem.0.006017; Table 3, column spans and panel headings | supports | Two columns belong to A. indicium. The Rapid 32A section contains all three relevant tests. A later leucine entry belongs to API ZYM. The last strain is positive for Leu-Gly but negative for Glu-Glu. |
| description | DOI:10.1099/ijsem.0.006017; Description of Amygdalobacter indicium sp. nov. and biochemical comparisons | supports | The species description includes all three positive reactions. The authors report duplicate biochemical testing. The signs give no quantitative comparison of the activities. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:2133944 and NCBITaxon:3029272 | supports | The species labels and respective genera agree with the primary studies. The type strain identity is supported by the original paper. |
| inventory | research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json; Column checks, registry records and evidence locations | supports | The inventory links the observations to two archived source files. The species description and table in each paper share a source. |

## Limits And Additional Notes

- These panel signs do not measure rates or calibrate detection thresholds between tests or studies. The panels do not identify an intermediate in the Leu-Gly reaction.
- The two culture collection numbers identify one type strain. No species-wide prevalence estimate or sequence assignment follows from these comparisons.
- The two studies address bacterial panel results. Neither identifies the products in the partially purified yeast preparation or establishes identical reporter chemistry across assays.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T025448Z-leu-gly-single-residue-tests
kind: record
repository: CultureBotAI/TraitMech
title: Can the leucine and glycine tests predict Leu-Gly activity?
started_at: '2026-12-27T02:46:12Z'
finished_at: '2026-12-27T02:54:48Z'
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
summary: All five strains shared two negative single-residue results, but their Leu-Gly
  results differed. Pseudoprevotella muciniphila E39 is a positive example. The panel
  cannot identify the sequence of cleavage or the catalyst.
scope:
  description: Review the Leu-Gly readings in two bacterial panels, the single-residue
    controls and the identity of the E39 type strain.
  selection: The first study reports independent signs for the combined substrate
    and both single-residue tests within the same panel. The second study distinguishes
    two separate leucine tests.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: Earlier observations in other organisms and independent authentication
      of the cultures
    reason: The comparison covers the selected published bacterial results and both
      species descriptions. Previous reviews retain their original evidence limits.
source:
  git_revision: fca6def870933e839f9487f064b93c981758935c
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: 8c1fc03a792f60ce7cf1cfc8a1c8d2c8b5ca8a1bc6d3067005c745da6b12104f
    role: context
  - path: app/discussions/data.js
    sha256: 7c15fcc8971f7b7917ea579a655ad99f19de923d1371e2af2c404a9d931d026e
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
    sha256: 66e5108a6b09599acbf67bc6a02bc515a4a06b2f32cbf7f8ffc4b210ec915112
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: ba6bb088d87809f93940b822256137fa091d2eea15d017d0cc89ea7246ff8156
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 119e2778ad43c9869a440540f9760b79350e131fd64e34b62a7bae36efa48209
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
    sha256: 815990fd08b1a69a7c8377bae670ba7d9e673149c7cfc8648fb487b055af95dd
    role: context
  - path: pages/category/ecology.html
    sha256: 1e40ad2bc4a755f91d1a346d1a383d85791741a27b9279e5694e784a515f048d
    role: context
  - path: pages/category/environment.html
    sha256: 749a0356d80df90e0c7e094060d304fe8d8d89486fdf5137540f9d212a3ed5ad
    role: context
  - path: pages/category/genomics.html
    sha256: c84f7f300ee4d93e632ef218b8baa8f15a07f448b54e68396ab3e119276afc81
    role: context
  - path: pages/category/metabolism.html
    sha256: 87739354de1740c1bbf1cfe77f9ffe8cd331c107603669c702be1bb56d774a0b
    role: context
  - path: pages/category/morphology.html
    sha256: a37c491e4f6388a06ab06e24057f09515afad831cee4a42d2b072d5c90bcce11
    role: context
  - path: pages/category/observation.html
    sha256: f93beeb321a3016a98e571083d3a82b3b856877b4cc37f176d1c6b9dfec8d10f
    role: context
  - path: pages/category/other.html
    sha256: 25b71117ef22a673936c25b3a4e017ba285bf13dabde94a52bf70ef2af6ad626
    role: context
  - path: pages/category/physiology.html
    sha256: d2e2351c0e06c029d9c8f97adf2b8a144dec95596085750bf703903948587666
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 737d59931ea434ee267e1b58814da0b4fd215b5f3e82c00dd2cfb4c5221d6ff0
    role: context
  - path: pages/category/upper.html
    sha256: 4a883b1e03b65eac0b059f4f91b41f8f314c61e6b4a0cb2503fbfd048dfb9f29
    role: context
  - path: pages/data/traits.json
    sha256: 48cd071998b9053094deb72459875fe6220a05094fefc6c74286da764475b775
    role: context
  - path: pages/graph.html
    sha256: 707ffe9209de310b82123c2582b04935cc372f94a6f35b9da70c1b7932db3699
    role: context
  - path: pages/index.html
    sha256: 9b682f1af4e5557c20e954634535fd10a2da449759922fd493c0dc2b6dbf90c6
    role: context
  - path: pages/map.html
    sha256: 2ad765eb6b912107b5f9acd51694cb9f1e47d9ba988423d5fdf526cbe3b0738e
    role: context
  - path: pages/sequence-map.html
    sha256: eb7ed57d9ffad5e9d8aaa594188d03c54406395b8df97d21a016f9619c95b5d7
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: 4ac5d7644f03ad97de299801cdb392ac85969695c54dcf8bd675632f4e1023c7
    role: context
  - path: pages/umap.html
    sha256: 4cae89d3fb238894dc1c126e06b1788ef7287b7a92d53732d75533004269f3e2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d4ef49c1f5dc0c575da3b850bda733156394d949d0105fad4c5db675312ff884
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6f01a235a4828012586ca48072d5952c1ab18b0e6aa4d5ed6505c22a45d259a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 56d8517a05b8f9506bfeb92312cd9cf2d18f3fcd433ba84d8baef0277a79f03c
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 27ec9bfe36be9ed954e23e7be0dde9340422299e4b7901be1f96df528f5db6d8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1dbff3311662bfe667285ae1457bd66656f436e4667c346d2b979a1caa0003e0
    role: context
  - path: research/alanine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8553671f8e06ac3f89b40adcaa23c579bd49a2d866a8c4b4495470e8a9a1d3fb
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md
    sha256: 081ac47006373c8e4f9693b2e5731f5bc400749ea9aa6fe818a254817e125cb8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
    sha256: 88d7a1a0ab46a538cc731c86e78fcda375705a171e934ccd2de58451bad10f74
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 970b802c11df55b886d9373379566d18e9992f4505cd8c7c5ee2a452cc8aebab
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: ccc1dfbc8ef30e3ef2ae4cb52538a7c3925a5dc5899ce1630b4f1255de686527
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: e5beb3716f47ea66e31adcb3ab21323d42f03725bb443bb874acdb636624d726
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
  - path: research/leucyl_glycine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 8a705a6c75e12c020aeaba5ca66d1b03ff7dbc95f63f440c0ac5aa05373af0ed
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 1d83f6565d72104f4c43bad49c9810198635d65a42ebf907ea3f98af1a9041c6
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-research-2026-12-27.md
    sha256: 6a67ade9128f650869b343ea803116a5ed157b3aa1f89488fee998d18442a5df
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json
    sha256: e85124623b623a9e84637b61fe3460a18deec9eada11a0683bbf09d1bfcf3d50
    role: context
  - path: reviews/structured/20261213T151921Z-leucyl-glycine-arylamidase-protein-gap/review.md
    sha256: db4803e0d7ada51bedd39f01fff4a5f4bafa7a678b7496917480a276d4a544eb
    role: context
  - path: reviews/structured/20261213T151921Z-leucyl-glycine-arylamidase-protein-gap/review.yaml
    sha256: 96db0492cb00b7e8cd5d9d472c0868bdfc11e9e7855394bdaba6db06aa6e5ffa
    role: context
  - path: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.md
    sha256: a561cbba1645b90967497474d7bdb55dbd176146d1e48d437ff991d98e931a92
    role: context
  - path: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
    sha256: a3d1cd48e3c2b76b7997d4beaec5df343324cba8ebd1b45ca79d61388eb15e62
    role: context
  - path: reviews/structured/20261226T201040Z-leugly-source-organisms/review.md
    sha256: 3fcfba00fea92bc45bf27fd23ef31bcaa01411b4c1b5582b1493e03788dace97
    role: context
  - path: reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
    sha256: 9e91df0c13161b862a7d5441ae5805425a743120c662c17ce0bc71d38f3b1613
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
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  target_id: traitmech:000178
  label: leucyl glycine arylamidase activity
  ownership_note: Assess what the leucine and glycine reactions can tell us about
    Leu-Gly reporter turnover and the cleavage route.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000178
  command: just validate-strict data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies the new example.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed validation, round trip, taxon, snippet and discussion
    checks. The direct panel evidence adds one type strain. The question of cleavage
    order remains open.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified four excerpts in two archived XML articles. Compared the header,
    measured signs, shared negative results and species descriptions. Checked which
    section of Table 3 supplies each leucine result.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the added example, the new evidence, the discussion text and the
    citation audit. The graph and protein reports remain unchanged.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 123 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 962 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. The new label and its parent
    genus match the local ontology. The culture codes come from the species description.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Leu-Gly example count changed. Its priority remains
    to build a causal graph.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  locator: Leu-Gly evidence, example and open discussion
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: One bacterial strain provides an example in which neither single-residue
    panel test was positive. The graph question remains open.
  snapshot_sha256: 119e2778ad43c9869a440540f9760b79350e131fd64e34b62a7bae36efa48209
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
  locator: Marine isolate and yeast preparation
  accessed_at: '2026-12-27T02:54:48Z'
  support: context_only
  summary: The earlier assessment describes separate positive test results for the
    marine isolate. The partially purified yeast preparation leaves the route of cleavage
    open.
  snapshot_sha256: 9e91df0c13161b862a7d5441ae5805425a743120c662c17ce0bc71d38f3b1613
- evidence_id: columns
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0251791
  locator: Table 1, strain key, activity section and Leu-Gly row
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: The table places E39 in the first column. Columns 1, 2 and 5 are positive
    and 3 and 4 are negative. The authors mark these enzyme results as their own observations.
  snapshot_sha256: 157b92ee8a462017453c0367deaa553ea740d75dee9185163b5c0671b5daa683
- evidence_id: shared
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0251791
  locator: Table 1, shared reactions and symbol key
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: All strains are negative for the leucine and glycine tests. The authors
    distinguish a negative result from an undetermined one.
  snapshot_sha256: 157b92ee8a462017453c0367deaa553ea740d75dee9185163b5c0671b5daa683
- evidence_id: species
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0251791
  locator: Description of Pseudoprevotella muciniphila sp. nov.
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: The species account confirms all three signs and identifies E39, KCTC 15717
    and JCM 32621 as the same type strain.
  snapshot_sha256: 157b92ee8a462017453c0367deaa553ea740d75dee9185163b5c0671b5daa683
- evidence_id: comparison
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.006017
  locator: Table 3, column spans and panel headings
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: Two columns belong to A. indicium. The Rapid 32A section contains all three
    relevant tests. A later leucine entry belongs to API ZYM. The last strain is positive
    for Leu-Gly but negative for Glu-Glu.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: description
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.006017
  locator: Description of Amygdalobacter indicium sp. nov. and biochemical comparisons
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: The species description includes all three positive reactions. The authors
    report duplicate biochemical testing. The signs give no quantitative comparison
    of the activities.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:2133944 and NCBITaxon:3029272
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: The species labels and respective genera agree with the primary studies.
    The type strain identity is supported by the original paper.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json
  locator: Column checks, registry records and evidence locations
  accessed_at: '2026-12-27T02:54:48Z'
  support: supports
  summary: The inventory links the observations to two archived source files. The
    species description and table in each paper share a source.
  snapshot_sha256: e85124623b623a9e84637b61fe3460a18deec9eada11a0683bbf09d1bfcf3d50
assessments:
- assessment_id: reaction
  area: identity
  topic: Which result supports the record?
  outcome: supported
  summary: The positive Leu-Gly reaction reported for E39 directly supports the phenotype.
    Neither result from a separate single-residue assay supplies that observation.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - columns
  - shared
  - species
  - record
- assessment_id: strain
  area: grounding
  topic: How many positive examples does the new strain add?
  outcome: supported
  summary: The two culture deposits designate the same strain. One species identifier
    and a strain-specific note capture that observation. The evidence does not establish
    the prevalence of the activity within the species.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - species
  - taxonomy
  - record
- assessment_id: prediction
  area: evidence
  topic: Can the two individual tests predict Leu-Gly activity?
  outcome: supported
  summary: The two tests were negative for every strain in the first study, yet the
    Leu-Gly result varied. The discrepancy occurs within one table and does not require
    any comparison of thresholds across laboratories.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - columns
  - shared
  - species
- assessment_id: comparison
  area: consistency
  topic: How do the Amygdalobacter results fit?
  outcome: supported
  summary: All three Rapid 32A readings were positive for both A. indicium strains.
    The API ZYM leucine row is separate. The observations are compatible with multiple
    combinations of substrate responses.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - description
  - comparison
  - prior
- assessment_id: limits
  area: scope
  topic: What do the observed signs measure?
  outcome: supported
  summary: A positive or negative panel reading identifies a response under the conditions
    used. Different substrates can have different sensitivities. The signs cannot
    establish relative rates or a common reporter chemistry across studies.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - columns
  - shared
  - comparison
  - inventory
- assessment_id: mechanism
  area: graph
  topic: Does a negative glycine result exclude sequential cleavage?
  outcome: concern
  summary: The separate test cannot identify an intermediate in the Leu-Gly reaction.
    The article gives no direct link to a particular protein or a measured intact
    Leu-Gly product.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - prior
  - record
  - columns
  - shared
  - inventory
findings:
- finding_id: catalyst
  issue_key: leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The catalyst and cleavage route for the combined substrate remain unresolved
  description: Both signs for Leu-Gly occur with the same pair of negative single-residue
    readings. The strain-level results leave open whether a single cleavage releases
    intact Leu-Gly or successive steps release the reporter.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - prior
  - columns
  - shared
  - comparison
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Review evidence that assigns Leu-Gly arylamide turnover and its products
    to an identified microbial protein.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that the protein and exact substrate belong to the same activity study.
  - Check evidence that distinguishes intact dipeptide release from a sequence of
    cleavage steps.
links:
- research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json
- research/leucyl_glycine_arylamidase_activity-single-residue-research-2026-12-27.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-27T024733Z-codex-75599f.yaml
- reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
limitations:
- These panel signs do not measure rates or calibrate detection thresholds between
  tests or studies. The panels do not identify an intermediate in the Leu-Gly reaction.
- The two culture collection numbers identify one type strain. No species-wide prevalence
  estimate or sequence assignment follows from these comparisons.
- The two studies address bacterial panel results. Neither identifies the products
  in the partially purified yeast preparation or establishes identical reporter chemistry
  across assays.
tags:
- microbiology
- arylamidase
- taxonomy
```
