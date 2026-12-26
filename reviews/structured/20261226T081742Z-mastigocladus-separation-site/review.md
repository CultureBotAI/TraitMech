# How can the separation cell open while the terminal cell stays sealed?

- Review: 20261226T081742Z-mastigocladus-separation-site
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T08:09:12Z
- Finished UTC: 2026-12-26T08:17:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Membrane loss mainly at one end of a degenerating cell creates a local site of separation in Mastigocladus laminosus SAG 4.84. The neighboring tip has a sealed boundary. The images leave the timing of closure and the initiating signal open.

## Scope And Provenance

Review the physical stage of necridium formation in the canonical strain, the three original record excerpts and the added causal edge.

Selection: The archived accepted manuscript describes how the membrane changes at a separation site and shows the resulting ends.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 682afeebe41ecad960ce3e563f6775820247fbc2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000674 | data/traits/morphology/necridium_formation.yaml | maintained | necridium formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000674 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000674 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000674 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000674 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000674 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000674 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000674 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000674 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000674 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000674 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000674 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000674 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000674 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000674 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000674 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000674 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000674 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000674 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000674 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000674 | The dashboard reflects the new curation timestamp and 946 records with graphs. |
| focused tests | passed | True | traitmech:000674 | All 232 focused tests passed, including the necridium and false branching writers and physical evidence checks. |
| history recheck | passed | True | traitmech:000674 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000674 | The individual record passed strict validation. |
| candidate | passed | True | traitmech:000674 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. The three edge quotations and all three record quotations matched the archived sources after removing manuscript line numbers and joining line breaks. The reproduced 2005 abstract was also checked against the page image. |
| product comparison | passed | True | traitmech:000674 | The record and the generated page agree on the physical driver, the edge and its three evidence items. The record remains a physical example with zero attributed proteins. |
| qc | passed | True | traitmech:000674 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000674 | The 90 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What makes this cell a separation site?

identity: supported. Targets: traitmech:000674.

The definition connects degeneration of a cell to the ability of a trichome to fragment at that site. In the biofilm study the authors attributed release to disintegration of necridia. In Microcoleus the paper distinguishes dead cells from injured neighbors. Neither injury nor death at an unspecified location establishes a separation site.

### What changes at the end of the degenerating cell?

graph: supported. Targets: traitmech:000674.

The edge from asymmetric_necridial_membrane_breakdown to necridium_formation_trait covers a physical stage in an already differentiating cell. In lines 381–387 the authors infer that the membrane deteriorates mainly from one end, leaving an open remnant. Local loss of continuity allows the filament to separate there. The observed boundaries of the terminal cell explain how the neighbor can remain enclosed. The graph assigns no cause to the initial choice of cell.

### What can be inferred from the images?

evidence: supported. Targets: traitmech:000674.

The arrowheads in Figure 5B–D locate separation cells at different positions. The yellow membrane stain and magenta autofluorescence distinguish these sites. Figure 6A shows an end remnant without a matching DNA signal. Figure 6B shows the two sealed membranes in a section through a terminal cell. These images support the interpretation in the paper without resolving the order of opening and sealing in a single cell pair.

### Does communication loss explain cell differentiation?

scope: supported. Targets: traitmech:000674.

The abstract and the manuscript report one study. Figure 5A shows no visible tracer recovery in the bleached branch over 24 seconds. This limits exchange under the observed conditions. It does not identify what started degeneration or establish permanent exclusion of all solutes. The other panels address membrane changes at the separation site.

### Which organism supports the physical edge?

grounding: supported. Targets: traitmech:000674.

Page 21 identifies Mastigocladus laminosus SAG 4.84, consistent with the retained example. Each edge excerpt and the example cite the same DOI. The independent Calothrix abstract separates bleaching from mechanical breakage. It cannot establish the force needed for release or the order of membrane changes in SAG 4.84.

### What remains unresolved?

scope: supported. Targets: traitmech:000674.

The authors discuss septal proteins and their location. The supplied observations do not establish a protein that selects a particular cell or starts asymmetric membrane loss. The molecular and terminology discussions remain open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| branchpdf | doi:10.1111/mmi.12506; https://idus.us.es/bitstreams/05b873c9-9775-45f4-a6d6-2b6c54f97978/download — Nürnberg et al., accepted manuscript, pages 17–18, lines 353–387, growth and organism identity on page 21, captions on pages 35–36 and Figures 5 and 6 on pages 41–42. | supports | The authors infer that the cytoplasmic membrane of a necridium breaks down mainly from one end. Figure 6A shows a remnant without the DNA signal visible in its neighbors. Figure 6B shows sealed boundaries of a terminal cell. The 24-second observation in Figure 5A concerns tracer exchange. |
| branchmed | doi:10.1111/mmi.12506; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A24383541%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Europe PMC scientific abstract, PMID 24383541. | supports | This is the same study as the manuscript. The abstract describes inhibition of exchange at a necridium. It does not resolve the order of membrane loss and closure. |
| arcticxml | doi:10.3389/fmicb.2015.00278; https://pmc-oa-opendata.s3.amazonaws.com/PMC4389727.1/PMC4389727.1.xml — Microcoleus vaginatus 858 CCALA, Figure 2D–F caption and Results on injured and dead cells. | context_only | The caption distinguishes dead cells from injured neighbors. The Results describe trichomes splitting into short fragments. The staining pattern alone cannot establish which cells initiate a break. |
| cavechapter | DOI:10.1127/1864-1318/2005/0117-0239; https://diposit.ub.edu/server/api/core/bitstreams/6ce8a85f-d68f-402d-8c13-882f128e4a7f/content — Hernández-Mariné and Roldán, article page 239, abstract reproduced on page 106 of the archived thesis PDF. | context_only | The authors attribute trichome breakage and release of hormogonia to disintegration of necridia in natural biofilms. This account does not establish which membrane opens first in Mastigocladus. |
| brightwork | DOI:10.1111/j.1529-8817.2005.00104.x; https://api.crossref.org/works/10.1111/j.1529-8817.2005.00104.x — Adamec et al., Crossref abstract for the study of Calothrix elenkinii. | context_only | The authors describe a transient rise in fluorescence followed by bleaching. Breakage followed bleaching and depended on mechanical strain. These events distinguish the pigment signal from physical rupture in this organism. |

## Limits And Additional Notes

- The graph covers the physical stage of formation in Mastigocladus laminosus SAG 4.84. The authors infer the direction of membrane deterioration from separate images. The observations leave the timing of sealing, cell selection and the initiating signal open.
- No universal breakage force, septal protein function or conserved cell death program is assigned. The communication assay measures recovery of one tracer over a limited interval.
- The Microcoleus comparison used the Results and caption. The biofilm and Calothrix comparisons used abstracts. The thesis page was checked visually and by optical character recognition. The manuscript excerpts omit line numbers and join line breaks.
- Four archived receipts recorded pending publication. Registration of the Microcoleus article remains unverified. All checks used local material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T081742Z-mastigocladus-separation-site
kind: record
repository: CultureBotAI/TraitMech
title: How can the separation cell open while the terminal cell stays sealed?
started_at: '2026-12-26T08:09:12Z'
finished_at: '2026-12-26T08:17:42Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the accepted manuscript, the fluorescence
    and electron micrographs, the reproduced abstract in the thesis and the rendered
    edge against the source record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Membrane loss mainly at one end of a degenerating cell creates a local site
  of separation in Mastigocladus laminosus SAG 4.84. The neighboring tip has a sealed
  boundary. The images leave the timing of closure and the initiating signal open.
scope:
  description: Review the physical stage of necridium formation in the canonical strain,
    the three original record excerpts and the added causal edge.
  selection: The archived accepted manuscript describes how the membrane changes at
    a separation site and shows the resulting ends.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000674
  exclusions:
  - target: Molecular initiation and choice of cell
    reason: The images show a differentiating cell. They do not establish the trigger
      or a causal role for a particular protein.
  - target: Taxonomic revision and placement in the phenotype hierarchy
    reason: The original strain name was checked in the paper. The review did not
      reassess the collection or nomenclature authorities.
source:
  git_revision: 682afeebe41ecad960ce3e563f6775820247fbc2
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
    sha256: 0e0c76da50cd13990e94d64d0aa8b9f2198177ca16cafb040c64fd9462ec89bb
    role: context
  - path: app/dashboard/priority.html
    sha256: db3a7bfda0af551b50bad93b3a70c467283505b228afb65b31a175bdb2461c30
    role: context
  - path: app/dashboard/priority.json
    sha256: 43e495bcbde14df12d73c2d151e7eb7c0cf5e1041a08498d52824875f4b86695
    role: context
  - path: app/discussions/data.js
    sha256: 76d55ef3fa0c12189be10739bf6e9f4177af963bf53818e6998c27de85c67dad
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
    sha256: f508af0bc8d08262356a8ebe89dd91746e66334518e995931b0107251759cf8f
    role: context
  - path: data/traits/morphology/false_branching.yaml
    sha256: f68bab9c760f91331dce65ae71ac8de296b2e7db563f044412ad3bc6238344c8
    role: context
  - path: data/traits/morphology/hormogonium_formation.yaml
    sha256: 45f1b94daa01988842e774c5b660e0ea46a695de873d3b00765e69a8e9838892
    role: context
  - path: data/traits/morphology/necridium_formation.yaml
    sha256: c53a30d21b5b3b9d6e7c631e12ae1c84ea046ba9d88047ac657ebd50fa5e093d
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
  - path: history/records/necridium_formation/2026-10-08T053211Z-codex-445774.yaml
    sha256: 6923ac77ecad511e9300a32952487da247d56db225cf30a3dd7d201b1a6fda85
    role: context
  - path: history/records/necridium_formation/2026-12-26T081051Z-codex-2993ba.yaml
    sha256: bea5ff099bab0715e505523f5c9012b163eca8828198e531906d85e8f03a0cb5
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
    sha256: 6d0ac7340498a5cd4ad3f6c5262ffcd0a52092ce170a452e6fc300f534a99c71
    role: context
  - path: pages/category/ecology.html
    sha256: 3eca300ea6550712f874346dd0a22881753dcb234ab3dae7795bd0f111e5ea8c
    role: context
  - path: pages/category/environment.html
    sha256: 7dc718e312b2852b2981e294fc03dba918f4857feb196a189eee86e670580f7f
    role: context
  - path: pages/category/genomics.html
    sha256: 9a7df222b63c6d56911769d825c3f52b1968fab67968a1ebc25481706dfc4fb1
    role: context
  - path: pages/category/metabolism.html
    sha256: 7043996a4707fddda635a86b00f1175c82f936b624617354f7c783885ffaec9f
    role: context
  - path: pages/category/morphology.html
    sha256: 5cc234ca3a3c86b0730cca422d56210f2d65cb2e34b062842e6e800af5130f4d
    role: context
  - path: pages/category/observation.html
    sha256: c355cd39438a7d12c6a1cc6cadc93d02b3c36c51ac829868b376af72abdf6f8d
    role: context
  - path: pages/category/other.html
    sha256: beb9974f80a5d99d43c9507eec994f9ceb41101ed6cc0de7337d23b504d880c4
    role: context
  - path: pages/category/physiology.html
    sha256: e4fff3ca82d8beca0dffd509c0110766f09bdbd39addfc2daeaec884ba26ee21
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3ba90263a09f4de7a5b5b554477bcf924b7805c9a05ce11c322131cd5eff489b
    role: context
  - path: pages/category/upper.html
    sha256: c6e6537714ce05e1a4a56706fe15c5d5f9885e44408f3d467f5ffbade809262e
    role: context
  - path: pages/data/traits.json
    sha256: 3dbe3d06a211c6988bbf9d5e25a82ecc76f2e2d86aca9ff2febb7075fb986292
    role: context
  - path: pages/graph.html
    sha256: 5f22a3c6b2cc4fa1808562b5a9def3c4511a610d1b41d6bdce5796d9f5c57063
    role: context
  - path: pages/index.html
    sha256: 73b991272ba23b122caa54ee63e2cc02ba404768e377d47068f0b06e971849fe
    role: context
  - path: pages/map.html
    sha256: d0afa2785b550c1c9e8a9b9304d618418cf394246076ac81d5e7dc893da54e0a
    role: context
  - path: pages/sequence-map.html
    sha256: c74229128e8f790ff064d246aeab846c330c299fd358562d23e39e91d15ce9d1
    role: context
  - path: pages/traits/morphology/necridium_formation.html
    sha256: fd45c4ba048e105bd07a1d125ca27293e48f02dc591ff9c02c6db05877d36abb
    role: context
  - path: pages/umap.html
    sha256: 6def967ab3e220acf103b2fe13fc37923177d0b10ce6e15886b9f2faaca7c68b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1140a48b330532ecc1992a1d1416c8ee2a4f0c444d3ba361a899b581a1bf9eaf
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 190e0817457cce8da8280056df9543600303ddabb01b2cf13faf0f730a17c99f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b05aeddd2b8318c19199dacc2e8ab01cae253558c4dad3734ea63e4f83295e02
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 66ba8cb8b0e55aea963ee542b35b1d3ad40d383be054abe42faa23fda425930a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/necridium_formation-causal-research-2026-12-26.md
    sha256: 0dca4e4b2061089db1895a65e1a5f0f51e22301f025371e489c361d803f2ff28
    role: context
  - path: research/necridium_formation-causal-sources-2026-12-26.json
    sha256: ec93d696d57ae3e5616356f824d5d9b5858c2b6ebc7efa56e3f27978387d79c7
    role: context
  - path: research/necridium_formation-mechanism-assessment-2026-12-17.json
    sha256: f08dd774b50a2064552c559f501a5b407c13721e3731115461f6a66cf9e10b1f
    role: context
  - path: research/necridium_formation-mechanism-assessment-2026-12-17.md
    sha256: 2a8d58c3023fd9822853f1a7bd596f412d6e96244b02360d48bdfbed300f4a71
    role: context
  - path: research/necridium_formation-mechanism-followup-2026-12-18.json
    sha256: 724194178744dbe25ef975977e9afd8d6a2769630e81d887345167cd637c9cbb
    role: context
  - path: research/necridium_formation-mechanism-followup-2026-12-18.md
    sha256: 3b0076d96e057db9155458f7ad2f66d75aac6ab6a9a1bd912f7f6ae4c1f267b7
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_necridium_formation_trait.py
    sha256: 619b91dcd54ccf144129a51d2686c2275bc5a254090c056804320f08500157e2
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
  - path: tests/test_add_false_branching_trait.py
    sha256: 7871962b9f934079bfd3af4071ae7b09be78d83b9d6caf37ad591d012998c332
    role: context
  - path: tests/test_add_necridium_formation_trait.py
    sha256: 249b5697ed968de81724c1774e33e0b70893b5ddc5e622f1909012777e122d54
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
  path: data/traits/morphology/necridium_formation.yaml
  target_id: traitmech:000674
  label: necridium formation
  ownership_note: Separate observations of a dying cell and interrupted molecular
    exchange from the causes of cell differentiation and filament separation.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000674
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
  - traitmech:000674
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
  - traitmech:000674
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 946 records with
    graphs.
  target_ids:
  - traitmech:000674
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 232 focused tests passed, including the necridium and false branching
    writers and physical evidence checks.
  target_ids:
  - traitmech:000674
  command: uv run --offline pytest -q --tb=short tests/test_add_necridium_formation_trait.py
    tests/test_add_false_branching_trait.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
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
  - traitmech:000674
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000674
  command: just validate-strict data/traits/morphology/necridium_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. The three edge quotations and all three record
    quotations matched the archived sources after removing manuscript line numbers
    and joining line breaks. The reproduced 2005 abstract was also checked against
    the page image.
  target_ids:
  - traitmech:000674
  command: .venv/bin/python .temp/causal-20261210/necridium-m5-v1641/curate.py test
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
  - traitmech:000674
  command: .venv/bin/python .temp/causal-20261210/necridium-m5-v1641/verify_products.py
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
  - traitmech:000674
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 90 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000674
  command: .venv/bin/python .temp/causal-20261210/necridium-m5-v1641/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: branchpdf
  kind: primary_source
  reference: doi:10.1111/mmi.12506
  locator: https://idus.us.es/bitstreams/05b873c9-9775-45f4-a6d6-2b6c54f97978/download
    — Nürnberg et al., accepted manuscript, pages 17–18, lines 353–387, growth and
    organism identity on page 21, captions on pages 35–36 and Figures 5 and 6 on pages
    41–42.
  accessed_at: '2026-12-26T08:11:16Z'
  support: supports
  summary: The authors infer that the cytoplasmic membrane of a necridium breaks down
    mainly from one end. Figure 6A shows a remnant without the DNA signal visible
    in its neighbors. Figure 6B shows sealed boundaries of a terminal cell. The 24-second
    observation in Figure 5A concerns tracer exchange.
  snapshot_sha256: 57e2c3a6b4b0f14d4922f605d973c1effaf112ab8b6816a0aa496288bdd7dfa0
- evidence_id: branchmed
  kind: primary_source
  reference: doi:10.1111/mmi.12506
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A24383541%20AND%20SRC%3AMED&resultType=core&format=json
    — Europe PMC scientific abstract, PMID 24383541.
  accessed_at: '2026-12-26T08:11:16Z'
  support: supports
  summary: This is the same study as the manuscript. The abstract describes inhibition
    of exchange at a necridium. It does not resolve the order of membrane loss and
    closure.
  snapshot_sha256: 82329a75057b9c715d4bf9923ffe1dcdf436e70b4a5f9bcafd6aae083d4f4422
- evidence_id: arcticxml
  kind: primary_source
  reference: doi:10.3389/fmicb.2015.00278
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4389727.1/PMC4389727.1.xml
    — Microcoleus vaginatus 858 CCALA, Figure 2D–F caption and Results on injured
    and dead cells.
  accessed_at: '2026-12-26T08:11:16Z'
  support: context_only
  summary: The caption distinguishes dead cells from injured neighbors. The Results
    describe trichomes splitting into short fragments. The staining pattern alone
    cannot establish which cells initiate a break.
  snapshot_sha256: dadb70bf5c6bbb2f692524e550729bd4f41aa5a3f111bbbd822f25b217cbe03c
- evidence_id: cavechapter
  kind: primary_source
  reference: DOI:10.1127/1864-1318/2005/0117-0239
  locator: https://diposit.ub.edu/server/api/core/bitstreams/6ce8a85f-d68f-402d-8c13-882f128e4a7f/content
    — Hernández-Mariné and Roldán, article page 239, abstract reproduced on page 106
    of the archived thesis PDF.
  accessed_at: '2026-12-26T08:11:16Z'
  support: context_only
  summary: The authors attribute trichome breakage and release of hormogonia to disintegration
    of necridia in natural biofilms. This account does not establish which membrane
    opens first in Mastigocladus.
  snapshot_sha256: 1ed7f528f46c0ae452c07d98d0bada2935dfdf0750cc7c1a26cc780c4864445c
- evidence_id: brightwork
  kind: primary_source
  reference: DOI:10.1111/j.1529-8817.2005.00104.x
  locator: https://api.crossref.org/works/10.1111/j.1529-8817.2005.00104.x — Adamec
    et al., Crossref abstract for the study of Calothrix elenkinii.
  accessed_at: '2026-12-26T08:11:16Z'
  support: context_only
  summary: The authors describe a transient rise in fluorescence followed by bleaching.
    Breakage followed bleaching and depended on mechanical strain. These events distinguish
    the pigment signal from physical rupture in this organism.
  snapshot_sha256: a1373a558141884c99ca41916cac81cc238afd75356ab56caadbda5585ab5c98
assessments:
- assessment_id: identity
  area: identity
  topic: What makes this cell a separation site?
  outcome: supported
  summary: The definition connects degeneration of a cell to the ability of a trichome
    to fragment at that site. In the biofilm study the authors attributed release
    to disintegration of necridia. In Microcoleus the paper distinguishes dead cells
    from injured neighbors. Neither injury nor death at an unspecified location establishes
    a separation site.
  target_ids:
  - traitmech:000674
  evidence_ids:
  - cavechapter
  - arcticxml
- assessment_id: junction
  area: graph
  topic: What changes at the end of the degenerating cell?
  outcome: supported
  summary: The edge from asymmetric_necridial_membrane_breakdown to necridium_formation_trait
    covers a physical stage in an already differentiating cell. In lines 381–387 the
    authors infer that the membrane deteriorates mainly from one end, leaving an open
    remnant. Local loss of continuity allows the filament to separate there. The observed
    boundaries of the terminal cell explain how the neighbor can remain enclosed.
    The graph assigns no cause to the initial choice of cell.
  target_ids:
  - traitmech:000674
  evidence_ids:
  - branchpdf
- assessment_id: panels
  area: evidence
  topic: What can be inferred from the images?
  outcome: supported
  summary: The arrowheads in Figure 5B–D locate separation cells at different positions.
    The yellow membrane stain and magenta autofluorescence distinguish these sites.
    Figure 6A shows an end remnant without a matching DNA signal. Figure 6B shows
    the two sealed membranes in a section through a terminal cell. These images support
    the interpretation in the paper without resolving the order of opening and sealing
    in a single cell pair.
  target_ids:
  - traitmech:000674
  evidence_ids:
  - branchpdf
- assessment_id: exchange
  area: scope
  topic: Does communication loss explain cell differentiation?
  outcome: supported
  summary: The abstract and the manuscript report one study. Figure 5A shows no visible
    tracer recovery in the bleached branch over 24 seconds. This limits exchange under
    the observed conditions. It does not identify what started degeneration or establish
    permanent exclusion of all solutes. The other panels address membrane changes
    at the separation site.
  target_ids:
  - traitmech:000674
  evidence_ids:
  - branchmed
  - branchpdf
- assessment_id: strain
  area: grounding
  topic: Which organism supports the physical edge?
  outcome: supported
  summary: Page 21 identifies Mastigocladus laminosus SAG 4.84, consistent with the
    retained example. Each edge excerpt and the example cite the same DOI. The independent
    Calothrix abstract separates bleaching from mechanical breakage. It cannot establish
    the force needed for release or the order of membrane changes in SAG 4.84.
  target_ids:
  - traitmech:000674
  evidence_ids:
  - branchpdf
  - brightwork
- assessment_id: trigger
  area: scope
  topic: What remains unresolved?
  outcome: supported
  summary: The authors discuss septal proteins and their location. The supplied observations
    do not establish a protein that selects a particular cell or starts asymmetric
    membrane loss. The molecular and terminology discussions remain open.
  target_ids:
  - traitmech:000674
  evidence_ids:
  - branchpdf
findings: []
actions: []
links:
- research/necridium_formation-causal-sources-2026-12-26.json
- research/necridium_formation-causal-research-2026-12-26.md
- history/records/necridium_formation/2026-12-26T081051Z-codex-2993ba.yaml
- research/necridium_formation-mechanism-assessment-2026-12-17.json
- research/necridium_formation-mechanism-followup-2026-12-18.json
- research/necridium_formation-mechanism-assessment-2026-12-17.md
- research/necridium_formation-mechanism-followup-2026-12-18.md
limitations:
- The graph covers the physical stage of formation in Mastigocladus laminosus SAG
  4.84. The authors infer the direction of membrane deterioration from separate images.
  The observations leave the timing of sealing, cell selection and the initiating
  signal open.
- No universal breakage force, septal protein function or conserved cell death program
  is assigned. The communication assay measures recovery of one tracer over a limited
  interval.
- The Microcoleus comparison used the Results and caption. The biofilm and Calothrix
  comparisons used abstracts. The thesis page was checked visually and by optical
  character recognition. The manuscript excerpts omit line numbers and join line breaks.
- Four archived receipts recorded pending publication. Registration of the Microcoleus
  article remains unverified. All checks used local material.
tags:
- microbiology
- cyanobacteria
- physical-mechanism
```
