# What does a shrinking prey cell tell us about myzocytosis?

- Review: 20261227T004514Z-contraction-and-peduncle-passage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T00:30:41.211162Z
- Finished UTC: 2026-12-27T00:45:14Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Plastids change shape as they pass through a peduncle. A diatom’s contents can also contract during feeding in a veil. The proposed change in the width of an opening in other grazers leaves the force behind the transfer unresolved.

## Scope And Provenance

Check which features distinguish the route of ingestion and which can explain what moves through the peduncle.

Selection: Two older scans contain comparisons with tube feeding that were missing from searches of the PDF text layer.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 568ef828b5ea85df37da248d6baf58173cccca0e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000631 | data/traits/physiology/myzocytosis.yaml | maintained | myzocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000631 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000631 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000631 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000631 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000631 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000631 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000631 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000631 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000631 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000631 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000631 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000631 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000631 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000631 | The structural canonical example audit passed with live resolution disabled. The example and its identifier are unchanged. |
| discussion and provenance tests | passed | True | traitmech:000631 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000631 | The candidate passed the guarded round trip, anchor and excerpt checks. Only the notes on Oxytoxum and the open discussion of transfer changed before the history entry. |
| source check | passed | True | traitmech:000631 | Checked eight passages. Read the two older comparisons on the printed pages and checked them against OCR. Checked the sequence after contact against the original Cooney article XML. |
| product comparison | passed | True | traitmech:000631 | The trait page contains the new passages and their explanations. The open question now includes nine evidence entries from five publications in the discussion index. Graph, protein and priority reports are unchanged. |
| qc | passed | True | traitmech:000631 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000631 | The 108 recorded inputs matched their Git blobs. |
| Corpus priority tests | failed | False | traitmech:000631 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000631 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The priority tables are identical. The target still needs a causal graph. |

## Scientific And Domain Assessments

### Which observation identifies passage through the peduncle?

identity: supported. Targets: traitmech:000631.

The strongest observation is a plastid changing shape as it moves through the narrow connection. The position of the prey before transfer and the later position of a plastid in a vacuole are less specific.

### Does a pause in swimming show that flow stops?

scope: supported. Targets: traitmech:000631.

The observation concerns swimming. The paper does not measure either flagellum during transfer or track flow along the tube.

### Is contraction specific to tube feeding?

consistency: supported. Targets: traitmech:000631.

The contents of a diatom contracted during pallium feeding as well. These reports concern different prey. They cannot establish a common cause of contraction or a common path into the grazer.

### Can an arrangement of microtubules identify the feeding mode?

evidence: supported. Targets: traitmech:000631.

The 1992 comparison found overlap. The state of the food in transit and the location of its breakdown are more informative.

### Can the inferred movement of the plate be assigned to Oxytoxum?

grounding: supported. Targets: traitmech:000631.

The authors discuss Oxyphysis oxytoxoides and Dinophysis rotundata. Oxytoxum lohmannii is a separate species in another genus. The plate comparison concerns passage through an opening.

### What moves the prey contents after contact?

graph: concern. Targets: traitmech:000631.

The current before contact explains how the prey approaches the feeding structure. A change in aperture could make room for a vacuole. Neither identifies a physical driver or a protein responsible for transfer through the peduncle.

## Findings

### transfer: The force driving transfer through the peduncle remains unresolved

major / open / confirmed; issue key: myzocytosis-native-feeding-mechanism.

Contraction of the prey also occurs in a different feeding mode. An inferred change in the opening of the grazer could permit movement without causing it. The observations of passage in Oxytoxum do not identify a driver.

## Recommended Actions And Acceptance Checks

### check-transfer

Review evidence linking a proposed driver to observed movement of prey contents through a peduncle after contact.

- Establish the feeding route and the time of movement in the same grazer.
- Distinguish delivery of prey to the grazer and deformation of material in transit from the cause of inward movement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/myzocytosis.yaml; Notes on the Oxytoxum observations and discussion of the driver of passage | supports | The record distinguishes contraction in a prey cell, movement through a tube and accommodation of a large food vacuole. The definition and example remain unchanged. |
| prior | reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.yaml; Prior review of passage through the peduncle and later plastid retention | context_only | The earlier review distinguishes plastids in transit from a retained plastid after whole-cell engulfment. The two studies of Oxytoxum also time different parts of the encounter. |
| contact | DOI:10.1111/jeu.13050; Results on feeding behavior, paragraph citing Figure S6 | supports | The current brought prey near the peduncle. The authors saw the longitudinal flagellum touching prey and report that swimming stopped after contact. They do not describe the motion of fluid inside the tube. |
| passage | DOI:10.1111/jeu.13050; Results describing epifluorescence and the interval of prey shrinkage | supports | Plastids changed shape during transfer through the tube. Shrinkage of the prey took 20–40 seconds. The microscopy concerns SPMC98. |
| contraction | DOI:10.1111/j.1529-8817.1986.tb00021.x; 1986, printed page 256, right column | supports | The authors describe contraction of the contents of Ditylum after attachment of a pseudopod. They suggest an enzyme might change membrane permeability. They compare the contraction with a published account of Paulsenella feeding on a diatom. |
| ribbons | DOI:10.1111/j.0022-3646.1992.00069.x; 1992, pages 77 and 79, Discussion | supports | Feeding tubes and veils can have similar arrangements of microtubules. The authors distinguish prey that breaks down in the veil from larger portions of cytoplasm moving through a tube. |
| plate | DOI:10.1111/j.0022-3646.1992.00069.x; 1992, page 81, right column | supports | The authors infer that a plate must give way when a large food vacuole passes in Oxyphysis and Dinophysis. They do not report watching such a plate propel a vacuole. |
| inventory | research/myzocytosis-geometry-sources-2026-12-27.json; Three source files, locators and eight passage checks | context_only | Page numbers refer to the printed journals. The 1986 scan jumps from page 252 to 256. The comparison is on page 256. The 1992 discussion is in a separate volume. |
| search | Archived articles and supplementary materials; Search for feeding tubes, organism names, isolate numbers, physical changes and the identifiers of the cited supplements | context_only | Four matches in extra library material concern plant anatomy, clinical feeding tubes or the tail of a larva. The scan search located the observations of contraction and the proposed movement of a plate. |

## Limits And Additional Notes

- The 1986 scan contains pages 249–252 and 256–258. The comparison on page 256 is available. Pages 253–255 and the 1982 paper cited for Paulsenella were outside this check.
- The 1992 study concerns the feeding apparatus of Protoperidinium. Its comparison with Oxyphysis and Dinophysis supplies a hypothesis about an opening in other taxa.
- The Cooney article was checked in XML. Figure S6 and videos were outside this inspection. No force measurement or protein assignment follows from these comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T004514Z-contraction-and-peduncle-passage
kind: record
repository: CultureBotAI/TraitMech
title: What does a shrinking prey cell tell us about myzocytosis?
started_at: '2026-12-27T00:30:41.211162Z'
finished_at: '2026-12-27T00:45:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the printed comparisons and article XML
    against the revised record. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Plastids change shape as they pass through a peduncle. A diatom’s contents
  can also contract during feeding in a veil. The proposed change in the width of
  an opening in other grazers leaves the force behind the transfer unresolved.
scope:
  description: Check which features distinguish the route of ingestion and which can
    explain what moves through the peduncle.
  selection: Two older scans contain comparisons with tube feeding that were missing
    from searches of the PDF text layer.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000631
  exclusions:
  - target: Earlier report on Paulsenella
    reason: The comparison was read in the 1986 Discussion.
  - target: Supplementary movies and Figure S6
    reason: The current inspection used the Cooney article text.
source:
  git_revision: 568ef828b5ea85df37da248d6baf58173cccca0e
  state: git_commit
  inputs:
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/discussions/data.js
    sha256: e813af14cef434a076d22bfaf6ddf1731fe6c48d7554a0d2accd4e11c43b516a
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
    sha256: 069ef27fa8ba043dbaef8a1fca8f04b11bf5ea12fa6d4100814adfbd9f550fda
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: b29a93d52a9eee479f765c1a7f70c0dcaf1530117cdde8b7a2b6db184edf3ac7
    role: target
  - path: data/traits/physiology/pallium_feeding.yaml
    sha256: 250ddde1d434dd852d78b4e3ca49aba47828af5241940ff070db3e3a5aa7e27d
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phagotrophy.yaml
    sha256: 18e485fd9bbadfd4331ae729ca7506b4e87f5bbbce1ca1e3376605616a54831a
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
  - path: history/records/myzocytosis/2026-10-06T005010Z-codex-1b70ed.yaml
    sha256: 0b5034b34755472339248b0e4e5439be324c655c7103b8fe645d1a68b80b1422
    role: context
  - path: history/records/myzocytosis/2026-12-27T003951Z-codex-81b8b6.yaml
    sha256: b1e7a667745036b2d8dcf03eb9bbe4d2da448bb949f9d11491c90b8aa3d9bd6e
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
    sha256: 21e8145d2f6a1d70bf0e36e1df8dac519d6b2c577585d423bf802372f7472f35
    role: context
  - path: pages/category/ecology.html
    sha256: 93daec9b26fbfe60002233dc737384c0e76c2e8915635a4e69e03d06cdad9f2b
    role: context
  - path: pages/category/environment.html
    sha256: ef4e55a4fc2f9bae5ae34373249562ef15b4e65fae8e2d1646745d544fa8f37c
    role: context
  - path: pages/category/genomics.html
    sha256: f2080fca6a554934b7a781e475dba6bf4225e9d94d6861a8d943d9e404e8c93d
    role: context
  - path: pages/category/metabolism.html
    sha256: 67311be25f980ba2ff7dd134e8711c68580140438a544fee518ce26aadd57948
    role: context
  - path: pages/category/morphology.html
    sha256: 23f381457d3f144794840c76a16666a293d640d49816b2c3ac1cf12844efc4e2
    role: context
  - path: pages/category/observation.html
    sha256: 352a01e150d3c077a25e47778949dc4242559549e741893f323a70f57c0ad6e4
    role: context
  - path: pages/category/other.html
    sha256: c4ee16f0f96c040f4144486333ef47e0324955c3867d62ad50f5e57c9f60d664
    role: context
  - path: pages/category/physiology.html
    sha256: 7a89107c586457b1a6313250ca20e5f71eaee3eb7930ca512d5dddb78d6d1eb4
    role: context
  - path: pages/category/quantitative_property.html
    sha256: ecffda9b40917136df1ccc6a4a60f09ba3dfbd1db5de6d90ff72c01c0fd24a80
    role: context
  - path: pages/category/upper.html
    sha256: 564e1f9f84d921fb5af4b92c29da00779c01129ca13565a355630a65a9acb72b
    role: context
  - path: pages/data/traits.json
    sha256: 9b99299e136b0abf6bfb0eefdd646d334ee8ddf04e5ee96f42efcb6ac9d594c4
    role: context
  - path: pages/graph.html
    sha256: 93d1b39ad260cff138849a327cba38aee675c37d7ec8bf431fd3958b3a6c169e
    role: context
  - path: pages/index.html
    sha256: 670600483926c36b69727ab27f2c26d57a67b1ed5c3a1c62863621f7c175c948
    role: context
  - path: pages/map.html
    sha256: 37bb9c7ba8ae8d3dd109a29603d97b6b0a76a6fc91b449fa1a930c91e5ee26bb
    role: context
  - path: pages/sequence-map.html
    sha256: ff811171e3b3823de28013fbd4547987b1cbc74cf84dcce1dd87cb267608f8fa
    role: context
  - path: pages/traits/physiology/myzocytosis.html
    sha256: 4ac4a37bdd3109b3b528cf17ed5022e9935fbb52187a96280c5fd7c7e922418d
    role: context
  - path: pages/umap.html
    sha256: 5bfbce6a6eb6cbbbcf2c3eec367db227a2a47cf50c19ea77a8bfb1bdc6e0901b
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
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
    role: context
  - path: research/myzocytosis-geometry-research-2026-12-27.md
    sha256: 03174834bdace58368aefbac32c94efc441e2eb13da1473075e8c5cb59cb2e9d
    role: context
  - path: research/myzocytosis-geometry-sources-2026-12-27.json
    sha256: 89d45d48dd91fa5f245f203cd6596c7530d26581c11cfe5481efdad62040ae8d
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.json
    sha256: b4c671d3b252d8616271d2e623fc93192821fb61bec112adec6dabec4f60d9d4
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.md
    sha256: 4ff7b2641c1b0630a6bda84be1c6321134767fade88d1b6072dee6d797a91a65
    role: context
  - path: research/myzocytosis-passage-research-2026-12-26.md
    sha256: 130c53771654a5d5d6690295ec01d92e7d40831cf33884bc59358ef17bbc1946
    role: context
  - path: research/myzocytosis-passage-sources-2026-12-26.json
    sha256: 332c20b45ca9e390d54d1cd1a62454e2712ba35a80d4b1e300bb3e1039b57a9b
    role: context
  - path: research/pallium_feeding-causal-sources-2026-12-26.json
    sha256: 9a9e38a620ad6895dc5625a92d26e6989085d0211bc7b5bbf46b0abeee3af708
    role: context
  - path: reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.md
    sha256: ce2c3fb886b801395cbda900c2c05fc5308fcaa73fcdaf53808de552ca3fe438
    role: context
  - path: reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.yaml
    sha256: 7284295eff5e7a15e72bce508733e6b829ce901ce8f2de302317e00726a6d6d8
    role: context
  - path: reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.md
    sha256: da76f4a850194ee6ea3a3d76c502e40e52b617c313288716ee1035d7f8238dd8
    role: context
  - path: reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.yaml
    sha256: af624973ccd807b561affcf34aeaa688df338b8950b1f805cf2bc580e9405cf8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_myzocytosis_trait.py
    sha256: 764fedf8cb1123c5db31a849169b462efe7117495666912f77800d6309f28f59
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
  path: data/traits/physiology/myzocytosis.yaml
  target_id: traitmech:000631
  label: myzocytosis
  ownership_note: Compare uptake through a feeding tube with engulfment. Check direct
    evidence from a free-living marine dinoflagellate and distinguish the tube from
    the force moving the prey contents.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
  target_ids:
  - traitmech:000631
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000631
  command: just validate-strict data/traits/physiology/myzocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The example and its identifier are unchanged.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the guarded round trip, anchor and excerpt checks.
    Only the notes on Oxytoxum and the open discussion of transfer changed before
    the history entry.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/marine-passage-archives-m5-v1748/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked eight passages. Read the two older comparisons on the printed pages
    and checked them against OCR. Checked the sequence after contact against the original
    Cooney article XML.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/marine-passage-archives-m5-v1748/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The trait page contains the new passages and their explanations. The open
    question now includes nine evidence entries from five publications in the discussion
    index. Graph, protein and priority reports are unchanged.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/marine-passage-archives-m5-v1748/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000631
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 108 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/marine-passage-archives-m5-v1748/inspect_final.py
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
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. The priority tables are identical. The target still needs
    a causal graph.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/marine-passage-archives-m5-v1748/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/myzocytosis.yaml
  locator: Notes on the Oxytoxum observations and discussion of the driver of passage
  accessed_at: '2026-12-27T00:45:14Z'
  support: supports
  summary: The record distinguishes contraction in a prey cell, movement through a
    tube and accommodation of a large food vacuole. The definition and example remain
    unchanged.
  snapshot_sha256: b29a93d52a9eee479f765c1a7f70c0dcaf1530117cdde8b7a2b6db184edf3ac7
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.yaml
  locator: Prior review of passage through the peduncle and later plastid retention
  accessed_at: '2026-12-27T00:45:14Z'
  support: context_only
  summary: The earlier review distinguishes plastids in transit from a retained plastid
    after whole-cell engulfment. The two studies of Oxytoxum also time different parts
    of the encounter.
  snapshot_sha256: af624973ccd807b561affcf34aeaa688df338b8950b1f805cf2bc580e9405cf8
- evidence_id: contact
  kind: primary_source
  reference: DOI:10.1111/jeu.13050
  locator: Results on feeding behavior, paragraph citing Figure S6
  accessed_at: '2026-12-27T00:45:14Z'
  support: supports
  summary: The current brought prey near the peduncle. The authors saw the longitudinal
    flagellum touching prey and report that swimming stopped after contact. They do
    not describe the motion of fluid inside the tube.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: passage
  kind: primary_source
  reference: DOI:10.1111/jeu.13050
  locator: Results describing epifluorescence and the interval of prey shrinkage
  accessed_at: '2026-12-27T00:45:14Z'
  support: supports
  summary: Plastids changed shape during transfer through the tube. Shrinkage of the
    prey took 20–40 seconds. The microscopy concerns SPMC98.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: contraction
  kind: primary_source
  reference: DOI:10.1111/j.1529-8817.1986.tb00021.x
  locator: 1986, printed page 256, right column
  accessed_at: '2026-12-27T00:45:14Z'
  support: supports
  summary: The authors describe contraction of the contents of Ditylum after attachment
    of a pseudopod. They suggest an enzyme might change membrane permeability. They
    compare the contraction with a published account of Paulsenella feeding on a diatom.
  snapshot_sha256: 99b228ebcc35ee92e2e3042cab9400e50d1c635d902f21924ec3d85896ac5a54
- evidence_id: ribbons
  kind: primary_source
  reference: DOI:10.1111/j.0022-3646.1992.00069.x
  locator: 1992, pages 77 and 79, Discussion
  accessed_at: '2026-12-27T00:45:14Z'
  support: supports
  summary: Feeding tubes and veils can have similar arrangements of microtubules.
    The authors distinguish prey that breaks down in the veil from larger portions
    of cytoplasm moving through a tube.
  snapshot_sha256: 58747926f6c31d572dc55f9656dfbc2ecd3c97541f61b7cb8e054f1ec8a5f6ec
- evidence_id: plate
  kind: primary_source
  reference: DOI:10.1111/j.0022-3646.1992.00069.x
  locator: 1992, page 81, right column
  accessed_at: '2026-12-27T00:45:14Z'
  support: supports
  summary: The authors infer that a plate must give way when a large food vacuole
    passes in Oxyphysis and Dinophysis. They do not report watching such a plate propel
    a vacuole.
  snapshot_sha256: 58747926f6c31d572dc55f9656dfbc2ecd3c97541f61b7cb8e054f1ec8a5f6ec
- evidence_id: inventory
  kind: record_content
  reference: research/myzocytosis-geometry-sources-2026-12-27.json
  locator: Three source files, locators and eight passage checks
  accessed_at: '2026-12-27T00:45:14Z'
  support: context_only
  summary: Page numbers refer to the printed journals. The 1986 scan jumps from page
    252 to 256. The comparison is on page 256. The 1992 discussion is in a separate
    volume.
  snapshot_sha256: 89d45d48dd91fa5f245f203cd6596c7530d26581c11cfe5481efdad62040ae8d
- evidence_id: search
  kind: search
  reference: Archived articles and supplementary materials
  locator: Search for feeding tubes, organism names, isolate numbers, physical changes
    and the identifiers of the cited supplements
  accessed_at: '2026-12-27T00:45:14Z'
  support: context_only
  summary: Four matches in extra library material concern plant anatomy, clinical
    feeding tubes or the tail of a larva. The scan search located the observations
    of contraction and the proposed movement of a plate.
  snapshot_sha256: dbb30d29eda873ee1889bea81d7261efd591ee06985b479b466fb0c4b27cbbb4
  search_scope: Searched 2,219 additional readable library units and 472 additional
    worktree units including ignored files. Checked the 21 available pages in two
    related studies by OCR and read the selected passages in the page images. Some
    archive members were unreadable. Uncached objects and movies were outside this
    check. The original account cited for Paulsenella was outside this inspection.
assessments:
- assessment_id: route
  area: identity
  topic: Which observation identifies passage through the peduncle?
  outcome: supported
  summary: The strongest observation is a plastid changing shape as it moves through
    the narrow connection. The position of the prey before transfer and the later
    position of a plastid in a vacuole are less specific.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - record
  - passage
  - prior
- assessment_id: swimming
  area: scope
  topic: Does a pause in swimming show that flow stops?
  outcome: supported
  summary: The observation concerns swimming. The paper does not measure either flagellum
    during transfer or track flow along the tube.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - contact
  - passage
- assessment_id: shape
  area: consistency
  topic: Is contraction specific to tube feeding?
  outcome: supported
  summary: The contents of a diatom contracted during pallium feeding as well. These
    reports concern different prey. They cannot establish a common cause of contraction
    or a common path into the grazer.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - contraction
  - passage
  - inventory
- assessment_id: apparatus
  area: evidence
  topic: Can an arrangement of microtubules identify the feeding mode?
  outcome: supported
  summary: The 1992 comparison found overlap. The state of the food in transit and
    the location of its breakdown are more informative.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - ribbons
  - passage
- assessment_id: genera
  area: grounding
  topic: Can the inferred movement of the plate be assigned to Oxytoxum?
  outcome: supported
  summary: The authors discuss Oxyphysis oxytoxoides and Dinophysis rotundata. Oxytoxum
    lohmannii is a separate species in another genus. The plate comparison concerns
    passage through an opening.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - plate
  - record
  - inventory
- assessment_id: mechanism
  area: graph
  topic: What moves the prey contents after contact?
  outcome: concern
  summary: The current before contact explains how the prey approaches the feeding
    structure. A change in aperture could make room for a vacuole. Neither identifies
    a physical driver or a protein responsible for transfer through the peduncle.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - contact
  - passage
  - plate
  - contraction
  - search
findings:
- finding_id: transfer
  issue_key: myzocytosis-native-feeding-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The force driving transfer through the peduncle remains unresolved
  description: Contraction of the prey also occurs in a different feeding mode. An
    inferred change in the opening of the grazer could permit movement without causing
    it. The observations of passage in Oxytoxum do not identify a driver.
  target_ids:
  - traitmech:000631
  field_paths:
  - causal_graphs
  - discussions#myzocytosis-native-feeding-mechanism
  evidence_ids:
  - record
  - contact
  - passage
  - contraction
  - ribbons
  - plate
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
actions:
- action_id: check-transfer
  description: Review evidence linking a proposed driver to observed movement of prey
    contents through a peduncle after contact.
  finding_ids:
  - transfer
  target_ids:
  - traitmech:000631
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
  acceptance_checks:
  - Establish the feeding route and the time of movement in the same grazer.
  - Distinguish delivery of prey to the grazer and deformation of material in transit
    from the cause of inward movement.
links:
- research/myzocytosis-geometry-sources-2026-12-27.json
- research/myzocytosis-geometry-research-2026-12-27.md
- history/records/myzocytosis/2026-12-27T003951Z-codex-81b8b6.yaml
- reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.yaml
limitations:
- The 1986 scan contains pages 249–252 and 256–258. The comparison on page 256 is
  available. Pages 253–255 and the 1982 paper cited for Paulsenella were outside this
  check.
- The 1992 study concerns the feeding apparatus of Protoperidinium. Its comparison
  with Oxyphysis and Dinophysis supplies a hypothesis about an opening in other taxa.
- The Cooney article was checked in XML. Figure S6 and videos were outside this inspection.
  No force measurement or protein assignment follows from these comparisons.
tags:
- microbiology
- dinoflagellates
- feeding
```
