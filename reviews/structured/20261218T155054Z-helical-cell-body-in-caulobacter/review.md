# What crescentin explains about a helical cell

- Review: 20261218T155054Z-helical-cell-body-in-caulobacter
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T15:29:31Z
- Finished UTC: 2026-12-18T15:50:54Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The whole cell winds around an axis. A short bent rod, a coiled intracellular protein or a helical flagellum alone cannot establish that outline.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 492600cf8f3d7186808e0d7d06355d2b576435cc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000676 | data/traits/morphology/helical_shaped.yaml | maintained | helical shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000676 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000676 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000676 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000676 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000676 | The source check verified the ontology, 7 retained files and 15 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000676 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000676 | The live reference check passed for UniProtKB:A0A0H3CD98. |
| live-abstract-attempt-1 | passed | False | METPO:1000676 | 7 absent from abstracts, 6 verified in abstracts. The cell wall figure identifies the parent strain and the comparison used to infer uneven extension. The strain names, proteomic comparison and discussion of nonhelical filaments require the full articles. |

## Scientific And Domain Assessments

### When an elongated cell is helical

identity: supported. Targets: METPO:1000676.

The two stationary-phase reports describe long helical cells. Figure 1A in the later study names the strain and shows that the helical cells form a subset. Elongation alone cannot establish the shape.

### Evidence for bending and for the helical form

graph: supported. Targets: METPO:1000676.

The first paper establishes a requirement for crescentin. The second connects the protein to unequal wall extension and a separate study tests its association with the envelope. The geometry of wall growth accounts for a bend. The later stationary-phase study leaves the cause of the twist open.

### One reference strain under two names

grounding: supported. Targets: METPO:1000676.

The later paper explicitly equates NA1000 and CB15N. Figure 3 identifies the CB15N parent. The unreviewed accession represents the native protein, with separate InterPro entries for two regions.

### Source coverage and record history

provenance: supported. Targets: METPO:1000676.

All 15 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 7 external files. External file counts are 4 locally imported with publication pending, 3 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/s0092-8674(03)00935-8; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, phenotype | supports | A loss of crescentin is associated with a straight rod in this bacterium. The claim applies to this experimental example. The paper also covers a helical shape in longer cells. |
| source-2 | doi:10.1038/emboj.2009.61; https://pmc.ncbi.nlm.nih.gov/articles/PMC2683044/ — Figure 2F and G and accompanying Results | supports | Cells with disrupted filaments progressively straightened during growth. When growth was arrested their curvature changed little. The time course argues against simple elastic relaxation. |
| source-3 | source:uniprot:a0a0h3cd98-json; https://rest.uniprot.org/uniprotkb/A0A0H3CD98.json — Organism and gene | context_only | The entry names NA1000 and CB15N together, identifies creS at CCNA_03813 and links the sequence to the chromosome of UP000001364. The organism name used in the papers also occurs in the entry. |
| source-4 | source:pmc:2683044-emboj200961f3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/774a/2683044/0f9023edfa99/emboj200961f3.jpg — Panels A–C | context_only | The deletion, wild type and overexpression columns differ in cell and sacculus curvature. The linescan compares staining in the last two groups. |
| source-5 | doi:10.1128/jb.01371-09; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, microscopy and epistasis | supports | The paper distinguishes the effect of a particular abnormal polymer from the need for normal surface material. A loss of curvature is associated with interference with envelope association. |
| source-6 | doi:10.1128/mbio.01557-19; https://pmc-oa-opendata.s3.amazonaws.com/PMC6703425.1/PMC6703425.1.xml — Results, Figure 1A and strain names | supports | The authors identify a subset of helical filaments. The caption names NA1000 and the strain list explicitly connects NA1000 with CB15N. The result concerns a subpopulation. |
| source-7 | doi:10.1046/j.1365-2958.1998.00959.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, timing and shape | supports | The authors describe the gradual appearance of an elongated helical form. They describe unconstricted cells in the viable fraction. The observation concerns the cell body. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000676, METPO:1000666 | supports | The METPO label, synonym and asserted parent establish the shape class. The record uses a curatorial definition grounded in the bacterial studies. |

## Limits And Additional Notes

- The measured wall gradient accounts for bending. The origin of the twist remains open.
- The experiments on unequal wall extension compare strongly curved and straight walls. The study of the helical form identifies a subset of NA1000 cells.
- Crescentin abundance did not increase detectably in the comparison. A possible effect of cell width remains an interpretation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T155054Z-helical-cell-body-in-caulobacter
kind: record
repository: culturebotai/TraitMech
title: What crescentin explains about a helical cell
started_at: '2026-12-17T15:29:31Z'
finished_at: '2026-12-18T15:50:54Z'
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
summary: The whole cell winds around an axis. A short bent rod, a coiled intracellular
  protein or a helical flagellum alone cannot establish that outline.
source:
  git_revision: 492600cf8f3d7186808e0d7d06355d2b576435cc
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
    sha256: 777f47b8a5c49e1bf7277428a0e88bc28bac49776956f6927f54b358397e1233
    role: context
  - path: app/dashboard/priority.json
    sha256: 1e963220d4ebda5415495706cbf687e7584698a1a1d3eef5cc6bb84a1bdd3bcb
    role: context
  - path: app/discussions/data.js
    sha256: 6be134700e20415590d2fd09268d2aa62cf4bddf778d42a918372244b4a42d12
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/crescent_shaped.yaml
    sha256: 35e0fe4fbed38e7711ded3c3d7aed5fefbdbfe369824777f70a684c08b82d084
    role: context
  - path: data/traits/morphology/helical_shaped.yaml
    sha256: be76d1a1061e4d6f7faf15932391ecf391a481363aafc3aca599683225477264
    role: target
  - path: data/traits/morphology/spiral_shaped.yaml
    sha256: 0a5451b6750bbc1003a343a7aa2168cb20bcbff7e5337bf6c8f0c949d9b3eed3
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
  - path: history/records/helical_shaped/2026-12-18T145459Z-codex-3b8e9b.yaml
    sha256: 0111a61767caec839372419fe96ee7a4ae2c1d02b976aefb8a20f7a05ac00b08
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 77130907d7b3f93d487cb3bc17217e9e03712f3cbf51063ac8cc997832d51764
    role: context
  - path: pages/category/physiology.html
    sha256: 5f1a956a0877f1aa9222bb5038fc05cfd902288fd041f5f96956815c17103dd5
    role: context
  - path: pages/data/traits.json
    sha256: 1c42557fa3b1460d12ae41fab8c46817266339e68aad222e041e9d42622e7db3
    role: context
  - path: pages/traits/morphology/helical_shaped.html
    sha256: b6e46744310048a952292b42707a0abb96989103a546545c0394aa397da6e248
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: e155cd38dae42de6b7d1446101e602212810bf3b84224b6f7fcba95f4dfa2602
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 21aed93ffbe3295e80cd101375c0b2ae8ef35579b2e3dc476dee39ec9dd8227a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a71e2db342ab4b729d911401a4cb76b875845e86c6137cf6e3e3cba914fa7be0
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1d4c7f0dd75c5602d69231d8319548dca6a60c3915094dc837b1c0759db1f70f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d4465a8695942cdffa08fbce12593cfb8afe286b99449933fb9d57c16d0c4728
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 5e738fc4447448085c03ede6ec11c8f21826d675f819505e88347f9bc04a73e7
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
    sha256: d8a3d9790723c7606016f3355c89806bda5db96184fcce1ead460a52a3dc10c1
    role: context
  - path: research/crescent_shaped-causal-research-2026-12-17.md
    sha256: 3b682f01e45a7fbfe9703f9792e5af476d8cca829d4f10f77b0704d4c3a19029
    role: context
  - path: research/crescent_shaped-causal-sources-2026-12-17.json
    sha256: 6a456c12e71d3f631726a3b5e3fb2d35d54311b9f9899eb929e6b7b96e47edca
    role: context
  - path: research/helical_shaped-causal-research-2026-12-18.md
    sha256: c916650701ef697c5925b6e2e014ee78971eb4c0f3641492654ca46e53818ef0
    role: context
  - path: research/helical_shaped-causal-sources-2026-12-18.json
    sha256: 1316ded1366bb24d5c2971c44da10f7fa4c251917def1d03afe4ff34bf7425e3
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/crescent_shaped-deep-research-falcon.md
    sha256: 7be7b459661d321727d8000fa47f87dcba284695b3dff2a2c3a7fd757f884f1d
    role: context
  - path: research/traits/morphology/curved_shaped-deep-research-falcon.md
    sha256: f536ca9a5f284ddd173788dedbaae2a0afa6a2f25285797badf54dc617ccd26c
    role: context
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/helical_shaped-deep-research-falcon.md
    sha256: 3f688e0def506cf3a98799f366800b0e41b6f8f3d9f5a6e50f05d8140f7896d8
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/spiral_shaped-deep-research-falcon.md
    sha256: d11c01b60d18f4b4776ff7e6a35eebc775277b9da6c407ef289a031050a66122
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
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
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
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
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
  path: data/traits/morphology/helical_shaped.yaml
  target_id: METPO:1000676
  label: helical shaped
  ownership_note: Check the long helical cell body of Caulobacter and the contribution
    of crescentin. Distinguish a twisted centerline from an arc or an intracellular
    filament.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000676
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The earlier graph referred to a different organism and grouped multiple
      proteins in a single node. This account is restricted to the Caulobacter observations.
      It makes no inference about mechanisms in other species.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000676
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000676
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000676
  command: uv run --offline python .temp/causal-20261210/inspect_coiledcells_final_v1.py
    coiledcells v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000676
  command: uv run --offline python .temp/causal-20261210/verify_coiledcells_products_v79.py
    coiledcells v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 7 retained files and 15 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000676
  command: uv run --offline python .temp/causal-20261210/verify_coiledcells_geometry_sources_v78.py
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
  - METPO:1000676
  command: uv run --offline python .temp/causal-20261210/check_coiledcells_candidates_v1.py
    coiledcells check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A0H3CD98.
  target_ids:
  - METPO:1000676
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/helbody-canary --out .temp/causal-20261210/helbody-canary-uniprot.tsv
    --accession A0A0H3CD98
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 7 absent from abstracts, 6 verified in abstracts. The cell wall figure
    identifies the parent strain and the comparison used to infer uneven extension.
    The strain names, proteomic comparison and discussion of nonhelical filaments
    require the full articles.
  target_ids:
  - METPO:1000676
  command: just verify-snippets --record .temp/causal-20261210/helbody-record-draft.yaml
    --out .temp/causal-20261210/helbody-live-snippets.tsv --delay 23
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/s0092-8674(03)00935-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, phenotype
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: supports
  summary: A loss of crescentin is associated with a straight rod in this bacterium.
    The claim applies to this experimental example. The paper also covers a helical
    shape in longer cells.
  snapshot_sha256: 84268d2932fe562091a80d7598952c8d8505ae70ea1905fc86a91d62c4c5cfef
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/emboj.2009.61
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2683044/ — Figure 2F and G and
    accompanying Results
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: supports
  summary: Cells with disrupted filaments progressively straightened during growth.
    When growth was arrested their curvature changed little. The time course argues
    against simple elastic relaxation.
  snapshot_sha256: 4302b881f434f7633cccbcff93cdada97aab54130e7325ae24f6e24fc862f237
- evidence_id: source-3
  kind: database
  reference: source:uniprot:a0a0h3cd98-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H3CD98.json — Organism and gene
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: context_only
  summary: The entry names NA1000 and CB15N together, identifies creS at CCNA_03813
    and links the sequence to the chromosome of UP000001364. The organism name used
    in the papers also occurs in the entry.
  snapshot_sha256: 5f4e26e630d22d08a60c94ebccdb1a1ab4a1baa96c57bfb39cb0be46c6603649
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:2683044-emboj200961f3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/774a/2683044/0f9023edfa99/emboj200961f3.jpg
    — Panels A–C
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: context_only
  summary: The deletion, wild type and overexpression columns differ in cell and sacculus
    curvature. The linescan compares staining in the last two groups.
  snapshot_sha256: 38f0d081b48aec3c3f9b88db778bed9e36bcad91f825dabbc3fff04685d66045
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/jb.01371-09
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, microscopy
    and epistasis
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: supports
  summary: The paper distinguishes the effect of a particular abnormal polymer from
    the need for normal surface material. A loss of curvature is associated with interference
    with envelope association.
  snapshot_sha256: 60cbb2e5d084476a96a0ff5fd9f35c81d1c875e32ea1d061b161e2cc22e7ad4f
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/mbio.01557-19
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6703425.1/PMC6703425.1.xml
    — Results, Figure 1A and strain names
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: supports
  summary: The authors identify a subset of helical filaments. The caption names NA1000
    and the strain list explicitly connects NA1000 with CB15N. The result concerns
    a subpopulation.
  snapshot_sha256: 472f8c7d6cede416eb6bab893517beced0dd35e2ab1b73d0ea4d275b14aa690a
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.1998.00959.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, timing
    and shape
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: supports
  summary: The authors describe the gradual appearance of an elongated helical form.
    They describe unconstricted cells in the viable fraction. The observation concerns
    the cell body.
  snapshot_sha256: a4f8d01a55a7a88576862d831e3dd196bf625a8d9812bb016d93f1cc3a56d02a
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000676, METPO:1000666
  accessed_at: '2026-12-18T14:53:12.746936Z'
  support: supports
  summary: The METPO label, synonym and asserted parent establish the shape class.
    The record uses a curatorial definition grounded in the bacterial studies.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: shape
  area: identity
  topic: When an elongated cell is helical
  outcome: supported
  summary: The two stationary-phase reports describe long helical cells. Figure 1A
    in the later study names the strain and shows that the helical cells form a subset.
    Elongation alone cannot establish the shape.
  target_ids:
  - METPO:1000676
  evidence_ids:
  - source-7
  - source-6
  - release-metpo
- assessment_id: mechanics
  area: graph
  topic: Evidence for bending and for the helical form
  outcome: supported
  summary: The first paper establishes a requirement for crescentin. The second connects
    the protein to unequal wall extension and a separate study tests its association
    with the envelope. The geometry of wall growth accounts for a bend. The later
    stationary-phase study leaves the cause of the twist open.
  target_ids:
  - METPO:1000676
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-6
  - release-metpo
- assessment_id: protein
  area: grounding
  topic: One reference strain under two names
  outcome: supported
  summary: The later paper explicitly equates NA1000 and CB15N. Figure 3 identifies
    the CB15N parent. The unreviewed accession represents the native protein, with
    separate InterPro entries for two regions.
  target_ids:
  - METPO:1000676
  evidence_ids:
  - source-6
  - source-3
  - source-2
  - source-4
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 15 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 7 external files. External file counts are 4 locally imported
    with publication pending, 3 awaiting receipt verification. Each record has its
    own event history and a linked source revision. The check compared generated pages
    and search entries with the written records.
  target_ids:
  - METPO:1000676
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
findings: []
actions: []
links:
- research/helical_shaped-causal-sources-2026-12-18.json
- research/helical_shaped-causal-research-2026-12-18.md
- history/records/helical_shaped/2026-12-18T145459Z-codex-3b8e9b.yaml
limitations:
- The measured wall gradient accounts for bending. The origin of the twist remains
  open.
- The experiments on unequal wall extension compare strongly curved and straight walls.
  The study of the helical form identifies a subset of NA1000 cells.
- Crescentin abundance did not increase detectably in the comparison. A possible effect
  of cell width remains an interpretation.
tags:
- microbiology
- microbial-physiology
- helical_shaped
- primary-evidence
```
