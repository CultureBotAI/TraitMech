# Two routes to an apparent branch in Scytonema foetidum

- Review: 20261226T072709Z-scytonema-false-branching
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:21:15Z
- Finished UTC: 2026-12-26T07:27:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A broken lateral loop or a local opening at a separation site can leave projecting ends. The study gives a developmental interpretation of the observed forms. It leaves open the trigger for breakage.

## Scope And Provenance

Check the physical basis of lateral protrusion in Scytonema foetidum. Edges follow the one-based order of scytonema_false_branch_formation.

Selection: This graphless morphology record had an archived original article describing the two routes and a plate linked to the existing example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f69ec6e6619aff9e624bfecb38b63b871b8013d6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000675 | data/traits/morphology/false_branching.yaml | maintained | cyanobacterial false branching |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000675 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000675 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000675 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000675 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000675 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000675 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000675 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000675 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000675 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000675 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000675 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000675 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000675 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000675 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000675 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000675 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000675 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000675 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000675 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000675 | The dashboard reflects the new curation timestamp and 942 records with graphs. |
| focused tests | passed | True | traitmech:000675 | All 212 focused tests passed, including the original false branching record writer and physical evidence checks. |
| history recheck | passed | True | traitmech:000675 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000675 | The individual record passed strict validation. |
| candidate | passed | True | traitmech:000675 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. All three edge quotations and the first two record quotations matched the inspected originals. The third existing record quotation was outside the review. |
| product comparison | passed | True | traitmech:000675 | The record and the generated page agree on the driver, two edges and their evidence. The record remains a physical example with zero attributed proteins. |
| qc | passed | True | traitmech:000675 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000675 | The 94 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What makes a branch false?

identity: supported. Targets: traitmech:000675.

The definition concerns the contacts at one junction. An apparent fork can arise when ends of a chain extend sideways without a cell acquiring three neighbors. The abstract also describes partitioning of bundles. Both possibilities remain within the definition.

### What follows a rupture at the top of a loop?

graph: supported. Targets: traitmech:000675.

Edge 1 connects scytonema_lateral_loop_rupture to cyanobacterial_false_branching_trait. Breaking the bend of a loop leaves two free ends. The authors report paired and occasional single branches on page 81. Figure 1g shows a loop and h a single branch. The photographs illustrate the geometry. Their arrangement on the plate does not establish the timing or the cause of rupture.

### What happens at a break near a necridium?

graph: supported. Targets: traitmech:000675.

Edge 2 records separation of the trichome where the surrounding sheath opens. Figure 1k shows the position of the projecting end. The Results describe the separation and the caption identifies the local gap. Panels t and u concern short dispersal filaments. Neither a necridium nor an adjacent heterocyte is required in the loop route.

### Which images show the named example?

grounding: supported. Targets: traitmech:000675.

Figure 1 identifies Scytonema foetidum NUACC06, the existing example in canonical_examples[0]. The paper describes NUACC05 and NUACC06 together in the Results. The reference to Figure 2e–k on page 81 is inconsistent with the microscopy caption on page 82 and the phylogenetic tree in Figure 2. The species identifier was retained without a fresh database check.

### Why keep bundle partitioning separate?

scope: supported. Targets: traitmech:000675.

The guide describes a common sheath near the base of a Coleodesmium fan and separate finer sheaths at the tips. The soil study assigns its images of paired ends and separation cells to different isolates. The two file formats describe one study. These comparisons cannot establish a causal sequence at a single junction. Both discussions stay open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| foetidumpdf | doi:10.5507/fot.2021.017; https://fottea.czechphycology.cz/pdfs/fot/2022/01/05.pdf — Tawong et al., Methods on page 79, strain designation on pages 80–81, the morphological account on page 81 and the original Figure 1 plate on page 82. | supports | The authors describe both paired and single branches after a lateral loop breaks. Figure 1g–h shows a loop and a single branch in NUACC06. Panel k shows a branch starting at a gap in the sheath near a necridium. The reported sequence comes from the text. |
| bundleabs | doi:10.1127/algol_stud/83/1996/303; https://www.schweizerbart.de/papers/algol_stud/detail/83/91090/Developmental_aspects_of_branching_in_filamentous_ — Publisher abstract on branch-point cells and the two types of false branching. | supports | The abstract distinguishes branch-point contacts from the outline of the filament. It lists bundle partition and lateral protrusion separately. |
| aridxml | doi:10.7717/peerj.6169; https://pmc-oa-opendata.s3.amazonaws.com/PMC6321753.1/PMC6321753.1.xml — Figures 2 and 3 captions in the article XML and the description of Schizothrix strains. | context_only | The paired ends and necridia in Figure 2 belong to different isolates. The Schizothrix description reports occasional false branches. The isolates in Figure 3F–H differ from the bundle in A–C. |
| aridpdf | doi:10.7717/peerj.6169; https://pmc-oa-opendata.s3.amazonaws.com/PMC6321753.1/PMC6321753.1.pdf — PDF pages 9 and 10, captions for panels 2O–R and 3A–H. | context_only | The printed captions agree with the XML about the separate strains. These two files represent the same study. |
| fanfig | source:niwa:periphyton-peri2-chapter10-pdf; https://niwa.co.nz/sites/default/files/import/attachments/peri2.pdf — NIWA identification guide, printed page 201, Coleodesmium description. | context_only | The guide describes a common sheath and individual sheaths at the tips. The outline of the fan alone cannot establish how a particular junction formed. |

## Limits And Additional Notes

- The strain NUACC06 illustrates the routes described for two isolates. The images are separate examples. Neither the force that breaks a loop nor the origin of local sheath failure was measured.
- Bundle partitioning, the molecular trigger and the broader hierarchy remain outside the graph. No new taxonomic or accession assignment was made.
- The publisher abstract of Golubić et al. was checked without its full text. Existing evidence[2] on lichen cyanobionts, the separate terminology citation and the taxonomy lookup were retained without fresh verification. None supplied a graph edge.
- The archived registration records for these five objects reported pending publication. Current status is unverified. Only the local copies were examined.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T072709Z-scytonema-false-branching
kind: record
repository: CultureBotAI/TraitMech
title: Two routes to an apparent branch in Scytonema foetidum
started_at: '2026-12-26T07:21:15Z'
finished_at: '2026-12-26T07:27:09Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the primary account, inspected the NUACC06
    microscopy plate and compared the edges with their rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A broken lateral loop or a local opening at a separation site can leave projecting
  ends. The study gives a developmental interpretation of the observed forms. It leaves
  open the trigger for breakage.
scope:
  description: Check the physical basis of lateral protrusion in Scytonema foetidum.
    Edges follow the one-based order of scytonema_false_branch_formation.
  selection: This graphless morphology record had an archived original article describing
    the two routes and a plate linked to the existing example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000675
  exclusions:
  - target: Bundle partitioning, broader hierarchy and molecular machinery
    reason: The selected observations do not explain how a bundle separates or identify
      the trigger for local rupture.
  - target: Existing evidence[2], terminology citation and current taxonomy
    reason: The local catalog returned no entries for DOI 10.1111/jpy.13256, PMID
      6782438 or the selected taxon lookup key. A search including hidden and ignored
      paths found copies of the claims but no independent original for these checks
      in the inspected text and structured files. The graph relies on the archived
      NUACC06 article.
source:
  git_revision: f69ec6e6619aff9e624bfecb38b63b871b8013d6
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
    sha256: dc06f1a819f0698436593efa61d2c7aa8bb0d91eaef92ebfbb4bccdd43d22eeb
    role: context
  - path: app/dashboard/priority.html
    sha256: 75288908d131e40f12f5518b091e249ee7b9f9d1780b18409561210cf372811f
    role: context
  - path: app/dashboard/priority.json
    sha256: 213b4746d34812860758e48d02a62ccd89c50871eab06225f93861083cdabcf7
    role: context
  - path: app/discussions/data.js
    sha256: 9c206ee4830ba0b8dd2df7baa5e7e1ce638da6437b2f87df00ae6663a3fd046a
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
    sha256: 5f18adcaafa4bb4b7d0ab96999cb9fd8cc87c955b679c063be45292f8449040e
    role: context
  - path: dashboard/index.html
    sha256: 22cf04fd43cd2944e97ef0423ce40da482b118bbc28b13e164f0e725531a482c
    role: context
  - path: data/traits/morphology/cyanobacterial_multiseriate_trichome_formation.yaml
    sha256: e48c91aaa44eaa6dd60e0a27d3bb1c22d5cd23e27a4010ab2498be7745022b92
    role: context
  - path: data/traits/morphology/false_branching.yaml
    sha256: f68bab9c760f91331dce65ae71ac8de296b2e7db563f044412ad3bc6238344c8
    role: target
  - path: data/traits/morphology/hormogonium_formation.yaml
    sha256: 45f1b94daa01988842e774c5b660e0ea46a695de873d3b00765e69a8e9838892
    role: context
  - path: data/traits/morphology/necridium_formation.yaml
    sha256: 2f6a9d1ef83a6315da7833c85d37bae892b8d9d963708e02e5ff3a09161d5956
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
  - path: history/records/false_branching/2026-10-08T063135Z-codex-0b8330.yaml
    sha256: e8e2c9ec122198e8c52a77071cc34baa724c7dd5834432ec4824c6dbacf379d6
    role: context
  - path: history/records/false_branching/2026-10-08T065233Z-codex-e44c9f.yaml
    sha256: d58e3d97eab647231e7da25062959eed86921af2608147b2eaf78baa443e7180
    role: context
  - path: history/records/false_branching/2026-12-26T072240Z-codex-b864f1.yaml
    sha256: 8154740401e49a2abe5e5bae078bd30ba592661c46d23487a719529d13157b11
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
    sha256: 070e8f2dd46f6433da896fcd6073be958335a4c5850a6d00fdccf1a9a0bb4bd8
    role: context
  - path: pages/category/ecology.html
    sha256: df863a2eebdc45a758638709d4ba4149275c46bdcbf5743d33821296d36edb4d
    role: context
  - path: pages/category/environment.html
    sha256: ae222d3d8d9af9e71f2b9fa78fa0c675ea97aba3e7238c7ffe19145873f25c24
    role: context
  - path: pages/category/genomics.html
    sha256: 507d4cd7488a92415a47c22f5dce48c250b76a6ab333cca70d81d79df2b89570
    role: context
  - path: pages/category/metabolism.html
    sha256: c27a5ac62d0585ab1ac7aa0bafb58f4e7a90aa957d53a3e20b312348ab76cefd
    role: context
  - path: pages/category/morphology.html
    sha256: 151ea2a0827d1ace1b96bd53982898d71397ce30f6264cf4dfb802d1dc4e90c7
    role: context
  - path: pages/category/observation.html
    sha256: 76540e7cbca969fb53f2b61cd478251f2a524b7a485efc9c39a8976522aabcb7
    role: context
  - path: pages/category/other.html
    sha256: a53c37c0c32dd5ce06def7f285d10890953e3463fce032b9d3591a223b29419a
    role: context
  - path: pages/category/physiology.html
    sha256: 188de2c9bdfa2ffeb515b9bacd02a21f621926941aecf069f482f5b7aea6c439
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0703143cf0be37821c7121f0d4d6da31bbab6cb84aad9d5059d694b49ab0a6c2
    role: context
  - path: pages/category/upper.html
    sha256: 09e468c58d3f723828c65ddf33afb58b38e48fa7f6589e60b536744aebf04243
    role: context
  - path: pages/data/traits.json
    sha256: 314ad9d47271e56c8929836127f0491695fd0a6f1edaacb8e491c11f3daebdb8
    role: context
  - path: pages/graph.html
    sha256: 08850b2451f38968e3f696d1bacc9e282351b61fea05925d08987b1329674b52
    role: context
  - path: pages/index.html
    sha256: 7b0ac4d11cd390d9da6b5f1f1dc4f69e54b693289ab52d098d7dcce96994aeb8
    role: context
  - path: pages/map.html
    sha256: 6dc77a5351c5ae1aca500a52f8720bf10db0786266d44d7a3ef7006a08ae1ce1
    role: context
  - path: pages/sequence-map.html
    sha256: cc3fdacd8c94895759641c4439ccaa05b9d5b6ea542d61b777c2d98586ae39f9
    role: context
  - path: pages/traits/morphology/false_branching.html
    sha256: c38d9ebb8d4dff84b72a7d9d123b148a6ca1b00f3bcc7baf7d8b61501be4429f
    role: context
  - path: pages/umap.html
    sha256: a87601b1fa4ca25e89f0799605121318cbd2d2327981d70fcd7d522dc5ca9edd
    role: context
  - path: proposals/metpo_traitmech_v551/metpo_proposal_classes_robot.tsv
    sha256: 33c83f8c1cc5f8c060829ff295ecd11097aff596958891a74ff46cac9a9ea199
    role: context
  - path: proposals/metpo_traitmech_v551/proposal.md
    sha256: 551ae7bade5b1161e05b3837e4d9622e4484050862b6128703b9549133fc6005
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fba8b23a64f66285dbdb0742084266da84e65687e6f6a66adfea41152d658ab8
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 82f2b672eeefb82802be57f9eb0756baf19c0a83505de958c01968d0be9004aa
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 277ec2cc55fe2cddbd84f5a882ad82f993804cbc8d7f16ffce742eccb5641260
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c28a1d4500f3ad5d9dea02fea47d3981da679b70c5a2bf379e944fee4455ee96
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/false_branching-causal-research-2026-12-26.md
    sha256: 4c65386356a1a37dd080fa14f869ea9a66ae49be389c11070fa39618bfca150f
    role: context
  - path: research/false_branching-causal-sources-2026-12-26.json
    sha256: 0d7b36b85e8142d36feb17ee6a0042f5723d862f0233020cbb6b00cb72f57ce7
    role: context
  - path: research/false_branching-mechanism-assessment-2026-12-17.json
    sha256: cfc578819d19cc3cfa379e7ac638c86837b5e91d60bfd106ff308877eb2b8120
    role: context
  - path: research/false_branching-mechanism-assessment-2026-12-17.md
    sha256: 74ff9ac796c06e13a4a6d5cb8c4d9b5424128aabf517485aa11c03a61d71a772
    role: context
  - path: research/false_branching-mechanism-followup-2026-12-18.json
    sha256: 85cb3825a602d2b8a743ff3e8e0e3b4bcd86acaf0a1f8297cb44ed8377c06a7f
    role: context
  - path: research/false_branching-mechanism-followup-2026-12-18.md
    sha256: 8117bf386286bb6270de1fd1c3b5e1d364d1160edace2d99823c906d04ad3d60
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_false_branching_trait.py
    sha256: 12dd727917e410e92e21006506926a6b51560e9ef0711623e905626ac851b3e5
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
  path: data/traits/morphology/false_branching.yaml
  target_id: traitmech:000675
  label: cyanobacterial false branching
  ownership_note: Distinguish bundle partitioning and lateral emergence from a new
    branch-point cell and track the specific role of necridia in each observation.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000675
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
  - traitmech:000675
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
  - traitmech:000675
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 942 records with
    graphs.
  target_ids:
  - traitmech:000675
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 212 focused tests passed, including the original false branching record
    writer and physical evidence checks.
  target_ids:
  - traitmech:000675
  command: uv run --offline pytest -q --tb=short tests/test_add_false_branching_trait.py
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
  - traitmech:000675
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000675
  command: just validate-strict data/traits/morphology/false_branching.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. All three edge quotations and the first two
    record quotations matched the inspected originals. The third existing record quotation
    was outside the review.
  target_ids:
  - traitmech:000675
  command: .venv/bin/python .temp/causal-20261210/fbranch-m5-v1631/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the driver, two edges and their
    evidence. The record remains a physical example with zero attributed proteins.
  target_ids:
  - traitmech:000675
  command: .venv/bin/python .temp/causal-20261210/fbranch-m5-v1631/verify_products.py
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
  - traitmech:000675
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 94 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000675
  command: .venv/bin/python .temp/causal-20261210/fbranch-m5-v1631/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: foetidumpdf
  kind: primary_source
  reference: doi:10.5507/fot.2021.017
  locator: https://fottea.czechphycology.cz/pdfs/fot/2022/01/05.pdf — Tawong et al.,
    Methods on page 79, strain designation on pages 80–81, the morphological account
    on page 81 and the original Figure 1 plate on page 82.
  accessed_at: '2026-12-26T07:23:03Z'
  support: supports
  summary: The authors describe both paired and single branches after a lateral loop
    breaks. Figure 1g–h shows a loop and a single branch in NUACC06. Panel k shows
    a branch starting at a gap in the sheath near a necridium. The reported sequence
    comes from the text.
  snapshot_sha256: 419495146e2612956b62c2a4e4dc318fdf66c8d2ecf4f38ac76d7b832a80491a
- evidence_id: bundleabs
  kind: primary_source
  reference: doi:10.1127/algol_stud/83/1996/303
  locator: https://www.schweizerbart.de/papers/algol_stud/detail/83/91090/Developmental_aspects_of_branching_in_filamentous_
    — Publisher abstract on branch-point cells and the two types of false branching.
  accessed_at: '2026-12-26T07:23:03Z'
  support: supports
  summary: The abstract distinguishes branch-point contacts from the outline of the
    filament. It lists bundle partition and lateral protrusion separately.
  snapshot_sha256: 6811cbc1aff775b83ebfa1fda81d802f9b8190847793540f951bcbb714600eae
- evidence_id: aridxml
  kind: primary_source
  reference: doi:10.7717/peerj.6169
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6321753.1/PMC6321753.1.xml
    — Figures 2 and 3 captions in the article XML and the description of Schizothrix
    strains.
  accessed_at: '2026-12-26T07:23:03Z'
  support: context_only
  summary: The paired ends and necridia in Figure 2 belong to different isolates.
    The Schizothrix description reports occasional false branches. The isolates in
    Figure 3F–H differ from the bundle in A–C.
  snapshot_sha256: 7048f32fc05e7e477cf5d304775d7423b12ae13e7a3aa4e7bdb38c74902acb3a
- evidence_id: aridpdf
  kind: primary_source
  reference: doi:10.7717/peerj.6169
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6321753.1/PMC6321753.1.pdf
    — PDF pages 9 and 10, captions for panels 2O–R and 3A–H.
  accessed_at: '2026-12-26T07:23:03Z'
  support: context_only
  summary: The printed captions agree with the XML about the separate strains. These
    two files represent the same study.
  snapshot_sha256: 241219fd016de8201270d1f67cbb6801ff62d90957eb1608b86363cfedf76ab2
- evidence_id: fanfig
  kind: authority
  reference: source:niwa:periphyton-peri2-chapter10-pdf
  locator: https://niwa.co.nz/sites/default/files/import/attachments/peri2.pdf — NIWA
    identification guide, printed page 201, Coleodesmium description.
  accessed_at: '2026-12-26T07:23:03Z'
  support: context_only
  summary: The guide describes a common sheath and individual sheaths at the tips.
    The outline of the fan alone cannot establish how a particular junction formed.
  snapshot_sha256: 10f30f648712ed43a4268b31019acfc541b2e7e934ae30f5126dbf0edb108152
assessments:
- assessment_id: endpoint
  area: identity
  topic: What makes a branch false?
  outcome: supported
  summary: The definition concerns the contacts at one junction. An apparent fork
    can arise when ends of a chain extend sideways without a cell acquiring three
    neighbors. The abstract also describes partitioning of bundles. Both possibilities
    remain within the definition.
  target_ids:
  - traitmech:000675
  evidence_ids:
  - bundleabs
  - foetidumpdf
- assessment_id: loop
  area: graph
  topic: What follows a rupture at the top of a loop?
  outcome: supported
  summary: Edge 1 connects scytonema_lateral_loop_rupture to cyanobacterial_false_branching_trait.
    Breaking the bend of a loop leaves two free ends. The authors report paired and
    occasional single branches on page 81. Figure 1g shows a loop and h a single branch.
    The photographs illustrate the geometry. Their arrangement on the plate does not
    establish the timing or the cause of rupture.
  target_ids:
  - traitmech:000675
  evidence_ids:
  - foetidumpdf
- assessment_id: separation
  area: graph
  topic: What happens at a break near a necridium?
  outcome: supported
  summary: Edge 2 records separation of the trichome where the surrounding sheath
    opens. Figure 1k shows the position of the projecting end. The Results describe
    the separation and the caption identifies the local gap. Panels t and u concern
    short dispersal filaments. Neither a necridium nor an adjacent heterocyte is required
    in the loop route.
  target_ids:
  - traitmech:000675
  evidence_ids:
  - foetidumpdf
- assessment_id: strain
  area: grounding
  topic: Which images show the named example?
  outcome: supported
  summary: Figure 1 identifies Scytonema foetidum NUACC06, the existing example in
    canonical_examples[0]. The paper describes NUACC05 and NUACC06 together in the
    Results. The reference to Figure 2e–k on page 81 is inconsistent with the microscopy
    caption on page 82 and the phylogenetic tree in Figure 2. The species identifier
    was retained without a fresh database check.
  target_ids:
  - traitmech:000675
  evidence_ids:
  - foetidumpdf
- assessment_id: scope
  area: scope
  topic: Why keep bundle partitioning separate?
  outcome: supported
  summary: The guide describes a common sheath near the base of a Coleodesmium fan
    and separate finer sheaths at the tips. The soil study assigns its images of paired
    ends and separation cells to different isolates. The two file formats describe
    one study. These comparisons cannot establish a causal sequence at a single junction.
    Both discussions stay open.
  target_ids:
  - traitmech:000675
  evidence_ids:
  - bundleabs
  - fanfig
  - aridxml
  - aridpdf
findings: []
actions: []
links:
- research/false_branching-causal-sources-2026-12-26.json
- research/false_branching-causal-research-2026-12-26.md
- history/records/false_branching/2026-12-26T072240Z-codex-b864f1.yaml
- research/false_branching-mechanism-assessment-2026-12-17.json
- research/false_branching-mechanism-followup-2026-12-18.json
- research/false_branching-mechanism-assessment-2026-12-17.md
- research/false_branching-mechanism-followup-2026-12-18.md
limitations:
- The strain NUACC06 illustrates the routes described for two isolates. The images
  are separate examples. Neither the force that breaks a loop nor the origin of local
  sheath failure was measured.
- Bundle partitioning, the molecular trigger and the broader hierarchy remain outside
  the graph. No new taxonomic or accession assignment was made.
- The publisher abstract of Golubić et al. was checked without its full text. Existing
  evidence[2] on lichen cyanobionts, the separate terminology citation and the taxonomy
  lookup were retained without fresh verification. None supplied a graph edge.
- The archived registration records for these five objects reported pending publication.
  Current status is unverified. Only the local copies were examined.
tags:
- microbiology
- cyanobacteria
- physical-mechanism
```
