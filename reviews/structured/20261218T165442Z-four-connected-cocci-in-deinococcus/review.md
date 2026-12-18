# How a dividing pair becomes a tetrad

- Review: 20261218T165442Z-four-connected-cocci-in-deinococcus
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T15:43:11Z
- Finished UTC: 2026-12-18T16:54:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four cocci remain in two joined pairs. The graph addresses a transient tetrad in growing Deinococcus, with a comparison to persistence in stationary phase.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ae78a175f5093004ea81a75b9bd0db6ebbab4eba.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000119 | data/traits/morphology/tetrad_arrangement.yaml | maintained | tetrad arrangement |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000119 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000119 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000119 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000119 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000119 | The source check verified the ontology, 9 retained files and 15 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000119 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000119 | The live reference check passed for UniProtKB:Q9RWN5, UniProtKB:Q9RUL5. |
| live-abstract-attempt-1 | failed | False | traitmech:000119 | 5 unresolved, 7 absent from abstracts, 2 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | passed | False | traitmech:000119 | 12 absent from abstracts, 2 verified in abstracts. The full microscopy articles supply the angle, growth phases, native strain and locus. The two abstract records establish the limits of the septal-tilt comparison and the Micrococcus example. |

## Scientific And Domain Assessments

### A four-cell arrangement

identity: supported. Targets: traitmech:000119.

The count and division planes come from the microscopy studies. The local term keeps its cell shape parent. The separate Micrococcus report describes only the MT mutant.

### Geometry and the time of separation

graph: supported. Targets: traitmech:000119.

Two new septa cross the previous plane at about a right angle. When they have closed the older junction still holds the group together. The DivIVA study supports a role in orientation, with coincident effects on other aspects of growth.

### Separating protein family, strain and reporter

grounding: supported. Targets: traitmech:000119.

R1 and ATCC 13939 identify the parent. The FtsZ locus is DR_0631. The independent report assigns DivIVA to DR_1369. Both unreviewed references match that strain and the family terms describe the proteins independently of taxon.

### Source coverage and record history

provenance: supported. Targets: traitmech:000119.

All 15 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 9 external files. External file counts are 9 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.2425047122; https://pmc-oa-opendata.s3.amazonaws.com/PMC12088418.1/PMC12088418.1.xml — Figure 1A and Results | supports | The authors distinguish a two-cell unit and a four-cell unit. The two new septa close as the pair develops into a tetrad. In exponential phase it is briefly visible before separation into two pairs. |
| source-2 | doi:10.1038/s41467-019-11725-5; https://pmc-oa-opendata.s3.amazonaws.com/PMC6707255.1/PMC6707255.1.xml — Results, Figure 1 and accompanying text | supports | An approximately elliptical two-cell unit divides to form a transient tetrad. Its constituent cells change from roughly hemispherical to nearly ellipsoidal as they grow. |
| source-3 | source:uniprot:ftsz-dr-0631-r1-json; https://rest.uniprot.org/uniprotkb/search — Q9RWN5, version 154 | context_only | The entry links ftsZ to DR_0631 and identifies ATCC 13939 and R1 in organism 243230. Sequence version 1 is the native reference. |
| source-4 | source:interpro:ipr000158-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000158/ — Family identity | context_only | IPR000158 designates the cell division protein FtsZ family. The accession matches the family cross-reference in Q9RWN5. |
| source-5 | source:interpro:ipr007793-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007793/ — Metadata and description | context_only | The entry classifies DivIVA as a family. Its description includes a Bacillus subtilis example. |
| source-6 | source:uniprot:dr-1369-r1-json; https://rest.uniprot.org/uniprotkb/search — Q9RUL5, version 125 | context_only | The entry reports the submitted DivIVA name, locus DR_1369 and sequence version 1. It lists ATCC 13939 and R1 for organism 243230. |
| source-7 | doi:10.1128/jb.00163-21; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, phenotype comparison | supports | The authors report tilted septa alongside smaller cells and slower growth in the comparison. They also report recovery of the usual features. |
| source-8 | doi:10.1128/spectrum.03141-22; https://pmc-oa-opendata.s3.amazonaws.com/PMC10100863.1/PMC10100863.1.xml — Strain table and text | supports | The authors identify R1 as ATCC 13939. This is the organism in UniProt Q9RUL5. |
| source-9 | doi:10.1111/j.1348-0421.1990.tb00992.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, microscopy | supports | The four-cell surface examined by scanning electron microscopy belongs to the MT mutant. The paper separately mentions the wild type IFO 3333. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000666 | supports | The parent is the cell shape concept in METPO. TraitMech supplies the local class and its placement. The related synonym refers to cocci that form tetrads. |

## Limits And Additional Notes

- The two cells of a pair can start septation at different times. The measured angle is a distribution.
- The orientation comparison also affected growth and cell size. The evidence does not establish that DivIVA sets the angle by a direct mechanical action.
- The Micrococcus study describes the MT mutant. Its surface morphology gives no evidence for transferring the Deinococcus mechanism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T165442Z-four-connected-cocci-in-deinococcus
kind: record
repository: culturebotai/TraitMech
title: How a dividing pair becomes a tetrad
started_at: '2026-12-17T15:43:11Z'
finished_at: '2026-12-18T16:54:42Z'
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
summary: Four cocci remain in two joined pairs. The graph addresses a transient tetrad
  in growing Deinococcus, with a comparison to persistence in stationary phase.
source:
  git_revision: ae78a175f5093004ea81a75b9bd0db6ebbab4eba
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
    sha256: f5db6df988538af6933ba203843a8b56dee27abd7624c934cb331a034d617263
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
  - path: data/traits/morphology/diplococcus_shaped.yaml
    sha256: a495bfd8a9e88fd71798995532f28702f515ca85dba27b51175461a8137e5572
    role: context
  - path: data/traits/morphology/ellipsoidal.yaml
    sha256: 29aa2573cc24292918d6f48a4fa92c3b1e01a2b31bbbd297c710dd1129b86b55
    role: context
  - path: data/traits/morphology/filament_shaped.yaml
    sha256: 16c398203b83135f7d7857960290e5688f9b53d753c69d7f2e0638d77468925c
    role: context
  - path: data/traits/morphology/streptococcus_arrangement.yaml
    sha256: 48f59e696046df02e43f984acecb3b2b4f99d785451d9a2542a3d1ac7754ff13
    role: context
  - path: data/traits/morphology/tetrad_arrangement.yaml
    sha256: 3b079f5968f47d710e44ce56fb8af116e37bab9730e30452d1f872bdeddf27e9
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
  - path: history/records/tetrad_arrangement/2026-12-18T160250Z-codex-0b238c.yaml
    sha256: ae9cf75c796c3e96ed596d563e7193fd004652961d3bd5c68a3b69813fec828c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 90ff060693f2f291abd80172e5d992b11565c9cdb720bb4fb0c97ec801a1e642
    role: context
  - path: pages/category/physiology.html
    sha256: 1dd2a2e79cfc5d4da5b78f6bf206f243800b1d23855798ad8f8472abe2bbfe5c
    role: context
  - path: pages/data/traits.json
    sha256: e40e5abb3ff35045402d840b08a10d1e5f9f834c973b19416cc238f39b1a255e
    role: context
  - path: pages/traits/morphology/tetrad_arrangement.html
    sha256: 6a9356d66fc04938a2b65756b61c6c46ed5e91a4b856fe34ef234b9bac92504e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 810c30c5dbd5295aa0274a222df735688186cfe5e458043b89503fa143e9fab5
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 13e5b445544f75614b282c7ba753ee822a0af1b875fd7b63c6d37081460b34c4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: daf94b74f0fee7a135c8b02561d3947f0acaf05c0e254005dcbbcfa1377e73ac
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 4e539e5f897a703e52b0b4cc567734b93bb08b9d1738ff54d78cf4f1c2615c69
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 14f079338b0d24f1e9a39327d5c3518cf9a7f4ff1e34c0e5393698569604ae50
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f0d2113a4d57a4a5b7e228d949856861ca7f963fe7c403881ee23be6b97f7656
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
    sha256: 92f7eb4858c55415ecb729c73b96ed6a1d5f67cd18907f3a551c10f4a763e33f
    role: context
  - path: research/aerobic-causal-sources-2026-12-12.json
    sha256: 700a2750e6a2be31cd994f9d7327e441a45008259e2dd66d0b4e4dabf9b1855f
    role: context
  - path: research/caseinase_activity-causal-sources-2026-12-13.json
    sha256: 1d3ee0b6388f30d086df0f65f408bd5433eb87efd268adf88897c4bdbb45a1e7
    role: context
  - path: research/fermentation-parent-causal-research-2026-12-11.md
    sha256: 0362b9003faeac0751a3d354fd2f3df11f40721562680251fe7020f842401a51
    role: context
  - path: research/fermentation-parent-causal-sources-2026-12-11.json
    sha256: b356db5fa922349aba7a373ea691929ab14c491926a19dc4a1701bd95f6b6cd7
    role: context
  - path: research/fungal_hartig_net_formation-causal-sources-2026-12-14.json
    sha256: a60898fe6ba43c92225f4c10ba51ca2c7216f2b45c53192dfb9263c6a89bac22
    role: context
  - path: research/lactate-causal-research-2026-12-11.md
    sha256: ca1ef4ebbd9b4f7fc220af3701620b5c2e2fc17fe7747c1d08cedd385f401a9d
    role: context
  - path: research/lactate-causal-sources-2026-12-11.json
    sha256: eda359c738a661ea7c1f7d8a0385103fca816a621e67c8de1ff9093e7c2088e9
    role: context
  - path: research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: b309afe0524a1245304b2ccb27a69d08e29c27415d97bd9842e9133186c1c84a
    role: context
  - path: research/metabolism-causal-sources-2026-12-12.json
    sha256: ea343eb1acd0a92cc76677dabc6620cc4d8992bae52d8c9dd2d5a730ee483c82
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
    role: context
  - path: research/respiration-causal-sources-2026-12-12.json
    sha256: ef1ea67fd2e881b26ce045060509c396bdb750c0a2791845baf1149846e0438c
    role: context
  - path: research/tetrad_arrangement-causal-research-2026-12-18.md
    sha256: 21d60906a370a0b8d3d3c6b722ae3785b570d0fab85f2106d0bd4e35950cb828
    role: context
  - path: research/tetrad_arrangement-causal-sources-2026-12-18.json
    sha256: 6084f2ce4aff8d822820a1dbc11459c73b2c675159f880933daec5ff952a46bc
    role: context
  - path: research/traits/environment/desiccation_tolerant-deep-research-falcon.md
    sha256: d3a5a3352f99083f91ae85276c81e033439e1aae27b369b2d8a785727c94abef
    role: context
  - path: research/traits/environment/ionizing_radiation_tolerant-deep-research-falcon.md
    sha256: 4be48a7af3011dcce42622a6c2c9247bcce4d0c902aa64f5f7c9189ca8eb13e3
    role: context
  - path: research/traits/environment/piezotolerant-deep-research-falcon.md
    sha256: 51ccdfe0b44c4d0337f66f0260a500314de63b6871eb2b9f4e78434841013d46
    role: context
  - path: research/traits/environment/radiotolerant-deep-research-falcon.md
    sha256: e4f948fc8160b0f55dfbb1aca53a0f2e26f6fa3f21a278c896fc61f87fc49a1c
    role: context
  - path: research/traits/environment/temperature_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 5b87a257a707581ddbffa00c15de2bd3741ddf592a7a5dd4d45cea7f1acf038e
    role: context
  - path: research/traits/environment/temperature_range-deep-research-falcon.md
    sha256: 82e145177f54343b9e1daf1f92e20eb440e5324187c9c3ff40418a067f48a1a8
    role: context
  - path: research/traits/environment/uv_radiation_tolerant-deep-research-falcon.md
    sha256: 93fd6352edb450b5c2d7260257e28e4c9cb562eb0eacd027f6996e133b7d3214
    role: context
  - path: research/traits/genomics/gc_high-deep-research-falcon.md
    sha256: 23be16c0bad4cceb49b082e5eb95baee64c42919919eaaf902369f00e5821f18
    role: context
  - path: research/traits/genomics/gc_mid1-deep-research-falcon.md
    sha256: c5576c0692fee9d339f2cb23a929c3359ca8e3d8c28ed91126d44f765ce192ad
    role: context
  - path: research/traits/genomics/gc_mid2-deep-research-falcon.md
    sha256: 4575b05d23c93a7d2d6ce83b15fe0a919589f39bdc1a4756e0e831a1417085b6
    role: context
  - path: research/traits/genomics/ploidy-deep-research-falcon.md
    sha256: 24b187e63342be9dee90100bfb6a270184fe137d74229ed1d4d059c3ec19adaa
    role: context
  - path: research/traits/genomics/restriction_modification_system-deep-research-falcon.md
    sha256: bdd317d57ae11253f5e1e2113cb330815b67d5fad4b2e2229a4d20346cc5675f
    role: context
  - path: research/traits/morphology/branched_shaped-deep-research-falcon.md
    sha256: 54a36024522e01f7e19e671aff69ac3494e3d4ec0c50ebcb1e7fd9e84cd6f29d
    role: context
  - path: research/traits/morphology/carotenoid_pigmentation-deep-research-falcon.md
    sha256: 6b94d49b98f63fa704ef7e1b8804e8081e2a74e7bec1bf0b9bb9b83dee9ba4b0
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/diplococcus_shaped-deep-research-falcon.md
    sha256: 3a779e39e0c81d6b7ff9c4dfcdfbc28efa829aa0e955450ed3e2db99a3eae8f0
    role: context
  - path: research/traits/morphology/dumbbell_shaped-deep-research-falcon.md
    sha256: de1eec9c1cd53665aec1fae24a0f2adbfe4c7bdbf064fb23ce16adfb81284ac6
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/filament_shaped-deep-research-falcon.md
    sha256: 95ad9008d00d46aab05e9f127b69091ff0f40936df21a7035654a2ccc98d49ed
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/mycelial_growth-deep-research-falcon.md
    sha256: 01c32a0215146cd24ec8a90f4591957d62c9a9f29a2c2d41aaa9e7d29042c932
    role: context
  - path: research/traits/morphology/non_spore_forming-deep-research-falcon.md
    sha256: 49442c651cb9e82cce6d855ba339d4c0dbddd70fee346a85bab35fa4061a702d
    role: context
  - path: research/traits/morphology/orange_pigmented-deep-research-falcon.md
    sha256: 85f61d579b4b146fe4288024122038d17179e3a7ff7a8dd20b75e899482c4ab2
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
    role: context
  - path: research/traits/morphology/sarcina_arrangement-deep-research-falcon.md
    sha256: 256871716702086ff57deeb8bd891de0190dc30e1a096e8136a9522fe925b7dd
    role: context
  - path: research/traits/morphology/sphere_shaped-deep-research-falcon.md
    sha256: eecbf85c308c10fa6b7a6126f1e7bbce11b26599cf95a447f6075430a6c009dc
    role: context
  - path: research/traits/morphology/spindle_shaped-deep-research-falcon.md
    sha256: fa6c14fd2fbc14bfbc763c6f5255d0cde588f54930c9b39cab06235f4fa0bdb8
    role: context
  - path: research/traits/morphology/staphylococcus_arrangement-deep-research-falcon.md
    sha256: 83d2d64b73f406681ef309cc7f24f0c5e8de474d000eb598efd77df90c4e3731
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
    role: context
  - path: research/traits/morphology/tetrad_arrangement-deep-research-falcon.md
    sha256: d323c5c3b809407b58058e887119a8a47f4231f3ad0a7899effbab8032810004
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
  - path: scripts/add_abia_system_trait.py
    sha256: 3918b4390cee0db994dcca2d132e52b3fbff644f44b4dc9588f4b8a5223f412d
    role: context
  - path: scripts/add_abiv_system_trait.py
    sha256: 5fa681230e6513ade1c5edc3172ea0c8aa86160bfd64d13ddfe3c3b1615d9fa0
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
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/build_sequence_map.py
    sha256: 07072be9df8fac8b39c24f298d2085764853ae27ec9d6a76e3ee9d7beba6cdcf
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/embed_map.py
    sha256: e7392a8a0a46275d134e6e03a8759200ad0c7e1ac2a33c094ac256b083148b90
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_uniprot_instance_groundings.py
    sha256: 07d2a5405cff5857239757e0a3791f411b1d25709a5760c1e49553eed066993d
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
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
  path: data/traits/morphology/tetrad_arrangement.yaml
  target_id: traitmech:000119
  label: tetrad arrangement
  ownership_note: Check transient groups of four cocci in Deinococcus. Distinguish
    the orientation and closure of the new septa from splitting of the older junction.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000119
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The former general account and its examples did not distinguish which
      wall had closed from which wall was about to split. The new graph uses R1 for
      the division cycle and keeps only the independently verified mutant as an additional
      example.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000119
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000119
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000119
  command: uv run --offline python .temp/causal-20261210/inspect_cellseparation_final_v1.py
    cellseparation v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000119
  command: uv run --offline python .temp/causal-20261210/verify_coccalgroups_products_v1.py
    cellseparation v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 9 retained files and 15 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000119
  command: uv run --offline python .temp/causal-20261210/verify_cellseparation_division_sources_v1.py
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
  - traitmech:000119
  command: uv run --offline python .temp/causal-20261210/check_cellseparation_candidates_v1.py
    coccalgroups check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q9RWN5, UniProtKB:Q9RUL5.
  target_ids:
  - traitmech:000119
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/quadform-canary --out .temp/causal-20261210/quadform-canary-uniprot.tsv
    --accession Q9RWN5 --accession Q9RUL5
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 5 unresolved, 7 absent from abstracts, 2 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000119
  command: just verify-snippets --record .temp/causal-20261210/quadform-record-draft.yaml
    --out .temp/causal-20261210/quadform-live-snippets.tsv --delay 23
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: passed
  required: false
  summary: 12 absent from abstracts, 2 verified in abstracts. The full microscopy
    articles supply the angle, growth phases, native strain and locus. The two abstract
    records establish the limits of the septal-tilt comparison and the Micrococcus
    example.
  target_ids:
  - traitmech:000119
  command: just verify-snippets --record .temp/causal-20261210/quadform-record-draft.yaml
    --out .temp/causal-20261210/quadform-live-snippets-v2.tsv --delay 36
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.2425047122
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12088418.1/PMC12088418.1.xml
    — Figure 1A and Results
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: supports
  summary: The authors distinguish a two-cell unit and a four-cell unit. The two new
    septa close as the pair develops into a tetrad. In exponential phase it is briefly
    visible before separation into two pairs.
  snapshot_sha256: 3a977fcc17c344e339c098f2e3e9eac86801e443b4f80461ffa31da65e3053bb
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41467-019-11725-5
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6707255.1/PMC6707255.1.xml
    — Results, Figure 1 and accompanying text
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: supports
  summary: An approximately elliptical two-cell unit divides to form a transient tetrad.
    Its constituent cells change from roughly hemispherical to nearly ellipsoidal
    as they grow.
  snapshot_sha256: bc7d217130e82a9c6714bafaa1abd480680002417a80e1f0a09e50a74715de84
- evidence_id: source-3
  kind: database
  reference: source:uniprot:ftsz-dr-0631-r1-json
  locator: https://rest.uniprot.org/uniprotkb/search — Q9RWN5, version 154
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: context_only
  summary: The entry links ftsZ to DR_0631 and identifies ATCC 13939 and R1 in organism
    243230. Sequence version 1 is the native reference.
  snapshot_sha256: 104771f071de0d8136ca9a37f28fa4f7b6a730fd3d22d51655de1acdd8b4fd33
- evidence_id: source-4
  kind: database
  reference: source:interpro:ipr000158-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000158/ — Family identity
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: context_only
  summary: IPR000158 designates the cell division protein FtsZ family. The accession
    matches the family cross-reference in Q9RWN5.
  snapshot_sha256: 65d72e477442b256cb952c17f03e65e3b8e93237a987ba542d4394ed49dd42f6
- evidence_id: source-5
  kind: database
  reference: source:interpro:ipr007793-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007793/ — Metadata
    and description
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: context_only
  summary: The entry classifies DivIVA as a family. Its description includes a Bacillus
    subtilis example.
  snapshot_sha256: f8d527e9eaf18c01f0cda51d6054cff78c400cef8096cb2698254f8d7ec1d8c2
- evidence_id: source-6
  kind: database
  reference: source:uniprot:dr-1369-r1-json
  locator: https://rest.uniprot.org/uniprotkb/search — Q9RUL5, version 125
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: context_only
  summary: The entry reports the submitted DivIVA name, locus DR_1369 and sequence
    version 1. It lists ATCC 13939 and R1 for organism 243230.
  snapshot_sha256: 56e9ad6d278cd2670603c42eb11510c45aae0488e538bf4d9a8db14c66a520eb
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.00163-21
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, phenotype
    comparison
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: supports
  summary: The authors report tilted septa alongside smaller cells and slower growth
    in the comparison. They also report recovery of the usual features.
  snapshot_sha256: d519ba5350313fe241606322f8efba9e7f39064d7fc988fd554e798a5a14e2c0
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1128/spectrum.03141-22
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10100863.1/PMC10100863.1.xml
    — Strain table and text
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: supports
  summary: The authors identify R1 as ATCC 13939. This is the organism in UniProt
    Q9RUL5.
  snapshot_sha256: 996dab99f78721815b33f53cee19ef0a81317502a74fb88e3d2a43cdcdaff07a
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1111/j.1348-0421.1990.tb00992.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, microscopy
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: supports
  summary: The four-cell surface examined by scanning electron microscopy belongs
    to the MT mutant. The paper separately mentions the wild type IFO 3333.
  snapshot_sha256: ffde7bd35d7fca529fb93800a4cadc7d868cde38f96a436f606485b7f68a109e
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000666
  accessed_at: '2026-12-18T15:59:25.306978Z'
  support: supports
  summary: The parent is the cell shape concept in METPO. TraitMech supplies the local
    class and its placement. The related synonym refers to cocci that form tetrads.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: meaning
  area: identity
  topic: A four-cell arrangement
  outcome: supported
  summary: The count and division planes come from the microscopy studies. The local
    term keeps its cell shape parent. The separate Micrococcus report describes only
    the MT mutant.
  target_ids:
  - traitmech:000119
  evidence_ids:
  - source-2
  - source-1
  - source-9
  - release-metpo
- assessment_id: timing
  area: graph
  topic: Geometry and the time of separation
  outcome: supported
  summary: Two new septa cross the previous plane at about a right angle. When they
    have closed the older junction still holds the group together. The DivIVA study
    supports a role in orientation, with coincident effects on other aspects of growth.
  target_ids:
  - traitmech:000119
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - release-metpo
- assessment_id: reference
  area: grounding
  topic: Separating protein family, strain and reporter
  outcome: supported
  summary: R1 and ATCC 13939 identify the parent. The FtsZ locus is DR_0631. The independent
    report assigns DivIVA to DR_1369. Both unreviewed references match that strain
    and the family terms describe the proteins independently of taxon.
  target_ids:
  - traitmech:000119
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-8
  - source-6
  - source-5
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 15 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 9 external files. External file counts are 9 locally imported
    with publication pending. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - traitmech:000119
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
  - release-metpo
findings: []
actions: []
links:
- research/tetrad_arrangement-causal-sources-2026-12-18.json
- research/tetrad_arrangement-causal-research-2026-12-18.md
- history/records/tetrad_arrangement/2026-12-18T160250Z-codex-0b238c.yaml
limitations:
- The two cells of a pair can start septation at different times. The measured angle
  is a distribution.
- The orientation comparison also affected growth and cell size. The evidence does
  not establish that DivIVA sets the angle by a direct mechanical action.
- The Micrococcus study describes the MT mutant. Its surface morphology gives no evidence
  for transferring the Deinococcus mechanism.
tags:
- microbiology
- microbial-physiology
- tetrad_arrangement
- primary-evidence
```
