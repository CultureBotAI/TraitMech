# What the junctions in diatom wall bands reveal about assembly

- Review: 20261226T075310Z-diatom-perizonial-band-junctions
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:51:11Z
- Finished UTC: 2026-12-26T07:53:10Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The micrographs show joined elements in transverse bands. They leave the order of assembly uncertain, and the authors identify a taxonomic question about the clone. The expression markers cannot settle either question. No graph or canonical example was added.

## Scope And Provenance

Review the three evidence excerpts, the candidate physical mechanism and the identity of potential examples for diatom perizonium production.

Selection: This record lacks a graph and a canonical example. The archived studies cover band structure, developmental timing and gene expression.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d0cbf37ae1a237a268caae394fe10351fba33495.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000693 | data/traits/physiology/diatom_perizonium_production.yaml | maintained | diatom perizonium production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000693 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000693 | All 47 tests covering the diatom record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000693 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000693 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000693 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article and input verification | passed | True | traitmech:000693 | All 57 inspected repository files match their Git blobs. The seven cited source files and an alternate XML copy of the 2017 study match their recorded checksums. The three existing excerpts match the article text or the respective scientific abstracts. |

## Scientific And Domain Assessments

### Which structures count as the perizonium?

identity: supported. Targets: traitmech:000693.

The trait covers production of the siliceous bands in the auxospore wall. A scale from the epizonium and an initial valve are separate structures even when recovered with these bands. The Tabularia abstract also supports leaving transverse bands optional.

### What is the case for fusion of subunits?

graph: concern. Targets: traitmech:000693.

Panels 10C–D show where shorter elements join. The recurring pore patterns and junctions support a composite band. Whether the units began as separate scales is a developmental inference. The panels cannot resolve the order of deposition. Panel 10B would supply the wrong wall layer for this claim.

### Do the Plagiogramma images establish one assembly sequence?

evidence: supported. Targets: traitmech:000693.

The abstract supports the qualified alternatives in evidence[1]. The two species contribute separate images. A seam formed by abutting band ends in panel B is distinct from the junctions within a Biddulphia band. Neither feature establishes the timing of deposition.

### Can the illustrated material anchor the first edge?

grounding: concern. Targets: traitmech:000693.

The study gives a clone history and compares related isolates. Its authors also explain why the name merits reassessment. The reviewed sources do not establish the independent taxon and example link required to anchor the graph.

### Does expression identify the cause of band formation?

scope: supported. Targets: traitmech:000693.

The expression study identifies a developmental stage. It does not isolate band deposition from other processes occurring at that stage. A molecular link would require evidence for a specific role in band formation in the cited organism.

## Findings

### band-assembly: The proposed assembly of transverse bands lacks a verified example

major / open / confirmed; issue key: diatom-perizonium-formation-clone-and-band-junctions.

The strongest candidate is coalescence of shorter elements in the transverse bands of clone HK328. Its taxonomic assignment needs an independent check, and the images of junctions leave the developmental sequence uncertain. The record appropriately keeps its mechanism open.

## Recommended Actions And Acceptance Checks

### resolve-clone-and-assembly

Evaluate the identity of HK328 and the evidence that shorter elements join to produce a transverse band in this clone.

- Document a taxonomic authority for the illustrated material and resolve how the reported valve differences affect its use as a canonical example.
- Separate an observed junction from the inferred order of assembly. Require evidence for the proposed physical step in the cited organism and keep epizonial scales and initial valves outside the endpoint.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| wallxml | DOI:10.1371/journal.pone.0272778; Kaczmarska et al. (2022), clone origin, Results on the epizonium and perizonium, Discussion on clone identity and wall structure. | partial | The authors identify clone HK328 as ECT3902 and describe how its valves differ from common interpretations of Biddulphia biddulphiana. They retain the study name pending taxonomic reappraisal. The Results infer fusion from repeated pattern centers. The Discussion describes fusion more confidently. |
| wallpdf | DOI:10.1371/journal.pone.0272778; Same study, Figure 10 on pages 16–17 and Figure 11 on page 18, scanning electron micrographs. | supports | The caption assigns panel 10B to the inner epizonium. Panels 10C and D identify junctions in transverse perizonial bands. Figure 11 separates the inner wall bands from the initial valve. The preparations show structures after cleaning. |
| bandsxml | DOI:10.1371/journal.pone.0181413; Kaczmarska et al. (2017), abstract and Results on auxospore wall fine structure. | supports | The authors infer simultaneous or closely spaced production of multiple transverse bands in at least Plagiogramma staurophorum. They describe the ends of the primary band as meeting without overlap. |
| bandspdf | DOI:10.1371/journal.pone.0181413; Same study, Figure 5 on page 13 and caption. | supports | The young auxospore in panel A belongs to P. staurophorum. Panel B combines five images of an older P. tsawwassen. The two panels cannot supply an elapsed time for a single individual. |
| alternate | DOI:10.1371/journal.pone.0181413; Alternate publisher XML for the 2017 study, scientific abstract and Figure 5 caption. | context_only | The abstract agrees with the archived article XML. Both versions assign panels A and B to different species. The two representations are one study. |
| lengthmed | DOI:10.1016/j.ejop.2013.06.002; Mather et al., PMID 23972513, Europe PMC abstract. | supports | In Tabularia fasciculata, elongation occurred without transverse bands. Silicon signals near maximal length preceded the initial valves and accompanied longitudinal band deposition. No signal earlier in development could also reflect the detection limit. |
| chronmed | DOI:10.1111/mec.17320; Audoor et al., PMID 38506152, abstract. | context_only | The authors identify AAE1–3 as markers of the auxospore stage. |
| chronug | DOI:10.1111/mec.17320; Audoor et al., archived manuscript, Figure 7 caption on PDF page 32 and discussion on the following page. | context_only | The comparison covers gene expression and phylogeny. The authors suggest several possible roles in development, including elongation, wall formation and production of the initial cell. |
| taxonomy | Local taxonomic evidence for the four study names; Worktree text and filenames and the local literature catalog of artifacts. | unknown | The checked materials did not supply an independently verified NCBI taxon paired to the material in the figures. The absence of a match in this search says nothing about the existence of an entry elsewhere. |

## Limits And Additional Notes

- Actual images were checked for Figures 10 and 11 in the 2022 study and Figure 5 in the 2017 study. The Tabularia comparison was limited to its abstract. The expression study was checked through its abstract and manuscript text.
- Duplicate representations of the same articles do not supply independent evidence. The local search did not settle the taxonomic standing of the four named organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T075310Z-diatom-perizonial-band-junctions
kind: record
repository: CultureBotAI/TraitMech
title: What the junctions in diatom wall bands reveal about assembly
started_at: '2026-12-26T07:51:11Z'
finished_at: '2026-12-26T07:53:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the existing record and earlier research
    against archived texts and selected figure panels.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The micrographs show joined elements in transverse bands. They leave the
  order of assembly uncertain, and the authors identify a taxonomic question about
  the clone. The expression markers cannot settle either question. No graph or canonical
  example was added.
scope:
  description: Review the three evidence excerpts, the candidate physical mechanism
    and the identity of potential examples for diatom perizonium production.
  selection: This record lacks a graph and a canonical example. The archived studies
    cover band structure, developmental timing and gene expression.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000693
  exclusions:
  - target: Current taxonomic determinations and additional collections
    reason: The review used archived study names and a bounded local search. No current
      authority determination was available for these materials.
  - target: Broader wall terminology and external mappings
    reason: The assessment uses the existing definition and addresses only formation
      of the bands.
source:
  git_revision: d0cbf37ae1a237a268caae394fe10351fba33495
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
    sha256: 1266ffe09b230b1b47e691d43d57eea41ec3445fb9341c58813ecb5b736bbc6d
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
  - path: data/traits/physiology/diatom_frustule_production.yaml
    sha256: e46224bc71295f86acd5ea2d8057e52e45e3aeffcd08a319cf10615399d736e8
    role: context
  - path: data/traits/physiology/diatom_perizonium_production.yaml
    sha256: 25b6c9a02d399e1013aec179770deec4b6791a84748c2d40f6f9ce5537c37473
    role: target
  - path: data/traits/physiology/diatom_seta_production.yaml
    sha256: 36aecc4c2cc9a701db2d100dae915afc677eb79c4838c37fdf6871183ae58ec7
    role: context
  - path: data/traits/physiology/siliceous_scale_production.yaml
    sha256: 2444a855a414faa8e7ec90ea9516c3f5a0e0322c7618d6f9b245496f79531a97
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
  - path: history/records/diatom_perizonium_production/2026-10-10T231912Z-codex-d4b43a.yaml
    sha256: ff8108982b48c2a699fdeeb5ac27714ab8808f405b3b304c53961555b1ffba08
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
  - path: pages/traits/physiology/diatom_perizonium_production.html
    sha256: 52d0976d69af6ebdb9f09c9d924c5e8bfbca22f95fc8db0140eed887b133e7ad
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a77e21c105a3fd86ce990ab2bede6a014565eab78bc76400517d95e31af2ae8a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4fdf3e3d4ebf8c35147cefb71a6b099f319724fef5a89bbc07753e4e74d56545
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b523084dff04ba09c0a32614f39ad2a7b1bf0ebb7e4a2888c13065d801635b5a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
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
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diatom_perizonium_production_trait.py
    sha256: 1b4cc6636b2db9f1d8be823c359765eb23b378c3e2277d9a05a6afd106204cfd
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
  - path: tests/test_add_diatom_perizonium_production_trait.py
    sha256: 33543a6c688c3b0634bb49a90adbcc3695082231c78e2efb93514fb13edf7914
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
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
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000693
  command: just validate-strict data/traits/physiology/diatom_perizonium_production.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 47 tests covering the diatom record and the physical mechanism requirements
    passed.
  target_ids:
  - traitmech:000693
  command: uv run --offline pytest -q --tb=short tests/test_add_diatom_perizonium_production_trait.py
    tests/test_physical_mechanism.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus graph audit reported no new blocking findings. The selected
    record has no graph to test.
  target_ids:
  - traitmech:000693
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The corpus audit checks existing graphs. It cannot detect whether a graphless
    record has sufficient scientific evidence.
  target_ids:
  - traitmech:000693
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: The corpus audit reported no new snippet findings. All 759 findings match
    the existing baseline.
  target_ids:
  - traitmech:000693
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 57 inspected repository files match their Git blobs. The seven cited
    source files and an alternate XML copy of the 2017 study match their recorded
    checksums. The three existing excerpts match the article text or the respective
    scientific abstracts.
  target_ids:
  - traitmech:000693
  command: .venv/bin/python .temp/causal-20261210/periz-m5-v1637/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: wallxml
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0272778
  locator: Kaczmarska et al. (2022), clone origin, Results on the epizonium and perizonium,
    Discussion on clone identity and wall structure.
  accessed_at: '2026-12-26T07:53:10Z'
  support: partial
  summary: The authors identify clone HK328 as ECT3902 and describe how its valves
    differ from common interpretations of Biddulphia biddulphiana. They retain the
    study name pending taxonomic reappraisal. The Results infer fusion from repeated
    pattern centers. The Discussion describes fusion more confidently.
  snapshot_sha256: 0d2cb66d7817b29e44634894c9888cbe0c0c4ad208c05f262c76de16230a8075
- evidence_id: wallpdf
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0272778
  locator: Same study, Figure 10 on pages 16–17 and Figure 11 on page 18, scanning
    electron micrographs.
  accessed_at: '2026-12-26T07:53:10Z'
  support: supports
  summary: The caption assigns panel 10B to the inner epizonium. Panels 10C and D
    identify junctions in transverse perizonial bands. Figure 11 separates the inner
    wall bands from the initial valve. The preparations show structures after cleaning.
  snapshot_sha256: c2b374759da8d1ec1a409483835e7d01a964cd1b8b16a2324ab93595136d1421
- evidence_id: bandsxml
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Kaczmarska et al. (2017), abstract and Results on auxospore wall fine structure.
  accessed_at: '2026-12-26T07:53:10Z'
  support: supports
  summary: The authors infer simultaneous or closely spaced production of multiple
    transverse bands in at least Plagiogramma staurophorum. They describe the ends
    of the primary band as meeting without overlap.
  snapshot_sha256: c517af8b2ff1f9ee0018ef9c0e182e5c5bdbb4ceb80c5b64bcaa6b9e468072d2
- evidence_id: bandspdf
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Same study, Figure 5 on page 13 and caption.
  accessed_at: '2026-12-26T07:53:10Z'
  support: supports
  summary: The young auxospore in panel A belongs to P. staurophorum. Panel B combines
    five images of an older P. tsawwassen. The two panels cannot supply an elapsed
    time for a single individual.
  snapshot_sha256: ca3fba04fe42b053aeeb0a158bedcbce3aa99579ad926f48dcba6a1b23dede6e
- evidence_id: alternate
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0181413
  locator: Alternate publisher XML for the 2017 study, scientific abstract and Figure
    5 caption.
  accessed_at: '2026-12-26T07:53:10Z'
  support: context_only
  summary: The abstract agrees with the archived article XML. Both versions assign
    panels A and B to different species. The two representations are one study.
  snapshot_sha256: 52ecb008ada82f923591a2f90e539d9820644259355f99ca06bfc937cccbed70
- evidence_id: lengthmed
  kind: primary_source
  reference: DOI:10.1016/j.ejop.2013.06.002
  locator: Mather et al., PMID 23972513, Europe PMC abstract.
  accessed_at: '2026-12-26T07:53:10Z'
  support: supports
  summary: In Tabularia fasciculata, elongation occurred without transverse bands.
    Silicon signals near maximal length preceded the initial valves and accompanied
    longitudinal band deposition. No signal earlier in development could also reflect
    the detection limit.
  snapshot_sha256: 6ddea50ebfc5f9ce1f60b22c4af1d86e812dddcdb82c2f630644eb4ca86550ef
- evidence_id: chronmed
  kind: primary_source
  reference: DOI:10.1111/mec.17320
  locator: Audoor et al., PMID 38506152, abstract.
  accessed_at: '2026-12-26T07:53:10Z'
  support: context_only
  summary: The authors identify AAE1–3 as markers of the auxospore stage.
  snapshot_sha256: 7639710f7cd50c94b152e3a44488c37c22adeb99829339f96e7354154435035e
- evidence_id: chronug
  kind: primary_source
  reference: DOI:10.1111/mec.17320
  locator: Audoor et al., archived manuscript, Figure 7 caption on PDF page 32 and
    discussion on the following page.
  accessed_at: '2026-12-26T07:53:10Z'
  support: context_only
  summary: The comparison covers gene expression and phylogeny. The authors suggest
    several possible roles in development, including elongation, wall formation and
    production of the initial cell.
  snapshot_sha256: a56123635fe2f5de93b9177e857c8d7f0491a687ffb5a5acd4306ec84e9360fa
- evidence_id: taxonomy
  kind: search
  reference: Local taxonomic evidence for the four study names
  locator: Worktree text and filenames and the local literature catalog of artifacts.
  accessed_at: '2026-12-26T07:51:51Z'
  support: unknown
  summary: The checked materials did not supply an independently verified NCBI taxon
    paired to the material in the figures. The absence of a match in this search says
    nothing about the existence of an entry elsewhere.
  snapshot_sha256: c05913e1ac0b7b6b02ef64c2a32bcf0b80d8590ddba5ca5a9982b92b64fccf28
  search_scope: Searched worktree text including hidden and ignored files for Biddulphia
    biddulphiana, Plagiogramma staurophorum, Plagiogramma tsawwassen and Tabularia
    fasciculata. Checked local filenames for taxonomic resources and searched the
    metadata of 1,098 local catalog artifacts for the four names, NCBI taxdump and
    names.dmp. No remote service or exhaustive analysis of binary files.
assessments:
- assessment_id: endpoint
  area: identity
  topic: Which structures count as the perizonium?
  outcome: supported
  summary: The trait covers production of the siliceous bands in the auxospore wall.
    A scale from the epizonium and an initial valve are separate structures even when
    recovered with these bands. The Tabularia abstract also supports leaving transverse
    bands optional.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - wallpdf
  - lengthmed
- assessment_id: junctions
  area: graph
  topic: What is the case for fusion of subunits?
  outcome: concern
  summary: Panels 10C–D show where shorter elements join. The recurring pore patterns
    and junctions support a composite band. Whether the units began as separate scales
    is a developmental inference. The panels cannot resolve the order of deposition.
    Panel 10B would supply the wrong wall layer for this claim.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - wallxml
  - wallpdf
- assessment_id: sequence
  area: evidence
  topic: Do the Plagiogramma images establish one assembly sequence?
  outcome: supported
  summary: The abstract supports the qualified alternatives in evidence[1]. The two
    species contribute separate images. A seam formed by abutting band ends in panel
    B is distinct from the junctions within a Biddulphia band. Neither feature establishes
    the timing of deposition.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - bandsxml
  - bandspdf
  - alternate
- assessment_id: taxon
  area: grounding
  topic: Can the illustrated material anchor the first edge?
  outcome: concern
  summary: The study gives a clone history and compares related isolates. Its authors
    also explain why the name merits reassessment. The reviewed sources do not establish
    the independent taxon and example link required to anchor the graph.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - taxonomy
  - wallxml
- assessment_id: markers
  area: scope
  topic: Does expression identify the cause of band formation?
  outcome: supported
  summary: The expression study identifies a developmental stage. It does not isolate
    band deposition from other processes occurring at that stage. A molecular link
    would require evidence for a specific role in band formation in the cited organism.
  target_ids:
  - traitmech:000693
  evidence_ids:
  - chronmed
  - chronug
findings:
- finding_id: band-assembly
  issue_key: diatom-perizonium-formation-clone-and-band-junctions
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The proposed assembly of transverse bands lacks a verified example
  description: The strongest candidate is coalescence of shorter elements in the transverse
    bands of clone HK328. Its taxonomic assignment needs an independent check, and
    the images of junctions leave the developmental sequence uncertain. The record
    appropriately keeps its mechanism open.
  target_ids:
  - traitmech:000693
  field_paths:
  - canonical_examples
  - causal_graphs
  - discussions#diatom-perizonium-production-exemplars-and-mechanisms
  evidence_ids:
  - wallpdf
  - wallxml
  - taxonomy
  - bandsxml
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diatom_perizonium_production.yaml
    role: authoritative trait record
actions:
- action_id: resolve-clone-and-assembly
  description: Evaluate the identity of HK328 and the evidence that shorter elements
    join to produce a transverse band in this clone.
  finding_ids:
  - band-assembly
  target_ids:
  - traitmech:000693
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diatom_perizonium_production.yaml
    role: authoritative trait record
  acceptance_checks:
  - Document a taxonomic authority for the illustrated material and resolve how the
    reported valve differences affect its use as a canonical example.
  - Separate an observed junction from the inferred order of assembly. Require evidence
    for the proposed physical step in the cited organism and keep epizonial scales
    and initial valves outside the endpoint.
links:
- research/diatom_perizonium_production-mechanism-assessment-2026-12-17.md
- research/diatom_perizonium_production-mechanism-followup-2026-12-18.md
limitations:
- Actual images were checked for Figures 10 and 11 in the 2022 study and Figure 5
  in the 2017 study. The Tabularia comparison was limited to its abstract. The expression
  study was checked through its abstract and manuscript text.
- Duplicate representations of the same articles do not supply independent evidence.
  The local search did not settle the taxonomic standing of the four named organisms.
tags:
- microbiology
- diatoms
- biomineralization
```
