# What do motor position and flagellin abundance tell us about withdrawal?

- Review: 20261228T120008Z-filament-position-and-abundance
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T11:44:18Z
- Finished UTC: 2026-12-28T12:00:08Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The two measurements near 20 nm span different structures. The proteome paper reports a drop in two flagellins and cites the microscopy paper for withdrawal. Neither establishes the physical driver.

## Scope And Provenance

Assess the evidence for inward movement of the assembled bacterial filament and for its proposed driver in HD100.

Selection: One class without a graph for which a second paper cites the original microscopy when interpreting protein abundance.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9e4f02c0f7494a8885f30b312864ae740949571d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000735 | data/traits/physiology/bacterial_flagellar_filament_internalization.yaml | maintained | bacterial flagellar filament internalization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| initial validation | passed | True | traitmech:000735 | LinkML validated the original record. |
| initial strict | passed | True | traitmech:000735 | Strict validation accepted the original record. |
| initial tests | passed | True | traitmech:000735 | All 337 tests in the initial selection passed. |
| figure comparison | passed | True | traitmech:000735 | Verified the source hashes, checked the two landmarks in each caption, compared the first two proteome panels and searched cached spreadsheets for the underlying protein comparisons. |
| entry checks | passed | True | traitmech:000735 | Matched four excerpts in the article texts and supplement. The trial rejected a missing reference and a nonstandard support value. |
| corpus validation | passed | True | traitmech:000735 | Strict validation found zero errors in 1,130 records. |
| exact synonyms | passed | True | traitmech:000735 | Checked exact synonyms against the pinned local ontology. The report is unchanged. |
| pathway links | passed | True | traitmech:000735 | Checked 20 links to pathway context. |
| proposed links | passed | True | traitmech:000735 | The dry run proposed no record changes. |
| graph structure | passed | True | traitmech:000735 | All nine structural warnings were on the existing baseline. |
| protein taxa | passed | True | traitmech:000735 | Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs. |
| predicate domains | passed | True | traitmech:000735 | The predicate audit found no domain or range issues. |
| evidence snippets | passed | True | traitmech:000735 | All 611 findings were on the baseline. None was for this record. |
| uniprot | passed | True | traitmech:000735 | The UniProt audit retained the previous report. |
| node grounding | passed | True | traitmech:000735 | The dry run proposed no changes to node grounding. |
| predicate grounding | passed | True | traitmech:000735 | The dry run proposed no changes to predicate grounding. |
| proposals | passed | True | traitmech:000735 | All 616 proposed records passed the citation audit. |
| biolink | passed | True | traitmech:000735 | Biolink coverage was unchanged. |
| pages | passed | True | traitmech:000735 | Checked the updated trait page and verified that only the selected record changed in the export of 1,130 traits. |
| priority | passed | True | traitmech:000735 | The priority rows are unchanged. The recommendation for this trait is still to build a graph. |
| discussions | passed | True | traitmech:000735 | Only the open discussion on the cause of filament withdrawal changed in the export of 1,111 discussions. |
| history | passed | True | traitmech:000735 | The new event and record history passed validation. |
| products | passed | True | traitmech:000735 | The offline mapping check accepted 362 canonical labels, one synonym and one exception. It skipped 122 pairs without an adapter. |
| writers | passed | True | traitmech:000735 | The maintained writer audit completed. The edit used the guarded writer and curation history helper. |
| validation | passed | True | traitmech:000735 | LinkML validated the revised record. |
| dashboard | passed | True | traitmech:000735 | Regenerated the QC dashboard. The latest curation time changed. |
| focused tests | passed | True | traitmech:000735 | All 418 focused tests passed. |
| history recheck | passed | True | traitmech:000735 | History validation passed again after regeneration. |
| strict recheck | passed | True | traitmech:000735 | Strict validation accepted the revised record. |
| canonical | passed | True | traitmech:000735 | The structural check of canonical examples completed. Taxonomic resolution was checked separately. |
| local taxonomy | passed | True | traitmech:000735 | The pinned taxonomy resolved all 1,001 examples. The set of audit findings is unchanged. |
| qc | passed | True | traitmech:000735 | Repository QC passed on the curation commit. The source audit reported two existing warnings about ENIGMA licences. |

## Scientific And Domain Assessments

### What counts as withdrawal?

scope: supported. Targets: traitmech:000735.

The photographed filament extends into the cell body while an external segment remains visible. The record allows partial withdrawal and distinguishes it from ejection and digestion.

### Do both papers apply to the named organism?

grounding: supported. Targets: traitmech:000735.

Both studies identify HD100. The earlier strain check supports NCBITaxon:264462. The organism assignment alone cannot connect individual frozen cells to bulk protein samples.

### Do the 20 nm annotations measure the same thing?

quantity: supported. Targets: traitmech:000735.

S15B uses the outer membrane as the second endpoint. S19 uses a component of the motor at the inner membrane. The two distances cannot be subtracted to estimate travel. Both can be read from printed annotations without recalibrating Figure 3.

### Does Figure 3 independently verify the reported decrease at 30 minutes?

consistency: unknown. Targets: traitmech:000735.

Both names appear at 15 minutes. The 30-minute panel does not label either protein. A change between time points is possible. The magnitude reported in the text remains unverified against the individual values in Supplementary Data 3.

### What does the second study confirm independently?

provenance: supported. Targets: traitmech:000735.

Lai et al. report a proteome comparison across five biological replicates per condition. Their reference 38 points to Kaplan et al. for the physical event. This citation cannot count as an independent imaging replication.

### Can abundance distinguish position from turnover?

evidence: unknown. Targets: traitmech:000735.

Total flagellin could stay constant during relocation of an assembled filament. A decline could accompany later turnover. Neither change would locate an assembled filament across the membrane.

### What drives the filament into the periplasm?

graph: unknown. Targets: traitmech:000735.

The images support the position of the motor and filament in separate specimens. They leave the proposed push by the sheath unresolved. No protein effect on inward motion follows from the abundance comparison. No physical or protein edge was added.

## Findings

### cause: The force or molecular action driving filament withdrawal remains unresolved

major / open / confirmed; issue key: filament-withdrawal-driver.

The two 20 nm measurements use different landmarks. The protein measurements give no compartment for an assembled filament. The evidence establishes the location of the filament but leaves the force or molecular action driving its withdrawal unresolved.

## Recommended Actions And Acceptance Checks

### check-cause

Revisit the graph when a primary report connects a defined cause to inward movement of the assembled filament.

- Verify the strain, condition and movement into the periplasm of the cell bearing the filament.
- Distinguish direct evidence for a driver from static location or subsequent degradation. Apply the graph evidence checks appropriate to the documented cause.
- Keep the two ring measurements separate. Verify individual protein values for the specified time point before interpreting a reported abundance change. Require independent evidence of location for a claim about filament movement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/bacterial_flagellar_filament_internalization.yaml; Definition, HD100 example and discussion bacterial-flagellar-internalization-mechanism | supports | The defining event is inward movement of at least part of an assembled filament into the periplasm of the same bacterium. The cause remains open. |
| kaplan | DOI:10.1038/s41564-023-01401-2; Kaplan et al., PMID 37349588, Results on absorption and Discussion of the sheath | partial | In attached cells part of the filament lies inside the cell envelope. The authors suggest that joining of sheath and outer membrane might push it inward. |
| junction | DOI:10.1038/s41564-023-01401-2; Kaplan et al., Figure 3a and b, main image, insets and segmentation | partial | The hook and part of the filament are on the inside while another part extends out. Panel b interprets the same volume. The 100 nm mark on the main panel differs from the 50 nm caption in the manuscript. |
| outer | DOI:10.1038/s41564-023-01401-2; Kaplan et al., Figures S15A, S15B and S16A, PDF pages 23–26 including caption continuations | partial | The printed distances from the P-ring to the outer membrane are about 11 nm, 20 nm and 23 nm, respectively. The Results summarize the early separation as over 20 nm. |
| inner | DOI:10.1038/s41564-023-01401-2; Kaplan et al., Figures S18 and S19A–F, PDF pages 28–30 | partial | In S18 the L-ring remains at the outer membrane and the internal motor lacks it. The 20 nm annotation in S19 spans the P-ring and MS-ring at the inner membrane. |
| bulk | DOI:10.1038/s42003-025-09010-x; Lai et al., PMID 41125861, Results on early abundance, statistical analysis, reference 38 and Supplementary Data 3 link | partial | The authors report that Bd0604 and Bd0606 declined more than twofold at 30 minutes compared with the starting mixture. They cite the Kaplan paper for withdrawal and direct readers to Supplementary Data 3 for individual contrasts. |
| panels | DOI:10.1038/s42003-025-09010-x; Lai et al., Results on page 3 and Figure 3 on page 5, first and second panels | partial | The first panel labels both proteins at 15 minutes. In the second panel the labels identify other proteins. The points without labels cannot be assigned to individual proteins by sight. |
| comparison | research/bacterial_flagellar_filament_internalization-position-sources-2026-12-28.json; comparison.distances and comparison.abundance | supports | The inventory distinguishes positions in frozen cells, the proposed force and an independent measurement of bulk protein abundance. |
| ejection | data/traits/physiology/bacterial_polar_flagellar_ejection.yaml; Graph polar_flagellar_ejection_pled_development, polar_ejection_developmental_release to polar_ejection_trait | context_only | The PleD graph concerns release to the exterior in Caulobacter. It supplies no driver for inward movement in HD100. |
| prior | reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.yaml; Finding on the cause of withdrawal in HD100 | context_only | The earlier review verified the strain assignment and kept the mechanism open. The present assessment concerns physical landmarks and supporting evidence for the direction of motion. |

## Limits And Additional Notes

- The measurements come from published labels on different specimens. The scale discrepancy in Figure 3 precludes using that panel for calibration.
- Only a subset of the proteome points have names in the plot. Failure to identify an individual point leaves its magnitude and uncertainty open.
- Neither the tomograms nor bulk abundance measurements identify the driving force. This local review does not rule out other evidence.
- This author review used archived material only. The text, Figure 3 and supplement of the microscopy study are parts of one publication. Raw tomograms and movies were outside scope. The offline product check skipped 122 pairs without adapters.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T120008Z-filament-position-and-abundance
kind: record
repository: CultureBotAI/TraitMech
title: What do motor position and flagellin abundance tell us about withdrawal?
started_at: '2026-12-28T11:44:18Z'
finished_at: '2026-12-28T12:00:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the microscopy captions, proteome panels,
    citation chain and revised record against the archived studies.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The two measurements near 20 nm span different structures. The proteome paper
  reports a drop in two flagellins and cites the microscopy paper for withdrawal.
  Neither establishes the physical driver.
scope:
  description: Assess the evidence for inward movement of the assembled bacterial
    filament and for its proposed driver in HD100.
  selection: One class without a graph for which a second paper cites the original
    microscopy when interpreting protein abundance.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000735
  exclusions:
  - target: Other forms of flagellar loss
    reason: External ejection is a boundary comparison. Withdrawal of a eukaryotic
      axoneme involves another apparatus.
source:
  git_revision: 9e4f02c0f7494a8885f30b312864ae740949571d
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
    sha256: 4912206cc4c6431000249457260525a6076fde171d48ea4d13418f51c209b901
    role: context
  - path: app/dashboard/priority.json
    sha256: df4a33f2e43ba8154cccc6ba6ed0133a54ae8de7edaad8c10fe11f468ef17f42
    role: context
  - path: app/discussions/data.js
    sha256: dfbb46112aa2f94c7c2644a0e7b8a1ff4a26376c8c64fe27c680888a395ee3e8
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
    sha256: b462d582b5ab35f13a02db1f5e2dfecf7ac6550d444aa90b7895f647d94f7123
    role: context
  - path: data/traits/ecology/periplasmic_bacterial_predation.yaml
    sha256: 5fe3785546b90170000b93f96f0c7216c79b8cbb1ecd14c1099f739d5c7c1f1d
    role: context
  - path: data/traits/ecology/predatory_bacterium.yaml
    sha256: d793b7b29a38ca061df35f2c3b85be03a150492b0871fa38a08594c53ddfc884
    role: context
  - path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    sha256: 617af91ead54d8b4cc9e50a8e16b50e252da78e40f5003d69fee03ba088982df
    role: target
  - path: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
    sha256: dd55b722b1a076f3ddbe0b49e2cf25a85b88a7f4d7e1342fb33ecca3af514627
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
    sha256: 768959fea430fccc0060b579b49e872a05e398d501d5ab555e86baacf8cf1c64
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
  - path: history/records/bacterial_flagellar_filament_internalization/2026-10-16T014354Z-codex-c19380.yaml
    sha256: e356af0edc7c46cddc64ff508d3c70e6fe943be3de55744ade4aa95f64fd6dc3
    role: context
  - path: history/records/bacterial_flagellar_filament_internalization/2026-12-15T182105Z-codex-e2387b.yaml
    sha256: 5b70d591228af8302f48b7a6653136c2abed8fd8a78fc9ffe414bcf88a8b58ed
    role: context
  - path: history/records/bacterial_flagellar_filament_internalization/2026-12-27T080541Z-codex-802a8e.yaml
    sha256: 3e320eb6706c32ee04a4d0a1eaf6e89d92187f927a73d93d61f854b4deadf8b4
    role: context
  - path: history/records/bacterial_flagellar_filament_internalization/2026-12-28T115250Z-codex-117f1f.yaml
    sha256: c7514de0226349cc27090cc65797464f257f71f03bcf9a298bd676c15e6b0071
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-10-15T114344Z-codex-e46fbc.yaml
    sha256: 6ad09d60b79e4b1543dff6e76991415cfeba29a4293d96e0c63c403c74a5fbde
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-10-15T131000Z-codex-7431f4.yaml
    sha256: dfa722dc4e1428ded3987af6b636f23680a23fede820f2c4c63c6bfe743d4398
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-12-15T011659Z-codex-da9703.yaml
    sha256: 6decbc7db4ff7c1f88e87210f257e22e5d97f2569f8c425b82fa5964cbf8eee3
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-12-27T221119Z-codex-ec8452.yaml
    sha256: 0f4f21161f5a752f3bbe1b24237601e1495a3ece0a07a1823d043c6c4d861adb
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
    sha256: dcf7ec5e6b4f5a327c55bfa55d42018ef8689ce7b93d69e36ea4f793eff0dc95
    role: context
  - path: pages/category/ecology.html
    sha256: e13b00d0f338fd889ac71862ce3163463f20654a899b386aa0fb0b60808aebdd
    role: context
  - path: pages/category/environment.html
    sha256: faa1eb6789f25883354c1797b7d6a73b342057452e5aef078a6054354374d26b
    role: context
  - path: pages/category/genomics.html
    sha256: dba2b69672728d886dfdb85dd041b3ac57e9344698b206c1fc851e42c3eb3641
    role: context
  - path: pages/category/metabolism.html
    sha256: 2f12569add102844a08c84eb04c8682669029819122409bfec65ddb1fd65be72
    role: context
  - path: pages/category/morphology.html
    sha256: 445a2aa7a7c74862ddbb0a46d9c2d27bf40b32cc59ba95a546d5cc8229f758f3
    role: context
  - path: pages/category/observation.html
    sha256: 1000130d3dcab593d472b7da7d3f66294496ae3a8714e4844508dab40b8428b1
    role: context
  - path: pages/category/other.html
    sha256: 5e55c11f8ca5c59302f5486df066467a2ae76eac40a26e426ce1ed67f6dc56be
    role: context
  - path: pages/category/physiology.html
    sha256: 5a34093e2f96403db5cd246b43925c32c2b3c757be52ff0986a9f0933f8f6af8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: aa68da201faa8e1d650b7018ab6deb1944e7a85624bbbd3e654e066a97677fea
    role: context
  - path: pages/category/upper.html
    sha256: 937542996d19e2dc5d8de7c96fd424b741aaac934834362745960b081c15b825
    role: context
  - path: pages/data/traits.json
    sha256: b713489803f0a67df3c523ee12a40724a35618a4d83e687c5222219bb0e501ee
    role: context
  - path: pages/graph.html
    sha256: 433932146c35f72ecc66fb57a9e94102505e0e533b4c2a6657afe96bfa280eb4
    role: context
  - path: pages/index.html
    sha256: fe57f1af2990534c4e533354c356eea807d01f2cd1198e2ca4846a14691b68fb
    role: context
  - path: pages/map.html
    sha256: 592910d70eab12b90417729eba2189564cd8f0d6f612ef370649824ef7b8bca8
    role: context
  - path: pages/sequence-map.html
    sha256: 54d525293a047a1e26462a422ad251980f1bdd8959e6424e12f56a3ebd240aca
    role: context
  - path: pages/traits/physiology/bacterial_flagellar_filament_internalization.html
    sha256: fabb3d939dba17ccd3928584e823a00a4d4e5ca1b6c7521972cf6aec7673708e
    role: context
  - path: pages/umap.html
    sha256: 377ae05a070dd477ef919818b09d7bb5153d45cdacce9d02d53af0d03c30ce5a
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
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
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: efd1971da6e34d7af576ba367ebc3fcbacfb24428a133fdb10fe891ffcbba008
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
  - path: research/bacterial_flagellar_filament_internalization-causal-research-2026-12-15.md
    sha256: 5478e107edd362b882e2bed44c58bd804dba954cb3495dbe92606418bcee3f36
    role: context
  - path: research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
    sha256: 180721fa36792a3b0bc0c7cd69a4ee09f3371a897a986a38634ed2cccddffdf9
    role: context
  - path: research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
    sha256: 08890c6659832b4ac2f9fa951487783c3382b8ce5504195356db89d6d1dc4893
    role: context
  - path: research/bacterial_flagellar_filament_internalization-identity-sources-2026-12-27.json
    sha256: 3a66a99be0631b78c2482320c9d0e2d6e6d580b4cb2147acda6d43d90aa358e2
    role: context
  - path: research/bacterial_flagellar_filament_internalization-position-research-2026-12-28.md
    sha256: 76933a241ee0356d4058ab5efc206620405c283f3bca47531e44edeea2a089e0
    role: context
  - path: research/bacterial_flagellar_filament_internalization-position-sources-2026-12-28.json
    sha256: 419d3747592231d4dd7878a80397de6697b5374f40dc2e9e294940b644b2bbcf
    role: context
  - path: research/bacterial_polar_flagellar_ejection-output-research-2026-12-27.md
    sha256: 815364d54623757e3a8e1d1f8421b4b151cc1d3e7a995c383d244993c3794e74
    role: context
  - path: research/bacterial_polar_flagellar_ejection-output-sources-2026-12-27.json
    sha256: b6a334cd50b1fb3db58067c5ff0ebf6a8d55c1f00df3804662639ccefd92cf77
    role: context
  - path: research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
    sha256: d848dbf291413795036cf1fc361bcaf10bf36d985fbeeb7df8a136f75df1743b
    role: context
  - path: research/traits/physiology/bacterial_flagellar_filament_internalization-source-verification.json
    sha256: 5ad954ddec31293e3c45a6d12eb8cdde21dae56d0351ccb36b2a17bb29665c8d
    role: context
  - path: reviews/structured/20261215T190734Z-bacterial-flagellar-withdrawal-mechanism-gap/review.md
    sha256: 3ce5560a1675fa952397d268ef80b131f44f5c2fb411115336d02151591cd0c6
    role: context
  - path: reviews/structured/20261215T190734Z-bacterial-flagellar-withdrawal-mechanism-gap/review.yaml
    sha256: c424f50932bc7ef344ea115659508f2cf869c5ef24cb6f70281b736bec3e4bb9
    role: context
  - path: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.md
    sha256: 6bd52e26b3840420b925bb2a6f5ef2c276b858e432e76d4ed72e87b92dad0eb8
    role: context
  - path: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.yaml
    sha256: 977958a0f7dc84d713770b706a1d1a4290caff9ad3dda7e949cba9b1b717fd5a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_bacterial_flagellar_filament_internalization_trait.py
    sha256: 078e7adc11022800e35901390d73e45b42e425504bf6ce2bade5365eb72e0e58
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
  - path: tests/test_add_bacterial_flagellar_filament_internalization_trait.py
    sha256: 8ff5514920f3b7b7f8b2bdc570de16cc31b9000133489ea37b226d8d7c7d9180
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
  target_id: traitmech:000735
  path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  label: bacterial flagellar filament internalization
  ownership_note: Check what the archived micrographs show about the position and
    continuity of the filament and whether the physical cause of its withdrawal can
    be assigned. Distinguish ejection from withdrawal.
checks:
- check_id: initial-validation
  name: initial validation
  status: passed
  required: true
  summary: LinkML validated the original record.
  target_ids:
  - traitmech:000735
  command: just validate data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-strict
  name: initial strict
  status: passed
  required: true
  summary: Strict validation accepted the original record.
  target_ids:
  - traitmech:000735
  command: just validate-strict data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-tests
  name: initial tests
  status: passed
  required: true
  summary: All 337 tests in the initial selection passed.
  target_ids:
  - traitmech:000735
  command: uv run --offline pytest -q --tb=short tests/test_validate_strict.py tests/test_audit_uniprot_grounding.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_predicate_domains.py
    tests/test_audit_discussion_anchors.py tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py
    tests/test_audit_causal_graphs.py tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py
    tests/test_audit_canonical_examples.py tests/test_write_validated_round_trip.py
    tests/test_curation_event.py
  exit_code: 0
  expected_exit_code: 0
- check_id: figure-comparison
  name: figure comparison
  status: passed
  required: true
  summary: Verified the source hashes, checked the two landmarks in each caption,
    compared the first two proteome panels and searched cached spreadsheets for the
    underlying protein comparisons.
  target_ids:
  - traitmech:000735
  command: python "$REVIEW_WORK/assess.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: entry-checks
  name: entry checks
  status: passed
  required: true
  summary: Matched four excerpts in the article texts and supplement. The trial rejected
    a missing reference and a nonstandard support value.
  target_ids:
  - traitmech:000735
  command: python "$REVIEW_WORK/curate.py" test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: corpus-validation
  name: corpus validation
  status: passed
  required: true
  summary: Strict validation found zero errors in 1,130 records.
  target_ids:
  - traitmech:000735
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: exact-synonyms
  name: exact synonyms
  status: passed
  required: true
  summary: Checked exact synonyms against the pinned local ontology. The report is
    unchanged.
  target_ids:
  - traitmech:000735
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: pathway-links
  name: pathway links
  status: passed
  required: true
  summary: Checked 20 links to pathway context.
  target_ids:
  - traitmech:000735
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: proposed-links
  name: proposed links
  status: passed
  required: true
  summary: The dry run proposed no record changes.
  target_ids:
  - traitmech:000735
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: graph-structure
  name: graph structure
  status: passed
  required: true
  summary: All nine structural warnings were on the existing baseline.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-domains
  name: predicate domains
  status: passed
  required: true
  summary: The predicate audit found no domain or range issues.
  target_ids:
  - traitmech:000735
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: evidence-snippets
  name: evidence snippets
  status: passed
  required: true
  summary: All 611 findings were on the baseline. None was for this record.
  target_ids:
  - traitmech:000735
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: uniprot
  name: uniprot
  status: passed
  required: true
  summary: The UniProt audit retained the previous report.
  target_ids:
  - traitmech:000735
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: node-grounding
  name: node grounding
  status: passed
  required: true
  summary: The dry run proposed no changes to node grounding.
  target_ids:
  - traitmech:000735
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-grounding
  name: predicate grounding
  status: passed
  required: true
  summary: The dry run proposed no changes to predicate grounding.
  target_ids:
  - traitmech:000735
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: proposals
  name: proposals
  status: passed
  required: true
  summary: All 616 proposed records passed the citation audit.
  target_ids:
  - traitmech:000735
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: biolink
  name: biolink
  status: passed
  required: true
  summary: Biolink coverage was unchanged.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: priority
  name: priority
  status: passed
  required: true
  summary: The priority rows are unchanged. The recommendation for this trait is still
    to build a graph.
  target_ids:
  - traitmech:000735
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: discussions
  name: discussions
  status: passed
  required: true
  summary: Only the open discussion on the cause of filament withdrawal changed in
    the export of 1,111 discussions.
  target_ids:
  - traitmech:000735
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: history
  status: passed
  required: true
  summary: The new event and record history passed validation.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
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
  - traitmech:000735
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: validation
  name: validation
  status: passed
  required: true
  summary: LinkML validated the revised record.
  target_ids:
  - traitmech:000735
  command: just validate data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: dashboard
  name: dashboard
  status: passed
  required: true
  summary: Regenerated the QC dashboard. The latest curation time changed.
  target_ids:
  - traitmech:000735
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 418 focused tests passed.
  target_ids:
  - traitmech:000735
  command: uv run --offline pytest -q --tb=short tests/test_curation_event.py tests/test_new_history_record.py
    tests/test_validate_history_links.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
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
  summary: History validation passed again after regeneration.
  target_ids:
  - traitmech:000735
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Strict validation accepted the revised record.
  target_ids:
  - traitmech:000735
  command: just validate-strict data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical
  name: canonical
  status: passed
  required: true
  summary: The structural check of canonical examples completed. Taxonomic resolution
    was checked separately.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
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
  - traitmech:000735
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  locator: Definition, HD100 example and discussion bacterial-flagellar-internalization-mechanism
  accessed_at: '2026-12-28T12:00:08Z'
  support: supports
  summary: The defining event is inward movement of at least part of an assembled
    filament into the periplasm of the same bacterium. The cause remains open.
  snapshot_sha256: 617af91ead54d8b4cc9e50a8e16b50e252da78e40f5003d69fee03ba088982df
- evidence_id: kaplan
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: Kaplan et al., PMID 37349588, Results on absorption and Discussion of the
    sheath
  accessed_at: '2026-12-28T12:00:08Z'
  support: partial
  summary: In attached cells part of the filament lies inside the cell envelope. The
    authors suggest that joining of sheath and outer membrane might push it inward.
  snapshot_sha256: 55647502b44500d195a015a8c97fa8812a7529c9b43e99afd2d26361f4e9ea7a
- evidence_id: junction
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: Kaplan et al., Figure 3a and b, main image, insets and segmentation
  accessed_at: '2026-12-28T12:00:08Z'
  support: partial
  summary: The hook and part of the filament are on the inside while another part
    extends out. Panel b interprets the same volume. The 100 nm mark on the main panel
    differs from the 50 nm caption in the manuscript.
  snapshot_sha256: dde1fc29702528dce06260cf655cadf43627ff37bf3a2047c100ad15becfc4a4
- evidence_id: outer
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: Kaplan et al., Figures S15A, S15B and S16A, PDF pages 23–26 including caption
    continuations
  accessed_at: '2026-12-28T12:00:08Z'
  support: partial
  summary: The printed distances from the P-ring to the outer membrane are about 11
    nm, 20 nm and 23 nm, respectively. The Results summarize the early separation
    as over 20 nm.
  snapshot_sha256: b3111bb29f9ca2b5cca99e9bdf42bdfcfd2ffa42c480ec14ea8afc6cdc19fe20
- evidence_id: inner
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: Kaplan et al., Figures S18 and S19A–F, PDF pages 28–30
  accessed_at: '2026-12-28T12:00:08Z'
  support: partial
  summary: In S18 the L-ring remains at the outer membrane and the internal motor
    lacks it. The 20 nm annotation in S19 spans the P-ring and MS-ring at the inner
    membrane.
  snapshot_sha256: b3111bb29f9ca2b5cca99e9bdf42bdfcfd2ffa42c480ec14ea8afc6cdc19fe20
- evidence_id: bulk
  kind: primary_source
  reference: DOI:10.1038/s42003-025-09010-x
  locator: Lai et al., PMID 41125861, Results on early abundance, statistical analysis,
    reference 38 and Supplementary Data 3 link
  accessed_at: '2026-12-28T12:00:08Z'
  support: partial
  summary: The authors report that Bd0604 and Bd0606 declined more than twofold at
    30 minutes compared with the starting mixture. They cite the Kaplan paper for
    withdrawal and direct readers to Supplementary Data 3 for individual contrasts.
  snapshot_sha256: 7326ac313be9079a31e7cf7089ec5a1f7302cf0ff5e2ce08db23873ddd02faa4
- evidence_id: panels
  kind: primary_source
  reference: DOI:10.1038/s42003-025-09010-x
  locator: Lai et al., Results on page 3 and Figure 3 on page 5, first and second
    panels
  accessed_at: '2026-12-28T12:00:08Z'
  support: partial
  summary: The first panel labels both proteins at 15 minutes. In the second panel
    the labels identify other proteins. The points without labels cannot be assigned
    to individual proteins by sight.
  snapshot_sha256: 4e070736208ab76b1c98744d19c1cdc5ed82cd575eecf333350e22288a0e656f
- evidence_id: comparison
  kind: record_content
  reference: research/bacterial_flagellar_filament_internalization-position-sources-2026-12-28.json
  locator: comparison.distances and comparison.abundance
  accessed_at: '2026-12-28T12:00:08Z'
  support: supports
  summary: The inventory distinguishes positions in frozen cells, the proposed force
    and an independent measurement of bulk protein abundance.
  snapshot_sha256: 419d3747592231d4dd7878a80397de6697b5374f40dc2e9e294940b644b2bbcf
- evidence_id: ejection
  kind: record_content
  reference: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
  locator: Graph polar_flagellar_ejection_pled_development, polar_ejection_developmental_release
    to polar_ejection_trait
  accessed_at: '2026-12-28T12:00:08Z'
  support: context_only
  summary: The PleD graph concerns release to the exterior in Caulobacter. It supplies
    no driver for inward movement in HD100.
  snapshot_sha256: dd55b722b1a076f3ddbe0b49e2cf25a85b88a7f4d7e1342fb33ecca3af514627
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.yaml
  locator: Finding on the cause of withdrawal in HD100
  accessed_at: '2026-12-28T12:00:08Z'
  support: context_only
  summary: The earlier review verified the strain assignment and kept the mechanism
    open. The present assessment concerns physical landmarks and supporting evidence
    for the direction of motion.
  snapshot_sha256: 977958a0f7dc84d713770b706a1d1a4290caff9ad3dda7e949cba9b1b717fd5a
assessments:
- assessment_id: endpoint
  area: scope
  topic: What counts as withdrawal?
  outcome: supported
  summary: The photographed filament extends into the cell body while an external
    segment remains visible. The record allows partial withdrawal and distinguishes
    it from ejection and digestion.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - record
  - junction
  - kaplan
  - ejection
- assessment_id: taxon
  area: grounding
  topic: Do both papers apply to the named organism?
  outcome: supported
  summary: Both studies identify HD100. The earlier strain check supports NCBITaxon:264462.
    The organism assignment alone cannot connect individual frozen cells to bulk protein
    samples.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - record
  - prior
  - kaplan
  - bulk
- assessment_id: landmarks
  area: quantity
  topic: Do the 20 nm annotations measure the same thing?
  outcome: supported
  summary: S15B uses the outer membrane as the second endpoint. S19 uses a component
    of the motor at the inner membrane. The two distances cannot be subtracted to
    estimate travel. Both can be read from printed annotations without recalibrating
    Figure 3.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - outer
  - inner
  - junction
  - comparison
- assessment_id: time
  area: consistency
  topic: Does Figure 3 independently verify the reported decrease at 30 minutes?
  outcome: unknown
  summary: Both names appear at 15 minutes. The 30-minute panel does not label either
    protein. A change between time points is possible. The magnitude reported in the
    text remains unverified against the individual values in Supplementary Data 3.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - bulk
  - panels
  - comparison
- assessment_id: citation
  area: provenance
  topic: What does the second study confirm independently?
  outcome: supported
  summary: Lai et al. report a proteome comparison across five biological replicates
    per condition. Their reference 38 points to Kaplan et al. for the physical event.
    This citation cannot count as an independent imaging replication.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - bulk
  - panels
  - kaplan
- assessment_id: amount
  area: evidence
  topic: Can abundance distinguish position from turnover?
  outcome: unknown
  summary: Total flagellin could stay constant during relocation of an assembled filament.
    A decline could accompany later turnover. Neither change would locate an assembled
    filament across the membrane.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - bulk
  - record
  - junction
  - comparison
- assessment_id: driver
  area: graph
  topic: What drives the filament into the periplasm?
  outcome: unknown
  summary: The images support the position of the motor and filament in separate specimens.
    They leave the proposed push by the sheath unresolved. No protein effect on inward
    motion follows from the abundance comparison. No physical or protein edge was
    added.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - record
  - outer
  - inner
  - junction
  - kaplan
  - bulk
  - prior
findings:
- finding_id: cause
  issue_key: filament-withdrawal-driver
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The force or molecular action driving filament withdrawal remains unresolved
  description: The two 20 nm measurements use different landmarks. The protein measurements
    give no compartment for an assembled filament. The evidence establishes the location
    of the filament but leaves the force or molecular action driving its withdrawal
    unresolved.
  target_ids:
  - traitmech:000735
  field_paths:
  - causal_graphs
  - discussions#bacterial-flagellar-internalization-mechanism
  evidence_ids:
  - record
  - kaplan
  - junction
  - outer
  - inner
  - bulk
  - panels
  - comparison
  - ejection
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    role: authoritative trait record
actions:
- action_id: check-cause
  description: Revisit the graph when a primary report connects a defined cause to
    inward movement of the assembled filament.
  finding_ids:
  - cause
  target_ids:
  - traitmech:000735
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the strain, condition and movement into the periplasm of the cell bearing
    the filament.
  - Distinguish direct evidence for a driver from static location or subsequent degradation.
    Apply the graph evidence checks appropriate to the documented cause.
  - Keep the two ring measurements separate. Verify individual protein values for
    the specified time point before interpreting a reported abundance change. Require
    independent evidence of location for a claim about filament movement.
links:
- research/bacterial_flagellar_filament_internalization-position-sources-2026-12-28.json
- research/bacterial_flagellar_filament_internalization-position-research-2026-12-28.md
- research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
- research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
- data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
- reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.yaml
limitations:
- The measurements come from published labels on different specimens. The scale discrepancy
  in Figure 3 precludes using that panel for calibration.
- Only a subset of the proteome points have names in the plot. Failure to identify
  an individual point leaves its magnitude and uncertainty open.
- Neither the tomograms nor bulk abundance measurements identify the driving force.
  This local review does not rule out other evidence.
- This author review used archived material only. The text, Figure 3 and supplement
  of the microscopy study are parts of one publication. Raw tomograms and movies were
  outside scope. The offline product check skipped 122 pairs without adapters.
tags:
- microbiology
- flagella
- microscopy
```
