# Representative MSR-1 magnetotaxis mechanism review

- Review: 20261210T124709Z-magnetotaxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T11:42:25Z
- Finished UTC: 2026-12-10T12:47:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A generic sketch is replaced by primary-evidence MamK/MamJ chain-configuration and MamY positioning contributions to controlled-field swimming. Protein references, residual mutant alignment, assay differences and unresolved native tethering are explicitly bounded.

## Scope And Provenance

All eight nodes and seven edges of the replacement graph, three native protein examples and the new discussion. Definition, mapping status, existing record-level evidence and canonical example remain unchanged context.

Selection: Live inspection found a NONMECHANISTIC sketch. Primary structural and controlled-field tracking studies were reviewed to replace its generic causal claims with a representative molecular branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 66090dc6636818a04feeb0012ca6ca0b3553e6f2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000176 | data/traits/physiology/magnetotaxis.yaml | maintained | magnetotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000176 | Maintained validation or regeneration passed. Corpus checks do not confer scientific review on other records. |
| Source and graph canary | passed | True | traitmech:000176 | Ten graph/protein excerpts match the acquired sources. Isolated graph, predicate, snippet and protein/taxon checks pass; three reference proteins are matched to the existing MSR-1 canonical anchor with explicit derivative limits. |
| Full repository QC | passed | True | traitmech:000176 | Full QC passed on committed source and regenerated products. |

## Scientific And Domain Assessments

### MamK and MamJ contributions

graph: supported. Targets: traitmech:000176.

The two protein-to-configuration edges use original Figure 2 mutant TEM and associated Results. MamK loss leaves fragments; MamJ loss predominantly aggregates magnetosomes. Conditional contributions do not imply universal necessity, an identical configuration in every cell, direct native MamY binding or sufficiency of an engineered tether.

### MamY and geodetic positioning

graph: supported. Targets: traitmech:000176.

The MamY-to-position edge uses deletion TEM/cryo-ET and the C-terminal truncation separating MamY localization from chain placement. Three-dimensional organization is distinguished from TEM projection. Main-text rescue descriptions are contextual because original supplementary rescue images were not inspected. Figure 5 synthetic tethering demonstrates mechanical capacity without proving native binding chemistry.

### Structural states and controlled-field swimming

evidence: supported. Targets: traitmech:000176.

Both structural-state-to-swimming edges combine separately measured mutant structure and live trajectories. MamK and MamY retain partial alignment; stronger fields compensate in the tested range. MamJ retains weak alignment and occasional short arrangements. Genetic effects are not assumed exclusively mediated by structure, and unexplained MamJ-mutant slowing is not converted into direct motor control.

### Magnetic axis versus propulsion or sensory signaling

scope: supported. Targets: traitmech:000176.

Defined-field modulation and the phenotype anchor use zero-field and homogeneous 50–400-microtesla live tracking. Absolute heading cosine includes either direction, not preferred magnetic pole or migration toward increasing field. Motile-track filtering, pooled experiments, increasing field sequence and uncontrolled oxic wet mounts limit generalization. No measured oxygen-gradient coupling, MamK-to-receptor signaling or field-driven propulsion is assigned.

### Independent measurements and incomplete supplements

evidence: supported. Targets: traitmech:000176.

The combined MamK soft-agar halo difference is not significant; growth, respiration and overlapping rings complicate halos. High-field Cmag and fixed-cell measurements are not weak-field swimming. Only partial cached supplement text was reachable; original supplement and complete Table S1 were not inspected. No exact statistical claim requiring that table is encoded. Model predictions and proposed binding routes remain outside demonstrated edges.

### Native references and derivative boundaries

grounding: supported. Targets: traitmech:000176.

Q6NE59, V6F519 and V6F5F3 are reviewed MSR-1 taxon431944/proteomeUP000018922 references with entry87/38/45 and sequence1. Genes and lengths were checked against individual API entries. They are not every R3/S1 derivative, deletion, tagged construct, truncation or synthetic tether. Protein identity stays taxon-agnostic and reviewed label-only; native accessions are qualified examples. The existing canonical anchor and proposed mapping status are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41564-019-0512-8; https://pmc.ncbi.nlm.nih.gov/articles/PMC6817358/ | supports | Original author-manuscript HTML; MamY deletion/complementation, localization and synthetic-tether experiments; relevant Methods, Results and Discussion inspected; Original PMC article or author-manuscript HTML |
| source-2 | doi:10.1128/aem.01976-19; https://pmc.ncbi.nlm.nih.gov/articles/PMC6974628/ | supports | Original article HTML; defined-field live-cell tracking versus soft-agar and high-field Cmag assays; Methods, Results and Discussion inspected; Original PMC article or author-manuscript HTML |
| source-3 | source:pmc:pfeiffer2020-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/e471d7421407/AEM.01976-19-f0001.jpg | supports | Original Figure 1 visually inspected with relevant Results and Methods; Original source figure JPEG |
| source-4 | source:pmc:pfeiffer2020-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/05376862e4fc/AEM.01976-19-f0003.jpg | supports | Original Figure 3 visually inspected with relevant Results and Methods; Original source figure JPEG |
| source-5 | source:pmc:pfeiffer2020-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/a6f90dbcc0bf/AEM.01976-19-f0004.jpg | supports | Original Figure 4 visually inspected with relevant Results and Methods; Original source figure JPEG |
| source-6 | source:pmc:pfeiffer2020-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/ac276554714f/AEM.01976-19-f0005.jpg | supports | Original Figure 5 visually inspected with relevant Results and Methods; Original source figure JPEG |
| source-7 | source:pmc:toro2019-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/ee183230479f/EMS83358-f001.jpg | supports | Original Figure 1; relevant Results and Methods inspected; Original source figure JPEG |
| source-8 | source:pmc:toro2019-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/6fb6ad20158d/EMS83358-f002.jpg | supports | Original Figure 2; relevant Results and Methods inspected; Original source figure JPEG |
| source-9 | source:pmc:toro2019-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/c7de3c51b34e/EMS83358-f003.jpg | supports | Original Figure 3; relevant Results and Methods inspected; Original source figure JPEG |
| source-10 | source:pmc:toro2019-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/9b113a866aab/EMS83358-f005.jpg | supports | Original Figure 5; relevant Results and Methods inspected; Original source figure JPEG |
| source-11 | source:uniprot:Q6NE59-json; https://rest.uniprot.org/uniprotkb/Q6NE59.json | context_only | Native reviewed MSR-1 reference identity and versions; experimental tagged, deletion and synthetic-tether constructs remain distinct; Original public API JSON |
| source-12 | source:uniprot:V6F519-json; https://rest.uniprot.org/uniprotkb/V6F519.json | context_only | Native reviewed MSR-1 reference identity and versions; experimental tagged, deletion and synthetic-tether constructs remain distinct; Original public API JSON |
| source-13 | source:uniprot:V6F5F3-json; https://rest.uniprot.org/uniprotkb/V6F5F3.json | context_only | Native reviewed MSR-1 reference identity and versions; experimental tagged, deletion and synthetic-tether constructs remain distinct; Original public API JSON |
| source-14 | source:uniprot:magneto-proteins-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Candidate discovery for taxon431944 and mamK/mamJ/mamY; individual entry responses checked; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent or human approval and no corpus-wide scientific completion is implied.
- Representative MSR-1 structural branch assembled across separate assays; not a universal magnetosome biogenesis, motility or magneto-aerotaxis pathway.
- Native MamY-to-chain binding chemistry, active sensory signaling and exact identity of every derivative allele remain unresolved here. Newer work is outside this graph, not declared absent.
- Original selected figures and relevant main-text sections were inspected. Original Pfeiffer supplement and Toro supplementary rescue images were not inspected; raw experiments were not reanalyzed.
- Definition, mapping status, existing record-level evidence and canonical example remain unchanged context. The companion magnetosome record is not certified by this review.
- Actual rights and library receipts are retained; pending Drive publication is not called shared. No paid call, author request or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T124709Z-magnetotaxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative MSR-1 magnetotaxis mechanism review
started_at: '2026-12-10T11:42:25Z'
finished_at: '2026-12-10T12:47:09Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A generic sketch is replaced by primary-evidence MamK/MamJ chain-configuration
  and MamY positioning contributions to controlled-field swimming. Protein references,
  residual mutant alignment, assay differences and unresolved native tethering are
  explicitly bounded.
source:
  git_revision: 66090dc6636818a04feeb0012ca6ca0b3553e6f2
  state: git_commit
  inputs:
  - path: data/traits/physiology/magnetotaxis.yaml
    sha256: 276ef69b4f763e65fa86e3e11fac2d6ab8f25c22042144b75872491a2f04ad3f
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/magnetotaxis/2026-12-10T122801Z-codex-5b3518.yaml
    sha256: cdae7158318e31144794624af066b314fa3cfc2ea102df3d5b0b2e6744649536
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/magnetotaxis-causal-curation-2026-12-10.md
    sha256: 6beca05228e6ea8af6952bb94c3e2bab170df0005c99593410ccfb8cae5922f9
    role: context
  - path: research/magnetotaxis-causal-sources-2026-12-10.json
    sha256: 9ad5852bc75b5e188b88cd5eb1376d98e45d818f2222f89d92c76489bf54f15e
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All eight nodes and seven edges of the replacement graph, three native
    protein examples and the new discussion. Definition, mapping status, existing
    record-level evidence and canonical example remain unchanged context.
  selection: Live inspection found a NONMECHANISTIC sketch. Primary structural and
    controlled-field tracking studies were reviewed to replace its generic causal
    claims with a representative molecular branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000176
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: data/traits/morphology/magnetosome.yaml and other records
    reason: Separate scientific reviews are required; this report assesses only magnetotaxis.
targets:
- target_id: traitmech:000176
  path: data/traits/physiology/magnetotaxis.yaml
  label: magnetotaxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/magnetotaxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just audit-uniprot --merge-existing --accession Q6NE59 --accession V6F519
    --accession V6F5F3 --accession V6F510
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed. Corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000176
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Ten graph/protein excerpts match the acquired sources. Isolated graph,
    predicate, snippet and protein/taxon checks pass; three reference proteins are
    matched to the existing MSR-1 canonical anchor with explicit derivative limits.
  target_ids:
  - traitmech:000176
  command: uv run python .temp/causal-20261210/check_magnetotaxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on committed source and regenerated products.
  target_ids:
  - traitmech:000176
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41564-019-0512-8
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6817358/
  accessed_at: '2026-12-10T11:46:27.266259Z'
  support: supports
  summary: Original author-manuscript HTML; MamY deletion/complementation, localization
    and synthetic-tether experiments; relevant Methods, Results and Discussion inspected;
    Original PMC article or author-manuscript HTML
  snapshot_sha256: a69b7370a70302848544766b14bac6076128315b0e30e8127771c3344dc438e0
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/aem.01976-19
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6974628/
  accessed_at: '2026-12-10T11:46:27.266222Z'
  support: supports
  summary: Original article HTML; defined-field live-cell tracking versus soft-agar
    and high-field Cmag assays; Methods, Results and Discussion inspected; Original
    PMC article or author-manuscript HTML
  snapshot_sha256: 5e21957627c4569a1bcbf1215a21ba193b07e8c095ce6b2acd5faa24e4cb1c63
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:pfeiffer2020-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/e471d7421407/AEM.01976-19-f0001.jpg
  accessed_at: '2026-12-10T11:47:18.759780Z'
  support: supports
  summary: Original Figure 1 visually inspected with relevant Results and Methods;
    Original source figure JPEG
  snapshot_sha256: c402192a95d469c904298bb0b10838c66b6d1349f809d9f8561f4b5e06b2540f
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:pfeiffer2020-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/05376862e4fc/AEM.01976-19-f0003.jpg
  accessed_at: '2026-12-10T11:47:18.778217Z'
  support: supports
  summary: Original Figure 3 visually inspected with relevant Results and Methods;
    Original source figure JPEG
  snapshot_sha256: d04a39e74bc3e408c467ab8b824188365d782b7cb999314800c459ce6c6ae7cb
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:pfeiffer2020-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/a6f90dbcc0bf/AEM.01976-19-f0004.jpg
  accessed_at: '2026-12-10T11:47:18.610992Z'
  support: supports
  summary: Original Figure 4 visually inspected with relevant Results and Methods;
    Original source figure JPEG
  snapshot_sha256: c0597a4c1f047f8d40c239e513a556b2e7c98cf08d822487432b74d6984d3ee6
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:pfeiffer2020-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0a0d/6974628/ac276554714f/AEM.01976-19-f0005.jpg
  accessed_at: '2026-12-10T11:47:18.757174Z'
  support: supports
  summary: Original Figure 5 visually inspected with relevant Results and Methods;
    Original source figure JPEG
  snapshot_sha256: 91fa6eb02cdaf325061e7b4759b647681c0b80eec9c638a44ca7f59a7bf4d84b
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:toro2019-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/ee183230479f/EMS83358-f001.jpg
  accessed_at: '2026-12-10T11:49:55.619557Z'
  support: supports
  summary: Original Figure 1; relevant Results and Methods inspected; Original source
    figure JPEG
  snapshot_sha256: a41f8eebfa35a25b1f80be0ba2032390d541b95bb67f77a5b5ac949c01a44208
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:toro2019-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/6fb6ad20158d/EMS83358-f002.jpg
  accessed_at: '2026-12-10T11:49:55.626349Z'
  support: supports
  summary: Original Figure 2; relevant Results and Methods inspected; Original source
    figure JPEG
  snapshot_sha256: 748dda546500bcfb0360750b529a3e7084139a240226794062217a51089dd8c4
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:toro2019-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/c7de3c51b34e/EMS83358-f003.jpg
  accessed_at: '2026-12-10T11:49:55.684598Z'
  support: supports
  summary: Original Figure 3; relevant Results and Methods inspected; Original source
    figure JPEG
  snapshot_sha256: 7178b6a5dcc2a8716f24ccff959a1a756a64fc275421f75deb1ae4c2ef89a55e
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:toro2019-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/26f0/6817358/9b113a866aab/EMS83358-f005.jpg
  accessed_at: '2026-12-10T11:49:55.631911Z'
  support: supports
  summary: Original Figure 5; relevant Results and Methods inspected; Original source
    figure JPEG
  snapshot_sha256: 4799f8a24af83c2bc91efdc28763c3cf48bc88e9d2c2748a1f3d1b30b4b03d54
- evidence_id: source-11
  kind: database
  reference: source:uniprot:Q6NE59-json
  locator: https://rest.uniprot.org/uniprotkb/Q6NE59.json
  accessed_at: '2026-12-10T11:47:19.616318Z'
  support: context_only
  summary: Native reviewed MSR-1 reference identity and versions; experimental tagged,
    deletion and synthetic-tether constructs remain distinct; Original public API
    JSON
  snapshot_sha256: 12f0f9719e4395404b26dee6039de9834b8d17f6019884b8430479d69502a40c
- evidence_id: source-12
  kind: database
  reference: source:uniprot:V6F519-json
  locator: https://rest.uniprot.org/uniprotkb/V6F519.json
  accessed_at: '2026-12-10T11:48:49.587440Z'
  support: context_only
  summary: Native reviewed MSR-1 reference identity and versions; experimental tagged,
    deletion and synthetic-tether constructs remain distinct; Original public API
    JSON
  snapshot_sha256: 2657edfba0fa2a6bdbb0a1322dac09158b64255ee47545829a25b11b412c0a64
- evidence_id: source-13
  kind: database
  reference: source:uniprot:V6F5F3-json
  locator: https://rest.uniprot.org/uniprotkb/V6F5F3.json
  accessed_at: '2026-12-10T11:48:49.388885Z'
  support: context_only
  summary: Native reviewed MSR-1 reference identity and versions; experimental tagged,
    deletion and synthetic-tether constructs remain distinct; Original public API
    JSON
  snapshot_sha256: d3e17fc1f0d0c780d0d7f271ef4c4086435672f2a11e438ce11cfea1a1df472d
- evidence_id: source-14
  kind: database
  reference: source:uniprot:magneto-proteins-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T11:47:19.807364Z'
  support: context_only
  summary: Candidate discovery for taxon431944 and mamK/mamJ/mamY; individual entry
    responses checked; Original public API JSON
  snapshot_sha256: c4545d9631f146ba230da6e0a3674ed62eca171a431f19f6b39cafd72e2231b8
assessments:
- assessment_id: chain-configuration
  area: graph
  topic: MamK and MamJ contributions
  outcome: supported
  summary: The two protein-to-configuration edges use original Figure 2 mutant TEM
    and associated Results. MamK loss leaves fragments; MamJ loss predominantly aggregates
    magnetosomes. Conditional contributions do not imply universal necessity, an identical
    configuration in every cell, direct native MamY binding or sufficiency of an engineered
    tether.
  target_ids:
  - traitmech:000176
  evidence_ids:
  - source-1
  - source-8
- assessment_id: chain-position
  area: graph
  topic: MamY and geodetic positioning
  outcome: supported
  summary: The MamY-to-position edge uses deletion TEM/cryo-ET and the C-terminal
    truncation separating MamY localization from chain placement. Three-dimensional
    organization is distinguished from TEM projection. Main-text rescue descriptions
    are contextual because original supplementary rescue images were not inspected.
    Figure 5 synthetic tethering demonstrates mechanical capacity without proving
    native binding chemistry.
  target_ids:
  - traitmech:000176
  evidence_ids:
  - source-1
  - source-7
  - source-9
  - source-10
- assessment_id: structure-to-behavior
  area: evidence
  topic: Structural states and controlled-field swimming
  outcome: supported
  summary: Both structural-state-to-swimming edges combine separately measured mutant
    structure and live trajectories. MamK and MamY retain partial alignment; stronger
    fields compensate in the tested range. MamJ retains weak alignment and occasional
    short arrangements. Genetic effects are not assumed exclusively mediated by structure,
    and unexplained MamJ-mutant slowing is not converted into direct motor control.
  target_ids:
  - traitmech:000176
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
- assessment_id: field-and-trait-anchor
  area: scope
  topic: Magnetic axis versus propulsion or sensory signaling
  outcome: supported
  summary: Defined-field modulation and the phenotype anchor use zero-field and homogeneous
    50–400-microtesla live tracking. Absolute heading cosine includes either direction,
    not preferred magnetic pole or migration toward increasing field. Motile-track
    filtering, pooled experiments, increasing field sequence and uncontrolled oxic
    wet mounts limit generalization. No measured oxygen-gradient coupling, MamK-to-receptor
    signaling or field-driven propulsion is assigned.
  target_ids:
  - traitmech:000176
  evidence_ids:
  - source-2
  - source-4
  - source-5
- assessment_id: assay-limits
  area: evidence
  topic: Independent measurements and incomplete supplements
  outcome: supported
  summary: The combined MamK soft-agar halo difference is not significant; growth,
    respiration and overlapping rings complicate halos. High-field Cmag and fixed-cell
    measurements are not weak-field swimming. Only partial cached supplement text
    was reachable; original supplement and complete Table S1 were not inspected. No
    exact statistical claim requiring that table is encoded. Model predictions and
    proposed binding routes remain outside demonstrated edges.
  target_ids:
  - traitmech:000176
  evidence_ids:
  - source-2
  - source-3
  - source-1
- assessment_id: native-reference-grounding
  area: grounding
  topic: Native references and derivative boundaries
  outcome: supported
  summary: Q6NE59, V6F519 and V6F5F3 are reviewed MSR-1 taxon431944/proteomeUP000018922
    references with entry87/38/45 and sequence1. Genes and lengths were checked against
    individual API entries. They are not every R3/S1 derivative, deletion, tagged
    construct, truncation or synthetic tether. Protein identity stays taxon-agnostic
    and reviewed label-only; native accessions are qualified examples. The existing
    canonical anchor and proposed mapping status are preserved.
  target_ids:
  - traitmech:000176
  evidence_ids:
  - source-11
  - source-12
  - source-13
  - source-14
  - source-1
findings: []
actions: []
limitations:
- Curator self-review only; no independent or human approval and no corpus-wide scientific
  completion is implied.
- Representative MSR-1 structural branch assembled across separate assays; not a universal
  magnetosome biogenesis, motility or magneto-aerotaxis pathway.
- Native MamY-to-chain binding chemistry, active sensory signaling and exact identity
  of every derivative allele remain unresolved here. Newer work is outside this graph,
  not declared absent.
- Original selected figures and relevant main-text sections were inspected. Original
  Pfeiffer supplement and Toro supplementary rescue images were not inspected; raw
  experiments were not reanalyzed.
- Definition, mapping status, existing record-level evidence and canonical example
  remain unchanged context. The companion magnetosome record is not certified by this
  review.
- Actual rights and library receipts are retained; pending Drive publication is not
  called shared. No paid call, author request or access-control bypass was made.
links:
- research/magnetotaxis-causal-curation-2026-12-10.md
- research/magnetotaxis-causal-sources-2026-12-10.json
- history/records/magnetotaxis/2026-12-10T122801Z-codex-5b3518.yaml
tags:
- microbiology
- magnetotaxis
- causal-graphs
```
