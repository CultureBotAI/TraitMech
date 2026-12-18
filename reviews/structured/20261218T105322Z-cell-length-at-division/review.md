# How division timing affects cell length

- Review: 20261218T105322Z-cell-length-at-division
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T10:59:36Z
- Finished UTC: 2026-12-18T10:53:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Length is the longer dimension in a planar view. In Escherichia coli, changing the amount of FtsZ altered the length of rods in a way that depended on growth conditions.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e5e17b2f4b10f885d0a0052d23feb588e0bb683f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000881 | data/traits/morphology/cell_length.yaml | maintained | cell length |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000881 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000881 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000881 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000881 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000881 | The source check verified the ontology, 6 retained files and 12 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000881 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000881 | The live reference check passed for UniProtKB:P0A9A6. |
| live-abstract-attempt-1 | passed | False | METPO:1000881 | 4 verified in abstracts, 7 absent from abstracts. The indexed abstracts establish article identity and the result on mean extension. The original papers and the supplement provide the strain, ring observations, axis units and growth-rate comparison. |

## Scientific And Domain Assessments

### What the length refers to

identity: supported. Targets: METPO:1000881.

The definition concerns the longer planar dimension. Supplementary Figure S4A reports division length in micrometers separately from width and the measure at replication initiation. The prior definition reference addresses resetting of a cyanobacterial clock.

### How much the cell elongates

graph: supported. Targets: METPO:1000881.

The relation to birth length holds for a mean measured over cells. Treating every increment as fixed would overstate the result.

### The identity of the reporter and the protein

grounding: supported. Targets: METPO:1000881.

The oscillation experiments used MG1655 derivatives. P0A9A6 represents the native FtsZ of K-12. The family node denotes the protein. The graph represents accumulation at the ring as a process.

### Which observations support a threshold

graph: supported. Targets: METPO:1000881.

Constriction coincided with high fluorescence at the ring. This timing supports a model in which accumulation helps determine the onset of constriction. The data allow other limitations on division.

### When length changes

graph: supported. Targets: METPO:1000881.

The independent comparison reports shorter cells and a temporary reduction in the birth-to-division interval at moderately fast growth. The length response plateaued. In the slow-growth comparison the authors found no significant change in length or timing.

### Source coverage and record history

provenance: supported. Targets: METPO:1000881.

All 12 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 6 external files. External file counts are 5 awaiting receipt verification, 1 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.cell.2014.11.022; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, study organisms and relation of the increment to birth length | supports | Single-cell observations and modeling relate birth length to the amount of growth before the next division in E. coli and C. crescentus. |
| source-2 | doi:10.1016/j.cub.2014.07.022; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, circadian entrainment | context_only | The article asks how energy storage influences resetting of a cyanobacterial clock. The indexed abstract does not contain the former excerpt about cell size. |
| source-3 | doi:10.1016/j.cub.2019.04.062; https://jun.ucsd.edu/files/publications/Si_and_Le_Treut_CurrBiol_2019.pdf — Figure 4, PDF page 6 | supports | Time-dependent changes in FtsZ altered size at division and the dependence of added size on birth size. The size at replication initiation remained comparatively stable. |
| source-4 | doi:10.1038/s41467-024-54242-w; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11569214/fullTextXML — Results, Figure 1e–f and Supplementary Figure 3 | supports | At moderately fast growth, increased FtsZ was followed by about eight percent shorter cells and a temporary reduction in the birth-to-division interval. The authors report no significant change in cell length or timing in the slow-growth comparison. |
| source-5 | source:uniprot:P0A9A6-json; https://rest.uniprot.org/uniprotkb/P0A9A6.json — Accession, gene and organism | context_only | Reviewed P0A9A6 identifies the product of ftsZ at b0095 in Escherichia coli K-12, taxon 83333, proteome UP000000625. |
| source-6 | doi:10.1016/j.cub.2019.04.062; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, size model | context_only | Si and colleagues discuss the volume added between divisions and propose a threshold coupled to balanced production. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000881, METPO:1000883, METPO:1000884, METPO:1000885, METPO:1000886 | supports | The longer dimension defines cell length. Four subclasses specify lengths in micrometers. The formal numeric restrictions overlap at the endpoints. The code for the large category uses a strict lower limit. |

## Limits And Additional Notes

- A mean growth increment allows variation among individual cells.
- The time of peak fluorescence is compatible with a threshold. A competing limitation could also influence when a cell divides.
- The comparison at slow growth showed no significant change in length or timing.
- The K-12 entry identifies native FtsZ. Tagged reporters and derivatives have their own genotypes.
- The biological example does not explain the cutoffs used to classify lengths.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T105322Z-cell-length-at-division
kind: record
repository: culturebotai/TraitMech
title: How division timing affects cell length
started_at: '2026-12-17T10:59:36Z'
finished_at: '2026-12-18T10:53:22Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Length is the longer dimension in a planar view. In Escherichia coli, changing
  the amount of FtsZ altered the length of rods in a way that depended on growth conditions.
source:
  git_revision: e5e17b2f4b10f885d0a0052d23feb588e0bb683f
  state: git_commit
  inputs:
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
    sha256: 6d2dd552bddb1256d67803e0650b1d8698c33d51a1ddb4bd051746c45343721c
    role: context
  - path: app/dashboard/priority.json
    sha256: b9ed562feda01a6e1accf17ff4a151888a35c48d9ac40e653e5dfbdb47204aaf
    role: context
  - path: app/discussions/data.js
    sha256: b80bccf80f55fc13e66cafccdf965572c3128df2add95093adc68bb781f26024
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/cell_length.yaml
    sha256: e51db126fdb6621ebaf35046028a45d3e7567f55c72977202616f84b2cc7c30e
    role: target
  - path: data/traits/morphology/cell_length_large.yaml
    sha256: af9002ca610734f37288791bf685e1e05ca797a06085f311a45a161408cc98bd
    role: context
  - path: data/traits/morphology/cell_length_medium.yaml
    sha256: 08803f9a391970a574678ec17a5820d623672d365ff7120ea899ad9512f91c46
    role: context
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
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/cell_length/2026-12-18T100448Z-codex-e8e2d9.yaml
    sha256: 34aed45b46bf0615b18f713be1da66775ae5f15214fb38013aa3ded4417f2b14
    role: context
  - path: history/records/cell_length_large/2026-09-04T003108Z-claude-code-a012b9.yaml
    sha256: 4e278a38d3e0c43ee37aecba35f9e3b06826424f465ba11d40ae091545697b6c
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
    sha256: 05303a9cd44bedc369294da45059fedfcefa6435e498e144c1a9c3173189569d
    role: context
  - path: pages/category/physiology.html
    sha256: c0ba7d80c4917a1f0f8ad0b48aace54a546cda55757b08628fb9ccba1c00ceeb
    role: context
  - path: pages/data/traits.json
    sha256: c508aa7f8527dc43781ee0313e4e5e72d81437507b777457838e363a90081094
    role: context
  - path: pages/traits/morphology/cell_length.html
    sha256: df65de88c4d40cce91df83a3c8585cb686259d5b5bcef589bea06fbb3ad6516f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: bc6af9b840b143a9009d8ac09542c914837ff409c8920ab7b18443ed62d98d39
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4c59d825fb2176479136d2e8224816b87c6b2b11477efc4eaed062ab792c8c9f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a1975286b1297a7bc08a7df4fbf1f752687bb05bcef14cab6ed3fae5de61510f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3503eef3cc29dea6b2412ac6d8b83f1566bf8c4de3dae3a92a3990e1923869d5
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8e7d07ca7a2462386152f66d59e9d6fb4f21a98e6b0dbbf4617d517fbb1743dd
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: fb99a258630e71817da0556a4e444fbcebe7da1f347a14f1ecca99a6d7734202
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: e42df83ee7347b365486ca3e32e69dad1e095d7241d8fda5a11383cb62523c66
    role: context
  - path: research/cell_length-causal-research-2026-12-18.md
    sha256: be0c1cf2d67542a1efac9b1addf794a51fc8a5d022f068bfecbf58e17de71089
    role: context
  - path: research/cell_length-causal-sources-2026-12-18.json
    sha256: 20502d360152a546433c28e1d78476454c83dd45029d45f342e12b06e2de80b2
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
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_cellular_contraction_trait.py
    sha256: e924e40ae9145b59f7e6ec4a43c337ff64cf118c0b6f621abb83c4ceb98be5ee
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/backfill_canonical_examples_444.py
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: 8ccc8714dc1480677ecedb4dcd2ffc84f66049209fd2d9829082bb48d5db2408
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/cell_length.yaml
  target_id: METPO:1000881
  label: cell length
  ownership_note: Check the dimension reported at birth and division against the growth
    comparisons. Separate the observed length increment from any molecular model.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000881
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The former definition source concerns circadian entrainment in cyanobacteria.
      The previous description of a fixed increment omitted averaging. The spatial
      choice of a division site is distinct from the timing and length measurements
      used here.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000881
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000881
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000881
  command: uv run --offline python .temp/causal-20261210/inspect_lengths_final_v1.py
    lengths v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000881
  command: uv run --offline python .temp/causal-20261210/verify_lengths_products_v1.py
    lengths v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 6 retained files and 12 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000881
  command: uv run --offline python .temp/causal-20261210/verify_lengths_dimensions_sources_v75.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - METPO:1000881
  command: uv run --offline python .temp/causal-20261210/check_lengths_candidates_v75.py
    lengths check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P0A9A6.
  target_ids:
  - METPO:1000881
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/lenbase-canary --out .temp/causal-20261210/lenbase-canary-uniprot.tsv
    --accession P0A9A6
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 4 verified in abstracts, 7 absent from abstracts. The indexed abstracts
    establish article identity and the result on mean extension. The original papers
    and the supplement provide the strain, ring observations, axis units and growth-rate
    comparison.
  target_ids:
  - METPO:1000881
  command: just verify-snippets --record .temp/causal-20261210/lenbase-record-draft.yaml
    --out .temp/causal-20261210/lenbase-live-snippets.tsv --delay 19
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.cell.2014.11.022
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, study
    organisms and relation of the increment to birth length
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: supports
  summary: Single-cell observations and modeling relate birth length to the amount
    of growth before the next division in E. coli and C. crescentus.
  snapshot_sha256: 0637ae354482c71b756f27bfd5e309eb115cc89541a32f1d056ce296a5bee65a
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/j.cub.2014.07.022
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, circadian
    entrainment
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: context_only
  summary: The article asks how energy storage influences resetting of a cyanobacterial
    clock. The indexed abstract does not contain the former excerpt about cell size.
  snapshot_sha256: 8d9b12b9fb1d88aaf4b1909d16ed5979c851b5b347cc2eb45f49f0c8cef9039c
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.cub.2019.04.062
  locator: https://jun.ucsd.edu/files/publications/Si_and_Le_Treut_CurrBiol_2019.pdf
    — Figure 4, PDF page 6
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: supports
  summary: Time-dependent changes in FtsZ altered size at division and the dependence
    of added size on birth size. The size at replication initiation remained comparatively
    stable.
  snapshot_sha256: 5fb93cea99567b9d5d20b640d767db3f35ff4762336006a8d94f7d0ac0049135
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/s41467-024-54242-w
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11569214/fullTextXML
    — Results, Figure 1e–f and Supplementary Figure 3
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: supports
  summary: At moderately fast growth, increased FtsZ was followed by about eight percent
    shorter cells and a temporary reduction in the birth-to-division interval. The
    authors report no significant change in cell length or timing in the slow-growth
    comparison.
  snapshot_sha256: 253f56b9ef94004b7e17fbed37e0c5975d23324cb4365f20cd6dabc2d662ebda
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P0A9A6-json
  locator: https://rest.uniprot.org/uniprotkb/P0A9A6.json — Accession, gene and organism
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: context_only
  summary: Reviewed P0A9A6 identifies the product of ftsZ at b0095 in Escherichia
    coli K-12, taxon 83333, proteome UP000000625.
  snapshot_sha256: c0f672106873f3388298bb2c32a2dfd8c9d75393280d42a85c8877b93180de1c
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1016/j.cub.2019.04.062
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, size
    model
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: context_only
  summary: Si and colleagues discuss the volume added between divisions and propose
    a threshold coupled to balanced production.
  snapshot_sha256: e11d5671aaccff33d623bd2de7ae41f08d43bd7bb0152082c11b89a2d4f2eab4
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000881, METPO:1000883, METPO:1000884, METPO:1000885,
    METPO:1000886
  accessed_at: '2026-12-18T10:02:57.396027Z'
  support: supports
  summary: The longer dimension defines cell length. Four subclasses specify lengths
    in micrometers. The formal numeric restrictions overlap at the endpoints. The
    code for the large category uses a strict lower limit.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: dimension
  area: identity
  topic: What the length refers to
  outcome: supported
  summary: The definition concerns the longer planar dimension. Supplementary Figure
    S4A reports division length in micrometers separately from width and the measure
    at replication initiation. The prior definition reference addresses resetting
    of a cyanobacterial clock.
  target_ids:
  - METPO:1000881
  evidence_ids:
  - source-2
  - source-3
  - release-metpo
- assessment_id: increment
  area: graph
  topic: How much the cell elongates
  outcome: supported
  summary: The relation to birth length holds for a mean measured over cells. Treating
    every increment as fixed would overstate the result.
  target_ids:
  - METPO:1000881
  evidence_ids:
  - source-1
  - source-3
  - release-metpo
- assessment_id: protein
  area: grounding
  topic: The identity of the reporter and the protein
  outcome: supported
  summary: The oscillation experiments used MG1655 derivatives. P0A9A6 represents
    the native FtsZ of K-12. The family node denotes the protein. The graph represents
    accumulation at the ring as a process.
  target_ids:
  - METPO:1000881
  evidence_ids:
  - source-5
  - source-3
  - release-metpo
- assessment_id: timing
  area: graph
  topic: Which observations support a threshold
  outcome: supported
  summary: Constriction coincided with high fluorescence at the ring. This timing
    supports a model in which accumulation helps determine the onset of constriction.
    The data allow other limitations on division.
  target_ids:
  - METPO:1000881
  evidence_ids:
  - source-3
  - source-6
  - source-4
  - release-metpo
- assessment_id: conditions
  area: graph
  topic: When length changes
  outcome: supported
  summary: The independent comparison reports shorter cells and a temporary reduction
    in the birth-to-division interval at moderately fast growth. The length response
    plateaued. In the slow-growth comparison the authors found no significant change
    in length or timing.
  target_ids:
  - METPO:1000881
  evidence_ids:
  - source-4
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 12 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 6 external files. External file counts are 5 awaiting
    receipt verification, 1 locally imported with publication pending. Each record
    has its own event history and a linked source revision. The check compared generated
    pages and search entries with the written records.
  target_ids:
  - METPO:1000881
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - release-metpo
findings: []
actions: []
links:
- research/cell_length-causal-sources-2026-12-18.json
- research/cell_length-causal-research-2026-12-18.md
- history/records/cell_length/2026-12-18T100448Z-codex-e8e2d9.yaml
limitations:
- A mean growth increment allows variation among individual cells.
- The time of peak fluorescence is compatible with a threshold. A competing limitation
  could also influence when a cell divides.
- The comparison at slow growth showed no significant change in length or timing.
- The K-12 entry identifies native FtsZ. Tagged reporters and derivatives have their
  own genotypes.
- The biological example does not explain the cutoffs used to classify lengths.
tags:
- microbiology
- microbial-physiology
- cell_length
- primary-evidence
```
