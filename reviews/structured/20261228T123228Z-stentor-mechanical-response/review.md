# Does the Stentor experiment measure how often or how quickly cells shorten?

- Review: 20261228T123228Z-stentor-mechanical-response
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T12:22:13Z
- Finished UTC: 2026-12-28T12:32:28Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Sfi1-1 contributes to the likelihood of shortening during pipetting and to timely completion after a tap. The graph separates these experiments. The reported percentages and errors permit either trial count when groups may contain 49 to 51 cells per trial. The original panels and trial-level observations remain unresolved.

## Scope And Provenance

Review the two mechanical responses and the limits on assigning their dependence on Sfi1-1.

Selection: The previous graph combined two stimuli and two outcomes in one mechanical branch.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ae4240a9a0d95b9901fdf47d482282b66d572c12.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000728 | data/traits/physiology/cell_body_contraction.yaml | maintained | cell-body contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000728 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000728 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000728 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000728 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000728 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000728 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000728 | The discussion now shows how the assumed number of cells per trial affects the count comparison. All 1,110 other discussions are unchanged. |
| validate history | passed | True | traitmech:000728 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000728 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000728 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000728 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000728 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000728 | All 405 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000728 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000728 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000728 | All 1,001 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000728 | All 45 checks of discussion links and data, curation history and snippet verification passed. Some also ran in the focused suite. |
| counts | passed | True | traitmech:000728 | Compared integer response counts at a fixed size of 50 and checked possible trial proportions with 49 to 51 cells per trial. Cross-checked the fixed-size results by a second enumeration. |
| candidate | passed | True | traitmech:000728 | The trial passed. The validator rejected a missing reference, an invalid support value, a physical driver on this mechanistic graph and an unknown node type. |
| source check | passed | True | traitmech:000728 | The seven excerpts match the manuscript. I compared the percentages and errors with each reported trial count. Neither the trial count nor the original statistical analysis could be recovered. |
| rendered | passed | True | traitmech:000728 | The page contains nine connected nodes, ten cited edges and the updated discussion. Both reference protein rows and all three examples are unchanged. The corpus export differs in one record. |
| taxonomy | passed | True | traitmech:000728 | The local database version and file metadata match the earlier checksum receipt. All 1,001 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000728 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000728 | All 136 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000728 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000728 | Both versions give the same 20 recommendations for pH and salinity traits. Only the cell-body contraction row changes. Only its node and edge counts change. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which response does Sfi1-1 support?

graph: supported. Targets: traitmech:000728.

A smaller fraction of cells contracted after depletion of Sfi1-1. Both the Results and the caption put this fraction below the control value. Neither provides a breakdown by whether cells were attached or free. The graph gives the direction of the contribution.

### When does the clock start after a tap?

graph: supported. Targets: traitmech:000728.

The clock starts when shortening begins. The 55.5 and 152.44 ms values compare controls with the Sfi1-1 group. They cannot establish a delay before onset. The reported pause in a teardrop shape concerns a subset in the Sfi1-2 comparison.

### Can the rounded summaries identify the number of trials?

quantity: unknown. Targets: traitmech:000728.

An equal trial size of 50 fails even for some group means. Relaxing the assumption by a single cell in either direction permits both trial counts for each mean and SEM. The integer counts in this calculation describe possibilities. The actual denominators, trial grouping and weighting are unknown.

### Can the reported tests distinguish the two accounts?

consistency: unknown. Targets: traitmech:000728.

Under equal trial counts per group, the standard error of the difference combines the two reported SEMs in quadrature. Allowing rounding still leaves the independent equal-variance p values outside the printed intervals. The input observations and any pairing are unresolved.

### Which protein does the graph identify?

grounding: supported. Targets: traitmech:000728.

The paper and the entry both identify SteCoe_17904. The retained reference exemplifies Sfi1-1 without authenticating the full experimental sequence. Reciprocal effects prevent independent assignment of the other two paralogs. The contraction assays leave the source of force open.

### Can the electrical denominator be used for the mechanical observations?

scope: supported. Targets: traitmech:000728.

The authors apply a full-response criterion in the electrical recordings. They describe the pipetting result as a fraction that contracted. The timing observation follows cells after movement began. These groups cannot be pooled or assumed to contain the same cells.

## Findings

### yan-original-asset-assessment: Trial counts and original images for the Stentor contraction study remain unresolved

major / open / confirmed; issue key: cell-body-contraction-yan-original-asset-assessment.

Both trial counts in Figure 6B are compatible with modest variation in the number of cells per trial. The reported tests leave the sampling units open. The original Figure 6 images, supplementary controls and movie identities still require verification. The earlier questions about spreads in C and the control in J remain open.

## Recommended Actions And Acceptance Checks

### inspect-yan-original-assets

Obtain the exact final-paper original figures and supplementary controls through legal access and reassess the bounded contributions.

- Verify the original publication and the identity of the images. Inspect the figure panels, captions and supplementary controls.
- Resolve or explicitly retain the antibody, cross-RNAi, trial-count and caption limits without promoting reference sequences to authenticated assay-stock proteins.
- Save a new linked scientific review with this same issue key and predecessor identity. Apply any necessary record correction through the guarded writer, both histories, maintained regeneration and full QC.
- Do not close the gap from source registration, deterministic validation, or this preparation alone.
- Verify the analysis units and spread convention in C, the control in J and the identity and stimulus of the movie cited in the electrical observations. Keep any unresolved discrepancies explicit.
- For panel B, verify the number of trials, the numerator and denominator in each group and the way the trials were combined. Check which observations entered the tests and whether they were paired.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cell_body_contraction.yaml; Graph bodycon_stentor_protein_contributions and the open discussion of the experiments | supports | The graph now has two distinct mechanical branches. The separate electrical branch retains its two protein contributions. |
| response | DOI:10.1016/j.cub.2026.06.062; Yan et al. (2026), Results on pipetting and STAR Methods, Pipetting Assay | supports | The authors report a response in 86.7% of controls and 24.3% in the Sfi1-1 comparison. The Results describe four trials with approximately 50 cells. Each cell was scored once. |
| caption | DOI:10.1016/j.cub.2026.06.062; Yan et al. (2026), Figure 6B caption and statistical Methods | supports | The caption gives three independent trials and a count of 50. It identifies the error bars as standard errors. The Methods mention Student’s t test without settling which observations entered it. |
| tap | DOI:10.1016/j.cub.2026.06.062; Yan et al. (2026), Results and Figure 6C, High-Speed Contraction Assay | supports | The authors report longer intervals between the onset and end of shortening in both the Sfi1-1 and Sfi1-2 comparisons after a tap. Some cells paused before reaching a compact shape. |
| specificity | DOI:10.1016/j.cub.2026.06.062; Yan et al. (2026), Results on the assignment of Sfi1 family members, antibody checks and contraction | supports | The paper assigns SteCoe_17904 to Sfi1-1. The authors describe reciprocal depletion in the Sfi1-2 and Sfi1-3 comparisons. The manuscript text alone cannot independently confirm the controls. |
| electrical | DOI:10.1016/j.cub.2026.06.062; Yan et al. (2026), Results on electrical responses and captions of Figure 6D–L | supports | The electrical experiment counted full responses and measured the length ratio among cells that shortened fully or partly. The study could not time that shortening. |
| sequence | https://rest.uniprot.org/uniprotkb/A0A1R2BY91.json; UniProtKB A0A1R2BY91, entry 14, sequence 1 | supports | The unreviewed 3,739-residue protein in WM001 reference proteome UP000187209 carries the locus SteCoe_17904. The study used a separate laboratory stock. |
| counts | research/cell_body_contraction-pipetting-sources-2026-12-28.json; trial_count_check and comparison by number of trials | supports | The two fractional percentages 24.3 and 46.3 cannot arise from equal trial sizes of 50 under either trial count. Allowing 49 to 51 cells permits all four mean and error pairs for either count, considering each group separately. |
| tests | research/cell_body_contraction-pipetting-research-2026-12-28.md; Conditional two-sided tests and rounding limits | supports | Neither set of independent equal-variance tests reproduces the printed p values from the displayed summaries. Both give the same threshold decisions as the caption at 0.05. |
| prior | reviews/structured/20261227T202502Z-stentor-shortening-measures/review.yaml; Open finding on Figure 6, the movie links and the supplementary controls | context_only | The earlier review separated the duration of shortening from movement onset and noted the unresolved trial count and unavailable assets. |

## Limits And Additional Notes

- This self-review used article text and captions. The original Figure 6 image, supplemental controls and movies were unavailable. A local search included ignored files and nested archive names. Uncached objects or files with other names may escape it.
- The arithmetic tests specified interpretations of rounded summaries. It does not recover trial counts or raw observations.
- The reference sequence belongs to WM001. The source of force and any mediation by changes in cortical organization remain unresolved.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T123228Z-stentor-mechanical-response
kind: record
repository: CultureBotAI/TraitMech
title: Does the Stentor experiment measure how often or how quickly cells shorten?
started_at: '2026-12-28T12:22:13Z'
finished_at: '2026-12-28T12:32:28Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the observations against the two revised
    branches and tested the implications of the reported percentages, errors and trial
    counts.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Sfi1-1 contributes to the likelihood of shortening during pipetting and to
  timely completion after a tap. The graph separates these experiments. The reported
  percentages and errors permit either trial count when groups may contain 49 to 51
  cells per trial. The original panels and trial-level observations remain unresolved.
scope:
  description: Review the two mechanical responses and the limits on assigning their
    dependence on Sfi1-1.
  selection: The previous graph combined two stimuli and two outcomes in one mechanical
    branch.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000728
  exclusions:
  - target: Other ciliate species
    reason: This comparison concerns the Stentor observations in Figure 6.
source:
  git_revision: ae4240a9a0d95b9901fdf47d482282b66d572c12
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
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
    sha256: f19b8d75cafd1d6b9feaf7fd5a644dcbd1d44e9123ff82216a1ae68c20ba6a6b
    role: context
  - path: app/discussions/data.js
    sha256: f5aa1681b92be54b30ccd6bbf9e7421abca81937094af7034ce8913d83b15ac5
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 72d722b53e33cb66fe902e795999d07f8be2e0374bb1c8b71ba63f78bd4b42d3
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: 0e03480a11362f58fdb64e0c8a48b3f5a176fc2596d45c133f6ee5376d468cc9
    role: target
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 7f63aefce5c5392c4282ad06e76a395084a3423dbf1581c7d110d110c1306ef8
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 14d3c98515af0e9a2d30468db06ca669269b6d21aa2fe8f1ca4d8f1faeb6f57e
    role: context
  - path: data/traits/physiology/stalk_contraction.yaml
    sha256: abdb5e4362d1a3b26c0fd27d1afe8bb7547635cf7d985b24f22958f7a74944e2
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
  - path: history/records/cell_body_contraction/2026-10-14T173532Z-codex-c9af70.yaml
    sha256: defd3d917ca15678d1f8a62ebcdd1355b385607ad595729bcf0e9f071eb30038
    role: context
  - path: history/records/cell_body_contraction/2026-10-14T175927Z-codex-09ab48.yaml
    sha256: c7bf5a1d09f3e269900fe4776134b4ecaec9c9fdf078b1479cc11b6c67de24d6
    role: context
  - path: history/records/cell_body_contraction/2026-10-14T185654Z-codex-d5ad35.yaml
    sha256: f8a41772bbf07d728e6b99c075741522a069e897a4403d49cb12d3b76ffb44f5
    role: context
  - path: history/records/cell_body_contraction/2026-10-14T190521Z-codex-9d794a.yaml
    sha256: eb998e1af17a67d234ddcab7d8acfdc82472691a44d7c5a52ecaebd102fa08ac
    role: context
  - path: history/records/cell_body_contraction/2026-10-14T223940Z-codex-c0f579.yaml
    sha256: 5de1b4c2948160eb6cc77a2af4fae3a2454807ea0084dabb78c7cd731461c7f1
    role: context
  - path: history/records/cell_body_contraction/2026-12-15T214645Z-codex-7980b8.yaml
    sha256: 823a6a67d5fee00a1d3d41c4d7f96325143e2e9f2961da196d0d490d65be1425
    role: context
  - path: history/records/cell_body_contraction/2026-12-27T155346Z-codex-2d3f78.yaml
    sha256: 30c9d1da83eaee54ffc525100ff57156c753caa5d086a118dc05c94825ed1722
    role: context
  - path: history/records/cell_body_contraction/2026-12-27T201759Z-codex-790ec1.yaml
    sha256: 55aedc159930ef3766c64c63074d228f16b46432e7c35097ee233706d3145cbf
    role: context
  - path: history/records/cell_body_contraction/2026-12-28T122504Z-codex-4585ea.yaml
    sha256: 0f3bf774f4433c8aed45f293a8c8314e081137c80efb7148e6d25cabd59ebb6b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 5cc3fa3e13ac35c9dc0b4d7c6311be2bc2526a44e769af87d26b466e8417dec5
    role: context
  - path: pages/category/ecology.html
    sha256: 4a49bfa5d57449fd59cd7bbf9e2a89c46ad2f47ea8630aa02c905d4f842ea3e6
    role: context
  - path: pages/category/environment.html
    sha256: 400c159b9137af738d5cf5bb2aa201a87858702516a46411d0d5b1d9124fd438
    role: context
  - path: pages/category/genomics.html
    sha256: 3bb2f24a34c65f9e1b3a839595484bd6d976d674a7d95ce02f71a346472bc9c3
    role: context
  - path: pages/category/metabolism.html
    sha256: add1b5b91ebfd310bea6603beadad85665717609a7235dce16eeed985f9b252f
    role: context
  - path: pages/category/morphology.html
    sha256: 817682ed086aea8ae66a4ab24cec0c11225fb46c810cf534f2322b49c019dacc
    role: context
  - path: pages/category/observation.html
    sha256: f05607f8cfb48bbf07e925723f04be6f5800cc3dd865a257f4c91b2492c0a225
    role: context
  - path: pages/category/other.html
    sha256: a1aa22fc739b4b875a2aed7fa2482e8e52520373280313ad52ecb8bd29a4f42b
    role: context
  - path: pages/category/physiology.html
    sha256: 46f5789e020d7185e02e31bc74e5f7e09bbf9535e010acd76a71d976da6790f2
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 21ad8f699222950d41fddd267954fdce6a5510cded27b7dc8ac7b15dd3257017
    role: context
  - path: pages/category/upper.html
    sha256: dae7d49f0489a66bf00e4684b210a2a3d6f100a175935287d36dc8ae7bba7780
    role: context
  - path: pages/data/traits.json
    sha256: a360b61db51ea9856bd158fb9a9e8c17c91ced652457e4045087c90fd12f5da3
    role: context
  - path: pages/graph.html
    sha256: 664a3b7443ca921f8391c7ed124804b3b0e434d4fcf7f8f83a6c0e0d11b2b82e
    role: context
  - path: pages/index.html
    sha256: b02bdbe6f8ca7804ad30a574c757308bf00a2a729f4e754251fa11a9dea5e149
    role: context
  - path: pages/map.html
    sha256: 70775877c1cf7e2a8e6f8a4b7158fb45edbe5853c64a993eab3d67d4971e4f61
    role: context
  - path: pages/sequence-map.html
    sha256: 3b07cd5775953a0d1f0ea5ac61a472c3acfa250176c3e9f9e459b275527bb24f
    role: context
  - path: pages/traits/physiology/cell_body_contraction.html
    sha256: c8a3038d04dab4a45eb5d3f371e500ddb66a67ecc5deb3feb9ede3d9ae121159
    role: context
  - path: pages/umap.html
    sha256: 989b1307307ba1bc3dbe6b618c146d82c4616d54ee6f8e744ec9108f29cd55c3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 01f382090acc22dd5b4c7d634f14aa34aed4283402c591b3a0fcc5d0dbc237ab
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 14fa1e49801ca08508f77163d46c3dabe8e800b8aa1525f723514ac8ffbc8853
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 250e5e5cbf0493e0fcc7ee90d091a64c4aba18cc6af8ed1e7057617354b04802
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
  - path: research/cell_body_contraction-causal-research-2026-12-15.md
    sha256: 6b5dd519dad24590d5ae40224300e4d7fdf74c45d817f3ea4be59dbebee37e54
    role: context
  - path: research/cell_body_contraction-causal-sources-2026-12-15.json
    sha256: e375577b7437ab965b53228b590e56a8ab5459accac7d5ec2aa3c4c639bf0581
    role: context
  - path: research/cell_body_contraction-endpoints-research-2026-12-27.md
    sha256: 4c16ecdce80173109d2473c15dd0c80f629065e7254ed0663f26afeefc4ec40c
    role: context
  - path: research/cell_body_contraction-endpoints-sources-2026-12-27.json
    sha256: df5b1b9f334a5d8fb356b4ab2c11bcb0be4bb0c3b159b9fcd57f5a61bd4bbc38
    role: context
  - path: research/cell_body_contraction-pipetting-research-2026-12-28.md
    sha256: cc1d6d44b17a1b1d85196213b47b86fc1a2c8ea68c5cb3e63aea14f2d081fb39
    role: context
  - path: research/cell_body_contraction-pipetting-sources-2026-12-28.json
    sha256: 1c2b84b154f1d153eda9e5a67f298938045db06fc73a65d18645c70e80e59042
    role: context
  - path: research/cell_body_contraction-spirostomum-research-2026-12-27.md
    sha256: 35aaaea66f0be46f8a397d767431b7a42ca71f64e93a9166919e3f1b46ad0364
    role: context
  - path: research/cell_body_contraction-spirostomum-sources-2026-12-27.json
    sha256: a5a3c94afeaff821b2991be14742e840dc83361d4c1d5b6a8801e2ea8b979e64
    role: context
  - path: research/cellular_contraction-axopodia-research-2026-12-27.md
    sha256: 84077e0bfff510d99123e9231281471cb1d1ab23fb6da8fd05f0aa64c3ce22c3
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: reviews/structured/20261215T223331Z-cell-body-contraction-stentor-contributions/review.yaml
    sha256: 248f9c20b610738534c939d9f42430027350036912b86c31df3f9750d5b435ac
    role: context
  - path: reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml
    sha256: 7baf70a13fbf29e0ba52d32133ec939cdc6e534b325c79ae2c90ef72c9fd1a70
    role: context
  - path: reviews/structured/20261227T160010Z-ciliate-body-shortening/review.md
    sha256: c85702c8fac6502be9b0a8b903d0a1551ef6c99cc8fe58f76ebbb019722eb681
    role: context
  - path: reviews/structured/20261227T160010Z-ciliate-body-shortening/review.yaml
    sha256: 280abe03f0cf9d2d0b50db164806079827057a5aec1b218f0a164267109a675c
    role: context
  - path: reviews/structured/20261227T202502Z-stentor-shortening-measures/review.md
    sha256: 4885968f74118f867f6e2314ddfb9cd1269b2313225191525b4c85a8a03387cb
    role: context
  - path: reviews/structured/20261227T202502Z-stentor-shortening-measures/review.yaml
    sha256: 7eb63b044c5d9b873838c310aded9db99c2fe6a17b6c26d375912b79d57598bb
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_cell_body_contraction_trait.py
    sha256: 9b3d4fa868124764410a5d47145a2398ed0e1fa2c61ca5463f1695839e0b7c8f
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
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
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_cell_body_contraction_trait.py
    sha256: 6bc91e9fdb3db3d758ef7095a8e666d78c3d8157a0ba3dadac0cc2ec7539466b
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
  - path: tests/test_refine_cellular_contraction_proposal.py
    sha256: 60ea993ea1c68b544a16b3abfc558046e0a10d027967a63206caa3e7395fbf66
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
  target_id: traitmech:000728
  path: data/traits/physiology/cell_body_contraction.yaml
  label: cell-body contraction
  ownership_note: Separate response after pipetting from time to complete shortening
    after a tap in Stentor. Check the trial summaries in Figure 6B and preserve the
    unresolved limits on interpreting the experiments.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000728
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion now shows how the assumed number of cells per trial affects
    the count comparison. All 1,110 other discussions are unchanged.
  target_ids:
  - traitmech:000728
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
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
  - traitmech:000728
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
  - traitmech:000728
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000728
  command: just validate data/traits/physiology/cell_body_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000728
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 405 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_add_cell_body_contraction_trait.py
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
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000728
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000728
  command: just validate-strict data/traits/physiology/cell_body_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 1,001 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000728
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 checks of discussion links and data, curation history and snippet
    verification passed. Some also ran in the focused suite.
  target_ids:
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: counts
  name: counts
  status: passed
  required: true
  summary: Compared integer response counts at a fixed size of 50 and checked possible
    trial proportions with 49 to 51 cells per trial. Cross-checked the fixed-size
    results by a second enumeration.
  target_ids:
  - traitmech:000728
  command: python "$REVIEW_WORK/denominators.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing reference, an invalid
    support value, a physical driver on this mechanistic graph and an unknown node
    type.
  target_ids:
  - traitmech:000728
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The seven excerpts match the manuscript. I compared the percentages and
    errors with each reported trial count. Neither the trial count nor the original
    statistical analysis could be recovered.
  target_ids:
  - traitmech:000728
  command: Check the published observations, captions and video descriptions in the
    archived XML
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page contains nine connected nodes, ten cited edges and the updated
    discussion. Both reference protein rows and all three examples are unchanged.
    The corpus export differs in one record.
  target_ids:
  - traitmech:000728
  command: Compare the graph, evidence, examples, discussion and reports with the
    source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database version and file metadata match the earlier checksum
    receipt. All 1,001 examples resolve. All 88 label differences on other records
    are identical before and after the change.
  target_ids:
  - traitmech:000728
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000728
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 136 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000728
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
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the cell-body contraction row changes. Only its node and edge counts change.
    The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000728
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cell_body_contraction.yaml
  locator: Graph bodycon_stentor_protein_contributions and the open discussion of
    the experiments
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The graph now has two distinct mechanical branches. The separate electrical
    branch retains its two protein contributions.
  snapshot_sha256: 0e03480a11362f58fdb64e0c8a48b3f5a176fc2596d45c133f6ee5376d468cc9
- evidence_id: response
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: Yan et al. (2026), Results on pipetting and STAR Methods, Pipetting Assay
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The authors report a response in 86.7% of controls and 24.3% in the Sfi1-1
    comparison. The Results describe four trials with approximately 50 cells. Each
    cell was scored once.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: caption
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: Yan et al. (2026), Figure 6B caption and statistical Methods
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The caption gives three independent trials and a count of 50. It identifies
    the error bars as standard errors. The Methods mention Student’s t test without
    settling which observations entered it.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: tap
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: Yan et al. (2026), Results and Figure 6C, High-Speed Contraction Assay
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The authors report longer intervals between the onset and end of shortening
    in both the Sfi1-1 and Sfi1-2 comparisons after a tap. Some cells paused before
    reaching a compact shape.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: specificity
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: Yan et al. (2026), Results on the assignment of Sfi1 family members, antibody
    checks and contraction
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The paper assigns SteCoe_17904 to Sfi1-1. The authors describe reciprocal
    depletion in the Sfi1-2 and Sfi1-3 comparisons. The manuscript text alone cannot
    independently confirm the controls.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: electrical
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: Yan et al. (2026), Results on electrical responses and captions of Figure
    6D–L
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The electrical experiment counted full responses and measured the length
    ratio among cells that shortened fully or partly. The study could not time that
    shortening.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: sequence
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/A0A1R2BY91.json
  locator: UniProtKB A0A1R2BY91, entry 14, sequence 1
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The unreviewed 3,739-residue protein in WM001 reference proteome UP000187209
    carries the locus SteCoe_17904. The study used a separate laboratory stock.
  snapshot_sha256: e41c8e1ca3767b787e52f40fa206b54899ce1e49e0a21edb98a29e28dc529864
- evidence_id: counts
  kind: validation
  reference: research/cell_body_contraction-pipetting-sources-2026-12-28.json
  locator: trial_count_check and comparison by number of trials
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: The two fractional percentages 24.3 and 46.3 cannot arise from equal trial
    sizes of 50 under either trial count. Allowing 49 to 51 cells permits all four
    mean and error pairs for either count, considering each group separately.
  snapshot_sha256: 1c2b84b154f1d153eda9e5a67f298938045db06fc73a65d18645c70e80e59042
- evidence_id: tests
  kind: record_content
  reference: research/cell_body_contraction-pipetting-research-2026-12-28.md
  locator: Conditional two-sided tests and rounding limits
  accessed_at: '2026-12-28T12:32:28Z'
  support: supports
  summary: Neither set of independent equal-variance tests reproduces the printed
    p values from the displayed summaries. Both give the same threshold decisions
    as the caption at 0.05.
  snapshot_sha256: cc1d6d44b17a1b1d85196213b47b86fc1a2c8ea68c5cb3e63aea14f2d081fb39
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T202502Z-stentor-shortening-measures/review.yaml
  locator: Open finding on Figure 6, the movie links and the supplementary controls
  accessed_at: '2026-12-28T12:32:28Z'
  support: context_only
  summary: The earlier review separated the duration of shortening from movement onset
    and noted the unresolved trial count and unavailable assets.
  snapshot_sha256: 7eb63b044c5d9b873838c310aded9db99c2fe6a17b6c26d375912b79d57598bb
assessments:
- assessment_id: pipetting
  area: graph
  topic: Which response does Sfi1-1 support?
  outcome: supported
  summary: A smaller fraction of cells contracted after depletion of Sfi1-1. Both
    the Results and the caption put this fraction below the control value. Neither
    provides a breakdown by whether cells were attached or free. The graph gives the
    direction of the contribution.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - response
  - caption
  - specificity
- assessment_id: duration
  area: graph
  topic: When does the clock start after a tap?
  outcome: supported
  summary: The clock starts when shortening begins. The 55.5 and 152.44 ms values
    compare controls with the Sfi1-1 group. They cannot establish a delay before onset.
    The reported pause in a teardrop shape concerns a subset in the Sfi1-2 comparison.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - tap
  - prior
- assessment_id: trials
  area: quantity
  topic: Can the rounded summaries identify the number of trials?
  outcome: unknown
  summary: An equal trial size of 50 fails even for some group means. Relaxing the
    assumption by a single cell in either direction permits both trial counts for
    each mean and SEM. The integer counts in this calculation describe possibilities.
    The actual denominators, trial grouping and weighting are unknown.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - response
  - caption
  - counts
- assessment_id: statistics
  area: consistency
  topic: Can the reported tests distinguish the two accounts?
  outcome: unknown
  summary: Under equal trial counts per group, the standard error of the difference
    combines the two reported SEMs in quadrature. Allowing rounding still leaves the
    independent equal-variance p values outside the printed intervals. The input observations
    and any pairing are unresolved.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - response
  - caption
  - counts
  - tests
- assessment_id: locus
  area: grounding
  topic: Which protein does the graph identify?
  outcome: supported
  summary: The paper and the entry both identify SteCoe_17904. The retained reference
    exemplifies Sfi1-1 without authenticating the full experimental sequence. Reciprocal
    effects prevent independent assignment of the other two paralogs. The contraction
    assays leave the source of force open.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - specificity
  - sequence
  - prior
- assessment_id: scope
  area: scope
  topic: Can the electrical denominator be used for the mechanical observations?
  outcome: supported
  summary: The authors apply a full-response criterion in the electrical recordings.
    They describe the pipetting result as a fraction that contracted. The timing observation
    follows cells after movement began. These groups cannot be pooled or assumed to
    contain the same cells.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - response
  - tap
  - electrical
  - prior
findings:
- finding_id: yan-original-asset-assessment
  issue_key: cell-body-contraction-yan-original-asset-assessment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Trial counts and original images for the Stentor contraction study remain
    unresolved
  description: Both trial counts in Figure 6B are compatible with modest variation
    in the number of cells per trial. The reported tests leave the sampling units
    open. The original Figure 6 images, supplementary controls and movie identities
    still require verification. The earlier questions about spreads in C and the control
    in J remain open.
  target_ids:
  - traitmech:000728
  field_paths:
  - causal_graphs[0]
  evidence_ids:
  - record
  - prior
  - response
  - caption
  - specificity
  - counts
  - tests
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cell_body_contraction.yaml
    role: authoritative trait record and source-assessment owner
  normalization_reason: Major denotes a missing required source-assessment component.
    The review stays partial and outside completed well-supported graph coverage.
actions:
- action_id: inspect-yan-original-assets
  description: Obtain the exact final-paper original figures and supplementary controls
    through legal access and reassess the bounded contributions.
  finding_ids:
  - yan-original-asset-assessment
  target_ids:
  - traitmech:000728
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cell_body_contraction.yaml
    role: authoritative trait record and source-assessment owner
  acceptance_checks:
  - Verify the original publication and the identity of the images. Inspect the figure
    panels, captions and supplementary controls.
  - Resolve or explicitly retain the antibody, cross-RNAi, trial-count and caption
    limits without promoting reference sequences to authenticated assay-stock proteins.
  - Save a new linked scientific review with this same issue key and predecessor identity.
    Apply any necessary record correction through the guarded writer, both histories,
    maintained regeneration and full QC.
  - Do not close the gap from source registration, deterministic validation, or this
    preparation alone.
  - Verify the analysis units and spread convention in C, the control in J and the
    identity and stimulus of the movie cited in the electrical observations. Keep
    any unresolved discrepancies explicit.
  - For panel B, verify the number of trials, the numerator and denominator in each
    group and the way the trials were combined. Check which observations entered the
    tests and whether they were paired.
links:
- research/cell_body_contraction-pipetting-sources-2026-12-28.json
- research/cell_body_contraction-pipetting-research-2026-12-28.md
- history/records/cell_body_contraction/2026-12-28T122504Z-codex-4585ea.yaml
- research/cell_body_contraction-endpoints-sources-2026-12-27.json
- research/cell_body_contraction-endpoints-research-2026-12-27.md
- data/traits/physiology/cellular_contraction.yaml
- data/traits/physiology/rapid_axopodial_contraction.yaml
- data/traits/physiology/stalk_contraction.yaml
- reviews/structured/20261227T202502Z-stentor-shortening-measures/review.yaml
limitations:
- This self-review used article text and captions. The original Figure 6 image, supplemental
  controls and movies were unavailable. A local search included ignored files and
  nested archive names. Uncached objects or files with other names may escape it.
- The arithmetic tests specified interpretations of rounded summaries. It does not
  recover trial counts or raw observations.
- The reference sequence belongs to WM001. The source of force and any mediation by
  changes in cortical organization remain unresolved.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- physiology
```
