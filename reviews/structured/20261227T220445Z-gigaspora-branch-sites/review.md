# Do the three sites in Gigaspora show repeated forks in an absorbing cluster?

- Review: 20261227T220445Z-gigaspora-branch-sites
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T21:57:03Z
- Finished UTC: 2026-12-27T22:04:45Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three distances locate branches along a hypha. They leave the sequence of forks at each site unknown. The two other isolates contribute a description of clusters and a view of a branch tip. The cause of repeated division remains unresolved.

## Scope And Provenance

Assess whether the branch positions, clusters and staining in Gigaspora margarita support a causal graph for absorbing structure formation.

Selection: The three studies describe different stages or structures under the same fungal species name. The open question concerns branches within one cluster.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6bd66256294037f081e377afe698df39370e71e9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000665 | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml | maintained | fungal branched absorbing structure formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000665 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000665 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000665 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000665 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000665 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000665 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000665 | The discussion compares branch positions with successive forks. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000665 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000665 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000665 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000665 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000665 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000665 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000665 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000665 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000665 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000665 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000665 | The validator accepted the discussion and rejected a missing reference and invalid values for support, status and kind. |
| source check | passed | True | traitmech:000665 | All four excerpts matched the article text or original PDF. A second check used the line cited in the archived text, HTML without tags and raw PDF extraction. |
| rendered | passed | True | traitmech:000665 | The page includes all four new passages. The ten previous passages are unchanged. Only the absorbing structure record changed in the data export. |
| taxonomy | passed | True | traitmech:000665 | The local database has the recorded file identity and ontology version. All 981 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000665 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000665 | All 137 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000665 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000665 | All priority rows are identical. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### What is the unit of observation?

identity: supported. Targets: traitmech:000665.

The trait concerns forks within one localized group. The distances in BEG 34 describe three sites along a hypha. They give neither the number of generations within a group nor the diameter of any daughter branch.

### Can the observations be ordered as one time course?

grounding: supported. Targets: traitmech:000665.

K-1, BEG 34 and MAFF520054 are separate isolates. The existing example belongs to a different species. The observations cannot be combined into successive stages of one event.

### Which structures occurred in both media?

consistency: concern. Targets: traitmech:000665.

Sugiura and colleagues explicitly identify auxiliary cells in both media. The account leaves open the frequency of branch clusters per unit length of runner in either medium.

### Which features do the labels identify?

evidence: supported. Targets: traitmech:000665.

The caption in Richter et al. identifies septa during withdrawal. Kuga et al. distinguish a nucleus and a bright branch tip in separate panels. The labels in these two papers serve different purposes.

### Does the wall signal precede division?

evidence: concern. Targets: traitmech:000665.

The branch was already visible. Even if the chemical identity of the brighter signal could be confirmed at the tip, its onset relative to the first fork would remain unresolved.

### Does any study explain repeated branching in one cluster?

graph: unknown. Targets: traitmech:000665.

None follows an initiating event through successive forks and narrowing at the same site. These comparisons supply neither a physical driver nor a protein contribution specific to the defined structure.

## Findings

### forks: What initiates repeated forks within an absorbing structure remains open

major / open / confirmed; issue key: fungal-bas-formation-and-function.

The observations locate separate branches, describe clusters resembling absorbing structures and identify a bright wall at an existing branch. They do not trace successive divisions of one cluster to a local cause.

## Recommended Actions And Acceptance Checks

### check-forks

Review direct observations linking a local event to successive forks within a cluster on one runner.

- Distinguish the runner, the branches arising from it and later forks within a cluster.
- Check whether the proposed driver accounts for local division into progressively finer hyphae in the cited fungus.
- Check the order of events at the junction to distinguish tip division from fusion. Separate a cause of division from uptake that is first visible in a developed branch.
- Check whether locations are measured along one runner or within a single group of branches. Verify the order of events within one isolate.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml; Definition and open discussion of cluster formation | supports | The definition requires a sequence of forks into progressively finer hyphae within a group on a runner. The example is Rhizophagus irregularis. |
| clusters | https://doi.org/10.1073/pnas.2006948117; Sugiura et al., Results on the two additional species and Discussion | supports | The account of Gigaspora margarita K-1 qualifies the resemblance of the clusters. The authors later shorten the name to BAS. The explicit two-medium observation concerns auxiliary cells. |
| sites | https://doi.org/10.1039/d3lc00859b; Richter et al., Methods and Results accompanying Figure 4 | supports | BEG 34 grew along a channel wall after turning. The authors give distances from the tip for three sites of branching. They describe withdrawal of cytoplasm after growth stopped. |
| septa | https://doi.org/10.1039/d3lc00859b; Richter et al., Figure 4b and 4c caption | supports | The caption identifies the white arrows as septa. Those annotations cannot be counted as forks. |
| stain | https://doi.org/10.1111/j.1469-8137.2007.02345.x; Kuga et al., page 190 and Figure 7, page 198 | supports | In MAFF520054 the arrowhead in panel a indicates a nucleus. The arrow in panel b marks a bright region of wall at the growing end of an existing branch. |
| sections | https://doi.org/10.1111/j.1469-8137.2007.02345.x; Kuga et al., Discussion on page 199 | supports | The direct labelling of outer wall polyphosphate on ultrathin sections supports its presence. Difficulty preparing tips for sectioning left the stronger apical staining in living cells without confirmation in semithin sections. |
| swelling | data/traits/morphology/fungal_auxiliary_cell_formation.yaml; Evidence from Sugiura et al. and canonical example | context_only | The record attributes auxiliary cells in both media to K-1. The canonical example comes from a different isolate in Kuga et al. |
| prior | reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.yaml; Earlier check of runner junctions and nutrient uptake | context_only | The earlier review separated tip division from fusion and early events from nutrient uptake by branches that were already present. |
| match | research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json; Source identities, isolate names and passage locations | supports | Four added excerpts correspond to three studies. The isolate and the observation differ in every study. |

## Limits And Additional Notes

- The growth comparison was checked in an archived article extraction. Figure S5 was outside this review.
- The channel observations rely on the Results and Figure 4 caption. The original image and Movie S6 were not viewed.
- The local catalog returned no exact object matches for the three archived files. The retained source inventory verified all three digests.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T220445Z-gigaspora-branch-sites
kind: record
repository: CultureBotAI/TraitMech
title: Do the three sites in Gigaspora show repeated forks in an absorbing cluster?
started_at: '2026-12-27T21:57:03Z'
finished_at: '2026-12-27T22:04:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked each isolate against the methods, compared
    the text and captions, viewed the original staining panels and verified all four
    excerpts with a second text check.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Three distances locate branches along a hypha. They leave the sequence of
  forks at each site unknown. The two other isolates contribute a description of clusters
  and a view of a branch tip. The cause of repeated division remains unresolved.
scope:
  description: Assess whether the branch positions, clusters and staining in Gigaspora
    margarita support a causal graph for absorbing structure formation.
  selection: The three studies describe different stages or structures under the same
    fungal species name. The open question concerns branches within one cluster.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000665
  exclusions:
  - target: Species-wide reassignment of the example
    reason: The studies do not trace the defining series of forks in Gigaspora.
source:
  git_revision: 6bd66256294037f081e377afe698df39370e71e9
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
    sha256: 4e6bd652192e9723b228d78dfddc5b47a1d5b6d6f2db56e06fdd1e7c51268083
    role: context
  - path: app/dashboard/priority.json
    sha256: 12d8dc09f080fff3ec8820c9059932c3e5cc16a12663ca2598bff2a0bd80583d
    role: context
  - path: app/discussions/data.js
    sha256: 3eae2c2e93a7211469380ef6fec854075aa6eb71938bc6b194c104414adc9d5c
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
    sha256: dca24288e3e66cc49c294055c1d914a8bf5bd6c58e92c2bc630660c0b588c80e
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 2ca6f34fa89d26765f09149f3a5a5f80d5c56ccab95e52e6dc18ebd41e1acf79
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: e8b21e8933ef5c09cdad899e2773b9496b73f5619b5e846d0cacc212aebcfc2c
    role: context
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 52bb3397383fcf5a99b8944b147f6e46bc74ee2b69954349e465bac7388adcd0
    role: target
  - path: data/traits/physiology/thigmotropism.yaml
    sha256: 1261439153ebe2926becb5fa3da6e7ee1d657d0952fdc8b49409226b69ec661e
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
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-10-07T142414Z-codex-636fb7.yaml
    sha256: 75da0e2990ce13f8cb0e4eb14c0aeee6991a807e6eb2ef5a1c8f4caf2cd86866
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-14T225646Z-codex-d015a7.yaml
    sha256: a7eadcfa1d89514e2f42736e53c173d5e33f7dc98a80014abdb91885109e085a
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-26T144216Z-codex-d0e450.yaml
    sha256: 8360aa7a873172f4043279cc3d5696cd03e41aaff500f161d3c821c487f76b59
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-27T002259Z-codex-34b63e.yaml
    sha256: 7fac475d0462c18e3d6a9c1a8ecd4db471e773aa492e243f941abca85f54a7f3
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-27T192313Z-codex-c7d806.yaml
    sha256: 87ad568c49c420801e3f5f9ad9d7b98b6e189836f22e15d19855cb24d6b34d9b
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-27T215847Z-codex-56647d.yaml
    sha256: b4901c8cdece9fa36aecb8507e494425bf507798a3c3d3b6a0000687c71257b2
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
    sha256: 9b8df0aed6773f60a6dc3a032da32d75b933568f9e41a26eb9e547ef941bac16
    role: context
  - path: pages/category/ecology.html
    sha256: 6f13fc4f53189800157765f24ad5548a9d6fcdf1ca5873bb7c1b6730ecad5c65
    role: context
  - path: pages/category/environment.html
    sha256: 5a1665ec77429d847a0d283bd7be60913c55947095a20a64513835250193b298
    role: context
  - path: pages/category/genomics.html
    sha256: 9f706e3627117914621adb731cb6448c09bc0661451c9dfa8c5e97fe5f86891e
    role: context
  - path: pages/category/metabolism.html
    sha256: 20f754c13eae613dc19215357cb0765a95982b2463efc8ead840742357edcf64
    role: context
  - path: pages/category/morphology.html
    sha256: ea88866a08db6f414239a1ac08fc6e9a7b29625b9e298055be88cd9311b6e0b4
    role: context
  - path: pages/category/observation.html
    sha256: cb695685735a5b4f7da29ed5e8217a9cdf7130a018019ad12c1bcd1f77bd136c
    role: context
  - path: pages/category/other.html
    sha256: 7bc5bd41ef2d796c805db09dd68bd305d72492f64bbfbcc2cbe6aa3527e9d019
    role: context
  - path: pages/category/physiology.html
    sha256: 712d3151a38d2fee68a99bdbaed8e5b4e3fbf623740e71036467786f3d49139b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 39f81f700c88ac6049b519205cecf2ddec452bafe36052bd8971cfedbf472d57
    role: context
  - path: pages/category/upper.html
    sha256: f7e1cfc3765c197616610ad5ed938977db7f22f5ce9b2c1d3a54755bd45a9100
    role: context
  - path: pages/data/traits.json
    sha256: ffc269af4c880644ecefae086325b46521857607428d7e552b37bc2d39053aa9
    role: context
  - path: pages/graph.html
    sha256: daa4960db2957acdcf67b64c5de58ec4197c73b51066c912195847884b953c21
    role: context
  - path: pages/index.html
    sha256: 43649e53e5143d4d5a5d588361e17be8fd53fd7869f98b4a8e15a485d3a9d330
    role: context
  - path: pages/map.html
    sha256: c877748a4c1eb41359b4f120d25c197ee13c931d2e590e3354e638e896ea76cf
    role: context
  - path: pages/sequence-map.html
    sha256: 55236ddeb467976838154dfe6f92916e08d61d0d84214c151ce0dc9386c86fde
    role: context
  - path: pages/traits/morphology/fungal_branched_absorbing_structure_formation.html
    sha256: baa6088d64887eb988b21cee6b14cc381bbebd616b9b20e1b4fcab5df6768f75
    role: context
  - path: pages/umap.html
    sha256: 64468f507b0133cd5283a87c4dcfd39aba0e087b6a34f7b7acb724418def9274
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ff6830849e93fccd213907a8f1cfa9e6b52d7ff05aba99514d8cfcb621458b7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 79eff9b23f1602853bcf3fb7b340143075f8093b4dda360d8a391fd34c345fc5
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad01b9c16dff62117ca64df24f556e1b0eda1fd6dab12b1256a9df0c8c5b1910
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
    sha256: a35073fb2c35baf3d5de85ee862b47e9cfde457f66e427e65078e5efd98557ae
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
    sha256: 49229cc143d659002289c062c9f78ebdc786de37f1390de2083e807574100e96
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-research-2026-12-26.md
    sha256: a4ff4fa068c037982d64e0652d3dd5957b5171581cf5b3eb13fe4eefcacc8ff9
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-sources-2026-12-26.json
    sha256: fe6f7236078e2b89a04aa1682017d377400a3689ad527823cce91e4fc53177dd
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-research-2026-12-14.md
    sha256: 945857273a448c13d0f3bf9ec66a1dc9ca7001756c9294df15a1394c704c754c
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-sources-2026-12-14.json
    sha256: 0f8f90aa14dfa2812c57fe775e4d6047e758f0885dbd0fc4f32e6a1b66bbab3a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-research-2026-12-27.md
    sha256: 7cdba71254f167f8e067a9324f6b9226bbc16c5af4a6ceb05875a831e35b00a3
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
    sha256: fd3d358cbb759bce9f2eb7f1b413cf900a7177f74b3fa54313b016400795e076
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-measurements-research-2026-12-27.md
    sha256: 769c6fb0aba65e93e0abecab5b4cce58808ef9e08e2315f0be4ac306f32e1c9a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-measurements-sources-2026-12-27.json
    sha256: ed217330e54e6a96fcc898094d96b9ea00880bcacc90ef84326df76d573e79cc
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.json
    sha256: df21366a0b3eb16759c50b094c71b1dbe485ebc8625025c39314a64095386124
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.md
    sha256: 5966f6164f0fe8f9a0b287af214b4fabeabc51751001e5171f279181dc93bec7
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-sites-research-2026-12-27.md
    sha256: 109705488f3bbe3cbdf0ceb047af3ef5de3289529bc2f8ff15e2788ea1083626
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json
    sha256: 988966d3eb57efe129856b7a2a3cd6689683941ebab427c64a86a96deaa9c81b
    role: context
  - path: research/positive_autotropism-causal-sources-2026-12-15.json
    sha256: 03b3f8348c56da9d7e80bc5d9f08403a7f332f44c20d527ca22ccb9be542009b
    role: context
  - path: reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.md
    sha256: 57d41fcf22dc23b85aae62524fd443402d86b610c4441158a6f0eff234489e49
    role: context
  - path: reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.yaml
    sha256: aa249757076e62052d92092092309751c1f40a1bcf73017ca35a22ef80881342
    role: context
  - path: reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.md
    sha256: 502a4e58f8179c6713a1a7247a490e82508213b163a35bc96830880659e13ad6
    role: context
  - path: reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.yaml
    sha256: eab4a4354c85ac0198040bc096d9c1a98205fc72cf0e10143106758601bbd0ab
    role: context
  - path: reviews/structured/20261227T002829Z-runner-forks-and-root-markers/review.md
    sha256: 3ca026386dce36bbe3df08f224c108a86625ac674a1b20048511baf704d34118
    role: context
  - path: reviews/structured/20261227T002829Z-runner-forks-and-root-markers/review.yaml
    sha256: 2b27b43e67c65681ceafb76259829d5b39dcb4c7b86f776cd5f9ce346fb5b4aa
    role: context
  - path: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.md
    sha256: 6c4491e162429f0b54c32bacae8588402aa5a6ee9d0be8baf68a65037ff2fbef
    role: context
  - path: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.yaml
    sha256: e7c3936fb89f1f2dd3a0aa48b7619cad7ac99ce53eef3d20137063df22d95c20
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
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
  - path: tests/test_add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: ed7f97a1cf738d0bda4900c431ff7bb55052302e3cfc841ae0680091b420fdb4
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
  target_id: traitmech:000665
  path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  label: fungal branched absorbing structure formation
  ownership_note: Compare branch sites in Gigaspora margarita with repeated divisions
    within a single cluster. Check whether any pre-existing study follows the onset
    of that structure.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000665
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion compares branch positions with successive forks. All 1,075
    other discussions are unchanged.
  target_ids:
  - traitmech:000665
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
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
  - traitmech:000665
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
  - traitmech:000665
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000665
  command: just validate data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000665
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_branched_absorbing_structure_formation_trait.py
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
  - traitmech:000665
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000665
  command: just validate-strict data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000665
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
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator accepted the discussion and rejected a missing reference
    and invalid values for support, status and kind.
  target_ids:
  - traitmech:000665
  command: Validate the proposed discussion and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All four excerpts matched the article text or original PDF. A second check
    used the line cited in the archived text, HTML without tags and raw PDF extraction.
  target_ids:
  - traitmech:000665
  command: Compare the three isolate identifiers and recheck the text of each new
    excerpt
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page includes all four new passages. The ten previous passages are
    unchanged. Only the absorbing structure record changed in the data export.
  target_ids:
  - traitmech:000665
  command: Compare discussion data and the page with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 981 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000665
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000665
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 137 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000665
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
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: All priority rows are identical. The same two assertions failed on the
    preceding revision, which also recommended combining 20 pH and salinity records.
  target_ids:
  - traitmech:000665
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  locator: Definition and open discussion of cluster formation
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: The definition requires a sequence of forks into progressively finer hyphae
    within a group on a runner. The example is Rhizophagus irregularis.
  snapshot_sha256: 52bb3397383fcf5a99b8944b147f6e46bc74ee2b69954349e465bac7388adcd0
- evidence_id: clusters
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2006948117
  locator: Sugiura et al., Results on the two additional species and Discussion
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: The account of Gigaspora margarita K-1 qualifies the resemblance of the
    clusters. The authors later shorten the name to BAS. The explicit two-medium observation
    concerns auxiliary cells.
  snapshot_sha256: 04fa251928f1993e761573386d549367ddf09643847165ec1ef8bf79c31e7f5a
- evidence_id: sites
  kind: primary_source
  reference: https://doi.org/10.1039/d3lc00859b
  locator: Richter et al., Methods and Results accompanying Figure 4
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: BEG 34 grew along a channel wall after turning. The authors give distances
    from the tip for three sites of branching. They describe withdrawal of cytoplasm
    after growth stopped.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: septa
  kind: primary_source
  reference: https://doi.org/10.1039/d3lc00859b
  locator: Richter et al., Figure 4b and 4c caption
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: The caption identifies the white arrows as septa. Those annotations cannot
    be counted as forks.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: stain
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., page 190 and Figure 7, page 198
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: In MAFF520054 the arrowhead in panel a indicates a nucleus. The arrow in
    panel b marks a bright region of wall at the growing end of an existing branch.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: sections
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., Discussion on page 199
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: The direct labelling of outer wall polyphosphate on ultrathin sections
    supports its presence. Difficulty preparing tips for sectioning left the stronger
    apical staining in living cells without confirmation in semithin sections.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: swelling
  kind: record_content
  reference: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  locator: Evidence from Sugiura et al. and canonical example
  accessed_at: '2026-12-27T22:04:45Z'
  support: context_only
  summary: The record attributes auxiliary cells in both media to K-1. The canonical
    example comes from a different isolate in Kuga et al.
  snapshot_sha256: e8b21e8933ef5c09cdad899e2773b9496b73f5619b5e846d0cacc212aebcfc2c
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.yaml
  locator: Earlier check of runner junctions and nutrient uptake
  accessed_at: '2026-12-27T22:04:45Z'
  support: context_only
  summary: The earlier review separated tip division from fusion and early events
    from nutrient uptake by branches that were already present.
  snapshot_sha256: e7c3936fb89f1f2dd3a0aa48b7619cad7ac99ce53eef3d20137063df22d95c20
- evidence_id: match
  kind: record_content
  reference: research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json
  locator: Source identities, isolate names and passage locations
  accessed_at: '2026-12-27T22:04:45Z'
  support: supports
  summary: Four added excerpts correspond to three studies. The isolate and the observation
    differ in every study.
  snapshot_sha256: 988966d3eb57efe129856b7a2a3cd6689683941ebab427c64a86a96deaa9c81b
assessments:
- assessment_id: identity
  area: identity
  topic: What is the unit of observation?
  outcome: supported
  summary: The trait concerns forks within one localized group. The distances in BEG
    34 describe three sites along a hypha. They give neither the number of generations
    within a group nor the diameter of any daughter branch.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - record
  - sites
- assessment_id: isolate
  area: grounding
  topic: Can the observations be ordered as one time course?
  outcome: supported
  summary: K-1, BEG 34 and MAFF520054 are separate isolates. The existing example
    belongs to a different species. The observations cannot be combined into successive
    stages of one event.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - match
  - record
  - clusters
  - sites
  - stain
- assessment_id: contrast
  area: consistency
  topic: Which structures occurred in both media?
  outcome: concern
  summary: Sugiura and colleagues explicitly identify auxiliary cells in both media.
    The account leaves open the frequency of branch clusters per unit length of runner
    in either medium.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - clusters
  - swelling
- assessment_id: marks
  area: evidence
  topic: Which features do the labels identify?
  outcome: supported
  summary: The caption in Richter et al. identifies septa during withdrawal. Kuga
    et al. distinguish a nucleus and a bright branch tip in separate panels. The labels
    in these two papers serve different purposes.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - stain
  - septa
- assessment_id: wall
  area: evidence
  topic: Does the wall signal precede division?
  outcome: concern
  summary: The branch was already visible. Even if the chemical identity of the brighter
    signal could be confirmed at the tip, its onset relative to the first fork would
    remain unresolved.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - stain
  - sections
- assessment_id: cause
  area: graph
  topic: Does any study explain repeated branching in one cluster?
  outcome: unknown
  summary: None follows an initiating event through successive forks and narrowing
    at the same site. These comparisons supply neither a physical driver nor a protein
    contribution specific to the defined structure.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - record
  - clusters
  - sites
  - stain
  - prior
findings:
- finding_id: forks
  issue_key: fungal-bas-formation-and-function
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: What initiates repeated forks within an absorbing structure remains open
  description: The observations locate separate branches, describe clusters resembling
    absorbing structures and identify a bright wall at an existing branch. They do
    not trace successive divisions of one cluster to a local cause.
  target_ids:
  - traitmech:000665
  field_paths:
  - causal_graphs
  - discussions#fungal-bas-formation-and-function
  evidence_ids:
  - record
  - clusters
  - sites
  - stain
  - sections
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-forks
  description: Review direct observations linking a local event to successive forks
    within a cluster on one runner.
  finding_ids:
  - forks
  target_ids:
  - traitmech:000665
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish the runner, the branches arising from it and later forks within a
    cluster.
  - Check whether the proposed driver accounts for local division into progressively
    finer hyphae in the cited fungus.
  - Check the order of events at the junction to distinguish tip division from fusion.
    Separate a cause of division from uptake that is first visible in a developed
    branch.
  - Check whether locations are measured along one runner or within a single group
    of branches. Verify the order of events within one isolate.
links:
- research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json
- research/fungal_branched_absorbing_structure_formation-sites-research-2026-12-27.md
- history/records/fungal_branched_absorbing_structure_formation/2026-12-27T215847Z-codex-56647d.yaml
- research/fungal_branched_absorbing_structure_formation-measurements-sources-2026-12-27.json
- research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
- data/traits/morphology/fungal_auxiliary_cell_formation.yaml
- data/traits/physiology/thigmotropism.yaml
- data/traits/morphology/fungal_arbuscule_formation.yaml
- research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
- research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
- reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.yaml
limitations:
- The growth comparison was checked in an archived article extraction. Figure S5 was
  outside this review.
- The channel observations rely on the Results and Figure 4 caption. The original
  image and Movie S6 were not viewed.
- The local catalog returned no exact object matches for the three archived files.
  The retained source inventory verified all three digests.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- mycorrhiza
- branching
```
