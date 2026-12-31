# Which Plagiogramma species produced the transverse bands?

- Review: 20261226T192424Z-plagiogramma-bands
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T19:14:56Z
- Finished UTC: 2026-12-26T19:24:24Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The images support two Plagiogramma species as examples of perizonium production. The authors identify parental pairs for separate images of valves. Band placement and timing remain open.

## Scope And Provenance

Review species attribution and evidence for the formation of transverse bands in Plagiogramma.

Selection: The prior review retained a question about the pictured material. A local NCBI Taxonomy snapshot allowed independent verification of the names.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e8e3705973058423c41d01c83149faf8b7a9348f.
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
| audit uniprot | passed | True | traitmech:000693 | The incremental audit reused the checked inventory. The examples introduce no protein or accession. |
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
| gen qc dashboard | passed | True | traitmech:000693 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000693 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations, rendered pages and the diatom perizonium writer. |
| history recheck | passed | True | traitmech:000693 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000693 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000693 | The structural canonical example audit passed with live resolution disabled. A separate audit used the archived NCBI Taxonomy ontology. |
| discussion and provenance tests | passed | True | traitmech:000693 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000693 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Both added examples matched their species labels. |
| source check | passed | True | traitmech:000693 | Verified the article identity and stored checksums. Matched the collection records, two progeny pairs and eleven phrases in the XML and PDF captions. Checked the species and genus in the archived taxonomy. |
| product comparison | passed | True | traitmech:000693 | The record page, example notes, discussion index and priority queue reflect the edited record. Only the diatom row changed in the queue. All graph counts are unchanged. |
| local taxon check | passed | True | traitmech:000693 | The local taxonomy resolved all 944 examples. The 91 label differences were present before the edit and involve other records. Both Plagiogramma examples match exactly. |
| Corpus priority tests | failed | False | traitmech:000693 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000693 | Rebuilt the queue and the rendered table for the Git and edited corpora. Both had the same 20 pH and salinity recommendations. Both assertions failed at the same lines. Only the diatom score and example count changed, along with the reason for its score. |
| qc | passed | True | traitmech:000693 | Full QC passed with two existing upstream licensing warnings. |
| committed inputs | passed | True | traitmech:000693 | The 111 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which material defines the endpoint?

identity: supported. Targets: traitmech:000693.

The perizonium is the band system of the auxospore wall. A newly deposited valve also contains silica, so a dye signal by itself is ambiguous.

### Which organisms produced the bands?

evidence: supported. Targets: traitmech:000693.

Species assignments in the figures agree with the taxonomy entries. Each species has direct evidence of transverse bands. The two examples represent one article.

### Can the paired isolates be assigned to the band images?

scope: supported. Targets: traitmech:000693.

The parental clone names belong to observations of progeny valves. The species designation for the images is justified without inferring the precise parental pair.

### How much time separates deposits?

evidence: unknown. Targets: traitmech:000693.

The early bands and the mature specimen are compatible with more than one timing model. The micrographs do not follow a single developing cell.

### How far can the observed patterns be generalized?

scope: supported. Targets: traitmech:000693.

The account concerns two species in the sampled cultures. The examples imply neither universality nor a particular deposition sequence in other diatoms.

### What drives the assembly of the bands?

graph: unknown. Targets: traitmech:000693.

The positions and timing of visible material constrain the possibilities. Neither a measured physical driver nor a verified molecular cause of band placement is established by these observations.

## Findings

### placement: How the bands form remains unresolved

major / open / confirmed; issue key: diatom-perizonium-formation-clone-and-band-junctions.

Species identities are supported. The images compare stages in different specimens. The evidence does not identify what controls the location or sequence of deposition.

## Recommended Actions And Acceptance Checks

### review-band-placement

Evaluate direct evidence about the origin of the band pattern in an identified diatom.

- Separate perizonial deposition from silicification of valves and from whole-cell elongation.
- Require direct evidence for the proposed causal links and the applicable taxonomic and protein or physical mechanism checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/diatom_perizonium_production.yaml; Definition, three citations, two examples and open question | supports | The record concerns production of perizonial bands in auxospores. Both example notes specify the stage and collection context. |
| scope | data/traits/physiology/biomineralization.yaml; Definition of the parent | supports | Biomineralization encompasses the perizonium and other mineral structures. A label for newly deposited silica alone leaves the structure unspecified. |
| earlier | reviews/structured/20261226T140137Z-diatom-wall-layers/review.yaml; Earlier evidence and open finding | context_only | The earlier assessment left the timing and identity of illustrated material open. It documented several bands early in development. |
| sources | research/diatom_perizonium_production-layer-sources-2026-12-26.json; Source inventory for the layer comparison | supports | The two representations of the 2017 article retain their original identities and digests. |
| sites | DOI:10.1371/journal.pone.0181413; Table 1, site key and species accounts | supports | The five P. staurophorum study isolates came from Indian Point. Fourteen P. tsawwassen isolates came from three sites in British Columbia. The authors distinguish HK212 from the Canadian material. |
| stages | DOI:10.1371/journal.pone.0181413; Page 13, Figure 5A and C with caption continuing on page 14 | supports | Multiple bands appear in a young P. staurophorum auxospore and slanted bands are visible near the ends of a mature one. These are different cells. |
| label | DOI:10.1371/journal.pone.0181413; Page 12, Figure 4C–F and J–K | supports | In P. tsawwassen the paired views distinguish the transverse bands from the initial valve. The authors use the same tracer for both structures. |
| seam | DOI:10.1371/journal.pone.0181413; Figure 5B and D and Results on auxospore wall fine structure | supports | The band ends meet on the ventral side of P. tsawwassen. A short band covers the tip. Neither image measures the order of deposition. |
| pairs | DOI:10.1371/journal.pone.0181413; Table 2 footnote and Figures 14D and 16E | supports | The authors identify StA:7 and StA:8 for one progeny valve and Van5:5 and Van5:6 for another. Figures 4 and 5 give species names without these parent assignments. |
| comparison | DOI:10.1371/journal.pone.0181413; Page 32, Figure 15 legend and caption | supports | The plot separates parents, smaller cells after years in culture and progeny. Its axes describe valves. It supplies no chronology for the formation of bands. |
| taxa | http://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl; Species 1003089 and 2029639 and parent 505991 in the July 2026 NCBI Taxonomy ontology | supports | Plagiogramma staurophorum and Plagiogramma tsawwassen are separate species in the same diatom genus. Both labels are exact matches. The identifiers pertain to species. |

## Limits And Additional Notes

- The paper assigns species to the auxospore images. The pairs specified in the captions of Figures 14 and 16 concern progeny valves. The review leaves the pictured auxospores unassigned to individual clone pairs.
- The photographs show different cells at different stages. They cannot resolve the interval between deposits or identify a causal driver of band placement.
- The local taxonomy version verifies names and ranks. It does not identify the photographed material. The article supplies the phenotype evidence.
- This comparison covers selected photographs, captions, tables and text. It excludes supplementary files.
- The same two priority assertions fail before and after curation. The local taxonomy audit also reports 91 pre-existing label differences for other examples. Neither issue was changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T192424Z-plagiogramma-bands
kind: record
repository: CultureBotAI/TraitMech
title: Which Plagiogramma species produced the transverse bands?
started_at: '2026-12-26T19:14:56Z'
finished_at: '2026-12-26T19:24:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the article XML with the PDF figures, traced
    species and site names in the tables and verified names and ranks against the
    archived taxonomy.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The images support two Plagiogramma species as examples of perizonium production.
  The authors identify parental pairs for separate images of valves. Band placement
  and timing remain open.
scope:
  description: Review species attribution and evidence for the formation of transverse
    bands in Plagiogramma.
  selection: The prior review retained a question about the pictured material. A local
    NCBI Taxonomy snapshot allowed independent verification of the names.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000693
  exclusions:
  - target: An exact parental assignment for the band figures
    reason: The relevant captions identify the species. The named progeny are illustrated
      in other figures.
  - target: Other diatom records and generalization across the genus
    reason: A single paper on named study material limits the reach of this comparison.
source:
  git_revision: e8e3705973058423c41d01c83149faf8b7a9348f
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/dashboard/priority.html
    sha256: ca45931a51bbf1ddc288d0bd252ebd7f4cbfd6018eadc8977353d0984e4af43a
    role: context
  - path: app/dashboard/priority.json
    sha256: 5271217db4faf88e8e8cf353f00eab150dbc3a06c4ed61797ef153194b8461b4
    role: context
  - path: app/discussions/data.js
    sha256: 1817e07f51d794163821e780e5546456bcacfbabd5de0d3921cfb86192557cbb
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
    sha256: 7f1dec7cb0e19cb21ec51de2342b6ea23d72c5563794a160df63eb9fba85f6ec
    role: context
  - path: data/traits/physiology/biomineralization.yaml
    sha256: 6860ad8d4ea9635bc5fd9d7bcc2090c5903c0a46c2bce0db18fa358dccf4f55d
    role: context
  - path: data/traits/physiology/diatom_perizonium_production.yaml
    sha256: b8bba3f61b2b96d26e0f6e060fbdea299a3c432e0027908b047088ca61000ae4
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
  - path: history/records/diatom_perizonium_production/2026-12-26T191721Z-codex-4217b8.yaml
    sha256: aa6c97e344a2f94bee5edb7e2976928b7082959aca4e7da92f4c967cd7a5f647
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
    sha256: a64798b3ab0fda328111d1b8e4f35e073f44eb55a823910fd25c455a9e22d276
    role: context
  - path: pages/category/ecology.html
    sha256: ff9d3eaa951a5a21a92ec44ab0db330edee7004a8973b423ac8f409b19669c5b
    role: context
  - path: pages/category/environment.html
    sha256: a13c42b2c08633d916001433d58df8d043e104f47b87cffcc1735dce06b59522
    role: context
  - path: pages/category/genomics.html
    sha256: 82b79512b34470315113edd9757790884969695655cb5da6c305fecb78286455
    role: context
  - path: pages/category/metabolism.html
    sha256: 2af9c030380e1fb819a3f2c4c730f7b36093765b675616a9d66dbd4c5833ae78
    role: context
  - path: pages/category/morphology.html
    sha256: 9a57557c8402b13deb120c98b8c75dd3cefeaaf7f8450c8a530ae50571f61b78
    role: context
  - path: pages/category/observation.html
    sha256: 7f72f80735a5331835bed9d338a2cfbe84384aa38ccf7ff71f39fb9b2978bbfa
    role: context
  - path: pages/category/other.html
    sha256: 6bff6bee50d79fb6580c9543ed36bafd62d92f50cde771af8c87a913635dd942
    role: context
  - path: pages/category/physiology.html
    sha256: 93ecabe4aa82f8ae5f2ba88409dd8803d1de294d7dd26ed478a72c373f3bcbf9
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 68d94e13859c4f731738dae52a9a6c088e1c2ae181df7a63fb33dd1140e60252
    role: context
  - path: pages/category/upper.html
    sha256: 57261e26629ebe1c2c2cbdd6c8bbc644f8c1c74b0bfe68302429b04b85a9cbaa
    role: context
  - path: pages/data/traits.json
    sha256: 7596d801f931ae4e3ced5d752dca6e3ddc27fede532827b087e954ef13fa40d4
    role: context
  - path: pages/graph.html
    sha256: 6245cf3849ac1a322ecd016764145741b912c0fcbc7c240e9483089179ef3d1c
    role: context
  - path: pages/index.html
    sha256: 0aad898f5582da7b3a78d3305a75e90b3b348ade6824272401150f2a412821ac
    role: context
  - path: pages/map.html
    sha256: 9aa8518b439bb50e0e8019739f2ce4956b9cf0cd0597b08e802665dfa077a999
    role: context
  - path: pages/sequence-map.html
    sha256: c01da649f97ab841995974d229a55e81cfac095883e77b55969a6717addedbe1
    role: context
  - path: pages/traits/physiology/diatom_perizonium_production.html
    sha256: 0f1fa568c55e7b3497f4bbd034c838346d5545dd56728f5ee7ac5fa2e2b90242
    role: context
  - path: pages/umap.html
    sha256: 0e532150ba2532ec7e69d7c42477684e8b7cf64806988bde7a1c2b816622d912
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 03e11e35a37433f317a245daf577195322e4039fff766c5ca39c222d68088028
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1a6de13f57a214c362ace0b4343fd634aaf369cad5e1480a24ced3c96c0d156a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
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
  ownership_note: Check taxonomic and collection evidence for the illustrated diatoms
    and distinguish the developing bands from evidence of their causal origin.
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
  summary: The incremental audit reused the checked inventory. The examples introduce
    no protein or accession.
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
  summary: The dashboard reflects the new curation timestamp and 963 records with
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
    proposal citations, rendered pages and the diatom perizonium writer.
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
    A separate audit used the archived NCBI Taxonomy ontology.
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
    grounding, example structure, excerpts and discussion anchors passed. Both added
    examples matched their species labels.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-taxa-m5-v1707/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the article identity and stored checksums. Matched the collection
    records, two progeny pairs and eleven phrases in the XML and PDF captions. Checked
    the species and genus in the archived taxonomy.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-taxa-m5-v1707/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record page, example notes, discussion index and priority queue reflect
    the edited record. Only the diatom row changed in the queue. All graph counts
    are unchanged.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-taxa-m5-v1707/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxon-check
  name: local taxon check
  status: passed
  required: true
  summary: The local taxonomy resolved all 944 examples. The 91 label differences
    were present before the edit and involve other records. Both Plagiogramma examples
    match exactly.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-taxa-m5-v1707/resolve.py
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
  summary: Rebuilt the queue and the rendered table for the Git and edited corpora.
    Both had the same 20 pH and salinity recommendations. Both assertions failed at
    the same lines. Only the diatom score and example count changed, along with the
    reason for its score.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-taxa-m5-v1707/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed with two existing upstream licensing warnings.
  target_ids:
  - traitmech:000693
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 111 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/perizonium-taxa-m5-v1707/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/diatom_perizonium_production.yaml
  locator: Definition, three citations, two examples and open question
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: The record concerns production of perizonial bands in auxospores. Both
    example notes specify the stage and collection context.
  snapshot_sha256: b8bba3f61b2b96d26e0f6e060fbdea299a3c432e0027908b047088ca61000ae4
- evidence_id: scope
  kind: record_content
  reference: data/traits/physiology/biomineralization.yaml
  locator: Definition of the parent
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: Biomineralization encompasses the perizonium and other mineral structures.
    A label for newly deposited silica alone leaves the structure unspecified.
  snapshot_sha256: 6860ad8d4ea9635bc5fd9d7bcc2090c5903c0a46c2bce0db18fa358dccf4f55d
- evidence_id: earlier
  kind: record_content
  reference: reviews/structured/20261226T140137Z-diatom-wall-layers/review.yaml
  locator: Earlier evidence and open finding
  accessed_at: '2026-12-26T19:24:24Z'
  support: context_only
  summary: The earlier assessment left the timing and identity of illustrated material
    open. It documented several bands early in development.
  snapshot_sha256: e8c9e4247d11977cebf69ad659100d4983311f84a24b091e21fa1eb51068aeaa
- evidence_id: sources
  kind: record_content
  reference: research/diatom_perizonium_production-layer-sources-2026-12-26.json
  locator: Source inventory for the layer comparison
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: The two representations of the 2017 article retain their original identities
    and digests.
  snapshot_sha256: 01281a9e5a03c292c895d136934b4458cec972806cf6aabbf51dea1c414ec087
- evidence_id: sites
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Table 1, site key and species accounts
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: The five P. staurophorum study isolates came from Indian Point. Fourteen
    P. tsawwassen isolates came from three sites in British Columbia. The authors
    distinguish HK212 from the Canadian material.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: stages
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Page 13, Figure 5A and C with caption continuing on page 14
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: Multiple bands appear in a young P. staurophorum auxospore and slanted
    bands are visible near the ends of a mature one. These are different cells.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: label
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Page 12, Figure 4C–F and J–K
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: In P. tsawwassen the paired views distinguish the transverse bands from
    the initial valve. The authors use the same tracer for both structures.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: seam
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Figure 5B and D and Results on auxospore wall fine structure
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: The band ends meet on the ventral side of P. tsawwassen. A short band covers
    the tip. Neither image measures the order of deposition.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: pairs
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Table 2 footnote and Figures 14D and 16E
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: The authors identify StA:7 and StA:8 for one progeny valve and Van5:5 and
    Van5:6 for another. Figures 4 and 5 give species names without these parent assignments.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: comparison
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Page 32, Figure 15 legend and caption
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: The plot separates parents, smaller cells after years in culture and progeny.
    Its axes describe valves. It supplies no chronology for the formation of bands.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: taxa
  kind: database
  reference: http://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: Species 1003089 and 2029639 and parent 505991 in the July 2026 NCBI Taxonomy
    ontology
  accessed_at: '2026-12-26T19:24:24Z'
  support: supports
  summary: Plagiogramma staurophorum and Plagiogramma tsawwassen are separate species
    in the same diatom genus. Both labels are exact matches. The identifiers pertain
    to species.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
assessments:
- assessment_id: identity
  area: identity
  topic: Which material defines the endpoint?
  outcome: supported
  summary: The perizonium is the band system of the auxospore wall. A newly deposited
    valve also contains silica, so a dye signal by itself is ambiguous.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - record
  - scope
  - label
- assessment_id: organisms
  area: evidence
  topic: Which organisms produced the bands?
  outcome: supported
  summary: Species assignments in the figures agree with the taxonomy entries. Each
    species has direct evidence of transverse bands. The two examples represent one
    article.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - sites
  - stages
  - label
  - seam
  - taxa
  - sources
- assessment_id: parentage
  area: scope
  topic: Can the paired isolates be assigned to the band images?
  outcome: supported
  summary: The parental clone names belong to observations of progeny valves. The
    species designation for the images is justified without inferring the precise
    parental pair.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - sites
  - pairs
  - comparison
- assessment_id: chronology
  area: evidence
  topic: How much time separates deposits?
  outcome: unknown
  summary: The early bands and the mature specimen are compatible with more than one
    timing model. The micrographs do not follow a single developing cell.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - earlier
  - stages
  - seam
- assessment_id: source
  area: scope
  topic: How far can the observed patterns be generalized?
  outcome: supported
  summary: The account concerns two species in the sampled cultures. The examples
    imply neither universality nor a particular deposition sequence in other diatoms.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - sites
  - comparison
  - record
- assessment_id: mechanism
  area: graph
  topic: What drives the assembly of the bands?
  outcome: unknown
  summary: The positions and timing of visible material constrain the possibilities.
    Neither a measured physical driver nor a verified molecular cause of band placement
    is established by these observations.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - label
  - stages
  - seam
  - earlier
findings:
- finding_id: placement
  issue_key: diatom-perizonium-formation-clone-and-band-junctions
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: How the bands form remains unresolved
  description: Species identities are supported. The images compare stages in different
    specimens. The evidence does not identify what controls the location or sequence
    of deposition.
  target_ids:
  - traitmech:000693
  field_paths:
  - causal_graphs
  - discussions#diatom-perizonium-production-exemplars-and-mechanisms
  evidence_ids:
  - label
  - stages
  - seam
  - pairs
  - earlier
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diatom_perizonium_production.yaml
    role: authoritative trait record
actions:
- action_id: review-band-placement
  description: Evaluate direct evidence about the origin of the band pattern in an
    identified diatom.
  finding_ids:
  - placement
  target_ids:
  - traitmech:000693
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diatom_perizonium_production.yaml
    role: authoritative trait record
  acceptance_checks:
  - Separate perizonial deposition from silicification of valves and from whole-cell
    elongation.
  - Require direct evidence for the proposed causal links and the applicable taxonomic
    and protein or physical mechanism checks.
links:
- research/diatom_perizonium_production-taxa-sources-2026-12-26.json
- research/diatom_perizonium_production-taxa-research-2026-12-26.md
- history/records/diatom_perizonium_production/2026-12-26T191721Z-codex-4217b8.yaml
- research/diatom_perizonium_production-layer-sources-2026-12-26.json
- reviews/structured/20261226T140137Z-diatom-wall-layers/review.yaml
- data/traits/physiology/biomineralization.yaml
limitations:
- The paper assigns species to the auxospore images. The pairs specified in the captions
  of Figures 14 and 16 concern progeny valves. The review leaves the pictured auxospores
  unassigned to individual clone pairs.
- The photographs show different cells at different stages. They cannot resolve the
  interval between deposits or identify a causal driver of band placement.
- The local taxonomy version verifies names and ranks. It does not identify the photographed
  material. The article supplies the phenotype evidence.
- This comparison covers selected photographs, captions, tables and text. It excludes
  supplementary files.
- The same two priority assertions fail before and after curation. The local taxonomy
  audit also reports 91 pre-existing label differences for other examples. Neither
  issue was changed.
tags:
- microbiology
- diatoms
- biomineralization
```
