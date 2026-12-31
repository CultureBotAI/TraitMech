# Two chemical routes to microbial pigmentation

- Review: 20261218T121820Z-flexirubins-and-yeast-carotenoids
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T11:22:32Z
- Finished UTC: 2026-12-18T12:18:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

METPO defines pigmentation by the color of pigments produced by a microorganism. The two examples explain pigment production without assigning a uniform color to a cell, species or pathway.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base eb2e38bb42d453458527a8d0b94ed84f586127b4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1003021 | data/traits/morphology/pigmentation.yaml | maintained | pigmentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1003021 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1003021 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1003021 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1003021 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1003021 | The source check verified the ontology, 5 retained files and 15 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1003021 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1003021 | The live reference check passed for UniProtKB:A0A979G242. |
| live-abstract-attempt-1 | passed | False | METPO:1003021 | 13 absent from abstracts, 1 verified in abstracts. The papers give the substrate comparisons, pigment observations and structural limits in their full texts. The database entry establishes locus identity. |

## Scientific And Domain Assessments

### What the class covers

identity: supported. Targets: METPO:1003021.

The exact METPO definition applies to both the yellowish pigment reported for DSM 2588 and the yeast carotenoid. Neither example defines the whole class.

### How the substrate was resolved

grounding: supported. Targets: METPO:1003021.

The sequence record for Cpin_1853 carries a submitted histidine ammonia-lyase name. The biochemical study identifies the same locus as flxA and detects turnover of tyrosine with no detectable product from histidine.

### Where the pathway links end

graph: supported. Targets: METPO:1003021.

The bacterial route provides chorismate for aromatic amino acid synthesis. The yeast route supplies an isoprenoid precursor. Evidence from the two pigment producers supports the downstream steps independently.

### How precisely the products are known

grounding: supported. Targets: METPO:1003021.

The unresolved position in the flexirubin and the unspecified configuration of yeast astaxanthin justify class identifiers for the products.

### Source coverage and record history

provenance: supported. Targets: METPO:1003021.

All 15 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 5 external files. External file counts are 5 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1007/s11274-025-04264-3; https://pmc-oa-opendata.s3.amazonaws.com/PMC11802643.1/PMC11802643.1.xml — Figure 1 and common pathway section | supports | The bacterial shikimate pathway produces chorismate, a precursor common to the aromatic amino acids. |
| source-2 | doi:10.1111/1751-7915.12110; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3992019/fullTextXML — Figures 2 and 3 and the discussion of FlxA | supports | The authors associate Cpin_1853 with FlxA in DSM 2588. They find conversion of tyrosine to 4-coumaric acid and a strong preference for tyrosine over phenylalanine. |
| source-3 | source:uniprot:up000002215-cpin-1853-1877-json; https://rest.uniprot.org/uniprotkb/search — A0A979G242 | context_only | Cpin_1853 corresponds to the unreviewed entry A0A979G242, version 14, protein ACU59349.1. The submitted description suggests histidine whereas the paper measures a reaction with tyrosine. |
| source-4 | doi:10.4056/sigs.661199; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3035255/fullTextXML — Introduction | supports | The type strain UQM 2034 is the strain deposited as DSM 2588. |
| source-5 | doi:10.1186/s12864-015-1484-6; https://pmc-oa-opendata.s3.amazonaws.com/PMC4404605.1/PMC4404605.1.xml — Background | supports | The yeast relies on the mevalonate route for isopentenyl diphosphate. This compound is an upstream precursor of the carotenoid astaxanthin. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1003021, METPO:1000059 | supports | METPO defines pigmentation by the color of microbial pigments and places it under phenotype. The articles provide the examples. |

## Limits And Additional Notes

- The bacterial precursor review describes a general route to tyrosine. It does not trace the carbon from chorismate into the pigment of Chitinophaga.
- The product structure does not establish one ring position. The yeast study leaves astaxanthin stereochemistry open.
- The linked pathways supply precursor context. Evidence for the pigments comes from different organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T121820Z-flexirubins-and-yeast-carotenoids
kind: record
repository: culturebotai/TraitMech
title: Two chemical routes to microbial pigmentation
started_at: '2026-12-17T11:22:32Z'
finished_at: '2026-12-18T12:18:20Z'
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
summary: METPO defines pigmentation by the color of pigments produced by a microorganism.
  The two examples explain pigment production without assigning a uniform color to
  a cell, species or pathway.
source:
  git_revision: eb2e38bb42d453458527a8d0b94ed84f586127b4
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
    sha256: 6b98a29ce0385a2237cccf0d617aaf1c2cec8fa6e67d98bd542f56979dde8733
    role: context
  - path: app/discussions/data.js
    sha256: 6be134700e20415590d2fd09268d2aa62cf4bddf778d42a918372244b4a42d12
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: c63f0ea8a37f6e956273099304f081711f54582668de898ecc46dbe372e049d1
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/black_pigmented.yaml
    sha256: 11ac1bbd01f5b790ab576f0563d5ca7230157044418fa7ff663056e1430155b8
    role: context
  - path: data/traits/morphology/brown_pigmented.yaml
    sha256: 057f841f43827d2c7ca7d0dc14f507db93b36848233312ba91794634d609dce2
    role: context
  - path: data/traits/morphology/carotenoid_pigmentation.yaml
    sha256: ca2cc47c007dc713fb34592713ae37597cce7ea7e9e992fe4fc3653dcafb48f9
    role: context
  - path: data/traits/morphology/cream_pigmented.yaml
    sha256: 88296e5b60adb76645c8a59139d257f17229cdc1b9dc14b2ffaf2300ee1815f3
    role: context
  - path: data/traits/morphology/green_pigmented.yaml
    sha256: 5ba9198989943ad6dd9bbe3fd6784913dbe604a7a834b2897969e213c299e40f
    role: context
  - path: data/traits/morphology/orange_pigmented.yaml
    sha256: c341307a97d8bce0393b19a483bdb7149eccc328400db32c201cee8f0267c999
    role: context
  - path: data/traits/morphology/pigmentation.yaml
    sha256: 97d684c3b84255b45f4b0bb81f5298b035446832109332be8d2434fc584b0e88
    role: target
  - path: data/traits/morphology/pink_pigmented.yaml
    sha256: d55bf0dd003c205f6fc0e45b55a65e39078da72d9dae4e96dc4224b8231913f8
    role: context
  - path: data/traits/morphology/red_pigmented.yaml
    sha256: 06f752ff5d51a66b954622d57743a15d36436627c377d2afca96f34568455745
    role: context
  - path: data/traits/morphology/white_pigmented.yaml
    sha256: 6ee1ca3e31358cfb1009417d828a872c461acac925efa4029a89e4392bd52585
    role: context
  - path: data/traits/morphology/yellow_pigmented.yaml
    sha256: 997d78b3d1af071cd141b4d70bbd40036898c6887d87928acf70a60bb2692294
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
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
  - path: history/records/brown_pigmented/2026-08-31T061625Z-codex-a7eb5c.yaml
    sha256: 238f8d6a48322962cfd9ea5168e674427c2bf824158e7bf2ddff5cc449df61d4
    role: context
  - path: history/records/pigmentation/2026-12-18T112339Z-codex-2017d9.yaml
    sha256: 3e043eb7028e645127900c85be06c81d83ed31a62d1d7707b948e5ec9dfe9831
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4042b2ee89e04b219e682c1340ee8d86000670859ce026adabf99446dd993835
    role: context
  - path: pages/category/physiology.html
    sha256: 970a7ae40e18912640f064f9377dedbbe5dc6530c013bd835dade75d3998eded
    role: context
  - path: pages/data/traits.json
    sha256: 548e056b2945fd3d3930422fc54ecdad37dce507956449fc6eb423b1a49c56c6
    role: context
  - path: pages/traits/morphology/pigmentation.html
    sha256: 7680fb7caa466c3d0daecb4518ffbc3b3ca8719d0295ef0c1a68b316519b1e30
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: e6868d391c27c098db09d0562ade56526a3fd0c1ca7f8cc28fda5d7c8a83a97e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3d59c5403cba61ab46bbe207b9bc92b7d53d635b567d770c1438cbc35cd45f8c
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: bae77e4d3ea0beddee7778b02c6c7386a12537fe9bf03b2136ae5a79bd6d31dd
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 77684682aa84059c9a9d0bc722224e243bf0e63b989b2bf5b787fbea42575fc1
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4be3958f1297ecc6a7f83cc3bbad49e5ee3d8e7b7a38f5b4ba73e98fc633e66d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 8dba0698846a41e9cba2caa135640656ce3cdbb0060148a1345ee920eda1da45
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
    sha256: 8f3a2f45da514dd68f181136c8278cfec14ba5baaf94770b58316c7b3e71f2b6
    role: context
  - path: research/circular_colony-causal-sources-2026-12-16.json
    sha256: 6e002a83e56bf6804d5134936168c1b725cd95cd442027f9904092e2e0a344bf
    role: context
  - path: research/colony_morphology-causal-sources-2026-12-13.json
    sha256: 4979ba766909cb007f1ce89a8cb150d245f1f8a6cbf6dca0dfb86ac72e43b984
    role: context
  - path: research/colony_shape-causal-sources-2026-12-16.json
    sha256: a15b8bb81a55a0c7692739cb768504bbb2d368b4096f9320cf4a5f525b3c61f1
    role: context
  - path: research/conidiation-causal-curation-2026-12-10.md
    sha256: 8375633eed739d6fa0b0626cde9a2b90e7b7c8e1282e11bed18a4e8c0e2c1414
    role: context
  - path: research/eukaryotic_flagellar_autotomy-causal-research-2026-12-15.md
    sha256: eab3bb876587a96866dd3d2b4dab00920c3faf0b18520d1c3f7177ed839e4451
    role: context
  - path: research/eukaryotic_flagellar_autotomy-causal-sources-2026-12-15.json
    sha256: bccf8669c479ed79a554fd8c8be1b45766922fac57ac1642afabbef114123e5e
    role: context
  - path: research/eukaryotic_flagellar_resorption-causal-research-2026-12-15.md
    sha256: 72acf66834326c6fc194574ebaaf3017076efe540fa5861578ba7e51bd1d3762
    role: context
  - path: research/eukaryotic_flagellar_resorption-causal-sources-2026-12-15.json
    sha256: 297fbf4e099f631e16f9ea93350a6bdf61347bf26d3859753604e58a339af522
    role: context
  - path: research/gravitaxis-causal-research-2026-12-16.md
    sha256: ee44816809abf7b7ca3a6e2028b063d80174da8f4bddf4e36a40e51d4688bc2f
    role: context
  - path: research/gravitaxis-causal-sources-2026-12-16.json
    sha256: 9c72e97856358dd17b35fd9e399e5350fb12912040a0a8f218b5d26677e88e54
    role: context
  - path: research/gravitropism-causal-sources-2026-12-16.json
    sha256: 1e37391c5db10a15b0c0de0765c6bb3abdce3d142bf0422c041f2f2da706ccee
    role: context
  - path: research/gyrotaxis-causal-research-2026-12-16.md
    sha256: 92c7145da99687ca72fa5a5d99232afcf6acf08609c1b58d3196a26856bf15eb
    role: context
  - path: research/gyrotaxis-causal-sources-2026-12-16.json
    sha256: 84d1afa31963b0932596c0acaa176d56802602994f31a27909f61d40e9e2632a
    role: context
  - path: research/irregular_colony-causal-sources-2026-12-16.json
    sha256: b9ac5d71e5e3f49875c916273d919fd85b13139a033ee51b76d63ad4235c327b
    role: context
  - path: research/isogamy-causal-research-2026-12-16.md
    sha256: 4c252c9fe82d94b411bdd6ce7c7f47795da1cf893b4f116233c93fd6acca21b3
    role: context
  - path: research/isogamy-causal-sources-2026-12-16.json
    sha256: 4e46029d0bcbeea1a60368c5813c57616af7759e74ddf9354610eeb878387670
    role: context
  - path: research/methanol-causal-research-2026-12-11.md
    sha256: ad149711c7afec6c6e91994cdc2240fbbcb456d9348cc19ce92a60f20cf1d628
    role: context
  - path: research/palmelloid_formation-causal-research-2026-12-16.md
    sha256: cf9a3749a6ea440ef02873a93a2aa478030c8ae329941c5faf9f9e4afd5043aa
    role: context
  - path: research/palmelloid_formation-causal-sources-2026-12-16.json
    sha256: 34aef382ba3fc09d6bcb23a38c71eb8d4772b4152845a72ae21b746bb0833bf7
    role: context
  - path: research/pigmentation-causal-research-2026-12-18.md
    sha256: ef43933f3a30a6cc4756311b12049d47f948c4ff6ad07e9007b80587e67af2d7
    role: context
  - path: research/pigmentation-causal-sources-2026-12-18.json
    sha256: 1dd9ade09f8a211c5cf4f62b4a3d7328c0630821accf15dfc01d45e56766e7c6
    role: context
  - path: research/traits/environment/ionizing_radiation_tolerant-deep-research-falcon.md
    sha256: 4be48a7af3011dcce42622a6c2c9247bcce4d0c902aa64f5f7c9189ca8eb13e3
    role: context
  - path: research/traits/environment/temperature_delta_high-deep-research-falcon.md
    sha256: 47ca735bc337b91cbc2f794e30905ecd991b5f592073658cca827d830f2fc9d8
    role: context
  - path: research/traits/metabolism/phototrophy-deep-research-falcon.md
    sha256: dbe835193f5e1ad658c3fe8eed13835f68361eefa7e9c58a59c31dc48a55fc1f
    role: context
  - path: research/traits/morphology/black_pigmented-deep-research-falcon.md
    sha256: 996cc8ddb0ad2b46167a166b288c6859b0eafcacab1482b8729d6683ee68c7ed
    role: context
  - path: research/traits/morphology/brown_pigmented-deep-research-falcon.md
    sha256: 19eab53553ccd77ef00847637fd08667aca69b94bd178cb8fb6e43273bfbbbb8
    role: context
  - path: research/traits/morphology/carotenoid_pigmentation-deep-research-falcon.md
    sha256: 6b94d49b98f63fa704ef7e1b8804e8081e2a74e7bec1bf0b9bb9b83dee9ba4b0
    role: context
  - path: research/traits/morphology/cream_pigmented-deep-research-falcon.md
    sha256: 67e9a94a270c93fb7afbec220c184f693fdc48753e5e41b344802ccaf39bda58
    role: context
  - path: research/traits/morphology/green_pigmented-deep-research-falcon.md
    sha256: cc0ccc2616edb2c6102fd7eb0c135f788619b4236879c8bc01bbb7abfcd17e5e
    role: context
  - path: research/traits/morphology/orange_pigmented-deep-research-falcon.md
    sha256: 85f61d579b4b146fe4288024122038d17179e3a7ff7a8dd20b75e899482c4ab2
    role: context
  - path: research/traits/morphology/pigmentation-deep-research-falcon.md
    sha256: 6cf45098ce80fa55247394aa7cc236b8178cb8f7a83877648507b817426945cf
    role: context
  - path: research/traits/morphology/pink_pigmented-deep-research-falcon.md
    sha256: b96e0a4c72caaf483ebe898cff0f826ca8142f75ab344a939d3369ab81dcbfb0
    role: context
  - path: research/traits/morphology/red_pigmented-deep-research-falcon.md
    sha256: 082927c3bc4febfe79175bc2c99703efcd15b511def964e48784f6ae0b6d1010
    role: context
  - path: research/traits/morphology/white_pigmented-deep-research-falcon.md
    sha256: cdc88cd42cc53dbc53e588ac00890d6acb020fbf98e795194afca8142e051a82
    role: context
  - path: research/traits/morphology/yellow_pigmented-deep-research-falcon.md
    sha256: ce0a535524c98ca69dde36cdd7df0f386cc4f6d3c1c09ee2317f5fd20cd39b1d
    role: context
  - path: research/traits/physiology/bacterial_flagellar_filament_internalization-allocation.json
    sha256: a23cee3e54a2075352cdbf4032a972803044d664889cbcd62689d55762103a02
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/methylotrophic-deep-research-falcon.md
    sha256: f414682f212af2dd4734d557766726060dec61e91e85c03198ce2c4134fb806d
    role: context
  - path: research/traits/upper/material_entity-deep-research-falcon.md
    sha256: f7389b15e1f468504adec828b586473a199722b78cb1c74c9779e6611db7ba82
    role: context
  - path: research/traits/upper/quality-deep-research-falcon.md
    sha256: a8543742797449f921f8dd79c88866468b6fa20b9fe03cd040894289c1efe04c
    role: context
  - path: research/viscotaxis-causal-research-2026-12-16.md
    sha256: 06a3f85049c40ecdb8361f594a817825a793cc213062fd72bbd88f377d2bc0e0
    role: context
  - path: research/viscotaxis-causal-sources-2026-12-16.json
    sha256: a827cc5f3ac1d73378a22f582824286637f9a2ecdf603e98d5f43989da7c9b98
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
  - path: reviews/structured/20261025T130000Z-cycle4-stage5-remediated-records-review/review.yaml
    sha256: 0087f8dc82f87dd7b35ff332ba23bee3dfd476dd3ff6bad11a533ed359339612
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
  - path: scripts/add_eukaryotic_flagellar_resorption_trait.py
    sha256: e38fe2b7d91dd7a4d7e2e190b51cb3317094a8c69b2534ed098fb8417b2ae4ba
    role: context
  - path: scripts/add_fungal_appressorium_formation_trait.py
    sha256: fc62b168bc471ee8435ec132473845cfc76b324fcfdad20ab7390367f3628066
    role: context
  - path: scripts/add_fungal_arbuscule_formation_trait.py
    sha256: cf6b652d611c1326259ade640e3a729710d5cce22e6bdd7b59925f87dfce1098
    role: context
  - path: scripts/add_fungal_sclerotium_formation_trait.py
    sha256: 26d84dbf01ff3ea10c835aa6831441a6742097a1c8ea877d6e49b7e0dbeac7a9
    role: context
  - path: scripts/add_gravitropism_trait.py
    sha256: df2a50ede719c008e4315e15d17a750b4e373f1f0c6dc41f6fcb45f5a1cccd30
    role: context
  - path: scripts/add_isogamy_trait.py
    sha256: d83634b5ddf44f53f606e43a3ef47b169bb79d109d9edfe529ad53a02dda7b67
    role: context
  - path: scripts/add_photokinesis_trait.py
    sha256: 5a93e85001bed421a9e0ba1d9eb6f791e0bd17917310c9badf3c322251715154
    role: context
  - path: scripts/add_phototaxis_trait.py
    sha256: c13aa0a8d85f43fc8b20a44b38e7b92255e236b3c1e0d595e4c8f2439b7e5fd7
    role: context
  - path: scripts/add_phototropism_trait.py
    sha256: 0261eef289d46ee0cf2e0b03b76cb24e1167c904a0e1f615da27aa44dd80ab1e
    role: context
  - path: scripts/add_rheotropism_trait.py
    sha256: d388cbb67b65ae1a9cd3a9094ff0ae5daa7aed9ffb58622fce3dd578e02e9648
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
    role: context
  - path: scripts/add_viscotaxis_trait.py
    sha256: 639b40289488a88028d2a1a8362d437cc133fc1262520cbead84cdb49f37dda9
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
  - path: scripts/connect_morphology_graphs_183.py
    sha256: b60e8b3215115aae20beb4d99e18e17d84d71b3d8e1afa0f3cce7b3092c7abac
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_oxygen_senses.py
    sha256: 372e977a58ec6e17cdd45021c5849895142c67187eb29b995b8c39f0e899d2f3
    role: context
  - path: scripts/migrate_pathway_vs_process.py
    sha256: f236de7183048732e9001b7fac4367affff58d8b7a7d5c63286e6b058a4b38c2
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
  path: data/traits/morphology/pigmentation.yaml
  target_id: METPO:1003021
  label: pigmentation
  ownership_note: Trace one example from a measured pigment to visible cell color.
    Preserve the broader scope of microbial pigmentation.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1003021
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The older broad account combined multiple pigment families. The revised
      graph follows two examples and keeps the precursor links scoped to the steps
      they describe.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1003021
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1003021
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1003021
  command: uv run --offline python .temp/causal-20261210/inspect_pigmentseries_final_v1.py
    pigmentseries v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1003021
  command: uv run --offline python .temp/causal-20261210/verify_pigmentseries_products_v1.py
    pigmentseries v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 5 retained files and 15 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1003021
  command: uv run --offline python .temp/causal-20261210/verify_pigmentseries_origins_sources_v1.py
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
  - METPO:1003021
  command: uv run --offline python .temp/causal-20261210/check_pigmentseries_candidates_v1.py
    mycelia check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A979G242.
  target_ids:
  - METPO:1003021
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/coloram-canary-v2 --out .temp/causal-20261210/coloram-canary-uniprot-v2.tsv
    --accession A0A979G242
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 13 absent from abstracts, 1 verified in abstracts. The papers give the
    substrate comparisons, pigment observations and structural limits in their full
    texts. The database entry establishes locus identity.
  target_ids:
  - METPO:1003021
  command: just verify-snippets --record .temp/causal-20261210/coloram-record-draft-v2.yaml
    --out .temp/causal-20261210/coloram-live-snippets.tsv --delay 13
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1007/s11274-025-04264-3
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11802643.1/PMC11802643.1.xml
    — Figure 1 and common pathway section
  accessed_at: '2026-12-18T11:16:57.076498Z'
  support: supports
  summary: The bacterial shikimate pathway produces chorismate, a precursor common
    to the aromatic amino acids.
  snapshot_sha256: a0740db25c003164813462a7b21e4ea09d01fc32ac4ac3a5c57ed5cfa7dd23dd
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/1751-7915.12110
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3992019/fullTextXML
    — Figures 2 and 3 and the discussion of FlxA
  accessed_at: '2026-12-18T11:16:57.076498Z'
  support: supports
  summary: The authors associate Cpin_1853 with FlxA in DSM 2588. They find conversion
    of tyrosine to 4-coumaric acid and a strong preference for tyrosine over phenylalanine.
  snapshot_sha256: 46122c27c3f10aa855bcaff0912b0c5e9ad5485202041965ec3c9e876f0e46e8
- evidence_id: source-3
  kind: database
  reference: source:uniprot:up000002215-cpin-1853-1877-json
  locator: https://rest.uniprot.org/uniprotkb/search — A0A979G242
  accessed_at: '2026-12-18T11:16:57.076498Z'
  support: context_only
  summary: Cpin_1853 corresponds to the unreviewed entry A0A979G242, version 14, protein
    ACU59349.1. The submitted description suggests histidine whereas the paper measures
    a reaction with tyrosine.
  snapshot_sha256: bc3a19ab70824199b011bc76f0f06c43a73e07864e36503039798eb73cd37173
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.4056/sigs.661199
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3035255/fullTextXML
    — Introduction
  accessed_at: '2026-12-18T11:16:57.076498Z'
  support: supports
  summary: The type strain UQM 2034 is the strain deposited as DSM 2588.
  snapshot_sha256: 0b08e1be4b36e4770bdf365e95d1ea7e12bdd8ab318a2883b61b915d604f32ad
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1186/s12864-015-1484-6
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4404605.1/PMC4404605.1.xml
    — Background
  accessed_at: '2026-12-18T11:16:57.076498Z'
  support: supports
  summary: The yeast relies on the mevalonate route for isopentenyl diphosphate. This
    compound is an upstream precursor of the carotenoid astaxanthin.
  snapshot_sha256: 855e4f27ba40aebaac85d7c6003fcf0ffa132cf237aad12e4dca63f8bc91da64
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1003021, METPO:1000059
  accessed_at: '2026-12-18T11:16:57.076498Z'
  support: supports
  summary: METPO defines pigmentation by the color of microbial pigments and places
    it under phenotype. The articles provide the examples.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: color
  area: identity
  topic: What the class covers
  outcome: supported
  summary: The exact METPO definition applies to both the yellowish pigment reported
    for DSM 2588 and the yeast carotenoid. Neither example defines the whole class.
  target_ids:
  - METPO:1003021
  evidence_ids:
  - source-4
  - source-2
  - source-5
  - release-metpo
- assessment_id: protein
  area: grounding
  topic: How the substrate was resolved
  outcome: supported
  summary: The sequence record for Cpin_1853 carries a submitted histidine ammonia-lyase
    name. The biochemical study identifies the same locus as flxA and detects turnover
    of tyrosine with no detectable product from histidine.
  target_ids:
  - METPO:1003021
  evidence_ids:
  - source-3
  - source-2
  - release-metpo
- assessment_id: paths
  area: graph
  topic: Where the pathway links end
  outcome: supported
  summary: The bacterial route provides chorismate for aromatic amino acid synthesis.
    The yeast route supplies an isoprenoid precursor. Evidence from the two pigment
    producers supports the downstream steps independently.
  target_ids:
  - METPO:1003021
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - release-metpo
- assessment_id: compounds
  area: grounding
  topic: How precisely the products are known
  outcome: supported
  summary: The unresolved position in the flexirubin and the unspecified configuration
    of yeast astaxanthin justify class identifiers for the products.
  target_ids:
  - METPO:1003021
  evidence_ids:
  - source-2
  - source-5
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 15 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 5 external files. External file counts are 5 locally imported
    with publication pending. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - METPO:1003021
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - release-metpo
findings: []
actions: []
links:
- research/pigmentation-causal-sources-2026-12-18.json
- research/pigmentation-causal-research-2026-12-18.md
- history/records/pigmentation/2026-12-18T112339Z-codex-2017d9.yaml
limitations:
- The bacterial precursor review describes a general route to tyrosine. It does not
  trace the carbon from chorismate into the pigment of Chitinophaga.
- The product structure does not establish one ring position. The yeast study leaves
  astaxanthin stereochemistry open.
- The linked pathways supply precursor context. Evidence for the pigments comes from
  different organisms.
tags:
- microbiology
- microbial-physiology
- pigmentation
- primary-evidence
```
