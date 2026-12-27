# What does HD100 microscopy establish about flagellar withdrawal?

- Review: 20261227T081359Z-filament-withdrawal-hd100
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T07:59:17Z
- Finished UTC: 2026-12-27T08:13:59Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

HD100 is a supported example of a transient state in which the bacterial filament extends into its own cell’s periplasm. Independent tables verify strain identity. The microscopy leaves the cause and frequency of withdrawal open.

## Scope And Provenance

Review the HD100 designation, the compartment visible in the images and their implications for a causal graph.

Selection: This graphless record had an open question about whether HD100 qualified as a strain example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d8a342835da359a1720ca86b2fb3d49c67389619.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000735 | data/traits/physiology/bacterial_flagellar_filament_internalization.yaml | maintained | bacterial flagellar filament internalization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000735 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000735 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000735 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000735 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000735 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000735 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000735 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000735 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000735 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000735 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000735 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000735 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000735 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000735 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000735 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000735 | The index updated the provenance question and its five evidence references. |
| validate history | passed | True | traitmech:000735 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000735 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000735 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000735 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000735 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000735 | All 399 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000735 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000735 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000735 | All 967 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000735 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000735 | The reloaded document matched the candidate. Snippet, graph, predicate and discussion checks found no new issues. |
| source check | passed | True | traitmech:000735 | All five passages match the archived sources. The two strain tables and the abstract establish the designations. The Kaplan paper and its supplement establish the compartment. |
| rendered | passed | True | traitmech:000735 | One record, one discussion and one priority row changed. The page shows the strain, qualification and source excerpts. No graph count changed. |
| taxonomy | passed | True | traitmech:000735 | All 967 examples resolve. The 91 label warnings on other records are identical to those before the change. Both the strain identifier and the HD100 label match. |
| qc | passed | True | traitmech:000735 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000735 | All 123 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000735 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000735 | Both versions give the same 20 recommendations for pH and salinity traits. Only the HD100 row changed. Its priority fell from 58 to 28 after the strain example was added. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Whose periplasm contains the filament?

identity: supported. Targets: traitmech:000735.

The reconstructed views locate the filament within the envelope of the HD100 cell that bears it. Entry into the adjoining cell is a separate event.

### Which strain is the appropriate example?

grounding: supported. Targets: traitmech:000735.

The microscopy methods name HD100. Independent strain tables identify HD100 as the type strain. NCBI places it under Bdellovibrio bacteriovorus, and three archived database entries agree on its strain identifier.

### How far does the collection designation establish provenance?

provenance: supported. Targets: traitmech:000735.

The indexed abstract explicitly pairs HD100 with DSM 50701. The older derivative lists both designations. The pinned taxonomy treats the DSM designation as a related name. The source of the imaged stock remains open.

### Does the example require complete withdrawal?

scope: supported. Targets: traitmech:000735.

External filament can remain visible alongside an internalized segment. The record admits partial withdrawal. The late image combines slices at different depths, and the segmentation views come from one volume.

### Can these observations estimate prevalence or speed?

evidence: unknown. Targets: traitmech:000735.

Table S2 counts features in three morphological categories with no population denominator. Rotated views of frozen cells cannot measure speed. The main scale bar in Figure 3 differs from the caption.

### What drives inward movement?

graph: unknown. Targets: traitmech:000735.

The structural evidence establishes the compartment. The strain identifiers and downstream turnover measurements leave the physical or molecular cause of inward movement open.

## Findings

### cause: The force or molecular action driving filament withdrawal remains unresolved

major / open / confirmed; issue key: filament-withdrawal-driver.

The HD100 images show external and internal portions of the filament in frozen cells. The strain designation supplies no evidence about the driver. Later breakdown cannot establish the cause of inward motion.

## Recommended Actions And Acceptance Checks

### check-cause

Revisit the graph when a primary report connects a defined cause to inward movement of the assembled filament.

- Verify the strain, condition and movement into the periplasm of the cell bearing the filament.
- Distinguish direct evidence for a driver from static location or subsequent degradation. Apply the graph evidence checks appropriate to the documented cause.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/bacterial_flagellar_filament_internalization.yaml; Definition, HD100 example and open discussions | supports | The defining event is withdrawal of part of the assembled filament into the periplasm of the cell that bears it. The example identifies HD100 and the state in which the authors observed it. |
| prior | reviews/structured/20261215T190734Z-bacterial-flagellar-withdrawal-mechanism-gap/review.yaml; Prior mechanistic assessment | context_only | The previous review separated the location of the filament from possible inward forces and subsequent turnover. It left strain provenance open. |
| kaplan2023efetch | DOI:10.1038/s41564-023-01401-2; PMC11061892.1, Methods on cryo-ET and Results on attachment, Figure 3 caption | partial | The authors name HD100 and place internalized filament in its periplasm. |
| kaplanfig3 | DOI:10.1038/s41564-023-01401-2; Kaplan et al. 2023, Figure 3a and b | partial | A section and a segmentation show the same cell. The main scale bar differs from the XML caption. |
| kaplansupp | DOI:10.1038/s41564-023-01401-2; Kaplan et al. 2023, Figures S20 and S21, printed pp. 30–33, Table S2, p. 66 | partial | Multiple views locate the filament within the envelope. The table counts features by morphological stage. |
| lerner2012supp | DOI:10.1371/journal.ppat.1002524; DOI:10.1371/journal.ppat.1002524, Text S1, Table S1, HD100 row, p. 2 of the converted PDF | partial | HD100 appears as the type strain in a row separate from its derivatives. |
| lai2025supp | DOI:10.1038/s42003-025-09010-x; DOI:10.1038/s42003-025-09010-x, Supplementary Table 3, p. 12 | partial | A superscript T marks HD100 and the description gives its type and wild-type status. |
| proteins264462 | source:perip:uniprot-hd100-three-locus-query; Organism fields of three archived UniProt entries | context_only | The organism identifiers agree with NCBITaxon:264462. This check assigns no protein to the event. |
| med | DOI:10.1007/s11745-011-3614-5; PMID:21984111, DOI:10.1007/s11745-011-3614-5, Europe PMC indexed abstract | partial | The authors give DSM 50701 alongside HD100. |
| lineage | source:github:thackmann-MicrobeDecoder-e20768a281cd49f159a59a180837e1a659aaaa96-lineage; Historical LPSN derivative, row with identifier 773988 | context_only | The archived species row lists HD 100 and DSM 50701 together. This provides historical context only. |
| taxonomy | NCBITaxon:264462; obo:ncbitaxon/2026-07-12/ncbitaxon.owl, strain name, parent and related name | supports | NCBI assigns the HD100 strain to species 959 and records the DSM designation as a related name. |
| local | Local publication catalog and archived sources; Filament withdrawal, strain names and cellular compartment | context_only | The search returned 59 text matches. Eight source files were checked for this assessment. Several describe the same experiment. |

## Limits And Additional Notes

- The strain tables support identity only. The source of the imaged stock remains unverified.
- The sections and segmentations show frozen specimens. They do not measure the force driving withdrawal, its frequency or its rate.
- The historical lineage file and cached organism labels carry no independent evidence of withdrawal.
- The search used local files with readable text. The linked post-publication review remains unread.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T081359Z-filament-withdrawal-hd100
kind: record
repository: CultureBotAI/TraitMech
title: What does HD100 microscopy establish about flagellar withdrawal?
started_at: '2026-12-27T07:59:17Z'
finished_at: '2026-12-27T08:13:59Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent edited the record and checked the archived strain
    tables, images, passages and rendered page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: HD100 is a supported example of a transient state in which the bacterial
  filament extends into its own cell’s periplasm. Independent tables verify strain
  identity. The microscopy leaves the cause and frequency of withdrawal open.
scope:
  description: Review the HD100 designation, the compartment visible in the images
    and their implications for a causal graph.
  selection: This graphless record had an open question about whether HD100 qualified
    as a strain example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000735
  exclusions:
  - target: Raw tomography data and measurements of filament length
    reason: The review covers published reconstructions and captions. The main image
      and caption disagree on the scale bar.
source:
  git_revision: d8a342835da359a1720ca86b2fb3d49c67389619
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
  - path: app/dashboard/priority.json
    sha256: dd4b4abebd2a718a977379aeb6a2620a2ecc24a7cd0a9dd6a3ad380fee3de61f
    role: context
  - path: app/discussions/data.js
    sha256: 53664fda547965124c6fc810031a6d48330d2af37908bed738e978c4c1cca402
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
    sha256: 8e647b35082e6b995ab6991dde893c6bb9f5f9f6e76f90d9d4b617f8a1b0a3b5
    role: context
  - path: data/traits/ecology/periplasmic_bacterial_predation.yaml
    sha256: 5fe3785546b90170000b93f96f0c7216c79b8cbb1ecd14c1099f739d5c7c1f1d
    role: context
  - path: data/traits/ecology/predatory_bacterium.yaml
    sha256: d793b7b29a38ca061df35f2c3b85be03a150492b0871fa38a08594c53ddfc884
    role: context
  - path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    sha256: b791a9c4800987bb45df8a908dec4bb9e45f3ed8cdbb6f16a45ec0758c6cfddf
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/bacterial_flagellar_filament_internalization/2026-10-16T014354Z-codex-c19380.yaml
    sha256: e356af0edc7c46cddc64ff508d3c70e6fe943be3de55744ade4aa95f64fd6dc3
    role: context
  - path: history/records/bacterial_flagellar_filament_internalization/2026-12-15T182105Z-codex-e2387b.yaml
    sha256: 5b70d591228af8302f48b7a6653136c2abed8fd8a78fc9ffe414bcf88a8b58ed
    role: context
  - path: history/records/bacterial_flagellar_filament_internalization/2026-12-27T080541Z-codex-802a8e.yaml
    sha256: 3e320eb6706c32ee04a4d0a1eaf6e89d92187f927a73d93d61f854b4deadf8b4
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
    sha256: dbecaee1cd59ee5829707beab076dda53f267c546b78e0a460a9286e298df5ca
    role: context
  - path: pages/category/ecology.html
    sha256: 502c9668bfc644df9341e31bd8a8edb29c6ebfa66249f83321fcd9f80bdddbcb
    role: context
  - path: pages/category/environment.html
    sha256: b6ec6d97fdb8720575917bca4fbfb2fff462279146e959601de7aca2bbb55efa
    role: context
  - path: pages/category/genomics.html
    sha256: 8e12e348c1ac079ad73ef7979a47c1b6d5d804303bbb7b2eadf300a50d578cdc
    role: context
  - path: pages/category/metabolism.html
    sha256: a366426b1391e9a06258d6f0105e4083a2be6517fa7403e46aa945137f642a47
    role: context
  - path: pages/category/morphology.html
    sha256: 416b22390d18230c2121e4c4265e802d7bd9c2f86dac90f50825cb109692da9a
    role: context
  - path: pages/category/observation.html
    sha256: b5999028216400d9ff7af44aa9ec68f37c3cd00bb041fc53c570f6c708e4605b
    role: context
  - path: pages/category/other.html
    sha256: 4cf510ecf84804333a06efa91264c9342898938cbcbfeef4fe98cfe08bfc523b
    role: context
  - path: pages/category/physiology.html
    sha256: 0fa437c2505d2a26dac0d1f49b3332cf22de21f680e59ebfc5de28acb27a0c47
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 90fcf24a5f4881f628964f6f87c85462a8452a7f91c788c394b8ad5815970bdb
    role: context
  - path: pages/category/upper.html
    sha256: eb47396eaff35f1f655055edf4752a3bab26a9302574f2e4987a6ecd15c6dff2
    role: context
  - path: pages/data/traits.json
    sha256: 426b1e93b0549dce45035a92113db6665ce276de893e570224efa3ab9c9e95fd
    role: context
  - path: pages/graph.html
    sha256: 3ebc765f611c9ea82339d8ea178cf8a653610c0fbcc48b84b1e769748d85d6f5
    role: context
  - path: pages/index.html
    sha256: 3814829333a81fb999383c2d444a7ca6c03fe1c74aa36fc8ccf6d16a07182f02
    role: context
  - path: pages/map.html
    sha256: 2b6cecbd0f9681c7397b5212087b8f994108f5d0b922d45121749329b08ba592
    role: context
  - path: pages/sequence-map.html
    sha256: 824951cc59c27d217c30537e48625afc180733187000eaedba55a46841559e77
    role: context
  - path: pages/traits/physiology/bacterial_flagellar_filament_internalization.html
    sha256: ea3f79a6db6cc6530540d4093626323bfae83d89770cc85be725bac1397f6cc6
    role: context
  - path: pages/umap.html
    sha256: bed43f22bacbba2b55b92a0294612632ccf1d2d9cc5b515043f116c2f5eab16e
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9c0ec456170f5ffedd99d80fe67378f1531d3a84512fee2228e45e7a47787877
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e5d70ba198cd7dce35128b09d64f97243159cde3e34329623f5111b4ff311f7
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 14660b073be560eedfc82bec10a71e8e4bdbb09f97375adfc86c2bd7c3376b0a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: bd45eaa30a28125fe1b0e9876cdbcb128633ab37d71e0844ccd61bedef757e6a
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
  - path: research/bacterial_flagellar_filament_internalization-causal-research-2026-12-15.md
    sha256: 5478e107edd362b882e2bed44c58bd804dba954cb3495dbe92606418bcee3f36
    role: context
  - path: research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
    sha256: 180721fa36792a3b0bc0c7cd69a4ee09f3371a897a986a38634ed2cccddffdf9
    role: context
  - path: research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
    sha256: 08890c6659832b4ac2f9fa951487783c3382b8ce5504195356db89d6d1dc4893
    role: context
  - path: research/bacterial_flagellar_filament_internalization-identity-sources-2026-12-27.json
    sha256: 3a66a99be0631b78c2482320c9d0e2d6e6d580b4cb2147acda6d43d90aa358e2
    role: context
  - path: research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
    sha256: d848dbf291413795036cf1fc361bcaf10bf36d985fbeeb7df8a136f75df1743b
    role: context
  - path: research/traits/physiology/bacterial_flagellar_filament_internalization-source-verification.json
    sha256: 5ad954ddec31293e3c45a6d12eb8cdde21dae56d0351ccb36b2a17bb29665c8d
    role: context
  - path: reviews/structured/20261215T190734Z-bacterial-flagellar-withdrawal-mechanism-gap/review.md
    sha256: 3ce5560a1675fa952397d268ef80b131f44f5c2fb411115336d02151591cd0c6
    role: context
  - path: reviews/structured/20261215T190734Z-bacterial-flagellar-withdrawal-mechanism-gap/review.yaml
    sha256: c424f50932bc7ef344ea115659508f2cf869c5ef24cb6f70281b736bec3e4bb9
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_bacterial_flagellar_filament_internalization_trait.py
    sha256: 078e7adc11022800e35901390d73e45b42e425504bf6ce2bade5365eb72e0e58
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
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_bacterial_flagellar_filament_internalization_trait.py
    sha256: 8ff5514920f3b7b7f8b2bdc570de16cc31b9000133489ea37b226d8d7c7d9180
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
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  target_id: traitmech:000735
  path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  label: bacterial flagellar filament internalization
  ownership_note: Review the strain name and cellular compartment in the published
    microscopy of flagellar filament internalization. Determine whether a canonical
    example and causal interpretation are supported.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000735
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index updated the provenance question and its five evidence references.
  target_ids:
  - traitmech:000735
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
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
  - traitmech:000735
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000735
  command: just validate data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000735
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 399 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000735
  command: uv run --offline pytest -q --tb=short tests/test_add_bacterial_flagellar_filament_internalization_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000735
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000735
  command: just validate-strict data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 967 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The reloaded document matched the candidate. Snippet, graph, predicate
    and discussion checks found no new issues.
  target_ids:
  - traitmech:000735
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All five passages match the archived sources. The two strain tables and
    the abstract establish the designations. The Kaplan paper and its supplement establish
    the compartment.
  target_ids:
  - traitmech:000735
  command: Check strain tables, figure panels, counts and publication excerpts
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: One record, one discussion and one priority row changed. The page shows
    the strain, qualification and source excerpts. No graph count changed.
  target_ids:
  - traitmech:000735
  command: Compare the page, discussion index, priority table and exported traits
    to the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 967 examples resolve. The 91 label warnings on other records are identical
    to those before the change. Both the strain identifier and the HD100 label match.
  target_ids:
  - traitmech:000735
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000735
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 123 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000735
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
  - traitmech:000735
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the HD100 row changed. Its priority fell from 58 to 28 after the strain example
    was added. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000735
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  locator: Definition, HD100 example and open discussions
  accessed_at: '2026-12-27T08:13:59Z'
  support: supports
  summary: The defining event is withdrawal of part of the assembled filament into
    the periplasm of the cell that bears it. The example identifies HD100 and the
    state in which the authors observed it.
  snapshot_sha256: b791a9c4800987bb45df8a908dec4bb9e45f3ed8cdbb6f16a45ec0758c6cfddf
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261215T190734Z-bacterial-flagellar-withdrawal-mechanism-gap/review.yaml
  locator: Prior mechanistic assessment
  accessed_at: '2026-12-27T08:13:59Z'
  support: context_only
  summary: The previous review separated the location of the filament from possible
    inward forces and subsequent turnover. It left strain provenance open.
  snapshot_sha256: c424f50932bc7ef344ea115659508f2cf869c5ef24cb6f70281b736bec3e4bb9
- evidence_id: kaplan2023efetch
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: PMC11061892.1, Methods on cryo-ET and Results on attachment, Figure 3 caption
  accessed_at: '2026-12-27T08:13:59Z'
  support: partial
  summary: The authors name HD100 and place internalized filament in its periplasm.
  snapshot_sha256: 55647502b44500d195a015a8c97fa8812a7529c9b43e99afd2d26361f4e9ea7a
- evidence_id: kaplanfig3
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: Kaplan et al. 2023, Figure 3a and b
  accessed_at: '2026-12-27T08:13:59Z'
  support: partial
  summary: A section and a segmentation show the same cell. The main scale bar differs
    from the XML caption.
  snapshot_sha256: dde1fc29702528dce06260cf655cadf43627ff37bf3a2047c100ad15becfc4a4
- evidence_id: kaplansupp
  kind: primary_source
  reference: DOI:10.1038/s41564-023-01401-2
  locator: Kaplan et al. 2023, Figures S20 and S21, printed pp. 30–33, Table S2, p.
    66
  accessed_at: '2026-12-27T08:13:59Z'
  support: partial
  summary: Multiple views locate the filament within the envelope. The table counts
    features by morphological stage.
  snapshot_sha256: b3111bb29f9ca2b5cca99e9bdf42bdfcfd2ffa42c480ec14ea8afc6cdc19fe20
- evidence_id: lerner2012supp
  kind: primary_source
  reference: DOI:10.1371/journal.ppat.1002524
  locator: DOI:10.1371/journal.ppat.1002524, Text S1, Table S1, HD100 row, p. 2 of
    the converted PDF
  accessed_at: '2026-12-27T08:13:59Z'
  support: partial
  summary: HD100 appears as the type strain in a row separate from its derivatives.
  snapshot_sha256: 992814a4a5e267fb3e9bae9de1e73fd6bbf4c6e8efc1c6d860eb4d9f00480032
- evidence_id: lai2025supp
  kind: primary_source
  reference: DOI:10.1038/s42003-025-09010-x
  locator: DOI:10.1038/s42003-025-09010-x, Supplementary Table 3, p. 12
  accessed_at: '2026-12-27T08:13:59Z'
  support: partial
  summary: A superscript T marks HD100 and the description gives its type and wild-type
    status.
  snapshot_sha256: cc3b5ac9801001fd18f16fbe8507bcfb5e6e34a7dacfd2f78ae598af3be0e29d
- evidence_id: proteins264462
  kind: database
  reference: source:perip:uniprot-hd100-three-locus-query
  locator: Organism fields of three archived UniProt entries
  accessed_at: '2026-12-27T08:13:59Z'
  support: context_only
  summary: The organism identifiers agree with NCBITaxon:264462. This check assigns
    no protein to the event.
  snapshot_sha256: 385c7ef35a28fb8dc0b359c9fc7e3120f0d670214d948064680ecbba2176b5cc
- evidence_id: med
  kind: primary_source
  reference: DOI:10.1007/s11745-011-3614-5
  locator: PMID:21984111, DOI:10.1007/s11745-011-3614-5, Europe PMC indexed abstract
  accessed_at: '2026-12-27T08:13:59Z'
  support: partial
  summary: The authors give DSM 50701 alongside HD100.
  snapshot_sha256: 95601eb92be606a930cd81f32de7ae4dae6653dfa1fdaccd004e4bbcc363dc0b
- evidence_id: lineage
  kind: database
  reference: source:github:thackmann-MicrobeDecoder-e20768a281cd49f159a59a180837e1a659aaaa96-lineage
  locator: Historical LPSN derivative, row with identifier 773988
  accessed_at: '2026-12-27T08:13:59Z'
  support: context_only
  summary: The archived species row lists HD 100 and DSM 50701 together. This provides
    historical context only.
  snapshot_sha256: c49c72b33dc2bdadde5eaffbe2131590d2dbe497240d481ebd70330879a391da
- evidence_id: taxonomy
  kind: authority
  reference: NCBITaxon:264462
  locator: obo:ncbitaxon/2026-07-12/ncbitaxon.owl, strain name, parent and related
    name
  accessed_at: '2026-12-27T08:13:59Z'
  support: supports
  summary: NCBI assigns the HD100 strain to species 959 and records the DSM designation
    as a related name.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: local
  kind: search
  reference: Local publication catalog and archived sources
  locator: Filament withdrawal, strain names and cellular compartment
  accessed_at: '2026-12-27T08:13:59Z'
  support: context_only
  summary: The search returned 59 text matches. Eight source files were checked for
    this assessment. Several describe the same experiment.
  snapshot_sha256: 51ccc7676c536499436e40997f55a9d4d283168b570ea5218daf6f8dc07a1dc9
  search_scope: Screened 2,079 catalog rows and 8,856 text units in 6,269 objects.
    The screen could not read 234 objects and skipped 13 oversized files and five
    oversized members. Text layers only. Included hidden and ignored paths under sources
    and cached catalog objects by digest. Skipped acquisition metadata files, symlinks
    in the source archive, files above 48 MiB and members above 16 MiB. Selected ZIP
    text members only. No OCR, nested archives, raw sequence analysis or retrieval.
assessments:
- assessment_id: trait
  area: identity
  topic: Whose periplasm contains the filament?
  outcome: supported
  summary: The reconstructed views locate the filament within the envelope of the
    HD100 cell that bears it. Entry into the adjoining cell is a separate event.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - record
  - kaplan2023efetch
  - kaplanfig3
  - kaplansupp
- assessment_id: example
  area: grounding
  topic: Which strain is the appropriate example?
  outcome: supported
  summary: The microscopy methods name HD100. Independent strain tables identify HD100
    as the type strain. NCBI places it under Bdellovibrio bacteriovorus, and three
    archived database entries agree on its strain identifier.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - kaplan2023efetch
  - lai2025supp
  - lerner2012supp
  - taxonomy
  - proteins264462
- assessment_id: stock
  area: provenance
  topic: How far does the collection designation establish provenance?
  outcome: supported
  summary: The indexed abstract explicitly pairs HD100 with DSM 50701. The older derivative
    lists both designations. The pinned taxonomy treats the DSM designation as a related
    name. The source of the imaged stock remains open.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - med
  - lineage
  - taxonomy
- assessment_id: state
  area: scope
  topic: Does the example require complete withdrawal?
  outcome: supported
  summary: External filament can remain visible alongside an internalized segment.
    The record admits partial withdrawal. The late image combines slices at different
    depths, and the segmentation views come from one volume.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - record
  - kaplansupp
  - kaplanfig3
- assessment_id: frequency
  area: evidence
  topic: Can these observations estimate prevalence or speed?
  outcome: unknown
  summary: Table S2 counts features in three morphological categories with no population
    denominator. Rotated views of frozen cells cannot measure speed. The main scale
    bar in Figure 3 differs from the caption.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - kaplansupp
  - kaplan2023efetch
  - kaplanfig3
- assessment_id: gap
  area: graph
  topic: What drives inward movement?
  outcome: unknown
  summary: The structural evidence establishes the compartment. The strain identifiers
    and downstream turnover measurements leave the physical or molecular cause of
    inward movement open.
  target_ids:
  - traitmech:000735
  evidence_ids:
  - record
  - prior
  - kaplan2023efetch
  - kaplansupp
  - local
findings:
- finding_id: cause
  issue_key: filament-withdrawal-driver
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The force or molecular action driving filament withdrawal remains unresolved
  description: The HD100 images show external and internal portions of the filament
    in frozen cells. The strain designation supplies no evidence about the driver.
    Later breakdown cannot establish the cause of inward motion.
  target_ids:
  - traitmech:000735
  field_paths:
  - causal_graphs
  - discussions#bacterial-flagellar-internalization-mechanism
  evidence_ids:
  - record
  - prior
  - kaplan2023efetch
  - kaplansupp
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    role: authoritative trait record
actions:
- action_id: check-cause
  description: Revisit the graph when a primary report connects a defined cause to
    inward movement of the assembled filament.
  finding_ids:
  - cause
  target_ids:
  - traitmech:000735
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the strain, condition and movement into the periplasm of the cell bearing
    the filament.
  - Distinguish direct evidence for a driver from static location or subsequent degradation.
    Apply the graph evidence checks appropriate to the documented cause.
links:
- research/bacterial_flagellar_filament_internalization-identity-sources-2026-12-27.json
- research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
- history/records/bacterial_flagellar_filament_internalization/2026-12-27T080541Z-codex-802a8e.yaml
- research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
- research/periplasmic_bacterial_predation-causal-sources-2026-12-14.json
limitations:
- The strain tables support identity only. The source of the imaged stock remains
  unverified.
- The sections and segmentations show frozen specimens. They do not measure the force
  driving withdrawal, its frequency or its rate.
- The historical lineage file and cached organism labels carry no independent evidence
  of withdrawal.
- The search used local files with readable text. The linked post-publication review
  remains unread.
tags:
- microbiology
- physiology
- evidence
```
