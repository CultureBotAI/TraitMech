# Does a centered prey nucleus divide when its host divides?

- Review: 20261227T001300Z-centered-prey-nuclei
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T00:01:53.154410Z
- Finished UTC: 2026-12-27T00:13:00Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The two rows after refeeding account for all 335 centered nuclei in the negative observation. A separate report supports division of prey nuclei without identifying their position. The results leave replacement and nuclear inheritance open.

## Scope And Provenance

Assess reports of division, replacement and possible fusion in Mesodinium. Check which measurements distinguish these explanations.

Selection: The existing discussion identifies inheritance as an unresolved step. Two abstracts and one full study in the local collection directly address the alternatives.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a828a9aee7d5ca332ed30e2318b9d5f7d170160c.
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
| audit uniprot | passed | True | traitmech:000630 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000630 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000630 | The structural canonical example audit passed with live resolution disabled. The two examples and their identifiers are unchanged. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The candidate passed the guarded round trip, anchor and excerpt checks. Only the notes for the microscopy study and the existing discussion changed before adding curation history. |
| source check | passed | True | traitmech:000630 | Checked six passages and the four rows for centered nuclei in Table 1 against the XML. The two rows after refeeding total 335 nuclei. The table has separate columns for nuclei and cells. |
| product comparison | passed | True | traitmech:000630 | The trait page contains the new passages and their explanations. The open question now cites five sources in the discussion index. Graph, protein and priority reports are unchanged. |
| qc | passed | True | traitmech:000630 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000630 | The 113 recorded inputs matched their Git blobs. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The priority tables are identical. The target still needs a causal graph. |

## Scientific And Domain Assessments

### Which nucleus was counted?

identity: supported. Targets: traitmech:000630.

The Danish study distinguishes a centered nucleus from extra nuclei at the periphery. The other report refers generally to cryptophyte nuclei. A division claim for the broader class need not apply to a centered nucleus.

### Which sampling periods account for the 335?

scope: supported. Targets: traitmech:000630.

The 293 measurements pooled over days 0.5 through 4 and the 42 on day 19 give the reported total. Adding the day zero measurements would include a different condition. The cell counts do not count observations of nuclear division.

### How should the larger total be interpreted?

consistency: concern. Targets: traitmech:000630.

The four diameter rows add to 598. The Discussion refers to more than 600 examined. The authors do not specify whether these represent identical samples. Preserve the two statements separately and use the explicit count for the refeeding result.

### Could both daughters have a centered nucleus without division of the original?

evidence: supported. Targets: traitmech:000630.

Relocation of an extra nucleus could give that outcome. A stable sum of extra and centered nuclei per unit volume does not identify which nuclei survived or exclude gains balanced by losses. Figure 9 describes the proposed model.

### Does enlargement establish fusion in the Danish isolate?

grounding: supported. Targets: traitmech:000630.

The Korean authors identify their isolate tentatively. Their reported changes in size and abundance cannot establish fusion in a different host isolate.

### Can the observations establish a route of inheritance?

graph: concern. Targets: traitmech:000630.

The observations constrain competing explanations. None links an individual retained nucleus to its later fate in both daughters or demonstrates the cause of selective retention. The record remains open.

## Findings

### inheritance: The fate of individual prey nuclei through host division remains unresolved

major / open / confirmed; issue key: karyoklepty-control-and-inheritance-mechanism.

The reported division, a possible change in nuclear position and a proposed merger answer different questions. The observations do not demonstrate a causal sequence for selective retention or inheritance.

## Recommended Actions And Acceptance Checks

### check-lineages

Review primary evidence that distinguishes the fate of a centered nucleus from that of additional nuclei in the same host and prey pairing.

- Establish whether the evidence follows identifiable nuclei across host division.
- Require direct support for selective retention and distinguish replacement from division or fusion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Evidence for the 2017 study and discussion on control and inheritance | supports | The record now distinguishes the negative result in fixed samples from a separate report of division. The original examples and the open question are preserved. |
| prior | reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.yaml; Earlier review of prey nuclei and RNA | context_only | The earlier review of M. chamaeleon distinguished microscopy from population measurements and left individual nuclear fates open. |
| division | DOI:10.1016/j.hal.2015.12.004; PubMed abstract, PMID 28073468 | supports | The authors report that prey nuclei and chloroplasts could divide. The wording does not specify a centered nucleus or identify the daughters that received the products. |
| samples | DOI:10.3389/fmicb.2017.00423; Methods for confocal microscopy, Results for Experiment 2 | supports | The cells were fixed. The authors report seeing no sign of division among 335 centered prey nuclei after refeeding. |
| counts | DOI:10.3389/fmicb.2017.00423; Table 1 and footnote on pooled diameter measurements | supports | The rows after refeeding contain 293 and 42 centered nuclei. The counts of host cells in the next column are 540 and 180. The eight centered nuclei at day zero precede refeeding. |
| model | DOI:10.3389/fmicb.2017.00423; Figure 7 caption and Results, Discussion including the model in Figure 9 | supports | The combined number of centered and extra prey nuclei per unit volume remained relatively stable after dilution and prey depletion. The authors propose relocation as one way a daughter could acquire a centered nucleus. |
| size | DOI:10.1016/j.hal.2016.09.002; PubMed abstract, PMID 28073503 | supports | The Korean isolate is M. cf. rubrum. Nuclei grew larger and became less numerous. The authors propose fusion as an interpretation. |
| inventory | research/karyoklepty-inheritance-sources-2026-12-27.json; Four rows from Table 1 and six excerpt matches | context_only | The two rows after refeeding sum to 335. All four rows sum to 598. The paper does not reconcile this second sum with the number examined in the Discussion. |
| search | Locally archived literature, including supplements; Other host names and citations to studies of prey nuclei | context_only | The wider search identified the same indexed abstract reporting division. The name Myrionecta also occurs in a report about bacteria from a ciliate culture. The bacterial report does not document inheritance. |

## Limits And Additional Notes

- The two 2016 studies were checked from their indexed abstracts. The 2017 study was read in full-text XML. The figure references here identify the authors’ descriptions. No new measurements were made from images.
- Table 1 reports nuclei measured for diameter. The Discussion gives a broader count of nuclei examined without specifying a separate sampling frame. The published values cannot establish whether the two counts cover the same set.
- Neither count measures the number of host divisions observed from start to finish. The three studies do not track the same individual nuclei or establish one mechanism for all isolates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T001300Z-centered-prey-nuclei
kind: record
repository: CultureBotAI/TraitMech
title: Does a centered prey nucleus divide when its host divides?
started_at: '2026-12-27T00:01:53.154410Z'
finished_at: '2026-12-27T00:13:00Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the three sources, the table totals and
    the rendered evidence. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The two rows after refeeding account for all 335 centered nuclei in the negative
  observation. A separate report supports division of prey nuclei without identifying
  their position. The results leave replacement and nuclear inheritance open.
scope:
  description: Assess reports of division, replacement and possible fusion in Mesodinium.
    Check which measurements distinguish these explanations.
  selection: The existing discussion identifies inheritance as an unresolved step.
    Two abstracts and one full study in the local collection directly address the
    alternatives.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Unobserved nuclear lineages
    reason: The fixed samples do not follow an individual nucleus across division.
  - target: Other host species
    reason: A citation to a different host cannot establish a trajectory in this isolate.
source:
  git_revision: a828a9aee7d5ca332ed30e2318b9d5f7d170160c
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
    sha256: 1a9f4b9b748297238fd142576c20249da44f54b034243637fcc47f786620fc4a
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
    sha256: 6f008ca1ffdb7313aa7b2978d56b01a86760b7a746d29348a985eb6f7a6c1aab
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: b20a4ff8f5e41a55e9cf8892703f42d690f30667e54185f665aa585a14f89b22
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 6a4656b459e606af5accc36d52cc9f21f1d8f361a3b5319b9293eb57886c1cd0
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
    role: context
  - path: history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
    sha256: 4b28df46aa5cc5ba698442087589daa15c8c229f29cc19455ce871e0a2d9822a
    role: context
  - path: history/records/karyoklepty/2026-12-27T000739Z-codex-b19609.yaml
    sha256: 621f17362b235983a6a0fcfa63984c12245769675adb15357e4bdde3729d65c0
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
    sha256: c5f2f7ab8421734588a879dc15a655fd11eb6d7152b4b73760a42890cda874a4
    role: context
  - path: pages/category/ecology.html
    sha256: 9dcd408aece3b83c05f9bd78f9f446f96cdfccda112f97e8b2901a84ace4f262
    role: context
  - path: pages/category/environment.html
    sha256: 55c52943e3789f8490fe8d0a054d3a7402f65c6a541fcae95e1ef562512ff905
    role: context
  - path: pages/category/genomics.html
    sha256: edd0b0fd357d73b2af752d7100821681629a3e9a49899b4d6ed3d93e41168983
    role: context
  - path: pages/category/metabolism.html
    sha256: 0c5b060c9bf6f8ccf8c2208d842a90a03c6399f146e44624cd173cbd68d44736
    role: context
  - path: pages/category/morphology.html
    sha256: 466616058a62626ff4a839e5a4b5128f58ad8afc263070f5d4cd8851a80e20a1
    role: context
  - path: pages/category/observation.html
    sha256: 4346398ac729e9767ff656dc148ae21e07957890d28c9b420143c119032ceb0a
    role: context
  - path: pages/category/other.html
    sha256: 420921e9bb6b2d5b62fc6875c549f65fa37b73f84bd82dd4f497d97471b6d290
    role: context
  - path: pages/category/physiology.html
    sha256: 3e0466245018d7f75e0a4e1c5cd4899379be1586640a6f15f55bc73ed6b7d904
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a4c89f280b4fc275a7175ccefb2c343b42279830eceb0d457e46656dadb123c7
    role: context
  - path: pages/category/upper.html
    sha256: a3fccbf0fd22e157b70cf53c7e66e52309d847309580b2775abcaf9776b3d7a0
    role: context
  - path: pages/data/traits.json
    sha256: 79d69e0aaabe8c117d1c1d36fee7721c75861bd1e1d2dab0ec39c5233d83fc83
    role: context
  - path: pages/graph.html
    sha256: a4ed5c221e1b2ac9d8a00b5250e521cb67caefe679d91af5f923e060c40fbfe9
    role: context
  - path: pages/index.html
    sha256: 365f898037c56bca49407930f9045ec23d2817deecac9493f1cce5c1c1eab133
    role: context
  - path: pages/map.html
    sha256: df660a95ec4838f063ba0fa4f1c7dc490f64a133d54bacdf0295801ccf94442b
    role: context
  - path: pages/sequence-map.html
    sha256: 25ddf0c9156bb217d1f0a8001a8260542761bd34fbd1b6c20100d7b970e50e48
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 0c6096b52614cc32b1b95ded15d476ef792f4ff3dfdf6e6e3de9f98ba29b6de2
    role: context
  - path: pages/umap.html
    sha256: fd301605c718888787a879917f7a0d54d583ff915d19cd972fd0b0ca813224d6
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
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.md
    sha256: 007c754886fada3175ff64b0d4b808aa8a17f9e8fba439b4e431ed2d2ec98a1f
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.yaml
    sha256: b808a7220ff89c29ee2f2946d2c8d583be6fb1a17329a8b2dcac09311fa4c85a
    role: context
  - path: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.md
    sha256: 35b32f476124a4b9630d253ae9bad3ac14581885f1da2eefa79516160dd346da
    role: context
  - path: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.yaml
    sha256: 26238ddf156e5e1d235b869f41397133126a4e282598b241a7dca38afe59fa22
    role: context
  - path: reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.md
    sha256: 6941f15ea87cd9cf0d365200452891b559f9ab21e5795b777ce89618d9d8bfc4
    role: context
  - path: reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.yaml
    sha256: 404672827e1860ca03220b172bc93a11a2d72d8896031506c14447ea7f09e760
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/karyoklepty.yaml
  target_id: traitmech:000630
  label: karyoklepty
  ownership_note: Check evidence of retention and use of prey nuclei by Mesodinium
    chamaeleon. Compare the evidence from microscopy and RNA, including the sampling
    basis, free prey and the distinction between detection and control.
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
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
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
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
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
  summary: The maintained command completed successfully.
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
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The two examples and their identifiers are unchanged.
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
  summary: The candidate passed the guarded round trip, anchor and excerpt checks.
    Only the notes for the microscopy study and the existing discussion changed before
    adding curation history.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/ciliate-nucleus-archives-m5-v1743/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked six passages and the four rows for centered nuclei in Table 1 against
    the XML. The two rows after refeeding total 335 nuclei. The table has separate
    columns for nuclei and cells.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/ciliate-nucleus-archives-m5-v1743/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The trait page contains the new passages and their explanations. The open
    question now cites five sources in the discussion index. Graph, protein and priority
    reports are unchanged.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/ciliate-nucleus-archives-m5-v1743/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 113 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/ciliate-nucleus-archives-m5-v1743/inspect_final.py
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
  - traitmech:000630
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
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/ciliate-nucleus-archives-m5-v1743/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: Evidence for the 2017 study and discussion on control and inheritance
  accessed_at: '2026-12-27T00:13:00Z'
  support: supports
  summary: The record now distinguishes the negative result in fixed samples from
    a separate report of division. The original examples and the open question are
    preserved.
  snapshot_sha256: b20a4ff8f5e41a55e9cf8892703f42d690f30667e54185f665aa585a14f89b22
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.yaml
  locator: Earlier review of prey nuclei and RNA
  accessed_at: '2026-12-27T00:13:00Z'
  support: context_only
  summary: The earlier review of M. chamaeleon distinguished microscopy from population
    measurements and left individual nuclear fates open.
  snapshot_sha256: 404672827e1860ca03220b172bc93a11a2d72d8896031506c14447ea7f09e760
- evidence_id: division
  kind: primary_source
  reference: DOI:10.1016/j.hal.2015.12.004
  locator: PubMed abstract, PMID 28073468
  accessed_at: '2026-12-27T00:13:00Z'
  support: supports
  summary: The authors report that prey nuclei and chloroplasts could divide. The
    wording does not specify a centered nucleus or identify the daughters that received
    the products.
  snapshot_sha256: baf63904f6aef365054a0106f22bf75b73022846282168abda3b8458131b418e
- evidence_id: samples
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Methods for confocal microscopy, Results for Experiment 2
  accessed_at: '2026-12-27T00:13:00Z'
  support: supports
  summary: The cells were fixed. The authors report seeing no sign of division among
    335 centered prey nuclei after refeeding.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Table 1 and footnote on pooled diameter measurements
  accessed_at: '2026-12-27T00:13:00Z'
  support: supports
  summary: The rows after refeeding contain 293 and 42 centered nuclei. The counts
    of host cells in the next column are 540 and 180. The eight centered nuclei at
    day zero precede refeeding.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: model
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Figure 7 caption and Results, Discussion including the model in Figure
    9
  accessed_at: '2026-12-27T00:13:00Z'
  support: supports
  summary: The combined number of centered and extra prey nuclei per unit volume remained
    relatively stable after dilution and prey depletion. The authors propose relocation
    as one way a daughter could acquire a centered nucleus.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: size
  kind: primary_source
  reference: DOI:10.1016/j.hal.2016.09.002
  locator: PubMed abstract, PMID 28073503
  accessed_at: '2026-12-27T00:13:00Z'
  support: supports
  summary: The Korean isolate is M. cf. rubrum. Nuclei grew larger and became less
    numerous. The authors propose fusion as an interpretation.
  snapshot_sha256: dc903d1ed5c9a73f88d579099c36a6124be9b156ad59af5640268aca3b1f75bd
- evidence_id: inventory
  kind: record_content
  reference: research/karyoklepty-inheritance-sources-2026-12-27.json
  locator: Four rows from Table 1 and six excerpt matches
  accessed_at: '2026-12-27T00:13:00Z'
  support: context_only
  summary: The two rows after refeeding sum to 335. All four rows sum to 598. The
    paper does not reconcile this second sum with the number examined in the Discussion.
  snapshot_sha256: bdda66253ccec87cf3de0e4a471e5a7a03be17d2adbcab3384e70c5c55da6114
- evidence_id: search
  kind: search
  reference: Locally archived literature, including supplements
  locator: Other host names and citations to studies of prey nuclei
  accessed_at: '2026-12-27T00:13:00Z'
  support: context_only
  summary: The wider search identified the same indexed abstract reporting division.
    The name Myrionecta also occurs in a report about bacteria from a ciliate culture.
    The bacterial report does not document inheritance.
  snapshot_sha256: 6b423478640fa3cc4c8a03595e0f4c9b6bacf3b538fbc25701760e27e7183e27
  search_scope: The alternate host search covered 4,966 worktree files including ignored
    paths and 1,487 other cached documents. The archive checks also covered 1,909
    text units from the catalog and 472 in worktree supplements. The searches overlap.
    The local catalog listed 175 unavailable objects. No retrieval or OCR.
assessments:
- assessment_id: sample
  area: identity
  topic: Which nucleus was counted?
  outcome: supported
  summary: The Danish study distinguishes a centered nucleus from extra nuclei at
    the periphery. The other report refers generally to cryptophyte nuclei. A division
    claim for the broader class need not apply to a centered nucleus.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - division
  - samples
- assessment_id: time
  area: scope
  topic: Which sampling periods account for the 335?
  outcome: supported
  summary: The 293 measurements pooled over days 0.5 through 4 and the 42 on day 19
    give the reported total. Adding the day zero measurements would include a different
    condition. The cell counts do not count observations of nuclear division.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - samples
  - counts
  - inventory
- assessment_id: totals
  area: consistency
  topic: How should the larger total be interpreted?
  outcome: concern
  summary: The four diameter rows add to 598. The Discussion refers to more than 600
    examined. The authors do not specify whether these represent identical samples.
    Preserve the two statements separately and use the explicit count for the refeeding
    result.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - counts
  - model
  - inventory
- assessment_id: replacement
  area: evidence
  topic: Could both daughters have a centered nucleus without division of the original?
  outcome: supported
  summary: Relocation of an extra nucleus could give that outcome. A stable sum of
    extra and centered nuclei per unit volume does not identify which nuclei survived
    or exclude gains balanced by losses. Figure 9 describes the proposed model.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - samples
  - model
  - division
- assessment_id: size
  area: grounding
  topic: Does enlargement establish fusion in the Danish isolate?
  outcome: supported
  summary: The Korean authors identify their isolate tentatively. Their reported changes
    in size and abundance cannot establish fusion in a different host isolate.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - size
  - samples
- assessment_id: mechanism
  area: graph
  topic: Can the observations establish a route of inheritance?
  outcome: concern
  summary: The observations constrain competing explanations. None links an individual
    retained nucleus to its later fate in both daughters or demonstrates the cause
    of selective retention. The record remains open.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - model
  - division
  - size
  - prior
  - search
findings:
- finding_id: inheritance
  issue_key: karyoklepty-control-and-inheritance-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The fate of individual prey nuclei through host division remains unresolved
  description: The reported division, a possible change in nuclear position and a
    proposed merger answer different questions. The observations do not demonstrate
    a causal sequence for selective retention or inheritance.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - division
  - samples
  - counts
  - model
  - size
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: check-lineages
  description: Review primary evidence that distinguishes the fate of a centered nucleus
    from that of additional nuclei in the same host and prey pairing.
  finding_ids:
  - inheritance
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Establish whether the evidence follows identifiable nuclei across host division.
  - Require direct support for selective retention and distinguish replacement from
    division or fusion.
links:
- research/karyoklepty-inheritance-sources-2026-12-27.json
- research/karyoklepty-inheritance-research-2026-12-27.md
- history/records/karyoklepty/2026-12-27T000739Z-codex-b19609.yaml
- reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.yaml
limitations:
- The two 2016 studies were checked from their indexed abstracts. The 2017 study was
  read in full-text XML. The figure references here identify the authors’ descriptions.
  No new measurements were made from images.
- Table 1 reports nuclei measured for diameter. The Discussion gives a broader count
  of nuclei examined without specifying a separate sampling frame. The published values
  cannot establish whether the two counts cover the same set.
- Neither count measures the number of host divisions observed from start to finish.
  The three studies do not track the same individual nuclei or establish one mechanism
  for all isolates.
tags:
- microbiology
- karyoklepty
- ciliates
```
