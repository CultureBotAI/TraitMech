# Follow-up batch review of canonical_examples added to NARP and anti-Gabija EVADES traits

- Review: 20261210T120332Z-evades-canonical-examples-update
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-10T11:58:32Z
- Finished UTC: 2026-12-10T12:03:32Z
- Reviewer: antigravity (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Linked follow-up review verifying canonical_examples and discussion updates on nad_reconstitution_anti_defense_system (traitmech:000748) and anti_gabija_system (traitmech:000757) at commit a8eeda82f5277e5950284fbfb02f88ed4d0d4b71. Added NCBI-resolved phage taxa from GenBank accessions MZ501086.1 (Escherichia phage JohannRWettstein, NCBITaxon:2852035), NC_005083.2 (Vibrio phage KVP40, NCBITaxon:75320), and KY030782.1 (Bacillus phage phi3T, NCBITaxon:10736, confirmed in PMC10781630). All 833 corpus canonical examples resolve via --ncbi-api with 0 errors and 0 new warnings, and tests/test_backfill_canonical_examples_444.py passes 9/9.

## Scope And Provenance

Follow-up review of the two EVADES traits modified in commit a8eeda82f5277e5950284fbfb02f88ed4d0d4b71.

Selection: Both EVADES records updated to add verified canonical_examples and clear the #444 live queue.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base a8eeda82f5277e5950284fbfb02f88ed4d0d4b71.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000748 | data/traits/genomics/nad_reconstitution_anti_defense_system.yaml | maintained | NAD+ reconstitution anti-defense system |
| traitmech:000757 | data/traits/genomics/anti_gabija_system.yaml | maintained | anti-Gabija system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Canonical example NCBITaxon resolution against NCBI API after adding NARP and anti-Gabija phage exemplars | passed | True | traitmech:000748, traitmech:000757 | 833/833 canonical examples resolved against NCBITaxon (0 errors, 0 new warnings). |
| Canonical-example #444 live queue, writer, README, and QC dashboard tests | passed | True | traitmech:000748, traitmech:000757 | 17/17 tests passed, including test_the_four_reviewed_evidence_gaps_leave_the_live_queue and test_migration_is_idempotent_after_application. |

## Scientific And Domain Assessments

### Direct GenBank/literature verification of canonical phage taxa for traitmech:000748 and traitmech:000757

evidence: supported. Targets: traitmech:000748, traitmech:000757.

Both records now carry GenBank- and literature-backed NCBITaxon canonical examples resolving cleanly via --ncbi-api and clearing test_backfill_canonical_examples_444 with 0 remaining queue items.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ev-ncbi-nuccore-taxa | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi; GenBank accessions KY030782.1 (TaxId 10736), MZ501086.1 (TaxId 2852035), NC_005083.2 (TaxId 75320) | supports | NCBI NuCore and Taxonomy E-utilities directly resolved EVADES source accessions to Bacillus phage phi3T (NCBITaxon:10736), Escherichia phage JohannRWettstein (NCBITaxon:2852035), and Vibrio phage KVP40 (NCBITaxon:75320). |
| ev-pmc10781630 | DOI:10.1038/s41586-023-06855-2; PMC10781630 full text (Antine et al. 2024) | supports | Antine et al. full text directly identifies Bacillus phage Phi3T as the source of the Gad1 anti-Gabija protein. |

## Limits And Additional Notes

- Both records remain mapping_status: PROPOSED with NONMECHANISTIC causal graphs pending human review, UniProt protein_examples curation, and upstream METPO acceptance.
- All other 30 EVADES traits were unchanged since 20261210T094953Z-evades-traits.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T120332Z-evades-canonical-examples-update
kind: batch
repository: CultureBotAI/TraitMech
title: Follow-up batch review of canonical_examples added to NARP and anti-Gabija
  EVADES traits
started_at: '2026-12-10T11:58:32Z'
finished_at: '2026-12-10T12:03:32Z'
reviewer:
  identity: antigravity
  kind: agent
  model: gemini-4-neon
  independence: self_review
  independence_basis: Repository-local follow-up self-review verifying the two EVADES
    traits updated at commit a8eeda82f5277e5950284fbfb02f88ed4d0d4b71 after full local
    pytest surfaced test_backfill_canonical_examples_444 queue failures; separate
    from independent PR review.
skill: .claude/skills/add-trait/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Linked follow-up review verifying canonical_examples and discussion updates
  on nad_reconstitution_anti_defense_system (traitmech:000748) and anti_gabija_system
  (traitmech:000757) at commit a8eeda82f5277e5950284fbfb02f88ed4d0d4b71. Added NCBI-resolved
  phage taxa from GenBank accessions MZ501086.1 (Escherichia phage JohannRWettstein,
  NCBITaxon:2852035), NC_005083.2 (Vibrio phage KVP40, NCBITaxon:75320), and KY030782.1
  (Bacillus phage phi3T, NCBITaxon:10736, confirmed in PMC10781630). All 833 corpus
  canonical examples resolve via --ncbi-api with 0 errors and 0 new warnings, and
  tests/test_backfill_canonical_examples_444.py passes 9/9.
source:
  git_revision: a8eeda82f5277e5950284fbfb02f88ed4d0d4b71
  state: git_commit
  inputs:
  - path: data/traits/genomics/anti_gabija_system.yaml
    sha256: 65058fba21bf89bd73c1b3366b13a17e4b5a6a46819376e73a9edfbef723987f
    role: target
  - path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
    sha256: b96ff6840db103f02e88e6ab7e33cb9af4ea0903d269b4593f09b0abacf665fa
    role: target
  - path: history/infrastructure/add_evades_traits/2026-12-10T120252Z-antigravity-195442.yaml
    sha256: 088fbf2662e95cee96952ba48fa27e79fd20cbeeb0c7cf83395f3fb0b4fcb16e
    role: context
  - path: reviews/structured/20261210T094953Z-evades-traits/review.yaml
    sha256: 83be19876ba5a7cafa063f40ffdaacf79f4c43154ca4b41da1e00ba541c08ed5
    role: context
  - path: scripts/add_evades_traits.py
    sha256: f06183f3af2c5203689dec23914f999fc663e44d4c8e34d636f5ad59cb2cbcef
    role: context
  - path: tests/test_add_evades_traits.py
    sha256: 4196a7b36d277f8260426b94e7fb90f3429699719fa89d2d3ef0eed1e61e396c
    role: context
scope:
  description: Follow-up review of the two EVADES traits modified in commit a8eeda82f5277e5950284fbfb02f88ed4d0d4b71.
  selection: 'Both EVADES records updated to add verified canonical_examples and clear
    the #444 live queue.'
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - traitmech:000748
  - traitmech:000757
targets:
- target_id: traitmech:000748
  path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
  label: NAD+ reconstitution anti-defense system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000757
  path: data/traits/genomics/anti_gabija_system.yaml
  label: anti-Gabija system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_gabija_system.yaml
    role: maintained TraitRecord YAML
checks:
- check_id: canonical-examples-ncbi-followup
  name: Canonical example NCBITaxon resolution against NCBI API after adding NARP
    and anti-Gabija phage exemplars
  command: uv run python scripts/audit_canonical_examples.py --ncbi-api
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000748
  - traitmech:000757
  evidence_ids:
  - ev-ncbi-nuccore-taxa
  summary: 833/833 canonical examples resolved against NCBITaxon (0 errors, 0 new
    warnings).
- check_id: pytest-backfill-444
  name: 'Canonical-example #444 live queue, writer, README, and QC dashboard tests'
  command: uv run pytest tests/test_backfill_canonical_examples_444.py tests/test_add_evades_traits.py
    tests/test_readme_artifacts.py tests/test_qc_dashboard_artifacts.py -v
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000748
  - traitmech:000757
  evidence_ids:
  - ev-ncbi-nuccore-taxa
  - ev-pmc10781630
  summary: 17/17 tests passed, including test_the_four_reviewed_evidence_gaps_leave_the_live_queue
    and test_migration_is_idempotent_after_application.
evidence:
- evidence_id: ev-ncbi-nuccore-taxa
  kind: validation
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi
  locator: GenBank accessions KY030782.1 (TaxId 10736), MZ501086.1 (TaxId 2852035),
    NC_005083.2 (TaxId 75320)
  accessed_at: '2026-12-10T12:03:32Z'
  support: supports
  summary: NCBI NuCore and Taxonomy E-utilities directly resolved EVADES source accessions
    to Bacillus phage phi3T (NCBITaxon:10736), Escherichia phage JohannRWettstein
    (NCBITaxon:2852035), and Vibrio phage KVP40 (NCBITaxon:75320).
- evidence_id: ev-pmc10781630
  kind: primary_source
  reference: DOI:10.1038/s41586-023-06855-2
  locator: PMC10781630 full text (Antine et al. 2024)
  accessed_at: '2026-12-10T12:03:32Z'
  support: supports
  summary: Antine et al. full text directly identifies Bacillus phage Phi3T as the
    source of the Gad1 anti-Gabija protein.
  quote: Gad1 is a Bacillus phage Phi3T protein that is atypically large (35 kDa)
    compared to other characterized phage immune-evasion proteins
assessments:
- assessment_id: assess-followup-canonical-examples
  area: evidence
  topic: Direct GenBank/literature verification of canonical phage taxa for traitmech:000748
    and traitmech:000757
  outcome: supported
  summary: Both records now carry GenBank- and literature-backed NCBITaxon canonical
    examples resolving cleanly via --ncbi-api and clearing test_backfill_canonical_examples_444
    with 0 remaining queue items.
  target_ids:
  - traitmech:000748
  - traitmech:000757
  evidence_ids:
  - ev-ncbi-nuccore-taxa
  - ev-pmc10781630
findings: []
actions: []
limitations:
- 'Both records remain mapping_status: PROPOSED with NONMECHANISTIC causal graphs
  pending human review, UniProt protein_examples curation, and upstream METPO acceptance.'
- All other 30 EVADES traits were unchanged since 20261210T094953Z-evades-traits.
related_reviews:
- repository: CultureBotAI/TraitMech
  review_id: 20261210T094953Z-evades-traits
  relationship: follow_up_canonical_example_update
links:
- https://github.com/CultureBotAI/TraitMech/issues/2109
- https://github.com/CultureBotAI/TraitMech/pull/2110
tags:
- evades
- issue-2109
- canonical-examples
- follow-up
```
