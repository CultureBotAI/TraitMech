# How do the ends of open silica bands form a seam?

- Review: 20261226T211020Z-plagiogramma-ventral-seam
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T21:01:23Z
- Finished UTC: 2026-12-26T21:10:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Plagiogramma tsawwassen the contacts between the ends of open transverse bands form a ventral seam. The physical graph covers this assembly step. A separate example in Tabularia fasciculata has longitudinal bands. The cause of band positioning and the timing of mineral deposition remain open.

## Scope And Provenance

Check the fit of the transverse bands, the limits of the seamed example, the longitudinal comparison, three taxon identities and all twelve excerpts.

Selection: The previous review left timing and placement unresolved. The primary figures also distinguish contact from alignment and show how a seamed band system is assembled.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 44c94731d62a43b1bb7b416a39de6574c3b742f6.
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
| audit uniprot | passed | True | traitmech:000693 | The incremental audit reused the checked inventory. The new physical graph introduces no protein or accession. |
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
| gen qc dashboard | passed | True | traitmech:000693 | The dashboard reflects the new curation timestamp and 966 records with graphs. |
| focused tests | passed | True | traitmech:000693 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000693 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000693 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000693 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000693 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000693 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The Plagiogramma example cites the primary description of the transverse bands. The added Tabularia example cites a study reporting longitudinal bands. |
| source check | passed | True | traitmech:000693 | Checked both PLOS articles against their PDFs. Inspected the ventral view, caption and gap comparison. Verified the published abstract for Tabularia and the three species identities. |
| product comparison | passed | True | traitmech:000693 | The rendered nodes, driver, edge and evidence match the source. Each graph report contains its expected changes, with one local assembly process label left without a more specific ontology identifier. The discussion index reflects the open question. |
| qc | passed | True | traitmech:000693 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000693 | The 120 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000693 | The three example names match the NCBI Taxonomy ontology from 12 July 2026. All 951 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000693 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000693 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the perizonium record changed priority, moving from graph construction to further development. |

## Scientific And Domain Assessments

### What structures count as perizonia?

identity: supported. Targets: traitmech:000693.

The biomineralization trait covers siliceous band systems of the auxospore. A transverse seam is one arrangement. The longitudinal example confirms that the definition should remain broader than this graph. The identifier, status and parent are unchanged.

### Which diatom supplies the observed geometry?

grounding: supported. Targets: traitmech:000693.

The species in Figure 5B is Plagiogramma tsawwassen, NCBITaxon:2029639. The edge and example cite the same primary paper. Panel A shows a different species. The later panels identifying the progeny of named pairs do not identify parents of this specimen.

### How can open bands make a seamed covering?

graph: supported. Targets: traitmech:000693.

In diatom_perizonium_production_ventral_seam the node fitting_of_transverse_silica_bands describes neighboring strips curving around one another and meeting along the same side of the cell. The contacts create a common seam, the assembly step linked by biolink:causes to diatom_perizonium_production_trait. The source directly describes this physical fit. No adhesive or propagating force is invoked.

### Does alignment imply a continuous seam?

scope: supported. Targets: traitmech:000693.

The 2022 study distinguishes aligned ends that leave a gap from contacts closer to the apices. Its observations cannot be transferred to the illustrated Plagiogramma specimen. Other organisms can also form a longitudinal system.

### When do individual bands appear?

evidence: unknown. Targets: traitmech:000693.

The montage and comparisons across cells give no direct timing. The proposed order of addition and deployment of nested bands remains outside this graph.

### What positions the band ends or binds them?

evidence: unknown. Targets: traitmech:000693.

The images show a structural interaction. The initiating signal, any adhesive contact and the effect on shape are unresolved. The screened material does not establish an identified protein as a cause.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/diatom_perizonium_production.yaml; Definition, three species examples and graph diatom_perizonium_production_ventral_seam | supports | The trait is production of the silica band system of a diatom auxospore. The physical edge concerns how the transverse bands fit together in the pictured seamed form. Longitudinal systems also qualify. |
| prior | reviews/structured/20261226T192424Z-plagiogramma-bands/review.yaml; Earlier review of the two Plagiogramma species | context_only | Figures 4 and 5 identify the species. The earlier review distinguished the named parents of progeny valves from the auxospores in these panels. The order of deposition remains open. |
| photo | DOI:10.1371/journal.pone.0181413; Kaczmarska et al. (2017), page 13, Figure 5B and D, continued caption on page 14 | supports | Panel B shows transverse elements meeting in a line down the ventral surface of one Plagiogramma tsawwassen auxospore. The caption identifies five images in the montage. Panel D is the apex of another specimen. |
| seam | DOI:10.1371/journal.pone.0181413; Figure 5B caption. Edge 0, evidence 0. | supports | The authors explicitly attribute the seam to contact of the ends. The figure shows the geometry of the contact. The passage leaves the timing of the contact open. |
| fit | DOI:10.1371/journal.pone.0181413; Auxospore wall fine structure. Edge 0, evidence 1. | supports | The authors describe curvature around an underlying neighbor in succeeding bands. They distinguish the two rounded ends of the primary band, which do not overlap. The two relationships concern different pairs of surfaces. |
| stage | DOI:10.1371/journal.pone.0181413; Pages 13–14, panels A and C, caption, and Results | context_only | The very young cell with several bands and the mature cell with slanting bands are two specimens of Plagiogramma staurophorum. They cannot establish a time interval for Plagiogramma tsawwassen. |
| ventral | DOI:10.1371/journal.pone.0272778; Kaczmarska et al. (2022), pp. 13–15, Figures 8A and 9A | context_only | The arrows in the ventral view and the double arrowhead in the lateral view mark a gap in the layer of transverse bands of clone HK328. Aligned ends can remain apart. |
| gap | DOI:10.1371/journal.pone.0272778; Epizonium and perizonium and captions of Figures 8 and 9 | context_only | The ends usually did not meet in the middle region, whereas the authors describe contact nearer the tips. The observation does not require a gap through the underlying layers. The study leaves some layer boundaries uncertain. |
| long | DOI:10.1016/j.ejop.2013.06.002; Mather et al., PMID 23972513, Europe PMC abstract | supports | Longitudinal perizonium was visible through the organic layer in some Tabularia fasciculata auxospores. The investigators reported no transverse perizonium. The abstract does not identify an isolate. |
| taxa | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:1003089, NCBITaxon:2029639 and NCBITaxon:426663 | supports | The two Plagiogramma species resolve below the same diatom genus. Tabularia fasciculata resolves separately at species rank. The taxon identifiers do not establish the provenance of a specific culture. |
| archive | Retained worktree source text and local literature catalog; Auxospore, perizonial and epizonial terminology, taxa, journal and PubMed identifiers | context_only | The scan recovered the five source files and related material on auxospores. Alternative representations of the same paper count as one study. No further library match was identified in the screened text. |

## Limits And Additional Notes

- The physical explanation concerns how the open transverse bands form a seamed covering in the pictured Plagiogramma tsawwassen. It does not identify the cause of silica deposition, a bond between bands or the control of elongation.
- The ventral view is a montage of one auxospore. The apical view is of a different specimen. Neither establishes the order in which the ends met.
- The 2022 images concern clone HK328. The gap is specific to the transverse bands. The study leaves the identity of some adjacent wall layers open.
- Only the abstract of the Tabularia study was available. Its species assignment and positive observation of longitudinal bands support a qualified example without establishing a strain, prevalence or a universal sequence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T211020Z-plagiogramma-ventral-seam
kind: record
repository: CultureBotAI/TraitMech
title: How do the ends of open silica bands form a seam?
started_at: '2026-12-26T21:01:23Z'
finished_at: '2026-12-26T21:10:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the article figures, captions, result
    passages and contrasting geometries. No independent human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In Plagiogramma tsawwassen the contacts between the ends of open transverse
  bands form a ventral seam. The physical graph covers this assembly step. A separate
  example in Tabularia fasciculata has longitudinal bands. The cause of band positioning
  and the timing of mineral deposition remain open.
scope:
  description: Check the fit of the transverse bands, the limits of the seamed example,
    the longitudinal comparison, three taxon identities and all twelve excerpts.
  selection: The previous review left timing and placement unresolved. The primary
    figures also distinguish contact from alignment and show how a seamed band system
    is assembled.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000693
  exclusions:
  - target: Timing of band deposition
    reason: The montage depicts one specimen at a single stage.
  - target: Mechanism of mineral precipitation
    reason: The observed positions of the band ends do not identify the machinery
      of deposition.
source:
  git_revision: 44c94731d62a43b1bb7b416a39de6574c3b742f6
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
    sha256: f28c753810549a701bcd55265e960c37f0715e5217fe3f8447de786c890fec20
    role: context
  - path: app/dashboard/priority.html
    sha256: 53f71e551d4b4a0280d9063dba3742157d6dd91dd410696562f30e2fa33c4418
    role: context
  - path: app/dashboard/priority.json
    sha256: 887752c9c4d37ea46aac81a31cc39877aad539f35c93f3dbb7beec8eb0f88acf
    role: context
  - path: app/discussions/data.js
    sha256: 1c471bd496e07e4c96c2ee651ce5624adf74713a9682ae98f0bea6aa5c9b907e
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
    sha256: b16ab2ca8b4c624d55079ce7f9323ccd499fbf7c06569a2970ca19d57912c63c
    role: context
  - path: dashboard/index.html
    sha256: c860681421199798acfae747ec314d1989a97afcd3e1a83e2af5cc7705927b64
    role: context
  - path: data/traits/physiology/biomineralization.yaml
    sha256: 6860ad8d4ea9635bc5fd9d7bcc2090c5903c0a46c2bce0db18fa358dccf4f55d
    role: context
  - path: data/traits/physiology/diatom_perizonium_production.yaml
    sha256: dbe2c6e400b33d2f7a559d01d2bd6e53c6124bbc77582622da3091836140d30d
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
  - path: history/records/diatom_perizonium_production/2026-10-10T231912Z-codex-d4b43a.yaml
    sha256: ff8108982b48c2a699fdeeb5ac27714ab8808f405b3b304c53961555b1ffba08
    role: context
  - path: history/records/diatom_perizonium_production/2026-12-26T135556Z-codex-e4607d.yaml
    sha256: d9e949c61988158961bfbeb97725c962bfa855c59d817ce2dd6dec002b0e7541
    role: context
  - path: history/records/diatom_perizonium_production/2026-12-26T191721Z-codex-4217b8.yaml
    sha256: aa6c97e344a2f94bee5edb7e2976928b7082959aca4e7da92f4c967cd7a5f647
    role: context
  - path: history/records/diatom_perizonium_production/2026-12-26T210349Z-codex-2c1ac2.yaml
    sha256: 558cf403d2f9226e4810b31df93bad0943ba9289aff0809c35bc98941f8e4673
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
    sha256: 28e47bd7a6711b5e5cc80cfb85cc14e6a9a7d0c80f9e491bb1957a9e07626c42
    role: context
  - path: pages/category/ecology.html
    sha256: 37ad7978386f64df4f0f2b0c073cb040190fc48db69f5074ae851053b3b24c76
    role: context
  - path: pages/category/environment.html
    sha256: 848ad2ce6d1dbf055498976cc5483e1917ba93b4850edaaff60f6c85c0531905
    role: context
  - path: pages/category/genomics.html
    sha256: 0fb12b5650dbba1b440be18e94fd4c3971e95a7178c8b7a924b50b2070cc5859
    role: context
  - path: pages/category/metabolism.html
    sha256: be25cb69415b945a3527f4bd54b5f27f3fd26a1e512f0be8da64b68ae6c75b14
    role: context
  - path: pages/category/morphology.html
    sha256: a48d7856e6585210dea0cea7d19d5fc49cfd3c2f36cbc63930fe1857836d9ab1
    role: context
  - path: pages/category/observation.html
    sha256: 6c285629e612ffc82c31f35eacfbfa1527ca505a0eb7d5d9c053662f37e5ace0
    role: context
  - path: pages/category/other.html
    sha256: 26653f4d9ae5c9470af52727f5d36b83c0886d82f15285ada67b5d7bc83aeb77
    role: context
  - path: pages/category/physiology.html
    sha256: 04ffb18d82a41f3d95a2deb41bc8313c533cd6acb681e71a9b2c998a1eadbaed
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f27a05511545fc115eb24d8900ef9c9015c3c7839bc4ad2b3a1dd75b7d7b1aaa
    role: context
  - path: pages/category/upper.html
    sha256: 9fdc360de805a63ba546ae550ec0955a39f6a5699ed3ddae4835c56b31390bd9
    role: context
  - path: pages/data/traits.json
    sha256: d36b5550529568490d33e38ca6e4d217ed6ab9926adf6f4be89b9f2462440466
    role: context
  - path: pages/graph.html
    sha256: 0e9c305e3b37f537db301ddbd2aa37a57f801a106f0f0744532c5605420c9679
    role: context
  - path: pages/index.html
    sha256: 7cec5eba5ac3751c7522b632c316ecb7fb0aa097b8bf989c47af9391e7e58465
    role: context
  - path: pages/map.html
    sha256: 6de128a24cf1e242240ed380d4ee0c1a87ad91f3618776a6915df5d41ba05723
    role: context
  - path: pages/sequence-map.html
    sha256: 5d3316793f72f8ebaeea87cde9f31c977615f773d850ef69f8aaf021066f83e1
    role: context
  - path: pages/traits/physiology/diatom_perizonium_production.html
    sha256: 1cb29fc7216780835caa0a1241c9aaa4ae3a4229e2bb23180ed11f787a673138
    role: context
  - path: pages/umap.html
    sha256: 5c2cf0bf27a9bfd37ec38dc2cb4e624192a3f52f0d829afccedde161c755dda4
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8631559aa9f70a21c661233575b85b156e838f8e729a86c8821c537ee4204da9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e7daf5e1cadc34dd759100f94081b7b686b72c039fb06426882a7ff915f948a3
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 45f210ad0145aa8f0e0461bfd0b5424a97a9b727652ef91ac50a3f1a70d494f8
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3084815f87c892f719f7bb0fc74fd2047277e8029763859287e15ed1e555e480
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
  - path: research/diatom_perizonium_production-seam-research-2026-12-26.md
    sha256: 71827cb22cd453afaced08b2e7f28487a7bcc72dd235e0be5f01d55f7a73e045
    role: context
  - path: research/diatom_perizonium_production-seam-sources-2026-12-26.json
    sha256: fd61b70701e9829888b784254858365661e5836286f5a17afee5eb547eabb18d
    role: context
  - path: research/diatom_perizonium_production-taxa-research-2026-12-26.md
    sha256: 0dedc8672e1dd32fd3144c2eb2b81ee8613c0118ca14a7f76fbe50eb7c7f628a
    role: context
  - path: research/diatom_perizonium_production-taxa-sources-2026-12-26.json
    sha256: af19424e743bfac136b2d696f74d489e1d945243503365eb5cc7f60cb3c0d05b
    role: context
  - path: reviews/structured/20261226T075310Z-diatom-perizonial-band-junctions/review.md
    sha256: 62b5dc0e22d91f67561bb3d1bb1bb4224d6669e1daf0e29d2e02d013f29107b1
    role: context
  - path: reviews/structured/20261226T075310Z-diatom-perizonial-band-junctions/review.yaml
    sha256: 0fe61925221046d1e6c8165f4677ed8e2b960e8b7334539e0233820cade0a2e9
    role: context
  - path: reviews/structured/20261226T140137Z-diatom-wall-layers/review.md
    sha256: 6439e5e97a016fd653d7f310bc2185fe490cf87bb199a1bd0f577acf06df7a1d
    role: context
  - path: reviews/structured/20261226T140137Z-diatom-wall-layers/review.yaml
    sha256: e8c9e4247d11977cebf69ad659100d4983311f84a24b091e21fa1eb51068aeaa
    role: context
  - path: reviews/structured/20261226T192424Z-plagiogramma-bands/review.md
    sha256: af9f7f1b3d1f824c45a76b7038ee6145c365ad2ae13ed3f359c85bbca21ff57f
    role: context
  - path: reviews/structured/20261226T192424Z-plagiogramma-bands/review.yaml
    sha256: d1856f5e0895509da9551b5c8ee42a876497d3808ce1577f49380e93cc387215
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
  path: data/traits/physiology/diatom_perizonium_production.yaml
  target_id: traitmech:000693
  label: diatom perizonium production
  ownership_note: Assess how open transverse silica bands form a seamed perizonium
    in Plagiogramma tsawwassen. Compare ends that meet with ends that leave a gap.
    Separate direct structural observations from timing, adhesion and control of growth.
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
  summary: The incremental audit reused the checked inventory. The new physical graph
    introduces no protein or accession.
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
  summary: The dashboard reflects the new curation timestamp and 966 records with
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
  summary: All 363 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000693
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_diatom_perizonium_production_trait.py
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
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000693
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
  - traitmech:000693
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
    definition and hierarchy are unchanged. The Plagiogramma example cites the primary
    description of the transverse bands. The added Tabularia example cites a study
    reporting longitudinal bands.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-seam-m5-v1716/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked both PLOS articles against their PDFs. Inspected the ventral view,
    caption and gap comparison. Verified the published abstract for Tabularia and
    the three species identities.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-seam-m5-v1716/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered nodes, driver, edge and evidence match the source. Each graph
    report contains its expected changes, with one local assembly process label left
    without a more specific ontology identifier. The discussion index reflects the
    open question.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-seam-m5-v1716/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000693
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 120 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-seam-m5-v1716/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The three example names match the NCBI Taxonomy ontology from 12 July 2026.
    All 951 example IDs resolved. The same 91 label warnings occur on other records
    before and after this change.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-seam-m5-v1716/resolve.py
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
  - traitmech:000693
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the perizonium record changed priority, moving from
    graph construction to further development.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-seam-m5-v1716/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/diatom_perizonium_production.yaml
  locator: Definition, three species examples and graph diatom_perizonium_production_ventral_seam
  accessed_at: '2026-12-26T21:10:20Z'
  support: supports
  summary: The trait is production of the silica band system of a diatom auxospore.
    The physical edge concerns how the transverse bands fit together in the pictured
    seamed form. Longitudinal systems also qualify.
  snapshot_sha256: dbe2c6e400b33d2f7a559d01d2bd6e53c6124bbc77582622da3091836140d30d
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T192424Z-plagiogramma-bands/review.yaml
  locator: Earlier review of the two Plagiogramma species
  accessed_at: '2026-12-26T21:10:20Z'
  support: context_only
  summary: Figures 4 and 5 identify the species. The earlier review distinguished
    the named parents of progeny valves from the auxospores in these panels. The order
    of deposition remains open.
  snapshot_sha256: d1856f5e0895509da9551b5c8ee42a876497d3808ce1577f49380e93cc387215
- evidence_id: photo
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Kaczmarska et al. (2017), page 13, Figure 5B and D, continued caption on
    page 14
  accessed_at: '2026-12-26T21:10:20Z'
  support: supports
  summary: Panel B shows transverse elements meeting in a line down the ventral surface
    of one Plagiogramma tsawwassen auxospore. The caption identifies five images in
    the montage. Panel D is the apex of another specimen.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: seam
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Figure 5B caption. Edge 0, evidence 0.
  accessed_at: '2026-12-26T21:10:20Z'
  support: supports
  summary: The authors explicitly attribute the seam to contact of the ends. The figure
    shows the geometry of the contact. The passage leaves the timing of the contact
    open.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: fit
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Auxospore wall fine structure. Edge 0, evidence 1.
  accessed_at: '2026-12-26T21:10:20Z'
  support: supports
  summary: The authors describe curvature around an underlying neighbor in succeeding
    bands. They distinguish the two rounded ends of the primary band, which do not
    overlap. The two relationships concern different pairs of surfaces.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: stage
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Pages 13–14, panels A and C, caption, and Results
  accessed_at: '2026-12-26T21:10:20Z'
  support: context_only
  summary: The very young cell with several bands and the mature cell with slanting
    bands are two specimens of Plagiogramma staurophorum. They cannot establish a
    time interval for Plagiogramma tsawwassen.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: ventral
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0272778
  locator: Kaczmarska et al. (2022), pp. 13–15, Figures 8A and 9A
  accessed_at: '2026-12-26T21:10:20Z'
  support: context_only
  summary: The arrows in the ventral view and the double arrowhead in the lateral
    view mark a gap in the layer of transverse bands of clone HK328. Aligned ends
    can remain apart.
  snapshot_sha256: c2b374759da8d1ec1a409483835e7d01a964cd1b8b16a2324ab93595136d1421
- evidence_id: gap
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0272778
  locator: Epizonium and perizonium and captions of Figures 8 and 9
  accessed_at: '2026-12-26T21:10:20Z'
  support: context_only
  summary: The ends usually did not meet in the middle region, whereas the authors
    describe contact nearer the tips. The observation does not require a gap through
    the underlying layers. The study leaves some layer boundaries uncertain.
  snapshot_sha256: 0d2cb66d7817b29e44634894c9888cbe0c0c4ad208c05f262c76de16230a8075
- evidence_id: long
  kind: primary_source
  reference: DOI:10.1016/j.ejop.2013.06.002
  locator: Mather et al., PMID 23972513, Europe PMC abstract
  accessed_at: '2026-12-26T21:10:20Z'
  support: supports
  summary: Longitudinal perizonium was visible through the organic layer in some Tabularia
    fasciculata auxospores. The investigators reported no transverse perizonium. The
    abstract does not identify an isolate.
  snapshot_sha256: 6ddea50ebfc5f9ce1f60b22c4af1d86e812dddcdb82c2f630644eb4ca86550ef
- evidence_id: taxa
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:1003089, NCBITaxon:2029639 and NCBITaxon:426663
  accessed_at: '2026-12-26T21:10:20Z'
  support: supports
  summary: The two Plagiogramma species resolve below the same diatom genus. Tabularia
    fasciculata resolves separately at species rank. The taxon identifiers do not
    establish the provenance of a specific culture.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: search
  reference: Retained worktree source text and local literature catalog
  locator: Auxospore, perizonial and epizonial terminology, taxa, journal and PubMed
    identifiers
  accessed_at: '2026-12-26T21:10:20Z'
  support: context_only
  summary: The scan recovered the five source files and related material on auxospores.
    Alternative representations of the same paper count as one study. No further library
    match was identified in the screened text.
  snapshot_sha256: c4e5b40c367eb771b5b0611b19b48bb2660af74d5a64cce912a720f56b28b14e
  search_scope: Screened 4,966 worktree extractions including ignored files and 1,486
    other local library objects. No new acquisitions or OCR. The search excludes unavailable
    files and unsupported formats.
assessments:
- assessment_id: identity
  area: identity
  topic: What structures count as perizonia?
  outcome: supported
  summary: The biomineralization trait covers siliceous band systems of the auxospore.
    A transverse seam is one arrangement. The longitudinal example confirms that the
    definition should remain broader than this graph. The identifier, status and parent
    are unchanged.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - record
  - long
- assessment_id: taxa
  area: grounding
  topic: Which diatom supplies the observed geometry?
  outcome: supported
  summary: The species in Figure 5B is Plagiogramma tsawwassen, NCBITaxon:2029639.
    The edge and example cite the same primary paper. Panel A shows a different species.
    The later panels identifying the progeny of named pairs do not identify parents
    of this specimen.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - prior
  - taxa
  - photo
  - stage
- assessment_id: driver
  area: graph
  topic: How can open bands make a seamed covering?
  outcome: supported
  summary: In diatom_perizonium_production_ventral_seam the node fitting_of_transverse_silica_bands
    describes neighboring strips curving around one another and meeting along the
    same side of the cell. The contacts create a common seam, the assembly step linked
    by biolink:causes to diatom_perizonium_production_trait. The source directly describes
    this physical fit. No adhesive or propagating force is invoked.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - record
  - photo
  - seam
  - fit
- assessment_id: scope
  area: scope
  topic: Does alignment imply a continuous seam?
  outcome: supported
  summary: The 2022 study distinguishes aligned ends that leave a gap from contacts
    closer to the apices. Its observations cannot be transferred to the illustrated
    Plagiogramma specimen. Other organisms can also form a longitudinal system.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - ventral
  - gap
  - long
- assessment_id: timing
  area: evidence
  topic: When do individual bands appear?
  outcome: unknown
  summary: The montage and comparisons across cells give no direct timing. The proposed
    order of addition and deployment of nested bands remains outside this graph.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - photo
  - stage
  - prior
- assessment_id: cause
  area: evidence
  topic: What positions the band ends or binds them?
  outcome: unknown
  summary: The images show a structural interaction. The initiating signal, any adhesive
    contact and the effect on shape are unresolved. The screened material does not
    establish an identified protein as a cause.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - seam
  - fit
  - gap
  - archive
findings: []
actions: []
links:
- research/diatom_perizonium_production-seam-sources-2026-12-26.json
- research/diatom_perizonium_production-seam-research-2026-12-26.md
- history/records/diatom_perizonium_production/2026-12-26T210349Z-codex-2c1ac2.yaml
- reviews/structured/20261226T140137Z-diatom-wall-layers/review.yaml
- research/diatom_perizonium_production-taxa-sources-2026-12-26.json
- reviews/structured/20261226T192424Z-plagiogramma-bands/review.yaml
limitations:
- The physical explanation concerns how the open transverse bands form a seamed covering
  in the pictured Plagiogramma tsawwassen. It does not identify the cause of silica
  deposition, a bond between bands or the control of elongation.
- The ventral view is a montage of one auxospore. The apical view is of a different
  specimen. Neither establishes the order in which the ends met.
- The 2022 images concern clone HK328. The gap is specific to the transverse bands.
  The study leaves the identity of some adjacent wall layers open.
- Only the abstract of the Tabularia study was available. Its species assignment and
  positive observation of longitudinal bands support a qualified example without establishing
  a strain, prevalence or a universal sequence.
tags:
- microbiology
- diatoms
- physical-mechanism
- biomineralization
```
