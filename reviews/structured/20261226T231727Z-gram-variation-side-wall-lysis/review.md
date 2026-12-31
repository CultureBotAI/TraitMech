# How did side wall damage change the mix of Gram reactions?

- Review: 20261226T231727Z-gram-variation-side-wall-lysis
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T23:10:11Z
- Finished UTC: 2026-12-26T23:17:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In the group that included Arthrobacter globiformis, the later increase in negative staining reflected lysis of nondividing cells through side wall lesions. The affected cells still looked like rods. The earlier negative subset included cells that had begun to form a septum. The evidence supports a physical explanation for the later change in the mixture.

## Scope And Provenance

Review the two new causal links, three passages, the taxon and the limits of the growth stage comparison.

Selection: The descriptive graph locates damage in different parts of different cells. The study also explicitly attributes the change in the negative fraction to lysis of nondividing cells.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4dc9d702a7d2648900305f796d113e7384efe561.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000700 | data/traits/morphology/gram_variable.yaml | maintained | gram variable |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000700 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000700 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000700 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000700 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000700 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000700 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000700 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000700 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000700 | The maintained audit reused the existing protein records. The physical graph introduces no protein claim. |
| ground nodes | passed | True | METPO:1000700 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000700 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000700 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000700 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000700 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000700 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000700 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000700 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000700 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000700 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000700 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | METPO:1000700 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | METPO:1000700 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000700 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000700 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the example. |
| discussion and provenance tests | passed | True | METPO:1000700 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000700 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The new graph links three nodes in one component. The two graphs are separate accounts. |
| source check | passed | True | METPO:1000700 | Checked the two stages described in the abstract, the separate comparison of colors in one cell and the definitions of cytolysis and structural damage. |
| product comparison | passed | True | METPO:1000700 | The new graph, including the driver and both edge citations, matches the rendered page. The overview, protein report, other records and discussion index are unchanged. |
| qc | passed | True | METPO:1000700 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000700 | The 95 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | METPO:1000700 | All 953 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. The species label matches the NCBI Taxonomy XML and the local ontology. |
| Corpus priority tests | failed | False | METPO:1000700 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000700 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Gram variable row changed. The queue counts the existing classification and the new physical explanation as two components. |

## Scientific And Domain Assessments

### Where must the two reactions occur?

identity: supported. Targets: METPO:1000700.

The defining contrast is between cells in one culture. A single cell with two differently staining regions does not establish this contrast.

### What connects the lesions to lysis?

graph: supported. Targets: METPO:1000700.

Beveridge specifically attributes lysis of nondividing cells to side wall lesions. This statement identifies a physical cause and the cells affected. It does not specify what damaged the wall.

### Why did the negative fraction increase?

graph: supported. Targets: METPO:1000700.

The author reports that the lysed cells kept their rod shape and stained negative. The study attributes the later increase to these cells. The cultures already showed mixed reactions during exponential growth.

### Does this explain the first appearance of variable staining?

scope: supported. Targets: METPO:1000700.

The earlier negative subset had begun to form septa and was fragile at the division site. The paper describes side wall lesions in nondividing cells later. The graph covers only the later contribution.

### Can the ranges be used to estimate the change in Arthrobacter globiformis?

evidence: supported. Targets: METPO:1000700.

The abstract reports 10 to 30% negative cells in mid-exponential growth and 15 to 40% by stationary phase for a group that included this species. Neither range gives a starting or final value for one culture. The local search yielded no separate estimate for this species.

### What was identified directly?

grounding: supported. Targets: METPO:1000700.

The study names cell lysis, which supports GO:0019835. The lesion state describes a location and the affected subset. Generic damage alone would lose both details. The existing taxon resolves at species rank.

### How do the two graphs fit together?

consistency: supported. Targets: METPO:1000700.

The measurement graph retains the associations for both stages. The additional graph follows a causal path from side wall lesions through lysis to the change in the mixed reaction. All three nodes lead to the record trait.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/gram_variable.yaml; Two graphs and the culture-level criterion | supports | The new graph explains the later change in the proportion of negative cells. The original graph describes how to recognize the mixed reaction. |
| prior | reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.yaml; Previous review of variability within a culture | context_only | The earlier review distinguished side wall damage from fragility in septating cells. It kept the reported ranges at group level. |
| variation | DOI:10.1128/jb.172.3.1609-1620.1990; PubMed abstract, PMID 1689718. The group that includes Arthrobacter, from mid-exponential growth through stationary phase. | supports | Beveridge attributes the later increase in negative cells to lysis of nondividing cells through lesions in their side walls. The earlier negative subset had begun to form septa. |
| rodcontrast | DOI:10.1128/jb.114.1.378-389.1973; PubMed abstract, PMID 4121451. Reaction of the two regions of a transitional cell. | context_only | Ward and Claus observed two staining reactions in different parts of the same cell. This observation alone cannot show that different cells of a culture stained differently. |
| gramtaxa | source:ncbi:taxonomy-gram-reactions-four-species-xml; NCBI Taxonomy XML, taxon 1665. | supports | The name and species identifier for Arthrobacter globiformis agree with the example. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:1665 | supports | The local ontology confirms the species rank and name Arthrobacter globiformis. |
| cytolysis | GO:0019835; Gene Ontology release 2026-07-26, term and definition | supports | Cytolysis describes cell rupture with loss of cytoplasm. The study reports cell lysis. The term makes no claim about an enzyme. |
| damage | PATO:0001020; PATO release 2025-05-14, terms PATO:0001020 and PATO:0001167 | context_only | These terms describe damage in general. The graph specifies where the lesions occurred and which cells were affected. |
| local | Local study inventory; Study identifiers, species names, growth phase, division sites and wall lesions | context_only | The relevant abstract attributes the change to lysis. Other matches include study organisms, measurement terms and references to unrelated growth stages. |
| catalog | Local library; Same terms in additional cached material | context_only | The library matches included a methodological citation of the microscopy paper, bacterial descriptions and the ontology entry. They did not supply independent age-specific measurements of the negative fraction. |

## Limits And Additional Notes

- The two articles were assessed from PubMed abstracts. This review did not examine the original micrographs or counts.
- The percentages describe a group of species. They cannot give a change for any one species or culture.
- The reported mechanism covers the later change in the negative fraction with the modified stain. It leaves the cause of the lesions and the origin of the earlier mixed response unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T231727Z-gram-variation-side-wall-lysis
kind: record
repository: CultureBotAI/TraitMech
title: How did side wall damage change the mix of Gram reactions?
started_at: '2026-12-26T23:10:11Z'
finished_at: '2026-12-26T23:17:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the two abstracts, the earlier review,
    the ontology entries and the new graph. No independent human review took place.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In the group that included Arthrobacter globiformis, the later increase in
  negative staining reflected lysis of nondividing cells through side wall lesions.
  The affected cells still looked like rods. The earlier negative subset included
  cells that had begun to form a septum. The evidence supports a physical explanation
  for the later change in the mixture.
scope:
  description: Review the two new causal links, three passages, the taxon and the
    limits of the growth stage comparison.
  selection: The descriptive graph locates damage in different parts of different
    cells. The study also explicitly attributes the change in the negative fraction
    to lysis of nondividing cells.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000700
  exclusions:
  - target: Independent assessment of every link in the classification graph
    reason: The prior review assessed the existing links. The causal graph draws both
      links from the primary microscopy study.
  - target: Image interpretation or reanalysis of individual cultures
    reason: The available abstracts give group ranges and describe the affected cells.
      They do not provide the original micrographs or counts by culture.
source:
  git_revision: 4dc9d702a7d2648900305f796d113e7384efe561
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
    sha256: dca58e9741900da794f8ef5b21f4f853e996ba6b3b0ae94f76523732439f1172
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 98c2e5a21711ed62acfb2af3a02d80432335edcb9109b8910505e150cd6b5c13
    role: context
  - path: data/traits/morphology/gram_negative.yaml
    sha256: c21ee6c12ae06a9baf002bbb3b0ab80c3210113bbbf30c688a62c44654234793
    role: context
  - path: data/traits/morphology/gram_positive.yaml
    sha256: 8f566864d7f522273d2fb37ab98c96d210d998f8c06a155e1adc0cea2742b325
    role: context
  - path: data/traits/morphology/gram_stain.yaml
    sha256: 73880e17b788dea387646b3142d6a2c3b51cd15f577e9f95fe72683e16144f95
    role: context
  - path: data/traits/morphology/gram_variable.yaml
    sha256: 2ded2331a71e1bd75ef22d2883be255bd46d0d7ff76290676fb9f63774647024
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
  - path: history/records/gram_variable/2026-12-19T123922Z-codex-c7e38b.yaml
    sha256: bc968d5e5dc6b1a6220b442f4415a695b2cc47f950a453d892e5ac0d1886a978
    role: context
  - path: history/records/gram_variable/2026-12-26T231156Z-codex-d7e36c.yaml
    sha256: d07be4e8b3db1b06b4c81e593d52c75897d32241c4067a1bbeafe9d1dbc7c08a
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
    sha256: 51a27374089a3e801e1d5911dd4a2042397f5774a015cc0b29386d6b504f8647
    role: context
  - path: pages/category/ecology.html
    sha256: 6d20b7e47e31923cf69f8e238f09ff37a9a20bbdf58e8edfbf669d440d58ca68
    role: context
  - path: pages/category/environment.html
    sha256: c96ed7ff144bbf30ac7383bc29eced8d3fe01a3f74a186a69111ed86e9446558
    role: context
  - path: pages/category/genomics.html
    sha256: 3eb88ae49835f3fd557a4ecfefb7a81bf2283fcff0cc43670a158b5fa849e633
    role: context
  - path: pages/category/metabolism.html
    sha256: fd4b12cec5c5e4af629fb744f3eb8165a033d01d84758c1754b6dc1f1bae562f
    role: context
  - path: pages/category/morphology.html
    sha256: c8f427ed5baf8e4aec77423b5f1219d8b5df972eaa60492e0ccdc405ad5e41e6
    role: context
  - path: pages/category/observation.html
    sha256: 0d43098b304ca7d2a6d85c69574aee538af7b262f4c7564be835397e7cf7a19a
    role: context
  - path: pages/category/other.html
    sha256: ba99aecdc0bbaf514e14c44fa41b463779f0f7e310e08f760881a8da92cbedea
    role: context
  - path: pages/category/physiology.html
    sha256: 8575c2715e21bb02e83d02401c57087eb45cb8111ee7ac07a8e3ac7a07896dee
    role: context
  - path: pages/category/quantitative_property.html
    sha256: ccba53048c76f8b39e7e23e81142afdbe6bf7f5def9f72a2d6156f85bf1fe2f6
    role: context
  - path: pages/category/upper.html
    sha256: 3662874b2cc89c7c85eae3a084fa3f5fb4a6132f566d87cd52061b6e0e4d6415
    role: context
  - path: pages/data/traits.json
    sha256: a4f13a1f08cf9363559943bc12526a73e108f9c0fa1f5caab0b38c62dc6604d1
    role: context
  - path: pages/graph.html
    sha256: d9eb264b86a30c5dbbd6e9509899f844fa09922e7700f7168c795d59eb14b62c
    role: context
  - path: pages/index.html
    sha256: 5c1c3af973d7e81a61dcaed1db9fd13c43133f35428318e2e8aad835aa20d2a5
    role: context
  - path: pages/map.html
    sha256: f60b70d7190eefbecf9a75e689963ed464f132f4b630658901ba0b6269db8e37
    role: context
  - path: pages/sequence-map.html
    sha256: 824b8e7469cd307f33418212ef5399014097d084a22cd487fb47dcdf43ef3ee7
    role: context
  - path: pages/traits/morphology/gram_variable.html
    sha256: d981a13784a0ab239c5e99837e07b20fe13f622f4cb933cb632241a53c2823c8
    role: context
  - path: pages/umap.html
    sha256: 6c1f1a887c80549fa06c08a68e4e413cfa2d768a721078c3972786d7b8fa1e82
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 278475e7b33abc7d416bf9c91f2d98655c82b839def9644da209edd353173b37
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cd2088d9bbc0bf8cc212837989f359b5fb0523874647df4fa96e77a5b1b320be
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e45d88cf69c41e56bb0a8901e6ee93a79c82f9dc0b82a84bee82427f991954ac
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 47aedeeeb52e92be05fa8ab905c317fa58ed121cfcdaaaddd1df73555bf15981
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
    role: context
  - path: research/gram_negative-causal-research-2026-12-19.md
    sha256: a8c2bad377383fc3435fbc3cb57bd7216354d11dadf826a7e115a5945a424e17
    role: context
  - path: research/gram_negative-causal-sources-2026-12-19.json
    sha256: 71c1d6cdd0e767cd45b38f74ac32a93ede3ffa7630a29f9c60b25dfabf43c9c2
    role: context
  - path: research/gram_positive-causal-research-2026-12-19.md
    sha256: 93a98ab2a0343a2a830668fa8e5f02cea42116c9b06026a7342cffc550f42657
    role: context
  - path: research/gram_positive-causal-sources-2026-12-19.json
    sha256: add409348fc16e14f23c743249b03afd465c2e89e58d2799cdf5f019b07d29e4
    role: context
  - path: research/gram_stain-causal-research-2026-12-26.md
    sha256: ec171c594a1e0e09e7e968dd991fac1df597af3f1816ee63d121988afa8d24f3
    role: context
  - path: research/gram_stain-causal-sources-2026-12-26.json
    sha256: d00e5fd94bcc3076f3f7aab27603c9235e9375b07df1f33525ac02bffee29532
    role: context
  - path: research/gram_stain-marker-research-2026-12-26.md
    sha256: 683e1b3dc8897e243f2cf28c3c29812201faf2bd10dee0cadbfc07a97569fffa
    role: context
  - path: research/gram_stain-marker-sources-2026-12-26.json
    sha256: 8edc723c8120ceb755885db7eb6ac1d0b36426a8fdddf2a72022b2af141cb258
    role: context
  - path: research/gram_variable-causal-research-2026-12-19.md
    sha256: ca1877ec7ee49095fb115504b9937834ddd0b321ab37daf79a04abddc476cbee
    role: context
  - path: research/gram_variable-causal-sources-2026-12-19.json
    sha256: 0cf1efce5e5912b3ff2381789985ef1a38fa21961f70617323786289a594e492
    role: context
  - path: research/gram_variable-lysis-research-2026-12-26.md
    sha256: 67233d981d69a9850b5ea0c8335654bcee807a706043c0ccedd1f0439a7574db
    role: context
  - path: research/gram_variable-lysis-sources-2026-12-26.json
    sha256: 85bcd1548828400753b08b4f51edd2fc0c21edefc26ec7e06a748439563581d1
    role: context
  - path: reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.md
    sha256: 31ac2fbd8c35838a40d60acb3d03a0d3d9ac99a5e47358f626041a4eb2f25d0d
    role: context
  - path: reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.yaml
    sha256: d3002108c111b7087653baf7d3b20842688987ec986f12521c89bca4470ae533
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
  path: data/traits/morphology/gram_variable.yaml
  target_id: METPO:1000700
  label: gram variable
  ownership_note: Evaluate the side wall lesions and lysis reported for nondividing
    cells. Separate the later change in the mixture of stain reactions from the earlier
    division site observations.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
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
  - METPO:1000700
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000700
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
  - METPO:1000700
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
  - METPO:1000700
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
  - METPO:1000700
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
  - METPO:1000700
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
  - METPO:1000700
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000700
  command: just validate-strict data/traits/morphology/gram_variable.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies the example.
  target_ids:
  - METPO:1000700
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
  - METPO:1000700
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
    definition and hierarchy are unchanged. The new graph links three nodes in one
    component. The two graphs are separate accounts.
  target_ids:
  - METPO:1000700
  command: .venv/bin/python .temp/causal-20261210/mixed-staining-lysis-m5-v1732/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the two stages described in the abstract, the separate comparison
    of colors in one cell and the definitions of cytolysis and structural damage.
  target_ids:
  - METPO:1000700
  command: .venv/bin/python .temp/causal-20261210/mixed-staining-lysis-m5-v1732/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The new graph, including the driver and both edge citations, matches the
    rendered page. The overview, protein report, other records and discussion index
    are unchanged.
  target_ids:
  - METPO:1000700
  command: .venv/bin/python .temp/causal-20261210/mixed-staining-lysis-m5-v1732/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - METPO:1000700
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 95 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000700
  command: .venv/bin/python .temp/causal-20261210/mixed-staining-lysis-m5-v1732/inspect_final.py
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
  - METPO:1000700
  command: .venv/bin/python .temp/causal-20261210/mixed-staining-lysis-m5-v1732/resolve.py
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
  - METPO:1000700
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Gram variable row changed. The queue counts the
    existing classification and the new physical explanation as two components.
  target_ids:
  - METPO:1000700
  command: .venv/bin/python .temp/causal-20261210/mixed-staining-lysis-m5-v1732/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/gram_variable.yaml
  locator: Two graphs and the culture-level criterion
  accessed_at: '2026-12-26T23:17:27Z'
  support: supports
  summary: The new graph explains the later change in the proportion of negative cells.
    The original graph describes how to recognize the mixed reaction.
  snapshot_sha256: 2ded2331a71e1bd75ef22d2883be255bd46d0d7ff76290676fb9f63774647024
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.yaml
  locator: Previous review of variability within a culture
  accessed_at: '2026-12-26T23:17:27Z'
  support: context_only
  summary: The earlier review distinguished side wall damage from fragility in septating
    cells. It kept the reported ranges at group level.
  snapshot_sha256: d3002108c111b7087653baf7d3b20842688987ec986f12521c89bca4470ae533
- evidence_id: variation
  kind: primary_source
  reference: DOI:10.1128/jb.172.3.1609-1620.1990
  locator: PubMed abstract, PMID 1689718. The group that includes Arthrobacter, from
    mid-exponential growth through stationary phase.
  accessed_at: '2026-12-26T23:17:27Z'
  support: supports
  summary: Beveridge attributes the later increase in negative cells to lysis of nondividing
    cells through lesions in their side walls. The earlier negative subset had begun
    to form septa.
  snapshot_sha256: fd45f5d46c4ec180dcee695899e0992a599772899e8b748ddc27599cd019ff15
- evidence_id: rodcontrast
  kind: primary_source
  reference: DOI:10.1128/jb.114.1.378-389.1973
  locator: PubMed abstract, PMID 4121451. Reaction of the two regions of a transitional
    cell.
  accessed_at: '2026-12-26T23:17:27Z'
  support: context_only
  summary: Ward and Claus observed two staining reactions in different parts of the
    same cell. This observation alone cannot show that different cells of a culture
    stained differently.
  snapshot_sha256: 4a74a6eaebdd9b681a217c37bbf000825ca165b6eba4f1377c7fd1512e26867b
- evidence_id: gramtaxa
  kind: authority
  reference: source:ncbi:taxonomy-gram-reactions-four-species-xml
  locator: NCBI Taxonomy XML, taxon 1665.
  accessed_at: '2026-12-26T23:17:27Z'
  support: supports
  summary: The name and species identifier for Arthrobacter globiformis agree with
    the example.
  snapshot_sha256: fc6c3d0760c8f69e361bc2d5a27c251a2fa76a9b9330c28d258475622267d07d
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:1665
  accessed_at: '2026-12-26T23:17:27Z'
  support: supports
  summary: The local ontology confirms the species rank and name Arthrobacter globiformis.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: cytolysis
  kind: authority
  reference: GO:0019835
  locator: Gene Ontology release 2026-07-26, term and definition
  accessed_at: '2026-12-26T23:17:27Z'
  support: supports
  summary: Cytolysis describes cell rupture with loss of cytoplasm. The study reports
    cell lysis. The term makes no claim about an enzyme.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: damage
  kind: authority
  reference: PATO:0001020
  locator: PATO release 2025-05-14, terms PATO:0001020 and PATO:0001167
  accessed_at: '2026-12-26T23:17:27Z'
  support: context_only
  summary: These terms describe damage in general. The graph specifies where the lesions
    occurred and which cells were affected.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: local
  kind: search
  reference: Local study inventory
  locator: Study identifiers, species names, growth phase, division sites and wall
    lesions
  accessed_at: '2026-12-26T23:17:27Z'
  support: context_only
  summary: The relevant abstract attributes the change to lysis. Other matches include
    study organisms, measurement terms and references to unrelated growth stages.
  snapshot_sha256: 3f8464c223fce97b4ba4cfd7147abbb03d61a11fa99004775f22d171acbc2c25
  search_scope: Searched 4,966 text layers in local sources including hidden and ignored
    inputs. There were 18 hits and 71 excluded files. This covered text layers without
    optical character recognition.
- evidence_id: catalog
  kind: search
  reference: Local library
  locator: Same terms in additional cached material
  accessed_at: '2026-12-26T23:17:27Z'
  support: context_only
  summary: The library matches included a methodological citation of the microscopy
    paper, bacterial descriptions and the ontology entry. They did not supply independent
    age-specific measurements of the negative fraction.
  snapshot_sha256: cca11aa1acd71d30d4010a32c7a2e07ebb2e94c7631ca93fd613a4a319dbb2d9
  search_scope: Searched 1,487 additional local objects with eight matches. Excluded
    175 uncached objects, 245 in other formats and 83 duplicates of worktree sources.
assessments:
- assessment_id: criterion
  area: identity
  topic: Where must the two reactions occur?
  outcome: supported
  summary: The defining contrast is between cells in one culture. A single cell with
    two differently staining regions does not establish this contrast.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - record
  - prior
  - variation
  - rodcontrast
- assessment_id: lesions
  area: graph
  topic: What connects the lesions to lysis?
  outcome: supported
  summary: Beveridge specifically attributes lysis of nondividing cells to side wall
    lesions. This statement identifies a physical cause and the cells affected. It
    does not specify what damaged the wall.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - variation
  - record
- assessment_id: mixture
  area: graph
  topic: Why did the negative fraction increase?
  outcome: supported
  summary: The author reports that the lysed cells kept their rod shape and stained
    negative. The study attributes the later increase to these cells. The cultures
    already showed mixed reactions during exponential growth.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - variation
  - record
- assessment_id: timing
  area: scope
  topic: Does this explain the first appearance of variable staining?
  outcome: supported
  summary: The earlier negative subset had begun to form septa and was fragile at
    the division site. The paper describes side wall lesions in nondividing cells
    later. The graph covers only the later contribution.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - variation
  - prior
  - record
- assessment_id: ranges
  area: evidence
  topic: Can the ranges be used to estimate the change in Arthrobacter globiformis?
  outcome: supported
  summary: The abstract reports 10 to 30% negative cells in mid-exponential growth
    and 15 to 40% by stationary phase for a group that included this species. Neither
    range gives a starting or final value for one culture. The local search yielded
    no separate estimate for this species.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - variation
  - gramtaxa
  - taxonomy
  - local
  - catalog
- assessment_id: terms
  area: grounding
  topic: What was identified directly?
  outcome: supported
  summary: The study names cell lysis, which supports GO:0019835. The lesion state
    describes a location and the affected subset. Generic damage alone would lose
    both details. The existing taxon resolves at species rank.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - variation
  - cytolysis
  - damage
  - gramtaxa
  - taxonomy
- assessment_id: separation
  area: consistency
  topic: How do the two graphs fit together?
  outcome: supported
  summary: The measurement graph retains the associations for both stages. The additional
    graph follows a causal path from side wall lesions through lysis to the change
    in the mixed reaction. All three nodes lead to the record trait.
  target_ids:
  - METPO:1000700
  evidence_ids:
  - record
  - prior
  - variation
findings: []
actions: []
links:
- research/gram_variable-lysis-sources-2026-12-26.json
- research/gram_variable-lysis-research-2026-12-26.md
- history/records/gram_variable/2026-12-26T231156Z-codex-d7e36c.yaml
- reviews/structured/20261219T140155Z-mixed-gram-reactions-within-one-culture/review.yaml
limitations:
- The two articles were assessed from PubMed abstracts. This review did not examine
  the original micrographs or counts.
- The percentages describe a group of species. They cannot give a change for any one
  species or culture.
- The reported mechanism covers the later change in the negative fraction with the
  modified stain. It leaves the cause of the lesions and the origin of the earlier
  mixed response unresolved.
tags:
- microbiology
- gram-variability
- microscopy
- physical-mechanism
```
