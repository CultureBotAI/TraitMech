# A pH optimum from a soda lake isolate

- Review: 20261219T093858Z-optimal-growth-in-natronospira-proteinivora
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T03:26:42Z
- Finished UTC: 2026-12-19T09:38:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

This record classifies the external pH at which growth was best. Growth of BSker1 extended from pH 8.5 to 10.25. The authors identify pH 9.5 as the optimum.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 70e31b0aae48fd296c9ec8ed2c9118a9278ac474.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000458 | data/traits/environment/ph_optimum_high.yaml | maintained | pH optimum high |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000458 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000458 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000458 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000458 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000458 | The source check verified the ontology, 6 retained files and 6 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000458 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000458 | 2 unresolved, 3 verified in abstracts, 1 absent from abstracts. All three excerpts for BSker1 match the indexed abstract. The full table supplied the revised cutoff values. Both excerpts unresolved by the abstract index match Table 1 of the original BactoTraits PDF. |

## Scientific And Domain Assessments

### Match the organism and study identity

identity: supported. Targets: METPO:1000458.

The designation BSker1 in the species description matches the NCBI entry for Natronospira proteinivora. Bacillus aequororis 5-DB belongs to a separate study.

### Check the external pH for best growth independently

graph: supported. Targets: METPO:1000458.

The study reports a growth optimum within the pinned class. The upper limit exceeds 10, but the optimum and the lower growth limit both fall below 10.

### Match the observed pH to the pinned optimum class

graph: supported. Targets: METPO:1000458.

The pinned METPO release and Table 1 of the original BactoTraits paper separate the external pH optimum into four classes. The later release has five, and it distinguishes the optimum from the broader pH preference.

### Check the earlier interpretation of optimal growth

evidence: supported. Targets: METPO:1000458.

The earlier paper cites growth of 5-DB at pH 11. Its general classification of alkaliphiles and comparison of metabolic activity do not supply a measured pH optimum for this isolate.

### Source coverage and record history

provenance: supported. Targets: METPO:1000458.

All 6 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 6 external files. External file counts are 5 locally imported with publication pending, 1 verified in the local catalog without a publication receipt. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/ijsem.0.001983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=28758627&amp;retmode=xml — Abstract, pH interval and type strain identification | supports | Natronospira proteinivora BSker1 grew from pH 8.5 to 10.25. The authors give pH 9.5 as the optimum and identify the type strain as JCM 31341. |
| source-2 | source:ncbi:taxonomy-four-external-ph-optima-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=46632,2952158,1463663,1807133&amp;retmode=xml — Taxon 1807133, ScientificName and Rank | context_only | NCBI Taxonomy lists Natronospira proteinivora at species rank under taxon ID 1807133. This confirms the name and rank of the canonical example. |
| source-3 | doi:10.1016/j.ecolind.2021.108047; https://hal.science/hal-03359287v1/document — Table 1, printed page 4, pH optimum and range rows | supports | The authors distinguish four classes of optimal external pH from six classes describing where growth occurs. The optimum has one class per strain. |
| source-4 | doi:10.1038/s41597-026-06652-2; https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml — Table 1, pH_opt and pH_preference rows | supports | The later release uses five classes for the pH of optimal growth. Broader preferences occupy a separate row. |
| source-5 | doi:10.1155/2024/3087296; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=39081933&amp;retmode=xml — Abstract, scope of the comparison and conclusions | context_only | The authors identify 5-DB as a facultative alkaliphile. The comparison concerns responses to changes in pH and salinity. The abstract gives no pH value for optimal growth. |
| source-6 | doi:10.1155/2024/3087296; https://pmc-oa-opendata.s3.amazonaws.com/PMC11288695.1/PMC11288695.1.xml — Introduction, paragraphs 1 and 4 and Study aim, intracellular pH tables and discussion of metabolic intensity | context_only | The opening paragraph gives a general classification. A subsequent paragraph cites prior growth of 5-DB at pH 11. Neither provides an optimum measured for this strain. The authors compare metabolic and morphological responses. These measurements do not establish the pH of maximum growth for 5-DB. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000331, METPO:1000332, METPO:1000458 | supports | METPO places pH optimum high under METPO:1000331 and gives the related synonym pHO_8_to_14. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0001842 | supports | PATO:0001842 covers acidity in general. The measurements concern the pH of the external medium. |
| release-go | GO releases/2026-07-26; go.obo — GO:0006885, GO:0008283, GO:0009268, GO:0016887, GO:0046034, GO:0051453 | supports | The release distinguishes cellular responses to pH, control of intracellular pH and proliferation. Optimal growth is measured at an external pH. An intracellular pH measurement addresses a different variable. |
| release-chebi | ChEBI 254; chebi.obo — CHEBI:15378, CHEBI:26710, CHEBI:29101 | supports | The chemical entries distinguish a hydron, sodium ion and sodium chloride. None of them is a measurement of pH. |

## Limits And Additional Notes

- The earlier paper cites growth of 5-DB at pH 11. Its general classification of alkaliphiles and comparison of metabolic activity do not supply a measured pH optimum for this isolate.
- The comparison concerns the organism under the conditions studied. It gives no guarantee of optimal growth across other media or temperatures.
- The reported optimum does not identify its molecular cause.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T093858Z-optimal-growth-in-natronospira-proteinivora
kind: record
repository: culturebotai/TraitMech
title: A pH optimum from a soda lake isolate
started_at: '2026-12-18T03:26:42Z'
finished_at: '2026-12-19T09:38:58Z'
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
summary: This record classifies the external pH at which growth was best. Growth of
  BSker1 extended from pH 8.5 to 10.25. The authors identify pH 9.5 as the optimum.
source:
  git_revision: 70e31b0aae48fd296c9ec8ed2c9118a9278ac474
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: 48167e4b9672aa7c3afd8026208bdf6503d262b8958381e637d10c242e3570bc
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
  - path: data/traits/environment/nacl_delta_low.yaml
    sha256: e8d2845729d570ec62cac74315f293713e91310f74084eefc884b4f9f3f65676
    role: context
  - path: data/traits/environment/nacl_delta_mid2.yaml
    sha256: 05be687a40e833ac4a768e1e3cb06afb2fcc2bedfcfb25dbaff07f77719b3aaf
    role: context
  - path: data/traits/environment/nacl_optimum_mid1.yaml
    sha256: 351f71a9be00599ed8998085f37da10d8c9785c6276b4dfa27f16957f339342f
    role: context
  - path: data/traits/environment/nacl_range_high.yaml
    sha256: 8dc42d6314212311705c0bca3c6152e7a176b8c24ea48e3893e19f7abb8894b2
    role: context
  - path: data/traits/environment/ph_delta_high.yaml
    sha256: 1780d856b4caad53702f039d0c7607e1952fbf3cba659ed263f90a9f2a77ee5c
    role: context
  - path: data/traits/environment/ph_delta_low.yaml
    sha256: 890662d91371518ff7325583857ae241e20c92feff122d919f8d242681d762f3
    role: context
  - path: data/traits/environment/ph_delta_mid1.yaml
    sha256: 5358e4c4e453c96a306f0e49395d42c9f601189225c1446a2451b24fb21fc2f1
    role: context
  - path: data/traits/environment/ph_delta_mid2.yaml
    sha256: 219b33b521164625c2910bfeeef34515eae5d5b4e135a52ec5082a4b63df4ae3
    role: context
  - path: data/traits/environment/ph_delta_mid3.yaml
    sha256: 9f8644d57fe875336963b9cc4487c474940602dc7f5afeea63cfc9c8d2f81cec
    role: context
  - path: data/traits/environment/ph_delta_very_low.yaml
    sha256: 1c0324e736880746eecc4a9fdd14bb1cb9771daef144f91b3ae6d05ae228d068
    role: context
  - path: data/traits/environment/ph_optimum.yaml
    sha256: a5f4f1e5d3d359028b95b216fedbbd30159a9e844273a27825943e65e97bc52b
    role: context
  - path: data/traits/environment/ph_optimum_high.yaml
    sha256: 7026966ff5624430edaf4b430f9de9651d3a197a7d26dbffd2fa9f77beb04297
    role: target
  - path: data/traits/environment/ph_optimum_low.yaml
    sha256: f8cb8c40b3367ae1d3e1761e097350b71e97016b037e5167c1ec2ecab6cfab55
    role: context
  - path: data/traits/environment/ph_optimum_mid1.yaml
    sha256: eda258983a9ebed6bbcc90919e65dd3765beb3b264ce56932066babdbaaca885
    role: context
  - path: data/traits/environment/ph_optimum_mid2.yaml
    sha256: e9f5c35dcef6c7fd74bfe0c8515599dee95790ec212dec5eb6cd61ef679df869
    role: context
  - path: data/traits/environment/ph_range_high.yaml
    sha256: c34bbd8497b7c35dfd94920ee5ebb218a67d7d52c1e78fe50fd607e27f98c91d
    role: context
  - path: data/traits/environment/ph_range_low.yaml
    sha256: ea57ce2d497f786fa2f4ec2aa6938463c2bf912d923cba8b9e7215252c3d70ec
    role: context
  - path: data/traits/environment/ph_range_mid1.yaml
    sha256: d5ee38783e2b2b8fb5ebdce34e0d53e26fdac2e3cf002ebf7d3c426879d116d6
    role: context
  - path: data/traits/environment/ph_range_mid2.yaml
    sha256: cf8c8efe965e985f420381ca580366e5bba6cd15bc0db9c6c89b41dfe56ab2f6
    role: context
  - path: data/traits/environment/ph_range_mid3.yaml
    sha256: 4a8cd3e1b0c3dd2f9e380fa653a70bd8693e64d2dbf963913851d2dd6cf5afdc
    role: context
  - path: data/traits/environment/ph_range_very_low.yaml
    sha256: 5ca44696590133f66096ae9d36cac309c60f453c05bd2ab104f4bea7c1b2cabd
    role: context
  - path: data/traits/environment/temperature_delta_mid1.yaml
    sha256: 0e2c151e306d7d796633867d918f16f04a58ad89d80a76129306ecc44f6fd7ac
    role: context
  - path: data/traits/environment/temperature_delta_mid2.yaml
    sha256: df08386714a59b5752b3826c0975667de7ec2db575d17d857264c3b26a6a209c
    role: context
  - path: data/traits/environment/temperature_optimum_mid1.yaml
    sha256: 4d7712c1415ea91d408004a815ed199fd9c9567a54a908785455157ff15e4068
    role: context
  - path: data/traits/environment/temperature_optimum_mid3.yaml
    sha256: ee0c3ba816d14b483dcef45ec4f8da7d08e46c139b0a9ed7ae2401a4cc83e6a0
    role: context
  - path: data/traits/environment/temperature_range.yaml
    sha256: 823008025f15000d1ca8d85a632b8f5aa6ab535e272f42dfc3707af669d919a1
    role: context
  - path: data/traits/environment/temperature_range_mid1.yaml
    sha256: 36c07b5f17e8a08e1915b45da766d27d994bc44a9faf839581135ef1fdc70744
    role: context
  - path: data/traits/environment/temperature_range_mid2.yaml
    sha256: e5778d9d7d7244d5e50580786af083cdadada1a95ff576e4dffe5f06c00783ae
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
  - path: history/records/ph_delta_mid2/2026-09-04T012000Z-codex-c2b994.yaml
    sha256: 20f81cb8a888c5b27c69b3443ac5dedf5a8eea4e80f9a045093bd3629b418eb6
    role: context
  - path: history/records/ph_delta_mid2/2026-09-04T150000Z-codex-183.yaml
    sha256: 7e63e01287759bd24840902179eeef44c47a919ac1e89f989882263f2c388aa9
    role: context
  - path: history/records/ph_delta_mid2/2026-09-06T133000Z-codex-2bd449.yaml
    sha256: c35bda8421f2d19aad91a773482f76f3dfa190770fc7d9c853fa7f3a4fc29d1e
    role: context
  - path: history/records/ph_delta_mid2/2026-09-08T033000Z-codex-9842a8.yaml
    sha256: 3e7c73dd3ce19cb1bfe1c212661f4437da11a271b3b75695791b1104a9268deb
    role: context
  - path: history/records/ph_delta_mid3/2026-09-04T014000Z-codex-398efe.yaml
    sha256: 2d0d6f7b7384dad066fe94b657168f44667d6de570df360595e1948a7a577ddc
    role: context
  - path: history/records/ph_delta_mid3/2026-09-04T160000Z-codex-183.yaml
    sha256: 0165fee9ce29ac9b142fd4653e9ff768940808e03f46035dab084a27041ef697
    role: context
  - path: history/records/ph_delta_mid3/2026-09-08T033000Z-codex-b36abc.yaml
    sha256: 452faf633f0b8bad7ff1b39008b28e7c742719d3a236d728f79711e2b0ce9ee7
    role: context
  - path: history/records/ph_delta_very_low/2026-09-04T020000Z-codex-70a688.yaml
    sha256: ad1a59989d57af0f936233b61005a9fd27b9de418747b43c2b4e3538a514ddc6
    role: context
  - path: history/records/ph_delta_very_low/2026-09-04T170000Z-codex-183.yaml
    sha256: 02c9e4f114cff888a0e47573cdda51774a6239a5e15fc726256ec53be1a32608
    role: context
  - path: history/records/ph_delta_very_low/2026-09-08T033000Z-codex-6edfff.yaml
    sha256: a39617668b6c8128cdb6273bc64f0eca735cd944154ef031de067755ffcfc6e0
    role: context
  - path: history/records/ph_optimum_high/2026-12-19T083420Z-codex-af1e7f.yaml
    sha256: 893ce99c275a55d04a31a10302261b64b48b05b9fc9ef25b4b847b5074e63c90
    role: context
  - path: history/records/ph_range_mid2/2026-09-04T024000Z-codex-3036b8.yaml
    sha256: 5ac1f0e4fed3207531b7a5db26c67ff29e3e2a5c06ec1127107311d9e194f6a2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 773016bfa41082e154f7b4c95230582d131bfa635801d06b4dcaff623902c8c7
    role: context
  - path: pages/category/physiology.html
    sha256: 981e274315a7dfcc5b2ecbaf08fd76ee8ef513cbf47c332fe946ba800ac8c8b4
    role: context
  - path: pages/data/traits.json
    sha256: 2ba7554375689c610f8384cca5c7d835d9db8255aeca816374635a537c084f3f
    role: context
  - path: pages/traits/environment/ph_optimum_high.html
    sha256: 223ac3a1eb930b6e35eed549c1c0d089191ee6185452117e07a08f5c80b8c23f
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 6793daa4cb8e36da27f9de41ce051949fc78e6e7c6f1f0bebbf009e332af3cbd
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e89e016795b87fc291003a1136949551ab94f91315cf7e1591fec8091ca96f9a
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7e5b7f530841118d0ebd958b168cc6eec5b1d3e9bc9ae7348c4cafd32d27ac3c
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ab626e42a633e8e36ba7bfab280ce91088845971261d8cdadcff6f64a1727dd6
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: b3fe21f0a797eeb44ecf568e5f793958e345c68e86506accb04614c04340c570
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
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: research/alkaline_phosphatase_activity-causal-sources-2026-12-13.json
    sha256: 441117d8f1a401ec1b9c54aac6544e44e5701cc32ae641652c0db60fe0faed46
    role: context
  - path: research/arginine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 779fc936cfc71a7bb0eba525d9339237493d2f92be70bfc8267aa266c67fccae
    role: context
  - path: research/aromatic_compound_degradation-causal-sources-2026-12-14.json
    sha256: 3d2a746e43048bb377cb78119002181a8a803ad3111e63783097c06ae39dde6b
    role: context
  - path: research/gelatinase_activity-causal-sources-2026-12-13.json
    sha256: aed0a6d8fe7636adf50b3ac1388e7f76d14225838ef218c468e262226eeae768
    role: context
  - path: research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8a088ae0f92264067619988dd8d1d98eaaaa06d18589e51a21df1795ffb807e6
    role: context
  - path: research/perchlorate-causal-sources-2026-12-11.json
    sha256: 940d4beae5832eaccd060b00c114ee396a821fef470deb7a92872336c62d1d58
    role: context
  - path: research/ph_optimum_high-causal-research-2026-12-19.md
    sha256: f22db75e4f89e731ddb0ef26348b2104872a393a620b12eb3f3d550e55a6b99a
    role: context
  - path: research/ph_optimum_high-causal-sources-2026-12-19.json
    sha256: 8d38056b4c54e9897218b56066e3836bd007c25a6a07cd9d8607d95d4daefa23
    role: context
  - path: research/propionate-causal-sources-2026-12-12.json
    sha256: 2135b599f0732f9a18002a65a89c621153c6e834b0c342cd0766c740ace74159
    role: context
  - path: research/pseudobipolar_mating_system-causal-sources-2026-12-15.json
    sha256: af752b3a8352ac4ae8a4a7c54105a05e42a6a1d4088865afc5c2f34a24029f95
    role: context
  - path: research/sulfate-causal-sources-2026-12-11.json
    sha256: acc4570202f3a710af45fe6c8922be372e19278986bf303eaaf7570c3eb5575e
    role: context
  - path: research/traits/ecology/habitat_association-deep-research-falcon.md
    sha256: bd97f0253fd544c285291b6d381deb9291940a3fa192388f36c831d01abcb078
    role: context
  - path: research/traits/environment/acidophilic-deep-research-falcon.md
    sha256: 1c03c4b3d6fbd59a812c506d82ebd1ab260e4a7941c6c5dbba91b5f3944a475a
    role: context
  - path: research/traits/environment/acidotolerant-deep-research-falcon.md
    sha256: f83edcf4abd962ba42afdcdf1900bc7911a65f2b5b15ac7604bf1404ec038080
    role: context
  - path: research/traits/environment/alkalotolerant-deep-research-falcon.md
    sha256: dc3ae63d8aed9bdd567cc83487188b31b697167ab619b7a185eeb5593509b327
    role: context
  - path: research/traits/environment/alkaphilic-deep-research-falcon.md
    sha256: a0d748c9153accca56f4603846f603906cd5fc136e0de345f55157b777025f0f
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
    role: context
  - path: research/traits/environment/facultatively_acidophilic-deep-research-falcon.md
    sha256: befabd655371153fb4506a76d90899d468d470644d0a44b9bd8f501f18e46719
    role: context
  - path: research/traits/environment/facultatively_alkaphilic-deep-research-falcon.md
    sha256: 9431f3d5ff996985b719c667a6923851d310b588245b7c1076d4e251c54e4468
    role: context
  - path: research/traits/environment/growth_range_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: d1dba3aaed1555c8c1e4d0f6249af33033cf750fc5abe2fb448e46ffdc42431e
    role: context
  - path: research/traits/environment/nacl_range_low-deep-research-falcon.md
    sha256: 910a002785e114ca591170caf3be0ffc069802a1aea49d153b5fc6aee6830567
    role: context
  - path: research/traits/environment/nacl_range_mid1-deep-research-falcon.md
    sha256: 53d0382afe4de327e01275a9603c03de7b76378c3086181097c9c91f9416c541
    role: context
  - path: research/traits/environment/neutrophilic-deep-research-falcon.md
    sha256: 8cd4a516678792aa28c3f7092812a968962b8ebd521b594c18ed258055deea72
    role: context
  - path: research/traits/environment/obligately_acidophilic-deep-research-falcon.md
    sha256: b3bdab20d6bce87d55b4d08850f5125f2d32127a3536cc41e937d132158394b8
    role: context
  - path: research/traits/environment/obligately_alkaphilic-deep-research-falcon.md
    sha256: 4c3ec1b2c17dd34816ccbc06a854a590bceee195817bc1aff0864c0da4ca5773
    role: context
  - path: research/traits/environment/optimum_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 005c383a4e77f45a4458b35783f276c83c51e36831e53c1ed075a80896d420f9
    role: context
  - path: research/traits/environment/ph_delta-deep-research-falcon.md
    sha256: 0fe1ac9cfc13a0d0d4e96a68367dc9066a84554eb8369b11349da29b836dc069
    role: context
  - path: research/traits/environment/ph_delta_high-deep-research-falcon.md
    sha256: 456653650b85e51c03f46c9bf8f45470f010d35745b5a2f5dbf54e0856b05e9b
    role: context
  - path: research/traits/environment/ph_delta_low-deep-research-falcon.md
    sha256: dcf1920a4c3c9d77ae345348ad321d0e00d6238feb9e630377cf84765c9c9d69
    role: context
  - path: research/traits/environment/ph_delta_mid1-deep-research-falcon.md
    sha256: bb57bc018563a36061b87067734760d2a3ae450afc4afa3fa8024750d0a213d7
    role: context
  - path: research/traits/environment/ph_delta_mid2-deep-research-falcon.md
    sha256: d70701ea00860695ea7b9cb166b211629d8a8644f91e0b6ffa15bbed2d99ca9c
    role: context
  - path: research/traits/environment/ph_delta_mid3-deep-research-falcon.md
    sha256: 201e9e982c715dda78219575b09ffb6171f6863fbece963186a5dc5887dc8d20
    role: context
  - path: research/traits/environment/ph_delta_very_low-deep-research-falcon.md
    sha256: a79d5e0b939e89852167ffff769b51b22942180ea448e84b226ba8639e9fac09
    role: context
  - path: research/traits/environment/ph_growth_preference-deep-research-falcon.md
    sha256: 5aebb2859d000bff184a51d7096da9ffbfd9719e595a0c07e919314ad4c44cda
    role: context
  - path: research/traits/environment/ph_optimum-deep-research-falcon.md
    sha256: 6b756e567fe79929db824f9301fa0e418d8cebd836842ac1a72a070d731a9bbd
    role: context
  - path: research/traits/environment/ph_optimum_high-deep-research-falcon.md
    sha256: b353291406e3a7a3f129d7e3cd57e6631340732330e0395117120ac6a11207fe
    role: context
  - path: research/traits/environment/ph_optimum_low-deep-research-falcon.md
    sha256: 1870665b1a0575646057b75ee273f57001b4f7e7900dd865b49f530c1d8e1e68
    role: context
  - path: research/traits/environment/ph_optimum_mid1-deep-research-falcon.md
    sha256: 03536cd2526a154ee64144724d160f542ac1c01a52585a3822c61b00320995c0
    role: context
  - path: research/traits/environment/ph_optimum_mid2-deep-research-falcon.md
    sha256: fd8bcade02db10fa4fe369f18863f876ac8c5bbc6559ff0d2d8ca29d00fca738
    role: context
  - path: research/traits/environment/ph_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 0a8c037495ad9253ad9778e004c19ff04b272a14cca3f9177be90e9a864d8751
    role: context
  - path: research/traits/environment/ph_range-deep-research-falcon.md
    sha256: 0d3610a41b925db710c92320b754237bed4f8c435f3b0608d3198c3fdd9e21dc
    role: context
  - path: research/traits/environment/ph_range_high-deep-research-falcon.md
    sha256: 3c959ba05254e48acb9a6e33a2d83b36ff95f40412e011f0cee54e884a32a300
    role: context
  - path: research/traits/environment/ph_range_low-deep-research-falcon.md
    sha256: a9d2d36a3b7e1cbe5d6cb6dab50577315df72fc835514366d60c0f087238ab13
    role: context
  - path: research/traits/environment/ph_range_mid1-deep-research-falcon.md
    sha256: 978754e17b653546b3af536197c0666eba071afc59740a2e4d70e2916b3eec46
    role: context
  - path: research/traits/environment/ph_range_mid2-deep-research-falcon.md
    sha256: 818762a6354e978793885d5abcbbe25c256d8f731ce98265cbdb64a217e1f98d
    role: context
  - path: research/traits/environment/ph_range_mid3-deep-research-falcon.md
    sha256: 45d2f57a5ea0fc61a4e0c10bc2b2ac87d106cb667bb60acf6bc0892214384ceb
    role: context
  - path: research/traits/environment/ph_range_very_low-deep-research-falcon.md
    sha256: 981832ed73b21ab21ae1ef461f9d32859eff64b92003f4b7022f9fbd249636a1
    role: context
  - path: research/traits/environment/temperature_delta_low-deep-research-falcon.md
    sha256: fa208faf5999733a4fa73941c3baf4237f24c626bdc8c1a699579175d3bba210
    role: context
  - path: research/traits/environment/thermophilic-deep-research-falcon.md
    sha256: 61e73e6d7d44e0d9d4752e19c864e5b0d1e8094777bbdfa208c08847ea1d3af2
    role: context
  - path: research/traits/metabolism/biopolymer_degradation-deep-research-falcon.md
    sha256: 1176a9ec1d56849c655e4c14ae3d159bdca9b1f013aefea20f976bfa474a005c
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/manganese_oxidation-deep-research-falcon.md
    sha256: c4546861f931cb10bf1d842dedd8327790079c8b5c93d22f12d6d0553ec48a76
    role: context
  - path: research/traits/metabolism/proteolysis-deep-research-falcon.md
    sha256: 240c11b1e19fbeb69f54d279ef2fb4438faf743a97a62e92ddd5abfea41ad028
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: f98dca7aa9a218df7305df16fdcc1538c14f8cbc54fb4b718dbde1a6014a3635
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
  - path: scripts/add_card_nlr_endonuclease_system_trait.py
    sha256: 755b69e6a67af9c748401c343635fd8a87582660edd537939995ef73ca1d592e
    role: context
  - path: scripts/add_card_nlr_gasdermin_system_trait.py
    sha256: 45cab81466329fc0707d42ca813b03c59f68524fbb7c86ccb2c147bcaa9f4f71
    role: context
  - path: scripts/add_card_nlr_like_system_trait.py
    sha256: 39d39f1c823469d641be517fc0b9dde76654ff473198fdcca961a9daa6927563
    role: context
  - path: scripts/add_card_nlr_phospho_system_trait.py
    sha256: 43fa1b65d7fe0cec695399ad3383c79cb4ce0f400bddb9ea01fa5999ec31d450
    role: context
  - path: scripts/add_card_nlr_subtilase_system_trait.py
    sha256: f0f081123e9c6035c88b6f07590eaa1b03b2f5301893a6be100efdb513e6a88b
    role: context
  - path: scripts/add_card_nlr_system_trait.py
    sha256: 81c3915be32175bcdcfdb9b485759029321357183e049899a92ee4deb59a5282
    role: context
  - path: scripts/add_gasdermin_system_trait.py
    sha256: da9c89bc7bf19d6f1ba542834c714ab868272111418aa7460ada253fb912e370
    role: context
  - path: scripts/add_ph_tropism_trait.py
    sha256: c52e1e735c802fa085194af0e2ca15761dfe52c8e5355ffdda0680ea4ea373a9
    role: context
  - path: scripts/add_snipe_system_trait.py
    sha256: 960cfd0b0925e77ceb023ffecfcd6060d0189e7dc3e43b34305935041f7da231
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
  - path: scripts/audit_schema.py
    sha256: ea8eb5b6f5355a87f6270ec67793e0a05811b14a67828543dad90f2465c5ddb1
    role: context
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_ph_delta_mid2_graph_183.py
    sha256: 21e16ff508b7448d6a60bf0729585a2fa1879ce9ac98562de4652689aec75d91
    role: context
  - path: scripts/connect_ph_delta_mid3_graph_183.py
    sha256: cf65890b2797032dcf9d2fa7b249a47cfe710501b3b2d8f610f323c6f27366e4
    role: context
  - path: scripts/connect_ph_delta_very_low_graph_183.py
    sha256: 5abcdea4fbf7793bc718406439e63203726284d2c2d3222b4bdd00d3de2b6390
    role: context
  - path: scripts/connect_ph_phenotype_graph_183.py
    sha256: 7d13d108660bede28937d3f180e90c542c47869c10f34ca497f9ab6f8f5db4ba
    role: context
  - path: scripts/connect_temperature_range_mid3_graph_183.py
    sha256: 0b72a42532f79c8efef52aaec4e60e0b58a7c8b9bc7ec288b9fa21a4c0e25656
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_disposition_typing.py
    sha256: ebafdd145fc0729d32f3b8a45f570d97a8e001838afadd698e2b246cb8950714
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/migrate_node_type_consistency.py
    sha256: a3e7bc170e60f406a73e06c893d74f5253671028d3d40cc15ecf882b6684a69e
    role: context
  - path: scripts/migrate_pathway_vs_process.py
    sha256: f236de7183048732e9001b7fac4367affff58d8b7a7d5c63286e6b058a4b38c2
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_ph_delta_mid2_graph_183.py
    sha256: a7fcd17ebe8668b31f47c78b655ba908ffd537c3422f9bb2fd1cf3a66145b6c6
    role: context
  - path: scripts/review_ph_delta_mid3_graph_183.py
    sha256: 47d0d2b09f3acce565d9779443d8a5ee6784989ae34c23c6f0875f74ad4a1532
    role: context
  - path: scripts/review_ph_delta_very_low_graph_183.py
    sha256: 3fb1c239de9fb1bf91a5a97696053c7d652a619dc824ce160dd1063b44aad499
    role: context
  - path: scripts/review_ph_phenotype_graph_183.py
    sha256: 651b46611c5e630e4db00f8d7525378ddb3a9f552c83e7f53387d14ab95dd2e2
    role: context
  - path: scripts/review_ph_range_mid2_graph_183.py
    sha256: 2788c907439099c64cbc25c50b973e5ac0d2b93bc07ff7ed89e4cddaae500bd3
    role: context
  - path: scripts/review_temperature_range_mid3_graph_183.py
    sha256: 623668a7f0f2cd487c096c2b786471fe986f64cfd5c34edad30422299f03794a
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
  path: data/traits/environment/ph_optimum_high.yaml
  target_id: METPO:1000458
  label: pH optimum high
  ownership_note: Check whether the reported observations support a pH optimum for
    Bacillus aequororis 5-DB. Compare with an independent observation strictly above
    eight.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000458
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The earlier paper cites growth of 5-DB at pH 11. Its general classification
      of alkaliphiles and comparison of metabolic activity do not supply a measured
      pH optimum for this isolate.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000458
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000458
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000458
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_phbands_final_v1.py 8bc30a64eec9a8b5573fd1e3147f77a273e903844e5e053230003b6d55ded23e
    phbands v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000458
  command: uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify phbands v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 6 retained files and 6 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000458
  command: uv run --offline python .temp/causal-20261210/verify_phbands_peaks_sources_v1.py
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
  - METPO:1000458
  command: uv run --offline python .temp/causal-20261210/check_phbands_candidates_v1.py
    phbands check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 unresolved, 3 verified in abstracts, 1 absent from abstracts. All three
    excerpts for BSker1 match the indexed abstract. The full table supplied the revised
    cutoff values. Both excerpts unresolved by the abstract index match Table 1 of
    the original BactoTraits PDF.
  target_ids:
  - METPO:1000458
  command: just verify-snippets --record .temp/causal-20261210/poalkaline-record-draft.yaml
    --out .temp/causal-20261210/poalkaline-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/ijsem.0.001983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28758627&retmode=xml
    — Abstract, pH interval and type strain identification
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: Natronospira proteinivora BSker1 grew from pH 8.5 to 10.25. The authors
    give pH 9.5 as the optimum and identify the type strain as JCM 31341.
  snapshot_sha256: c2977c5737de84cae9ad44103a8c15d9be2ee6d9f48afc05d2e39d93782f4d58
- evidence_id: source-2
  kind: database
  reference: source:ncbi:taxonomy-four-external-ph-optima-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=46632,2952158,1463663,1807133&retmode=xml
    — Taxon 1807133, ScientificName and Rank
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: context_only
  summary: NCBI Taxonomy lists Natronospira proteinivora at species rank under taxon
    ID 1807133. This confirms the name and rank of the canonical example.
  snapshot_sha256: ec232162b1ef87439fd5023f5a28739bb0e5f039f122b0ccee08a7fc6f1a25cc
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1016/j.ecolind.2021.108047
  locator: https://hal.science/hal-03359287v1/document — Table 1, printed page 4,
    pH optimum and range rows
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: The authors distinguish four classes of optimal external pH from six classes
    describing where growth occurs. The optimum has one class per strain.
  snapshot_sha256: f4fc456e100e4fb8c0ced952ae838e4243c3ed27e4ad75aadbe4b46231524707
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/s41597-026-06652-2
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12966283.1/PMC12966283.1.xml
    — Table 1, pH_opt and pH_preference rows
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: The later release uses five classes for the pH of optimal growth. Broader
    preferences occupy a separate row.
  snapshot_sha256: 04ba060a5a4b672c8c6af821c65d007ca72cd6bfad52933a1e5925f007e0f3ca
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1155/2024/3087296
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39081933&retmode=xml
    — Abstract, scope of the comparison and conclusions
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: context_only
  summary: The authors identify 5-DB as a facultative alkaliphile. The comparison
    concerns responses to changes in pH and salinity. The abstract gives no pH value
    for optimal growth.
  snapshot_sha256: 9b368e3f038ac0e2662027bac67c8eff8f04a21ee3c169b3f897b6462b7cf4ea
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1155/2024/3087296
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11288695.1/PMC11288695.1.xml
    — Introduction, paragraphs 1 and 4 and Study aim, intracellular pH tables and
    discussion of metabolic intensity
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: context_only
  summary: The opening paragraph gives a general classification. A subsequent paragraph
    cites prior growth of 5-DB at pH 11. Neither provides an optimum measured for
    this strain. The authors compare metabolic and morphological responses. These
    measurements do not establish the pH of maximum growth for 5-DB.
  snapshot_sha256: d6d4ca5881f8dbbb063d04a617dff416956bdf6d3fab82391218853664f23818
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000331, METPO:1000332, METPO:1000458
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: METPO places pH optimum high under METPO:1000331 and gives the related
    synonym pHO_8_to_14.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0001842
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: PATO:0001842 covers acidity in general. The measurements concern the pH
    of the external medium.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0006885, GO:0008283, GO:0009268, GO:0016887, GO:0046034, GO:0051453
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: The release distinguishes cellular responses to pH, control of intracellular
    pH and proliferation. Optimal growth is measured at an external pH. An intracellular
    pH measurement addresses a different variable.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: release-chebi
  kind: authority
  reference: ChEBI 254
  locator: chebi.obo — CHEBI:15378, CHEBI:26710, CHEBI:29101
  accessed_at: '2026-12-19T08:28:41.923058Z'
  support: supports
  summary: The chemical entries distinguish a hydron, sodium ion and sodium chloride.
    None of them is a measurement of pH.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: organism
  area: identity
  topic: Match the organism and study identity
  outcome: supported
  summary: The designation BSker1 in the species description matches the NCBI entry
    for Natronospira proteinivora. Bacillus aequororis 5-DB belongs to a separate
    study.
  target_ids:
  - METPO:1000458
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-6
  - release-metpo
- assessment_id: measurement
  area: graph
  topic: Check the external pH for best growth independently
  outcome: supported
  summary: The study reports a growth optimum within the pinned class. The upper limit
    exceeds 10, but the optimum and the lower growth limit both fall below 10.
  target_ids:
  - METPO:1000458
  evidence_ids:
  - source-1
  - release-metpo
  - release-pato
- assessment_id: classification
  area: graph
  topic: Match the observed pH to the pinned optimum class
  outcome: supported
  summary: The pinned METPO release and Table 1 of the original BactoTraits paper
    separate the external pH optimum into four classes. The later release has five,
    and it distinguishes the optimum from the broader pH preference.
  target_ids:
  - METPO:1000458
  evidence_ids:
  - source-3
  - source-4
  - release-metpo
- assessment_id: comparison
  area: evidence
  topic: Check the earlier interpretation of optimal growth
  outcome: supported
  summary: The earlier paper cites growth of 5-DB at pH 11. Its general classification
    of alkaliphiles and comparison of metabolic activity do not supply a measured
    pH optimum for this isolate.
  target_ids:
  - METPO:1000458
  evidence_ids:
  - source-5
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 6 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 6 external files. External file counts are 5 locally imported
    with publication pending, 1 verified in the local catalog without a publication
    receipt. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1000458
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - release-metpo
  - release-pato
  - release-go
  - release-chebi
findings: []
actions: []
links:
- research/ph_optimum_high-causal-sources-2026-12-19.json
- research/ph_optimum_high-causal-research-2026-12-19.md
- history/records/ph_optimum_high/2026-12-19T083420Z-codex-af1e7f.yaml
limitations:
- The earlier paper cites growth of 5-DB at pH 11. Its general classification of alkaliphiles
  and comparison of metabolic activity do not supply a measured pH optimum for this
  isolate.
- The comparison concerns the organism under the conditions studied. It gives no guarantee
  of optimal growth across other media or temperatures.
- The reported optimum does not identify its molecular cause.
tags:
- microbiology
- microbial-physiology
- ph_optimum_high
- primary-evidence
```
