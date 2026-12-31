# How do hyphae form a common rhizomorph tip?

- Review: 20261226T090314Z-rhizomorph-apex
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:01:42Z
- Finished UTC: 2026-12-26T09:03:14Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The cemented hyphae in the pore study belong to the air pore. The image of a mucilage cap and the measurements of tip force concern an established rhizomorph of another species. The cause of tip assembly remains open.

## Scope And Provenance

Check evidence for the physical assembly of a rhizomorph, including the distinction between the first common tip and extension of that tip.

Selection: The graphless record includes a named fungal example and a specific observation about where rhizomorphs arise.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69fd64b64a0156c4187903cabda85567d0f2428b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000662 | data/traits/morphology/fungal_rhizomorph_formation.yaml | maintained | fungal rhizomorph formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000662 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000662 | All 47 tests covering the rhizomorph record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000662 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000662 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000662 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article and input verification | passed | True | traitmech:000662 | All 55 inspected inputs match their Git blobs. The four archived sources match the previous assessment by identifier and checksum. Three excerpts match their sources verbatim. The comparative statement in evidence[2] was outside this check. |

## Scientific And Domain Assessments

### What do the hyphae produce?

identity: supported. Targets: traitmech:000662.

Coordinated hyphal growth produces a root-like structure. The review describes dense apical growth in contrast with the diffuse margin of a cord. The habitat comparison leaves room for aerial growth. The definition does not require a particular number of hyphae, a central cavity or a soil habitat.

### Which structure contains the cemented hyphae?

evidence: supported. Targets: traitmech:000662.

The first two sentences of the Pareek abstract describe the air pore and its two parts. A later sentence locates the emergence of rhizomorphs there. Attaching the cementing material to the nascent rhizomorph would transfer an observation from the pore to a different structure.

### Which Armillaria observations apply to the canonical example?

grounding: supported. Targets: traitmech:000662.

The pore study names Armillaria luteobubalina. The example retains its existing isolate attribution. The tip force measurements and the electron micrograph concern A. gallica. The latter two observations cannot establish how the hyphae in the named A. luteobubalina isolate first form a common tip.

### Which quantities describe an already growing structure?

scope: supported. Targets: traitmech:000662.

The force transducer measures the push of a growing tip. The estimate from sap concerns internal pressure. Oxygen conductance through a preparation with cut ends describes gas transport. None of these readouts measures the transition from separate hyphae to an organized apex.

### What causes hyphae to organize into a shared tip?

graph: concern. Targets: traitmech:000662.

The available sources locate the origin of a rhizomorph and show the shape and behavior of an established tip. They leave open what brings its hyphae together. The mucilage image, the pore structure and adhesion to leaves describe three different interfaces. A causal path assembled from these observations would mix structures and species.

## Findings

### apex-assembly: The driver of coordinated tip formation remains unresolved

major / open / confirmed; issue key: fungal-rhizomorph-apex-assembly.

The air pore provides a site of origin. The force and microscopy studies start with a formed tip. A direct link between a local interaction and the organization of an emerging rhizomorph is still missing from the reviewed material.

## Recommended Actions And Acceptance Checks

### verify-apex

Check primary observations of the earliest organized apex in one identified fungus.

- Verify that any proposed interaction occurs between the hyphae making the new tip and explains their organization. Distinguish the pore, the sheath and adhesion to the substrate.
- Anchor a physical driver to the same primary study as the canonical example. Verify protein identity and causal function for any molecular explanation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| tipmed | DOI:10.1016/j.mycres.2005.09.006; Pareek, Allaway and Ashford (2006), Europe PMC abstract, PMID 16376531. Record evidence[1] and canonical_examples[0]. | supports | The authors locate rhizomorph initiation at air pores of Armillaria luteobubalina. The parallel hyphae cemented by extracellular patches belong to the apical part of the air pore. Oxygen conductance was measured with the rhizomorph tips cut off. |
| rhiztip | DOI:10.1016/j.fgb.2009.04.005; Yafetto, Davis and Money (2009), Europe PMC abstract, PMID 19427390. Definition and evidence[0]. | supports | The authors measured forces from extending Armillaria gallica tips. They estimated internal pressure separately from the osmolality of rhizomorph sap. A growing tip already contains an organized bundle. |
| organreview | DOI:10.5943/mycosphere/9/5/3; Yafetto (2018), pp. 985–987. Figure 1, text on tip organization, Figures 2 and 3 with captions. | context_only | Figure 1 pairs a drawing of an Armillaria mellea tip with a photograph of an Armillaria gallica tip. Figure 2 shows a branching network. The micrograph in Figure 3 shows the cap and sheath of an existing A. gallica tip. The caption credits the 2009 study. These images do not form a developmental series. |
| aerialhtml | DOI:10.3114/fuse.2024.14.03; Oliveira and colleagues (2024), introductory comparison of cords and rhizomorphs and discussion of adhesion to plant material. Record evidence[3]. | supports | The authors distinguish diffuse aggregates at cord tips from organized rhizomorph tips and describe aerial networks. The adhesion discussed for falling leaves concerns attachment of the rhizomorph to its substrate. |

## Limits And Additional Notes

- Both experimental Armillaria papers were checked through their abstracts. Figures 1–3 were viewed in the 2018 review. The comparison of aerial networks used the article text.
- The existing species identifier was retained without a new taxonomy lookup. This review does not settle the hierarchy or any universal anatomical requirement.
- The conclusions apply to the four sources examined. The review leaves the record unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T090314Z-rhizomorph-apex
kind: record
repository: CultureBotAI/TraitMech
title: How do hyphae form a common rhizomorph tip?
started_at: '2026-12-26T09:01:42Z'
finished_at: '2026-12-26T09:03:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the abstract wording, the species and structures
    in the images, and the claims in the existing record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The cemented hyphae in the pore study belong to the air pore. The image of
  a mucilage cap and the measurements of tip force concern an established rhizomorph
  of another species. The cause of tip assembly remains open.
scope:
  description: Check evidence for the physical assembly of a rhizomorph, including
    the distinction between the first common tip and extension of that tip.
  selection: The graphless record includes a named fungal example and a specific observation
    about where rhizomorphs arise.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000662
  exclusions:
  - target: Comparative survey in evidence[2]
    reason: The Koch article was outside the four archived sources in this review.
  - target: Culture provenance and exact onset date
    reason: The Pareek abstract cannot resolve the discrepancy between the Results
      and Table 1 or independently confirm the collection details.
source:
  git_revision: 69fd64b64a0156c4187903cabda85567d0f2428b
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
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: 42e6dffb6ce9a17d3f13490c9953c5312fafe616d802e5314649ad603103056f
    role: context
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: 9da4bef863c1ceee825a7f39ebc0195d90c981ed20f0a2d253d139dc7f156ad8
    role: target
  - path: data/traits/morphology/synnema_formation.yaml
    sha256: 59efaf07ef2f29fa985523f832345937e0fb3b980822ad0ca1094ba571327ac5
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
  - path: history/records/fungal_rhizomorph_formation/2026-10-07T100223Z-codex-52ca02.yaml
    sha256: c1cf661a9177d1372c2c217677b2ecf89498c5b338a59ec205d76787db7b180c
    role: context
  - path: history/records/fungal_rhizomorph_formation/2026-10-07T221820Z-codex-e2b723.yaml
    sha256: a8b6942d657c8754f1ced7175b4c6beca800365c314917c4cb4ccafe70a42d6d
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
  - path: pages/traits/morphology/fungal_rhizomorph_formation.html
    sha256: f1787d56fb9adc7db499658dbe079c697ec0fc53a90b813ef6709a023a9d044e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 970c527f3bc3b98d4e1425f093a3e1a54da05cba9ebdf60bbb0df3ea4b30d990
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cdfaa62211da33eccc87eef0fdea4d35785014f4cd01bff6e748be09c7e04794
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3d7c9a454d06ae52c8663a37acfa04e16c463737bc21c23f8ca8aa10bb2de12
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
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_rhizomorph_formation_trait.py
    sha256: c3cb9a12507133e3cc2c43eec9bc3830f6ce6964a9a0dbf48b2f579522e969b9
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
  - path: tests/test_add_fungal_rhizomorph_formation_trait.py
    sha256: 2c2843c669415138fb743654d50f1f3043ca2e94d70b743cf5aebc4c811ea13b
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/fungal_rhizomorph_formation.yaml
  target_id: traitmech:000662
  label: fungal rhizomorph formation
  ownership_note: Check the distinct pattern of coordinated fungal growth in a root-like
    structure and the limits of morphological evidence.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000662
  command: just validate-strict data/traits/morphology/fungal_rhizomorph_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 47 tests covering the rhizomorph record and the physical mechanism
    requirements passed.
  target_ids:
  - traitmech:000662
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_rhizomorph_formation_trait.py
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
  - traitmech:000662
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
  - traitmech:000662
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
  - traitmech:000662
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 55 inspected inputs match their Git blobs. The four archived sources
    match the previous assessment by identifier and checksum. Three excerpts match
    their sources verbatim. The comparative statement in evidence[2] was outside this
    check.
  target_ids:
  - traitmech:000662
  command: .venv/bin/python .temp/causal-20261210/rhizomorph-m5-v1646/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: tipmed
  kind: primary_source
  reference: DOI:10.1016/j.mycres.2005.09.006
  locator: Pareek, Allaway and Ashford (2006), Europe PMC abstract, PMID 16376531.
    Record evidence[1] and canonical_examples[0].
  accessed_at: '2026-12-26T09:01:53Z'
  support: supports
  summary: The authors locate rhizomorph initiation at air pores of Armillaria luteobubalina.
    The parallel hyphae cemented by extracellular patches belong to the apical part
    of the air pore. Oxygen conductance was measured with the rhizomorph tips cut
    off.
  snapshot_sha256: 8ce58aa12d8f066fe46547954ea2e544b3e9943c42baadd5cad2d53a852e1c1c
- evidence_id: rhiztip
  kind: primary_source
  reference: DOI:10.1016/j.fgb.2009.04.005
  locator: Yafetto, Davis and Money (2009), Europe PMC abstract, PMID 19427390. Definition
    and evidence[0].
  accessed_at: '2026-12-26T09:01:52Z'
  support: supports
  summary: The authors measured forces from extending Armillaria gallica tips. They
    estimated internal pressure separately from the osmolality of rhizomorph sap.
    A growing tip already contains an organized bundle.
  snapshot_sha256: 91a2e8d6825fe2550f647cda8509614c7690b50eca3e2164b216ac91ba3c6e1f
- evidence_id: organreview
  kind: prior_review
  reference: DOI:10.5943/mycosphere/9/5/3
  locator: Yafetto (2018), pp. 985–987. Figure 1, text on tip organization, Figures
    2 and 3 with captions.
  accessed_at: '2026-12-26T09:01:55Z'
  support: context_only
  summary: Figure 1 pairs a drawing of an Armillaria mellea tip with a photograph
    of an Armillaria gallica tip. Figure 2 shows a branching network. The micrograph
    in Figure 3 shows the cap and sheath of an existing A. gallica tip. The caption
    credits the 2009 study. These images do not form a developmental series.
  snapshot_sha256: 32507a49e2b90778ecc7ecc8600d7fd1e8df834cdbcc4d1951ebb551d03f6c33
- evidence_id: aerialhtml
  kind: primary_source
  reference: DOI:10.3114/fuse.2024.14.03
  locator: Oliveira and colleagues (2024), introductory comparison of cords and rhizomorphs
    and discussion of adhesion to plant material. Record evidence[3].
  accessed_at: '2026-12-26T09:01:56Z'
  support: supports
  summary: The authors distinguish diffuse aggregates at cord tips from organized
    rhizomorph tips and describe aerial networks. The adhesion discussed for falling
    leaves concerns attachment of the rhizomorph to its substrate.
  snapshot_sha256: 8e3b1d63f89b6dc7354d2f879a7b8a2d45563f454ddd976977de6955fcda57cf
assessments:
- assessment_id: definition
  area: identity
  topic: What do the hyphae produce?
  outcome: supported
  summary: Coordinated hyphal growth produces a root-like structure. The review describes
    dense apical growth in contrast with the diffuse margin of a cord. The habitat
    comparison leaves room for aerial growth. The definition does not require a particular
    number of hyphae, a central cavity or a soil habitat.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - rhiztip
  - organreview
  - aerialhtml
- assessment_id: pores
  area: evidence
  topic: Which structure contains the cemented hyphae?
  outcome: supported
  summary: The first two sentences of the Pareek abstract describe the air pore and
    its two parts. A later sentence locates the emergence of rhizomorphs there. Attaching
    the cementing material to the nascent rhizomorph would transfer an observation
    from the pore to a different structure.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - tipmed
- assessment_id: example
  area: grounding
  topic: Which Armillaria observations apply to the canonical example?
  outcome: supported
  summary: The pore study names Armillaria luteobubalina. The example retains its
    existing isolate attribution. The tip force measurements and the electron micrograph
    concern A. gallica. The latter two observations cannot establish how the hyphae
    in the named A. luteobubalina isolate first form a common tip.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - tipmed
  - rhiztip
  - organreview
- assessment_id: measurement
  area: scope
  topic: Which quantities describe an already growing structure?
  outcome: supported
  summary: The force transducer measures the push of a growing tip. The estimate from
    sap concerns internal pressure. Oxygen conductance through a preparation with
    cut ends describes gas transport. None of these readouts measures the transition
    from separate hyphae to an organized apex.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - rhiztip
  - tipmed
- assessment_id: assembly
  area: graph
  topic: What causes hyphae to organize into a shared tip?
  outcome: concern
  summary: The available sources locate the origin of a rhizomorph and show the shape
    and behavior of an established tip. They leave open what brings its hyphae together.
    The mucilage image, the pore structure and adhesion to leaves describe three different
    interfaces. A causal path assembled from these observations would mix structures
    and species.
  target_ids:
  - traitmech:000662
  evidence_ids:
  - tipmed
  - organreview
  - aerialhtml
  - rhiztip
findings:
- finding_id: apex-assembly
  issue_key: fungal-rhizomorph-apex-assembly
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The driver of coordinated tip formation remains unresolved
  description: The air pore provides a site of origin. The force and microscopy studies
    start with a formed tip. A direct link between a local interaction and the organization
    of an emerging rhizomorph is still missing from the reviewed material.
  target_ids:
  - traitmech:000662
  field_paths:
  - causal_graphs
  - discussions#fungal-rhizomorph-formation-and-function
  evidence_ids:
  - tipmed
  - rhiztip
  - organreview
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    role: authoritative trait record
actions:
- action_id: verify-apex
  description: Check primary observations of the earliest organized apex in one identified
    fungus.
  finding_ids:
  - apex-assembly
  target_ids:
  - traitmech:000662
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify that any proposed interaction occurs between the hyphae making the new
    tip and explains their organization. Distinguish the pore, the sheath and adhesion
    to the substrate.
  - Anchor a physical driver to the same primary study as the canonical example. Verify
    protein identity and causal function for any molecular explanation.
links:
- research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
- research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
limitations:
- Both experimental Armillaria papers were checked through their abstracts. Figures
  1–3 were viewed in the 2018 review. The comparison of aerial networks used the article
  text.
- The existing species identifier was retained without a new taxonomy lookup. This
  review does not settle the hierarchy or any universal anatomical requirement.
- The conclusions apply to the four sources examined. The review leaves the record
  unchanged.
tags:
- microbiology
- fungi
- morphology
```
