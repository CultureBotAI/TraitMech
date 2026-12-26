# Which silica deposits identify a perizonial band?

- Review: 20261226T140137Z-diatom-wall-layers
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T13:54:43Z
- Finished UTC: 2026-12-26T14:01:37Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The revised discussions distinguish three sources of silica signal and identify the aborted cell in the image of open bands. The comparison within one species supports early deposition. Neither the formation of the junction nor the taxonomic assignment of the atypical clone has been verified.

## Scope And Provenance

Review the evidence for identifying a transverse band and inferring its assembly in an auxospore.

Selection: An earlier review called for separating junctions in the finished wall from the process of assembly. The labeled stages provide a direct check of that distinction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 17a398392cf1ec8ec5d0390c5570ffc12c6a9a10.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000693 | data/traits/physiology/diatom_perizonium_production.yaml | maintained | diatom perizonium production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000693 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000693 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000693 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000693 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000693 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000693 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000693 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000693 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000693 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000693 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000693 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000693 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000693 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000693 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000693 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000693 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000693 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000693 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000693 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000693 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000693 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000693 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000693 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000693 | The structural canonical example audit passed with live resolution disabled. The record makes no canonical assignment. |
| discussion and provenance tests | passed | True | traitmech:000693 | All 65 additional tests passed for discussion anchors and data, curation events, the original perizonium writer and offline snippet verification. |
| candidate | passed | True | traitmech:000693 | Eight excerpts matched the archived sources. Five caption excerpts also matched the PDF text. Eight original page images were checked visually. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000693 | Compared the images and captions of the two full articles with the separate account of longitudinal deposition in the third abstract. |
| product comparison | passed | True | traitmech:000693 | Checked the retained absence of a canonical assignment, the excerpts, the image interpretations and the discussion entries in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000693 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000693 | The 97 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Can label alone identify a perizonial band?

identity: supported. Targets: traitmech:000693.

The authors call the two bands in Figure 3H epizonial. They tentatively assign the mid-cell band in Figure 4F to the transverse perizonium. In Figure 5D an initial valve takes up the same label. Position and anatomical assignment matter.

### Which panels compare two stages in the same species?

evidence: supported. Targets: traitmech:000693.

In the 2017 Figure 5, A and C depict Plagiogramma staurophorum at different stages. B depicts P. tsawwassen. A shows several bands early, but these separate views cannot establish whether deposition was simultaneous.

### Must both band orientations occur?

evidence: supported. Targets: traitmech:000693.

The Tabularia abstract describes longitudinal deposition without a transverse perizonium. It also places the initial valves after that longitudinal deposition.

### What does the open pair of bands show?

graph: concern. Targets: traitmech:000693.

The two labeled bands in Figure 4G–H are in an aborted cell. The junction in Figure 10C belongs to a cleaned specimen. Neither shows shorter elements uniting in a developing band. Differences between the clone and other material under the same name remain relevant to the choice of a representative.

## Findings

### band-assembly: The proposed assembly of transverse bands lacks a verified example

major / open / confirmed; issue key: diatom-perizonium-formation-clone-and-band-junctions.

The 2022 Figure 4F identification is tentative and the open bands in panels G and H are in an aborted cell. The junction in Figure 10C supports a structural interpretation. The order of assembly and an independent taxonomic check of clone HK328 remain open.

## Recommended Actions And Acceptance Checks

### resolve-clone-and-assembly

Resolve the identity of the pictured material and check the proposed assembly sequence against observations of developing perizonial bands.

- Verify the source clone against an independent taxonomy and explain how its atypical valves affect use as an example.
- Require observations that establish how the junction forms in the appropriate layer. Exclude earlier epizonial bands, the initial valve and evidence limited to an aborted cell.
- Keep transverse and longitudinal deposition separate. A physical explanation requires direct support for the causal step and a canonical example from the same publication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| wallxml | doi:10.1371/journal.pone.0272778; https://pmc-oa-opendata.s3.amazonaws.com/PMC9447881.1/PMC9447881.1.xml — Results on the auxospore wall and the captions of Figures 3–5, 10 and 11. | supports | The authors distinguish outer epizonial bands, transverse and longitudinal perizonial bands and the first valve. The suggested fusion of shorter elements is an interpretation of their structure. |
| wallpdf | doi:10.1371/journal.pone.0272778; https://pmc-oa-opendata.s3.amazonaws.com/PMC9447881.1/PMC9447881.1.pdf — Page images 7–9 and 16–18, including Figures 3–5 and 10–11. | supports | The caption identifies the labeled bands in Figure 3H as epizonial. It qualifies the primary transverse band in Figure 4F. Figure 4G–H shows an aborted cell. Figure 5B locates an initial valve beneath earlier deposits. The arrowhead in Figure 10C identifies a junction in a prepared band. |
| bandsxml | doi:10.1371/journal.pone.0181413; https://pmc-oa-opendata.s3.amazonaws.com/PMC5558960.1/PMC5558960.1.xml — Abstract, Results on the fine structure of the wall and Figure 5 caption. | supports | The abstract allows both concurrent deposition and a short interval between bands. The caption identifies the species in each panel. |
| bandspdf | doi:10.1371/journal.pone.0181413; https://pmc-oa-opendata.s3.amazonaws.com/PMC5558960.1/PMC5558960.1.pdf — Page images 13–14, Figure 5 and the continuation of its caption. | supports | Panels A and C show young and mature Plagiogramma staurophorum, respectively. Panel B is a montage of P. tsawwassen. A and C are separate specimens. |
| lengthmed | doi:10.1016/j.ejop.2013.06.002; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23972513%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Indexed abstract, comparison of auxospores of similar sizes. | supports | The authors found no transverse perizonium in Tabularia fasciculata. They describe longitudinal deposition near maximal length before the first valves. |
| taxonomy | Local taxonomic authority check; Local catalog metadata and worktree text | unknown | The search did not identify a verified NCBI taxon for the pictured material. Other holdings may include one. |

## Limits And Additional Notes

- Two articles were checked in both XML and PDF form. Each pair represents one publication. The third article was checked as an abstract only.
- The label detects silica deposition in several structures. Panel order alone cannot establish timing, and an aborted cell cannot establish the normal sequence of closure.
- The authors describe differences between clone HK328 and other material under the same name. The local search did not verify a taxonomic authority for the illustrated material. No canonical taxon or causal graph was assigned.
- The five archived representations returned no matching entries in the local catalog queries. Two earlier registration receipts were pending and three objects had retrieval lookup records only. No new registration or remote query was attempted.
- The supplementary search found no matching terms in 1,908 local text layers and archive members. A separate two-page reporting form concerned diatom valves in another species. Three other PDF layers remained unresolved. No new source acquisition or taxonomy lookup outside the local archive.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T140137Z-diatom-wall-layers
kind: record
repository: CultureBotAI/TraitMech
title: Which silica deposits identify a perizonial band?
started_at: '2026-12-26T13:54:43Z'
finished_at: '2026-12-26T14:01:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator returned to the original figure pages, compared
    the anatomical assignments with the XML captions and distinguished published observations
    from interpretations of the sequence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The revised discussions distinguish three sources of silica signal and identify
  the aborted cell in the image of open bands. The comparison within one species supports
  early deposition. Neither the formation of the junction nor the taxonomic assignment
  of the atypical clone has been verified.
scope:
  description: Review the evidence for identifying a transverse band and inferring
    its assembly in an auxospore.
  selection: An earlier review called for separating junctions in the finished wall
    from the process of assembly. The labeled stages provide a direct check of that
    distinction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000693
  exclusions:
  - target: New molecular assignments
    reason: The selected observations concern silica location and wall structure.
  - target: Other figure panels and supplements
    reason: The image check covered pages 7–9 and 16–18 of the 2022 paper and pages
      13–14 of the 2017 paper.
source:
  git_revision: 17a398392cf1ec8ec5d0390c5570ffc12c6a9a10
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/discussions/data.js
    sha256: 05d2d908b8bb6495f1f3937f54e489e03ee7d803acc5a18cefcbecc6f65384dc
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
    sha256: 6bc8a2dde9b9dae32bcf66cd89a34886d9ee141e386729bba8a8a6c5043f63ca
    role: context
  - path: data/traits/physiology/diatom_perizonium_production.yaml
    sha256: 4b7ecd8745d84b639b2109c2cea0b6433edf9bcb5c082ab64d1a56a6e16e3b1b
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
  - path: history/records/diatom_perizonium_production/2026-10-10T231912Z-codex-d4b43a.yaml
    sha256: ff8108982b48c2a699fdeeb5ac27714ab8808f405b3b304c53961555b1ffba08
    role: context
  - path: history/records/diatom_perizonium_production/2026-12-26T135556Z-codex-e4607d.yaml
    sha256: d9e949c61988158961bfbeb97725c962bfa855c59d817ce2dd6dec002b0e7541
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
    sha256: 29b7c152852ab19f9a99a16f4d83440c5bcb7a27e081e864dd86c1f67e115e5c
    role: context
  - path: pages/category/ecology.html
    sha256: cb9ac5ef6f6ff2e7a03e3c26498dac0445f84db1aeea105e6da85930b92e36be
    role: context
  - path: pages/category/environment.html
    sha256: 64418016be2c5c2e4c08b2f7f4ec668aca991646c53639ca0cc07c33ef3f4c99
    role: context
  - path: pages/category/genomics.html
    sha256: a8ef2e4d9b66043e4838644feb0c49939803b303638e762fceb17f2167682782
    role: context
  - path: pages/category/metabolism.html
    sha256: 396201555ef73aef4ae7f2b6d349d78d53bbf1ecc246c3822549b46ed77deb91
    role: context
  - path: pages/category/morphology.html
    sha256: 935cf0fa36c1320b249fa7bba67f615921b2c2a39761921b97c836f447e0ee4f
    role: context
  - path: pages/category/observation.html
    sha256: 4f5181202a0eab350e0907e6e5542298bc40820b532911ccba494680d1efd42a
    role: context
  - path: pages/category/other.html
    sha256: 92a528b4bb266f5dfcb7b9799e8f30737ed7b326b7af6a63ce960147737d6300
    role: context
  - path: pages/category/physiology.html
    sha256: 8828227e7c2363b680ce9fedaea67c63f6517349462058fe6f70e613ce022dbc
    role: context
  - path: pages/category/quantitative_property.html
    sha256: bc112f80d879adf9776d3834809086ffac053a7ab0117a2c256a8ccead96e7d7
    role: context
  - path: pages/category/upper.html
    sha256: 077191d6ab776508e97df9919bbf466f14f1e93e597ad02c5800ce42f108202a
    role: context
  - path: pages/data/traits.json
    sha256: 07aa7345461ef3633a4d3d7fc40b76b4964289faf3899541ff3dee59f8b14926
    role: context
  - path: pages/graph.html
    sha256: aa85ee1ab562e36b83aa02de6e80550069fac85456594154c337cd08f9aa86b2
    role: context
  - path: pages/index.html
    sha256: 1fabba6b47933a137a0c39001f6daaf3c6fc02f20a41434dab4f2bb3150d0a02
    role: context
  - path: pages/map.html
    sha256: 214c483285b4da28374760643a75fa6fa9048f95cb2321e41b0c3a5adc829a7e
    role: context
  - path: pages/sequence-map.html
    sha256: 3fc969dbcc7d60cf0f30bcfa328a12546c3b7e8629146f9c6b5c0c68c6515d65
    role: context
  - path: pages/traits/physiology/diatom_perizonium_production.html
    sha256: ac80c2b3edc8e230b4a1345231ead7c7c8dc154ee0bc2b0789a2adbeb65eff2b
    role: context
  - path: pages/umap.html
    sha256: 7fca8c76425333d63bf9db778c581215cb8b043ccb6666a347b122e6d6f22183
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 766ab0337f29a43ef5a9d4a43b9d7d56e4b267eef071848fea280ceff2f8d217
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/diatom_perizonium_production-layer-research-2026-12-26.md
    sha256: 1f981946a800cbcdfff463ff059134eef0095e6e886ee24a65f2f3f005fce169
    role: context
  - path: research/diatom_perizonium_production-layer-sources-2026-12-26.json
    sha256: 01281a9e5a03c292c895d136934b4458cec972806cf6aabbf51dea1c414ec087
    role: context
  - path: research/diatom_perizonium_production-mechanism-assessment-2026-12-17.json
    sha256: 605b15334bce48b3721e9cec88b33a6f7530a2815891a1fdbbff873122b46f4c
    role: context
  - path: research/diatom_perizonium_production-mechanism-assessment-2026-12-17.md
    sha256: 25ab4de1ef8f73626a5b0dbc3edb259c7c5ab451e44235850e8165fd8598d342
    role: context
  - path: research/diatom_perizonium_production-mechanism-followup-2026-12-18.json
    sha256: 81f6e5219bc138bc65c542066bde9d48e0255914bbe549b389822cd2e855e28e
    role: context
  - path: research/diatom_perizonium_production-mechanism-followup-2026-12-18.md
    sha256: 2324d339c85cd7acca000a3c8a696be0e35cddc40050b088732332dd9771408f
    role: context
  - path: reviews/structured/20261226T075310Z-diatom-perizonial-band-junctions/review.md
    sha256: 62b5dc0e22d91f67561bb3d1bb1bb4224d6669e1daf0e29d2e02d013f29107b1
    role: context
  - path: reviews/structured/20261226T075310Z-diatom-perizonial-band-junctions/review.yaml
    sha256: 0fe61925221046d1e6c8165f4677ed8e2b960e8b7334539e0233820cade0a2e9
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diatom_perizonium_production_trait.py
    sha256: 1b4cc6636b2db9f1d8be823c359765eb23b378c3e2277d9a05a6afd106204cfd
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
  - path: tests/test_add_diatom_perizonium_production_trait.py
    sha256: 33543a6c688c3b0634bb49a90adbcc3695082231c78e2efb93514fb13edf7914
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
  path: data/traits/physiology/diatom_perizonium_production.yaml
  target_id: traitmech:000693
  label: diatom perizonium production
  ownership_note: Separate the order of perizonial band deposition from molecular
    control of the process and compare species without merging their developmental
    sequences.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000693
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000693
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
  - traitmech:000693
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
  - traitmech:000693
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000693
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000693
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000693
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000693
  command: just validate-strict data/traits/physiology/diatom_perizonium_production.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The record makes no canonical assignment.
  target_ids:
  - traitmech:000693
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 65 additional tests passed for discussion anchors and data, curation
    events, the original perizonium writer and offline snippet verification.
  target_ids:
  - traitmech:000693
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
    tests/test_add_diatom_perizonium_production_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Eight excerpts matched the archived sources. Five caption excerpts also
    matched the PDF text. Eight original page images were checked visually. The guarded
    round trip, graph, predicate, example, snippet and discussion checks passed.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-layers-m5-v1676/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the images and captions of the two full articles with the separate
    account of longitudinal deposition in the third abstract.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-layers-m5-v1676/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the retained absence of a canonical assignment, the excerpts, the
    image interpretations and the discussion entries in the rendered page, the unchanged
    graph coverage, and the retained priority to build the missing graph.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-layers-m5-v1676/verify_products.py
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
  - traitmech:000693
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 97 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-layers-m5-v1676/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: wallxml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0272778
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9447881.1/PMC9447881.1.xml
    — Results on the auxospore wall and the captions of Figures 3–5, 10 and 11.
  accessed_at: '2026-12-26T13:54:43Z'
  support: supports
  summary: The authors distinguish outer epizonial bands, transverse and longitudinal
    perizonial bands and the first valve. The suggested fusion of shorter elements
    is an interpretation of their structure.
  snapshot_sha256: 0d2cb66d7817b29e44634894c9888cbe0c0c4ad208c05f262c76de16230a8075
- evidence_id: wallpdf
  kind: primary_source
  reference: doi:10.1371/journal.pone.0272778
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9447881.1/PMC9447881.1.pdf
    — Page images 7–9 and 16–18, including Figures 3–5 and 10–11.
  accessed_at: '2026-12-26T13:54:43Z'
  support: supports
  summary: The caption identifies the labeled bands in Figure 3H as epizonial. It
    qualifies the primary transverse band in Figure 4F. Figure 4G–H shows an aborted
    cell. Figure 5B locates an initial valve beneath earlier deposits. The arrowhead
    in Figure 10C identifies a junction in a prepared band.
  snapshot_sha256: c2b374759da8d1ec1a409483835e7d01a964cd1b8b16a2324ab93595136d1421
- evidence_id: bandsxml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0181413
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5558960.1/PMC5558960.1.xml
    — Abstract, Results on the fine structure of the wall and Figure 5 caption.
  accessed_at: '2026-12-26T13:54:43Z'
  support: supports
  summary: The abstract allows both concurrent deposition and a short interval between
    bands. The caption identifies the species in each panel.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: bandspdf
  kind: primary_source
  reference: doi:10.1371/journal.pone.0181413
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5558960.1/PMC5558960.1.pdf
    — Page images 13–14, Figure 5 and the continuation of its caption.
  accessed_at: '2026-12-26T13:54:43Z'
  support: supports
  summary: Panels A and C show young and mature Plagiogramma staurophorum, respectively.
    Panel B is a montage of P. tsawwassen. A and C are separate specimens.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: lengthmed
  kind: primary_source
  reference: doi:10.1016/j.ejop.2013.06.002
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23972513%20AND%20SRC%3AMED&resultType=core&format=json
    — Indexed abstract, comparison of auxospores of similar sizes.
  accessed_at: '2026-12-26T13:54:43Z'
  support: supports
  summary: The authors found no transverse perizonium in Tabularia fasciculata. They
    describe longitudinal deposition near maximal length before the first valves.
  snapshot_sha256: 6ddea50ebfc5f9ce1f60b22c4af1d86e812dddcdb82c2f630644eb4ca86550ef
- evidence_id: taxonomy
  kind: search
  reference: Local taxonomic authority check
  locator: Local catalog metadata and worktree text
  accessed_at: '2026-12-26T13:54:23Z'
  support: unknown
  summary: The search did not identify a verified NCBI taxon for the pictured material.
    Other holdings may include one.
  snapshot_sha256: 5032c3f48bf61b236950c2158bd6e67c0f00e8e315110dbdd40ee31b5a2e7ede
  search_scope: Searched 1,982 local catalog entries for the clone identifiers, five
    names including the alternate genus Odontella, and taxonomy dump names. Searched
    worktree text including hidden and ignored paths for the names or clones within
    150 characters of a taxonomic identifier marker on the same line. No remote resolution,
    binary scan or broader synonym search.
assessments:
- assessment_id: signal
  area: identity
  topic: Can label alone identify a perizonial band?
  outcome: supported
  summary: The authors call the two bands in Figure 3H epizonial. They tentatively
    assign the mid-cell band in Figure 4F to the transverse perizonium. In Figure
    5D an initial valve takes up the same label. Position and anatomical assignment
    matter.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - wallxml
  - wallpdf
- assessment_id: comparison
  area: evidence
  topic: Which panels compare two stages in the same species?
  outcome: supported
  summary: In the 2017 Figure 5, A and C depict Plagiogramma staurophorum at different
    stages. B depicts P. tsawwassen. A shows several bands early, but these separate
    views cannot establish whether deposition was simultaneous.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - bandsxml
  - bandspdf
- assessment_id: limits
  area: evidence
  topic: Must both band orientations occur?
  outcome: supported
  summary: The Tabularia abstract describes longitudinal deposition without a transverse
    perizonium. It also places the initial valves after that longitudinal deposition.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - lengthmed
- assessment_id: assembly
  area: graph
  topic: What does the open pair of bands show?
  outcome: concern
  summary: The two labeled bands in Figure 4G–H are in an aborted cell. The junction
    in Figure 10C belongs to a cleaned specimen. Neither shows shorter elements uniting
    in a developing band. Differences between the clone and other material under the
    same name remain relevant to the choice of a representative.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - wallpdf
  - wallxml
  - taxonomy
findings:
- finding_id: band-assembly
  issue_key: diatom-perizonium-formation-clone-and-band-junctions
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The proposed assembly of transverse bands lacks a verified example
  description: The 2022 Figure 4F identification is tentative and the open bands in
    panels G and H are in an aborted cell. The junction in Figure 10C supports a structural
    interpretation. The order of assembly and an independent taxonomic check of clone
    HK328 remain open.
  target_ids:
  - traitmech:000693
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#diatom-perizonium-production-exemplars-and-mechanisms
  evidence_ids:
  - wallxml
  - wallpdf
  - taxonomy
  - bandsxml
  - bandspdf
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diatom_perizonium_production.yaml
    role: authoritative trait record
actions:
- action_id: resolve-clone-and-assembly
  description: Resolve the identity of the pictured material and check the proposed
    assembly sequence against observations of developing perizonial bands.
  finding_ids:
  - band-assembly
  target_ids:
  - traitmech:000693
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diatom_perizonium_production.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the source clone against an independent taxonomy and explain how its atypical
    valves affect use as an example.
  - Require observations that establish how the junction forms in the appropriate
    layer. Exclude earlier epizonial bands, the initial valve and evidence limited
    to an aborted cell.
  - Keep transverse and longitudinal deposition separate. A physical explanation requires
    direct support for the causal step and a canonical example from the same publication.
links:
- research/diatom_perizonium_production-layer-sources-2026-12-26.json
- research/diatom_perizonium_production-layer-research-2026-12-26.md
- history/records/diatom_perizonium_production/2026-12-26T135556Z-codex-e4607d.yaml
- reviews/structured/20261226T075310Z-diatom-perizonial-band-junctions/review.yaml
- research/diatom_perizonium_production-mechanism-assessment-2026-12-17.json
- research/diatom_perizonium_production-mechanism-followup-2026-12-18.json
limitations:
- Two articles were checked in both XML and PDF form. Each pair represents one publication.
  The third article was checked as an abstract only.
- The label detects silica deposition in several structures. Panel order alone cannot
  establish timing, and an aborted cell cannot establish the normal sequence of closure.
- The authors describe differences between clone HK328 and other material under the
  same name. The local search did not verify a taxonomic authority for the illustrated
  material. No canonical taxon or causal graph was assigned.
- The five archived representations returned no matching entries in the local catalog
  queries. Two earlier registration receipts were pending and three objects had retrieval
  lookup records only. No new registration or remote query was attempted.
- The supplementary search found no matching terms in 1,908 local text layers and
  archive members. A separate two-page reporting form concerned diatom valves in another
  species. Three other PDF layers remained unresolved. No new source acquisition or
  taxonomy lookup outside the local archive.
tags:
- microbiology
- diatoms
- biomineralization
```
