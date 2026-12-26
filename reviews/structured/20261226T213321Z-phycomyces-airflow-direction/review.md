# Why do the paths on opposite sides of the normal both point upwind?

- Review: 20261226T213321Z-phycomyces-airflow-direction
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T21:23:19Z
- Finished UTC: 2026-12-26T21:33:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The moving rim sets adjacent air in motion. The growing tip has an upwind component for both directions of surface travel. The two paths printed as parallel to the barrier make the distinction between the windward response and approach to the barrier clear. The growth signal remains unresolved.

## Scope And Provenance

Check the physical chain in the wind experiment, the strain assignment, all five edge excerpts and four comparison or discussion excerpts.

Selection: The earlier review established the strain and differences between the two moving groups. The components of the reported paths allow a separate test of what the air current explains.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bf035caf8645dac5187f19cc48a481920d0d0b56.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000600 | data/traits/physiology/rheotropism.yaml | maintained | rheotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000600 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000600 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000600 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000600 | The incremental audit reused the checked inventory. The new physical graph introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000600 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000600 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000600 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000600 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000600 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000600 | The dashboard reflects the new curation timestamp and 968 records with graphs. |
| focused tests | passed | True | traitmech:000600 | All 350 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000600 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000600 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000600 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000600 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000600 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The same wild strain anchors the first causal edge. The grade of support for each wind observation is explicit. |
| source check | passed | True | traitmech:000600 | Checked Figures 2–4, all 23 Table I values, the airflow calculation, control studies and the strain name. The direction categories use the printed angles at their stated precision. |
| product comparison | passed | True | traitmech:000600 | The rendered nodes, driver, edges and evidence match the source. Each graph report contains its expected changes, with two local physical labels left without more specific ontology identifiers. The discussion index reflects the open question. |
| qc | passed | True | traitmech:000600 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000600 | The 115 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000600 | The strain and parent species match the NCBI Taxonomy ontology from 12 July 2026. All 951 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000600 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000600 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the rheotropism record changed priority, moving from graph construction to further development. |

## Scientific And Domain Assessments

### Which response qualifies?

identity: supported. Targets: traitmech:000600.

The initial direction of growth changes with flow. The separate observations of speed along the stalk, passive transport and swimming cannot establish the phenotype. The record keeps the general definition and its existing parent.

### Which strain anchors the graph?

grounding: supported. Targets: traitmech:000600.

The 1982 methods identify the wild strain as NRRL1555(-). The taxonomy and isolate list support the identification. The species or genus alone cannot identify that strain in another study.

### How does barrier motion create the cue?

graph: supported. Targets: traitmech:000600.

The motion_of_surface_beside_sporangiophore node leads to airflow_along_moving_barrier. The moving rim carries air with it. The authors attribute the current to the barrier. Figure 3 describes the expected profile, with direction illustrated by the motions in Figure 2. The graph assigns no local wind speed.

### Which direction changes with the air current?

graph: supported. Targets: traitmech:000600.

The airflow_along_moving_barrier node leads to rheotropism_trait. The along-surface component of growth points into the current for both directions of rotation, including both entries at right angles to the normal. The component perpendicular to the surface can have either sign. Independent crosswind observations support a directional effect.

### Why use individual angles?

scope: supported. Targets: traitmech:000600.

The printed means conflict with other numbers in the report. The direction counts use the individual table entries. They apply to different specimens. The two reported right angles do not require the actual unrounded paths to be exactly parallel.

### What causes the two sides of the wall to grow differently?

evidence: unknown. Targets: traitmech:000600.

The calculation and the whole-wall measurements do not identify a signal or resolve local growth rates. The long-term angle measurement challenges one prediction of the model. Neither a volatile substance nor a receptor is established here.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/rheotropism.yaml; Definition, species example and rheotropism_moving_barrier | supports | The definition allows growth with or against a flow. This graph examines the upwind component of growth in a single strain of Phycomyces. It does not require every response in liquid or air to have that sign. |
| prior | reviews/structured/20261226T082958Z-phycomyces-wind-response/review.yaml; Previous review of the wild isolate and conflicting numbers | context_only | The earlier review linked the wild strain to the experiment and found contradictory printed means. Its concern about resolving changes in extension on the two sides remains open. |
| wheel | DOI:10.1085/jgp.79.5.835; Gamow and Böttger (1982), abstract and methods, pages 835–837 | supports | The authors identify a moving barrier as the source of the wind and NRRL1555(-) as the strain. A wheel turns in either direction. The overhead camera follows the initial path of the sporangium. The second camera mainly checks alignment. |
| paths | DOI:10.1085/jgp.79.5.835; Figure 2B and C, page 839. Results on page 840. | supports | The arrows show opposite directions of motion. The path in B goes upwind and away from the wheel. The path in C goes upwind and toward the wheel. The abstract and Results settle the ambiguity caused by a negation in the caption of C. |
| angles | DOI:10.1085/jgp.79.5.835; Table I, page 840, read with the coordinate system in Figure 4, page 841 | supports | The clockwise group has five negative angles. The counterclockwise group has four positive angles. At the printed precision two paths run parallel to the surface, one in each group. All fourteen stationary paths lead away from it. Two lie along the outward normal. |
| current | DOI:10.1085/jgp.79.5.835; Figure 3 and text on pages 840–841, interpretation on pages 844 and 846 | supports | The authors describe the speed profile of the wind generated by the moving surface. The plot is calculated. The authors identify the principal response as growth into that wind and leave the cellular basis of the directional difference unresolved. |
| transverse | DOI:10.1085/jgp.66.1.67; Cohen et al. (1975), abstract, Wind responses | supports | A crosswind elicits turning upwind. For wind along the axis, the reported change concerns extension rate. The two observations distinguish the outcomes. |
| laminar | DOI:10.1007/bf00397538; PMID 24258181, abstract, experiments with laminar air | context_only | Growth into the wind persisted with ethylene added. The result does not establish the identity of a mediator or the strain of the 1982 experiment. |
| humidity | DOI:10.1104/pp.76.1.275; Abstract of the study of humidified wind and extensibility | context_only | Whole-wall extensibility increased when wind humidity exceeded ambient humidity. This does not give separate rates of extension on the two sides of a growing stalk. |
| equilibrium | DOI:10.1085/jgp.84.5.727; Wind and gravity study, 1984 abstract | context_only | The final angle increased with humidity, which challenged an inverse relationship predicted by the gas transfer model. This angle is measured from vertical. It cannot substitute for the initial path as viewed from above. |
| taxon | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:763407, species NCBITaxon:4837, genus NCBITaxon:4836 | supports | All three ranks match the record and its parent lineage. The strain label also occurs in UniProt Taxonomy as an alternate name. |
| strain | DOI:10.1128/EC.00203-13; Materials and Methods, retained publisher extraction, strain list | context_only | Shakya and Idnurm distinguish NRRL1555 from A56 and include it among the wild isolates. This supports the strain identification. The growth experiment is in a different paper. |
| archive | Local worktree and literature catalog; Species names, strain, flow terminology, wind and publication identifiers | context_only | The 57 worktree matches included alternate representations of the same articles. The single additional library match concerned microscopy of sporangiophores. It did not identify a further wind experiment. |

## Limits And Additional Notes

- The graph explains the origin of the air current and the direction of the growth response in Phycomyces blakesleeanus NRRL 1555(-). It leaves sensing, any chemical mediator and differential wall growth unresolved.
- The flow profile in Figure 3 is a calculation. The authors refer to a personal communication for an experimental comparison. The publication gives no raw measurements from that comparison.
- The paths came from different sporangiophores. The two parallel paths have printed angles of exactly 90 degrees in magnitude. Rounding could conceal a small component toward or away from the barrier.
- The caption of Figure 2C conflicts with the Results. Some printed averages differ from the individual entries. The analysis uses the direction convention in Figure 4 and the individual values in Table I.
- The other wind studies support comparisons at their reported taxonomic level. The two older liquid-flow excerpts were unchanged and outside the present source check.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T213321Z-phycomyces-airflow-direction
kind: record
repository: CultureBotAI/TraitMech
title: Why do the paths on opposite sides of the normal both point upwind?
started_at: '2026-12-26T21:23:19Z'
finished_at: '2026-12-26T21:33:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the article, classified the printed angles
    and compared the figures with the abstract and Results. No independent human review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The moving rim sets adjacent air in motion. The growing tip has an upwind
  component for both directions of surface travel. The two paths printed as parallel
  to the barrier make the distinction between the windward response and approach to
  the barrier clear. The growth signal remains unresolved.
scope:
  description: Check the physical chain in the wind experiment, the strain assignment,
    all five edge excerpts and four comparison or discussion excerpts.
  selection: The earlier review established the strain and differences between the
    two moving groups. The components of the reported paths allow a separate test
    of what the air current explains.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000600
  exclusions:
  - target: Unchanged liquid-flow evidence at indices 0 and 1
    reason: No new assertion relies on either excerpt. The wind comparison did not
      reverify them.
  - target: Asymmetry in cellular growth
    reason: The available data do not measure extension separately on opposite sides
      of the bending wall.
source:
  git_revision: bf035caf8645dac5187f19cc48a481920d0d0b56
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
    sha256: 4b1febb9f499af183bacf02efa269207aa83b76db678bf24e0dac5eba8866313
    role: context
  - path: app/dashboard/priority.html
    sha256: 5811ce052d1035b7fcbc61489c72a9aa9a8c7e18ac4a8ac982145ee38b23d310
    role: context
  - path: app/dashboard/priority.json
    sha256: aee176395a82a447f77caa36fd0b1f0668885e9da0b1d7e00c6a637b69f9fc04
    role: context
  - path: app/discussions/data.js
    sha256: 0148f13d03ad4e0755dd54980ab7bdf611cc6ea38ebbbf6a0b28a987a98a3d3f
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
    sha256: 9fd40e72377eda61e5a8d7e0308ca55fc1c5252bd779d141a206d8e5a5620feb
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: 26e788070748e7d51be470d8f0a4dcb3c722bc29e6736706015a1e6458d9a788
    role: context
  - path: data/traits/physiology/gravitropism.yaml
    sha256: b6b85031e6d14aa762744b31fd70d45ae0b7c551154bf9f94dcbb7cfbb3c1960
    role: context
  - path: data/traits/physiology/phototropism.yaml
    sha256: 86c5566fee2e948a98d66d206252efd8d2c154cc6e8808adca68837ae06fcc20
    role: context
  - path: data/traits/physiology/rheotropism.yaml
    sha256: abc263acbcc6b8c4f93586781d30ff01404331f829702581494a50a02209a2d4
    role: target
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
  - path: history/records/rheotropism/2026-10-04T164645Z-codex-e13da9.yaml
    sha256: cdb9ab4830186a49f0487a432cf60d231b7bac2557a6e17797bf9e06a78bb4a7
    role: context
  - path: history/records/rheotropism/2026-12-26T082428Z-codex-4cf4c4.yaml
    sha256: 56b358dee7ee2a46ee2dc7d5891b4fb76410473a8828b8b0bbbde217519b53f1
    role: context
  - path: history/records/rheotropism/2026-12-26T212612Z-codex-084733.yaml
    sha256: 3fd204e367a9250c418f96a7ab3c4834a88f7c23b0a01750e47ddbbdec3ba6d9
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
    sha256: 44a2e4f917f468c8b5b7c60351b20b67070f8e1a8f0211225199e5b1d27e32ad
    role: context
  - path: pages/category/ecology.html
    sha256: 808752daf8b5f34a40d10f6c6cf6f83087a6986c4b46a1ee4ec22abb381944bf
    role: context
  - path: pages/category/environment.html
    sha256: 531cea9b19cc8f12484798e3f28395132d32a6fad4992c66d70dd9e9af4c115d
    role: context
  - path: pages/category/genomics.html
    sha256: cbcbb28f5ee5a93f259bc8a2fef2cfbb381f315abe6f19c9800d8ae94c299029
    role: context
  - path: pages/category/metabolism.html
    sha256: 646853c1460755253ba274876461671578c3021ff839cfca4a62595eb6c66cde
    role: context
  - path: pages/category/morphology.html
    sha256: 829b2b87353c57618b60605c736986b5f49292edc6d967110c6bb3e656ea7bd9
    role: context
  - path: pages/category/observation.html
    sha256: 9e2b37019e528dfd7c71e7b6fbae968853f33f184fe8e40c4b9d0ca9f1894c62
    role: context
  - path: pages/category/other.html
    sha256: b69852c609e1511cedbca1dde4252d303a2ba611f31f83659752f4dbf0358dbf
    role: context
  - path: pages/category/physiology.html
    sha256: deba9f0fd7e945a436f9a26c73fb06dd04a29cc6dbd88283feb09f43e7c88243
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 25a88bf899ea8ffec662186fb69bfeaab4571a72fabc646cf08415ea6b90a57e
    role: context
  - path: pages/category/upper.html
    sha256: 2faa2787893d66fba675f0fc6021b35d7f798a34ac40b97b2e245e3c7f9d1b8f
    role: context
  - path: pages/data/traits.json
    sha256: fc07321cd66ffeae09f891269921e785ac01eb1c6691010a24a94f05e1a65425
    role: context
  - path: pages/graph.html
    sha256: 4ec209d0d1389bb20e18d665b1941ba55f64b339d7fdaf076a962ce762252905
    role: context
  - path: pages/index.html
    sha256: 7c5ebbc6ea3ab277ad1df61e5b0d30f3cfd12d12ce22fa91a0fc41c669849e2b
    role: context
  - path: pages/map.html
    sha256: 00267d4f9bd1636a94c4d43b6b5baa6aca957460ffcb2b0e0344274482c49e5b
    role: context
  - path: pages/sequence-map.html
    sha256: efb4a849cd9dc3dd68dae478ca2c4b8a6b1966fe8fca0574c070da797ac2bb68
    role: context
  - path: pages/traits/physiology/rheotropism.html
    sha256: b524478eb494df1ee51e50a255688000d47d1a39f56666ea2e52c49d114da5a8
    role: context
  - path: pages/umap.html
    sha256: 3b2f3bed945737132086a1c85a92decec06a131a9d995512c9aea72588ff2afe
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: dc5e82fdb2ad3d8325489d7e5939438b3d37fc4a38d5d2afc11f1e1819372160
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a63b40f7d462ac6da68ce5fe37725739c2b1db1e058e94c45b4dca7b3bd8c26e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 512d26d6aa3af9dcf675df81d8b30ab10d3d29614dbd894fde2df990aa52d610
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 29b5e06425342762ec9360b3bb7ff567b958f274c7d73c9b43e07365e4fbcb39
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/gravitropism-causal-sources-2026-12-16.json
    sha256: 1e37391c5db10a15b0c0de0765c6bb3abdce3d142bf0422c041f2f2da706ccee
    role: context
  - path: research/gravitropism-causal-sources-2026-12-20.json
    sha256: a9065d684b9ae66859711e2b9eca66c4d1c1d0efd29f1d527e40575a73873911
    role: context
  - path: research/rheotropism-airflow-research-2026-12-26.md
    sha256: c675f780e92a720819d38f692ebbdfbc36afb84ec0398f20ddbdb81984cf4480
    role: context
  - path: research/rheotropism-airflow-sources-2026-12-26.json
    sha256: b7a0885444269fdb2793454a3a4a9218023230f87553403a3c240aea02316837
    role: context
  - path: research/rheotropism-example-research-2026-12-26.md
    sha256: 1096376e1b7dd8e6615ed1da7dd0aa813c7bd4957098335ca30070ed24decbf5
    role: context
  - path: research/rheotropism-example-sources-2026-12-26.json
    sha256: 72522734fadcfd32320fe4a34295c900ae05aff8ca5621d35c6e42cc9590fdc2
    role: context
  - path: research/rheotropism-mechanism-assessment-2026-12-17.json
    sha256: 428258eb7b88ce04b514063d671370cde0be0bae2692f65fdd2cdecc88b00c2e
    role: context
  - path: research/rheotropism-mechanism-assessment-2026-12-17.md
    sha256: aba2cceebba77d6463e5eb95600b72a0dcb83967039db80911ee51b1ed1a5ab6
    role: context
  - path: research/rheotropism-mechanism-followup-2026-12-19.json
    sha256: 54fa74a8f90fe59c0a2876a6256ffcfbb2807ff82a5653c5c876beb0408183ee
    role: context
  - path: research/rheotropism-mechanism-followup-2026-12-19.md
    sha256: 4b670a193fae13ab9ffaf69cec235d566104fa26b74d424a44ee4c45c0973a3d
    role: context
  - path: reviews/structured/20261226T082958Z-phycomyces-wind-response/review.md
    sha256: f6d3014349a84b9ba1028d6d6ad0817bac4e35aad792c7fe1fb857328bf64353
    role: context
  - path: reviews/structured/20261226T082958Z-phycomyces-wind-response/review.yaml
    sha256: 96e4f97d09c664da8f8f8e8609407ad6e4a693f6ea1b3953a857a9edb64885f4
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_rheotropism_trait.py
    sha256: d388cbb67b65ae1a9cd3a9094ff0ae5daa7aed9ffb58622fce3dd578e02e9648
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
  - path: tests/test_add_rheotropism_trait.py
    sha256: 862be720ee9f150e670eef5963dc861cad246146aa78a5a32514fe4c6e75c446
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  path: data/traits/physiology/rheotropism.yaml
  target_id: traitmech:000600
  label: rheotropism
  ownership_note: Check whether reversing the motion of a nearby surface changes the
    direction of air movement and growing-tip deflection in Phycomyces. Test the limits
    of inference from the moving and stationary controls, the flow calculation and
    the laminar wind study.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The new physical graph
    introduces no protein or accession.
  target_ids:
  - traitmech:000600
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000600
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 968 records with
    graphs.
  target_ids:
  - traitmech:000600
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 350 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000600
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_rheotropism_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000600
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000600
  command: just validate-strict data/traits/physiology/rheotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000600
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
  - traitmech:000600
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The same wild strain anchors the first
    causal edge. The grade of support for each wind observation is explicit.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/rheotropism-airflow-m5-v1718/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked Figures 2–4, all 23 Table I values, the airflow calculation, control
    studies and the strain name. The direction categories use the printed angles at
    their stated precision.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/rheotropism-airflow-m5-v1718/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered nodes, driver, edges and evidence match the source. Each graph
    report contains its expected changes, with two local physical labels left without
    more specific ontology identifiers. The discussion index reflects the open question.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/rheotropism-airflow-m5-v1718/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000600
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 115 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/rheotropism-airflow-m5-v1718/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The strain and parent species match the NCBI Taxonomy ontology from 12
    July 2026. All 951 example IDs resolved. The same 91 label warnings occur on other
    records before and after this change.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/rheotropism-airflow-m5-v1718/resolve.py
    --apply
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
  - traitmech:000600
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the rheotropism record changed priority, moving from
    graph construction to further development.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/rheotropism-airflow-m5-v1718/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/rheotropism.yaml
  locator: Definition, species example and rheotropism_moving_barrier
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: The definition allows growth with or against a flow. This graph examines
    the upwind component of growth in a single strain of Phycomyces. It does not require
    every response in liquid or air to have that sign.
  snapshot_sha256: abc263acbcc6b8c4f93586781d30ff01404331f829702581494a50a02209a2d4
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T082958Z-phycomyces-wind-response/review.yaml
  locator: Previous review of the wild isolate and conflicting numbers
  accessed_at: '2026-12-26T21:33:21Z'
  support: context_only
  summary: The earlier review linked the wild strain to the experiment and found contradictory
    printed means. Its concern about resolving changes in extension on the two sides
    remains open.
  snapshot_sha256: 96e4f97d09c664da8f8f8e8609407ad6e4a693f6ea1b3953a857a9edb64885f4
- evidence_id: wheel
  kind: primary_source
  reference: DOI:10.1085/jgp.79.5.835
  locator: Gamow and Böttger (1982), abstract and methods, pages 835–837
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: The authors identify a moving barrier as the source of the wind and NRRL1555(-)
    as the strain. A wheel turns in either direction. The overhead camera follows
    the initial path of the sporangium. The second camera mainly checks alignment.
  snapshot_sha256: 50303f064a232c3dbe899fbb087a828696c69ae15bd0260181f2381f3ab4b64a
- evidence_id: paths
  kind: primary_source
  reference: DOI:10.1085/jgp.79.5.835
  locator: Figure 2B and C, page 839. Results on page 840.
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: The arrows show opposite directions of motion. The path in B goes upwind
    and away from the wheel. The path in C goes upwind and toward the wheel. The abstract
    and Results settle the ambiguity caused by a negation in the caption of C.
  snapshot_sha256: 50303f064a232c3dbe899fbb087a828696c69ae15bd0260181f2381f3ab4b64a
- evidence_id: angles
  kind: primary_source
  reference: DOI:10.1085/jgp.79.5.835
  locator: Table I, page 840, read with the coordinate system in Figure 4, page 841
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: The clockwise group has five negative angles. The counterclockwise group
    has four positive angles. At the printed precision two paths run parallel to the
    surface, one in each group. All fourteen stationary paths lead away from it. Two
    lie along the outward normal.
  snapshot_sha256: 50303f064a232c3dbe899fbb087a828696c69ae15bd0260181f2381f3ab4b64a
- evidence_id: current
  kind: primary_source
  reference: DOI:10.1085/jgp.79.5.835
  locator: Figure 3 and text on pages 840–841, interpretation on pages 844 and 846
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: The authors describe the speed profile of the wind generated by the moving
    surface. The plot is calculated. The authors identify the principal response as
    growth into that wind and leave the cellular basis of the directional difference
    unresolved.
  snapshot_sha256: 50303f064a232c3dbe899fbb087a828696c69ae15bd0260181f2381f3ab4b64a
- evidence_id: transverse
  kind: primary_source
  reference: DOI:10.1085/jgp.66.1.67
  locator: Cohen et al. (1975), abstract, Wind responses
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: A crosswind elicits turning upwind. For wind along the axis, the reported
    change concerns extension rate. The two observations distinguish the outcomes.
  snapshot_sha256: f0f587bc2ae7368fc537506ae5d01211a377ddc7bd4793f504ea98f31dfc7864
- evidence_id: laminar
  kind: primary_source
  reference: DOI:10.1007/bf00397538
  locator: PMID 24258181, abstract, experiments with laminar air
  accessed_at: '2026-12-26T21:33:21Z'
  support: context_only
  summary: Growth into the wind persisted with ethylene added. The result does not
    establish the identity of a mediator or the strain of the 1982 experiment.
  snapshot_sha256: a01fb32750fe906a579bd9cd0d222336adf10791b1e8ce8b62f1621fdd8358ae
- evidence_id: humidity
  kind: primary_source
  reference: DOI:10.1104/pp.76.1.275
  locator: Abstract of the study of humidified wind and extensibility
  accessed_at: '2026-12-26T21:33:21Z'
  support: context_only
  summary: Whole-wall extensibility increased when wind humidity exceeded ambient
    humidity. This does not give separate rates of extension on the two sides of a
    growing stalk.
  snapshot_sha256: 8695c647ec1bb529f2e33f958c0a6f62e83c5bc2255f5416bb51d8995733faac
- evidence_id: equilibrium
  kind: primary_source
  reference: DOI:10.1085/jgp.84.5.727
  locator: Wind and gravity study, 1984 abstract
  accessed_at: '2026-12-26T21:33:21Z'
  support: context_only
  summary: The final angle increased with humidity, which challenged an inverse relationship
    predicted by the gas transfer model. This angle is measured from vertical. It
    cannot substitute for the initial path as viewed from above.
  snapshot_sha256: 2616ae376f5bc483b8276a4623ac14dddb261e7dca0bf0977bb22ef8583c6e8c
- evidence_id: taxon
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:763407, species NCBITaxon:4837, genus NCBITaxon:4836
  accessed_at: '2026-12-26T21:33:21Z'
  support: supports
  summary: All three ranks match the record and its parent lineage. The strain label
    also occurs in UniProt Taxonomy as an alternate name.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: strain
  kind: primary_source
  reference: DOI:10.1128/EC.00203-13
  locator: Materials and Methods, retained publisher extraction, strain list
  accessed_at: '2026-12-26T21:33:21Z'
  support: context_only
  summary: Shakya and Idnurm distinguish NRRL1555 from A56 and include it among the
    wild isolates. This supports the strain identification. The growth experiment
    is in a different paper.
  snapshot_sha256: 9ad4550bbd89c08605f0833088ed29c4e168244489538f146f7b7443e97fbeb7
- evidence_id: archive
  kind: search
  reference: Local worktree and literature catalog
  locator: Species names, strain, flow terminology, wind and publication identifiers
  accessed_at: '2026-12-26T21:33:21Z'
  support: context_only
  summary: The 57 worktree matches included alternate representations of the same
    articles. The single additional library match concerned microscopy of sporangiophores.
    It did not identify a further wind experiment.
  snapshot_sha256: efb6206b0fce401e9bca2bcd3d28622ab52a2394361a5cefa52e4db173dc79b2
  search_scope: Read 4,966 retained worktree text extractions, including ignored files,
    and 1,487 separate local library objects. No new retrieval or OCR. The primary
    paper was also inspected visually. This search does not cover missing library
    objects or unsupported formats.
assessments:
- assessment_id: identity
  area: identity
  topic: Which response qualifies?
  outcome: supported
  summary: The initial direction of growth changes with flow. The separate observations
    of speed along the stalk, passive transport and swimming cannot establish the
    phenotype. The record keeps the general definition and its existing parent.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - record
  - paths
  - transverse
- assessment_id: example
  area: grounding
  topic: Which strain anchors the graph?
  outcome: supported
  summary: The 1982 methods identify the wild strain as NRRL1555(-). The taxonomy
    and isolate list support the identification. The species or genus alone cannot
    identify that strain in another study.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - wheel
  - taxon
  - strain
- assessment_id: driver
  area: graph
  topic: How does barrier motion create the cue?
  outcome: supported
  summary: The motion_of_surface_beside_sporangiophore node leads to airflow_along_moving_barrier.
    The moving rim carries air with it. The authors attribute the current to the barrier.
    Figure 3 describes the expected profile, with direction illustrated by the motions
    in Figure 2. The graph assigns no local wind speed.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - wheel
  - current
  - paths
- assessment_id: response
  area: graph
  topic: Which direction changes with the air current?
  outcome: supported
  summary: The airflow_along_moving_barrier node leads to rheotropism_trait. The along-surface
    component of growth points into the current for both directions of rotation, including
    both entries at right angles to the normal. The component perpendicular to the
    surface can have either sign. Independent crosswind observations support a directional
    effect.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - angles
  - paths
  - current
  - transverse
  - laminar
- assessment_id: reference
  area: scope
  topic: Why use individual angles?
  outcome: supported
  summary: The printed means conflict with other numbers in the report. The direction
    counts use the individual table entries. They apply to different specimens. The
    two reported right angles do not require the actual unrounded paths to be exactly
    parallel.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - prior
  - angles
- assessment_id: cell
  area: evidence
  topic: What causes the two sides of the wall to grow differently?
  outcome: unknown
  summary: The calculation and the whole-wall measurements do not identify a signal
    or resolve local growth rates. The long-term angle measurement challenges one
    prediction of the model. Neither a volatile substance nor a receptor is established
    here.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - current
  - humidity
  - equilibrium
  - archive
findings: []
actions: []
links:
- research/rheotropism-airflow-sources-2026-12-26.json
- research/rheotropism-airflow-research-2026-12-26.md
- history/records/rheotropism/2026-12-26T212612Z-codex-084733.yaml
- research/rheotropism-mechanism-followup-2026-12-19.json
- research/rheotropism-example-sources-2026-12-26.json
- reviews/structured/20261226T082958Z-phycomyces-wind-response/review.yaml
limitations:
- The graph explains the origin of the air current and the direction of the growth
  response in Phycomyces blakesleeanus NRRL 1555(-). It leaves sensing, any chemical
  mediator and differential wall growth unresolved.
- The flow profile in Figure 3 is a calculation. The authors refer to a personal communication
  for an experimental comparison. The publication gives no raw measurements from that
  comparison.
- The paths came from different sporangiophores. The two parallel paths have printed
  angles of exactly 90 degrees in magnitude. Rounding could conceal a small component
  toward or away from the barrier.
- The caption of Figure 2C conflicts with the Results. Some printed averages differ
  from the individual entries. The analysis uses the direction convention in Figure
  4 and the individual values in Table I.
- The other wind studies support comparisons at their reported taxonomic level. The
  two older liquid-flow excerpts were unchanged and outside the present source check.
tags:
- microbiology
- fungi
- physical-mechanism
- rheotropism
```
