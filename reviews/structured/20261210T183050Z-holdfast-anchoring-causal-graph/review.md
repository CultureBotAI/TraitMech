# Holdfast cell anchoring and surface attachment

- Review: 20261210T183050Z-holdfast-anchoring-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T18:08:37Z
- Finished UTC: 2026-12-10T18:30:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative anchoring mechanism distinguishes protein localization, cell-associated matrix, external surface attachment and the morphology trait.

## Scope And Provenance

All 11 nodes and 10 edges, two native protein references and the new sequence/chemistry discussion.

Selection: A microbial surface-structure graph that conflated biofilm formation with holdfast production and anchoring.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3b89a8e81566bbd2885a808c0817343ab2d394be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000184 | data/traits/morphology/holdfast.yaml | maintained | holdfast |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-graphs | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-predicate-domains | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-snippets | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-uniprot | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| ground-nodes | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| ground-predicates | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-proposals | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| check-biolink-coverage | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-pages | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-priority-dashboard | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-discussions-data | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| validate-history | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| validate-products | passed | True | traitmech:000184 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000184 | Twelve new excerpts match inspected primary or native identity sources. Graph, predicate, snippet, protein and unapplied-grounding checks pass. One initially short excerpt was corrected before application. |
| Full repository QC | passed | True | traitmech:000184 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### HfaB-dependent HfaA/HfaD localization

graph: supported. Targets: traitmech:000184.

In holdfast_polar_adhesion_sketch, edges 0–1 link holdfast_attachment_protein_hfab, holdfast_hfaa_hfad_localization and holdfast_outer_membrane. Tagged fractionation compares outer membrane, inner membrane and periplasm with controls. Induced HfaA/HfaD accumulate in the periplasm in the hfaB mutant; native-expression signals are undetectable, possibly from degradation. The represented dependence does not establish purified-channel transport, direct HfaB–substrate binding or native kinetics. The broad effect predicate avoids process-only regulation semantics.

### HfaABD contributions to matrix retention

graph: supported. Targets: traitmech:000184.

Edges 2–4 connect HfaB/HfaA/HfaD to holdfast_cell_anchoring. Nonpolar CB15 deletions and native-promoter complementation support causality. Short-term attachment and cell-associated lectin are reduced, with partial phenotypes; the double hfaA hfaD mutant is less affected than hfaB. An additional HfaB function remains unresolved. Self-association and high-molecular-weight material do not establish a direct HfaA–HfaD heteropolymer, and their co-immunoprecipitation did not detect a significant interaction. No fixed complex stoichiometry or essential HfaC role is encoded.

### Context-dependent HfaE contribution

graph: supported. Targets: traitmech:000184.

Edge 5 connects holdfast_attachment_protein_hfae to anchoring. Deletion and in-trans complementation in C. crescentus and H. baltica support cell retention after glass washing. Planktonic rosettes are comparatively preserved; H. baltica improves with longer incubation. HfaE localization depends on HfaABD and HfsDAB but not HfsG. These dependencies do not establish direct HfaB secretion of HfaE. Heat/SDS resistance suggests aggregation, not proven amyloid structure. The unavailable supplement prevents independent exact-stock confirmation.

### Anchoring, physical matrix and external attachment

graph: supported. Targets: traitmech:000184.

Edges 6–9 connect holdfast_cell_anchoring, holdfast_attached_matrix, holdfast_cell_pole, holdfast_surface_attachment and holdfast_trait. The output is the cell-associated state of pre-existing matrix, not de novo synthesis. The pole includes the stalk tip in the represented cells. Washed mutant cells can separate from material still attached to glass, so polymer adhesion alone does not establish cell anchoring. Matrix participation in surface attachment and realization of the morphology trait are explicit mechanistic/compositional interpretations. The former biofilm-to-holdfast direction is removed; full biofilm development is outside scope.

### CB15 native references and family/domain scope

grounding: supported. Targets: traitmech:000184.

P27342 is reviewed entry 105/sequence 3, hfaA/CC_2628; P27343 is reviewed entry 128/sequence 2, hfaB/CC_2629. Both map to native CB15 taxon 190650 and UP000001816. They are sequence references, not independent experimental-stock or construct sequencing. P27343 retains an older putative transcription-activator recommended name; that annotation does not supply a regulatory mechanism. IPR049851/861/860 are whole HfaA/B/D families. IPR059261 is a DUF8217 domain, so whole HfaE remains reviewed label-only. GO identities describe compartments, not experimental causality.

### Sequence discrepancies and incomplete biogenesis

scope: supported. Targets: traitmech:000184.

Q45977 HfaD is 303 residues with initiation/frameshift cautions while Hardy2010 discusses 415 residues. Unreviewed CC_2639 Q9A530 is 309 residues whereas the 2022 alignment reports 304; exact experimental stock matching is unresolved. Neither becomes an experimental protein example. Direct anchor linkage, additional HfaB function and independently supported synthesis/export steps remain an open discussion. Existing definition, hierarchy, canonical examples and legacy record-level evidence, including Hershey2019 composition, are preserved outside this graph review. Historical discussion anchors remain valid because the graph ID is retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.00273-22; https://pmc.ncbi.nlm.nih.gov/articles/PMC9664946/ | supports | Main scientific text and captions 1–8 inspected for HfaE deletion/complementation, cell retention versus matrix adhesion, localization dependencies and species/time effects. Supplement including strain TableS1 unavailable; exact experimental stock matches remain unresolved.; Original PMC publisher-article HTML; timing basis: File completion mtime from observed successful curl download |
| source-2 | doi:10.1111/j.1365-2958.2010.07106.x; https://pmc.ncbi.nlm.nih.gov/articles/PMC2908716/ | supports | Main scientific text, Tables 1–4 and captions 1–10 inspected for CB15 mutant/complementation, fractionation, localization and interaction limits. Bibliography, supplements, movies and raw data not independently analyzed.; Original PMC author-manuscript HTML; timing basis: File completion mtime from observed successful curl download |
| source-3 | source:uniprot:P27342-json; https://rest.uniprot.org/uniprotkb/P27342.json | context_only | Accession, taxon, entry/sequence versions, native names, sequence cautions and proteome context inspected. P27342/P27343 serve as CB15 sequence references; Q45977/Q9A530 query results expose unresolved HfaD/HfaE matches and are not added as experimental examples. Identity does not independently sequence experimental stocks.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-4 | source:uniprot:P27343-json; https://rest.uniprot.org/uniprotkb/P27343.json | context_only | Accession, taxon, entry/sequence versions, native names, sequence cautions and proteome context inspected. P27342/P27343 serve as CB15 sequence references; Q45977/Q9A530 query results expose unresolved HfaD/HfaE matches and are not added as experimental examples. Identity does not independently sequence experimental stocks.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-5 | source:interpro:IPR049851-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR049851/ | context_only | Identifier, name, active status where supplied and semantic scope inspected. HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell pole and outer membrane name compartments. These sources ground identities, not experimental causal claims.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-6 | source:interpro:IPR049861-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR049861/ | context_only | Identifier, name, active status where supplied and semantic scope inspected. HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell pole and outer membrane name compartments. These sources ground identities, not experimental causal claims.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-7 | source:interpro:IPR049860-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR049860/ | context_only | Identifier, name, active status where supplied and semantic scope inspected. HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell pole and outer membrane name compartments. These sources ground identities, not experimental causal claims.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-8 | source:interpro:IPR059261-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR059261/ | context_only | Identifier, name, active status where supplied and semantic scope inspected. HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell pole and outer membrane name compartments. These sources ground identities, not experimental causal claims.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-9 | source:quickgo:GO-0060187-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0060187 | context_only | Identifier, name, active status where supplied and semantic scope inspected. HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell pole and outer membrane name compartments. These sources ground identities, not experimental causal claims.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-10 | source:quickgo:GO-0009279-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0009279 | context_only | Identifier, name, active status where supplied and semantic scope inspected. HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell pole and outer membrane name compartments. These sources ground identities, not experimental causal claims.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-11 | source:uniprot:Caulobacter-CB15-hfa-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A190650%29+AND+%28gene_exact%3AhfaA+OR+gene_exact%3AhfaB+OR+gene_exact%3AhfaD+OR+gene_exact%3AhfaE+OR+gene_exact%3ACC_2639%29&amp;format=json&amp;size=25 | context_only | Accession, taxon, entry/sequence versions, native names, sequence cautions and proteome context inspected. P27342/P27343 serve as CB15 sequence references; Q45977/Q9A530 query results expose unresolved HfaD/HfaE matches and are not added as experimental examples. Identity does not independently sequence experimental stocks.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-12 | source:pmc:chepkwony2022-holdfast-f002-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4858/9664946/91614d83bf27/jb.00273-22-f002.jpg | supports | This exact figure visually inspected with its legend and Methods. Chepkwony Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-13 | source:pmc:chepkwony2022-holdfast-f003-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4858/9664946/0d5a34ac3dbc/jb.00273-22-f003.jpg | supports | This exact figure visually inspected with its legend and Methods. Chepkwony Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-14 | source:pmc:chepkwony2022-holdfast-f005-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4858/9664946/2004db80a075/jb.00273-22-f005.jpg | supports | This exact figure visually inspected with its legend and Methods. Chepkwony Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-15 | source:pmc:hardy2010-holdfast-f1-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f1d3/2908716/59c6f7874719/nihms218909f1.jpg | supports | This exact figure visually inspected with its legend and Methods. Chepkwony Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-16 | source:pmc:hardy2010-holdfast-f10-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f1d3/2908716/2b780b424216/nihms218909f10.jpg | supports | This exact figure visually inspected with its legend and Methods. Chepkwony Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-17 | source:uniprot-proteomes:UP000001816-json; https://rest.uniprot.org/proteomes/UP000001816.json | context_only | Reused original with unchanged acquisition provenance. Native CB15 proteome context or broad Biolink effect semantics support identity/representation, not independent experimental causality.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-18 | source:biolink:affects_likelihood_of-documentation-html; https://biolink.github.io/biolink-model/affects_likelihood_of/ | context_only | Reused original with unchanged acquisition provenance. Native CB15 proteome context or broad Biolink effect semantics support identity/representation, not independent experimental causality.; Original official documentation HTML; timing basis: HTTP retrieval completion |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative Caulobacter anchoring, with HfaE comparative evidence from H. baltica. Universal necessity, fixed force thresholds, complete biosynthesis/export chemistry, direct protein–polysaccharide linkage and proven amyloid architecture are not established.
- Only the stated main scientific text, tables and five selected figure images were inspected. Raw data, supplements, unlisted figures and videos were not independently analyzed. Exact 2022 stock identities and HfaD/HfaE sequence reconciliation remain unresolved.
- Native protein examples are reference sequences; historical strains and tagged or induced experimental preparations are distinguished.
- Eighteen originals and receipts verified: 0 shared through Drive and 18 durable imports with publication pending. Reused proteome/predicate sources retain original acquisition times. Failed and challenge responses are excluded.
- One initially short excerpt was corrected before guarded application. The history scaffolder defaulted the actor name incorrectly; a separate append-only correction identifies codex and leaves the original history unchanged.
- Unchanged record-level evidence, definition, mapping status and canonical examples are outside this mechanism review. Library/full-text access failures do not establish global source absence.
- No paid research call, author contact or access-control bypass. Passing validators does not establish scientific coverage of unselected records.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T183050Z-holdfast-anchoring-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Holdfast cell anchoring and surface attachment
started_at: '2026-12-10T18:08:37Z'
finished_at: '2026-12-10T18:30:50Z'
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
summary: A representative anchoring mechanism distinguishes protein localization,
  cell-associated matrix, external surface attachment and the morphology trait.
source:
  git_revision: 3b89a8e81566bbd2885a808c0817343ab2d394be
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/holdfast.yaml
    sha256: 8a4d51c9e2f3c6c7c0e115b1756b1239799eefe0cb748f9c2748a62424d5fbad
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
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: history/records/holdfast/2026-12-10T181555Z-claude-code-b70fe6.yaml
    sha256: 5c686e2b94c3e47c507f841004a431e8724dba9c479dd70a0a2227ee8368d59f
    role: context
  - path: history/records/holdfast/2026-12-10T181633Z-codex-00fcdc.yaml
    sha256: d08ef479d755b6559dfb7116473d90292c73f04795e8ae1c09d9b889ce49a193
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/holdfast-causal-curation-2026-12-10.md
    sha256: 2ac06f05a20daacf2c165039ceeeb7f65631d599c71a573dab00bcc735546355
    role: context
  - path: research/holdfast-causal-sources-2026-12-10.json
    sha256: d70f8da5b1dbc4ab261b01b88eef21b4fcab786e9ff9e2177dc6a7264063d757
    role: context
  - path: research/process-regulation-causal-sources-2026-12-10.json
    sha256: cde199267bb153d047524cc30c77aa140949a5de12af59f6f272bebb540d81f1
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All 11 nodes and 10 edges, two native protein references and the new
    sequence/chemistry discussion.
  selection: A microbial surface-structure graph that conflated biofilm formation
    with holdfast production and anchoring.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000184
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other records and independent re-adjudication of unchanged definition,
      hierarchy, canonical examples and record-level evidence
    reason: Outside this graph-focused observation.
targets:
- target_id: traitmech:000184
  path: data/traits/morphology/holdfast.yaml
  label: holdfast
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/holdfast.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just audit-uniprot --merge-existing --accession P27342 --accession P27343
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000184
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: Twelve new excerpts match inspected primary or native identity sources.
    Graph, predicate, snippet, protein and unapplied-grounding checks pass. One initially
    short excerpt was corrected before application.
  target_ids:
  - traitmech:000184
  command: uv run python .temp/causal-20261210/check_holdfast_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000184
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.00273-22
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9664946/
  accessed_at: '2026-12-10T18:02:00Z'
  support: supports
  summary: 'Main scientific text and captions 1–8 inspected for HfaE deletion/complementation,
    cell retention versus matrix adhesion, localization dependencies and species/time
    effects. Supplement including strain TableS1 unavailable; exact experimental stock
    matches remain unresolved.; Original PMC publisher-article HTML; timing basis:
    File completion mtime from observed successful curl download'
  snapshot_sha256: e242d432c5d59ad3231cae8a8ac81a1576163aa8e3a7db2612966e87e944f250
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2010.07106.x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2908716/
  accessed_at: '2026-12-10T18:02:17Z'
  support: supports
  summary: 'Main scientific text, Tables 1–4 and captions 1–10 inspected for CB15
    mutant/complementation, fractionation, localization and interaction limits. Bibliography,
    supplements, movies and raw data not independently analyzed.; Original PMC author-manuscript
    HTML; timing basis: File completion mtime from observed successful curl download'
  snapshot_sha256: 0d124db1a7d419e86490502619d14eadb5a9281923bbd96e8f906e69a0815ae5
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P27342-json
  locator: https://rest.uniprot.org/uniprotkb/P27342.json
  accessed_at: '2026-12-10T18:06:31Z'
  support: context_only
  summary: 'Accession, taxon, entry/sequence versions, native names, sequence cautions
    and proteome context inspected. P27342/P27343 serve as CB15 sequence references;
    Q45977/Q9A530 query results expose unresolved HfaD/HfaE matches and are not added
    as experimental examples. Identity does not independently sequence experimental
    stocks.; Original native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 6f976bfbc0c82d4a8c9f8e0326adab49304643e244101676143405aff23fab9f
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P27343-json
  locator: https://rest.uniprot.org/uniprotkb/P27343.json
  accessed_at: '2026-12-10T18:06:31Z'
  support: context_only
  summary: 'Accession, taxon, entry/sequence versions, native names, sequence cautions
    and proteome context inspected. P27342/P27343 serve as CB15 sequence references;
    Q45977/Q9A530 query results expose unresolved HfaD/HfaE matches and are not added
    as experimental examples. Identity does not independently sequence experimental
    stocks.; Original native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 471509f82d6fcbf99ed2cfc7fb51b4d71d948b7bb440d9241028faf7392afd88
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR049851-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR049851/
  accessed_at: '2026-12-10T18:06:31Z'
  support: context_only
  summary: 'Identifier, name, active status where supplied and semantic scope inspected.
    HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell
    pole and outer membrane name compartments. These sources ground identities, not
    experimental causal claims.; Original native ontology API JSON; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 44cc0a99b3fedbc92f254aab3f149477ed1531209410ac2a18bb5745c0fed1a7
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR049861-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR049861/
  accessed_at: '2026-12-10T18:06:49Z'
  support: context_only
  summary: 'Identifier, name, active status where supplied and semantic scope inspected.
    HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell
    pole and outer membrane name compartments. These sources ground identities, not
    experimental causal claims.; Original native ontology API JSON; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: c967c93ed6c1e2a9da4681f3da86c9456031b183ba37e897d82fc343e3941fe4
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR049860-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR049860/
  accessed_at: '2026-12-10T18:06:50Z'
  support: context_only
  summary: 'Identifier, name, active status where supplied and semantic scope inspected.
    HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell
    pole and outer membrane name compartments. These sources ground identities, not
    experimental causal claims.; Original native ontology API JSON; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: e061aa4e8093f43d4b48452cd4d9d19d157b097f5ccb7cb15d3c733fcaea7ec9
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR059261-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR059261/
  accessed_at: '2026-12-10T18:06:50Z'
  support: context_only
  summary: 'Identifier, name, active status where supplied and semantic scope inspected.
    HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell
    pole and outer membrane name compartments. These sources ground identities, not
    experimental causal claims.; Original native ontology API JSON; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 87e18e8213f4c12108f384d77c59eb0df4fb884255e3cdaef8dc8982a3dc55da
- evidence_id: source-9
  kind: database
  reference: source:quickgo:GO-0060187-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0060187
  accessed_at: '2026-12-10T18:07:06Z'
  support: context_only
  summary: 'Identifier, name, active status where supplied and semantic scope inspected.
    HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell
    pole and outer membrane name compartments. These sources ground identities, not
    experimental causal claims.; Original native ontology API JSON; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 423a8639beadf81286b71a8a7554f13d4f6e57cdf32660e802c25c3575d12a62
- evidence_id: source-10
  kind: database
  reference: source:quickgo:GO-0009279-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0009279
  accessed_at: '2026-12-10T18:07:06Z'
  support: context_only
  summary: 'Identifier, name, active status where supplied and semantic scope inspected.
    HfaABD family identifiers are distinguished from the partial DUF8217 domain; cell
    pole and outer membrane name compartments. These sources ground identities, not
    experimental causal claims.; Original native ontology API JSON; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 89d5944db9abfd27d0b3ee960a1a96c3bf83cfac5d86c7b491135b3ddcf69d19
- evidence_id: source-11
  kind: database
  reference: source:uniprot:Caulobacter-CB15-hfa-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28taxonomy_id%3A190650%29+AND+%28gene_exact%3AhfaA+OR+gene_exact%3AhfaB+OR+gene_exact%3AhfaD+OR+gene_exact%3AhfaE+OR+gene_exact%3ACC_2639%29&format=json&size=25
  accessed_at: '2026-12-10T18:05:26Z'
  support: context_only
  summary: 'Accession, taxon, entry/sequence versions, native names, sequence cautions
    and proteome context inspected. P27342/P27343 serve as CB15 sequence references;
    Q45977/Q9A530 query results expose unresolved HfaD/HfaE matches and are not added
    as experimental examples. Identity does not independently sequence experimental
    stocks.; Original native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 2dce119a8695c91ff3c3e9969779434659fcd73fd3a84950038e1724450b3883
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:chepkwony2022-holdfast-f002-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4858/9664946/91614d83bf27/jb.00273-22-f002.jpg
  accessed_at: '2026-12-10T18:04:42Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods. Chepkwony
    Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover
    anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure
    visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: d1bf063f7a14a8b1520c2b21b82ad8489fbdf2f3d8b93984d594c2d31799b5f6
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:chepkwony2022-holdfast-f003-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4858/9664946/0d5a34ac3dbc/jb.00273-22-f003.jpg
  accessed_at: '2026-12-10T18:04:42Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods. Chepkwony
    Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover
    anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure
    visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: f18601404b77e63e07c608d5b86eb14a0bf9a7e56b9272625d78bbc4fa09d4d4
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:chepkwony2022-holdfast-f005-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4858/9664946/2004db80a075/jb.00273-22-f005.jpg
  accessed_at: '2026-12-10T18:05:02Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods. Chepkwony
    Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover
    anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure
    visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 7e7b9308217f61ced26e92f54fdfa12ddf444dd5c1ed5ea92efb55bd701b5231
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:hardy2010-holdfast-f1-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f1d3/2908716/59c6f7874719/nihms218909f1.jpg
  accessed_at: '2026-12-10T18:05:22Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods. Chepkwony
    Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover
    anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure
    visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 5ab8c295b3034124d51d6bfb413b84b3fbf2aa1a08f122e0737729bbeda91719
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:hardy2010-holdfast-f10-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f1d3/2908716/2b780b424216/nihms218909f10.jpg
  accessed_at: '2026-12-10T18:05:22Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods. Chepkwony
    Figures 2/3/5 cover rescue, retention and localization; Hardy Figures 1/10 cover
    anchoring rescue and compartment partitioning. No raw-data reanalysis or unlisted-figure
    visual review.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: cf3f53c88c38885f704cdc805b0f8f4bcc7c69e9a14c55714606986ac33496d9
- evidence_id: source-17
  kind: database
  reference: source:uniprot-proteomes:UP000001816-json
  locator: https://rest.uniprot.org/proteomes/UP000001816.json
  accessed_at: '2026-12-10T17:39:27Z'
  support: context_only
  summary: 'Reused original with unchanged acquisition provenance. Native CB15 proteome
    context or broad Biolink effect semantics support identity/representation, not
    independent experimental causality.; Original UniProt API response; timing basis:
    HTTP retrieval completion'
  snapshot_sha256: 38f6cb656012430167d7d61e6576436436d3950ee9c636c720204661b1218cfe
- evidence_id: source-18
  kind: database
  reference: source:biolink:affects_likelihood_of-documentation-html
  locator: https://biolink.github.io/biolink-model/affects_likelihood_of/
  accessed_at: '2026-12-10T16:51:21Z'
  support: context_only
  summary: 'Reused original with unchanged acquisition provenance. Native CB15 proteome
    context or broad Biolink effect semantics support identity/representation, not
    independent experimental causality.; Original official documentation HTML; timing
    basis: HTTP retrieval completion'
  snapshot_sha256: 58eee94a09db8b3106cc2950ab31f66dad390f70635c7150335f46b2d896e8da
assessments:
- assessment_id: localization
  area: graph
  topic: HfaB-dependent HfaA/HfaD localization
  outcome: supported
  summary: In holdfast_polar_adhesion_sketch, edges 0–1 link holdfast_attachment_protein_hfab,
    holdfast_hfaa_hfad_localization and holdfast_outer_membrane. Tagged fractionation
    compares outer membrane, inner membrane and periplasm with controls. Induced HfaA/HfaD
    accumulate in the periplasm in the hfaB mutant; native-expression signals are
    undetectable, possibly from degradation. The represented dependence does not establish
    purified-channel transport, direct HfaB–substrate binding or native kinetics.
    The broad effect predicate avoids process-only regulation semantics.
  target_ids:
  - traitmech:000184
  evidence_ids:
  - source-2
  - source-16
  - source-10
  - source-18
- assessment_id: abd-anchoring
  area: graph
  topic: HfaABD contributions to matrix retention
  outcome: supported
  summary: Edges 2–4 connect HfaB/HfaA/HfaD to holdfast_cell_anchoring. Nonpolar CB15
    deletions and native-promoter complementation support causality. Short-term attachment
    and cell-associated lectin are reduced, with partial phenotypes; the double hfaA
    hfaD mutant is less affected than hfaB. An additional HfaB function remains unresolved.
    Self-association and high-molecular-weight material do not establish a direct
    HfaA–HfaD heteropolymer, and their co-immunoprecipitation did not detect a significant
    interaction. No fixed complex stoichiometry or essential HfaC role is encoded.
  target_ids:
  - traitmech:000184
  evidence_ids:
  - source-2
  - source-15
- assessment_id: e-anchoring
  area: graph
  topic: Context-dependent HfaE contribution
  outcome: supported
  summary: Edge 5 connects holdfast_attachment_protein_hfae to anchoring. Deletion
    and in-trans complementation in C. crescentus and H. baltica support cell retention
    after glass washing. Planktonic rosettes are comparatively preserved; H. baltica
    improves with longer incubation. HfaE localization depends on HfaABD and HfsDAB
    but not HfsG. These dependencies do not establish direct HfaB secretion of HfaE.
    Heat/SDS resistance suggests aggregation, not proven amyloid structure. The unavailable
    supplement prevents independent exact-stock confirmation.
  target_ids:
  - traitmech:000184
  evidence_ids:
  - source-1
  - source-12
  - source-13
  - source-14
- assessment_id: structure-and-trait
  area: graph
  topic: Anchoring, physical matrix and external attachment
  outcome: supported
  summary: Edges 6–9 connect holdfast_cell_anchoring, holdfast_attached_matrix, holdfast_cell_pole,
    holdfast_surface_attachment and holdfast_trait. The output is the cell-associated
    state of pre-existing matrix, not de novo synthesis. The pole includes the stalk
    tip in the represented cells. Washed mutant cells can separate from material still
    attached to glass, so polymer adhesion alone does not establish cell anchoring.
    Matrix participation in surface attachment and realization of the morphology trait
    are explicit mechanistic/compositional interpretations. The former biofilm-to-holdfast
    direction is removed; full biofilm development is outside scope.
  target_ids:
  - traitmech:000184
  evidence_ids:
  - source-2
  - source-1
  - source-13
  - source-9
- assessment_id: native-identity
  area: grounding
  topic: CB15 native references and family/domain scope
  outcome: supported
  summary: P27342 is reviewed entry 105/sequence 3, hfaA/CC_2628; P27343 is reviewed
    entry 128/sequence 2, hfaB/CC_2629. Both map to native CB15 taxon 190650 and UP000001816.
    They are sequence references, not independent experimental-stock or construct
    sequencing. P27343 retains an older putative transcription-activator recommended
    name; that annotation does not supply a regulatory mechanism. IPR049851/861/860
    are whole HfaA/B/D families. IPR059261 is a DUF8217 domain, so whole HfaE remains
    reviewed label-only. GO identities describe compartments, not experimental causality.
  target_ids:
  - traitmech:000184
  evidence_ids:
  - source-3
  - source-4
  - source-17
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: deferred-boundaries
  area: scope
  topic: Sequence discrepancies and incomplete biogenesis
  outcome: supported
  summary: Q45977 HfaD is 303 residues with initiation/frameshift cautions while Hardy2010
    discusses 415 residues. Unreviewed CC_2639 Q9A530 is 309 residues whereas the
    2022 alignment reports 304; exact experimental stock matching is unresolved. Neither
    becomes an experimental protein example. Direct anchor linkage, additional HfaB
    function and independently supported synthesis/export steps remain an open discussion.
    Existing definition, hierarchy, canonical examples and legacy record-level evidence,
    including Hershey2019 composition, are preserved outside this graph review. Historical
    discussion anchors remain valid because the graph ID is retained.
  target_ids:
  - traitmech:000184
  evidence_ids:
  - source-2
  - source-1
  - source-11
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative Caulobacter anchoring, with HfaE comparative evidence from H. baltica.
  Universal necessity, fixed force thresholds, complete biosynthesis/export chemistry,
  direct protein–polysaccharide linkage and proven amyloid architecture are not established.
- Only the stated main scientific text, tables and five selected figure images were
  inspected. Raw data, supplements, unlisted figures and videos were not independently
  analyzed. Exact 2022 stock identities and HfaD/HfaE sequence reconciliation remain
  unresolved.
- Native protein examples are reference sequences; historical strains and tagged or
  induced experimental preparations are distinguished.
- 'Eighteen originals and receipts verified: 0 shared through Drive and 18 durable
  imports with publication pending. Reused proteome/predicate sources retain original
  acquisition times. Failed and challenge responses are excluded.'
- One initially short excerpt was corrected before guarded application. The history
  scaffolder defaulted the actor name incorrectly; a separate append-only correction
  identifies codex and leaves the original history unchanged.
- Unchanged record-level evidence, definition, mapping status and canonical examples
  are outside this mechanism review. Library/full-text access failures do not establish
  global source absence.
- No paid research call, author contact or access-control bypass. Passing validators
  does not establish scientific coverage of unselected records.
links:
- research/holdfast-causal-curation-2026-12-10.md
- research/holdfast-causal-sources-2026-12-10.json
- history/records/holdfast/2026-12-10T181555Z-claude-code-b70fe6.yaml
- history/records/holdfast/2026-12-10T181633Z-codex-00fcdc.yaml
tags:
- microbiology
- holdfast
- Hfa
- cell-anchoring
- causal-graphs
```
