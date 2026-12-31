# How a bacterial filament lengthens at one end

- Review: 20261218T134040Z-extension-of-a-filament-at-one-pole
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T14:19:47Z
- Finished UTC: 2026-12-18T13:40:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The METPO class describes the outline of a cell. In the example a bacterial hypha extends at its tip. Chains of discrete cells require a separate account of how cells remain together.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e7ee14191ebd50cf59fa5a35de88ce22c5c1056.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000674 | data/traits/morphology/filament_shaped.yaml | maintained | filament shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000674 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000674 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000674 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000674 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000674 | The source check verified the ontology, 9 retained files and 17 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000674 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000674 | The live reference check passed for UniProtKB:Q9S2X4, UniProtKB:Q9L2C3. |
| live-abstract-attempt-1 | failed | False | METPO:1000674 | 5 unresolved, 8 verified in abstracts, 2 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000674 | 6 verified in abstracts, 7 unresolved, 2 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | METPO:1000674 | 7 verified in abstracts, 4 unresolved, 4 absent from abstracts. The original time series and its figure caption distinguish growth at the original end from growth at the new tip. The paper listing the genome loci provides naming evidence outside the indexed abstract. The live abstract service returned timeouts and HTTP 503 across 3 attempts. The final check left 1 reference unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### The shape of an individual filament

identity: supported. Targets: METPO:1000674.

The review describes extension at one pole of a Streptomyces cell. The primary studies identify the cell as a growing bacterial hypha. The shape is distinct from a chain of separate cells.

### From a polar assembly to a long filament

graph: supported. Targets: METPO:1000674.

Scy and DivIVA belong to a polar assembly. Observations near sites of new wall connect DivIVA to the growing end. Figure 1 follows continued elongation of the original and new tips. The proposed molecular explanation of how Scy organizes the assembly remains open.

### Which proteins the examples identify

grounding: supported. Targets: METPO:1000674.

The gene list links divIVA to SCO2077 and scy to SCO5397. The unreviewed entries at those loci in taxon 100226 are Q9S2X4 and Q9L2C3. Their InterPro assignments are IPR007793 and IPR048240. The submitted names alone do not establish these roles.

### Source coverage and record history

provenance: supported. Targets: METPO:1000674.

All 17 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 9 external files. External file counts are 9 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pcbi.1002423; https://pmc-oa-opendata.s3.amazonaws.com/PMC3297577.1/PMC3297577.1.xml — Article identifiers and materials | supports | The versioned article identifies the study of branch-site selection as PMID 22423220. Its strains include Streptomyces coelicolor A3(2) derivatives and a reporter strain. |
| source-2 | doi:10.1046/j.1365-2958.2003.03660.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, localization | supports | The reporter was detected at tips and lateral branches. The protein signal lay at or close to sites of new apical wall. |
| source-3 | doi:10.1038/s41467-025-58093-x; https://pmc-oa-opendata.s3.amazonaws.com/PMC11920096.1/PMC11920096.1.xml — Gene designations in the article | supports | The article gives SCO2077 for divIVA and SCO5397 for scy. The nearby SCO5396 refers to filP. The text also identifies the M145 background. |
| source-4 | source:uniprot:diviva-sco2077-a3-2-json; https://rest.uniprot.org/uniprotkb/search — Q9S2X4, version 111 | context_only | The single entry identifies SCO2077 in taxon 100226, with the other name SC4A10.10c. The protein is annotated as Wag31. The ordered locus is listed without a gene symbol. |
| source-5 | source:interpro:ipr007793-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007793/ — Metadata and description | context_only | The entry classifies DivIVA as a family. Its description includes a Bacillus subtilis example. |
| source-6 | doi:10.1073/pnas.1210657110; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, components | supports | The authors place Scy and DivIVA in an assembly at the growing end of a Streptomyces coelicolor filament. |
| source-7 | doi:10.1016/j.mib.2010.10.002; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, polar growth | supports | This review locates wall growth at the tip of the hypha. It discusses DivIVA in this context and distinguishes the bacterial system from fungal analogues. |
| source-8 | source:uniprot:sco5397-coelicolor-a3-2-json; https://rest.uniprot.org/uniprotkb/search — Unreviewed entry Q9L2C3 | context_only | The entry identifies SCO5397 and lists the submitted protein name Large Ala/Glu-rich protein. It carries sequence version 1 and entry version 98. |
| source-9 | source:interpro:ipr048240-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR048240/ — InterPro name and description | context_only | The family includes Scy and related proteins from Streptomyces. The description expands the name Scy. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000674, METPO:1000666 | supports | The METPO label, synonym and asserted parent establish the shape class. The record uses a curatorial definition grounded in the bacterial studies. |

## Limits And Additional Notes

- The imaging study follows a reporter in a derivative of Streptomyces coelicolor A3(2). The accessions describe native reference proteins.
- The authors propose that Scy sequesters DivIVA. The evidence for multiple polarity centers leaves that specific explanation open.
- Filament formation in other organisms can involve different processes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T134040Z-extension-of-a-filament-at-one-pole
kind: record
repository: culturebotai/TraitMech
title: How a bacterial filament lengthens at one end
started_at: '2026-12-17T14:19:47Z'
finished_at: '2026-12-18T13:40:40Z'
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
summary: The METPO class describes the outline of a cell. In the example a bacterial
  hypha extends at its tip. Chains of discrete cells require a separate account of
  how cells remain together.
source:
  git_revision: 8e7ee14191ebd50cf59fa5a35de88ce22c5c1056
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
    sha256: d4dadd0eac5e75e7b81b965e0485a7bf600be24a34f59afe0cd5b4628571103b
    role: context
  - path: app/dashboard/priority.json
    sha256: 987afad08ca6798902aa1b26e148c2abcf3c5f49e4e0a9025b390e4cb968e13a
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
  - path: data/traits/morphology/bacillus_shaped.yaml
    sha256: d7df1bcb6ed0d0e7003b9f7281b590001f2df73dea53230abf6476c5a68e0868
    role: context
  - path: data/traits/morphology/branched_shaped.yaml
    sha256: c1cde43d5f71cf6df947cf1c403d67dad69e8d7209ec85a8a030f5067f4bd649
    role: context
  - path: data/traits/morphology/cell_shape.yaml
    sha256: 114d69bcf7fae118acbf3693c1c7111bf775c0d5108f9edb78d16ae06d241b22
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: data/traits/morphology/crescent_shaped.yaml
    sha256: 35e0fe4fbed38e7711ded3c3d7aed5fefbdbfe369824777f70a684c08b82d084
    role: context
  - path: data/traits/morphology/curved_shaped.yaml
    sha256: 4d946997b1ef7083be72f264e94e7ba840fe2b3f945871d62032b72fdc23d470
    role: context
  - path: data/traits/morphology/filament_shaped.yaml
    sha256: 16c398203b83135f7d7857960290e5688f9b53d753c69d7f2e0638d77468925c
    role: target
  - path: data/traits/morphology/mycelial_growth.yaml
    sha256: 541aa739f6c217ec385d8b5689e4d6431aebec21f555859c2a11b24994f1e797
    role: context
  - path: data/traits/morphology/rod_shaped.yaml
    sha256: 4980dd983ae38e9630caef91da4d5cea72143c76bd3c50579ca825b4607ab261
    role: context
  - path: data/traits/morphology/vibrio_shaped.yaml
    sha256: 639c0e2485b81957cb2cba8ff5f3a5b975b6a77ccf777c2209dedb0b33dd96e1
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
  - path: history/infrastructure/backfill_canonical_examples_444/2026-12-17T152248Z-codex-e9681c.yaml
    sha256: 3daa007b02022839b79d04a6e38ed78bda839e6c6d71b4ac2756c723b602bf6b
    role: context
  - path: history/records/filament_shaped/2026-09-15T062301Z-codex-0958c4.yaml
    sha256: 8aef423c3ca72f6214ee025f1c80273dc77b092eef5b070c502157113e770683
    role: context
  - path: history/records/filament_shaped/2026-12-18T125414Z-codex-b9a088.yaml
    sha256: 7ca625f0ecc7f7221890279f686b691c0e8ccdba5de15742acb502cbca369ee0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 0c23c3288b55016f739ba75c20d7f3b7b32bf96b2ed449cbd1b1057e4b6b45fa
    role: context
  - path: pages/category/physiology.html
    sha256: 2900b6c0f54a2738588802b38745efb8870e080599e6c89af53b62ee16096207
    role: context
  - path: pages/data/traits.json
    sha256: fbaa9742970f78474147218a0110a7a02c19fe39bc03719b7c241e121ed11064
    role: context
  - path: pages/traits/morphology/filament_shaped.html
    sha256: b168e3f92f4955089cb1cb49cf04d28b8d24f501fed92eee865498aa5689dc32
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: cbdfab564a9a3e4a9634c756541033a3af7ac9abb54dc177baa63cf779708fd1
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0032f86932e8e880cafc4ca0f7bd2f6be7177930882de8e1d4306075a6926c40
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e27278573b4e8582dae4deb8351177be909601f501a7d2ead7c8d2b0aa27f943
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 06769d1754844e3186367c0cd7f1e66684fc3c219c14efe52523320e1db3e683
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b4bb4cbebd6d807bb58b6c906bbd528e8a325ac55c2b404b420d78e65a73c9b0
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: e332f98bdd00196397d88d977e6f7d61f9e2a6fd124108bf750c9e5e972eb2cc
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
    sha256: b6130c88f6002ab039e64f0376bbf39f705bc7f6abbc07bcfca3fc4aaae18be8
    role: context
  - path: research/acetoclastic-causal-sources-2026-12-11.json
    sha256: 8220ef045331be213be8033f30bd9971715136694a6f9be3758130a0f86a5a5a
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
    sha256: 6a04d693baebbf84d22085f4959638860006075aba0087c358225a6678f26fc8
    role: context
  - path: research/cell_width-causal-research-2026-12-17.md
    sha256: 47f3c4c6456de5f0847b66d239ab90deb78c4491962df01292e824fa182b54c9
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/crescent_shaped-causal-research-2026-12-17.md
    sha256: 3b682f01e45a7fbfe9703f9792e5af476d8cca829d4f10f77b0704d4c3a19029
    role: context
  - path: research/crescent_shaped-causal-sources-2026-12-17.json
    sha256: 6a456c12e71d3f631726a3b5e3fb2d35d54311b9f9899eb929e6b7b96e47edca
    role: context
  - path: research/egg-parasitism-causal-research-2026-12-11.md
    sha256: 36f6cf5b0b2e914e518e1a11103ffea78949dba9fb5ffd2e00ec5b709834d50d
    role: context
  - path: research/filament_shaped-causal-research-2026-12-18.md
    sha256: 38e8359e8a1de11c03337a845cc14e383be8aca96e0a66e34a49f4ed3429b502
    role: context
  - path: research/filament_shaped-causal-sources-2026-12-18.json
    sha256: 8e4b739b324d8b0458b2e06d9bcdc7416a543cdf7be5ddab2c08943d2e23cb96
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-research-2026-12-13.md
    sha256: 871e66d90add767b2eb1ae7d476f636700c9c8ba8c0f671e9e0541319c5ca410
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-sources-2026-12-13.json
    sha256: 450e9d6e4b7c4fbfeb514f13715213f4bbb9ed688da23baee46abaa3b564917b
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: research/fungal_sclerotium_formation-causal-sources-2026-12-14.json
    sha256: aaee6e7b85b0fad970730e845726ccf9bfa9c1c708f336cabdd112cdd6d06c1a
    role: context
  - path: research/ph_tropism-causal-sources-2026-12-15.json
    sha256: 4af9655c7f4794c2ec528d1c7dbb8fb8fcd4de75512a54b316c69c3d8509a1bc
    role: context
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/tailed_shaped-causal-sources-2026-12-17.json
    sha256: f267deedd5940d58bda942b1836a8b96888a047d738dd1f267b70ad264023092
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/branched_shaped-deep-research-falcon.md
    sha256: 54a36024522e01f7e19e671aff69ac3494e3d4ec0c50ebcb1e7fd9e84cd6f29d
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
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
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/crescent_shaped-deep-research-falcon.md
    sha256: 7be7b459661d321727d8000fa47f87dcba284695b3dff2a2c3a7fd757f884f1d
    role: context
  - path: research/traits/morphology/curved_shaped-deep-research-falcon.md
    sha256: f536ca9a5f284ddd173788dedbaae2a0afa6a2f25285797badf54dc617ccd26c
    role: context
  - path: research/traits/morphology/diplococcus_shaped-deep-research-falcon.md
    sha256: 3a779e39e0c81d6b7ff9c4dfcdfbc28efa829aa0e955450ed3e2db99a3eae8f0
    role: context
  - path: research/traits/morphology/disc_shaped-deep-research-falcon.md
    sha256: aed74fd4a52bab7789766ffa58dca7754674b43e56f84317eea5d32f284a7b8b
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
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/gram_negative-deep-research-falcon.md
    sha256: 9fb19e9d1299538218d2de9f3bc92c5469c20a84216b7798370d21336396227b
    role: context
  - path: research/traits/morphology/helical_shaped-deep-research-falcon.md
    sha256: 3f688e0def506cf3a98799f366800b0e41b6f8f3d9f5a6e50f05d8140f7896d8
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/mycelial_growth-deep-research-falcon.md
    sha256: 01c32a0215146cd24ec8a90f4591957d62c9a9f29a2c2d41aaa9e7d29042c932
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/rod_shaped-deep-research-falcon.md
    sha256: 446d4610556aaf1bea541f9d57d243666514e2b493ac4a5a5964101fed3c3790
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
  - path: research/traits/morphology/spiral_shaped-deep-research-falcon.md
    sha256: d11c01b60d18f4b4776ff7e6a35eebc775277b9da6c407ef289a031050a66122
    role: context
  - path: research/traits/morphology/spirochete_shaped-deep-research-falcon.md
    sha256: 77b2be9e88631d4d0a0dfa857b2aa0bbfebd92e21db45408813ee3d1a2a49176
    role: context
  - path: research/traits/morphology/spore_shaped-deep-research-falcon.md
    sha256: 86eb00d4c6011bc30d54e9ced9d75013d2d27fdb049bdea8b5ae621bab696f36
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/staphylococcus_arrangement-deep-research-falcon.md
    sha256: 83d2d64b73f406681ef309cc7f24f0c5e8de474d000eb598efd77df90c4e3731
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
    role: context
  - path: research/traits/morphology/tailed_shaped-deep-research-falcon.md
    sha256: 68f1a3f1b914adc5ff21404818ffe2ac40fb07c08b65fd1167911196af983818
    role: context
  - path: research/traits/morphology/tetrad_arrangement-deep-research-falcon.md
    sha256: d323c5c3b809407b58058e887119a8a47f4231f3ad0a7899effbab8032810004
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
    role: context
  - path: research/traits/morphology/vibrio_shaped-deep-research-falcon.md
    sha256: 0c3e0c0cb3a894dbfb60309623affde2f0742736ddc4e52190f0addf71b24d59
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
  - path: reviews/structured/20261104T232500Z-cycle10-stage5-remediated-records-review/review.yaml
    sha256: 2d6e1d9765a881cb78681230f83e9c59de0e669ccf7d700224f028201409795b
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_adhesive_column_trait.py
    sha256: c80ea2ef0d9c43c6e6d8c0466cd874c20f9beb2d4afa235fd69b4f6e1e547729
    role: context
  - path: scripts/add_adhesive_knob_trait.py
    sha256: c3db7e4c15b388943ee52ba5e532551a163013165a1e8c1b7cdf095cd8edc859
    role: context
  - path: scripts/add_adhesive_net_trait.py
    sha256: ad6bd9ab13449fb7adb74db66650278bbaf74c1110d69e6c066a2c88e279c63d
    role: context
  - path: scripts/add_coenobium_formation_trait.py
    sha256: f5a158fcc7be20ee0dca037427c5f34562715d789cbaaa9f3c276b95c2659f38
    role: context
  - path: scripts/add_false_branching_trait.py
    sha256: 12dd727917e410e92e21006506926a6b51560e9ef0711623e905626ac851b3e5
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
    role: context
  - path: scripts/add_fungal_conidiation_trait.py
    sha256: ff77e2db95478e2119db2b5f2602e981ed72d5fc7d5f6753102be0c2c34fc972
    role: context
  - path: scripts/add_fungal_hartig_net_formation_trait.py
    sha256: 836d708804e9bf18f8e91d6aede36c5b1f4d9b673b0f3e00092ca688e49214a9
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
    role: context
  - path: scripts/add_fungal_nematode_trap_formation_trait.py
    sha256: df8b984d5368094578dade6774595a8cf7c62583b2820dc9054fd91b5b4e0892
    role: context
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
    role: context
  - path: scripts/add_fungal_rhizomorph_formation_trait.py
    sha256: c3cb9a12507133e3cc2c43eec9bc3830f6ce6964a9a0dbf48b2f579522e969b9
    role: context
  - path: scripts/add_fungal_sclerotium_formation_trait.py
    sha256: 26d84dbf01ff3ea10c835aa6831441a6742097a1c8ea877d6e49b7e0dbeac7a9
    role: context
  - path: scripts/add_holdfast_trait.py
    sha256: 662a17a23260c18f77649d09a45582a433fb357795b906ca1ae205f9ac551de6
    role: context
  - path: scripts/add_hormogonium_formation_trait.py
    sha256: eb4081d388127fe1e048b60742f73b7d5ef495d335c849356d80af8e4c063956
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
    role: context
  - path: scripts/add_palmelloid_formation_trait.py
    sha256: 451f36e0648aa1f7d0a82010cba249b17479c370ad51d0f64f3da8d60b54b6bf
    role: context
  - path: scripts/add_pseudohyphal_growth_trait.py
    sha256: 17bc335a28e9a47687b096d29443b1d272717b0c3a9a51a5a641dee6934df26e
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
    role: context
  - path: scripts/add_sos_response_trait.py
    sha256: 75b01e4ad8065f723c9210652d85755145e45cb05f6f62bea449b5ecc0f5bbe2
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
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
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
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
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/migrate_uniprot_instance_groundings.py
    sha256: 07d2a5405cff5857239757e0a3791f411b1d25709a5760c1e49553eed066993d
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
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
  path: data/traits/morphology/filament_shaped.yaml
  target_id: METPO:1000674
  label: filament shaped
  ownership_note: Check sustained apical extension as one route to the filamentous
    outline in Streptomyces. Distinguish a hypha from a chain of cells and from a
    lateral branch.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000674
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The PLOS Genetics article with the cited suffix concerns histone H3 in
      Neurospora. The time series appears in PLOS Computational Biology. The earlier
      example concerned a multicellular trichome.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000674
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000674
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000674
  command: uv run --offline python .temp/causal-20261210/inspect_growthgeometry_final_v1.py
    growthgeometry v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000674
  command: uv run --offline python .temp/causal-20261210/verify_growthgeometry_products_v1.py
    growthgeometry v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 9 retained files and 17 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000674
  command: uv run --offline python .temp/causal-20261210/verify_growthgeometry_extension_sources_v1.py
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
  - METPO:1000674
  command: uv run --offline python .temp/causal-20261210/check_growthgeometry_candidates_v1.py
    tipgrowth check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q9S2X4, UniProtKB:Q9L2C3.
  target_ids:
  - METPO:1000674
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/tipthread-canary --out .temp/causal-20261210/tipthread-canary-uniprot.tsv
    --accession Q9S2X4 --accession Q9L2C3
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 5 unresolved, 8 verified in abstracts, 2 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000674
  command: just verify-snippets --record .temp/causal-20261210/tipthread-record-draft.yaml
    --out .temp/causal-20261210/tipthread-live-snippets.tsv --delay 22
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 6 verified in abstracts, 7 unresolved, 2 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000674
  command: just verify-snippets --record .temp/causal-20261210/tipthread-record-draft.yaml
    --out .temp/causal-20261210/tipthread-live-snippets-v2.tsv --delay 32
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 7 verified in abstracts, 4 unresolved, 4 absent from abstracts. The original
    time series and its figure caption distinguish growth at the original end from
    growth at the new tip. The paper listing the genome loci provides naming evidence
    outside the indexed abstract. The live abstract service returned timeouts and
    HTTP 503 across 3 attempts. The final check left 1 reference unresolved. The retained
    sources provide the evidence for the excerpts.
  target_ids:
  - METPO:1000674
  command: just verify-snippets --record .temp/causal-20261210/tipthread-record-draft.yaml
    --out .temp/causal-20261210/tipthread-live-snippets-v3.tsv --delay 42
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pcbi.1002423
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3297577.1/PMC3297577.1.xml
    — Article identifiers and materials
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: supports
  summary: The versioned article identifies the study of branch-site selection as
    PMID 22423220. Its strains include Streptomyces coelicolor A3(2) derivatives and
    a reporter strain.
  snapshot_sha256: af3124090bbc48506c8924044dd5115c4b16195bf4e248d03926ba77d850ceaf
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.2003.03660.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, localization
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: supports
  summary: The reporter was detected at tips and lateral branches. The protein signal
    lay at or close to sites of new apical wall.
  snapshot_sha256: 05504bf8ef5d51d38ded2b11619473f5555fdc8a954f7188c5a8a6b541058e12
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s41467-025-58093-x
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11920096.1/PMC11920096.1.xml
    — Gene designations in the article
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: supports
  summary: The article gives SCO2077 for divIVA and SCO5397 for scy. The nearby SCO5396
    refers to filP. The text also identifies the M145 background.
  snapshot_sha256: 6d51b5794d5adf84d1d3b035a7df6c135662ef935e140e9baf0f3ac0a9e6a59f
- evidence_id: source-4
  kind: database
  reference: source:uniprot:diviva-sco2077-a3-2-json
  locator: https://rest.uniprot.org/uniprotkb/search — Q9S2X4, version 111
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: context_only
  summary: The single entry identifies SCO2077 in taxon 100226, with the other name
    SC4A10.10c. The protein is annotated as Wag31. The ordered locus is listed without
    a gene symbol.
  snapshot_sha256: 2e0414dbc550bbbd6bfd18305c42a194e403f73530645414ad45ee4237733588
- evidence_id: source-5
  kind: database
  reference: source:interpro:ipr007793-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007793/ — Metadata
    and description
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: context_only
  summary: The entry classifies DivIVA as a family. Its description includes a Bacillus
    subtilis example.
  snapshot_sha256: f8d527e9eaf18c01f0cda51d6054cff78c400cef8096cb2698254f8d7ec1d8c2
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1073/pnas.1210657110
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, components
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: supports
  summary: The authors place Scy and DivIVA in an assembly at the growing end of a
    Streptomyces coelicolor filament.
  snapshot_sha256: 637704fe52f995de51f160056cbefa59cd647d232bcf8ac8effae5e399025c23
- evidence_id: source-7
  kind: authority
  reference: doi:10.1016/j.mib.2010.10.002
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, polar
    growth
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: supports
  summary: This review locates wall growth at the tip of the hypha. It discusses DivIVA
    in this context and distinguishes the bacterial system from fungal analogues.
  snapshot_sha256: 7974bc308d4f62ade81dd7c2f8f3f20ff4a04861629e7fc7777934d3713ceef2
- evidence_id: source-8
  kind: database
  reference: source:uniprot:sco5397-coelicolor-a3-2-json
  locator: https://rest.uniprot.org/uniprotkb/search — Unreviewed entry Q9L2C3
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: context_only
  summary: The entry identifies SCO5397 and lists the submitted protein name Large
    Ala/Glu-rich protein. It carries sequence version 1 and entry version 98.
  snapshot_sha256: 2ce7df213312b25468f34494001c8b8813324ad9b38a34c9e5e5dea2d420f6b7
- evidence_id: source-9
  kind: database
  reference: source:interpro:ipr048240-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR048240/ — InterPro
    name and description
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: context_only
  summary: The family includes Scy and related proteins from Streptomyces. The description
    expands the name Scy.
  snapshot_sha256: 83a879be1db95bc15ca327e5a5515c6559311dc9db88ada199ac6891c077f91b
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000674, METPO:1000666
  accessed_at: '2026-12-18T12:52:40.979080Z'
  support: supports
  summary: The METPO label, synonym and asserted parent establish the shape class.
    The record uses a curatorial definition grounded in the bacterial studies.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: form
  area: identity
  topic: The shape of an individual filament
  outcome: supported
  summary: The review describes extension at one pole of a Streptomyces cell. The
    primary studies identify the cell as a growing bacterial hypha. The shape is distinct
    from a chain of separate cells.
  target_ids:
  - METPO:1000674
  evidence_ids:
  - source-7
  - source-2
  - release-metpo
- assessment_id: polarity
  area: graph
  topic: From a polar assembly to a long filament
  outcome: supported
  summary: Scy and DivIVA belong to a polar assembly. Observations near sites of new
    wall connect DivIVA to the growing end. Figure 1 follows continued elongation
    of the original and new tips. The proposed molecular explanation of how Scy organizes
    the assembly remains open.
  target_ids:
  - METPO:1000674
  evidence_ids:
  - source-6
  - source-2
  - source-1
  - release-metpo
- assessment_id: loci
  area: grounding
  topic: Which proteins the examples identify
  outcome: supported
  summary: The gene list links divIVA to SCO2077 and scy to SCO5397. The unreviewed
    entries at those loci in taxon 100226 are Q9S2X4 and Q9L2C3. Their InterPro assignments
    are IPR007793 and IPR048240. The submitted names alone do not establish these
    roles.
  target_ids:
  - METPO:1000674
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-8
  - source-9
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 17 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 9 external files. External file counts are 9 locally imported
    with publication pending. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - METPO:1000674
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
- research/filament_shaped-causal-sources-2026-12-18.json
- research/filament_shaped-causal-research-2026-12-18.md
- history/records/filament_shaped/2026-12-18T125414Z-codex-b9a088.yaml
limitations:
- The imaging study follows a reporter in a derivative of Streptomyces coelicolor
  A3(2). The accessions describe native reference proteins.
- The authors propose that Scy sequesters DivIVA. The evidence for multiple polarity
  centers leaves that specific explanation open.
- Filament formation in other organisms can involve different processes.
tags:
- microbiology
- microbial-physiology
- filament_shaped
- primary-evidence
```
