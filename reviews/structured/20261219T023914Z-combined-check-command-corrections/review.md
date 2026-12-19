# Corrected verification commands for 51 trait reviews

- Review: 20261219T023914Z-combined-check-command-corrections
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T02:32:22Z
- Finished UTC: 2026-12-19T02:39:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

Thirty-six reviews named a subgroup after its candidate checks had been combined with others. All 51 reviews omitted the entry points used for the product and committed input checks. This correction identifies the commands for each group. It leaves the evidence and scientific verdicts unchanged.

## Scope And Provenance

Command descriptions in the linked review files.

Selection: Nine groups with the same omission in the recorded verification commands. Each target identifier names the trait whose review is being corrected.
Coverage: full; 51 reviewed / 51 in the declared population.
Source: git_commit at Git base 28e14d579a7bdb962299ddb52c23a3cb9e4f6eda.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1003027 | reviews/structured/20261218T121749Z-pink-color-and-the-am1-pigment/review.yaml # checks | source | pink pigmented |
| METPO:1003031 | reviews/structured/20261218T121753Z-am1-carotenoid-product-and-precursors/review.yaml # checks | source | carotenoid pigmentation |
| METPO:1003029 | reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml # checks | source | white pigmented |
| METPO:1003024 | reviews/structured/20261218T121802Z-cream-colonies-of-seongchinamella-unica/review.yaml # checks | source | cream pigmented |
| METPO:1003030 | reviews/structured/20261218T121806Z-yellow-phycomyces-and-beta-carotene/review.yaml # checks | source | yellow pigmented |
| METPO:1003028 | reviews/structured/20261218T121811Z-red-phycomyces-and-lycopene/review.yaml # checks | source | red pigmented |
| METPO:1003026 | reviews/structured/20261218T121815Z-orange-neurospora-and-neurosporaxanthin/review.yaml # checks | source | orange pigmented |
| METPO:1003021 | reviews/structured/20261218T121820Z-flexirubins-and-yeast-carotenoids/review.yaml # checks | source | pigmentation |
| METPO:1003022 | reviews/structured/20261218T121824Z-black-neurospora-ascospores/review.yaml # checks | source | black pigmented |
| METPO:1003023 | reviews/structured/20261218T121829Z-fucoxanthin-and-brown-diatoms/review.yaml # checks | source | brown pigmented |
| METPO:1003025 | reviews/structured/20261218T121835Z-green-chlamydomonas-in-darkness/review.yaml # checks | source | green pigmented |
| METPO:1000666 | reviews/structured/20261218T134022Z-geometry-and-wall-growth/review.yaml # checks | source | cell shape |
| METPO:1000681 | reviews/structured/20261218T134026Z-sidewall-geometry-and-elongation/review.yaml # checks | source | rod shaped |
| METPO:1000667 | reviews/structured/20261218T134029Z-sidewall-and-polar-rounding/review.yaml # checks | source | bacillus shaped |
| METPO:1000670 | reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml # checks | source | curved shaped |
| METPO:1000686 | reviews/structured/20261218T134037Z-vibrioid-outline-of-caulobacter/review.yaml # checks | source | vibrio shaped |
| METPO:1000674 | reviews/structured/20261218T134040Z-extension-of-a-filament-at-one-pole/review.yaml # checks | source | filament shaped |
| METPO:1000687 | reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml # checks | source | branched shaped |
| traitmech:000074 | reviews/structured/20261218T134048Z-growth-of-a-vegetative-network/review.yaml # checks | source | mycelial growth |
| METPO:1000676 | reviews/structured/20261218T155054Z-helical-cell-body-in-caulobacter/review.yaml # checks | source | helical shaped |
| METPO:1000684 | reviews/structured/20261218T155058Z-spiral-shape-of-a-single-cell/review.yaml # checks | source | spiral shaped |
| METPO:1000671 | reviews/structured/20261218T165438Z-paired-cocci-after-splitting-of-the-older-wall/review.yaml # checks | source | diplococcus shaped |
| traitmech:000119 | reviews/structured/20261218T165442Z-four-connected-cocci-in-deinococcus/review.yaml # checks | source | tetrad arrangement |
| traitmech:000117 | reviews/structured/20261218T165446Z-separation-of-lactococcal-daughters/review.yaml # checks | source | streptococcus arrangement |
| traitmech:000040 | reviews/structured/20261218T182149Z-host-transport-and-arbuscule-persistence/review.yaml # checks | source | symbiosis |
| traitmech:000041 | reviews/structured/20261218T182155Z-reciprocal-benefits-in-alfalfa-nodules/review.yaml # checks | source | mutualism |
| traitmech:000045 | reviews/structured/20261218T182200Z-residence-in-nodule-cells-and-ciliates/review.yaml # checks | source | endosymbiosis |
| METPO:1000731 | reviews/structured/20261218T200357Z-scarce-nutrients-and-recovery-in-marine-bacteria/review.yaml # checks | source | nutrient adaptation |
| METPO:1000654 | reviews/structured/20261218T200403Z-binding-and-uptake-of-dilute-solutes/review.yaml # checks | source | oligotrophic |
| METPO:1000642 | reviews/structured/20261218T200410Z-growth-rate-and-recovery-in-a-marine-copiotroph/review.yaml # checks | source | copiotrophic |
| METPO:1000631 | reviews/structured/20261218T200417Z-carbon-flux-and-hydrogen-oxidation/review.yaml # checks | source | trophic type |
| traitmech:000099 | reviews/structured/20261218T213508Z-marine-genome-streamlining-and-nutrient-dependence/review.yaml # checks | source | genome streamlining |
| traitmech:000098 | reviews/structured/20261218T213513Z-nuclear-genome-length-and-microbial-community-means/review.yaml # checks | source | genome size |
| traitmech:000100 | reviews/structured/20261218T213517Z-chromosome-copies-and-replication-in-polyploid-microbes/review.yaml # checks | source | ploidy |
| traitmech:000101 | reviews/structured/20261218T213522Z-rrna-operons-transcription-and-ribosome-content/review.yaml # checks | source | rRNA operon copy number |
| METPO:1000679 | reviews/structured/20261218T231255Z-coexisting-cell-shapes-in-haloferax/review.yaml # checks | source | pleomorphic shaped |
| METPO:1000691 | reviews/structured/20261218T231300Z-irregular-plate-outlines-and-polar-extensions/review.yaml # checks | source | irregular shaped |
| METPO:1000690 | reviews/structured/20261218T231306Z-fusiform-diatom-outline-and-receptor-evidence/review.yaml # checks | source | fusiform shaped |
| METPO:1000692 | reviews/structured/20261218T231311Z-spindle-outline-and-diatom-cell-forms/review.yaml # checks | source | spindle shaped |
| METPO:1000685 | reviews/structured/20261218T231316Z-lobed-desmids-and-six-pointed-stella/review.yaml # checks | source | star shaped |
| METPO:1000675 | reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml # checks | source | flask shaped |
| METPO:1000680 | reviews/structured/20261218T231331Z-ring-outlines-in-rhodocyclus-and-spirosoma/review.yaml # checks | source | ring shaped |
| METPO:1000668 | reviews/structured/20261218T231339Z-coccoid-cells-and-relative-axis-growth/review.yaml # checks | source | coccus shaped |
| METPO:1000683 | reviews/structured/20261218T231344Z-spherical-fission-yeast-cells-and-growth-polarity/review.yaml # checks | source | sphere shaped |
| METPO:1000688 | reviews/structured/20261218T231350Z-coccobacilli-and-the-dimensions-of-short-rods/review.yaml # checks | source | coccobacillus shaped |
| METPO:1000672 | reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml # checks | source | dumbbell shaped |
| traitmech:000001 | reviews/structured/20261219T013957Z-piezophilic-growth-preference/review.yaml # checks | source | piezophilic |
| traitmech:000003 | reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml # checks | source | piezotolerant |
| traitmech:000004 | reviews/structured/20261219T014007Z-pressure-at-the-growth-rate-maximum/review.yaml # checks | source | pressure optimum |
| traitmech:000005 | reviews/structured/20261219T014013Z-pressure-limits-for-growth-of-one-strain/review.yaml # checks | source | pressure range |
| traitmech:000006 | reviews/structured/20261219T014017Z-pressure-breadth-from-two-growth-limits/review.yaml # checks | source | pressure delta |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Verify prior review commands and input hashes | passed | True | METPO:1003027, METPO:1003031, METPO:1003029, METPO:1003024, METPO:1003030, METPO:1003028, METPO:1003026, METPO:1003021, METPO:1003022, METPO:1003023, METPO:1003025, METPO:1000666, METPO:1000681, METPO:1000667, METPO:1000670, METPO:1000686, METPO:1000674, METPO:1000687, traitmech:000074, METPO:1000676, METPO:1000684, METPO:1000671, traitmech:000119, traitmech:000117, traitmech:000040, traitmech:000041, traitmech:000045, METPO:1000731, METPO:1000654, METPO:1000642, METPO:1000631, traitmech:000099, traitmech:000098, traitmech:000100, traitmech:000101, METPO:1000679, METPO:1000691, METPO:1000690, METPO:1000692, METPO:1000685, METPO:1000675, METPO:1000680, METPO:1000668, METPO:1000683, METPO:1000688, METPO:1000672, traitmech:000001, traitmech:000003, traitmech:000004, traitmech:000005, traitmech:000006 | Confirmed the mapping to nine combined checks and compared the immutable reviews and their source inputs with the corresponding Git revisions. |

## Scientific And Domain Assessments

### Pigments and colony colors

provenance: supported. Targets: METPO:1003027, METPO:1003031, METPO:1003029, METPO:1003024, METPO:1003030, METPO:1003028, METPO:1003026, METPO:1003021, METPO:1003022, METPO:1003023, METPO:1003025.

The combined candidate check covered all listed traits. Replace the subgroup arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_pigmentseries_candidates_v1.py pigmentseries check v2 --apply. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_pigmentseries_indexes_v130.py pigmentseries v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_pigmentseries_final_v1.py d07c60024cdaf770a2529b2b6b13c5c02337b6a8ef35ebeb90ea9fbc9af04ab0 pigmentseries v2 inspect --apply.

### Cell shape and filament growth

provenance: supported. Targets: METPO:1000666, METPO:1000681, METPO:1000667, METPO:1000670, METPO:1000686, METPO:1000674, METPO:1000687, traitmech:000074.

The combined candidate check covered all listed traits. Replace the subgroup arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_growthgeometry_candidates_v1.py growthgeometry check v2 --apply. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify growthgeometry v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_growthgeometry_final_v1.py 64a4126fb5d403c96ae5fc0d69f4a2552fc669f21cbb71bae1608bde3d35779d growthgeometry v2 inspect --apply.

### Helical and spiral cells

provenance: supported. Targets: METPO:1000676, METPO:1000684.

The recorded candidate arguments agree with the combined check. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify coiledcells v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_coiledcells_final_v1.py 38cd89287d2a6df6f4f5fb06231e2fa5d72ced76a18cce546cda71aaf2e74932 coiledcells v2 inspect --apply.

### Pairs, tetrads and chains

provenance: supported. Targets: METPO:1000671, traitmech:000119, traitmech:000117.

The combined candidate check covered all listed traits. Replace the subgroup arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_cellseparation_candidates_v1.py cellseparation check v2 --apply. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify cellseparation v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_cellseparation_final_v1.py 8d884caf9497bcc333a29f0f90ff2985ab6614e1cec4b003b4dc1836dfabcd3e cellseparation v2 inspect --apply.

### Symbiosis and its subtypes

provenance: supported. Targets: traitmech:000040, traitmech:000041, traitmech:000045.

The combined candidate check covered all listed traits. Replace the subgroup arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_symbioses_candidates_v1.py symbioses check v2 --apply. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify symbioses v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_symbioses_final_v1.py 7158468c8f170fb76ad8574705e35a5166d4632e4b86d6204480ca8d300f71bb symbioses v2 inspect --apply.

### Nutrient responses

provenance: supported. Targets: METPO:1000731, METPO:1000654, METPO:1000642, METPO:1000631.

The recorded candidate arguments agree with the combined check. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify nutrients v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_nutrients_final_v1.py 482d5938989088bdf828e9d94c65fc5c0824038642c34a231566f5941612099b nutrients v2 inspect --apply.

### Genome measurements

provenance: supported. Targets: traitmech:000099, traitmech:000098, traitmech:000100, traitmech:000101.

The recorded candidate arguments agree with the combined check. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify genomemeasures v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_genomemeasures_final_v1.py fc4d3b44c3048e7cc68c4058053a1f7e101effd71eee297bbe5377a701e7aef5 genomemeasures v2 inspect --apply.

### Cell outlines

provenance: supported. Targets: METPO:1000679, METPO:1000691, METPO:1000690, METPO:1000692, METPO:1000685, METPO:1000675, METPO:1000680, METPO:1000668, METPO:1000683, METPO:1000688, METPO:1000672.

The combined candidate check covered all listed traits. Replace the subgroup arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_celloutlines_candidates_v126.py celloutlines check v2 --apply. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify celloutlines v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_celloutlines_final_v1.py 361d630c63cd7a51c755f40909edf25a315f64cb057e886582a6d3cb4d0b7e84 celloutlines v2 inspect --apply.

### Pressure preferences and measurements

provenance: supported. Targets: traitmech:000001, traitmech:000003, traitmech:000004, traitmech:000005, traitmech:000006.

The recorded candidate arguments agree with the combined check. The entry point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify pressures v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_pressures_final_v1.py 768d4e056f746fa32bcd65d4fa61f48b36862c8fdaa80ae6975f1a6ac7c2c979 pressures v2 inspect --apply.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record-pigmentseries | Pigments and colony colors at c6f7ef6bfd3d72d7c6cda97bbf0ddae4d5b1aff8; Linked reviews for METPO:1003027, METPO:1003031, METPO:1003029, METPO:1003024, METPO:1003030, METPO:1003028, METPO:1003026, METPO:1003021, METPO:1003022, METPO:1003023, METPO:1003025, checks and source entries. | supports | The input hashes match the Git objects for eb2e38bb42d453458527a8d0b94ed84f586127b4. I verified 175 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-pigmentseries | Local verification for pigmentseries-joint-v2; Candidate report, product comparison and final input inspections for eb2e38bb42d453458527a8d0b94ed84f586127b4 | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-growthgeometry | Cell shape and filament growth at a90a38cbe5ad319db1a619ae53c5ad90abf3d1e4; Linked reviews for METPO:1000666, METPO:1000681, METPO:1000667, METPO:1000670, METPO:1000686, METPO:1000674, METPO:1000687, traitmech:000074, checks and source entries. | supports | The input hashes match the Git objects for 8e7ee14191ebd50cf59fa5a35de88ce22c5c1056. I verified 195 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-growthgeometry | Local verification for growthgeometry-joint-v2; Candidate report, product comparison and final input inspections for 8e7ee14191ebd50cf59fa5a35de88ce22c5c1056 | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-coiledcells | Helical and spiral cells at 48c081fafabfa3d5e8fbdfbbf10bbefcbf060ff5; Linked reviews for METPO:1000676, METPO:1000684, checks and source entries. | supports | The input hashes match the Git objects for 492600cf8f3d7186808e0d7d06355d2b576435cc. I verified 80 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-coiledcells | Local verification for coiledcells-joint-v2; Candidate report, product comparison and final input inspections for 492600cf8f3d7186808e0d7d06355d2b576435cc | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-cellseparation | Pairs, tetrads and chains at bc982fa81d41312e63046e9556ff36b1e3ca38e3; Linked reviews for METPO:1000671, traitmech:000119, traitmech:000117, checks and source entries. | supports | The input hashes match the Git objects for ae78a175f5093004ea81a75b9bd0db6ebbab4eba. I verified 122 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-cellseparation | Local verification for cellseparation-joint-v2; Candidate report, product comparison and final input inspections for ae78a175f5093004ea81a75b9bd0db6ebbab4eba | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-symbioses | Symbiosis and its subtypes at dd41d559b0e6c0b1d227c62dd2f0234b811eb28c; Linked reviews for traitmech:000040, traitmech:000041, traitmech:000045, checks and source entries. | supports | The input hashes match the Git objects for 9ccb275770d7648115b2b7e35465706db4af04d3. I verified 103 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-symbioses | Local verification for symbioses-joint-v2; Candidate report, product comparison and final input inspections for 9ccb275770d7648115b2b7e35465706db4af04d3 | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-nutrients | Nutrient responses at bc0f2218565bbc5b2ad5267985c5e5a1c165ec64; Linked reviews for METPO:1000731, METPO:1000654, METPO:1000642, METPO:1000631, checks and source entries. | supports | The input hashes match the Git objects for 315f3fdae9b977afb73e0d5ab40dfeee860035cf. I verified 136 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-nutrients | Local verification for nutrients-joint-v2; Candidate report, product comparison and final input inspections for 315f3fdae9b977afb73e0d5ab40dfeee860035cf | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-genomemeasures | Genome measurements at 5421e7146646010f849e6a3d8b0db9be32d79a93; Linked reviews for traitmech:000099, traitmech:000098, traitmech:000100, traitmech:000101, checks and source entries. | supports | The input hashes match the Git objects for 8d0376a8be86f16254c752c1af7b717b9ff9d9cd. I verified 134 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-genomemeasures | Local verification for genomemeasures-joint-v2; Candidate report, product comparison and final input inspections for 8d0376a8be86f16254c752c1af7b717b9ff9d9cd | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-celloutlines | Cell outlines at 51cf80d1cce7a4a05eb8ee1ad65cd7843d0339e2; Linked reviews for METPO:1000679, METPO:1000691, METPO:1000690, METPO:1000692, METPO:1000685, METPO:1000675, METPO:1000680, METPO:1000668, METPO:1000683, METPO:1000688, METPO:1000672, checks and source entries. | supports | The input hashes match the Git objects for 0ddab9b0b86169ce4a4a11d4daf8c9e38cebaf8e. I verified 198 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-celloutlines | Local verification for celloutlines-joint-v2; Candidate report, product comparison and final input inspections for 0ddab9b0b86169ce4a4a11d4daf8c9e38cebaf8e | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |
| record-pressures | Pressure preferences and measurements at b75921b8cd6e472e304542da1ff84df972207a76; Linked reviews for traitmech:000001, traitmech:000003, traitmech:000004, traitmech:000005, traitmech:000006, checks and source entries. | supports | The input hashes match the Git objects for 691f77d6f6c8afc0d422ac1c997cac18d09f6053. I verified 95 distinct input files in this group and matched the reviewed identifiers to the candidate check. |
| proof-pressures | Local verification for pressures-joint-v2; Candidate report, product comparison and final input inspections for 691f77d6f6c8afc0d422ac1c997cac18d09f6053 | supports | The checked identifiers, source revision and program hashes establish the scope of these checks. The product comparison records the index checker separately. |

## Limits And Additional Notes

- The historical commands describe private working files and require their original inputs. Their names were checked against the retained plans, program hashes and outputs.
- This review did not rerun the original curation steps or independently evaluate the biological claims.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T023914Z-combined-check-command-corrections
kind: batch
repository: culturebotai/TraitMech
title: Corrected verification commands for 51 trait reviews
started_at: '2026-12-19T02:32:22Z'
finished_at: '2026-12-19T02:39:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the command descriptions in my own earlier reviews.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: Thirty-six reviews named a subgroup after its candidate checks had been combined
  with others. All 51 reviews omitted the entry points used for the product and committed
  input checks. This correction identifies the commands for each group. It leaves
  the evidence and scientific verdicts unchanged.
source:
  git_revision: 28e14d579a7bdb962299ddb52c23a3cb9e4f6eda
  state: git_commit
  inputs:
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261218T121749Z-pink-color-and-the-am1-pigment/review.yaml
    sha256: 63e2ebce5e72208f1d5910bd3e5fa901f8c91d675609e6d835e70b043510527d
    role: target
  - path: reviews/structured/20261218T121753Z-am1-carotenoid-product-and-precursors/review.yaml
    sha256: f94527a3edd63490083ff5866d3194a5d2ad25a0270e66ff00dcac8b5f3bd81e
    role: target
  - path: reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml
    sha256: a65237b1371a1c0bb4a21ea4d393a732571b541557db52555f58ca3b5e560dc7
    role: target
  - path: reviews/structured/20261218T121802Z-cream-colonies-of-seongchinamella-unica/review.yaml
    sha256: c3c3ca98dd182ac6ee496f55477489f7d724d69c35ed66aa42fed1e4ac2515f5
    role: target
  - path: reviews/structured/20261218T121806Z-yellow-phycomyces-and-beta-carotene/review.yaml
    sha256: ec36da605334ba236f95d99e3d3df20af60022f1a263902f021648a1c5473d8f
    role: target
  - path: reviews/structured/20261218T121811Z-red-phycomyces-and-lycopene/review.yaml
    sha256: 4cce100cd9cd560345247007dcddc668098352d4442f8aaa1a6b230f89b2df18
    role: target
  - path: reviews/structured/20261218T121815Z-orange-neurospora-and-neurosporaxanthin/review.yaml
    sha256: 42fb9bf48256be38392c0acaa5847a6d1981f27429261146111ec910bdf70652
    role: target
  - path: reviews/structured/20261218T121820Z-flexirubins-and-yeast-carotenoids/review.yaml
    sha256: 581fad9f262db5385c829a0c80e9dfe366a7f72afc3abfc67f022b129e6feeaf
    role: target
  - path: reviews/structured/20261218T121824Z-black-neurospora-ascospores/review.yaml
    sha256: 43b7622deb9d38583f5abb81a7bf1e5c26ef74e9ff2a42b489d2bb01a4b78cfd
    role: target
  - path: reviews/structured/20261218T121829Z-fucoxanthin-and-brown-diatoms/review.yaml
    sha256: 06c7bf24ad61123c1ffff0288acadab42d5991d2e5416f0f36f0876ccfe5a2c9
    role: target
  - path: reviews/structured/20261218T121835Z-green-chlamydomonas-in-darkness/review.yaml
    sha256: 358b73f50318c1f92daaae791fb33bb406a97263f96ab2ef0cf6b8729c332ac3
    role: target
  - path: reviews/structured/20261218T134022Z-geometry-and-wall-growth/review.yaml
    sha256: fe2c6893b2070dd56b99890a8a567498eab41766c0db7edc8a09d2abc6feceb2
    role: target
  - path: reviews/structured/20261218T134026Z-sidewall-geometry-and-elongation/review.yaml
    sha256: b8a531767fbca586351daab239dbc2200abafeb2e5999da64b514bdf40036f76
    role: target
  - path: reviews/structured/20261218T134029Z-sidewall-and-polar-rounding/review.yaml
    sha256: 572cfaf1730e600af4da32e30caad9232aca8d45aaa91939fa1151f39e7cb55c
    role: target
  - path: reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml
    sha256: 1da4493c2d78067ca0dbd24b50f2d19eb52a7e85965336013f33d004f705c912
    role: target
  - path: reviews/structured/20261218T134037Z-vibrioid-outline-of-caulobacter/review.yaml
    sha256: f259498c91fc9afca79a0d6aa17917657f720e2b78a614eb63538d6c68184298
    role: target
  - path: reviews/structured/20261218T134040Z-extension-of-a-filament-at-one-pole/review.yaml
    sha256: a810d2a2af6759ac198c1a60441b5f15c5745f62f8780083e4cc021dcd6d5782
    role: target
  - path: reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml
    sha256: dbb0ff51fe4af4ab633578ec6ffedf73db712987e2980972bac1c133c471904a
    role: target
  - path: reviews/structured/20261218T134048Z-growth-of-a-vegetative-network/review.yaml
    sha256: 1e4d78d2f0de637916a8be99e96faa0c6228f42ece10bbc65303dfafce7b7c70
    role: target
  - path: reviews/structured/20261218T155054Z-helical-cell-body-in-caulobacter/review.yaml
    sha256: 54492db8a560b457b44e52c43e3aaf074600742c0f2bfea6973c006a5f2ac8f9
    role: target
  - path: reviews/structured/20261218T155058Z-spiral-shape-of-a-single-cell/review.yaml
    sha256: 385377eb8b39c320853cf1ef270f1800febfed9a6767047f1ec424487e5a882c
    role: target
  - path: reviews/structured/20261218T165438Z-paired-cocci-after-splitting-of-the-older-wall/review.yaml
    sha256: 202e234e7af1db49e7c8ea0c863c6bd23b6de36ffdc6ff597f0bcb21ff9c7a67
    role: target
  - path: reviews/structured/20261218T165442Z-four-connected-cocci-in-deinococcus/review.yaml
    sha256: 4873a3893936ef035b9ad583aa45a49a62951f194901c749b647709f5a9821ce
    role: target
  - path: reviews/structured/20261218T165446Z-separation-of-lactococcal-daughters/review.yaml
    sha256: 42b880c6eec6b2e630ab3118221bce8e37a7990222893f6c6675ea21bc6c6a72
    role: target
  - path: reviews/structured/20261218T182149Z-host-transport-and-arbuscule-persistence/review.yaml
    sha256: 9c0d37cf744fc6e3ca657b6c66aa9fdf93d8bd5122888a985b0c7f8ef468fd5d
    role: target
  - path: reviews/structured/20261218T182155Z-reciprocal-benefits-in-alfalfa-nodules/review.yaml
    sha256: be245a67b94f0d2545b5c89811743d78c6db942bc713d8cf25919e8af9713aa2
    role: target
  - path: reviews/structured/20261218T182200Z-residence-in-nodule-cells-and-ciliates/review.yaml
    sha256: 35694080e699c5bce6c0a593d9f2978f5b52bc69467e63cea95cab8e28dc2794
    role: target
  - path: reviews/structured/20261218T200357Z-scarce-nutrients-and-recovery-in-marine-bacteria/review.yaml
    sha256: 958fe5b535134392fa21bbea50f3cad3f33902a0e7a6b1d353fa3da9c2515653
    role: target
  - path: reviews/structured/20261218T200403Z-binding-and-uptake-of-dilute-solutes/review.yaml
    sha256: e9a3a1b2de727b579443067f86a732f3a11a0bc96530fc42df3f0521c3f63276
    role: target
  - path: reviews/structured/20261218T200410Z-growth-rate-and-recovery-in-a-marine-copiotroph/review.yaml
    sha256: 32f7801276fbf2322b0980fd8f807aab35b0c477b56c32dabd7c801df4c2550b
    role: target
  - path: reviews/structured/20261218T200417Z-carbon-flux-and-hydrogen-oxidation/review.yaml
    sha256: 0135a57ac9801659a76d71d4e6ba07afafab9a5865a2ecd7a2d8a731d5fc3794
    role: target
  - path: reviews/structured/20261218T213508Z-marine-genome-streamlining-and-nutrient-dependence/review.yaml
    sha256: 4dc1ff2d3e2af92c8b5cd6e985d127147efa4cd88bf1285391eb755cd57451d9
    role: target
  - path: reviews/structured/20261218T213513Z-nuclear-genome-length-and-microbial-community-means/review.yaml
    sha256: 2f72568ad27e63798f5e099c4b29aac88bd398bf304623a800a3e7906aa1aad2
    role: target
  - path: reviews/structured/20261218T213517Z-chromosome-copies-and-replication-in-polyploid-microbes/review.yaml
    sha256: af3c2d301bdf398f8535ba880b85e39b1f7aa8294302d2a541b4beb61116fb65
    role: target
  - path: reviews/structured/20261218T213522Z-rrna-operons-transcription-and-ribosome-content/review.yaml
    sha256: ed882a97bd12354af077e64759de57c5df0e83322aa471542d4d00b6620352b7
    role: target
  - path: reviews/structured/20261218T231255Z-coexisting-cell-shapes-in-haloferax/review.yaml
    sha256: b905ab5846edc51445f20532ecebb0f90a2c24b9946a1269ebee33358ac516cc
    role: target
  - path: reviews/structured/20261218T231300Z-irregular-plate-outlines-and-polar-extensions/review.yaml
    sha256: 8ac58700c8f10369be021271abff7dce17674b22a9694b674087aca4352d8b34
    role: target
  - path: reviews/structured/20261218T231306Z-fusiform-diatom-outline-and-receptor-evidence/review.yaml
    sha256: 95d7820449504d904c460d9fda9172ccd15570662dcd132f29fba56ad73d11ef
    role: target
  - path: reviews/structured/20261218T231311Z-spindle-outline-and-diatom-cell-forms/review.yaml
    sha256: b8a8018779675ac512f91d845c4bbc526832faf94a3c826dd519282c82e51675
    role: target
  - path: reviews/structured/20261218T231316Z-lobed-desmids-and-six-pointed-stella/review.yaml
    sha256: 9f9dfb02e8ae7d7143c19c6c6a3c82922d25e3e8e572c5c8f1c5543f19c33277
    role: target
  - path: reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml
    sha256: 5ffd7ff589be3505f3bd8d5b4a061005681883c7f996c72a2fcff5758f7247b7
    role: target
  - path: reviews/structured/20261218T231331Z-ring-outlines-in-rhodocyclus-and-spirosoma/review.yaml
    sha256: 287c792da6a4a22726f73c4e90e2ff8e0fe0a534f74c3b79e6b36aff1658f6d5
    role: target
  - path: reviews/structured/20261218T231339Z-coccoid-cells-and-relative-axis-growth/review.yaml
    sha256: 19368005277ddb41b0676ddcc40ff48be06f2b38bbeb18fe617e009c3d0f28ba
    role: target
  - path: reviews/structured/20261218T231344Z-spherical-fission-yeast-cells-and-growth-polarity/review.yaml
    sha256: fe081a9190ad5a39e29a30059ab08505454f6d059158ad2728d62fea1f68b018
    role: target
  - path: reviews/structured/20261218T231350Z-coccobacilli-and-the-dimensions-of-short-rods/review.yaml
    sha256: 89a15a87f5bdfa401b9ac8a15671eab9ac526130bc8a69112d961b2e8c6edb6c
    role: target
  - path: reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
    sha256: 5d10c4b0ed7fd79d796519f518c7941139e1dc297c9038c5ab26a32f1aabd7f9
    role: target
  - path: reviews/structured/20261219T013957Z-piezophilic-growth-preference/review.yaml
    sha256: 9a583f6a03df9ed2fc959e8427d397319560376fe4b827530e1936935addf970
    role: target
  - path: reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
    sha256: babc35e3f50316407c7f53dca6ef7687d11b31a16dd1183a238a7ca595dbedad
    role: target
  - path: reviews/structured/20261219T014007Z-pressure-at-the-growth-rate-maximum/review.yaml
    sha256: 8aa16322a21bc0348c25964b66ee188da4f76df9c3b386f182d29f6c23dc1a45
    role: target
  - path: reviews/structured/20261219T014013Z-pressure-limits-for-growth-of-one-strain/review.yaml
    sha256: a2064fdc8fbf27405cf009184e09c0d0606671a2e3b1a9283d8cd07cb1f8be23
    role: target
  - path: reviews/structured/20261219T014017Z-pressure-breadth-from-two-growth-limits/review.yaml
    sha256: 13f3d954e6e407b6ca08c85736890a71f251a2c040a9c8582a4522863a15bf0d
    role: target
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
targets:
- path: reviews/structured/20261218T121749Z-pink-color-and-the-am1-pigment/review.yaml
  target_id: METPO:1003027
  label: pink pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121753Z-am1-carotenoid-product-and-precursors/review.yaml
  target_id: METPO:1003031
  label: carotenoid pigmentation
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml
  target_id: METPO:1003029
  label: white pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121802Z-cream-colonies-of-seongchinamella-unica/review.yaml
  target_id: METPO:1003024
  label: cream pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121806Z-yellow-phycomyces-and-beta-carotene/review.yaml
  target_id: METPO:1003030
  label: yellow pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121811Z-red-phycomyces-and-lycopene/review.yaml
  target_id: METPO:1003028
  label: red pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121815Z-orange-neurospora-and-neurosporaxanthin/review.yaml
  target_id: METPO:1003026
  label: orange pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121820Z-flexirubins-and-yeast-carotenoids/review.yaml
  target_id: METPO:1003021
  label: pigmentation
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121824Z-black-neurospora-ascospores/review.yaml
  target_id: METPO:1003022
  label: black pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121829Z-fucoxanthin-and-brown-diatoms/review.yaml
  target_id: METPO:1003023
  label: brown pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T121835Z-green-chlamydomonas-in-darkness/review.yaml
  target_id: METPO:1003025
  label: green pigmented
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134022Z-geometry-and-wall-growth/review.yaml
  target_id: METPO:1000666
  label: cell shape
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134026Z-sidewall-geometry-and-elongation/review.yaml
  target_id: METPO:1000681
  label: rod shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134029Z-sidewall-and-polar-rounding/review.yaml
  target_id: METPO:1000667
  label: bacillus shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml
  target_id: METPO:1000670
  label: curved shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134037Z-vibrioid-outline-of-caulobacter/review.yaml
  target_id: METPO:1000686
  label: vibrio shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134040Z-extension-of-a-filament-at-one-pole/review.yaml
  target_id: METPO:1000674
  label: filament shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml
  target_id: METPO:1000687
  label: branched shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T134048Z-growth-of-a-vegetative-network/review.yaml
  target_id: traitmech:000074
  label: mycelial growth
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T155054Z-helical-cell-body-in-caulobacter/review.yaml
  target_id: METPO:1000676
  label: helical shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T155058Z-spiral-shape-of-a-single-cell/review.yaml
  target_id: METPO:1000684
  label: spiral shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T165438Z-paired-cocci-after-splitting-of-the-older-wall/review.yaml
  target_id: METPO:1000671
  label: diplococcus shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T165442Z-four-connected-cocci-in-deinococcus/review.yaml
  target_id: traitmech:000119
  label: tetrad arrangement
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T165446Z-separation-of-lactococcal-daughters/review.yaml
  target_id: traitmech:000117
  label: streptococcus arrangement
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T182149Z-host-transport-and-arbuscule-persistence/review.yaml
  target_id: traitmech:000040
  label: symbiosis
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T182155Z-reciprocal-benefits-in-alfalfa-nodules/review.yaml
  target_id: traitmech:000041
  label: mutualism
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T182200Z-residence-in-nodule-cells-and-ciliates/review.yaml
  target_id: traitmech:000045
  label: endosymbiosis
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T200357Z-scarce-nutrients-and-recovery-in-marine-bacteria/review.yaml
  target_id: METPO:1000731
  label: nutrient adaptation
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T200403Z-binding-and-uptake-of-dilute-solutes/review.yaml
  target_id: METPO:1000654
  label: oligotrophic
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T200410Z-growth-rate-and-recovery-in-a-marine-copiotroph/review.yaml
  target_id: METPO:1000642
  label: copiotrophic
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T200417Z-carbon-flux-and-hydrogen-oxidation/review.yaml
  target_id: METPO:1000631
  label: trophic type
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T213508Z-marine-genome-streamlining-and-nutrient-dependence/review.yaml
  target_id: traitmech:000099
  label: genome streamlining
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T213513Z-nuclear-genome-length-and-microbial-community-means/review.yaml
  target_id: traitmech:000098
  label: genome size
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T213517Z-chromosome-copies-and-replication-in-polyploid-microbes/review.yaml
  target_id: traitmech:000100
  label: ploidy
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T213522Z-rrna-operons-transcription-and-ribosome-content/review.yaml
  target_id: traitmech:000101
  label: rRNA operon copy number
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231255Z-coexisting-cell-shapes-in-haloferax/review.yaml
  target_id: METPO:1000679
  label: pleomorphic shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231300Z-irregular-plate-outlines-and-polar-extensions/review.yaml
  target_id: METPO:1000691
  label: irregular shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231306Z-fusiform-diatom-outline-and-receptor-evidence/review.yaml
  target_id: METPO:1000690
  label: fusiform shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231311Z-spindle-outline-and-diatom-cell-forms/review.yaml
  target_id: METPO:1000692
  label: spindle shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231316Z-lobed-desmids-and-six-pointed-stella/review.yaml
  target_id: METPO:1000685
  label: star shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml
  target_id: METPO:1000675
  label: flask shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231331Z-ring-outlines-in-rhodocyclus-and-spirosoma/review.yaml
  target_id: METPO:1000680
  label: ring shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231339Z-coccoid-cells-and-relative-axis-growth/review.yaml
  target_id: METPO:1000668
  label: coccus shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231344Z-spherical-fission-yeast-cells-and-growth-polarity/review.yaml
  target_id: METPO:1000683
  label: sphere shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231350Z-coccobacilli-and-the-dimensions-of-short-rods/review.yaml
  target_id: METPO:1000688
  label: coccobacillus shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
  target_id: METPO:1000672
  label: dumbbell shaped
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261219T013957Z-piezophilic-growth-preference/review.yaml
  target_id: traitmech:000001
  label: piezophilic
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
  target_id: traitmech:000003
  label: piezotolerant
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261219T014007Z-pressure-at-the-growth-rate-maximum/review.yaml
  target_id: traitmech:000004
  label: pressure optimum
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261219T014013Z-pressure-limits-for-growth-of-one-strain/review.yaml
  target_id: traitmech:000005
  label: pressure range
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
- path: reviews/structured/20261219T014017Z-pressure-breadth-from-two-growth-limits/review.yaml
  target_id: traitmech:000006
  label: pressure delta
  kind: source
  selector: checks
  ownership_note: The original review records the checks for this trait. This observation
    corrects their command descriptions.
scope:
  description: Command descriptions in the linked review files.
  selection: Nine groups with the same omission in the recorded verification commands.
    Each target identifier names the trait whose review is being corrected.
  coverage: full
  population_size: 51
  reviewed_target_ids:
  - METPO:1003027
  - METPO:1003031
  - METPO:1003029
  - METPO:1003024
  - METPO:1003030
  - METPO:1003028
  - METPO:1003026
  - METPO:1003021
  - METPO:1003022
  - METPO:1003023
  - METPO:1003025
  - METPO:1000666
  - METPO:1000681
  - METPO:1000667
  - METPO:1000670
  - METPO:1000686
  - METPO:1000674
  - METPO:1000687
  - traitmech:000074
  - METPO:1000676
  - METPO:1000684
  - METPO:1000671
  - traitmech:000119
  - traitmech:000117
  - traitmech:000040
  - traitmech:000041
  - traitmech:000045
  - METPO:1000731
  - METPO:1000654
  - METPO:1000642
  - METPO:1000631
  - traitmech:000099
  - traitmech:000098
  - traitmech:000100
  - traitmech:000101
  - METPO:1000679
  - METPO:1000691
  - METPO:1000690
  - METPO:1000692
  - METPO:1000685
  - METPO:1000675
  - METPO:1000680
  - METPO:1000668
  - METPO:1000683
  - METPO:1000688
  - METPO:1000672
  - traitmech:000001
  - traitmech:000003
  - traitmech:000004
  - traitmech:000005
  - traitmech:000006
checks:
- check_id: verify-commands
  name: Verify prior review commands and input hashes
  status: passed
  required: true
  summary: Confirmed the mapping to nine combined checks and compared the immutable
    reviews and their source inputs with the corresponding Git revisions.
  target_ids:
  - METPO:1003027
  - METPO:1003031
  - METPO:1003029
  - METPO:1003024
  - METPO:1003030
  - METPO:1003028
  - METPO:1003026
  - METPO:1003021
  - METPO:1003022
  - METPO:1003023
  - METPO:1003025
  - METPO:1000666
  - METPO:1000681
  - METPO:1000667
  - METPO:1000670
  - METPO:1000686
  - METPO:1000674
  - METPO:1000687
  - traitmech:000074
  - METPO:1000676
  - METPO:1000684
  - METPO:1000671
  - traitmech:000119
  - traitmech:000117
  - traitmech:000040
  - traitmech:000041
  - traitmech:000045
  - METPO:1000731
  - METPO:1000654
  - METPO:1000642
  - METPO:1000631
  - traitmech:000099
  - traitmech:000098
  - traitmech:000100
  - traitmech:000101
  - METPO:1000679
  - METPO:1000691
  - METPO:1000690
  - METPO:1000692
  - METPO:1000685
  - METPO:1000675
  - METPO:1000680
  - METPO:1000668
  - METPO:1000683
  - METPO:1000688
  - METPO:1000672
  - traitmech:000001
  - traitmech:000003
  - traitmech:000004
  - traitmech:000005
  - traitmech:000006
  command: uv run --offline python .temp/causal-20261210/audit_review_commands_v190.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record-pigmentseries
  kind: prior_review
  reference: Pigments and colony colors at c6f7ef6bfd3d72d7c6cda97bbf0ddae4d5b1aff8
  locator: Linked reviews for METPO:1003027, METPO:1003031, METPO:1003029, METPO:1003024,
    METPO:1003030, METPO:1003028, METPO:1003026, METPO:1003021, METPO:1003022, METPO:1003023,
    METPO:1003025, checks and source entries.
  accessed_at: '2026-12-19T02:32:24Z'
  support: supports
  summary: The input hashes match the Git objects for eb2e38bb42d453458527a8d0b94ed84f586127b4.
    I verified 175 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-pigmentseries
  kind: validation
  reference: Local verification for pigmentseries-joint-v2
  locator: Candidate report, product comparison and final input inspections for eb2e38bb42d453458527a8d0b94ed84f586127b4
  accessed_at: '2026-12-19T02:32:24Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 9f3da919b5bb68f3632d8ffdcb3c23d9cb96f3f3bf8feba5b4a338b2739e1f44
- evidence_id: record-growthgeometry
  kind: prior_review
  reference: Cell shape and filament growth at a90a38cbe5ad319db1a619ae53c5ad90abf3d1e4
  locator: Linked reviews for METPO:1000666, METPO:1000681, METPO:1000667, METPO:1000670,
    METPO:1000686, METPO:1000674, METPO:1000687, traitmech:000074, checks and source
    entries.
  accessed_at: '2026-12-19T02:32:29Z'
  support: supports
  summary: The input hashes match the Git objects for 8e7ee14191ebd50cf59fa5a35de88ce22c5c1056.
    I verified 195 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-growthgeometry
  kind: validation
  reference: Local verification for growthgeometry-joint-v2
  locator: Candidate report, product comparison and final input inspections for 8e7ee14191ebd50cf59fa5a35de88ce22c5c1056
  accessed_at: '2026-12-19T02:32:29Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 3fb1b8c822ba7ef6f9049498a955b27c30a91dae0999bf053bd04d2a211bd56e
- evidence_id: record-coiledcells
  kind: prior_review
  reference: Helical and spiral cells at 48c081fafabfa3d5e8fbdfbbf10bbefcbf060ff5
  locator: Linked reviews for METPO:1000676, METPO:1000684, checks and source entries.
  accessed_at: '2026-12-19T02:32:32Z'
  support: supports
  summary: The input hashes match the Git objects for 492600cf8f3d7186808e0d7d06355d2b576435cc.
    I verified 80 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-coiledcells
  kind: validation
  reference: Local verification for coiledcells-joint-v2
  locator: Candidate report, product comparison and final input inspections for 492600cf8f3d7186808e0d7d06355d2b576435cc
  accessed_at: '2026-12-19T02:32:32Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 31bc795605417a0ac38c4f3fe15462537272f3aff578fde7d1b496c1ecfaa9fa
- evidence_id: record-cellseparation
  kind: prior_review
  reference: Pairs, tetrads and chains at bc982fa81d41312e63046e9556ff36b1e3ca38e3
  locator: Linked reviews for METPO:1000671, traitmech:000119, traitmech:000117, checks
    and source entries.
  accessed_at: '2026-12-19T02:32:34Z'
  support: supports
  summary: The input hashes match the Git objects for ae78a175f5093004ea81a75b9bd0db6ebbab4eba.
    I verified 122 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-cellseparation
  kind: validation
  reference: Local verification for cellseparation-joint-v2
  locator: Candidate report, product comparison and final input inspections for ae78a175f5093004ea81a75b9bd0db6ebbab4eba
  accessed_at: '2026-12-19T02:32:34Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: cb8e2e80b6c191eabf6766b0b2dba8eed093783ccddfa28c10a084f8abd77a7a
- evidence_id: record-symbioses
  kind: prior_review
  reference: Symbiosis and its subtypes at dd41d559b0e6c0b1d227c62dd2f0234b811eb28c
  locator: Linked reviews for traitmech:000040, traitmech:000041, traitmech:000045,
    checks and source entries.
  accessed_at: '2026-12-19T02:32:37Z'
  support: supports
  summary: The input hashes match the Git objects for 9ccb275770d7648115b2b7e35465706db4af04d3.
    I verified 103 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-symbioses
  kind: validation
  reference: Local verification for symbioses-joint-v2
  locator: Candidate report, product comparison and final input inspections for 9ccb275770d7648115b2b7e35465706db4af04d3
  accessed_at: '2026-12-19T02:32:37Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: c64fdf8be9a3f8112d542b248f8a2898095478f0d65876beb368e9921c71d222
- evidence_id: record-nutrients
  kind: prior_review
  reference: Nutrient responses at bc0f2218565bbc5b2ad5267985c5e5a1c165ec64
  locator: Linked reviews for METPO:1000731, METPO:1000654, METPO:1000642, METPO:1000631,
    checks and source entries.
  accessed_at: '2026-12-19T02:32:39Z'
  support: supports
  summary: The input hashes match the Git objects for 315f3fdae9b977afb73e0d5ab40dfeee860035cf.
    I verified 136 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-nutrients
  kind: validation
  reference: Local verification for nutrients-joint-v2
  locator: Candidate report, product comparison and final input inspections for 315f3fdae9b977afb73e0d5ab40dfeee860035cf
  accessed_at: '2026-12-19T02:32:39Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 941b1f20e2da33df2f9e267a8c648143d97b5c59bc044a8bfdaaef808e0cd260
- evidence_id: record-genomemeasures
  kind: prior_review
  reference: Genome measurements at 5421e7146646010f849e6a3d8b0db9be32d79a93
  locator: Linked reviews for traitmech:000099, traitmech:000098, traitmech:000100,
    traitmech:000101, checks and source entries.
  accessed_at: '2026-12-19T02:32:42Z'
  support: supports
  summary: The input hashes match the Git objects for 8d0376a8be86f16254c752c1af7b717b9ff9d9cd.
    I verified 134 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-genomemeasures
  kind: validation
  reference: Local verification for genomemeasures-joint-v2
  locator: Candidate report, product comparison and final input inspections for 8d0376a8be86f16254c752c1af7b717b9ff9d9cd
  accessed_at: '2026-12-19T02:32:42Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 2c16ffc24fe952561959eb260f425b590b33b2888a16d80b3d8668c15b267e06
- evidence_id: record-celloutlines
  kind: prior_review
  reference: Cell outlines at 51cf80d1cce7a4a05eb8ee1ad65cd7843d0339e2
  locator: Linked reviews for METPO:1000679, METPO:1000691, METPO:1000690, METPO:1000692,
    METPO:1000685, METPO:1000675, METPO:1000680, METPO:1000668, METPO:1000683, METPO:1000688,
    METPO:1000672, checks and source entries.
  accessed_at: '2026-12-19T02:32:45Z'
  support: supports
  summary: The input hashes match the Git objects for 0ddab9b0b86169ce4a4a11d4daf8c9e38cebaf8e.
    I verified 198 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-celloutlines
  kind: validation
  reference: Local verification for celloutlines-joint-v2
  locator: Candidate report, product comparison and final input inspections for 0ddab9b0b86169ce4a4a11d4daf8c9e38cebaf8e
  accessed_at: '2026-12-19T02:32:45Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 6b419f8ff8b8f57a4e91d0047db619ef423ab484166f99f5aa55bc587db9eb4b
- evidence_id: record-pressures
  kind: prior_review
  reference: Pressure preferences and measurements at b75921b8cd6e472e304542da1ff84df972207a76
  locator: Linked reviews for traitmech:000001, traitmech:000003, traitmech:000004,
    traitmech:000005, traitmech:000006, checks and source entries.
  accessed_at: '2026-12-19T02:32:47Z'
  support: supports
  summary: The input hashes match the Git objects for 691f77d6f6c8afc0d422ac1c997cac18d09f6053.
    I verified 95 distinct input files in this group and matched the reviewed identifiers
    to the candidate check.
- evidence_id: proof-pressures
  kind: validation
  reference: Local verification for pressures-joint-v2
  locator: Candidate report, product comparison and final input inspections for 691f77d6f6c8afc0d422ac1c997cac18d09f6053
  accessed_at: '2026-12-19T02:32:47Z'
  support: supports
  summary: The checked identifiers, source revision and program hashes establish the
    scope of these checks. The product comparison records the index checker separately.
  snapshot_sha256: 974768cc10e6c96a5d9fec94c134fd2512bd7d66038b4dbe0d3a90e9072a8cff
assessments:
- assessment_id: commands-pigmentseries
  area: provenance
  topic: Pigments and colony colors
  outcome: supported
  summary: The combined candidate check covered all listed traits. Replace the subgroup
    arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_pigmentseries_candidates_v1.py
    pigmentseries check v2 --apply. The entry point for the product check was uv run
    --offline python .temp/causal-20261210/verify_pigmentseries_indexes_v130.py pigmentseries
    v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_pigmentseries_final_v1.py d07c60024cdaf770a2529b2b6b13c5c02337b6a8ef35ebeb90ea9fbc9af04ab0
    pigmentseries v2 inspect --apply.
  target_ids:
  - METPO:1003027
  - METPO:1003031
  - METPO:1003029
  - METPO:1003024
  - METPO:1003030
  - METPO:1003028
  - METPO:1003026
  - METPO:1003021
  - METPO:1003022
  - METPO:1003023
  - METPO:1003025
  evidence_ids:
  - record-pigmentseries
  - proof-pigmentseries
- assessment_id: commands-growthgeometry
  area: provenance
  topic: Cell shape and filament growth
  outcome: supported
  summary: The combined candidate check covered all listed traits. Replace the subgroup
    arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_growthgeometry_candidates_v1.py
    growthgeometry check v2 --apply. The entry point for the product check was uv
    run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify growthgeometry v2 --apply. The committed file comparison used uv run --offline
    python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_growthgeometry_final_v1.py
    64a4126fb5d403c96ae5fc0d69f4a2552fc669f21cbb71bae1608bde3d35779d growthgeometry
    v2 inspect --apply.
  target_ids:
  - METPO:1000666
  - METPO:1000681
  - METPO:1000667
  - METPO:1000670
  - METPO:1000686
  - METPO:1000674
  - METPO:1000687
  - traitmech:000074
  evidence_ids:
  - record-growthgeometry
  - proof-growthgeometry
- assessment_id: commands-coiledcells
  area: provenance
  topic: Helical and spiral cells
  outcome: supported
  summary: The recorded candidate arguments agree with the combined check. The entry
    point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify coiledcells v2 --apply. The committed file comparison used uv run --offline
    python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_coiledcells_final_v1.py
    38cd89287d2a6df6f4f5fb06231e2fa5d72ced76a18cce546cda71aaf2e74932 coiledcells v2
    inspect --apply.
  target_ids:
  - METPO:1000676
  - METPO:1000684
  evidence_ids:
  - record-coiledcells
  - proof-coiledcells
- assessment_id: commands-cellseparation
  area: provenance
  topic: Pairs, tetrads and chains
  outcome: supported
  summary: The combined candidate check covered all listed traits. Replace the subgroup
    arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_cellseparation_candidates_v1.py
    cellseparation check v2 --apply. The entry point for the product check was uv
    run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify cellseparation v2 --apply. The committed file comparison used uv run --offline
    python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_cellseparation_final_v1.py
    8d884caf9497bcc333a29f0f90ff2985ab6614e1cec4b003b4dc1836dfabcd3e cellseparation
    v2 inspect --apply.
  target_ids:
  - METPO:1000671
  - traitmech:000119
  - traitmech:000117
  evidence_ids:
  - record-cellseparation
  - proof-cellseparation
- assessment_id: commands-symbioses
  area: provenance
  topic: Symbiosis and its subtypes
  outcome: supported
  summary: The combined candidate check covered all listed traits. Replace the subgroup
    arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_symbioses_candidates_v1.py
    symbioses check v2 --apply. The entry point for the product check was uv run --offline
    python .temp/causal-20261210/verify_planned_index_changes_v130.py verify symbioses
    v2 --apply. The committed file comparison used uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_symbioses_final_v1.py 7158468c8f170fb76ad8574705e35a5166d4632e4b86d6204480ca8d300f71bb
    symbioses v2 inspect --apply.
  target_ids:
  - traitmech:000040
  - traitmech:000041
  - traitmech:000045
  evidence_ids:
  - record-symbioses
  - proof-symbioses
- assessment_id: commands-nutrients
  area: provenance
  topic: Nutrient responses
  outcome: supported
  summary: The recorded candidate arguments agree with the combined check. The entry
    point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify nutrients v2 --apply. The committed file comparison used uv run --offline
    python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_nutrients_final_v1.py
    482d5938989088bdf828e9d94c65fc5c0824038642c34a231566f5941612099b nutrients v2
    inspect --apply.
  target_ids:
  - METPO:1000731
  - METPO:1000654
  - METPO:1000642
  - METPO:1000631
  evidence_ids:
  - record-nutrients
  - proof-nutrients
- assessment_id: commands-genomemeasures
  area: provenance
  topic: Genome measurements
  outcome: supported
  summary: The recorded candidate arguments agree with the combined check. The entry
    point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify genomemeasures v2 --apply. The committed file comparison used uv run --offline
    python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_genomemeasures_final_v1.py
    fc4d3b44c3048e7cc68c4058053a1f7e101effd71eee297bbe5377a701e7aef5 genomemeasures
    v2 inspect --apply.
  target_ids:
  - traitmech:000099
  - traitmech:000098
  - traitmech:000100
  - traitmech:000101
  evidence_ids:
  - record-genomemeasures
  - proof-genomemeasures
- assessment_id: commands-celloutlines
  area: provenance
  topic: Cell outlines
  outcome: supported
  summary: The combined candidate check covered all listed traits. Replace the subgroup
    arguments in the earlier reviews with uv run --offline python .temp/causal-20261210/check_celloutlines_candidates_v126.py
    celloutlines check v2 --apply. The entry point for the product check was uv run
    --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py verify
    celloutlines v2 --apply. The committed file comparison used uv run --offline python
    .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_celloutlines_final_v1.py
    361d630c63cd7a51c755f40909edf25a315f64cb057e886582a6d3cb4d0b7e84 celloutlines
    v2 inspect --apply.
  target_ids:
  - METPO:1000679
  - METPO:1000691
  - METPO:1000690
  - METPO:1000692
  - METPO:1000685
  - METPO:1000675
  - METPO:1000680
  - METPO:1000668
  - METPO:1000683
  - METPO:1000688
  - METPO:1000672
  evidence_ids:
  - record-celloutlines
  - proof-celloutlines
- assessment_id: commands-pressures
  area: provenance
  topic: Pressure preferences and measurements
  outcome: supported
  summary: The recorded candidate arguments agree with the combined check. The entry
    point for the product check was uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify pressures v2 --apply. The committed file comparison used uv run --offline
    python .temp/causal-20261210/inspect_pushed_batch_v114.py inspect_pressures_final_v1.py
    768d4e056f746fa32bcd65d4fa61f48b36862c8fdaa80ae6975f1a6ac7c2c979 pressures v2
    inspect --apply.
  target_ids:
  - traitmech:000001
  - traitmech:000003
  - traitmech:000004
  - traitmech:000005
  - traitmech:000006
  evidence_ids:
  - record-pressures
  - proof-pressures
findings: []
actions: []
links:
- reviews/structured/20261218T121749Z-pink-color-and-the-am1-pigment/review.yaml
- reviews/structured/20261218T121753Z-am1-carotenoid-product-and-precursors/review.yaml
- reviews/structured/20261218T121757Z-white-colonies-and-pigment-loss-in-am1/review.yaml
- reviews/structured/20261218T121802Z-cream-colonies-of-seongchinamella-unica/review.yaml
- reviews/structured/20261218T121806Z-yellow-phycomyces-and-beta-carotene/review.yaml
- reviews/structured/20261218T121811Z-red-phycomyces-and-lycopene/review.yaml
- reviews/structured/20261218T121815Z-orange-neurospora-and-neurosporaxanthin/review.yaml
- reviews/structured/20261218T121820Z-flexirubins-and-yeast-carotenoids/review.yaml
- reviews/structured/20261218T121824Z-black-neurospora-ascospores/review.yaml
- reviews/structured/20261218T121829Z-fucoxanthin-and-brown-diatoms/review.yaml
- reviews/structured/20261218T121835Z-green-chlamydomonas-in-darkness/review.yaml
- reviews/structured/20261218T134022Z-geometry-and-wall-growth/review.yaml
- reviews/structured/20261218T134026Z-sidewall-geometry-and-elongation/review.yaml
- reviews/structured/20261218T134029Z-sidewall-and-polar-rounding/review.yaml
- reviews/structured/20261218T134033Z-curvature-and-unequal-extension/review.yaml
- reviews/structured/20261218T134037Z-vibrioid-outline-of-caulobacter/review.yaml
- reviews/structured/20261218T134040Z-extension-of-a-filament-at-one-pole/review.yaml
- reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml
- reviews/structured/20261218T134048Z-growth-of-a-vegetative-network/review.yaml
- reviews/structured/20261218T155054Z-helical-cell-body-in-caulobacter/review.yaml
- reviews/structured/20261218T155058Z-spiral-shape-of-a-single-cell/review.yaml
- reviews/structured/20261218T165438Z-paired-cocci-after-splitting-of-the-older-wall/review.yaml
- reviews/structured/20261218T165442Z-four-connected-cocci-in-deinococcus/review.yaml
- reviews/structured/20261218T165446Z-separation-of-lactococcal-daughters/review.yaml
- reviews/structured/20261218T182149Z-host-transport-and-arbuscule-persistence/review.yaml
- reviews/structured/20261218T182155Z-reciprocal-benefits-in-alfalfa-nodules/review.yaml
- reviews/structured/20261218T182200Z-residence-in-nodule-cells-and-ciliates/review.yaml
- reviews/structured/20261218T200357Z-scarce-nutrients-and-recovery-in-marine-bacteria/review.yaml
- reviews/structured/20261218T200403Z-binding-and-uptake-of-dilute-solutes/review.yaml
- reviews/structured/20261218T200410Z-growth-rate-and-recovery-in-a-marine-copiotroph/review.yaml
- reviews/structured/20261218T200417Z-carbon-flux-and-hydrogen-oxidation/review.yaml
- reviews/structured/20261218T213508Z-marine-genome-streamlining-and-nutrient-dependence/review.yaml
- reviews/structured/20261218T213513Z-nuclear-genome-length-and-microbial-community-means/review.yaml
- reviews/structured/20261218T213517Z-chromosome-copies-and-replication-in-polyploid-microbes/review.yaml
- reviews/structured/20261218T213522Z-rrna-operons-transcription-and-ribosome-content/review.yaml
- reviews/structured/20261218T231255Z-coexisting-cell-shapes-in-haloferax/review.yaml
- reviews/structured/20261218T231300Z-irregular-plate-outlines-and-polar-extensions/review.yaml
- reviews/structured/20261218T231306Z-fusiform-diatom-outline-and-receptor-evidence/review.yaml
- reviews/structured/20261218T231311Z-spindle-outline-and-diatom-cell-forms/review.yaml
- reviews/structured/20261218T231316Z-lobed-desmids-and-six-pointed-stella/review.yaml
- reviews/structured/20261218T231323Z-flask-outline-and-ciliate-neck-movement/review.yaml
- reviews/structured/20261218T231331Z-ring-outlines-in-rhodocyclus-and-spirosoma/review.yaml
- reviews/structured/20261218T231339Z-coccoid-cells-and-relative-axis-growth/review.yaml
- reviews/structured/20261218T231344Z-spherical-fission-yeast-cells-and-growth-polarity/review.yaml
- reviews/structured/20261218T231350Z-coccobacilli-and-the-dimensions-of-short-rods/review.yaml
- reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
- reviews/structured/20261219T013957Z-piezophilic-growth-preference/review.yaml
- reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
- reviews/structured/20261219T014007Z-pressure-at-the-growth-rate-maximum/review.yaml
- reviews/structured/20261219T014013Z-pressure-limits-for-growth-of-one-strain/review.yaml
- reviews/structured/20261219T014017Z-pressure-breadth-from-two-growth-limits/review.yaml
limitations:
- The historical commands describe private working files and require their original
  inputs. Their names were checked against the retained plans, program hashes and
  outputs.
- This review did not rerun the original curation steps or independently evaluate
  the biological claims.
tags:
- provenance
- verification
- command-correction
```
