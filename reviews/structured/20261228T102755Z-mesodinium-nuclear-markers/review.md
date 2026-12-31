# What does prey DNA in starved Mesodinium tell us about the retained nucleus?

- Review: 20261228T102755Z-mesodinium-nuclear-markers
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T10:16:19Z
- Finished UTC: 2026-12-28T10:27:55Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Most starved ciliates had lost the prey nucleus, yet DNA from the cultures still represented nearly all of the prey reference genes. The counts refer to cells and to genes, respectively. The evidence cannot establish the gene complement of an individual nucleus or explain how it survives.

## Scope And Provenance

Compare microscopy and gene recovery in Mesodinium rubrum and distinguish evidence for nuclear and plastid function.

Selection: One active class without a graph for which the same study reports nuclear prevalence and a pooled gene survey.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f5e26a20e8e1780d22e51d8a4618b62c0667078b.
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
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | Only the karyoklepty discussion about control and inheritance changed among 1,111 rows. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 418 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | All 2,071 history links passed. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 1,001 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000630 | The writer accepted the updated record. Removing a citation and using an invalid support value each failed validation on a trial copy. |
| source check | passed | True | traitmech:000630 | All five record excerpts and 34 discussion excerpts matched seven archived sources after normalizing ligatures and whitespace. Five new excerpts have individual page or paragraph locations. |
| rendered | passed | True | traitmech:000630 | Only the target record changed in the trait export. The mechanism discussion gained five excerpts. The page preserves both examples and the open mechanism question. |
| taxonomy | passed | True | traitmech:000630 | All 1,001 identifiers resolved. The same 88 label differences occurred on other records in both versions. |
| qc | passed | True | traitmech:000630 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000630 | All 183 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000630 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000630 | The priority scores, rows and dashboard were unchanged. The record still needs a graph. |
| figures | passed | True | traitmech:000630 | The drawings distinguish the nucleomorph from the prey nucleus. Figure 3a has two bars per DNA sample, with the bar for k-mer screening higher in both. Three readings across each bar agreed. The percentage range comes from the text. |
| markers | passed | True | traitmech:000630 | The citation for continued psbA expression leads to Johnson et al. The abstract describes a separate nuclear signal. A calculation with proportional contributions reproduced the same relative profile for one and two sources in 147 illustrative cases. These are mathematical checks, with no additional biological samples. |

## Scientific And Domain Assessments

### Can the nucleomorph identify a retained Teleaulax nucleus?

identity: supported. Targets: traitmech:000630.

The nucleomorph is a remnant of an earlier red algal nucleus. It belongs to the plastid complex. Its presence cannot identify a separately retained prey nucleus.

### Why can most prey genes remain detectable when most cells have lost the nucleus?

quantity: supported. Targets: traitmech:000630.

Microscopy estimates prevalence among hosts. The DNA survey counts different genes across a sample. A minority of hosts could contribute many genes to the pool. There is no numerical contradiction.

### Does the percentage establish the contents of one retained nucleus?

evidence: unknown. Targets: traitmech:000630.

A pooled sample can include sequences from several cells. The reference is transcript-derived, and the alignment threshold allows partial coverage. The data establish broad representation of the prey gene set. The completeness of a particular nucleus remains open.

### Which genetic compartment carries each marker?

grounding: supported. Targets: traitmech:000630.

Johnson et al. describe a nuclear gene whose product serves the plastid. The later paper assigns psbA to the plastid. The two signals need not change together.

### Is the later psbA claim an independent repeat?

provenance: supported. Targets: traitmech:000630.

The later discussion cites Johnson et al. for this specific claim. Its authors also report their own transcriptome analysis. These roles are distinct.

### Can similar RNA profiles distinguish one active nucleus from several?

consistency: unknown. Targets: traitmech:000630.

When the relative expression of every gene is the same in two sources, adding their transcript counts preserves the relative profile. The observed similarity permits more than one allocation of transcription to nuclei.

### What accounts for keeping a functional prey nucleus?

graph: unknown. Targets: traitmech:000630.

The membrane connection in the free alga does not show how the ciliate spares a nucleus during digestion. Neither population-level gene recovery nor plastid transcription identifies a physical or protein-mediated cause of selective nuclear retention.

## Findings

### fate: The fate and activity of individual prey nuclei remain unresolved

minor / open / confirmed; issue key: retention-of-individual-prey-nuclei.

The DNA and RNA results concern populations. The nucleomorph, plastid and prey nucleus are distinct sources of genetic material. The observed signals cannot identify which nucleus survived digestion, remained active or entered a daughter cell.

## Recommended Actions And Acceptance Checks

### check-sorting

Check published evidence connecting selective survival of a prey nucleus to function in the same host and prey system.

- Identify the host, prey and nuclear compartment. Keep nucleomorph and plastid observations separate.
- Distinguish an individual nucleus from the union of genes detected in a culture. Establish which cell and compartment supplied the signal.
- Require a supported physical cause or verified molecular contribution linking selective retention to nuclear use.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Definition and discussion on nuclear control and inheritance | supports | The phenotype requires selective retention and use of prey nuclei. The record separates nuclear use from uptake, plastid retention and detection of prey DNA. |
| anatomy | DOI:10.1038/s41396-020-00830-9; Page 1057, introduction, and page 1058, Figure 1a–c and color key | supports | The diagram distinguishes the red algal nucleomorph in the plastid complex from the Teleaulax nucleus. The starved cell drawing retains the former. The outer membrane connection in the caption refers to free-swimming prey. |
| counts | DOI:10.1038/s41396-020-00830-9; Pages 1057–1059, collection criteria and Figure 1 caption, and p. 1066, discussion of the centered prey nucleus | supports | At collection, at least 90% of starved ciliates had lost the prey nucleus. The authors also report that fewer than 10% retained the enlarged centered prey nucleus. The check of 20 stained cells concerns the well-fed condition. |
| genes | DOI:10.1038/s41396-020-00830-9; Pages 1059 and 1061, species assignment and detection in starved samples, and pp. 1063–1064, Results and Figure 3a | supports | The 72,061 prey genes represent distinct reference transcripts. DNA from the two starved samples yielded 97.3–99.9% of the set. The alignment method requires greater than 70% coverage of a gene. The other method uses estimated nucleotide identity. |
| patterns | DOI:10.1038/s41396-020-00830-9; Discussion on p. 1066, paragraph comparing well-fed and starved ciliates | supports | The authors favor transcription by the centered prey nucleus alone. They also describe a possible coordinated contribution by peripheral prey nuclei. |
| original | DOI:10.1038/nature05496; Europe PMC abstract, PMID 17251979, observation on a nuclear gene | supports | The authors report a decline in expression of a cryptophyte nuclear gene involved in plastid function as the population lost prey nuclei. The abstract does not describe the psbA time course. |
| plastid | DOI:10.1186/s12864-015-2052-9; Discussion of carbohydrate metabolism and photosynthetic function, paragraph citing reference 6 for psbA | context_only | The authors identify psbA as a plastid gene and cite the Johnson paper for continued transcription. The reference number, DOI and PMID agree. This is a secondary account of that observation. |
| inference | DOI:10.1186/s12864-015-2052-9; Methods on Antarctic M. rubrum CCMP 2563 and Geminigera cryophila CCMP 2564 | context_only | The authors considered the contribution of remaining free prey small and attributed the cryptophyte transcripts to the retained nucleus. The host isolate and prey differ from the Danish comparison. |
| inventory | research/karyoklepty-markers-sources-2026-12-28.json; Comparison of cell counts, DNA recovery and RNA origin | supports | Three archived documents support the comparison. Five excerpts are tied to specific passages. The account identifies the distinction between the two markers. |
| prior | reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.yaml; Open finding on individual prey nuclei | context_only | The earlier comparison in Mesodinium chamaeleon left the fate of nuclei in daughter cells open. It concerns another host species. |

## Limits And Additional Notes

- The two methods in Figure 3a tested the same two DNA samples. They do not supply four independent samples or establish the completeness of a single nucleus.
- The organelle positions in Figure 1 are schematic. The drawings do not establish which organelles persisted together in a given cell.
- Only the abstract of Johnson et al. was available for this check. The psbA result is attributed to the later account.
- The evidence supports expression associated with nuclear retention. It leaves the fate of individual prey nuclei and the mechanism that spares them unresolved.
- The study comparison is a self-review based on local primary articles and one abstract. Excerpt matching verifies wording. Other article results, raw reads, individual cell histories and unexamined supplements remain outside the assessment.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed in both versions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T102755Z-mesodinium-nuclear-markers
kind: record
repository: CultureBotAI/TraitMech
title: What does prey DNA in starved Mesodinium tell us about the retained nucleus?
started_at: '2026-12-28T10:16:19Z'
finished_at: '2026-12-28T10:27:55Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the figures, methods and results, followed
    the marker citation and checked the revised record against archived sources.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Most starved ciliates had lost the prey nucleus, yet DNA from the cultures
  still represented nearly all of the prey reference genes. The counts refer to cells
  and to genes, respectively. The evidence cannot establish the gene complement of
  an individual nucleus or explain how it survives.
scope:
  description: Compare microscopy and gene recovery in Mesodinium rubrum and distinguish
    evidence for nuclear and plastid function.
  selection: One active class without a graph for which the same study reports nuclear
    prevalence and a pooled gene survey.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: New inference about nuclear inheritance in other isolates or in Mesodinium
      chamaeleon
    reason: The DNA comparison is specific to the Danish isolate of M. rubrum and
      its Teleaulax prey.
source:
  git_revision: f5e26a20e8e1780d22e51d8a4618b62c0667078b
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
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 57835c991cbe74ec4c79833c8c470b3ca54202e35ae1367bb9cb5fb693694225
    role: context
  - path: app/discussions/data.js
    sha256: 95eae33bbb5dcdd62ef2aa97894598d556a25334f21517b476b82e6631aa6a83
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
    sha256: 52a1f432e5eaf04c544c40cb9f1e06c4d1e2b31ba8d830de9c85010ffd21d6f2
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: c2bfcbeab27ee9b1edd618b649140b42dc985a7d371c8b7dffe325df3276a2f6
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: 000f45b918ba3fabcb4085f6051c18a8809e6cb75fd19ed4d750323494612169
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 930e7383840d17107e4da5aade25f77d0f331b122e5517c3e785aa6fc9ca85b1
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
  - path: history/records/karyoklepty/2026-12-28T045741Z-codex-dfe745.yaml
    sha256: cd4205e495e50560a9cf7ebed4bed6dddae60e22867e235bd33c44af5fa94ed1
    role: context
  - path: history/records/karyoklepty/2026-12-28T061553Z-codex-0168ad.yaml
    sha256: b1997ffe93b972145c127931e7ecf410f67f16626462825f20e65e21c544f9eb
    role: context
  - path: history/records/karyoklepty/2026-12-28T081029Z-codex-770cb4.yaml
    sha256: 409aecb5d9a31b59401d5cd7e620efebaadf6773bc5eb44407caf266bc1934f8
    role: context
  - path: history/records/karyoklepty/2026-12-28T101942Z-codex-62a25a.yaml
    sha256: 277f2ff25a447ff20bb14e848bf03f5d35a3194d91f9da06119cac437cf7b947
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
    sha256: 07683e9132a66771a084ec10b299441c7649ed41b55638349d0451a3e4c9de85
    role: context
  - path: pages/category/ecology.html
    sha256: 7203c4488c2ddb935a050f257626be58f6c77ae62bdd216d0ea5ddcdae9d5504
    role: context
  - path: pages/category/environment.html
    sha256: e3ee8ac8cfdf8ce36024cb351be14503ba3cca303c8d62288263552b48c37d6d
    role: context
  - path: pages/category/genomics.html
    sha256: 9daffc7c403440b25d6f0d2c45059597186f0ab966d5e86f2622d2b7b09f4738
    role: context
  - path: pages/category/metabolism.html
    sha256: 49dac3bcf84fbeebb02703e856661c9b08f78e06cf09a9f702df559774aa3c11
    role: context
  - path: pages/category/morphology.html
    sha256: 0402cb285fe4bdbb55490637da088f0f72c540754b20ee48884371c47bad7bb8
    role: context
  - path: pages/category/observation.html
    sha256: 7c8d6d7b3d6c8acc6dc52b5bd8d6daac01a5212ef11de97f9852d01787846d58
    role: context
  - path: pages/category/other.html
    sha256: 90648c4d6a8ac7ac7ee7d20829cd942a2ad3038815d0f9b5c3a95cfac9756f01
    role: context
  - path: pages/category/physiology.html
    sha256: c760886c2396f1676b05d0b24d4bbd2bb5291f2c222c52bf203981ca029e0149
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e8b2e3baf7058f86f806622473b4cbe51653036dadd8f4a63811b7b4ac5ae7af
    role: context
  - path: pages/category/upper.html
    sha256: 89aa3bfe75a6fc535733a88020ce627727536ef2489926e195f34a8b2d907028
    role: context
  - path: pages/data/traits.json
    sha256: 344adb7c3328bb4e9f3e4e1191940169c9291f25f7049b0d8d161716bb01bdea
    role: context
  - path: pages/graph.html
    sha256: 95201f5731161a94d3af57afb4c33fbf807154f68406fed849d2cf6795ef73a2
    role: context
  - path: pages/index.html
    sha256: c6e05796d36124f7def13ca04b45c2c649398a68c73928bdd797f8a7d6a6a674
    role: context
  - path: pages/map.html
    sha256: ff200ae853cd217eb5eab0f79e78993ca304dcfc4c6e1f92b8a98f2f38d394b9
    role: context
  - path: pages/sequence-map.html
    sha256: 78de87cf7cf09427200452b855cb212af379c28751da71894eabe0ebc8cdc1e5
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 607f3388c5ba83b7be371827de62b50b78f1adb52101a122b45dd9e768601933
    role: context
  - path: pages/umap.html
    sha256: 54c39bee5eeacdac7203229ddaeaadc7ffba96756848063e8199a39ec6916d0d
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 870f0c84faf28e4abbe0af295373dd81f785e7c5723c4cf5ccf5d5ba1a13725f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e56a39bf195d4846fe2fce25a8224bf6ec43a5f6d6d5f9b05d730474bb01f6a2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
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
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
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
  - path: research/karyoklepty-correlations-research-2026-12-28.md
    sha256: e36e30a36e5f17d959eb89875e15fc5afcadf475c67844e7c639118f9443ff60
    role: context
  - path: research/karyoklepty-correlations-sources-2026-12-28.json
    sha256: b46f71b5c89d559eebf3a81fb5c86a250b0944d43378336850c521e0dcbb6ff4
    role: context
  - path: research/karyoklepty-dilution-research-2026-12-28.md
    sha256: 2f176896055571e201fef0a19d9cdc0e6bd365535b999873700c6005183067c3
    role: context
  - path: research/karyoklepty-dilution-sources-2026-12-28.json
    sha256: f2fcdb8f6f48d9fb3090a40a9a556b9219ad81101c3ef0593867872ed660649b
    role: context
  - path: research/karyoklepty-division-research-2026-12-28.md
    sha256: eb5f36881fd8e4a779e0527d90c526362e70752f73896855fc0b8fe31cb779bf
    role: context
  - path: research/karyoklepty-division-sources-2026-12-28.json
    sha256: b4bbb582968a106deffb4b523ad1ee909d0c7b74eaf952e0cdc53cfaf6bcdd91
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
  - path: research/karyoklepty-markers-research-2026-12-28.md
    sha256: 28e307fbf078de2f1290b3459ac0814e8ce13a5dfa9f8fe1baac9ed5ccf76293
    role: context
  - path: research/karyoklepty-markers-sources-2026-12-28.json
    sha256: 681b7fa5eb0faeab1a7920f82dc9a024cd1dfe11d0e76366dd6dae7ea2d6f276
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
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: research/kleptoplasty-inheritance-research-2026-12-27.md
    sha256: ef51a603967635e39bbd33aafda5934b8854a5c3aaec31ae0ae70bdb493b993c
    role: context
  - path: research/kleptoplasty-inheritance-sources-2026-12-27.json
    sha256: b91fac5d79e493391e372127046503aa90a2ca8ea0ccb8bdfde4ededbb7f077d
    role: context
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.json
    sha256: 91187f5a6a1a80d654b71777d7a06d92849de4eda7183b430a42310a468c465e
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.json
    sha256: 74376f4a8825a570e3e56c0a7bfed0f61493e122cd2c59a7aaded20ec6c45a97
    role: context
  - path: research/kleptoplasty-sorting-research-2026-12-27.md
    sha256: f80a2aed53d2fe7474bf3f8cf706f906384d1f1bb63f545702e68de3b530a8d0
    role: context
  - path: research/kleptoplasty-sorting-sources-2026-12-27.json
    sha256: 9f9422260c184ac6cb49081901167526c70cb0b83798f57bd4d6a6b7f2b9da7e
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
  - path: reviews/structured/20261227T085534Z-rapaza-plastid-inheritance/review.md
    sha256: 40c30c764a1cc2e54a4eff8f78ca5dfa4070706d9832991690cb13507f950f95
    role: context
  - path: reviews/structured/20261227T085534Z-rapaza-plastid-inheritance/review.yaml
    sha256: 95d662d601bf7ee22fd8c417086ebfb8476284af6292acfbb74a044d3f49260e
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
  - path: reviews/structured/20261227T204700Z-mesodinium-nuclear-counts/review.md
    sha256: da4998b904f159b54367db0dc2e23c537c8b1d134b731077687cb2dcb4395a46
    role: context
  - path: reviews/structured/20261227T204700Z-mesodinium-nuclear-counts/review.yaml
    sha256: c7d46b630e959b47cf51d1ab00744a788d972596b7b7a44ffed73246d14752a4
    role: context
  - path: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.md
    sha256: b1f72f0c4811124a512ebe5fece4d136e3f49a3a7647f4e1c64787c55a027952
    role: context
  - path: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.yaml
    sha256: 7b16ad82a917b6fb30f2665732b356816c4be0638cf0ac2e8774979dc831bd72
    role: context
  - path: reviews/structured/20261228T062213Z-mesodinium-division-counts/review.md
    sha256: 973a6150ff358038b3c3c0b602c7cb24253a864d41fc45f699aec0aa69b4b7a3
    role: context
  - path: reviews/structured/20261228T062213Z-mesodinium-division-counts/review.yaml
    sha256: 9e36d0a035bb7a32468e54c62caae428eeec8f032b5291a47a628c46c51d08c7
    role: context
  - path: reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.md
    sha256: 748c15903050ec89988f5c6eb46bdfe25e8c0d073f5b68e5d8bb78c74f0f2968
    role: context
  - path: reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.yaml
    sha256: 6ec141889589b63d920142206e3360f677806dde33d0424fff4b5d10c6283cb1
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
  target_id: traitmech:000630
  path: data/traits/physiology/karyoklepty.yaml
  label: karyoklepty
  ownership_note: Check how the studies distinguish a captured algal nucleus from
    a nucleomorph and plastid DNA. Seek direct evidence that a physical process retains
    the prey nucleus.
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: Only the karyoklepty discussion about control and inheritance changed among
    1,111 rows.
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
  summary: All 418 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000630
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
  summary: All 2,071 history links passed.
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
  summary: All 1,001 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000630
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The writer accepted the updated record. Removing a citation and using an
    invalid support value each failed validation on a trial copy.
  target_ids:
  - traitmech:000630
  command: Check the candidate and two invalid copies
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All five record excerpts and 34 discussion excerpts matched seven archived
    sources after normalizing ligatures and whitespace. Five new excerpts have individual
    page or paragraph locations.
  target_ids:
  - traitmech:000630
  command: Match every excerpt to the archived sources
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only the target record changed in the trait export. The mechanism discussion
    gained five excerpts. The page preserves both examples and the open mechanism
    question.
  target_ids:
  - traitmech:000630
  command: Check the rendered trait, discussion and corpus export
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1,001 identifiers resolved. The same 88 label differences occurred
    on other records in both versions.
  target_ids:
  - traitmech:000630
  command: Resolve the examples with the local July 2026 taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 183 inputs matched the local source commit.
  target_ids:
  - traitmech:000630
  command: Compare review inputs with Git objects
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000630
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The priority scores, rows and dashboard were unchanged. The record still
    needs a graph.
  target_ids:
  - traitmech:000630
  command: Compare priority rows and both HTML views with the source data
  exit_code: 0
  expected_exit_code: 0
- check_id: figures
  name: figures
  status: passed
  required: true
  summary: The drawings distinguish the nucleomorph from the prey nucleus. Figure
    3a has two bars per DNA sample, with the bar for k-mer screening higher in both.
    Three readings across each bar agreed. The percentage range comes from the text.
  target_ids:
  - traitmech:000630
  command: Read Figures 1 and 3 and check the order of the DNA bars
  exit_code: 0
  expected_exit_code: 0
- check_id: markers
  name: markers
  status: passed
  required: true
  summary: The citation for continued psbA expression leads to Johnson et al. The
    abstract describes a separate nuclear signal. A calculation with proportional
    contributions reproduced the same relative profile for one and two sources in
    147 illustrative cases. These are mathematical checks, with no additional biological
    samples.
  target_ids:
  - traitmech:000630
  command: Follow the citation for psbA and compare both interpretations of the RNA
    profiles
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: Definition and discussion on nuclear control and inheritance
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: The phenotype requires selective retention and use of prey nuclei. The
    record separates nuclear use from uptake, plastid retention and detection of prey
    DNA.
  snapshot_sha256: c2bfcbeab27ee9b1edd618b649140b42dc985a7d371c8b7dffe325df3276a2f6
- evidence_id: anatomy
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Page 1057, introduction, and page 1058, Figure 1a–c and color key
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: The diagram distinguishes the red algal nucleomorph in the plastid complex
    from the Teleaulax nucleus. The starved cell drawing retains the former. The outer
    membrane connection in the caption refers to free-swimming prey.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Pages 1057–1059, collection criteria and Figure 1 caption, and p. 1066,
    discussion of the centered prey nucleus
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: At collection, at least 90% of starved ciliates had lost the prey nucleus.
    The authors also report that fewer than 10% retained the enlarged centered prey
    nucleus. The check of 20 stained cells concerns the well-fed condition.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: genes
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Pages 1059 and 1061, species assignment and detection in starved samples,
    and pp. 1063–1064, Results and Figure 3a
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: The 72,061 prey genes represent distinct reference transcripts. DNA from
    the two starved samples yielded 97.3–99.9% of the set. The alignment method requires
    greater than 70% coverage of a gene. The other method uses estimated nucleotide
    identity.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: patterns
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Discussion on p. 1066, paragraph comparing well-fed and starved ciliates
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: The authors favor transcription by the centered prey nucleus alone. They
    also describe a possible coordinated contribution by peripheral prey nuclei.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: original
  kind: primary_source
  reference: DOI:10.1038/nature05496
  locator: Europe PMC abstract, PMID 17251979, observation on a nuclear gene
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: The authors report a decline in expression of a cryptophyte nuclear gene
    involved in plastid function as the population lost prey nuclei. The abstract
    does not describe the psbA time course.
  snapshot_sha256: 9340baaf8737bb6c0a2546e56dcbbec51d24b35263950942f9ccedaba46510ea
- evidence_id: plastid
  kind: primary_source
  reference: DOI:10.1186/s12864-015-2052-9
  locator: Discussion of carbohydrate metabolism and photosynthetic function, paragraph
    citing reference 6 for psbA
  accessed_at: '2026-12-28T10:27:55Z'
  support: context_only
  summary: The authors identify psbA as a plastid gene and cite the Johnson paper
    for continued transcription. The reference number, DOI and PMID agree. This is
    a secondary account of that observation.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: inference
  kind: primary_source
  reference: DOI:10.1186/s12864-015-2052-9
  locator: Methods on Antarctic M. rubrum CCMP 2563 and Geminigera cryophila CCMP
    2564
  accessed_at: '2026-12-28T10:27:55Z'
  support: context_only
  summary: The authors considered the contribution of remaining free prey small and
    attributed the cryptophyte transcripts to the retained nucleus. The host isolate
    and prey differ from the Danish comparison.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: inventory
  kind: record_content
  reference: research/karyoklepty-markers-sources-2026-12-28.json
  locator: Comparison of cell counts, DNA recovery and RNA origin
  accessed_at: '2026-12-28T10:27:55Z'
  support: supports
  summary: Three archived documents support the comparison. Five excerpts are tied
    to specific passages. The account identifies the distinction between the two markers.
  snapshot_sha256: 681b7fa5eb0faeab1a7920f82dc9a024cd1dfe11d0e76366dd6dae7ea2d6f276
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.yaml
  locator: Open finding on individual prey nuclei
  accessed_at: '2026-12-28T10:27:55Z'
  support: context_only
  summary: The earlier comparison in Mesodinium chamaeleon left the fate of nuclei
    in daughter cells open. It concerns another host species.
  snapshot_sha256: 6ec141889589b63d920142206e3360f677806dde33d0424fff4b5d10c6283cb1
assessments:
- assessment_id: unit
  area: identity
  topic: Can the nucleomorph identify a retained Teleaulax nucleus?
  outcome: supported
  summary: The nucleomorph is a remnant of an earlier red algal nucleus. It belongs
    to the plastid complex. Its presence cannot identify a separately retained prey
    nucleus.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - anatomy
- assessment_id: fraction
  area: quantity
  topic: Why can most prey genes remain detectable when most cells have lost the nucleus?
  outcome: supported
  summary: Microscopy estimates prevalence among hosts. The DNA survey counts different
    genes across a sample. A minority of hosts could contribute many genes to the
    pool. There is no numerical contradiction.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - counts
  - genes
- assessment_id: genome
  area: evidence
  topic: Does the percentage establish the contents of one retained nucleus?
  outcome: unknown
  summary: A pooled sample can include sequences from several cells. The reference
    is transcript-derived, and the alignment threshold allows partial coverage. The
    data establish broad representation of the prey gene set. The completeness of
    a particular nucleus remains open.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - genes
  - counts
- assessment_id: markers
  area: grounding
  topic: Which genetic compartment carries each marker?
  outcome: supported
  summary: Johnson et al. describe a nuclear gene whose product serves the plastid.
    The later paper assigns psbA to the plastid. The two signals need not change together.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - original
  - plastid
  - anatomy
- assessment_id: sources
  area: provenance
  topic: Is the later psbA claim an independent repeat?
  outcome: supported
  summary: The later discussion cites Johnson et al. for this specific claim. Its
    authors also report their own transcriptome analysis. These roles are distinct.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - plastid
  - original
  - inference
  - inventory
- assessment_id: activity
  area: consistency
  topic: Can similar RNA profiles distinguish one active nucleus from several?
  outcome: unknown
  summary: When the relative expression of every gene is the same in two sources,
    adding their transcript counts preserves the relative profile. The observed similarity
    permits more than one allocation of transcription to nuclei.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - patterns
  - counts
- assessment_id: retention
  area: graph
  topic: What accounts for keeping a functional prey nucleus?
  outcome: unknown
  summary: The membrane connection in the free alga does not show how the ciliate
    spares a nucleus during digestion. Neither population-level gene recovery nor
    plastid transcription identifies a physical or protein-mediated cause of selective
    nuclear retention.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - anatomy
  - genes
  - patterns
  - original
  - prior
findings:
- finding_id: fate
  issue_key: retention-of-individual-prey-nuclei
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The fate and activity of individual prey nuclei remain unresolved
  description: The DNA and RNA results concern populations. The nucleomorph, plastid
    and prey nucleus are distinct sources of genetic material. The observed signals
    cannot identify which nucleus survived digestion, remained active or entered a
    daughter cell.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - anatomy
  - counts
  - genes
  - patterns
  - original
  - plastid
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: check-sorting
  description: Check published evidence connecting selective survival of a prey nucleus
    to function in the same host and prey system.
  finding_ids:
  - fate
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the host, prey and nuclear compartment. Keep nucleomorph and plastid
    observations separate.
  - Distinguish an individual nucleus from the union of genes detected in a culture.
    Establish which cell and compartment supplied the signal.
  - Require a supported physical cause or verified molecular contribution linking
    selective retention to nuclear use.
links:
- research/karyoklepty-markers-sources-2026-12-28.json
- research/karyoklepty-markers-research-2026-12-28.md
- history/records/karyoklepty/2026-12-28T101942Z-codex-62a25a.yaml
- research/karyoklepty-transcription-sources-2026-12-26.json
- reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.yaml
limitations:
- The two methods in Figure 3a tested the same two DNA samples. They do not supply
  four independent samples or establish the completeness of a single nucleus.
- The organelle positions in Figure 1 are schematic. The drawings do not establish
  which organelles persisted together in a given cell.
- Only the abstract of Johnson et al. was available for this check. The psbA result
  is attributed to the later account.
- The evidence supports expression associated with nuclear retention. It leaves the
  fate of individual prey nuclei and the mechanism that spares them unresolved.
- The study comparison is a self-review based on local primary articles and one abstract.
  Excerpt matching verifies wording. Other article results, raw reads, individual
  cell histories and unexamined supplements remain outside the assessment.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed in both versions.
tags:
- microbiology
- karyoklepty
- ciliates
```
