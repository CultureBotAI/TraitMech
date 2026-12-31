# What length does a daughter inherit at division?

- Review: 20261227T113737Z-rod-length-at-birth
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T11:27:44Z
- Finished UTC: 2026-12-27T11:37:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

FtsZ accumulation influences the timing of division. In one K-12 lineage two short cycles yielded daughters about 2.5 and 2.4 µm long. These lengths describe particular births. The mechanism behind the reported range in Marinobacterium lacunae remains open.

## Scope And Provenance

Check whether division can produce a rod between 2 and 3 µm long at birth.

Selection: The prior classification rests on an isolate description. The archived single-cell traces support an independent mechanism in a defined experimental lineage.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4a9b12cdb475349f815d2f0c1dba268b66b0b667.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000885 | data/traits/morphology/cell_length_medium.yaml | maintained | cell length medium |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000885 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000885 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000885 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000885 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000885 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000885 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000885 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000885 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000885 | The UniProt audit reported no findings for 631 uses. |
| ground nodes | passed | True | METPO:1000885 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000885 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000885 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000885 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000885 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000885 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000885 | The discussion index is unchanged. |
| validate history | passed | True | METPO:1000885 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000885 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000885 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000885 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000885 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000885 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000885 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000885 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000885 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000885 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000885 | The validator rejected four incomplete protein examples. Every node in the new graph has a path to the trait. The original graph and all its evidence are unchanged. |
| source check | passed | True | METPO:1000885 | The seven excerpts match the article PDF. In Figure S6B, two of the twelve division markers end well inside the medium interval. The reviewed native sequence is from K-12 and the images show a fluorescent reporter. |
| rendered | passed | True | METPO:1000885 | Both graphs, seven node occurrences and five edges match the record. The page preserves the protein evidence. Only this trait changed in the priority table. |
| taxonomy | passed | True | METPO:1000885 | All 970 examples resolve. The 89 label warnings on other records are identical to those before the change. The natural example remains Marinobacterium lacunae. |
| qc | passed | True | METPO:1000885 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000885 | All 161 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000885 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000885 | Both versions give the same 20 recommendations for pH and salinity traits. The updated record retains its score. Both graphs have a node for the same trait. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which dimension did the authors measure?

identity: supported. Targets: METPO:1000885.

The authors used length along the long axis through the cell center. Figure S6A displays width and division length separately. The units of the blue trace in S6B are micrometers.

### How can division give rise to a medium length?

graph: supported. Targets: METPO:1000885.

In medium_cell_length_at_birth, the edge from ftsz to length_cytokinesis represents earlier division when FtsZ accumulates faster. In two short cycles the rod divided at about 4.9 µm. Division produced a daughter near the middle of the interval, represented by k12_medium_birth_length. The last edge classifies the observation.

### Which end of the vertical step gives the newborn length?

evidence: supported. Targets: METPO:1000885.

I checked the twelve dashed markers against the tick marks. At the two selected times the blue line resumes at the lower end, giving about 2.5 and 2.4 µm. Neither value requires an assumption about equal partition. The preceding birth lengths were both above 3 µm.

### How does the reporter relate to the protein entry?

grounding: supported. Targets: METPO:1000885.

The K-12 background and the locus support P0A9A6 as the native protein. The FtsZ node uses the family identifier. Its evidence distinguishes the mVenus fusion from the indexed sequence.

### Which organism supplies the natural example?

scope: supported. Targets: METPO:1000885.

The AK27 description places the rods in this interval. The K-12 measurements explain two individual births and provide no reason to infer the cell cycle stage or the cause of the measurements in AK27.

### Does the cell use the 3 µm boundary to initiate division?

evidence: unknown. Targets: METPO:1000885.

The study addresses accumulation of FtsZ at the septum. It does not test a sensor of absolute rod length at the ontology boundary.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/cell_length_medium.yaml; Classification of the AK27 measurement and daughter length in K-12 | supports | The original graph classifies the range reported for Marinobacterium lacunae. The second graph follows FtsZ-dependent division to a measured length at birth. |
| prior | reviews/structured/20261218T105350Z-length-of-ak27/review.yaml; Length of strain AK27 | context_only | The isolate description gives no division schedule. The classification remains valid without that information. |
| timing | DOI:10.1016/j.cub.2019.04.062; Si et al., Figure 6 and accompanying interpretation | supports | The mothers accumulated FtsZ faster and divided early. Their small daughters accumulated the protein more slowly and grew for longer before dividing. The authors propose a threshold in the amount of protein at the ring. |
| length | DOI:10.1016/j.cub.2019.04.062; Figures 1 and S6A–B, blue trace and upper vertical scale in S6B, and measurement methods | supports | The lower ends of the steps at approximately 5.35 and 13.3 hours correspond to 2.5 and 2.4 µm. The upper ends correspond to about 4.9 µm. The daughter in each case starts inside the medium interval. |
| strain | DOI:10.1016/j.cub.2019.04.062; Strain backgrounds in STAR Methods and the caption to Figure S6 | supports | The investigators used derivatives of MG1655 for the oscillation experiments. The signal in Figure S6 comes from FtsZ fused to mVenus. |
| native | UniProtKB:P0A9A6; Entry 163, sequence 1, gene and family cross-references | supports | The reviewed K-12 protein is FtsZ at b0095. The native entry links this protein to IPR000158 and proteome UP000000625. |
| isolate | DOI:10.1007/s00203-023-03627-4; Species description, abstract | supports | AK27 measures 2 to 3 µm in length. The abstract supports the original example without identifying a mechanism for its dimensions. |
| limit | METPO:1000885; METPO, 12 June 2026, lower and upper limits for cell length medium | supports | Both limits are inclusive. The reported 2 to 3 µm range of AK27 touches both endpoints. Both daughter lengths fall inside the interval. |
| inventory | research/cell_length_medium-birth-sources-2026-12-27.json; Figure S6B measurements, archived sources and excerpt locations | supports | The comparison uses one tracked lineage. The estimates come from the plotted coordinates and the axis ticks. The figure provides no distribution of birth lengths for the population. |

## Limits And Additional Notes

- The estimates come from one illustrated lineage. They do not establish a distribution of birth lengths, the length of the sister cell or a natural range for K-12.
- The study compares FtsZ accumulation and division timing. The METPO bounds describe lengths and have no demonstrated regulatory role.
- The archived protein entry identifies native FtsZ. The researchers measured a fluorescent fusion. Live database status was outside this local review.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T113737Z-rod-length-at-birth
kind: record
repository: CultureBotAI/TraitMech
title: What length does a daughter inherit at division?
started_at: '2026-12-27T11:27:44Z'
finished_at: '2026-12-27T11:37:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the published length trajectories, strain
    description, archived protein record and ontology with the original and revised
    graphs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: FtsZ accumulation influences the timing of division. In one K-12 lineage
  two short cycles yielded daughters about 2.5 and 2.4 µm long. These lengths describe
  particular births. The mechanism behind the reported range in Marinobacterium lacunae
  remains open.
scope:
  description: Check whether division can produce a rod between 2 and 3 µm long at
    birth.
  selection: The prior classification rests on an isolate description. The archived
    single-cell traces support an independent mechanism in a defined experimental
    lineage.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000885
  exclusions:
  - target: Natural size range of K-12 and division control in Marinobacterium lacunae
    reason: The time series shows experimental K-12 derivatives. The natural isolate
      description supplies dimensions alone.
source:
  git_revision: 4a9b12cdb475349f815d2f0c1dba268b66b0b667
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
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 0a5e5e19653df3b6371640151706062de27aae7956219ba3de4d444cd6a3711e
    role: context
  - path: app/dashboard/priority.json
    sha256: 343dd4e054bc3444202b9bcb3c07982e2923e96001a80830ba7431c054bd6f5b
    role: context
  - path: app/discussions/data.js
    sha256: c446df544af97f6249c966cc16a919891dced9aa9240fe0d041fb452107d568c
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 21e9f8b9a52a0ec786dde81d294dd8629f0991379214b9121b62d403788efb64
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/cell_length.yaml
    sha256: e51db126fdb6621ebaf35046028a45d3e7567f55c72977202616f84b2cc7c30e
    role: context
  - path: data/traits/morphology/cell_length_large.yaml
    sha256: e0bc51c68bde7180bc5c002df72dcf6f65e8b7706fd8b1f73bb952787905e00a
    role: context
  - path: data/traits/morphology/cell_length_medium.yaml
    sha256: 2f9d5be9dfca1e96641016b4c0ebce5ac95b2786675c7ab67f40e5a4d13be2b1
    role: target
  - path: data/traits/morphology/cell_length_small.yaml
    sha256: 8f73ddd82ea5c8b3be0270f4730a69bc65f2cb34b91b685c55e5825ce460cd9d
    role: context
  - path: data/traits/morphology/cell_length_very_small.yaml
    sha256: c644704b333ffb44b9984067c4bbf28d9501335f91d4a971840e577ec379681c
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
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
  - path: history/infrastructure/backfill_canonical_examples_444/2026-12-17T152248Z-codex-e9681c.yaml
    sha256: 3daa007b02022839b79d04a6e38ed78bda839e6c6d71b4ac2756c723b602bf6b
    role: context
  - path: history/records/cell_length_large/2026-09-04T003108Z-claude-code-a012b9.yaml
    sha256: 4e278a38d3e0c43ee37aecba35f9e3b06826424f465ba11d40ae091545697b6c
    role: context
  - path: history/records/cell_length_medium/2026-12-18T100459Z-codex-931b0f.yaml
    sha256: 5b915007dc54d0db7a5203fcc444217b26b558cdbb5b7785fdf908f98fca25e4
    role: context
  - path: history/records/cell_length_medium/2026-12-27T113033Z-codex-cad50b.yaml
    sha256: 368dd61c05272287ed6c198f2dd4fc982a839910ab21d5f097d3fe9df6306d3c
    role: context
  - path: history/records/cell_length_small/2026-09-04T054000Z-codex-b8e2dd.yaml
    sha256: 893fd65f7e30e80dda8c39a70d459098c5ddf1cf1c2c00a0e0b28bd3822cd3e4
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 08c3b2f0319f1daef82b52cb024d96a522b7f460fd148fdd9839f1a3947451b1
    role: context
  - path: pages/category/ecology.html
    sha256: b0fe118dae0fb68233ef7ed06d1349bca310db0cd1e05e5443901eaf797fb91c
    role: context
  - path: pages/category/environment.html
    sha256: f6b5b7ed201798efb436212bda88ba515da86a57a480cbcab3a7b3c137c07d44
    role: context
  - path: pages/category/genomics.html
    sha256: c564bdd07d95946ccb0922867c83021e5a5df66078c6152e10e8dcbe14fcf0af
    role: context
  - path: pages/category/metabolism.html
    sha256: 13c3594264c81a7ad7a05c3c26339b1197308e84127ddd8908f04cef52427104
    role: context
  - path: pages/category/morphology.html
    sha256: efeb96123cfe609c28147b1f2e347f402e3124b5576c1f8dceb274a39a46dcda
    role: context
  - path: pages/category/observation.html
    sha256: b1dc2f7b5fffae23d7f146ca40dd912590636d7c036983ee1ebbd2821316a1d5
    role: context
  - path: pages/category/other.html
    sha256: c9a8e481566369058b15d3994bda58a6000f4d8cc60568c00a08617ba37f7cbb
    role: context
  - path: pages/category/physiology.html
    sha256: 01a9f79130e77a2b2d27108870f6b53f2d11e3b49559c195da1963fa7e442967
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2fe72f553cfa614a1af87bb8329c1ef7c0441abec9e3764fb27f803b683b451a
    role: context
  - path: pages/category/upper.html
    sha256: ac3cadf96569831da1d64cb055af2bda29b4f24a38c7b3c5f0c9197f82275b8f
    role: context
  - path: pages/data/traits.json
    sha256: 2879744a358e4d8a1f8917ffd9d099bab16916a24bce93edf9ba23730a0b0a94
    role: context
  - path: pages/graph.html
    sha256: 44e38b3fc211541bb24330efd3c8341bafd2c0d84c23566dfbd287db0cc1d7ad
    role: context
  - path: pages/index.html
    sha256: 740d3b486e0a0098efb69687ab2ad4f665ac7076759524f483cabe192ecd7295
    role: context
  - path: pages/map.html
    sha256: 5446fa95b2f8cde5000033d625c72719e6fb3a6bcb6591c934f2d5c02294fe80
    role: context
  - path: pages/sequence-map.html
    sha256: 300301f83e4e2356a78f519716ef7494d7e3c3aa74b3c1a3dc35f4dfa88de644
    role: context
  - path: pages/traits/morphology/cell_length_medium.html
    sha256: c4dd5ed5e0c52458fcdcc618d11136d59eac925a871c1d6d137154b5139ceec6
    role: context
  - path: pages/umap.html
    sha256: 70eeefa0cb589427365b1a527c8c3e402ae7b1f683e353dfa518f8ba197f60f9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e55264cd60e13d2575a4cde61634e2f3d67b5278b18c1834f4bb13cf5ff562ab
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c5ee72effd45afbb2ac58080a4856281bb75c9f49b6e4bb0f9a58592104fa424
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d02e08808972ff8173d6f52d0645b36504139bcfe3d6fbed496260c8f53fa305
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: fdc34d214caa64a7a42826a0c886ff792761cbbe23752df947204803ceb42ad8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5386786f978ce0496b975efff0249f70aa8372d2f7afae498a478cde119bf639
    role: context
  - path: research/cell_length-causal-research-2026-12-18.md
    sha256: be0c1cf2d67542a1efac9b1addf794a51fc8a5d022f068bfecbf58e17de71089
    role: context
  - path: research/cell_length-causal-sources-2026-12-18.json
    sha256: 20502d360152a546433c28e1d78476454c83dd45029d45f342e12b06e2de80b2
    role: context
  - path: research/cell_length_large-division-research-2026-12-27.md
    sha256: fb6ac5d19c0ccb5e2e13cd96f0d7044cde736f3ef32eeabd6578fce00b7d21e1
    role: context
  - path: research/cell_length_large-division-sources-2026-12-27.json
    sha256: d33d48235b6fbff0c4692b555071dce853a9ec05929901b9a74b4c89f2f56a2b
    role: context
  - path: research/cell_length_medium-birth-research-2026-12-27.md
    sha256: 59cb03213047a5f8af85bca478d8457d2c73d94ae989c714bc47f8eed21bc186
    role: context
  - path: research/cell_length_medium-birth-sources-2026-12-27.json
    sha256: 882c93da544f3b548fbfa19b2e6c00872b59981b09baf05839de08554832bcda
    role: context
  - path: research/cell_length_medium-causal-research-2026-12-18.md
    sha256: 82e4a05024a8d61e260dd61429793ad7d5e641bfec1181a32c2068faae2c7d61
    role: context
  - path: research/cell_length_medium-causal-sources-2026-12-18.json
    sha256: be0d1396e4ac821a21d34882a7a6310f4702613fadc9ea7de282bb2d83591705
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/chemokinesis-causal-sources-2026-12-16.json
    sha256: 37e62c905aff9645132d43d8a31bc74bda752439fa493482708404707f1bbb0b
    role: context
  - path: research/crescent_shaped-causal-sources-2026-12-17.json
    sha256: 6a456c12e71d3f631726a3b5e3fb2d35d54311b9f9899eb929e6b7b96e47edca
    role: context
  - path: research/hormogonium-causal-sources-2026-12-10.json
    sha256: 05b17fab91e81a6997ae1ec5e0eaa523240b45a8e89071daf2310a62d6c71945
    role: context
  - path: research/microbe-causal-research-2026-12-17.md
    sha256: 420eaed13cf23fd9b3decebeafb13741c197ecf637c78a8bb0a5c1ffec47594d
    role: context
  - path: research/microbe-causal-sources-2026-12-17.json
    sha256: 3e1b1b3b2b43f881b37efd920d4ab92f8f2201173059e85c2d8031670b9147f6
    role: context
  - path: research/polyphosphate_granule-causal-curation-2026-12-10.md
    sha256: a0b03d9b2573a25ed7f2a8e7ca0c9d1b63903c9989e41430a83319d3d494fe8f
    role: context
  - path: research/traits/environment/temperature_range_low-deep-research-falcon.md
    sha256: 65b1e96996c48f0a6d8b7f9ff26d8f97cfddd09095dbea481400b51cdeef7073
    role: context
  - path: research/traits/morphology/cell_length-deep-research-falcon.md
    sha256: a69bdb761089b827615ced67484e79318d69a4818a73309eab1c2188f61fcbab
    role: context
  - path: research/traits/morphology/cell_length_large-deep-research-falcon.md
    sha256: 0eec0d1d8ab0ac186d6b3f1b03b4d9606e56de2506074f8518f5789eac87b000
    role: context
  - path: research/traits/morphology/cell_length_medium-deep-research-falcon.md
    sha256: bceb3fa0237bcf7ba56683cfb671ca26cdae44af462388d8b8658646402f74f0
    role: context
  - path: research/traits/morphology/cell_length_small-deep-research-falcon.md
    sha256: fcdc4c01f39b0f8ee7b045b8a5e2a45bed3ba40db323cc897db775c16ec2e85b
    role: context
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_medium-deep-research-falcon.md
    sha256: e448b3c7b036d10353825d73e59478db816bac9d4cefd6850dc022419003f06c
    role: context
  - path: research/traits/morphology/crescent_shaped-deep-research-falcon.md
    sha256: 7be7b459661d321727d8000fa47f87dcba284695b3dff2a2c3a7fd757f884f1d
    role: context
  - path: research/traits/morphology/dumbbell_shaped-deep-research-falcon.md
    sha256: de1eec9c1cd53665aec1fae24a0f2adbfe4c7bdbf064fb23ce16adfb81284ac6
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/gliding-deep-research-falcon.md
    sha256: 0accebc3ee8dfdcf09bfa80f67c9122ff1e30bb400524714fda1a9ee2687e895
    role: context
  - path: research/traits/morphology/motility-deep-research-falcon.md
    sha256: e0081bd216a228f3729811a7d3af0eb13c5c62eb33b889980221e366fd289fbb
    role: context
  - path: research/traits/morphology/peritrichous-deep-research-falcon.md
    sha256: fc30f98c5d7fde886d21bfd434aa1e87290f7335b785716b08029ebc432e57af
    role: context
  - path: research/traits/morphology/spirochete_shaped-deep-research-falcon.md
    sha256: 77b2be9e88631d4d0a0dfa857b2aa0bbfebd92e21db45408813ee3d1a2a49176
    role: context
  - path: research/traits/morphology/vibrio_shaped-deep-research-falcon.md
    sha256: 0c3e0c0cb3a894dbfb60309623affde2f0742736ddc4e52190f0addf71b24d59
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/unequal_protein_aggregate_inheritance-source-verification.json
    sha256: 9b70713c700e8b6d0dbe7fe532b2189628cba107e86fac48580d6c31c464426b
    role: context
  - path: research/traits/upper/phenotype-deep-research-falcon.md
    sha256: d3e950909b15ce289068971bf5a4d590232c577986f51147ca56d9e593a08dc1
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261218T105350Z-length-of-ak27/review.md
    sha256: 311e7d33ab34a6e645cccad4bc8435aa090edd51d53ebde5b79d701a4446f866
    role: context
  - path: reviews/structured/20261218T105350Z-length-of-ak27/review.yaml
    sha256: 8b39d0939f54d0c6ca26cde8fce56ae0d406113994a2602f24cef1a023c592c6
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_cellular_contraction_trait.py
    sha256: e924e40ae9145b59f7e6ec4a43c337ff64cf118c0b6f621abb83c4ceb98be5ee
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_cell_length_large_graph_183.py
    sha256: 99cd67c3113e894892fbf7cfec4e19d20603e8602808b032d36cbcf236403ed5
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
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_cell_length_small_graph_183.py
    sha256: 5a8fe18f0b914ff04aa9a21e25c4eb061fa64c1483ccadc129ff80f9af148553
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: ea54832420148f6a6d7eea903e6149676dde30f99991138841b6568adf42d25d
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
  target_id: METPO:1000885
  path: data/traits/morphology/cell_length_medium.yaml
  label: cell length medium
  ownership_note: Assess whether the measured length at birth in a K-12 lineage supports
    a division mechanism for medium length. Preserve the AK27 measurement and separate
    birth size, elongation and the reported bin.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 631 uses.
  target_ids:
  - METPO:1000885
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index is unchanged.
  target_ids:
  - METPO:1000885
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000885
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
  - METPO:1000885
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
  - METPO:1000885
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000885
  command: just validate data/traits/morphology/cell_length_medium.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000885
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
  - METPO:1000885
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
  - METPO:1000885
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000885
  command: just validate-strict data/traits/morphology/cell_length_medium.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000885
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
  - METPO:1000885
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected four incomplete protein examples. Every node in
    the new graph has a path to the trait. The original graph and all its evidence
    are unchanged.
  target_ids:
  - METPO:1000885
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The seven excerpts match the article PDF. In Figure S6B, two of the twelve
    division markers end well inside the medium interval. The reviewed native sequence
    is from K-12 and the images show a fluorescent reporter.
  target_ids:
  - METPO:1000885
  command: Compare Si et al., the species description, the native protein entry and
    the ontology records
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both graphs, seven node occurrences and five edges match the record. The
    page preserves the protein evidence. Only this trait changed in the priority table.
  target_ids:
  - METPO:1000885
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. The 89 label warnings on other records are identical
    to those before the change. The natural example remains Marinobacterium lacunae.
  target_ids:
  - METPO:1000885
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000885
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 161 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000885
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
  - METPO:1000885
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    The updated record retains its score. Both graphs have a node for the same trait.
    The two assertions failed on the same lines for both revisions.
  target_ids:
  - METPO:1000885
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/cell_length_medium.yaml
  locator: Classification of the AK27 measurement and daughter length in K-12
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: The original graph classifies the range reported for Marinobacterium lacunae.
    The second graph follows FtsZ-dependent division to a measured length at birth.
  snapshot_sha256: 2f9d5be9dfca1e96641016b4c0ebce5ac95b2786675c7ab67f40e5a4d13be2b1
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T105350Z-length-of-ak27/review.yaml
  locator: Length of strain AK27
  accessed_at: '2026-12-27T11:37:37Z'
  support: context_only
  summary: The isolate description gives no division schedule. The classification
    remains valid without that information.
  snapshot_sha256: 8b39d0939f54d0c6ca26cde8fce56ae0d406113994a2602f24cef1a023c592c6
- evidence_id: timing
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.04.062
  locator: Si et al., Figure 6 and accompanying interpretation
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: The mothers accumulated FtsZ faster and divided early. Their small daughters
    accumulated the protein more slowly and grew for longer before dividing. The authors
    propose a threshold in the amount of protein at the ring.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: length
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.04.062
  locator: Figures 1 and S6A–B, blue trace and upper vertical scale in S6B, and measurement
    methods
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: The lower ends of the steps at approximately 5.35 and 13.3 hours correspond
    to 2.5 and 2.4 µm. The upper ends correspond to about 4.9 µm. The daughter in
    each case starts inside the medium interval.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: strain
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.04.062
  locator: Strain backgrounds in STAR Methods and the caption to Figure S6
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: The investigators used derivatives of MG1655 for the oscillation experiments.
    The signal in Figure S6 comes from FtsZ fused to mVenus.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: native
  kind: authority
  reference: UniProtKB:P0A9A6
  locator: Entry 163, sequence 1, gene and family cross-references
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: The reviewed K-12 protein is FtsZ at b0095. The native entry links this
    protein to IPR000158 and proteome UP000000625.
  snapshot_sha256: c0f672106873f3388298bb2c32a2dfd8c9d75393280d42a85c8877b93180de1c
- evidence_id: isolate
  kind: primary_source
  reference: DOI:10.1007/s00203-023-03627-4
  locator: Species description, abstract
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: AK27 measures 2 to 3 µm in length. The abstract supports the original example
    without identifying a mechanism for its dimensions.
  snapshot_sha256: 010555510ee6621ba1385369f1ded86d9a72544ff897907eed51b8e8271027fe
- evidence_id: limit
  kind: authority
  reference: METPO:1000885
  locator: METPO, 12 June 2026, lower and upper limits for cell length medium
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: Both limits are inclusive. The reported 2 to 3 µm range of AK27 touches
    both endpoints. Both daughter lengths fall inside the interval.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/cell_length_medium-birth-sources-2026-12-27.json
  locator: Figure S6B measurements, archived sources and excerpt locations
  accessed_at: '2026-12-27T11:37:37Z'
  support: supports
  summary: The comparison uses one tracked lineage. The estimates come from the plotted
    coordinates and the axis ticks. The figure provides no distribution of birth lengths
    for the population.
  snapshot_sha256: 882c93da544f3b548fbfa19b2e6c00872b59981b09baf05839de08554832bcda
assessments:
- assessment_id: identity
  area: identity
  topic: Which dimension did the authors measure?
  outcome: supported
  summary: The authors used length along the long axis through the cell center. Figure
    S6A displays width and division length separately. The units of the blue trace
    in S6B are micrometers.
  target_ids:
  - METPO:1000885
  evidence_ids:
  - limit
  - length
  - record
- assessment_id: timing
  area: graph
  topic: How can division give rise to a medium length?
  outcome: supported
  summary: In medium_cell_length_at_birth, the edge from ftsz to length_cytokinesis
    represents earlier division when FtsZ accumulates faster. In two short cycles
    the rod divided at about 4.9 µm. Division produced a daughter near the middle
    of the interval, represented by k12_medium_birth_length. The last edge classifies
    the observation.
  target_ids:
  - METPO:1000885
  evidence_ids:
  - timing
  - length
  - record
- assessment_id: endpoint
  area: evidence
  topic: Which end of the vertical step gives the newborn length?
  outcome: supported
  summary: I checked the twelve dashed markers against the tick marks. At the two
    selected times the blue line resumes at the lower end, giving about 2.5 and 2.4
    µm. Neither value requires an assumption about equal partition. The preceding
    birth lengths were both above 3 µm.
  target_ids:
  - METPO:1000885
  evidence_ids:
  - length
  - timing
  - inventory
- assessment_id: grounding
  area: grounding
  topic: How does the reporter relate to the protein entry?
  outcome: supported
  summary: The K-12 background and the locus support P0A9A6 as the native protein.
    The FtsZ node uses the family identifier. Its evidence distinguishes the mVenus
    fusion from the indexed sequence.
  target_ids:
  - METPO:1000885
  evidence_ids:
  - strain
  - native
  - record
- assessment_id: scope
  area: scope
  topic: Which organism supplies the natural example?
  outcome: supported
  summary: The AK27 description places the rods in this interval. The K-12 measurements
    explain two individual births and provide no reason to infer the cell cycle stage
    or the cause of the measurements in AK27.
  target_ids:
  - METPO:1000885
  evidence_ids:
  - prior
  - isolate
  - strain
  - record
- assessment_id: threshold
  area: evidence
  topic: Does the cell use the 3 µm boundary to initiate division?
  outcome: unknown
  summary: The study addresses accumulation of FtsZ at the septum. It does not test
    a sensor of absolute rod length at the ontology boundary.
  target_ids:
  - METPO:1000885
  evidence_ids:
  - limit
  - timing
findings: []
actions: []
links:
- research/cell_length_medium-birth-sources-2026-12-27.json
- research/cell_length_medium-birth-research-2026-12-27.md
- history/records/cell_length_medium/2026-12-27T113033Z-codex-cad50b.yaml
- research/cell_length_medium-causal-sources-2026-12-18.json
- research/cell_length_medium-causal-research-2026-12-18.md
- research/cell_length-causal-sources-2026-12-18.json
- reviews/structured/20261218T105350Z-length-of-ak27/review.yaml
limitations:
- The estimates come from one illustrated lineage. They do not establish a distribution
  of birth lengths, the length of the sister cell or a natural range for K-12.
- The study compares FtsZ accumulation and division timing. The METPO bounds describe
  lengths and have no demonstrated regulatory role.
- The archived protein entry identifies native FtsZ. The researchers measured a fluorescent
  fusion. Live database status was outside this local review.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- morphology
- cell-division
```
