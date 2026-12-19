# Two growth rates at one temperature in Halomicronema hongdechloris

- Review: 20261219T061545Z-growth-at-32-degrees-in-a-stromatolite-cyanobacterium
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T01:37:18Z
- Finished UTC: 2026-12-19T06:15:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The observation is a rate at a single temperature in the nutrient comparison. The companion temperature series supplies context for interpreting the rate.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 47ca13d1bcf61006084dddec38456910781806c9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000452 | data/traits/environment/temperature_range_mid3.yaml | maintained | temperature range mid3 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000452 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000452 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000452 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000452 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000452 | The source check verified the ontology, 4 retained files and 6 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000452 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000452 | 2 unresolved, 2 absent from abstracts, 2 verified in abstracts. Two excerpts match the cyanobacterial abstract. The source of the isolate and the later database definition were checked in the full articles. The index could not resolve the 2021 classification paper, checked in the archived PDF. |

## Scientific And Domain Assessments

### Identify the organism behind the measurement

identity: supported. Targets: METPO:1000452.

The authors identify the strain by its origin in Shark Bay stromatolites and name Halomicronema hongdechloris. The record uses the independently verified species identifier and does not infer a collection number.

### Keep the two rates at 32 °C separate

graph: supported. Targets: METPO:1000452.

Figure 5B reports the rate of 0.22 per day in a nutrient comparison. The introduction and conclusion identify its temperature. Figure 4A gives 0.17 per day at 32 °C within a separate series. The nutrient comparison supplies the single observation in this class.

### Separate growth temperature from breadth

graph: supported. Targets: METPO:1000452.

Table 1 of the 2021 paper permits one strain to occupy several growth temperature classes. The difference between the endpoints receives one separate assignment. The later BactoTraits release retains this distinction with different thresholds. The class here follows the pinned METPO release.

### Source coverage and record history

provenance: supported. Targets: METPO:1000452.

All 6 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 4 external files. External file counts are 3 locally imported with publication pending, 1 verified in the local catalog without a publication receipt. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fpls.2014.00067; https://pmc-oa-opendata.s3.amazonaws.com/PMC3934312.1/PMC3934312.1.xml — Isolate origin, Figure 4A and the discussion of temperature and Figure 5B, introduction and final paragraph | supports | The authors describe a Shark Bay stromatolite isolate of Halomicronema hongdechloris. Growth occurred in the 20–39 °C comparison. The authors did not find a significant difference between the rate at 32 °C and those at 27 or 39 °C. The separate nutrient comparison gives a rate of 0.22 per day at 32 °C. Figure 4A reports a different rate of 0.17 per day at the same temperature. |
| source-2 | source:ncbi:taxonomy-temperature-observations-six-isolates-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=2903,3077,1147,1209493,4911,1609559&amp;retmode=xml — Taxon 1209493, ScientificName and Rank | context_only | NCBI Taxonomy identifies Halomicronema hongdechloris as a species under taxon ID 1209493. This verifies the name and rank of the example. |
| source-3 | doi:10.1016/j.ecolind.2021.108047; https://hal.science/hal-03359287v1/document — Published pages 3 and 4, coding procedure and Table 1, Temp_range and Published page 4, Table 1, Temp_delta and Temp_opt | supports | Growth temperatures are coded in seven classes. One strain can have one to six assignments. The boundaries are 10, 22, 27, 30, 34 and 40 °C. The delta uses a separate calculation from the range and has five width categories. Each strain receives one width assignment and one optimum assignment. |
| source-4 | doi:10.1038/s41597-026-06652-2; https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml — Table 1, temperature_range and temperature_delta and Methods, coding of quantitative traits and Table 1, temperature_opt | supports | The temperature_range categories describe where growth occurs using the reported limits. The temperature_delta categories describe the extent of growth calculated from extremes. The coding permits a strain to occupy more than one category. The temperature optimum has a separate field. The five growth categories in this release differ from the thresholds in the METPO record. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000306, METPO:1000452 | supports | METPO supplies the temperature range parent and the synonym TR_30_to_34. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000146, PATO:0001492 | supports | PATO distinguishes the temperature at which growth was observed from the rate of growth at that temperature. |
| release-go | GO releases/2026-07-26; go.obo — GO:0008283, GO:0009266, GO:0009651, GO:0009767, GO:0015979, GO:0019684 | supports | Growth, photosynthesis and responses to temperature are distinct processes. None of those GO terms supplies a growth temperature or a numerical class boundary. |

## Limits And Additional Notes

- Total chlorophyll served as the basis for the growth estimate.
- The nutrient and temperature comparisons give different rates.
- The reported differences among rates at 27, 32 and 39 °C did not reach statistical significance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T061545Z-growth-at-32-degrees-in-a-stromatolite-cyanobacterium
kind: record
repository: culturebotai/TraitMech
title: Two growth rates at one temperature in Halomicronema hongdechloris
started_at: '2026-12-18T01:37:18Z'
finished_at: '2026-12-19T06:15:45Z'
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
summary: The observation is a rate at a single temperature in the nutrient comparison.
  The companion temperature series supplies context for interpreting the rate.
source:
  git_revision: 47ca13d1bcf61006084dddec38456910781806c9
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
    sha256: c777d0129734f25d996b7b34482c40b6dc6b1f58b3d6bc1e6f770729be54a904
    role: context
  - path: app/dashboard/priority.json
    sha256: 2f363cf7ac2d6f86616afc7df2c5423f912cbb67c788feeca06d73a6e069aa2e
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/environment/temperature_delta.yaml
    sha256: 2006a9593328a78956c469a201979e46786da3241871bf4315ea9d77c06b4b9d
    role: context
  - path: data/traits/environment/temperature_delta_mid1.yaml
    sha256: 0e2c151e306d7d796633867d918f16f04a58ad89d80a76129306ecc44f6fd7ac
    role: context
  - path: data/traits/environment/temperature_optimum.yaml
    sha256: 355fa6ff200b10f956725ed1f9ffc3dc742c1e26a6326e6818b873d4d891bf90
    role: context
  - path: data/traits/environment/temperature_optimum_low.yaml
    sha256: fdbf1255c45aeb17a5eb8a6207a7be75105ed9e04140a3eb5099a384d1d96d8e
    role: context
  - path: data/traits/environment/temperature_optimum_mid1.yaml
    sha256: 4d7712c1415ea91d408004a815ed199fd9c9567a54a908785455157ff15e4068
    role: context
  - path: data/traits/environment/temperature_optimum_mid2.yaml
    sha256: ae9f738efe771bc3bd8a0b66edb1b401f2fa7d932345dccdcd2241f7b277c29a
    role: context
  - path: data/traits/environment/temperature_optimum_mid3.yaml
    sha256: ee0c3ba816d14b483dcef45ec4f8da7d08e46c139b0a9ed7ae2401a4cc83e6a0
    role: context
  - path: data/traits/environment/temperature_optimum_mid4.yaml
    sha256: 907f34e5e9b5659e35f3c177aba4443e4f77996c36061c7bd12df055e6e0ee23
    role: context
  - path: data/traits/environment/temperature_range_high.yaml
    sha256: b89fd4af5fc5aaeb7217777b3a6148e5333a5dc4f3d0e3fb0980ad3fbfa66bd8
    role: context
  - path: data/traits/environment/temperature_range_low.yaml
    sha256: 33209ba36f921df1fda0cbead3a712b48bccd847996ecb0330b5f2de356b2c00
    role: context
  - path: data/traits/environment/temperature_range_mid1.yaml
    sha256: 36c07b5f17e8a08e1915b45da766d27d994bc44a9faf839581135ef1fdc70744
    role: context
  - path: data/traits/environment/temperature_range_mid2.yaml
    sha256: e5778d9d7d7244d5e50580786af083cdadada1a95ff576e4dffe5f06c00783ae
    role: context
  - path: data/traits/environment/temperature_range_mid3.yaml
    sha256: 5318ee8c2dffc100f714d6b767173c4a2e3f6ec6000896b2216be091b9582e71
    role: target
  - path: data/traits/environment/temperature_range_mid4.yaml
    sha256: e7ea57fb7ef8c2839fa87bcc01b82d54956cfc25d7210c8a0c547711d9e56b11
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
  - path: history/records/temperature_optimum_mid1/2026-09-15T070759Z-codex-35d0a7.yaml
    sha256: c10f51ae7c1806d27cf51df19d9b2e8a601cbdae078a9cf1de8ffab49f339a53
    role: context
  - path: history/records/temperature_optimum_mid3/2026-09-15T070800Z-codex-44b4c3.yaml
    sha256: 410c667e0f7988e3f8df1319c4e42326130b5ee46b34854009b8a744b67ab5e7
    role: context
  - path: history/records/temperature_range_mid2/2026-09-15T070801Z-codex-bd686f.yaml
    sha256: 6379be2191db95549d4360d993f972d804905379ccfe87eeee35d76cbfee8672
    role: context
  - path: history/records/temperature_range_mid3/2026-09-04T040000Z-codex-b4cccd.yaml
    sha256: f9d3bcf029e4ef2cf18d27dd0476e931955f2d428351687a5cad2a84c9a49d95
    role: context
  - path: history/records/temperature_range_mid3/2026-09-04T220000Z-codex-183.yaml
    sha256: e223727244f0ec4f0659e149783d5d2f54ce15f38cce2434c063383b400f1a29
    role: context
  - path: history/records/temperature_range_mid3/2026-09-08T033000Z-codex-92877e.yaml
    sha256: 8136f81a463bfd470c6b851e033de476b70014bc1f9c8330413cc30f54e018e4
    role: context
  - path: history/records/temperature_range_mid3/2026-09-15T070801Z-codex-03a328.yaml
    sha256: 81ae8149bb4c24cfda890a009aaa349fe7fc199f8bee6d1eddc6c5fa2b76358f
    role: context
  - path: history/records/temperature_range_mid3/2026-12-19T052429Z-codex-ff5c93.yaml
    sha256: a362f4952abda5d364a01ab499871591d26cf51f736d9674b348b74fd38403d7
    role: context
  - path: history/records/temperature_range_mid4/2026-09-04T042000Z-codex-dc46b8.yaml
    sha256: f8bec40942e0e582c4a9afb3fbf6b5bc6baecfc1c56397815ef868df13797bfd
    role: context
  - path: history/records/temperature_range_mid4/2026-09-04T230000Z-codex-183.yaml
    sha256: 06e8a85e8f9e79e4a9fcfc987d8ac1be8512c954dccfa252a05cc94411470df5
    role: context
  - path: history/records/temperature_range_mid4/2026-09-06T133000Z-codex-51e9d3.yaml
    sha256: e1f27934d4616612490374eb314c22b9b047fa305f2a37735af91809d243361b
    role: context
  - path: history/records/temperature_range_mid4/2026-09-08T033000Z-codex-8e41e3.yaml
    sha256: 843c1f43287234961002be15bccf161e3b07bdbf2f59a9e75c01b196f9a491e4
    role: context
  - path: history/records/temperature_range_mid4/2026-09-15T070802Z-codex-c3d317.yaml
    sha256: 631748fbe499f406bd5fa7bbbf49698a78e7a0a929497e1d12ca9e159230b88c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 0658d11ae1de05ccc92db129c44c3258c1d4ee0f791fdb02d6c2c9a9688af3ac
    role: context
  - path: pages/category/physiology.html
    sha256: bd0f8b9b3a3ec32a2a664a8955cbb057e654a0e761ebd89f48c603be54beda7d
    role: context
  - path: pages/data/traits.json
    sha256: e968ff1fe6d855a07bc86bbcaf507128ad88ea96025972b353a0876e80d078b7
    role: context
  - path: pages/traits/environment/temperature_range_mid3.html
    sha256: 74191fd760828a25cdb9ed1072544f59d12d65a553d34fe2a744d6fb26b58db8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 26e7afa57244323438f40f64aab3be512afc8849be36e022365abb6f5d69485a
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2b5838db279abedd066767a6fe893d7cc271c3e3ea4ee3441a17123858b634e3
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 477dc54bf26f1eac0964946a3b98a3677e337304e3ff626f82b984b746413b85
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b0cf2ce523290c3cd450bb4fd0c09979a14671f73de79a24fccc62c56dff62de
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c30439ac3c0e9d6c858168367ce19690a41de6e5f09cdce7446a7bac0b7e4ff7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/cell_width-causal-research-2026-12-17.md
    sha256: 47f3c4c6456de5f0847b66d239ab90deb78c4491962df01292e824fa182b54c9
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/cell_width_small-causal-research-2026-12-17.md
    sha256: ba2a96180fd3fe6437a125d8838acc44576af7a66883d3955beeac2fdc171670
    role: context
  - path: research/chemoorganoheterotrophic-causal-sources-2026-12-17.json
    sha256: 9e1a3cf6ef9c1db8634df1d2fabfdc32308f8e5ed103e95c7a306c336ed6d795
    role: context
  - path: research/coccolith_production-causal-sources-2026-12-15.json
    sha256: 60a7ea7b998940505c9c506d7f48d7b91d4a855b5c908f84d217468bafaf4aaf
    role: context
  - path: research/coenobium_formation-causal-sources-2026-12-16.json
    sha256: 356e616b4e4e84ea348c8d7042732381db6479f2b93de7437064aed4dafaa938
    role: context
  - path: research/constricting-ring-causal-sources-2026-12-10.json
    sha256: 5d796d24b62cb50b2e0a4d4707dd4ea8ef416c7123aa8183f91d718607273adb
    role: context
  - path: research/h2co2-causal-sources-2026-12-11.json
    sha256: 0e1626a825f4f93ccd53477b28cf8c28465ed2871627b3f82e732754deb01eca
    role: context
  - path: research/lipophagy-causal-sources-2026-12-14.json
    sha256: bbf15cc98b2541f4ac075182e4e29b228bac4c553a7b158bdc1446b7e738c872
    role: context
  - path: research/sulfur_globule-causal-sources-2026-12-10.json
    sha256: 60ce630d4c0995abe09afc0f9e96c40a78d4f5431cd45e639589745963cd7f8c
    role: context
  - path: research/temperature_range_mid3-causal-research-2026-12-19.md
    sha256: f9d2748c7aa04d74379ee75bb90053830c5361548d3fd54e9f4da21c1230405e
    role: context
  - path: research/temperature_range_mid3-causal-sources-2026-12-19.json
    sha256: 2e5b099c0309d93d31b57a21d1165b0e06410e94192be3c1ec4a1d5c6010a3a9
    role: context
  - path: research/three-hydroxypropionate-four-hydroxybutyrate-causal-sources-2026-12-12.json
    sha256: a60aa0bd1fd046d179d2cb4aa3a80896242573d0524f44903e7cc362c7a2f87d
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
    role: context
  - path: research/traits/environment/extreme_hyperthermophilic-deep-research-falcon.md
    sha256: f2329ea4ed1800b1d27535955cf19c6f5bbadc0ad5894460840201fddab2a0af
    role: context
  - path: research/traits/environment/facultative_psychrophilic-deep-research-falcon.md
    sha256: f8cea20600be0f81b3547240716dea12d8e931800bc5a3965a7d7fd42f195b79
    role: context
  - path: research/traits/environment/growth_range_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: d1dba3aaed1555c8c1e4d0f6249af33033cf750fc5abe2fb448e46ffdc42431e
    role: context
  - path: research/traits/environment/hyperthermophilic-deep-research-falcon.md
    sha256: 67c1af157531cb2532335a5f209fafc5cc8cdc750abe6496f399ab8157eade75
    role: context
  - path: research/traits/environment/psychrophilic-deep-research-falcon.md
    sha256: 5561249c368f27cb8eb7c15dc94519d64b5de6844324fb86faf0258e49bbbe96
    role: context
  - path: research/traits/environment/psychrotolerant-deep-research-falcon.md
    sha256: 86d68a88622ba59e17281caeb6f172e5d2721c64ef9293fe91e6b837611068cb
    role: context
  - path: research/traits/environment/temperature_delta_mid2-deep-research-falcon.md
    sha256: 00a281d08a4887fb1aabec3fa08016c646e419ed5212287f1c3ef3cdb1abbab2
    role: context
  - path: research/traits/environment/temperature_optimum-deep-research-falcon.md
    sha256: b72cf3545cb53caec432c81c4f8774cc7ec64d86df11384c7f30d0659a74c005
    role: context
  - path: research/traits/environment/temperature_optimum_high-deep-research-falcon.md
    sha256: bdcb409d66de87d71e6dd844f794cedcd82e46833d9d2bd8aaf3bf73c599bf1c
    role: context
  - path: research/traits/environment/temperature_optimum_low-deep-research-falcon.md
    sha256: 0d7c573d452588671497887775f6a85a24d7b2a98c3b708f5dfc3924018a751c
    role: context
  - path: research/traits/environment/temperature_optimum_mid1-deep-research-falcon.md
    sha256: c2f2110483e480e51bb8e32559d59470d6de1494262009273b5f36328b4cb388
    role: context
  - path: research/traits/environment/temperature_optimum_mid2-deep-research-falcon.md
    sha256: 566ee887525ddef81dd024e7c3e9684093194c086ebba166a5a5fc16b20cae33
    role: context
  - path: research/traits/environment/temperature_optimum_mid3-deep-research-falcon.md
    sha256: e71fc02016c3323cfc62c33cf6f615f99bf567ed40095b65eedd4269308808dd
    role: context
  - path: research/traits/environment/temperature_optimum_mid4-deep-research-falcon.md
    sha256: 279ba9abc7c2b28b72b0f24a3bd372b976121bc9e28087c5c1ea44dd3d1acdd4
    role: context
  - path: research/traits/environment/temperature_optimum_very_low-deep-research-falcon.md
    sha256: 850f8d349943de070832602fdf2fd348eeee1c4140a52ec2c27d34356cabc56b
    role: context
  - path: research/traits/environment/temperature_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 5b87a257a707581ddbffa00c15de2bd3741ddf592a7a5dd4d45cea7f1acf038e
    role: context
  - path: research/traits/environment/temperature_preference-deep-research-falcon.md
    sha256: 2d198f87d2ccb7759ae7b9e0653208d945187eb8bed6e6eb046e5d38ca4f8721
    role: context
  - path: research/traits/environment/temperature_range-deep-research-falcon.md
    sha256: 82e145177f54343b9e1daf1f92e20eb440e5324187c9c3ff40418a067f48a1a8
    role: context
  - path: research/traits/environment/temperature_range_high-deep-research-falcon.md
    sha256: 0d931c9ad0d465cacf6239af7f44d75d93e53c9a5d17a6869a67b5ee86913959
    role: context
  - path: research/traits/environment/temperature_range_low-deep-research-falcon.md
    sha256: 65b1e96996c48f0a6d8b7f9ff26d8f97cfddd09095dbea481400b51cdeef7073
    role: context
  - path: research/traits/environment/temperature_range_mid1-deep-research-falcon.md
    sha256: 28dd2c073148c442458d3feee820d5d4d33c6ab3ed0f886d94061112ffe0e8c1
    role: context
  - path: research/traits/environment/temperature_range_mid2-deep-research-falcon.md
    sha256: fcfa93d90e3ef895bd20d0dcb52aef05f95048b42b74a56d7b9e4b2800739558
    role: context
  - path: research/traits/environment/temperature_range_mid3-deep-research-falcon.md
    sha256: 3f963b9266f18d49c219ddc5fca0dbfe9970c724d3c3cadb6c15dbc62202fcd3
    role: context
  - path: research/traits/environment/temperature_range_mid4-deep-research-falcon.md
    sha256: 5fe3ed7246a34df48519aa902807e9af7b0755a06141403d2cf89d92ebe21bd9
    role: context
  - path: research/traits/environment/temperature_range_very_low-deep-research-falcon.md
    sha256: ad9558548c977b094ab7df525cf28f8e341ab782994bd026e7b5b4bfe65db47e
    role: context
  - path: research/traits/environment/thermophilic-deep-research-falcon.md
    sha256: 61e73e6d7d44e0d9d4752e19c864e5b0d1e8094777bbdfa208c08847ea1d3af2
    role: context
  - path: research/traits/environment/thermotolerant-deep-research-falcon.md
    sha256: 60eae98599f77d7c2fe3e59be521c724517c560391191ca16a6b21b9bd20dcb5
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-deep-research-falcon.md
    sha256: ee04376596c507f44a6440519100f9ab9b5c4dd5a0165766fee230847e40f8be
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: f98dca7aa9a218df7305df16fdcc1538c14f8cbc54fb4b718dbde1a6014a3635
    role: context
  - path: research/traits/physiology/bacterial_flagellar_filament_internalization-source-verification.json
    sha256: 5ad954ddec31293e3c45a6d12eb8cdde21dae56d0351ccb36b2a17bb29665c8d
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/nematode_egg_hatching_stimulatory_activity-source-verification.json
    sha256: aa3d0c7d9fd9365e62fbe38552e1a112d0e36cee811090cdd2a681beddbc98ab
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
  - path: scripts/add_coccolith_production_trait.py
    sha256: 3cc44a1aa92ecaa24b442393b6934b33b4ca9392611ce09b18440085045bdcb0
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
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_temperature_optimum_high_graph_183.py
    sha256: 7d2c6bee0f2af46cec82afe93b93b5a993ffb6042f953e7793b2bbc6ea713504
    role: context
  - path: scripts/connect_temperature_optimum_very_low_graph_183.py
    sha256: 4749be5b5aacc87817ea013e587c41096e8a213c93dde74546f4906a0a08dc7e
    role: context
  - path: scripts/connect_temperature_range_mid3_graph_183.py
    sha256: 0b72a42532f79c8efef52aaec4e60e0b58a7c8b9bc7ec288b9fa21a4c0e25656
    role: context
  - path: scripts/connect_temperature_range_mid4_graph_183.py
    sha256: dd4b85888e88346adb515170c8fa37d542c7c7d9307d8a9fc63b22bdd6fb8b70
    role: context
  - path: scripts/connect_temperature_range_very_low_graph_183.py
    sha256: 71755acb7ce3311fd473c8bef9a71dfed5fc6b8089b79cf33ea95cd5d1dad0a1
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_protein_vs_activity.py
    sha256: 0b183248ff22d3d8aa66b35aece40c53b516684ca499cf73b7714206031dad49
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_temperature_optimum_high_graph_183.py
    sha256: ed7b046129400db1fa4352250d27569e0844ef837000577f1448e565a0e60576
    role: context
  - path: scripts/review_temperature_optimum_very_low_graph_183.py
    sha256: 17e41b0426e6c41a43e7624799cf35db9737ef372d3aeb3ea40ac0a2dce20869
    role: context
  - path: scripts/review_temperature_range_mid3_graph_183.py
    sha256: 623668a7f0f2cd487c096c2b786471fe986f64cfd5c34edad30422299f03794a
    role: context
  - path: scripts/review_temperature_range_mid4_graph_183.py
    sha256: 51611a8200146f1887831e5b2a49800151dc0b112d177853c3055dd442852a5a
    role: context
  - path: scripts/review_temperature_range_very_low_graph_183.py
    sha256: 4a48e54f1e448c2a4f67088cce8ecfe248f81034faf7271ab272e45e9e2541d4
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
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
  path: data/traits/environment/temperature_range_mid3.yaml
  target_id: METPO:1000452
  label: temperature range mid3
  ownership_note: Distinguish the rate measurement at a fixed 32 °C in a comparison
    of light responses from the broader temperature series for the same cyanobacterium.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000452
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The full temperature series crosses several bins. It remains outside the
      example. The previously cited 33 °C difference between 17 and 50 °C also fails
      to identify a measured point in the class.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000452
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000452
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000452
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_temperaturebands_final_v1.py 8bc3370b807af9be086971fba65446bc9394e494b07d6d3e3c2ed4d2da8063cc
    temperaturebands v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000452
  command: uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify temperaturebands v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 4 retained files and 6 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000452
  command: uv run --offline python .temp/causal-20261210/verify_temperaturebands_intervals_sources_v1.py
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
  - METPO:1000452
  command: uv run --offline python .temp/causal-20261210/check_temperaturebands_candidates_v1.py
    temperaturebands check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 unresolved, 2 absent from abstracts, 2 verified in abstracts. Two excerpts
    match the cyanobacterial abstract. The source of the isolate and the later database
    definition were checked in the full articles. The index could not resolve the
    2021 classification paper, checked in the archived PDF.
  target_ids:
  - METPO:1000452
  command: just verify-snippets --record .temp/causal-20261210/trmidthree-record-draft-v3.yaml
    --out .temp/causal-20261210/trmidthree-live-snippets-v2.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fpls.2014.00067
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3934312.1/PMC3934312.1.xml
    — Isolate origin, Figure 4A and the discussion of temperature and Figure 5B, introduction
    and final paragraph
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: supports
  summary: The authors describe a Shark Bay stromatolite isolate of Halomicronema
    hongdechloris. Growth occurred in the 20–39 °C comparison. The authors did not
    find a significant difference between the rate at 32 °C and those at 27 or 39
    °C. The separate nutrient comparison gives a rate of 0.22 per day at 32 °C. Figure
    4A reports a different rate of 0.17 per day at the same temperature.
  snapshot_sha256: 87c27939f61c1e09dfca17c4aca2783564a0cfb3cd892aac65fd471204ccbb80
- evidence_id: source-2
  kind: database
  reference: source:ncbi:taxonomy-temperature-observations-six-isolates-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=2903,3077,1147,1209493,4911,1609559&retmode=xml
    — Taxon 1209493, ScientificName and Rank
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: context_only
  summary: NCBI Taxonomy identifies Halomicronema hongdechloris as a species under
    taxon ID 1209493. This verifies the name and rank of the example.
  snapshot_sha256: dc7e3224c91554b4f578bda6508da83ad28efe88e5f2d04498a8339ea556ff3a
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.ecolind.2021.108047
  locator: https://hal.science/hal-03359287v1/document — Published pages 3 and 4,
    coding procedure and Table 1, Temp_range and Published page 4, Table 1, Temp_delta
    and Temp_opt
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: supports
  summary: Growth temperatures are coded in seven classes. One strain can have one
    to six assignments. The boundaries are 10, 22, 27, 30, 34 and 40 °C. The delta
    uses a separate calculation from the range and has five width categories. Each
    strain receives one width assignment and one optimum assignment.
  snapshot_sha256: f4fc456e100e4fb8c0ced952ae838e4243c3ed27e4ad75aadbe4b46231524707
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/s41597-026-06652-2
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml
    — Table 1, temperature_range and temperature_delta and Methods, coding of quantitative
    traits and Table 1, temperature_opt
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: supports
  summary: The temperature_range categories describe where growth occurs using the
    reported limits. The temperature_delta categories describe the extent of growth
    calculated from extremes. The coding permits a strain to occupy more than one
    category. The temperature optimum has a separate field. The five growth categories
    in this release differ from the thresholds in the METPO record.
  snapshot_sha256: 04ba060a5a4b672c8c6af821c65d007ca72cd6bfad52933a1e5925f007e0f3ca
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000306, METPO:1000452
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: supports
  summary: METPO supplies the temperature range parent and the synonym TR_30_to_34.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000146, PATO:0001492
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: supports
  summary: PATO distinguishes the temperature at which growth was observed from the
    rate of growth at that temperature.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0008283, GO:0009266, GO:0009651, GO:0009767, GO:0015979, GO:0019684
  accessed_at: '2026-12-19T05:21:30.258592Z'
  support: supports
  summary: Growth, photosynthesis and responses to temperature are distinct processes.
    None of those GO terms supplies a growth temperature or a numerical class boundary.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: organism
  area: identity
  topic: Identify the organism behind the measurement
  outcome: supported
  summary: The authors identify the strain by its origin in Shark Bay stromatolites
    and name Halomicronema hongdechloris. The record uses the independently verified
    species identifier and does not infer a collection number.
  target_ids:
  - METPO:1000452
  evidence_ids:
  - source-1
  - source-2
  - release-metpo
- assessment_id: temperature
  area: graph
  topic: Keep the two rates at 32 °C separate
  outcome: supported
  summary: Figure 5B reports the rate of 0.22 per day in a nutrient comparison. The
    introduction and conclusion identify its temperature. Figure 4A gives 0.17 per
    day at 32 °C within a separate series. The nutrient comparison supplies the single
    observation in this class.
  target_ids:
  - METPO:1000452
  evidence_ids:
  - source-1
  - release-metpo
  - release-pato
- assessment_id: classification
  area: graph
  topic: Separate growth temperature from breadth
  outcome: supported
  summary: Table 1 of the 2021 paper permits one strain to occupy several growth temperature
    classes. The difference between the endpoints receives one separate assignment.
    The later BactoTraits release retains this distinction with different thresholds.
    The class here follows the pinned METPO release.
  target_ids:
  - METPO:1000452
  evidence_ids:
  - source-3
  - source-4
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 6 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 4 external files. External file counts are 3 locally imported
    with publication pending, 1 verified in the local catalog without a publication
    receipt. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000452
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - release-metpo
  - release-pato
  - release-go
findings: []
actions: []
links:
- research/temperature_range_mid3-causal-sources-2026-12-19.json
- research/temperature_range_mid3-causal-research-2026-12-19.md
- history/records/temperature_range_mid3/2026-12-19T052429Z-codex-ff5c93.yaml
limitations:
- Total chlorophyll served as the basis for the growth estimate.
- The nutrient and temperature comparisons give different rates.
- The reported differences among rates at 27, 32 and 39 °C did not reach statistical
  significance.
tags:
- microbiology
- microbial-physiology
- temperature_range_mid3
- primary-evidence
```
