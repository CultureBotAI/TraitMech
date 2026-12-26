# Which strain does the adhesive-knob example describe?

- Review: 20261226T093815Z-adhesive-knob-strain-names
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:35:57Z
- Finished UTC: 2026-12-26T09:38:15Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The older and current names in the example both identify CBS 200.50. The later paper uses YMF1.03409. The species synonym does not establish that the two strains are identical. The record remains unchanged and the causal graph stays open.

## Scope And Provenance

Verify the identity of canonical_examples[0] and determine which strain the separate study and reference proteome describe.

Selection: The archived records link an older name in the existing morphology example to a strain-level taxon and provide a second strain designation for comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b6fe33906c50c07aeb5a1569a8a421f8e3f2b19.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000679 | data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml | maintained | fungal adhesive-knob trap formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000679 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000679 | All 112 tests covering the original writer, examples, protein coverage and physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000679 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000679 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000679 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Strain names and source links | passed | True | traitmech:000679 | All 58 inputs match their Git versions. The archived species and strain entries agree. The supplement matches the copy inside the article archive byte for byte. The deposited record and supplement identify the same study strain. |

## Scientific And Domain Assessments

### Does the historic name in the example identify the recorded strain?

identity: supported. Targets: traitmech:000679.

Both names include CBS 200.50. The equivalent name in the strain entry resolves the old combination directly. The species synonym on its own would be less precise.

### Where does the second strain name come from?

evidence: supported. Targets: traitmech:000679.

The article supplies links to two records that give the same YMF designation. The supplement and deposit document the source of the study material. They represent one study.

### Which organism does the proteome describe?

grounding: supported. Targets: traitmech:000679.

The proteome identifies CBS 200.50 at strain rank. It supports the taxonomic link to the existing example. It cannot verify the morphology observation or the collection history cited for that example.

### Can the two strain designations be interchanged?

scope: concern. Targets: traitmech:000679.

Their species names agree. The checked entries do not document an alias or culture transfer linking YMF1.03409 with CBS 200.50. A species synonym cannot establish that two collection numbers identify the same material.

### Does this identity check supply a protein example?

graph: concern. Targets: traitmech:000679.

The reference proteome and a deposit from the study strain establish different kinds of identity. Neither provides an experimentally attributed UniProtKB example for a causal edge in this review. A canonical organism and a protein source can differ, provided each has evidence for its own role.

## Findings

### strain: The reference proteome and the study material have different strain designations

major / open / confirmed; issue key: adhesive-knob-strain-attribution.

The archived taxonomy supports the current name for CBS 200.50. The supplementary caption and deposit name YMF1.03409. The evidence checked here does not connect a specific protein in the reference strain to a demonstrated role in the study strain.

## Recommended Actions And Acceptance Checks

### keep-sources-distinct

Retain the source strain with each observation and keep the existing morphology citation specific to CBS 200.50.

- Require primary evidence for the role of any proposed protein in its stated source taxon.
- Use a culture identity cross-reference before treating different strain labels as equivalent. A shared species name alone is insufficient.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| taxonomy1284197 | source:ncbi:taxonomy:1284197-xml; NCBI Taxonomy 1284197, scientific name, equivalent name, rank and parent. | supports | The strain entry identifies Dactylellina haptotyla CBS 200.50. It records Monacrosporium haptotylum CBS 200.50 as an equivalent name and gives 430498 as the parent. |
| taxonomy430498 | source:ncbi:taxonomy:430498-xml; NCBI Taxonomy 430498, scientific name, synonyms and rank. | supports | The species entry links Dactylellina haptotyla and Monacrosporium haptotylum. This broader name applies to more than one strain. |
| proteomeUP000015100 | source:uniprot:proteome:UP000015100-json; UniProt proteome UP000015100, strain, taxonomy and proteome type. | context_only | The reference proteome belongs to CBS 200.50 and points to the same strain taxon as canonical_examples[0]. |
| sip12026xml | doi:10.1128/aem.02446-25; Article metadata, supplementary material SuF1 and deposit reference in the Results. | context_only | The article links to the supplementary document and identifies its sequence deposit. The strain attribution below comes from the supplement and the deposit. |
| sip1supp | doi:10.1128/aem.02446-25; Article supplement aem.02446-25-s0001.docx, Figure S1 caption, organism designation. | supports | The caption gives the full study strain designation Dactylellina haptotyla YMF1.03409. |
| px849498 | source:ncbi:nuccore:PX849498:genbank; GenBank PX849498.1, source feature, organism and strain qualifiers. | supports | The source feature agrees with the strain label in the supplementary caption. These two descriptions concern the same material. |

## Limits And Additional Notes

- Taxonomy and proteome names reflect the archived entries. No live revalidation was performed.
- The review checks strain designations and citation links. It does not establish that no other accession or culture synonym exists.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T093815Z-adhesive-knob-strain-names
kind: record
repository: CultureBotAI/TraitMech
title: Which strain does the adhesive-knob example describe?
started_at: '2026-12-26T09:35:57Z'
finished_at: '2026-12-26T09:38:15Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the existing example against archived taxonomy,
    proteome, supplement and deposit records.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The older and current names in the example both identify CBS 200.50. The
  later paper uses YMF1.03409. The species synonym does not establish that the two
  strains are identical. The record remains unchanged and the causal graph stays open.
scope:
  description: Verify the identity of canonical_examples[0] and determine which strain
    the separate study and reference proteome describe.
  selection: The archived records link an older name in the existing morphology example
    to a strain-level taxon and provide a second strain designation for comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000679
  exclusions:
  - target: Primary morphology excerpts and collection history
    reason: This review checks the name attached to the observation. It does not repeat
      the original morphology or collection assessment.
  - target: Functional and experimental claims
    reason: The article, supplement and deposit are used for attribution only.
source:
  git_revision: 0b6fe33906c50c07aeb5a1569a8a421f8e3f2b19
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
  - path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
    sha256: a022b3734670b147e5390f2253e245639ce8b1792f0ff0618a82beee082dfdbe
    role: context
  - path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    sha256: d831c127afa8763deab1e0a98c717382db6ecfac61ab98dbc9cdd735091725d5
    role: target
  - path: data/traits/morphology/fungal_nematode_trap_formation.yaml
    sha256: 78d5d0ef7799ec97128b594d26067c98bfc1779c620dcb06ad7e01b6d7dee48f
    role: context
  - path: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
    sha256: 0f1246f40b4f2057db4f8ac03608e16f8ddf61279bd33d4a870ad1cce32ed0ff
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
  - path: history/records/fungal_adhesive_knob_trap_formation/2026-10-08T113608Z-codex-0dc81e.yaml
    sha256: 07d113051be7a5d57d95c9ef6daa2e915875293f551a1ad58e44f5f0511b0be9
    role: context
  - path: history/records/fungal_adhesive_knob_trap_formation/2026-10-13T133327Z-codex-ccfd0e.yaml
    sha256: 4c55a00dd5e39eedc4c6f52e386fcec73496d1276e70af0d7186723bde816a6a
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
  - path: pages/traits/morphology/fungal_adhesive_knob_trap_formation.html
    sha256: 040e3e08d74d1de501f197957925e18ced2961fb60759f603b1d71f1d0026ace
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
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_adhesive_knob_trait.py
    sha256: c3db7e4c15b388943ee52ba5e532551a163013165a1e8c1b7cdf095cd8edc859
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
  - path: tests/test_add_adhesive_knob_trait.py
    sha256: b4030f3b8a51b91197ee20c6dea3152a4e42ce6ca834db5aceeb8c8ba455a1cd
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
  target_id: traitmech:000679
  label: fungal adhesive-knob trap formation
  ownership_note: Authorized source-backed fungal adhesive-knob mechanism curation;
    preserve morphological boundary and exact assay/strain scope.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000679
  command: just validate-strict data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 112 tests covering the original writer, examples, protein coverage
    and physical mechanism requirements passed.
  target_ids:
  - traitmech:000679
  command: uv run --offline pytest -q --tb=short tests/test_add_adhesive_knob_trait.py
    tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py tests/test_audit_canonical_examples.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus graph audit reported no new blocking findings. The selected
    record has no graph to test.
  target_ids:
  - traitmech:000679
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
  - traitmech:000679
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
  - traitmech:000679
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Strain names and source links
  status: passed
  required: true
  summary: All 58 inputs match their Git versions. The archived species and strain
    entries agree. The supplement matches the copy inside the article archive byte
    for byte. The deposited record and supplement identify the same study strain.
  target_ids:
  - traitmech:000679
  command: .venv/bin/python .temp/causal-20261210/knob-taxa-m5-v1653/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: taxonomy1284197
  kind: database
  reference: source:ncbi:taxonomy:1284197-xml
  locator: NCBI Taxonomy 1284197, scientific name, equivalent name, rank and parent.
  accessed_at: '2026-12-26T09:36:22Z'
  support: supports
  summary: The strain entry identifies Dactylellina haptotyla CBS 200.50. It records
    Monacrosporium haptotylum CBS 200.50 as an equivalent name and gives 430498 as
    the parent.
  snapshot_sha256: dcb8a1ee06083d5825c55610529316f66576f44ba7804c2947d9a7be3d9435c9
- evidence_id: taxonomy430498
  kind: database
  reference: source:ncbi:taxonomy:430498-xml
  locator: NCBI Taxonomy 430498, scientific name, synonyms and rank.
  accessed_at: '2026-12-26T09:36:24Z'
  support: supports
  summary: The species entry links Dactylellina haptotyla and Monacrosporium haptotylum.
    This broader name applies to more than one strain.
  snapshot_sha256: be17cb64e9f30f1600f74ee1e11eb8f3e6a55a210b2096498b17488caefb143b
- evidence_id: proteomeUP000015100
  kind: database
  reference: source:uniprot:proteome:UP000015100-json
  locator: UniProt proteome UP000015100, strain, taxonomy and proteome type.
  accessed_at: '2026-12-26T09:36:16Z'
  support: context_only
  summary: The reference proteome belongs to CBS 200.50 and points to the same strain
    taxon as canonical_examples[0].
  snapshot_sha256: fcad04d9376dafaca26fbfac69db103446d01a6c62f583bcf81ea9b3812ecf06
- evidence_id: sip12026xml
  kind: primary_source
  reference: doi:10.1128/aem.02446-25
  locator: Article metadata, supplementary material SuF1 and deposit reference in
    the Results.
  accessed_at: '2026-12-26T09:36:19Z'
  support: context_only
  summary: The article links to the supplementary document and identifies its sequence
    deposit. The strain attribution below comes from the supplement and the deposit.
  snapshot_sha256: 013d1f586c2f74202d0c0644bece2b537d6918644372e7eb3ae677f4a7ca2db3
- evidence_id: sip1supp
  kind: primary_source
  reference: doi:10.1128/aem.02446-25
  locator: Article supplement aem.02446-25-s0001.docx, Figure S1 caption, organism
    designation.
  accessed_at: '2026-12-26T09:36:21Z'
  support: supports
  summary: The caption gives the full study strain designation Dactylellina haptotyla
    YMF1.03409.
  snapshot_sha256: f1f143a4f0330314b8a4c8d85fa4813270de3e69b179831b6f086cf8be91c58a
- evidence_id: px849498
  kind: database
  reference: source:ncbi:nuccore:PX849498:genbank
  locator: GenBank PX849498.1, source feature, organism and strain qualifiers.
  accessed_at: '2026-12-26T09:36:18Z'
  support: supports
  summary: The source feature agrees with the strain label in the supplementary caption.
    These two descriptions concern the same material.
  snapshot_sha256: 2bdde6048a7b071a92438ef9b91c0bf2cb6afad313c6a8e7c660ef59fcf64c0b
assessments:
- assessment_id: names
  area: identity
  topic: Does the historic name in the example identify the recorded strain?
  outcome: supported
  summary: Both names include CBS 200.50. The equivalent name in the strain entry
    resolves the old combination directly. The species synonym on its own would be
    less precise.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - taxonomy1284197
  - taxonomy430498
- assessment_id: provenance
  area: evidence
  topic: Where does the second strain name come from?
  outcome: supported
  summary: The article supplies links to two records that give the same YMF designation.
    The supplement and deposit document the source of the study material. They represent
    one study.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - sip12026xml
  - sip1supp
  - px849498
- assessment_id: example
  area: grounding
  topic: Which organism does the proteome describe?
  outcome: supported
  summary: The proteome identifies CBS 200.50 at strain rank. It supports the taxonomic
    link to the existing example. It cannot verify the morphology observation or the
    collection history cited for that example.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - taxonomy1284197
  - proteomeUP000015100
- assessment_id: scope
  area: scope
  topic: Can the two strain designations be interchanged?
  outcome: concern
  summary: Their species names agree. The checked entries do not document an alias
    or culture transfer linking YMF1.03409 with CBS 200.50. A species synonym cannot
    establish that two collection numbers identify the same material.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - taxonomy430498
  - taxonomy1284197
  - sip1supp
  - px849498
- assessment_id: role
  area: graph
  topic: Does this identity check supply a protein example?
  outcome: concern
  summary: The reference proteome and a deposit from the study strain establish different
    kinds of identity. Neither provides an experimentally attributed UniProtKB example
    for a causal edge in this review. A canonical organism and a protein source can
    differ, provided each has evidence for its own role.
  target_ids:
  - traitmech:000679
  evidence_ids:
  - proteomeUP000015100
  - sip1supp
  - px849498
findings:
- finding_id: strain
  issue_key: adhesive-knob-strain-attribution
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The reference proteome and the study material have different strain designations
  description: The archived taxonomy supports the current name for CBS 200.50. The
    supplementary caption and deposit name YMF1.03409. The evidence checked here does
    not connect a specific protein in the reference strain to a demonstrated role
    in the study strain.
  target_ids:
  - traitmech:000679
  field_paths:
  - causal_graphs
  - discussions#adhesive-knob-mechanism
  evidence_ids:
  - proteomeUP000015100
  - px849498
  - sip12026xml
  - sip1supp
  - taxonomy1284197
  - taxonomy430498
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    role: authoritative trait record
actions:
- action_id: keep-sources-distinct
  description: Retain the source strain with each observation and keep the existing
    morphology citation specific to CBS 200.50.
  finding_ids:
  - strain
  target_ids:
  - traitmech:000679
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Require primary evidence for the role of any proposed protein in its stated source
    taxon.
  - Use a culture identity cross-reference before treating different strain labels
    as equivalent. A shared species name alone is insufficient.
links:
- docs/GROUNDING_POLICY.md
limitations:
- Taxonomy and proteome names reflect the archived entries. No live revalidation was
  performed.
- The review checks strain designations and citation links. It does not establish
  that no other accession or culture synonym exists.
tags:
- microbiology
- fungi
- taxonomy
```
