# How does a change of medium affect the width of a Caulobacter rod?

- Review: 20261227T105035Z-narrow-width-in-two-media
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T10:40:52Z
- Finished UTC: 2026-12-27T10:50:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In minimal medium the wild-type cell width was about 0.6 µm. Peak fluorescence occurred near 0.7 µm. The variant comparison supports a role for MreB in uniform growth while leaving the choice of diameter open.

## Scope And Provenance

Check how growth in minimal medium and uniform elongation contribute to the small-width observation in CB15N.

Selection: The two media place the typical width of a single strain in different categories. The distribution of local widths allows a separate comparison with the MreB variant.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a95cf215dcad1baf29234d34c54b0ad35f348d39.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000888 | data/traits/morphology/cell_width_small.yaml | maintained | cell width small |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000888 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000888 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000888 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000888 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000888 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000888 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000888 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000888 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000888 | The UniProt audit reported no findings for 630 uses. |
| ground nodes | passed | True | METPO:1000888 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000888 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000888 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000888 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000888 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000888 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000888 | The discussion index is unchanged. |
| validate history | passed | True | METPO:1000888 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000888 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000888 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000888 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000888 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000888 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000888 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000888 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000888 | All 969 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000888 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000888 | The validator rejected four incomplete protein examples. Every node in the new graph has a path to the trait. The original graph and all its evidence are unchanged. |
| source check | passed | True | METPO:1000888 | All ten excerpts match the article. Figure 7D reuses the rich medium measurements from Figure 3. The text gives the typical cell width and the position of peak fluorescence separately. |
| rendered | passed | True | METPO:1000888 | Both graphs, nine node occurrences and eight edges match the record. The page preserves the protein evidence. Only this trait changed in the priority table. |
| taxonomy | passed | True | METPO:1000888 | All 969 examples resolve. The K601 label now matches NCBI. The other 90 differences are unchanged. The protein entry retains the strain label from UniProtKB. |
| qc | passed | True | METPO:1000888 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000888 | All 148 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000888 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000888 | Both versions give the same 20 recommendations for pH and salinity traits. Only the small width row changed. Its eight edges put it above the dashboard cutoff for a thin graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which measurement belongs in the small category?

identity: supported. Targets: METPO:1000888.

Both the K601 width and the reported typical width of wild-type CB15N in M2G lie inside the interval. The longer dimension of K601 has its own range.

### What changes between the two media?

graph: supported. Targets: METPO:1000888.

Wild-type cells in M2G were about 0.1 µm narrower than in PYE. The study compares groups of cells. It leaves the effect of any individual nutrient open.

### Does MreB contribute to uniformity in minimal medium?

graph: supported. Targets: METPO:1000888.

The distribution for the variant in M2G extends to either side of the wild-type profile. This finding supports a role for MreB in maintaining uniform growth under that condition.

### Why does the microscopy yield a second width?

evidence: supported. Targets: METPO:1000888.

The protein curve gives the mean fluorescence for each width interval. Its maximum occurs at a wider segment than the typical body width in both media. Many segments belong to each cell. The repeated PYE series counts as one observation set.

### How does the protein example relate to the measured cells?

grounding: supported. Targets: METPO:1000888.

The native MreB entry and the paper agree on the CB15N background. The comparison with fluorescent reporters has a separate evidentiary role. Both canonical strain labels match the pinned taxonomy.

### What sets the new diameter?

scope: unknown. Targets: METPO:1000888.

The narrower wild-type cells have greater surface area relative to volume. These observations leave the causal order between the ratio and diameter unresolved. Evidence from CB15N cannot explain the K601 measurement on its own.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/cell_width_small.yaml; Measurement and mechanisms of small cell width | supports | K601 and CB15N each have a reported width of about 0.6 µm. Only the CB15N study addresses the mechanism of uniform elongation. |
| prior | reviews/structured/20261217T134715Z-small-cell-width-in-k601/review.yaml; K601 morphology | context_only | The K601 record assigns the 0.6 µm measurement to width and the range of 1 to 2 µm to length. |
| difference | DOI:10.1111/mmi.12811; Harris, Dye and Theriot, Results for Figure 7A, B and D | supports | The reported wild-type width changes from about 0.7 µm in rich medium to 0.6 µm in minimal medium. The two final edges cite two parts of one sentence. The first clause identifies the wild type, medium and ratio. The second gives both widths. The ratio alone cannot determine the category. |
| distribution | DOI:10.1111/mmi.12811; Results on thin regions in minimal medium | supports | The variant lost the conspicuous wide regions seen in rich medium. Its widths in minimal medium still covered a broader range than those of wild-type cells. |
| signal | DOI:10.1111/mmi.12811; Figure 7D caption and adjacent Results | supports | The maximum of mean fluorescence was near 0.8 µm in PYE and 0.7 µm in M2G. The paper reports a higher fluorescence background in PYE. Figure 7D reuses the PYE data from Figure 3. |
| segments | DOI:10.1111/mmi.12811; Original Figure 3, both panels | supports | The two vertical axes represent fraction of segments and mean protein signal. The authors counted 5,780 segments from 143 cells on the left and 8,672 from 166 cells on the right. |
| scope | DOI:10.1111/mmi.12811; Discussion on the role of MreB and the model for cell radius | supports | The authors assign MreB a role in elongation at a uniform width. They leave open how the cell attains a different diameter under different conditions. |
| native | UniProtKB:A0A0H3C7V4; Reviewed entry version 44, sequence 1, locus CCNA_01612 | supports | UniProtKB lists the native protein under Caulobacter vibrioides NA1000 / CB15N. The paper uses the name Caulobacter crescentus. A tagged protein provided the fluorescence measurement. |
| family | InterPro:IPR004753; InterPro family name and type | supports | The protein node identifies the MreB family. The strain and accession belong to its example. |
| species | DOI:10.1099/ijs.0.02276-0; Species description of Alicycliphilus denitrificans, abstract | supports | The K601 rods measure 0.6 µm across and 1 to 2 µm along their length. The species description gives no molecular explanation for those dimensions. |
| bounds | METPO:1000888; METPO, 12 June 2026, limits for small cell width | supports | The ontology includes 0.5 and 0.65 µm as endpoints. The reported 0.6 µm lies strictly between them. |
| inventory | research/cell_width_small-media-sources-2026-12-27.json; Source inventory and taxon labels | supports | The two NCBI labels use the strain names NA1000 and K601. The protein example retains the more detailed UniProtKB label. The inventory distinguishes the inspected figure from the text and caption of Figure 7. |

## Limits And Additional Notes

- The text and caption provide the measurements in Figure 7. Its image, supplementary videos and raw data were outside this review. The inspected Figure 3 is the source of the rich-medium series reused in Figure 7D.
- The two media differ in several respects. The comparison leaves the mechanism that sets a new diameter open. The variant comparison supports a role for MreB in uniform growth.
- The K601 measurement is independent. The CB15N result does not identify the protein controlling width in K601. The protein and taxonomy checks used archived versions.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T105035Z-narrow-width-in-two-media
kind: record
repository: CultureBotAI/TraitMech
title: How does a change of medium affect the width of a Caulobacter rod?
started_at: '2026-12-27T10:40:52Z'
finished_at: '2026-12-27T10:50:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the source passages, Figure 3 image, Figure
    7 caption, native records, ontology limits and rendered graphs with the saved
    record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In minimal medium the wild-type cell width was about 0.6 µm. Peak fluorescence
  occurred near 0.7 µm. The variant comparison supports a role for MreB in uniform
  growth while leaving the choice of diameter open.
scope:
  description: Check how growth in minimal medium and uniform elongation contribute
    to the small-width observation in CB15N.
  selection: The two media place the typical width of a single strain in different
    categories. The distribution of local widths allows a separate comparison with
    the MreB variant.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000888
  exclusions:
  - target: The cause of the absolute diameter and the molecular basis of width in
      K601
    reason: The study compares two media. The K601 species description gives dimensions
      alone.
source:
  git_revision: a95cf215dcad1baf29234d34c54b0ad35f348d39
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: 0a5e5e19653df3b6371640151706062de27aae7956219ba3de4d444cd6a3711e
    role: context
  - path: app/dashboard/priority.json
    sha256: 999b1e5da6ecb2ba6b478dd3e168a4f3e98c3fa6a3e6ce1076b37b1b0c9891b7
    role: context
  - path: app/discussions/data.js
    sha256: c9299f3c0c96b5a7d8ea283e42dc0dd8920faeb45786c770bd567ac5b39cc4da
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: e45201b1e2120f112269510b8aaf208294e56cd8aa53c8d774cff0b9ad760522
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: data/traits/morphology/cell_width_large.yaml
    sha256: 0de218f92a4c46b84e6b9464f5d24bbf6625281b4ce16c7f5af5ad373c877060
    role: context
  - path: data/traits/morphology/cell_width_medium.yaml
    sha256: 419f362b86f5d54d547676cb4ba6532b694777ced00ccef6dec7a35f2e236e8c
    role: context
  - path: data/traits/morphology/cell_width_small.yaml
    sha256: 76f3cb3d0686da6c17168331e720617b70af059794c64c0a9e8d056e14467d47
    role: target
  - path: data/traits/morphology/cell_width_very_small.yaml
    sha256: e58bd28f6907baad69422df2fd2697424365a2d5c332d6bfc163e1a997e13770
    role: context
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b69e05a49828df0d98d40a32268705aecf0534954683c82f9ee55c59243058f7
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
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
  - path: history/records/cell_width_small/2026-12-17T124925Z-codex-ea92cd.yaml
    sha256: 1bacc1e098ab3c4d8a6c4b755bf0ee0f11297f1d8d6cfba289f964610c36f5cc
    role: context
  - path: history/records/cell_width_small/2026-12-27T104324Z-codex-14700a.yaml
    sha256: 176dfd8223ee615020b12e78e3939c435bae2ed753bea814152a67116f1d6dab
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a0774841aeb74fb7b2e4eec8ce522b4e2f94cf2ca4e2ba67f7381f408465830c
    role: context
  - path: pages/category/ecology.html
    sha256: 3091e8c01446953a2b37ee7d895d99d9aa069bacc15aca8cea542454be808431
    role: context
  - path: pages/category/environment.html
    sha256: f187bd1b51b1f3664fe1bfaa69f1442ee7bb0ea5901fa902285d5902bea243c5
    role: context
  - path: pages/category/genomics.html
    sha256: 0acc1ab6b0d295fe3f0f277f1573245703537778aa79c9ffb4d6d1bdf195155b
    role: context
  - path: pages/category/metabolism.html
    sha256: 26eb55e05391925dff0ba2e7fc869bb29db4913b4cfa4b9fc6d6dbf5409667e3
    role: context
  - path: pages/category/morphology.html
    sha256: d64661c2194cc7341281e96e0af56d522d43d93d5a623a3fbc8b9c7ddc028683
    role: context
  - path: pages/category/observation.html
    sha256: 816edb934d7744f3fef8eab7b47cf96ffd1155472602e429006fd9845285844e
    role: context
  - path: pages/category/other.html
    sha256: bf153f2817ee4c0ea6ea0419f7088f86924f343d2f6b8baa9b5e7678493a867a
    role: context
  - path: pages/category/physiology.html
    sha256: cb323b90b25d952b07f7d262ec09e28196f4773c863b5e018575bf634dfe3c04
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0a784c032e2eb73337d9f98a21d192bbc97864af2526d2556db0fdf522ef2044
    role: context
  - path: pages/category/upper.html
    sha256: 8201bd818c59a92d5573dc6642c99106a72548fed205bf4718725e928c499c5c
    role: context
  - path: pages/data/traits.json
    sha256: eed6d99b222a8c4907cd0a6b9f1bc4d24b8b47c747aeed8e36d2138393c89834
    role: context
  - path: pages/graph.html
    sha256: df1bb06e67e37a7a4886e8c67f31e5ffed90e8ae0031d43d45f12ba0f3a7fbbe
    role: context
  - path: pages/index.html
    sha256: e060f53d0a72576f40bc97b486abd15efde647a283ff0cdbc1d6bcbf21bf21b7
    role: context
  - path: pages/map.html
    sha256: cf3917d4596bb6e15cfe520b544101f006b12b20c72dbc5466f816b5ad5d69ba
    role: context
  - path: pages/sequence-map.html
    sha256: 0119daa891c006ab698989ed02294003bd58a3cc86af8843bf7571b66ca1f628
    role: context
  - path: pages/traits/morphology/cell_width_small.html
    sha256: f45268cffaedd7905527db68a323fdbeddbd291a422f9557e293b0419b09e2f1
    role: context
  - path: pages/umap.html
    sha256: a04842ea3f0f9e1f26a0ec15b7faaa46620d15266468a6ea25ac7ca59598fa5c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 01a1003f6e07ac091572e45b13327c16e05943e5fc0fc60f458c2e0bdefe51fd
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d9b3613913f863e3fd3f92b785809539633e1906a70cd41af5cbd62e9b77fe0d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e922a2ac3d7f2c7e1d346c74e17451a8d30c35ee8f048f4f0d76d7dafe3ab06e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4a4d457137ea160fb979ded2cd1ec6580a4278136c8b2b734286b0e5a6cdfc48
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 6ad5d41b9f5da81926c30e2a0fced7a3347126f4df921417e1079dd8dbef1651
    role: context
  - path: research/cell_width-causal-research-2026-12-17.md
    sha256: 47f3c4c6456de5f0847b66d239ab90deb78c4491962df01292e824fa182b54c9
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/cell_width_medium-maintenance-research-2026-12-27.md
    sha256: f2ed1cbca722ef0e3ae176a68c04690fd2ee53ede5fc70dc2befdec0680212ec
    role: context
  - path: research/cell_width_medium-maintenance-sources-2026-12-27.json
    sha256: ebbbe65353a5583d748d18f939db99d8d8e6e3c89a076bdad018ba99a2673e92
    role: context
  - path: research/cell_width_small-causal-research-2026-12-17.md
    sha256: ba2a96180fd3fe6437a125d8838acc44576af7a66883d3955beeac2fdc171670
    role: context
  - path: research/cell_width_small-causal-sources-2026-12-17.json
    sha256: 15a972f05566dec375df7086d53fe6f9c2c0f0e373ea2f62a70d31cd98ea9396
    role: context
  - path: research/cell_width_small-media-research-2026-12-27.md
    sha256: 14c9176afb31496eab58db39f97b524cced8f493e4740508be59b5f265bc122d
    role: context
  - path: research/cell_width_small-media-sources-2026-12-27.json
    sha256: b55811e3368616ade3b5416754d53efad8762a88f2bb7a5f2411c9bc0b619efc
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/traits/morphology/cell_length-deep-research-falcon.md
    sha256: a69bdb761089b827615ced67484e79318d69a4818a73309eab1c2188f61fcbab
    role: context
  - path: research/traits/morphology/cell_length_large-deep-research-falcon.md
    sha256: 0eec0d1d8ab0ac186d6b3f1b03b4d9606e56de2506074f8518f5789eac87b000
    role: context
  - path: research/traits/morphology/cell_length_medium-deep-research-falcon.md
    sha256: bceb3fa0237bcf7ba56683cfb671ca26cdae44af462388d8b8658646402f74f0
    role: context
  - path: research/traits/morphology/cell_length_very_small-deep-research-falcon.md
    sha256: 2a24e88444a4c3c784a70cc6af2df5f42d6a87293089201b73452fc182be9948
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
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/coccobacillus_shaped-deep-research-falcon.md
    sha256: dc3785ad5f126d2e3dc9839ce566eaf44d5e8421fc346bf4516d0dbe62118d09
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
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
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
  - path: reviews/structured/20261217T134715Z-small-cell-width-in-k601/review.md
    sha256: a59bc7c23941cb4bbee435986a88a33655e9e2961800e8005a79b430b1fe17f0
    role: context
  - path: reviews/structured/20261217T134715Z-small-cell-width-in-k601/review.yaml
    sha256: c2fec2e40f8a4fe649bdcc735e9c845574e8ee8423db45af50b63967060b3f5d
    role: context
  - path: reviews/structured/20261227T103315Z-maintaining-rod-width/review.yaml
    sha256: 4dc8ade2bfddbfdcd998b5d506489f218533a47b351d8165553adf6dc372f889
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: METPO:1000888
  path: data/traits/morphology/cell_width_small.yaml
  label: cell width small
  ownership_note: Check whether growth in different media changes the typical width
    of wild-type Caulobacter. Separate width from the width at peak MreB fluorescence
    and test the evidence for a role in maintaining a narrow profile.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 630 uses.
  target_ids:
  - METPO:1000888
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index is unchanged.
  target_ids:
  - METPO:1000888
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - METPO:1000888
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000888
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000888
  command: just validate data/traits/morphology/cell_width_small.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000888
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1000888
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1000888
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000888
  command: just validate-strict data/traits/morphology/cell_width_small.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 969 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000888
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - METPO:1000888
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected four incomplete protein examples. Every node in
    the new graph has a path to the trait. The original graph and all its evidence
    are unchanged.
  target_ids:
  - METPO:1000888
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All ten excerpts match the article. Figure 7D reuses the rich medium measurements
    from Figure 3. The text gives the typical cell width and the position of peak
    fluorescence separately.
  target_ids:
  - METPO:1000888
  command: Read the Results, Figure 3, the Figure 7 caption, the K601 abstract and
    the native MreB entry
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both graphs, nine node occurrences and eight edges match the record. The
    page preserves the protein evidence. Only this trait changed in the priority table.
  target_ids:
  - METPO:1000888
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 969 examples resolve. The K601 label now matches NCBI. The other 90
    differences are unchanged. The protein entry retains the strain label from UniProtKB.
  target_ids:
  - METPO:1000888
  command: Check all canonical examples against the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000888
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 148 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000888
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - METPO:1000888
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the small width row changed. Its eight edges put it above the dashboard cutoff
    for a thin graph. The two assertions failed on the same lines for both revisions.
  target_ids:
  - METPO:1000888
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/cell_width_small.yaml
  locator: Measurement and mechanisms of small cell width
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: K601 and CB15N each have a reported width of about 0.6 µm. Only the CB15N
    study addresses the mechanism of uniform elongation.
  snapshot_sha256: 76f3cb3d0686da6c17168331e720617b70af059794c64c0a9e8d056e14467d47
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261217T134715Z-small-cell-width-in-k601/review.yaml
  locator: K601 morphology
  accessed_at: '2026-12-27T10:50:35Z'
  support: context_only
  summary: The K601 record assigns the 0.6 µm measurement to width and the range of
    1 to 2 µm to length.
  snapshot_sha256: c2fec2e40f8a4fe649bdcc735e9c845574e8ee8423db45af50b63967060b3f5d
- evidence_id: difference
  kind: primary_source
  reference: DOI:10.1111/mmi.12811
  locator: Harris, Dye and Theriot, Results for Figure 7A, B and D
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The reported wild-type width changes from about 0.7 µm in rich medium to
    0.6 µm in minimal medium. The two final edges cite two parts of one sentence.
    The first clause identifies the wild type, medium and ratio. The second gives
    both widths. The ratio alone cannot determine the category.
  snapshot_sha256: 549c61533666efe3c629f72092f46534ffc23b71de861b36c4ae5f69cf44313d
- evidence_id: distribution
  kind: primary_source
  reference: DOI:10.1111/mmi.12811
  locator: Results on thin regions in minimal medium
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The variant lost the conspicuous wide regions seen in rich medium. Its
    widths in minimal medium still covered a broader range than those of wild-type
    cells.
  snapshot_sha256: 549c61533666efe3c629f72092f46534ffc23b71de861b36c4ae5f69cf44313d
- evidence_id: signal
  kind: primary_source
  reference: DOI:10.1111/mmi.12811
  locator: Figure 7D caption and adjacent Results
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The maximum of mean fluorescence was near 0.8 µm in PYE and 0.7 µm in M2G.
    The paper reports a higher fluorescence background in PYE. Figure 7D reuses the
    PYE data from Figure 3.
  snapshot_sha256: 549c61533666efe3c629f72092f46534ffc23b71de861b36c4ae5f69cf44313d
- evidence_id: segments
  kind: primary_source
  reference: DOI:10.1111/mmi.12811
  locator: Original Figure 3, both panels
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The two vertical axes represent fraction of segments and mean protein signal.
    The authors counted 5,780 segments from 143 cells on the left and 8,672 from 166
    cells on the right.
  snapshot_sha256: 8eb8c5698179c0d955a72142f0b904080ca0db8146cf8e1cd3ea488a2de09d9a
- evidence_id: scope
  kind: primary_source
  reference: DOI:10.1111/mmi.12811
  locator: Discussion on the role of MreB and the model for cell radius
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The authors assign MreB a role in elongation at a uniform width. They leave
    open how the cell attains a different diameter under different conditions.
  snapshot_sha256: 549c61533666efe3c629f72092f46534ffc23b71de861b36c4ae5f69cf44313d
- evidence_id: native
  kind: authority
  reference: UniProtKB:A0A0H3C7V4
  locator: Reviewed entry version 44, sequence 1, locus CCNA_01612
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: UniProtKB lists the native protein under Caulobacter vibrioides NA1000
    / CB15N. The paper uses the name Caulobacter crescentus. A tagged protein provided
    the fluorescence measurement.
  snapshot_sha256: cd7452cce74edce25f39b39b93e43e27f86c61106d7d2c0c294d912ad2f2a48c
- evidence_id: family
  kind: authority
  reference: InterPro:IPR004753
  locator: InterPro family name and type
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The protein node identifies the MreB family. The strain and accession belong
    to its example.
  snapshot_sha256: 1d0af5aabc6e7827f73d96c64e57b00dd3084071e79d23b07a407bcc700540d7
- evidence_id: species
  kind: primary_source
  reference: DOI:10.1099/ijs.0.02276-0
  locator: Species description of Alicycliphilus denitrificans, abstract
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The K601 rods measure 0.6 µm across and 1 to 2 µm along their length. The
    species description gives no molecular explanation for those dimensions.
  snapshot_sha256: 6d1f585a5e4c33d07d156f9c728f15aa4d9e17a32c5482f61e952b1e9f813c82
- evidence_id: bounds
  kind: authority
  reference: METPO:1000888
  locator: METPO, 12 June 2026, limits for small cell width
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The ontology includes 0.5 and 0.65 µm as endpoints. The reported 0.6 µm
    lies strictly between them.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: inventory
  kind: record_content
  reference: research/cell_width_small-media-sources-2026-12-27.json
  locator: Source inventory and taxon labels
  accessed_at: '2026-12-27T10:50:35Z'
  support: supports
  summary: The two NCBI labels use the strain names NA1000 and K601. The protein example
    retains the more detailed UniProtKB label. The inventory distinguishes the inspected
    figure from the text and caption of Figure 7.
  snapshot_sha256: b55811e3368616ade3b5416754d53efad8762a88f2bb7a5f2411c9bc0b619efc
assessments:
- assessment_id: identity
  area: identity
  topic: Which measurement belongs in the small category?
  outcome: supported
  summary: Both the K601 width and the reported typical width of wild-type CB15N in
    M2G lie inside the interval. The longer dimension of K601 has its own range.
  target_ids:
  - METPO:1000888
  evidence_ids:
  - record
  - prior
  - species
  - difference
  - bounds
- assessment_id: medium
  area: graph
  topic: What changes between the two media?
  outcome: supported
  summary: Wild-type cells in M2G were about 0.1 µm narrower than in PYE. The study
    compares groups of cells. It leaves the effect of any individual nutrient open.
  target_ids:
  - METPO:1000888
  evidence_ids:
  - difference
  - scope
- assessment_id: contrast
  area: graph
  topic: Does MreB contribute to uniformity in minimal medium?
  outcome: supported
  summary: The distribution for the variant in M2G extends to either side of the wild-type
    profile. This finding supports a role for MreB in maintaining uniform growth under
    that condition.
  target_ids:
  - METPO:1000888
  evidence_ids:
  - distribution
  - scope
- assessment_id: readout
  area: evidence
  topic: Why does the microscopy yield a second width?
  outcome: supported
  summary: The protein curve gives the mean fluorescence for each width interval.
    Its maximum occurs at a wider segment than the typical body width in both media.
    Many segments belong to each cell. The repeated PYE series counts as one observation
    set.
  target_ids:
  - METPO:1000888
  evidence_ids:
  - segments
  - signal
  - difference
- assessment_id: grounding
  area: grounding
  topic: How does the protein example relate to the measured cells?
  outcome: supported
  summary: The native MreB entry and the paper agree on the CB15N background. The
    comparison with fluorescent reporters has a separate evidentiary role. Both canonical
    strain labels match the pinned taxonomy.
  target_ids:
  - METPO:1000888
  evidence_ids:
  - family
  - native
  - inventory
  - species
- assessment_id: limits
  area: scope
  topic: What sets the new diameter?
  outcome: unknown
  summary: The narrower wild-type cells have greater surface area relative to volume.
    These observations leave the causal order between the ratio and diameter unresolved.
    Evidence from CB15N cannot explain the K601 measurement on its own.
  target_ids:
  - METPO:1000888
  evidence_ids:
  - scope
  - difference
  - species
findings: []
actions: []
links:
- research/cell_width_small-media-sources-2026-12-27.json
- research/cell_width_small-media-research-2026-12-27.md
- history/records/cell_width_small/2026-12-27T104324Z-codex-14700a.yaml
- research/cell_width_small-causal-sources-2026-12-17.json
- research/cell_width_small-causal-research-2026-12-17.md
- research/cell_width-causal-sources-2026-12-17.json
- reviews/structured/20261217T134715Z-small-cell-width-in-k601/review.yaml
limitations:
- The text and caption provide the measurements in Figure 7. Its image, supplementary
  videos and raw data were outside this review. The inspected Figure 3 is the source
  of the rich-medium series reused in Figure 7D.
- The two media differ in several respects. The comparison leaves the mechanism that
  sets a new diameter open. The variant comparison supports a role for MreB in uniform
  growth.
- The K601 measurement is independent. The CB15N result does not identify the protein
  controlling width in K601. The protein and taxonomy checks used archived versions.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- morphology
- cell-width
```
