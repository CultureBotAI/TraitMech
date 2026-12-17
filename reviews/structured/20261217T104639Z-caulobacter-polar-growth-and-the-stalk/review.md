# Growth of a stalk at one end of Caulobacter

- Review: 20261217T104639Z-caulobacter-polar-growth-and-the-stalk
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T00:44:42Z
- Finished UTC: 2026-12-17T10:46:39Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The projection is a stalk of the cell envelope in the CB15N lineage. Its length changes with nutrient availability. The comparison addresses one way of producing a tailed outline.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c2608852ddec8e1ee50a6e2fe42a6ee0e90b4ce3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000695 | data/traits/morphology/tailed_shaped.yaml | maintained | tailed shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000695 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000695 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000695 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000695 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000695 | The source check verified 20 retained files and 19 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000695 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000695 | The live reference check passed for UniProtKB:A0A0H3C7V4, UniProtKB:A0A0H3C4V7, UniProtKB:A0A0H3C9W3, UniProtKB:A0A0H3C8L7, UniProtKB:A0A0H3CDZ6, UniProtKB:A0A0H3CES2. |
| live-abstract-attempt-1 | failed | False | METPO:1000695 | 19 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000695 | 19 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000695 | 19 unresolved. The reference protein names, the strain table and the assignments of cells to figure panels were checked in the full publications and database entries. Several figure files and the supplementary table come from the same study. The live abstract service returned timeouts and HTTP 503 across 3 attempts. The final check left 3 references unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### What projects from the cell

identity: supported. Targets: METPO:1000695.

Billini and colleagues describe a tube of envelope layers arising at the pole that previously bore the flagellum. It lacks cytoplasm. The previous citation on inflammasomes offers no support. The other previous DOI returned HTTP 404 from Crossref and the alternative query failed. That does not establish that the intended review does not exist.

### Which results support localized growth

graph: supported. Targets: METPO:1000695.

Compared with the control, defects in MreB and RodZ change the distribution of wall label. RodZ depletion changes stalk length with little change in body length in Figure 9. The earlier study found general body defects with RodA depletion. Figure 13 of the later paper helps separate these phenotypes for MreB.

### Length and the position of a cell wall enzyme

graph: supported. Targets: METPO:1000695.

The two bactofilins help recruit PbpC. Removing BacA has the larger effect on length. In the later study the BacA comparison retains a polar focus of wall labeling. An independent experiment on the bud neck of Hyphomonas cannot stand in for this comparison.

### What the six protein records identify

grounding: supported. Targets: METPO:1000695.

The two studies place the experimental strains in the CB15N lineage. The parent proteins provide reference sequences. Five entries are unreviewed. Evidence of function comes from the experiments. The RodA and RodZ family assignments are specific to the named proteins. The bactofilins share a family and the PbpC family covers several enzymes.

### Source coverage and record history

provenance: supported. Targets: METPO:1000695.

All 19 excerpt occurrences matched the retained sources. The manifest covers 20 files, with 17 locally imported with publication pending, 3 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1007897; https://journals.plos.org/plosgenetics/article — Introduction and Figure 2 | supports | The stalk is an extension of the cell envelope. During phosphate limitation the stalk elongates and short-pulse labeling concentrates near its junction with the cell. The authors distinguish that pattern from residual remodeling in older material. |
| source-2 | source:plos:billini2019-prosthecate-fig2-png; https://journals.plos.org/plosgenetics/article/figure/image — Panels A and B | context_only | Label concentrates near the stalked pole. The stalk length distribution shifts markedly over time. Cell bodies also change length. |
| source-3 | source:plos:billini2019-prosthecate-fig9-png; https://journals.plos.org/plosgenetics/article/figure/image — Panels A and B | context_only | Both MreB and RodZ depletion shorten stalks. The RodZ group has a body length distribution close to wild type. The MreB group has shorter bodies. BacA-deficient cells retain stalks. |
| source-4 | source:plos:billini2019-prosthecate-fig11-png; https://journals.plos.org/plosgenetics/article/figure/image — Micrographs and profiles | context_only | Polar enrichment remains visible in cells lacking BacA and is less pronounced after MreB or RodZ depletion. The three panels use different intensity scales. |
| source-5 | source:plos:billini2019-prosthecate-fig12-png; https://journals.plos.org/plosgenetics/article/figure/image — RodZ, MreB and BacA columns | context_only | In the treatment shown the BacA reporter retains a pronounced focus near the stalked pole. The RodZ and MreB reporters have different patterns. |
| source-6 | source:plos:billini2019-prosthecate-fig13-png; https://journals.plos.org/plosgenetics/article/figure/image — Panels C and D | context_only | The cells retain curvature and lack a visible elongated stalk. The authors distinguish this phenotype from severe disruption of general cell shape. |
| source-7 | source:plos:billini2019-prosthecate-table5-docx; https://journals.plos.org/plosgenetics/article/file — CB15N, CJW2747, LS3809, MAB238 and MT257 rows | context_only | The table identifies CB15N as the synchronizable wild type and places the RodZ, MreB and BacA comparisons in that background. |
| source-8 | source:uniprot:prosthecate-mreb-rodz-baca-json; https://rest.uniprot.org/uniprotkb/search — A0A0H3C7V4 and A0A0H3C4V7 | context_only | The reviewed MreB entry identifies CCNA_01612. The unreviewed RodZ entry identifies CCNA_00893. Both refer to taxon 565050 and proteome UP000001364. A third result belongs to another taxon and is excluded. |
| source-9 | source:interpro:IPR004753-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004753/ — IPR004753 metadata | context_only | This family is specific to MreB. The taxon-matched reference protein lists this family. |
| source-10 | source:interpro:IPR050400-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050400/ — IPR050400 metadata | context_only | This family identifies RodZ. The reference entry also has broader annotations that are not used for family identity. |
| source-11 | doi:10.1128/jb.187.2.544-553.2005; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, RodA | context_only | The authors describe changes in both stalk and cell body and a defect in stalk elongation. |
| source-12 | doi:10.1128/jb.187.2.544-553.2005; https://pmc.ncbi.nlm.nih.gov/articles/PMC543564/ — Results and Figure 2 caption | supports | The predivisional comparison reports stalks in 55% of 67 controls and stalk-like projections in 6% of 87 cells depleted of RodA. The groups differ in body shape as well. The two descriptions of the protrusions are not equivalent measures of a normal stalk. |
| source-13 | doi:10.1038/emboj.2009.358; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, two paralogues | context_only | The Caulobacter assembly forms near the pole with the stalk. The authors distinguish it from structures observed in other bacteria. |
| source-14 | doi:10.1038/emboj.2009.358; https://www.embopress.org/doi/full/10.1038/emboj.2009.358 — Figure 1 and strain description | supports | Both BacA and BacB were detected near the stalked pole. The authors place all Caulobacter strains in the CB15N lineage and give NA1000 as its other designation. |
| source-15 | doi:10.1146/annurev-cellbio-101011-155745; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title, DOI and abstract | context_only | This DOI identifies a review of inflammasomes. Its abstract concerns immune signaling. The record does not substantiate the statement about polar cell wall growth or a bacterial width category. |
| source-16 | source:uniprot:caulobacter-na1000-roda-baca-bacb-pbpc-json; https://rest.uniprot.org/uniprotkb/search — RodA and PbpC | context_only | A0A0H3C9W3 is the product of rodA, also called mrdB. It lists a RodA-specific entry in addition to the broader FtsW/RodA group. A0A0H3CES2 is the product of pbpC. Its domain matches are shared with other enzymes. |
| source-17 | source:interpro:IPR011923; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011923/ — Family name and protein cross-references | context_only | IPR011923 covers RodA and MrdB. The NA1000 protein carries this family and a broader FtsW/RodA match. The specific family retains the RodA distinction. |
| source-18 | source:interpro:IPR007607; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007607/ — Family metadata and the two UniProt entries | context_only | The family annotation covers both NA1000 proteins. It cannot resolve one paralogue within the pair. Their shared identity is useful for the collective scaffolding role described in the original study. |
| source-19 | source:interpro:IPR050396; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050396/ — Name, type and membership | context_only | The family covers the combined activities of several cell wall enzymes. The NA1000 PbpC entry carries this family annotation. The family alone does not distinguish PbpC among the bifunctional enzymes. |
| source-20 | doi:10.7554/elife.86577; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, experimental organism | context_only | The study identifies the budding bacterium Hyphomonas neptunium. It describes a dynamic pattern at the stalk base and bud neck and a defect in growth restriction. Those results are specific to this organism. |

## Limits And Additional Notes

- RodA and MreB also affect the cell body. Their depletion does not isolate a dedicated mechanism for initiating the stalk.
- A polar pattern of wall labeling can persist despite short stalks. Differences in scale across images preclude comparing their absolute intensities.
- The experiments establish recruitment of PbpC and an effect on length. The contribution of a particular enzymatic activity remains unresolved.
- A reference about inflammasomes was unrelated. The other previous definition citation could not be verified. The earlier claim about spatial restriction of growth concerned Hyphomonas.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T104639Z-caulobacter-polar-growth-and-the-stalk
kind: record
repository: culturebotai/TraitMech
title: Growth of a stalk at one end of Caulobacter
started_at: '2026-12-17T00:44:42Z'
finished_at: '2026-12-17T10:46:39Z'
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
summary: The projection is a stalk of the cell envelope in the CB15N lineage. Its
  length changes with nutrient availability. The comparison addresses one way of producing
  a tailed outline.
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
    role: context
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b69e05a49828df0d98d40a32268705aecf0534954683c82f9ee55c59243058f7
    role: target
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
  - path: history/records/tailed_shaped/2026-12-10T200504Z-codex-aaac89.yaml
    sha256: 8a1dfb323226321565f863bb5d8e582d54891b927f06b7727a6ea9988826ed6d
    role: context
  - path: history/records/tailed_shaped/2026-12-17T093414Z-codex-02d110.yaml
    sha256: c42dce259dee8a98b2a5a5f42fbf163ee360eab8e0e491045d812cb721803794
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
  - path: pages/traits/morphology/tailed_shaped.html
    sha256: 3c464a04e41b1a78b37c2b6fcd45afae5144c576e32048b8d16a2bbafcb1205f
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
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/tailed_shaped-causal-research-2026-12-17.md
    sha256: cdd53313818def660e23af2211f2b1363fcc2d2d155ec1093cf0093e8dc730f7
    role: context
  - path: research/tailed_shaped-causal-sources-2026-12-17.json
    sha256: f267deedd5940d58bda942b1836a8b96888a047d738dd1f267b70ad264023092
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
  path: data/traits/morphology/tailed_shaped.yaml
  target_id: METPO:1000695
  label: tailed shaped
  ownership_note: Distinguish where a Caulobacter stalk originates from the evidence
    for its extension and the organization of its base.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000695
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The graph excludes other kinds of appendages and the bud neck of Hyphomonas.
      No inference about a tail used for propulsion follows from this example.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000695
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000695
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000695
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
  - METPO:1000695
  command: uv run --offline python .temp/causal-20261210/verify_polarshape_products_v1.py
    polarshape v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 20 retained files and 19 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000695
  command: uv run --offline python .temp/causal-20261210/verify_polarshape_stalk_sources_v1.py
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
  - METPO:1000695
  command: uv run --offline python .temp/causal-20261210/check_polarshape_candidates_v1.py
    polarshape check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A0H3C7V4, UniProtKB:A0A0H3C4V7,
    UniProtKB:A0A0H3C9W3, UniProtKB:A0A0H3C8L7, UniProtKB:A0A0H3CDZ6, UniProtKB:A0A0H3CES2.
  target_ids:
  - METPO:1000695
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/prostheel-canary --out .temp/causal-20261210/prostheel-canary-uniprot.tsv
    --accession A0A0H3C7V4 --accession A0A0H3C4V7 --accession A0A0H3C9W3 --accession
    A0A0H3C8L7 --accession A0A0H3CDZ6 --accession A0A0H3CES2
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 19 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000695
  command: just verify-snippets --record .temp/causal-20261210/prostheel-record-draft.yaml
    --out .temp/causal-20261210/prostheel-live-snippets.tsv --delay 123
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 19 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1000695
  command: just verify-snippets --record .temp/causal-20261210/prostheel-record-draft.yaml
    --out .temp/causal-20261210/prostheel-live-snippets-v2.tsv --delay 252
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 19 unresolved. The reference protein names, the strain table and the assignments
    of cells to figure panels were checked in the full publications and database entries.
    Several figure files and the supplementary table come from the same study. The
    live abstract service returned timeouts and HTTP 503 across 3 attempts. The final
    check left 3 references unresolved. The retained sources provide the evidence
    for the excerpts.
  target_ids:
  - METPO:1000695
  command: just verify-snippets --record .temp/causal-20261210/prostheel-record-draft.yaml
    --out .temp/causal-20261210/prostheel-live-snippets-v3.tsv --delay 381
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1007897
  locator: https://journals.plos.org/plosgenetics/article — Introduction and Figure
    2
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: supports
  summary: The stalk is an extension of the cell envelope. During phosphate limitation
    the stalk elongates and short-pulse labeling concentrates near its junction with
    the cell. The authors distinguish that pattern from residual remodeling in older
    material.
  snapshot_sha256: e07073842b5ea81a0f3281d26444f7716da203e8be4201ae2b92f7d9da3383c7
- evidence_id: source-2
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig2-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image — Panels A
    and B
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: Label concentrates near the stalked pole. The stalk length distribution
    shifts markedly over time. Cell bodies also change length.
  snapshot_sha256: fd679aa62a322a1eac2041e9419ca95a3843477a27fccc96c4feb4ebc1871d8c
- evidence_id: source-3
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig9-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image — Panels A
    and B
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: Both MreB and RodZ depletion shorten stalks. The RodZ group has a body
    length distribution close to wild type. The MreB group has shorter bodies. BacA-deficient
    cells retain stalks.
  snapshot_sha256: 5a0c156a92c81f1353e4974ff258ed9f5299e70db953705572608e37826259bc
- evidence_id: source-4
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig11-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image — Micrographs
    and profiles
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: Polar enrichment remains visible in cells lacking BacA and is less pronounced
    after MreB or RodZ depletion. The three panels use different intensity scales.
  snapshot_sha256: aa98807dea61233602f08339d3f30d25e0659ebbaa1ffcc3c501d3e4fa7c1652
- evidence_id: source-5
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig12-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image — RodZ, MreB
    and BacA columns
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: In the treatment shown the BacA reporter retains a pronounced focus near
    the stalked pole. The RodZ and MreB reporters have different patterns.
  snapshot_sha256: 8598db4580428e62669d1379891cf735a249ea412682b8dbd9f0915107000a48
- evidence_id: source-6
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig13-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image — Panels C
    and D
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The cells retain curvature and lack a visible elongated stalk. The authors
    distinguish this phenotype from severe disruption of general cell shape.
  snapshot_sha256: f8023e9ccb87609d454a98f635155016e17b593913d57816d999f92ebf821876
- evidence_id: source-7
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-table5-docx
  locator: https://journals.plos.org/plosgenetics/article/file — CB15N, CJW2747, LS3809,
    MAB238 and MT257 rows
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The table identifies CB15N as the synchronizable wild type and places the
    RodZ, MreB and BacA comparisons in that background.
  snapshot_sha256: ea8dce59df5650dcf860fe9f2b52aaa6f281e5d833484448d7350a7c9e6b2b87
- evidence_id: source-8
  kind: database
  reference: source:uniprot:prosthecate-mreb-rodz-baca-json
  locator: https://rest.uniprot.org/uniprotkb/search — A0A0H3C7V4 and A0A0H3C4V7
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The reviewed MreB entry identifies CCNA_01612. The unreviewed RodZ entry
    identifies CCNA_00893. Both refer to taxon 565050 and proteome UP000001364. A
    third result belongs to another taxon and is excluded.
  snapshot_sha256: cd7452cce74edce25f39b39b93e43e27f86c61106d7d2c0c294d912ad2f2a48c
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR004753-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004753/ — IPR004753
    metadata
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: This family is specific to MreB. The taxon-matched reference protein lists
    this family.
  snapshot_sha256: 1d0af5aabc6e7827f73d96c64e57b00dd3084071e79d23b07a407bcc700540d7
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR050400-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050400/ — IPR050400
    metadata
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: This family identifies RodZ. The reference entry also has broader annotations
    that are not used for family identity.
  snapshot_sha256: 1203fa4b425ea0415a7e81e158110650f8ccd47530045779140144e678dc6362
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/jb.187.2.544-553.2005
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, RodA
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The authors describe changes in both stalk and cell body and a defect in
    stalk elongation.
  snapshot_sha256: b43e5e48e792e2d83025e7e2c36418fd00a2d6012e74f00cd59121693102ba87
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/jb.187.2.544-553.2005
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC543564/ — Results and Figure 2
    caption
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: supports
  summary: The predivisional comparison reports stalks in 55% of 67 controls and stalk-like
    projections in 6% of 87 cells depleted of RodA. The groups differ in body shape
    as well. The two descriptions of the protrusions are not equivalent measures of
    a normal stalk.
  snapshot_sha256: b8a3b64ee0cfc8261996eb79ee80d5ba8ed648244cad79bc6bf13c51e1860bad
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1038/emboj.2009.358
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, two
    paralogues
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The Caulobacter assembly forms near the pole with the stalk. The authors
    distinguish it from structures observed in other bacteria.
  snapshot_sha256: b1fae5f35b271679a22cf0f7ea4f7c486f69ac276ec4b74e6723f8778c1aac06
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1038/emboj.2009.358
  locator: https://www.embopress.org/doi/full/10.1038/emboj.2009.358 — Figure 1 and
    strain description
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: supports
  summary: Both BacA and BacB were detected near the stalked pole. The authors place
    all Caulobacter strains in the CB15N lineage and give NA1000 as its other designation.
  snapshot_sha256: 706ad5dced4608c52a622e152a13cfda654d014fb3d0177396ba9558f494c173
- evidence_id: source-15
  kind: authority
  reference: doi:10.1146/annurev-cellbio-101011-155745
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title, DOI and
    abstract
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: This DOI identifies a review of inflammasomes. Its abstract concerns immune
    signaling. The record does not substantiate the statement about polar cell wall
    growth or a bacterial width category.
  snapshot_sha256: 86fb400a10e8d8b0870a38adf9e837966ed778be4ef280fd884071a5ec903ffc
- evidence_id: source-16
  kind: database
  reference: source:uniprot:caulobacter-na1000-roda-baca-bacb-pbpc-json
  locator: https://rest.uniprot.org/uniprotkb/search — RodA and PbpC
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: A0A0H3C9W3 is the product of rodA, also called mrdB. It lists a RodA-specific
    entry in addition to the broader FtsW/RodA group. A0A0H3CES2 is the product of
    pbpC. Its domain matches are shared with other enzymes.
  snapshot_sha256: 722e759846bd3e8bda6e144ebd1baf9fb89afd5bcbf217ade52ae979592af215
- evidence_id: source-17
  kind: database
  reference: source:interpro:IPR011923
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011923/ — Family name
    and protein cross-references
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: IPR011923 covers RodA and MrdB. The NA1000 protein carries this family
    and a broader FtsW/RodA match. The specific family retains the RodA distinction.
  snapshot_sha256: ecbfcfdb2b6fdd205791fa483e71917fd2c85be8de87f8610fa93a077f2d6a41
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR007607
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007607/ — Family metadata
    and the two UniProt entries
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The family annotation covers both NA1000 proteins. It cannot resolve one
    paralogue within the pair. Their shared identity is useful for the collective
    scaffolding role described in the original study.
  snapshot_sha256: db369b161487e9f29257a64ff6a44a2d774be7c999258913ca7a8b31efb7b354
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR050396
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050396/ — Name, type
    and membership
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The family covers the combined activities of several cell wall enzymes.
    The NA1000 PbpC entry carries this family annotation. The family alone does not
    distinguish PbpC among the bifunctional enzymes.
  snapshot_sha256: 4668cdb6dc2074e00029853bc1b7b06ffeb4746589ca60d7ff5a94ab65047282
- evidence_id: source-20
  kind: primary_source
  reference: doi:10.7554/elife.86577
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, experimental
    organism
  accessed_at: '2026-12-17T09:32:28.325764Z'
  support: context_only
  summary: The study identifies the budding bacterium Hyphomonas neptunium. It describes
    a dynamic pattern at the stalk base and bud neck and a defect in growth restriction.
    Those results are specific to this organism.
  snapshot_sha256: 97af9d171647cf5b5e95ade703b68d66996cf7febbdf077412cb61c0c6408675
assessments:
- assessment_id: shape
  area: identity
  topic: What projects from the cell
  outcome: supported
  summary: Billini and colleagues describe a tube of envelope layers arising at the
    pole that previously bore the flagellum. It lacks cytoplasm. The previous citation
    on inflammasomes offers no support. The other previous DOI returned HTTP 404 from
    Crossref and the alternative query failed. That does not establish that the intended
    review does not exist.
  target_ids:
  - METPO:1000695
  evidence_ids:
  - source-1
  - source-15
- assessment_id: wall
  area: graph
  topic: Which results support localized growth
  outcome: supported
  summary: Compared with the control, defects in MreB and RodZ change the distribution
    of wall label. RodZ depletion changes stalk length with little change in body
    length in Figure 9. The earlier study found general body defects with RodA depletion.
    Figure 13 of the later paper helps separate these phenotypes for MreB.
  target_ids:
  - METPO:1000695
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-6
  - source-1
  - source-11
  - source-12
- assessment_id: assembly
  area: graph
  topic: Length and the position of a cell wall enzyme
  outcome: supported
  summary: The two bactofilins help recruit PbpC. Removing BacA has the larger effect
    on length. In the later study the BacA comparison retains a polar focus of wall
    labeling. An independent experiment on the bud neck of Hyphomonas cannot stand
    in for this comparison.
  target_ids:
  - METPO:1000695
  evidence_ids:
  - source-13
  - source-14
  - source-4
  - source-5
  - source-20
- assessment_id: reference
  area: grounding
  topic: What the six protein records identify
  outcome: supported
  summary: The two studies place the experimental strains in the CB15N lineage. The
    parent proteins provide reference sequences. Five entries are unreviewed. Evidence
    of function comes from the experiments. The RodA and RodZ family assignments are
    specific to the named proteins. The bactofilins share a family and the PbpC family
    covers several enzymes.
  target_ids:
  - METPO:1000695
  evidence_ids:
  - source-7
  - source-14
  - source-8
  - source-16
  - source-9
  - source-10
  - source-17
  - source-18
  - source-19
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 19 excerpt occurrences matched the retained sources. The manifest covers
    20 files, with 17 locally imported with publication pending, 3 awaiting receipt
    verification. Each record has its own event history and a linked source revision.
    The check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000695
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
findings: []
actions: []
links:
- research/tailed_shaped-causal-sources-2026-12-17.json
- research/tailed_shaped-causal-research-2026-12-17.md
- history/records/tailed_shaped/2026-12-17T093414Z-codex-02d110.yaml
limitations:
- RodA and MreB also affect the cell body. Their depletion does not isolate a dedicated
  mechanism for initiating the stalk.
- A polar pattern of wall labeling can persist despite short stalks. Differences in
  scale across images preclude comparing their absolute intensities.
- The experiments establish recruitment of PbpC and an effect on length. The contribution
  of a particular enzymatic activity remains unresolved.
- A reference about inflammasomes was unrelated. The other previous definition citation
  could not be verified. The earlier claim about spatial restriction of growth concerned
  Hyphomonas.
tags:
- microbiology
- microbial-physiology
- tailed_shaped
- primary-evidence
```
