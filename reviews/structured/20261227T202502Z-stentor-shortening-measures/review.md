# What changes when Stentor shortens its cell body?

- Review: 20261227T202502Z-stentor-shortening-measures
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T20:14:34Z
- Finished UTC: 2026-12-27T20:25:02Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The mechanical observation measures time from the first movement to completion. The electrical observations distinguish the fraction responding fully from the extent of shortening among responders. The revised graph keeps these outcomes separate. Neither interpretation of the spreads in Figure 6C reproduces all the reported comparisons. The original panels and controls still need review.

## Scope And Provenance

Review the evidence for the two observations of whole-cell shortening and the placement of each protein contribution.

Selection: The earlier graph grouped measurements with different starting points and denominators under one response.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c269d68cd5669877d87739c33dc310d517b8c954.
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
| audit uniprot | passed | True | traitmech:000728 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000728 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000728 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000728 | The discussion now distinguishes the duration of shortening from the delay before the first movement. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000728 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000728 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000728 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000728 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000728 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000728 | All 405 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000728 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000728 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000728 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000728 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000728 | The trial passed. The validator rejected a missing reference, an invalid support value, a physical driver on this mechanistic graph and an unknown node type. |
| source check | passed | True | traitmech:000728 | All eight excerpts match. I compared the caption values under two interpretations of the spreads and checked the calculations with independent formulas. The source text leaves the unit of analysis and the video reference unresolved. |
| rendered | passed | True | traitmech:000728 | The page contains seven connected nodes, seven cited edges and the updated discussion. Both reference protein rows and all three examples are unchanged. The corpus export differs in one record. |
| taxonomy | passed | True | traitmech:000728 | The full SQLite file matches its pinned checksum. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000728 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000728 | All 131 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000728 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000728 | Both versions give the same 20 recommendations for pH and salinity traits. Only the cell-body contraction row changes. It now calls for work on synonyms and no longer flags a short graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### When does the clock start?

evidence: supported. Targets: traitmech:000728.

A longer duration means that shortening took longer to finish once it had begun. These observations cannot establish a change in the wait for a response. The trial counts in B concern a separate measurement.

### Can the two electrical outcomes be compared directly?

consistency: supported. Targets: traitmech:000728.

A partial response contributes to the length comparison and falls outside the numerator for full responses. Cells that did not shorten were excluded from the length comparison. A change in which cells respond could change the average length ratio among responders.

### Which links can each observation support?

graph: supported. Targets: traitmech:000728.

The Sfi1 comparisons support contributions to timing after mechanical stimulation and to full electrical responses. The centrin3 comparison supports a contribution to the electrical response. These paths leave open how much machinery the responses share. The observations cannot identify the source of force.

### Can one interpretation of the spreads explain both results?

evidence: concern. Targets: traitmech:000728.

Using standard deviations gives the reported timing pattern but also a small p value for the second length comparison. Standard errors give two nonsignificant length comparisons and remove both timing differences. The analysis units and spread conventions are unknown. The calculations establish neither a mistake in the paper nor equality of final lengths.

### Which comparisons need the original panels?

consistency: concern. Targets: traitmech:000728.

Panel I supports the direction of the centrin3 effect. The printed control in J would reverse the stated direction. The difference between three trials and four in B is unresolved. Neither number was silently corrected.

### Does the video list resolve the reference in the Methods?

evidence: unknown. Targets: traitmech:000728.

S1 concerns localization. S2 describes a full response to another stimulus. A reader cannot use the list to identify a movie of a full electrical response. The original panels, controls and video identities still need review.

## Findings

### yan-original-asset-assessment: Required original-asset assessment remains incomplete

major / open / confirmed; issue key: cell-body-contraction-yan-original-asset-assessment.

The manuscript distinguishes timing, response frequency and extent of shortening. The text and captions disagree on the trial count in B and the direction implied by the control in J. Panel C does not specify what the spreads represent. The video descriptions do not identify the electrical example cited in the Methods. The original panels and supplementary controls remain essential for assessing the comparisons and specificity.

## Recommended Actions And Acceptance Checks

### inspect-yan-original-assets

Obtain the exact final-paper original figures and supplementary controls through legal access and reassess the bounded contributions.

- Verify publication and asset identity. Inspect original figure pixels, captions and supplementary controls rather than a challenge response or metadata-only retrieval.
- Resolve or explicitly retain the antibody, cross-RNAi, trial-count and caption limits without promoting reference sequences to authenticated assay-stock proteins.
- Save a new linked scientific review with this same issue key and predecessor identity. Apply any necessary record correction through the guarded writer, both histories, maintained regeneration and full QC.
- Do not close the gap from source registration, deterministic validation, or this preparation alone.
- Verify the analysis units and spread convention in C, the control in J and the identity and stimulus of the movie cited in the electrical observations. Keep any unresolved discrepancies explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cell_body_contraction.yaml; Cell-body contraction, graph and discussion of evidence | supports | Two observations of the same phenotype have separate paths to the trait. The two protein examples retain their earlier limits on strain attribution. |
| mechanical | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Results and Figure 6A–B | supports | The authors describe the change in whole-cell shape. The Results report four trials for one response count and the caption reports three. |
| duration | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Results and Figure 6C | supports | The timed interval begins with the first movement and ends at completion. The authors report longer intervals for both Sfi1 comparisons. |
| extent | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Figure 6C and statistical methods | supports | The caption calls both length comparisons nonsignificant. It reports counts and spreads for length ratios and timing without defining the uncertainty in C. |
| electrical | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Results and Figure 6D–H | supports | The investigators counted full electrical responses and separately measured lengths in complete and partial responders. Their recordings could not resolve the duration. |
| centrin | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Results and Figure 6I–L | supports | The centrin3 comparison in I shows fewer complete responses. The control value in J conflicts with the stated direction. The authors group the technical repeats within biological replicates. |
| movies | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Methods on electrical responses and supplementary descriptions of Videos S1–S4 | supports | The Methods point to S1. The supplementary list describes localization in S1 and three mechanically evoked responses in S2 through S4. |
| calculations | research/cell_body_contraction-endpoints-sources-2026-12-27.json; Comparison of the two interpretations of panel C | supports | The source inventory preserves the displayed inputs, counts and conditional calculations for both pooled and Welch tests. Varying the inputs across the rounding corners preserved the pattern at the 0.05 level. |
| interpretation | research/cell_body_contraction-endpoints-research-2026-12-27.md; Duration, extent of shortening and response frequency | supports | Each measurement has a distinct starting point or population. The calculations show why the caption alone cannot settle the difference in final lengths. |
| prior | reviews/structured/20261227T160010Z-ciliate-body-shortening/review.yaml; Open finding on Figure 6 and supplementary controls | context_only | The earlier assessment documents the unavailable original assets, the trial count discrepancy and limits on interpreting reference sequences. |

## Limits And Additional Notes

- The archived article XML supplies the text, captions and descriptions. I could not inspect the original Figure 6 image, supplementary control panels or movies. The search included ignored files and nested archive names. It may miss unlabeled material, unavailable sources or unsupported archive formats.
- The conditional calculations assume independent comparisons using the displayed counts. Summary values cannot reveal pairing, sampling units, covariance or the conventions used for each quantity.
- The earlier review covers Spirostomum. I checked whether the revised Stentor claims fit the existing scope and retained the earlier limits on identifying proteins in the observed stock.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T202502Z-stentor-shortening-measures
kind: record
repository: CultureBotAI/TraitMech
title: What changes when Stentor shortens its cell body?
started_at: '2026-12-27T20:14:34Z'
finished_at: '2026-12-27T20:25:02Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the definitions of the measurements in
    the article with the graph, checked the figure and video descriptions and recalculated
    the comparisons under two assumptions about the spreads.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The mechanical observation measures time from the first movement to completion.
  The electrical observations distinguish the fraction responding fully from the extent
  of shortening among responders. The revised graph keeps these outcomes separate.
  Neither interpretation of the spreads in Figure 6C reproduces all the reported comparisons.
  The original panels and controls still need review.
scope:
  description: Review the evidence for the two observations of whole-cell shortening
    and the placement of each protein contribution.
  selection: The earlier graph grouped measurements with different starting points
    and denominators under one response.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000728
  exclusions:
  - target: Other ciliate species
    reason: This comparison concerns the Stentor observations in Figure 6.
source:
  git_revision: c269d68cd5669877d87739c33dc310d517b8c954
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
    sha256: 0b9d1a96390d87a854ae8fce153f1b7f9149210a05ffd683080aa0619e4f9994
    role: context
  - path: app/dashboard/priority.json
    sha256: e27571b1abacc084bf5c91d389579a4376d2616740dac3a43140cc55d67bd00b
    role: context
  - path: app/discussions/data.js
    sha256: b508d4190feb1e8bbe6232776fac0453c101d19b0aa50ba5f82064fbe8892147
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
    sha256: 2a3a5d9b2cb74c6364d75b38303b1d0ad610ced4a85a99800ab6b80a6dd5db8b
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: 226ca7e5d99aa031a9366309917e0c11b9d900731259e00a992c916e73152edf
    role: target
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 5518c6d7d975a078e61160691573fb888bbf4e14de7beebb8bdbf24a011c7d75
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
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
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: dd577e94b24295452985a6374bd4798924b669944280241346a6af50c5f7a541
    role: context
  - path: pages/category/ecology.html
    sha256: 647dfc6305e6410ab0ecc164c79da11e253dea36c1e0f095b2f12a33f3c660e5
    role: context
  - path: pages/category/environment.html
    sha256: c123518eabf8481a2df300c57642f06eb54925c5e4ceb32a8bad6359bdf21ba2
    role: context
  - path: pages/category/genomics.html
    sha256: 080ee4ec20dc04e7fd1556012bee361380f831d444c7b14e5c75b2d447e86f3d
    role: context
  - path: pages/category/metabolism.html
    sha256: b039f160da335e058068c549fdf865ff6a93b1155fcc9610c85771b2c7590f8f
    role: context
  - path: pages/category/morphology.html
    sha256: 4db5466ca085efa94e4aec5b6ac8f7c020c575e8bc773e57b450b40e67e53ab0
    role: context
  - path: pages/category/observation.html
    sha256: b4ee311c76a136ac7f78d35ef137230f554ca6cd299fe51fc5cad707566c7acb
    role: context
  - path: pages/category/other.html
    sha256: 9f5cc5c271dfe683ee258eb8c6bd6300710685ef066a5666895fbd4b32ad08c4
    role: context
  - path: pages/category/physiology.html
    sha256: a9755e31df175ca45f9f7bb0c212866de6aed2d71a83783fe852469dac9b0dcf
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6ebbe7911d2e57ddd9f499d317b94a90b50253abbcbe15ec0c05aa31db07a231
    role: context
  - path: pages/category/upper.html
    sha256: b6725c775ce80823ba84908d23b861bac40d161cbe8800dd3547d61ecb52930a
    role: context
  - path: pages/data/traits.json
    sha256: 6d1d454512038c70fdf7103e72fdd20a5478ddfa2d2a1880a3df0a7367f90076
    role: context
  - path: pages/graph.html
    sha256: 41f5926085f2b84b66cdc345f221c11223161604061f25f54d1a4eaab7e2db6e
    role: context
  - path: pages/index.html
    sha256: aff742975ae9ffa32fca23f10a42e16ed512cd4b8277f459313b546e1676005a
    role: context
  - path: pages/map.html
    sha256: 6c1885a718460070ad74d189fb377ce1ca986de3540b7bdc0f07cc97c65b06e3
    role: context
  - path: pages/sequence-map.html
    sha256: e71241648f094463ba479c4be531777aa9406ada62cad5d09e103b3bf56821e0
    role: context
  - path: pages/traits/physiology/cell_body_contraction.html
    sha256: 94777c375968b8177f2130624cef109cb12fa67f8d3c636a1c5119f7234cbfa6
    role: context
  - path: pages/umap.html
    sha256: 032d72a178d08f45b79c10c71b2253e861bdc7dad54b87fc936139544d86ab6d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4189339f90d49b742048e25b7d113760ddc4833ed0f1657e047d828da6559603
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d45b34a406ab215eb8bb9afbba67de263c483a1dc7ffd5a0183655c860cc1a9c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: dcef656e87519edb2e01f5073b60a39a10928db19f4e3a5701fc8fa98a0e48d4
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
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
  ownership_note: Review the physical events represented in the Stentor graph. Separate
    response frequency, timing and extent using primary observations. Recheck local
    figure coverage and keep control limitations explicit.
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
  summary: The UniProt audit reported no findings for 642 uses.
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
  summary: The discussion now distinguishes the duration of shortening from the delay
    before the first movement. All 1,075 other discussions are unchanged.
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
  summary: All 979 examples passed structural checks. Taxon resolution was checked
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
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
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
  summary: All eight excerpts match. I compared the caption values under two interpretations
    of the spreads and checked the calculations with independent formulas. The source
    text leaves the unit of analysis and the video reference unresolved.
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
  summary: The page contains seven connected nodes, seven cited edges and the updated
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
  summary: The full SQLite file matches its pinned checksum. All 979 examples resolve.
    All 88 label differences on other records are identical before and after the change.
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
  summary: All 131 recorded inputs match the local source commit.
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
    Only the cell-body contraction row changes. It now calls for work on synonyms
    and no longer flags a short graph. The two assertions failed on the same lines
    for both revisions.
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
  locator: Cell-body contraction, graph and discussion of evidence
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: Two observations of the same phenotype have separate paths to the trait.
    The two protein examples retain their earlier limits on strain attribution.
  snapshot_sha256: 226ca7e5d99aa031a9366309917e0c11b9d900731259e00a992c916e73152edf
- evidence_id: mechanical
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Results and Figure 6A–B
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The authors describe the change in whole-cell shape. The Results report
    four trials for one response count and the caption reports three.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: duration
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Results and Figure 6C
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The timed interval begins with the first movement and ends at completion.
    The authors report longer intervals for both Sfi1 comparisons.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: extent
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Figure 6C and statistical methods
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The caption calls both length comparisons nonsignificant. It reports counts
    and spreads for length ratios and timing without defining the uncertainty in C.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: electrical
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Results and Figure 6D–H
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The investigators counted full electrical responses and separately measured
    lengths in complete and partial responders. Their recordings could not resolve
    the duration.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: centrin
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Results and Figure 6I–L
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The centrin3 comparison in I shows fewer complete responses. The control
    value in J conflicts with the stated direction. The authors group the technical
    repeats within biological replicates.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: movies
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Methods on electrical responses and supplementary descriptions
    of Videos S1–S4
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The Methods point to S1. The supplementary list describes localization
    in S1 and three mechanically evoked responses in S2 through S4.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: calculations
  kind: record_content
  reference: research/cell_body_contraction-endpoints-sources-2026-12-27.json
  locator: Comparison of the two interpretations of panel C
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: The source inventory preserves the displayed inputs, counts and conditional
    calculations for both pooled and Welch tests. Varying the inputs across the rounding
    corners preserved the pattern at the 0.05 level.
  snapshot_sha256: df5b1b9f334a5d8fb356b4ab2c11bcb0be4bb0c3b159b9fcd57f5a61bd4bbc38
- evidence_id: interpretation
  kind: record_content
  reference: research/cell_body_contraction-endpoints-research-2026-12-27.md
  locator: Duration, extent of shortening and response frequency
  accessed_at: '2026-12-27T20:25:02Z'
  support: supports
  summary: Each measurement has a distinct starting point or population. The calculations
    show why the caption alone cannot settle the difference in final lengths.
  snapshot_sha256: 4c16ecdce80173109d2473c15dd0c80f629065e7254ed0663f26afeefc4ec40c
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T160010Z-ciliate-body-shortening/review.yaml
  locator: Open finding on Figure 6 and supplementary controls
  accessed_at: '2026-12-27T20:25:02Z'
  support: context_only
  summary: The earlier assessment documents the unavailable original assets, the trial
    count discrepancy and limits on interpreting reference sequences.
  snapshot_sha256: 280abe03f0cf9d2d0b50db164806079827057a5aec1b218f0a164267109a675c
assessments:
- assessment_id: measurement
  area: evidence
  topic: When does the clock start?
  outcome: supported
  summary: A longer duration means that shortening took longer to finish once it had
    begun. These observations cannot establish a change in the wait for a response.
    The trial counts in B concern a separate measurement.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - mechanical
  - duration
- assessment_id: responders
  area: consistency
  topic: Can the two electrical outcomes be compared directly?
  outcome: supported
  summary: A partial response contributes to the length comparison and falls outside
    the numerator for full responses. Cells that did not shorten were excluded from
    the length comparison. A change in which cells respond could change the average
    length ratio among responders.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - electrical
  - centrin
  - interpretation
- assessment_id: separation
  area: graph
  topic: Which links can each observation support?
  outcome: supported
  summary: The Sfi1 comparisons support contributions to timing after mechanical stimulation
    and to full electrical responses. The centrin3 comparison supports a contribution
    to the electrical response. These paths leave open how much machinery the responses
    share. The observations cannot identify the source of force.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - duration
  - electrical
  - centrin
- assessment_id: uncertainty
  area: evidence
  topic: Can one interpretation of the spreads explain both results?
  outcome: concern
  summary: Using standard deviations gives the reported timing pattern but also a
    small p value for the second length comparison. Standard errors give two nonsignificant
    length comparisons and remove both timing differences. The analysis units and
    spread conventions are unknown. The calculations establish neither a mistake in
    the paper nor equality of final lengths.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - extent
  - calculations
  - interpretation
- assessment_id: caption
  area: consistency
  topic: Which comparisons need the original panels?
  outcome: concern
  summary: Panel I supports the direction of the centrin3 effect. The printed control
    in J would reverse the stated direction. The difference between three trials and
    four in B is unresolved. Neither number was silently corrected.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - centrin
  - mechanical
  - prior
- assessment_id: originals
  area: evidence
  topic: Does the video list resolve the reference in the Methods?
  outcome: unknown
  summary: S1 concerns localization. S2 describes a full response to another stimulus.
    A reader cannot use the list to identify a movie of a full electrical response.
    The original panels, controls and video identities still need review.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - movies
  - prior
  - electrical
findings:
- finding_id: yan-original-asset-assessment
  issue_key: cell-body-contraction-yan-original-asset-assessment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Required original-asset assessment remains incomplete
  description: The manuscript distinguishes timing, response frequency and extent
    of shortening. The text and captions disagree on the trial count in B and the
    direction implied by the control in J. Panel C does not specify what the spreads
    represent. The video descriptions do not identify the electrical example cited
    in the Methods. The original panels and supplementary controls remain essential
    for assessing the comparisons and specificity.
  target_ids:
  - traitmech:000728
  field_paths:
  - causal_graphs[0]
  evidence_ids:
  - record
  - prior
  - mechanical
  - extent
  - calculations
  - centrin
  - movies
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
  - Verify publication and asset identity. Inspect original figure pixels, captions
    and supplementary controls rather than a challenge response or metadata-only retrieval.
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
links:
- research/cell_body_contraction-endpoints-sources-2026-12-27.json
- research/cell_body_contraction-endpoints-research-2026-12-27.md
- history/records/cell_body_contraction/2026-12-27T201759Z-codex-790ec1.yaml
- research/cell_body_contraction-spirostomum-sources-2026-12-27.json
- research/cell_body_contraction-spirostomum-research-2026-12-27.md
- data/traits/physiology/cellular_contraction.yaml
- data/traits/physiology/rapid_axopodial_contraction.yaml
- data/traits/physiology/stalk_contraction.yaml
- reviews/structured/20261227T160010Z-ciliate-body-shortening/review.yaml
limitations:
- The archived article XML supplies the text, captions and descriptions. I could not
  inspect the original Figure 6 image, supplementary control panels or movies. The
  search included ignored files and nested archive names. It may miss unlabeled material,
  unavailable sources or unsupported archive formats.
- The conditional calculations assume independent comparisons using the displayed
  counts. Summary values cannot reveal pairing, sampling units, covariance or the
  conventions used for each quantity.
- The earlier review covers Spirostomum. I checked whether the revised Stentor claims
  fit the existing scope and retained the earlier limits on identifying proteins in
  the observed stock.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- physiology
```
