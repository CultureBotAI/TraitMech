# Which root measurements support the arbuscule graph?

- Review: 20261227T215254Z-arbuscule-root-outcomes
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T21:44:39Z
- Finished UTC: 2026-12-27T21:52:54Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All three protein contributions have evidence for lower arbuscule abundance in both hosts under both water conditions. None of the frequency comparisons separated from the control. The graph now identifies the measured outcomes and the fungal example. The external runner phenotype remains a separate question.

## Scope And Provenance

Review the arbuscule record with all five nodes and four edges, the two canonical examples and the distinction between roots and external mycelium.

Selection: A shared citation with the record for external absorbing branches led to a check of the three root readouts. The earlier excerpts on the three protein edges ended before the measured values.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2246de7035e5038438f21df8e343bfcbb901409c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000664 | data/traits/morphology/fungal_arbuscule_formation.yaml | maintained | fungal arbuscule formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000664 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000664 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000664 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000664 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000664 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000664 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000664 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000664 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000664 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000664 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000664 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000664 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000664 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000664 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000664 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000664 | The exported discussion data is unchanged. |
| validate history | passed | True | traitmech:000664 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000664 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000664 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000664 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000664 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000664 | All 414 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000664 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000664 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000664 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000664 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000664 | The closed schema rejected missing subject, predicate and reference fields and an invalid scope value. The candidate passed protein coverage, connectivity, predicate, anchor and excerpt checks. |
| source check | passed | True | traitmech:000664 | Two XML readers located each of the five passages. A second transcription by protein agrees with the panel table for frequency, intensity and abundance in Figures 5, 6, S9 and S10. Both readings use the same images. |
| rendered | passed | True | traitmech:000664 | All four edges and their five excerpts match the graph and the displayed evidence rows. All three reference proteins match the added fungal species. The only change in the priority data is its example count. |
| taxonomy | passed | True | traitmech:000664 | The local database has the recorded file identity and ontology version. All 981 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000664 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000664 | All 107 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000664 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000664 | The example count changed in the arbuscule row. All actions stayed the same. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### What kind of branching does this graph cover?

identity: supported. Targets: traitmech:000664.

The outcome is a branched structure in a living plant cell. The study supports a root example within that broader phenotype. A separate organ outside the root cannot be inferred from the location of fungal transcripts.

### Which example supports the protein contributions?

grounding: supported. Targets: traitmech:000664.

The added Rhizophagus irregularis example uses the control images. It matches the fungal species of all three protein examples. The three sequence comparisons and the family assignment remain as assessed previously. The new check covered archive metadata.

### What supports the contribution of RiSte11 to arbuscule development or persistence?

graph: supported. Targets: traitmech:000664.

The Results report intensity of 32% and abundance of 15%. In S10G this group shares a letter with the control for intensity. These levels refer to Figure 5. In all four abundance panels the group lies below the control and has a different letter. Retain the contribution edge without placing this protein upstream of another.

### What supports the contribution of RiPbs2 to arbuscule development or persistence?

graph: supported. Targets: traitmech:000664.

The Results report intensity of 25% and abundance of 9%. Only this group separates from control for intensity in S10G. These levels refer to Figure 5. In all four abundance panels the group lies below the control and has a different letter. Retain the contribution edge without placing this protein upstream of another.

### What supports the contribution of RiHog1 to arbuscule development or persistence?

graph: supported. Targets: traitmech:000664.

The Results report intensity of 24% and abundance of 8%. The intensity group in S10G overlaps the control. These levels refer to Figure 5. In all four abundance panels the group lies below the control and has a different letter. Retain the contribution edge without placing this protein upstream of another.

### What does the final edge establish?

graph: supported. Targets: traitmech:000664.

Mature branched forms in the two sets of controls demonstrate the trait. Residual colonization and collapsed structures in the comparison groups rule out treating a reduction in abundance as proof of complete absence.

### Does the study identify the first branching event?

evidence: unknown. Targets: traitmech:000664.

The root endpoints leave the timing of the defect unresolved. They provide no measurement of successive forks, their timing or the diameters of branches on external runners.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_arbuscule_formation.yaml; Whole record, fungal_arbuscule_formation_hog1, five nodes and four edges | supports | Arbuscules form within living plant cells. The graph describes one symbiosis. The broader definition and the Entrophospora example still cover the liverwort observation. |
| previous | reviews/structured/20261214T212707Z-fungal-arbuscule-protein-contributions/review.yaml; Earlier review of the fungal proteins and the experimental context | context_only | The previous assessment verified the strain reference assignments and reported limitations of the host controls, onset evidence and interpretation of the proposed phosphorylation cascade. |
| taxonomy | NCBITaxon:588596; TaxId, ScientificName and Rank in NCBI Taxonomy | supports | The archived species record and the local ontology agree. The ontology links the DAOM 197198 strain to this species. Those names cannot authenticate the laboratory stock. |
| proteins | research/fungal_arbuscule_formation-causal-sources-2026-12-14.json; hog1candidates, UniProtKB A0ACH0H0F8, A0ACH0HG21 and A0ACH0HJJ9 | supports | The three entries match their recorded accessions, taxon, proteome, RefSeq links and versions. Each entry is unreviewed. The protein records remain unchanged. |
| controls | https://doi.org/10.1111/pbi.14006; Wang et al., fungal materials, Figures 5i and 6i and captions | supports | The authors name Rhizophagus irregularis DAOM197198 and identify mature arbuscules in both control groups. The example is restricted to these experimental symbioses. |
| readouts | https://doi.org/10.1111/pbi.14006; Results for Figures 5f–h and 6f–h | supports | Figure 5 reports mycorrhizal intensity followed by arbuscule abundance in each group. Figure 6 distinguishes lower intensity and abundance from the absence of a reported difference in colonization frequency. |
| images | https://doi.org/10.1111/pbi.14006; Figures 5 and 6, images g003 and g001, and supplemental Figures S9 and S10, PDF pp. 7–9 | supports | In every panel h the control carries a and the three other groups carry b. The four panels f put all groups together. S10G has a, ab, b and ab. Images show mature, collapsed and degenerating structures at harvest. |
| external | https://doi.org/10.1111/pbi.14006; Figure 2a–c and g, Results and legend | supports | RiSte11, RiPbs2 and RiHog1 were compared across spores, colonized roots and external mycelium. The RiMST2 time course uses roots. Neither measurement follows a cluster of branches on an external runner. |
| runner | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml; Definition and discussion of the RiMST2 measurement | context_only | A branched absorbing structure consists of repeated divisions into finer hyphae outside the root. The shared citation is in a discussion that explicitly limits the RiMST2 result to the root. |
| table | research/fungal_arbuscule_formation-compartments-sources-2026-12-27.json; Panel letters, source image identities and five edge passages | supports | Read each group against the control within its panel. The 12 comparisons share four controls and come from a single publication. |

## Limits And Additional Notes

- The 12 contrasts use the reported Tukey groupings and their plotted direction. No raw measurements, pooled statistical analysis or independent experimental replication were available in this comparison.
- The study cannot separate initial development from later collapse or exclude effects on general fungal growth and secondary host responses. The order of the proteins remains unresolved.
- The earlier assessments of the historical evidence, reference sequences, ontology matches and supplementary controls are retained. The present source check covered the selected Results, methods on fungal identity, Figures 2, 5, 6, S9 and S10, and archived taxonomy and protein metadata.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T215254Z-arbuscule-root-outcomes
kind: record
repository: CultureBotAI/TraitMech
title: Which root measurements support the arbuscule graph?
started_at: '2026-12-27T21:44:39Z'
finished_at: '2026-12-27T21:52:54Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked all five graph excerpts, read the source
    figures by panel and by protein, and compared the rendered evidence with the record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All three protein contributions have evidence for lower arbuscule abundance
  in both hosts under both water conditions. None of the frequency comparisons separated
  from the control. The graph now identifies the measured outcomes and the fungal
  example. The external runner phenotype remains a separate question.
scope:
  description: Review the arbuscule record with all five nodes and four edges, the
    two canonical examples and the distinction between roots and external mycelium.
  selection: A shared citation with the record for external absorbing branches led
    to a check of the three root readouts. The earlier excerpts on the three protein
    edges ended before the measured values.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000664
  exclusions:
  - target: Branched absorbing structure formation
    reason: This related record is used for comparison only. It has a separate developmental
      endpoint.
  - target: Experimental isolate sequencing and reanalysis of the original statistical
      tests
    reason: The archived study supplies the isolate designation and the panel summaries.
source:
  git_revision: 2246de7035e5038438f21df8e343bfcbb901409c
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 4e6bd652192e9723b228d78dfddc5b47a1d5b6d6f2db56e06fdd1e7c51268083
    role: context
  - path: app/dashboard/priority.json
    sha256: 12d8dc09f080fff3ec8820c9059932c3e5cc16a12663ca2598bff2a0bd80583d
    role: context
  - path: app/discussions/data.js
    sha256: ba0d0334a7544ea28ed08428b023722821e7da98c51a85f694de1710ebaa41b7
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 3294b43c2a0f4cd3caa56b447f8378d3c2ff237a7958fd0f2b75f2fa077b1115
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 2ca6f34fa89d26765f09149f3a5a5f80d5c56ccab95e52e6dc18ebd41e1acf79
    role: target
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 92280c2fd87257ab2385cf1304c185beeed587051e681c27069d7f266ebd1989
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/fungal_arbuscule_formation/2026-10-07T132515Z-codex-7af269.yaml
    sha256: d441f81886d2c4ee4df02df07b5fb7bec206dd422e0e7deb93b26cd4085d2757
    role: context
  - path: history/records/fungal_arbuscule_formation/2026-12-14T210911Z-codex-545b34.yaml
    sha256: ba62b55172dd3668df0ca003feeaa80fb16fe0618683ed74924a05e50e00e913
    role: context
  - path: history/records/fungal_arbuscule_formation/2026-12-27T214658Z-codex-8833e9.yaml
    sha256: 2754f76472b72ccf2cf5996b99e8e89698ed65825c70881aad4c8ec886ee65e1
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4a23c0d65486f00718b1b4a71a4c805d2ddcf816665148e8e0fedf1a98090647
    role: context
  - path: pages/category/ecology.html
    sha256: ecb914261e0e8c2b6824cc09019c726d9a7bf60a9026a524777a8e3dbe097064
    role: context
  - path: pages/category/environment.html
    sha256: 04267d17f393f993e203dd170e2d26a92a0918c1cfc3d9d91ec29c0fe5c79f99
    role: context
  - path: pages/category/genomics.html
    sha256: 75521266dbbe79e309bddbc0c3bbe9bdf1b9055d1967cf890c950476399206be
    role: context
  - path: pages/category/metabolism.html
    sha256: b76f2585387f8e96aea804b31af55cab7301803a61da4bb8f1ca3b613dc03e38
    role: context
  - path: pages/category/morphology.html
    sha256: 863e75be5e2db23be2f913ac3f62697b0b2718b5722777da5f0f1a848239ccc5
    role: context
  - path: pages/category/observation.html
    sha256: 3ad6627e13c42481aa4f068a27a0ed017e098d89288383fa43a9ab8c36ed8959
    role: context
  - path: pages/category/other.html
    sha256: e3a49f6c6786ba24f9439e24f6c74f9ba8a72d2ccbbaca413d74b275981f7b07
    role: context
  - path: pages/category/physiology.html
    sha256: c9441905e65361f544346cef5cb0b39b8bb14b31e2f8d9f558f0b61e17d8275a
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 72babacec591925058cb8ed908c5483271b4c724b9c63409e350cbd652093a51
    role: context
  - path: pages/category/upper.html
    sha256: 22a46da21d8efff856c8f7b03e9bf700262e5f02a02ce1299d7241f2a836f63e
    role: context
  - path: pages/data/traits.json
    sha256: b18010163917466e0f3140ccc7803e7e0d258a9bb5a2b3872cf0ce3be8f7f619
    role: context
  - path: pages/graph.html
    sha256: adc5e3c16f7b05e0ec092f24fb495cbf0021fcf73ebd2e90d16a002d2aac40f5
    role: context
  - path: pages/index.html
    sha256: 513fe13acf88645bfdba9f6fd9e58156c569d4e92217cfe8a263769eafa2527a
    role: context
  - path: pages/map.html
    sha256: 53da7ba281489f40fb919fb7137b6ca34ecce230b989acc7ff16bfe0433c9dcf
    role: context
  - path: pages/sequence-map.html
    sha256: 4e352cc421541c968280b990a9bedf665d6ecf2f46777dc94dbea02f0dcaea72
    role: context
  - path: pages/traits/morphology/fungal_arbuscule_formation.html
    sha256: cbf60284fe310328a0d9dbea1b1ed77ef632ec1074fc628a89dda8a7a5732449
    role: context
  - path: pages/umap.html
    sha256: a81e6be917d7367efba05003bb8818e5acafaeb3d6e882b76d0da87392c7f478
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ff6830849e93fccd213907a8f1cfa9e6b52d7ff05aba99514d8cfcb621458b7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 79eff9b23f1602853bcf3fb7b340143075f8093b4dda360d8a391fd34c345fc5
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad01b9c16dff62117ca64df24f556e1b0eda1fd6dab12b1256a9df0c8c5b1910
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1046b30fb137de954acaf898f58eb3e0042c15cbdbeeaaa0aad08ae42b73749c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/fungal_arbuscule_formation-causal-research-2026-12-14.md
    sha256: bce6e4ba96286cecc1edf60879b7ed7864b0ef27499574288050092f3d4c3c78
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
    role: context
  - path: research/fungal_arbuscule_formation-compartments-research-2026-12-27.md
    sha256: 946c513505d3f3dc20a83195daca930940a2b761560b919fb71ad676014a7983
    role: context
  - path: research/fungal_arbuscule_formation-compartments-sources-2026-12-27.json
    sha256: 53d068ee52ac115b205c3a44594bd5295a16993be977b02cf71410fd232194c6
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-research-2026-12-27.md
    sha256: 7cdba71254f167f8e067a9324f6b9226bbc16c5af4a6ceb05875a831e35b00a3
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
    sha256: fd3d358cbb759bce9f2eb7f1b413cf900a7177f74b3fa54313b016400795e076
    role: context
  - path: reviews/structured/20261214T212707Z-fungal-arbuscule-protein-contributions/review.md
    sha256: 22ef359dac5b25bd6a5ad0b5dfdab1adc78f8cc3b503546fd90ebad319aa642f
    role: context
  - path: reviews/structured/20261214T212707Z-fungal-arbuscule-protein-contributions/review.yaml
    sha256: 3da6f4b8d39a02799e489e68a2fca4c908fc5812f04b87e05359956a31e153eb
    role: context
  - path: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.md
    sha256: 6c4491e162429f0b54c32bacae8588402aa5a6ee9d0be8baf68a65037ff2fbef
    role: context
  - path: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.yaml
    sha256: e7c3936fb89f1f2dd3a0aa48b7619cad7ac99ce53eef3d20137063df22d95c20
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_fungal_arbuscule_formation_trait.py
    sha256: cf6b652d611c1326259ade640e3a729710d5cce22e6bdd7b59925f87dfce1098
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_fungal_arbuscule_formation_trait.py
    sha256: 4df5256d65ab590ab9c35520fc1fef4a9f1b8d7ad8b5a600173369cc75134de5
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
  target_id: traitmech:000664
  path: data/traits/morphology/fungal_arbuscule_formation.yaml
  label: fungal arbuscule formation
  ownership_note: Check the arbuscule graph against the root measurements and microscopy
    in the study shared with traitmech:000665. Distinguish the separate comparison
    of external mycelium from evidence of branch formation on runners.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000664
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The exported discussion data is unchanged.
  target_ids:
  - traitmech:000664
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000664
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
  - traitmech:000664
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
  - traitmech:000664
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000664
  command: just validate data/traits/morphology/fungal_arbuscule_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000664
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 414 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000664
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_arbuscule_formation_trait.py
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
  - traitmech:000664
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000664
  command: just validate-strict data/traits/morphology/fungal_arbuscule_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000664
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000664
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The closed schema rejected missing subject, predicate and reference fields
    and an invalid scope value. The candidate passed protein coverage, connectivity,
    predicate, anchor and excerpt checks.
  target_ids:
  - traitmech:000664
  command: Validate the proposed graph and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Two XML readers located each of the five passages. A second transcription
    by protein agrees with the panel table for frequency, intensity and abundance
    in Figures 5, 6, S9 and S10. Both readings use the same images.
  target_ids:
  - traitmech:000664
  command: Resolve the original image names from the article and check the five graph
    excerpts
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All four edges and their five excerpts match the graph and the displayed
    evidence rows. All three reference proteins match the added fungal species. The
    only change in the priority data is its example count.
  target_ids:
  - traitmech:000664
  command: Compare the rendered graph, coverage report, examples and dashboard to
    the source record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 981 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000664
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000664
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 107 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000664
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
  - traitmech:000664
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The example count changed in the arbuscule row. All actions stayed the
    same. The same two assertions failed on the preceding revision, which also recommended
    combining 20 pH and salinity records.
  target_ids:
  - traitmech:000664
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_arbuscule_formation.yaml
  locator: Whole record, fungal_arbuscule_formation_hog1, five nodes and four edges
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: Arbuscules form within living plant cells. The graph describes one symbiosis.
    The broader definition and the Entrophospora example still cover the liverwort
    observation.
  snapshot_sha256: 2ca6f34fa89d26765f09149f3a5a5f80d5c56ccab95e52e6dc18ebd41e1acf79
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261214T212707Z-fungal-arbuscule-protein-contributions/review.yaml
  locator: Earlier review of the fungal proteins and the experimental context
  accessed_at: '2026-12-27T21:52:54Z'
  support: context_only
  summary: The previous assessment verified the strain reference assignments and reported
    limitations of the host controls, onset evidence and interpretation of the proposed
    phosphorylation cascade.
  snapshot_sha256: 3da6f4b8d39a02799e489e68a2fca4c908fc5812f04b87e05359956a31e153eb
- evidence_id: taxonomy
  kind: database
  reference: NCBITaxon:588596
  locator: TaxId, ScientificName and Rank in NCBI Taxonomy
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: The archived species record and the local ontology agree. The ontology
    links the DAOM 197198 strain to this species. Those names cannot authenticate
    the laboratory stock.
  snapshot_sha256: de017a008ec5f5a10bbc19e59ee78d4943d9bb4a7813af93e7a42c218da389a8
- evidence_id: proteins
  kind: database
  reference: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
  locator: hog1candidates, UniProtKB A0ACH0H0F8, A0ACH0HG21 and A0ACH0HJJ9
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: The three entries match their recorded accessions, taxon, proteome, RefSeq
    links and versions. Each entry is unreviewed. The protein records remain unchanged.
  snapshot_sha256: 34eecec87534801c62a751f2e3e2d7e43a87aadb04f5d878a2477b78d5c73a8c
- evidence_id: controls
  kind: primary_source
  reference: https://doi.org/10.1111/pbi.14006
  locator: Wang et al., fungal materials, Figures 5i and 6i and captions
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: The authors name Rhizophagus irregularis DAOM197198 and identify mature
    arbuscules in both control groups. The example is restricted to these experimental
    symbioses.
  snapshot_sha256: 94042ffe4eaec84839caaeb16fd282b9deb6b566aa52800667170f40db977fa4
- evidence_id: readouts
  kind: primary_source
  reference: https://doi.org/10.1111/pbi.14006
  locator: Results for Figures 5f–h and 6f–h
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: Figure 5 reports mycorrhizal intensity followed by arbuscule abundance
    in each group. Figure 6 distinguishes lower intensity and abundance from the absence
    of a reported difference in colonization frequency.
  snapshot_sha256: 94042ffe4eaec84839caaeb16fd282b9deb6b566aa52800667170f40db977fa4
- evidence_id: images
  kind: primary_source
  reference: https://doi.org/10.1111/pbi.14006
  locator: Figures 5 and 6, images g003 and g001, and supplemental Figures S9 and
    S10, PDF pp. 7–9
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: In every panel h the control carries a and the three other groups carry
    b. The four panels f put all groups together. S10G has a, ab, b and ab. Images
    show mature, collapsed and degenerating structures at harvest.
  snapshot_sha256: e027952ee5cb5c17f2e5249ffcb4cd8c9d98c641640dc902028fe9c55ff5d51d
- evidence_id: external
  kind: primary_source
  reference: https://doi.org/10.1111/pbi.14006
  locator: Figure 2a–c and g, Results and legend
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: RiSte11, RiPbs2 and RiHog1 were compared across spores, colonized roots
    and external mycelium. The RiMST2 time course uses roots. Neither measurement
    follows a cluster of branches on an external runner.
  snapshot_sha256: 94042ffe4eaec84839caaeb16fd282b9deb6b566aa52800667170f40db977fa4
- evidence_id: runner
  kind: record_content
  reference: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  locator: Definition and discussion of the RiMST2 measurement
  accessed_at: '2026-12-27T21:52:54Z'
  support: context_only
  summary: A branched absorbing structure consists of repeated divisions into finer
    hyphae outside the root. The shared citation is in a discussion that explicitly
    limits the RiMST2 result to the root.
  snapshot_sha256: 92280c2fd87257ab2385cf1304c185beeed587051e681c27069d7f266ebd1989
- evidence_id: table
  kind: record_content
  reference: research/fungal_arbuscule_formation-compartments-sources-2026-12-27.json
  locator: Panel letters, source image identities and five edge passages
  accessed_at: '2026-12-27T21:52:54Z'
  support: supports
  summary: Read each group against the control within its panel. The 12 comparisons
    share four controls and come from a single publication.
  snapshot_sha256: 53d068ee52ac115b205c3a44594bd5295a16993be977b02cf71410fd232194c6
assessments:
- assessment_id: identity
  area: identity
  topic: What kind of branching does this graph cover?
  outcome: supported
  summary: The outcome is a branched structure in a living plant cell. The study supports
    a root example within that broader phenotype. A separate organ outside the root
    cannot be inferred from the location of fungal transcripts.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - record
  - external
  - runner
- assessment_id: taxon
  area: grounding
  topic: Which example supports the protein contributions?
  outcome: supported
  summary: The added Rhizophagus irregularis example uses the control images. It matches
    the fungal species of all three protein examples. The three sequence comparisons
    and the family assignment remain as assessed previously. The new check covered
    archive metadata.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - taxonomy
  - controls
  - proteins
  - previous
- assessment_id: riste11
  area: graph
  topic: What supports the contribution of RiSte11 to arbuscule development or persistence?
  outcome: supported
  summary: The Results report intensity of 32% and abundance of 15%. In S10G this
    group shares a letter with the control for intensity. These levels refer to Figure
    5. In all four abundance panels the group lies below the control and has a different
    letter. Retain the contribution edge without placing this protein upstream of
    another.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - readouts
  - images
  - table
  - proteins
- assessment_id: ripbs2
  area: graph
  topic: What supports the contribution of RiPbs2 to arbuscule development or persistence?
  outcome: supported
  summary: The Results report intensity of 25% and abundance of 9%. Only this group
    separates from control for intensity in S10G. These levels refer to Figure 5.
    In all four abundance panels the group lies below the control and has a different
    letter. Retain the contribution edge without placing this protein upstream of
    another.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - readouts
  - images
  - table
  - proteins
- assessment_id: rihog1
  area: graph
  topic: What supports the contribution of RiHog1 to arbuscule development or persistence?
  outcome: supported
  summary: The Results report intensity of 24% and abundance of 8%. The intensity
    group in S10G overlaps the control. These levels refer to Figure 5. In all four
    abundance panels the group lies below the control and has a different letter.
    Retain the contribution edge without placing this protein upstream of another.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - readouts
  - images
  - table
  - proteins
- assessment_id: phenotype
  area: graph
  topic: What does the final edge establish?
  outcome: supported
  summary: Mature branched forms in the two sets of controls demonstrate the trait.
    Residual colonization and collapsed structures in the comparison groups rule out
    treating a reduction in abundance as proof of complete absence.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - controls
  - images
  - record
- assessment_id: timing
  area: evidence
  topic: Does the study identify the first branching event?
  outcome: unknown
  summary: The root endpoints leave the timing of the defect unresolved. They provide
    no measurement of successive forks, their timing or the diameters of branches
    on external runners.
  target_ids:
  - traitmech:000664
  evidence_ids:
  - images
  - external
  - runner
findings: []
actions: []
links:
- research/fungal_arbuscule_formation-compartments-sources-2026-12-27.json
- research/fungal_arbuscule_formation-compartments-research-2026-12-27.md
- history/records/fungal_arbuscule_formation/2026-12-27T214658Z-codex-8833e9.yaml
- research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
- research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
- data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
- data/traits/upper/phenotype.yaml
- reviews/structured/20261214T212707Z-fungal-arbuscule-protein-contributions/review.yaml
- research/fungal_branched_absorbing_structure_formation-comparisons-research-2026-12-27.md
- research/fungal_arbuscule_formation-causal-research-2026-12-14.md
limitations:
- The 12 contrasts use the reported Tukey groupings and their plotted direction. No
  raw measurements, pooled statistical analysis or independent experimental replication
  were available in this comparison.
- The study cannot separate initial development from later collapse or exclude effects
  on general fungal growth and secondary host responses. The order of the proteins
  remains unresolved.
- The earlier assessments of the historical evidence, reference sequences, ontology
  matches and supplementary controls are retained. The present source check covered
  the selected Results, methods on fungal identity, Figures 2, 5, 6, S9 and S10, and
  archived taxonomy and protein metadata.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- arbuscule-development
```
