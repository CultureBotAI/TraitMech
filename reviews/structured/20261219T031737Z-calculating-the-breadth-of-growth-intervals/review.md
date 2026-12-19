# How a growth interval determines its breadth

- Review: 20261219T031737Z-calculating-the-breadth-of-growth-intervals
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T23:12:25Z
- Finished UTC: 2026-12-19T03:17:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph covers the arithmetic difference of matched limits in one study. All differences are calculated here from published values.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 28e14d579a7bdb962299ddb52c23a3cb9e4f6eda.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000534 | data/traits/environment/delta_phenotype_with_numerical_limits.yaml | maintained | delta phenotype with numerical limits |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000534 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000534 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000534 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000534 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000534 | The source check verified the ontology, 7 retained files and 10 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000534 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000534 | 2 absent from abstracts, 8 verified in abstracts. Eight passages matched the indexed abstracts. Two required the full article. All ten matched the retained source files. |

## Scientific And Domain Assessments

### Separate the named strain from a group of isolates

identity: supported. Targets: METPO:1000534.

The 2009 article specifies the interval for strain 273-4. The earlier abstract discusses three isolates in two groups. The latter evidence cannot supply a wider interval for this one strain.

### Reproduce the subtraction with negative endpoints

graph: supported. Targets: METPO:1000534.

The cited temperatures give 28 minus negative 10, or 38 °C. The comparison in the abstract gives 22 minus negative 6, or 28 °C. Both spans concern the same strain but answer different questions.

### Check whether both endpoints and the concentration basis are known

graph: supported. Targets: METPO:1000534.

NTOU-MSR1 has paired temperature and pH limits but only an upper NaCl value in its abstract. G18 has a complete NaCl interval in mass per volume units.

### Source coverage and record history

provenance: supported. Targets: METPO:1000534.

All 10 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 7 external files. External file counts are 6 awaiting receipt verification, 1 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.01377-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2655517/ — Abstract and introduction, paragraphs 8 and 11 and Reference 3 | supports | The authors distinguish growth in the comparison from a wider interval attributed to their reference 3. The former spans 28 °C. The cited interval of −10 to 28 °C spans 38 °C. The authors cite the primary description of the two Psychrobacter species from Siberian permafrost. |
| source-2 | doi:10.1099/ijs.0.64043-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening sentence and taxonomic conclusion | supports | The authors describe temperatures for three isolates together. They identify 273-4 as the type strain of Psychrobacter arcticus and distinguish a second species. |
| source-3 | source:ncbi:taxonomy-psychrobacter-natranaerobius-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — TaxId, ScientificName and Rank for 334543 | context_only | The taxonomy record identifies Psychrobacter arcticus at species rank under identifier 334543. |
| source-4 | doi:10.1007/s10482-024-01948-y; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Europe PMC abstract, growth characteristics of NTOU-MSR1 | supports | The report gives both ends of a temperature interval and a pH interval, along with separate optima. Only an upper value appears for salt tolerance in this passage. |
| source-5 | source:uniprot:taxonomy-3028314-json; https://rest.uniprot.org/taxonomy/3028314.json — Species and parent | context_only | The registry identifies taxon 3028314 as Oceanimonas pelagia under Oceanimonas. |
| source-6 | doi:10.1099/ijsem.0.000883; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain G18 growth characteristics | supports | For this strain the authors distinguish the growth intervals from the optima for temperature, pH and sodium chloride. NaCl is reported as a percentage by mass per volume. |
| source-7 | source:ncbi:taxonomy-colwellia-leeuwenhoekiella-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — 1655491 | context_only | The species record includes the name Leeuwenhoekiella sp. G18. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000059, METPO:1000232, METPO:1000303, METPO:1000335, METPO:1000534, METPO:1000535 | supports | METPO supplies the definition of delta phenotype with numerical limits and places it under phenotype. The release explicitly lists all three subclass relationships in this graph. The cited studies illustrate those classes. They do not establish the ontology hierarchy. PATO distinguishes properties of the environment from the measured growth rate. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000146, PATO:0001492, PATO:0001655, PATO:0001842, PATO:0002027, PATO:0040045, PATO:0085001 | supports | METPO supplies the definition of delta phenotype with numerical limits and places it under phenotype. The release explicitly lists all three subclass relationships in this graph. The cited studies illustrate those classes. They do not establish the ontology hierarchy. PATO distinguishes properties of the environment from the measured growth rate. |

## Limits And Additional Notes

- The broader interval for 273-4 is a statement in the introduction citing earlier work. The earlier abstract groups three isolates and cannot independently supply a strain-specific upper limit.
- An observed interval does not locate a physiological cutoff beyond the observations.
- A percentage point difference and a pH difference each retain the scale of the original study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T031737Z-calculating-the-breadth-of-growth-intervals
kind: record
repository: culturebotai/TraitMech
title: How a growth interval determines its breadth
started_at: '2026-12-17T23:12:25Z'
finished_at: '2026-12-19T03:17:37Z'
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
summary: The graph covers the arithmetic difference of matched limits in one study.
  All differences are calculated here from published values.
source:
  git_revision: 28e14d579a7bdb962299ddb52c23a3cb9e4f6eda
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
    sha256: 2fad252ccf00b30f083ee45aa1d3ac4acb1702120f1a32c17ec5863652aa8017
    role: context
  - path: app/dashboard/priority.json
    sha256: 7627d4235f0ac561267989d2ab52be34979fd73fdcf263b98d6eefb4a2d29a01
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
  - path: data/traits/environment/delta_phenotype_with_numerical_limits.yaml
    sha256: 1f066f36d57e0d07bbae6e7af0d74a7e0ce013915c3b6d5ddb31f043d2794443
    role: target
  - path: data/traits/environment/growth_range_phenotype_with_numerical_limits.yaml
    sha256: ec6c64a86f0ac4a368063b0df4dcc0d7ea467da92ea7a54a08769f2330c02af8
    role: context
  - path: data/traits/environment/nacl_delta.yaml
    sha256: 7ce0befbd9fdc5f454713c60a26f7d3bbd7ab5487516fd466329dc4001e65b2d
    role: context
  - path: data/traits/environment/nacl_optimum.yaml
    sha256: 9e2bfb535f7a481a58be94b4eb3a1896f46ab592bf49bd3f60c87f506b1721f4
    role: context
  - path: data/traits/environment/nacl_range.yaml
    sha256: 91d05d0176baec1c5c9455fab5e88d521fed53cba51d9a8c4e8b50761b6d1344
    role: context
  - path: data/traits/environment/optimum_phenotype_with_numerical_limits.yaml
    sha256: f9bd54b88f535f2bd10c722ec5355e1f6da584c7a728a6b645cbba44cc193538
    role: context
  - path: data/traits/environment/ph_delta.yaml
    sha256: 2622837dda994133db79de2e3f83155f473a5802285f77af32036136116f6977
    role: context
  - path: data/traits/environment/ph_optimum.yaml
    sha256: a5f4f1e5d3d359028b95b216fedbbd30159a9e844273a27825943e65e97bc52b
    role: context
  - path: data/traits/environment/ph_range.yaml
    sha256: 52429019e0a29fe2bb651a43c01184598ad0498fb2177b83b7e8da50b9be5392
    role: context
  - path: data/traits/environment/piezotolerant.yaml
    sha256: aac699ada5292a651a854e420acfd56ea00b775b1ce9288500d2b14c3498bf83
    role: context
  - path: data/traits/environment/pressure_range.yaml
    sha256: a77a563c46d25f055b87ef688487ffbfaa933483cb3724d739f00546eca01dad
    role: context
  - path: data/traits/environment/salinity_phenotype_with_numerical_limits.yaml
    sha256: 0900a84c45baf9637658bac83c47fc61c46d41c021e672998d749bace25d801c
    role: context
  - path: data/traits/environment/temperature_delta.yaml
    sha256: 2006a9593328a78956c469a201979e46786da3241871bf4315ea9d77c06b4b9d
    role: context
  - path: data/traits/environment/temperature_optimum.yaml
    sha256: 355fa6ff200b10f956725ed1f9ffc3dc742c1e26a6326e6818b873d4d891bf90
    role: context
  - path: data/traits/environment/temperature_phenotype_with_numerical_limits.yaml
    sha256: b276b765847f5beb387ea67f6466c9804b043f1ab643da85380e2f63c059125f
    role: context
  - path: data/traits/environment/temperature_range.yaml
    sha256: 823008025f15000d1ca8d85a632b8f5aa6ab535e272f42dfc3707af669d919a1
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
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
  - path: history/records/delta_phenotype_with_numerical_limits/2026-09-15T070757Z-codex-92226c.yaml
    sha256: ff1dda27c8c74401719a6a2c034789897f0ffadd417d17dae0285deb4be34504
    role: context
  - path: history/records/delta_phenotype_with_numerical_limits/2026-12-19T020223Z-codex-f29269.yaml
    sha256: 99c9909a695b7b49ef5d88548df48a5b6158ddce8a8847b6102d7a5fc8582f82
    role: context
  - path: history/records/nacl_delta/2026-09-04T072000Z-codex-469a73.yaml
    sha256: a84da899cf444fdc8d64592ad1ada2505991f5cddd55beabf9bcba6a8127d3e0
    role: context
  - path: history/records/nacl_optimum/2026-09-04T010000Z-codex-5941be.yaml
    sha256: 600d42877b14849c9eb2363c58bf35ec529cc232f6fea19d2ab0f19dc6f24483
    role: context
  - path: history/records/nacl_optimum/2026-09-04T140000Z-codex-183.yaml
    sha256: a6c9caf44895b447f4096a71fb6e114fb8aaf0c65f1bdfb014b01a2cc5c6c52a
    role: context
  - path: history/records/temperature_optimum/2026-09-15T070759Z-codex-e0d923.yaml
    sha256: 05e6ac08e579e45031473bc1b2ebd8089d18d639534ac5db409d705943882b86
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 31749f924afcb8f276101e1ef26497843c6cc9168b3fca6283420ffce10edf0e
    role: context
  - path: pages/category/physiology.html
    sha256: d0efb2573282de9a4d27741eff5ccffc18d703c1b41af5e05dfa5fd831c9cd09
    role: context
  - path: pages/data/traits.json
    sha256: 7ca818f0471b86f1b27f84bc350ff6852f1b9388dd16f6d49c3bb510d7a4044b
    role: context
  - path: pages/traits/environment/delta_phenotype_with_numerical_limits.html
    sha256: 1c1faa7cfbc07f4acc8c1f9d6be0ceab3a6abab72b13c7141e73267228a470f8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f4373aa87e347efd45d4a24c2bcc58b11068a0aa5cba13cb282d9d14ea7b6518
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4bda9a4ad5d0c2a2bc9d637ec24b119b9a0d35ed69aff8f20343f65b3aa33839
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a8687511784cf0cae985bf9e4285dc6d17d05df13413a40d70300c6ef874a7b1
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b224c5039ce8afb98985d51367b330243d1136542e93fd770a0a8592ada99cb8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 757421d3742ddf3c96a381c07bd7fe873c8e463df51d7f85fa4a8fe583201e11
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
  - path: research/delta_phenotype_with_numerical_limits-causal-research-2026-12-19.md
    sha256: 4d82fd113f6451212a1148038ec04483e7160eca4ddb3b6aec7cc10a905a89e2
    role: context
  - path: research/delta_phenotype_with_numerical_limits-causal-sources-2026-12-19.json
    sha256: 3714fefef5cf7a23c2e3be81429fb9b89071618616b17c45680dc9b1119c9554
    role: context
  - path: research/photolithoautotrophic-causal-sources-2026-12-12.json
    sha256: c6c18dc960b674f66c5498a0608502e154004366d589b7b0b77d5f0722f8434a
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
  - path: research/traits/environment/euryhaline-deep-research-falcon.md
    sha256: 1dc40f51615ce21409d15e2cded8a87cf25cbe21ba528ac38275583b51273b06
    role: context
  - path: research/traits/environment/extremely_halophilic-deep-research-falcon.md
    sha256: 945bd08b3b501de2b1b25e735ed16ed6f0dcab38b2e72c9b143a8b8ed648e709
    role: context
  - path: research/traits/environment/facultative_psychrophilic-deep-research-falcon.md
    sha256: f8cea20600be0f81b3547240716dea12d8e931800bc5a3965a7d7fd42f195b79
    role: context
  - path: research/traits/environment/facultatively_alkaphilic-deep-research-falcon.md
    sha256: 9431f3d5ff996985b719c667a6923851d310b588245b7c1076d4e251c54e4468
    role: context
  - path: research/traits/environment/growth_range_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: d1dba3aaed1555c8c1e4d0f6249af33033cf750fc5abe2fb448e46ffdc42431e
    role: context
  - path: research/traits/environment/haloalkaliphilic-deep-research-falcon.md
    sha256: 8c6ca940e70a5cc8ac7eaf3cf4b4cd4325ad005b8c5fda25bdf5607fbcb0c174
    role: context
  - path: research/traits/environment/halophilic-deep-research-falcon.md
    sha256: bcd3590c5e26cf1212dea033bd39329176df9aac5cdeadebac10d8bb3a3d8495
    role: context
  - path: research/traits/environment/halophily_preference-deep-research-falcon.md
    sha256: 91b50dd3ee25112e982658beebd3c16f98ae85b77e76e144be0c62e7c91c9dbe
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/moderately_halophilic-deep-research-falcon.md
    sha256: e5ba1fa8e8cb2eb1e903270df206145f8ae5ed823b53ec887023366aa9fd75cc
    role: context
  - path: research/traits/environment/nacl_delta-deep-research-falcon.md
    sha256: d9eac78ee213a4dc9648fbcbf8fb49730701eabdddbff5baf4459e1a7e89cfda
    role: context
  - path: research/traits/environment/nacl_delta_high-deep-research-falcon.md
    sha256: 922351015fae09db7e052a99dfc2064e052b6fe3b300f33f665a9a127979615e
    role: context
  - path: research/traits/environment/nacl_delta_low-deep-research-falcon.md
    sha256: 8c74224a6e672b640e52cce6990de3806348184b09407c4604aed6b11976b188
    role: context
  - path: research/traits/environment/nacl_delta_mid1-deep-research-falcon.md
    sha256: a0c1b93c98005e47b7863507369bd3c7291ec071c8bf2ae0cdf823bcd4efb074
    role: context
  - path: research/traits/environment/nacl_delta_mid2-deep-research-falcon.md
    sha256: e4213247ddf3af96d73777a61ab868cff6a97b1209758abdabb09a2667516ba7
    role: context
  - path: research/traits/environment/nacl_optimum-deep-research-falcon.md
    sha256: 462f802f016d199e1aa3fc4c90d99230763d717469dbb7f6a0434b5ddfbaf402
    role: context
  - path: research/traits/environment/nacl_optimum_high-deep-research-falcon.md
    sha256: c506eb6e22ff013ffb9d28c348a4114036c82d2ff42c77839aca6243988df382
    role: context
  - path: research/traits/environment/nacl_optimum_low-deep-research-falcon.md
    sha256: 8d10987347c5c4de961e46a75270be81aa782bee5b0f83488798aaa837ada656
    role: context
  - path: research/traits/environment/nacl_optimum_mid1-deep-research-falcon.md
    sha256: e0a53ff16d0acae0367be85eb3cce5f302f7cbaa65b5af84e06ae3558d664694
    role: context
  - path: research/traits/environment/nacl_optimum_mid2-deep-research-falcon.md
    sha256: 509d6484046dd01c1e03d13fe70e7526a4c15bc6ef51ffa5d0a51aea4c937a5e
    role: context
  - path: research/traits/environment/nacl_range-deep-research-falcon.md
    sha256: a83cfd16581a491916c91c0422bc3b092710937f854c4f2a40ced54c6d100a63
    role: context
  - path: research/traits/environment/nacl_range_high-deep-research-falcon.md
    sha256: d469976f7453ecb35950f0ab3cfc68fca1a19040bf2cc4f71de97aa123cb3031
    role: context
  - path: research/traits/environment/nacl_range_low-deep-research-falcon.md
    sha256: 910a002785e114ca591170caf3be0ffc069802a1aea49d153b5fc6aee6830567
    role: context
  - path: research/traits/environment/nacl_range_mid1-deep-research-falcon.md
    sha256: 53d0382afe4de327e01275a9603c03de7b76378c3086181097c9c91f9416c541
    role: context
  - path: research/traits/environment/nacl_range_mid2-deep-research-falcon.md
    sha256: f751738adf94c1740d81361ed4b9bc3926a4925ff9f557c6b97610204078876a
    role: context
  - path: research/traits/environment/neutrophilic-deep-research-falcon.md
    sha256: 8cd4a516678792aa28c3f7092812a968962b8ebd521b594c18ed258055deea72
    role: context
  - path: research/traits/environment/non_halophilic-deep-research-falcon.md
    sha256: 515dbec3b058e39fd9ac811392d4d97989e30da65fca1274e2a9eff35a5d772e
    role: context
  - path: research/traits/environment/obligately_piezophilic-deep-research-falcon.md
    sha256: 19afa1ac2602289b67121c5f5864bff39a631dc70c1f1ff219eadd5188fe5ca9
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
  - path: research/traits/environment/piezotolerant-deep-research-falcon.md
    sha256: 51ccdfe0b44c4d0337f66f0260a500314de63b6871eb2b9f4e78434841013d46
    role: context
  - path: research/traits/environment/pressure_delta-deep-research-falcon.md
    sha256: 85a621a42f5ffe966fbcf65a53d2008502bf92e931970e0e5240d478e0be3cab
    role: context
  - path: research/traits/environment/pressure_range-deep-research-falcon.md
    sha256: 576cf6186ce796fee7d0b91187549b77f133c3de12d9fa13f449066e936fef9a
    role: context
  - path: research/traits/environment/salinity_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: fa9148f286bf731a9a98aade9dc523ee4809fe4a9bf77e23da129af7b1eabf9d
    role: context
  - path: research/traits/environment/slightly_halophilic-deep-research-falcon.md
    sha256: 469aebe312af23337b2388eb1b9cee1fdca31d87abf0a111edc7e01adf3664a6
    role: context
  - path: research/traits/environment/stenohaline-deep-research-falcon.md
    sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
    role: context
  - path: research/traits/environment/temperature_delta-deep-research-falcon.md
    sha256: a967fe62478cc5d92b0b1fbac32e4499a046ce92ee706eb65e87264a4493668f
    role: context
  - path: research/traits/environment/temperature_delta_high-deep-research-falcon.md
    sha256: 47ca735bc337b91cbc2f794e30905ecd991b5f592073658cca827d830f2fc9d8
    role: context
  - path: research/traits/environment/temperature_delta_low-deep-research-falcon.md
    sha256: fa208faf5999733a4fa73941c3baf4237f24c626bdc8c1a699579175d3bba210
    role: context
  - path: research/traits/environment/temperature_delta_mid1-deep-research-falcon.md
    sha256: e19710d9db2b50edab83b2de2d27ee2245b3fc9e938a63d2f68c08b12d910075
    role: context
  - path: research/traits/environment/temperature_delta_mid2-deep-research-falcon.md
    sha256: 00a281d08a4887fb1aabec3fa08016c646e419ed5212287f1c3ef3cdb1abbab2
    role: context
  - path: research/traits/environment/temperature_delta_very_low-deep-research-falcon.md
    sha256: 2c7f570a226e7a445884d84889c9975d982d0008cada64bdf2bff4d785aa018a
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
  - path: research/traits/metabolism/fermentative_hydrogen_production-deep-research-falcon.md
    sha256: 0fac1dce681b81bd8f1e08235312375e8ed9b64ce89dc4daf8d2a10a72597cfc
    role: context
  - path: research/traits/metabolism/homoacetogenesis-deep-research-falcon.md
    sha256: f5c07f1f1f7df68c8ba35f76e55b02abd16bfbf1a293312698347d5d763092dc
    role: context
  - path: research/traits/metabolism/substrate_level_phosphorylation-deep-research-falcon.md
    sha256: 52e5877fd5627d6d16b43d002348b5a5591fa662d99e9d44b1b7b983c0d542ea
    role: context
  - path: research/traits/metabolism/syntrophy-deep-research-falcon.md
    sha256: 001464829806e8abe1925b9bcfbbc87e94c38a9f0b829731dcbd314ee54e11c2
    role: context
  - path: research/traits/metabolism/wood_ljungdahl_pathway-deep-research-falcon.md
    sha256: 41ea6b687c8d5ec828ee5d7eac86be88efb54047511c9f99853c7f1b360405ed
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/mixotrophic-deep-research-falcon.md
    sha256: b81062244fc3208369cd4cfe1ff486084b79d6148099752a6435ec4acaf3d47f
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
  - path: reviews/structured/20261217T134705Z-rod-width-and-local-variation/review.yaml
    sha256: 47092e810abfed9a23029fad0bd6b8c0296e66eb6f3476f93a632a646132f236
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
    role: context
  - path: scripts/add_gravitaxis_trait.py
    sha256: 8ba86487020ce98517ec57272d80abaec41400a5d3cbe835768bbfd286ae2b11
    role: context
  - path: scripts/add_tgvab_system_trait.py
    sha256: b28d7232cb23edee710cfdd4f7f3d5f9096b7050fd75eb49464fcc82c32d57ba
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
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_nacl_optimum_graph_183.py
    sha256: f1608bd82c1323c7d2306268860502ae3483d40f093e055b9b70cd463a1ecf04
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
  - path: scripts/connect_temperature_delta_high_graph_183.py
    sha256: ccbb1e6bb0e050d2975425914d6412fb3eb5812720407e1d143fbaae5a548bb7
    role: context
  - path: scripts/connect_temperature_delta_very_low_graph_183.py
    sha256: 19eb2722de2fae0c76bf4c83b5f5b13f09841b17def22cdccb86d373711bf879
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
  - path: scripts/migrate_protein_vs_activity.py
    sha256: 0b183248ff22d3d8aa66b35aece40c53b516684ca499cf73b7714206031dad49
    role: context
  - path: scripts/move_nacl_optimum_exemplar.py
    sha256: 6fb557492a86daebc54de6315a7f6b8b20780cace9bdd47cddafc69ec6a2cbe6
    role: context
  - path: scripts/normalize_homeoviscous_nodes.py
    sha256: 9b219161570aff3ca48bf79d7fac0fe0da0a629a32ce6ca60bee9b4b9d0f4bc9
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_legacy_canonical_citations_1626.py
    sha256: 36b4338cc42b002eca7698ac4fb060aa31ff4a14112a9ba52e9e7295a8c186e2
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_nacl_delta_graph_183.py
    sha256: 91b85da640baff48e0d317c206aaa24c1216b3725d9c9814c6fb9d4d975e192c
    role: context
  - path: scripts/review_nacl_delta_mid2_graph_183.py
    sha256: 7d628bb0265a6f689dbeb47509be8c6528c0c64e6b3d59d84e5a8a0b9cb5e1a5
    role: context
  - path: scripts/review_nacl_optimum_graph_183.py
    sha256: 6d0de1ccb1604fb87294432692cc051e3a8a1d52e082eaff6aa1f8d3cb621ffd
    role: context
  - path: scripts/review_nacl_range_low_graph_183.py
    sha256: d7e6669f6d2aa295487a34cba7fe14666a979404614bdbdd3be529194649accf
    role: context
  - path: scripts/review_obligately_piezophilic_graph_183.py
    sha256: d8fcbbb725162212cfce96bed9800e2cf08374170b7d929a1928248178111efb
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
  - path: scripts/review_temperature_delta_high_graph_183.py
    sha256: dcade5d2fdf07c76e06cd5d8abca898af95a8faabf70e45a62bebf951f2ae31b
    role: context
  - path: scripts/review_temperature_delta_very_low_graph_183.py
    sha256: 1ac23973b6cf54861f6ae79afefe93e39cc9382a93c73c36a8daa37b376334d0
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
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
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
  path: data/traits/environment/delta_phenotype_with_numerical_limits.yaml
  target_id: METPO:1000534
  label: delta phenotype with numerical limits
  ownership_note: Check the arithmetic of a growth interval with a lower temperature
    below zero. Distinguish values in the reported comparison from physiological limits.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000534
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: General descriptions of thermal or osmotic adaptation do not establish
      the difference of two values. The replacement graph retains the arithmetic and
      identifies which endpoints the authors actually reported.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000534
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000534
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000534
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_growthmeasures_final_v189.py 44922e2c95522938ddd76dba1c0dd02ed804579c3792e6928122607b5712f524
    growthmeasures v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000534
  command: uv run --offline python .temp/causal-20261210/verify_growthmeasures_products_v1.py
    growthmeasures v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 7 retained files and 10 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000534
  command: uv run --offline python .temp/causal-20261210/verify_growthmeasures_measures_sources_v1.py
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
  - METPO:1000534
  command: uv run --offline python .temp/causal-20261210/check_growthmeasures_candidates_v1.py
    growthmeasures check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 2 absent from abstracts, 8 verified in abstracts. Eight passages matched
    the indexed abstracts. Two required the full article. All ten matched the retained
    source files.
  target_ids:
  - METPO:1000534
  command: just verify-snippets --record .temp/causal-20261210/growthwidth-record-draft.yaml
    --out .temp/causal-20261210/growthwidth-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.01377-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2655517/ — Abstract and introduction,
    paragraphs 8 and 11 and Reference 3
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: supports
  summary: The authors distinguish growth in the comparison from a wider interval
    attributed to their reference 3. The former spans 28 °C. The cited interval of
    −10 to 28 °C spans 38 °C. The authors cite the primary description of the two
    Psychrobacter species from Siberian permafrost.
  snapshot_sha256: 512d9030de56ac6bc0045f20ef9d94360cf711c6941f08bd7a21e2d963ff3cbd
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1099/ijs.0.64043-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening
    sentence and taxonomic conclusion
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: supports
  summary: The authors describe temperatures for three isolates together. They identify
    273-4 as the type strain of Psychrobacter arcticus and distinguish a second species.
  snapshot_sha256: 19ed6042c0df7290767e0ab4c803628fef15e4a67d772fe3d711d779887f8eb2
- evidence_id: source-3
  kind: database
  reference: source:ncbi:taxonomy-psychrobacter-natranaerobius-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — TaxId, ScientificName
    and Rank for 334543
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: context_only
  summary: The taxonomy record identifies Psychrobacter arcticus at species rank under
    identifier 334543.
  snapshot_sha256: b3bac392402fa191cd55b5a9c4bb4124ff9b00893d60e2c7467c7b2a1b9be70f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1007/s10482-024-01948-y
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Europe PMC abstract,
    growth characteristics of NTOU-MSR1
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: supports
  summary: The report gives both ends of a temperature interval and a pH interval,
    along with separate optima. Only an upper value appears for salt tolerance in
    this passage.
  snapshot_sha256: 691c3b00039309915b1a860cd6be9715233f909954e3ab558dc033cfbbac466f
- evidence_id: source-5
  kind: database
  reference: source:uniprot:taxonomy-3028314-json
  locator: https://rest.uniprot.org/taxonomy/3028314.json — Species and parent
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: context_only
  summary: The registry identifies taxon 3028314 as Oceanimonas pelagia under Oceanimonas.
  snapshot_sha256: 13a1c1bf56beb853231e87d6580b4b525a96c1ae97de591cc75e47f29e543f5e
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1099/ijsem.0.000883
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain
    G18 growth characteristics
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: supports
  summary: For this strain the authors distinguish the growth intervals from the optima
    for temperature, pH and sodium chloride. NaCl is reported as a percentage by mass
    per volume.
  snapshot_sha256: 8c7bc7fc5040bf276e6fbdfe4f629d8579dc67cfc606d1b367d92199f64a9b63
- evidence_id: source-7
  kind: database
  reference: source:ncbi:taxonomy-colwellia-leeuwenhoekiella-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — 1655491
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: context_only
  summary: The species record includes the name Leeuwenhoekiella sp. G18.
  snapshot_sha256: 2d49c2af51051ef1071fd541b4f703b12cf6837dace43e57520ed081e8bb4f11
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000059, METPO:1000232, METPO:1000303, METPO:1000335,
    METPO:1000534, METPO:1000535
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: supports
  summary: METPO supplies the definition of delta phenotype with numerical limits
    and places it under phenotype. The release explicitly lists all three subclass
    relationships in this graph. The cited studies illustrate those classes. They
    do not establish the ontology hierarchy. PATO distinguishes properties of the
    environment from the measured growth rate.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000146, PATO:0001492, PATO:0001655, PATO:0001842, PATO:0002027,
    PATO:0040045, PATO:0085001
  accessed_at: '2026-12-19T01:57:11.223471Z'
  support: supports
  summary: METPO supplies the definition of delta phenotype with numerical limits
    and places it under phenotype. The release explicitly lists all three subclass
    relationships in this graph. The cited studies illustrate those classes. They
    do not establish the ontology hierarchy. PATO distinguishes properties of the
    environment from the measured growth rate.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: scope
  area: identity
  topic: Separate the named strain from a group of isolates
  outcome: supported
  summary: The 2009 article specifies the interval for strain 273-4. The earlier abstract
    discusses three isolates in two groups. The latter evidence cannot supply a wider
    interval for this one strain.
  target_ids:
  - METPO:1000534
  evidence_ids:
  - source-2
  - source-1
  - source-3
  - release-metpo
- assessment_id: values
  area: graph
  topic: Reproduce the subtraction with negative endpoints
  outcome: supported
  summary: The cited temperatures give 28 minus negative 10, or 38 °C. The comparison
    in the abstract gives 22 minus negative 6, or 28 °C. Both spans concern the same
    strain but answer different questions.
  target_ids:
  - METPO:1000534
  evidence_ids:
  - source-1
  - release-pato
  - release-metpo
- assessment_id: scales
  area: graph
  topic: Check whether both endpoints and the concentration basis are known
  outcome: supported
  summary: NTOU-MSR1 has paired temperature and pH limits but only an upper NaCl value
    in its abstract. G18 has a complete NaCl interval in mass per volume units.
  target_ids:
  - METPO:1000534
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 10 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 7 external files. External file counts are 6 awaiting
    receipt verification, 1 locally imported with publication pending. Each record
    has its own event history and a linked source revision. The check compared generated
    pages and search entries with the written records.
  target_ids:
  - METPO:1000534
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - release-metpo
  - release-pato
findings: []
actions: []
links:
- research/delta_phenotype_with_numerical_limits-causal-sources-2026-12-19.json
- research/delta_phenotype_with_numerical_limits-causal-research-2026-12-19.md
- history/records/delta_phenotype_with_numerical_limits/2026-12-19T020223Z-codex-f29269.yaml
limitations:
- The broader interval for 273-4 is a statement in the introduction citing earlier
  work. The earlier abstract groups three isolates and cannot independently supply
  a strain-specific upper limit.
- An observed interval does not locate a physiological cutoff beyond the observations.
- A percentage point difference and a pH difference each retain the scale of the original
  study.
tags:
- microbiology
- microbial-physiology
- delta_phenotype_with_numerical_limits
- primary-evidence
```
