# Source-bounded nitrification and comammox graph review

- Review: 20261210T090357Z-nitrification-causal-graphs
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T08:56:57Z
- Finished UTC: 2026-12-10T09:03:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The missing nitrification graph and expanded comammox graph support two-stage oxidative flux in a bounded Nitrospira example. Protein-component identities, source evidence tiers and unresolved intermediate enzymology are explicit. No actionable unsupported graph assertion remains in the assessed scope.

## Scope And Provenance

Causal graphs, their protein examples, canonical exemplars, directly affected discussions, and the newly added primary definition evidence on nitrification. Other unchanged top-level evidence and ontology equivalence discussions are not a full-record literature re-review.

Selection: Selected the graph-free nitrification parent from the live priority queue and its existing comammox child for a coupled source-based graph improvement.
Coverage: sampled; 2 reviewed / 1130 in the declared population.
Source: git_commit at Git base a3e09d9afe0b75254f50a8512b92b353de487c0c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000187 | data/traits/metabolism/complete_ammonia_oxidation.yaml | maintained | complete ammonia oxidation |
| METPO:1005001 | data/traits/metabolism/nitrification.yaml | maintained | nitrification |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused closed-schema validation | passed | True | METPO:1005001, traitmech:000187 | Both curated records passed; nitrification was revalidated after its attachment correction. |
| Corpus graph audit | passed | True | METPO:1005001, traitmech:000187 | No new or blocking findings; 74 pre-existing baselined findings remain. This is a structural corpus check, not a corpus scientific review. |
| Corpus protein and taxon coverage | passed | True | METPO:1005001, traitmech:000187 | 172 mechanistic passes, 597 nonmechanistic dispositions, one protected legacy graph; zero unprotected gaps or errors. |
| Live selected UniProt audit | passed | True | METPO:1005001, traitmech:000187 | Selected accessions and changed uses verified live, unchanged clean report rows preserved; zero findings. This was not a fresh network recheck of every corpus protein. |
| Corpus predicate-domain audit | passed | True | METPO:1005001, traitmech:000187 | Zero findings. |
| Corpus snippet ratchet | passed | True | METPO:1005001, traitmech:000187 | No new or blocking findings; 2349 pre-existing findings remain across the corpus. |
| Full-text verification of changed graph evidence | passed | True | METPO:1005001, traitmech:000187 | All 24 evidence items on the two graphs, including protein examples, match the downloaded source XML after inline-markup joining and whitespace normalization only. Manual scope assessment is separate from string matching. |
| Append-only repository history validation | passed | True | METPO:1005001, traitmech:000187 | 1336 history records validated after the anchor correction; no invalid links or schema issues. Two append-only notes correct the scaffolder default actor name to Codex. |
| Ontology product ID-label validation | passed | True | METPO:1005001, traitmech:000187 | Passed after retry with permission to populate OAK cache: 361 canonical matches, 2 exact-synonym matches, 1 exception, 123 explicitly skipped prefixes. Initial sandbox failure retained in local logs. |
| Canonical writer round-trip tests | passed | True | METPO:1005001, traitmech:000187 | Three tests passed, including byte-identical whole-corpus round-trip coverage. |
| Full repository QC | passed | True | METPO:1005001, traitmech:000187 | Completed on the committed curation and regenerated products after installing the missing declared dev dependencies. Baselines remain unchanged. |

## Scientific And Domain Assessments

### Stage-level nitrification mechanism and representative taxon

graph: supported. Targets: METPO:1005001.

nitrification_coupled_oxidation has distinct ammonia input, ammonia oxidation, nitrite intermediate, aerobic nitrite oxidation and nitrate output. Part-of edges assemble the route; the route confers the trait. AMO/NXR contributions are explicitly bounded to a source-supported Nitrospira branch, without imposing single-organism execution or this enzyme complement on all nitrifiers.

### Single-organism route and enzyme assignment limits

graph: supported. Targets: traitmech:000187.

complete_ammonia_oxidation_comammox_sketch now separates both oxidation stages instead of attaching nitrate directly to an undifferentiated stage label. The HAO-to-ammonia_oxidation contribution is explicitly inferred from homology and expression. No direct HAO-to-nitrite reaction or specific NO oxidase is asserted.

### Component versus complex identity and exact ontology semantics

grounding: supported. Targets: METPO:1005001, traitmech:000187.

AmoA and NxrA accessions denote components of the represented systems; HAO is an organism-paired homolog. All three use taxon 1715989, proteome UP000066284 and current entry/sequence versions. GO terms ground stage or AMO-function nodes; broad InterPro subunit/domain matches do not masquerade as exact whole-complex identities.

### Evidence hierarchy and scientific coverage

scope: supported. Targets: METPO:1005001, traitmech:000187.

Pure-culture physiological measurements support the exemplar. Genome/proteome assignments support qualified enzyme contributions, not universal necessity or purified-protein products. PROPOSED status retains the human sign-off boundary. No paid provider output was used as primary evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/nature16461; Discovery of comammox; Full nitrification by Ca. N. inopinata; Figure 2 and Extended Data Figure 7 descriptions. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5152751/fullTextXML | supports | Primary text checked for exact graph claims and evidence-tier limits; see the curation note and edge-specific notes. |
| source-2 | doi:10.1038/nature23679; Abstract; main-text ammonia and nitrite kinetic measurements; cultivation and microrespirometry methods. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5600814/fullTextXML | supports | Primary text checked for exact graph claims and evidence-tier limits; see the curation note and edge-specific notes. |
| source-3 | doi:10.1038/s41467-019-09790-x; Genomic potential for NO metabolism; NO scavenger/PTIO experiments and caveats; Figure 3 caption. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6478695/fullTextXML | supports | Primary text checked for exact graph claims and evidence-tier limits; see the curation note and edge-specific notes. |
| source-4 | source:uniprot:A0A0S4KUL9-json; https://rest.uniprot.org/uniprotkb/A0A0S4KUL9.json | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-5 | source:uniprot:A0A0S4KRS1-json; https://rest.uniprot.org/uniprotkb/A0A0S4KRS1.json | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-6 | source:uniprot:A0A0S4KTM8-json; https://rest.uniprot.org/uniprotkb/A0A0S4KTM8.json | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-7 | source:quickgo:nitrification-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0019329,GO%3A0019332,GO%3A0018597 | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-8 | source:interpro:IPR003393-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003393/ | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-9 | source:ols4:CHEBI-16134-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-10 | source:ols4:CHEBI-16301-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |
| source-11 | source:ols4:CHEBI-17632-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Live identity, version, taxon or ontology-label metadata; not independent experimental evidence for enzyme function. |

## Limits And Additional Notes

- Self-review only; no human scientific sign-off or independent reviewer.
- The HAO product and NO-to-nitrite enzyme in the representative comammox branch remain unresolved in the inspected sources. Aggregate ammonia oxidation is supported without inventing individual catalytic steps.
- Raw culture and proteomics data and figure images were not independently reanalyzed. Full-text results, methods and captions were inspected.
- Only two graph scopes were scientifically reviewed; this observation does not establish corpus-wide completion or validate all existing NONMECHANISTIC dispositions.
- All selected source files were durably registered with the literature CLI but returned exit 2; Drive publication is pending, not verified.
- Abstract-only snippet verification returned NOT_IN_ABSTRACT for all 14 checked nitrification snippets; that is inconclusive for full-text quotations. The 24 graph evidence items were instead checked directly against source XML.
- Historical discussion resolution notes retain their original provenance and may describe the superseded sketch; the current graph and newer scoped discussion record the revised state.
- The Cycle 11 corpus review includes deferred cohort findings for missing graphs, canonical examples and upstream identifiers. This two-target observation documents local progress and does not close those cohort-wide findings or claim upstream identifier resolution.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T090357Z-nitrification-causal-graphs
kind: batch
repository: culturebotai/TraitMech
title: Source-bounded nitrification and comammox graph review
started_at: '2026-12-10T08:56:57Z'
finished_at: '2026-12-10T09:03:57Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent authored and reviewed these changes; no independent
    or human scientific sign-off is implied.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The missing nitrification graph and expanded comammox graph support two-stage
  oxidative flux in a bounded Nitrospira example. Protein-component identities, source
  evidence tiers and unresolved intermediate enzymology are explicit. No actionable
  unsupported graph assertion remains in the assessed scope.
source:
  git_revision: a3e09d9afe0b75254f50a8512b92b353de487c0c
  state: git_commit
  inputs:
  - path: data/traits/metabolism/complete_ammonia_oxidation.yaml
    sha256: 6335c5d25517c7f245e75aa8d09b7d265148858d9f21f7ece4038696a049e12f
    role: target
  - path: data/traits/metabolism/nitrification.yaml
    sha256: 04a7dc492084592165988b17700a9e2be13934672a53cac5e48dc2f0365fc33a
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: research/nitrification-causal-curation-2026-12-10.md
    sha256: 56f74024e269cc242d71b79f5b3106abeece5376af18c371b0629d7bf3c65c45
    role: context
  - path: research/nitrification-causal-sources-2026-12-10.json
    sha256: e7d46f23755176ec8f424dc8e22643ede8cdbef45df58b16cc70656710292429
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: Causal graphs, their protein examples, canonical exemplars, directly
    affected discussions, and the newly added primary definition evidence on nitrification.
    Other unchanged top-level evidence and ontology equivalence discussions are not
    a full-record literature re-review.
  selection: Selected the graph-free nitrification parent from the live priority queue
    and its existing comammox child for a coupled source-based graph improvement.
  coverage: sampled
  population_size: 1130
  reviewed_target_ids:
  - METPO:1005001
  - traitmech:000187
  sampling_method: Purposive two-record mechanism cohort, not a random or statistically
    representative sample.
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected by DO_NOT_WORK.md; not edited or scientifically assessed.
  - target: Other corpus records
    reason: Outside this bounded observation; structural checks do not confer scientific
      coverage.
targets:
- target_id: traitmech:000187
  path: data/traits/metabolism/complete_ammonia_oxidation.yaml
  label: complete ammonia oxidation
  kind: maintained
  ownership_note: Maintained curated TraitRecord; mutations use the guarded writer.
- target_id: METPO:1005001
  path: data/traits/metabolism/nitrification.yaml
  label: nitrification
  kind: maintained
  ownership_note: Maintained curated TraitRecord; mutations use the guarded writer.
checks:
- check_id: strict
  name: Focused closed-schema validation
  status: passed
  required: true
  summary: Both curated records passed; nitrification was revalidated after its attachment
    correction.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just validate-strict data/traits/metabolism/nitrification.yaml data/traits/metabolism/complete_ammonia_oxidation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: Corpus graph audit
  status: passed
  required: true
  summary: No new or blocking findings; 74 pre-existing baselined findings remain.
    This is a structural corpus check, not a corpus scientific review.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-coverage
  name: Corpus protein and taxon coverage
  status: passed
  required: true
  summary: 172 mechanistic passes, 597 nonmechanistic dispositions, one protected
    legacy graph; zero unprotected gaps or errors.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: proteins
  name: Live selected UniProt audit
  status: passed
  required: true
  summary: Selected accessions and changed uses verified live, unchanged clean report
    rows preserved; zero findings. This was not a fresh network recheck of every corpus
    protein.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just audit-uniprot --merge-existing --accession A0A0S4KUL9,A0A0S4KRS1,A0A0S4KTM8
  exit_code: 0
  expected_exit_code: 0
- check_id: predicates
  name: Corpus predicate-domain audit
  status: passed
  required: true
  summary: Zero findings.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: Corpus snippet ratchet
  status: passed
  required: true
  summary: No new or blocking findings; 2349 pre-existing findings remain across the
    corpus.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source-text
  name: Full-text verification of changed graph evidence
  status: passed
  required: true
  summary: All 24 evidence items on the two graphs, including protein examples, match
    the downloaded source XML after inline-markup joining and whitespace normalization
    only. Manual scope assessment is separate from string matching.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: uv run python .temp/causal-20261210/verify_current_sources.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: Append-only repository history validation
  status: passed
  required: true
  summary: 1336 history records validated after the anchor correction; no invalid
    links or schema issues. Two append-only notes correct the scaffolder default actor
    name to Codex.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: Ontology product ID-label validation
  status: passed
  required: true
  summary: 'Passed after retry with permission to populate OAK cache: 361 canonical
    matches, 2 exact-synonym matches, 1 exception, 123 explicitly skipped prefixes.
    Initial sandbox failure retained in local logs.'
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: roundtrip
  name: Canonical writer round-trip tests
  status: passed
  required: true
  summary: Three tests passed, including byte-identical whole-corpus round-trip coverage.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: uv run pytest -q tests/test_write_validated_round_trip.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Completed on the committed curation and regenerated products after installing
    the missing declared dev dependencies. Baselines remain unchanged.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/nature16461
  locator: Discovery of comammox; Full nitrification by Ca. N. inopinata; Figure 2
    and Extended Data Figure 7 descriptions. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5152751/fullTextXML
  accessed_at: '2026-12-10T08:30:05.350968Z'
  support: supports
  summary: Primary text checked for exact graph claims and evidence-tier limits; see
    the curation note and edge-specific notes.
  snapshot_sha256: 6c6a1f95f7f3a6c2359d93900fd83c5c19f2aa36b6e2f67756b11d1d07e7ada9
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/nature23679
  locator: Abstract; main-text ammonia and nitrite kinetic measurements; cultivation
    and microrespirometry methods. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5600814/fullTextXML
  accessed_at: '2026-12-10T08:29:46.673076Z'
  support: supports
  summary: Primary text checked for exact graph claims and evidence-tier limits; see
    the curation note and edge-specific notes.
  snapshot_sha256: d14db5cdfcaa2afdda00eff28b3d0867ca0588a06e48cb7cd34311790278df0f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s41467-019-09790-x
  locator: Genomic potential for NO metabolism; NO scavenger/PTIO experiments and
    caveats; Figure 3 caption. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6478695/fullTextXML
  accessed_at: '2026-12-10T08:30:33.710930Z'
  support: supports
  summary: Primary text checked for exact graph claims and evidence-tier limits; see
    the curation note and edge-specific notes.
  snapshot_sha256: 0cdc15e5af63f89784b9a7b5519a1bc309b85c051887a28967089a010fd4d5c6
- evidence_id: source-4
  kind: database
  reference: source:uniprot:A0A0S4KUL9-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0S4KUL9.json
  accessed_at: '2026-12-10T08:28:29.673836Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: c618f7a4aa141dc3024cf761638171675b5deb9bd19ccca058d85c988adb6d3f
- evidence_id: source-5
  kind: database
  reference: source:uniprot:A0A0S4KRS1-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0S4KRS1.json
  accessed_at: '2026-12-10T08:29:21.023946Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: fd9175e868fca58423a80158e7df37f6fdd283ce8d92d03c800f429b7c3a3504
- evidence_id: source-6
  kind: database
  reference: source:uniprot:A0A0S4KTM8-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0S4KTM8.json
  accessed_at: '2026-12-10T08:29:21.928951Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: eb8bea01c97ae0b5fcf2c83a13e7ab0f0348406877896f694f8322dd99668a39
- evidence_id: source-7
  kind: database
  reference: source:quickgo:nitrification-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0019329,GO%3A0019332,GO%3A0018597
  accessed_at: '2026-12-10T08:30:45.010066Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: 2411e1950abf2393314dfa9a43d51abe915eb61d179226fe35be754c97d53089
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR003393-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003393/
  accessed_at: '2026-12-10T08:30:34.567435Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: 3b02f2f112380ffcce15dc3a116ba271a1b281dd2d0749ce02585f15e8bdc114
- evidence_id: source-9
  kind: database
  reference: source:ols4:CHEBI-16134-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:25.230781Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: 2a96f7afc6d6748fee981e38ceb216fccfe59646c353cb4bf60267b97c630fa6
- evidence_id: source-10
  kind: database
  reference: source:ols4:CHEBI-16301-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:24.219056Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: 3cc7ffe6a1ff81afc8976e6f306cf49f6cf9a01d5577242a6465d8f35bd9b320
- evidence_id: source-11
  kind: database
  reference: source:ols4:CHEBI-17632-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:25.995291Z'
  support: context_only
  summary: Live identity, version, taxon or ontology-label metadata; not independent
    experimental evidence for enzyme function.
  snapshot_sha256: c95e89368f43bacc14a4b3d503bba7e0f0aa2d6a5cbbf12852f015a310bf7ca3
assessments:
- assessment_id: nitrification-graph
  area: graph
  topic: Stage-level nitrification mechanism and representative taxon
  outcome: supported
  summary: nitrification_coupled_oxidation has distinct ammonia input, ammonia oxidation,
    nitrite intermediate, aerobic nitrite oxidation and nitrate output. Part-of edges
    assemble the route; the route confers the trait. AMO/NXR contributions are explicitly
    bounded to a source-supported Nitrospira branch, without imposing single-organism
    execution or this enzyme complement on all nitrifiers.
  target_ids:
  - METPO:1005001
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: comammox-graph
  area: graph
  topic: Single-organism route and enzyme assignment limits
  outcome: supported
  summary: complete_ammonia_oxidation_comammox_sketch now separates both oxidation
    stages instead of attaching nitrate directly to an undifferentiated stage label.
    The HAO-to-ammonia_oxidation contribution is explicitly inferred from homology
    and expression. No direct HAO-to-nitrite reaction or specific NO oxidase is asserted.
  target_ids:
  - traitmech:000187
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: protein-identities
  area: grounding
  topic: Component versus complex identity and exact ontology semantics
  outcome: supported
  summary: AmoA and NxrA accessions denote components of the represented systems;
    HAO is an organism-paired homolog. All three use taxon 1715989, proteome UP000066284
    and current entry/sequence versions. GO terms ground stage or AMO-function nodes;
    broad InterPro subunit/domain matches do not masquerade as exact whole-complex
    identities.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
- assessment_id: scope-and-provenance
  area: scope
  topic: Evidence hierarchy and scientific coverage
  outcome: supported
  summary: Pure-culture physiological measurements support the exemplar. Genome/proteome
    assignments support qualified enzyme contributions, not universal necessity or
    purified-protein products. PROPOSED status retains the human sign-off boundary.
    No paid provider output was used as primary evidence.
  target_ids:
  - METPO:1005001
  - traitmech:000187
  evidence_ids:
  - source-1
  - source-2
  - source-3
findings: []
actions: []
limitations:
- Self-review only; no human scientific sign-off or independent reviewer.
- The HAO product and NO-to-nitrite enzyme in the representative comammox branch remain
  unresolved in the inspected sources. Aggregate ammonia oxidation is supported without
  inventing individual catalytic steps.
- Raw culture and proteomics data and figure images were not independently reanalyzed.
  Full-text results, methods and captions were inspected.
- Only two graph scopes were scientifically reviewed; this observation does not establish
  corpus-wide completion or validate all existing NONMECHANISTIC dispositions.
- All selected source files were durably registered with the literature CLI but returned
  exit 2; Drive publication is pending, not verified.
- Abstract-only snippet verification returned NOT_IN_ABSTRACT for all 14 checked nitrification
  snippets; that is inconclusive for full-text quotations. The 24 graph evidence items
  were instead checked directly against source XML.
- Historical discussion resolution notes retain their original provenance and may
  describe the superseded sketch; the current graph and newer scoped discussion record
  the revised state.
- The Cycle 11 corpus review includes deferred cohort findings for missing graphs,
  canonical examples and upstream identifiers. This two-target observation documents
  local progress and does not close those cohort-wide findings or claim upstream identifier
  resolution.
links:
- research/nitrification-causal-curation-2026-12-10.md
- research/nitrification-causal-sources-2026-12-10.json
- reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
tags:
- microbiology
- nitrification
- comammox
- causal-graphs
```
