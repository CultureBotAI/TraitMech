# Which measurement gives the width of a short rod

- Review: 20261217T134719Z-lg4-cell-width
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T01:06:34Z
- Finished UTC: 2026-12-17T13:47:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The entire width interval lies above 0.65 µm and below 0.9 µm. Neither endpoint touches an adjacent category. This placement follows directly from the reported measurements.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c1ad1b36aaf23c2f9bd34859a55ec6aa33c797c9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000889 | data/traits/morphology/cell_width_medium.yaml | maintained | cell width medium |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000889 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000889 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000889 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000889 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000889 | The source check verified the ontology, 2 retained files and 4 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000889 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | failed | False | METPO:1000889 | 2 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000889 | 2 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000889 | 2 unresolved. The original indexed abstract reports the dimensions of LG-4. The taxonomy entry establishes identity. The limits and the direct parent were checked in the METPO release. The live abstract service returned HTTP 503 across 3 attempts. The final check left 1 reference unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### The order of the measurements

identity: supported. Targets: METPO:1000889.

The authors give length first and width second. LG-4 measured 1.0–1.2 µm long and 0.7–0.8 µm wide. Using the first interval would change the category and misidentify the dimension.

### Placement in the width categories

graph: supported. Targets: METPO:1000889.

The entire width interval lies above 0.65 µm and below 0.9 µm. Neither endpoint touches an adjacent category. This placement follows directly from the reported measurements.

### Scope of the evidence

graph: supported. Targets: METPO:1000889.

The category alone cannot establish what growth conditions were typical or how quickly the cell wall expanded. The graph connects the observed short dimension to an interval and its parent. It makes no inference about a universal mechanism.

### Source coverage and record history

provenance: supported. Targets: METPO:1000889.

All 4 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 2 external files. External file counts are 1 locally imported with publication pending, 1 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/ijsem.0.006350; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, identification and morphology | supports | The short rods of LG-4 have a reported width of 0.7 to 0.8 micrometers and length of 1.0 to 1.2 micrometers. The title identifies Ruixingdingia sedimenti. |
| source-2 | source:uniprot:taxonomy-3073604-json; https://rest.uniprot.org/taxonomy/3073604.json — Species and parent | context_only | The registry identifies taxon 3073604 as Ruixingdingia sedimenti under Ruixingdingia. The width reported for the type strain is interior to the medium interval. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000882, METPO:1000887, METPO:1000888, METPO:1000889, METPO:1000890 | supports | The short dimension defines cell width. Four subclasses specify widths in micrometers. The formal numeric restrictions overlap at the endpoints. The code for the large category uses a strict lower limit. |

## Limits And Additional Notes

- The complete width interval lies between the two limits. The classification is independent of any ambiguity at 0.65 or 0.9 µm.
- The category alone cannot establish what growth conditions were typical or how quickly the cell wall expanded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T134719Z-lg4-cell-width
kind: record
repository: culturebotai/TraitMech
title: Which measurement gives the width of a short rod
started_at: '2026-12-17T01:06:34Z'
finished_at: '2026-12-17T13:47:19Z'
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
summary: The entire width interval lies above 0.65 µm and below 0.9 µm. Neither endpoint
  touches an adjacent category. This placement follows directly from the reported
  measurements.
source:
  git_revision: c1ad1b36aaf23c2f9bd34859a55ec6aa33c797c9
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
    sha256: 04337ef1db395b20ba7b1897cbd54d679b1bf5b730f906d579bfe9377ee11242
    role: context
  - path: app/dashboard/priority.json
    sha256: c00e45ce4008fa738d09ab7aac2bdb8a0456c4429c541f04dd1f8433596c40df
    role: context
  - path: app/discussions/data.js
    sha256: 0a60357cf457212c00f69da4e82d52622c18b0ad3af0fe2d9bd5cda891151dcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: data/traits/morphology/cell_width_large.yaml
    sha256: 0de218f92a4c46b84e6b9464f5d24bbf6625281b4ce16c7f5af5ad373c877060
    role: context
  - path: data/traits/morphology/cell_width_medium.yaml
    sha256: 9d6b5975351d44861a09730c8ad29e52628aa9327ae0a9b73f9f8deb344f9763
    role: target
  - path: data/traits/morphology/cell_width_small.yaml
    sha256: 8c0f517b195397f58a7a95f1689f56d24d56f456214c49100c05ed8f6553c020
    role: context
  - path: data/traits/morphology/cell_width_very_small.yaml
    sha256: e58bd28f6907baad69422df2fd2697424365a2d5c332d6bfc163e1a997e13770
    role: context
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b69e05a49828df0d98d40a32268705aecf0534954683c82f9ee55c59243058f7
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
  - path: history/records/cell_width_medium/2026-12-17T124932Z-codex-1b24ae.yaml
    sha256: 4bfc0463e0e5b61d81b202c930db38881adad4922c9e9c0022fff372ffb4f0cf
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 86fc96ef900740fea4a882c2405c831b68b6e6c54d712c88d61b0f410891a591
    role: context
  - path: pages/category/physiology.html
    sha256: 944f21fa794592cbcbf7e5f01d80d11b1494bc63669beeb88ee2d89c8626b999
    role: context
  - path: pages/data/traits.json
    sha256: db43f413b6de08b6b981c6921c7fb4148dd8c71afea5fd26c3d0c3d7cfa9d523
    role: context
  - path: pages/traits/morphology/cell_width_medium.html
    sha256: 7a6040c3bde174df8918ff0f9e7e16d4aff73ef4744aab270de64843e982b71e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a0e6fc9110c2b48171388ebc0806865136de7f11ae0c3822d8d48282666a1c7f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 91fc140ec4af5f0623f51bfe977f8eadaf5663d538cb0645471115d61553fa5c
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4cfc7637f372a6020077f039669b28c9c99a956e97f9c5c527a0e20a610b6529
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8590a298cee8e92c25730ce0174688301ad063a32d6c5ebee70a3b4baff4d18e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 976cc965e47a7db57e59e762eb79e79dd71f6576d6de6cc5ec75df896e47118d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 664d5bcefb9982c475b4af2b22b651edd606c251661b551110cba97d827c5e13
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
    sha256: 9b139ae4ca35ff6c35f3f34f14106ab3d6406d127b13aa6e820243f15fa57cea
    role: context
  - path: research/cell_width_medium-causal-research-2026-12-17.md
    sha256: a62d6536aff8313bf2b9143c9f29ea19eb76b23e1bf778c7bea3679f8e357631
    role: context
  - path: research/cell_width_medium-causal-sources-2026-12-17.json
    sha256: 11919f90b55c239c6fda5c42826a99f29187bbb20051f294760819a7541bde8d
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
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
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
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
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/coccobacillus_shaped-deep-research-falcon.md
    sha256: dc3785ad5f126d2e3dc9839ce566eaf44d5e8421fc346bf4516d0dbe62118d09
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
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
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
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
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
  path: data/traits/morphology/cell_width_medium.yaml
  target_id: METPO:1000889
  label: cell width medium
  ownership_note: Check the interval from 0.65 to 0.9 micrometers against an observed
    range and its original source.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000889
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The category alone cannot establish what growth conditions were typical
      or how quickly the cell wall expanded.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000889
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000889
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000889
  command: uv run --offline python .temp/causal-20261210/inspect_widths_final_v1.py
    widths v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000889
  command: uv run --offline python .temp/causal-20261210/verify_widths_products_v1.py
    widths v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 2 retained files and 4 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000889
  command: uv run --offline python .temp/causal-20261210/verify_widths_intervals_sources_v1.py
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
  - METPO:1000889
  command: uv run --offline python .temp/causal-20261210/check_widths_candidates_v65.py
    widths check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 2 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000889
  command: just verify-snippets --record .temp/causal-20261210/widthmid-record-draft-v2.yaml
    --out .temp/causal-20261210/widthmid-live-snippets.tsv --delay 127
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 2 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000889
  command: just verify-snippets --record .temp/causal-20261210/widthmid-record-draft-v2.yaml
    --out .temp/causal-20261210/widthmid-live-snippets-v2.tsv --delay 256
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 2 unresolved. The original indexed abstract reports the dimensions of LG-4.
    The taxonomy entry establishes identity. The limits and the direct parent were
    checked in the METPO release. The live abstract service returned HTTP 503 across
    3 attempts. The final check left 1 reference unresolved. The retained sources
    provide the evidence for the excerpts.
  target_ids:
  - METPO:1000889
  command: just verify-snippets --record .temp/causal-20261210/widthmid-record-draft-v2.yaml
    --out .temp/causal-20261210/widthmid-live-snippets-v3.tsv --delay 385
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006350
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, identification
    and morphology
  accessed_at: '2026-12-17T12:46:54.735322Z'
  support: supports
  summary: The short rods of LG-4 have a reported width of 0.7 to 0.8 micrometers
    and length of 1.0 to 1.2 micrometers. The title identifies Ruixingdingia sedimenti.
  snapshot_sha256: d0e869dd529d4a70a482707cd2e46a9f9a96e70d9119f6efd7ebd8091999d50c
- evidence_id: source-2
  kind: database
  reference: source:uniprot:taxonomy-3073604-json
  locator: https://rest.uniprot.org/taxonomy/3073604.json — Species and parent
  accessed_at: '2026-12-17T12:46:54.735322Z'
  support: context_only
  summary: The registry identifies taxon 3073604 as Ruixingdingia sedimenti under
    Ruixingdingia. The width reported for the type strain is interior to the medium
    interval.
  snapshot_sha256: c11f1a3c34b36bdd2b8fce76261a9775cd1a277a470102fb0d8669da1889020e
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000882, METPO:1000887, METPO:1000888, METPO:1000889,
    METPO:1000890
  accessed_at: '2026-12-17T12:46:54.735322Z'
  support: supports
  summary: The short dimension defines cell width. Four subclasses specify widths
    in micrometers. The formal numeric restrictions overlap at the endpoints. The
    code for the large category uses a strict lower limit.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: dimension
  area: identity
  topic: The order of the measurements
  outcome: supported
  summary: The authors give length first and width second. LG-4 measured 1.0–1.2 µm
    long and 0.7–0.8 µm wide. Using the first interval would change the category and
    misidentify the dimension.
  target_ids:
  - METPO:1000889
  evidence_ids:
  - source-1
  - source-2
  - release-metpo
- assessment_id: limits
  area: graph
  topic: Placement in the width categories
  outcome: supported
  summary: The entire width interval lies above 0.65 µm and below 0.9 µm. Neither
    endpoint touches an adjacent category. This placement follows directly from the
    reported measurements.
  target_ids:
  - METPO:1000889
  evidence_ids:
  - source-1
  - release-metpo
- assessment_id: boundary
  area: graph
  topic: Scope of the evidence
  outcome: supported
  summary: The category alone cannot establish what growth conditions were typical
    or how quickly the cell wall expanded. The graph connects the observed short dimension
    to an interval and its parent. It makes no inference about a universal mechanism.
  target_ids:
  - METPO:1000889
  evidence_ids:
  - source-1
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 4 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 2 external files. External file counts are 1 locally imported
    with publication pending, 1 awaiting receipt verification. Each record has its
    own event history and a linked source revision. The check compared generated pages
    and search entries with the written records.
  target_ids:
  - METPO:1000889
  evidence_ids:
  - source-1
  - source-2
  - release-metpo
findings: []
actions: []
links:
- research/cell_width_medium-causal-sources-2026-12-17.json
- research/cell_width_medium-causal-research-2026-12-17.md
- history/records/cell_width_medium/2026-12-17T124932Z-codex-1b24ae.yaml
limitations:
- The complete width interval lies between the two limits. The classification is independent
  of any ambiguity at 0.65 or 0.9 µm.
- The category alone cannot establish what growth conditions were typical or how quickly
  the cell wall expanded.
tags:
- microbiology
- microbial-physiology
- cell_width_medium
- primary-evidence
```
