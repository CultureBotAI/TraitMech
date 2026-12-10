# Lineage-specific bacterial gliding graph review

- Review: 20261210T104915Z-gliding-causal-graphs
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T10:20:28Z
- Finished UTC: 2026-12-10T10:49:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The mixed gliding graph is replaced by separate Flavobacterium and Myxococcus mechanisms with explicit strain and assay limits. Surface presentation, adhesin/complex movement and productive traction are distinguished; genome prediction is not treated as a causal mechanism.

## Scope And Provenance

All nodes and edges of both revised graphs, the refreshed/new native protein examples, corrected strain anchors and new scope discussion. The definition, mapping status, older species example and record-level evidence remain context.

Selection: Adjacent gliding record selected after source-based motility-parent review exposed mixed lineage mechanisms and a prediction edge. Primary sources were checked rather than accepting the prior provider report as evidence.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 768b71e57ccd9043fe77d44bacefc33b79de0f76.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000706 | data/traits/morphology/gliding.yaml | maintained | gliding |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-graphs | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-graph-protein-taxa | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-predicate-domains | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-snippets | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-uniprot | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| ground-nodes | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| ground-predicates | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-proposals | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| check-biolink-coverage | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| gen-pages | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| gen-priority-dashboard | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| gen-discussions-data | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| validate-history | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| validate-products | passed | True | METPO:1000706 | Native validation or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| Isolated source and graph canary | passed | True | METPO:1000706 | Seventeen graph/protein excerpts match acquired text; both graphs pass isolated schema, structural, predicate-domain, snippet and taxon-matched protein checks. |
| Full repository QC | passed | True | METPO:1000706 | Full QC passed on the final committed source records and regenerated products. |

## Scientific And Domain Assessments

### GldLM energetics, secretion and motion

graph: supported. Targets: METPO:1000706.

gliding_surface_motility separates gldlm_motor -&gt; sprb_surface_presentation from gldlm_motor -&gt; sprb_surface_motion. CJ1827 GldL E49A/E59A perturbations distinguish surface presence from motion; nonadherent cells have no velocity measurement. PMF/conformational assays support the energetic branch without establishing a universal voltage exclusion, proton stoichiometry or precise torque-transmission hardware.

### Moving adhesins versus net cell displacement

evidence: supported. Targets: METPO:1000706.

SprB perturbations and UW101 live-cell trajectories support the adhesin/coupling branch. sprb_surface_motion and sprb_substratum_coupling contribute separately to flavobacterial_gliding. Motion on nontranslocating cells prevents a sufficient-cause interpretation. Rear-directed substrate-stationary signals support the mechanical interpretation, without certifying a rigid helical rail.

### Native DK1622 AglZ and engineered complementation

evidence: supported. Targets: METPO:1000706.

In gliding_myxococcus_adhesion_coupling, aglz contributes to myxococcus_gliding using DK1622 markerless deletion, isolated-cell observations and aglZ-his6 complementation. Native Q1D823 is not the complementation or fluorescent fusion. Colony area alone is not treated as a mechanism measurement; social motility persists in the deletion background.

### DZ2 complex traffic and productive coupling

graph: supported. Targets: METPO:1000706.

cglb enables myxococcus_substratum_coupling; agl_glt_traffic contributes conditionally to movement. DZ2 CglB deletion preserves complex traffic while preventing anchoring and motility. Hard-agar, chitosan-TIRF and immobilized-cell bead experiments are distinguished. Bead transport supports coupling but is not a cell-propulsion assay; failed CglB fluorescent fusions are not treated as native reporters.

### Retention versus surface export

scope: supported. Targets: METPO:1000706.

glt_om_platform contributes to cglb_cell_retention, which permissively contributes to coupling. Mutant fractionation supports GltA/B/K-dependent retention; triple-mutant accessibility demonstrates that GltABH is not the established export pore. Heterologous pulldown supports aggregate association, with unstable/degraded GltC distinguished from an intact atomic structure.

### Whole proteins, domains and strain boundaries

grounding: supported. Targets: METPO:1000706.

Native SprB A1E5U5 is explicitly unreviewed UW101 taxon 376686/proteome UP000006694, entry 83/sequence 1. Q1D823 is reviewed DK1622 taxon 246197/proteome UP000002402, entry 124/sequence 1. Domain/repeat cross-references are not promoted to full-protein identities. GldLM/Glt aggregates retain reviewed label-only scope. Selected CglB candidates do not establish the DZ2 experimental sequence. PMF retains the existing proposal-backed mapping.

### Mechanism versus predicted capability

scope: supported. Targets: METPO:1000706.

The old genome-complement prediction edge is removed from causal_graphs. A gene complement or T9SS presence does not establish expression, substrate coupling or observed gliding. The open discussion records unresolved hardware and other lineages without presenting the representative graphs as exhaustive.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pmc:nakane2013-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2c5a/3704026/c8ed587ff3e4/pnas.1219753110fig02.jpg | supports | Inspected SprB imaging, kymograph and cell velocity distributions; Original source figure JPEG |
| source-2 | doi:10.1073/pnas.1219753110; https://pmc.ncbi.nlm.nih.gov/articles/PMC3704026/ | supports | Primary UW101 SprB/cell imaging and whole-cell energetic perturbation; Original PMC HTML |
| source-3 | doi:10.1371/journal.pbio.3001443; https://pmc.ncbi.nlm.nih.gov/articles/PMC8986121/ | supports | Primary CJ1827 GldL mutations and energetic perturbations distinguish SprB secretion from motion; Original PMC HTML |
| source-4 | doi:10.1126/sciadv.abq0619; https://pmc.ncbi.nlm.nih.gov/articles/PMC9946355/ | supports | Primary DZ2 CglB deletion, adhesin localization, complex tracking and bead transport; Glt-dependent retention is distinct from surface export; Original PMC HTML |
| source-5 | doi:10.1128/JB.186.18.6168-6178.2004; https://pmc.ncbi.nlm.nih.gov/articles/PMC515175/ | supports | Primary DK1622 AglZ markerless deletion and fusion complementation, with isolated-cell time-lapse observations; Original PMC HTML |
| source-6 | source:uniprot:Q1D823-json; https://rest.uniprot.org/uniprotkb/Q1D823.json | context_only | Native DK1622 AglZ taxon/proteome and entry/sequence versions; partial-domain cross-references are not whole-protein identities; Original public API JSON |
| source-7 | source:uniprot:fjohnsoniae-motors-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Native UW101 SprB is an unreviewed reference entry; motor cross-references provide component context; Original public API JSON |
| source-8 | source:uniprot:cglB-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Context only: retrieved CglB candidates are DK1622-associated and do not establish the DZ2 experimental sequence; Original public API JSON |
| source-9 | source:pmc:vincent2022-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2878/8986121/8eebd632a5bb/pbio.3001443.g004.jpg | supports | Inspected GldL E49A/E59A perturbations distinguish surface SprB from moving SprB; nonadherent cells have no velocity measurement; Original source figure JPEG |
| source-10 | source:pmc:islam2023-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fc3e/9946355/eb198e29dd8d/sciadv.abq0619-f5.jpg | supports | Inspected persistent AglZ-YFP complex traffic and loss of CglB-dependent adhesion/bead transport; Original source figure JPEG |
| source-11 | source:pmc:yang2004-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c42e/515175/4f23b20f1b89/zjb0180440240003.jpg | supports | Inspected DK1622 colony-edge deletion/complementation phenotypes; colony area is not alone a single-cell mechanism assay; Original source figure JPEG |

## Limits And Additional Notes

- Curator self-review only; no new human approval or corpus-wide scientific completion is implied.
- Representative bacterial mechanisms, not exhaustive coverage of all microbial gliding systems. Complete motor-to-adhesin hardware, alternative adhesins and the CglB surface-export route remain open.
- DK1622, DZ2 and UW101-derived backgrounds are not assumed sequence-identical. The native protein examples anchor only their stated experimental branches.
- Full-length GltC was unstable in the heterologous pulldown. The graph does not infer intact atomic contacts, stoichiometry, a specific adhesin ligand, or a resolved activation cycle.
- Raw movies, quantitative datasets, NMR spectra and structural experimental data were not independently reanalyzed. Figures and relevant source text were inspected.
- The earlier Falcon output is a discovery input, not primary experimental evidence. No paid provider call was launched.
- Source payloads remain private with individual hashes, rights and actual publication receipts. Pending Drive items are not claimed shared.
- Definition, mapping status, older record-level citations and the older species example are outside the new scientific graph assessment. Earlier corpus findings are not closed by this review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T104915Z-gliding-causal-graphs
kind: record
repository: culturebotai/TraitMech
title: Lineage-specific bacterial gliding graph review
started_at: '2026-12-10T10:20:28Z'
finished_at: '2026-12-10T10:49:15Z'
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
summary: The mixed gliding graph is replaced by separate Flavobacterium and Myxococcus
  mechanisms with explicit strain and assay limits. Surface presentation, adhesin/complex
  movement and productive traction are distinguished; genome prediction is not treated
  as a causal mechanism.
source:
  git_revision: 768b71e57ccd9043fe77d44bacefc33b79de0f76
  state: git_commit
  inputs:
  - path: data/traits/morphology/gliding.yaml
    sha256: 9003d0f44f3f9fd33c1016aa545f623ed14c2b3b513ad5b740f330ef08a5f52c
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
  - path: history/records/gliding/2026-12-10T102954Z-codex-2a803f.yaml
    sha256: b546dc50fc108e9c34db8c288ce8b2ccf6c67591ad3f089414f4597dcb749b53
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: proposals/metpo_traitmech_v3/proposal.md
    sha256: 37be7b2c2efe0d1598d62b8df04f08262ba74b9d8068e010df6ee48069449067
    role: context
  - path: research/gliding-causal-curation-2026-12-10.md
    sha256: 3675a2a69fb80bc9f657fefb88d118c2b05c5eeff07315fd44cbdcb2146559e0
    role: context
  - path: research/gliding-causal-sources-2026-12-10.json
    sha256: 2c461bb041b09e6ffd16e76a51feedca037e3c7cf0379fc5068e4b4864fb23fe
    role: context
  - path: research/traits/morphology/gliding-deep-research-falcon.md
    sha256: 0accebc3ee8dfdcf09bfa80f67c9122ff1e30bb400524714fda1a9ee2687e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nodes and edges of both revised graphs, the refreshed/new native
    protein examples, corrected strain anchors and new scope discussion. The definition,
    mapping status, older species example and record-level evidence remain context.
  selection: Adjacent gliding record selected after source-based motility-parent review
    exposed mixed lineage mechanisms and a prediction edge. Primary sources were checked
    rather than accepting the prior provider report as evidence.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000706
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this record-scoped scientific observation.
targets:
- target_id: METPO:1000706
  path: data/traits/morphology/gliding.yaml
  label: gliding
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/gliding.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just validate-strict data/traits/morphology/gliding.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just audit-uniprot --merge-existing --accession Q1D823 --accession A1E5U5
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000706
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Isolated source and graph canary
  status: passed
  required: true
  summary: Seventeen graph/protein excerpts match acquired text; both graphs pass
    isolated schema, structural, predicate-domain, snippet and taxon-matched protein
    checks.
  target_ids:
  - METPO:1000706
  command: uv run python .temp/causal-20261210/check_gliding_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the final committed source records and regenerated products.
  target_ids:
  - METPO:1000706
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pmc:nakane2013-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2c5a/3704026/c8ed587ff3e4/pnas.1219753110fig02.jpg
  accessed_at: '2026-12-10T09:36:09.423342Z'
  support: supports
  summary: Inspected SprB imaging, kymograph and cell velocity distributions; Original
    source figure JPEG
  snapshot_sha256: 4a6509145d4b963543b11f641e118e69299daef6e1083f93cd1d586618924e61
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.1219753110
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3704026/
  accessed_at: '2026-12-10T09:34:19.621856Z'
  support: supports
  summary: Primary UW101 SprB/cell imaging and whole-cell energetic perturbation;
    Original PMC HTML
  snapshot_sha256: 93af52f1c65c31a94bfff2b6618f1aa3584c6912dd4e429a4178c87549f91baf
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3001443
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8986121/
  accessed_at: '2026-12-10T10:06:53.953095Z'
  support: supports
  summary: Primary CJ1827 GldL mutations and energetic perturbations distinguish SprB
    secretion from motion; Original PMC HTML
  snapshot_sha256: 3aac2216125af98f48a97a32bcad1e13a2aca0eedf3931d234aadc7c0d381665
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1126/sciadv.abq0619
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9946355/
  accessed_at: '2026-12-10T10:08:14.726100Z'
  support: supports
  summary: Primary DZ2 CglB deletion, adhesin localization, complex tracking and bead
    transport; Glt-dependent retention is distinct from surface export; Original PMC
    HTML
  snapshot_sha256: 16a63f6fb28eb8309e6903c9a257301d5154feb2890e039d7782a867359fb462
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/JB.186.18.6168-6178.2004
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC515175/
  accessed_at: '2026-12-10T10:16:02.688316Z'
  support: supports
  summary: Primary DK1622 AglZ markerless deletion and fusion complementation, with
    isolated-cell time-lapse observations; Original PMC HTML
  snapshot_sha256: b0691e87c5fe040521f6e4d38c09a957623db5a2eda83b6cbc7d5257be05707e
- evidence_id: source-6
  kind: database
  reference: source:uniprot:Q1D823-json
  locator: https://rest.uniprot.org/uniprotkb/Q1D823.json
  accessed_at: '2026-12-10T10:06:10.221874Z'
  support: context_only
  summary: Native DK1622 AglZ taxon/proteome and entry/sequence versions; partial-domain
    cross-references are not whole-protein identities; Original public API JSON
  snapshot_sha256: 0b6f9d482d0ea80f90594817a1df3744e2d6436b33a9d8a9a777c2d78ef9cf65
- evidence_id: source-7
  kind: database
  reference: source:uniprot:fjohnsoniae-motors-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T10:12:16.480087Z'
  support: context_only
  summary: Native UW101 SprB is an unreviewed reference entry; motor cross-references
    provide component context; Original public API JSON
  snapshot_sha256: f0c319e75a220a946366382a71b3738e6c32ab6d8f65297e761329e9ce1ddfaf
- evidence_id: source-8
  kind: database
  reference: source:uniprot:cglB-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T10:12:16.185228Z'
  support: context_only
  summary: 'Context only: retrieved CglB candidates are DK1622-associated and do not
    establish the DZ2 experimental sequence; Original public API JSON'
  snapshot_sha256: 3f1d2203d5a918a1f3698a3966511896085a98f896dac0ec6fa8da65ce08da6f
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:vincent2022-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2878/8986121/8eebd632a5bb/pbio.3001443.g004.jpg
  accessed_at: '2026-12-10T10:13:15.729952Z'
  support: supports
  summary: Inspected GldL E49A/E59A perturbations distinguish surface SprB from moving
    SprB; nonadherent cells have no velocity measurement; Original source figure JPEG
  snapshot_sha256: 0458ffcba8a899133dfdf5ddba771524b88af7a59e8f43231d090dc9da053583
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:islam2023-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fc3e/9946355/eb198e29dd8d/sciadv.abq0619-f5.jpg
  accessed_at: '2026-12-10T10:13:15.591455Z'
  support: supports
  summary: Inspected persistent AglZ-YFP complex traffic and loss of CglB-dependent
    adhesion/bead transport; Original source figure JPEG
  snapshot_sha256: 6b66c16da8be8c3984b339ba56e12a1a319e927b645d3b01a4dfcc731c7441ce
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:yang2004-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c42e/515175/4f23b20f1b89/zjb0180440240003.jpg
  accessed_at: '2026-12-10T10:18:14.507557Z'
  support: supports
  summary: Inspected DK1622 colony-edge deletion/complementation phenotypes; colony
    area is not alone a single-cell mechanism assay; Original source figure JPEG
  snapshot_sha256: e770662831d49d58bc3c63a6fdad24b9a4cf9eb9f64d777f360c1b599d854d5a
assessments:
- assessment_id: flavobacterium-secretion
  area: graph
  topic: GldLM energetics, secretion and motion
  outcome: supported
  summary: gliding_surface_motility separates gldlm_motor -> sprb_surface_presentation
    from gldlm_motor -> sprb_surface_motion. CJ1827 GldL E49A/E59A perturbations distinguish
    surface presence from motion; nonadherent cells have no velocity measurement.
    PMF/conformational assays support the energetic branch without establishing a
    universal voltage exclusion, proton stoichiometry or precise torque-transmission
    hardware.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-3
  - source-9
- assessment_id: sprb-coupling
  area: evidence
  topic: Moving adhesins versus net cell displacement
  outcome: supported
  summary: SprB perturbations and UW101 live-cell trajectories support the adhesin/coupling
    branch. sprb_surface_motion and sprb_substratum_coupling contribute separately
    to flavobacterial_gliding. Motion on nontranslocating cells prevents a sufficient-cause
    interpretation. Rear-directed substrate-stationary signals support the mechanical
    interpretation, without certifying a rigid helical rail.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-2
  - source-1
- assessment_id: aglz-genetics
  area: evidence
  topic: Native DK1622 AglZ and engineered complementation
  outcome: supported
  summary: In gliding_myxococcus_adhesion_coupling, aglz contributes to myxococcus_gliding
    using DK1622 markerless deletion, isolated-cell observations and aglZ-his6 complementation.
    Native Q1D823 is not the complementation or fluorescent fusion. Colony area alone
    is not treated as a mechanism measurement; social motility persists in the deletion
    background.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-5
  - source-11
  - source-6
- assessment_id: cglb-traction
  area: graph
  topic: DZ2 complex traffic and productive coupling
  outcome: supported
  summary: cglb enables myxococcus_substratum_coupling; agl_glt_traffic contributes
    conditionally to movement. DZ2 CglB deletion preserves complex traffic while preventing
    anchoring and motility. Hard-agar, chitosan-TIRF and immobilized-cell bead experiments
    are distinguished. Bead transport supports coupling but is not a cell-propulsion
    assay; failed CglB fluorescent fusions are not treated as native reporters.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-4
  - source-10
- assessment_id: cglb-retention
  area: scope
  topic: Retention versus surface export
  outcome: supported
  summary: glt_om_platform contributes to cglb_cell_retention, which permissively
    contributes to coupling. Mutant fractionation supports GltA/B/K-dependent retention;
    triple-mutant accessibility demonstrates that GltABH is not the established export
    pore. Heterologous pulldown supports aggregate association, with unstable/degraded
    GltC distinguished from an intact atomic structure.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-4
- assessment_id: native-grounding
  area: grounding
  topic: Whole proteins, domains and strain boundaries
  outcome: supported
  summary: Native SprB A1E5U5 is explicitly unreviewed UW101 taxon 376686/proteome
    UP000006694, entry 83/sequence 1. Q1D823 is reviewed DK1622 taxon 246197/proteome
    UP000002402, entry 124/sequence 1. Domain/repeat cross-references are not promoted
    to full-protein identities. GldLM/Glt aggregates retain reviewed label-only scope.
    Selected CglB candidates do not establish the DZ2 experimental sequence. PMF retains
    the existing proposal-backed mapping.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-7
  - source-6
  - source-8
- assessment_id: prediction-boundary
  area: scope
  topic: Mechanism versus predicted capability
  outcome: supported
  summary: The old genome-complement prediction edge is removed from causal_graphs.
    A gene complement or T9SS presence does not establish expression, substrate coupling
    or observed gliding. The open discussion records unresolved hardware and other
    lineages without presenting the representative graphs as exhaustive.
  target_ids:
  - METPO:1000706
  evidence_ids:
  - source-2
  - source-3
  - source-4
findings: []
actions: []
limitations:
- Curator self-review only; no new human approval or corpus-wide scientific completion
  is implied.
- Representative bacterial mechanisms, not exhaustive coverage of all microbial gliding
  systems. Complete motor-to-adhesin hardware, alternative adhesins and the CglB surface-export
  route remain open.
- DK1622, DZ2 and UW101-derived backgrounds are not assumed sequence-identical. The
  native protein examples anchor only their stated experimental branches.
- Full-length GltC was unstable in the heterologous pulldown. The graph does not infer
  intact atomic contacts, stoichiometry, a specific adhesin ligand, or a resolved
  activation cycle.
- Raw movies, quantitative datasets, NMR spectra and structural experimental data
  were not independently reanalyzed. Figures and relevant source text were inspected.
- The earlier Falcon output is a discovery input, not primary experimental evidence.
  No paid provider call was launched.
- Source payloads remain private with individual hashes, rights and actual publication
  receipts. Pending Drive items are not claimed shared.
- Definition, mapping status, older record-level citations and the older species example
  are outside the new scientific graph assessment. Earlier corpus findings are not
  closed by this review.
links:
- research/gliding-causal-curation-2026-12-10.md
- research/gliding-causal-sources-2026-12-10.json
- research/traits/morphology/gliding-deep-research-falcon.md
- history/records/gliding/2026-12-10T102954Z-codex-2a803f.yaml
tags:
- microbiology
- gliding
- causal-graphs
```
