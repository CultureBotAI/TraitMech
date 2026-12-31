# Can vacuole observations explain swelling in a fungal auxiliary cell?

- Review: 20261227T095721Z-gigaspora-vacuole-evidence
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T09:46:29Z
- Finished UTC: 2026-12-27T09:57:21Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The two microscopy accounts describe different views of auxiliary cells. Neither provides a change in vacuole volume through time. The table gives numbers of germ tubes. The onset of local swelling remains unexplained.

## Scope And Provenance

Check whether the reported vacuole abundance and staining support a physical explanation of auxiliary cell formation.

Selection: The electron and fluorescence accounts use different descriptions of vacuole abundance. The table and captions identify which structures were compared.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e67ff8834825eb0594b6e568ee8a7816725cc9f0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000671 | data/traits/morphology/fungal_auxiliary_cell_formation.yaml | maintained | fungal auxiliary cell formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000671 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000671 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000671 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000671 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000671 | The existing discussion includes four source passages about the microscopy and the populations counted. |
| validate history | passed | True | traitmech:000671 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000671 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000671 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000671 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000671 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000671 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000671 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000671 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000671 | All 968 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000671 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000671 | The writer accepted the change. No new graph or canonical example was asserted. The previous question remains open. |
| source check | passed | True | traitmech:000671 | Figure 3a shows a section through an auxiliary cell. Figure 6i shows several profiles. The counts of 40 and 31 in Table 1 refer to germ tubes. |
| rendered | passed | True | traitmech:000671 | The page and index preserve the evidence, its qualifications and the open question. All priority rows are unchanged. |
| taxonomy | passed | True | traitmech:000671 | All 968 examples resolve. The 91 label warnings on other records are identical to those before the change. The Gigaspora margarita example is unchanged. |
| qc | passed | True | traitmech:000671 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000671 | All 118 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000671 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000671 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows and their scores are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which fungal structure was observed?

identity: supported. Targets: traitmech:000671.

The authors place the auxiliary cells on germ tubes of Gigaspora margarita MAFF520054. They separately describe a branch in a living germ tube.

### Why distinguish the two views?

evidence: supported. Targets: traitmech:000671.

One view is a section through part of one cell. The fluorescence field includes several cells. The two qualitative descriptions have no common denominator per cell.

### What do the numbers 40 and 31 count?

evidence: supported. Targets: traitmech:000671.

The table classifies germ tubes according to nuclear morphology. It gives no estimate of vacuole abundance in auxiliary cells.

### Does a bright region identify the cause of swelling?

evidence: supported. Targets: traitmech:000671.

The microscopy identifies the location of a signal. Its limited specificity and the absence of a developmental sequence prevent an inference that a change in polyphosphate content initiates swelling.

### Does a longer runner explain the first local swelling?

scope: supported. Targets: traitmech:000671.

The runner observation comes from another isolate. Neither runner length nor the distribution of vacuoles in a formed cell gives the rate at which auxiliary cells appear.

### Does vacuole enlargement precede local wall expansion?

graph: concern. Targets: traitmech:000671.

The available sections do not measure a change in vacuole volume at one site as a swelling develops. Even a per-cell count would leave size and timing open. The evidence supports the phenotype but leaves the mechanism unresolved.

## Findings

### onset: The cause of the initial swelling remains unresolved

major / open / confirmed; issue key: fungal-auxiliary-cell-function.

The images show existing auxiliary cells. They cannot establish whether changes in the vacuoles precede expansion of the wall or identify a molecular driver.

## Recommended Actions And Acceptance Checks

### check-onset

Review primary evidence that follows the formation of an auxiliary cell and identifies the cause of local expansion.

- Verify the identity of the structure and organism at the start of swelling.
- Check whether the evidence links a physical change or an identified protein to formation at the same site.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_auxiliary_cell_formation.yaml; Auxiliary cell evidence and open question about swelling | supports | The record distinguishes the presence of vacuoles in a formed cell from an observation of the first local change in volume. |
| prior | reviews/structured/20261226T123755Z-gigaspora-runners/review.yaml; Runner length and presence of auxiliary cells | context_only | The previous comparison left the onset of swelling unresolved. Runner length alone cannot establish how many swellings formed. |
| section | DOI:10.1111/j.1469-8137.2007.02345.x; Kuga et al., Results on page 193 and Figure 3a on page 194 | supports | In their comparison with germ tubes the authors describe few vacuoles. The electron micrograph shows lipid bodies and vacuoles in a section through one auxiliary cell. |
| field | DOI:10.1111/j.1469-8137.2007.02345.x; Kuga et al., pages 196–197, Figure 6i and its caption | supports | Several auxiliary cell profiles appear together. The authors describe many yellow fluorescent vacuoles in the stained sections. They give no count per auxiliary cell. |
| dye | DOI:10.1111/j.1469-8137.2007.02345.x; Kuga et al., pages 194 and 199, fluorescence and interpretation | context_only | The authors acknowledge limited specificity of the yellow signal. They compare it with other observations of polyphosphate in germ tubes. These comparisons provide no change in volume over time. |
| counts | DOI:10.1111/j.1469-8137.2007.02345.x; Kuga et al., Table 1 on page 196 and Results on pages 196–197 | supports | The authors excluded germ tube profiles without nuclei. Of the remaining tubes, 40 were classified as intact and 31 as degraded. The percentages describe the distribution of six staining patterns within each group. |
| branch | DOI:10.1111/j.1469-8137.2007.02345.x; Kuga et al., Figure 7b and caption on page 198 | context_only | The labelled region belongs to the wall near a branch in a living germ tube. The caption does not identify a developing auxiliary cell. |
| identity | DOI:10.1111/j.1469-8137.2007.02345.x; Kuga et al., Fungal materials and Results | supports | The authors identify the isolate as Gigaspora margarita MAFF520054. They describe auxiliary cells on germ tubes. |
| inventory | research/fungal_auxiliary_cell_formation-swelling-sources-2026-12-27.json; Article digest, six passages and review limits | supports | The figures and the table are parts of one study. The inventory links each passage to its page and the archived PDF. |

## Limits And Additional Notes

- The study describes vacuoles by two microscopy methods. It gives no common count per auxiliary cell and no measurement of the change in vacuole volume during formation.
- The fluorescence signal can come from substances other than polyphosphate. Its distribution alone cannot establish a role in wall expansion.
- The study shows formed auxiliary cells of Gigaspora margarita MAFF520054. The origin of local swelling and the timing of any change in vacuole volume remain open.
- The local text search matched 40 units among 8,857. Missing catalog objects, large items, unsupported formats and material requiring optical character recognition were outside the search.
- Two optional priority tests failed on the revised and preceding corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T095721Z-gigaspora-vacuole-evidence
kind: record
repository: CultureBotAI/TraitMech
title: Can vacuole observations explain swelling in a fungal auxiliary cell?
started_at: '2026-12-27T09:46:29Z'
finished_at: '2026-12-27T09:57:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the article text, three original figure
    panels, Table 1 and the updated record and page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The two microscopy accounts describe different views of auxiliary cells.
  Neither provides a change in vacuole volume through time. The table gives numbers
  of germ tubes. The onset of local swelling remains unexplained.
scope:
  description: Check whether the reported vacuole abundance and staining support a
    physical explanation of auxiliary cell formation.
  selection: The electron and fluorescence accounts use different descriptions of
    vacuole abundance. The table and captions identify which structures were compared.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000671
  exclusions:
  - target: Molecular identity and effects on other fungal structures
    reason: The observations concern the morphology of existing auxiliary cells and
      germ tubes in the named isolate.
source:
  git_revision: e67ff8834825eb0594b6e568ee8a7816725cc9f0
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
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
  - path: README.md
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: d8398491a249241b5938bf205edb01cb609f57e30af77a6d881b17b86b646b96
    role: context
  - path: app/discussions/data.js
    sha256: c9299f3c0c96b5a7d8ea283e42dc0dd8920faeb45786c770bd567ac5b39cc4da
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: ba2c742982bc1fce49c17b110167abcd7b384888e93efcf154ecf4340eb0b07b
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 4057ca5a930476ebe1cfa3761294dba69072a603b77f3443d83bdba612b77c6c
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: e8b21e8933ef5c09cdad899e2773b9496b73f5619b5e846d0cacc212aebcfc2c
    role: target
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 833a7eac6240c9faba291382d2881eab3da965625199443f8656925963c39702
    role: context
  - path: data/traits/morphology/fungal_internal_mycorrhizal_vesicle_formation.yaml
    sha256: 59a79492d77b66c6afa12d376bdc5501e78ae16e89cd99f0daef9d8638addc54
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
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
  - path: history/records/fungal_auxiliary_cell_formation/2026-10-08T020855Z-codex-db1fc7.yaml
    sha256: f4b8b54f311407e965409b9c2ba4b4751585dff9f6b0f1a36dc3dcce57d841a1
    role: context
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-26T085450Z-codex-381c14.yaml
    sha256: b16ceacdfdec56da802bb922fcc39add0fdf40b4eac254163fd4224b59c30811
    role: context
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-26T123122Z-codex-6a07c5.yaml
    sha256: 4afa75233682e992019f8422213c7bbc7e07d3e4bfb3220003227d9cac581f48
    role: context
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-27T095103Z-codex-cf4280.yaml
    sha256: 3f32211d0f4e6406100fea5306ce65454a9dcf4f6dcf45b040e067a2af9d55e7
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: acfa1403029342d9c91723a81e6d3fe44da16d4fe3e4ec91aed989fee02eb373
    role: context
  - path: pages/category/ecology.html
    sha256: 769cfb02a2fcf36aa3027f697045aab807da36f429dbea298bea4f23f83443c7
    role: context
  - path: pages/category/environment.html
    sha256: 8b08f73184af0aa2617f5dd79a37ca061f512fa421d896084451d50269e9e8c1
    role: context
  - path: pages/category/genomics.html
    sha256: bf01bd0ab4bfd77f3299ed19f6003f9158bd4bc22e10b8251b0206f3ecb31909
    role: context
  - path: pages/category/metabolism.html
    sha256: b3f42b030378c0523b8ef12031e95d3607a874d03e1747b41d8f22e59d63ba49
    role: context
  - path: pages/category/morphology.html
    sha256: b6aa8510ecef01dd685a5d2c447fbe9231a0cdf1ff2a0698ad9cb870a6effd15
    role: context
  - path: pages/category/observation.html
    sha256: ceb0c7dc05d70f1d7fc4bc692540dc06207b25c273d92ec4006a0947abbdab2f
    role: context
  - path: pages/category/other.html
    sha256: dea4e1d276dcee555725112c84e0b6534f269505c19852411b1630cc4f2cd115
    role: context
  - path: pages/category/physiology.html
    sha256: f7df5e0d17197e45542bb7a80316ee9937504e99bea5e17190d6666a894ff955
    role: context
  - path: pages/category/quantitative_property.html
    sha256: aa40856fd33c50d22c4644bdd063b6697f6b2449e7eddceb3bab1a46e6917e3d
    role: context
  - path: pages/category/upper.html
    sha256: a92743bb4f2180a58e06aeb929c2cf9917050afc4d321c9f6222ddfd832fd9fd
    role: context
  - path: pages/data/traits.json
    sha256: 33d7660bfc68784494b568639df5818e74e4fa137d56ce72aedd8baae377d851
    role: context
  - path: pages/graph.html
    sha256: 07e849ab3c6cad19790a3162551427ba152da50ffe6b27cffb3f6784241b6e90
    role: context
  - path: pages/index.html
    sha256: 29db35e3aa3014bf97d033834d4d9d80439f9f04dd2df9ba1b794c4f25175608
    role: context
  - path: pages/map.html
    sha256: 5f360284b9494d77ea1701e843859e4e8cea3df5d5e8d3a7251de88998fac312
    role: context
  - path: pages/sequence-map.html
    sha256: f3491920252bcd421f2fdd0083a2845b258af4b92f586e9bb161f46ecc8a7590
    role: context
  - path: pages/traits/morphology/fungal_auxiliary_cell_formation.html
    sha256: 70159c244a639bcf4301d0126d2d525bd01a175771f1b09945f23dc87c20faad
    role: context
  - path: pages/umap.html
    sha256: 6ba6f769d7a96b6786474aa013d9e7a4ca949f8258dc4cdafc7c346cb74f8a8d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a977abed18256b96da701bc155bf99a0e2c6d451a4c0170b03d8b299de9f0407
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6b32014fdabe23f8f69c6bbeca18acb69942a6d4ed6628ac45c63495416f539
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2bd8df5ecc99a4dd35f57d82118cffdd0c66d1a8ce0a1cbdf96401c4c99f75e2
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-research-2026-12-26.md
    sha256: 56f055702693316ffb28911f2f27c1873e78898f17248571b814181965f356b1
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
    sha256: 5cfcb30c473c0870819f7ca2a55dd9bb24e14195186620957eaeb96fceae5882
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.json
    sha256: 01d19af9ecc6a8e41e3bc3c4a4b1087a37e7d71b751aaea8bc5ad653b96baf96
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.md
    sha256: 36ee3bae7c728666ff69fc1c2726be5d915d1f854272636f31ef333934aa1c6e
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
    sha256: a35073fb2c35baf3d5de85ee862b47e9cfde457f66e427e65078e5efd98557ae
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
    sha256: 49229cc143d659002289c062c9f78ebdc786de37f1390de2083e807574100e96
    role: context
  - path: research/fungal_auxiliary_cell_formation-swelling-research-2026-12-27.md
    sha256: 77b61dbf2677edf73b918058050ca08ce1922c97d912a7796ab97302c2e26c1d
    role: context
  - path: research/fungal_auxiliary_cell_formation-swelling-sources-2026-12-27.json
    sha256: d5d0b253e5a79fa2af8a5d4bade3d0a11d2a2933bb06a22ea9acc095ceef031e
    role: context
  - path: reviews/structured/20261226T090102Z-gigaspora-auxiliary-cell-sections/review.md
    sha256: 4ad04d9ac8e7cd5c40a589027b9467ada17251dfcc3f460de50672d81e918b03
    role: context
  - path: reviews/structured/20261226T090102Z-gigaspora-auxiliary-cell-sections/review.yaml
    sha256: 6d53987c781c52f01cc6d8bba975d9c2cdb2c5df3b3e8443ffc3705e68fa844d
    role: context
  - path: reviews/structured/20261226T123755Z-gigaspora-runners/review.md
    sha256: 889f86262e7f14b144945f5e1ed1caa981473d05d9237f2296e6151488607142
    role: context
  - path: reviews/structured/20261226T123755Z-gigaspora-runners/review.yaml
    sha256: d4ae5eb17ff43d54256a4a4358d947ae9d4bcb5f8e9263150268ed76d35575ea
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_auxiliary_cell_formation_trait.py
    sha256: 798ef4ece0d4cfbe2372e86cb6c3eeced6f5c4aa098f8fb1ce6e8f281bb41e63
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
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
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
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
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_fungal_auxiliary_cell_formation_trait.py
    sha256: ca326b50681b140555207571cc41564aac01e0859760a3c7da82b1c2c79e3078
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
  target_id: traitmech:000671
  path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  label: fungal auxiliary cell formation
  ownership_note: Check for observations of the first swellings that produce auxiliary
    cells in arbuscular mycorrhizal fungi. Separate their formation from subsequent
    growth and runner length.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000671
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The existing discussion includes four source passages about the microscopy
    and the populations counted.
  target_ids:
  - traitmech:000671
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000671
  command: just validate data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000671
  command: just validate-strict data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 968 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The writer accepted the change. No new graph or canonical example was asserted.
    The previous question remains open.
  target_ids:
  - traitmech:000671
  command: Run the guarded writer and inspect evidence and anchors
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Figure 3a shows a section through an auxiliary cell. Figure 6i shows several
    profiles. The counts of 40 and 31 in Table 1 refer to germ tubes.
  target_ids:
  - traitmech:000671
  command: Check the original figures, table and six passages in the research article
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page and index preserve the evidence, its qualifications and the open
    question. All priority rows are unchanged.
  target_ids:
  - traitmech:000671
  command: Compare the record and discussion with their rendered versions
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 968 examples resolve. The 91 label warnings on other records are identical
    to those before the change. The Gigaspora margarita example is unchanged.
  target_ids:
  - traitmech:000671
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000671
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 118 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows and their scores are unchanged. The two assertions failed on
    the same lines for both revisions.
  target_ids:
  - traitmech:000671
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  locator: Auxiliary cell evidence and open question about swelling
  accessed_at: '2026-12-27T09:57:21Z'
  support: supports
  summary: The record distinguishes the presence of vacuoles in a formed cell from
    an observation of the first local change in volume.
  snapshot_sha256: e8b21e8933ef5c09cdad899e2773b9496b73f5619b5e846d0cacc212aebcfc2c
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T123755Z-gigaspora-runners/review.yaml
  locator: Runner length and presence of auxiliary cells
  accessed_at: '2026-12-27T09:57:21Z'
  support: context_only
  summary: The previous comparison left the onset of swelling unresolved. Runner length
    alone cannot establish how many swellings formed.
  snapshot_sha256: d4ae5eb17ff43d54256a4a4358d947ae9d4bcb5f8e9263150268ed76d35575ea
- evidence_id: section
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., Results on page 193 and Figure 3a on page 194
  accessed_at: '2026-12-27T09:57:21Z'
  support: supports
  summary: In their comparison with germ tubes the authors describe few vacuoles.
    The electron micrograph shows lipid bodies and vacuoles in a section through one
    auxiliary cell.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: field
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., pages 196–197, Figure 6i and its caption
  accessed_at: '2026-12-27T09:57:21Z'
  support: supports
  summary: Several auxiliary cell profiles appear together. The authors describe many
    yellow fluorescent vacuoles in the stained sections. They give no count per auxiliary
    cell.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: dye
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., pages 194 and 199, fluorescence and interpretation
  accessed_at: '2026-12-27T09:57:21Z'
  support: context_only
  summary: The authors acknowledge limited specificity of the yellow signal. They
    compare it with other observations of polyphosphate in germ tubes. These comparisons
    provide no change in volume over time.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., Table 1 on page 196 and Results on pages 196–197
  accessed_at: '2026-12-27T09:57:21Z'
  support: supports
  summary: The authors excluded germ tube profiles without nuclei. Of the remaining
    tubes, 40 were classified as intact and 31 as degraded. The percentages describe
    the distribution of six staining patterns within each group.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: branch
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., Figure 7b and caption on page 198
  accessed_at: '2026-12-27T09:57:21Z'
  support: context_only
  summary: The labelled region belongs to the wall near a branch in a living germ
    tube. The caption does not identify a developing auxiliary cell.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: identity
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.2007.02345.x
  locator: Kuga et al., Fungal materials and Results
  accessed_at: '2026-12-27T09:57:21Z'
  support: supports
  summary: The authors identify the isolate as Gigaspora margarita MAFF520054. They
    describe auxiliary cells on germ tubes.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
- evidence_id: inventory
  kind: record_content
  reference: research/fungal_auxiliary_cell_formation-swelling-sources-2026-12-27.json
  locator: Article digest, six passages and review limits
  accessed_at: '2026-12-27T09:57:21Z'
  support: supports
  summary: The figures and the table are parts of one study. The inventory links each
    passage to its page and the archived PDF.
  snapshot_sha256: d5d0b253e5a79fa2af8a5d4bade3d0a11d2a2933bb06a22ea9acc095ceef031e
assessments:
- assessment_id: organism
  area: identity
  topic: Which fungal structure was observed?
  outcome: supported
  summary: The authors place the auxiliary cells on germ tubes of Gigaspora margarita
    MAFF520054. They separately describe a branch in a living germ tube.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - identity
  - section
  - branch
- assessment_id: field-size
  area: evidence
  topic: Why distinguish the two views?
  outcome: supported
  summary: One view is a section through part of one cell. The fluorescence field
    includes several cells. The two qualitative descriptions have no common denominator
    per cell.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - section
  - field
- assessment_id: table
  area: evidence
  topic: What do the numbers 40 and 31 count?
  outcome: supported
  summary: The table classifies germ tubes according to nuclear morphology. It gives
    no estimate of vacuole abundance in auxiliary cells.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - counts
  - field
- assessment_id: chemistry
  area: evidence
  topic: Does a bright region identify the cause of swelling?
  outcome: supported
  summary: The microscopy identifies the location of a signal. Its limited specificity
    and the absence of a developmental sequence prevent an inference that a change
    in polyphosphate content initiates swelling.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - dye
  - field
  - branch
- assessment_id: limits
  area: scope
  topic: Does a longer runner explain the first local swelling?
  outcome: supported
  summary: The runner observation comes from another isolate. Neither runner length
    nor the distribution of vacuoles in a formed cell gives the rate at which auxiliary
    cells appear.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - prior
  - record
  - identity
- assessment_id: onset
  area: graph
  topic: Does vacuole enlargement precede local wall expansion?
  outcome: concern
  summary: The available sections do not measure a change in vacuole volume at one
    site as a swelling develops. Even a per-cell count would leave size and timing
    open. The evidence supports the phenotype but leaves the mechanism unresolved.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - record
  - section
  - field
  - counts
findings:
- finding_id: onset
  issue_key: fungal-auxiliary-cell-function
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of the initial swelling remains unresolved
  description: The images show existing auxiliary cells. They cannot establish whether
    changes in the vacuoles precede expansion of the wall or identify a molecular
    driver.
  target_ids:
  - traitmech:000671
  field_paths:
  - causal_graphs
  - discussions#fungal-auxiliary-cell-function
  evidence_ids:
  - record
  - section
  - field
  - counts
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-onset
  description: Review primary evidence that follows the formation of an auxiliary
    cell and identifies the cause of local expansion.
  finding_ids:
  - onset
  target_ids:
  - traitmech:000671
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the identity of the structure and organism at the start of swelling.
  - Check whether the evidence links a physical change or an identified protein to
    formation at the same site.
links:
- research/fungal_auxiliary_cell_formation-swelling-sources-2026-12-27.json
- research/fungal_auxiliary_cell_formation-swelling-research-2026-12-27.md
- history/records/fungal_auxiliary_cell_formation/2026-12-27T095103Z-codex-cf4280.yaml
- reviews/structured/20261226T123755Z-gigaspora-runners/review.yaml
- research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
- research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
limitations:
- The study describes vacuoles by two microscopy methods. It gives no common count
  per auxiliary cell and no measurement of the change in vacuole volume during formation.
- The fluorescence signal can come from substances other than polyphosphate. Its distribution
  alone cannot establish a role in wall expansion.
- The study shows formed auxiliary cells of Gigaspora margarita MAFF520054. The origin
  of local swelling and the timing of any change in vacuole volume remain open.
- The local text search matched 40 units among 8,857. Missing catalog objects, large
  items, unsupported formats and material requiring optical character recognition
  were outside the search.
- Two optional priority tests failed on the revised and preceding corpus.
tags:
- microbiology
- morphology
- mycorrhiza
```
