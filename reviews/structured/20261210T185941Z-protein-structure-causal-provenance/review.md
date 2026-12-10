# Experimental structure provenance for exact protein examples

- Review: 20261210T185941Z-protein-structure-causal-provenance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T18:34:48Z
- Finished UTC: 2026-12-10T18:59:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: false

## Summary

A checked experimental PDB/citation route preserves exact unreviewed protein examples lacking proteomes while retaining accession, taxon, status and version gates.

## Scope And Provenance

The new optional schema field, shared declaration checks, graph coverage audit, live and saved UniProt proof, report migration, tests and policy updates.

Selection: The exact experimentally characterized B44 Wzi entry exposed the blanket missing-proteome constraint.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 264bf4ba0de63f713eec969c8c5c8b9c9e3fe884.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| infrastructure:protein-structure-evidence | src/traitmech/schema/traitmech.yaml | maintained | Protein example experimental structure provenance |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-graphs | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-graph-protein-taxa | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-predicate-domains | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-snippets | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-uniprot | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| ground-nodes | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| ground-predicates | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-proposals | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| check-biolink-coverage | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| gen-pages | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| gen-priority-dashboard | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| gen-discussions-data | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| validate-history | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| validate-products | passed | True | infrastructure:protein-structure-evidence | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| Full repository QC | passed | True | infrastructure:protein-structure-evidence | Full QC passed on the exact committed source and regenerated products. |
| focused-tests | passed | True | infrastructure:protein-structure-evidence | Focused schema/writer, graph coverage and live/saved UniProt regression tests passed. |
| writer-audit | passed | True | infrastructure:protein-structure-evidence | Maintained writer audit completed. Its heuristic corpus diagnostics are not a blanket assertion that all legacy writers satisfy every policy. |

## Scientific And Domain Assessments

### Closed schema and complete primary provenance

schema: supported. Targets: infrastructure:protein-structure-evidence.

ProteinExample accepts only a PDB-pattern experimental_structure. The shared helper requires complete primary DOI/PMID evidence and positive integer entry/sequence versions. Unknown fields and AlphaFold identifiers remain rejected by the guarded schema writer. Static coverage still rejects unreviewed examples having neither verified proteome nor the structure declaration. Generic nodes retain family identity and cannot use the instance accession as their grounding.

### Experimental method and same-citation native link

provenance: supported. Targets: infrastructure:protein-structure-evidence.

The parser intersects experimental PDB cross-references with PDB evidence attached to the same native primary citation. Protein existence must be level 1. Unrelated PDBs, predicted methods, missing links, mismatched citations and malformed saved proof fail. Existing primary-accession, taxon, entry status and version checks still apply. Q8GNN6 passed a live isolated canary and the maintained audit. The check supports provenance, not mechanistic truth or permanent accession retention.

### Fail-closed saved proof and legacy report migration

consistency: supported. Targets: infrastructure:protein-structure-evidence.

Four added TSV fields preserve declared structure/references and normalized native proof. New declarations or changed primary-reference sets invalidate reuse. Legacy headers can be migrated by the maintained merge command but blank historical proof cannot certify a new structure. Offline inventory compares declaration order and multiplicity, then rechecks each corresponding example, including repeated accession uses. Focused regression cases and full QC exercise missing proof, stale metadata, migration and closed-schema behavior.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.str.2013.03.010; https://pmc.ncbi.nlm.nih.gov/articles/PMC3791409/ | supports | Main scientific text, Table1 and captions1–5 inspected for Wzi structure, purified-polymer binding and loop-mutant complementation. Supplements and raw data not independently analyzed; nucleation remains a model.; Original PMC publisher-article HTML; timing basis: HTTP retrieval completion |
| source-4 | source:uniprot:Q8GNN6-json; https://rest.uniprot.org/uniprotkb/Q8GNN6.json | supports | Relevant native identity, status, versions, source strain, experimental structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285; Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance route. Searches are bounded identity checks, not evidence of universal source absence; non-Wzi results were inspected only as excluded identity context.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-19 | doi:10.1093/nar/gkae1010; https://pmc.ncbi.nlm.nih.gov/articles/PMC11701636/ | supports | Only publication identity and the specific reference-proteome retention-policy paragraph inspected. The explicit functional-information/structure exception motivates the separately tested provenance route; this is not capsule-mechanism evidence or a whole-paper review.; Original PMC publisher-article HTML; timing basis: HTTP retrieval completion |
| implementation-1 | src/traitmech/schema/traitmech.yaml; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |
| implementation-2 | src/traitmech/validation/protein_example.py; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |
| implementation-3 | scripts/audit_graph_protein_taxa.py; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |
| implementation-4 | scripts/audit_uniprot_grounding.py; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |
| implementation-5 | tests/test_audit_graph_protein_taxa.py; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |
| implementation-6 | tests/test_audit_uniprot_grounding.py; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |
| implementation-7 | tests/test_protein_structure_provenance.py; Experimental structure declaration, native/saved proof and regression boundaries | supports | Changed implementation or test bytes inspected at the pinned source revision. |

## Limits And Additional Notes

- Deterministic implementation and provenance self-review, scientific_review false; no independent scientific sign-off is implied.
- The native API snapshot and maintained report are time-bound evidence. Future provider schema or accession changes require fresh checks; a structure is not proof of every mechanistic claim.
- The allowed native methods are the explicit experimental method set in the implementation. Unrecognized methods require review rather than automatic acceptance.
- The UniProt retention policy was inspected only for the relevant paragraph, not as a complete policy audit. Its source import remains publication-pending.
- Passing corpus validation and this bounded infrastructure review do not complete the user’s scientific curation goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T185941Z-protein-structure-causal-provenance
kind: repository
repository: culturebotai/TraitMech
title: Experimental structure provenance for exact protein examples
started_at: '2026-12-10T18:34:48Z'
finished_at: '2026-12-10T18:59:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author performed this review; it is not independent review
    or human sign-off.
skill: .claude/skills/audit-schema-gaps/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: false
source:
  git_revision: 264bf4ba0de63f713eec969c8c5c8b9c9e3fe884
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/traits/morphology/capsule.yaml
    sha256: 9097a712b9dfd4c3eec1b38c943ad6d2669a8847dd6dc1b6c887126013430651
    role: context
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
  - path: history/infrastructure/protein-structure-evidence/2026-12-10T184455Z-codex-0ab5e3.yaml
    sha256: efe85d760d3844be56bba1a8ab2375c1877bf60187be07d14b09f2beed31da07
    role: context
  - path: history/records/capsule/2026-12-10T184452Z-codex-5341ad.yaml
    sha256: b55ea786cf556ea5e6bebb90f9a0a59ceb228b15894bbc66d76e710bbb098d9e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cbd24f4d8e9a9d1f0840ae483c032f6da31acec6a004d460aca55a59f702e7b6
    role: context
  - path: research/capsule-causal-curation-2026-12-10.md
    sha256: dd98377c99d1874ce78319036407ff09d7dd554524475b34279bb23d590290c0
    role: context
  - path: research/capsule-causal-sources-2026-12-10.json
    sha256: 00c781a5a2c1ac7500f9333e26cf5d60bab6e7a9d36bb0f0b7f186166c989ed7
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: target
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_protein_structure_provenance.py
    sha256: 17107687e2668a4ae2ee14ce61b5db128a961b154f74960223ab1652339d852f
    role: context
targets:
- target_id: infrastructure:protein-structure-evidence
  label: Protein example experimental structure provenance
  path: src/traitmech/schema/traitmech.yaml
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: src/traitmech/schema/traitmech.yaml
    role: authoritative protein example schema
  - repository: culturebotai/TraitMech
    path: scripts/audit_uniprot_grounding.py
    role: native and saved protein evidence validation
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-uniprot --merge-existing --accession Q8GNN6
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the exact committed source and regenerated products.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused-tests
  status: passed
  required: true
  summary: Focused schema/writer, graph coverage and live/saved UniProt regression
    tests passed.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: uv run pytest tests/test_audit_graph_protein_taxa.py tests/test_audit_uniprot_grounding.py
    tests/test_protein_structure_provenance.py -q
  exit_code: 0
  expected_exit_code: 0
- check_id: writer-audit
  name: writer-audit
  status: passed
  required: true
  summary: Maintained writer audit completed. Its heuristic corpus diagnostics are
    not a blanket assertion that all legacy writers satisfy every policy.
  target_ids:
  - infrastructure:protein-structure-evidence
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.str.2013.03.010
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3791409/
  accessed_at: '2026-12-10T18:17:59Z'
  support: supports
  summary: 'Main scientific text, Table1 and captions1–5 inspected for Wzi structure,
    purified-polymer binding and loop-mutant complementation. Supplements and raw
    data not independently analyzed; nucleation remains a model.; Original PMC publisher-article
    HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 1944d2198a0be20c809d38b417dd7e661d0cab299df527b1c46eea4c905a7efc
- evidence_id: source-4
  kind: database
  reference: source:uniprot:Q8GNN6-json
  locator: https://rest.uniprot.org/uniprotkb/Q8GNN6.json
  accessed_at: '2026-12-10T18:23:19Z'
  support: supports
  summary: 'Relevant native identity, status, versions, source strain, experimental
    structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285;
    Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance
    route. Searches are bounded identity checks, not evidence of universal source
    absence; non-Wzi results were inspected only as excluded identity context.; Original
    native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: f6f09abc8bac8a7ec3f42c27b74c89aa4358f439940a6ab65f9e746c8b8d1cb1
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1093/nar/gkae1010
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11701636/
  accessed_at: '2026-12-10T18:34:39Z'
  support: supports
  summary: 'Only publication identity and the specific reference-proteome retention-policy
    paragraph inspected. The explicit functional-information/structure exception motivates
    the separately tested provenance route; this is not capsule-mechanism evidence
    or a whole-paper review.; Original PMC publisher-article HTML; timing basis: HTTP
    retrieval completion'
  snapshot_sha256: 3dc1bf6111e574ef55aefd8e4b47203a10db8aa5c083b35fdbc68148bb51206b
- evidence_id: implementation-1
  kind: record_content
  reference: src/traitmech/schema/traitmech.yaml
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
- evidence_id: implementation-2
  kind: record_content
  reference: src/traitmech/validation/protein_example.py
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
- evidence_id: implementation-3
  kind: record_content
  reference: scripts/audit_graph_protein_taxa.py
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
- evidence_id: implementation-4
  kind: record_content
  reference: scripts/audit_uniprot_grounding.py
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
- evidence_id: implementation-5
  kind: record_content
  reference: tests/test_audit_graph_protein_taxa.py
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
- evidence_id: implementation-6
  kind: record_content
  reference: tests/test_audit_uniprot_grounding.py
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
- evidence_id: implementation-7
  kind: record_content
  reference: tests/test_protein_structure_provenance.py
  locator: Experimental structure declaration, native/saved proof and regression boundaries
  accessed_at: '2026-12-10T18:59:41Z'
  support: supports
  summary: Changed implementation or test bytes inspected at the pinned source revision.
  snapshot_sha256: 17107687e2668a4ae2ee14ce61b5db128a961b154f74960223ab1652339d852f
assessments:
- assessment_id: declaration
  area: schema
  topic: Closed schema and complete primary provenance
  outcome: supported
  summary: ProteinExample accepts only a PDB-pattern experimental_structure. The shared
    helper requires complete primary DOI/PMID evidence and positive integer entry/sequence
    versions. Unknown fields and AlphaFold identifiers remain rejected by the guarded
    schema writer. Static coverage still rejects unreviewed examples having neither
    verified proteome nor the structure declaration. Generic nodes retain family identity
    and cannot use the instance accession as their grounding.
  target_ids:
  - infrastructure:protein-structure-evidence
  evidence_ids:
  - source-19
  - source-4
  - implementation-1
  - implementation-2
  - implementation-3
  - implementation-4
  - implementation-5
  - implementation-6
  - implementation-7
- assessment_id: native-links
  area: provenance
  topic: Experimental method and same-citation native link
  outcome: supported
  summary: The parser intersects experimental PDB cross-references with PDB evidence
    attached to the same native primary citation. Protein existence must be level
    1. Unrelated PDBs, predicted methods, missing links, mismatched citations and
    malformed saved proof fail. Existing primary-accession, taxon, entry status and
    version checks still apply. Q8GNN6 passed a live isolated canary and the maintained
    audit. The check supports provenance, not mechanistic truth or permanent accession
    retention.
  target_ids:
  - infrastructure:protein-structure-evidence
  evidence_ids:
  - source-4
  - source-1
  - implementation-1
  - implementation-2
  - implementation-3
  - implementation-4
  - implementation-5
  - implementation-6
  - implementation-7
- assessment_id: reuse-and-offline
  area: consistency
  topic: Fail-closed saved proof and legacy report migration
  outcome: supported
  summary: Four added TSV fields preserve declared structure/references and normalized
    native proof. New declarations or changed primary-reference sets invalidate reuse.
    Legacy headers can be migrated by the maintained merge command but blank historical
    proof cannot certify a new structure. Offline inventory compares declaration order
    and multiplicity, then rechecks each corresponding example, including repeated
    accession uses. Focused regression cases and full QC exercise missing proof, stale
    metadata, migration and closed-schema behavior.
  target_ids:
  - infrastructure:protein-structure-evidence
  evidence_ids:
  - source-4
  - source-19
  - implementation-1
  - implementation-2
  - implementation-3
  - implementation-4
  - implementation-5
  - implementation-6
  - implementation-7
findings: []
actions: []
links:
- research/capsule-causal-curation-2026-12-10.md
- research/capsule-causal-sources-2026-12-10.json
- history/infrastructure/protein-structure-evidence/2026-12-10T184455Z-codex-0ab5e3.yaml
- history/records/capsule/2026-12-10T184452Z-codex-5341ad.yaml
- reviews/structured/20261210T185941Z-capsule-causal-provenance/review.yaml
summary: A checked experimental PDB/citation route preserves exact unreviewed protein
  examples lacking proteomes while retaining accession, taxon, status and version
  gates.
scope:
  description: The new optional schema field, shared declaration checks, graph coverage
    audit, live and saved UniProt proof, report migration, tests and policy updates.
  selection: The exact experimentally characterized B44 Wzi entry exposed the blanket
    missing-proteome constraint.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - infrastructure:protein-structure-evidence
  exclusions:
  - target: Scientific completion of capsule or other records
    reason: Scientific capsule assessment is a separate observation; this review evaluates
      representation and validation only.
limitations:
- Deterministic implementation and provenance self-review, scientific_review false;
  no independent scientific sign-off is implied.
- The native API snapshot and maintained report are time-bound evidence. Future provider
  schema or accession changes require fresh checks; a structure is not proof of every
  mechanistic claim.
- The allowed native methods are the explicit experimental method set in the implementation.
  Unrecognized methods require review rather than automatic acceptance.
- The UniProt retention policy was inspected only for the relevant paragraph, not
  as a complete policy audit. Its source import remains publication-pending.
- Passing corpus validation and this bounded infrastructure review do not complete
  the user’s scientific curation goal.
tags:
- protein-provenance
- UniProt
- schema
- validation
```
