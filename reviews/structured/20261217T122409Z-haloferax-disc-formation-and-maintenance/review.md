# How Haloferax volcanii forms and retains discs

- Review: 20261217T122409Z-haloferax-disc-formation-and-maintenance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T01:16:54Z
- Finished UTC: 2026-12-17T12:24:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The DS2 population includes a spectrum of shapes. Flat cells with a rounded face illustrate this definition. The genetic evidence comes from laboratory derivatives of DS2.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0572c3add6736c1f1f01ca76dc4195cff2736266.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000689 | data/traits/morphology/disc_shaped.yaml | maintained | disc shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000689 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000689 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000689 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000689 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000689 | The source check verified 15 retained files and 14 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000689 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000689 | The live reference check passed for UniProtKB:A0A384L0Y7, UniProtKB:D4GU28, UniProtKB:D4GTC1. |
| live-abstract-attempt-1 | failed | False | METPO:1000689 | 14 unresolved. The indexed summaries of the transition and signaling papers overlap with the corresponding full articles. The strain comparisons, timing and limits of the genetic data come from the full articles. The abstract service could not resolve 5 references for the revised record. The evidence comes from the retained source files, checked directly. |

## Scientific And Domain Assessments

### The shapes included in this record

identity: supported. Targets: METPO:1000689.

Figure 1 of the DS2 study distinguishes plate, rod and intermediate outlines. The genetic paper describes flat forms, including polygonal ones. The graph concerns those with a rounded face. Two previous citations address other topics.

### The strain behind the protein records

grounding: supported. Targets: METPO:1000689.

The strain table identifies H26 as a laboratory derivative of DS2 and H53 as a derivative of H26. The reference entries are for DS2. The full length of native DdfA is unresolved. A domain is too narrow for DdfA and the CetZ family is too broad for one paralogue.

### Why the time of observation matters

graph: supported. Targets: METPO:1000689.

DdfA loss prevented formation across the sampled phases. Reduced volactin delayed the transition. The later CetZ2 increase followed the return to plates. Disruption of CetZ2 affected the late distribution of outlines.

### What can shift the population toward plates

graph: supported. Targets: METPO:1000689.

Conditioned medium increased the proportion of disc forms. Signal identity and direct contacts remain open. The separate surface modification comparisons found a shift toward rods with some residual discs. The proteolysis and lipid labeling assays monitored different substrates.

### Limits of the aspect ratio comparisons

graph: supported. Targets: METPO:1000689.

The images and distributions in Supplementary Figure 4a–d support recovery of rounded forms. The groups overlap in Supplementary Figure 8e. Both captions include short rods with discs below a ratio of two. The score has to be interpreted alongside the images.

### Source coverage and record history

provenance: supported. Targets: METPO:1000689.

All 14 excerpt occurrences matched the retained sources. The manifest covers 15 files, with 5 awaiting receipt verification, 10 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41467-024-45196-0; https://www.nature.com/articles/s41467-024-45196-0 — Results and Figure 3 | supports | Cells lacking HVO_2176 remained rods across the phases compared. The authors report rescue with an extended form of DdfA. The in vivo start remains uncertain, so a database sequence beginning at the earlier annotation is not the validated product. |
| source-2 | doi:10.3389/fmicb.2023.1270665; https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1270665/full — Figure 1 | supports | The authors score individual cells from phase contrast images by circularity. Plate cells predominate in DS2, alongside rods and intermediate shapes. The predominant class changes in frequency. |
| source-3 | doi:10.3389/fmicb.2015.00251; https://pmc-oa-opendata.s3.amazonaws.com/PMC4389544.1/PMC4389544.1.xml — Table 1 | context_only | The table identifies DS2 as the wild type and H26 as its laboratory derivative. It also records H26 as the parent of H53. |
| source-4 | doi:10.1128/mbio.01036-26; https://pmc-oa-opendata.s3.amazonaws.com/PMC13464002.1/PMC13464002.1.xml — Introduction and Figure 5 | supports | The chemical identity of the extracellular signal remains open. The cell shape comparison shows that conditioned medium changes the proportion of disc-like cells. |
| source-5 | doi:10.1128/mbio.01036-26; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, population response | context_only | The authors report a density-dependent transition in Haloferax volcanii and distinguish a change in shape from an isolated change in motility. |
| source-6 | source:uniprot:haloferax-volcanii-hvo-2015-2176-cetz1-cetz2-json; https://rest.uniprot.org/uniprotkb/search — D4GU28 and A0A384L0Y7 | context_only | The entries connect volA and ddfA to HVO_2015 and HVO_2176. The DdfA entry warns about the uncertain amino terminus. Its short sequence is unsuitable as an assertion about the complete protein in vivo. |
| source-7 | source:interpro:IPR040624; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040624/ — Entry type, name and definition | context_only | The record describes a domain shared across haloarchaea and their viruses. It is the InterPro match in the DS2 DdfA entry. The shared domain does not identify the specific factor. |
| source-8 | source:interpro:IPR057363; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR057363/ — Family name and description | context_only | The entry identifies volactin by name and refers to the same reviewed accession as the DS2 record. This is more specific than a general ATPase domain. |
| source-9 | source:interpro:IPR032907; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR032907/ — Entry type, name and definition | context_only | The family covers CetZ proteins. Both CetZ1 and CetZ2 in DS2 have this identifier, even though they affect different phases of a change in shape. |
| source-10 | doi:10.1128/mbio.00854-26; https://pmc-oa-opendata.s3.amazonaws.com/PMC13556191.1/PMC13556191.1.xml — Figure 2A to C | supports | The comparison reports little effect of loss of CetZ2 at mid-log phase. In late stationary phase cells lacking CetZ2 were more elongated and the parent retained mostly plate shapes. The authors measured circularity of the outline. |
| source-11 | doi:10.1099/ijs.0.65431-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Bibliographic identity | context_only | The publication describes Sulfurihydrogenibium rodmanii from terrestrial hot springs. Its title and identifiers do not match the Haloquadratum species description. |
| source-12 | doi:10.1146/annurev-cellbio-101011-155745; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title, DOI and abstract | context_only | This DOI identifies a review of inflammasomes. Its abstract concerns immune signaling. The record does not substantiate the statement about polar cell wall growth or a bacterial width category. |
| source-13 | doi:10.1038/s41467-024-45196-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Summary of genetic data | context_only | The authors distinguish the requirement for DdfA during disc formation from that of a different protein in rod formation. |
| source-14 | doi:10.1128/mbio.00349-20; https://pmc-oa-opendata.s3.amazonaws.com/PMC7157517.1/PMC7157517.1.xml — Figure 2C and D | supports | Discs predominate in the H53 parent. Disruption of the processing pathway shifts the distribution toward rods. Some discs remain in the two lipid biosynthesis comparisons. The authors call the aspect ratio threshold arbitrary. |
| source-15 | source:nature:s41467-024-45196-0-supplementary-information-pdf; https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-45196-0/MediaObjects/41467_2024_45196_MOESM1_ESM.pdf — Supplementary Figure 4a–e and caption, PDF pages 6 and 7 | context_only | The median aspect ratio lies above two in the group lacking DdfA. It lies below two in the reference and in the group with the extended form. The images support a recovery of rounded forms. Panel e concerns the predicted start site. |

## Limits And Additional Notes

- Disc and plate categories include a range of outlines. The aspect ratio used in some studies can also include short rods.
- The native DdfA start remains uncertain. The partial volactin deletion retains gene copies. Neither comparison establishes a direct molecular connection between these proteins.
- The extracellular signal remains chemically unassigned. The experiments on the cell surface cannot isolate the lipidation of one substrate as the cause of the shift in shape.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T122409Z-haloferax-disc-formation-and-maintenance
kind: record
repository: culturebotai/TraitMech
title: How Haloferax volcanii forms and retains discs
started_at: '2026-12-17T01:16:54Z'
finished_at: '2026-12-17T12:24:09Z'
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
summary: The DS2 population includes a spectrum of shapes. Flat cells with a rounded
  face illustrate this definition. The genetic evidence comes from laboratory derivatives
  of DS2.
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
    role: target
  - path: data/traits/morphology/square_shaped.yaml
    sha256: 259f4c01004484c84ae2b13f22cca2517a4cae83e1c8e51229815c0e7e384c25
    role: context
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
  - path: history/records/disc_shaped/2026-12-17T111053Z-codex-1ead54.yaml
    sha256: 92d4a43d9bc3ccabb3d6abb506cf780cfabe817e71d0dc0d2f813c4c1187df1e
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
  - path: pages/traits/morphology/disc_shaped.html
    sha256: faa026c2f22296d7334b7e1d9e156f68bcd3ef0d8f79557ca691e85a4bff1c5b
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
  - path: research/disc_shaped-causal-research-2026-12-17.md
    sha256: b8c41889824196417bb98c3780b16a5e0aec384aa43eb5e2b4958081aeabf37a
    role: context
  - path: research/disc_shaped-causal-sources-2026-12-17.json
    sha256: 8eefb8d7196796d3131f4d9075b86cd7751eb4d5d3264c958d37c1e11e3325e6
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
  path: data/traits/morphology/disc_shaped.yaml
  target_id: METPO:1000689
  label: disc shaped
  ownership_note: Compare the genetic requirement for disc formation with the contribution
    of volactin to the transition from a rod.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000689
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: No direct evidence orders all these components in a single pathway or
      identifies the process that makes a cell thin. The records for a hot spring
      bacterium and for inflammasomes supply no supporting shape evidence.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000689
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000689
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000689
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
  - METPO:1000689
  command: uv run --offline python .temp/causal-20261210/verify_haloforms_products_v58.py
    haloforms v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 15 retained files and 14 excerpt occurrences
    for this record.
  target_ids:
  - METPO:1000689
  command: uv run --offline python .temp/causal-20261210/verify_haloforms_discs_sources_v58.py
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
  - METPO:1000689
  command: uv run --offline python .temp/causal-20261210/check_haloforms_candidates_v65.py
    haloforms check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0A384L0Y7, UniProtKB:D4GU28,
    UniProtKB:D4GTC1.
  target_ids:
  - METPO:1000689
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/halodisc-canary-v4 --out .temp/causal-20261210/halodisc-canary-uniprot-v4.tsv
    --accession A0A384L0Y7 --accession D4GU28 --accession D4GTC1
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 14 unresolved. The indexed summaries of the transition and signaling papers
    overlap with the corresponding full articles. The strain comparisons, timing and
    limits of the genetic data come from the full articles. The abstract service could
    not resolve 5 references for the revised record. The evidence comes from the retained
    source files, checked directly.
  target_ids:
  - METPO:1000689
  command: just verify-snippets --record .temp/causal-20261210/halodisc-record-draft-v4.yaml
    --out .temp/causal-20261210/halodisc-v4-live-snippets.tsv --delay 5
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41467-024-45196-0
  locator: https://www.nature.com/articles/s41467-024-45196-0 — Results and Figure
    3
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: supports
  summary: Cells lacking HVO_2176 remained rods across the phases compared. The authors
    report rescue with an extended form of DdfA. The in vivo start remains uncertain,
    so a database sequence beginning at the earlier annotation is not the validated
    product.
  snapshot_sha256: fcb808c81558894c566d427f4290fa662e476422788490f3e14d61c161377a8f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3389/fmicb.2023.1270665
  locator: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1270665/full
    — Figure 1
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: supports
  summary: The authors score individual cells from phase contrast images by circularity.
    Plate cells predominate in DS2, alongside rods and intermediate shapes. The predominant
    class changes in frequency.
  snapshot_sha256: 4678466cb6f84183aa5e1b0b37adc1bf21a2d7645104658598169e750f2414ce
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3389/fmicb.2015.00251
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4389544.1/PMC4389544.1.xml
    — Table 1
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The table identifies DS2 as the wild type and H26 as its laboratory derivative.
    It also records H26 as the parent of H53.
  snapshot_sha256: 554e6fd6e1e61c26c5bf1364f8af257eb8ca14dbfcc59b545d9d9c35fe510eb7
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/mbio.01036-26
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13464002.1/PMC13464002.1.xml
    — Introduction and Figure 5
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: supports
  summary: The chemical identity of the extracellular signal remains open. The cell
    shape comparison shows that conditioned medium changes the proportion of disc-like
    cells.
  snapshot_sha256: 79378199e52e3cf203ed015b67a0edd1df6b43089757645e97b0f3bf6fa5669f
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/mbio.01036-26
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, population
    response
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The authors report a density-dependent transition in Haloferax volcanii
    and distinguish a change in shape from an isolated change in motility.
  snapshot_sha256: 3f93a7d1c2cbd8332f70cfa15fad1bd0e81ee4d999ab60764260c46ad74ed66f
- evidence_id: source-6
  kind: database
  reference: source:uniprot:haloferax-volcanii-hvo-2015-2176-cetz1-cetz2-json
  locator: https://rest.uniprot.org/uniprotkb/search — D4GU28 and A0A384L0Y7
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The entries connect volA and ddfA to HVO_2015 and HVO_2176. The DdfA entry
    warns about the uncertain amino terminus. Its short sequence is unsuitable as
    an assertion about the complete protein in vivo.
  snapshot_sha256: 7e9833bc2e9021f9bc630f1e5c80e176de688f3af0c2110f5cad9b22ae11130d
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR040624
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040624/ — Entry type,
    name and definition
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The record describes a domain shared across haloarchaea and their viruses.
    It is the InterPro match in the DS2 DdfA entry. The shared domain does not identify
    the specific factor.
  snapshot_sha256: cdd56868a80a85d28c8fc965dd3c350473b55d2e0a8b9d63878216438e79337c
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR057363
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR057363/ — Family name
    and description
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The entry identifies volactin by name and refers to the same reviewed accession
    as the DS2 record. This is more specific than a general ATPase domain.
  snapshot_sha256: a7d01272f984b69c4d133de0d3426bf805522d83a11857197b08bbdb7f1075a7
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR032907
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR032907/ — Entry type,
    name and definition
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The family covers CetZ proteins. Both CetZ1 and CetZ2 in DS2 have this
    identifier, even though they affect different phases of a change in shape.
  snapshot_sha256: 1e547079b1cf95d92d634a3530bd87bc9d4987d406323421d12e495e1e359a65
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1128/mbio.00854-26
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13556191.1/PMC13556191.1.xml
    — Figure 2A to C
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: supports
  summary: The comparison reports little effect of loss of CetZ2 at mid-log phase.
    In late stationary phase cells lacking CetZ2 were more elongated and the parent
    retained mostly plate shapes. The authors measured circularity of the outline.
  snapshot_sha256: 054278f288d2883abf876176df797954b4f3be9a58f8ac0472665542ff72a51e
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1099/ijs.0.65431-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Bibliographic
    identity
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The publication describes Sulfurihydrogenibium rodmanii from terrestrial
    hot springs. Its title and identifiers do not match the Haloquadratum species
    description.
  snapshot_sha256: 65542b86994861d88d205387e40b2334e75695e185637a786a717435e2036cbb
- evidence_id: source-12
  kind: authority
  reference: doi:10.1146/annurev-cellbio-101011-155745
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Title, DOI and
    abstract
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: This DOI identifies a review of inflammasomes. Its abstract concerns immune
    signaling. The record does not substantiate the statement about polar cell wall
    growth or a bacterial width category.
  snapshot_sha256: 86fb400a10e8d8b0870a38adf9e837966ed778be4ef280fd884071a5ec903ffc
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1038/s41467-024-45196-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Summary of genetic
    data
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The authors distinguish the requirement for DdfA during disc formation
    from that of a different protein in rod formation.
  snapshot_sha256: fa6652f32ae2f457a7043e01c4a18e63d6134a7afab05dca59463d3bfb8b4d8e
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1128/mbio.00349-20
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7157517.1/PMC7157517.1.xml
    — Figure 2C and D
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: supports
  summary: Discs predominate in the H53 parent. Disruption of the processing pathway
    shifts the distribution toward rods. Some discs remain in the two lipid biosynthesis
    comparisons. The authors call the aspect ratio threshold arbitrary.
  snapshot_sha256: 2cdf0890ad0e4ea7d12942ddb11be6981dc84f5dcd271b9ca319739bf744b500
- evidence_id: source-15
  kind: primary_source
  reference: source:nature:s41467-024-45196-0-supplementary-information-pdf
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-45196-0/MediaObjects/41467_2024_45196_MOESM1_ESM.pdf
    — Supplementary Figure 4a–e and caption, PDF pages 6 and 7
  accessed_at: '2026-12-17T11:07:49.255091Z'
  support: context_only
  summary: The median aspect ratio lies above two in the group lacking DdfA. It lies
    below two in the reference and in the group with the extended form. The images
    support a recovery of rounded forms. Panel e concerns the predicted start site.
  snapshot_sha256: c96b3744c501b0292159733eefcaa08438a69ca757842a9b2e997464f5864635
assessments:
- assessment_id: geometry
  area: identity
  topic: The shapes included in this record
  outcome: supported
  summary: Figure 1 of the DS2 study distinguishes plate, rod and intermediate outlines.
    The genetic paper describes flat forms, including polygonal ones. The graph concerns
    those with a rounded face. Two previous citations address other topics.
  target_ids:
  - METPO:1000689
  evidence_ids:
  - source-2
  - source-1
  - source-11
  - source-12
- assessment_id: reference
  area: grounding
  topic: The strain behind the protein records
  outcome: supported
  summary: The strain table identifies H26 as a laboratory derivative of DS2 and H53
    as a derivative of H26. The reference entries are for DS2. The full length of
    native DdfA is unresolved. A domain is too narrow for DdfA and the CetZ family
    is too broad for one paralogue.
  target_ids:
  - METPO:1000689
  evidence_ids:
  - source-6
  - source-3
  - source-2
  - source-8
  - source-9
  - source-7
- assessment_id: transition
  area: graph
  topic: Why the time of observation matters
  outcome: supported
  summary: DdfA loss prevented formation across the sampled phases. Reduced volactin
    delayed the transition. The later CetZ2 increase followed the return to plates.
    Disruption of CetZ2 affected the late distribution of outlines.
  target_ids:
  - METPO:1000689
  evidence_ids:
  - source-1
  - source-13
  - source-10
- assessment_id: environment
  area: graph
  topic: What can shift the population toward plates
  outcome: supported
  summary: Conditioned medium increased the proportion of disc forms. Signal identity
    and direct contacts remain open. The separate surface modification comparisons
    found a shift toward rods with some residual discs. The proteolysis and lipid
    labeling assays monitored different substrates.
  target_ids:
  - METPO:1000689
  evidence_ids:
  - source-4
  - source-5
  - source-14
- assessment_id: outlines
  area: graph
  topic: Limits of the aspect ratio comparisons
  outcome: supported
  summary: The images and distributions in Supplementary Figure 4a–d support recovery
    of rounded forms. The groups overlap in Supplementary Figure 8e. Both captions
    include short rods with discs below a ratio of two. The score has to be interpreted
    alongside the images.
  target_ids:
  - METPO:1000689
  evidence_ids:
  - source-1
  - source-15
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 14 excerpt occurrences matched the retained sources. The manifest covers
    15 files, with 5 awaiting receipt verification, 10 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000689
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
findings: []
actions: []
links:
- research/disc_shaped-causal-sources-2026-12-17.json
- research/disc_shaped-causal-research-2026-12-17.md
- history/records/disc_shaped/2026-12-17T111053Z-codex-1ead54.yaml
limitations:
- Disc and plate categories include a range of outlines. The aspect ratio used in
  some studies can also include short rods.
- The native DdfA start remains uncertain. The partial volactin deletion retains gene
  copies. Neither comparison establishes a direct molecular connection between these
  proteins.
- The extracellular signal remains chemically unassigned. The experiments on the cell
  surface cannot isolate the lipidation of one substrate as the cause of the shift
  in shape.
tags:
- microbiology
- microbial-physiology
- disc_shaped
- primary-evidence
```
