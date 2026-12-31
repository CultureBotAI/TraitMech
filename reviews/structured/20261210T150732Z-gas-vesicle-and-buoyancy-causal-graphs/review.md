# Gas-vesicle architecture and cellular buoyancy mechanism review

- Review: 20261210T150732Z-gas-vesicle-and-buoyancy-causal-graphs
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T14:17:09Z
- Finished UTC: 2026-12-10T15:07:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two representative graphs distinguish organelle structure from physiological flotation, correct a strain-specific protein misattribution and preserve experimental versus physical-inference limits.

## Scope And Provenance

All ten nodes and eleven edges in the gas-vesicle graph and all eight nodes and seven edges in the buoyancy graph, native protein examples, canonical context and added discussions. Existing definitions, hierarchy, mapping statuses and historical evidence remain unchanged.

Selection: Two coupled microbiological records selected after inspecting their current graph claims and shared primary evidence. Structural, genetic, aeration and flotation assays were evaluated in their actual organisms.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 2aa44d22a599f096b2da0049426b855efa53a12f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000070 | data/traits/morphology/gas_vesicle.yaml | maintained | gas vesicle |
| traitmech:000528 | data/traits/physiology/cellular_buoyancy.yaml | maintained | cellular buoyancy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000070, traitmech:000528 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| Original excerpts and isolated graph checks | passed | True | traitmech:000070, traitmech:000528 | All 24 new graph/protein excerpts match original article text or native API fields. Isolated graph, predicate, protein and unapplied-grounding checks pass. One unchanged old gas-vesicle record-level missing-excerpt warning remains; no new snippet warning remains. |
| Full repository QC | passed | True | traitmech:000070, traitmech:000528 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Shell construction and physical functions

graph: supported. Targets: traitmech:000070.

gas_vesicle_buoyancy distinguishes gvpa_protein, gas_vesicle_shell, water_exclusion, gas_exchange and lumen_maintenance. Selected narrow B. megaterium vesicles were produced from a heterologous operon in E. coli; this is not purified GvpA-only self-assembly. Luminal hydrophobicity and computed openings support physical inferences, not newly measured permeability. Seam, nucleation and ratcheting models are not promoted to directly observed assembly dynamics.

### Conditional GvpC reinforcement and collapse

graph: supported. Targets: traitmech:000070.

The gvpc_protein part_of gas_vesicle_shell and inhibits gas_vesicle_collapse edges are bounded by native cyanobacterial vesicles, stripping and recombinant re-addition. Repeat substitutions alter pressure curves; Figure S6 supplies purification controls, not proof of identical folding or binding constants. Docking direction and atomic contacts remain uncertain. Three re-additions and fitted intervals do not define universal thresholds. GvpC is not asserted necessary in the B. megaterium construction.

### Separate native identity from functional attribution

evidence: supported. Targets: traitmech:000070.

Mlouka studies PCC 7806/PCC 9354, not NIES-843. Current B0JPK6 is a valid NIES-843 GvpA reference but cannot inherit that experiment. The example is replaced and canonical species context qualified. Spontaneous insertions and rearrangements, gvpN polarity on gvpJ/gvpX, retained transcripts without detectable protein, unequal blot loading and absent rescue do not isolate accessory-protein mechanisms. Cryoenrichment may reflect survival rather than mutation frequency.

### Organelle-level buoyancy and physical interpretation

graph: supported. Targets: traitmech:000528.

gas_vesicles_confer_cellular_buoyancy links a gas-filled organelle through buoyancy_density_reduction to buoyancy_flotation and the trait. Native Serratia 39006 locus deletion and the W3110 locus/vector comparison support organelle-level flotation, not any individual Serratia protein. Density was not directly measured. Surface retention is not a single-cell velocity assay, biofilm-matrix demonstration or field competition result. Pressure removes visible vesicles; residual small bodies may resist or reform.

### Aeration and source-system separation

scope: supported. Targets: traitmech:000528.

Reduced aeration contributes to biogenesis conditionally on growth phase and regulatory background. Dissolved oxygen and a molecular sensor were not measured. The structural GvpA reference is explicitly cyanobacterial, distinct from the native Serratia locus evidence. Quorum, RsmA, GvrA and individual paralogue mechanisms were not expanded from supplements or ambiguous operon perturbations. Ramsay Figure 3 was inspected qualitatively at its small original resolution; numeric claims use the main text.

### Full family and whole-protein reference scope

grounding: supported. Targets: traitmech:000070, traitmech:000528.

Current reviewed P10397 (entry 88/sequence 3) and P09413 (83/1) both identify taxon 1166 Dolichospermum flosaquae and supply no reference proteome. Huber explicitly uses them for model/reference design; neither independently sequences the experimental stock. Recombinant tags, linker and repeat substitutions remain distinct. IPR047870 is the exact full GvpA family; IPR000638 is broader. IPR002003 is a repeat, not the complete GvpC identity, so GvpC retains a justified reviewed label-only grounding.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.186.8.2355-2365.2004; https://pmc.ncbi.nlm.nih.gov/articles/PMC412153/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-2 | doi:10.1016/j.cell.2023.01.041; https://pmc.ncbi.nlm.nih.gov/articles/PMC9994262/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-3 | doi:10.1073/pnas.1109169108; https://pmc.ncbi.nlm.nih.gov/articles/PMC3169117/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-4 | source:pmc:mlouka2004-zjb0080412000005-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3cdb/412153/b5c8e30200fc/zjb0080412000005.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |
| source-5 | source:pmc:mlouka2004-zjb0080412000006-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3cdb/412153/b6f324190f25/zjb0080412000006.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |
| source-6 | source:pmc:huber2023-gr2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/2239cd53e880/gr2.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |
| source-7 | source:pmc:huber2023-gr6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/7ca824272eab/gr6.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |
| source-8 | source:pmc:huber2023-figs6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/04facf1143da/figs6.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |
| source-9 | source:uniprot:P10397-json; https://rest.uniprot.org/uniprotkb/P10397.json | context_only | Current native identity and semantic scope inspected independently of functional evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka. P10397 and P09413 are named source references; experimental stocks and engineered constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638 is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.; Original API JSON |
| source-10 | source:uniprot:P09413-json; https://rest.uniprot.org/uniprotkb/P09413.json | context_only | Current native identity and semantic scope inspected independently of functional evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka. P10397 and P09413 are named source references; experimental stocks and engineered constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638 is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.; Original API JSON |
| source-11 | source:uniprot:B0JPK6-json; https://rest.uniprot.org/uniprotkb/B0JPK6.json | context_only | Current native identity and semantic scope inspected independently of functional evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka. P10397 and P09413 are named source references; experimental stocks and engineered constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638 is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.; Original API JSON |
| source-12 | source:interpro:IPR000638-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000638/ | context_only | Current native identity and semantic scope inspected independently of functional evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka. P10397 and P09413 are named source references; experimental stocks and engineered constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638 is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.; Original API JSON |
| source-13 | source:interpro:IPR047870-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR047870/ | context_only | Current native identity and semantic scope inspected independently of functional evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka. P10397 and P09413 are named source references; experimental stocks and engineered constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638 is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.; Original API JSON |
| source-14 | source:interpro:IPR002003-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002003/ | context_only | Current native identity and semantic scope inspected independently of functional evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka. P10397 and P09413 are named source references; experimental stocks and engineered constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638 is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.; Original API JSON |
| source-15 | source:pmc:ramsay2011-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/27e8/3169117/e511b1702626/pnas.1109169108fig02.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |
| source-16 | source:pmc:ramsay2011-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/27e8/3169117/19297defae0b/pnas.1109169108fig03.jpg | supports | Original figure visually inspected with its legend and main-text methods. The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative values are read from the main text, not independently measured from image pixels.; Original PMC figure JPEG |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative bacterial branches are assessed; archaeal assembly, complete accessory-protein requirements and ecological positioning require distinct evidence.
- Original main Methods, Results and Discussion and seven selected figure images were inspected. Other supplements, raw data, maps, coordinates, videos and experimental stock sequences were not independently analyzed.
- Static structural interpretation, genetic organelle-level perturbation and pressure/flotation assays have different limits. Density lowering and passive permeability remain explicit physical inferences.
- One unchanged pre-existing gas-vesicle record-level missing-excerpt warning remains for the Greening/Lithgow review. All new graph/protein snippets are exact-verified.
- All sixteen original objects are durable local library imports with Drive publication pending. Initial opaque acquisition/registration failures and successful retry receipts are preserved; empty local DOI lookups do not prove global absence.
- No paid call, author contact or access-control bypass was used. Original source rights are preserved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T150732Z-gas-vesicle-and-buoyancy-causal-graphs
kind: batch
repository: culturebotai/TraitMech
title: Gas-vesicle architecture and cellular buoyancy mechanism review
started_at: '2026-12-10T14:17:09Z'
finished_at: '2026-12-10T15:07:32Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this primary-source review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Two representative graphs distinguish organelle structure from physiological
  flotation, correct a strain-specific protein misattribution and preserve experimental
  versus physical-inference limits.
source:
  git_revision: 2aa44d22a599f096b2da0049426b855efa53a12f
  state: git_commit
  inputs:
  - path: data/traits/morphology/gas_vesicle.yaml
    sha256: 56cac37a00f990b383d1e3e5450bd667eec9caacf17df8c50e3e4f2ecae90d89
    role: target
  - path: data/traits/physiology/cellular_buoyancy.yaml
    sha256: 8f6762f27c44a6c60031ceae1969c05b07a489483dd31b157cea87c1dfdf0853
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
  - path: history/records/cellular_buoyancy/2026-12-10T145025Z-codex-dd7b70.yaml
    sha256: feb8dfd10030be950bd1d38c44e85c68da5815d3915e7d71d734b740fcc96396
    role: context
  - path: history/records/gas_vesicle/2026-12-10T145023Z-codex-2f7a10.yaml
    sha256: 7fccc3dd632b6f51610240df5c40acb1ef0f77b33f880806a222d2d0a2e1ff24
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/gas-buoyancy-causal-curation-2026-12-10.md
    sha256: 06ba29328c16b4973b4a1234baa7160d872334a944b86536308d33ff941a6acc
    role: context
  - path: research/gas-buoyancy-causal-sources-2026-12-10.json
    sha256: 348f62859b0bc740112aacce71e88ade11a3a34372af66d819e3d81ab3b00ef7
    role: context
  - path: research/traits/morphology/gas_vesicle-deep-research-falcon.md
    sha256: a81fd08fc3f7459db4dba16a542ec449adf2e068b7c8dc36895aaab4bcb48d6d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All ten nodes and eleven edges in the gas-vesicle graph and all eight
    nodes and seven edges in the buoyancy graph, native protein examples, canonical
    context and added discussions. Existing definitions, hierarchy, mapping statuses
    and historical evidence remain unchanged.
  selection: Two coupled microbiological records selected after inspecting their current
    graph claims and shared primary evidence. Structural, genetic, aeration and flotation
    assays were evaluated in their actual organisms.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - traitmech:000070
  - traitmech:000528
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this two-record scientific observation.
targets:
- target_id: traitmech:000070
  path: data/traits/morphology/gas_vesicle.yaml
  label: gas vesicle
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/gas_vesicle.yaml
    role: authoritative trait record
- target_id: traitmech:000528
  path: data/traits/physiology/cellular_buoyancy.yaml
  label: cellular buoyancy
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cellular_buoyancy.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just audit-uniprot --merge-existing --accession P10397 --accession P09413
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Original excerpts and isolated graph checks
  status: passed
  required: true
  summary: All 24 new graph/protein excerpts match original article text or native
    API fields. Isolated graph, predicate, protein and unapplied-grounding checks
    pass. One unchanged old gas-vesicle record-level missing-excerpt warning remains;
    no new snippet warning remains.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: uv run python .temp/causal-20261210/check_gas_buoyancy_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.186.8.2355-2365.2004
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC412153/
  accessed_at: '2026-12-10T14:18:19Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 3af46455b30889e01c5eade954349e327245bf53423ceb3acc19a6b8b3f433a9
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/j.cell.2023.01.041
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9994262/
  accessed_at: '2026-12-10T14:18:21Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 3c5c81f58d0c145d6d3745ebfcc1bf517c0245cab85cdfe91c0c4f351ff515f7
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1109169108
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3169117/
  accessed_at: '2026-12-10T14:22:40Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 22ab3a4bf1426980d1d930be9926700390de5c788d036b042d122ba390159d17
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:mlouka2004-zjb0080412000005-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3cdb/412153/b5c8e30200fc/zjb0080412000005.jpg
  accessed_at: '2026-12-10T14:22:52Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: 2c6f30995948fb13b6791fe713b67b5852e70489bf9e8cd6143d53fb8b2c809e
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:mlouka2004-zjb0080412000006-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3cdb/412153/b6f324190f25/zjb0080412000006.jpg
  accessed_at: '2026-12-10T14:23:04Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: a11e8950549f3446ceb4747999732982352893aae105ceb586726287757557e9
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:huber2023-gr2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/2239cd53e880/gr2.jpg
  accessed_at: '2026-12-10T14:23:17Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: 0992847d7b8fdb3d16520692d8bbff474129995055929b0d8dadef1c3b1432d5
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:huber2023-gr6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/7ca824272eab/gr6.jpg
  accessed_at: '2026-12-10T14:23:29Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: 6f04795cd6b48bef14d388bd5a7b16e6faee4ed3c21d3fb195e17015967fcee5
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:huber2023-figs6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/04facf1143da/figs6.jpg
  accessed_at: '2026-12-10T14:23:41Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: 20ab9c09e202aba3ece60e7370a6c49a451c6195c7777bfc815dfc36d0792063
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P10397-json
  locator: https://rest.uniprot.org/uniprotkb/P10397.json
  accessed_at: '2026-12-10T14:23:53Z'
  support: context_only
  summary: Current native identity and semantic scope inspected independently of functional
    evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka.
    P10397 and P09413 are named source references; experimental stocks and engineered
    constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638
    is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.;
    Original API JSON
  snapshot_sha256: e6688c3673c5cca47261f1869e6f02830fbc78fece49f5bab7c77659383dc03e
- evidence_id: source-10
  kind: database
  reference: source:uniprot:P09413-json
  locator: https://rest.uniprot.org/uniprotkb/P09413.json
  accessed_at: '2026-12-10T14:24:05Z'
  support: context_only
  summary: Current native identity and semantic scope inspected independently of functional
    evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka.
    P10397 and P09413 are named source references; experimental stocks and engineered
    constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638
    is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.;
    Original API JSON
  snapshot_sha256: 3b800a33cbd0772af63d84e081ed94bedb66c58daa1eea7d701ef6ca1007351b
- evidence_id: source-11
  kind: database
  reference: source:uniprot:B0JPK6-json
  locator: https://rest.uniprot.org/uniprotkb/B0JPK6.json
  accessed_at: '2026-12-10T14:24:17Z'
  support: context_only
  summary: Current native identity and semantic scope inspected independently of functional
    evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka.
    P10397 and P09413 are named source references; experimental stocks and engineered
    constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638
    is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.;
    Original API JSON
  snapshot_sha256: 5c0edcdf5e090a495e15b3731e4d956ecc44ae12726e78e263ac0b9e190224c2
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR000638-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000638/
  accessed_at: '2026-12-10T14:24:47Z'
  support: context_only
  summary: Current native identity and semantic scope inspected independently of functional
    evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka.
    P10397 and P09413 are named source references; experimental stocks and engineered
    constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638
    is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.;
    Original API JSON
  snapshot_sha256: ae186a841c58d50b5ca45195afbf733c9e952003d380bb8ba98a3e0d3c07b5bb
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR047870-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR047870/
  accessed_at: '2026-12-10T14:25:00Z'
  support: context_only
  summary: Current native identity and semantic scope inspected independently of functional
    evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka.
    P10397 and P09413 are named source references; experimental stocks and engineered
    constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638
    is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.;
    Original API JSON
  snapshot_sha256: 4add5ae4fb6706c0e6a4f483f74444e84b32eecb599f3ecf8b9d010a22e8bc59
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR002003-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002003/
  accessed_at: '2026-12-10T14:25:14Z'
  support: context_only
  summary: Current native identity and semantic scope inspected independently of functional
    evidence. B0JPK6 is a valid NIES-843 entry but is not the strain tested by Mlouka.
    P10397 and P09413 are named source references; experimental stocks and engineered
    constructs are not independently sequenced. IPR047870 is a full GvpA family, IPR000638
    is broader, and IPR002003 is a GvpC repeat rather than whole-protein identity.;
    Original API JSON
  snapshot_sha256: e931589b9182bd8fdbad956948b4292c8bad986cb1c30649e7932fe669c45da9
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:ramsay2011-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/27e8/3169117/e511b1702626/pnas.1109169108fig02.jpg
  accessed_at: '2026-12-10T14:25:27Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: 97f484be197819001808951028cd8e87cd9b14c2cb2a258844e82a7005006482
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:ramsay2011-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/27e8/3169117/19297defae0b/pnas.1109169108fig03.jpg
  accessed_at: '2026-12-10T14:25:40Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    The small Ramsay Figure 3 image supports qualitative panel comparisons; quantitative
    values are read from the main text, not independently measured from image pixels.;
    Original PMC figure JPEG
  snapshot_sha256: 69367ff0e28c55a54a5a4513001f6140516226f8ab0edfa6f165dd3d50dcf07e
assessments:
- assessment_id: architecture
  area: graph
  topic: Shell construction and physical functions
  outcome: supported
  summary: gas_vesicle_buoyancy distinguishes gvpa_protein, gas_vesicle_shell, water_exclusion,
    gas_exchange and lumen_maintenance. Selected narrow B. megaterium vesicles were
    produced from a heterologous operon in E. coli; this is not purified GvpA-only
    self-assembly. Luminal hydrophobicity and computed openings support physical inferences,
    not newly measured permeability. Seam, nucleation and ratcheting models are not
    promoted to directly observed assembly dynamics.
  target_ids:
  - traitmech:000070
  evidence_ids:
  - source-2
  - source-6
- assessment_id: reinforcement
  area: graph
  topic: Conditional GvpC reinforcement and collapse
  outcome: supported
  summary: The gvpc_protein part_of gas_vesicle_shell and inhibits gas_vesicle_collapse
    edges are bounded by native cyanobacterial vesicles, stripping and recombinant
    re-addition. Repeat substitutions alter pressure curves; Figure S6 supplies purification
    controls, not proof of identical folding or binding constants. Docking direction
    and atomic contacts remain uncertain. Three re-additions and fitted intervals
    do not define universal thresholds. GvpC is not asserted necessary in the B. megaterium
    construction.
  target_ids:
  - traitmech:000070
  evidence_ids:
  - source-2
  - source-7
  - source-8
- assessment_id: strain-correction
  area: evidence
  topic: Separate native identity from functional attribution
  outcome: supported
  summary: Mlouka studies PCC 7806/PCC 9354, not NIES-843. Current B0JPK6 is a valid
    NIES-843 GvpA reference but cannot inherit that experiment. The example is replaced
    and canonical species context qualified. Spontaneous insertions and rearrangements,
    gvpN polarity on gvpJ/gvpX, retained transcripts without detectable protein, unequal
    blot loading and absent rescue do not isolate accessory-protein mechanisms. Cryoenrichment
    may reflect survival rather than mutation frequency.
  target_ids:
  - traitmech:000070
  evidence_ids:
  - source-1
  - source-11
  - source-4
  - source-5
- assessment_id: flotation
  area: graph
  topic: Organelle-level buoyancy and physical interpretation
  outcome: supported
  summary: gas_vesicles_confer_cellular_buoyancy links a gas-filled organelle through
    buoyancy_density_reduction to buoyancy_flotation and the trait. Native Serratia
    39006 locus deletion and the W3110 locus/vector comparison support organelle-level
    flotation, not any individual Serratia protein. Density was not directly measured.
    Surface retention is not a single-cell velocity assay, biofilm-matrix demonstration
    or field competition result. Pressure removes visible vesicles; residual small
    bodies may resist or reform.
  target_ids:
  - traitmech:000528
  evidence_ids:
  - source-3
  - source-2
  - source-15
- assessment_id: induction
  area: scope
  topic: Aeration and source-system separation
  outcome: supported
  summary: Reduced aeration contributes to biogenesis conditionally on growth phase
    and regulatory background. Dissolved oxygen and a molecular sensor were not measured.
    The structural GvpA reference is explicitly cyanobacterial, distinct from the
    native Serratia locus evidence. Quorum, RsmA, GvrA and individual paralogue mechanisms
    were not expanded from supplements or ambiguous operon perturbations. Ramsay Figure
    3 was inspected qualitatively at its small original resolution; numeric claims
    use the main text.
  target_ids:
  - traitmech:000528
  evidence_ids:
  - source-3
  - source-16
- assessment_id: identities
  area: grounding
  topic: Full family and whole-protein reference scope
  outcome: supported
  summary: Current reviewed P10397 (entry 88/sequence 3) and P09413 (83/1) both identify
    taxon 1166 Dolichospermum flosaquae and supply no reference proteome. Huber explicitly
    uses them for model/reference design; neither independently sequences the experimental
    stock. Recombinant tags, linker and repeat substitutions remain distinct. IPR047870
    is the exact full GvpA family; IPR000638 is broader. IPR002003 is a repeat, not
    the complete GvpC identity, so GvpC retains a justified reviewed label-only grounding.
  target_ids:
  - traitmech:000070
  - traitmech:000528
  evidence_ids:
  - source-9
  - source-10
  - source-13
  - source-12
  - source-14
  - source-2
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative bacterial branches are assessed; archaeal assembly, complete accessory-protein
  requirements and ecological positioning require distinct evidence.
- Original main Methods, Results and Discussion and seven selected figure images were
  inspected. Other supplements, raw data, maps, coordinates, videos and experimental
  stock sequences were not independently analyzed.
- Static structural interpretation, genetic organelle-level perturbation and pressure/flotation
  assays have different limits. Density lowering and passive permeability remain explicit
  physical inferences.
- One unchanged pre-existing gas-vesicle record-level missing-excerpt warning remains
  for the Greening/Lithgow review. All new graph/protein snippets are exact-verified.
- All sixteen original objects are durable local library imports with Drive publication
  pending. Initial opaque acquisition/registration failures and successful retry receipts
  are preserved; empty local DOI lookups do not prove global absence.
- No paid call, author contact or access-control bypass was used. Original source
  rights are preserved.
links:
- research/gas-buoyancy-causal-curation-2026-12-10.md
- research/gas-buoyancy-causal-sources-2026-12-10.json
- research/traits/morphology/gas_vesicle-deep-research-falcon.md
- history/records/cellular_buoyancy/2026-12-10T145025Z-codex-dd7b70.yaml
- history/records/gas_vesicle/2026-12-10T145023Z-codex-2f7a10.yaml
tags:
- microbiology
- gas-vesicle
- cellular-buoyancy
- causal-graphs
```
