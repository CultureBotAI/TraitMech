# Tailed-shape MreB reference metadata refresh

- Review: 20261210T201720Z-tailed-mreb-metadata-refresh
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T19:44:59Z
- Finished UTC: 2026-12-10T20:17:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

A bounded native-metadata review confirms entry-version and retrieval-date maintenance for the existing MreB example; graph science remains unreviewed.

## Scope And Provenance

Only MreB accession A0A0H3C7V4 entry_version, retrieved_on and the appended curation event, with exact before/after comparison.

Selection: Live accession audit reported stale entry metadata on this shared accession.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 171f221d15a46b80b458d596602b50332b59fe45.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000695 | data/traits/morphology/tailed_shaped.yaml | maintained | tailed shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000695 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-uniprot | passed | True | METPO:1000695 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| validate-history | passed | True | METPO:1000695 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| validate-products | passed | True | METPO:1000695 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| Full repository QC | passed | True | METPO:1000695 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review inputs | passed | True | METPO:1000695 | All inspected inputs match committed blobs at the full-QC revision. Rosette research remains private and has not changed trait records. |
| Exact metadata-only difference | passed | True | METPO:1000695 | Compared with the source commit parent, tailed_shaped changes only entry43 to44, retrieved_on and its appended curation event. Sequence1 and all scientific fields are unchanged. |

## Scientific And Domain Assessments

### Tailed-shape MreB entry-version maintenance

grounding: supported. Targets: METPO:1000695.

The shared MreB accession in tailed_shaped remained at entry43. Native entry44 retained sequence1 and the same accession, gene and taxon. The guarded metadata change updates only the entry version, retrieval date and per-record event. Source-parent comparison confirms all scientific graph content is unchanged. This does not resolve that graph's physical-structure typing or broader causal assertions, and it is not counted as a completed mechanism review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-10 | source:uniprot:prosthecate-mreb-rodz-baca-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AAbi_34180+OR+%28%28gene_exact%3AmreB+OR+gene_exact%3ArodZ%29+AND+organism_id%3A565050%29&amp;format=json&amp;size=100 | supports | Native UniProt metadata supports the exact accession, version, sequence version, gene and taxon comparison only; it is not experimental causal evidence. |

## Limits And Additional Notes

- Metadata-only author self-review, without scientific graph adjudication or independent sign-off.
- The native reference remains sequence1; only entry43 to44 and retrieval date changed. Other graph typing and causal assertions remain pending.
- The native UniProt original is durably imported with a captured pending publication receipt.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T201720Z-tailed-mreb-metadata-refresh
kind: record
repository: culturebotai/TraitMech
title: Tailed-shape MreB reference metadata refresh
started_at: '2026-12-10T19:44:59Z'
finished_at: '2026-12-10T20:17:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review, without independent or human scientific
    sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
summary: A bounded native-metadata review confirms entry-version and retrieval-date
  maintenance for the existing MreB example; graph science remains unreviewed.
source:
  git_revision: 171f221d15a46b80b458d596602b50332b59fe45
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/prosthecate.yaml
    sha256: 1fc365a7ce09f7e2bac34f163fc3a67221f8a6e226b9a94a5e6dd72b1c93091a
    role: context
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b79be2d327bc00de87a66f9fbeb71333e517e98f5005949bdab8e6f69bc97e71
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/prosthecate/2026-12-10T200201Z-claude-code-a7957e.yaml
    sha256: 624a1a06a792d763cc3f50af40e624132f817faabcf015eccb990135a078eecf
    role: context
  - path: history/records/prosthecate/2026-12-10T200246Z-codex-2d628e.yaml
    sha256: 0c7f656b72fc79da5ae1cc0b82a49805a75e2a2e318a675dbf93b5305b759565
    role: context
  - path: history/records/tailed_shaped/2026-12-10T200504Z-codex-aaac89.yaml
    sha256: 8a1dfb323226321565f863bb5d8e582d54891b927f06b7727a6ea9988826ed6d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/traits/morphology/prosthecate.html
    sha256: d4c31bd2bd776ae9c358043b9706958f74cb40043c0534cf79654be2a05f2ab8
    role: context
  - path: pages/traits/morphology/tailed_shaped.html
    sha256: 0d87f0ad86f6c1c9c481f57405453be8bcb7343b023ab172de34e3c4c97cfa2f
    role: context
  - path: reports/graph_enrichment_backlog.md
    sha256: 6c179cf7eed4b7dba38f54975bec0b528d0286770dd3f4ce05fbe05e21035c1b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4d4f7b4e39fe9fee9821022739d9f3de05c3d35af5fb927990bdb50dcb023fbf
    role: context
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: METPO:1000695
  path: data/traits/morphology/tailed_shaped.yaml
  label: tailed shaped
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/tailed_shaped.yaml
    role: authoritative trait record
scope:
  description: Only MreB accession A0A0H3C7V4 entry_version, retrieved_on and the
    appended curation event, with exact before/after comparison.
  selection: Live accession audit reported stale entry metadata on this shared accession.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000695
  exclusions:
  - target: All causal graph science, trait identity and species-wide generalizations
    reason: The change and review are metadata-only, not completed scientific graph
      curation.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - METPO:1000695
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - METPO:1000695
  command: just audit-uniprot --merge-existing --accession A0A0H3C7V4 --accession
    A0A0H3C4V7
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - METPO:1000695
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - METPO:1000695
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the same committed source revision inspected for this
    review.
  target_ids:
  - METPO:1000695
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: All inspected inputs match committed blobs at the full-QC revision. Rosette
    research remains private and has not changed trait records.
  target_ids:
  - METPO:1000695
  command: uv run python .temp/causal-20261210/inspect_prosthecate_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: metadata-diff
  name: Exact metadata-only difference
  status: passed
  required: true
  summary: Compared with the source commit parent, tailed_shaped changes only entry43
    to44, retrieved_on and its appended curation event. Sequence1 and all scientific
    fields are unchanged.
  target_ids:
  - METPO:1000695
  command: uv run python .temp/causal-20261210/build_prosthecate_review.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-10
  kind: database
  reference: source:uniprot:prosthecate-mreb-rodz-baca-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AAbi_34180+OR+%28%28gene_exact%3AmreB+OR+gene_exact%3ArodZ%29+AND+organism_id%3A565050%29&format=json&size=100
  accessed_at: '2026-12-10T19:52:59Z'
  support: supports
  summary: Native UniProt metadata supports the exact accession, version, sequence
    version, gene and taxon comparison only; it is not experimental causal evidence.
  snapshot_sha256: cd7452cce74edce25f39b39b93e43e27f86c61106d7d2c0c294d912ad2f2a48c
assessments:
- assessment_id: bounded-metadata
  area: grounding
  topic: Tailed-shape MreB entry-version maintenance
  outcome: supported
  summary: The shared MreB accession in tailed_shaped remained at entry43. Native
    entry44 retained sequence1 and the same accession, gene and taxon. The guarded
    metadata change updates only the entry version, retrieval date and per-record
    event. Source-parent comparison confirms all scientific graph content is unchanged.
    This does not resolve that graph's physical-structure typing or broader causal
    assertions, and it is not counted as a completed mechanism review.
  target_ids:
  - METPO:1000695
  evidence_ids:
  - source-10
findings: []
actions: []
links:
- research/prosthecate-causal-curation-2026-12-10.md
- research/prosthecate-causal-sources-2026-12-10.json
- history/records/prosthecate/2026-12-10T200201Z-claude-code-a7957e.yaml
- history/records/prosthecate/2026-12-10T200246Z-codex-2d628e.yaml
- history/records/tailed_shaped/2026-12-10T200504Z-codex-aaac89.yaml
limitations:
- Metadata-only author self-review, without scientific graph adjudication or independent
  sign-off.
- The native reference remains sequence1; only entry43 to44 and retrieval date changed.
  Other graph typing and causal assertions remain pending.
- The native UniProt original is durably imported with a captured pending publication
  receipt.
tags:
- microbiology
- uniprot
- metadata-maintenance
```
