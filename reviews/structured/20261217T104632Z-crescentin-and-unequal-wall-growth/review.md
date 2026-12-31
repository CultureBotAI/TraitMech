# How Caulobacter acquires a crescent outline

- Review: 20261217T104632Z-crescentin-and-unequal-wall-growth
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T00:44:31Z
- Finished UTC: 2026-12-17T10:46:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The comparison of Caulobacter cells and their isolated walls supports a growth-dependent contribution of crescentin to curvature. The filament lies close to the envelope on the concave side.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c2608852ddec8e1ee50a6e2fe42a6ee0e90b4ce3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000669 | data/traits/morphology/crescent_shaped.yaml | maintained | crescent shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000669 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000669 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000669 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000669 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000669 | The source check verified 8 retained files and 10 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000669 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000669 | The live reference check passed for UniProtKB:A0A0H3CD98. |
| live-abstract-attempt-1 | failed | False | METPO:1000669 | 10 unresolved. Indexed abstracts and the original full texts cover different details. The cell wall images and the assignment of strains to panels were checked against Figure 3 and its caption. The abstract service could not resolve 5 references for the revised record. The evidence comes from the retained source files, checked directly. |

## Scientific And Domain Assessments

### How the species and the experimental strain relate

identity: supported. Targets: METPO:1000669.

The species citation supports the crescent form. CB15N is the parent displayed in Figure 3A. The deletion and overexpression strains are different experimental materials. The original study also discusses long helical cells.

### Which protein was checked

grounding: supported. Targets: METPO:1000669.

The reference protein bears the creS gene name and belongs to the NA1000 or CB15N entry. The protein sequence provides identity. The phenotype rests on the bacterial comparisons.

### What the envelope evidence establishes

graph: supported. Targets: METPO:1000669.

An altered surface polymer disrupts curvature and appears to interfere with association. Figure 6 of the tomography study compares the band in CJW1430 with detached bundles and controls. Its membrane contact remains unresolved.

### How wall growth changes the outline

graph: supported. Targets: METPO:1000669.

Figure 3F compares the extent of new wall material between opposite sides. Figures 2F and 2G distinguish gradual straightening during growth from simple relaxation. The mechanical model has stronger assumptions than the measurements require.

### Source coverage and record history

provenance: supported. Targets: METPO:1000669.

All 10 excerpt occurrences matched the retained sources. The manifest covers 8 files, with 5 awaiting receipt verification, 3 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/emboj.2009.61; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, localization | context_only | The paper describes one crescentin filament at the inner curvature of Caulobacter. |
| source-2 | doi:10.1038/emboj.2009.61; https://pmc.ncbi.nlm.nih.gov/articles/PMC2683044/ — Figure 2F and G and accompanying Results | supports | Cells with disrupted filaments progressively straightened during growth. When growth was arrested their curvature changed little. The time course argues against simple elastic relaxation. |
| source-3 | source:pmc:2683044-emboj200961f3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/774a/2683044/0f9023edfa99/emboj200961f3.jpg — Panels A–C | context_only | The deletion, wild type and overexpression columns differ in cell and sacculus curvature. The linescan compares staining in the last two groups. |
| source-4 | doi:10.1073/pnas.2309984121; https://pmc.ncbi.nlm.nih.gov/articles/PMC10873595/ — Results on electron cryotomography and Figure 6 caption | supports | The imaged band lies near the inner membrane on the concave side. Panel A uses CJW1430, which expresses extra wild-type crescentin. This is the same strain designation used in the earlier wall study. The images cannot be used to estimate band dimensions at normal expression. |
| source-5 | doi:10.1016/j.bpj.2009.02.010; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, opening | supports | The paper explicitly describes a crescent shape in Caulobacter crescentus. The abstract does not tie this observation to parental CB15. |
| source-6 | doi:10.1016/s0092-8674(03)00935-8; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, phenotype | supports | A loss of crescentin is associated with a straight rod in this bacterium. The claim applies to this experimental example. The paper also covers a helical shape in longer cells. |
| source-7 | doi:10.1128/jb.01371-09; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, microscopy and epistasis | supports | The paper distinguishes the effect of a particular abnormal polymer from the need for normal surface material. A loss of curvature is associated with interference with envelope association. |
| source-8 | source:uniprot:a0a0h3cd98-json; https://rest.uniprot.org/uniprotkb/A0A0H3CD98.json — Organism and gene | context_only | The entry names NA1000 and CB15N together, identifies creS at CCNA_03813 and links the sequence to the chromosome of UP000001364. The organism name used in the papers also occurs in the entry. |

## Limits And Additional Notes

- The cleared zones in Figure 3F compare two extreme shapes. They do not quantify a gradient in the wild-type population.
- The molecular connection between the filament and the envelope remains unresolved. Direct binding to membrane lipids has not been established.
- The unreviewed protein entry identifies the reference strain. Biophysical models cannot substitute for strain identity or measurements of growth.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T104632Z-crescentin-and-unequal-wall-growth
kind: record
repository: culturebotai/TraitMech
title: How Caulobacter acquires a crescent outline
started_at: '2026-12-17T00:44:31Z'
finished_at: '2026-12-17T10:46:32Z'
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
summary: The comparison of Caulobacter cells and their isolated walls supports a growth-dependent
  contribution of crescentin to curvature. The filament lies close to the envelope
  on the concave side.
source:
  git_revision: c2608852ddec8e1ee50a6e2fe42a6ee0e90b4ce3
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
    sha256: 6854a56c9e1d1b6b1339182607790c0917a20c053462e3796fdad2f563066a78
    role: context
  - path: app/discussions/data.js
    sha256: 0a60357cf457212c00f69da4e82d52622c18b0ad3af0fe2d9bd5cda891151dcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/crescent_shaped.yaml
    sha256: 35e0fe4fbed38e7711ded3c3d7aed5fefbdbfe369824777f70a684c08b82d084
    role: target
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
  - path: history/records/crescent_shaped/2026-12-17T093407Z-codex-dc2515.yaml
    sha256: 79a3dac2e120a3fad681b528a4ee8e05facd3a864d490076aef62f806b04b1ef
    role: context
  - path: history/records/tailed_shaped/2026-12-10T200504Z-codex-aaac89.yaml
    sha256: 8a1dfb323226321565f863bb5d8e582d54891b927f06b7727a6ea9988826ed6d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: c21bb5118fdb42c750ae3c34b81da8cb14d50c55419ef4f54ec1ac2dc6b9383c
    role: context
  - path: pages/category/physiology.html
    sha256: 8f210976d596844b794b91a5ec7df167b93979230c8b3e134f5dbba1b4ae7b6b
    role: context
  - path: pages/data/traits.json
    sha256: 2921df31057aff72cde4aa7d24fbd799bb9852af78696c35c5444bdf12aaceaf
    role: context
  - path: pages/traits/morphology/crescent_shaped.html
    sha256: 9e1dad03388e522c62ef002d426ac18f0ade5badc92adc1e42ded1104c285ce3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 393172d5dd334a82df0a306c20ca1d1ac8483f45f80dd54d92a4bee5c311a1a7
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ad92f0d49453e4f2a1aeb87d124e9d909b54c8c9549482a5de1ffe3c0700acd
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 033125118969d3493cd11f535e4da26c98b26b806ae1a7f647713584646a74a6
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 282286105a9e9d3e174ac672ed349d84ac12db699408cf4bb699739a4948113d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: abc249cbb5e9e237198a98a06983053751a43a5a8e70188d65fb287ad1fe1624
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 2b06889b3fd6f5b88a90ba57104c27e6baf47a450cdd0057362df6148c072591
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
    sha256: 1980e0fb37471278344b9a0f4836768370d5b7cf4cbe0a8ec2a993009934caff
    role: context
  - path: research/crescent_shaped-causal-research-2026-12-17.md
    sha256: 3b682f01e45a7fbfe9703f9792e5af476d8cca829d4f10f77b0704d4c3a19029
    role: context
  - path: research/crescent_shaped-causal-sources-2026-12-17.json
    sha256: 6a456c12e71d3f631726a3b5e3fb2d35d54311b9f9899eb929e6b7b96e47edca
    role: context
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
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
  - path: research/traits/morphology/dumbbell_shaped-deep-research-falcon.md
    sha256: de1eec9c1cd53665aec1fae24a0f2adbfe4c7bdbf064fb23ce16adfb81284ac6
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
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/tailed_shaped-deep-research-falcon.md
    sha256: 68f1a3f1b914adc5ff21404818ffe2ac40fb07c08b65fd1167911196af983818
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
  - path: reviews/structured/20261210T201720Z-tailed-mreb-metadata-refresh/review.yaml
    sha256: f76e73611f1d079e01a4902f1a0d14bc75cafd10de9be8b17cfa03d4ec314fe7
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
  path: data/traits/morphology/crescent_shaped.yaml
  target_id: METPO:1000669
  label: crescent shaped
  ownership_note: Check how asymmetric wall growth and a cytoskeletal filament contribute
    to curvature in Caulobacter.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000669
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The graph covers the crescent form. It leaves the geometry of longer helical
      cells and the causes of curvature in other taxa open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000669
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000669
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000669
  command: uv run --offline python .temp/causal-20261210/inspect_polarshape_final_v1.py
    polarshape v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000669
  command: uv run --offline python .temp/causal-20261210/verify_polarshape_products_v58.py
    polarshape v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 8 retained files and 10 excerpt occurrences for
    this record.
  target_ids:
  - METPO:1000669
  command: uv run --offline python .temp/causal-20261210/verify_polarshape_curvature_sources_v58.py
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
  - METPO:1000669
  command: uv run --offline python .temp/causal-20261210/check_polarshape_candidates_v58.py
    polarshape check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A0H3CD98.
  target_ids:
  - METPO:1000669
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/creswall-canary-v4 --out .temp/causal-20261210/creswall-canary-uniprot-v4.tsv
    --accession A0A0H3CD98
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 10 unresolved. Indexed abstracts and the original full texts cover different
    details. The cell wall images and the assignment of strains to panels were checked
    against Figure 3 and its caption. The abstract service could not resolve 5 references
    for the revised record. The evidence comes from the retained source files, checked
    directly.
  target_ids:
  - METPO:1000669
  command: just verify-snippets --record .temp/causal-20261210/creswall-record-draft-v4.yaml
    --out .temp/causal-20261210/creswall-v4-live-snippets.tsv --delay 5
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/emboj.2009.61
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, localization
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: context_only
  summary: The paper describes one crescentin filament at the inner curvature of Caulobacter.
  snapshot_sha256: 41ecd7a0ed1fe25efc1ded745ec058c9b0dc170740091c866064df7fd888c391
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/emboj.2009.61
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2683044/ — Figure 2F and G and
    accompanying Results
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: supports
  summary: Cells with disrupted filaments progressively straightened during growth.
    When growth was arrested their curvature changed little. The time course argues
    against simple elastic relaxation.
  snapshot_sha256: 4302b881f434f7633cccbcff93cdada97aab54130e7325ae24f6e24fc862f237
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:2683044-emboj200961f3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/774a/2683044/0f9023edfa99/emboj200961f3.jpg
    — Panels A–C
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: context_only
  summary: The deletion, wild type and overexpression columns differ in cell and sacculus
    curvature. The linescan compares staining in the last two groups.
  snapshot_sha256: 38f0d081b48aec3c3f9b88db778bed9e36bcad91f825dabbc3fff04685d66045
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.2309984121
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10873595/ — Results on electron
    cryotomography and Figure 6 caption
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: supports
  summary: The imaged band lies near the inner membrane on the concave side. Panel
    A uses CJW1430, which expresses extra wild-type crescentin. This is the same strain
    designation used in the earlier wall study. The images cannot be used to estimate
    band dimensions at normal expression.
  snapshot_sha256: 99d65e1142415ad3064faf68cb55b264d78a0c807e83e2dd92facbedea919111
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1016/j.bpj.2009.02.010
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, opening
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: supports
  summary: The paper explicitly describes a crescent shape in Caulobacter crescentus.
    The abstract does not tie this observation to parental CB15.
  snapshot_sha256: 30e7a14ba3a58278791ac8ce7cfc8f4ff2131fb897121464665ef0e2f5ba76f3
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1016/s0092-8674(03)00935-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, phenotype
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: supports
  summary: A loss of crescentin is associated with a straight rod in this bacterium.
    The claim applies to this experimental example. The paper also covers a helical
    shape in longer cells.
  snapshot_sha256: 84268d2932fe562091a80d7598952c8d8505ae70ea1905fc86a91d62c4c5cfef
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.01371-09
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, microscopy
    and epistasis
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: supports
  summary: The paper distinguishes the effect of a particular abnormal polymer from
    the need for normal surface material. A loss of curvature is associated with interference
    with envelope association.
  snapshot_sha256: 60cbb2e5d084476a96a0ff5fd9f35c81d1c875e32ea1d061b161e2cc22e7ad4f
- evidence_id: source-8
  kind: database
  reference: source:uniprot:a0a0h3cd98-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H3CD98.json — Organism and gene
  accessed_at: '2026-12-17T09:31:52.901987Z'
  support: context_only
  summary: The entry names NA1000 and CB15N together, identifies creS at CCNA_03813
    and links the sequence to the chromosome of UP000001364. The organism name used
    in the papers also occurs in the entry.
  snapshot_sha256: 5f4e26e630d22d08a60c94ebccdb1a1ab4a1baa96c57bfb39cb0be46c6603649
assessments:
- assessment_id: phenotype
  area: identity
  topic: How the species and the experimental strain relate
  outcome: supported
  summary: The species citation supports the crescent form. CB15N is the parent displayed
    in Figure 3A. The deletion and overexpression strains are different experimental
    materials. The original study also discusses long helical cells.
  target_ids:
  - METPO:1000669
  evidence_ids:
  - source-6
  - source-5
  - source-2
- assessment_id: protein
  area: grounding
  topic: Which protein was checked
  outcome: supported
  summary: The reference protein bears the creS gene name and belongs to the NA1000
    or CB15N entry. The protein sequence provides identity. The phenotype rests on
    the bacterial comparisons.
  target_ids:
  - METPO:1000669
  evidence_ids:
  - source-8
  - source-2
- assessment_id: surface
  area: graph
  topic: What the envelope evidence establishes
  outcome: supported
  summary: An altered surface polymer disrupts curvature and appears to interfere
    with association. Figure 6 of the tomography study compares the band in CJW1430
    with detached bundles and controls. Its membrane contact remains unresolved.
  target_ids:
  - METPO:1000669
  evidence_ids:
  - source-4
  - source-7
- assessment_id: growth
  area: graph
  topic: How wall growth changes the outline
  outcome: supported
  summary: Figure 3F compares the extent of new wall material between opposite sides.
    Figures 2F and 2G distinguish gradual straightening during growth from simple
    relaxation. The mechanical model has stronger assumptions than the measurements
    require.
  target_ids:
  - METPO:1000669
  evidence_ids:
  - source-2
  - source-1
  - source-3
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 10 excerpt occurrences matched the retained sources. The manifest covers
    8 files, with 5 awaiting receipt verification, 3 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000669
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
findings: []
actions: []
links:
- research/crescent_shaped-causal-sources-2026-12-17.json
- research/crescent_shaped-causal-research-2026-12-17.md
- history/records/crescent_shaped/2026-12-17T093407Z-codex-dc2515.yaml
limitations:
- The cleared zones in Figure 3F compare two extreme shapes. They do not quantify
  a gradient in the wild-type population.
- The molecular connection between the filament and the envelope remains unresolved.
  Direct binding to membrane lipids has not been established.
- The unreviewed protein entry identifies the reference strain. Biophysical models
  cannot substitute for strain identity or measurements of growth.
tags:
- microbiology
- microbial-physiology
- crescent_shaped
- primary-evidence
```
