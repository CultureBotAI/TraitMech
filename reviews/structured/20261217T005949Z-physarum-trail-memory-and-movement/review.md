# How a plasmodium uses the path it leaves behind

- Review: 20261217T005949Z-physarum-trail-memory-and-movement
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T19:18:50Z
- Finished UTC: 2026-12-17T00:59:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

An advancing plasmodium deposits a spatial trace that can bias later movement. The cell mechanics studies explain how the plasmodium moves. The behavioural studies test whether a previous passage affects later exploration.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 27bfe814c4223fb6606c10751ddb0a562a70d720.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000715 | data/traits/physiology/extracellular_trail_based_spatial_memory.yaml | maintained | extracellular-trail-based spatial memory |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000715 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000715 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000715 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000715 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000715 | The source check verified 9 retained files and 11 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000715 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000715 | The live reference check passed for UniProtKB:P02576. |
| live-abstract-attempt-1 | passed | False | traitmech:000715 | 4 absent from abstracts, 2 unresolved, 5 verified in abstracts. The abstract service did not resolve the two 2017 excerpts. Both occur in the abstract on PDF page 2 of the author-hosted copy. Another four excerpts occur outside indexed abstracts. Every passage was checked directly in the corresponding retained article or PubMed XML. |

## Scientific And Domain Assessments

### What the trace records

identity: supported. Targets: traitmech:000715.

A moving plasmodium leaves slime. Later route choice depends on its distribution. Rounding a barrier, attaining a target and the time taken by successful cells are distinct endpoints.

### Mechanical contribution to movement

graph: supported. Targets: traitmech:000715.

The imaging study distinguishes a cortical system from internal fibrils. The traction observations support a contribution of force distribution to net movement. The studies do not measure trail recognition.

### How a previous path affects the next choice

graph: supported. Targets: traitmech:000715.

The blank arm was preferred over one with slime, and uniform coating impaired navigation in some settings. The trajectories include crossings. The 2024 group sizes and a 2017 statistical comparison remain uncertain.

### What protein and species identities resolve

grounding: supported. Targets: traitmech:000715.

The reviewed actin entry agrees with the organism search. The current species name covers the name used in the assay. Expression data concern the motile stage without assigning any individual locus a sensory function.

### Source coverage and record history

provenance: supported. Targets: traitmech:000715.

All 11 excerpt occurrences matched the retained sources. The manifest covers 9 files, with 9 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:5791-actins-and-myosins-json; https://rest.uniprot.org/uniprotkb/search — P02576 and P24263 | context_only | UniProt distinguishes the reviewed plasmodial actin sequence from the spherule isoform. The former is assigned to three named loci. |
| source-2 | source:uniprot:P02576-json; https://rest.uniprot.org/uniprotkb/P02576.json — P02576 entry 103, sequence 2 | context_only | UniProt annotates a 376-residue plasmodial actin of taxon 5791, with ARDA, ARDB and ARDC under one accession. |
| source-3 | source:uniprot:taxonomy-5791-json; https://rest.uniprot.org/taxonomy/5791.json — Taxon 5791, scientific name and synonyms | context_only | The species with the current name Badhamia polycephala includes Physarum polycephalum, the name used by the experimental studies. |
| source-4 | doi:10.1073/pnas.2312611121; https://pmc.ncbi.nlm.nih.gov/articles/PMC10990088/ — Results on run and tumble motion, Fig. 2A and E | supports | Recorded plasmodia usually avoided previous paths. Trail width was approximated from plasmodium width. Neither a repellent molecule nor a sensor was identified. |
| source-5 | doi:10.1073/pnas.1215037109; https://pmc.ncbi.nlm.nih.gov/articles/PMC3491460/ — Introduction and Fig. 1 caption | supports | A moving plasmodium leaves extracellular material where it has travelled. The reported chemical description is background. |
| source-6 | doi:10.1088/1361-6463/aa87df; https://chrisrreid.wordpress.com/wp-content/uploads/2017/11/hc3a4nsel-gretel-and-the-slime-mould.pdf — Printed page 1, abstract | supports | The authors considered movement through environments of different complexity when spatial contrasts in extracellular slime were available or masked. |
| source-7 | doi:10.1098/rsif.2015.0099; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, traction measurements on excised fragments | supports | Force transmission was concentrated at cortical attachment sites, with an additional contribution of fibrils depending on shape. |
| source-8 | doi:10.1089/dna.1.1988.7.317; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison of coding regions | supports | The study reports that ardB and ardC encode the same abundant actin. Differences in their nucleotide sequences do not imply two distinct protein products. |
| source-9 | doi:10.1007/bf00214663; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, fluorescence over time | supports | Cortical contraction and relaxation tracked streaming and volume changes. The authors interpret this network as an important source of motive force. |

## Limits And Additional Notes

- Uniform coating can affect the substrate in addition to masking trail contrasts. A choice between coated and uncoated arms cannot establish individual self-recognition.
- The official species name and synonym agree across the protein and taxonomy entries. The choice assay does not identify a strain or the original collection site.
- The 2017 article pairs one statistic with different probabilities. The 2024 article reports conflicting group sizes. Neither discrepancy was resolved by rereading the sources.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T005949Z-physarum-trail-memory-and-movement
kind: record
repository: culturebotai/TraitMech
title: How a plasmodium uses the path it leaves behind
started_at: '2026-12-16T19:18:50Z'
finished_at: '2026-12-17T00:59:49Z'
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
summary: An advancing plasmodium deposits a spatial trace that can bias later movement.
  The cell mechanics studies explain how the plasmodium moves. The behavioural studies
  test whether a previous passage affects later exploration.
source:
  git_revision: 27bfe814c4223fb6606c10751ddb0a562a70d720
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
    sha256: 1181020d333b15463dc69dc742ee577cfd11c1812d2f369b0ff8f1af143612fe
    role: context
  - path: app/dashboard/priority.json
    sha256: 8f2627b44ed408e0d58bedf180a90c2fa2353869afd3474ba14bb7eb8441927b
    role: context
  - path: app/discussions/data.js
    sha256: d9cd8c894536d056239caa2d3cd26ea016edc96be904bbd934ec0e3f42c03922
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/cyanobacterial_multiseriate_trichome_formation.yaml
    sha256: e48c91aaa44eaa6dd60e0a27d3bb1c22d5cd23e27a4010ab2498be7745022b92
    role: context
  - path: data/traits/other/circular_colony.yaml
    sha256: 55aebc8512d2e0d7add9a2a3a2183176a81a7201ca30a622a715226046c2a789
    role: context
  - path: data/traits/other/colony_morphology.yaml
    sha256: 02a131c2b229cbba250a297e6a41d31c37445b9ec45b8632464be5240f585316
    role: context
  - path: data/traits/other/colony_shape.yaml
    sha256: 4c3c728b95faaf4be5a3d5f2fb98a5da50a3d366aa83850dfe4c70f4552b6fb5
    role: context
  - path: data/traits/other/epibiont_phenotype.yaml
    sha256: 4ce8136c4a7e707e2883daf1d3d1dd38008d1bc03a3985b5cb572380f1d7773e
    role: context
  - path: data/traits/other/fried_egg_shaped_colony.yaml
    sha256: f8dc584c554b92e35593935d154943d73d8396ad9be0f1806f4614e17eb5652f
    role: context
  - path: data/traits/other/irregular_colony.yaml
    sha256: be82c79f16886379fb7f0642935dfeb9a482803ae477f25ff003a868fe2879ac
    role: context
  - path: data/traits/other/punctiform_colony.yaml
    sha256: 004a70bf223a6e188097e0d9fc46d81ee94cb6fa6c981ae0c7859d8587b30bbc
    role: context
  - path: data/traits/other/rhizoid_colony.yaml
    sha256: b8501e1c7eededbfe50a03f6cb11e81db1872431bf66cd64566ed6cb83f9934d
    role: context
  - path: data/traits/physiology/cue_triggered_environmental_anticipation.yaml
    sha256: 4ea08c03cb6404a831f8990068ed3377fc08501dd1dbdb6cb52f42028962d9f8
    role: context
  - path: data/traits/physiology/extracellular_trail_based_spatial_memory.yaml
    sha256: f482b18fe3e1514b38f96f743cc7d06bd8c1f4ac13b98d3d1809896eec25a9b8
    role: target
  - path: data/traits/physiology/isogamy.yaml
    sha256: b3ceea7ae0ca74edb7155f3f85a475f04f22fe2093e49ee914dc998951c6ee0e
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
  - path: history/records/circular_colony/2026-09-11T115241Z-codex-af631d.yaml
    sha256: 9fe0dd5166247408a5292fa714abc39ef664487553f8dd15badc918f6a5b2f4d
    role: context
  - path: history/records/colony_shape/2026-09-11T113523Z-codex-521b15.yaml
    sha256: 372ca151a5932b9503364e308000a2bd0423dc0df03b0b26330eb59df74bbcb2
    role: context
  - path: history/records/cue_triggered_environmental_anticipation/2026-10-12T050936Z-codex-b6287b.yaml
    sha256: ab816444e06df679ba1a5a97596f4c8917850a6338ba281bad62d8bb07bf3736
    role: context
  - path: history/records/cyanobacterial_multiseriate_trichome_formation/2026-10-08T074944Z-codex-9157dc.yaml
    sha256: 6d3782503af335e5d04784595c666584919c68134b9d74361d1d94208fbb50a9
    role: context
  - path: history/records/epibiont_phenotype/2026-09-11T092043Z-codex-13273f.yaml
    sha256: 017bbd44bb8a76a3466dcea7caaaa9b3f4029e8aad1574f978bd14d73450af33
    role: context
  - path: history/records/extracellular_trail_based_spatial_memory/2026-10-13T064512Z-codex-64c936.yaml
    sha256: 48a433d49659a32e3bfc02672a050d6ade947d8d24b8e2b8d55fc17d3125b476
    role: context
  - path: history/records/extracellular_trail_based_spatial_memory/2026-12-16T235654Z-codex-337290.yaml
    sha256: 899070d2326d35a427d0d949ea4512fef8293689e3d176f3d5d2dd85a1277c5a
    role: context
  - path: history/records/irregular_colony/2026-09-11T121238Z-codex-2b674d.yaml
    sha256: 71fc8d26713bc5d6e6b5a4f4934f6f0ff6711e1d56df3a0573c01386f9863d93
    role: context
  - path: history/records/isogamy/2026-10-05T115429Z-codex-1e0bc7.yaml
    sha256: 84bb3e78c5dae18f16f90d45bdfa6f66b584897487af8e97275c502383964a5c
    role: context
  - path: history/records/punctiform_colony/2026-09-11T131939Z-codex-04a7a3.yaml
    sha256: a03a313b0dd091055cc8e87d28345b9632aa113ccc6570ed72098feefda0c71d
    role: context
  - path: history/records/rhizoid_colony/2026-09-11T124801Z-codex-6fa972.yaml
    sha256: e729c6f13e4fb5cfed534e6b47f393f2c0b9fde219a62cc267594bbefff2fe05
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 2bac05f517fa9a8387309d91e823f6ba2d280b0afa1c424b6e3dccba6dd557a5
    role: context
  - path: pages/category/physiology.html
    sha256: 3aab6b7d5f81a6ec8efa17a49b43afc787240f886426a5381e3f9c7089abf822
    role: context
  - path: pages/data/traits.json
    sha256: 30f4977afcff13c8ef82f9686030b3864b69e0bb2f1083e556422b1b10d8e14c
    role: context
  - path: pages/traits/physiology/extracellular_trail_based_spatial_memory.html
    sha256: 3bf36aa19606baecffb9ceaebae711401853621656b7ef62fb3a8e2de6f16e61
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 08c94cde6f1b17d43d8775791f56a1a37cdb05a42fb28feaddf9e286db639ecc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9ebd7f002e9d954fc465f64192a69b2ef90a46726046ce640a3555043949276f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0589fd284b4dc60edc3c5873ce618420ee8f9d56bd80e5611bc296e550921705
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a3e696f4155a4779deb79b390ec4b64554229d4b7692771f3e17dcdf32cf8fdc
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e2581d27536e0630e8cd91273fe7f7ba53999fb6cea52f76000384c22f212fa9
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6f4dec928f80d18c256f02c365f832eda38a38642c69258321820fdb102a6529
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f01475804fe8d10545d0400d4aab3e5037def0cfe424b85a55fc6d38dfaf7dc3
    role: context
  - path: research/colony_morphology-causal-sources-2026-12-13.json
    sha256: 4979ba766909cb007f1ce89a8cb150d245f1f8a6cbf6dca0dfb86ac72e43b984
    role: context
  - path: research/extracellular_trail_based_spatial_memory-causal-research-2026-12-16.md
    sha256: aa1d16270093ee68751dd627d04cd93144bce76493b94e579837ad8a98f540c4
    role: context
  - path: research/extracellular_trail_based_spatial_memory-causal-sources-2026-12-16.json
    sha256: 2ea301272b6e8bfaebc9b16c160aee78cb4a717b2ca0225eedfa5a9890136361
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/sliding-causal-curation-2026-12-10.md
    sha256: 2a61f7aabf3642cb7c46cc9a777aa300fb803f75f2b966bd0bd3d97b618dfed6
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
  - path: research/traits/physiology/extracellular_trail_based_spatial_memory-source-verification.json
    sha256: 65b79ec4590e6c80749c703e392d6da9db26ff5068a07cffe43b13ab7e5f404e
    role: context
  - path: reviews/structured/20261012T053931Z-environmental-anticipation/review.yaml
    sha256: 1b79a3e66623b8abeff87fd78ad6bb0fa6a3d8a726b5bd662b75855caaf5bd2a
    role: context
  - path: reviews/structured/20261013T070924Z-extracellular-trail-memory/review.yaml
    sha256: 8f65b752bfe6362d89eb57453421bfec6f9888f73d0dff620df3f39e465b8fdc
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
  - path: reviews/structured/20261216T031247Z-colony-shape-evidence-boundaries/review.yaml
    sha256: 3a1d3ec739eda3f577f02ef8828fd3f00c3e007794784fa9b29a25ded762b3a0
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_environmental_anticipation_trait.py
    sha256: 4b3f4a40302d2d534af9b5e4df429001387a4d2dd94a08fa122db31834f88d1d
    role: context
  - path: scripts/add_extracellular_trail_memory_trait.py
    sha256: 58e03fc80e042b3ecababe7475503dd09bec64095fdfc9c82d977fb8ed266098
    role: context
  - path: scripts/add_isogamy_trait.py
    sha256: d83634b5ddf44f53f606e43a3ef47b169bb79d109d9edfe529ad53a02dda7b67
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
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
  - path: scripts/enrich_epibiont_phenotype_trait.py
    sha256: e0c188fadfce7fd98e891d986bd86f91a2ec6b0ab13577378ac3281a98010b84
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
  path: data/traits/physiology/extracellular_trail_based_spatial_memory.yaml
  target_id: traitmech:000715
  label: extracellular-trail-based spatial memory
  ownership_note: Assess extracellular trail choice and re-entry separately from internal
    memory and from the force production needed for movement.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000715
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The evidence does not establish that actin senses the trail, that avoidance
      is obligatory or that the response increases reproductive success.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000715
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000715
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000715
  command: uv run --offline python .temp/causal-20261210/inspect_microbiology_final_v1.py
    microbiology v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000715
  command: uv run --offline python .temp/causal-20261210/verify_microbiology_products_v1.py
    microbiology v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 9 retained files and 11 excerpt occurrences for
    this record.
  target_ids:
  - traitmech:000715
  command: uv run --offline python .temp/causal-20261210/verify_microbiology_traces_sources_v1.py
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
  - traitmech:000715
  command: uv run --offline python .temp/causal-20261210/check_microbiology_candidates_v1.py
    microbiology check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P02576.
  target_ids:
  - traitmech:000715
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/trailmem-canary-v2 --out .temp/causal-20261210/trailmem-canary-uniprot-v2.tsv
    --accession P02576
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 4 absent from abstracts, 2 unresolved, 5 verified in abstracts. The abstract
    service did not resolve the two 2017 excerpts. Both occur in the abstract on PDF
    page 2 of the author-hosted copy. Another four excerpts occur outside indexed
    abstracts. Every passage was checked directly in the corresponding retained article
    or PubMed XML.
  target_ids:
  - traitmech:000715
  command: just verify-snippets --record .temp/causal-20261210/trailmem-record-draft-v2.yaml
    --out .temp/causal-20261210/trailmem-live-snippets.tsv --delay 96
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:5791-actins-and-myosins-json
  locator: https://rest.uniprot.org/uniprotkb/search — P02576 and P24263
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: context_only
  summary: UniProt distinguishes the reviewed plasmodial actin sequence from the spherule
    isoform. The former is assigned to three named loci.
  snapshot_sha256: 44373152aed1ac25fe67a4d5a5f1f3bd71c5d3d6baa101be25e08f822d2d967d
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P02576-json
  locator: https://rest.uniprot.org/uniprotkb/P02576.json — P02576 entry 103, sequence
    2
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: context_only
  summary: UniProt annotates a 376-residue plasmodial actin of taxon 5791, with ARDA,
    ARDB and ARDC under one accession.
  snapshot_sha256: 6ca86f048386b2a5d1dd2a340e1ba1a8a8f32ef58dbd95fec22e903cbff859dc
- evidence_id: source-3
  kind: database
  reference: source:uniprot:taxonomy-5791-json
  locator: https://rest.uniprot.org/taxonomy/5791.json — Taxon 5791, scientific name
    and synonyms
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: context_only
  summary: The species with the current name Badhamia polycephala includes Physarum
    polycephalum, the name used by the experimental studies.
  snapshot_sha256: b29cf2c3f7c700669ec05b129e0e30ea04db6eaaba4f7a48991fbdc72bd27b07
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.2312611121
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10990088/ — Results on run and
    tumble motion, Fig. 2A and E
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: supports
  summary: Recorded plasmodia usually avoided previous paths. Trail width was approximated
    from plasmodium width. Neither a repellent molecule nor a sensor was identified.
  snapshot_sha256: bd84a50741f362bcbfddce522f76b2d03fa5334dc6af548693de77c328b9db7c
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1073/pnas.1215037109
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3491460/ — Introduction and Fig.
    1 caption
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: supports
  summary: A moving plasmodium leaves extracellular material where it has travelled.
    The reported chemical description is background.
  snapshot_sha256: e88714c0d52234bb940bcc45d1662c696827a2f3dc7e61f77b05693102ebf97d
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1088/1361-6463/aa87df
  locator: https://chrisrreid.wordpress.com/wp-content/uploads/2017/11/hc3a4nsel-gretel-and-the-slime-mould.pdf
    — Printed page 1, abstract
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: supports
  summary: The authors considered movement through environments of different complexity
    when spatial contrasts in extracellular slime were available or masked.
  snapshot_sha256: b5957278307eb67d93db865c5dc4776a036e731c491b28d363170e72b8256246
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1098/rsif.2015.0099
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, traction
    measurements on excised fragments
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: supports
  summary: Force transmission was concentrated at cortical attachment sites, with
    an additional contribution of fibrils depending on shape.
  snapshot_sha256: 91bf4c772c5320a5e84f4e1c398142c1c57f2acf6795edb136752769c32184d7
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1089/dna.1.1988.7.317
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison
    of coding regions
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: supports
  summary: The study reports that ardB and ardC encode the same abundant actin. Differences
    in their nucleotide sequences do not imply two distinct protein products.
  snapshot_sha256: 4109411e1a80a542ce525e1d354d2c4523cf393cdf0c919f70d58a5cf51e486f
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1007/bf00214663
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, fluorescence
    over time
  accessed_at: '2026-12-16T23:53:30.704088Z'
  support: supports
  summary: Cortical contraction and relaxation tracked streaming and volume changes.
    The authors interpret this network as an important source of motive force.
  snapshot_sha256: afd301e3e880caa1e4cf434cfbff6c23c0ccc75bec1620738d55d832f4b450df
assessments:
- assessment_id: identity
  area: identity
  topic: What the trace records
  outcome: supported
  summary: A moving plasmodium leaves slime. Later route choice depends on its distribution.
    Rounding a barrier, attaining a target and the time taken by successful cells
    are distinct endpoints.
  target_ids:
  - traitmech:000715
  evidence_ids:
  - source-5
  - source-6
- assessment_id: movement
  area: graph
  topic: Mechanical contribution to movement
  outcome: supported
  summary: The imaging study distinguishes a cortical system from internal fibrils.
    The traction observations support a contribution of force distribution to net
    movement. The studies do not measure trail recognition.
  target_ids:
  - traitmech:000715
  evidence_ids:
  - source-9
  - source-7
- assessment_id: decision
  area: graph
  topic: How a previous path affects the next choice
  outcome: supported
  summary: The blank arm was preferred over one with slime, and uniform coating impaired
    navigation in some settings. The trajectories include crossings. The 2024 group
    sizes and a 2017 statistical comparison remain uncertain.
  target_ids:
  - traitmech:000715
  evidence_ids:
  - source-5
  - source-4
  - source-6
- assessment_id: actin
  area: grounding
  topic: What protein and species identities resolve
  outcome: supported
  summary: The reviewed actin entry agrees with the organism search. The current species
    name covers the name used in the assay. Expression data concern the motile stage
    without assigning any individual locus a sensory function.
  target_ids:
  - traitmech:000715
  evidence_ids:
  - source-8
  - source-2
  - source-1
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 11 excerpt occurrences matched the retained sources. The manifest covers
    9 files, with 9 awaiting receipt verification. Each record has its own event history
    and a linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000715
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
findings: []
actions: []
links:
- research/extracellular_trail_based_spatial_memory-causal-sources-2026-12-16.json
- research/extracellular_trail_based_spatial_memory-causal-research-2026-12-16.md
- history/records/extracellular_trail_based_spatial_memory/2026-12-16T235654Z-codex-337290.yaml
limitations:
- Uniform coating can affect the substrate in addition to masking trail contrasts.
  A choice between coated and uncoated arms cannot establish individual self-recognition.
- The official species name and synonym agree across the protein and taxonomy entries.
  The choice assay does not identify a strain or the original collection site.
- The 2017 article pairs one statistic with different probabilities. The 2024 article
  reports conflicting group sizes. Neither discrepancy was resolved by rereading the
  sources.
tags:
- microbiology
- microbial-surfaces
- extracellular_trail_based_spatial_memory
- primary-evidence
```
