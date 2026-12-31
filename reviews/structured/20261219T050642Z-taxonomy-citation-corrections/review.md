# Taxonomy citations for budding yeast and the pressure-tolerant strain G18

- Review: 20261219T050642Z-taxonomy-citation-corrections
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T03:52:13Z
- Finished UTC: 2026-12-19T05:06:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

Two reviews cited the first entry in a taxonomy file containing several organisms. The original files contain the relevant taxa, and the trait records already identify them correctly. This correction supplies the matching locators and summaries. The earlier reviews remain unchanged.

## Scope And Provenance

Two database citations in retained reviews.

Selection: Each cited taxon differed from the subject of the linked assessment. The target identifier names the trait reviewed.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base c5d66c8022dc721c4d01e7e2db402fb654f3045f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000672 | reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml # evidence.source-11 | source | dumbbell shaped |
| traitmech:000003 | reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml # evidence.source-6 | source | piezotolerant |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Check both taxonomy responses and the committed citations | passed | True | METPO:1000672, traitmech:000003 | Matched the stored XML by digest, verified names and ranks in the relevant entries and compared both source manifests and reviews with their original Git revisions. |

## Scientific And Domain Assessments

### Budding yeast and its reference strain

provenance: supported. Targets: METPO:1000672.

The review discusses a budding yeast phenotype and two proteins from strain S288C. Its source-11 citation points to bacterial taxa 1063 and 272943. The relevant entries in the same file are 4932 for the species and 559292 for the protein reference strain.

### The pressure tolerance of strain G18

provenance: supported. Targets: traitmech:000003.

The assessment of sampling depth concerns G18. Its source-6 citation gives the entry for Colwellia sp. MTCD1, taxon 1513592. The entry that associates G18 with Leeuwenhoekiella nanhaiensis is 1655491. This establishes the name only. Growth observations support the pressure comparison.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| yeast-citation | reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml; Evidence entry source-11 | supports | The previous locator identified 1063 and 272943 in a response containing several taxon records. |
| yeast-taxa | source:ncbi:taxonomy-cereibacter-budding-yeast-xml; NCBI Taxonomy XML, TaxId 4932 and 559292 | supports | NCBI assigns Saccharomyces cerevisiae to species 4932. The S288C reference strain is taxon 559292 under that species. |
| pressure-citation | reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml; Evidence entry source-6 | supports | The previous locator identified 1513592 in a response containing several taxon records. |
| pressure-taxa | source:ncbi:taxonomy-colwellia-leeuwenhoekiella-xml; NCBI Taxonomy XML, TaxId 1655491 | supports | NCBI lists Leeuwenhoekiella sp. G18 under Leeuwenhoekiella nanhaiensis, species 1655491. |

## Limits And Additional Notes

- This correction concerns the taxonomy citations only. It does not repeat the scientific reviews or infer a phenotype from a taxon name.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T050642Z-taxonomy-citation-corrections
kind: batch
repository: culturebotai/TraitMech
title: Taxonomy citations for budding yeast and the pressure-tolerant strain G18
started_at: '2026-12-19T03:52:13Z'
finished_at: '2026-12-19T05:06:42Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked two citations from my earlier reviews against the
    original NCBI records.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: Two reviews cited the first entry in a taxonomy file containing several organisms.
  The original files contain the relevant taxa, and the trait records already identify
  them correctly. This correction supplies the matching locators and summaries. The
  earlier reviews remain unchanged.
source:
  git_revision: c5d66c8022dc721c4d01e7e2db402fb654f3045f
  state: git_commit
  inputs:
  - path: data/traits/environment/piezotolerant.yaml
    sha256: aac699ada5292a651a854e420acfd56ea00b775b1ce9288500d2b14c3498bf83
    role: context
  - path: data/traits/morphology/dumbbell_shaped.yaml
    sha256: 8d385ed30fa09e4863d6a9522844fe486fff5b9a3883f8fa87be0c04fb4f6a31
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: research/dumbbell_shaped-causal-sources-2026-12-18.json
    sha256: c41cd9f0162073fffd75d01097f3422450d35d20badc4fa005773879d69b65e3
    role: context
  - path: research/piezotolerant-causal-sources-2026-12-19.json
    sha256: 0b4f3dae9b9308f21dbe798e8b5d3c8ce57811a15760a5f953345f35b3319c37
    role: context
  - path: reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
    sha256: 5d10c4b0ed7fd79d796519f518c7941139e1dc297c9038c5ab26a32f1aabd7f9
    role: target
  - path: reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
    sha256: babc35e3f50316407c7f53dca6ef7687d11b31a16dd1183a238a7ca595dbedad
    role: target
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
targets:
- kind: source
  path: reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
  target_id: METPO:1000672
  label: dumbbell shaped
  selector: evidence.source-11
  ownership_note: This review owns the citation locator and source summary for the
    named trait.
- kind: source
  path: reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
  target_id: traitmech:000003
  label: piezotolerant
  selector: evidence.source-6
  ownership_note: This review owns the citation locator and source summary for the
    named trait.
scope:
  description: Two database citations in retained reviews.
  selection: Each cited taxon differed from the subject of the linked assessment.
    The target identifier names the trait reviewed.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - METPO:1000672
  - traitmech:000003
checks:
- check_id: taxon-rows
  name: Check both taxonomy responses and the committed citations
  status: passed
  required: true
  summary: Matched the stored XML by digest, verified names and ranks in the relevant
    entries and compared both source manifests and reviews with their original Git
    revisions.
  target_ids:
  - METPO:1000672
  - traitmech:000003
  command: uv run --offline python .temp/causal-20261210/check_taxon_locators_v193.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: yeast-citation
  kind: prior_review
  reference: reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
  locator: Evidence entry source-11
  accessed_at: '2026-12-19T03:52:14Z'
  support: supports
  summary: The previous locator identified 1063 and 272943 in a response containing
    several taxon records.
  snapshot_sha256: 5d10c4b0ed7fd79d796519f518c7941139e1dc297c9038c5ab26a32f1aabd7f9
- evidence_id: yeast-taxa
  kind: database
  reference: source:ncbi:taxonomy-cereibacter-budding-yeast-xml
  locator: NCBI Taxonomy XML, TaxId 4932 and 559292
  accessed_at: '2026-12-19T03:52:14Z'
  support: supports
  summary: NCBI assigns Saccharomyces cerevisiae to species 4932. The S288C reference
    strain is taxon 559292 under that species.
  snapshot_sha256: 982210a54136a1783cbe4f8958ed98282ef59a2ee6fc7e0fc95da6a870561861
- evidence_id: pressure-citation
  kind: prior_review
  reference: reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
  locator: Evidence entry source-6
  accessed_at: '2026-12-19T03:52:15Z'
  support: supports
  summary: The previous locator identified 1513592 in a response containing several
    taxon records.
  snapshot_sha256: babc35e3f50316407c7f53dca6ef7687d11b31a16dd1183a238a7ca595dbedad
- evidence_id: pressure-taxa
  kind: database
  reference: source:ncbi:taxonomy-colwellia-leeuwenhoekiella-xml
  locator: NCBI Taxonomy XML, TaxId 1655491
  accessed_at: '2026-12-19T03:52:15Z'
  support: supports
  summary: NCBI lists Leeuwenhoekiella sp. G18 under Leeuwenhoekiella nanhaiensis,
    species 1655491.
  snapshot_sha256: 2d49c2af51051ef1071fd541b4f703b12cf6837dace43e57520ed081e8bb4f11
assessments:
- assessment_id: yeast-location
  area: provenance
  topic: Budding yeast and its reference strain
  outcome: supported
  summary: The review discusses a budding yeast phenotype and two proteins from strain
    S288C. Its source-11 citation points to bacterial taxa 1063 and 272943. The relevant
    entries in the same file are 4932 for the species and 559292 for the protein reference
    strain.
  target_ids:
  - METPO:1000672
  evidence_ids:
  - yeast-citation
  - yeast-taxa
- assessment_id: pressure-location
  area: provenance
  topic: The pressure tolerance of strain G18
  outcome: supported
  summary: The assessment of sampling depth concerns G18. Its source-6 citation gives
    the entry for Colwellia sp. MTCD1, taxon 1513592. The entry that associates G18
    with Leeuwenhoekiella nanhaiensis is 1655491. This establishes the name only.
    Growth observations support the pressure comparison.
  target_ids:
  - traitmech:000003
  evidence_ids:
  - pressure-citation
  - pressure-taxa
findings: []
actions: []
links:
- reviews/structured/20261218T231358Z-dumbbell-outline-and-yeast-bud-neck/review.yaml
- research/dumbbell_shaped-causal-sources-2026-12-18.json
- reviews/structured/20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference/review.yaml
- research/piezotolerant-causal-sources-2026-12-19.json
limitations:
- This correction concerns the taxonomy citations only. It does not repeat the scientific
  reviews or infer a phenotype from a taxon name.
tags:
- provenance
- taxonomy
- citation-correction
```
