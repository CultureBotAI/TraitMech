# Where does the matrix first hold a fungal cord together?

- Review: 20261226T073510Z-fungal-cord-cohesion
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:31:57Z
- Finished UTC: 2026-12-26T07:35:10Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Matrix can hold the hyphae of a young Agaricus cord together. The available abstract leaves open where the tissue forms relative to the growing margin. The Phanerochaete images show the network at a larger scale. The record remains unchanged pending direct support for the first aggregation in one organism.

## Scope And Provenance

Review the definition, three evidence excerpts, canonical example and proposed physical and protein explanations for fungal cord formation.

Selection: The record lacks a graph. Six archived sources cover its citations and the subsequent assessment of matrix, hydrophobin and cord area.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a861a4399dd417f8716f09cfaef978e13a1bc774.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000669 | data/traits/morphology/fungal_mycelial_cord_formation.yaml | maintained | fungal mycelial cord formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000669 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000669 | All 62 tests covering the cord record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000669 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000669 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000669 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Article and input verification | passed | True | traitmech:000669 | All 56 inspected repository files match their Git blobs. Six archived sources match their checksums. All three excerpts match the sources after accounting for PDF spacing. The Dowson scan confirms the space missing from the extracted abstract. |

## Scientific And Domain Assessments

### Which developmental event defines the trait?

identity: supported. Targets: traitmech:000669.

The first aggregation of hyphae behind an advancing margin is the relevant event. The definition distinguishes the position of the bundle from growth of its individual tips. The hierarchy question stays open.

### What can the images and measurements distinguish?

evidence: supported. Targets: traitmech:000669.

The cited Phanerochaete studies support the appearance and remodeling of networks. Widening can increase the area occupied by cords even if the number of bundles stays constant. Regression of diffuse growth can also make a connection more conspicuous. Neither measurement isolates initial aggregation.

### Does the matrix mechanism account for this record?

graph: concern. Targets: traitmech:000669.

The Agaricus study offers a physical explanation for cohesion during early tissue formation. The abstract leaves the position of that event unresolved. The photographs of Phanerochaete supply no observation of matrix at the sites where bundles first appear. Combining the two would assign the mechanism across species without evidence.

### Does ABH3 explain the first contact between hyphae?

graph: concern. Targets: traitmech:000669.

A strand protein and a functional result for aerial emergence do not establish adhesion between neighboring hyphae as a cord develops. No protein node is warranted from that comparison.

## Findings

### cord-initiation: The site of matrix action during initial bundling remains unresolved

major / open / confirmed; issue key: fungal-mycelial-cord-formation-matrix-at-growing-margin.

The sources separate two observations across fungi. The record documents Phanerochaete cord networks. The Agaricus abstract links matrix to cohesion in minute cords without showing how those cords arise relative to the growing margin. The evidence cannot yet connect a physical driver to the full developmental event in a single example.

## Recommended Actions And Acceptance Checks

### check-location-and-stage

Check the original histology and its account of growth at the margin for the position and timing of early matrix deposition in a verified fungal example.

- Identify the first association of separate hyphae behind an extending diffuse front and distinguish it from widening of existing cords.
- For a physical graph, document the causal role of matrix in that association and anchor the first edge and the canonical taxon to the same primary study. A protein graph would require separate evidence for protein function in that event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| margin | DOI:10.1007/s10267-008-0450-4; Boddy et al. (2009), review, p. 10, Figure 1 and the paragraph below it. Record definition and evidence[0]. | context_only | Individual tips extend at the diffuse front. The cord forms farther back as hyphae aggregate. The authors distinguish that pattern from the extension of an organized rhizomorph tip. |
| dowson | DOI:10.1099/00221287-132-1-203; Dowson et al. (1986), abstract and Introduction p. 203, Methods and Results p. 204, Figures 1d–f and 3a–f. Record evidence[1] and canonical_examples[0]. | supports | The underside images show a radial network in Phanerochaete velutina and a curved connection to a second resource. The authors describe thickening after contact. The four-centimetre scale bars put the images in context. Individual contacts between hyphae cannot be resolved. |
| woodmed | DOI:10.1016/j.mycres.2006.05.013; Wood et al. (2006), PMID 16891104, abstract in Europe PMC, comparison at day 99. Record evidence[2]. | supports | The authors observed distinct cords after much of the diffuse growth and many thinner cords had regressed. Thick connections and the area occupied by hyphae can change for different reasons. |
| cordmatrix | DOI:10.1017/S0953756297005893; Umar and van Griensven (1998), publisher abstract, transition from loose vegetative hyphae to minute cord tissues. | partial | In Agaricus bisporus the authors attribute cohesion to a semifluid extracellular matrix and link the first matrix to cell death and minute cord formation. They distinguish this stage from subsequent secretion by differentiated cells. The abstract does not locate the first bundles relative to the advancing front. |
| cordabh | DOI:10.1099/00221287-144-8-2345; ABH3 study, PubMed abstract, strain U1 and the SC3 substitution experiment. | context_only | The researchers found ABH3 in an Agaricus strand fraction. They tested restoration of aerial hypha formation in a Schizophyllum commune mutant. The experiment addressed a different developmental outcome in another fungus. |
| cordarea | DOI:10.1016/j.funbio.2026.101799; Van Iersel et al. (2026), PubMed abstract, estimates of cord abundance and changes during expansion of mushrooms. | partial | The authors observed cords in new and previously colonized regions of the Agaricus network. They measured the area covered by cords and observed widening during mushroom growth. Their proposed role for transport demand remains an interpretation. |

## Limits And Additional Notes

- The figure checks cover Boddy Figure 1 and Dowson Figures 1 and 3. The remaining four papers were assessed through their abstracts.
- The existing canonical identifier was retained without a new taxonomy lookup. No protein accession or function was assigned.
- The gap concerns the evidence examined here. A mechanism in another study or fungus remains possible.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T073510Z-fungal-cord-cohesion
kind: record
repository: CultureBotAI/TraitMech
title: Where does the matrix first hold a fungal cord together?
started_at: '2026-12-26T07:31:57Z'
finished_at: '2026-12-26T07:35:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent rechecked the record and its earlier source assessments
    against archived papers and abstracts.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Matrix can hold the hyphae of a young Agaricus cord together. The available
  abstract leaves open where the tissue forms relative to the growing margin. The
  Phanerochaete images show the network at a larger scale. The record remains unchanged
  pending direct support for the first aggregation in one organism.
scope:
  description: Review the definition, three evidence excerpts, canonical example and
    proposed physical and protein explanations for fungal cord formation.
  selection: The record lacks a graph. Six archived sources cover its citations and
    the subsequent assessment of matrix, hydrophobin and cord area.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000669
  exclusions:
  - target: Fungal hierarchy and nomenclature
    reason: This assessment uses the current developmental definition and does not
      settle the rhizomorph boundary or establish a new canonical example.
  - target: Underlying histology and raw measurements
    reason: Four studies were available only as abstracts in the reviewed sources.
source:
  git_revision: a861a4399dd417f8716f09cfaef978e13a1bc774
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
    role: target
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: 9da4bef863c1ceee825a7f39ebc0195d90c981ed20f0a2d253d139dc7f156ad8
    role: context
  - path: data/traits/morphology/synnema_formation.yaml
    sha256: bcfaf81a09385e32f2dccbef988598c4a9e48b7c0acf59fe39fcddfc2a933885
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
  - path: history/records/fungal_mycelial_cord_formation/2026-10-07T221818Z-codex-4b64b2.yaml
    sha256: 56751d53427972c1ce01b00956e4c072aad716bb70c4a2609b2496133ff6d3ba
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
  - path: pages/traits/morphology/fungal_mycelial_cord_formation.html
    sha256: 0d05249a46f5d544ba336d537e4537d077bd05cdf323047754b468a89b53bed2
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
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.json
    sha256: fa276b9d697d4332d6c9c0c3868cb6221ffe1072456dcfa897886c321f8ceff2
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.md
    sha256: 4cf981ef0f4560093b39a4b2a112703a525bc26686bd135f09714cfd3e04724e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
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
  - path: tests/test_add_fungal_mycelial_cord_formation_trait.py
    sha256: 0f12ec4102ea0eb95f320140f15cc97f5f954ba42238b605a8548786b44cf338
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  target_id: traitmech:000669
  label: fungal mycelial cord formation
  ownership_note: Distinguish fungal cord formation behind a diffuse margin from apical
    growth and subsequent transport.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000669
  command: just validate-strict data/traits/morphology/fungal_mycelial_cord_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 62 tests covering the cord record and the physical mechanism requirements
    passed.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_mycelial_cord_formation_trait.py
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
  - traitmech:000669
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
  - traitmech:000669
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
  - traitmech:000669
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 56 inspected repository files match their Git blobs. Six archived sources
    match their checksums. All three excerpts match the sources after accounting for
    PDF spacing. The Dowson scan confirms the space missing from the extracted abstract.
  target_ids:
  - traitmech:000669
  command: .venv/bin/python .temp/causal-20261210/cord-m5-v1634/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: margin
  kind: prior_review
  reference: DOI:10.1007/s10267-008-0450-4
  locator: Boddy et al. (2009), review, p. 10, Figure 1 and the paragraph below it.
    Record definition and evidence[0].
  accessed_at: '2026-12-26T07:33:31Z'
  support: context_only
  summary: Individual tips extend at the diffuse front. The cord forms farther back
    as hyphae aggregate. The authors distinguish that pattern from the extension of
    an organized rhizomorph tip.
  snapshot_sha256: 38067e2170556657078bf49236186d73a0507b8e90220f9ee438aa394880b8e7
- evidence_id: dowson
  kind: primary_source
  reference: DOI:10.1099/00221287-132-1-203
  locator: Dowson et al. (1986), abstract and Introduction p. 203, Methods and Results
    p. 204, Figures 1d–f and 3a–f. Record evidence[1] and canonical_examples[0].
  accessed_at: '2026-12-26T07:33:33Z'
  support: supports
  summary: The underside images show a radial network in Phanerochaete velutina and
    a curved connection to a second resource. The authors describe thickening after
    contact. The four-centimetre scale bars put the images in context. Individual
    contacts between hyphae cannot be resolved.
  snapshot_sha256: 3b3fb0b1368d4422c2c02e36bc6ce730b9f1d1cbad6920161ee61c6e50b928b7
- evidence_id: woodmed
  kind: primary_source
  reference: DOI:10.1016/j.mycres.2006.05.013
  locator: Wood et al. (2006), PMID 16891104, abstract in Europe PMC, comparison at
    day 99. Record evidence[2].
  accessed_at: '2026-12-26T07:33:34Z'
  support: supports
  summary: The authors observed distinct cords after much of the diffuse growth and
    many thinner cords had regressed. Thick connections and the area occupied by hyphae
    can change for different reasons.
  snapshot_sha256: e96becb287503c334e8c237f4df3290f5d43edb49d745072ea7af398bb890acc
- evidence_id: cordmatrix
  kind: primary_source
  reference: DOI:10.1017/S0953756297005893
  locator: Umar and van Griensven (1998), publisher abstract, transition from loose
    vegetative hyphae to minute cord tissues.
  accessed_at: '2026-12-26T07:33:35Z'
  support: partial
  summary: In Agaricus bisporus the authors attribute cohesion to a semifluid extracellular
    matrix and link the first matrix to cell death and minute cord formation. They
    distinguish this stage from subsequent secretion by differentiated cells. The
    abstract does not locate the first bundles relative to the advancing front.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: cordabh
  kind: primary_source
  reference: DOI:10.1099/00221287-144-8-2345
  locator: ABH3 study, PubMed abstract, strain U1 and the SC3 substitution experiment.
  accessed_at: '2026-12-26T07:33:36Z'
  support: context_only
  summary: The researchers found ABH3 in an Agaricus strand fraction. They tested
    restoration of aerial hypha formation in a Schizophyllum commune mutant. The experiment
    addressed a different developmental outcome in another fungus.
  snapshot_sha256: 7075cba94e89d784d17b528e766be3e7028d20873449acc96a57a9546729e18f
- evidence_id: cordarea
  kind: primary_source
  reference: DOI:10.1016/j.funbio.2026.101799
  locator: Van Iersel et al. (2026), PubMed abstract, estimates of cord abundance
    and changes during expansion of mushrooms.
  accessed_at: '2026-12-26T07:33:37Z'
  support: partial
  summary: The authors observed cords in new and previously colonized regions of the
    Agaricus network. They measured the area covered by cords and observed widening
    during mushroom growth. Their proposed role for transport demand remains an interpretation.
  snapshot_sha256: 742a59f1f5c60ff9eb96a8260b4550672b21b395f4b858af2399ca9104bacdba
assessments:
- assessment_id: definition
  area: identity
  topic: Which developmental event defines the trait?
  outcome: supported
  summary: The first aggregation of hyphae behind an advancing margin is the relevant
    event. The definition distinguishes the position of the bundle from growth of
    its individual tips. The hierarchy question stays open.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - margin
- assessment_id: imaging
  area: evidence
  topic: What can the images and measurements distinguish?
  outcome: supported
  summary: The cited Phanerochaete studies support the appearance and remodeling of
    networks. Widening can increase the area occupied by cords even if the number
    of bundles stays constant. Regression of diffuse growth can also make a connection
    more conspicuous. Neither measurement isolates initial aggregation.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - dowson
  - woodmed
  - cordarea
- assessment_id: matrix
  area: graph
  topic: Does the matrix mechanism account for this record?
  outcome: concern
  summary: The Agaricus study offers a physical explanation for cohesion during early
    tissue formation. The abstract leaves the position of that event unresolved. The
    photographs of Phanerochaete supply no observation of matrix at the sites where
    bundles first appear. Combining the two would assign the mechanism across species
    without evidence.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - margin
  - cordmatrix
  - dowson
- assessment_id: protein
  area: graph
  topic: Does ABH3 explain the first contact between hyphae?
  outcome: concern
  summary: A strand protein and a functional result for aerial emergence do not establish
    adhesion between neighboring hyphae as a cord develops. No protein node is warranted
    from that comparison.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - cordabh
  - cordmatrix
findings:
- finding_id: cord-initiation
  issue_key: fungal-mycelial-cord-formation-matrix-at-growing-margin
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The site of matrix action during initial bundling remains unresolved
  description: The sources separate two observations across fungi. The record documents
    Phanerochaete cord networks. The Agaricus abstract links matrix to cohesion in
    minute cords without showing how those cords arise relative to the growing margin.
    The evidence cannot yet connect a physical driver to the full developmental event
    in a single example.
  target_ids:
  - traitmech:000669
  field_paths:
  - definition
  - canonical_examples[0]
  - causal_graphs
  - discussions#fungal-mycelial-cord-mechanism-and-readout
  evidence_ids:
  - margin
  - dowson
  - cordmatrix
  - cordarea
  - cordabh
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-location-and-stage
  description: Check the original histology and its account of growth at the margin
    for the position and timing of early matrix deposition in a verified fungal example.
  finding_ids:
  - cord-initiation
  target_ids:
  - traitmech:000669
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the first association of separate hyphae behind an extending diffuse
    front and distinguish it from widening of existing cords.
  - For a physical graph, document the causal role of matrix in that association and
    anchor the first edge and the canonical taxon to the same primary study. A protein
    graph would require separate evidence for protein function in that event.
links:
- research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
- research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.md
limitations:
- The figure checks cover Boddy Figure 1 and Dowson Figures 1 and 3. The remaining
  four papers were assessed through their abstracts.
- The existing canonical identifier was retained without a new taxonomy lookup. No
  protein accession or function was assigned.
- The gap concerns the evidence examined here. A mechanism in another study or fungus
  remains possible.
tags:
- microbiology
- fungi
- morphology
```
