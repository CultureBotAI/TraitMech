# When does a failure of nuclear exchange lead to self-fertilization?

- Review: 20261227T162001Z-cytogamy-nuclear-exchange
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T16:12:05Z
- Finished UTC: 2026-12-27T16:20:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Osmotic shock interrupted exchange in the reported Tetrahymena experiments. Retained nuclei can remain separate. Exchanged nuclei can divide independently and yield homozygous progeny. The graph distinguishes these possibilities from fusion of sister pronuclei.

## Scope And Provenance

Review the added cause of blocked exchange, the distinction between retention and fusion, and the evidence for the genetic interpretation.

Selection: The two 1979 reports address different aspects of the same phenotype. Independent comparisons test whether failed exchange or homozygosity alone identifies cytogamy.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7152ead6a1d517312f49e9a959ff81f823b7f41f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000623 | data/traits/physiology/cytogamy.yaml | maintained | cytogamy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000623 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000623 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000623 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000623 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000623 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000623 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000623 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000623 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000623 | The UniProt audit reported no findings for 635 uses. |
| ground nodes | passed | True | traitmech:000623 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000623 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000623 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000623 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000623 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000623 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000623 | The index now reports the alternative outcome after pronuclear exchange for the existing question. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000623 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000623 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000623 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000623 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000623 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000623 | All 409 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000623 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000623 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000623 | All 973 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000623 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000623 | The trial passed. The validator rejected a missing source reference, an invalid support value, a physical driver on a molecular graph and an unknown node type. |
| source check | passed | True | traitmech:000623 | Eight excerpts match the originals checked. The glossary distinguishes gametic nuclei from whole gametes. The Frankel paragraph cites the primary Science study as reference 125. |
| rendered | passed | True | traitmech:000623 | All eight nodes and seven edges are connected. The stimulus leads to retention. The original genetic edges and both reference proteins are unchanged. The discussion links to the 1988 comparison. |
| taxonomy | passed | True | traitmech:000623 | All 973 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000623 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000623 | All 155 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000623 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000623 | Both versions give the same 20 recommendations for pH and salinity traits. Only the cytogamy row changed. It crossed the edge-count threshold and now lists the absence of synonyms as its only reason for attention. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What fuses in cytogamy?

scope: supported. Targets: traitmech:000623.

Two gametic nuclei within a paired cell fuse. The trait applies to that cell. A report of two separate gametes fusing would require a different interpretation.

### What does the additional edge explain?

graph: supported. Targets: traitmech:000623.

The authors report that an osmotic change blocked reciprocal transfer. Retention is the immediate consequence for the sister nuclei in the cytogamous route. The direct causal arrow stops there.

### Does the lack of exchange imply self-fertilization?

evidence: supported. Targets: traitmech:000623.

The positioning study gives a counterexample with two micronuclei after separation. The study addresses another cause of failed exchange. It does not assign the osmotic effect to the proteins involved in positioning.

### Is homozygosity diagnostic?

evidence: supported. Targets: traitmech:000623.

Homozygous progeny also arose when exchange occurred and the pronuclei divided instead of fusing. The origins of the two nuclei can differ in one descendant.

### Which observations support a strain assignment?

provenance: supported. Targets: traitmech:000623.

The reference proteins belong to SB210. The abstracts support the species example while leaving the particular strains open.

### Where does the molecular evidence end?

consistency: supported. Targets: traitmech:000623.

Rad5 and germline Iswi remain associated with selection in ordinary conjugation. The new evidence does not identify a molecular sensor or a protein that switches retained nuclei to sister fusion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cytogamy.yaml; Cytogamy graph and the discussion of pronuclear fate | supports | The new edge ends at retention of the sisters in their cell of origin. Sister fusion is a separate event. The two protein contributions remain confined to the earlier selection of a meiotic product. |
| stimulus | DOI:10.1126/science.760210; PMID 760210, scientific abstract | supports | Orias, Hamilton and Flacks report interruption of exchange after an osmotic shock. They also recovered self-fertilized cells. Their summary gives no direct account of the path of every nucleus. |
| origin | DOI:10.1093/genetics/91.4.657; PMID 17248904, scientific abstract | supports | The authors name Tetrahymena thermophila and attribute the inherited material of a cytogamous descendant to a single meiotic product of its parent. They acknowledge rare alternative outcomes. |
| failed-fusion | DOI:10.1093/genetics/118.4.627; PMID 3366365, scientific abstract | supports | Pronuclei crossed between partners, then divided separately. The authors describe homozygous progeny. Half carried a micronucleus and a macronucleus of different genetic origins. |
| separate | DOI:10.1091/mbc.E24-11-0503; PMC11974950, Results and Figure 3A caption | supports | In the nuclear positioning comparison, the cells failed to exchange pronuclei. After separation each had two micronuclei and its old macronucleus. This result limits the inference from a failure of nuclear exchange. |
| single | DOI:10.1093/genetics/132.4.1017; PMID 1459424, scientific abstract | supports | Cole and Bruns describe uniparental cytogamy. It is appropriate to follow the fate of an individual member of a pair. |
| sisters | DOI:10.1128/EC.00161-08; Paragraph before Table 1 and reference 125 | context_only | Frankel identifies the gametic nuclei as sisters derived from a single product of meiosis. Reference 125 is the 1979 Science report. This is a synthesis of the earlier evidence. |
| glossary | DOI:10.1534/genetics.114.169748; Glossary, cytogamy | context_only | Ruehle and colleagues describe self-fertilization in both members of a pair. The fusing partners within each cell are pronuclei. The definition illustrates one route. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon 5911 and its descendant 312017 | supports | The experimental species and the SB210 reference strain have different identifiers. The species name alone does not identify the experimental material as SB210. |
| prior | reviews/structured/20261216T154945Z-cytogamy-tetrahymena-sister-nuclei/review.yaml; Previous assessment of Tetrahymena selection and sister nuclei | context_only | The earlier assessment supports the ordinary selection step and limits extrapolation to the choice between transfer and fusion. Its two protein examples remain unchanged. |

## Limits And Additional Notes

- The archived primary abstracts establish a reported block in exchange and self-fertilization. They do not show the trajectories of both pronuclei in a single cell.
- The 2025 comparison draws on the article text and caption. No independent scoring of original images here.
- The molecular signal for sister fusion and the identity of the experimental strains remain open. The two earlier protein examples concern nuclear selection in ordinary conjugation.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.
- The stimulus has a descriptive label. A general ontology term for the response to osmotic stress would identify a different process. The original library status of each source is retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T162001Z-cytogamy-nuclear-exchange
kind: record
repository: CultureBotAI/TraitMech
title: When does a failure of nuclear exchange lead to self-fertilization?
started_at: '2026-12-27T16:12:05Z'
finished_at: '2026-12-27T16:20:01Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary abstracts, a later article,
    two secondary accounts, the taxonomy and the rendered graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Osmotic shock interrupted exchange in the reported Tetrahymena experiments.
  Retained nuclei can remain separate. Exchanged nuclei can divide independently and
  yield homozygous progeny. The graph distinguishes these possibilities from fusion
  of sister pronuclei.
scope:
  description: Review the added cause of blocked exchange, the distinction between
    retention and fusion, and the evidence for the genetic interpretation.
  selection: The two 1979 reports address different aspects of the same phenotype.
    Independent comparisons test whether failed exchange or homozygosity alone identifies
    cytogamy.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000623
  exclusions:
  - target: New assessment of the protein assignments in ordinary conjugation
    reason: The two references and their edges were checked for preservation against
      the previous review. The present change concerns a later event.
source:
  git_revision: 7152ead6a1d517312f49e9a959ff81f823b7f41f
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
    sha256: 14a9976603bdfb518673bed970024b326f9e6d9f290d19a1518022f72e625ab8
    role: context
  - path: app/dashboard/priority.json
    sha256: 3a8a6740a2c07362f64fe9a088292495493d015f2ffd3b8f55b79ded2bf8486e
    role: context
  - path: app/discussions/data.js
    sha256: 92f6f7775b85a971274c7730af9fe2c6ac2fe3679492f43600ce603fb42f0fee
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 14ecbfb40bf02aeba1dbe278885eb52a12af254f2ff2f7d2c0fc46e11f8332b4
    role: context
  - path: data/traits/physiology/anisogamy.yaml
    sha256: 87500455584bd16e93c9e654d676e76277868c6bbebcce5785c883d8691a99a0
    role: context
  - path: data/traits/physiology/autogamy.yaml
    sha256: df86937dc8bf18f8f107ff1faaac17e227ce672583c72773baedf61fd41a1208
    role: context
  - path: data/traits/physiology/automixis.yaml
    sha256: d8addd2cb1293c1d00761b9b5e6b7f38e4d5ed2c106e28f4e945e678a58f3079
    role: context
  - path: data/traits/physiology/cytogamy.yaml
    sha256: 60da5b5e1c4541ec0ffb3c79bc3cbe5e27edd2f30e4101232f8c60e21cb32f2b
    role: target
  - path: data/traits/physiology/heterothallism.yaml
    sha256: b9037b8fdbb778659e1a7cdaf333cfd6de6043149ad13f46ec4644f06df7dc8e
    role: context
  - path: data/traits/physiology/isogamy.yaml
    sha256: b3ceea7ae0ca74edb7155f3f85a475f04f22fe2093e49ee914dc998951c6ee0e
    role: context
  - path: data/traits/physiology/oogamy.yaml
    sha256: 631cad57e6980c9a414aa69ab0aca3008d55615433710e7ec8fcf639138194e5
    role: context
  - path: data/traits/physiology/paedogamy.yaml
    sha256: ad75580729ba4ae0f8bb094c5b867f8ca72fa6876338fc21a140f3e4c55497a7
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
  - path: history/records/anisogamy/2026-10-05T125635Z-codex-9fccb1.yaml
    sha256: c7fd4d340749176bcffa5cf4015a1db2789fe4d48e6bcd770fc75bf2bd2730bd
    role: context
  - path: history/records/anisogamy/2026-10-05T132012Z-codex-a6b92e.yaml
    sha256: b7a8f6d4f3aff03d5ada82404e36ee69535b820e3e1dee8f86a714807e2b0930
    role: context
  - path: history/records/anisogamy/2026-10-05T141605Z-codex-9dccf9.yaml
    sha256: 63d1841d3870e9fc93b6d09ef5adc3ccc3306a7e56a6f6711477ea65f8e14742
    role: context
  - path: history/records/autogamy/2026-10-05T151935Z-codex-0c4e3d.yaml
    sha256: 5d3f1b66b7af7a0042147a2be97f048802c66e2bbc1956326d3619b71b499d6a
    role: context
  - path: history/records/autogamy/2026-10-05T161647Z-codex-0a479d.yaml
    sha256: 6327c30a35d373142622b37d9a2147f4e16c62241696497bf387515292e874ea
    role: context
  - path: history/records/autogamy/2026-10-05T171617Z-codex-f0e552.yaml
    sha256: ab31d05ab58c2f565962142f2fad21df4fd29431a3c3f170f25ee53d2a5de382
    role: context
  - path: history/records/autogamy/2026-10-05T171931Z-codex-6fd05f.yaml
    sha256: fc7b37d3997745de9393bb80e358262dc9abde0e3460632453bf99c6d765021a
    role: context
  - path: history/records/autogamy/2026-10-05T182229Z-codex-828a43.yaml
    sha256: 95747ef26eff98045d3b9353e3d9441d95d2198a8d6145507a380d86f54d20d8
    role: context
  - path: history/records/automixis/2026-10-05T182225Z-codex-0c73f0.yaml
    sha256: 0d40a5436abc81b799ee199de2637f91b7c446dffb19b125b747045de9a8c02b
    role: context
  - path: history/records/cytogamy/2026-10-05T161646Z-codex-52aa0c.yaml
    sha256: f5f3be19a933f6bcd6c0699a22854636cd33fdead2a832a5509a1de7bac4e8dd
    role: context
  - path: history/records/cytogamy/2026-10-05T162100Z-codex-ce8b1e.yaml
    sha256: 99a4c86c6ccab0b4f35e72a4dda854ab82a7edd27a348354ea0d67b35d950b02
    role: context
  - path: history/records/cytogamy/2026-10-05T182232Z-codex-44352d.yaml
    sha256: b215dd0e051c7342ba32da1f3eeb5b3d09123922765f9f1ad557cf46f4a982de
    role: context
  - path: history/records/cytogamy/2026-12-16T145448Z-codex-d47763.yaml
    sha256: b52e59dda7728021fe4c35a6a1ab61a9acb93dad4fd94509f047a014006450e6
    role: context
  - path: history/records/cytogamy/2026-12-27T161356Z-codex-48b089.yaml
    sha256: d5c37772771c33cbcfe079a07a54dcd8175ad3186222a3e48f7fd0b492386369
    role: context
  - path: history/records/heterothallism/2026-10-05T021135Z-codex-15cdd6.yaml
    sha256: b9128591c540e12a09a31a01830d56896d9aa53782cf3a1d770b29fd44744961
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 46b96b84d2f1c99b2680ce43b54a809ed82461be7f4595a12ba1498e4ea26bb7
    role: context
  - path: pages/category/ecology.html
    sha256: de979a60664b39d30b55a30ac47cde706bcae143579b5108db22d74d01a22455
    role: context
  - path: pages/category/environment.html
    sha256: bbf355c8ba6c03c1ef9dd33e50cf6733f82e057f3dca0171d93add955094041d
    role: context
  - path: pages/category/genomics.html
    sha256: 60d50921f2401f516c83aae59d035a3818380aa36866ebed137e9a42dd8144bc
    role: context
  - path: pages/category/metabolism.html
    sha256: a8ea24455804d0223e584b2a47cb920e3b1821d4108e0133e8acc33e1954014a
    role: context
  - path: pages/category/morphology.html
    sha256: be9af6faca59a3ce4721b97a7dd03878e0067d384ef6b6179c099942cc67b67e
    role: context
  - path: pages/category/observation.html
    sha256: cecc4e96e3d4f84c1fbb2126d1182e9a0d2a4b306a353e6533b32bc3b519b1b0
    role: context
  - path: pages/category/other.html
    sha256: 48ef4e55ccc490994352047f3373e0f29424b08ad33bd9ba0296d0c8f8df47e3
    role: context
  - path: pages/category/physiology.html
    sha256: 98c4405333f8bcdddbe0d51827379faa03d03ca31a11fcb44e88622ff357277d
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 48fb31625e2906cc6503408831778c9c651dd35e084c084385cdb0ce9f4d336f
    role: context
  - path: pages/category/upper.html
    sha256: 990d7a1a85f1c2456aec035cd89daa03f50af97ff0a02cc63f3f45a516d2775a
    role: context
  - path: pages/data/traits.json
    sha256: 77997bf3f4a0f236b55f4791b58d5729b91b342c45c5bf6ff26e6b9e7a030e65
    role: context
  - path: pages/graph.html
    sha256: 57fc11ebf925c4493dd09474a1df9920e3262162100260a57971c855f037a3dd
    role: context
  - path: pages/index.html
    sha256: db05acd8791907837e9028e79c955c810c94a444818344b9829445da048da5c9
    role: context
  - path: pages/map.html
    sha256: b5dd4ef044c88af978c6ba07e0cfcc7aecef9c160d2fbcc95f9f79f37caa9f6c
    role: context
  - path: pages/sequence-map.html
    sha256: 9cfe50a0292900243eec02e6e6103c1d04e21476c55107c446480674d4fdb352
    role: context
  - path: pages/traits/physiology/cytogamy.html
    sha256: a6af187366a81f8b1c90321a4fd7e3899723c642783f101d5c4742c2b41f8c23
    role: context
  - path: pages/umap.html
    sha256: 91063195121b13513fb6c8ead313b3b06d29432b0a1b171c7ee4b0310b7f01b4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9d53824c6bd621418cc76bec3f2d2f2167da5bc1ceb97f027e349e1aa6c86bbb
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5fbcd726395471dd166cda9e50cbfb79432ca080943800eceeee4de23f053d09
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 9f0884fb491f092aa18ab2e7be47d6f9ee90fc413db838700bce652b979edeee
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 6c03780313c777b9a42e17ef5ad9b2d6a064d7df5d58dcf2c289a2e5a6df9638
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c2579da8c4d5356cd19fdfb0845b7c80076c7dfc6ef19d6e23a592f3d02eae05
    role: context
  - path: research/cytogamy-causal-research-2026-12-16.md
    sha256: 473e90b542e35865716f3a6e06c6b9e05a3c019717b93cd2f104cc210a184d54
    role: context
  - path: research/cytogamy-causal-sources-2026-12-16.json
    sha256: de441445c666fc4aed91384d4333579344827492a9761678b92ffcf411df130a
    role: context
  - path: research/cytogamy-exchange-research-2026-12-27.md
    sha256: bf5918b4a434b14fed54285705114768b077154c5b7b87386663196c3fd3460d
    role: context
  - path: research/cytogamy-exchange-sources-2026-12-27.json
    sha256: 530d92096f8787e43f5db805b8c5d6d1ca3edc5d85dcb1824c7a28873ab5da35
    role: context
  - path: research/galvanotropism-causal-sources-2026-12-15.json
    sha256: 41248f37f03ce4dd805a3f0c3fe9a6c3a1fd5234396e22cea7b586aa9ad27d26
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/pseudobipolar_mating_system-causal-sources-2026-12-15.json
    sha256: af752b3a8352ac4ae8a4a7c54105a05e42a6a1d4088865afc5c2f34a24029f95
    role: context
  - path: research/thigmotropism-causal-sources-2026-12-15.json
    sha256: 7c57dbfde3a9a8d8736c2c066e3a9fe84c5169cf01d72edfd80bb6fced6105bc
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261216T154945Z-cytogamy-tetrahymena-sister-nuclei/review.yaml
    sha256: 6b3f0de435318798efc4f47ad279ed3cc0e3198d1de3882951ece5bb26e7e0dd
    role: context
  - path: reviews/structured/20261227T074126Z-paedogamy-parentage/review.yaml
    sha256: 6545fe8a7aa1bc28dde2dcc2d1bbd47003f865c8cdfd60f0500209da638cd063
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_anisogamy_trait.py
    sha256: 32a5b060d78847f2121b68dd07bc075b0543f39e721688593fc629afb309d192
    role: context
  - path: scripts/add_autogamy_trait.py
    sha256: 60f47b470ebf81e7974a383741565254bb6dbbec80dc08f5042d1008eb9604a5
    role: context
  - path: scripts/add_automixis_trait.py
    sha256: 72cc2408bcf655a5bef12f0e2cdec7392a2d9b92e2ed1db1ac8615707eea8b41
    role: context
  - path: scripts/add_cytogamy_trait.py
    sha256: 11f7be9bcdef251a549db16b237420b26502e48b9fab22c73a745b5b9ca18fe4
    role: context
  - path: scripts/add_heterothallism_trait.py
    sha256: 38f78895989e5fba9af23499b0ea406c2ef20ba29030c60d3d95a3aec22dcfbe
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/qualify_anisogamy_scope.py
    sha256: d893409e18f6ef98b9ea6c73216f1e5fc073653415a3ff0105e34b8af3208f7e
    role: context
  - path: scripts/qualify_autogamy_nuclear_origin.py
    sha256: 2c5608e2e7eb2a986e260aca07e4821eaf58f1d501947b4737371a9ccf93ae05
    role: context
  - path: scripts/qualify_cytogamy_scope.py
    sha256: 037d10d187fdc398408e62b4a14e16ca0b8d616f3742750169f62fd888db9151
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
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_cytogamy_trait.py
    sha256: 516139d9f7d7439a036bae1c7f9d2832a8094ce96a443e60bab00ff5952bc02f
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
  - path: tests/test_qualify_cytogamy_scope.py
    sha256: 4ec7783fbcec75e1f152ad2d20b778d8f36ce1d3c96509042e51d2d89036c550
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
  target_id: traitmech:000623
  path: data/traits/physiology/cytogamy.yaml
  label: cytogamy
  ownership_note: Evaluate the evidence linking an osmotic change to retention of
    sister pronuclei. Distinguish retention from fusion and distinguish nuclear exchange
    from inheritance.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 635 uses.
  target_ids:
  - traitmech:000623
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index now reports the alternative outcome after pronuclear exchange
    for the existing question. All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000623
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000623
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
  - traitmech:000623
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
  - traitmech:000623
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000623
  command: just validate data/traits/physiology/cytogamy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000623
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 409 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000623
  command: uv run --offline pytest -q --tb=short tests/test_add_cytogamy_trait.py
    tests/test_qualify_cytogamy_scope.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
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
  - traitmech:000623
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000623
  command: just validate-strict data/traits/physiology/cytogamy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 973 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000623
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
  - traitmech:000623
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference, an
    invalid support value, a physical driver on a molecular graph and an unknown node
    type.
  target_ids:
  - traitmech:000623
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Eight excerpts match the originals checked. The glossary distinguishes
    gametic nuclei from whole gametes. The Frankel paragraph cites the primary Science
    study as reference 125.
  target_ids:
  - traitmech:000623
  command: Check the primary abstracts, Results and two secondary accounts
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All eight nodes and seven edges are connected. The stimulus leads to retention.
    The original genetic edges and both reference proteins are unchanged. The discussion
    links to the 1988 comparison.
  target_ids:
  - traitmech:000623
  command: Compare the rendered graph and discussion with the curated record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 973 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000623
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000623
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 155 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000623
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
  - traitmech:000623
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the cytogamy row changed. It crossed the edge-count threshold and now lists
    the absence of synonyms as its only reason for attention. The two assertions failed
    on the same lines for both revisions.
  target_ids:
  - traitmech:000623
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cytogamy.yaml
  locator: Cytogamy graph and the discussion of pronuclear fate
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: The new edge ends at retention of the sisters in their cell of origin.
    Sister fusion is a separate event. The two protein contributions remain confined
    to the earlier selection of a meiotic product.
  snapshot_sha256: 60da5b5e1c4541ec0ffb3c79bc3cbe5e27edd2f30e4101232f8c60e21cb32f2b
- evidence_id: stimulus
  kind: primary_source
  reference: DOI:10.1126/science.760210
  locator: PMID 760210, scientific abstract
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: Orias, Hamilton and Flacks report interruption of exchange after an osmotic
    shock. They also recovered self-fertilized cells. Their summary gives no direct
    account of the path of every nucleus.
  snapshot_sha256: 317c70e351f415fba70b0bb1acba13b9f1b8eae3ddfa3709237407b60ba91fb1
- evidence_id: origin
  kind: primary_source
  reference: DOI:10.1093/genetics/91.4.657
  locator: PMID 17248904, scientific abstract
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: The authors name Tetrahymena thermophila and attribute the inherited material
    of a cytogamous descendant to a single meiotic product of its parent. They acknowledge
    rare alternative outcomes.
  snapshot_sha256: c83a3d5a41180910d7167633a779c010a61f411204a59c16f8aa0fae63fee66f
- evidence_id: failed-fusion
  kind: primary_source
  reference: DOI:10.1093/genetics/118.4.627
  locator: PMID 3366365, scientific abstract
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: Pronuclei crossed between partners, then divided separately. The authors
    describe homozygous progeny. Half carried a micronucleus and a macronucleus of
    different genetic origins.
  snapshot_sha256: e3f18e0b77fdefbcf6d520746ea4b922b990973ee182bc8a1739c9d56ff11793
- evidence_id: separate
  kind: primary_source
  reference: DOI:10.1091/mbc.E24-11-0503
  locator: PMC11974950, Results and Figure 3A caption
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: In the nuclear positioning comparison, the cells failed to exchange pronuclei.
    After separation each had two micronuclei and its old macronucleus. This result
    limits the inference from a failure of nuclear exchange.
  snapshot_sha256: 41fc67cb62c79ab216ed1c81c7364cc630254c2e2bc22806f97a2f7ffda1ccd5
- evidence_id: single
  kind: primary_source
  reference: DOI:10.1093/genetics/132.4.1017
  locator: PMID 1459424, scientific abstract
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: Cole and Bruns describe uniparental cytogamy. It is appropriate to follow
    the fate of an individual member of a pair.
  snapshot_sha256: 67a98977bd63f599989b8ab7a98915990a039ce46f60feab86850d7372e4f94e
- evidence_id: sisters
  kind: authority
  reference: DOI:10.1128/EC.00161-08
  locator: Paragraph before Table 1 and reference 125
  accessed_at: '2026-12-27T16:20:01Z'
  support: context_only
  summary: Frankel identifies the gametic nuclei as sisters derived from a single
    product of meiosis. Reference 125 is the 1979 Science report. This is a synthesis
    of the earlier evidence.
  snapshot_sha256: cf0e5c1acbb89c41438da7d7824cc588ae1f87915b88ee29833bf7340bbf637e
- evidence_id: glossary
  kind: authority
  reference: DOI:10.1534/genetics.114.169748
  locator: Glossary, cytogamy
  accessed_at: '2026-12-27T16:20:01Z'
  support: context_only
  summary: Ruehle and colleagues describe self-fertilization in both members of a
    pair. The fusing partners within each cell are pronuclei. The definition illustrates
    one route.
  snapshot_sha256: 3d36af062c992e67e6506e026184648b1349de7a5bf58858fadac7b50cd90a96
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon 5911 and its descendant 312017
  accessed_at: '2026-12-27T16:20:01Z'
  support: supports
  summary: The experimental species and the SB210 reference strain have different
    identifiers. The species name alone does not identify the experimental material
    as SB210.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261216T154945Z-cytogamy-tetrahymena-sister-nuclei/review.yaml
  locator: Previous assessment of Tetrahymena selection and sister nuclei
  accessed_at: '2026-12-27T16:20:01Z'
  support: context_only
  summary: The earlier assessment supports the ordinary selection step and limits
    extrapolation to the choice between transfer and fusion. Its two protein examples
    remain unchanged.
  snapshot_sha256: 6b3f0de435318798efc4f47ad279ed3cc0e3198d1de3882951ece5bb26e7e0dd
assessments:
- assessment_id: unit
  area: scope
  topic: What fuses in cytogamy?
  outcome: supported
  summary: Two gametic nuclei within a paired cell fuse. The trait applies to that
    cell. A report of two separate gametes fusing would require a different interpretation.
  target_ids:
  - traitmech:000623
  evidence_ids:
  - record
  - single
  - glossary
- assessment_id: retention
  area: graph
  topic: What does the additional edge explain?
  outcome: supported
  summary: The authors report that an osmotic change blocked reciprocal transfer.
    Retention is the immediate consequence for the sister nuclei in the cytogamous
    route. The direct causal arrow stops there.
  target_ids:
  - traitmech:000623
  evidence_ids:
  - stimulus
  - origin
  - sisters
  - record
- assessment_id: separation
  area: evidence
  topic: Does the lack of exchange imply self-fertilization?
  outcome: supported
  summary: The positioning study gives a counterexample with two micronuclei after
    separation. The study addresses another cause of failed exchange. It does not
    assign the osmotic effect to the proteins involved in positioning.
  target_ids:
  - traitmech:000623
  evidence_ids:
  - separate
  - stimulus
- assessment_id: inheritance
  area: evidence
  topic: Is homozygosity diagnostic?
  outcome: supported
  summary: Homozygous progeny also arose when exchange occurred and the pronuclei
    divided instead of fusing. The origins of the two nuclei can differ in one descendant.
  target_ids:
  - traitmech:000623
  evidence_ids:
  - origin
  - failed-fusion
- assessment_id: taxon
  area: provenance
  topic: Which observations support a strain assignment?
  outcome: supported
  summary: The reference proteins belong to SB210. The abstracts support the species
    example while leaving the particular strains open.
  target_ids:
  - traitmech:000623
  evidence_ids:
  - taxonomy
  - origin
  - prior
- assessment_id: limits
  area: consistency
  topic: Where does the molecular evidence end?
  outcome: supported
  summary: Rad5 and germline Iswi remain associated with selection in ordinary conjugation.
    The new evidence does not identify a molecular sensor or a protein that switches
    retained nuclei to sister fusion.
  target_ids:
  - traitmech:000623
  evidence_ids:
  - prior
  - record
  - separate
findings: []
actions: []
links:
- research/cytogamy-exchange-sources-2026-12-27.json
- research/cytogamy-exchange-research-2026-12-27.md
- history/records/cytogamy/2026-12-27T161356Z-codex-48b089.yaml
- research/cytogamy-causal-sources-2026-12-16.json
- research/cytogamy-causal-research-2026-12-16.md
- data/traits/physiology/automixis.yaml
- reviews/structured/20261216T154945Z-cytogamy-tetrahymena-sister-nuclei/review.yaml
- reviews/structured/20261227T074126Z-paedogamy-parentage/review.yaml
limitations:
- The archived primary abstracts establish a reported block in exchange and self-fertilization.
  They do not show the trajectories of both pronuclei in a single cell.
- The 2025 comparison draws on the article text and caption. No independent scoring
  of original images here.
- The molecular signal for sister fusion and the identity of the experimental strains
  remain open. The two earlier protein examples concern nuclear selection in ordinary
  conjugation.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
- The stimulus has a descriptive label. A general ontology term for the response to
  osmotic stress would identify a different process. The original library status of
  each source is retained.
tags:
- microbiology
- cytogamy
- ciliates
```
