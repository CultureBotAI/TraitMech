# How do ForB and ForG affect actin at the base of a phagocytic cup?

- Review: 20261228T114229Z-actin-at-the-cup-base
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T11:33:00Z
- Finished UTC: 2026-12-28T11:42:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both formins increase the amount of filamentous actin at the base of a cup. Removing ForB alone lowered the signal while mean uptake remained close to the control. The two new edges keep that local effect separate from overall uptake and from polymerization in vitro.

## Scope And Provenance

Review the two edges into phago_cup_base_actin, the quality they describe and the distinction between local filament content and completion of particle uptake.

Selection: One graph in which the two formins had separate effects on uptake and polymerization. The available loss and restoration comparisons also measured actin in cells.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 56bb1093e3e0de6afac2e7ebea70354defcd7aaa.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000627 | data/traits/physiology/phagocytosis.yaml | maintained | phagocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| initial validation | passed | True | traitmech:000627 | LinkML validated the original record. |
| initial strict | passed | True | traitmech:000627 | Strict validation accepted the original record. |
| initial tests | passed | True | traitmech:000627 | All 348 tests in the initial selection passed. |
| profiles | passed | True | traitmech:000627 | Compared the control, full-length rescue and double mutant traces on both sides of the origin in each panel of Figure S7C. Verified the direction across the central interval. |
| entry checks | passed | True | traitmech:000627 | The five excerpts match the indicated sources. Removing evidence from either new edge caused validation to fail. Graph, snippet, predicate and anchor checks passed on the trial record. |
| corpus validation | passed | True | traitmech:000627 | Strict validation found zero errors in 1,130 records. |
| exact synonyms | passed | True | traitmech:000627 | Checked exact synonyms against the pinned local ontology. The count for the existing predicate increased by two. |
| pathway links | passed | True | traitmech:000627 | Checked 20 links to pathway context. |
| proposed links | passed | True | traitmech:000627 | The dry run proposed no record changes. |
| graph structure | passed | True | traitmech:000627 | All nine structural warnings were on the existing baseline. |
| protein taxa | passed | True | traitmech:000627 | Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs. |
| predicate domains | passed | True | traitmech:000627 | The predicate audit found no domain or range issues. |
| evidence snippets | passed | True | traitmech:000627 | All 611 findings were on the baseline. None was for this record. |
| uniprot | passed | True | traitmech:000627 | The UniProt audit retained the previous report. |
| node grounding | passed | True | traitmech:000627 | The dry run proposed no new identifier. The cup-specific quantity remains a descriptive label. |
| predicate grounding | passed | True | traitmech:000627 | The dry run proposed no changes to predicate grounding. |
| proposals | passed | True | traitmech:000627 | All 616 proposed records passed the citation audit. |
| biolink | passed | True | traitmech:000627 | Biolink coverage was unchanged. |
| pages | passed | True | traitmech:000627 | Checked the updated trait page and verified that only the selected record changed in the export of 1,130 traits. |
| priority | passed | True | traitmech:000627 | Only phagocytosis changed in the priority rows. With seven edges, the graph clears the six-edge threshold for further graph development. |
| discussions | passed | True | traitmech:000627 | The 1,111 exported discussions are unchanged. |
| history | passed | True | traitmech:000627 | The new event and record history passed validation. |
| products | passed | True | traitmech:000627 | The offline mapping check accepted 362 canonical labels, one synonym and one exception. It skipped 122 pairs without an adapter. |
| writers | passed | True | traitmech:000627 | The maintained writer audit completed. The edit used the guarded writer and curation history helper. |
| validation | passed | True | traitmech:000627 | LinkML validated the revised record. |
| dashboard | passed | True | traitmech:000627 | Regenerated the QC dashboard. The latest curation time changed. |
| focused tests | passed | True | traitmech:000627 | All 429 focused tests passed. |
| history recheck | passed | True | traitmech:000627 | History validation passed again after regeneration. |
| strict recheck | passed | True | traitmech:000627 | Strict validation accepted the revised record. |
| canonical | passed | True | traitmech:000627 | The structural check of canonical examples completed. Taxonomic resolution was checked separately. |
| local taxonomy | passed | True | traitmech:000627 | The pinned taxonomy resolved all 1,001 examples. The set of audit findings is unchanged. |
| qc | passed | True | traitmech:000627 | Repository QC passed on the curation commit. The source audit reported two existing warnings about ENIGMA licences. |
| Corpus priority tests | failed | False | traitmech:000627 | 39 tests passed. Two assertions expect no recommendations to combine records. The same assertions fail on the original records. |
| priority comparison | passed | True | traitmech:000627 | Compared all priority rows and rendered dashboards on both revisions. The same 20 pH and salinity recommendations account for both failed assertions. |

## Scientific And Domain Assessments

### What does the new node measure?

identity: supported. Targets: traitmech:000627.

The quantity is local filamentous actin in a phagocytic cup of the amoeba. The plot origin identifies the base. Neither elapsed time nor the fraction of the yeast particle taken up is on that axis.

### Does ForG affect F-actin at the cup base?

graph: supported. Targets: traitmech:000627.

The two loss comparisons agree on direction despite their different numbers of sampled cups. Reintroducing tagged full-length ForG into cells lacking both formins shifted the illustrated signal toward control. Both findings support the edge from phago_forg.

### Does the ForB effect require loss of ForG?

graph: supported. Targets: traitmech:000627.

The ForB single mutant had a lower base signal even with ForG present. The right plot in S7C shows increased signal upon restoration of full-length ForB to cells lacking both proteins. Mean particle uptake showed a different dependence on ForG.

### Which observations are independent?

quantity: supported. Targets: traitmech:000627.

Positions along a single cup are repeated measurements. The selected cups do not represent every cell in the particle assay. Panel S7C depicts the cups in S7B. The separate panels cannot be pooled as independent estimates of rescue.

### Does the labeling discrepancy affect the comparison?

consistency: supported. Targets: traitmech:000627.

The 2016 caption and methods agree on phalloidin and disagree on its fluorescent label. Interpret the within-study comparison only. No absolute signal calibration across studies is justified.

### Which proteins were checked?

grounding: supported. Targets: traitmech:000627.

The two entries support the retained locus references in taxon 44689. A GO term for actin polymerization would describe a process and would misidentify a local amount. The full-length tagged proteins in the rescue study are distinct from the fragments used to measure polymerization. Exact assay-stock sequences remain unverified.

### What would go beyond the evidence?

scope: supported. Targets: traitmech:000627.

Neither fixed-cell staining nor the reappearance of a profile identifies the rate-limiting step in engulfment. The graph correctly omits a causal edge from local actin content to uptake. No observation here identifies a fragment separating from a living donor.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/phagocytosis.yaml; Graph phagocytosis_forg_contribution, node phago_cup_base_actin and the two edges into it | supports | The graph represents the amount of filamentous actin at a specific place as a quality. The protein nodes also have separate edges to polymerization and engulfment. |
| first | DOI:10.1073/pnas.1611024113; Results on actin distribution in semiclosed phagosomes, Figure 7 caption and methods for fluorescence profiles | supports | The authors measured 47% less F-actin at the base in cells without ForG. They resampled each contour to 100 positions. The caption names ATTO488 while the methods name Alexa Fluor 488. |
| first-panel | DOI:10.1073/pnas.1611024113; Figure 7A, first two rows, and 7B, left plot | supports | The ForG loss profile falls below the control around the center of the contour. The green curve is the control in this figure. The caption gives 25 cups per line. |
| second | DOI:10.1073/pnas.2220825120; Results on particle uptake and semiclosed phagosomes, Figure 4 caption and Discussion of ForB | supports | The reductions at the base were about 18% without ForB, about 54% without ForG and nearly 70% without either. Mean particle uptake without ForB alone was 100.3% of control. |
| second-panel | DOI:10.1073/pnas.2220825120; Figure 4A–D, especially the legends and zero position of the three plots in B | supports | The control is black in each graph. From left to right, the control and mutant cup counts are 59 and 46, 78 and 49, and 65 and 49. Panels C and D count cells using different criteria. |
| selection | DOI:10.1073/pnas.2220825120; Supporting information, page 6, F-actin quantification | supports | The authors selected partially closed cups around yeast particles at 50–80% engulfment and resampled each contour to 100 positions. A sample of cup profiles excludes cells that never made a cup. |
| return | DOI:10.1073/pnas.2220825120; Supporting information, page 15, Figure S7B and C and caption | supports | The left plot shows full-length ForG in cells that originally lacked both proteins. The right plot shows full-length ForB and a separate activated variant. The profiles correspond to the cups in B. |
| forg | https://rest.uniprot.org/uniprotkb/Q1ZXK2.json; Q1ZXK2, taxonomy, proteome, sequence length and entry history | supports | The reviewed Formin-G entry for DDB_G0277175 is 1,074 residues long. It has entry version 102 and sequence version 1 for Dictyostelium discoideum. |
| forb | https://rest.uniprot.org/uniprotkb/Q54SP2.json; Q54SP2, taxonomy, proteome, sequence length and entry history | supports | The reviewed Formin-B entry for DDB_G0282297 is 1,126 residues long. It has entry version 124 and sequence version 1 in the same species. |
| trace | research/phagocytosis-cup-base-sources-2026-12-28.json; comparison.restoration and evidence_occurrences | supports | The signal with either full-length protein restored lies between the control and the double mutant across the central interval of the respective plots. Image columns sample a line drawn for one cup. |
| prior | reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.yaml; Assessment of uptake recovery and purified constructs | context_only | The existing review already distinguished mean uptake after restoration from the activity of purified fragments. It left open whether polymerization mediates uptake. |

## Limits And Additional Notes

- Phalloidin fluorescence indicates the amount of filamentous actin at a location. The measurements cannot separate assembly, turnover and redistribution.
- Each profile comparison selects cups that formed. The number of cups does not count independent experiments.
- The ForB and ForG references identify the loci. No new assay stock sequence, raw microscopy or movie was obtained.
- This self-review covers two new edges in a laboratory amoeba. It does not reassess the other taxa or the separate trait of trogocytosis.
- The two papers each contribute multiple files. Figures and supplements from one paper are parts of the same study.
- The offline product check skipped 122 pairs. Two priority assertions failed identically before and after the edit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T114229Z-actin-at-the-cup-base
kind: record
repository: CultureBotAI/TraitMech
title: How do ForB and ForG affect actin at the base of a phagocytic cup?
started_at: '2026-12-28T11:33:00Z'
finished_at: '2026-12-28T11:42:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator who added the two edges checked the original figures,
    the methods and the resulting graph against the committed record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Both formins increase the amount of filamentous actin at the base of a cup.
  Removing ForB alone lowered the signal while mean uptake remained close to the control.
  The two new edges keep that local effect separate from overall uptake and from polymerization
  in vitro.
scope:
  description: Review the two edges into phago_cup_base_actin, the quality they describe
    and the distinction between local filament content and completion of particle
    uptake.
  selection: One graph in which the two formins had separate effects on uptake and
    polymerization. The available loss and restoration comparisons also measured actin
    in cells.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000627
  exclusions:
  - target: Other taxa and feeding modes
    reason: The cited formin interventions concern yeast particle uptake in laboratory
      Dictyostelium discoideum.
source:
  git_revision: 56bb1093e3e0de6afac2e7ebea70354defcd7aaa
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
  - path: app/dashboard/priority.html
    sha256: 4912206cc4c6431000249457260525a6076fde171d48ea4d13418f51c209b901
    role: context
  - path: app/dashboard/priority.json
    sha256: df4a33f2e43ba8154cccc6ba6ed0133a54ae8de7edaad8c10fe11f468ef17f42
    role: context
  - path: app/discussions/data.js
    sha256: 8656be6fce1d02c625f64e6b685f0a71bb02f69f4b752b20bec3911855835485
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/trait_priority.yaml
    sha256: ec041710b63331902ac2730fe2b0d8d2b2d28626933b56fe8441407b26b218d0
    role: context
  - path: dashboard/index.html
    sha256: 3939e7bb3faa112a9e4c8c78a31befa7550afbad36d6bf809901851f724b2c18
    role: context
  - path: data/traits/physiology/endocytosis.yaml
    sha256: 6a39b1a6b99cb73f43020ff7e56b287d4bd420da87dad57ddd956a46627346a0
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: eb637867d659edc30da9253dbe2a43e62d1c0f90b3dc53931559306cce7c0616
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: 000f45b918ba3fabcb4085f6051c18a8809e6cb75fd19ed4d750323494612169
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 172b6dde14f39ca69840792acd44b9691ab0a66b1e52a90eb026b010fa0f4399
    role: target
  - path: data/traits/physiology/phagotrophy.yaml
    sha256: 18e485fd9bbadfd4331ae729ca7506b4e87f5bbbce1ca1e3376605616a54831a
    role: context
  - path: data/traits/physiology/trogocytosis.yaml
    sha256: 976a10f02a3c1d3b2bcd9870b3539466e370ae3350ad2f5e137c57d4fba3fa8c
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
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
  - path: history/records/phagocytosis/2026-10-05T204236Z-codex-dd00de.yaml
    sha256: 75d4ebda422efccc8298291474930f4e8ae1775c420a887fbcce8f97ecb13f19
    role: context
  - path: history/records/phagocytosis/2026-10-06T065052Z-codex-525d28.yaml
    sha256: 568d5e87eb6eb174e59e26ae808bd335e936637bb98bf42a39b57ff564235096
    role: context
  - path: history/records/phagocytosis/2026-12-14T094828Z-codex-76c9d8.yaml
    sha256: bcde4ac3af583c62b038c95cc26461727f933217f70d38c12dc88e74fe437ee2
    role: context
  - path: history/records/phagocytosis/2026-12-27T181323Z-codex-be2613.yaml
    sha256: 6d1dde0b2470ab47516e83d4e6ad874bed67036c21c7e4e879fa9cecce239d1b
    role: context
  - path: history/records/phagocytosis/2026-12-28T113538Z-codex-adf30f.yaml
    sha256: 19a46818a71e6933769aaba6752237cc796698891423ef0a624214cbc34d11cb
    role: context
  - path: history/records/trogocytosis/2026-10-06T031704Z-codex-65c8f7.yaml
    sha256: cbe4162a395af6c15c58065abc0eea5581fef3d962e187e311646a10f89f8559
    role: context
  - path: history/records/trogocytosis/2026-12-27T193702Z-codex-86392a.yaml
    sha256: a924250a02525648e5b396f90bdd1d9c24d2c33049c20703cef41d231e954a74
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
    sha256: 84e73773164127262edb6c4d27fef1e97b1aa04fe55f6b00d1b26c95d8b4f7a1
    role: context
  - path: pages/category/ecology.html
    sha256: eaa977ace4ce8fa32a66c29ae0f21dac12d8014c4e1945adfa378c0a009b3144
    role: context
  - path: pages/category/environment.html
    sha256: 8c1da581084c14b8d64017b0ec0c9cc3d5754bc66e458167a7a3dbab14093161
    role: context
  - path: pages/category/genomics.html
    sha256: 8311260eed2bea3267db78d6193586f6086463eadf5984cc3ad2014e83da8018
    role: context
  - path: pages/category/metabolism.html
    sha256: 64a634bbedd601cfe510af359531e246ea34bc3ceaacd3f3ca5cbd2629e3cdae
    role: context
  - path: pages/category/morphology.html
    sha256: c60a272f4431245a18ab22cdc759f1a7d5c1b07dbb8a2d869f64555f3ac01f3d
    role: context
  - path: pages/category/observation.html
    sha256: 7c99368ec323099b136f06d70ea5b41b57bf0e743bbe06a14319f5b3cec1ed4f
    role: context
  - path: pages/category/other.html
    sha256: 74268107da000e76a72296cbd6a523042332e2b0e3a24ec06e7c6585e598d0fd
    role: context
  - path: pages/category/physiology.html
    sha256: 60ab5100d26a81b01e464e1fdbd37d638049295b80ce295284d5dba3abfeedb8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 410f74070e314da96baeb1320470a91b2795d1160c7cdf8de28d67ee59571704
    role: context
  - path: pages/category/upper.html
    sha256: ca0322412e5d51a8a0a47d5268b07b7c07110bd5fd96455ddcc65eb3ab570975
    role: context
  - path: pages/data/traits.json
    sha256: 9aa3594b7c4cf8e3d16c4264f592b96eb84953a7631f0684524ce35d79243ed4
    role: context
  - path: pages/graph.html
    sha256: 1304e9b355b319ec6883355297a8240991759b7f708f3856604505f324c47032
    role: context
  - path: pages/index.html
    sha256: 934ff6ce8861384413184659ed0afba7578979bfda9d5f666a1150a60dc8e165
    role: context
  - path: pages/map.html
    sha256: 05eec5de08485d14d46e1dfa612f1cdd895ed694b8786c78762242117ab64a77
    role: context
  - path: pages/sequence-map.html
    sha256: 51df3918cd68fe651f93d7282f646089a2d2d073c2ed78afcd6f5c3b0a89a995
    role: context
  - path: pages/traits/physiology/phagocytosis.html
    sha256: 120ecfaa82dbbd939c460d9d087f230ee0793267d5d1ea6e7b368342979f7356
    role: context
  - path: pages/umap.html
    sha256: 02c4d1baa4b990df1ffa1637970aecb172643f1f94679c0830874a1b504e2416
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2dd1839025d6c7d65aa1604f5a0bb4c1fa8f10b8925220df797fb4fdf1f78d03
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8565cf1b7a62a6a36c367254f232af96d1885bc1ef821da08dfc42e7270f8879
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: efd1971da6e34d7af576ba367ebc3fcbacfb24428a133fdb10fe891ffcbba008
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 59ba8e288ada26ad52e48331f1568c1dc2cfd9a0f13a983570141c3805d7841f
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/endocytosis-causal-sources-2026-12-14.json
    sha256: 01e7d778ffed9e33642dce2e80546058934d1b67454e5f4ee57a6df14a5d2934
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/myzocytosis-conduit-sources-2026-12-27.json
    sha256: 4ee2c7913137ab06f05dd7d82091f269c89fbfaa45ebfca21a438116ef9d1bb9
    role: context
  - path: research/phagocytosis-causal-research-2026-12-14.md
    sha256: c9bb340722b91189879526ed9e2cf77a3ac93c31a32ad998d4458a68bd1bea92
    role: context
  - path: research/phagocytosis-causal-sources-2026-12-14.json
    sha256: ed3a1d7fed73fe99ec14364e4c46d056d4abad8cf2cc00811b2d1a16acd060e6
    role: context
  - path: research/phagocytosis-cup-base-research-2026-12-28.md
    sha256: 3f869cbd9d18dcdcae51e7af05557da4fb69b754d0f1921edd206712d247f73c
    role: context
  - path: research/phagocytosis-cup-base-sources-2026-12-28.json
    sha256: aee86275c9db6664ffa1cd4a8530eb91dc7cb0298349e837b77dbbb55db5ddc6
    role: context
  - path: research/phagocytosis-formins-research-2026-12-27.md
    sha256: 161069c390ed432bf81aadeb948148e78c4b9f46503473eb97affa060ec0caa2
    role: context
  - path: research/phagocytosis-formins-sources-2026-12-27.json
    sha256: 2f882ae8b20e01181153aebab3e81b0fb61c1ad165bdfa96e6399d5eb11c102f
    role: context
  - path: research/trogocytosis-mechanism-assessment-2026-12-17.json
    sha256: 651f762b0e539dfb26272f45631138187686a913e8629f7f24f0d2259cf4e842
    role: context
  - path: research/trogocytosis-mechanism-assessment-2026-12-17.md
    sha256: 353050f42897d83e0d6387e7956c2173374e2b27c1607fb7b325170af8901507
    role: context
  - path: research/trogocytosis-partial-research-2026-12-27.md
    sha256: b3a14f1ca7f0418238b9a06f09ddff795aca01af2523cbe71d3b07b523a3c45d
    role: context
  - path: research/trogocytosis-partial-sources-2026-12-27.json
    sha256: a00dbfb70b0017dd95495cba8f40b86479be4d3ec4b0ceced5e16df821260791
    role: context
  - path: reviews/structured/20261214T074642Z-endocytosis-sla2-pip2-uptake/review.yaml
    sha256: 150d41bc13ca1c1732e31fd43d0078f2ef4f3acb4778be6716859b58bab37807
    role: context
  - path: reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
    sha256: 9a97aa1b6f4e06b2c1fcf14c62ea2d8972ae2674d0bf8fa2a3a17f3640c91099
    role: context
  - path: reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.md
    sha256: 0af4c20cfae87bea047121975a5e1dc368e988cdfe53779e4158176aa9047927
    role: context
  - path: reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.yaml
    sha256: 64938616b83f5a00161b44aa1e7e09d1bc4e3c4c2110eaa8286fc61155ad438d
    role: context
  - path: reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.md
    sha256: e67041425b89796b35cb19b0edd833688f4fc912a96d4cca2258a193544efcbc
    role: context
  - path: reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.yaml
    sha256: 6837744fd68b1df7bb8481f25b89daace56935c29f24dc32591e9f6bfb502814
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_phagocytosis_trait.py
    sha256: 33c234f98be3a1c73cf2aaf217fafd1156ff12cb9811dc6965333ccfe8096701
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
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_endocytosis_trait.py
    sha256: 1c083f2998be3e08dc616eaca40c9ae94eff81c4ea1b547015e5e1dec941383f
    role: context
  - path: tests/test_add_macropinocytosis_trait.py
    sha256: 8b8983b1f90bddbf1d22dad36ec2d0f1f423c3cc9ddf0d5080fb7bab68f09b4e
    role: context
  - path: tests/test_add_phagocytosis_trait.py
    sha256: f733765f53d23dd93462e274f534e907dab9342ea26f49660c8b9683da575895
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
  target_id: traitmech:000627
  path: data/traits/physiology/phagocytosis.yaml
  label: phagocytosis
  ownership_note: Check the effect of each formin on filamentous actin at the base
    of a phagocytic cup. Compare microscopy of partially engulfed yeast with measurements
    of uptake and with biochemical activity.
checks:
- check_id: initial-validation
  name: initial validation
  status: passed
  required: true
  summary: LinkML validated the original record.
  target_ids:
  - traitmech:000627
  command: just validate data/traits/physiology/phagocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-strict
  name: initial strict
  status: passed
  required: true
  summary: Strict validation accepted the original record.
  target_ids:
  - traitmech:000627
  command: just validate-strict data/traits/physiology/phagocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-tests
  name: initial tests
  status: passed
  required: true
  summary: All 348 tests in the initial selection passed.
  target_ids:
  - traitmech:000627
  command: uv run --offline pytest -q --tb=short tests/test_validate_strict.py tests/test_audit_uniprot_grounding.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_predicate_domains.py
    tests/test_audit_discussion_anchors.py tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py
    tests/test_audit_causal_graphs.py tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py
    tests/test_audit_canonical_examples.py tests/test_write_validated_round_trip.py
    tests/test_curation_event.py tests/test_add_phagocytosis_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: profiles
  name: profiles
  status: passed
  required: true
  summary: Compared the control, full-length rescue and double mutant traces on both
    sides of the origin in each panel of Figure S7C. Verified the direction across
    the central interval.
  target_ids:
  - traitmech:000627
  command: python "$REVIEW_WORK/profile.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: entry-checks
  name: entry checks
  status: passed
  required: true
  summary: The five excerpts match the indicated sources. Removing evidence from either
    new edge caused validation to fail. Graph, snippet, predicate and anchor checks
    passed on the trial record.
  target_ids:
  - traitmech:000627
  command: python "$REVIEW_WORK/curate.py" test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: corpus-validation
  name: corpus validation
  status: passed
  required: true
  summary: Strict validation found zero errors in 1,130 records.
  target_ids:
  - traitmech:000627
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: exact-synonyms
  name: exact synonyms
  status: passed
  required: true
  summary: Checked exact synonyms against the pinned local ontology. The count for
    the existing predicate increased by two.
  target_ids:
  - traitmech:000627
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: pathway-links
  name: pathway links
  status: passed
  required: true
  summary: Checked 20 links to pathway context.
  target_ids:
  - traitmech:000627
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: proposed-links
  name: proposed links
  status: passed
  required: true
  summary: The dry run proposed no record changes.
  target_ids:
  - traitmech:000627
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: graph-structure
  name: graph structure
  status: passed
  required: true
  summary: All nine structural warnings were on the existing baseline.
  target_ids:
  - traitmech:000627
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-taxa
  name: protein taxa
  status: passed
  required: true
  summary: Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical
    mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs.
  target_ids:
  - traitmech:000627
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-domains
  name: predicate domains
  status: passed
  required: true
  summary: The predicate audit found no domain or range issues.
  target_ids:
  - traitmech:000627
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: evidence-snippets
  name: evidence snippets
  status: passed
  required: true
  summary: All 611 findings were on the baseline. None was for this record.
  target_ids:
  - traitmech:000627
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: uniprot
  name: uniprot
  status: passed
  required: true
  summary: The UniProt audit retained the previous report.
  target_ids:
  - traitmech:000627
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: node-grounding
  name: node grounding
  status: passed
  required: true
  summary: The dry run proposed no new identifier. The cup-specific quantity remains
    a descriptive label.
  target_ids:
  - traitmech:000627
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-grounding
  name: predicate grounding
  status: passed
  required: true
  summary: The dry run proposed no changes to predicate grounding.
  target_ids:
  - traitmech:000627
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: proposals
  name: proposals
  status: passed
  required: true
  summary: All 616 proposed records passed the citation audit.
  target_ids:
  - traitmech:000627
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: biolink
  name: biolink
  status: passed
  required: true
  summary: Biolink coverage was unchanged.
  target_ids:
  - traitmech:000627
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: pages
  name: pages
  status: passed
  required: true
  summary: Checked the updated trait page and verified that only the selected record
    changed in the export of 1,130 traits.
  target_ids:
  - traitmech:000627
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: priority
  name: priority
  status: passed
  required: true
  summary: Only phagocytosis changed in the priority rows. With seven edges, the graph
    clears the six-edge threshold for further graph development.
  target_ids:
  - traitmech:000627
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: discussions
  name: discussions
  status: passed
  required: true
  summary: The 1,111 exported discussions are unchanged.
  target_ids:
  - traitmech:000627
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: history
  status: passed
  required: true
  summary: The new event and record history passed validation.
  target_ids:
  - traitmech:000627
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The offline mapping check accepted 362 canonical labels, one synonym and
    one exception. It skipped 122 pairs without an adapter.
  target_ids:
  - traitmech:000627
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: writers
  name: writers
  status: passed
  required: true
  summary: The maintained writer audit completed. The edit used the guarded writer
    and curation history helper.
  target_ids:
  - traitmech:000627
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: validation
  name: validation
  status: passed
  required: true
  summary: LinkML validated the revised record.
  target_ids:
  - traitmech:000627
  command: just validate data/traits/physiology/phagocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: dashboard
  name: dashboard
  status: passed
  required: true
  summary: Regenerated the QC dashboard. The latest curation time changed.
  target_ids:
  - traitmech:000627
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 429 focused tests passed.
  target_ids:
  - traitmech:000627
  command: uv run --offline pytest -q --tb=short tests/test_add_phagocytosis_trait.py
    tests/test_curation_event.py tests/test_new_history_record.py tests/test_validate_history_links.py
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
  summary: History validation passed again after regeneration.
  target_ids:
  - traitmech:000627
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Strict validation accepted the revised record.
  target_ids:
  - traitmech:000627
  command: just validate-strict data/traits/physiology/phagocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical
  name: canonical
  status: passed
  required: true
  summary: The structural check of canonical examples completed. Taxonomic resolution
    was checked separately.
  target_ids:
  - traitmech:000627
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The pinned taxonomy resolved all 1,001 examples. The set of audit findings
    is unchanged.
  target_ids:
  - traitmech:000627
  command: python "$REVIEW_WORK/taxonomy.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Repository QC passed on the curation commit. The source audit reported
    two existing warnings about ENIGMA licences.
  target_ids:
  - traitmech:000627
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. Two assertions expect no recommendations to combine records.
    The same assertions fail on the original records.
  target_ids:
  - traitmech:000627
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-comparison
  name: priority comparison
  status: passed
  required: true
  summary: Compared all priority rows and rendered dashboards on both revisions. The
    same 20 pH and salinity recommendations account for both failed assertions.
  target_ids:
  - traitmech:000627
  command: python "$REVIEW_WORK/priority_comparison.py" --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/phagocytosis.yaml
  locator: Graph phagocytosis_forg_contribution, node phago_cup_base_actin and the
    two edges into it
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The graph represents the amount of filamentous actin at a specific place
    as a quality. The protein nodes also have separate edges to polymerization and
    engulfment.
  snapshot_sha256: 172b6dde14f39ca69840792acd44b9691ab0a66b1e52a90eb026b010fa0f4399
- evidence_id: first
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Results on actin distribution in semiclosed phagosomes, Figure 7 caption
    and methods for fluorescence profiles
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The authors measured 47% less F-actin at the base in cells without ForG.
    They resampled each contour to 100 positions. The caption names ATTO488 while
    the methods name Alexa Fluor 488.
  snapshot_sha256: 19e84337dcc9dc9815b085067111f6842159d381b8902651b54d5fe9f9bb11b8
- evidence_id: first-panel
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Figure 7A, first two rows, and 7B, left plot
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The ForG loss profile falls below the control around the center of the
    contour. The green curve is the control in this figure. The caption gives 25 cups
    per line.
  snapshot_sha256: 0d3011f759cb0c0d58d04325746524c05d7999365f1324bad0cc27619d784bbc
- evidence_id: second
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Results on particle uptake and semiclosed phagosomes, Figure 4 caption
    and Discussion of ForB
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The reductions at the base were about 18% without ForB, about 54% without
    ForG and nearly 70% without either. Mean particle uptake without ForB alone was
    100.3% of control.
  snapshot_sha256: 976f4088485ee490e615cb5bdc54e382338b9a7b2da39e7c0253bc4bd303d8ed
- evidence_id: second-panel
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Figure 4A–D, especially the legends and zero position of the three plots
    in B
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The control is black in each graph. From left to right, the control and
    mutant cup counts are 59 and 46, 78 and 49, and 65 and 49. Panels C and D count
    cells using different criteria.
  snapshot_sha256: f9d62320f118f2b552d53e6de00153660ee7357db26130da09765591c87d3137
- evidence_id: selection
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Supporting information, page 6, F-actin quantification
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The authors selected partially closed cups around yeast particles at 50–80%
    engulfment and resampled each contour to 100 positions. A sample of cup profiles
    excludes cells that never made a cup.
  snapshot_sha256: 5270e749647194feb0dc1237bf6ccd4d4779e1a788d6cb698390fa285efb22b2
- evidence_id: return
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Supporting information, page 15, Figure S7B and C and caption
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The left plot shows full-length ForG in cells that originally lacked both
    proteins. The right plot shows full-length ForB and a separate activated variant.
    The profiles correspond to the cups in B.
  snapshot_sha256: 5270e749647194feb0dc1237bf6ccd4d4779e1a788d6cb698390fa285efb22b2
- evidence_id: forg
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q1ZXK2.json
  locator: Q1ZXK2, taxonomy, proteome, sequence length and entry history
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The reviewed Formin-G entry for DDB_G0277175 is 1,074 residues long. It
    has entry version 102 and sequence version 1 for Dictyostelium discoideum.
  snapshot_sha256: 672d7c5f9965f45180d66af64d869b8b789ea72f24d5a687c51ebe8f7d20cf99
- evidence_id: forb
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q54SP2.json
  locator: Q54SP2, taxonomy, proteome, sequence length and entry history
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The reviewed Formin-B entry for DDB_G0282297 is 1,126 residues long. It
    has entry version 124 and sequence version 1 in the same species.
  snapshot_sha256: 57ac3d7f50390472a4f056b5448da90c0175b9e8c5e9cb5d840eb246c24a4c3b
- evidence_id: trace
  kind: record_content
  reference: research/phagocytosis-cup-base-sources-2026-12-28.json
  locator: comparison.restoration and evidence_occurrences
  accessed_at: '2026-12-28T11:42:29Z'
  support: supports
  summary: The signal with either full-length protein restored lies between the control
    and the double mutant across the central interval of the respective plots. Image
    columns sample a line drawn for one cup.
  snapshot_sha256: aee86275c9db6664ffa1cd4a8530eb91dc7cb0298349e837b77dbbb55db5ddc6
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.yaml
  locator: Assessment of uptake recovery and purified constructs
  accessed_at: '2026-12-28T11:42:29Z'
  support: context_only
  summary: The existing review already distinguished mean uptake after restoration
    from the activity of purified fragments. It left open whether polymerization mediates
    uptake.
  snapshot_sha256: 6837744fd68b1df7bb8481f25b89daace56935c29f24dc32591e9f6bfb502814
assessments:
- assessment_id: endpoint
  area: identity
  topic: What does the new node measure?
  outcome: supported
  summary: The quantity is local filamentous actin in a phagocytic cup of the amoeba.
    The plot origin identifies the base. Neither elapsed time nor the fraction of
    the yeast particle taken up is on that axis.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - record
  - first-panel
  - second-panel
  - selection
- assessment_id: forg-effect
  area: graph
  topic: Does ForG affect F-actin at the cup base?
  outcome: supported
  summary: The two loss comparisons agree on direction despite their different numbers
    of sampled cups. Reintroducing tagged full-length ForG into cells lacking both
    formins shifted the illustrated signal toward control. Both findings support the
    edge from phago_forg.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - first
  - first-panel
  - second
  - second-panel
  - return
  - trace
- assessment_id: forb-effect
  area: graph
  topic: Does the ForB effect require loss of ForG?
  outcome: supported
  summary: The ForB single mutant had a lower base signal even with ForG present.
    The right plot in S7C shows increased signal upon restoration of full-length ForB
    to cells lacking both proteins. Mean particle uptake showed a different dependence
    on ForG.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - second
  - second-panel
  - return
  - trace
  - prior
- assessment_id: denominator
  area: quantity
  topic: Which observations are independent?
  outcome: supported
  summary: Positions along a single cup are repeated measurements. The selected cups
    do not represent every cell in the particle assay. Panel S7C depicts the cups
    in S7B. The separate panels cannot be pooled as independent estimates of rescue.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - first
  - second-panel
  - selection
  - return
  - trace
- assessment_id: labels
  area: consistency
  topic: Does the labeling discrepancy affect the comparison?
  outcome: supported
  summary: The 2016 caption and methods agree on phalloidin and disagree on its fluorescent
    label. Interpret the within-study comparison only. No absolute signal calibration
    across studies is justified.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - first
  - first-panel
  - second-panel
- assessment_id: loci
  area: grounding
  topic: Which proteins were checked?
  outcome: supported
  summary: The two entries support the retained locus references in taxon 44689. A
    GO term for actin polymerization would describe a process and would misidentify
    a local amount. The full-length tagged proteins in the rescue study are distinct
    from the fragments used to measure polymerization. Exact assay-stock sequences
    remain unverified.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - forb
  - forg
  - record
  - return
  - prior
- assessment_id: mediation
  area: scope
  topic: What would go beyond the evidence?
  outcome: supported
  summary: Neither fixed-cell staining nor the reappearance of a profile identifies
    the rate-limiting step in engulfment. The graph correctly omits a causal edge
    from local actin content to uptake. No observation here identifies a fragment
    separating from a living donor.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - record
  - selection
  - second
  - return
  - prior
findings: []
actions: []
links:
- research/phagocytosis-cup-base-sources-2026-12-28.json
- research/phagocytosis-cup-base-research-2026-12-28.md
- research/phagocytosis-formins-sources-2026-12-27.json
- reviews/structured/20261227T182014Z-phagocytic-cup-formins/review.yaml
limitations:
- Phalloidin fluorescence indicates the amount of filamentous actin at a location.
  The measurements cannot separate assembly, turnover and redistribution.
- Each profile comparison selects cups that formed. The number of cups does not count
  independent experiments.
- The ForB and ForG references identify the loci. No new assay stock sequence, raw
  microscopy or movie was obtained.
- This self-review covers two new edges in a laboratory amoeba. It does not reassess
  the other taxa or the separate trait of trogocytosis.
- The two papers each contribute multiple files. Figures and supplements from one
  paper are parts of the same study.
- The offline product check skipped 122 pairs. Two priority assertions failed identically
  before and after the edit.
tags:
- microbiology
- phagocytosis
- actin
```
