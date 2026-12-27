# Which hypha divided in the observation of a branch cluster?

- Review: 20261227T002829Z-runner-forks-and-root-markers
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T00:18:37.187327Z
- Finished UTC: 2026-12-27T00:28:29Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Separate the runner fork from the fine branches in a cluster. Two lateral branches can arise at one point hours apart. The root marker comparison has a discrepancy between the figure and the prose. The origin of repeated forks remains open.

## Scope And Provenance

Assess whether runner branching, observed timing or the RiMST2 measurement accounts for successive forks in a branched absorbing structure.

Selection: The existing discussion names the MST2 lead. The local studies distinguish branch geometry and the tissue sampled.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2a9bb9c931c4b68bd5b613d7541099cb194f651a.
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
| audit uniprot | passed | True | traitmech:000665 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000665 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000665 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000665 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000665 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000665 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000665 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000665 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000665 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000665 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000665 | The structural canonical example audit passed with live resolution disabled. The example and its identifier are unchanged. |
| discussion and provenance tests | passed | True | traitmech:000665 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000665 | The candidate passed the guarded round trip, anchor and excerpt checks. Only the notes for the Sugiura comparison and the existing discussion changed before adding curation history. |
| source check | passed | True | traitmech:000665 | Checked eight passages. Matched the Figure 2 XML link to the original JPEG in the distribution archive. Compared the RiMST2 and AsPT4 bars and Tukey labels with the text. |
| product comparison | passed | True | traitmech:000665 | The trait page contains the new passages and their explanations. The open question now includes five evidence entries from three publications in the discussion index. Graph, protein and priority reports are unchanged. |
| qc | passed | True | traitmech:000665 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000665 | The 113 recorded inputs matched their Git blobs. |
| Corpus priority tests | failed | False | traitmech:000665 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000665 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The priority tables are identical. The target still needs a causal graph. |

## Scientific And Domain Assessments

### What divides in the report about HR1?

identity: supported. Targets: traitmech:000665.

A fork occurs in the runner. The clusters resembling absorbing structures occur at intervals on runners. The first statement cannot establish the architecture of a cluster.

### Can a shared point of origin establish when two branches appeared?

scope: supported. Targets: traitmech:000665.

The obstacle encounter provides a counterexample. One branch emerged hours before another at the same location. Neither the shared point nor a later bifurcation identifies repeated division inside a cluster.

### Does the expression plot support a continuous increase?

consistency: concern. Targets: traitmech:000665.

RiMST2 rose overall between days 14 and 49. The group letters d and e for days 42 and 49 indicate a significant decrease between those dates under the stated Tukey comparison. The authors describe the two markers together. Only the plant marker rises between days 42 and 49.

### Did the authors compare RiMST2 between roots and external branches?

evidence: supported. Targets: traitmech:000665.

The root time course measures RiMST2. The between-tissue panels compare RiSte11, RiPbs2 and RiHog1. None provides a time series of the formation of forks outside the root.

### Can the observations be combined into a single developmental series?

grounding: supported. Targets: traitmech:000665.

The runner observations concern HR1. The geometry comparison concerns MUCL 41833. The existing example concerns DAOM197198. Keep those contexts distinct.

### What could account for the succession of finer forks?

graph: concern. Targets: traitmech:000665.

None of these studies links a physical cause or protein to that sequence in an individual cluster. The explanatory gap remains open.

## Findings

### forks: The origin of successive forks within the cluster is unresolved

major / open / confirmed; issue key: fungal-bas-formation-and-function.

A fork of the runner, branches arising at different times from a common point and expression of a marker in colonized roots do not demonstrate a cause of repeated narrowing and division in the cluster.

## Recommended Actions And Acceptance Checks

### check-forks

Review direct observations linking a local event to successive forks within a cluster on one runner.

- Distinguish the runner, the branches arising from it and later forks within a cluster.
- Check whether the proposed driver accounts for local division into progressively finer hyphae in the cited fungus.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml; Sugiura evidence notes and the open question on the development of a branch cluster | supports | The record now distinguishes a fork of the runner from the repeated division of much finer hyphae growing from it. The example and the definition remain unchanged. |
| prior | reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.yaml; Earlier review of the cluster in Figure 1 | context_only | The previous review identified the position of the cluster in DAOM197198. Overlapping branches made the successive changes in diameter uncertain. |
| runner | DOI:10.1073/pnas.2006948117; Results in the archived extraction, lines 195–196 and strain information on line 277 | supports | The authors report that the R. clarus HR1 runner sometimes forks. They describe clusters separately. The passage does not follow the successive forks within a cluster. |
| timing | DOI:10.1039/d3lc00859b; Results describing Figure 6 and the time origin in the legend | supports | Two branches in R. irregularis MUCL 41833 grew from the same point in opposite directions hours apart. The caption measures time from germination. |
| apex | DOI:10.1039/d3lc00859b; Discussion of obstacle encounters | supports | The authors saw lateral branches and describe no true division of a growing tip. The event near hour 57 does not identify a cluster of progressively finer branches. |
| roots | DOI:10.1111/pbi.14006; Results on RiMST2 and AsPT4 and Figure 2 legend | supports | The prose describes an increase through day 49. Both markers were measured in A. sinicus roots. Panels a–c compare three other genes across spores, colonized roots and external mycelium. |
| plot | DOI:10.1111/pbi.14006; Figure 2g,h in PBI-21-866-g007.jpg, mapped from the XML legend | supports | The mean RiMST2 expression at day 42 is higher than at day 49. The plant marker rises between the same two time points. The panel g letters at days 42, 49 and 56 are d, e and de. |
| inventory | research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json; Figure file, seven sampling days and eight excerpt checks | context_only | The outline of the time course is based on the original image. No expression value was estimated from the height of a bar. The XML and figure are parts of one study. |
| search | Locally archived articles and supplements; Search for runner morphology, strain numbers, branching and markers | context_only | Several bacterial catalog numbers end with the same digits as a fungal stock. Another study concerns dichotomous branching of an actinomycete. The supplement from the Wang article led to the root time course. |

## Limits And Additional Notes

- The Sugiura passages were checked against the retained extraction. Its original retrieval time was not recorded. No new figure or supplement inspection for that paper.
- The Richter comparison is based on the article text and caption. The Figure 6 image and Movie S10 were outside this check.
- The Wang comparisons use the original plot, caption and accompanying text. No numerical expression levels were estimated from bar heights. Group letters do not provide exact P values.
- No observation here tracks both successive forks and decreasing diameters in a cluster or identifies a causal contribution to this sequence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T002829Z-runner-forks-and-root-markers
kind: record
repository: CultureBotAI/TraitMech
title: Which hypha divided in the observation of a branch cluster?
started_at: '2026-12-27T00:18:37.187327Z'
finished_at: '2026-12-27T00:28:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the figure against the original XML and
    the three studies against the revised text. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Separate the runner fork from the fine branches in a cluster. Two lateral
  branches can arise at one point hours apart. The root marker comparison has a discrepancy
  between the figure and the prose. The origin of repeated forks remains open.
scope:
  description: Assess whether runner branching, observed timing or the RiMST2 measurement
    accounts for successive forks in a branched absorbing structure.
  selection: The existing discussion names the MST2 lead. The local studies distinguish
    branch geometry and the tissue sampled.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000665
  exclusions:
  - target: Additional strains
    reason: The three studies describe distinct comparisons.
  - target: Unseen movies
    reason: The collision account was checked using the text and legend.
source:
  git_revision: 2a9bb9c931c4b68bd5b613d7541099cb194f651a
  state: git_commit
  inputs:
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/discussions/data.js
    sha256: aba68a618708292643c1f53db60680a99e6feeba737d0d8da41cbc0a9093eb92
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
    sha256: 49b5974ddaea32170115c89119e692ded1d2af939af0af67ba6cabb136b9973e
    role: context
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 833a7eac6240c9faba291382d2881eab3da965625199443f8656925963c39702
    role: target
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
    sha256: 4419e56bbbe7393b020ee95cb7f15301279c855935f5473beff48df024fa213e
    role: context
  - path: pages/category/ecology.html
    sha256: 630e964154c4a12d9cdc3184bda95c198d2f304fc88292336a15d5c9d28b5992
    role: context
  - path: pages/category/environment.html
    sha256: dcbeb7b2e6fde63ba977fc67b4ba9cdcf761542b695a36696615cb9b4f7b97d3
    role: context
  - path: pages/category/genomics.html
    sha256: 81162fda3952f5bb1cad7ff8962178c117a1c1863440005f612c426348b2f15e
    role: context
  - path: pages/category/metabolism.html
    sha256: 7adeff2acc614529abc8c03d9d320ff1e6ec0ed7b0a1cca7c3ec52c0542a0fc9
    role: context
  - path: pages/category/morphology.html
    sha256: 338a058f98192c0020e7a46a74ebb0f4c3768af9a5280aff8f7ebd5ab94e1678
    role: context
  - path: pages/category/observation.html
    sha256: 35c0524f6264baf559aebfbf95a68e909175896bbb5463e31d1aae52448d81db
    role: context
  - path: pages/category/other.html
    sha256: d450d86e5fe24072c658c7798a7bb17485c0b6a85c90a0a4630b8179ca787591
    role: context
  - path: pages/category/physiology.html
    sha256: 145dc7705acc7f14a6fe0ecb34968190dc1172386acb6d226b8225ed3233ba9c
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 90246e76411b48266765f63d7339ede0b62638146c50ca2828a7ace364d86007
    role: context
  - path: pages/category/upper.html
    sha256: 65a6926f9122e2f8cead795d70e47c8c8b2ef9f4f9c08153df97cb35b2a6032d
    role: context
  - path: pages/data/traits.json
    sha256: 1129dbab17e9e5b5218cfcd8079337963094ba7127ba3b24da05a6f8402b50a4
    role: context
  - path: pages/graph.html
    sha256: 98e87bc1603424f617384607b20e14550e49636905113fc4cd4701e9e1ef1c33
    role: context
  - path: pages/index.html
    sha256: d553549887d74ed036086853df72be41843ac752a29647365fe528a1ed3a6193
    role: context
  - path: pages/map.html
    sha256: dd73adad7e156adc29bf8230a1861866ddf228a7405ea275655f93f60b7fe77a
    role: context
  - path: pages/sequence-map.html
    sha256: 6ed0c8220ba60b9198d26c3c01fd7f8ce740d5b7e9c12c6ca5745f600e023f5e
    role: context
  - path: pages/traits/morphology/fungal_branched_absorbing_structure_formation.html
    sha256: b561fca4d143422fb229b5cd578bce49bad6ffc02385816e89157f49fa9632ea
    role: context
  - path: pages/umap.html
    sha256: 0da54444da1e29f92bb42eb8c8053fb7d79e4e492609b93e4dd43058ebca99b4
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4c35e85c73ec6647914842b6053c95c917503108f47bd30394c1def9d86522e1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8ae1683bd7bef94cb10024011308ef72f63bbeabef97f3ec926729d82e13c7ac
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c1c5452288c80100b34509ef4db8f378f96ed8ad3c9a46c425bebb274e864eb7
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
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
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.json
    sha256: df21366a0b3eb16759c50b094c71b1dbe485ebc8625025c39314a64095386124
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.md
    sha256: 5966f6164f0fe8f9a0b287af214b4fabeabc51751001e5171f279181dc93bec7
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
  path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  target_id: traitmech:000665
  label: fungal branched absorbing structure formation
  ownership_note: Assess observations of progressively finer dichotomous branches
    on arbuscular mycorrhizal fungal runners. Distinguish appearance of the cluster
    from the mechanism of repeated branching.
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
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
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
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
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
  summary: The maintained command completed successfully.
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
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000665
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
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
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000665
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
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
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000665
  command: just validate-strict data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The example and its identifier are unchanged.
  target_ids:
  - traitmech:000665
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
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
  summary: The candidate passed the guarded round trip, anchor and excerpt checks.
    Only the notes for the Sugiura comparison and the existing discussion changed
    before adding curation history.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-tip-archives-m5-v1746/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked eight passages. Matched the Figure 2 XML link to the original JPEG
    in the distribution archive. Compared the RiMST2 and AsPT4 bars and Tukey labels
    with the text.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-tip-archives-m5-v1746/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The trait page contains the new passages and their explanations. The open
    question now includes five evidence entries from three publications in the discussion
    index. Graph, protein and priority reports are unchanged.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-tip-archives-m5-v1746/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000665
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 113 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-tip-archives-m5-v1746/inspect_final.py
    --apply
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
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. The priority tables are identical. The target still needs
    a causal graph.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-tip-archives-m5-v1746/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  locator: Sugiura evidence notes and the open question on the development of a branch
    cluster
  accessed_at: '2026-12-27T00:28:29Z'
  support: supports
  summary: The record now distinguishes a fork of the runner from the repeated division
    of much finer hyphae growing from it. The example and the definition remain unchanged.
  snapshot_sha256: 833a7eac6240c9faba291382d2881eab3da965625199443f8656925963c39702
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.yaml
  locator: Earlier review of the cluster in Figure 1
  accessed_at: '2026-12-27T00:28:29Z'
  support: context_only
  summary: The previous review identified the position of the cluster in DAOM197198.
    Overlapping branches made the successive changes in diameter uncertain.
  snapshot_sha256: eab4a4354c85ac0198040bc096d9c1a98205fc72cf0e10143106758601bbd0ab
- evidence_id: runner
  kind: primary_source
  reference: DOI:10.1073/pnas.2006948117
  locator: Results in the archived extraction, lines 195–196 and strain information
    on line 277
  accessed_at: '2026-12-27T00:28:29Z'
  support: supports
  summary: The authors report that the R. clarus HR1 runner sometimes forks. They
    describe clusters separately. The passage does not follow the successive forks
    within a cluster.
  snapshot_sha256: 04fa251928f1993e761573386d549367ddf09643847165ec1ef8bf79c31e7f5a
- evidence_id: timing
  kind: primary_source
  reference: DOI:10.1039/d3lc00859b
  locator: Results describing Figure 6 and the time origin in the legend
  accessed_at: '2026-12-27T00:28:29Z'
  support: supports
  summary: Two branches in R. irregularis MUCL 41833 grew from the same point in opposite
    directions hours apart. The caption measures time from germination.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: apex
  kind: primary_source
  reference: DOI:10.1039/d3lc00859b
  locator: Discussion of obstacle encounters
  accessed_at: '2026-12-27T00:28:29Z'
  support: supports
  summary: The authors saw lateral branches and describe no true division of a growing
    tip. The event near hour 57 does not identify a cluster of progressively finer
    branches.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: roots
  kind: primary_source
  reference: DOI:10.1111/pbi.14006
  locator: Results on RiMST2 and AsPT4 and Figure 2 legend
  accessed_at: '2026-12-27T00:28:29Z'
  support: supports
  summary: The prose describes an increase through day 49. Both markers were measured
    in A. sinicus roots. Panels a–c compare three other genes across spores, colonized
    roots and external mycelium.
  snapshot_sha256: 94042ffe4eaec84839caaeb16fd282b9deb6b566aa52800667170f40db977fa4
- evidence_id: plot
  kind: primary_source
  reference: DOI:10.1111/pbi.14006
  locator: Figure 2g,h in PBI-21-866-g007.jpg, mapped from the XML legend
  accessed_at: '2026-12-27T00:28:29Z'
  support: supports
  summary: The mean RiMST2 expression at day 42 is higher than at day 49. The plant
    marker rises between the same two time points. The panel g letters at days 42,
    49 and 56 are d, e and de.
  snapshot_sha256: e027952ee5cb5c17f2e5249ffcb4cd8c9d98c641640dc902028fe9c55ff5d51d
- evidence_id: inventory
  kind: record_content
  reference: research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
  locator: Figure file, seven sampling days and eight excerpt checks
  accessed_at: '2026-12-27T00:28:29Z'
  support: context_only
  summary: The outline of the time course is based on the original image. No expression
    value was estimated from the height of a bar. The XML and figure are parts of
    one study.
  snapshot_sha256: fd3d358cbb759bce9f2eb7f1b413cf900a7177f74b3fa54313b016400795e076
- evidence_id: search
  kind: search
  reference: Locally archived articles and supplements
  locator: Search for runner morphology, strain numbers, branching and markers
  accessed_at: '2026-12-27T00:28:29Z'
  support: context_only
  summary: Several bacterial catalog numbers end with the same digits as a fungal
    stock. Another study concerns dichotomous branching of an actinomycete. The supplement
    from the Wang article led to the root time course.
  snapshot_sha256: c813dd3e570af0e61fc984892ed38f3d14fd483f5ae23bbbc20d11df00f33407
  search_scope: The supplemental local library check covered 1,909 readable units
    and identified 37 matches. The worktree check of extra archive members included
    ignored paths and identified eight matches across 472 units. Content can overlap.
    One additional catalog object was uncached. Earlier screens, unreadable files
    and size limits are recorded locally. No new retrieval or OCR.
assessments:
- assessment_id: structure
  area: identity
  topic: What divides in the report about HR1?
  outcome: supported
  summary: A fork occurs in the runner. The clusters resembling absorbing structures
    occur at intervals on runners. The first statement cannot establish the architecture
    of a cluster.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - record
  - runner
  - prior
- assessment_id: topology
  area: scope
  topic: Can a shared point of origin establish when two branches appeared?
  outcome: supported
  summary: The obstacle encounter provides a counterexample. One branch emerged hours
    before another at the same location. Neither the shared point nor a later bifurcation
    identifies repeated division inside a cluster.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - timing
  - apex
- assessment_id: expression
  area: consistency
  topic: Does the expression plot support a continuous increase?
  outcome: concern
  summary: RiMST2 rose overall between days 14 and 49. The group letters d and e for
    days 42 and 49 indicate a significant decrease between those dates under the stated
    Tukey comparison. The authors describe the two markers together. Only the plant
    marker rises between days 42 and 49.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - roots
  - plot
  - inventory
- assessment_id: tissue
  area: evidence
  topic: Did the authors compare RiMST2 between roots and external branches?
  outcome: supported
  summary: The root time course measures RiMST2. The between-tissue panels compare
    RiSte11, RiPbs2 and RiHog1. None provides a time series of the formation of forks
    outside the root.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - roots
  - plot
- assessment_id: stocks
  area: grounding
  topic: Can the observations be combined into a single developmental series?
  outcome: supported
  summary: The runner observations concern HR1. The geometry comparison concerns MUCL
    41833. The existing example concerns DAOM197198. Keep those contexts distinct.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - record
  - runner
  - timing
  - prior
- assessment_id: mechanism
  area: graph
  topic: What could account for the succession of finer forks?
  outcome: concern
  summary: None of these studies links a physical cause or protein to that sequence
    in an individual cluster. The explanatory gap remains open.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - runner
  - timing
  - roots
  - plot
  - search
findings:
- finding_id: forks
  issue_key: fungal-bas-formation-and-function
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The origin of successive forks within the cluster is unresolved
  description: A fork of the runner, branches arising at different times from a common
    point and expression of a marker in colonized roots do not demonstrate a cause
    of repeated narrowing and division in the cluster.
  target_ids:
  - traitmech:000665
  field_paths:
  - causal_graphs
  - discussions#fungal-bas-formation-and-function
  evidence_ids:
  - record
  - runner
  - timing
  - apex
  - roots
  - plot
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
links:
- research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
- research/fungal_branched_absorbing_structure_formation-comparisons-research-2026-12-27.md
- history/records/fungal_branched_absorbing_structure_formation/2026-12-27T002259Z-codex-34b63e.yaml
- reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.yaml
limitations:
- The Sugiura passages were checked against the retained extraction. Its original
  retrieval time was not recorded. No new figure or supplement inspection for that
  paper.
- The Richter comparison is based on the article text and caption. The Figure 6 image
  and Movie S10 were outside this check.
- The Wang comparisons use the original plot, caption and accompanying text. No numerical
  expression levels were estimated from bar heights. Group letters do not provide
  exact P values.
- No observation here tracks both successive forks and decreasing diameters in a cluster
  or identifies a causal contribution to this sequence.
tags:
- microbiology
- mycorrhiza
- hyphae
```
