# How do daughter cells of Rapaza receive plastids from a previous meal?

- Review: 20261227T085534Z-rapaza-plastid-inheritance
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T08:46:02Z
- Finished UTC: 2026-12-27T08:55:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Fission of the separated chloroplast produces smaller pieces that the host apportions to daughter cells. This extends retention through cell division. Neither the force of fission nor equal inheritance is established.

## Scope And Provenance

Check the four new Rapaza edges, their groundings and the interpretation of plastid counts. Confirm that the initial sorting path remains intact.

Selection: The existing path ended at initial retention. The 2023 time series and the accompanying account of host division address persistence beyond this event.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7306ca99101946b0780263a67c27100adbcf5534.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000629 | data/traits/physiology/kleptoplasty.yaml | maintained | kleptoplasty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000629 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000629 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000629 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000629 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000629 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000629 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000629 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000629 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000629 | The updated discussion separates plastid counts from pigment per unit culture. |
| validate history | passed | True | traitmech:000629 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000629 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000629 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000629 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000629 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000629 | All 398 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000629 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000629 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000629 | All 968 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000629 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000629 | The physical audit rejected six negative controls. The three new nodes have directed paths to the trait. The four earlier edges and the driver are unchanged. |
| source check | passed | True | traitmech:000629 | All eight added excerpts match the archived sources. The 2023 microscopy and the two life cycle diagrams have distinct roles. Three new nodes match their ontology labels and definitions. |
| rendered | passed | True | traitmech:000629 | One record, one discussion and one priority row changed. All eight nodes and eight edges, including predicates, evidence and the physical driver, match the rendered graph. |
| taxonomy | passed | True | traitmech:000629 | All 968 examples resolve. The 91 label warnings on other records are identical to those before the change. The two organism examples are unchanged. |
| qc | passed | True | traitmech:000629 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000629 | All 128 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000629 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000629 | Both versions give the same 20 recommendations for pH and salinity traits. Only the kleptoplasty row changed. Its score fell from 15 to 3 because the graph now has eight edges. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### When does selective retention begin?

identity: supported. Targets: traitmech:000629.

The plastid separates from other prey material before that material leaves Rapaza. The original driver already explains this event. The added path deals with later distribution.

### Which organelle undergoes fission?

graph: supported. Targets: traitmech:000629.

The authors identify the separated plastid as the one that subdivides. Figure 1M distinguishes it from older plastids. The paired images in Figure 1G–L show increasingly separate fluorescent bodies.

### Why call the pieces chloroplasts?

grounding: supported. Targets: traitmech:000629.

Chlorophyll fluorescence and sections showing thylakoids support a chloroplast identity. Multiple small pyrenoids can occur within one chloroplast. The node refers to the organelle and makes no claim about biogenesis.

### How does acquired material reach daughter cells?

graph: supported. Targets: traitmech:000629.

The authors describe partition of the subdivided plastid at host division. This accounts for persistence after the parent has discarded other parts of its prey. Host division starts during late plastid fission. No edge requires the processes to occur in strictly separate intervals.

### Do rising piece counts imply growth of the chloroplast?

evidence: supported. Targets: traitmech:000629.

The amount of chlorophyll per unit of culture did not increase. A higher number of pieces in one cell can precede a lower number per cell when the population grows. The two counts measure different stages.

### Which force divides the plastid and how evenly do daughters share it?

scope: unknown. Targets: traitmech:000629.

The 2026 schematic suggests constriction of the outermost membrane. Neither drawing measures the force or the partition ratio. The images cannot follow an individual plastid through several divisions.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/kleptoplasty.yaml; Kleptoplasty, the physical graph for Rapaza and the discussion of counts | supports | The original path covers sorting of the prey. Four additional edges explain retention in descendants of the cell that took up the alga. |
| prior | reviews/structured/20261227T015007Z-plastid-sorting/review.yaml; Earlier assessment of the phagosome and the fate of prey material | context_only | The preceding review distinguishes an incoming plastid from those retained after previous meals. The two examples have different outcomes for the prey nucleus. |
| eugleno2023xml | DOI:10.1073/pnas.2220100120; Karnkowska et al. (2023), Results and Discussion on pp. 2–3 and captions to Figures 1 and 2 | supports | The captured plastid splits into smaller pieces and host division distributes them among daughters. The number of pieces per host falls after repeated host division. |
| eugleno2023pdf | DOI:10.1073/pnas.2220100120; Karnkowska et al., printed pp. 2–4, Figure 1A–O and Figure 2A–D | supports | Chlorophyll fluorescence identifies the pieces in Figure 1H, J and L. Electron micrographs show their internal structure. Figure 2D depicts the proposed distribution. |
| chimera2026xml | DOI:10.1038/s41467-026-70516-x; Kashiyama et al. (2026), introduction and Figure 1b–c caption | context_only | The authors describe the retained chloroplasts and inheritance. They present constriction of the outermost membrane as a possibility. |
| chimera2026pdf | DOI:10.1038/s41467-026-70516-x; Kashiyama et al., p. 3, Figure 1a–e and caption | context_only | Panels b and c distinguish subdivision of chloroplasts from their subsequent distribution. Panel e names the host and prey. The diagram supplies no independent lineage observations. |
| go | Gene Ontology; GO:0043572, GO:0009507 and GO:0009665 | supports | The terms cover plastid fission, a chloroplast and division of plastid material between daughters. The chlorophyll and thylakoid observations support chloroplast identity. |
| ro | Relations Ontology; RO:0002234 | supports | The pieces are outputs of plastid fission. This relation makes no assertion about the relative timing of cell and plastid division. |

## Limits And Additional Notes

- The fixed sections sample different cells. They do not trace a single plastid or establish equal partition.
- Figures 2D in 2023 and 1c in 2026 are schematics. The supplementary figures on constriction and chlorophyll were outside this review.
- Fission and distribution leave the molecular basis of sorting, the force of constriction and the maintenance of photosynthesis open. The observation applies to this host and prey.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T085534Z-rapaza-plastid-inheritance
kind: record
repository: CultureBotAI/TraitMech
title: How do daughter cells of Rapaza receive plastids from a previous meal?
started_at: '2026-12-27T08:46:02Z'
finished_at: '2026-12-27T08:55:34Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent that edited the graph checked the images, source text,
    ontology entries and generated page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Fission of the separated chloroplast produces smaller pieces that the host
  apportions to daughter cells. This extends retention through cell division. Neither
  the force of fission nor equal inheritance is established.
scope:
  description: Check the four new Rapaza edges, their groundings and the interpretation
    of plastid counts. Confirm that the initial sorting path remains intact.
  selection: The existing path ended at initial retention. The 2023 time series and
    the accompanying account of host division address persistence beyond this event.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000629
  exclusions:
  - target: Other hosts, disputed collection aliases and transport proteins
    reason: The added path concerns plastid material in the Rapaza and Tetraselmis
      pair. The original questions about protein import and aliases remain open.
source:
  git_revision: 7306ca99101946b0780263a67c27100adbcf5534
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
    sha256: 3a03a96ae982183d54f6694791b40c06fc292acf639fdcfcd4972fb08183c234
    role: context
  - path: app/dashboard/priority.json
    sha256: b5405f4939a5d5a17b2ae2fd65d5af5484165752400a6675a0335c46e3216b6d
    role: context
  - path: app/discussions/data.js
    sha256: e575044a412986e396ef665021c5b919290e69575d155836ea31f6a1ba465828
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
    sha256: 445142bbc96d05ecf541053e65231d67d70c25839b8688ffc490ed1759bb61de
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 1d8d0136cca876968408b9d8da99e9e30094d0a548773a7bd211709e8eeda233
    role: context
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
    role: target
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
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
  - path: history/records/kleptoplasty/2026-10-05T225046Z-codex-937be5.yaml
    sha256: 99b4432401a98d988ecdb6689d6576a2d3300b24ef3595979cd456dec7a8f9ec
    role: context
  - path: history/records/kleptoplasty/2026-12-26T074521Z-codex-0218c0.yaml
    sha256: f469deb187272bc1ba498bf419fa22c4d6b6cd6a96c2851dc14ec5d7d009f367
    role: context
  - path: history/records/kleptoplasty/2026-12-27T014423Z-codex-0dedbd.yaml
    sha256: 641643d1cbf3f8b8d7aec6f9ed699e76b5c1d56a1f268c64f831b2a4bb999505
    role: context
  - path: history/records/kleptoplasty/2026-12-27T084856Z-codex-f84c25.yaml
    sha256: 3347027fb9d5e25c8b3faac08f0b671f03025ce3248b119e7eee267150f536eb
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
    sha256: 4fc34486332c8cc6f374dbb42cffdd21cd4b68fa43668d2e2c3e77d8dfe93433
    role: context
  - path: pages/category/ecology.html
    sha256: 5d6c91d508bcf063afd11ebc5487508f7778f64d86b1ab848f464d06541f9f1a
    role: context
  - path: pages/category/environment.html
    sha256: 5de786fac85813be9cd31b2bee0a751e00d120da08c9bcc90d612e845ad97e1b
    role: context
  - path: pages/category/genomics.html
    sha256: a5c4b7665c520d7d8672a02246d4f17ce9f69031611de87fb562e66cb7f2e913
    role: context
  - path: pages/category/metabolism.html
    sha256: 34c2f21866c605c9c544d12a0ce2bbde5ba7e4d7c8bc20d15966c5de0daef332
    role: context
  - path: pages/category/morphology.html
    sha256: 44e93e7ca7c0068d25386e838b71fdf5cc92ef5f46a479e628416b43e8fe371f
    role: context
  - path: pages/category/observation.html
    sha256: 0c2a955a41ec56859616c126082498fc99ac9aa1953770f6157ada27c1d3a11c
    role: context
  - path: pages/category/other.html
    sha256: b4adfc9ef5e8bd0eb93264938afadabfbcb04de38dce6ce69bd73438518439bf
    role: context
  - path: pages/category/physiology.html
    sha256: 65cb217f7bae6543dfd5fed68d3a0885d39ac78e64943a3e86265a03d00c29b7
    role: context
  - path: pages/category/quantitative_property.html
    sha256: c47fb00990892d7cf05a05e4f558a69897f86f48288e7f1729491c430315fd5e
    role: context
  - path: pages/category/upper.html
    sha256: ac6b375877c9d14230644bfd59ec337688bf0346079556d20b6fee6a5452ecba
    role: context
  - path: pages/data/traits.json
    sha256: 3f2b10b5eb0323f5a37262bc7aabf6284d2516f35406010c0e9b2585308893e1
    role: context
  - path: pages/graph.html
    sha256: e42db4f5cbd9a27cfcb6ce5a3a9227f412dde35dd387d417f30d080811ec8694
    role: context
  - path: pages/index.html
    sha256: bae9f719908a2b7838282a49c15169b5d01ebaaa6da78058377164441391e196
    role: context
  - path: pages/map.html
    sha256: 1f5f2f83bdf4b2c4026cd8136559a9ac01e7dae04746a93768b25c04503b4622
    role: context
  - path: pages/sequence-map.html
    sha256: 2227e1c25bfa7ecc06d382860e7cd05a8048f50f376fb7c59df33a53a61d2bd8
    role: context
  - path: pages/traits/physiology/kleptoplasty.html
    sha256: f286c11e61529e8c8b04d62c4857a4c1d982ee618a02528653b60a7b61fa8ff9
    role: context
  - path: pages/umap.html
    sha256: 57040b7daf15dc421e74b5f79e0067cc33462314c0a9e3c3a95f436701778a96
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a3085f7f04fc9aa86df6e49f3ee63d6fb9340f304b882d193606bbc646ce34a8
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1f0c29c0015498fecd6c4e0f84987c64bdfa7931104c5ba198331c209b3083e6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a50b8fc45a9f6c6902cdf4fefd5277c44e688f53fcb69f1712e52572cdbba4ac
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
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
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.md
    sha256: b7bf93ddd57e4ad2754e954ec4609d502c20bc0fdf55d1a8b9314647be7829a8
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.json
    sha256: 74376f4a8825a570e3e56c0a7bfed0f61493e122cd2c59a7aaded20ec6c45a97
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.md
    sha256: 61805bb1f3a66512c10c9c734c5645b5c0ee91ebad525188441facf41173b0af
    role: context
  - path: research/kleptoplasty-sorting-research-2026-12-27.md
    sha256: f80a2aed53d2fe7474bf3f8cf706f906384d1f1bb63f545702e68de3b530a8d0
    role: context
  - path: research/kleptoplasty-sorting-sources-2026-12-27.json
    sha256: 9f9422260c184ac6cb49081901167526c70cb0b83798f57bd4d6a6b7f2b9da7e
    role: context
  - path: reviews/structured/20261226T075035Z-rapaza-plastid-retention/review.md
    sha256: f6145050d6d3d49beec1e42a480aa93058d9fdacf1934cb7ccf13078032fb650
    role: context
  - path: reviews/structured/20261226T075035Z-rapaza-plastid-retention/review.yaml
    sha256: ab02f32d7ec83ee3f7456cae9a6d62b050ceee01da9d667b40c284fa6585dab5
    role: context
  - path: reviews/structured/20261227T015007Z-plastid-sorting/review.md
    sha256: 4152f5f399096689a4a85a477cecfb2c6809fdcd9e9ae5a91a18081a36cfbf94
    role: context
  - path: reviews/structured/20261227T015007Z-plastid-sorting/review.yaml
    sha256: 706121be5288aa7e43dfd3c6f179972d260a1860c8353b27c73e0cfd836d161b
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_kleptoplasty_trait.py
    sha256: fcfab3e0948fa53f820f8ddfecd020ffb7390c47b7bd368e44e4a25284fe4b5e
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_kleptoplasty_trait.py
    sha256: b63835995d8fcca199c6fa42e608f900398637cf539612e8780dd1bd63ab55e0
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
  target_id: traitmech:000629
  path: data/traits/physiology/kleptoplasty.yaml
  label: kleptoplasty
  ownership_note: Assess whether subdivision of an acquired plastid and its partition
    into daughter cells account for retention after Rapaza divides. Keep initial sorting
    separate from inheritance and from growth.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000629
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The updated discussion separates plastid counts from pigment per unit culture.
  target_ids:
  - traitmech:000629
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000629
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
  - traitmech:000629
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
  - traitmech:000629
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000629
  command: just validate data/traits/physiology/kleptoplasty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000629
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
  - traitmech:000629
  command: uv run --offline pytest -q --tb=short tests/test_add_kleptoplasty_trait.py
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
  - traitmech:000629
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000629
  command: just validate-strict data/traits/physiology/kleptoplasty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 968 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000629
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
  - traitmech:000629
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The physical audit rejected six negative controls. The three new nodes
    have directed paths to the trait. The four earlier edges and the driver are unchanged.
  target_ids:
  - traitmech:000629
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All eight added excerpts match the archived sources. The 2023 microscopy
    and the two life cycle diagrams have distinct roles. Three new nodes match their
    ontology labels and definitions.
  target_ids:
  - traitmech:000629
  command: Compare the archived article text with the printed figures and check the
    local GO and RO definitions
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: One record, one discussion and one priority row changed. All eight nodes
    and eight edges, including predicates, evidence and the physical driver, match
    the rendered graph.
  target_ids:
  - traitmech:000629
  command: Compare the page, discussion index, priority table and exported traits
    to the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 968 examples resolve. The 91 label warnings on other records are identical
    to those before the change. The two organism examples are unchanged.
  target_ids:
  - traitmech:000629
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000629
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 128 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000629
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
  - traitmech:000629
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the kleptoplasty row changed. Its score fell from 15 to 3 because the graph
    now has eight edges. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000629
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/kleptoplasty.yaml
  locator: Kleptoplasty, the physical graph for Rapaza and the discussion of counts
  accessed_at: '2026-12-27T08:55:34Z'
  support: supports
  summary: The original path covers sorting of the prey. Four additional edges explain
    retention in descendants of the cell that took up the alga.
  snapshot_sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T015007Z-plastid-sorting/review.yaml
  locator: Earlier assessment of the phagosome and the fate of prey material
  accessed_at: '2026-12-27T08:55:34Z'
  support: context_only
  summary: The preceding review distinguishes an incoming plastid from those retained
    after previous meals. The two examples have different outcomes for the prey nucleus.
  snapshot_sha256: 706121be5288aa7e43dfd3c6f179972d260a1860c8353b27c73e0cfd836d161b
- evidence_id: eugleno2023xml
  kind: primary_source
  reference: DOI:10.1073/pnas.2220100120
  locator: Karnkowska et al. (2023), Results and Discussion on pp. 2–3 and captions
    to Figures 1 and 2
  accessed_at: '2026-12-27T08:55:34Z'
  support: supports
  summary: The captured plastid splits into smaller pieces and host division distributes
    them among daughters. The number of pieces per host falls after repeated host
    division.
  snapshot_sha256: cd368f04c3b5bc6f76db173b8a5fdba65f945222a09dc223a8cdb8050642da0e
- evidence_id: eugleno2023pdf
  kind: primary_source
  reference: DOI:10.1073/pnas.2220100120
  locator: Karnkowska et al., printed pp. 2–4, Figure 1A–O and Figure 2A–D
  accessed_at: '2026-12-27T08:55:34Z'
  support: supports
  summary: Chlorophyll fluorescence identifies the pieces in Figure 1H, J and L. Electron
    micrographs show their internal structure. Figure 2D depicts the proposed distribution.
  snapshot_sha256: cfaf01d72619fc17188ed87e28153c03af9a7cb4f638de4b51242efcf7dd1fbb
- evidence_id: chimera2026xml
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70516-x
  locator: Kashiyama et al. (2026), introduction and Figure 1b–c caption
  accessed_at: '2026-12-27T08:55:34Z'
  support: context_only
  summary: The authors describe the retained chloroplasts and inheritance. They present
    constriction of the outermost membrane as a possibility.
  snapshot_sha256: ece666c98c86cea748e06897982bbb943b2b464077dcbd7b0557735574b894fd
- evidence_id: chimera2026pdf
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70516-x
  locator: Kashiyama et al., p. 3, Figure 1a–e and caption
  accessed_at: '2026-12-27T08:55:34Z'
  support: context_only
  summary: Panels b and c distinguish subdivision of chloroplasts from their subsequent
    distribution. Panel e names the host and prey. The diagram supplies no independent
    lineage observations.
  snapshot_sha256: e5043ab468ab2cd16b9087f2a644ab0da607eb059c8f4213161aad82d84f7890
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: GO:0043572, GO:0009507 and GO:0009665
  accessed_at: '2026-12-27T08:55:34Z'
  support: supports
  summary: The terms cover plastid fission, a chloroplast and division of plastid
    material between daughters. The chlorophyll and thylakoid observations support
    chloroplast identity.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: ro
  kind: authority
  reference: Relations Ontology
  locator: RO:0002234
  accessed_at: '2026-12-27T08:55:34Z'
  support: supports
  summary: The pieces are outputs of plastid fission. This relation makes no assertion
    about the relative timing of cell and plastid division.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
assessments:
- assessment_id: start
  area: identity
  topic: When does selective retention begin?
  outcome: supported
  summary: The plastid separates from other prey material before that material leaves
    Rapaza. The original driver already explains this event. The added path deals
    with later distribution.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - record
  - prior
  - eugleno2023xml
  - eugleno2023pdf
- assessment_id: subdivision
  area: graph
  topic: Which organelle undergoes fission?
  outcome: supported
  summary: The authors identify the separated plastid as the one that subdivides.
    Figure 1M distinguishes it from older plastids. The paired images in Figure 1G–L
    show increasingly separate fluorescent bodies.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - record
  - eugleno2023xml
  - eugleno2023pdf
- assessment_id: pieces
  area: grounding
  topic: Why call the pieces chloroplasts?
  outcome: supported
  summary: Chlorophyll fluorescence and sections showing thylakoids support a chloroplast
    identity. Multiple small pyrenoids can occur within one chloroplast. The node
    refers to the organelle and makes no claim about biogenesis.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - go
  - ro
  - eugleno2023pdf
  - chimera2026xml
- assessment_id: division
  area: graph
  topic: How does acquired material reach daughter cells?
  outcome: supported
  summary: The authors describe partition of the subdivided plastid at host division.
    This accounts for persistence after the parent has discarded other parts of its
    prey. Host division starts during late plastid fission. No edge requires the processes
    to occur in strictly separate intervals.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - go
  - eugleno2023xml
  - eugleno2023pdf
  - chimera2026pdf
- assessment_id: quantity
  area: evidence
  topic: Do rising piece counts imply growth of the chloroplast?
  outcome: supported
  summary: The amount of chlorophyll per unit of culture did not increase. A higher
    number of pieces in one cell can precede a lower number per cell when the population
    grows. The two counts measure different stages.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - eugleno2023xml
  - eugleno2023pdf
  - record
- assessment_id: boundary
  area: scope
  topic: Which force divides the plastid and how evenly do daughters share it?
  outcome: unknown
  summary: The 2026 schematic suggests constriction of the outermost membrane. Neither
    drawing measures the force or the partition ratio. The images cannot follow an
    individual plastid through several divisions.
  target_ids:
  - traitmech:000629
  evidence_ids:
  - chimera2026xml
  - chimera2026pdf
  - eugleno2023pdf
findings: []
actions: []
links:
- research/kleptoplasty-inheritance-sources-2026-12-27.json
- research/kleptoplasty-inheritance-research-2026-12-27.md
- history/records/kleptoplasty/2026-12-27T084856Z-codex-f84c25.yaml
- research/kleptoplasty-causal-sources-2026-12-26.json
- research/kleptoplasty-sorting-sources-2026-12-27.json
- research/kleptoplasty-mechanism-followup-2026-12-18.json
- reviews/structured/20261227T015007Z-plastid-sorting/review.yaml
limitations:
- The fixed sections sample different cells. They do not trace a single plastid or
  establish equal partition.
- Figures 2D in 2023 and 1c in 2026 are schematics. The supplementary figures on constriction
  and chlorophyll were outside this review.
- Fission and distribution leave the molecular basis of sorting, the force of constriction
  and the maintenance of photosynthesis open. The observation applies to this host
  and prey.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- physiology
- physical-mechanism
```
