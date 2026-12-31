# Do fewer full contractions mean that fewer cells shortened?

- Review: 20261227T203547Z-full-and-partial-contraction
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T20:27:19Z
- Finished UTC: 2026-12-27T20:35:47Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A partial contraction meets the trait definition even when the authors exclude it from a count of full responses. In all five comparisons the full-response fractions alone allow equal frequencies of any shortening. The graph separates the duration of movement after a tap from the likelihood of completing an electrical response. The original images and controls still need review.

## Scope And Provenance

Check which Stentor measurements support the links to cellular contraction.

Selection: The broader record grouped the full-response criterion with shortening to any degree.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4af3e08a0da517be8bb13d41056b0bfa12f77add.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000729 | data/traits/physiology/cellular_contraction.yaml | maintained | cell body or cytoplasmic projection contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000729 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000729 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000729 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000729 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000729 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000729 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000729 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000729 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000729 | The discussion now distinguishes full responses from any active shortening. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000729 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000729 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000729 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000729 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000729 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000729 | All 421 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000729 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000729 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000729 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000729 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000729 | The trial passed. The validator rejected a missing reference, an invalid support value, a physical driver on this mechanistic graph and an unknown node type. |
| source check | passed | True | traitmech:000729 | All six excerpts match. The electrical comparisons specify a full response. I calculated the range consistent with the printed centres when the fraction with partial shortening is unknown. A separate enumeration confirmed the endpoints. |
| rendered | passed | True | traitmech:000729 | The revised Stentor graph has five connected nodes and five cited edges. Both projection graphs, the reference protein examples and the three example taxa are unchanged. Only this record changed in the corpus export. |
| taxonomy | passed | True | traitmech:000729 | The full SQLite file matches its pinned checksum. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000729 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000729 | All 181 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000729 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000729 | Both versions give the same 20 recommendations for pH and salinity traits. Only the cellular contraction row changes. Its score falls from 21 to 9. It retains the same priority action because the three examples have separate graphs. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### When does a cell exhibit this trait?

consistency: supported. Targets: traitmech:000729.

An active reduction of body length already qualifies. Movement toward a teardrop shape can satisfy that criterion before a cell becomes spherical. A single still image would leave the change in length uncertain.

### Does a decline in full responses establish a decline in all responses?

evidence: supported. Targets: traitmech:000729.

A missing full response could instead be a partial response. For panel I, the difference in full responses is minus 37 percentage points. The printed frequencies alone allow differences in any shortening from minus 41 to plus 4 points. The example with equal frequencies illustrates why the direction cannot be determined.

### Can the length ratios supply the missing counts?

evidence: concern. Targets: traitmech:000729.

The length comparison conditions on a cell having shortened. It omits nonresponders and reports distributions, so the original group size and the number of partial responses cannot be recovered from it. E and H describe different numbers of trials or biological replicates. The overlap of the underlying observations is unknown.

### Which protein contributions have support?

graph: supported. Targets: traitmech:000729.

The mechanical observations link Sfi1 to the duration of shortening after it begins. The electrical comparisons support contributions by Sfi1 and centrin 3 to completing the response. Neither observation identifies the source of force or assigns those proteins to the two projection systems.

### Do three separate graphs imply gaps in connectivity?

consistency: supported. Targets: traitmech:000729.

Each graph connects the observations for one organism to the broader trait. Their common feature is a reduction of body length or projection span. Joining the protein nodes to the projection examples would introduce a claim about shared machinery without supporting evidence.

### Which comparisons need further review?

evidence: concern. Targets: traitmech:000729.

The printed control in J would reverse the stated direction. Panel I supplies the direction used here. The original images and supplementary controls remain necessary to evaluate the measurements and the protein assignments.

## Findings

### yan-original-asset-assessment: Figure 6 panels and supplementary controls still need review

major / open / confirmed; issue key: cellular-contraction-yan-original-asset-assessment.

The caption defines full contraction more narrowly than the trait. The separate partial and absent response counts remain unresolved. The original images and supplementary controls are still needed to check the control in J, cross-depletion, antibody specificity and the relation between the frequency and length comparisons.

## Recommended Actions And Acceptance Checks

### inspect-yan-original-assets

Inspect the published Figure 6 images and supplementary controls, then reassess both contributions.

- Match the files to the published study. Inspect Figure 6 alongside the caption and supplementary controls.
- Resolve or retain the Figure 6J discrepancy and document specificity, cross-depletion and replication limits. Preserve the distinction between reference sequences and assay stock.
- Save a linked review under the same issue key and predecessor identity. Use the guarded writer, history and regenerated products for any corrections.
- Check whether the authors report separate counts for full, partial and absent responses and whether the length plots use the same trials. Preserve uncertainty where the original material cannot settle those questions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cellular_contraction.yaml; Definition, Stentor graph and two projection graphs | supports | The definition includes any active reduction of body length or projection extension. The two projection graphs concern stalk coiling and the withdrawal of axopodia. |
| movement | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Results on mechanical responses and Figure 6A and C | supports | The authors describe cells that first reach a teardrop shape and later become spherical. They measure duration from the first movement to completion. |
| criterion | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Figure 6F and Methods on the electrical observations | supports | The count of full contractions excludes both partial responses and cells that did not shorten. |
| sfi | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Figure 6D and E | supports | Panel D specifies the matched control. Both panels report fewer full responses in the Sfi1-1 and Sfi1-2 comparisons. Panel E gives three trials per sample. |
| centrin | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Figure 6I and J | supports | Panel I gives 96% for the control and 59% for the centrin 3 comparison. The caption places technical repeats within biological replicates. The control printed in J conflicts with the statement of direction. |
| length | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=13637444&amp;retmode=xml; Yan et al. (2026), Results and Figure 6G, H, K and L | supports | Length ratios describe full and partial responders. The boxes show quartiles around the median. H describes four biological replicates per control condition and six per Sfi1 comparison. |
| bounds | research/cellular_contraction-responses-sources-2026-12-27.json; Five full-response comparisons in Figure 6D, E and I | supports | The algebraic range for any shortening includes zero difference in every comparison. The inputs are displayed central fractions. No partial counts were imputed. |
| illustration | research/cellular_contraction-responses-research-2026-12-27.md; Example using the two values from panel I | supports | The numerical example gives a hypothetical division into full and partial contractions with equal overall frequencies in the two groups. |
| child | data/traits/physiology/cell_body_contraction.yaml; Cell-body contraction and duration of response | context_only | The narrower record distinguishes the duration after the first movement from delay before onset. It preserves the uncertainty about the spreads in Figure 6C. |
| prior | reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml; Earlier assessment of the projection examples and limitations on Stentor | context_only | The earlier review kept the original image and control question open. Its evidence on withdrawal concerns a different organism and structure. |

## Limits And Additional Notes

- I checked the archived article text and figure captions. The original Figure 6 panels, movies and supplementary controls were unavailable. A search covering ignored filenames and nested archive member names can miss unidentified files and uncached sources.
- The calculations condition on the displayed central percentages and consistent group weights. They omit sampling variation and rounding. They describe a logical range and cannot estimate an effect or a confidence interval.
- The earlier work supplies the separate evidence on projection shortening. The present comparison covers Stentor and leaves the origin of the inward force in each organism open.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T203547Z-full-and-partial-contraction
kind: record
repository: CultureBotAI/TraitMech
title: Do fewer full contractions mean that fewer cells shortened?
started_at: '2026-12-27T20:27:19Z'
finished_at: '2026-12-27T20:35:47Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the response definitions in the manuscript
    with the trait and checked the numerical limits on the proportion showing any
    shortening.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A partial contraction meets the trait definition even when the authors exclude
  it from a count of full responses. In all five comparisons the full-response fractions
  alone allow equal frequencies of any shortening. The graph separates the duration
  of movement after a tap from the likelihood of completing an electrical response.
  The original images and controls still need review.
scope:
  description: Check which Stentor measurements support the links to cellular contraction.
  selection: The broader record grouped the full-response criterion with shortening
    to any degree.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000729
  exclusions:
  - target: Mechanisms of stalk and axopodial contraction
    reason: These have independent graphs. The Stentor study examines the cell body.
source:
  git_revision: 4af3e08a0da517be8bb13d41056b0bfa12f77add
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
    sha256: 0b9d1a96390d87a854ae8fce153f1b7f9149210a05ffd683080aa0619e4f9994
    role: context
  - path: app/dashboard/priority.json
    sha256: 075815da226c9ec027e7711402e5178eccc739827e66901f00fac331cb76d56d
    role: context
  - path: app/discussions/data.js
    sha256: 8dcc649b0ad673e7858a09c7ec5e6e0dc791dfc3f21a26fcee84fe4a5f5a988d
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
  - path: dashboard/coverage.png
    sha256: 3f819cc121965c575dc51c1769ef8f18018db421a1eab77cd171cf19baa90cd7
    role: context
  - path: dashboard/index.html
    sha256: 2254ba676ca58b525332838d2f41722360a109ad35472fc0724043aff132d1d6
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: 226ca7e5d99aa031a9366309917e0c11b9d900731259e00a992c916e73152edf
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 7f63aefce5c5392c4282ad06e76a395084a3423dbf1581c7d110d110c1306ef8
    role: target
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
  - path: history/records/cellular_contraction/2026-10-14T223936Z-codex-5fdb55.yaml
    sha256: c27d8cca7a482933849be9451b8be9407cebfca08ea5e0822254d2b0c3f76ea2
    role: context
  - path: history/records/cellular_contraction/2026-10-15T000059Z-codex-057ea1.yaml
    sha256: aa455dfb438d7f42f2c6e287d8faadde6eddcc4655906e69c17deb70d3eed6a8
    role: context
  - path: history/records/cellular_contraction/2026-10-15T035511Z-codex-f2de8f.yaml
    sha256: dfa02434c33fa78f18a6a0e2a4bbf11e6b42ae130cb6d491280e81a1277fd491
    role: context
  - path: history/records/cellular_contraction/2026-12-16T053540Z-codex-2b7a22.yaml
    sha256: d13651f32f895543ae23cd9de8d2bf928d106869456e6ffd5070cd3b5a7caad7
    role: context
  - path: history/records/cellular_contraction/2026-12-26T094952Z-codex-cbef26.yaml
    sha256: a27e7bee280e705464c9c62a0bf0f5d8dc2caa2214b49131b842a7291d3f6c41
    role: context
  - path: history/records/cellular_contraction/2026-12-27T153723Z-codex-e8cb6b.yaml
    sha256: 456c2f21b74d5bbf80b3a105646cdd80f0854277bb9a5e9c58f7e09fc3ede88a
    role: context
  - path: history/records/cellular_contraction/2026-12-27T202940Z-codex-9a0923.yaml
    sha256: c620d4706029ba3847421c2f08dc1e709a5bf0470f5603f516bc75c0ac9c8247
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-08T145708Z-codex-2f9679.yaml
    sha256: 3888a98801b3ad44dc19ef29445f8d433af27a82fcf16d1e7470f19d131c031d
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-14T223943Z-codex-966313.yaml
    sha256: 410b41709cf405543a4acd60c075e0c4e5ad9c51546474f50bead509a6de01f6
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T084148Z-codex-71a579.yaml
    sha256: 5fd83215a683cf769b05bef93d9030ede0a212c9c247b8d693bb0ca34c043038
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T104109Z-codex-0a46c7.yaml
    sha256: 3bed6a9877f00875f0aede249396406c2ba22e1aa1db7ac5789c3c89d33b8a30
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T194131Z-codex-c9b959.yaml
    sha256: d6fd0829344e0abfa278ebac8673612f11335ef20baafc21b1e8b4c443e9dfc2
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T211534Z-codex-cc5873.yaml
    sha256: a3735a529b5b0c76a77e137e8a44014fa35b104b97ec8f5d697c4eded986c833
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
    sha256: 8e1304b14d66a0aa567b6a960cc696f5461f8dc9064dc9b4dc5228af04e94867
    role: context
  - path: pages/category/ecology.html
    sha256: 9856c008f85e2f79881bb9b9d23f65b24f29610f1c472969c3478ac8f487e3a4
    role: context
  - path: pages/category/environment.html
    sha256: 55aa3c64096f5c38eb7ef0e8872afabb9cb518efccfc3a5d15204f1944fc9e49
    role: context
  - path: pages/category/genomics.html
    sha256: d181b813fbc412f9e5353e4017c6bbcb0f6ea095f102d5f3951373e15f5455b7
    role: context
  - path: pages/category/metabolism.html
    sha256: 1cecb94058e7707932a11d4d7b2ff1376cb4c3136e8a0bd11bef26b2ba35ed06
    role: context
  - path: pages/category/morphology.html
    sha256: 2306ac838d0abc8354314559dc5d6a1c93eca53bb4359ea9012434fa4de5d95c
    role: context
  - path: pages/category/observation.html
    sha256: b4db26e5de24bee8f89f71584b28e7c99e3ccd7d20cce635a45e80aa53ba5f20
    role: context
  - path: pages/category/other.html
    sha256: 767f58292c659e8f7fda35ca3eb84219c1763fa0285e672359db76d6e19f2cbe
    role: context
  - path: pages/category/physiology.html
    sha256: b7cca4e74558c697adfc6960d61bbbe580f4fb5564de4cac7990cb947f19b9b2
    role: context
  - path: pages/category/quantitative_property.html
    sha256: cb69293d690a9f9be96599bdb08d37bb45435d27f6500c9936b8727768fec954
    role: context
  - path: pages/category/upper.html
    sha256: 0c944c42db9f8d8d0c98e9ce7aa842a0e8af41a790b3772fc5dfb32532265f40
    role: context
  - path: pages/data/traits.json
    sha256: a9d6e3eafa7697f044d2f68fe2f78b6398e70373b61d92232800d2cfa51a26af
    role: context
  - path: pages/graph.html
    sha256: 982cec550947ffac0dfedc913c217f87184a51046106d8ad4606b4e4b3089a85
    role: context
  - path: pages/index.html
    sha256: 78f4511acd5279b83ccd847e65aaa417a2272a0fd4f720d88b38753218f9c1a2
    role: context
  - path: pages/map.html
    sha256: e429c5a6e5e7df16c53d5665c97a3cae03c71ec766728002b1d04ee5ba644cfb
    role: context
  - path: pages/sequence-map.html
    sha256: 2e2209ef1cb2e6340cccfc3a3065fbadf82c56cb763144c798e0c58cc947950e
    role: context
  - path: pages/traits/physiology/cellular_contraction.html
    sha256: 7c8ced5340b1f500dd7dea37b1950a7c63e603a5a40585484a91a8b14354a2df
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: 67cfab5ddebe98a712fe568a9d88127171d5a3a4a71595d5b0c30b6ff143e0d5
    role: context
  - path: pages/umap.html
    sha256: a5bcae1252bde0066cd6e53f95e0fa0f1dadcf7bd04710b6804bf7b6c0d73125
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b00f92c3a77955e3e60c4cf5c6ff28d8937e4e3e717c8b6fa00429da2700e4f5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a20e24afff11cfaa84557234860c549b8e1d934e1059ac83add97ab62b35a23a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1046b30fb137de954acaf898f58eb3e0042c15cbdbeeaaa0aad08ae42b73749c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/cell_body_contraction-endpoints-research-2026-12-27.md
    sha256: 4c16ecdce80173109d2473c15dd0c80f629065e7254ed0663f26afeefc4ec40c
    role: context
  - path: research/cell_body_contraction-endpoints-sources-2026-12-27.json
    sha256: df5b1b9f334a5d8fb356b4ab2c11bcb0be4bb0c3b159b9fcd57f5a61bd4bbc38
    role: context
  - path: research/cellular_contraction-axopodia-research-2026-12-27.md
    sha256: 84077e0bfff510d99123e9231281471cb1d1ab23fb6da8fd05f0aa64c3ce22c3
    role: context
  - path: research/cellular_contraction-axopodia-sources-2026-12-27.json
    sha256: 1953f247d0eae0983aefefc97ea0438af2d06281f85870052cea385ebd3dd432
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-15.md
    sha256: ae55dcf3877cd6d23eed8474de7183455844379e69406a7c0e5eabcea1b76704
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-26.md
    sha256: 5b09b8ae16455b3629b5f9f865d4f00eece1d1815d2155e1f4f5a215e08b1875
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-26.json
    sha256: 6e4dd24fad515fb6d6a2ae04f706097f1353928665c104125bdfae3fa7641a1b
    role: context
  - path: research/cellular_contraction-responses-research-2026-12-27.md
    sha256: d99d895ebd4aad2d4453b972d5db8ecc479a07d55bebf43e68d05cda1b5206c0
    role: context
  - path: research/cellular_contraction-responses-sources-2026-12-27.json
    sha256: ad4789332bbedb330dc34d44b319a312b9ecb6d6f0e6a931a30cbc215ef23f80
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-flow-research-2026-12-26.md
    sha256: a9a67f68f272fd13547770048e0cd85f4b7c96c0200d06b86d9797a4c8c37028
    role: context
  - path: research/rapid_axopodial_contraction-flow-sources-2026-12-26.json
    sha256: 7555cc555bc24891c4a3ed834fb21a118149d0d58de925f76ffcf5801cc80266
    role: context
  - path: research/rapid_axopodial_contraction-force-research-2026-12-26.md
    sha256: 02f25d998f6d2f8b338c9ca26b886e38668c1d0bfdf6293f74564ae9168464e2
    role: context
  - path: research/rapid_axopodial_contraction-force-sources-2026-12-26.json
    sha256: 089254031137007762dd0ac286303441880d0227cee077e33acf0c5bb71ae6cc
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
    sha256: 1492eba197d53f7b857ff473e9a4cfdcab596c9d11aced9cd7d901a0daafcc78
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7b81947e1f2be2ea20d31021b18407d961b986fd75a07c2438f0a5cc412e0992
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
    sha256: b4d4b7614389e269de003435ca97c35056900c1fef1705a69e9550b6a8ff905d
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.md
    sha256: 680852a11b0ae80d5c9df89cb22b22ad5d5384f39429e49a23cb3d72dbee4fdd
    role: context
  - path: research/rapid_axopodial_contraction-timing-research-2026-12-26.md
    sha256: 2f9f32abd9c69967e85dd1095451e906fe398b53de63c0c9a5ee8d4fb5247d17
    role: context
  - path: research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
    sha256: f899f6222111d04500593b37ba9c64d18f64086426f7370088d51cdc719a0d4f
    role: context
  - path: research/stalk_contraction-causal-research-2026-12-26.md
    sha256: fcaf4057d13a7005605127c16a7bd3bcc71fc1572e260654117f08c2b32d4d97
    role: context
  - path: research/stalk_contraction-causal-sources-2026-12-26.json
    sha256: 2796ae132173372952bd6fc907e92642e471890d5c5dc2500f7b7a775bab83fd
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.json
    sha256: b73d78cf74b14b12b58b92edc0632cfd29ec14b6af656578a4f37365cc13865c
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7ed7dad1f83539b18d2d14295e956441cdee55107c3139349d213f1361f29967
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.json
    sha256: 65d9887cd1573fccdfcc469689843038db580cc88808e28b09235a14e568b4de
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.md
    sha256: 5656b9fc27d49d52825bd471ec214b500b57dc2e6458172d129201965f8b4579
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.md
    sha256: 3e15e097a728547863c96bf4f0d1c899e093a562efc9416c281c4244daeb3402
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/stalk_contraction-source-verification.json
    sha256: a45de675886dc7e6d0063785230e3ed367c2224d0421ad13683470d264f0ad73
    role: context
  - path: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.md
    sha256: abaa31b2c22ee33d4ad1269e8fbc6be0c60ccc6bee61a6e7592cb4cf37cff8f7
    role: context
  - path: reviews/structured/20261216T063526Z-cellular-contraction-stentor-contributions/review.yaml
    sha256: 95a1231eb200c81458a7a0f603be7f1cf71c17243093b61db419bcc7216cb011
    role: context
  - path: reviews/structured/20261226T070145Z-vorticella-stalk-coiling-and-drag/review.yaml
    sha256: 7370abf78cd8121dd62dc1238c12c544d10946509f49dc8a858e07501b83d145
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.md
    sha256: 6af6e8099054f81b6424e64745b61917c27fa2bb392cf4e713b17f8bf72e744d
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.yaml
    sha256: d3a232325ea2e5742ff0abae92fe0e57b60b60b1551e893e921e67fc81f7db21
    role: context
  - path: reviews/structured/20261226T095627Z-vorticella-projection-span/review.yaml
    sha256: e6c66178a2a96a3f07094d209dcceaa0572714f57ea1098ac3912590a133161f
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.md
    sha256: 08086bb8b5daa2f513a9ea051106d5578d3628fc963dfa5d47b2e30df19e9398
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
    sha256: 219c4edbc8ba51cdd3d0a94eae16576d352b156b6295161f8cb53c5424e6d8c7
    role: context
  - path: reviews/structured/20261226T194703Z-actinophrys-feeding/review.md
    sha256: 7fdb2a9c05e6703dea71ee2d79f0d660e08302da130f1d0836b08de89d89a83d
    role: context
  - path: reviews/structured/20261226T194703Z-actinophrys-feeding/review.yaml
    sha256: 345486050f9b313ec9a274153f4c8da74f7bbd8c6a5ea6be6a713ecd5488eca8
    role: context
  - path: reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml
    sha256: ea8806ae29cd4be2d61ad121f800f1adc34cba712b113de3a776894969eb7d56
    role: context
  - path: reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.md
    sha256: f351f1c5e0f5c909063b3ef78f65f52bcd9affab2d7d38732410cc5a7eb6cfec
    role: context
  - path: reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml
    sha256: 7baf70a13fbf29e0ba52d32133ec939cdc6e534b325c79ae2c90ef72c9fd1a70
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
  - path: scripts/add_axopodial_contraction_trait.py
    sha256: 2daf4026bfbe3bda9c5bf42a27c235eac1bd720e81ee93548a3e3d15b935ba64
    role: context
  - path: scripts/add_cellular_contraction_trait.py
    sha256: e924e40ae9145b59f7e6ec4a43c337ff64cf118c0b6f621abb83c4ceb98be5ee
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
  - path: scripts/refine_cellular_contraction_proposal.py
    sha256: fbb44f299bc654bfeaa6c01a17a3bc6d7505f732a828c5b195a591c10945f07b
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
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_axopodial_contraction_trait.py
    sha256: a5fabdbd5b528f183a9cd3c2532e6f9c70d75937f1baeb0899bdaa9c797b29ae
    role: context
  - path: tests/test_add_cell_body_contraction_trait.py
    sha256: 6bc91e9fdb3db3d758ef7095a8e666d78c3d8157a0ba3dadac0cc2ec7539466b
    role: context
  - path: tests/test_add_cellular_contraction_trait.py
    sha256: c1033b542bd17f14ce7663a2af2de674613b7778798c3c9d3699df241e6e949c
    role: context
  - path: tests/test_add_stalk_contraction_trait.py
    sha256: 4264807c342d369a093abb058e6b814ab7093ef748e866c093a4925bf75fa64b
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
  target_id: traitmech:000729
  path: data/traits/physiology/cellular_contraction.yaml
  label: cell body or cytoplasmic projection contraction
  ownership_note: Check what the Stentor observations establish about cellular contraction.
    Verify how contributions to the whole-cell event differ from evidence on stalks
    and other projections. Keep the limits on mechanism and asset review explicit.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000729
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion now distinguishes full responses from any active shortening.
    All 1,075 other discussions are unchanged.
  target_ids:
  - traitmech:000729
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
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
  - traitmech:000729
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000729
  command: just validate data/traits/physiology/cellular_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000729
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 421 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000729
  command: uv run --offline pytest -q --tb=short tests/test_add_cellular_contraction_trait.py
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
  - traitmech:000729
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000729
  command: just validate-strict data/traits/physiology/cellular_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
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
  - traitmech:000729
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All six excerpts match. The electrical comparisons specify a full response.
    I calculated the range consistent with the printed centres when the fraction with
    partial shortening is unknown. A separate enumeration confirmed the endpoints.
  target_ids:
  - traitmech:000729
  command: Check the Results and Figure 6 captions against the archived article
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The revised Stentor graph has five connected nodes and five cited edges.
    Both projection graphs, the reference protein examples and the three example taxa
    are unchanged. Only this record changed in the corpus export.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000729
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 181 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000729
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
  - traitmech:000729
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the cellular contraction row changes. Its score falls from 21 to 9. It retains
    the same priority action because the three examples have separate graphs. The
    two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000729
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cellular_contraction.yaml
  locator: Definition, Stentor graph and two projection graphs
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: The definition includes any active reduction of body length or projection
    extension. The two projection graphs concern stalk coiling and the withdrawal
    of axopodia.
  snapshot_sha256: 7f63aefce5c5392c4282ad06e76a395084a3423dbf1581c7d110d110c1306ef8
- evidence_id: movement
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Results on mechanical responses and Figure 6A and C
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: The authors describe cells that first reach a teardrop shape and later
    become spherical. They measure duration from the first movement to completion.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: criterion
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Figure 6F and Methods on the electrical observations
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: The count of full contractions excludes both partial responses and cells
    that did not shorten.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: sfi
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Figure 6D and E
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: Panel D specifies the matched control. Both panels report fewer full responses
    in the Sfi1-1 and Sfi1-2 comparisons. Panel E gives three trials per sample.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: centrin
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Figure 6I and J
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: Panel I gives 96% for the control and 59% for the centrin 3 comparison.
    The caption places technical repeats within biological replicates. The control
    printed in J conflicts with the statement of direction.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: length
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13637444&retmode=xml
  locator: Yan et al. (2026), Results and Figure 6G, H, K and L
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: Length ratios describe full and partial responders. The boxes show quartiles
    around the median. H describes four biological replicates per control condition
    and six per Sfi1 comparison.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: bounds
  kind: record_content
  reference: research/cellular_contraction-responses-sources-2026-12-27.json
  locator: Five full-response comparisons in Figure 6D, E and I
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: The algebraic range for any shortening includes zero difference in every
    comparison. The inputs are displayed central fractions. No partial counts were
    imputed.
  snapshot_sha256: ad4789332bbedb330dc34d44b319a312b9ecb6d6f0e6a931a30cbc215ef23f80
- evidence_id: illustration
  kind: record_content
  reference: research/cellular_contraction-responses-research-2026-12-27.md
  locator: Example using the two values from panel I
  accessed_at: '2026-12-27T20:35:47Z'
  support: supports
  summary: The numerical example gives a hypothetical division into full and partial
    contractions with equal overall frequencies in the two groups.
  snapshot_sha256: d99d895ebd4aad2d4453b972d5db8ecc479a07d55bebf43e68d05cda1b5206c0
- evidence_id: child
  kind: record_content
  reference: data/traits/physiology/cell_body_contraction.yaml
  locator: Cell-body contraction and duration of response
  accessed_at: '2026-12-27T20:35:47Z'
  support: context_only
  summary: The narrower record distinguishes the duration after the first movement
    from delay before onset. It preserves the uncertainty about the spreads in Figure
    6C.
  snapshot_sha256: 226ca7e5d99aa031a9366309917e0c11b9d900731259e00a992c916e73152edf
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml
  locator: Earlier assessment of the projection examples and limitations on Stentor
  accessed_at: '2026-12-27T20:35:47Z'
  support: context_only
  summary: The earlier review kept the original image and control question open. Its
    evidence on withdrawal concerns a different organism and structure.
  snapshot_sha256: 7baf70a13fbf29e0ba52d32133ec939cdc6e534b325c79ae2c90ef72c9fd1a70
assessments:
- assessment_id: definition
  area: consistency
  topic: When does a cell exhibit this trait?
  outcome: supported
  summary: An active reduction of body length already qualifies. Movement toward a
    teardrop shape can satisfy that criterion before a cell becomes spherical. A single
    still image would leave the change in length uncertain.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - record
  - movement
  - criterion
- assessment_id: counts
  area: evidence
  topic: Does a decline in full responses establish a decline in all responses?
  outcome: supported
  summary: A missing full response could instead be a partial response. For panel
    I, the difference in full responses is minus 37 percentage points. The printed
    frequencies alone allow differences in any shortening from minus 41 to plus 4
    points. The example with equal frequencies illustrates why the direction cannot
    be determined.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - centrin
  - criterion
  - bounds
  - illustration
- assessment_id: population
  area: evidence
  topic: Can the length ratios supply the missing counts?
  outcome: concern
  summary: The length comparison conditions on a cell having shortened. It omits nonresponders
    and reports distributions, so the original group size and the number of partial
    responses cannot be recovered from it. E and H describe different numbers of trials
    or biological replicates. The overlap of the underlying observations is unknown.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - length
  - sfi
  - criterion
- assessment_id: links
  area: graph
  topic: Which protein contributions have support?
  outcome: supported
  summary: The mechanical observations link Sfi1 to the duration of shortening after
    it begins. The electrical comparisons support contributions by Sfi1 and centrin
    3 to completing the response. Neither observation identifies the source of force
    or assigns those proteins to the two projection systems.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - record
  - movement
  - sfi
  - centrin
  - child
- assessment_id: scope
  area: consistency
  topic: Do three separate graphs imply gaps in connectivity?
  outcome: supported
  summary: Each graph connects the observations for one organism to the broader trait.
    Their common feature is a reduction of body length or projection span. Joining
    the protein nodes to the projection examples would introduce a claim about shared
    machinery without supporting evidence.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - record
  - prior
  - child
- assessment_id: originals
  area: evidence
  topic: Which comparisons need further review?
  outcome: concern
  summary: The printed control in J would reverse the stated direction. Panel I supplies
    the direction used here. The original images and supplementary controls remain
    necessary to evaluate the measurements and the protein assignments.
  target_ids:
  - traitmech:000729
  evidence_ids:
  - centrin
  - prior
  - sfi
findings:
- finding_id: yan-original-asset-assessment
  issue_key: cellular-contraction-yan-original-asset-assessment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Figure 6 panels and supplementary controls still need review
  description: The caption defines full contraction more narrowly than the trait.
    The separate partial and absent response counts remain unresolved. The original
    images and supplementary controls are still needed to check the control in J,
    cross-depletion, antibody specificity and the relation between the frequency and
    length comparisons.
  target_ids:
  - traitmech:000729
  field_paths:
  - causal_graphs[0]
  evidence_ids:
  - record
  - criterion
  - sfi
  - centrin
  - length
  - prior
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cellular_contraction.yaml
    role: authoritative trait record and source-assessment owner
  normalization_reason: The original images and control evidence are required to complete
    the scientific review. The supported contributions remain qualified pending that
    check.
actions:
- action_id: inspect-yan-original-assets
  description: Inspect the published Figure 6 images and supplementary controls, then
    reassess both contributions.
  finding_ids:
  - yan-original-asset-assessment
  target_ids:
  - traitmech:000729
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cellular_contraction.yaml
    role: authoritative trait record and source-assessment owner
  acceptance_checks:
  - Match the files to the published study. Inspect Figure 6 alongside the caption
    and supplementary controls.
  - Resolve or retain the Figure 6J discrepancy and document specificity, cross-depletion
    and replication limits. Preserve the distinction between reference sequences and
    assay stock.
  - Save a linked review under the same issue key and predecessor identity. Use the
    guarded writer, history and regenerated products for any corrections.
  - Check whether the authors report separate counts for full, partial and absent
    responses and whether the length plots use the same trials. Preserve uncertainty
    where the original material cannot settle those questions.
links:
- research/cellular_contraction-responses-sources-2026-12-27.json
- research/cellular_contraction-responses-research-2026-12-27.md
- history/records/cellular_contraction/2026-12-27T202940Z-codex-9a0923.yaml
- research/cellular_contraction-axopodia-sources-2026-12-27.json
- research/cellular_contraction-axopodia-research-2026-12-27.md
- data/traits/physiology/cell_body_contraction.yaml
- data/traits/physiology/rapid_axopodial_contraction.yaml
- data/traits/physiology/stalk_contraction.yaml
- reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml
- research/cellular_contraction-causal-sources-2026-12-15.json
- research/cellular_contraction-causal-research-2026-12-15.md
- research/cellular_contraction-causal-sources-2026-12-26.json
- research/cellular_contraction-causal-research-2026-12-26.md
- research/cell_body_contraction-endpoints-sources-2026-12-27.json
- research/cell_body_contraction-endpoints-research-2026-12-27.md
- reviews/structured/20261227T202502Z-stentor-shortening-measures/review.yaml
- reviews/structured/20261227T202502Z-stentor-shortening-measures/review.md
limitations:
- I checked the archived article text and figure captions. The original Figure 6 panels,
  movies and supplementary controls were unavailable. A search covering ignored filenames
  and nested archive member names can miss unidentified files and uncached sources.
- The calculations condition on the displayed central percentages and consistent group
  weights. They omit sampling variation and rounding. They describe a logical range
  and cannot estimate an effect or a confidence interval.
- The earlier work supplies the separate evidence on projection shortening. The present
  comparison covers Stentor and leaves the origin of the inward force in each organism
  open.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- physiology
```
