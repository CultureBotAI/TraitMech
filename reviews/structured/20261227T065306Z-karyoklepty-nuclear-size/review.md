# Does the size of a central prey nucleus establish fusion in Mesodinium?

- Review: 20261227T065306Z-karyoklepty-nuclear-size
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T06:42:13Z
- Finished UTC: 2026-12-27T06:53:06Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The size ratio admits growth of a single nucleus. The stable number of prey nuclei per milliliter weighs against fusion alone. Sampling dates and pooled diameters conflict within the Danish study. Neither proposed route qualifies as an observed causal step.

## Scope And Provenance

Assess the proposed origin of an enlarged central prey nucleus and the evidence for a causal graph.

Selection: An open question in the karyoklepty record cites studies with different interpretations of nuclear enlargement.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0a69261dc72467ebb2022fed791c3badb3501e6c.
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
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | Only the inheritance discussion changed in the index. It retains all nine earlier citations and adds three. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 398 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 966 examples passed structural checks. Live taxon resolution was disabled. No example changed. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The trial preserved the parent, both examples and the original excerpts. The graph, anchor and snippet audits found no new issues. |
| source check | passed | True | traitmech:000630 | All four excerpts matched the archived text. The two early diameter estimates and the disagreement about the sampling day are explicit. |
| rendered | passed | True | traitmech:000630 | Only karyoklepty changed among 1,130 exported traits. One of 1,069 discussion rows changed. The priority files were identical to the previous revision. |
| qc | passed | True | traitmech:000630 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000630 | All 128 recorded inputs match the local source commit. |

## Scientific And Domain Assessments

### Is nuclear fusion part of the trait definition?

identity: supported. Targets: traitmech:000630.

Retention and use define karyoklepty. A change in the size of a central nucleus is a separate observation. The proposed route of enlargement adds no criterion to the definition.

### Can one isolate settle the route in the other?

scope: supported. Targets: traitmech:000630.

The Korean and Danish observations have different organism designations and distinct sampling histories. Each interpretation remains specific to the study that proposed it.

### Which early diameter and sampling day should be retained?

provenance: unknown. Targets: traitmech:000630.

The data do not justify choosing between the pooled estimates or correcting the date by inference. The record preserves both discrepancies. The Figure S1 caption shows that the authors inferred age from size.

### Can a size ratio identify two precursors?

evidence: supported. Targets: traitmech:000630.

Two reported mean diameters imply an approximate volume ratio of two under a common shape assumption. The calculation neither averages individual volumes nor excludes enlargement of one nucleus.

### What does a stable total imply?

evidence: supported. Targets: traitmech:000630.

A merger reduces the number of nuclei by one. Roughly stable counts per milliliter constrain a merger-only account. Offsetting changes in the population or rapid events remain possible.

### Is a causal step supported for fusion or relocation?

graph: unknown. Targets: traitmech:000630.

Neither primary source follows a specific nucleus through either event. The count and size observations leave the physical driver and the molecular basis of selective retention unresolved.

## Findings

### cause: The origin of an enlarged central prey nucleus remains unresolved

major / open / confirmed; issue key: prey-nucleus-origin.

The record distinguishes two proposed routes, but neither the number of precursors nor their path to the center follows from population counts and size distributions.

## Recommended Actions And Acceptance Checks

### check-fate

Reassess a causal edge when primary observations in a defined isolate can distinguish merger from movement and enlargement of one nucleus.

- Check the provenance of the sampling dates and the sizes assigned to each group. Keep pooled and single-time estimates separate.
- Require direct evidence for the proposed causal step and its connection to selective retention. Preserve the uncertainty if only population totals are available.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Definition, examples and discussion on control and inheritance | supports | The record describes selective retention and use of prey nuclei. Neither the definition nor either species example requires a merger. |
| korea | DOI:10.1016/j.hal.2016.09.002; Nam et al., PMID 28073503, indexed abstract | partial | The Korean isolate is identified as Mesodinium cf. rubrum. Fewer and larger prey nuclei prompted the fusion hypothesis. The abstract gives no trajectory for a particular pair. |
| design | DOI:10.3389/fmicb.2017.00423; Kim et al., Cultures, microscopy and Experiment 2 methods | supports | Fixed samples of MBL-DK2009 after feeding on Teleaulax amphioxeia SCCAP K-0434 provide observations from a Danish isolate. The samples do not follow individual nuclei. |
| count | DOI:10.3389/fmicb.2017.00423; Results on ingested nuclei and caption to Figure 7C | supports | After dilution on day 10, extra prey nuclei fell below detection within six days while the total per milliliter stayed roughly stable. The estimates combine host density with nuclear counts per host. |
| absence | DOI:10.3389/fmicb.2017.00423; Experiment 2, Table 1 and Results on visible fusion | partial | No fusion was apparent among the 1,959 extra nuclei examined. The table counts 1,260 host cells across days 0.5–13. Short events could escape detection. |
| means | DOI:10.3389/fmicb.2017.00423; Table 1, Results on size and Discussion on refeeding | partial | For days 0.5–4 the table gives 3.80 μm for 293 centered nuclei in 540 host cells. The Results give 3.08 μm. The Discussion places the 3.80 μm value at day 4. |
| days | DOI:10.3389/fmicb.2017.00423; Experiment 2 sampling schedule, Results on size classes and Figure S1 caption in XML | partial | The Results introduce 29 presumed new nuclei on day 3.5 and then describe days 1 and 4 as later observations. The caption lists days 0, 0.5, 1 and 4 and assigns the largest bins to older nuclei by assumption. |
| model | DOI:10.3389/fmicb.2017.00423; Discussion on enlargement of the centered nucleus | partial | The authors describe continued enlargement after the disappearance of detectable extra nuclei. They favor relocation of a single nucleus. This inference rests on comparisons across samples. |
| manifest | research/karyoklepty-nuclear-size-sources-2026-12-27.json; Comparison, two archived sources and four excerpt locations | supports | The estimate of 1.96 uses the cube of the ratio of 2.58 to 2.06. The latter is the reported day 0.5 value. The table pools extra nuclei across days 0.5–13 and gives 2.17 μm. |
| limits | src/traitmech/validation/physical_mechanism.py; physical_graph_errors, driver and first causal edge | context_only | A physical mechanism needs a documented driver supported by a primary reference associated with a canonical example. |
| local | Local source archive and literature catalog; Study identifiers, names of ciliates and terminology for nuclear enlargement and fusion | context_only | The local search matched 25 text units. The article XML and indexed abstract matched the archived source digests. The available caption did not provide the underlying histogram. |

## Limits And Additional Notes

- The Figure S1 caption was available in XML. The histogram was unavailable for this check.
- The Korean study was checked from its indexed abstract only.
- The search covered local material with readable text. Live taxon resolution and external retrieval were disabled.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T065306Z-karyoklepty-nuclear-size
kind: record
repository: CultureBotAI/TraitMech
title: Does the size of a central prey nucleus establish fusion in Mesodinium?
started_at: '2026-12-27T06:42:13Z'
finished_at: '2026-12-27T06:53:06Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent who edited the evidence also checked the source passages,
    calculations and rendered record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The size ratio admits growth of a single nucleus. The stable number of prey
  nuclei per milliliter weighs against fusion alone. Sampling dates and pooled diameters
  conflict within the Danish study. Neither proposed route qualifies as an observed
  causal step.
scope:
  description: Assess the proposed origin of an enlarged central prey nucleus and
    the evidence for a causal graph.
  selection: An open question in the karyoklepty record cites studies with different
    interpretations of nuclear enlargement.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Independent review of other inheritance and gene expression studies
    reason: This comparison concerns nuclear diameter, timing and the number of nuclei
      in two studies.
source:
  git_revision: 0a69261dc72467ebb2022fed791c3badb3501e6c
  state: git_commit
  inputs:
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
    sha256: b77a0cf8588aea4b4580ca37de0a1fe02e0ad58f1932c46e3280a0a44ef183dc
    role: context
  - path: app/dashboard/priority.json
    sha256: e388896b66001bf66e1bc04c3b4e56eb670455404ee7377566bf04090ee64030
    role: context
  - path: app/discussions/data.js
    sha256: 9342030a13361d86208ba1cf9c70f0b17251c6db2ec1382f4c8822ba74cf3442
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
    sha256: 1ef70eb758f1c3f083d526ee72cffe75f51eab56e2ab529c7fa1f008f86f7e82
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 1d8d0136cca876968408b9d8da99e9e30094d0a548773a7bd211709e8eeda233
    role: target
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
    sha256: fe53c45a84539faed55870de24de15ba38056069a6d5d83411921bcf30de8f4b
    role: context
  - path: pages/category/ecology.html
    sha256: cc490ac0aec18ecc7ba5841895bbad655719e87fe9a1ef9c96f79f3360fe165a
    role: context
  - path: pages/category/environment.html
    sha256: c30a8441592e4f1490f4af7efa61411f7c24d0cbf73604a6ce3cba60fdd3b64a
    role: context
  - path: pages/category/genomics.html
    sha256: 95e9e70dd934f65a84d634cfa8d95293dda390dd6cedeaba83b244804650824f
    role: context
  - path: pages/category/metabolism.html
    sha256: 642efabd5b9cdd8ec1984c4cf2de1759cac1862f3613a338f826bc80149a47ae
    role: context
  - path: pages/category/morphology.html
    sha256: a36aaa761e3c9aa824a8c6c53e107e4af973862d34054ca451f601ced4662427
    role: context
  - path: pages/category/observation.html
    sha256: e32cd26f640e5ccd22f90b63184088d510c9a44010fe193bab335892e16fcc4c
    role: context
  - path: pages/category/other.html
    sha256: f34e03f3bef60f6f82951807b6fca125af22b1e605f15b720931117f48bd01d3
    role: context
  - path: pages/category/physiology.html
    sha256: aefd4a6284d13f7d3ff99a1fefb76c72a2140f53dc139ff65d827f6ff57e4d08
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e380330484de47cf405ac6db85514976be17b031a797f0abec5ce715556c0d84
    role: context
  - path: pages/category/upper.html
    sha256: ab036efc0183a2c6012bcf41d45eb8ad49b2e9475775e90958c526d095c7c2f6
    role: context
  - path: pages/data/traits.json
    sha256: f489e522a5f6fc0e867fa8a4b7e2941bbd0eaa50b9d1f2f1c3ad4602419d0f09
    role: context
  - path: pages/graph.html
    sha256: 4ee7fee9f3fbedf5e554dfb22547a7ad49e62e07dc3d049ace4ae280b9ef66bd
    role: context
  - path: pages/index.html
    sha256: 8e7add29526ff6442c4ac35a2950441a2089ef60451aa0fb9f15f4763438056d
    role: context
  - path: pages/map.html
    sha256: fe852de20d87d1b87e3bd0aa9c5c474d40826f91a09f2438e40d1a4184837b0c
    role: context
  - path: pages/sequence-map.html
    sha256: 3611170eb7339535221e8e24956897a666cb479b0d21d2aa812b2fc9ee2f17e9
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 65a67f6e54843d5dc8359f98986c3b58bf5c92378ee48d00d52ce1593ca936ed
    role: context
  - path: pages/umap.html
    sha256: 3034e1b51714ccc47f92580fcef256c424d8f16bdbf7a582f7d84a4b657f582a
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 59cf81f52785efe822bb7a1f650c5e4534005acf483d42b8b4720b592df19709
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6db5656d6ca0113cad01cc980f8ca71e0607c35e557aeda5a21da35b809b11d8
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
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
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
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.md
    sha256: 38a4446090dc13649bf1690eb3a1e7f89895a2e924a08959f31e4b3b81cfe723
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
    sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
    role: context
  - path: reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.md
    sha256: 572b8d40bf59d4ed1f772bf22d975722dffdd02fbae09f40a688e71342e4277e
    role: context
  - path: reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.yaml
    sha256: 61e07c91ca5c358151e561c58286e669d5143507f464c1c96495615cd614c18f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  ownership_note: Test the proposed merger of extra prey nuclei as an explanation
    for the size of a centered nucleus. Reconcile the reported observation times,
    diameter measurements and counts in Mesodinium rubrum.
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
  summary: The UniProt audit reported no findings for 627 uses.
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
  summary: Only the inheritance discussion changed in the index. It retains all nine
    earlier citations and adds three.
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
  summary: All 966 examples passed structural checks. Live taxon resolution was disabled.
    No example changed.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial preserved the parent, both examples and the original excerpts.
    The graph, anchor and snippet audits found no new issues.
  target_ids:
  - traitmech:000630
  command: Guarded trial write and evidence audit
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All four excerpts matched the archived text. The two early diameter estimates
    and the disagreement about the sampling day are explicit.
  target_ids:
  - traitmech:000630
  command: Compare four excerpts to archived XML and check reported counts, diameters
    and days
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only karyoklepty changed among 1,130 exported traits. One of 1,069 discussion
    rows changed. The priority files were identical to the previous revision.
  target_ids:
  - traitmech:000630
  command: Compare the generated page, discussion index, trait data and priority outputs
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
  summary: All 128 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000630
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: Definition, examples and discussion on control and inheritance
  accessed_at: '2026-12-27T06:53:06Z'
  support: supports
  summary: The record describes selective retention and use of prey nuclei. Neither
    the definition nor either species example requires a merger.
  snapshot_sha256: 1d8d0136cca876968408b9d8da99e9e30094d0a548773a7bd211709e8eeda233
- evidence_id: korea
  kind: primary_source
  reference: DOI:10.1016/j.hal.2016.09.002
  locator: Nam et al., PMID 28073503, indexed abstract
  accessed_at: '2026-12-27T06:53:06Z'
  support: partial
  summary: The Korean isolate is identified as Mesodinium cf. rubrum. Fewer and larger
    prey nuclei prompted the fusion hypothesis. The abstract gives no trajectory for
    a particular pair.
  snapshot_sha256: dc903d1ed5c9a73f88d579099c36a6124be9b156ad59af5640268aca3b1f75bd
- evidence_id: design
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Kim et al., Cultures, microscopy and Experiment 2 methods
  accessed_at: '2026-12-27T06:53:06Z'
  support: supports
  summary: Fixed samples of MBL-DK2009 after feeding on Teleaulax amphioxeia SCCAP
    K-0434 provide observations from a Danish isolate. The samples do not follow individual
    nuclei.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: count
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Results on ingested nuclei and caption to Figure 7C
  accessed_at: '2026-12-27T06:53:06Z'
  support: supports
  summary: After dilution on day 10, extra prey nuclei fell below detection within
    six days while the total per milliliter stayed roughly stable. The estimates combine
    host density with nuclear counts per host.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: absence
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Experiment 2, Table 1 and Results on visible fusion
  accessed_at: '2026-12-27T06:53:06Z'
  support: partial
  summary: No fusion was apparent among the 1,959 extra nuclei examined. The table
    counts 1,260 host cells across days 0.5–13. Short events could escape detection.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: means
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Table 1, Results on size and Discussion on refeeding
  accessed_at: '2026-12-27T06:53:06Z'
  support: partial
  summary: For days 0.5–4 the table gives 3.80 μm for 293 centered nuclei in 540 host
    cells. The Results give 3.08 μm. The Discussion places the 3.80 μm value at day
    4.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: days
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Experiment 2 sampling schedule, Results on size classes and Figure S1 caption
    in XML
  accessed_at: '2026-12-27T06:53:06Z'
  support: partial
  summary: The Results introduce 29 presumed new nuclei on day 3.5 and then describe
    days 1 and 4 as later observations. The caption lists days 0, 0.5, 1 and 4 and
    assigns the largest bins to older nuclei by assumption.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: model
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Discussion on enlargement of the centered nucleus
  accessed_at: '2026-12-27T06:53:06Z'
  support: partial
  summary: The authors describe continued enlargement after the disappearance of detectable
    extra nuclei. They favor relocation of a single nucleus. This inference rests
    on comparisons across samples.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: manifest
  kind: record_content
  reference: research/karyoklepty-nuclear-size-sources-2026-12-27.json
  locator: Comparison, two archived sources and four excerpt locations
  accessed_at: '2026-12-27T06:53:06Z'
  support: supports
  summary: The estimate of 1.96 uses the cube of the ratio of 2.58 to 2.06. The latter
    is the reported day 0.5 value. The table pools extra nuclei across days 0.5–13
    and gives 2.17 μm.
  snapshot_sha256: 30e9fa9ffac04e94f7d39c8f39fd11edf489539c6e998d3fe009476edabc062d
- evidence_id: limits
  kind: record_content
  reference: src/traitmech/validation/physical_mechanism.py
  locator: physical_graph_errors, driver and first causal edge
  accessed_at: '2026-12-27T06:53:06Z'
  support: context_only
  summary: A physical mechanism needs a documented driver supported by a primary reference
    associated with a canonical example.
  snapshot_sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
- evidence_id: local
  kind: search
  reference: Local source archive and literature catalog
  locator: Study identifiers, names of ciliates and terminology for nuclear enlargement
    and fusion
  accessed_at: '2026-12-27T06:53:06Z'
  support: context_only
  summary: The local search matched 25 text units. The article XML and indexed abstract
    matched the archived source digests. The available caption did not provide the
    underlying histogram.
  snapshot_sha256: fd7ba996c14bc673e6cb87b338a91e6b3da630cf2f787f7c1c1723c9628f441a
  search_scope: Checked 2,068 catalog entries and 8,856 text units from 6,269 objects,
    including hidden and ignored source files. The check covered text layers and selected
    archive members only. It excluded 223 unavailable objects, files above 48 MiB,
    members above 16 MiB and nested archives.
assessments:
- assessment_id: trait
  area: identity
  topic: Is nuclear fusion part of the trait definition?
  outcome: supported
  summary: Retention and use define karyoklepty. A change in the size of a central
    nucleus is a separate observation. The proposed route of enlargement adds no criterion
    to the definition.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - design
- assessment_id: isolate
  area: scope
  topic: Can one isolate settle the route in the other?
  outcome: supported
  summary: The Korean and Danish observations have different organism designations
    and distinct sampling histories. Each interpretation remains specific to the study
    that proposed it.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - korea
  - design
- assessment_id: pool
  area: provenance
  topic: Which early diameter and sampling day should be retained?
  outcome: unknown
  summary: The data do not justify choosing between the pooled estimates or correcting
    the date by inference. The record preserves both discrepancies. The Figure S1
    caption shows that the authors inferred age from size.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - means
  - days
  - manifest
  - local
- assessment_id: size
  area: evidence
  topic: Can a size ratio identify two precursors?
  outcome: supported
  summary: Two reported mean diameters imply an approximate volume ratio of two under
    a common shape assumption. The calculation neither averages individual volumes
    nor excludes enlargement of one nucleus.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - means
  - days
  - manifest
  - model
- assessment_id: population
  area: evidence
  topic: What does a stable total imply?
  outcome: supported
  summary: A merger reduces the number of nuclei by one. Roughly stable counts per
    milliliter constrain a merger-only account. Offsetting changes in the population
    or rapid events remain possible.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - count
  - absence
  - design
- assessment_id: mechanism
  area: graph
  topic: Is a causal step supported for fusion or relocation?
  outcome: unknown
  summary: Neither primary source follows a specific nucleus through either event.
    The count and size observations leave the physical driver and the molecular basis
    of selective retention unresolved.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - design
  - count
  - model
  - korea
  - limits
findings:
- finding_id: cause
  issue_key: prey-nucleus-origin
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The origin of an enlarged central prey nucleus remains unresolved
  description: The record distinguishes two proposed routes, but neither the number
    of precursors nor their path to the center follows from population counts and
    size distributions.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - korea
  - design
  - count
  - absence
  - days
  - model
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: check-fate
  description: Reassess a causal edge when primary observations in a defined isolate
    can distinguish merger from movement and enlargement of one nucleus.
  finding_ids:
  - cause
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Check the provenance of the sampling dates and the sizes assigned to each group.
    Keep pooled and single-time estimates separate.
  - Require direct evidence for the proposed causal step and its connection to selective
    retention. Preserve the uncertainty if only population totals are available.
links:
- research/karyoklepty-nuclear-size-sources-2026-12-27.json
- research/karyoklepty-nuclear-size-research-2026-12-27.md
- history/records/karyoklepty/2026-12-27T064658Z-codex-279663.yaml
- research/karyoklepty-inheritance-sources-2026-12-27.json
- research/karyoklepty-physiology-sources-2026-12-27.json
limitations:
- The Figure S1 caption was available in XML. The histogram was unavailable for this
  check.
- The Korean study was checked from its indexed abstract only.
- The search covered local material with readable text. Live taxon resolution and
  external retrieval were disabled.
tags:
- microbiology
- physiology
- evidence
```
