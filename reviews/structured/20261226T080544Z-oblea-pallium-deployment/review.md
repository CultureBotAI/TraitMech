# How the pallium of Oblea rotunda forms a pocket around prey

- Review: 20261226T080544Z-oblea-pallium-deployment
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:57:15Z
- Finished UTC: 2026-12-26T08:05:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The tip of the pallium spreads over the prey after contact while its base remains connected to Oblea. This geometry explains enclosure outside the cell body. The figures leave digestive chemistry and the route of nutrient uptake open.

## Scope And Provenance

Review the physical explanation of enclosure in Oblea rotunda, its species assignment and the three existing record excerpts.

Selection: The archived drawings and observations describe the stage at which a narrow extension expands around the prey in the canonical example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 453698f9ee3e4196228dfd42efd61d8591b4fab7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000632 | data/traits/physiology/pallium_feeding.yaml | maintained | pallium feeding |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000632 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000632 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000632 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000632 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000632 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000632 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000632 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000632 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000632 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000632 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000632 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000632 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000632 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000632 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000632 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000632 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000632 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000632 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000632 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000632 | The dashboard reflects the new curation timestamp and 945 records with graphs. |
| focused tests | passed | True | traitmech:000632 | All 202 focused tests passed, including the original pallium feeding record writer and physical evidence checks. |
| history recheck | passed | True | traitmech:000632 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000632 | The individual record passed strict validation. |
| candidate | passed | True | traitmech:000632 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. The three edge quotations and all three record quotations matched the archived sources after joining line breaks and normalizing the hyphen in the growth abstract. |
| product comparison | passed | True | traitmech:000632 | The record and the generated page agree on the physical driver, the edge and its three evidence items. The record remains a physical example with zero attributed proteins. |
| qc | passed | True | traitmech:000632 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000632 | The 90 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Where does digestion occur?

identity: supported. Targets: traitmech:000632.

The definition places digestion outside the main cell body. On page 256 the authors describe digestion within a feeding vacuole when the pallium surrounds the prey completely. They also describe partial enclosure. The definition accommodates both cases and avoids assigning a single membrane topology to the class.

### What does the narrow extension do after contact?

graph: supported. Targets: traitmech:000632.

In Figure 2B, a narrow extension reaches a Pyramimonas cell, broadens at its tip and wraps the prey while maintaining a connection to Oblea. Widening over the prey surface creates a pocket at the end of the extension. The edge from lateral_spread_over_attached_prey to pallium_feeding_trait explains how the feeder can process prey outside its rigid covering. Page 256 specifically includes Oblea among the feeders seen to spread the pallium after contact.

### Can the drawings establish transport?

evidence: supported. Targets: traitmech:000632.

The abstract on page 249 describes passage of liquefied material through the pallium. Figure 2B resolves the position of the food and the shape of the pallium over time. The record and the third edge quotation cite the same abstract. Neither that repetition nor the drawing supplies an independent measurement of flux. The authors present diffusion through diatom pores on page 257 as a hypothesis.

### Which cells support the physical explanation?

grounding: supported. Targets: traitmech:000632.

Table 1 and Figure 2B pair Oblea rotunda with Pyramimonas. The archived species record confirms NCBITaxon:402581. The growth abstract also identifies Oblea as a pallium feeder. The laboratory observations cannot link the culture to the field individuals or assign an isolate to the graph.

### Can sections from other feeders identify the machinery in Oblea?

scope: supported. Targets: traitmech:000632.

Figure 12 shows degraded diatom contents in Protoperidinium spinulosum. Page 81 leaves open whether preparation removed a membrane. The Kolkwitziella abstract places vesicles near microtubules. These observations establish neither a transport function for a named protein nor a mechanism in Oblea. The membrane and hierarchy discussions remain open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| veilpdf | doi:10.1111/j.1529-8817.1986.tb00021.x; https://www.whoi.edu/cms/files/Jacobson_%26_Anderson_1986_JP_feeding_30828.pdf — Jacobson and Anderson (1986), pages 249–252 and 256–257. Abstract, collection methods, Table 1, Figure 2B and the discussion of contact, enclosure and digestion. | supports | The Oblea drawing shows the connection to Pyramimonas at 0, 20, 30 and 50 seconds. The authors include Oblea in the group in which the narrow extension spread sideways after contact. They place digestion in the complete pocket outside the theca. Page 257 treats diffusion through diatom pores as a hypothesis. |
| sectionpdf | doi:10.1111/j.0022-3646.1992.00069.x; https://www.whoi.edu/cms/files/Jacobson%26Anderson_1992_Proto-ultrastructrure_31161.pdf — Jacobson and Anderson (1992), introduction on page 69, Figures 9–12 on page 73 and discussion on page 81. | context_only | Sections of Protoperidinium spinulosum show a pallium around a diatom and its projections. Figure 12 shows degraded cytoplasm. The authors consider both loss during fixation and reorganization of the inner membrane in life. These sections do not show the time course in Oblea. |
| growthcross | doi:10.4319/lo.1993.38.5.0965; https://api.crossref.org/works/10.4319/lo.1993.38.5.0965 — Crossref abstract for the growth and grazing study of Oblea rotunda. | supports | The laboratory observations support the feeding mode across several foods. The abstract does not identify the field specimens in Figure 2B. |
| collarpub | doi:10.1016/j.ejop.2024.126120; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=39378767&amp;retmode=xml — PubMed abstract, PMID 39378767, on the feeding apparatus of Kolkwitziella acuta. | context_only | The authors describe vesicles along a strand of microtubules associated with an extruded pallium. Their positions alone cannot identify a motor or demonstrate transport in Oblea. |
| obleatax | source:uniprot:taxonomy-402581-json; https://rest.uniprot.org/taxonomy/402581.json — Archived UniProt Taxonomy response, scientific name, rank and identifier. | supports | The species entry pairs Oblea rotunda with taxon 402581. It gives no isolate identity for the field example. |

## Limits And Additional Notes

- Pages 253–255 of the 1986 scan are missing. The graph uses the available sequence and text. Scanned excerpts were checked visually and against local optical character recognition. Line breaks in the scans and the typographic hyphen in the growth abstract were normalized.
- The 1986 abstract describes transport across observations. Figure 2B shows changing geometry. The graph makes no claim about an obligatory filament, complete enclosure in every encounter, digestive chemistry or transmembrane uptake.
- The two other species provide context only. The later growth and fine structure comparisons were checked at abstract level.
- The archived taxonomy receipt records pending publication. Registration of the four literature sources remains unverified. All five checks used local material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T080544Z-oblea-pallium-deployment
kind: record
repository: CultureBotAI/TraitMech
title: How the pallium of Oblea rotunda forms a pocket around prey
started_at: '2026-12-26T07:57:15Z'
finished_at: '2026-12-26T08:05:44Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived scans with the excerpts, checked
    the timed drawings and compared the rendered graph with the record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The tip of the pallium spreads over the prey after contact while its base
  remains connected to Oblea. This geometry explains enclosure outside the cell body.
  The figures leave digestive chemistry and the route of nutrient uptake open.
scope:
  description: Review the physical explanation of enclosure in Oblea rotunda, its
    species assignment and the three existing record excerpts.
  selection: The archived drawings and observations describe the stage at which a
    narrow extension expands around the prey in the canonical example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000632
  exclusions:
  - target: Molecular drivers of digestion and uptake
    reason: The available observations do not identify the machinery in Oblea.
  - target: Feeding hierarchy and cross-species generality
    reason: The mechanism concerns the encounter in Figure 2B. Other feeders may partly
      enclose their food.
source:
  git_revision: 453698f9ee3e4196228dfd42efd61d8591b4fab7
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
    sha256: edf2ef68a7a754bc0b05db5b71ad92ab65934aa1a2a20f0b929644f461fe13b7
    role: context
  - path: app/dashboard/priority.html
    sha256: 894430d921a5b2fa35299b27b8a06c11c264c8bb98ae409dff0d5af8a9f3009f
    role: context
  - path: app/dashboard/priority.json
    sha256: 9539ee456b895f9bda98c97a320be48c1abbba41b7929051afd83dd3d5b030a2
    role: context
  - path: app/discussions/data.js
    sha256: 33ffd87c27e36ff9f35102506651392328f003f43d75a961a2b6e90f0cbecebc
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
  - path: dashboard/coverage.png
    sha256: a1f9dbb46c34fdcd2c2e7579e8647a5ab1f99ee4e5d8fc62e700a8b4cb0cbc09
    role: context
  - path: dashboard/index.html
    sha256: fde6d3b5cd6a047e59f2e639ddb59179a9d4a132186a6aabdefa98196db2f020
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: f19a51c942d6a585ef44252829d84ff18d18fc95337b6264bfed9b44d31d2ef7
    role: context
  - path: data/traits/physiology/pallium_feeding.yaml
    sha256: 250ddde1d434dd852d78b4e3ca49aba47828af5241940ff070db3e3a5aa7e27d
    role: target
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
  - path: history/records/pallium_feeding/2026-10-06T015404Z-codex-ed2904.yaml
    sha256: 739db9ea92e6900f8853debcb31fdb8d725804588dc215496df0a1011d84f424
    role: context
  - path: history/records/pallium_feeding/2026-10-06T015504Z-codex-50f5d8.yaml
    sha256: 5a6155cbf8caf02f30dfcdd43e50bdfc033c4cc5d4aab4ef1d4dc81e933e51ef
    role: context
  - path: history/records/pallium_feeding/2026-12-26T080030Z-codex-573f78.yaml
    sha256: 9dac52d9a27458ccd73f96a6c531f84c34b5f5ab51b1d380e1b2f784a14cac9c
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
    sha256: 324634dabd2a66839e45e82190cdb6cbef14409b77dc63626bd17cf1c8621eb4
    role: context
  - path: pages/category/ecology.html
    sha256: 246a2448682550e9b3f80a63ccb36c7f9a062bcec311e632888d4b11d2179e44
    role: context
  - path: pages/category/environment.html
    sha256: 54c9f7d6b953c44af2326200add3aa6d6b02c338caeaf8b0033464753741e844
    role: context
  - path: pages/category/genomics.html
    sha256: 859731d11ed79bc5afe50d1f6c4f8bd5a6f766d02051a41cd44501a1b142ac11
    role: context
  - path: pages/category/metabolism.html
    sha256: 39dd87d7644eae7dfb1156013c73a174e633396c31d84e5a781dab1570f277e9
    role: context
  - path: pages/category/morphology.html
    sha256: 260ac2ff3fd4028055d9f34a1527584a7f00d635a4e8e8d99ba0c5c5603b9104
    role: context
  - path: pages/category/observation.html
    sha256: ef3cc6efb880b104a4d0edf6b4fdcf54922f053e1456e1a48446dff223fe55a4
    role: context
  - path: pages/category/other.html
    sha256: 8d8db3b80c7a9a127da645c04dfff00e46694b55b4784ef11bc60f44481f1fe8
    role: context
  - path: pages/category/physiology.html
    sha256: 06c7822a285d5629fdfc9a7b103b4176106a818b39f5b40f6974d58a374f3a8e
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 23fdff7c97d0101acbbb316f10b3d526e424a91f54398ca6c4d3c074b275f9dd
    role: context
  - path: pages/category/upper.html
    sha256: 39b35d623b01000c770dbf60f8690100a1081364e0d2fd42265814e0a5db9aef
    role: context
  - path: pages/data/traits.json
    sha256: 54fdbfb25cb99affe727efbdc8212cfb2746d29f026d7b83990f7bd24d371d12
    role: context
  - path: pages/graph.html
    sha256: 77937674a9a0ed3de5e9266432503643f2c6164efd4455914c0c07a40f7817d1
    role: context
  - path: pages/index.html
    sha256: ee5ea98b2bc486d2f866fcb5ab2b13c9bce3357f40333aea5f2c7c9bc953d5e7
    role: context
  - path: pages/map.html
    sha256: 6de715b94d2c7e9d0c11f922115453e10883b0add3c9489344c59d5c7227975b
    role: context
  - path: pages/sequence-map.html
    sha256: 5b8e71b6d17afc5ef763de7b1d9c2e3db390c1fbf03cea3d5dd23aa13bee4d8f
    role: context
  - path: pages/traits/physiology/pallium_feeding.html
    sha256: 4ef6408cc3bfbfd9813426978786153e414d802fe8c6297d13d6ec8f676c1af2
    role: context
  - path: pages/umap.html
    sha256: 00d1b6d9200d667d01a7b7ef18005835fae52acd85deece8baa036baeed6832b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e5204b137f103e5bd5afe93ffda616b69388df1e446a906bab78891c4730ff71
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1c55efb05fe3a16498e6bcc4b9d321ad7fa70574aee3f9acdbcd17399e1f5591
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b0074e7956dda3629b8902d8c4c98a7306c1c4ad5c6c074ab0a5b3df4466f08e
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ff0baeb6116f432f74e8d75e8c1c315229123aaa291a36012ee874aa5948b75d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/pallium_feeding-causal-research-2026-12-26.md
    sha256: 40a3b2ab623e407501f3ebaec716b747cc60e6679cf7921f9cd125297bbc3ccb
    role: context
  - path: research/pallium_feeding-causal-sources-2026-12-26.json
    sha256: 9a9e38a620ad6895dc5625a92d26e6989085d0211bc7b5bbf46b0abeee3af708
    role: context
  - path: research/pallium_feeding-mechanism-assessment-2026-12-17.json
    sha256: db2e1b190a75125f31c87d83c8a7928f74dd0f6f7f817a0fcef9c7e47ac7eba0
    role: context
  - path: research/pallium_feeding-mechanism-assessment-2026-12-17.md
    sha256: 6050c60dc049afa928ac6d3a0cff2031b087857a43d20d2a8e050dd4098680fc
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_pallium_feeding_trait.py
    sha256: 695765f1df0c278b71ad843fffa7bfae8db7fbd4856c9593c830d838cb011005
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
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
  - path: tests/test_add_pallium_feeding_trait.py
    sha256: 2d94a808fbbebce75f0a640a29721626f359596d96fb9a3ad40c834b86019db3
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/pallium_feeding.yaml
  target_id: traitmech:000632
  label: pallium feeding
  ownership_note: Assess direct observations of the dinoflagellate pallium, food enclosure
    and transfer of nutrients. Check evidence for any proposed protein function in
    a named feeder.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000632
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000632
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
  - traitmech:000632
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 945 records with
    graphs.
  target_ids:
  - traitmech:000632
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 202 focused tests passed, including the original pallium feeding record
    writer and physical evidence checks.
  target_ids:
  - traitmech:000632
  command: uv run --offline pytest -q --tb=short tests/test_add_pallium_feeding_trait.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000632
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000632
  command: just validate-strict data/traits/physiology/pallium_feeding.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. The three edge quotations and all three record
    quotations matched the archived sources after joining line breaks and normalizing
    the hyphen in the growth abstract.
  target_ids:
  - traitmech:000632
  command: .venv/bin/python .temp/causal-20261210/pallium-m5-v1639/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the physical driver, the edge
    and its three evidence items. The record remains a physical example with zero
    attributed proteins.
  target_ids:
  - traitmech:000632
  command: .venv/bin/python .temp/causal-20261210/pallium-m5-v1639/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000632
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 90 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000632
  command: .venv/bin/python .temp/causal-20261210/pallium-m5-v1639/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: veilpdf
  kind: primary_source
  reference: doi:10.1111/j.1529-8817.1986.tb00021.x
  locator: https://www.whoi.edu/cms/files/Jacobson_%26_Anderson_1986_JP_feeding_30828.pdf
    — Jacobson and Anderson (1986), pages 249–252 and 256–257. Abstract, collection
    methods, Table 1, Figure 2B and the discussion of contact, enclosure and digestion.
  accessed_at: '2026-12-26T08:00:49Z'
  support: supports
  summary: The Oblea drawing shows the connection to Pyramimonas at 0, 20, 30 and
    50 seconds. The authors include Oblea in the group in which the narrow extension
    spread sideways after contact. They place digestion in the complete pocket outside
    the theca. Page 257 treats diffusion through diatom pores as a hypothesis.
  snapshot_sha256: 99b228ebcc35ee92e2e3042cab9400e50d1c635d902f21924ec3d85896ac5a54
- evidence_id: sectionpdf
  kind: primary_source
  reference: doi:10.1111/j.0022-3646.1992.00069.x
  locator: https://www.whoi.edu/cms/files/Jacobson%26Anderson_1992_Proto-ultrastructrure_31161.pdf
    — Jacobson and Anderson (1992), introduction on page 69, Figures 9–12 on page
    73 and discussion on page 81.
  accessed_at: '2026-12-26T08:00:49Z'
  support: context_only
  summary: Sections of Protoperidinium spinulosum show a pallium around a diatom and
    its projections. Figure 12 shows degraded cytoplasm. The authors consider both
    loss during fixation and reorganization of the inner membrane in life. These sections
    do not show the time course in Oblea.
  snapshot_sha256: 58747926f6c31d572dc55f9656dfbc2ecd3c97541f61b7cb8e054f1ec8a5f6ec
- evidence_id: growthcross
  kind: primary_source
  reference: doi:10.4319/lo.1993.38.5.0965
  locator: https://api.crossref.org/works/10.4319/lo.1993.38.5.0965 — Crossref abstract
    for the growth and grazing study of Oblea rotunda.
  accessed_at: '2026-12-26T08:00:49Z'
  support: supports
  summary: The laboratory observations support the feeding mode across several foods.
    The abstract does not identify the field specimens in Figure 2B.
  snapshot_sha256: d20c4b7e98a6f6f019809bdf9912ade629fba9b08b5096cd1ac29349b3206e1e
- evidence_id: collarpub
  kind: primary_source
  reference: doi:10.1016/j.ejop.2024.126120
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39378767&retmode=xml
    — PubMed abstract, PMID 39378767, on the feeding apparatus of Kolkwitziella acuta.
  accessed_at: '2026-12-26T08:00:49Z'
  support: context_only
  summary: The authors describe vesicles along a strand of microtubules associated
    with an extruded pallium. Their positions alone cannot identify a motor or demonstrate
    transport in Oblea.
  snapshot_sha256: 124f9dcbf2e57c36a4f7e10c49c1072216ba5ed0ba0c2d3745205a4a7f7816cd
- evidence_id: obleatax
  kind: database
  reference: source:uniprot:taxonomy-402581-json
  locator: https://rest.uniprot.org/taxonomy/402581.json — Archived UniProt Taxonomy
    response, scientific name, rank and identifier.
  accessed_at: '2026-12-26T08:00:49Z'
  support: supports
  summary: The species entry pairs Oblea rotunda with taxon 402581. It gives no isolate
    identity for the field example.
  snapshot_sha256: 1dc195caa8e356c9ba628677e298784bb2ca36f54f9db2affcec467d35fc516e
assessments:
- assessment_id: identity
  area: identity
  topic: Where does digestion occur?
  outcome: supported
  summary: The definition places digestion outside the main cell body. On page 256
    the authors describe digestion within a feeding vacuole when the pallium surrounds
    the prey completely. They also describe partial enclosure. The definition accommodates
    both cases and avoids assigning a single membrane topology to the class.
  target_ids:
  - traitmech:000632
  evidence_ids:
  - veilpdf
  - sectionpdf
- assessment_id: wrap
  area: graph
  topic: What does the narrow extension do after contact?
  outcome: supported
  summary: In Figure 2B, a narrow extension reaches a Pyramimonas cell, broadens at
    its tip and wraps the prey while maintaining a connection to Oblea. Widening over
    the prey surface creates a pocket at the end of the extension. The edge from lateral_spread_over_attached_prey
    to pallium_feeding_trait explains how the feeder can process prey outside its
    rigid covering. Page 256 specifically includes Oblea among the feeders seen to
    spread the pallium after contact.
  target_ids:
  - traitmech:000632
  evidence_ids:
  - veilpdf
- assessment_id: transport
  area: evidence
  topic: Can the drawings establish transport?
  outcome: supported
  summary: The abstract on page 249 describes passage of liquefied material through
    the pallium. Figure 2B resolves the position of the food and the shape of the
    pallium over time. The record and the third edge quotation cite the same abstract.
    Neither that repetition nor the drawing supplies an independent measurement of
    flux. The authors present diffusion through diatom pores on page 257 as a hypothesis.
  target_ids:
  - traitmech:000632
  evidence_ids:
  - veilpdf
- assessment_id: species
  area: grounding
  topic: Which cells support the physical explanation?
  outcome: supported
  summary: Table 1 and Figure 2B pair Oblea rotunda with Pyramimonas. The archived
    species record confirms NCBITaxon:402581. The growth abstract also identifies
    Oblea as a pallium feeder. The laboratory observations cannot link the culture
    to the field individuals or assign an isolate to the graph.
  target_ids:
  - traitmech:000632
  evidence_ids:
  - veilpdf
  - obleatax
  - growthcross
- assessment_id: machinery
  area: scope
  topic: Can sections from other feeders identify the machinery in Oblea?
  outcome: supported
  summary: Figure 12 shows degraded diatom contents in Protoperidinium spinulosum.
    Page 81 leaves open whether preparation removed a membrane. The Kolkwitziella
    abstract places vesicles near microtubules. These observations establish neither
    a transport function for a named protein nor a mechanism in Oblea. The membrane
    and hierarchy discussions remain open.
  target_ids:
  - traitmech:000632
  evidence_ids:
  - sectionpdf
  - collarpub
findings: []
actions: []
links:
- research/pallium_feeding-causal-sources-2026-12-26.json
- research/pallium_feeding-causal-research-2026-12-26.md
- history/records/pallium_feeding/2026-12-26T080030Z-codex-573f78.yaml
- research/pallium_feeding-mechanism-assessment-2026-12-17.json
- research/pallium_feeding-mechanism-assessment-2026-12-17.md
limitations:
- Pages 253–255 of the 1986 scan are missing. The graph uses the available sequence
  and text. Scanned excerpts were checked visually and against local optical character
  recognition. Line breaks in the scans and the typographic hyphen in the growth abstract
  were normalized.
- The 1986 abstract describes transport across observations. Figure 2B shows changing
  geometry. The graph makes no claim about an obligatory filament, complete enclosure
  in every encounter, digestive chemistry or transmembrane uptake.
- The two other species provide context only. The later growth and fine structure
  comparisons were checked at abstract level.
- The archived taxonomy receipt records pending publication. Registration of the four
  literature sources remains unverified. All five checks used local material.
tags:
- microbiology
- protists
- physical-mechanism
```
