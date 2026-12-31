# How a square cell can look irregular

- Review: 20261217T122424Z-square-cells-and-folded-corners
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T01:17:04Z
- Finished UTC: 2026-12-17T12:24:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Phase contrast and atomic force microscopy show a flat square or rectangular cell whose projected outline changes when an edge folds. An independent fluorescence study also documents variation in shape.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0572c3add6736c1f1f01ca76dc4195cff2736266.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000694 | data/traits/morphology/square_shaped.yaml | maintained | square shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000694 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000694 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000694 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000694 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000694 | The source check verified 7 retained files and 7 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000694 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | failed | False | METPO:1000694 | 7 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000694 | 7 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000694 | 7 unresolved. The comparison between isolates is in the indexed abstract. The fold, variations in outline and extracellular localization are detailed in the articles, figures and captions. The live abstract service returned HTTP 503 across 3 attempts. The final check left 3 references unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### Which description supports the shape

identity: supported. Targets: METPO:1000694.

The taxonomic account covers C23T and HBSQ001. The latter was used in the surface study. The previous definition source describes a bacterium with oval rods and the other previous source deals with inflammasomes.

### How to interpret the fold

graph: supported. Targets: METPO:1000694.

The optical image shows an oblique edge. The dashed line in the amplitude image in Figure 2a indicates a fold. The magnified views in panels c and d show localized detail at different scales. They cannot establish the origin of the angles.

### Why the cause of corners remains open

graph: supported. Targets: METPO:1000694.

The isolates differ in the complexity of their surface layers. The authors of the fluorescence study detect loose extracellular association of halomucin. Its distribution cannot establish that it specifies a square. The fluorescence images also show a rectangle and other irregularities.

### Source coverage and record history

provenance: supported. Targets: METPO:1000694.

All 7 excerpt occurrences matched the retained sources. The manifest covers 7 files, with 4 awaiting receipt verification, 3 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pone.0018653; https://journals.plos.org/plosone/article — Optical imaging and Figure 1 | supports | The same thin sheet can appear irregular when an edge folds. The paper describes both square and rectangular cells. |
| source-2 | doi:10.1099/ijs.0.64690-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Species and strain description | supports | The taxonomic report identifies C23T and HBSQ001 as square. C23T represents the type strain. HBSQ001 is the isolate used for the independent surface images. |
| source-3 | doi:10.1146/annurev-cellbio-101011-155745; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title, DOI and abstract | context_only | This DOI identifies a review of inflammasomes. Its abstract concerns immune signaling. The record does not substantiate the statement about polar cell wall growth or a bacterial width category. |
| source-4 | doi:10.1099/ijs.0.65431-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Bibliographic identity | context_only | The publication describes Sulfurihydrogenibium rodmanii from terrestrial hot springs. Its title and identifiers do not match the Haloquadratum species description. |
| source-5 | doi:10.3389/fmicb.2015.00249; https://pmc-oa-opendata.s3.amazonaws.com/PMC4378361.1/PMC4378361.1.xml — Figure 3 | supports | The authors report a predominantly square population and also a rectangular cell. They consider elongation before division as one possible explanation. Other irregular outlines are present. |
| source-6 | source:plos:journal.pone.0018653.g001-medium; https://journals.plos.org/plosone/article/figure/image — Phase contrast image | context_only | One side is long and nearly straight. Opposite it, the outline runs obliquely across the image. Bright spots lie within the outline. The scale bar sits at lower left. |
| source-7 | source:plos:journal.pone.0018653.g002-medium; https://journals.plos.org/plosone/article/figure/image — Panels a and b | context_only | The first panel marks the edge of a raised region with a dashed line. The caption identifies a folded upper right corner. Two boxes in the phase image locate the areas enlarged below. |

## Limits And Additional Notes

- The outline in a projection does not establish the number of corners in an unfolded cell.
- The fluorescence study cannot identify the cause of every irregularity. The authors consider elongation as a possible explanation for a rectangle.
- Neither the difference in surface layer complexity nor the location of halomucin explains how corners form.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T122424Z-square-cells-and-folded-corners
kind: record
repository: culturebotai/TraitMech
title: How a square cell can look irregular
started_at: '2026-12-17T01:17:04Z'
finished_at: '2026-12-17T12:24:24Z'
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
summary: Phase contrast and atomic force microscopy show a flat square or rectangular
  cell whose projected outline changes when an edge folds. An independent fluorescence
  study also documents variation in shape.
source:
  git_revision: 0572c3add6736c1f1f01ca76dc4195cff2736266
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
    sha256: e692990ff0b8b4cc583af30adc18ad104433f8584c292026540060c1b2fd0b53
    role: context
  - path: app/dashboard/priority.json
    sha256: 4eebec70822a1c6e0b196a78e9d4a9dc0c7425ca38bad3313c71e810a70d0e73
    role: context
  - path: app/discussions/data.js
    sha256: 0a60357cf457212c00f69da4e82d52622c18b0ad3af0fe2d9bd5cda891151dcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/disc_shaped.yaml
    sha256: 1ac248b3a79cb2d52c89794e7daf8154c80a7eaa028f1fe4d1283c06375d5ec4
    role: context
  - path: data/traits/morphology/square_shaped.yaml
    sha256: 259f4c01004484c84ae2b13f22cca2517a4cae83e1c8e51229815c0e7e384c25
    role: target
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b69e05a49828df0d98d40a32268705aecf0534954683c82f9ee55c59243058f7
    role: context
  - path: data/traits/morphology/triangular_shaped.yaml
    sha256: 4640f6cdb0d1bc27ba10290164e215dcbcad735321ff979be4256dd58cc0d4cf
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
  - path: history/records/square_shaped/2026-12-17T111106Z-codex-16c260.yaml
    sha256: a685a07a8c3f7dbca05d411a66eea574b6408a03e3e81dcf1f3046a17a6c3b4b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: c2ebca7bd24a34972a4a4a8a16576378490f883780111e6b33e28544ffe7729e
    role: context
  - path: pages/category/physiology.html
    sha256: 0aa4023fdf3cf3dde1ee050766c454afd54487d42e291c7273a402eabeb9c269
    role: context
  - path: pages/data/traits.json
    sha256: 32e05487a5967b70e35ec7503a2f1ffe1235cc674d610419a41c48c9fe9ad70f
    role: context
  - path: pages/traits/morphology/square_shaped.html
    sha256: 845568e29ae30e70f4afebd77b40169f372e81a70d26a402524c66a1935dcdc3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4213fdc4bb9b24b9a6e1cdf7233e22bb05df3e63db5dbb5712220e1a8ea97c86
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4cab1ad06d298e40252098e5671ccb988101cb896bc4ade36628eeb3b7ef2523
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 25cf72d09f2a768c054c2ee127fb5576930b66cba735361cbaca241354d35a94
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b81ab722b505279ea6f7f60f9b694c327ad2521ff1e6f0124e1634b0ae53f4b3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b438ec391d7adeb37ed1ab0528e6ec0fd0372637e961177d9b647b69d24db7d2
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 116612a0bdbae54fc145edd6eaeb8a45c4694834c36a84283c89b50be233b239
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
    sha256: dfed853dc3397a9c53613ecf89c7d4e9bb4f2b4d9e9c36e03c746c79dbc09190
    role: context
  - path: research/square_shaped-causal-research-2026-12-17.md
    sha256: 8608f88d1842f9369b062edbadd40bae275f7edd7742df6854d4e61833d29132
    role: context
  - path: research/square_shaped-causal-sources-2026-12-17.json
    sha256: b8296bef1354914827b23b6ea80d5d497a6e246c57a5c85f06934c378bd0e3b3
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_large-deep-research-falcon.md
    sha256: 30ad7f8aaf774c5c5695966da270a79deab1cf18a7cdd57c75cf195444b97744
    role: context
  - path: research/traits/morphology/cell_width_medium-deep-research-falcon.md
    sha256: e448b3c7b036d10353825d73e59478db816bac9d4cefd6850dc022419003f06c
    role: context
  - path: research/traits/morphology/cell_width_small-deep-research-falcon.md
    sha256: 42b0011b954ec79a7f08453ad97cd1cf8754c96a682eb1902b1ef97bd2cbcace
    role: context
  - path: research/traits/morphology/disc_shaped-deep-research-falcon.md
    sha256: aed74fd4a52bab7789766ffa58dca7754674b43e56f84317eea5d32f284a7b8b
    role: context
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/spindle_shaped-deep-research-falcon.md
    sha256: fa6c14fd2fbc14bfbc763c6f5255d0cde588f54930c9b39cab06235f4fa0bdb8
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/tailed_shaped-deep-research-falcon.md
    sha256: 68f1a3f1b914adc5ff21404818ffe2ac40fb07c08b65fd1167911196af983818
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
targets:
- kind: maintained
  path: data/traits/morphology/square_shaped.yaml
  target_id: METPO:1000694
  label: square shaped
  ownership_note: Separate observations of flat square cells from a molecular explanation
    of the square outline.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000694
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The earlier hot spring and inflammasome citations concern other subjects.
      Evidence about loss of cell wall proteins in another archaeon does not establish
      the cause of square morphology in Haloquadratum.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000694
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000694
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000694
  command: uv run --offline python .temp/causal-20261210/inspect_haloforms_final_v1.py
    haloforms v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000694
  command: uv run --offline python .temp/causal-20261210/verify_haloforms_products_v1.py
    haloforms v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 7 retained files and 7 excerpt occurrences for
    this record.
  target_ids:
  - METPO:1000694
  command: uv run --offline python .temp/causal-20261210/verify_haloforms_squares_sources_v1.py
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
  - METPO:1000694
  command: uv run --offline python .temp/causal-20261210/check_haloforms_candidates_v65.py
    haloforms check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 7 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000694
  command: just verify-snippets --record .temp/causal-20261210/halosquare-record-draft.yaml
    --out .temp/causal-20261210/halosquare-live-snippets.tsv --delay 131
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 7 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000694
  command: just verify-snippets --record .temp/causal-20261210/halosquare-record-draft.yaml
    --out .temp/causal-20261210/halosquare-live-snippets-v2.tsv --delay 260
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 7 unresolved. The comparison between isolates is in the indexed abstract.
    The fold, variations in outline and extracellular localization are detailed in
    the articles, figures and captions. The live abstract service returned HTTP 503
    across 3 attempts. The final check left 3 references unresolved. The retained
    sources provide the evidence for the excerpts.
  target_ids:
  - METPO:1000694
  command: just verify-snippets --record .temp/causal-20261210/halosquare-record-draft.yaml
    --out .temp/causal-20261210/halosquare-live-snippets-v3.tsv --delay 389
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pone.0018653
  locator: https://journals.plos.org/plosone/article — Optical imaging and Figure
    1
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: supports
  summary: The same thin sheet can appear irregular when an edge folds. The paper
    describes both square and rectangular cells.
  snapshot_sha256: 818b4251647db2e576d77689cdb700bd76a1deb2716f13245be6a6db04c7189f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1099/ijs.0.64690-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Species and strain
    description
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: supports
  summary: The taxonomic report identifies C23T and HBSQ001 as square. C23T represents
    the type strain. HBSQ001 is the isolate used for the independent surface images.
  snapshot_sha256: 42d3255d80246e1136c0b2b4d51709346a528d7687060376b9e0e5a3973c8c3c
- evidence_id: source-3
  kind: authority
  reference: doi:10.1146/annurev-cellbio-101011-155745
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title, DOI and
    abstract
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: context_only
  summary: This DOI identifies a review of inflammasomes. Its abstract concerns immune
    signaling. The record does not substantiate the statement about polar cell wall
    growth or a bacterial width category.
  snapshot_sha256: 86fb400a10e8d8b0870a38adf9e837966ed778be4ef280fd884071a5ec903ffc
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1099/ijs.0.65431-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Bibliographic
    identity
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: context_only
  summary: The publication describes Sulfurihydrogenibium rodmanii from terrestrial
    hot springs. Its title and identifiers do not match the Haloquadratum species
    description.
  snapshot_sha256: 65542b86994861d88d205387e40b2334e75695e185637a786a717435e2036cbb
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.3389/fmicb.2015.00249
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4378361.1/PMC4378361.1.xml
    — Figure 3
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: supports
  summary: The authors report a predominantly square population and also a rectangular
    cell. They consider elongation before division as one possible explanation. Other
    irregular outlines are present.
  snapshot_sha256: f48c3ccdf19118e7e6acbef61cea41dc7d3b58fecb04cc826ff87bbc17be0d60
- evidence_id: source-6
  kind: primary_source
  reference: source:plos:journal.pone.0018653.g001-medium
  locator: https://journals.plos.org/plosone/article/figure/image — Phase contrast
    image
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: context_only
  summary: One side is long and nearly straight. Opposite it, the outline runs obliquely
    across the image. Bright spots lie within the outline. The scale bar sits at lower
    left.
  snapshot_sha256: 99ecd2244b7766a326eaab4c1bf9f4a65506e4a3db94b04ed01d92fe2cdb3369
- evidence_id: source-7
  kind: primary_source
  reference: source:plos:journal.pone.0018653.g002-medium
  locator: https://journals.plos.org/plosone/article/figure/image — Panels a and b
  accessed_at: '2026-12-17T11:08:59.480081Z'
  support: context_only
  summary: The first panel marks the edge of a raised region with a dashed line. The
    caption identifies a folded upper right corner. Two boxes in the phase image locate
    the areas enlarged below.
  snapshot_sha256: 602e445fce3d614dc516c071410488d0ae6a117c903e9bac6f76d6839f7603ac
assessments:
- assessment_id: isolates
  area: identity
  topic: Which description supports the shape
  outcome: supported
  summary: The taxonomic account covers C23T and HBSQ001. The latter was used in the
    surface study. The previous definition source describes a bacterium with oval
    rods and the other previous source deals with inflammasomes.
  target_ids:
  - METPO:1000694
  evidence_ids:
  - source-2
  - source-1
  - source-4
  - source-3
- assessment_id: imaging
  area: graph
  topic: How to interpret the fold
  outcome: supported
  summary: The optical image shows an oblique edge. The dashed line in the amplitude
    image in Figure 2a indicates a fold. The magnified views in panels c and d show
    localized detail at different scales. They cannot establish the origin of the
    angles.
  target_ids:
  - METPO:1000694
  evidence_ids:
  - source-1
  - source-6
  - source-7
- assessment_id: variation
  area: graph
  topic: Why the cause of corners remains open
  outcome: supported
  summary: The isolates differ in the complexity of their surface layers. The authors
    of the fluorescence study detect loose extracellular association of halomucin.
    Its distribution cannot establish that it specifies a square. The fluorescence
    images also show a rectangle and other irregularities.
  target_ids:
  - METPO:1000694
  evidence_ids:
  - source-2
  - source-5
  - source-1
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 7 excerpt occurrences matched the retained sources. The manifest covers
    7 files, with 4 awaiting receipt verification, 3 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000694
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
findings: []
actions: []
links:
- research/square_shaped-causal-sources-2026-12-17.json
- research/square_shaped-causal-research-2026-12-17.md
- history/records/square_shaped/2026-12-17T111106Z-codex-16c260.yaml
limitations:
- The outline in a projection does not establish the number of corners in an unfolded
  cell.
- The fluorescence study cannot identify the cause of every irregularity. The authors
  consider elongation as a possible explanation for a rectangle.
- Neither the difference in surface layer complexity nor the location of halomucin
  explains how corners form.
tags:
- microbiology
- microbial-physiology
- square_shaped
- primary-evidence
```
