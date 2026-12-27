# How short was the daughter at birth?

- Review: 20261227T114843Z-short-daughter-length
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T11:39:09Z
- Finished UTC: 2026-12-27T11:48:43Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The ninth division in Figure S6B left a K-12 daughter about 1.7 µm long. The study links earlier division to faster FtsZ accumulation. The exact time that the growing rod crossed 2 µm remains uncertain. The separate species example comes from Oceanimonas pelagia.

## Scope And Provenance

Verify the length at birth and the interpretation of division timing in the illustrated K-12 lineage.

Selection: The prior classification rests on an isolate description. The archived single-cell traces support an independent mechanism in a defined experimental lineage.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5cfc1ef2af5301f3bc02b8f396dafe03e2348b43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000884 | data/traits/morphology/cell_length_small.yaml | maintained | cell length small |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000884 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000884 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000884 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000884 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000884 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000884 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000884 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000884 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000884 | The UniProt audit reported no findings for 632 uses. |
| ground nodes | passed | True | METPO:1000884 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000884 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000884 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000884 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000884 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000884 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000884 | The discussion index is unchanged. |
| validate history | passed | True | METPO:1000884 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000884 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000884 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000884 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000884 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000884 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000884 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000884 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000884 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000884 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000884 | The validator rejected four incomplete protein examples. Every node in the new graph has a path to the trait. The original graph and all its evidence are unchanged. |
| source check | passed | True | METPO:1000884 | The seven excerpts match the article PDF. In Figure S6B, the ninth of twelve division markers ends well inside the small interval. Both the vector coordinates and a separate rendering support that reading. The reviewed native sequence is from K-12 and the images show a fluorescent reporter. |
| rendered | passed | True | METPO:1000884 | Both graphs, seven node occurrences and five edges match the record. The page preserves the protein evidence. Only this trait changed in the priority table. |
| taxonomy | passed | True | METPO:1000884 | All 970 examples resolve. The 89 label warnings on other records are identical to those before the change. The natural example remains Oceanimonas pelagia. |
| qc | passed | True | METPO:1000884 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000884 | All 163 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000884 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000884 | Both versions give the same 20 recommendations for pH and salinity traits. The updated record retains its score. Both graphs have a node for the same trait. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which dimension did the authors measure?

identity: supported. Targets: METPO:1000884.

The authors used length along the long axis through the cell center. Figure S6A displays width and division length separately. The units of the blue trace in S6B are micrometers.

### What links FtsZ to a short daughter?

graph: supported. Targets: METPO:1000884.

In small_cell_length_at_birth, the edge from ftsz to length_cytokinesis reflects earlier division when FtsZ accumulates faster. The cycle ending near 10.45 hours lasts about 1.05 hours. The next lasts about 2.3 hours. The k12_short_birth_length node records the length between those cycles.

### How robust is the length estimate?

evidence: supported. Targets: METPO:1000884.

I checked all twelve dashed markers against the time and length axes. The ninth ends near 1.7 µm. The full thickness of the line where the solid segment resumes falls between 1.3 and 2 µm in a separate rendering. This checks the figure reading. It gives no estimate of experimental error.

### How does the reporter relate to the protein entry?

grounding: supported. Targets: METPO:1000884.

The K-12 background and the locus support P0A9A6 as the native protein. The FtsZ node uses the family identifier. Its evidence distinguishes the mVenus fusion from the indexed sequence.

### Which organism supplies the natural example?

scope: supported. Targets: METPO:1000884.

The NTOU-MSR1 description gives rod lengths and widths. It supplies no evidence for the phase of the cell cycle at which those lengths were measured. The K-12 time series cannot establish the mechanism in NTOU-MSR1.

### When did the rod leave the small category?

evidence: unknown. Targets: METPO:1000884.

From about 10.7 to 10.95 hours the upper trace passes back and forth across 2 µm. These excursions give no reliable time of exit or proof of repeated shortening. The 2 µm boundary is a classification limit.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/cell_length_small.yaml; Classification of the NTOU-MSR1 measurement and daughter length in K-12 | supports | The original graph classifies the range reported for Oceanimonas pelagia. The second graph follows FtsZ-dependent division to a measured length at birth. |
| prior | reviews/structured/20261218T105340Z-length-of-ntou-msr1/review.yaml; Length of strain NTOU-MSR1 | context_only | The isolate description gives no division schedule. The classification remains valid without that information. |
| timing | DOI:10.1016/j.cub.2019.04.062; Si et al., Figure 6 and accompanying interpretation | supports | The mothers accumulated FtsZ faster and divided early. Their small daughters accumulated the protein more slowly and grew for longer before dividing. The authors propose a threshold in the amount of protein at the ring. |
| length | DOI:10.1016/j.cub.2019.04.062; Figures 1 and S6A–B, ninth drop in the upper trace of S6B, and measurement methods | supports | The next solid segment begins at the foot of the dashed marker near 10.45 hours. Its height on the 0 to 8 µm scale gives about 1.7 µm. The tracked rod reaches about 6 µm just before the next division near 12.75 hours. |
| strain | DOI:10.1016/j.cub.2019.04.062; Strain backgrounds in STAR Methods and the caption to Figure S6 | supports | The investigators used derivatives of MG1655 for the oscillation experiments. The signal in Figure S6 comes from FtsZ fused to mVenus. |
| native | UniProtKB:P0A9A6; Entry 163, sequence 1, gene and family cross-references | supports | The reviewed K-12 protein is FtsZ at b0095. The native entry links this protein to IPR000158 and proteome UP000000625. |
| isolate | DOI:10.1007/s10482-024-01948-y; Species description, abstract | supports | NTOU-MSR1 measures 1.8 to 2.0 µm in length. The abstract supports the original example without identifying a mechanism for its dimensions. |
| limit | METPO:1000884; METPO, 12 June 2026, lower and upper limits for cell length small | supports | The inclusive range is 1.3 to 2 µm. The upper endpoint of the isolate measurement is also the lower limit of the medium range. The illustrated daughter lies inside the small range. |
| inventory | research/cell_length_small-birth-sources-2026-12-27.json; Figure S6B measurements, archived sources and excerpt locations | supports | The comparison uses one tracked lineage. The estimates come from the plotted coordinates and the axis ticks. The figure provides no distribution of birth lengths for the population. |

## Limits And Additional Notes

- The estimates come from one illustrated lineage. They do not establish a distribution of birth lengths, the length of the sister cell or a natural range for K-12.
- The study compares FtsZ accumulation and division timing. The METPO bounds describe lengths and have no demonstrated regulatory role.
- The archived protein entry identifies native FtsZ. The researchers measured a fluorescent fusion. Live database status was outside this local review.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T114843Z-short-daughter-length
kind: record
repository: CultureBotAI/TraitMech
title: How short was the daughter at birth?
started_at: '2026-12-27T11:39:09Z'
finished_at: '2026-12-27T11:48:43Z'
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
summary: The ninth division in Figure S6B left a K-12 daughter about 1.7 µm long.
  The study links earlier division to faster FtsZ accumulation. The exact time that
  the growing rod crossed 2 µm remains uncertain. The separate species example comes
  from Oceanimonas pelagia.
scope:
  description: Verify the length at birth and the interpretation of division timing
    in the illustrated K-12 lineage.
  selection: The prior classification rests on an isolate description. The archived
    single-cell traces support an independent mechanism in a defined experimental
    lineage.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000884
  exclusions:
  - target: Natural size range of K-12 and division control in Oceanimonas pelagia
    reason: The time series shows experimental K-12 derivatives. The natural isolate
      description supplies dimensions alone.
source:
  git_revision: 5cfc1ef2af5301f3bc02b8f396dafe03e2348b43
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
    sha256: fe31a90bb8d0c0c7ba8851fde505647d8580effc2c6c0e7ed73d42ecc26314ba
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
    sha256: dd87802c1419e4fd3ed88f4545b85a5a0124768f16b834f05335f49f7fd9464c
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
    role: context
  - path: data/traits/morphology/cell_length_small.yaml
    sha256: be4cd182423a4a52b4424533a73f8a125f5a30e46982088e9b22f7db664e674b
    role: target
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
  - path: history/records/cell_length_small/2026-09-04T054000Z-codex-b8e2dd.yaml
    sha256: 893fd65f7e30e80dda8c39a70d459098c5ddf1cf1c2c00a0e0b28bd3822cd3e4
    role: context
  - path: history/records/cell_length_small/2026-12-18T100456Z-codex-102f2f.yaml
    sha256: 1e2c2e12f0e437277b85d12ce0b4d3c61f9e3cc5352e36281e644b8fe1e0e7c8
    role: context
  - path: history/records/cell_length_small/2026-12-27T114112Z-codex-7e1ce1.yaml
    sha256: 2817493aee833c6546e1ab1eea8f410bb9b013c0514e956c7685fca4efc6499b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: b8ca72ed11ee545829b1280840b145af41d82804b090e5146169d88ee00842bd
    role: context
  - path: pages/category/ecology.html
    sha256: 3961f88727e5c554dac5aebb14c4c7b97b9482ce148d4e12f62aa37f46b7ebab
    role: context
  - path: pages/category/environment.html
    sha256: 7e2bf38daaf17f6162246b5612d0187810ca39ccee73a29e94f82b31ccdcda48
    role: context
  - path: pages/category/genomics.html
    sha256: 8e9e6a9523be06c9eabfe2762c230d05bb6309cda59fdb2954cdb2be856e173a
    role: context
  - path: pages/category/metabolism.html
    sha256: 2ad7e14ce3f0e61d556f267d8afec5ff7b489f432f0cbc9a498c071b742a33ca
    role: context
  - path: pages/category/morphology.html
    sha256: 1fd71b60a38a256d357da63d258d16f1d6173374e09472d64e05f3809a41f718
    role: context
  - path: pages/category/observation.html
    sha256: 45486cf1544f9e3b6e50dbfb088ea3567b2e174c888b9cfd4d6864a144077ea5
    role: context
  - path: pages/category/other.html
    sha256: c41f1f8f6c3bbbcdff161f9ad51c6f72a0d2d5375d632e500421954b1cbe43e4
    role: context
  - path: pages/category/physiology.html
    sha256: 9eb417f0d20ac01f349d91dc749b1de8fc7e0c55889075d6c3f389c4985b2e0d
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f7d9c4d1d401b610f92b5cdf32db94a214d34e52fad49c88e9cb12f20a1e17bc
    role: context
  - path: pages/category/upper.html
    sha256: 18e736b3773955b504bef8906ba4c3e6156e3dab9865b04663a98fb50b4c2a91
    role: context
  - path: pages/data/traits.json
    sha256: 1d81a9b0db37a017996044beb48843d76a27de1d447d38430760cc3cf6783feb
    role: context
  - path: pages/graph.html
    sha256: 1026e4b06fd6c2296f3f0512debd3d625ceee77a9f63d4601ada403e191b33b0
    role: context
  - path: pages/index.html
    sha256: cf487454e989e5938083a851949811e1ccc73b525e2916b4674c540d9f4cb84d
    role: context
  - path: pages/map.html
    sha256: 921fb6feed8192568269edbb4f7d0f29eec135353443e7f1e6aa43e6cb66d67d
    role: context
  - path: pages/sequence-map.html
    sha256: 9a30e98812572351c5dbadb9af82dff44a5e3493d959b4d28976fc41cb1544d6
    role: context
  - path: pages/traits/morphology/cell_length_small.html
    sha256: 25599ea9f4e69ffcc2a4de9313b7102debcd8284f10026e40bfe47b843582a95
    role: context
  - path: pages/umap.html
    sha256: 806e15745897a04f6bc18944ee482d32d1f11c83fba22fdb0d1eaa64a49f2049
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4bb0641d3fbdeec47bda9a3840426a40e56b956a78e40c047047df5bca88726b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c8ffe01897d25c3c068721cd176efdcf73d68703a5211580065dd4a93e4a5279
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ff6a1538d8a3a3089d4ee8a48b236ac26d3bac3e5634810f3170faf78e655c02
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 83329514a55ac42335721f14c6ca9a641109e5a067a2398f3b2dfef479af3ee6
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
    sha256: dfe6b381d3f68776dbd50ad482de6fac67fb7ebf862d146e6a8c3beff83577ef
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
  - path: research/cell_length_small-birth-research-2026-12-27.md
    sha256: bce7c0ec413f5594fbf8c35863ea2c13b056df5ccb00a5c69701b7264f24c77d
    role: context
  - path: research/cell_length_small-birth-sources-2026-12-27.json
    sha256: 3cb6817d4dfc1021984d29907c0d61c35dfd0c28e25336ef3a3fa843555fc237
    role: context
  - path: research/cell_length_small-causal-research-2026-12-18.md
    sha256: 9c532dd8c59c28eeee844dfe04850f30da8cc139033c666e38d8d5fce05d8588
    role: context
  - path: research/cell_length_small-causal-sources-2026-12-18.json
    sha256: 262786a3df08c649ba275e4e55b08b922d898e0254b208a0c77bf4658b845cb1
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
  - path: reviews/structured/20261218T105340Z-length-of-ntou-msr1/review.md
    sha256: 678b0b50d8ac28265df1243b2652a0e3dd7f0fd1984e67e1ae3044b2989ca49a
    role: context
  - path: reviews/structured/20261218T105340Z-length-of-ntou-msr1/review.yaml
    sha256: 9f466c9c8fb194c8c77e4a2915f1b49f19e6ba909c2f19c4320736c109b0c510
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
  target_id: METPO:1000884
  path: data/traits/morphology/cell_length_small.yaml
  label: cell length small
  ownership_note: Check the length of the daughter near hour 10.45 against both axes
    of the published K-12 lineage. Resolve the duration of the following cycle and
    keep the observations in Oceanimonas separate.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 632 uses.
  target_ids:
  - METPO:1000884
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index is unchanged.
  target_ids:
  - METPO:1000884
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000884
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
  - METPO:1000884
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
  - METPO:1000884
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000884
  command: just validate data/traits/morphology/cell_length_small.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000884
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
  - METPO:1000884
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
  - METPO:1000884
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000884
  command: just validate-strict data/traits/morphology/cell_length_small.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000884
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
  - METPO:1000884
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
  - METPO:1000884
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The seven excerpts match the article PDF. In Figure S6B, the ninth of twelve
    division markers ends well inside the small interval. Both the vector coordinates
    and a separate rendering support that reading. The reviewed native sequence is
    from K-12 and the images show a fluorescent reporter.
  target_ids:
  - METPO:1000884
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
  - METPO:1000884
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. The 89 label warnings on other records are identical
    to those before the change. The natural example remains Oceanimonas pelagia.
  target_ids:
  - METPO:1000884
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000884
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 163 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000884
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
  - METPO:1000884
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
  - METPO:1000884
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/cell_length_small.yaml
  locator: Classification of the NTOU-MSR1 measurement and daughter length in K-12
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The original graph classifies the range reported for Oceanimonas pelagia.
    The second graph follows FtsZ-dependent division to a measured length at birth.
  snapshot_sha256: be4cd182423a4a52b4424533a73f8a125f5a30e46982088e9b22f7db664e674b
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T105340Z-length-of-ntou-msr1/review.yaml
  locator: Length of strain NTOU-MSR1
  accessed_at: '2026-12-27T11:48:43Z'
  support: context_only
  summary: The isolate description gives no division schedule. The classification
    remains valid without that information.
  snapshot_sha256: 9f466c9c8fb194c8c77e4a2915f1b49f19e6ba909c2f19c4320736c109b0c510
- evidence_id: timing
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.04.062
  locator: Si et al., Figure 6 and accompanying interpretation
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The mothers accumulated FtsZ faster and divided early. Their small daughters
    accumulated the protein more slowly and grew for longer before dividing. The authors
    propose a threshold in the amount of protein at the ring.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: length
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.04.062
  locator: Figures 1 and S6A–B, ninth drop in the upper trace of S6B, and measurement
    methods
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The next solid segment begins at the foot of the dashed marker near 10.45
    hours. Its height on the 0 to 8 µm scale gives about 1.7 µm. The tracked rod reaches
    about 6 µm just before the next division near 12.75 hours.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: strain
  kind: primary_source
  reference: DOI:10.1016/j.cub.2019.04.062
  locator: Strain backgrounds in STAR Methods and the caption to Figure S6
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The investigators used derivatives of MG1655 for the oscillation experiments.
    The signal in Figure S6 comes from FtsZ fused to mVenus.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: native
  kind: authority
  reference: UniProtKB:P0A9A6
  locator: Entry 163, sequence 1, gene and family cross-references
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The reviewed K-12 protein is FtsZ at b0095. The native entry links this
    protein to IPR000158 and proteome UP000000625.
  snapshot_sha256: c0f672106873f3388298bb2c32a2dfd8c9d75393280d42a85c8877b93180de1c
- evidence_id: isolate
  kind: primary_source
  reference: DOI:10.1007/s10482-024-01948-y
  locator: Species description, abstract
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: NTOU-MSR1 measures 1.8 to 2.0 µm in length. The abstract supports the original
    example without identifying a mechanism for its dimensions.
  snapshot_sha256: 691c3b00039309915b1a860cd6be9715233f909954e3ab558dc033cfbbac466f
- evidence_id: limit
  kind: authority
  reference: METPO:1000884
  locator: METPO, 12 June 2026, lower and upper limits for cell length small
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The inclusive range is 1.3 to 2 µm. The upper endpoint of the isolate measurement
    is also the lower limit of the medium range. The illustrated daughter lies inside
    the small range.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/cell_length_small-birth-sources-2026-12-27.json
  locator: Figure S6B measurements, archived sources and excerpt locations
  accessed_at: '2026-12-27T11:48:43Z'
  support: supports
  summary: The comparison uses one tracked lineage. The estimates come from the plotted
    coordinates and the axis ticks. The figure provides no distribution of birth lengths
    for the population.
  snapshot_sha256: 3cb6817d4dfc1021984d29907c0d61c35dfd0c28e25336ef3a3fa843555fc237
assessments:
- assessment_id: identity
  area: identity
  topic: Which dimension did the authors measure?
  outcome: supported
  summary: The authors used length along the long axis through the cell center. Figure
    S6A displays width and division length separately. The units of the blue trace
    in S6B are micrometers.
  target_ids:
  - METPO:1000884
  evidence_ids:
  - limit
  - length
  - record
- assessment_id: timing
  area: graph
  topic: What links FtsZ to a short daughter?
  outcome: supported
  summary: In small_cell_length_at_birth, the edge from ftsz to length_cytokinesis
    reflects earlier division when FtsZ accumulates faster. The cycle ending near
    10.45 hours lasts about 1.05 hours. The next lasts about 2.3 hours. The k12_short_birth_length
    node records the length between those cycles.
  target_ids:
  - METPO:1000884
  evidence_ids:
  - timing
  - length
  - record
- assessment_id: endpoint
  area: evidence
  topic: How robust is the length estimate?
  outcome: supported
  summary: I checked all twelve dashed markers against the time and length axes. The
    ninth ends near 1.7 µm. The full thickness of the line where the solid segment
    resumes falls between 1.3 and 2 µm in a separate rendering. This checks the figure
    reading. It gives no estimate of experimental error.
  target_ids:
  - METPO:1000884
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
  - METPO:1000884
  evidence_ids:
  - strain
  - native
  - record
- assessment_id: scope
  area: scope
  topic: Which organism supplies the natural example?
  outcome: supported
  summary: The NTOU-MSR1 description gives rod lengths and widths. It supplies no
    evidence for the phase of the cell cycle at which those lengths were measured.
    The K-12 time series cannot establish the mechanism in NTOU-MSR1.
  target_ids:
  - METPO:1000884
  evidence_ids:
  - prior
  - isolate
  - strain
  - record
- assessment_id: threshold
  area: evidence
  topic: When did the rod leave the small category?
  outcome: unknown
  summary: From about 10.7 to 10.95 hours the upper trace passes back and forth across
    2 µm. These excursions give no reliable time of exit or proof of repeated shortening.
    The 2 µm boundary is a classification limit.
  target_ids:
  - METPO:1000884
  evidence_ids:
  - limit
  - length
  - inventory
findings: []
actions: []
links:
- research/cell_length_small-birth-sources-2026-12-27.json
- research/cell_length_small-birth-research-2026-12-27.md
- history/records/cell_length_small/2026-12-27T114112Z-codex-7e1ce1.yaml
- research/cell_length_small-causal-sources-2026-12-18.json
- research/cell_length_small-causal-research-2026-12-18.md
- research/cell_length-causal-sources-2026-12-18.json
- reviews/structured/20261218T105340Z-length-of-ntou-msr1/review.yaml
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
