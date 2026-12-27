# How did Escherichia coli lose the Gram stain marker?

- Review: 20261227T072556Z-gram-negative-marker-loss
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T07:16:21Z
- Finished UTC: 2026-12-27T07:25:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Both species lost the surface deposit. In Escherichia coli the inner deposit also disappeared. The observed leakage explains part of this loss. The graph preserves the distinction between decolorization and the final visible color.

## Scope And Provenance

Check three physical links, five excerpts and the species example. Distinguish the modified stain from the conventional iodine reaction.

Selection: The original graph describes the negative color result. The primary studies distinguish two locations and the different fates of the deposits.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6a7c6188437b4e0485e1e7f18804c3032c34d587.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000699 | data/traits/morphology/gram_negative.yaml | maintained | gram negative |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000699 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000699 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000699 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000699 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000699 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000699 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000699 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000699 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000699 | The maintained audit reused the existing protein records. The physical graph introduces no protein claim. |
| ground nodes | passed | True | METPO:1000699 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000699 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000699 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000699 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000699 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000699 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000699 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000699 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000699 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000699 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000699 | The dashboard reflects the new curation timestamp and 971 records with graphs. |
| focused tests | passed | True | METPO:1000699 | All 355 focused tests passed, including the Gram stain graphs, the historical migration guard, UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | METPO:1000699 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000699 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000699 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the Escherichia coli example. |
| discussion and provenance tests | passed | True | METPO:1000699 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| gram regressions | passed | True | METPO:1000699 | All 12 tests passed. The new regression checks that surface clearing contributes to the reaction, that leakage has an observed route and that the Escherichia coli citation supports all three edges. |
| gram test lint | passed | True | METPO:1000699 | The regression test file passed lint. |
| candidate | passed | True | METPO:1000699 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The new graph links four nodes in one component. The two graphs are separate accounts. |
| source check | passed | True | METPO:1000699 | Checked the two sites of marker deposition, the contrast in retention, the chemistry of the precipitates and the optical observations of dye uptake. |
| product comparison | passed | True | METPO:1000699 | The graph, physical driver and all five evidence entries match the rendered page. The original classification, UniProt inventory, other records and discussion index are unchanged. |
| qc | passed | True | METPO:1000699 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000699 | The 111 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | METPO:1000699 | All 966 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. The species label matches the NCBI Taxonomy XML and the local ontology. |
| Corpus priority tests | failed | False | METPO:1000699 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000699 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Gram-negative row changed. The queue counts the existing classification and the new physical explanation as two components. |

## Scientific And Domain Assessments

### Which part of the negative reaction does the experiment explain?

identity: supported. Targets: METPO:1000699.

The primary measurement is removal of a labeled precipitate. Loss from both locations explains decolorization in the observed Escherichia coli cells. The final color supplied by a counterstain is a separate part of the definition.

### What supports a path through the cell envelope?

graph: supported. Targets: METPO:1000699.

For edge 0 the authors describe marker and cell debris leaving through openings across the wall and plasma membrane. They report outer membrane detachment during removal, without establishing that the detachment made the openings. The shared nodes agree with the parent graph.

### Does the passage explain loss of the inner deposit?

graph: supported. Targets: METPO:1000699.

Edge 1 attributes depletion of cell-associated marker to the observed leakage in affected cells. The observation explains some loss. The abstract mentions openings only occasionally and gives no fraction of marker lost through them.

### Does loss at the surface distinguish the species?

graph: supported. Targets: METPO:1000699.

Both species lost the exposed deposit. The wall of Bacillus subtilis retained the inner marker. Edge 2 represents a contribution to loss of primary color. Surface clearing on its own cannot identify a negative reaction.

### Does the platinum marker locate free crystal violet?

evidence: supported. Targets: METPO:1000699.

The chemistry study supports an analogy between two insoluble complexes. The optical study followed the dye itself and found it trapped in the wall over the observation interval. Material inside a cell boundary need not be cytoplasmic.

### Can this route be assumed for every negative cell?

grounding: supported. Targets: METPO:1000699.

The canonical example matches the species name in the microscopy comparison and the taxon label in both local sources. The study of Arthrobacter shows that a negative reaction can accompany a different wall structure. Extrapolating this route to such cells would require direct evidence.

### How much independent evidence supports these edges?

scope: supported. Targets: METPO:1000699.

Five excerpts trace back to one comparison. Archived abstracts permit a check of the reported observations. They leave the micrographs, the timing of events and possible other routes of marker loss open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/gram_negative.yaml; causal_graphs[1], gram_negative_marker_loss_at_two_sites | supports | The original classification remains separate from a new physical graph. Openings in the envelope let the marker escape. Surface clearing contributes to the loss of color in both species. |
| prior | reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.yaml; Earlier review of the conventional reaction | context_only | The earlier review distinguished the negative reaction from the architecture of the envelope and recorded the limitations of the marker. |
| parent | data/traits/morphology/gram_stain.yaml; causal_graphs[1], gram_stain_marker_escape | context_only | The opening and leakage nodes have the same identities and meanings as in the parent graph. The species comparison here distinguishes the loss of the surface deposit from leakage. |
| cellcontrast | DOI:10.1128/jb.156.2.846-858.1983; PubMed abstract, PMID 6195148. Marker location and fate during decolorization. | supports | Escherichia coli lost both deposits. The authors occasionally saw marker and debris escape through openings in the wall and plasma membrane. The inner deposit persisted in Bacillus subtilis. |
| dyecomplex | DOI:10.1128/jb.156.2.837-845.1983; PubMed abstract, PMID 6195147. Formation of insoluble complexes. | supports | Precipitation occurs in both reaction types. The platinum anion forms an insoluble marker analogous to the ordinary iodide precipitate. |
| dyeposition | DOI:10.1021/acschembio.5b00042; PubMed abstract, PMID 25879387. Optical observations of dye uptake. | context_only | The investigators report trapping of crystal violet in the peptidoglycan mesh on the time scale of staining. Their localization concerns the dye and does not identify the position of the platinum complex. |
| rodcontrast | DOI:10.1128/jb.114.1.378-389.1973; PubMed abstract, PMID 4121451. Thin sections of Arthrobacter. | context_only | The authors observed rods with a Gram-positive type of wall that stained Gram negative. Wall type alone does not determine the stain result. |
| gramtaxa | source:ncbi:taxonomy-gram-reactions-four-species-xml; NCBI Taxonomy XML, species record 562. | supports | The species label Escherichia coli matches the example and the locally resolved taxon. The example makes no strain claim. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:562 | supports | Escherichia coli has species rank and the label used in the record. |
| search | Local source and literature archives; Platinum probe, dye uptake, decolorization, retention and article identifiers | context_only | The relevant primary abstracts are the archived microscopy and chemical studies. Generic descriptions of crystal violet retention in the local catalog cannot confirm the route by which the marker escaped. |

## Limits And Additional Notes

- Four original scientific abstracts and a taxonomy XML record were checked. Full papers and micrographs were outside this comparison.
- The platinum complex is a marker for the reaction. The comparison neither quantifies wall permeability nor demonstrates that the conventional iodine complex has the same distribution.
- An internal deposit in the microscopy description is insufficient to assign a cytoplasmic location to free crystal violet.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T072556Z-gram-negative-marker-loss
kind: record
repository: CultureBotAI/TraitMech
title: How did Escherichia coli lose the Gram stain marker?
started_at: '2026-12-27T07:16:21Z'
finished_at: '2026-12-27T07:25:56Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary abstracts, taxonomy, graph and
    generated outputs. This was a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Both species lost the surface deposit. In Escherichia coli the inner deposit
  also disappeared. The observed leakage explains part of this loss. The graph preserves
  the distinction between decolorization and the final visible color.
scope:
  description: Check three physical links, five excerpts and the species example.
    Distinguish the modified stain from the conventional iodine reaction.
  selection: The original graph describes the negative color result. The primary studies
    distinguish two locations and the different fates of the deposits.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000699
  exclusions:
  - target: Reassessment of the conventional classification
    reason: The prior review covers the five unchanged links in the first graph.
  - target: Direct examination of micrographs
    reason: The local comparison used the archived scientific abstracts.
source:
  git_revision: 6a7c6188437b4e0485e1e7f18804c3032c34d587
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
    sha256: 288cb703f818d77494d2e3d9ce8a14618cbbe9d1a6cab0bf33f2c2b67f877e52
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: de2587ba6d4b00b88d60dcf1af7a34a432906fd1ea257e9165de1a79472f053d
    role: context
  - path: data/traits/morphology/gram_negative.yaml
    sha256: be8cd79338339dd2b0ae972bbb2a2db7b662ad20d963ff413bc5407a398a6a2f
    role: target
  - path: data/traits/morphology/gram_positive.yaml
    sha256: ad452476317662b2f1ac0d68c01822eed6168ecd3f3341c18f6dc3471a5d6a15
    role: context
  - path: data/traits/morphology/gram_stain.yaml
    sha256: 73880e17b788dea387646b3142d6a2c3b51cd15f577e9f95fe72683e16144f95
    role: context
  - path: data/traits/morphology/gram_variable.yaml
    sha256: 2ded2331a71e1bd75ef22d2883be255bd46d0d7ff76290676fb9f63774647024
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
  - path: history/records/gram_negative/2026-12-19T123915Z-codex-fd3095.yaml
    sha256: cb8741a2ca075babc3191f9630d3a49cff43d119e47a8d4f94c965424f0be690
    role: context
  - path: history/records/gram_negative/2026-12-27T071856Z-codex-0ef3a1.yaml
    sha256: e210d38de67c944f8a6cbe4da8acd1ddc77556b5b04f6c78047d674537ef288f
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
    sha256: 14c7290170fb2a8e12f4488cc5091650c47e4f9ef1e0c03959692c4a5003207c
    role: context
  - path: pages/category/ecology.html
    sha256: e6d0237192e25fd090805d0f47293f25894775bae76b6fd64063e6d66e657ed9
    role: context
  - path: pages/category/environment.html
    sha256: 7cff15181288079e3009731280455d7ad307206992667ce95aacb3320ae6aca7
    role: context
  - path: pages/category/genomics.html
    sha256: 2dbd831e0cd9a65f9668c04eb665112e34926b13679916cbe7c71e92852428d9
    role: context
  - path: pages/category/metabolism.html
    sha256: f3511eb7f7b0c98d61e004a7fe456842eeed5c9af8de1b948dd476991f117e72
    role: context
  - path: pages/category/morphology.html
    sha256: 0586011173b517d10c411ffa4b8a3ae49df7015c72bb76b4fbfa25dcb6a067eb
    role: context
  - path: pages/category/observation.html
    sha256: ae169c3c77fbc62dd89eadf6b4d366cb2a3f2fd16f6d7147446c7766c0d1fde1
    role: context
  - path: pages/category/other.html
    sha256: 16cb2bed362828ba4ec20e731c46f400b4612ce43887b5d6c3fadf83554c6b1b
    role: context
  - path: pages/category/physiology.html
    sha256: e2af9cc1b4953138c4030568b92beafd77f0103e153d1a2c83958484a96f01a9
    role: context
  - path: pages/category/quantitative_property.html
    sha256: eca4fc42dc2dad0ca0ab4fa6d2c1c59b11120c5416bafe6ae334e32e461f69ba
    role: context
  - path: pages/category/upper.html
    sha256: e450133c6f95c9f1917769a9ea0179f7cf53d9e044e2d58b593541509bede353
    role: context
  - path: pages/data/traits.json
    sha256: 07c664af55ded999d336e61d7cb9585a4e8be64515245ad255f51342ce35ea8c
    role: context
  - path: pages/graph.html
    sha256: 5fa5dba3e91843567e089f1f07a6926b3bc74dda599c949361a64ed2b933b598
    role: context
  - path: pages/index.html
    sha256: 78f59aeae9777f23f999c53f3a43503daedd95984caa39388c8c642b975119d3
    role: context
  - path: pages/map.html
    sha256: 03cf113c2e3eeff1690d58504a9b9c6f73d3b2a9ae438ee9b83a488f1c90b498
    role: context
  - path: pages/sequence-map.html
    sha256: 4a4fe6618bb9c5a04a5c65aa2235ae2c9cab3e8fa8067c2ad45daaacfa52dd86
    role: context
  - path: pages/traits/morphology/gram_negative.html
    sha256: 81284afe6813a04467de774ed3cc51a4673d3c29af5cf7cba0102b6110dd0637
    role: context
  - path: pages/umap.html
    sha256: ec50459296463e68b1bc5615069866b774c26b9fb33ef52f7ab09ecb5dd5e07c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bea3f4005f3f0693f874fc035f0b8324b0284d11e612fa806b417409c8ac6352
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6fc407f9b7aefea6ca787a5aaf110d54874038fd0bbcc3ac4d0003e8701a24f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 14660b073be560eedfc82bec10a71e8e4bdbb09f97375adfc86c2bd7c3376b0a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1c64b83bada6840b60de2c92eb2592bb7419509e1d78a6e5a45692cfa4feb751
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/gram_negative-causal-research-2026-12-19.md
    sha256: a8c2bad377383fc3435fbc3cb57bd7216354d11dadf826a7e115a5945a424e17
    role: context
  - path: research/gram_negative-causal-sources-2026-12-19.json
    sha256: 71c1d6cdd0e767cd45b38f74ac32a93ede3ffa7630a29f9c60b25dfabf43c9c2
    role: context
  - path: research/gram_negative-deposits-research-2026-12-27.md
    sha256: 9f4653a2f001b09087f0a3678e98a012997067ead0b44fb5bda0cd2f3cc0a286
    role: context
  - path: research/gram_negative-deposits-sources-2026-12-27.json
    sha256: 70f01ec3c5a4766c235957298bbf24c83b46a204b25ba49ee20ac72c5c7a7a0f
    role: context
  - path: research/gram_positive-causal-research-2026-12-19.md
    sha256: 93a98ab2a0343a2a830668fa8e5f02cea42116c9b06026a7342cffc550f42657
    role: context
  - path: research/gram_positive-causal-sources-2026-12-19.json
    sha256: add409348fc16e14f23c743249b03afd465c2e89e58d2799cdf5f019b07d29e4
    role: context
  - path: research/gram_positive-wall-research-2026-12-27.md
    sha256: 07f8743598466cad8ddeb25c618bf17eb2ec4b12475bbbe438bb4e75b409e5fc
    role: context
  - path: research/gram_positive-wall-sources-2026-12-27.json
    sha256: d37ae4588944764a9598133fa7338d936c3ed55b98f7ba5414b24c440426fe95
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
  - path: reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.md
    sha256: 02183c769dc4acb24d1ae327d549fbf1024a1518f088358a5adfd796245585c8
    role: context
  - path: reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.yaml
    sha256: 54e67f4ec5b785f69b1b52b36e36c4a404470c408f7f01dd3ee018f5fdff57f2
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
  - path: scripts/review_gram_stain_graph_183.py
    sha256: 5f6acdfc3a89a282795942234413193ed94b15bf5bb4a72e77c1fb027aeb6c00
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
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
  - path: tests/fixtures/gram_stain_before_183.yaml
    sha256: 050e9bbbcff933d758b0e7195626d3041027e7ba73988a2c828005c02822020d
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
  - path: tests/test_review_gram_stain_graph_183.py
    sha256: d5165aa4c67b122fe221e6f40fb963d3f3ff316756896b454e9e87ba7d4e313f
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
  path: data/traits/morphology/gram_negative.yaml
  target_id: METPO:1000699
  label: gram negative
  ownership_note: Assess how removal of the surface deposit and loss of cell-associated
    marker explain decolorization in Escherichia coli. Check whether actual leakage
    can be distinguished from outer membrane detachment, and limit the result to the
    modified stain.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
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
  - METPO:1000699
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000699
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
  - METPO:1000699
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
  - METPO:1000699
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 971 records with
    graphs.
  target_ids:
  - METPO:1000699
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 355 focused tests passed, including the Gram stain graphs, the historical
    migration guard, UniProt grounding, graph connectivity, predicate domains, evidence,
    protein examples, strict validation, guarded writes, proposal citations and rendered
    pages.
  target_ids:
  - METPO:1000699
  command: uv run --offline pytest -q --tb=short tests/test_review_gram_stain_graph_183.py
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
  - METPO:1000699
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000699
  command: just validate-strict data/traits/morphology/gram_negative.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies the Escherichia coli example.
  target_ids:
  - METPO:1000699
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
  - METPO:1000699
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: gram-regressions
  name: gram regressions
  status: passed
  required: true
  summary: All 12 tests passed. The new regression checks that surface clearing contributes
    to the reaction, that leakage has an observed route and that the Escherichia coli
    citation supports all three edges.
  target_ids:
  - METPO:1000699
  command: uv run --offline pytest -q --tb=short tests/test_review_gram_stain_graph_183.py
  exit_code: 0
  expected_exit_code: 0
- check_id: gram-test-lint
  name: gram test lint
  status: passed
  required: true
  summary: The regression test file passed lint.
  target_ids:
  - METPO:1000699
  command: .venv/bin/ruff check --no-cache tests/test_review_gram_stain_graph_183.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The new graph links four nodes in one
    component. The two graphs are separate accounts.
  target_ids:
  - METPO:1000699
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the two sites of marker deposition, the contrast in retention,
    the chemistry of the precipitates and the optical observations of dye uptake.
  target_ids:
  - METPO:1000699
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The graph, physical driver and all five evidence entries match the rendered
    page. The original classification, UniProt inventory, other records and discussion
    index are unchanged.
  target_ids:
  - METPO:1000699
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - METPO:1000699
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 111 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000699
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 966 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. The species label matches the
    NCBI Taxonomy XML and the local ontology.
  target_ids:
  - METPO:1000699
  command: .venv/bin/python $REVIEW_WORK/resolve.py --apply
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
  - METPO:1000699
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Gram-negative row changed. The queue counts the
    existing classification and the new physical explanation as two components.
  target_ids:
  - METPO:1000699
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/gram_negative.yaml
  locator: causal_graphs[1], gram_negative_marker_loss_at_two_sites
  accessed_at: '2026-12-27T07:25:56Z'
  support: supports
  summary: The original classification remains separate from a new physical graph.
    Openings in the envelope let the marker escape. Surface clearing contributes to
    the loss of color in both species.
  snapshot_sha256: be8cd79338339dd2b0ae972bbb2a2db7b662ad20d963ff413bc5407a398a6a2f
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.yaml
  locator: Earlier review of the conventional reaction
  accessed_at: '2026-12-27T07:25:56Z'
  support: context_only
  summary: The earlier review distinguished the negative reaction from the architecture
    of the envelope and recorded the limitations of the marker.
  snapshot_sha256: 54e67f4ec5b785f69b1b52b36e36c4a404470c408f7f01dd3ee018f5fdff57f2
- evidence_id: parent
  kind: record_content
  reference: data/traits/morphology/gram_stain.yaml
  locator: causal_graphs[1], gram_stain_marker_escape
  accessed_at: '2026-12-27T07:25:56Z'
  support: context_only
  summary: The opening and leakage nodes have the same identities and meanings as
    in the parent graph. The species comparison here distinguishes the loss of the
    surface deposit from leakage.
  snapshot_sha256: 73880e17b788dea387646b3142d6a2c3b51cd15f577e9f95fe72683e16144f95
- evidence_id: cellcontrast
  kind: primary_source
  reference: DOI:10.1128/jb.156.2.846-858.1983
  locator: PubMed abstract, PMID 6195148. Marker location and fate during decolorization.
  accessed_at: '2026-12-27T07:25:56Z'
  support: supports
  summary: Escherichia coli lost both deposits. The authors occasionally saw marker
    and debris escape through openings in the wall and plasma membrane. The inner
    deposit persisted in Bacillus subtilis.
  snapshot_sha256: c961939597bb47a29ee587441788f9e2bbdc541feff3a38dff29cc505be83574
- evidence_id: dyecomplex
  kind: primary_source
  reference: DOI:10.1128/jb.156.2.837-845.1983
  locator: PubMed abstract, PMID 6195147. Formation of insoluble complexes.
  accessed_at: '2026-12-27T07:25:56Z'
  support: supports
  summary: Precipitation occurs in both reaction types. The platinum anion forms an
    insoluble marker analogous to the ordinary iodide precipitate.
  snapshot_sha256: 62d7b320bdd7c6d66963d86b6ba4ca9f4a92716e2b305b293305ad696875a9e2
- evidence_id: dyeposition
  kind: primary_source
  reference: DOI:10.1021/acschembio.5b00042
  locator: PubMed abstract, PMID 25879387. Optical observations of dye uptake.
  accessed_at: '2026-12-27T07:25:56Z'
  support: context_only
  summary: The investigators report trapping of crystal violet in the peptidoglycan
    mesh on the time scale of staining. Their localization concerns the dye and does
    not identify the position of the platinum complex.
  snapshot_sha256: 8b3887792ec9b0d653adb05e42be344e600464289a2c191320d340000325336a
- evidence_id: rodcontrast
  kind: primary_source
  reference: DOI:10.1128/jb.114.1.378-389.1973
  locator: PubMed abstract, PMID 4121451. Thin sections of Arthrobacter.
  accessed_at: '2026-12-27T07:25:56Z'
  support: context_only
  summary: The authors observed rods with a Gram-positive type of wall that stained
    Gram negative. Wall type alone does not determine the stain result.
  snapshot_sha256: 4a74a6eaebdd9b681a217c37bbf000825ca165b6eba4f1377c7fd1512e26867b
- evidence_id: gramtaxa
  kind: authority
  reference: source:ncbi:taxonomy-gram-reactions-four-species-xml
  locator: NCBI Taxonomy XML, species record 562.
  accessed_at: '2026-12-27T07:25:56Z'
  support: supports
  summary: The species label Escherichia coli matches the example and the locally
    resolved taxon. The example makes no strain claim.
  snapshot_sha256: fc6c3d0760c8f69e361bc2d5a27c251a2fa76a9b9330c28d258475622267d07d
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:562
  accessed_at: '2026-12-27T07:25:56Z'
  support: supports
  summary: Escherichia coli has species rank and the label used in the record.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: search
  kind: search
  reference: Local source and literature archives
  locator: Platinum probe, dye uptake, decolorization, retention and article identifiers
  accessed_at: '2026-12-27T07:25:56Z'
  support: context_only
  summary: The relevant primary abstracts are the archived microscopy and chemical
    studies. Generic descriptions of crystal violet retention in the local catalog
    cannot confirm the route by which the marker escaped.
  snapshot_sha256: bf955266c015d106e5057aea081c6e3382008b638a43e4a15d91a1685c5baeb0
  search_scope: Searched 1,155 PDF text layers and 15,510 other text units, including
    hidden and ignored sources and selected first-level archive members. The scan
    excluded 223 unavailable objects, 25 unreadable items, oversized files and unsupported
    formats. No optical character recognition or external retrieval.
assessments:
- assessment_id: phenotype
  area: identity
  topic: Which part of the negative reaction does the experiment explain?
  outcome: supported
  summary: The primary measurement is removal of a labeled precipitate. Loss from
    both locations explains decolorization in the observed Escherichia coli cells.
    The final color supplied by a counterstain is a separate part of the definition.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - record
  - prior
  - cellcontrast
- assessment_id: route
  area: graph
  topic: What supports a path through the cell envelope?
  outcome: supported
  summary: For edge 0 the authors describe marker and cell debris leaving through
    openings across the wall and plasma membrane. They report outer membrane detachment
    during removal, without establishing that the detachment made the openings. The
    shared nodes agree with the parent graph.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - record
  - parent
  - cellcontrast
- assessment_id: loss
  area: graph
  topic: Does the passage explain loss of the inner deposit?
  outcome: supported
  summary: Edge 1 attributes depletion of cell-associated marker to the observed leakage
    in affected cells. The observation explains some loss. The abstract mentions openings
    only occasionally and gives no fraction of marker lost through them.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - cellcontrast
  - record
- assessment_id: surface
  area: graph
  topic: Does loss at the surface distinguish the species?
  outcome: supported
  summary: Both species lost the exposed deposit. The wall of Bacillus subtilis retained
    the inner marker. Edge 2 represents a contribution to loss of primary color. Surface
    clearing on its own cannot identify a negative reaction.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - cellcontrast
  - record
- assessment_id: chemistry
  area: evidence
  topic: Does the platinum marker locate free crystal violet?
  outcome: supported
  summary: The chemistry study supports an analogy between two insoluble complexes.
    The optical study followed the dye itself and found it trapped in the wall over
    the observation interval. Material inside a cell boundary need not be cytoplasmic.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - dyecomplex
  - cellcontrast
  - dyeposition
- assessment_id: example
  area: grounding
  topic: Can this route be assumed for every negative cell?
  outcome: supported
  summary: The canonical example matches the species name in the microscopy comparison
    and the taxon label in both local sources. The study of Arthrobacter shows that
    a negative reaction can accompany a different wall structure. Extrapolating this
    route to such cells would require direct evidence.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - gramtaxa
  - taxonomy
  - cellcontrast
  - rodcontrast
- assessment_id: scope
  area: scope
  topic: How much independent evidence supports these edges?
  outcome: supported
  summary: Five excerpts trace back to one comparison. Archived abstracts permit a
    check of the reported observations. They leave the micrographs, the timing of
    events and possible other routes of marker loss open.
  target_ids:
  - METPO:1000699
  evidence_ids:
  - search
  - cellcontrast
findings: []
actions: []
links:
- research/gram_negative-deposits-sources-2026-12-27.json
- research/gram_negative-deposits-research-2026-12-27.md
- history/records/gram_negative/2026-12-27T071856Z-codex-0ef3a1.yaml
- reviews/structured/20261219T140137Z-gram-negative-reaction-and-envelope-structure/review.yaml
limitations:
- Four original scientific abstracts and a taxonomy XML record were checked. Full
  papers and micrographs were outside this comparison.
- The platinum complex is a marker for the reaction. The comparison neither quantifies
  wall permeability nor demonstrates that the conventional iodine complex has the
  same distribution.
- An internal deposit in the microscopy description is insufficient to assign a cytoplasmic
  location to free crystal violet.
tags:
- microbiology
- gram-stain
- microscopy
- physical-mechanism
```
