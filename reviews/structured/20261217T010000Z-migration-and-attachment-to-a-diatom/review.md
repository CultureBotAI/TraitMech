# How bacteria reach and occupy a diatom surface

- Review: 20261217T010000Z-migration-and-attachment-to-a-diatom
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T19:33:54Z
- Finished UTC: 2026-12-17T01:00:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph follows the approach of a motile bacterium to a living diatom and its attachment to the outside. A separate isolation report establishes the algal origin of the existing example.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 27bfe814c4223fb6606c10751ddb0a562a70d720.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007093 | data/traits/other/epibiont_phenotype.yaml | maintained | epibiont phenotype |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1007093 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1007093 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1007093 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1007093 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1007093 | The source check verified 10 retained files and 10 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1007093 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1007093 | The live reference check passed for UniProtKB:E4PGF1. |
| live-abstract-attempt-1 | failed | False | METPO:1007093 | 9 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1007093 | 9 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1007093 | 9 unresolved. Europe PMC returned HTTP 503 for all three references on all three attempts. The abstract check left nine excerpts unresolved. The record includes an isolation statement from BacDive, checked directly on its strain page. The article excerpts were checked in the deposited texts, including figure captions beyond the scope of an abstract search. |

## Scientific And Domain Assessments

### Where the two examples were observed

identity: supported. Targets: METPO:1007093.

The Ulva evidence connects U95 with the surface of the green alga. Biofilm formation measured on plastic is a separate observation. The HP15 strain has a documented origin in the Wadden Sea.

### Which movement the comparison measures

graph: supported. Targets: METPO:1007093.

The cheA comparison supports a role in directed swimming. The authors report that the cells still formed flagella. A separate experiment used material released by diatoms.

### Which images show host attachment

graph: supported. Targets: METPO:1007093.

Figure 6A shows bacteria covering diatom surfaces. Figure 6B illustrates particles separately. Table 2 reports no significant difference between the groups in the attached colony counts.

### How the paper distinguishes CheA and ChpA

grounding: supported. Targets: METPO:1007093.

The published cluster diagram locates cheA at 2298 and chpA at 3518. The former matches E4PGF1 and the full reference translation.

### Source coverage and record history

provenance: supported. Targets: METPO:1007093.

All 10 excerpt occurrences matched the retained sources. The manifest covers 10 files, with 9 awaiting receipt verification, 1 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/ijs.0.042838-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title and abstract, first sentence | supports | U82 and U95 were isolated from the marine alga Ulva australis. The title specifies the algal surface. |
| source-2 | source:bacdive:strain-24523-html; https://bacdive.dsmz.de/strain/24523 — Summary, isolation information and strain designation | context_only | BacDive connects U95 with DSM 24752, LMG 26464 and the surface of Ulva australis. It lists NCBI taxon 1156985. |
| source-3 | doi:10.1186/s40793-019-0343-5; https://pmc-oa-opendata.s3.amazonaws.com/PMC7989816.1/PMC7989816.1.xml — Organism information and title | context_only | The paper identifies the type strain DSM 24752 as U95 and describes isolation from the exterior of Ulva australis in Australia. |
| source-4 | doi:10.1128/aem.01790-12; https://pmc.ncbi.nlm.nih.gov/articles/PMC3457506/ — Results, Figure 4 and Discussion | supports | The cheA and cheB comparisons showed reduced spreading. The authors report flagella in those cells, although they do not show the relevant electron micrographs. |
| source-5 | source:uniprot:225937-cheA-cheB-Che-kinase-json; https://rest.uniprot.org/uniprotkb/search — HP15_2297 and HP15_2298 | context_only | The 716-residue product E4PGF1 is adjacent in locus numbering to the gene named cheB. The protein is labeled CheA. It lacks the IPR011006 cross-reference seen in the longer candidate. |
| source-6 | source:pmc:PMC3457506-fig3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ef85/3457506/558ddc0a1991/zam9991036850003.jpg — Cluster I | context_only | The diagram labels cheA as 2298 and cheB as 2297. This places the tested cheA at the locus corresponding to E4PGF1. |
| source-7 | source:pmc:PMC3457506-fig6-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ef85/3457506/e2580acb6def/zam9991036850006.jpg — Panel A | context_only | The authors identify these as bacteria on diatoms. The representative wild-type images show dense bacterial coverage compared with the cheA and chpB images. |
| source-8 | source:uniprot:E4PGF1-json; https://rest.uniprot.org/uniprotkb/E4PGF1.json — Entry 81, sequence 1 | context_only | The 716-residue HP15 protein has locus HP15_2298 and an InterPro bacterial CheA family assignment. |
| source-9 | source:ncbi:WP_014577613.1-genpept; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Definition, version and residues | context_only | The Marinobacter adhaerens CheA translation matches E4PGF1 across 716 residues. |
| source-10 | doi:10.4056/sigs.922139; https://pmc-oa-opendata.s3.amazonaws.com/PMC3035377.1/PMC3035377.1.xml — Abstract and introduction | supports | The authors equate HP15 and DSM 23420 and report its origin in the German Wadden Sea. They describe specific attachment to diatom cells. |

## Limits And Additional Notes

- The swimming comparison and the experiment with diatoms use different cues. They support a possible route to contact without identifying the active diatom product.
- Microscopy illustrates attachment. The counts of attached colony-forming units did not differ significantly. Those counts need not equal individual cell numbers.
- The two bacterial species occur on different algae. The plastic assay in Epibacterium cannot identify a mechanism for attachment to living Ulva.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T010000Z-migration-and-attachment-to-a-diatom
kind: record
repository: culturebotai/TraitMech
title: How bacteria reach and occupy a diatom surface
started_at: '2026-12-16T19:33:54Z'
finished_at: '2026-12-17T01:00:00Z'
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
summary: The graph follows the approach of a motile bacterium to a living diatom and
  its attachment to the outside. A separate isolation report establishes the algal
  origin of the existing example.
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
    role: target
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
    role: context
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
  - path: history/records/epibiont_phenotype/2026-12-16T235709Z-codex-2781a3.yaml
    sha256: 0d809025e7fce9efd873222bc7ed71c6a3d32308e3f76773f58cfbf1bcd0750f
    role: context
  - path: history/records/extracellular_trail_based_spatial_memory/2026-10-13T064512Z-codex-64c936.yaml
    sha256: 48a433d49659a32e3bfc02672a050d6ade947d8d24b8e2b8d55fc17d3125b476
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
  - path: pages/traits/other/epibiont_phenotype.html
    sha256: d40948e6e477f4bf8a32229854afe39e410981ca605453e75670f50653f821b1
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
  - path: research/epibiont_phenotype-causal-research-2026-12-16.md
    sha256: 718913e457045a476a196753efb3cc902086083ccf0e38aeea0faabafee84051
    role: context
  - path: research/epibiont_phenotype-causal-sources-2026-12-16.json
    sha256: e134c7d5c9868a093e412a6942f8eef96d39497d5405de9b13b6608264d82025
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
  path: data/traits/other/epibiont_phenotype.yaml
  target_id: METPO:1007093
  label: epibiont phenotype
  ownership_note: Separate an isolation on a living surface from demonstrated molecular
    contributions to epibiosis.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1007093
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The audit does not establish that CheA binds the diatom, demonstrate permanent
      residence or assign the HP15 mechanism to Epibacterium.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007093
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1007093
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1007093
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
  - METPO:1007093
  command: uv run --offline python .temp/causal-20261210/verify_microbiology_products_v1.py
    microbiology v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 10 retained files and 10 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1007093
  command: uv run --offline python .temp/causal-20261210/verify_microbiology_attachment_sources_v1.py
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
  - METPO:1007093
  command: uv run --offline python .temp/causal-20261210/check_microbiology_candidates_v1.py
    microbiology check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:E4PGF1.
  target_ids:
  - METPO:1007093
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/epibsurf-canary-v2 --out .temp/causal-20261210/epibsurf-canary-uniprot-v2.tsv
    --accession E4PGF1
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 9 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1007093
  command: just verify-snippets --record .temp/causal-20261210/epibsurf-record-draft-v2.yaml
    --out .temp/causal-20261210/epibsurf-live-snippets.tsv --delay 115
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 9 unresolved. The original-source checks are recorded separately.
  target_ids:
  - METPO:1007093
  command: just verify-snippets --record .temp/causal-20261210/epibsurf-record-draft-v2.yaml
    --out .temp/causal-20261210/epibsurf-live-snippets-v2.tsv --delay 170
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 9 unresolved. Europe PMC returned HTTP 503 for all three references on
    all three attempts. The abstract check left nine excerpts unresolved. The record
    includes an isolation statement from BacDive, checked directly on its strain page.
    The article excerpts were checked in the deposited texts, including figure captions
    beyond the scope of an abstract search.
  target_ids:
  - METPO:1007093
  command: just verify-snippets --record .temp/causal-20261210/epibsurf-record-draft-v2.yaml
    --out .temp/causal-20261210/epibsurf-live-snippets-v3.tsv --delay 250
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/ijs.0.042838-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title and abstract,
    first sentence
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: supports
  summary: U82 and U95 were isolated from the marine alga Ulva australis. The title
    specifies the algal surface.
  snapshot_sha256: ee1fc37002ecf392e0cf910513ebfc5d3e4b11beca4cebf60e84cd1c6b106608
- evidence_id: source-2
  kind: database
  reference: source:bacdive:strain-24523-html
  locator: https://bacdive.dsmz.de/strain/24523 — Summary, isolation information and
    strain designation
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: BacDive connects U95 with DSM 24752, LMG 26464 and the surface of Ulva
    australis. It lists NCBI taxon 1156985.
  snapshot_sha256: 90a7e34350844e33073e8a34245d1190106577a1099def41d170e2b95a450756
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1186/s40793-019-0343-5
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7989816.1/PMC7989816.1.xml
    — Organism information and title
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: The paper identifies the type strain DSM 24752 as U95 and describes isolation
    from the exterior of Ulva australis in Australia.
  snapshot_sha256: 5386b8e4be0f2178820b7543d7b35a26589cfbae2aaaa58bc7da83e43996a0d2
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/aem.01790-12
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3457506/ — Results, Figure 4 and
    Discussion
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: supports
  summary: The cheA and cheB comparisons showed reduced spreading. The authors report
    flagella in those cells, although they do not show the relevant electron micrographs.
  snapshot_sha256: 54d16e3a4cfdd0a0fa517e3e895753f3f029ee90d12526caf32369faf6c0618e
- evidence_id: source-5
  kind: database
  reference: source:uniprot:225937-cheA-cheB-Che-kinase-json
  locator: https://rest.uniprot.org/uniprotkb/search — HP15_2297 and HP15_2298
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: The 716-residue product E4PGF1 is adjacent in locus numbering to the gene
    named cheB. The protein is labeled CheA. It lacks the IPR011006 cross-reference
    seen in the longer candidate.
  snapshot_sha256: dbc31f211c003ed53cdfd508d4a1da3d107cf60bf5f717a20bd930e2a778ffab
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC3457506-fig3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ef85/3457506/558ddc0a1991/zam9991036850003.jpg
    — Cluster I
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: The diagram labels cheA as 2298 and cheB as 2297. This places the tested
    cheA at the locus corresponding to E4PGF1.
  snapshot_sha256: cb5f955b9c3242b28d9fd28a4aa98c015698b0008d342c14de7d75a69371c3c2
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC3457506-fig6-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ef85/3457506/e2580acb6def/zam9991036850006.jpg
    — Panel A
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: The authors identify these as bacteria on diatoms. The representative wild-type
    images show dense bacterial coverage compared with the cheA and chpB images.
  snapshot_sha256: 0b5bba14769932dd1b25e7768055b1d360acc04781e821a86a53ecc2aa6510c8
- evidence_id: source-8
  kind: database
  reference: source:uniprot:E4PGF1-json
  locator: https://rest.uniprot.org/uniprotkb/E4PGF1.json — Entry 81, sequence 1
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: The 716-residue HP15 protein has locus HP15_2298 and an InterPro bacterial
    CheA family assignment.
  snapshot_sha256: c85a626747e0c3f916aec4a2443ecb63295416ee4b031469a834a90eca520531
- evidence_id: source-9
  kind: database
  reference: source:ncbi:WP_014577613.1-genpept
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Definition,
    version and residues
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: context_only
  summary: The Marinobacter adhaerens CheA translation matches E4PGF1 across 716 residues.
  snapshot_sha256: dfe11b183deeeb85658f7a6d2ea38d9f624df275a425ab5ed813a08434273ee6
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.4056/sigs.922139
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3035377.1/PMC3035377.1.xml
    — Abstract and introduction
  accessed_at: '2026-12-16T23:54:30.797892Z'
  support: supports
  summary: The authors equate HP15 and DSM 23420 and report its origin in the German
    Wadden Sea. They describe specific attachment to diatom cells.
  snapshot_sha256: 456e8b77b3b93df57aa4ad9046dc9778e8feb09d8f984c080ea26db071bffc46
assessments:
- assessment_id: location
  area: identity
  topic: Where the two examples were observed
  outcome: supported
  summary: The Ulva evidence connects U95 with the surface of the green alga. Biofilm
    formation measured on plastic is a separate observation. The HP15 strain has a
    documented origin in the Wadden Sea.
  target_ids:
  - METPO:1007093
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-10
- assessment_id: approach
  area: graph
  topic: Which movement the comparison measures
  outcome: supported
  summary: The cheA comparison supports a role in directed swimming. The authors report
    that the cells still formed flagella. A separate experiment used material released
    by diatoms.
  target_ids:
  - METPO:1007093
  evidence_ids:
  - source-4
  - source-6
- assessment_id: binding
  area: graph
  topic: Which images show host attachment
  outcome: supported
  summary: Figure 6A shows bacteria covering diatom surfaces. Figure 6B illustrates
    particles separately. Table 2 reports no significant difference between the groups
    in the attached colony counts.
  target_ids:
  - METPO:1007093
  evidence_ids:
  - source-4
  - source-7
- assessment_id: chea
  area: grounding
  topic: How the paper distinguishes CheA and ChpA
  outcome: supported
  summary: The published cluster diagram locates cheA at 2298 and chpA at 3518. The
    former matches E4PGF1 and the full reference translation.
  target_ids:
  - METPO:1007093
  evidence_ids:
  - source-6
  - source-5
  - source-8
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 10 excerpt occurrences matched the retained sources. The manifest covers
    10 files, with 9 awaiting receipt verification, 1 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1007093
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
findings: []
actions: []
links:
- research/epibiont_phenotype-causal-sources-2026-12-16.json
- research/epibiont_phenotype-causal-research-2026-12-16.md
- history/records/epibiont_phenotype/2026-12-16T235709Z-codex-2781a3.yaml
limitations:
- The swimming comparison and the experiment with diatoms use different cues. They
  support a possible route to contact without identifying the active diatom product.
- Microscopy illustrates attachment. The counts of attached colony-forming units did
  not differ significantly. Those counts need not equal individual cell numbers.
- The two bacterial species occur on different algae. The plastic assay in Epibacterium
  cannot identify a mechanism for attachment to living Ulva.
tags:
- microbiology
- microbial-surfaces
- epibiont_phenotype
- primary-evidence
```
