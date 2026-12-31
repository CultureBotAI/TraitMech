# Fungal growth at low water activity and recovery after drying

- Review: 20261228T020111Z-fungal-growth-at-low-water-activity
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T01:52:18Z
- Finished UTC: 2026-12-28T02:01:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Growth of Xeromyces bisporus on a sugar medium and Aspergillus sydowii on a saline medium supports growth during water limitation. Recovery after drying addresses a separate phenotype. The observed glycerol responses do not establish a common mechanism.

## Scope And Provenance

Review the two examples and both graphs, all earlier edges, the quantitative comparisons, the related term and both discussion questions.

Selection: The two earlier examples described survival after drying. Archived measurements allow evaluation of growth at low water activity and a direct check of the proposed solute response.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3d64bed159b95103c42f64e6162d57ebfb57f508.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000011 | data/traits/environment/xerophilic.yaml | maintained | xerophilic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000011 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000011 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000011 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000011 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000011 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000011 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000011 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000011 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000011 | The UniProt audit reported no findings for 655 uses. |
| ground nodes | passed | True | traitmech:000011 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000011 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000011 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000011 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000011 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000011 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000011 | The discussion index gained two open questions about the growth limit and the interpretation of saline media. |
| validate history | passed | True | traitmech:000011 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000011 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000011 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000011 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000011 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000011 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000011 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000011 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000011 | All 987 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000011 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000011 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000011 | The check verified 19 excerpts in eleven passages, both strains, the water activities, the reported ranges and the units. The inventory covers all seven prior edges, two evidence entries and two earlier examples. |
| rendered | passed | True | traitmech:000011 | The generated page contains thirteen nodes, eleven edges, two organism examples and no protein claims. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | traitmech:000011 | All 987 examples resolved. The 88 existing label differences elsewhere are unchanged. Both fungal names agree with the archived taxonomy. |
| qc | passed | True | traitmech:000011 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000011 | All 132 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000011 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000011 | Only the xerophilic entry changed, with updated edge and node counts and the same CURATE_ROOT recommendation. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### Which observation establishes growth at low water activity?

identity: supported. Targets: traitmech:000011.

Active extension or colony formation in the low water activity medium supports this phenotype. A recovery assay alone addresses viability.

### Do the taxon labels and measured strains agree?

grounding: supported. Targets: traitmech:000011.

The species names match the taxonomic records and the two primary papers identify FRR 2347 and EXF-12860. The second paper describes a halophile that can grow at low water activity.

### Can xerotolerant replace xerophilic?

identity: supported. Targets: traitmech:000011.

The competition study uses the terms for different groups of fungi. The record retains their relationship without treating them as interchangeable.

### Does the observation at 0.66 locate the lower limit?

quantity: supported. Targets: traitmech:000011.

The measured rate belongs to FRR 2347 at 0.66. The opening species statement mentions 0.62 without assigning a strain. The abstract does not supply an endpoint below which FRR 2347 failed to grow.

### Can the two kinds of growth measurement be pooled?

quantity: supported. Targets: traitmech:000011.

No. The fungal colony diameters are endpoint ranges. Pairing the extremes gives roughly 11% to 14% of the larger diameter. The sugar medium study reports linear extension per day.

### What does the second size comparison measure?

quantity: supported. Targets: traitmech:000011.

The mean apical compartment length changed from 323 µm to 29 µm. That is about 9% of the first value. The uncompared control without added salt had a different mean. The lengths describe compartments within hyphae.

### Does the salt comparison identify why growth continued?

graph: supported. Targets: traitmech:000011.

The authors varied salinity and water availability together. They report an altered morphology. The observations cannot distinguish ion effects from a response to low water availability or establish that the morphology caused growth.

### Is increasing glycerol a general requirement?

evidence: supported. Targets: traitmech:000011.

Wallemia showed increased accumulation with salinity, while the Aspergillus study found no corresponding positive correlation. Neither result demonstrates necessity. The graph avoids assigning mannitol and arabitol to both conditions given the conflicting text.

### Do the former example notes demonstrate xerophilic growth?

graph: supported. Targets: traitmech:000011.

Both notes describe survival of drying. The cyanobacterial result provides a direct comparison because the authors measured recovery after water returned.

### How were the original causal assertions evaluated?

provenance: supported. Targets: traitmech:000011.

The review replaced unverified generalizations about osmotic adjustment, signaling and membrane changes with observations linked to the organisms studied. The inventory distinguishes rechecked sources from claims assessed only through their earlier record context.

### Do the displayed observations preserve their limits?

consistency: supported. Targets: traitmech:000011.

The rendered graphs and evidence preserve the distinct endpoints, the two open questions and the observational status of both graphs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/xerophilic.yaml; Definition, related term, examples, two graphs and discussions | supports | The record asks whether a microbe grows while water availability is low. Both examples now have measurements during growth. |
| previous | reviews/structured/20261227T235910Z-akinete-envelope-and-recovery-after-drying/review.yaml; Survival during water loss and subsequent recovery | supports | The desiccation review separates survival from renewed growth when water returns. That distinction matters for assigning examples here. |
| background | research/traits/environment/xerophilic-deep-research-falcon.md; Low water activity, salt and candidate mechanisms | supports | The earlier report discusses osmotic adjustment and osmolytes. Its proposals need to be tested against the observations for each organism. |
| concept | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=15306380&amp;retmode=xml; Review abstract, fungal growth in high-sugar environments | supports | The review describes growth at low water activity in several groups. Its historical low value does not define a universal boundary. |
| extension | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21145608&amp;retmode=xml; Indexed primary abstract, FRR 2347 and CBS 185.75 | supports | The study describes six water activities, an approximate optimum of 0.84 for both strains and a linear rate of 0.48 mm per day for FRR 2347 at 0.66. It also distinguishes xerotolerant competitors. |
| suspension | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=35208886&amp;retmode=xml; Review abstract, definition of anhydrobiosis | supports | The review describes a reversible state of suspended metabolism after extreme water loss. |
| recovery | https://pmc-oa-opendata.s3.amazonaws.com/PMC4669540.1/PMC4669540.1.xml; Results, colony formation after rehydration | supports | The authors describe recovery of dried cells of CCMEE 029 and CCMEE 057 when water returned. The timing of scoring excludes this as a measurement of growth in the dry state. |
| size | https://pmc-oa-opendata.s3.amazonaws.com/PMC7711451.1/PMC7711451.1.xml; Methods and Results, text accompanying Figures 1 and 2 | supports | The paired water activities were 0.98 and 0.75. EXF-12860 formed smaller colonies at the lower value. The authors also report shorter apical compartments there. |
| solutes | https://pmc-oa-opendata.s3.amazonaws.com/PMC7711451.1/PMC7711451.1.xml; Results and Discussion, text accompanying Figure 3 | supports | Glycerol concentrations did not correlate positively with salinity. The account of mannitol and arabitol first lists them at both salinities and then mentions them only in the saturated medium. |
| matched | https://pmc-oa-opendata.s3.amazonaws.com/PMC9108488.1/PMC9108488.1.xml; Methods, conditions for EXF-12860 and comparison of transcripts | supports | The second paper identifies the same isolate and two media. Differences in transcript abundance cannot by themselves establish which protein enables growth. |
| contrast | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24162565&amp;retmode=xml; Indexed abstract, intracellular solutes | supports | The authors report an increase in glycerol accumulation with salinity in Wallemia ichthyophaga. This differs from the Aspergillus result. |
| moldname | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=89491,54298,155894,1299&amp;retmode=xml; NCBI Taxonomy, 89491 | supports | The record identifies Xeromyces bisporus. The study provides the strain designation. |
| strainname | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=575322,1182451,718002,1520782,245174,75750&amp;retmode=xml; NCBI Taxonomy, 75750 and 245174 | supports | The entries identify Aspergillus sydowii and Wallemia ichthyophaga. Only the first serves as a measured example in the saline comparison. |
| ontology | Gene Ontology; GO:0030447 and GO:0006973 | supports | Filamentous growth and intracellular glycerol accumulation describe different processes. The record does not assert that one requires the other. |
| quantities | PATO; PATO:0001492, PATO:0001334, PATO:0000122 and PATO:0085001 | supports | Growth rate, diameter, length and salinity carry distinct meanings. Neither water activity node uses salinity as an identifier. |
| trace | research/xerophilic-water-sources-2026-12-28.json; Source inventory and earlier claims | supports | The inventory addresses seven earlier edges and the former examples and evidence. It identifies the passages checked and the limitations of each representation. |
| render | pages/traits/environment/xerophilic.html; Embedded graph data, visible text and discussion targets | supports | The locally generated page preserves the eleven relationships, both examples and the distinction between size and rate. |

## Limits And Additional Notes

- This author review covers the classification and comparative evidence. The molecular mechanism remains unresolved.
- The Xeromyces and Wallemia evidence comes from indexed abstracts. The Aspergillus measurements come from the article text. I did not inspect the figure images.
- The fungal salt comparison varies water activity and salinity together. The paper gives conflicting accounts of the occurrence of two polyols.
- The product check skipped 122 entries lacking offline adapters. The pinned taxonomy retains 88 existing label differences elsewhere. Two priority tests fail on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T020111Z-fungal-growth-at-low-water-activity
kind: record
repository: CultureBotAI/TraitMech
title: Fungal growth at low water activity and recovery after drying
started_at: '2026-12-28T01:52:18Z'
finished_at: '2026-12-28T02:01:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived articles and indexed abstracts,
    verified the reported measurements and taxon names, and inspected the committed
    record and rendered graph data.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Growth of Xeromyces bisporus on a sugar medium and Aspergillus sydowii on
  a saline medium supports growth during water limitation. Recovery after drying addresses
  a separate phenotype. The observed glycerol responses do not establish a common
  mechanism.
scope:
  description: Review the two examples and both graphs, all earlier edges, the quantitative
    comparisons, the related term and both discussion questions.
  selection: The two earlier examples described survival after drying. Archived measurements
    allow evaluation of growth at low water activity and a direct check of the proposed
    solute response.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000011
source:
  git_revision: 3d64bed159b95103c42f64e6162d57ebfb57f508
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
    sha256: f7241d861cdba059de38f1a4b408e5c3fc1af02be90bca3ac2546e59330a279d
    role: context
  - path: app/dashboard/priority.json
    sha256: 14f0c5f8627273f20d5a219f606a8c84dbe1a96f29e384c26227b258a895bd3d
    role: context
  - path: app/discussions/data.js
    sha256: 05583a6f2b92d29fc1d2e1dfdd6c8079aa50787e871289f8cf99db7e0d1fec38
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
    sha256: 3d972d73c550be1d8f7c80560d2b3004bf44742f12ce6586554be471dfd9f814
    role: context
  - path: dashboard/index.html
    sha256: 9463fa709a86f17f1c1ed919412d093de7f5ccb524a6184031fc1d8e68d2d662
    role: context
  - path: data/traits/environment/desiccation_tolerant.yaml
    sha256: f2950133348b436ff1b4321a4a96c5615c52abd0868a9a6e2cd24931db9f8576
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: context
  - path: data/traits/environment/halophilic.yaml
    sha256: 68be1a6259fcc0fe64db3da79a5d924b2930de1bf3a1a5ae42751f66dd641db2
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: context
  - path: data/traits/environment/nacl_delta_high.yaml
    sha256: 530c6c9c382ea8d074721fdfd739274c791daa92fa59617dd03abd1b0f13b031
    role: context
  - path: data/traits/environment/xerophilic.yaml
    sha256: fe9f7b5a52d673ffee8aa0f1b6ffd682120667f48ee7776721ff1b84c0d0d932
    role: target
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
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
  - path: history/records/desiccation_tolerant/2026-12-27T235153Z-codex-4aeebc.yaml
    sha256: 94da26d12dbcd98090cf082874afcae25ac1f03ce6ec7c8fbe066d3570ba0a0b
    role: context
  - path: history/records/xerophilic/2026-12-28T015453Z-codex-7d7af4.yaml
    sha256: 61638c98df827e21326e4082cb11279feb40db311e32479cb18b2af79d7714f3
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
    sha256: b7e60e62f81068e0fc5c30f261a1d0eb8f4f245d02dc3b8a58df7dcfc9c12ad6
    role: context
  - path: pages/category/ecology.html
    sha256: 1e718e50ea81ad4d31e0558bff234908f41a9262fc271afd86cdc5ed200ece5c
    role: context
  - path: pages/category/environment.html
    sha256: 50dd422d798517ecbbab3ede86bb8a01f763f75d03b2cf9ed17920e811e268e8
    role: context
  - path: pages/category/genomics.html
    sha256: eddca786b1baffad2a128f8a985c713450ce621ec4e4987fcb27d122d2de44fa
    role: context
  - path: pages/category/metabolism.html
    sha256: e9bf1d0bd39b6a730779b01b855600a0d806054b81c68ef210a2a87866a0e3a6
    role: context
  - path: pages/category/morphology.html
    sha256: a22192930decf58600fea0264bd67d44a0f1be53ea6c2e61669c76f610f2f161
    role: context
  - path: pages/category/observation.html
    sha256: 9bb70cdf74c03896d2ac6fc35aaa4163275089bd975876945ab7d976d53302bd
    role: context
  - path: pages/category/other.html
    sha256: f75d8c50fc75867c8ab5e60edff9673d9b2e6dfbd731deb2c21e79a1dc5169fd
    role: context
  - path: pages/category/physiology.html
    sha256: 5279a6e978daad8c69ec9c2a34a25747cd9dc42abf068d97c28b678bd1ec1c2a
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 74910a65e948106cab85e47556539b2793ac95db5fab5daf1ab4c8e9fc3d998d
    role: context
  - path: pages/category/upper.html
    sha256: 73ca860def8709df574cde6e1cbb7252cb8a2711fac5ba4eeda6b4d5ecba05f1
    role: context
  - path: pages/data/traits.json
    sha256: b94ad4d7eaf721204c21bf693c1b9963ae28d157cdf73f1cf0125a8fefe695f3
    role: context
  - path: pages/graph.html
    sha256: 2317378c4d35ed6dc1371c8c6ce5a8c9fe119e9baf861ea71af24035e7b43fae
    role: context
  - path: pages/index.html
    sha256: 1ea775b35a73f6dd6cc309ac07981b667e13f93bc3b702534527f79312fd689c
    role: context
  - path: pages/map.html
    sha256: bda9c1a59da28152c7d96476cb87c21c2d5ef707c9f9ab0c525a96f65a0530a1
    role: context
  - path: pages/sequence-map.html
    sha256: 085088f61e9446f566a132c362e47260ee616948175bb2579105c76610424fb8
    role: context
  - path: pages/traits/environment/desiccation_tolerant.html
    sha256: a2e57df57d22785c7c4778468c17c8bf3ac28f75a7b80e052774cafa5ffd1dfd
    role: context
  - path: pages/traits/environment/xerophilic.html
    sha256: 5caddd10d207da21243e9e18022979c8a266634b3a36b4d16b5577eeeb53ca31
    role: context
  - path: pages/umap.html
    sha256: 626dfb6481eae039b0b235200ba09e49bee4befb409a28c8c92c16e81717896b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8bbe8688bb396fcb86935eb22ae6b6db9e7ad5691b01828e5a01e465af95087b
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 03cc4b0f9ae22d738580014dc2b331115c77c2db7b630373f4c65f01e5022c58
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: befe666cd7aeb4fe469dcd79ba3d600c457b158f85bfb2d2e1d05a2651111fab
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 364b503d132793b085793e60fb3c2126339635b2cd55c433b4e5fb4d06258667
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 333c92c314c3cea0666125eb2b8d8d607ed029d1024bca7f36838bb3469b91df
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c04498001b4822510305d123dc57008c7980e4ca32d938b3d3634e56592d0cfd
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
    sha256: 569ded59786b6cc349215cd4145785b092dba9b3687ea93934fa7eec871d4631
    role: context
  - path: research/desiccation_tolerant-akinete-envelope-research-2026-12-27.md
    sha256: 55b00fb022b412dc58e9bd11f138c384c4dabd859772489fb771cda26f9f69e0
    role: context
  - path: research/desiccation_tolerant-akinete-envelope-sources-2026-12-27.json
    sha256: 0f4ed75dcfb2147dc1f855f48185699f5dbbe488af23e36a69444ce1fbb5e7da
    role: context
  - path: research/euryhaline-breadth-research-2026-12-28.md
    sha256: eec436db6eb395d2e198b96ccd7cfc6a86cdc9aacef3dad9b56e5f51e76bcee5
    role: context
  - path: research/halotolerant-yeast-research-2026-12-26.md
    sha256: f73a8df5282fd94437367e66611e1742f8949e19f07cd3008a24ca6b8a7ae78c
    role: context
  - path: research/halotolerant-yeast-sources-2026-12-26.json
    sha256: 5918c6d540f95770b2a29874d5fb35c8138b70a00fbf74b94e9b5fd5955471d2
    role: context
  - path: research/nacl_delta_high-causal-research-2026-12-19.md
    sha256: 67c5c92f20cdbdab77f5971b721ded2448111394f3cda2b874178e03172fdf26
    role: context
  - path: research/nacl_delta_high-causal-sources-2026-12-19.json
    sha256: f21cd7e1e461d22dbd5681696514950447506cc31255be2dd8610af5033bf9a7
    role: context
  - path: research/specialist-causal-sources-2026-12-17.json
    sha256: e50c737b213719df129592cad2ba696a886b0bf4c353910544450027aac873fc
    role: context
  - path: research/traits/environment/xerophilic-deep-research-falcon.md
    sha256: c1640b4ec0c5e59b76be2b674d9b85c899ed27fa2fb275422e6b49ac622baa50
    role: context
  - path: research/xerophilic-water-research-2026-12-28.md
    sha256: bd3fdc3f0b1ceaf756e8e175702d68256018404fe6e65dac2947ef7457f1e223
    role: context
  - path: research/xerophilic-water-sources-2026-12-28.json
    sha256: fd516a6492df13aa88198bf193c3c1de6fd93c0ac50d62b396a34e19b17a056a
    role: context
  - path: reviews/structured/20261227T235910Z-akinete-envelope-and-recovery-after-drying/review.md
    sha256: 3ad7290cda9dc4bd1c3300cc298e735e38103d4423b4328d8ca795870dad15ed
    role: context
  - path: reviews/structured/20261227T235910Z-akinete-envelope-and-recovery-after-drying/review.yaml
    sha256: 579248efd8e87cf24a6f8a1d7bcdfba6858e866548fb6fa9d31337a7075e9e67
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  target_id: traitmech:000011
  path: data/traits/environment/xerophilic.yaml
  label: xerophilic
  ownership_note: Evaluate growth at low water activity in fungi. Distinguish extension
    from recovery after rehydration, and examine the evidence for a causal role of
    compatible solutes.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 655 uses.
  target_ids:
  - traitmech:000011
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about the growth limit and
    the interpretation of saline media.
  target_ids:
  - traitmech:000011
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000011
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
  - traitmech:000011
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
  - traitmech:000011
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000011
  command: just validate data/traits/environment/xerophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000011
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
  - traitmech:000011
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
  - traitmech:000011
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000011
  command: just validate-strict data/traits/environment/xerophilic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 987 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000011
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
  - traitmech:000011
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - traitmech:000011
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The check verified 19 excerpts in eleven passages, both strains, the water
    activities, the reported ranges and the units. The inventory covers all seven
    prior edges, two evidence entries and two earlier examples.
  target_ids:
  - traitmech:000011
  command: Reparse the native XML and verify the two size comparisons
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains thirteen nodes, eleven edges, two organism
    examples and no protein claims. The check covered the HTML, embedded graph data
    and evidence text. It did not exercise browser interactions.
  target_ids:
  - traitmech:000011
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 987 examples resolved. The 88 existing label differences elsewhere
    are unchanged. Both fungal names agree with the archived taxonomy.
  target_ids:
  - traitmech:000011
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000011
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 132 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000011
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
  - traitmech:000011
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the xerophilic entry changed, with updated edge and node counts and
    the same CURATE_ROOT recommendation. Both revisions yield the same 20 pH and salinity
    recommendations and both fail the same assertions.
  target_ids:
  - traitmech:000011
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/xerophilic.yaml
  locator: Definition, related term, examples, two graphs and discussions
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The record asks whether a microbe grows while water availability is low.
    Both examples now have measurements during growth.
  snapshot_sha256: fe9f7b5a52d673ffee8aa0f1b6ffd682120667f48ee7776721ff1b84c0d0d932
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261227T235910Z-akinete-envelope-and-recovery-after-drying/review.yaml
  locator: Survival during water loss and subsequent recovery
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The desiccation review separates survival from renewed growth when water
    returns. That distinction matters for assigning examples here.
  snapshot_sha256: 579248efd8e87cf24a6f8a1d7bcdfba6858e866548fb6fa9d31337a7075e9e67
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/xerophilic-deep-research-falcon.md
  locator: Low water activity, salt and candidate mechanisms
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The earlier report discusses osmotic adjustment and osmolytes. Its proposals
    need to be tested against the observations for each organism.
  snapshot_sha256: c1640b4ec0c5e59b76be2b674d9b85c899ed27fa2fb275422e6b49ac622baa50
- evidence_id: concept
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15306380&retmode=xml
  locator: Review abstract, fungal growth in high-sugar environments
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The review describes growth at low water activity in several groups. Its
    historical low value does not define a universal boundary.
  snapshot_sha256: 4dd40fae5baa8b13fe6aa320f72a7402ad51d54eecd6cd80b66e982c5ede1e28
- evidence_id: extension
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21145608&retmode=xml
  locator: Indexed primary abstract, FRR 2347 and CBS 185.75
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The study describes six water activities, an approximate optimum of 0.84
    for both strains and a linear rate of 0.48 mm per day for FRR 2347 at 0.66. It
    also distinguishes xerotolerant competitors.
  snapshot_sha256: 6c93a93b9efa6d4b953b072c2343558587511681b2ca6bed2e2ca0d7fc4b6583
- evidence_id: suspension
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35208886&retmode=xml
  locator: Review abstract, definition of anhydrobiosis
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The review describes a reversible state of suspended metabolism after extreme
    water loss.
  snapshot_sha256: 60411f2ada9c07f5755ebbcdf3ab8f594359c436f1d5a6fc69a31a6dac922899
- evidence_id: recovery
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4669540.1/PMC4669540.1.xml
  locator: Results, colony formation after rehydration
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The authors describe recovery of dried cells of CCMEE 029 and CCMEE 057
    when water returned. The timing of scoring excludes this as a measurement of growth
    in the dry state.
  snapshot_sha256: c658996c94c79deb179a77795ebc40343ed3a5d7b708c841fcad24e73e70b685
- evidence_id: size
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7711451.1/PMC7711451.1.xml
  locator: Methods and Results, text accompanying Figures 1 and 2
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The paired water activities were 0.98 and 0.75. EXF-12860 formed smaller
    colonies at the lower value. The authors also report shorter apical compartments
    there.
  snapshot_sha256: 2c161a249521cf907b90cd695d81bbd2254ef0f0d2abb215c0df62eae9a1bb3f
- evidence_id: solutes
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7711451.1/PMC7711451.1.xml
  locator: Results and Discussion, text accompanying Figure 3
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: Glycerol concentrations did not correlate positively with salinity. The
    account of mannitol and arabitol first lists them at both salinities and then
    mentions them only in the saturated medium.
  snapshot_sha256: 2c161a249521cf907b90cd695d81bbd2254ef0f0d2abb215c0df62eae9a1bb3f
- evidence_id: matched
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9108488.1/PMC9108488.1.xml
  locator: Methods, conditions for EXF-12860 and comparison of transcripts
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The second paper identifies the same isolate and two media. Differences
    in transcript abundance cannot by themselves establish which protein enables growth.
  snapshot_sha256: 0ef034cdfc4eec37b7774a193f43d5ce330baf64ab0251e7b46f10d2f48980f1
- evidence_id: contrast
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24162565&retmode=xml
  locator: Indexed abstract, intracellular solutes
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The authors report an increase in glycerol accumulation with salinity in
    Wallemia ichthyophaga. This differs from the Aspergillus result.
  snapshot_sha256: 27fe9c185fa694f995265dd047de00670b4ef0784616edb1eadd32fae879cc46
- evidence_id: moldname
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=89491,54298,155894,1299&retmode=xml
  locator: NCBI Taxonomy, 89491
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The record identifies Xeromyces bisporus. The study provides the strain
    designation.
  snapshot_sha256: f5478f15071b88ddf345c5bcf0fd52ce69866ec423f2dc74f07fbd8671f1a1df
- evidence_id: strainname
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=575322,1182451,718002,1520782,245174,75750&retmode=xml
  locator: NCBI Taxonomy, 75750 and 245174
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The entries identify Aspergillus sydowii and Wallemia ichthyophaga. Only
    the first serves as a measured example in the saline comparison.
  snapshot_sha256: ff3802019e0e2390daddaaa74529c14298b68ee52c2178b820d6ad74fa3b9051
- evidence_id: ontology
  kind: database
  reference: Gene Ontology
  locator: GO:0030447 and GO:0006973
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: Filamentous growth and intracellular glycerol accumulation describe different
    processes. The record does not assert that one requires the other.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: quantities
  kind: database
  reference: PATO
  locator: PATO:0001492, PATO:0001334, PATO:0000122 and PATO:0085001
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: Growth rate, diameter, length and salinity carry distinct meanings. Neither
    water activity node uses salinity as an identifier.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: trace
  kind: record_content
  reference: research/xerophilic-water-sources-2026-12-28.json
  locator: Source inventory and earlier claims
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The inventory addresses seven earlier edges and the former examples and
    evidence. It identifies the passages checked and the limitations of each representation.
  snapshot_sha256: fd516a6492df13aa88198bf193c3c1de6fd93c0ac50d62b396a34e19b17a056a
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/xerophilic.html
  locator: Embedded graph data, visible text and discussion targets
  accessed_at: '2026-12-28T02:01:11Z'
  support: supports
  summary: The locally generated page preserves the eleven relationships, both examples
    and the distinction between size and rate.
  snapshot_sha256: 5caddd10d207da21243e9e18022979c8a266634b3a36b4d16b5577eeeb53ca31
assessments:
- assessment_id: definition
  area: identity
  topic: Which observation establishes growth at low water activity?
  outcome: supported
  summary: Active extension or colony formation in the low water activity medium supports
    this phenotype. A recovery assay alone addresses viability.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - record
  - concept
  - suspension
  - recovery
- assessment_id: examples
  area: grounding
  topic: Do the taxon labels and measured strains agree?
  outcome: supported
  summary: The species names match the taxonomic records and the two primary papers
    identify FRR 2347 and EXF-12860. The second paper describes a halophile that can
    grow at low water activity.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - extension
  - moldname
  - strainname
  - size
- assessment_id: related
  area: identity
  topic: Can xerotolerant replace xerophilic?
  outcome: supported
  summary: The competition study uses the terms for different groups of fungi. The
    record retains their relationship without treating them as interchangeable.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - extension
  - record
- assessment_id: limits
  area: quantity
  topic: Does the observation at 0.66 locate the lower limit?
  outcome: supported
  summary: The measured rate belongs to FRR 2347 at 0.66. The opening species statement
    mentions 0.62 without assigning a strain. The abstract does not supply an endpoint
    below which FRR 2347 failed to grow.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - extension
  - concept
- assessment_id: diameter
  area: quantity
  topic: Can the two kinds of growth measurement be pooled?
  outcome: supported
  summary: No. The fungal colony diameters are endpoint ranges. Pairing the extremes
    gives roughly 11% to 14% of the larger diameter. The sugar medium study reports
    linear extension per day.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - size
  - extension
  - quantities
- assessment_id: compartments
  area: quantity
  topic: What does the second size comparison measure?
  outcome: supported
  summary: The mean apical compartment length changed from 323 µm to 29 µm. That is
    about 9% of the first value. The uncompared control without added salt had a different
    mean. The lengths describe compartments within hyphae.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - size
  - quantities
- assessment_id: causality
  area: graph
  topic: Does the salt comparison identify why growth continued?
  outcome: supported
  summary: The authors varied salinity and water availability together. They report
    an altered morphology. The observations cannot distinguish ion effects from a
    response to low water availability or establish that the morphology caused growth.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - size
  - matched
  - ontology
- assessment_id: glycerol
  area: evidence
  topic: Is increasing glycerol a general requirement?
  outcome: supported
  summary: Wallemia showed increased accumulation with salinity, while the Aspergillus
    study found no corresponding positive correlation. Neither result demonstrates
    necessity. The graph avoids assigning mannitol and arabitol to both conditions
    given the conflicting text.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - contrast
  - solutes
  - matched
- assessment_id: recovery
  area: graph
  topic: Do the former example notes demonstrate xerophilic growth?
  outcome: supported
  summary: Both notes describe survival of drying. The cyanobacterial result provides
    a direct comparison because the authors measured recovery after water returned.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - previous
  - recovery
  - suspension
  - trace
- assessment_id: prior
  area: provenance
  topic: How were the original causal assertions evaluated?
  outcome: supported
  summary: The review replaced unverified generalizations about osmotic adjustment,
    signaling and membrane changes with observations linked to the organisms studied.
    The inventory distinguishes rechecked sources from claims assessed only through
    their earlier record context.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - background
  - trace
  - record
- assessment_id: rendering
  area: consistency
  topic: Do the displayed observations preserve their limits?
  outcome: supported
  summary: The rendered graphs and evidence preserve the distinct endpoints, the two
    open questions and the observational status of both graphs.
  target_ids:
  - traitmech:000011
  evidence_ids:
  - render
  - record
findings: []
actions: []
links:
- research/xerophilic-water-sources-2026-12-28.json
- research/xerophilic-water-research-2026-12-28.md
- history/records/xerophilic/2026-12-28T015453Z-codex-7d7af4.yaml
- data/traits/environment/desiccation_tolerant.yaml
- research/desiccation_tolerant-akinete-envelope-sources-2026-12-27.json
- research/traits/environment/xerophilic-deep-research-falcon.md
- reviews/structured/20261227T235910Z-akinete-envelope-and-recovery-after-drying/review.yaml
- research/desiccation_tolerant-akinete-envelope-research-2026-12-27.md
- research/nacl_delta_high-causal-sources-2026-12-19.json
limitations:
- This author review covers the classification and comparative evidence. The molecular
  mechanism remains unresolved.
- The Xeromyces and Wallemia evidence comes from indexed abstracts. The Aspergillus
  measurements come from the article text. I did not inspect the figure images.
- The fungal salt comparison varies water activity and salinity together. The paper
  gives conflicting accounts of the occurrence of two polyols.
- The product check skipped 122 entries lacking offline adapters. The pinned taxonomy
  retains 88 existing label differences elsewhere. Two priority tests fail on both
  revisions.
tags:
- microbiology
- water-activity
- fungal-growth
```
