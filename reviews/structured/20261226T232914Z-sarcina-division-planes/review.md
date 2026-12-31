# How can eight daughter cells form a cubical packet?

- Review: 20261226T232914Z-sarcina-division-planes
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T23:19:13Z
- Finished UTC: 2026-12-26T23:29:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Sporosarcina ureae, new septa formed at right angles to the first. Daughter cells often remained together through the eight-cell stage. Three perpendicular planes of division can account for the cubical shape of a packet that stays attached. The study also records division in two planes, so the cell count alone cannot establish the shape.

## Scope And Provenance

Review both graphs, all nine links, the example species and the distinction between observed timing and inferred geometry.

Selection: The earlier account associated cell division with packet shape. The primary microscopy abstract also describes how secondary septa produced four cells while separation remained incomplete.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 15c6cf88b0c64a95252a28c1da5eca30e703958f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000120 | data/traits/morphology/sarcina_arrangement.yaml | maintained | sarcina arrangement |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000120 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000120 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000120 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000120 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000120 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000120 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000120 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000120 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000120 | The maintained audit reused the existing protein records. The physical graph introduces no protein claim. |
| ground nodes | passed | True | traitmech:000120 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000120 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000120 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000120 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000120 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000120 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000120 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000120 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000120 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000120 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000120 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000120 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000120 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000120 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000120 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the example. |
| discussion and provenance tests | passed | True | traitmech:000120 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000120 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The new graph links six nodes in one component. The two graphs are separate accounts. |
| source check | passed | True | traitmech:000120 | Checked the microscopy abstract, the two passages describing packet shape, the species label and the definitions of division, orientation, attachment and the shape of the group. |
| product comparison | passed | True | traitmech:000120 | Both graphs match the rendered page, including the physical driver and the evidence on each edge. The protein report, other records and discussion index are unchanged. |
| qc | passed | True | traitmech:000120 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000120 | The 93 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000120 | All 953 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. The species label matches the NCBI Taxonomy XML and the local ontology. |
| Corpus priority tests | failed | False | traitmech:000120 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000120 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the sarcina arrangement row changed. The queue counts the description and the physical explanation as two components. |

## Scientific And Domain Assessments

### What makes a group a sarcina arrangement?

identity: supported. Targets: traitmech:000120.

The literature distinguishes a cubical group of cocci from an isolated tetrad or an irregular cluster. In Kytococcus a tetrad can also be part of a cubical packet. Neither the individual cell shape nor a count of four establishes the larger arrangement.

### What produced the four-cell stage?

graph: supported. Targets: traitmech:000120.

The first septum closed and new perpendicular septa formed. The abstract explicitly connects those secondary septa to the tetrad. The study observed division in two or three planes, so a tetrad by itself cannot establish use of a third plane.

### Why could the descendants remain together?

graph: supported. Targets: traitmech:000120.

Separation was incomplete while the regularly structured outer layer grew inward at the first division plane. The study often found an eight-cell packet by the time separation finished. These observations support continued attachment across successive rounds of division. They leave the molecular basis and the cause of the delay open.

### How does a cubical packet follow from the division sequence?

graph: supported. Targets: traitmech:000120.

In the three-plane case, a third division of each member of the tetrad places daughters in two layers of four. Continued attachment holds those layers in one packet. Both conditions enter the physical driver. The final step is a geometric inference from the reported angles and the delay in separation.

### Did every packet of eight arise this way?

scope: supported. Targets: traitmech:000120.

The abstract gives no division pattern for each observed group of eight. Counts alone cannot exclude a flat arrangement. The descriptions of Kytococcus and Kocuria support the shape criterion only.

### Which material supports the links?

evidence: supported. Targets: traitmech:000120.

All eight citations on the six physical links match passages in the same primary abstract. Repeated use of the observation about angles supplies one observation. The two descriptions from other genera support the three retained morphology links.

### How specific are the labels?

grounding: supported. Targets: traitmech:000120.

The species label agrees in both taxonomy sources. Cell division, attachment, perpendicular orientation and group shape keep separate identifiers. The four-cell stage and division in three planes before separation require descriptions that include timing. The abstract identifies no protein as a driver.

### How do the two accounts fit together?

consistency: supported. Targets: traitmech:000120.

The morphology graph retains the type description and the review. The physical graph follows the septation sequence for the canonical example. Each physical node leads to the trait. The association with outer layer growth preserves the limit of the timing evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/sarcina_arrangement.yaml; Causal graphs and canonical example | supports | The first graph distinguishes a packet from the shape of its members. The second gives a physical account of the three-plane case in Sporosarcina ureae. |
| prior | reviews/structured/20261219T153821Z-tetrads-and-cubical-packets-of-cocci/review.yaml; Earlier assessment of the four-cell and eight-cell stages | context_only | The earlier review noted that a tetrad might be part of a larger packet and that daughter cells sometimes remained together until the eight-cell stage. |
| planes | DOI:10.1139/m80-036; PubMed abstract, PMID 7407705. First sentence and final three sentences. | supports | Beveridge observed two or three perpendicular planes of division. Secondary septa produced a tetrad. Separation often remained incomplete through the eight-cell stage. |
| kytotype | DOI:10.4056/sigs.761; PMC3035214, paragraph describing the shape and arrangement of Kytococcus sedentarius cells near Figure 2. | context_only | A tetrad can form part of a cubical packet. This describes the group without establishing the division sequence. |
| groupreview | DOI:10.7759/cureus.731; PMC5017880, paragraph listing arrangements in Kocuria. | context_only | The review distinguishes tetrads, cubical groups of eight and irregular clusters. It supplies the morphological definition. |
| groupnames | source:ncbi:taxonomy-cocci-packets-clusters-xml; NCBI Taxonomy XML, taxon 1571. | supports | The species name and identifier agree with the example from the microscopy study. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:1571 | supports | The local ontology lists Sporosarcina ureae as the species name. Sarcina ureae and Planosarcina ureae are related synonyms. |
| division | GO:0051301; Gene Ontology release 2026-07-26, term and definition | supports | Cell division can occur with or without physical separation of the daughters. The study supplies the timing. |
| shape | PATO release 2025-05-14; PATO:0002434, PATO:0001667 and PATO:0001872 | supports | These terms describe orientation at right angles, attachment and cuboid shape, respectively. They distinguish the relationship between planes from the outline of the group. |
| local | Local study inventory; Species names, PMID, DOI suffix, packets, tetrads and division geometry | context_only | The microscopy abstract reports both orientation and timing. Other matches include references to that study and arrangements in other organisms. |
| catalog | Cached library objects; Same terms in additional available material | context_only | Other matches mention the species or a group of eight without tying the three axes of division to individual packets in this species. |

## Limits And Additional Notes

- The Sporosarcina ureae account comes from the abstract. Individual micrographs, counts and cell lineages were unavailable for this assessment.
- Three perpendicular planes give the geometry of a cube if the daughters stay together in place through the next division. The abstract reports two or three planes and does not identify the planes in each group of eight.
- The timing of outer wall growth leaves the cause of delayed separation unresolved. The descriptions of Kytococcus and Kocuria provide morphological context only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T232914Z-sarcina-division-planes
kind: record
repository: CultureBotAI/TraitMech
title: How can eight daughter cells form a cubical packet?
started_at: '2026-12-26T23:19:13Z'
finished_at: '2026-12-26T23:29:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary abstract, two morphological
    accounts, the earlier review, the taxonomy and ontology records, and the rendered
    graphs. No independent human review took place.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In Sporosarcina ureae, new septa formed at right angles to the first. Daughter
  cells often remained together through the eight-cell stage. Three perpendicular
  planes of division can account for the cubical shape of a packet that stays attached.
  The study also records division in two planes, so the cell count alone cannot establish
  the shape.
scope:
  description: Review both graphs, all nine links, the example species and the distinction
    between observed timing and inferred geometry.
  selection: The earlier account associated cell division with packet shape. The primary
    microscopy abstract also describes how secondary septa produced four cells while
    separation remained incomplete.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000120
  exclusions:
  - target: Original micrographs and lineages of individual packets
    reason: Only the primary abstract was available in the inspected sources for Sporosarcina
      ureae.
  - target: A mechanism common to all genera with cubical packets
    reason: The two other sources describe arrangements and do not establish the division
      sequence across genera.
source:
  git_revision: 15c6cf88b0c64a95252a28c1da5eca30e703958f
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
  - path: app/dashboard/priority.json
    sha256: 001e8be8c0ac9a8105ddf357fb3d18e4cf3a96785fb6b85efb9ffc74959520a1
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 35cf157f88828a78cfea27ec0a2f6248ac2d52e6a9dda1b84ef3a7bd345d356a
    role: context
  - path: data/traits/morphology/sarcina_arrangement.yaml
    sha256: 6b0d7e4fe165e1786e1fffa9633a4179ed74ebaed0621cbe9cef1b042b8ca222
    role: target
  - path: data/traits/morphology/staphylococcus_arrangement.yaml
    sha256: ec0cf89baa1b59fccca5d0999756e959a6c9f8ea56c8c13e16f62f470d0be812
    role: context
  - path: data/traits/morphology/streptococcus_arrangement.yaml
    sha256: 48f59e696046df02e43f984acecb3b2b4f99d785451d9a2542a3d1ac7754ff13
    role: context
  - path: data/traits/morphology/tetrad_arrangement.yaml
    sha256: 3b079f5968f47d710e44ce56fb8af116e37bab9730e30452d1f872bdeddf27e9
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
  - path: history/records/sarcina_arrangement/2026-12-19T141242Z-codex-630063.yaml
    sha256: c627617e4220911741f930f889b669f1539b148b3b24fd9eb585b797408c6419
    role: context
  - path: history/records/sarcina_arrangement/2026-12-26T232336Z-codex-3049bc.yaml
    sha256: ca11443475af9079f8bf87b8676e716cf9c480f60c67c204245f900764c824cf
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
    sha256: ca3e1de2aad3b8047cf719cc31a637deec28f07e4efc8c34566215dec589eb9a
    role: context
  - path: pages/category/ecology.html
    sha256: 6884efaeef7886b487509ae101b4b61cba5b06233ce7a37891002f8e7873fac3
    role: context
  - path: pages/category/environment.html
    sha256: 3ddc232f509cafe14726c55bb4053ddd8731fa4711fbab2e5461dfff9f9e609b
    role: context
  - path: pages/category/genomics.html
    sha256: cd612d649a2ce2722fa69cf1641b54f6e9e003e256bed8cde2354392d140ff9c
    role: context
  - path: pages/category/metabolism.html
    sha256: e11e26f3d56557befd70da95bfd8ef472404f5abc6c609ddad3ea63c6bb44d66
    role: context
  - path: pages/category/morphology.html
    sha256: ab468a50665312d72b7b436c9e7bdf16d48d578d7f5f509b788959f0530be39a
    role: context
  - path: pages/category/observation.html
    sha256: 9683d157738431cf7ea31de3c8ec75b53be054840f7c8964218960edddd534e3
    role: context
  - path: pages/category/other.html
    sha256: 3c84a6c6361039c2e1ae08e8e1e07c1be989094b26b4e6ad079086daf802c311
    role: context
  - path: pages/category/physiology.html
    sha256: 963c3c4168b5f54b17103dd17967c8ec89a943d428f23c6430803d50bc45b5a5
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3e23589a26b1b792dfa5fd7efd69c214e8e32f56471eb13db4922f8ddb1d9af3
    role: context
  - path: pages/category/upper.html
    sha256: 00fb2a2b79395689b46f789af1e981d219b68a38b72aca8d4edc569048ea0a47
    role: context
  - path: pages/data/traits.json
    sha256: b9b8fe05f37305f039984afe512b705847070d1a6d6a72a1ce19131aba71cb53
    role: context
  - path: pages/graph.html
    sha256: 0c6d4d3d057fcec15f82267dd7563bafdfe7a22d843a068dc311bac92d0a9a46
    role: context
  - path: pages/index.html
    sha256: 76df050a84521eda8aa3167fc245f02bba8be14b394163ccef57c1a9cae6b0d4
    role: context
  - path: pages/map.html
    sha256: d8f0e3a2e411cb5f83954a80ed090d2ed8510612bebbec2089475a4dee1f8a9d
    role: context
  - path: pages/sequence-map.html
    sha256: 7818092a6c0e78c7bcb204f56ccb30ed83f82c7efad0d0de2cedfe0f46a7d888
    role: context
  - path: pages/traits/morphology/sarcina_arrangement.html
    sha256: 5cb9c23b51040d3a19f7e48a022964c42cf9ca6cb0a06ba17affd42f4b51324a
    role: context
  - path: pages/umap.html
    sha256: 4d0732ff1a825cf57b8dc799f7a033fefbaa6ea632bf1f1b0d4d1a7dbc1c3576
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 4c35e85c73ec6647914842b6053c95c917503108f47bd30394c1def9d86522e1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8ae1683bd7bef94cb10024011308ef72f63bbeabef97f3ec926729d82e13c7ac
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c1c5452288c80100b34509ef4db8f378f96ed8ad3c9a46c425bebb274e864eb7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9f503b4196e42cbf908e4725bbe4ada4eebd692183d0f4fa9f07452738f52289
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
    role: context
  - path: research/sarcina_arrangement-causal-research-2026-12-19.md
    sha256: 896f19bca5ef220ce6b23dcd326429c4a89a92867e6f9cbb6a4b4edb6ab42875
    role: context
  - path: research/sarcina_arrangement-causal-sources-2026-12-19.json
    sha256: 1d9789c05859b6246f0cf402750c23c13300fa5968ded5522a1d466e96b9f907
    role: context
  - path: research/sarcina_arrangement-division-research-2026-12-26.md
    sha256: 8528b98c1b84b8258a26ede6248d7df5b7c038a885026ea77cc1ad7b1497a1b8
    role: context
  - path: research/sarcina_arrangement-division-sources-2026-12-26.json
    sha256: 3ea2e410e79e4b8be0dbd8fdc646b419b6798143115fca1cb973153ac08861b8
    role: context
  - path: research/staphylococcus_arrangement-causal-research-2026-12-19.md
    sha256: 52d67238ceee875b99c5a7b09b3c662ace3e5c12b284ae523b108b539cc907a5
    role: context
  - path: research/staphylococcus_arrangement-causal-sources-2026-12-19.json
    sha256: 45b67d89a61f931225f346a969f32352e3b8388f52de06e5c82eeb1e765974c4
    role: context
  - path: research/streptococcus_arrangement-causal-research-2026-12-18.md
    sha256: f54accee5d4e8e2561ae5bea41321745069ad0b268c032d619f6e5bbdefe474d
    role: context
  - path: research/streptococcus_arrangement-causal-sources-2026-12-18.json
    sha256: 7429a02b7decac5f143de1c4a8387a9ed827a0588be3bf7afdee8effba8222cd
    role: context
  - path: research/tetrad_arrangement-causal-research-2026-12-18.md
    sha256: 21d60906a370a0b8d3d3c6b722ae3785b570d0fab85f2106d0bd4e35950cb828
    role: context
  - path: research/tetrad_arrangement-causal-sources-2026-12-18.json
    sha256: 6084f2ce4aff8d822820a1dbc11459c73b2c675159f880933daec5ff952a46bc
    role: context
  - path: reviews/structured/20261219T153821Z-tetrads-and-cubical-packets-of-cocci/review.md
    sha256: 7d5723b44ff307b864459e73cc2303b476a0472f0191c2aea67d8f95e783821f
    role: context
  - path: reviews/structured/20261219T153821Z-tetrads-and-cubical-packets-of-cocci/review.yaml
    sha256: c75890062b1009302c65ef8cd4be66e4a6eb86f92dc2c090e7bb565a7fe180d4
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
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
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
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
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/sarcina_arrangement.yaml
  target_id: traitmech:000120
  label: sarcina arrangement
  ownership_note: Check the geometry and timing of septum formation and delayed separation
    in Sporosarcina ureae. Distinguish the four-cell stage from a cubical group of
    eight.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained audit reused the existing protein records. The physical
    graph introduces no protein claim.
  target_ids:
  - traitmech:000120
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000120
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
  - traitmech:000120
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
  - traitmech:000120
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000120
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000120
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000120
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000120
  command: just validate-strict data/traits/morphology/sarcina_arrangement.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies the example.
  target_ids:
  - traitmech:000120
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
  - traitmech:000120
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
    definition and hierarchy are unchanged. The new graph links six nodes in one component.
    The two graphs are separate accounts.
  target_ids:
  - traitmech:000120
  command: .venv/bin/python .temp/causal-20261210/packet-division-m5-v1733/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the microscopy abstract, the two passages describing packet shape,
    the species label and the definitions of division, orientation, attachment and
    the shape of the group.
  target_ids:
  - traitmech:000120
  command: .venv/bin/python .temp/causal-20261210/packet-division-m5-v1733/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Both graphs match the rendered page, including the physical driver and
    the evidence on each edge. The protein report, other records and discussion index
    are unchanged.
  target_ids:
  - traitmech:000120
  command: .venv/bin/python .temp/causal-20261210/packet-division-m5-v1733/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000120
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 93 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000120
  command: .venv/bin/python .temp/causal-20261210/packet-division-m5-v1733/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 953 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. The species label matches the
    NCBI Taxonomy XML and the local ontology.
  target_ids:
  - traitmech:000120
  command: .venv/bin/python .temp/causal-20261210/packet-division-m5-v1733/resolve.py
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
  - traitmech:000120
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the sarcina arrangement row changed. The queue counts
    the description and the physical explanation as two components.
  target_ids:
  - traitmech:000120
  command: .venv/bin/python .temp/causal-20261210/packet-division-m5-v1733/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/sarcina_arrangement.yaml
  locator: Causal graphs and canonical example
  accessed_at: '2026-12-26T23:29:14Z'
  support: supports
  summary: The first graph distinguishes a packet from the shape of its members. The
    second gives a physical account of the three-plane case in Sporosarcina ureae.
  snapshot_sha256: 6b0d7e4fe165e1786e1fffa9633a4179ed74ebaed0621cbe9cef1b042b8ca222
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261219T153821Z-tetrads-and-cubical-packets-of-cocci/review.yaml
  locator: Earlier assessment of the four-cell and eight-cell stages
  accessed_at: '2026-12-26T23:29:14Z'
  support: context_only
  summary: The earlier review noted that a tetrad might be part of a larger packet
    and that daughter cells sometimes remained together until the eight-cell stage.
  snapshot_sha256: c75890062b1009302c65ef8cd4be66e4a6eb86f92dc2c090e7bb565a7fe180d4
- evidence_id: planes
  kind: primary_source
  reference: DOI:10.1139/m80-036
  locator: PubMed abstract, PMID 7407705. First sentence and final three sentences.
  accessed_at: '2026-12-26T23:29:14Z'
  support: supports
  summary: Beveridge observed two or three perpendicular planes of division. Secondary
    septa produced a tetrad. Separation often remained incomplete through the eight-cell
    stage.
  snapshot_sha256: 78e25762e8f0583788d849f0f9234a7e68dfa94c8363ecac808c4154bdf4dedf
- evidence_id: kytotype
  kind: primary_source
  reference: DOI:10.4056/sigs.761
  locator: PMC3035214, paragraph describing the shape and arrangement of Kytococcus
    sedentarius cells near Figure 2.
  accessed_at: '2026-12-26T23:29:14Z'
  support: context_only
  summary: A tetrad can form part of a cubical packet. This describes the group without
    establishing the division sequence.
  snapshot_sha256: d0ecd57115afccf04efacb60f379e64297d8a3b877fc97ca0bd0e553e6018076
- evidence_id: groupreview
  kind: authority
  reference: DOI:10.7759/cureus.731
  locator: PMC5017880, paragraph listing arrangements in Kocuria.
  accessed_at: '2026-12-26T23:29:14Z'
  support: context_only
  summary: The review distinguishes tetrads, cubical groups of eight and irregular
    clusters. It supplies the morphological definition.
  snapshot_sha256: 9586043fe6151eb600aa1b3b4a1ae9d485ef25b18c49ed99168bbb43ea2da75b
- evidence_id: groupnames
  kind: authority
  reference: source:ncbi:taxonomy-cocci-packets-clusters-xml
  locator: NCBI Taxonomy XML, taxon 1571.
  accessed_at: '2026-12-26T23:29:14Z'
  support: supports
  summary: The species name and identifier agree with the example from the microscopy
    study.
  snapshot_sha256: e0ec338ea7a686b0aa5604e0a946f584318d2a56d9f6a33b4a8ac09c1133e21d
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:1571
  accessed_at: '2026-12-26T23:29:14Z'
  support: supports
  summary: The local ontology lists Sporosarcina ureae as the species name. Sarcina
    ureae and Planosarcina ureae are related synonyms.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: division
  kind: authority
  reference: GO:0051301
  locator: Gene Ontology release 2026-07-26, term and definition
  accessed_at: '2026-12-26T23:29:14Z'
  support: supports
  summary: Cell division can occur with or without physical separation of the daughters.
    The study supplies the timing.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: shape
  kind: authority
  reference: PATO release 2025-05-14
  locator: PATO:0002434, PATO:0001667 and PATO:0001872
  accessed_at: '2026-12-26T23:29:14Z'
  support: supports
  summary: These terms describe orientation at right angles, attachment and cuboid
    shape, respectively. They distinguish the relationship between planes from the
    outline of the group.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: local
  kind: search
  reference: Local study inventory
  locator: Species names, PMID, DOI suffix, packets, tetrads and division geometry
  accessed_at: '2026-12-26T23:29:14Z'
  support: context_only
  summary: The microscopy abstract reports both orientation and timing. Other matches
    include references to that study and arrangements in other organisms.
  snapshot_sha256: ec461bd50aa10ab34284d67a0962822bfd321f03e5add4cfd5b7b1c1e51d961d
  search_scope: Searched 4,966 text layers including hidden and ignored sources. There
    were 11 matches, 207 short texts and 71 excluded files. No optical character recognition.
- evidence_id: catalog
  kind: search
  reference: Cached library objects
  locator: Same terms in additional available material
  accessed_at: '2026-12-26T23:29:14Z'
  support: context_only
  summary: Other matches mention the species or a group of eight without tying the
    three axes of division to individual packets in this species.
  snapshot_sha256: a3a318a466ce6a4d5ddb1f2fbc950cb241dcc0e0b860ae1198010622c17fc868
  search_scope: Searched 1,487 additional local objects with three matches. Excluded
    175 uncached objects, 245 in other formats and 83 duplicates of worktree sources.
    Fifteen texts were short.
assessments:
- assessment_id: criterion
  area: identity
  topic: What makes a group a sarcina arrangement?
  outcome: supported
  summary: The literature distinguishes a cubical group of cocci from an isolated
    tetrad or an irregular cluster. In Kytococcus a tetrad can also be part of a cubical
    packet. Neither the individual cell shape nor a count of four establishes the
    larger arrangement.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - record
  - prior
  - kytotype
  - groupreview
- assessment_id: tetrad
  area: graph
  topic: What produced the four-cell stage?
  outcome: supported
  summary: The first septum closed and new perpendicular septa formed. The abstract
    explicitly connects those secondary septa to the tetrad. The study observed division
    in two or three planes, so a tetrad by itself cannot establish use of a third
    plane.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - planes
  - record
- assessment_id: connection
  area: graph
  topic: Why could the descendants remain together?
  outcome: supported
  summary: Separation was incomplete while the regularly structured outer layer grew
    inward at the first division plane. The study often found an eight-cell packet
    by the time separation finished. These observations support continued attachment
    across successive rounds of division. They leave the molecular basis and the cause
    of the delay open.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - planes
  - record
  - prior
- assessment_id: geometry
  area: graph
  topic: How does a cubical packet follow from the division sequence?
  outcome: supported
  summary: In the three-plane case, a third division of each member of the tetrad
    places daughters in two layers of four. Continued attachment holds those layers
    in one packet. Both conditions enter the physical driver. The final step is a
    geometric inference from the reported angles and the delay in separation.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - planes
  - record
  - shape
- assessment_id: limits
  area: scope
  topic: Did every packet of eight arise this way?
  outcome: supported
  summary: The abstract gives no division pattern for each observed group of eight.
    Counts alone cannot exclude a flat arrangement. The descriptions of Kytococcus
    and Kocuria support the shape criterion only.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - planes
  - kytotype
  - groupreview
  - local
  - catalog
- assessment_id: support
  area: evidence
  topic: Which material supports the links?
  outcome: supported
  summary: All eight citations on the six physical links match passages in the same
    primary abstract. Repeated use of the observation about angles supplies one observation.
    The two descriptions from other genera support the three retained morphology links.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - planes
  - record
  - kytotype
  - groupreview
- assessment_id: terms
  area: grounding
  topic: How specific are the labels?
  outcome: supported
  summary: The species label agrees in both taxonomy sources. Cell division, attachment,
    perpendicular orientation and group shape keep separate identifiers. The four-cell
    stage and division in three planes before separation require descriptions that
    include timing. The abstract identifies no protein as a driver.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - planes
  - groupnames
  - taxonomy
  - division
  - shape
- assessment_id: roles
  area: consistency
  topic: How do the two accounts fit together?
  outcome: supported
  summary: The morphology graph retains the type description and the review. The physical
    graph follows the septation sequence for the canonical example. Each physical
    node leads to the trait. The association with outer layer growth preserves the
    limit of the timing evidence.
  target_ids:
  - traitmech:000120
  evidence_ids:
  - record
  - prior
  - planes
  - kytotype
  - groupreview
findings: []
actions: []
links:
- research/sarcina_arrangement-division-sources-2026-12-26.json
- research/sarcina_arrangement-division-research-2026-12-26.md
- history/records/sarcina_arrangement/2026-12-26T232336Z-codex-3049bc.yaml
- reviews/structured/20261219T153821Z-tetrads-and-cubical-packets-of-cocci/review.yaml
limitations:
- The Sporosarcina ureae account comes from the abstract. Individual micrographs,
  counts and cell lineages were unavailable for this assessment.
- Three perpendicular planes give the geometry of a cube if the daughters stay together
  in place through the next division. The abstract reports two or three planes and
  does not identify the planes in each group of eight.
- The timing of outer wall growth leaves the cause of delayed separation unresolved.
  The descriptions of Kytococcus and Kocuria provide morphological context only.
tags:
- microbiology
- cell-division
- microscopy
- physical-mechanism
```
