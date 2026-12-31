# What can counts of prey nuclei tell us about inheritance in Mesodinium?

- Review: 20261227T204700Z-mesodinium-nuclear-counts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T20:37:39Z
- Finished UTC: 2026-12-27T20:47:00Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors illustrate three nuclei among eight descendants. The population measurements describe different cells on different days while prey remained available. The proportion of hosts carrying a central nucleus can fall even if the number of central nuclei per unit volume rises. The mechanism of retention and use remains unresolved.

## Scope And Provenance

Check the evidence for inheritance and replacement of prey nuclei in the Danish Mesodinium rubrum example.

Selection: The current record links a model of inheritance to population measurements. The two forms of evidence require different interpretations.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75d236c82bb3e28dd39ba175e390fda4382da316.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000630 | data/traits/physiology/karyoklepty.yaml | maintained | karyoklepty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000630 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The discussion now distinguishes nuclear counts per unit volume from the proportion of hosts with a centered nucleus. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 398 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000630 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000630 | The validator accepted the discussion and rejected a missing reference and invalid values for support, status and kind. |
| source check | passed | True | traitmech:000630 | All three passages match the archived article. I checked the counts of hosts and prey nuclei at each step in the model and the effect of host density on prevalence. |
| rendered | passed | True | traitmech:000630 | The page shows the three additional passages. All earlier discussion excerpts and both example organisms remain intact. Only the target changed in the corpus export. |
| taxonomy | passed | True | traitmech:000630 | The full SQLite file matches its pinned checksum. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000630 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000630 | All 150 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | All priority rows are identical. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### Where does the three of eight fraction come from?

evidence: supported. Targets: traitmech:000630.

The illustration assigns one centered nucleus to each of two daughters. One daughter has a spare peripheral nucleus. In the next generation three of four cells have a centered nucleus. If each of those nuclei passes to only one daughter, the count remains three as the number of cells reaches eight. This result depends on the assumed distribution.

### Do the images establish that distribution?

evidence: concern. Targets: traitmech:000630.

The images show different fixed samples. The reader cannot identify any one nucleus across divisions. A centered nucleus in a later sample could be an inherited nucleus or one that changed position.

### Do the two uses of one percent identify the same event?

consistency: supported. Targets: traitmech:000630.

The Results use the starting number of prey as the denominator. The caption uses the number of hosts at the time of sampling. Host numbers change and the experiment includes a dilution. The thresholds do not establish a common date for the disappearance of prey.

### Does the population test the three-nucleus illustration?

consistency: supported. Targets: traitmech:000630.

Continuing the model with three undivided nuclei and no further uptake gives at most three positive hosts among 32 after five rounds. The population with more than 80% positive hosts still had access to prey. It need not have started with three nuclei per host. The contrast cannot establish that a prey nucleus divided.

### Could prevalence fall while central nuclei became more abundant?

evidence: supported. Targets: traitmech:000630.

Yes. Taking half and zero as idealized peripheral shares at constant total density would double the density of central nuclei. If the host density rose fourfold, the share of hosts with a central nucleus would halve. These factors illustrate a relationship between counts. The paper does not supply them as matched measurements of individual lineages.

### Do the observations identify a mechanism for selective retention and use?

graph: unknown. Targets: traitmech:000630.

The observations allow peripheral nuclei to replace a central nucleus. They also allow gains and losses to balance. The proposed distribution assumes that some nuclei persist. It cannot establish why they escape digestion or what a particular retained nucleus contributes. The record still needs direct evidence for a causal path.

## Findings

### function: Selective retention, inheritance and use of prey nuclei remain unresolved

major / open / confirmed; issue key: karyoklepty-control-and-inheritance-mechanism.

The distribution of three nuclei among eight descendants follows from assumptions in the model. The population study permits further acquisition. Stable nuclear density cannot identify a route of inheritance or the function of a particular nucleus. The earlier limits on the photosynthetic estimates also remain.

## Recommended Actions And Acceptance Checks

### review-nuclear-function

Assess evidence for selective retention and nuclear use in a documented host and prey pairing. Preserve the distinction between an inheritance model and observations of particular nuclei.

- Verify units against the underlying data and calculations before quoting an absolute rate as settled.
- Distinguish per-cell and pigment-normalized measurements. Require direct support for a causal role in nuclear retention or use before adding a graph.
- Distinguish the fate of individual nuclei from changes in the fraction of host cells with a central nucleus. Account for further acquisition and the units of each count before claiming an inheritance mechanism.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Definition, two canonical examples and the discussion on nuclear inheritance | supports | The definition requires selective retention and use of nuclei acquired from prey. The Danish example identifies Mesodinium rubrum MBL-DK2009 and its cryptophyte prey. |
| material | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Kim et al. (2017), Cultures and Experiment 2 Methods | supports | The authors identify the Danish culture and its prey. They sampled separate dates and diluted the cultures on day 10. |
| model | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Kim et al. (2017), Model for maintenance of the centered nucleus and Figure 9 caption | supports | The founder takes up three prey nuclei. The caption places one central and two peripheral nuclei in the founder, then two central and one peripheral nucleus across the first two daughters. |
| images | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Kim et al. (2017), Confocal microscopy and Figure 9 caption | supports | The authors examined fixed cells. The caption assigns the six panels to days 0, 1, 4, 8, 13 and 19. |
| hosts | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Kim et al. (2017), Experiment 2 Results on prevalence, Figures 5F and 6 | supports | The authors report that over 80% of hosts had a central prey nucleus across five divisions from day 4 to day 13 in the group with the most prey. Figure 5 reports triplicate flasks and 20 cells per sample. |
| prey | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Kim et al. (2017), Cell divisions in Experiment 2 and the Figure 5 caption | supports | The Results compare the day 10 prey concentration with its initial value. The stars compare prey abundance with host abundance. The authors report prey below detection on day 16 in the group with the most prey. |
| density | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Kim et al. (2017), Experiment 2 Results on prey nuclei and Figure 7 caption | supports | After the day 10 dilution in the high prey group, about half of the retained nuclei were peripheral. Six days later the authors detected none in that category. Total density changed little. They computed it from host density and counts per host. |
| arithmetic | research/karyoklepty-accounting-sources-2026-12-27.json; Inventory of the illustrated lineage and the conditional density comparisons | supports | The illustrated distribution conserves three nuclei through three rounds of division. Host density changes the fraction of hosts with central nuclei even when the number of central nuclei per unit volume is fixed. |
| earlier | reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml; Earlier assessment of centered prey nuclei | context_only | The authors classified nuclei in fixed samples. The earlier review explains why counting them does not measure how often an individual nucleus divided. |
| prior | reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.yaml; Earlier assessment of nuclear use | context_only | The preceding review found that estimates of electron transport also depend on pigment content. The origin and function of a particular nucleus remained open. |

## Limits And Additional Notes

- This review used the full article XML and captions. The original figure images and cell-level trajectories were unavailable for a fresh check. The local search included ignored filenames, catalog identifiers and nested archive names. It can miss unidentified files and uncached material.
- The calculations test the implications of idealized counts. They do not infer the frequency of a particular inheritance route, the identity of a nucleus or a population growth rate.
- The comparisons apply to the Danish isolate studied by Kim et al. The separate example of Mesodinium chamaeleon and the earlier work on transcript and pigment measurements were outside the present assessment.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T204700Z-mesodinium-nuclear-counts
kind: record
repository: CultureBotAI/TraitMech
title: What can counts of prey nuclei tell us about inheritance in Mesodinium?
started_at: '2026-12-27T20:37:39Z'
finished_at: '2026-12-27T20:47:00Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the model and figure captions against the
    reported sampling dates, the changing host population and the definitions of the
    counts.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The authors illustrate three nuclei among eight descendants. The population
  measurements describe different cells on different days while prey remained available.
  The proportion of hosts carrying a central nucleus can fall even if the number of
  central nuclei per unit volume rises. The mechanism of retention and use remains
  unresolved.
scope:
  description: Check the evidence for inheritance and replacement of prey nuclei in
    the Danish Mesodinium rubrum example.
  selection: The current record links a model of inheritance to population measurements.
    The two forms of evidence require different interpretations.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Other species and isolates
    reason: The counts and the model refer to one documented host and prey pairing.
source:
  git_revision: 75d236c82bb3e28dd39ba175e390fda4382da316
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
    sha256: 34c79365935c9d39bf2a1ab326b31dea12de79cdd6a23f04fc687f8d00b56640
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
  - path: dashboard/index.html
    sha256: afc4ab97615cf919e3ea17d1f555bf890475580183bec180e8f0ac760fc8c3b1
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 20e3662b26fd92f26c4ed2134a987ff100bcb2843e04e858ec3056df0eb9c981
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
    role: context
  - path: history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
    sha256: 4b28df46aa5cc5ba698442087589daa15c8c229f29cc19455ce871e0a2d9822a
    role: context
  - path: history/records/karyoklepty/2026-12-26T221354Z-codex-b0fb39.yaml
    sha256: eba648f5fe1dac6b3c9e5aaf1f24e1274e43a895db0a15ba727dc892803bf848
    role: context
  - path: history/records/karyoklepty/2026-12-27T000739Z-codex-b19609.yaml
    sha256: 621f17362b235983a6a0fcfa63984c12245769675adb15357e4bdde3729d65c0
    role: context
  - path: history/records/karyoklepty/2026-12-27T034035Z-codex-f3ca7c.yaml
    sha256: e1d04d9fc23b3e86510e9beab5ef0f4fcc8e56eacbf709220eea607db7da77ee
    role: context
  - path: history/records/karyoklepty/2026-12-27T064658Z-codex-279663.yaml
    sha256: 2aab722e6f5cd2d5dad32d260d60933f407292039716268fecb6a954e46b4227
    role: context
  - path: history/records/karyoklepty/2026-12-27T132602Z-codex-e44acd.yaml
    sha256: f44e98d3aa153b16c3d0ffc7efeeb66ad7e5246cbb2c01f762840831d2bce1f4
    role: context
  - path: history/records/karyoklepty/2026-12-27T152201Z-codex-833664.yaml
    sha256: de696b76406b7ec4969a27913980e61059faaddfd095cbec4d348ae2be3c47d6
    role: context
  - path: history/records/karyoklepty/2026-12-27T204044Z-codex-634cec.yaml
    sha256: 217e5afcc28ba87c028d93baf49e5f6627823a888f92a0187232247aca198665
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
    sha256: 9e92e015f1fb98a510280f397bd755a123ed77bb82b662afc9b4255bd043a789
    role: context
  - path: pages/category/ecology.html
    sha256: d162ca3c2e63aefc05321b6ae7b8f444ac499e3eec08e84fe3d82e4b5635dc40
    role: context
  - path: pages/category/environment.html
    sha256: d29838ac168b567ad453625cbe916f3857e578eb6abceb5d7ec91526e2038d65
    role: context
  - path: pages/category/genomics.html
    sha256: e6580ccebf46f3f174264539f93a702b227745f4b6a99b95eb59ba71251c8365
    role: context
  - path: pages/category/metabolism.html
    sha256: 82f36e71bebc61783b2f94bcda8be8ce359f89d0fe82b1356ca1a0d03315df8e
    role: context
  - path: pages/category/morphology.html
    sha256: 89fc5998134beb7cff7bbb7698b2346b5dbf44e40c3cb60e6144d94d06e8005f
    role: context
  - path: pages/category/observation.html
    sha256: 37d9dd6c15fc6ca64506cbb902a405602dc0b58115abfeeba7ffb33dc05b5de6
    role: context
  - path: pages/category/other.html
    sha256: a715a9552c34f5e087588355547e8f51dfbb8e5a6c756ae598f6f4c11061f1a8
    role: context
  - path: pages/category/physiology.html
    sha256: 20ad80defc8013905b77dd59acc4e37bc3900c46078eb48722ea363191cdb21f
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b3b0b2ff86e30dd5b9018e857cd9921663ae2b29cc866d5effcd88a02cf94ca7
    role: context
  - path: pages/category/upper.html
    sha256: 80e444db2259bdb601acd2bbf0ef66b0e9d7e567dd0deaa3b0159cb6aed62770
    role: context
  - path: pages/data/traits.json
    sha256: 666d46caa777a4770e4d0a095dab35b4492e7e31247a172a497e7e067b53b863
    role: context
  - path: pages/graph.html
    sha256: 52971afad76b86cfc952290722b984cfbc32e38705b3959406c7e4fe9d37048b
    role: context
  - path: pages/index.html
    sha256: 126a65c3d8c2e2d1d579a3e56e5cc9789f1a448e4558b6d2c5e7534f339fe792
    role: context
  - path: pages/map.html
    sha256: c101c508e7cf9f6d09e764502cd3a9289f848d88673ebce340ad01e7f6cc91e4
    role: context
  - path: pages/sequence-map.html
    sha256: 3dfbc81ca9089ea85a3e337aafb70b1b3ca935ab2126aef5d65453199f85affe
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 4066e7c662b39e8b2f3e836418e0634a606793873712986fabfa0fa98a160531
    role: context
  - path: pages/umap.html
    sha256: 6fc8d3aef1f001d1dcacacc399614a77a701fe4d974ef624dff2001ef71b12bc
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
  - path: reports/metpo_2026_06_12_release_delta.tsv
    sha256: afe858d2aa0ade08322c7808d5917ff370e069ba02c2642d483342db8e9323ac
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/karyoklepty-accounting-research-2026-12-27.md
    sha256: 0d3f6d0bec491a14ecbe83fb86b354c0d264fb5d08e032bfedb61f1fe6899c1e
    role: context
  - path: research/karyoklepty-accounting-sources-2026-12-27.json
    sha256: c13d5a0bd6df3200563ec087e0e622543928f322d8c90fb6e5f27e31ac0686fd
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
    role: context
  - path: research/karyoklepty-electron-transport-research-2026-12-27.md
    sha256: f5e68abe4f87376da56b225aea6acd03827eb83b5951125043ea9bb9ec069fa2
    role: context
  - path: research/karyoklepty-electron-transport-sources-2026-12-27.json
    sha256: 29621961e3213453dab32eda91af1031ea7e2139c2e7ef5a8765134a2f25300d
    role: context
  - path: research/karyoklepty-inheritance-research-2026-12-27.md
    sha256: 1d4bdf43d84bd6c88ff655e14a21c6ac37bd13101cad006354295630afebc403
    role: context
  - path: research/karyoklepty-inheritance-sources-2026-12-27.json
    sha256: bdda66253ccec87cf3de0e4a471e5a7a03be17d2adbcab3384e70c5c55da6114
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.json
    sha256: 708761069f6109a45f025e151154f60963d5c5d3c4fcbc43ac1cc2d3530e8b88
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.md
    sha256: 5c5fd8187424c0504355fc50db544cd423e7abed57795097b5d80e4752b575d4
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.json
    sha256: f6c01ad58ef00a151da1f6e4c8b49083c07f7582dcf42885302139461214b1c0
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.md
    sha256: 5350cc0dcc82d73170a5a61d06a9b469b150d8cbd9b210ef17cafe4e3bad5497
    role: context
  - path: research/karyoklepty-nuclear-size-research-2026-12-27.md
    sha256: e27263238c9a2a95a5e5d76f89736ee6f264744b3fdf4d00c2acb93d6e374cc2
    role: context
  - path: research/karyoklepty-nuclear-size-sources-2026-12-27.json
    sha256: 30e9fa9ffac04e94f7d39c8f39fd11edf489539c6e998d3fe009476edabc062d
    role: context
  - path: research/karyoklepty-physiology-research-2026-12-27.md
    sha256: b40c11835564c1ef2950e6325b53ad5e52345bb840aa3c850912e256058d2227
    role: context
  - path: research/karyoklepty-physiology-sources-2026-12-27.json
    sha256: 58ce916cef95c5fce0d43477e290becad77cb734784f3a6858042b3207e879d4
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-27.md
    sha256: 81f018ffa10e6edae2e10427ee96c819c11f4c8f85e2ccc9b27e98752c819ab8
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-27.json
    sha256: 57558f6443c32c79d2592b2dd7a37c434c59f323ec11eac6f5c427fabb069de4
    role: context
  - path: research/kleptoplasty-inheritance-sources-2026-12-27.json
    sha256: b91fac5d79e493391e372127046503aa90a2ca8ea0ccb8bdfde4ededbb7f077d
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.md
    sha256: 38a4446090dc13649bf1690eb3a1e7f89895a2e924a08959f31e4b3b81cfe723
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
    sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
    role: context
  - path: reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.yaml
    sha256: 61e07c91ca5c358151e561c58286e669d5143507f464c1c96495615cd614c18f
    role: context
  - path: reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.md
    sha256: fc625626a45477e7aaa3135fc4adc11167ba6026bdc4bbbf0ff50888a4ada5cf
    role: context
  - path: reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.yaml
    sha256: 5866348ddf8f7e4447926a129dc80d6431c6a80f81725a1a393e532c386f6072
    role: context
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.md
    sha256: 058c3eb5152fa890df716048352ceb72e8559c177c85efd3efb737fd02016d72
    role: context
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.yaml
    sha256: 26eea58fd09ecd6cf21544d1f55ac4011a7bf9618a4c43793669a5f093d76c38
    role: context
  - path: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.md
    sha256: 02da543c33950f01b255d494e47ee77223fa17ddcf12fb97543ad7c4c994e352
    role: context
  - path: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.yaml
    sha256: a7e1c6a62cc4d24eafecce129ad5f01a8e6dba9e1612a70e933dba3d8f4b45f3
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  - path: tests/test_add_karyoklepty_trait.py
    sha256: deacce0ec5d527abbb5ee9dd7599aaa9dd486fbce917c13cb74c8cc6554b7b21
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
  target_id: traitmech:000630
  path: data/traits/physiology/karyoklepty.yaml
  label: karyoklepty
  ownership_note: Review the evidence for retention as Mesodinium cells divide. Test
    whether changes in the number of prey nuclei per host can distinguish dilution
    from loss or replacement and check the underlying counts.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000630
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion now distinguishes nuclear counts per unit volume from the
    proportion of hosts with a centered nucleus. All 1,075 other discussions are unchanged.
  target_ids:
  - traitmech:000630
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000630
  command: just validate data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000630
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 398 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_add_karyoklepty_trait.py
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
  - traitmech:000630
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: Validate the proposed discussion and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All three passages match the archived article. I checked the counts of
    hosts and prey nuclei at each step in the model and the effect of host density
    on prevalence.
  target_ids:
  - traitmech:000630
  command: Compare the three new excerpts and the model with the Results and figure
    captions
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page shows the three additional passages. All earlier discussion excerpts
    and both example organisms remain intact. Only the target changed in the corpus
    export.
  target_ids:
  - traitmech:000630
  command: Compare the updated discussion, evidence and example organisms with the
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
  - traitmech:000630
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 150 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: Definition, two canonical examples and the discussion on nuclear inheritance
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The definition requires selective retention and use of nuclei acquired
    from prey. The Danish example identifies Mesodinium rubrum MBL-DK2009 and its
    cryptophyte prey.
  snapshot_sha256: 20e3662b26fd92f26c4ed2134a987ff100bcb2843e04e858ec3056df0eb9c981
- evidence_id: material
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Kim et al. (2017), Cultures and Experiment 2 Methods
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The authors identify the Danish culture and its prey. They sampled separate
    dates and diluted the cultures on day 10.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: model
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Kim et al. (2017), Model for maintenance of the centered nucleus and Figure
    9 caption
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The founder takes up three prey nuclei. The caption places one central
    and two peripheral nuclei in the founder, then two central and one peripheral
    nucleus across the first two daughters.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: images
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Kim et al. (2017), Confocal microscopy and Figure 9 caption
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The authors examined fixed cells. The caption assigns the six panels to
    days 0, 1, 4, 8, 13 and 19.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: hosts
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Kim et al. (2017), Experiment 2 Results on prevalence, Figures 5F and 6
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The authors report that over 80% of hosts had a central prey nucleus across
    five divisions from day 4 to day 13 in the group with the most prey. Figure 5
    reports triplicate flasks and 20 cells per sample.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: prey
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Kim et al. (2017), Cell divisions in Experiment 2 and the Figure 5 caption
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The Results compare the day 10 prey concentration with its initial value.
    The stars compare prey abundance with host abundance. The authors report prey
    below detection on day 16 in the group with the most prey.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: density
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Kim et al. (2017), Experiment 2 Results on prey nuclei and Figure 7 caption
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: After the day 10 dilution in the high prey group, about half of the retained
    nuclei were peripheral. Six days later the authors detected none in that category.
    Total density changed little. They computed it from host density and counts per
    host.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: arithmetic
  kind: record_content
  reference: research/karyoklepty-accounting-sources-2026-12-27.json
  locator: Inventory of the illustrated lineage and the conditional density comparisons
  accessed_at: '2026-12-27T20:47:00Z'
  support: supports
  summary: The illustrated distribution conserves three nuclei through three rounds
    of division. Host density changes the fraction of hosts with central nuclei even
    when the number of central nuclei per unit volume is fixed.
  snapshot_sha256: c13d5a0bd6df3200563ec087e0e622543928f322d8c90fb6e5f27e31ac0686fd
- evidence_id: earlier
  kind: record_content
  reference: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
  locator: Earlier assessment of centered prey nuclei
  accessed_at: '2026-12-27T20:47:00Z'
  support: context_only
  summary: The authors classified nuclei in fixed samples. The earlier review explains
    why counting them does not measure how often an individual nucleus divided.
  snapshot_sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.yaml
  locator: Earlier assessment of nuclear use
  accessed_at: '2026-12-27T20:47:00Z'
  support: context_only
  summary: The preceding review found that estimates of electron transport also depend
    on pigment content. The origin and function of a particular nucleus remained open.
  snapshot_sha256: a7e1c6a62cc4d24eafecce129ad5f01a8e6dba9e1612a70e933dba3d8f4b45f3
assessments:
- assessment_id: lineage
  area: evidence
  topic: Where does the three of eight fraction come from?
  outcome: supported
  summary: The illustration assigns one centered nucleus to each of two daughters.
    One daughter has a spare peripheral nucleus. In the next generation three of four
    cells have a centered nucleus. If each of those nuclei passes to only one daughter,
    the count remains three as the number of cells reaches eight. This result depends
    on the assumed distribution.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - model
  - arithmetic
- assessment_id: tracking
  area: evidence
  topic: Do the images establish that distribution?
  outcome: concern
  summary: The images show different fixed samples. The reader cannot identify any
    one nucleus across divisions. A centered nucleus in a later sample could be an
    inherited nucleus or one that changed position.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - images
  - earlier
  - model
- assessment_id: denominators
  area: consistency
  topic: Do the two uses of one percent identify the same event?
  outcome: supported
  summary: The Results use the starting number of prey as the denominator. The caption
    uses the number of hosts at the time of sampling. Host numbers change and the
    experiment includes a dilution. The thresholds do not establish a common date
    for the disappearance of prey.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - prey
  - material
- assessment_id: exposure
  area: consistency
  topic: Does the population test the three-nucleus illustration?
  outcome: supported
  summary: Continuing the model with three undivided nuclei and no further uptake
    gives at most three positive hosts among 32 after five rounds. The population
    with more than 80% positive hosts still had access to prey. It need not have started
    with three nuclei per host. The contrast cannot establish that a prey nucleus
    divided.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - model
  - hosts
  - prey
  - arithmetic
- assessment_id: balance
  area: evidence
  topic: Could prevalence fall while central nuclei became more abundant?
  outcome: supported
  summary: Yes. Taking half and zero as idealized peripheral shares at constant total
    density would double the density of central nuclei. If the host density rose fourfold,
    the share of hosts with a central nucleus would halve. These factors illustrate
    a relationship between counts. The paper does not supply them as matched measurements
    of individual lineages.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - density
  - arithmetic
  - hosts
- assessment_id: mechanism
  area: graph
  topic: Do the observations identify a mechanism for selective retention and use?
  outcome: unknown
  summary: The observations allow peripheral nuclei to replace a central nucleus.
    They also allow gains and losses to balance. The proposed distribution assumes
    that some nuclei persist. It cannot establish why they escape digestion or what
    a particular retained nucleus contributes. The record still needs direct evidence
    for a causal path.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - density
  - earlier
  - prior
  - model
findings:
- finding_id: function
  issue_key: karyoklepty-control-and-inheritance-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Selective retention, inheritance and use of prey nuclei remain unresolved
  description: The distribution of three nuclei among eight descendants follows from
    assumptions in the model. The population study permits further acquisition. Stable
    nuclear density cannot identify a route of inheritance or the function of a particular
    nucleus. The earlier limits on the photosynthetic estimates also remain.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - model
  - images
  - hosts
  - prey
  - density
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: review-nuclear-function
  description: Assess evidence for selective retention and nuclear use in a documented
    host and prey pairing. Preserve the distinction between an inheritance model and
    observations of particular nuclei.
  finding_ids:
  - function
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify units against the underlying data and calculations before quoting an absolute
    rate as settled.
  - Distinguish per-cell and pigment-normalized measurements. Require direct support
    for a causal role in nuclear retention or use before adding a graph.
  - Distinguish the fate of individual nuclei from changes in the fraction of host
    cells with a central nucleus. Account for further acquisition and the units of
    each count before claiming an inheritance mechanism.
links:
- research/karyoklepty-accounting-sources-2026-12-27.json
- research/karyoklepty-accounting-research-2026-12-27.md
- history/records/karyoklepty/2026-12-27T204044Z-codex-634cec.yaml
- research/karyoklepty-inheritance-sources-2026-12-27.json
- research/karyoklepty-nuclear-size-sources-2026-12-27.json
- reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
- reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.yaml
- reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.yaml
- reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.yaml
limitations:
- This review used the full article XML and captions. The original figure images and
  cell-level trajectories were unavailable for a fresh check. The local search included
  ignored filenames, catalog identifiers and nested archive names. It can miss unidentified
  files and uncached material.
- The calculations test the implications of idealized counts. They do not infer the
  frequency of a particular inheritance route, the identity of a nucleus or a population
  growth rate.
- The comparisons apply to the Danish isolate studied by Kim et al. The separate example
  of Mesodinium chamaeleon and the earlier work on transcript and pigment measurements
  were outside the present assessment.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- karyoklepty
```
