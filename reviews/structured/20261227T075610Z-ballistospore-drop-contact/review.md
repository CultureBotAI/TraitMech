# What sets a mature ballistospore in motion?

- Review: 20261227T075610Z-ballistospore-drop-contact
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T07:45:51Z
- Finished UTC: 2026-12-27T07:56:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The expanding drop meets liquid on the spore. The decrease in surface free energy powers liquid motion that imparts momentum. The fungal images, yeast measurements and artificial models have distinct roles in that explanation. The energy spent on detachment remains uncertain.

## Scope And Provenance

Check all five edges and their eight excerpts, the physical driver and the taxon cited for the yeast measurements.

Selection: The earlier two-edge graph linked coalescence to momentum without explaining the contact geometry or the source of energy.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d927e0433c5efe4aa6e07d6e874a9984b7e0dcc9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000661 | data/traits/physiology/ballistospore_discharge.yaml | maintained | ballistospore discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000661 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000661 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000661 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000661 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000661 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000661 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000661 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000661 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000661 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000661 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000661 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000661 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000661 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000661 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000661 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000661 | The discussion index stayed identical to the prior revision. |
| validate history | passed | True | traitmech:000661 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000661 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000661 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000661 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000661 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000661 | All 410 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000661 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000661 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000661 | All 966 examples passed structural checks. Live taxon resolution was disabled. No example changed. |
| discussion and provenance tests | passed | True | traitmech:000661 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000661 | The six nodes form one component. Each of ten damaged copies of the graph failed the physical evidence checks as expected. The species label resolved against the archived taxonomy XML. |
| source check | passed | True | traitmech:000661 | All eight edge excerpts match the cited passages. Table 1 separates drop radius, speed and calculated range for the yeast. Figure 1a and Figure 1c show different species. |
| rendered | passed | True | traitmech:000661 | The page carries the correct physical driver, all five directed edges and eight excerpts. One of 1,130 records and one priority row changed. The classification as a physical mechanism remained unchanged. |
| qc | passed | True | traitmech:000661 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000661 | All 131 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000661 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000661 | Both versions give the same 20 recommendations for pH and salinity traits. Only the discharge row changed. Its graph now has six nodes and five edges. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What event does the graph explain?

identity: supported. Targets: traitmech:000661.

The event is release of a mature spore. Of 18 strains with a mirror defect, 17 produced few or no spores. The exception, GI277, produced spores without releasing them. A failed mirror test cannot by itself establish a defect in the launch mechanism.

### What brings the liquids together?

graph: supported. Targets: traitmech:000661.

Edge 1 follows growth to contact. Condensation supplies the drop at the spore base. The surface liquid can differ in shape. Figure 1a shows Tilletia caries before launch. The Armillaria tabescens sequence in panel c concerns a different species with no prominent lens.

### Where does the energy for motion come from?

graph: supported. Targets: traitmech:000661.

Edges 2 and 3 connect the loss of surface free energy to rapid movement of liquid. The estimate of a reduction of at least 20 percent belongs to Armillaria tabescens. The images show motion while the calculation estimates the change in energy.

### Which observations distinguish liquid movement from the impulse on the spore?

graph: supported. Targets: traitmech:000661.

On edges 4 and 5, movement of liquid redistributes mass and propels the spore. Figure 1c shows the departing pair at 50,000 frames per second. The 20 microsecond frame interval does not resolve the transfer described as taking less than four microseconds in the separate Noblin study.

### How much energy goes into breaking the attachment?

evidence: supported. Targets: traitmech:000661.

The first study proposes a cost of breaking the attachment. The second reports a small fraction in cantilever measurements. The graph makes no quantitative claim about energy allocation. The predicted speed of 1.2 m/s and observed speed of 0.8 m/s refer to Auricularia auricula.

### Which observations belong to the yeast example?

grounding: supported. Targets: traitmech:000661.

Taxon 5005 matches the species name in the paper. NPM01 identifies the isolate in the article. Table 1 gives 14 observations for drop radius and six for speed. The yeast distance of 0.54 mm is a calculation. The two yeast mentions in the two papers cannot establish identity of isolates.

### Can the model images be counted as observations of fungal launch?

scope: supported. Targets: traitmech:000661.

The experimental image series in Figure 3 tracks a polystyrene cap. Figure 4 models motion on a fixed substrate. The supplement lists separate movies. The graph draws its edge evidence from the fungal reports.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/ballistospore_discharge.yaml; Physical driver and edges 1–5 of ballistospore_coalescence_and_motion | supports | The graph connects drop growth and contact with the change in surface free energy and the movement that imparts momentum. It ends at detachment. |
| prior | reviews/structured/20261220T192756Z-physical-basis-of-ballistospore-release/review.yaml; Earlier comparison of formation and release | context_only | The earlier study of this record separated production of spores, release of a mature spore and the subsequent trajectory. |
| bullxml | doi:10.1371/journal.pone.0004163; Introduction, Results and Discussion, Figure 1 caption, Table 1 and Figure 3 caption | supports | The expanding liquid surfaces meet and merge. A decrease in surface free energy powers rapid movement of liquid. Initial speed was measured in the yeast. Its flight range was calculated. |
| bullpdf | doi:10.1371/journal.pone.0004163; Printed pp. 1–4, Figures 1–3 and Table 1 | supports | Figure 1a shows Tilletia caries before launch. Panel c shows a drop traveling with Armillaria tabescens. The energy estimate belongs to this second species. The yeast measurements appear separately in Table 1. |
| phs1xml | doi:10.1371/journal.pone.0105147; Results, 18 strains with a mirror assay defect | context_only | Seventeen strains produced few or no ballistospores. GI277 produced abundant spores but failed to release them. The mirror result alone cannot locate the defect. |
| noblin | doi:10.1242/jeb.029975; Indexed abstract, PMID 19684219 | supports | The authors distinguish the transfer of momentum, the work of breaking the attachment and the kinetic energy of the launched spore. They report that detachment consumes a small fraction of the available energy. |
| liupdf | doi:10.1098/rsif.2017.0083; PDF pp. 5–6, Figures 3–4 and sections 2.4–2.5 | context_only | Figure 3 follows a polystyrene cap. Figure 4 models liquid motion on a fixed surface. These illustrations clarify the interpretation without adding a fungal observation. |
| liuextra | https://uphyl.pratt.duke.edu/pubs/Liu_17_JRSI_Suppl.pdf; Written supplement, p. 4, section S.4 | context_only | The list identifies Movie S1 as a model launch and S2 as a simulation. The video files were outside this review. |
| taxonomy5005 | NCBITaxon:5005; NCBI Taxonomy XML, TaxId and ScientificName | supports | The archived taxon name agrees with Sporobolomyces salmonicolor. The study provides the isolate designation. |
| local | Local publication catalog and research archive; Fungal spore launch, fluid motion and other discharge phenotypes | context_only | The screen identified 53 matching text units. The review checked six archived publication files and one taxonomy file. Other discharge phenotypes remained outside the causal claim. |

## Limits And Additional Notes

- The high-speed images and tables were checked in the paper. The original recordings, Text S1 and raw measurements were outside this review.
- The Noblin study was available as an abstract. The work of detachment cannot be assigned a common fraction across species.
- The written supplement to the Liu study describes model experiments and simulations. Its movies were outside the review.
- Local taxonomy was checked for the yeast. The corpus example check covered structure only. Two optional priority tests failed identically on both versions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T075610Z-ballistospore-drop-contact
kind: record
repository: CultureBotAI/TraitMech
title: What sets a mature ballistospore in motion?
started_at: '2026-12-27T07:45:51Z'
finished_at: '2026-12-27T07:56:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The editor rechecked the original figures and table, the archived
    passages, the graph and its rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The expanding drop meets liquid on the spore. The decrease in surface free
  energy powers liquid motion that imparts momentum. The fungal images, yeast measurements
  and artificial models have distinct roles in that explanation. The energy spent
  on detachment remains uncertain.
scope:
  description: Check all five edges and their eight excerpts, the physical driver
    and the taxon cited for the yeast measurements.
  selection: The earlier two-edge graph linked coalescence to momentum without explaining
    the contact geometry or the source of energy.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000661
  exclusions:
  - target: Hierarchy, development and later flight
    reason: This review concerns the motion of a mature spore through detachment.
  - target: Other discharge phenotypes
    reason: Organelle release in protists requires separate evidence for a physical
      driver.
source:
  git_revision: d927e0433c5efe4aa6e07d6e874a9984b7e0dcc9
  state: git_commit
  inputs:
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
    sha256: b77a0cf8588aea4b4580ca37de0a1fe02e0ad58f1932c46e3280a0a44ef183dc
    role: context
  - path: app/dashboard/priority.json
    sha256: d73e19883bd3e245231664d337846563eea7425a6279e804cf3bf91b1177e8c0
    role: context
  - path: app/discussions/data.js
    sha256: f355083471e91e3fdf6c075676d849c57e98fa0add59abf88f9a8a005e14e366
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
    sha256: 2bbc08bbe0c0020e84cc7c56eeaf2b378fdafd2b55ef30e65005b1c10bc6dbde
    role: context
  - path: data/traits/physiology/ballistospore_discharge.yaml
    sha256: 545fd354906854732b2f94e0a45cf606e600395bb21b642dfc368f4dd22c7109
    role: target
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 10cda5738e472d2121fc8296a433362979634a734cc928adbacaf0531d8fbbad
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: a62eed7064504f8b445a730431361084d5ef534585e9687ee3d5f588f1e51040
    role: context
  - path: data/traits/physiology/toxicyst_discharge.yaml
    sha256: 574d71339bbe9b274923ef981c93847f2e8146e4bc3d9a770fdf3668d22362d3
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
  - path: history/records/ballistospore_discharge/2026-10-07T084444Z-codex-95a938.yaml
    sha256: 868bca3a13fc63dca57d42283fa79b522f3b1258bdd13680c954d34960ac1657
    role: context
  - path: history/records/ballistospore_discharge/2026-10-07T091232Z-codex-0bfe38.yaml
    sha256: 7f056215dae793e5a1b310afcc27f67a75849745983262ca0ee6447176779334
    role: context
  - path: history/records/ballistospore_discharge/2026-10-07T091248Z-codex-168a56.yaml
    sha256: f361c421d8da174befb49cd67695b407daa0491a7cac22b656d9a2bacbed2ff9
    role: context
  - path: history/records/ballistospore_discharge/2026-12-20T192225Z-codex-136d75.yaml
    sha256: bc91de2ffe0def40850b771acc6633620e7aeac1e8a016cc1eef1768bbe9dacb
    role: context
  - path: history/records/ballistospore_discharge/2026-12-27T074936Z-codex-2ddb28.yaml
    sha256: 7080c67da053cd5008fdfe868ab87742ee7efdf04aeb75510517d7f10e0e60d9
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
    sha256: 5bdd9916eeb2c339173b59e857843f43c811e2d03702c83f795db150573fbb0b
    role: context
  - path: pages/category/ecology.html
    sha256: cbeb47713e8c9fc295fb451fece4ff52b1f7d1b51714d48b1125e64f3f1eeb01
    role: context
  - path: pages/category/environment.html
    sha256: 5fe141002ef3531a18521ea00447495db8174d05edcd146dcd2bdaea29ede562
    role: context
  - path: pages/category/genomics.html
    sha256: 57de9ad580bb306d7cd9caf6051a73062a626c847c187f8ca1ade64a99855b45
    role: context
  - path: pages/category/metabolism.html
    sha256: 6b382b4dbdc0d0c3b12c004aa4345384528c6f27c39ebdaf02ec1722986bfa70
    role: context
  - path: pages/category/morphology.html
    sha256: 3f92705e6b6c84513d302892dbd5745146b8276ac7e17b170db952d098eafb1b
    role: context
  - path: pages/category/observation.html
    sha256: 8b5ed9b80987d6a6ee47f0f0d5ca0139839e15ab4569cd9410920bb9c7f17597
    role: context
  - path: pages/category/other.html
    sha256: 064d768602a2f7de814695ac2b6d970dba79e2e027bf843591bb3ad496cee2a6
    role: context
  - path: pages/category/physiology.html
    sha256: d3530f75cbb4e3cac2a732fdca3aaf6f0932453788248faa81b546a4b8f030d1
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0474facb37101ef417cb57414e545bd583175521d3aa67c8f073ec315d163020
    role: context
  - path: pages/category/upper.html
    sha256: d04444d6f1ef2cd751f17a3dfb5439ed0599042bb097cf04ad05760b59cf0238
    role: context
  - path: pages/data/traits.json
    sha256: f8923b27890585384a250baf3c625253ba5df12c80748b292f2133624139f74b
    role: context
  - path: pages/graph.html
    sha256: 7c85f2099121f5df3524f3701b890879912fb90b8eb0ca5a8894741cb478caf0
    role: context
  - path: pages/index.html
    sha256: a919b193168d987d920bc334030e1a087d60a6c28ec975ee569ae19c01aaaa30
    role: context
  - path: pages/map.html
    sha256: 7ffc3997060c32f44e53868e5a973f1da0cf16e52799fb72d65026557e25c578
    role: context
  - path: pages/sequence-map.html
    sha256: 6f57a5832295160a87226e43ce04435afc0789c460f3037bbb26cb27cd326360
    role: context
  - path: pages/traits/physiology/ballistospore_discharge.html
    sha256: a81fd7ceca6e0d33ed1c2109b4e72ddeeec07cdf5d76a10e8c48eaf5250cef94
    role: context
  - path: pages/umap.html
    sha256: f9cca4c0ae58d5fc43dbe0658f8a154025fd94083c2baa9df2e1d7a86174e0cb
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
  - path: research/ballistospore_discharge-causal-research-2026-12-20.md
    sha256: a6a23636a610a41c5796b70b6f9992fe1e84257ba283d902201cb75b58d1fa24
    role: context
  - path: research/ballistospore_discharge-causal-sources-2026-12-20.json
    sha256: 81b5c82a272fa803a8c15568f55328384ed477be8411b1f8257608b44df4af4c
    role: context
  - path: research/ballistospore_discharge-contact-research-2026-12-27.md
    sha256: 92c3ab18c30cc9784d0ad608aedc80f2f79f571c0ac79aa9d1f6e4ab6bd2eeaf
    role: context
  - path: research/ballistospore_discharge-contact-sources-2026-12-27.json
    sha256: 8f5b3ad97ef396bd5da58d515b140b5cd0d9ce608000a012bd68744b85b2e3a5
    role: context
  - path: research/ballistospore_discharge-mechanism-assessment-2026-12-17.json
    sha256: 1314973417c7a10ebc0f2808dc13e8d03ac130fd25b57d6606f3403e01d5d290
    role: context
  - path: research/ballistospore_discharge-mechanism-assessment-2026-12-17.md
    sha256: 9e7ce4bd6c3979f9f69eef0b8eacb26340bb9aa4fcacf85423516f90026fca49
    role: context
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 24c4f8584f36846aa667d1b67a486a5f89f3f24ff6a1912f191d075db044ce5c
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/kinetocyst_discharge-cargo-sources-2026-12-26.json
    sha256: 919d7fca9bcb7aa66ca60afc0b5b2d66e9f329ad30a148004c58eca2c0158e06
    role: context
  - path: research/kinetocyst_discharge-evidence-sources-2026-12-26.json
    sha256: 30cb6ffe6a55f34064207221ad411f8d9adace8a78ec24a7cc40654690d91ebf
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 2ba685dc6a90fe7ed89899d9ee1ca27667262d884c4ca05483103ee7f46ee827
    role: context
  - path: research/toxicyst_discharge-observations-sources-2026-12-27.json
    sha256: 482468851df4c835332558acbb76baa09a6395b03a6000af3b23504313e1de79
    role: context
  - path: reviews/structured/20261220T192756Z-physical-basis-of-ballistospore-release/review.md
    sha256: 13af0e264183eb98135ea527a912e26431a8467254819719a39ca77b60caff6a
    role: context
  - path: reviews/structured/20261220T192756Z-physical-basis-of-ballistospore-release/review.yaml
    sha256: eebf7b75b8cb0731e95977de2e1d38535a9b6ffa7524a1650f53c4938e5936f6
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_ballistospore_discharge_trait.py
    sha256: 282a0a42c548cef5171f8b33baa5893f83e1e14005360c71080841a9f5c9c76b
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
  - path: tests/test_add_ballistospore_discharge_trait.py
    sha256: 13c56579e7b5d0fd20039dc6de680e4d2fb534424fd0bf894a009284dae3bbf6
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
  target_id: traitmech:000661
  path: data/traits/physiology/ballistospore_discharge.yaml
  label: ballistospore discharge
  ownership_note: Check whether direct spore observations explain how drop contact
    starts the launch. Distinguish observations from model systems, simulations, formation
    and later flight. Other microbial discharge records are context only.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000661
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index stayed identical to the prior revision.
  target_ids:
  - traitmech:000661
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000661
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
  - traitmech:000661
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
  - traitmech:000661
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000661
  command: just validate data/traits/physiology/ballistospore_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000661
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 410 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000661
  command: uv run --offline pytest -q --tb=short tests/test_add_ballistospore_discharge_trait.py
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
  - traitmech:000661
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000661
  command: just validate-strict data/traits/physiology/ballistospore_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 966 examples passed structural checks. Live taxon resolution was disabled.
    No example changed.
  target_ids:
  - traitmech:000661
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
  - traitmech:000661
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The six nodes form one component. Each of ten damaged copies of the graph
    failed the physical evidence checks as expected. The species label resolved against
    the archived taxonomy XML.
  target_ids:
  - traitmech:000661
  command: Guarded candidate write with physical mechanism audit
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All eight edge excerpts match the cited passages. Table 1 separates drop
    radius, speed and calculated range for the yeast. Figure 1a and Figure 1c show
    different species.
  target_ids:
  - traitmech:000661
  command: Check the table, figures and published passages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page carries the correct physical driver, all five directed edges and
    eight excerpts. One of 1,130 records and one priority row changed. The classification
    as a physical mechanism remained unchanged.
  target_ids:
  - traitmech:000661
  command: Compare graph data and pages to the committed record
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000661
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 131 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000661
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
  - traitmech:000661
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the discharge row changed. Its graph now has six nodes and five edges. The
    two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000661
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/ballistospore_discharge.yaml
  locator: Physical driver and edges 1–5 of ballistospore_coalescence_and_motion
  accessed_at: '2026-12-27T07:56:10Z'
  support: supports
  summary: The graph connects drop growth and contact with the change in surface free
    energy and the movement that imparts momentum. It ends at detachment.
  snapshot_sha256: 545fd354906854732b2f94e0a45cf606e600395bb21b642dfc368f4dd22c7109
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261220T192756Z-physical-basis-of-ballistospore-release/review.yaml
  locator: Earlier comparison of formation and release
  accessed_at: '2026-12-27T07:56:10Z'
  support: context_only
  summary: The earlier study of this record separated production of spores, release
    of a mature spore and the subsequent trajectory.
  snapshot_sha256: eebf7b75b8cb0731e95977de2e1d38535a9b6ffa7524a1650f53c4938e5936f6
- evidence_id: bullxml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0004163
  locator: Introduction, Results and Discussion, Figure 1 caption, Table 1 and Figure
    3 caption
  accessed_at: '2026-12-27T07:56:10Z'
  support: supports
  summary: The expanding liquid surfaces meet and merge. A decrease in surface free
    energy powers rapid movement of liquid. Initial speed was measured in the yeast.
    Its flight range was calculated.
  snapshot_sha256: dac06f17738a0323b0a1b13878d4d0adee3f2f40e5e442621d3bc3ee99d81728
- evidence_id: bullpdf
  kind: primary_source
  reference: doi:10.1371/journal.pone.0004163
  locator: Printed pp. 1–4, Figures 1–3 and Table 1
  accessed_at: '2026-12-27T07:56:10Z'
  support: supports
  summary: Figure 1a shows Tilletia caries before launch. Panel c shows a drop traveling
    with Armillaria tabescens. The energy estimate belongs to this second species.
    The yeast measurements appear separately in Table 1.
  snapshot_sha256: 0ec9b596fe79b0f4b0e32b5d79cee269a1e9bade99b0dd8f6a203e2558846602
- evidence_id: phs1xml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0105147
  locator: Results, 18 strains with a mirror assay defect
  accessed_at: '2026-12-27T07:56:10Z'
  support: context_only
  summary: Seventeen strains produced few or no ballistospores. GI277 produced abundant
    spores but failed to release them. The mirror result alone cannot locate the defect.
  snapshot_sha256: 20c54733b0293a6107ce66550e3ebd8120cdf38bb13d211f40dce2723e3d925d
- evidence_id: noblin
  kind: primary_source
  reference: doi:10.1242/jeb.029975
  locator: Indexed abstract, PMID 19684219
  accessed_at: '2026-12-27T07:56:10Z'
  support: supports
  summary: The authors distinguish the transfer of momentum, the work of breaking
    the attachment and the kinetic energy of the launched spore. They report that
    detachment consumes a small fraction of the available energy.
  snapshot_sha256: 6581a4f4662431f15501e129dba7dd063de95f1cb1384fac9c53e1d37eb32474
- evidence_id: liupdf
  kind: primary_source
  reference: doi:10.1098/rsif.2017.0083
  locator: PDF pp. 5–6, Figures 3–4 and sections 2.4–2.5
  accessed_at: '2026-12-27T07:56:10Z'
  support: context_only
  summary: Figure 3 follows a polystyrene cap. Figure 4 models liquid motion on a
    fixed surface. These illustrations clarify the interpretation without adding a
    fungal observation.
  snapshot_sha256: 99e5a61bb36de28d3d2c9ebc6af10d852ddc6393422e7973be7e5610207276e7
- evidence_id: liuextra
  kind: primary_source
  reference: https://uphyl.pratt.duke.edu/pubs/Liu_17_JRSI_Suppl.pdf
  locator: Written supplement, p. 4, section S.4
  accessed_at: '2026-12-27T07:56:10Z'
  support: context_only
  summary: The list identifies Movie S1 as a model launch and S2 as a simulation.
    The video files were outside this review.
  snapshot_sha256: 9d9cbbbd67b80e870f9731153dc749a8ea5b01ae5187471c7a15b32c26bcc827
- evidence_id: taxonomy5005
  kind: database
  reference: NCBITaxon:5005
  locator: NCBI Taxonomy XML, TaxId and ScientificName
  accessed_at: '2026-12-27T07:56:10Z'
  support: supports
  summary: The archived taxon name agrees with Sporobolomyces salmonicolor. The study
    provides the isolate designation.
  snapshot_sha256: 50ed7a0b97af51d2747fe3d1c281f1a4af2073cff7a2fa61ddf8749901bf84bb
- evidence_id: local
  kind: search
  reference: Local publication catalog and research archive
  locator: Fungal spore launch, fluid motion and other discharge phenotypes
  accessed_at: '2026-12-27T07:56:10Z'
  support: context_only
  summary: The screen identified 53 matching text units. The review checked six archived
    publication files and one taxonomy file. Other discharge phenotypes remained outside
    the causal claim.
  snapshot_sha256: 80e7dfe96c3ea5379cfd1f39fc9ef541854de993b4abc9fa0ca7edc644db1f63
  search_scope: Screened 2,075 catalog rows and 8,856 text units in 6,269 objects.
    The search skipped 230 unavailable objects, 13 oversized files and five oversized
    members. Text layers only. Included hidden and ignored paths under sources and
    cached catalog objects by digest. Skipped acquisition metadata files, symlinks
    in the source archive, files above 48 MiB and members above 16 MiB. Selected ZIP
    text members only. No OCR, nested archives, raw sequence analysis or retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: What event does the graph explain?
  outcome: supported
  summary: The event is release of a mature spore. Of 18 strains with a mirror defect,
    17 produced few or no spores. The exception, GI277, produced spores without releasing
    them. A failed mirror test cannot by itself establish a defect in the launch mechanism.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - record
  - prior
  - phs1xml
- assessment_id: contact
  area: graph
  topic: What brings the liquids together?
  outcome: supported
  summary: Edge 1 follows growth to contact. Condensation supplies the drop at the
    spore base. The surface liquid can differ in shape. Figure 1a shows Tilletia caries
    before launch. The Armillaria tabescens sequence in panel c concerns a different
    species with no prominent lens.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - record
  - bullxml
  - bullpdf
- assessment_id: energy
  area: graph
  topic: Where does the energy for motion come from?
  outcome: supported
  summary: Edges 2 and 3 connect the loss of surface free energy to rapid movement
    of liquid. The estimate of a reduction of at least 20 percent belongs to Armillaria
    tabescens. The images show motion while the calculation estimates the change in
    energy.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - record
  - bullxml
  - bullpdf
- assessment_id: transfer
  area: graph
  topic: Which observations distinguish liquid movement from the impulse on the spore?
  outcome: supported
  summary: On edges 4 and 5, movement of liquid redistributes mass and propels the
    spore. Figure 1c shows the departing pair at 50,000 frames per second. The 20
    microsecond frame interval does not resolve the transfer described as taking less
    than four microseconds in the separate Noblin study.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - record
  - bullpdf
  - bullxml
  - noblin
- assessment_id: attachment
  area: evidence
  topic: How much energy goes into breaking the attachment?
  outcome: supported
  summary: The first study proposes a cost of breaking the attachment. The second
    reports a small fraction in cantilever measurements. The graph makes no quantitative
    claim about energy allocation. The predicted speed of 1.2 m/s and observed speed
    of 0.8 m/s refer to Auricularia auricula.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - bullxml
  - noblin
- assessment_id: taxon
  area: grounding
  topic: Which observations belong to the yeast example?
  outcome: supported
  summary: Taxon 5005 matches the species name in the paper. NPM01 identifies the
    isolate in the article. Table 1 gives 14 observations for drop radius and six
    for speed. The yeast distance of 0.54 mm is a calculation. The two yeast mentions
    in the two papers cannot establish identity of isolates.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - record
  - taxonomy5005
  - bullxml
  - bullpdf
  - noblin
- assessment_id: model
  area: scope
  topic: Can the model images be counted as observations of fungal launch?
  outcome: supported
  summary: The experimental image series in Figure 3 tracks a polystyrene cap. Figure
    4 models motion on a fixed substrate. The supplement lists separate movies. The
    graph draws its edge evidence from the fungal reports.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - record
  - liupdf
  - liuextra
  - local
findings: []
actions: []
links:
- research/ballistospore_discharge-contact-sources-2026-12-27.json
- research/ballistospore_discharge-contact-research-2026-12-27.md
- history/records/ballistospore_discharge/2026-12-27T074936Z-codex-2ddb28.yaml
- research/ballistospore_discharge-mechanism-assessment-2026-12-17.json
- research/ballistospore_discharge-causal-sources-2026-12-20.json
- reviews/structured/20261220T192756Z-physical-basis-of-ballistospore-release/review.yaml
limitations:
- The high-speed images and tables were checked in the paper. The original recordings,
  Text S1 and raw measurements were outside this review.
- The Noblin study was available as an abstract. The work of detachment cannot be
  assigned a common fraction across species.
- The written supplement to the Liu study describes model experiments and simulations.
  Its movies were outside the review.
- Local taxonomy was checked for the yeast. The corpus example check covered structure
  only. Two optional priority tests failed identically on both versions.
tags:
- microbiology
- physiology
- physical-mechanism
```
