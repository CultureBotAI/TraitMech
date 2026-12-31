# Did the fungus stop forming auxiliary cells when their number fell?

- Review: 20261228T131310Z-reticulata-auxiliary-cell-counts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T12:58:10Z
- Finished UTC: 2026-12-28T13:13:10Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Declerck and colleagues followed Dentiscutata reticulata under the name Scutellospora reticulata. Spore production continued as the auxiliary cell count fell. The count leaves the rates of formation and disappearance unresolved.

## Scope And Provenance

Check the fungal species and whether the reported time course explains how auxiliary cells form.

Selection: The paper reports changes in cell number as well as regrowth of isolated cells. Only the latter had a separate evidence excerpt in the earlier record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 01f0266944f862eb17919e92c333033378bdd538.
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
| audit uniprot | passed | True | traitmech:000671 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000671 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000671 | The open question now includes the late decline in cell number and the overlapping period of spore production. |
| validate history | passed | True | traitmech:000671 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000671 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000671 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000671 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000671 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000671 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000671 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000671 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000671 | All 1002 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000671 | All 45 overlapping checks passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000671 | The writer accepted the change. Both examples resolved. Four negative checks detected a historical label, a missing taxon, an uncited excerpt and an invalid support value. |
| source check | passed | True | traitmech:000671 | The four passages come from one study. The first sentence identifies the fungus and the next two describe counts and timing. Regrowth concerns isolated cells. |
| rendered | passed | True | traitmech:000671 | The page and index preserve the evidence, its qualifications and the open question. Only the example count changed in the priority table. |
| taxonomy | passed | True | traitmech:000671 | All 1002 examples resolve. The 88 label warnings on other records are identical to those before the change. The Gigaspora margarita example is unchanged. |
| qc | passed | True | traitmech:000671 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000671 | All 127 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000671 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000671 | Both versions give the same 20 recommendations for pH and salinity traits. The new example leaves all scores and actions unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which species formed auxiliary cells?

identity: supported. Targets: traitmech:000671.

The name in the paper identifies Dentiscutata reticulata. The label and both synonyms point to one taxon. The other fungal example remains distinct.

### How many publications support the new passages?

evidence: supported. Targets: traitmech:000671.

The note on regrowth and the new passages about timing and development refer to a single publication. The abstract gives no isolate accession.

### Did formation cease?

evidence: supported. Targets: traitmech:000671.

New cells could still appear while more cells disappear. A count at two times cannot distinguish that case from complete cessation.

### Which event coincided with a critical amount of fungal biomass?

scope: supported. Targets: traitmech:000671.

The authors refer to the start of spore production. They give no corresponding threshold for an auxiliary cell to appear.

### Did a decline supply resources to spores?

evidence: supported. Targets: traitmech:000671.

The temporal overlap supports the question. The abstract does not trace a transfer or show the fate of an individual cell.

### What initiates a local swelling?

graph: concern. Targets: traitmech:000671.

Hyphal regrowth follows formation. A change in the number of cells and an image of a formed cell cannot identify a physical cause of the first swelling or implicate a specific protein.

## Findings

### onset: The cause of the initial swelling remains unresolved

major / open / confirmed; issue key: fungal-auxiliary-cell-function.

The late decrease in cell numbers does not identify how many cells formed. Neither the counts nor regrowth after isolation explain the first local swelling.

## Recommended Actions And Acceptance Checks

### check-onset

Review primary evidence that follows the formation of an auxiliary cell and identifies the cause of local expansion.

- Verify the identity of the structure and organism at the start of swelling.
- Check whether the evidence links a physical change or an identified protein to formation at the same site.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_auxiliary_cell_formation.yaml; Canonical examples, evidence and the question about formation | supports | The record now distinguishes two fungal species and separates the appearance of auxiliary cells from hyphal regrowth after isolation. |
| prior | reviews/structured/20261227T095721Z-gigaspora-vacuole-evidence/review.yaml; Location of vacuoles in Gigaspora margarita | context_only | The earlier assessment compared sections of formed cells. It left the timing of swelling open. |
| identification | DOI:10.1017/S0953756203008761; Declerck et al. (2004), PMID 15035509, abstract, sentence 1 | supports | The authors followed the development of auxiliary cells in Scutellospora reticulata. The transformation concerned the carrot roots. |
| decline | DOI:10.1017/S0953756203008761; Abstract, sentence 2 | supports | The authors report a late decline in auxiliary cell numbers. They do not give the rate at which new cells appeared. |
| spores | DOI:10.1017/S0953756203008761; Abstract, sentence 3 | supports | The authors associate fungal biomass with the start of spore production. They observed further spore production during the decline in auxiliary cell number. |
| regrowth | DOI:10.1017/S0953756203008761; Abstract, sentence 4 | supports | Isolated auxiliary cells grew hyphae without colonizing roots in the assays described. This observation concerns cells that already existed. |
| interpretation | DOI:10.1017/S0953756203008761; Abstract, sentence 6 | context_only | The authors propose that spores draw resources from mycelium inside the roots and from auxiliary cells. The abstract gives no direct trace of this transfer. |
| name | research/fungal_auxiliary_cell_formation-reticulata-sources-2026-12-28.json; Taxonomy snapshot of 12 July 2026, NCBITaxon:307259, label and related synonyms | supports | The label is Dentiscutata reticulata. NCBI Taxonomy lists Scutellospora reticulata and Gigaspora reticulata as synonyms of that species. Gigaspora margarita has a separate identifier. |
| scope | research/fungal_auxiliary_cell_formation-reticulata-research-2026-12-28.md; Count example and limits of the source | supports | The two numerical examples illustrate the same net decrease under different rates of appearance. The authors did not report these illustrative numbers. |

## Limits And Additional Notes

- Only the abstract was available for this assessment. It gives no strain accession or trajectories of individual cells.
- Counts do not separate new appearances from disappearances. The proposed redistribution of resources would concern spore production. The cause of local swelling remains open.
- The local search covered 7,447 objects and included ignored source files. It missed material unavailable locally, oversized items, unsupported formats and images without searchable text.
- Two optional priority tests failed on the revised and preceding corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T131310Z-reticulata-auxiliary-cell-counts
kind: record
repository: CultureBotAI/TraitMech
title: Did the fungus stop forming auxiliary cells when their number fell?
started_at: '2026-12-28T12:58:10Z'
finished_at: '2026-12-28T13:13:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the scientific abstract, the names in
    NCBI Taxonomy and the updated record and page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Declerck and colleagues followed Dentiscutata reticulata under the name Scutellospora
  reticulata. Spore production continued as the auxiliary cell count fell. The count
  leaves the rates of formation and disappearance unresolved.
scope:
  description: Check the fungal species and whether the reported time course explains
    how auxiliary cells form.
  selection: The paper reports changes in cell number as well as regrowth of isolated
    cells. Only the latter had a separate evidence excerpt in the earlier record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000671
  exclusions:
  - target: Identity of the isolate and individual cell trajectories
    reason: The available abstract reports neither an accession nor the fates of individual
      cells.
source:
  git_revision: 01f0266944f862eb17919e92c333033378bdd538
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 4912206cc4c6431000249457260525a6076fde171d48ea4d13418f51c209b901
    role: context
  - path: app/dashboard/priority.json
    sha256: 8d6fb006dcad5deed1693df69bae192ed6506ae887f55e98a90161a8962dc845
    role: context
  - path: app/discussions/data.js
    sha256: aedf0e97d5f1452de9cfa7f81fd7b79be7f499840af285ffcfaf1a323b1917c7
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
    sha256: 5a82f3437321ab46c9b3a6c3f75f66e9a9576b8dd556a1e0735437092a126897
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 2ca6f34fa89d26765f09149f3a5a5f80d5c56ccab95e52e6dc18ebd41e1acf79
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: 71b6973b0af0b1b81e59204dd17b9fbbffc57d605ab20f85e668c8e43c619f7b
    role: target
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 9fbfb2253ae5806081854e9b38995f1b9e9a8f7d02c5cd01cbe62cd49ea106b0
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
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-28T130342Z-codex-22a8c0.yaml
    sha256: 2b0274bcdc294ef5f6d28c699e009989ef808e249831b8ff0dd7911f6ab50bce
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
    sha256: 1d699cbf52b4808f6cf69f9dfbdf4a8fc5606cafa8552a582c5c251512728a60
    role: context
  - path: pages/category/ecology.html
    sha256: 6e91e022ac51d3cfe97d518b4df69d7bfcf42d0fe16c8a7fc3ac44a23d662f65
    role: context
  - path: pages/category/environment.html
    sha256: 82d06a93a6f6e0600ebee26e29728b0dc8d167484c670f342343979765cf1b66
    role: context
  - path: pages/category/genomics.html
    sha256: 4e7e78cb22d9d8b895429dd5d6121c1651596bbd829c2f8d73e048eef8043abe
    role: context
  - path: pages/category/metabolism.html
    sha256: 4a05ce251174902e2f2b4990054042f0536e0dfb78ac9bc30b5ec0cf34f9b2bd
    role: context
  - path: pages/category/morphology.html
    sha256: 6ea53df01a62aa7c4de49ab59859bae6c0e7702f952e428a95c81ab74394701a
    role: context
  - path: pages/category/observation.html
    sha256: 7f707302cd630d957d098ac9373970c1c36c274ecdc10ec1723de66a4050be94
    role: context
  - path: pages/category/other.html
    sha256: 910928bfb1b48388c30afb80684a6cd7420ad57be48975e035d91fb4f03c78e0
    role: context
  - path: pages/category/physiology.html
    sha256: 4ea40fd4b44019a8033813244a9e91f417ac28708c13456e66b72e9d865f3fd6
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e002b66c3e65cfa32fcd5858a19c0a3a74f4933af303011d5472c81767a516b7
    role: context
  - path: pages/category/upper.html
    sha256: 35ff5334b96aaadbe4e0a6a56c87b0794ba4bf40b2ef0b4867d692fd0b505e75
    role: context
  - path: pages/data/traits.json
    sha256: 1e2b4996d49daa922bb37c695e8ab4d7020a01179f6bdb6d004068b53a6200db
    role: context
  - path: pages/graph.html
    sha256: 9ab20251d30e3fbf4ccbbc1a677a59ea1ab0f9c65cb3f8779c734f5ec4dba032
    role: context
  - path: pages/index.html
    sha256: 72d3c5d9632bc568ea06598466db7d8da46c0b0c18fb85cc3f1e1e7227a6e5f5
    role: context
  - path: pages/map.html
    sha256: eadc1ac92bbab08b8fead545625f1e4d39bf79adcde07448d29a7b8e8ecde3ce
    role: context
  - path: pages/sequence-map.html
    sha256: 2b9d98e5b2a2f5aced195534158b188716b6f0cdeef9724076fed8781b9d8729
    role: context
  - path: pages/traits/morphology/fungal_auxiliary_cell_formation.html
    sha256: bbca1d477d0f8a1fa991b3c37ea2599f4cc3fac83ff8143a12bf401c6f7ae6cd
    role: context
  - path: pages/umap.html
    sha256: 9522dce2f174f6c66cbce8aa4b29f1ca13510fae3a36817f4ef9f0f6e7cebc17
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: de7bb457785234c49641a43e64b5ba33717d6e2fc28bad3f0ab2f3f9e698bba4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d49cba59643e3eebfad15673212fcb6f2a995706f32a077bf77323b54fbf8cd6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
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
  - path: research/fungal_auxiliary_cell_formation-reticulata-research-2026-12-28.md
    sha256: 449672f58116094056b4ddb1c1469f774558292990c183b78587456ca323fa9c
    role: context
  - path: research/fungal_auxiliary_cell_formation-reticulata-sources-2026-12-28.json
    sha256: 9cded2c5a5b485da1d1f8fdb7be40cb15af6c7a261064a830bb4a1a836b56707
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
  - path: reviews/structured/20261227T095721Z-gigaspora-vacuole-evidence/review.md
    sha256: d1608852ce686e5c972166c85f9557f89a0f2f833f47896317ac5c49392040b3
    role: context
  - path: reviews/structured/20261227T095721Z-gigaspora-vacuole-evidence/review.yaml
    sha256: 6a4e59a136a9e7b35cc86173bbc700aec1c1748127a2716eaa9f0642f49af492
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
  target_id: traitmech:000671
  path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  label: fungal auxiliary cell formation
  ownership_note: Check the historical species names and which observations address
    the formation or disappearance of auxiliary cells, including whether the counts
    identify what causes the cells to swell.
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: The open question now includes the late decline in cell number and the
    overlapping period of spore production.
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
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000671
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_auxiliary_cell_formation_trait.py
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
  summary: All 1002 examples passed structural checks. Taxon resolution was checked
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
  summary: All 45 overlapping checks passed for discussion anchors and data, curation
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
  summary: The writer accepted the change. Both examples resolved. Four negative checks
    detected a historical label, a missing taxon, an uncited excerpt and an invalid
    support value.
  target_ids:
  - traitmech:000671
  command: Run the guarded writer and inspect evidence and anchors
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The four passages come from one study. The first sentence identifies the
    fungus and the next two describe counts and timing. Regrowth concerns isolated
    cells.
  target_ids:
  - traitmech:000671
  command: Check three new excerpts and the existing regrowth excerpt in the MED abstract
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page and index preserve the evidence, its qualifications and the open
    question. Only the example count changed in the priority table.
  target_ids:
  - traitmech:000671
  command: Compare the record and discussion with their rendered versions
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1002 examples resolve. The 88 label warnings on other records are identical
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
  summary: All 127 recorded inputs match the local source commit.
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
    The new example leaves all scores and actions unchanged. The two assertions failed
    on the same lines for both revisions.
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
  locator: Canonical examples, evidence and the question about formation
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: The record now distinguishes two fungal species and separates the appearance
    of auxiliary cells from hyphal regrowth after isolation.
  snapshot_sha256: 71b6973b0af0b1b81e59204dd17b9fbbffc57d605ab20f85e668c8e43c619f7b
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T095721Z-gigaspora-vacuole-evidence/review.yaml
  locator: Location of vacuoles in Gigaspora margarita
  accessed_at: '2026-12-28T13:13:10Z'
  support: context_only
  summary: The earlier assessment compared sections of formed cells. It left the timing
    of swelling open.
  snapshot_sha256: 6a4e59a136a9e7b35cc86173bbc700aec1c1748127a2716eaa9f0642f49af492
- evidence_id: identification
  kind: primary_source
  reference: DOI:10.1017/S0953756203008761
  locator: Declerck et al. (2004), PMID 15035509, abstract, sentence 1
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: The authors followed the development of auxiliary cells in Scutellospora
    reticulata. The transformation concerned the carrot roots.
  snapshot_sha256: 9b420b26f0c88c362a92d3fd0ef37e6b068dbcc5a3825290582db02ff86111cc
- evidence_id: decline
  kind: primary_source
  reference: DOI:10.1017/S0953756203008761
  locator: Abstract, sentence 2
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: The authors report a late decline in auxiliary cell numbers. They do not
    give the rate at which new cells appeared.
  snapshot_sha256: 9b420b26f0c88c362a92d3fd0ef37e6b068dbcc5a3825290582db02ff86111cc
- evidence_id: spores
  kind: primary_source
  reference: DOI:10.1017/S0953756203008761
  locator: Abstract, sentence 3
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: The authors associate fungal biomass with the start of spore production.
    They observed further spore production during the decline in auxiliary cell number.
  snapshot_sha256: 9b420b26f0c88c362a92d3fd0ef37e6b068dbcc5a3825290582db02ff86111cc
- evidence_id: regrowth
  kind: primary_source
  reference: DOI:10.1017/S0953756203008761
  locator: Abstract, sentence 4
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: Isolated auxiliary cells grew hyphae without colonizing roots in the assays
    described. This observation concerns cells that already existed.
  snapshot_sha256: 9b420b26f0c88c362a92d3fd0ef37e6b068dbcc5a3825290582db02ff86111cc
- evidence_id: interpretation
  kind: primary_source
  reference: DOI:10.1017/S0953756203008761
  locator: Abstract, sentence 6
  accessed_at: '2026-12-28T13:13:10Z'
  support: context_only
  summary: The authors propose that spores draw resources from mycelium inside the
    roots and from auxiliary cells. The abstract gives no direct trace of this transfer.
  snapshot_sha256: 9b420b26f0c88c362a92d3fd0ef37e6b068dbcc5a3825290582db02ff86111cc
- evidence_id: name
  kind: record_content
  reference: research/fungal_auxiliary_cell_formation-reticulata-sources-2026-12-28.json
  locator: Taxonomy snapshot of 12 July 2026, NCBITaxon:307259, label and related
    synonyms
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: The label is Dentiscutata reticulata. NCBI Taxonomy lists Scutellospora
    reticulata and Gigaspora reticulata as synonyms of that species. Gigaspora margarita
    has a separate identifier.
  snapshot_sha256: 9cded2c5a5b485da1d1f8fdb7be40cb15af6c7a261064a830bb4a1a836b56707
- evidence_id: scope
  kind: record_content
  reference: research/fungal_auxiliary_cell_formation-reticulata-research-2026-12-28.md
  locator: Count example and limits of the source
  accessed_at: '2026-12-28T13:13:10Z'
  support: supports
  summary: The two numerical examples illustrate the same net decrease under different
    rates of appearance. The authors did not report these illustrative numbers.
  snapshot_sha256: 449672f58116094056b4ddb1c1469f774558292990c183b78587456ca323fa9c
assessments:
- assessment_id: organism
  area: identity
  topic: Which species formed auxiliary cells?
  outcome: supported
  summary: The name in the paper identifies Dentiscutata reticulata. The label and
    both synonyms point to one taxon. The other fungal example remains distinct.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - identification
  - name
  - record
- assessment_id: source
  area: evidence
  topic: How many publications support the new passages?
  outcome: supported
  summary: The note on regrowth and the new passages about timing and development
    refer to a single publication. The abstract gives no isolate accession.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - identification
  - decline
  - regrowth
- assessment_id: balance
  area: evidence
  topic: Did formation cease?
  outcome: supported
  summary: New cells could still appear while more cells disappear. A count at two
    times cannot distinguish that case from complete cessation.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - decline
  - scope
- assessment_id: timing
  area: scope
  topic: Which event coincided with a critical amount of fungal biomass?
  outcome: supported
  summary: The authors refer to the start of spore production. They give no corresponding
    threshold for an auxiliary cell to appear.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - spores
  - identification
- assessment_id: transfer
  area: evidence
  topic: Did a decline supply resources to spores?
  outcome: supported
  summary: The temporal overlap supports the question. The abstract does not trace
    a transfer or show the fate of an individual cell.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - decline
  - spores
  - interpretation
- assessment_id: onset
  area: graph
  topic: What initiates a local swelling?
  outcome: concern
  summary: Hyphal regrowth follows formation. A change in the number of cells and
    an image of a formed cell cannot identify a physical cause of the first swelling
    or implicate a specific protein.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - regrowth
  - decline
  - prior
  - record
findings:
- finding_id: onset
  issue_key: fungal-auxiliary-cell-function
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of the initial swelling remains unresolved
  description: The late decrease in cell numbers does not identify how many cells
    formed. Neither the counts nor regrowth after isolation explain the first local
    swelling.
  target_ids:
  - traitmech:000671
  field_paths:
  - causal_graphs
  - discussions#fungal-auxiliary-cell-function
  evidence_ids:
  - record
  - decline
  - regrowth
  - scope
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
- research/fungal_auxiliary_cell_formation-reticulata-sources-2026-12-28.json
- research/fungal_auxiliary_cell_formation-reticulata-research-2026-12-28.md
- history/records/fungal_auxiliary_cell_formation/2026-12-28T130342Z-codex-22a8c0.yaml
- reviews/structured/20261227T095721Z-gigaspora-vacuole-evidence/review.yaml
- research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
- research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
limitations:
- Only the abstract was available for this assessment. It gives no strain accession
  or trajectories of individual cells.
- Counts do not separate new appearances from disappearances. The proposed redistribution
  of resources would concern spore production. The cause of local swelling remains
  open.
- The local search covered 7,447 objects and included ignored source files. It missed
  material unavailable locally, oversized items, unsupported formats and images without
  searchable text.
- Two optional priority tests failed on the revised and preceding corpus.
tags:
- microbiology
- morphology
- mycorrhiza
```
