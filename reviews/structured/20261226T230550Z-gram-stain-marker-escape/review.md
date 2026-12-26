# What does the escape of a Gram stain marker show?

- Review: 20261226T230550Z-gram-stain-marker-escape
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T22:58:35Z
- Finished UTC: 2026-12-26T23:05:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Beveridge and Davies saw the labeled complex leave through small openings in some Escherichia coli cells. Bacillus subtilis retained one deposit even after the surface deposit dissolved. These observations explain one route of marker loss in the modified stain. They leave the fraction lost by this route unresolved.

## Scope And Provenance

Check the two physical links, three excerpts, two bacterial examples and the boundary between the modified stain and conventional classification.

Selection: The existing classification describes detachment of the outer membrane alongside loss of the marker. A separate observation reports the marker passing through openings.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 901de6ba7c7e58ab1fef1274d9b83811223b6286.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000697 | data/traits/morphology/gram_stain.yaml | maintained | gram stain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000697 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000697 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000697 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000697 | The maintained audit reused the existing protein records. The physical graph introduces no protein claim. |
| ground nodes | passed | True | METPO:1000697 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000697 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000697 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000697 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000697 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000697 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000697 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000697 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | METPO:1000697 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | METPO:1000697 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000697 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000697 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies both examples. |
| discussion and provenance tests | passed | True | METPO:1000697 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000697 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The new graph links three nodes in one component. The two graphs are separate accounts. |
| source check | passed | True | METPO:1000697 | Checked the direct observation of marker escape, the contrast in retention, the chemistry of the precipitates and the optical observations of dye uptake. |
| product comparison | passed | True | METPO:1000697 | The new graph, including the driver and both edge citations, matches the rendered page. The overview, protein report, other records and discussion index are unchanged. |
| qc | passed | True | METPO:1000697 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000697 | The 95 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | METPO:1000697 | All 953 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. Both species labels match the NCBI Taxonomy XML and the local ontology. |
| Corpus priority tests | failed | False | METPO:1000697 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000697 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Gram stain row changed. The queue counts the existing classification and the new physical explanation as two components. |

## Scientific And Domain Assessments

### What result does the graph explain?

identity: supported. Targets: METPO:1000697.

The parent trait concerns retention of the primary stain. The microscopy study reports where a labeled complex remained or escaped. Neither endpoint assigns a wall type to a cell.

### What directly links an opening to loss of the marker?

graph: supported. Targets: METPO:1000697.

The authors saw both the marker and debris pass through gaps in the wall and plasma membrane. This identifies an exit route in the affected cells. Outer membrane detachment alone would show only that the two events occurred together.

### How does marker escape affect the observed reaction?

graph: supported. Targets: METPO:1000697.

Material that escapes leaves less stain associated with the cell. Escherichia coli lost the surface and cellular deposits. Bacillus subtilis retained the latter after surface material disappeared. The comparison distinguishes loss of the two deposits without assigning all cellular loss to the openings.

### How far can the observations be generalized?

scope: supported. Targets: METPO:1000697.

The primary study substituted a platinum compound for iodine. The related chemistry justifies tracking the marker, while the optical work places free crystal violet in the wall over the interval examined. Passage of free dye through the plasma membrane remains outside the graph.

### Which species support the comparison?

grounding: supported. Targets: METPO:1000697.

The two existing examples match the species in the microscopy abstract and both taxonomy resources. The record does not assign the leakage observation to Bacillus subtilis. The two states describe particular observations and carry explanations for their local labels.

### What can the archived material establish?

evidence: supported. Targets: METPO:1000697.

The penultimate sentence of the microscopy abstract explicitly reports leakage. It gives no count of affected cells or fraction of stain lost by that route. The local text searches supplied no further measurement.

### Why are there two components in the queue?

consistency: supported. Targets: METPO:1000697.

The conventional classification and physical case appear as separate graphs. Every node in the physical graph has a directed path to the parent trait. The earlier graph and all three child records remain unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/gram_stain.yaml; Gram stain, both graphs and the two example species | supports | The new graph covers marker loss. The existing graph describes the conventional colors. |
| prior | reviews/structured/20261226T110006Z-gram-stain-color-and-envelope/review.yaml; Prior assessment of the envelope comparison | context_only | The earlier assessment distinguished localization of the platinum complex from localization of the dye and warned against inferring wall structure from color. |
| cellcontrast | DOI:10.1128/jb.156.2.846-858.1983; PubMed abstract, PMID 6195148. Species comparison and penultimate sentence. | supports | The authors saw the labeled complex pass through small openings in some Escherichia coli cells. Bacillus subtilis retained one deposit after losing the surface deposit. |
| dyecomplex | DOI:10.1128/jb.156.2.837-845.1983; PubMed abstract, PMID 6195147. Comparison of the two precipitates. | context_only | The platinum compound produces a complex analogous to the ordinary dye precipitate. The two complexes have different compositions. |
| dyeposition | DOI:10.1021/acschembio.5b00042; PubMed abstract, optical measurements of crystal violet uptake. | context_only | The observations concern crystal violet during staining. The authors report trapping in the peptidoglycan mesh and no passage through the cytoplasmic membrane over that interval. |
| rodcontrast | DOI:10.1128/jb.114.1.378-389.1973; PubMed abstract, observations on Arthrobacter globiformis rods. | context_only | The authors describe a wall of the Gram-positive type in rods that stained Gram negative. A negative reaction alone cannot identify a route of dye loss. |
| gramtaxa | source:ncbi:taxonomy-gram-reactions-four-species-xml; NCBI Taxonomy XML, species records 562 and 1423. | supports | Both names and taxon identifiers match the two examples in the record. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:562 and NCBITaxon:1423 | supports | Both taxa have species rank and the labels used in the record. |
| local | Local study inventory; Article identifiers, Gram stain chemistry, marker and dye retention | context_only | Five matches included the species comparison, marker chemistry, dye localization and two accounts of variation or retention. |
| catalog | Local library; Same query in additional cached objects | context_only | No further matches appeared in these text layers. |

## Limits And Additional Notes

- The four literature sources were checked at abstract level. The original micrographs and the full articles were outside this review.
- The observation identifies one exit route. It does not estimate how much dye passed through openings or explain how the openings formed.
- The marker contains platinum. Its behavior cannot establish the location of unbound dye or the route followed by the ordinary iodide precipitate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T230550Z-gram-stain-marker-escape
kind: record
repository: CultureBotAI/TraitMech
title: What does the escape of a Gram stain marker show?
started_at: '2026-12-26T22:58:35Z'
finished_at: '2026-12-26T23:05:50Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived abstracts and taxonomy against
    the new graph. No independent human review took place.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Beveridge and Davies saw the labeled complex leave through small openings
  in some Escherichia coli cells. Bacillus subtilis retained one deposit even after
  the surface deposit dissolved. These observations explain one route of marker loss
  in the modified stain. They leave the fraction lost by this route unresolved.
scope:
  description: Check the two physical links, three excerpts, two bacterial examples
    and the boundary between the modified stain and conventional classification.
  selection: The existing classification describes detachment of the outer membrane
    alongside loss of the marker. A separate observation reports the marker passing
    through openings.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000697
  exclusions:
  - target: Reassessment of every conventional color and ontology link
    reason: The earlier review covers those 17 links. The new explanation uses a primary
      microscopy comparison.
  - target: Direct examination of micrographs
    reason: The archived abstract reports the route in words. It does not include
      images or a quantitative breakdown of the routes of loss.
source:
  git_revision: 901de6ba7c7e58ab1fef1274d9b83811223b6286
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
  - path: app/dashboard/priority.html
    sha256: 1432e3227746752b500db725328b79e5aed566e2968115e7429a3dc0a454680c
    role: context
  - path: app/dashboard/priority.json
    sha256: ab3c7f3a87d4719187a464780faa27dff9d0a52f703fb11a5a57753f8dd4ba45
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: cdfc4f6d0ad0cb1b6bbf6f2dd463e6fdedc89db929ebc25b30d52f9ac4383a57
    role: context
  - path: data/traits/morphology/gram_negative.yaml
    sha256: c21ee6c12ae06a9baf002bbb3b0ab80c3210113bbbf30c688a62c44654234793
    role: context
  - path: data/traits/morphology/gram_positive.yaml
    sha256: 8f566864d7f522273d2fb37ab98c96d210d998f8c06a155e1adc0cea2742b325
    role: context
  - path: data/traits/morphology/gram_stain.yaml
    sha256: 73880e17b788dea387646b3142d6a2c3b51cd15f577e9f95fe72683e16144f95
    role: target
  - path: data/traits/morphology/gram_variable.yaml
    sha256: 619e3c2c7cb6bda49b0598e41c96eaf94467d2501224e18abc45a8e4417708fa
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
  - path: history/records/gram_stain/2026-09-04T060000Z-codex-928ff5.yaml
    sha256: 23d5d0a40fbb9ad917bc0d335c89465a1b6ef41b54977469016b9ee8069299bb
    role: context
  - path: history/records/gram_stain/2026-12-26T105357Z-codex-157d11.yaml
    sha256: 36728dfaf923b8a6aa16ef58dbe9863d493cd6835d66191613e86e64282dbe43
    role: context
  - path: history/records/gram_stain/2026-12-26T230013Z-codex-88767c.yaml
    sha256: d2085d544eb7138f3010c6bcc771af74a74a9c548a602e6b154e41d9d11e3da5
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
    sha256: 82b470d83ba8ab7ad989bcf4e4f524823fcf6c80e79e040f5ec2cbb73adde665
    role: context
  - path: pages/category/ecology.html
    sha256: fa43dd62c14f775c41526ff7d7d017eca3a9743dd2ac2a59865f6332cc95d66f
    role: context
  - path: pages/category/environment.html
    sha256: 0937015c2375670caf8a9cde927066b6531c8332d2aeccba621b1204fd2e3406
    role: context
  - path: pages/category/genomics.html
    sha256: 010d157a5fdbc049cd6300cd1c800a28de2c07fff4f9f50fa8848cdfefdbb56d
    role: context
  - path: pages/category/metabolism.html
    sha256: ae74d3eed454e95e07d4c94c0ad2fd802786a1e1248665a039f2f533974adbb7
    role: context
  - path: pages/category/morphology.html
    sha256: fdd7426aff8e3622ede521118a6fa0894c395e8d7c224696d07d7b55648c894f
    role: context
  - path: pages/category/observation.html
    sha256: 56b1f9dac8b6c44ba259e50582521a0b4a1e9a6ca36db6678b48c1db2c6dba41
    role: context
  - path: pages/category/other.html
    sha256: f1f37bb024d8408afc96e9cb4cce1ce5089d30f92f19206a18dbf718264ea452
    role: context
  - path: pages/category/physiology.html
    sha256: 04d21701cc9ff510bcbcefb152f60d73dfb93da43c50daaad5243d04e4c45932
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 298e381659b0bf9c02e3be0677e86b148b47271923f0a055abe21650ae77f882
    role: context
  - path: pages/category/upper.html
    sha256: e0c1664fd2ba1b728d8dff3bec77cc89c48ff90cfb1fa489192ff7e7cefa3a6f
    role: context
  - path: pages/data/traits.json
    sha256: 09b37e3ca0b46d3660d7e6cea82a0ea36a922afbf96f77483ea4fe9d4883d4a9
    role: context
  - path: pages/graph.html
    sha256: a5749ea77d66cca8115db9c08dbfc4af2b543048fb300c462b3ca94df040e8a8
    role: context
  - path: pages/index.html
    sha256: 7c696490737029c63c99135d013fc27a30e91e2f75e4ee7f3a440139cdb49e7b
    role: context
  - path: pages/map.html
    sha256: 9891c1fd804fde7b587813e891f9c7cb5e0ea59b2ec850d80fef4a714d0e4845
    role: context
  - path: pages/sequence-map.html
    sha256: 602032b2f00917f1601354ace1a9d5473d9c59cc2771da4cff6ec9d720dc0e51
    role: context
  - path: pages/traits/morphology/gram_stain.html
    sha256: 5dc4557257ba52d5aa5d5f8af46517c92886447bd0c950c6b8d0210d73f4adae
    role: context
  - path: pages/umap.html
    sha256: 571c385d3af0eeeb7be2da97b4abd4b1fc3033543dfa3b2c0988306a19f95489
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e6c73f42229ea4d9c3e6812b3cb5dbc9d69d02de06edf954138398a97faadbb2
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d4923e936b17da5cbbfdc0a5fd67ff13c1410c44125fca1ba3a58e90df41b86c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d2b2c0f343033023d1889c32540c4e165ca44514ce99475610a5e46ab1ea0045
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 36a996d92a152fd20f8232fe79ac26d61e9ef29696d12aa4b1b88d5960d829b2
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
  - path: reviews/structured/20261226T110006Z-gram-stain-color-and-envelope/review.md
    sha256: 2546d908e7ecbed8d864f94ae41ecd4f910538115fba0992fc22e7bb7440cf7e
    role: context
  - path: reviews/structured/20261226T110006Z-gram-stain-color-and-envelope/review.yaml
    sha256: 30543c24bfe045ab8ae1729ff9e1e7ea7b89f417f7746ec342e4a8b72447f61d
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
  path: data/traits/morphology/gram_stain.yaml
  target_id: METPO:1000697
  label: gram stain
  ownership_note: Check the route of marker loss and the wall retention comparison
    in the modified Gram stain. Keep the conventional measurement and the limits of
    each observation explicit.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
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
  - METPO:1000697
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000697
  command: just validate-strict data/traits/morphology/gram_stain.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies both examples.
  target_ids:
  - METPO:1000697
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
  - METPO:1000697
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
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-marker-escape-m5-v1729/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the direct observation of marker escape, the contrast in retention,
    the chemistry of the precipitates and the optical observations of dye uptake.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-marker-escape-m5-v1729/primary.py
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
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-marker-escape-m5-v1729/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - METPO:1000697
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 95 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-marker-escape-m5-v1729/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 953 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. Both species labels match the
    NCBI Taxonomy XML and the local ontology.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-marker-escape-m5-v1729/resolve.py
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
  - METPO:1000697
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Gram stain row changed. The queue counts the existing
    classification and the new physical explanation as two components.
  target_ids:
  - METPO:1000697
  command: .venv/bin/python .temp/causal-20261210/gram-marker-escape-m5-v1729/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/gram_stain.yaml
  locator: Gram stain, both graphs and the two example species
  accessed_at: '2026-12-26T23:05:50Z'
  support: supports
  summary: The new graph covers marker loss. The existing graph describes the conventional
    colors.
  snapshot_sha256: 73880e17b788dea387646b3142d6a2c3b51cd15f577e9f95fe72683e16144f95
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T110006Z-gram-stain-color-and-envelope/review.yaml
  locator: Prior assessment of the envelope comparison
  accessed_at: '2026-12-26T23:05:50Z'
  support: context_only
  summary: The earlier assessment distinguished localization of the platinum complex
    from localization of the dye and warned against inferring wall structure from
    color.
  snapshot_sha256: 30543c24bfe045ab8ae1729ff9e1e7ea7b89f417f7746ec342e4a8b72447f61d
- evidence_id: cellcontrast
  kind: primary_source
  reference: DOI:10.1128/jb.156.2.846-858.1983
  locator: PubMed abstract, PMID 6195148. Species comparison and penultimate sentence.
  accessed_at: '2026-12-26T23:05:50Z'
  support: supports
  summary: The authors saw the labeled complex pass through small openings in some
    Escherichia coli cells. Bacillus subtilis retained one deposit after losing the
    surface deposit.
  snapshot_sha256: c961939597bb47a29ee587441788f9e2bbdc541feff3a38dff29cc505be83574
- evidence_id: dyecomplex
  kind: primary_source
  reference: DOI:10.1128/jb.156.2.837-845.1983
  locator: PubMed abstract, PMID 6195147. Comparison of the two precipitates.
  accessed_at: '2026-12-26T23:05:50Z'
  support: context_only
  summary: The platinum compound produces a complex analogous to the ordinary dye
    precipitate. The two complexes have different compositions.
  snapshot_sha256: 62d7b320bdd7c6d66963d86b6ba4ca9f4a92716e2b305b293305ad696875a9e2
- evidence_id: dyeposition
  kind: primary_source
  reference: DOI:10.1021/acschembio.5b00042
  locator: PubMed abstract, optical measurements of crystal violet uptake.
  accessed_at: '2026-12-26T23:05:50Z'
  support: context_only
  summary: The observations concern crystal violet during staining. The authors report
    trapping in the peptidoglycan mesh and no passage through the cytoplasmic membrane
    over that interval.
  snapshot_sha256: 8b3887792ec9b0d653adb05e42be344e600464289a2c191320d340000325336a
- evidence_id: rodcontrast
  kind: primary_source
  reference: DOI:10.1128/jb.114.1.378-389.1973
  locator: PubMed abstract, observations on Arthrobacter globiformis rods.
  accessed_at: '2026-12-26T23:05:50Z'
  support: context_only
  summary: The authors describe a wall of the Gram-positive type in rods that stained
    Gram negative. A negative reaction alone cannot identify a route of dye loss.
  snapshot_sha256: 4a74a6eaebdd9b681a217c37bbf000825ca165b6eba4f1377c7fd1512e26867b
- evidence_id: gramtaxa
  kind: authority
  reference: source:ncbi:taxonomy-gram-reactions-four-species-xml
  locator: NCBI Taxonomy XML, species records 562 and 1423.
  accessed_at: '2026-12-26T23:05:50Z'
  support: supports
  summary: Both names and taxon identifiers match the two examples in the record.
  snapshot_sha256: fc6c3d0760c8f69e361bc2d5a27c251a2fa76a9b9330c28d258475622267d07d
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:562 and NCBITaxon:1423
  accessed_at: '2026-12-26T23:05:50Z'
  support: supports
  summary: Both taxa have species rank and the labels used in the record.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: local
  kind: search
  reference: Local study inventory
  locator: Article identifiers, Gram stain chemistry, marker and dye retention
  accessed_at: '2026-12-26T23:05:50Z'
  support: context_only
  summary: Five matches included the species comparison, marker chemistry, dye localization
    and two accounts of variation or retention.
  snapshot_sha256: 8df11620c2febdf69f2dc5e73f1194fbd5579fa3cc2a728cebb8ed77ebf8f17e
  search_scope: Searched 4,966 text layers including hidden and ignored inputs. Excluded
    71 files from text extraction. The search did not cover images or unrecognized
    text.
- evidence_id: catalog
  kind: search
  reference: Local library
  locator: Same query in additional cached objects
  accessed_at: '2026-12-26T23:05:50Z'
  support: context_only
  summary: No further matches appeared in these text layers.
  snapshot_sha256: 9e631622234afda80d6e4099619f1e1fa3fb343a8d1c57d64bd5d18bad34dc2c
  search_scope: Read 1,487 additional cached text layers. Excluded 175 uncached objects,
    245 objects in other formats and 82 duplicates of worktree sources.
assessments:
- assessment_id: comparison
  area: identity
  topic: What result does the graph explain?
  outcome: supported
  summary: The parent trait concerns retention of the primary stain. The microscopy
    study reports where a labeled complex remained or escaped. Neither endpoint assigns
    a wall type to a cell.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - record
  - prior
  - cellcontrast
  - rodcontrast
- assessment_id: route
  area: graph
  topic: What directly links an opening to loss of the marker?
  outcome: supported
  summary: The authors saw both the marker and debris pass through gaps in the wall
    and plasma membrane. This identifies an exit route in the affected cells. Outer
    membrane detachment alone would show only that the two events occurred together.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - record
  - cellcontrast
- assessment_id: retention
  area: graph
  topic: How does marker escape affect the observed reaction?
  outcome: supported
  summary: Material that escapes leaves less stain associated with the cell. Escherichia
    coli lost the surface and cellular deposits. Bacillus subtilis retained the latter
    after surface material disappeared. The comparison distinguishes loss of the two
    deposits without assigning all cellular loss to the openings.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - record
  - cellcontrast
- assessment_id: chemistry
  area: scope
  topic: How far can the observations be generalized?
  outcome: supported
  summary: The primary study substituted a platinum compound for iodine. The related
    chemistry justifies tracking the marker, while the optical work places free crystal
    violet in the wall over the interval examined. Passage of free dye through the
    plasma membrane remains outside the graph.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - dyecomplex
  - cellcontrast
  - dyeposition
  - prior
- assessment_id: examples
  area: grounding
  topic: Which species support the comparison?
  outcome: supported
  summary: The two existing examples match the species in the microscopy abstract
    and both taxonomy resources. The record does not assign the leakage observation
    to Bacillus subtilis. The two states describe particular observations and carry
    explanations for their local labels.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - gramtaxa
  - taxonomy
  - record
  - cellcontrast
- assessment_id: sources
  area: evidence
  topic: What can the archived material establish?
  outcome: supported
  summary: The penultimate sentence of the microscopy abstract explicitly reports
    leakage. It gives no count of affected cells or fraction of stain lost by that
    route. The local text searches supplied no further measurement.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - local
  - catalog
  - cellcontrast
- assessment_id: structure
  area: consistency
  topic: Why are there two components in the queue?
  outcome: supported
  summary: The conventional classification and physical case appear as separate graphs.
    Every node in the physical graph has a directed path to the parent trait. The
    earlier graph and all three child records remain unchanged.
  target_ids:
  - METPO:1000697
  evidence_ids:
  - record
  - prior
findings: []
actions: []
links:
- research/gram_stain-marker-sources-2026-12-26.json
- research/gram_stain-marker-research-2026-12-26.md
- history/records/gram_stain/2026-12-26T230013Z-codex-88767c.yaml
- reviews/structured/20261226T110006Z-gram-stain-color-and-envelope/review.yaml
limitations:
- The four literature sources were checked at abstract level. The original micrographs
  and the full articles were outside this review.
- The observation identifies one exit route. It does not estimate how much dye passed
  through openings or explain how the openings formed.
- The marker contains platinum. Its behavior cannot establish the location of unbound
  dye or the route followed by the ordinary iodide precipitate.
tags:
- microbiology
- gram-stain
- microscopy
- physical-mechanism
```
