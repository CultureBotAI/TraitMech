# Carboxysome assembly and conditional carbon assimilation review

- Review: 20261210T154316Z-carboxysome-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T14:54:01Z
- Finished UTC: 2026-12-10T15:43:16Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative graph separates native beta-carboxysome assembly, bounded metabolite-exchange inference and conditional carbon assimilation, with explicit limits on reporter and simulation evidence.

## Scope And Provenance

All eleven nodes and twelve edges of carboxysome_co2_concentrating, three native protein examples, revised canonical context, added evidence and discussion. Existing definition, hierarchy, mapping status and historical record-level evidence remain unchanged.

Selection: A microbiological organelle record selected after inspecting its existing graph and source claims. Native genetic experiments, heterologous reporters and computational models are assessed separately.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4ed1742d90a08b9d69e0fcc975b4da35a9be483b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000072 | data/traits/morphology/carboxysome.yaml | maintained | carboxysome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000072 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| Original excerpts and isolated graph checks | passed | True | traitmech:000072 | All twenty new graph/protein/record excerpts match original article text or native API fields. Isolated graph, predicate, protein and unapplied-grounding checks pass. One unchanged old record-level review citation lacks an excerpt; no new snippet warning remains. |
| Full repository QC | passed | True | traitmech:000072 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### CcmN-mediated cargo and shell coupling

graph: supported. Targets: traitmech:000072.

carboxysome_co2_concentrating connects carboxysome_ccmn, carboxysome_ccmm and carboxysome_ccmk through carboxysome_cargo_shell_coupling. Native PCC7942 deletion and terminal-peptide truncation distinguish irregular aggregates from normal organelles; full-length YFP complementation restores morphology. GST coexpression and isolation distinguish CcmM association from terminal-peptide-dependent CcmK2 association. This is not an atomic contact map or binding-constant measurement. The expected carbonic-anhydrase band was not observed, and no CcmN activation of that enzyme is asserted.

### Organelle assembly and morphology

graph: supported. Targets: traitmech:000072.

Cargo-shell coupling contributes to carboxysome_biogenesis, whose organelle output confers carboxysome_trait. carboxysome_shell remains a component/localization rather than the entire trait. Fully segregated mutants and restored TEM morphology support assembly in the represented organism. Fusion promoters differ from native ccmN, peptide-only expression was poor, and the data do not isolate peptide sufficiency or a unique assembly order. Homology models and predictions for other microcompartments do not establish universal mechanisms.

### CcmK-dependent metabolite exchange as a bounded interpretation

graph: supported. Targets: traitmech:000072.

carboxysome_ccmk enables carboxysomal_metabolite_exchange, which contributes to carbon_fixation. Faulkner combines a constrained pore simulation using a truncated PCC6803 structure with native PCC7942 S39A physiology. Growth impairment under the represented air/bicarbonate conditions and rescue with elevated carbon dioxide do not isolate flux from retention, assembly, enzyme abundance or other effects. Detergent permeabilizes cells before RuBP addition in the radiometric assay. Apparent kinetic constants are not direct binding affinities or native uptake rates. No absolute whole-shell permeability or gas-tight shell is inferred.

### Conditional carbon assimilation and growth

scope: supported. Targets: traitmech:000072.

The carbon_fixation to carboxysome_ambient_co2_growth edge is a physiological interpretation bounded by native PCC7942. Main Results reports high-carbon-dioxide requirement after CcmN or peptide deletion and rescue by full-length complementation. Original growth supplement S2 was not inspected, so the claim is attributed to the main text. Growth integrates cellular effects and does not quantify carbon flux, ecological competition or benefit in every lineage.

### Reporter and simulation evidence limits

evidence: supported. Targets: traitmech:000072.

Huang uses heterologous alpha-shells with pH reporters and optional CsoSCA, without Rubisco or cognate uptake. Chemical concentrations are inferred from reporter pH and equilibrium assumptions; Figure 4 and Methods have inconsistent time ranges/units, so no numerical permeability rate is adopted. Sarkar uses a minimal synthetic beta-shell and elevated metabolite concentrations. Its separate algal-Rubisco Brownian model counts active-site proximity rather than catalytic turnover. Interface gas routes challenge a universal gas-exclusion narrative, but neither paper directly measures native whole-shell flux or a universal pH gradient.

### Whole-protein and full-family identities

grounding: supported. Targets: traitmech:000072.

Reviewed P46204 CcmN (entry 100/sequence 1), Q03513 CcmM (131/1) and Q03511 CcmK2 (112/1) all identify PCC7942 taxon 1140 and proteome UP000889800. Kinney explicitly names these references; current entries do not independently sequence stocks or identify tags as native proteins. IPR046380 is the full CcmK family, broader than CcmK2 but narrower than all microcompartment shell proteins. IPR017156 is the full CcmM family. IPR011004 is a broad LpxA-like fold, so CcmN retains justified reviewed label-only whole-protein identity. Database functional prose is not primary enzyme-activation evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41598-020-74536-5; https://pmc.ncbi.nlm.nih.gov/articles/PMC7562746/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-2 | doi:10.1021/acs.biomac.2c00781; https://pmc.ncbi.nlm.nih.gov/articles/PMC9554877/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-3 | doi:10.1073/pnas.2402277121; https://pmc.ncbi.nlm.nih.gov/articles/PMC11551347/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-4 | doi:10.1074/jbc.m112.355305; https://pmc.ncbi.nlm.nih.gov/articles/PMC3366800/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-5 | source:pmc:kinney2012-zbc0231209130001-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7604a4b8895e/zbc0231209130001.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-6 | source:pmc:kinney2012-zbc0231209130004-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/87253d0647c2/zbc0231209130004.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-7 | source:pmc:kinney2012-zbc0231209130005-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7968c2f5ad50/zbc0231209130005.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-8 | source:pmc:kinney2012-zbc0231209130006-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/a5f3aea7009a/zbc0231209130006.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-9 | source:pmc:faulkner2020-41598_2020_74536_Fig8_HTML-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ed0d/7562746/f28b75ff0ce5/41598_2020_74536_Fig8_HTML.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-10 | source:pmc:huang2022-bm2c00781_0005-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f190/9554877/9814143a4277/bm2c00781_0005.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-11 | source:pmc:huang2022-bm2c00781_0006-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f190/9554877/2d2e8663c849/bm2c00781_0006.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-12 | source:pmc:sarkar2024-pnas.2402277121fig03-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/913a/11551347/565988732fd5/pnas.2402277121fig03.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-13 | source:pmc:sarkar2024-pnas.2402277121fig06-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/913a/11551347/1afc804ba628/pnas.2402277121fig06.jpg | supports | Original figure visually inspected with its legend and main-text methods. Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures 3/6 distinguish native deletion/complementation, co-purification, conditional physiology, reporter inference and simulations. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-14 | source:uniprot:Q03511-json; https://rest.uniprot.org/uniprotkb/Q03511.json | context_only | Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM families and broad LpxA-like fold identity. Database identity is distinct from experimental function, stock sequencing and tagged constructs.; Original API JSON |
| source-15 | source:uniprot:P46204-json; https://rest.uniprot.org/uniprotkb/P46204.json | context_only | Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM families and broad LpxA-like fold identity. Database identity is distinct from experimental function, stock sequencing and tagged constructs.; Original API JSON |
| source-16 | source:uniprot:Q03513-json; https://rest.uniprot.org/uniprotkb/Q03513.json | context_only | Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM families and broad LpxA-like fold identity. Database identity is distinct from experimental function, stock sequencing and tagged constructs.; Original API JSON |
| source-17 | source:interpro:IPR046380-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR046380/ | context_only | Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM families and broad LpxA-like fold identity. Database identity is distinct from experimental function, stock sequencing and tagged constructs.; Original API JSON |
| source-18 | source:interpro:IPR017156-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017156/ | context_only | Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM families and broad LpxA-like fold identity. Database identity is distinct from experimental function, stock sequencing and tagged constructs.; Original API JSON |
| source-19 | source:interpro:IPR011004-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011004/ | context_only | Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM families and broad LpxA-like fold identity. Database identity is distinct from experimental function, stock sequencing and tagged constructs.; Original API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- The representative beta-carboxysome mechanism is supported. Universal assembly order, alpha-carboxysome biogenesis, whole-shell permeability, exact intraluminal concentrations and ecological advantage require distinct evidence.
- Original main Methods, Results and Discussion of four papers and Sarkar Table 1 were inspected. Nine original figures were visually inspected. Other supplements, coordinates, trajectories, raw data and experimental stocks were not independently analyzed. Kinney growth rescue is attributed to the main text; original supplement S2 was not inspected.
- Native genetic, heterologous reporter and simulation systems are distinguished. Reporter equilibrium inference and active-site proximity proxies are not direct native chemical flux or catalytic turnover measurements.
- Nineteen original objects have matching acquisition, library-object and receipt hashes: one shared through Drive and eighteen durably imported with publication pending. Original rights are preserved. Empty catalog lookups and opaque get failures do not prove global absence.
- Cameron 2013 was an unacquired lead: a public publisher PDF resolved by the maintained access tool returned HTTP 403. It supports no new graph claim.
- The first isolated canary flagged one short excerpt; a longer exact source excerpt resolved it. All twenty new excerpts pass. One unchanged old record-level review citation lacks an excerpt.
- No paid call, author contact or access-control bypass was used.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T154316Z-carboxysome-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Carboxysome assembly and conditional carbon assimilation review
started_at: '2026-12-10T14:54:01Z'
finished_at: '2026-12-10T15:43:16Z'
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
summary: The representative graph separates native beta-carboxysome assembly, bounded
  metabolite-exchange inference and conditional carbon assimilation, with explicit
  limits on reporter and simulation evidence.
source:
  git_revision: 4ed1742d90a08b9d69e0fcc975b4da35a9be483b
  state: git_commit
  inputs:
  - path: data/traits/morphology/carboxysome.yaml
    sha256: 493139f14df678026c9bce8384de29100b97a2441ec01a30f0207a810b636a73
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
  - path: history/records/carboxysome/2026-12-10T152710Z-codex-a30b32.yaml
    sha256: 7769bade8f9ad7eabdeaa86bd87209bf3c395aa37517c47bb8adedd597de3c80
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/carboxysome-causal-curation-2026-12-10.md
    sha256: 3212e5548f96eb1e424deee761ed42ab4484028ca8438f4be0c5691dea25788a
    role: context
  - path: research/carboxysome-causal-sources-2026-12-10.json
    sha256: 3ca2507acde5fde66253b9b4f0764695f1ade74ad9e1617ce6bb287678da1fe2
    role: context
  - path: research/traits/morphology/carboxysome-deep-research-falcon.md
    sha256: 97bbca96c575dc76c63a0ee504fc47a1b2190ec9d639481a03200764a49cfaac
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All eleven nodes and twelve edges of carboxysome_co2_concentrating,
    three native protein examples, revised canonical context, added evidence and discussion.
    Existing definition, hierarchy, mapping status and historical record-level evidence
    remain unchanged.
  selection: A microbiological organelle record selected after inspecting its existing
    graph and source claims. Native genetic experiments, heterologous reporters and
    computational models are assessed separately.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000072
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this one-record scientific observation.
targets:
- target_id: traitmech:000072
  path: data/traits/morphology/carboxysome.yaml
  label: carboxysome
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/carboxysome.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
  command: just audit-uniprot --merge-existing --accession P46204 --accession Q03513
    --accession Q03511
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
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
  - traitmech:000072
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Original excerpts and isolated graph checks
  status: passed
  required: true
  summary: All twenty new graph/protein/record excerpts match original article text
    or native API fields. Isolated graph, predicate, protein and unapplied-grounding
    checks pass. One unchanged old record-level review citation lacks an excerpt;
    no new snippet warning remains.
  target_ids:
  - traitmech:000072
  command: uv run python .temp/causal-20261210/check_carboxysome_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000072
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41598-020-74536-5
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7562746/
  accessed_at: '2026-12-10T14:56:08Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 61ac996bd3a676461d69530ada913144018b49c8fdb174b7661fc2072f23c261
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1021/acs.biomac.2c00781
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9554877/
  accessed_at: '2026-12-10T14:56:10Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 7ad9fecce58fa0c7de0f1a27795a02d8e1bb263b58ddc29b6cdba6c7a6aeb5ec
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.2402277121
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11551347/
  accessed_at: '2026-12-10T14:56:12Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 75cd6649ed55e76e47938140cb644d22e33784eac00ebbf16585e73b191d442f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1074/jbc.m112.355305
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3366800/
  accessed_at: '2026-12-10T14:57:39Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: a57e21052454c0d429e9ce2f1774eb0f2cea952d284587f40483e00e4df3b0b6
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:kinney2012-zbc0231209130001-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7604a4b8895e/zbc0231209130001.jpg
  accessed_at: '2026-12-10T15:00:55Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: a124772be251dea8d12ad3794cb6bb07fe3ea2d7007cf81b26514c8662be4409
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:kinney2012-zbc0231209130004-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/87253d0647c2/zbc0231209130004.jpg
  accessed_at: '2026-12-10T15:01:07Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 3dd5c83a8c200219cc41ef83e846f846e615f73bd6d235955fa47c81242881c7
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:kinney2012-zbc0231209130005-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7968c2f5ad50/zbc0231209130005.jpg
  accessed_at: '2026-12-10T15:01:20Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 4eb362098a5706e38c8890ae535c78346cb5f426956f43a9be9f42aab6c8ece5
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:kinney2012-zbc0231209130006-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/a5f3aea7009a/zbc0231209130006.jpg
  accessed_at: '2026-12-10T15:01:33Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 7ebab8d438e1dcbdf64f2056581b4e431755d96d1b4b5c7101014b8285091d54
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:faulkner2020-41598_2020_74536_Fig8_HTML-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ed0d/7562746/f28b75ff0ce5/41598_2020_74536_Fig8_HTML.jpg
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: adf575b1674a490ed588d48eff0432e90c8ea775e1425b09485656452ffe88d2
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:huang2022-bm2c00781_0005-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f190/9554877/9814143a4277/bm2c00781_0005.jpg
  accessed_at: '2026-12-10T15:02:00Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 017174c4523b9c4c799e93552c48f4b7571d06f5a2c3ad0ffee57d4395e94719
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:huang2022-bm2c00781_0006-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f190/9554877/2d2e8663c849/bm2c00781_0006.jpg
  accessed_at: '2026-12-10T15:02:13Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 16048462308ca0fc4d9516f51a8b3141ae8a805ed1f5e47e4e87496ae552722f
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:sarkar2024-pnas.2402277121fig03-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/913a/11551347/565988732fd5/pnas.2402277121fig03.jpg
  accessed_at: '2026-12-10T15:02:26Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: ccdbef9b33ed28088d2f5ddfdaaf9ecc8e589ea88546685d862a3742b5d3d253
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:sarkar2024-pnas.2402277121fig06-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/913a/11551347/1afc804ba628/pnas.2402277121fig06.jpg
  accessed_at: '2026-12-10T15:02:39Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Kinney Figures 1/4/5/6, Faulkner Figure 8, Huang Figures 4/5 and Sarkar Figures
    3/6 distinguish native deletion/complementation, co-purification, conditional
    physiology, reporter inference and simulations. No raw data or other supplementary
    originals were independently reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: b30b3983570088689cfb0872d2a8cc59c87f5fe12d8da100b36c31b85f019bd4
- evidence_id: source-14
  kind: database
  reference: source:uniprot:Q03511-json
  locator: https://rest.uniprot.org/uniprotkb/Q03511.json
  accessed_at: '2026-12-10T15:00:45Z'
  support: context_only
  summary: Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM
    families and broad LpxA-like fold identity. Database identity is distinct from
    experimental function, stock sequencing and tagged constructs.; Original API JSON
  snapshot_sha256: 0bddde618a13cbd6b97efa6804d81c6a984aa616eaaeb2f9b2332a6476b5adea
- evidence_id: source-15
  kind: database
  reference: source:uniprot:P46204-json
  locator: https://rest.uniprot.org/uniprotkb/P46204.json
  accessed_at: '2026-12-10T15:00:46Z'
  support: context_only
  summary: Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM
    families and broad LpxA-like fold identity. Database identity is distinct from
    experimental function, stock sequencing and tagged constructs.; Original API JSON
  snapshot_sha256: d394cf59494a44497eca01276dad5c9a557e938fffbbf7e64f5aa034187d919c
- evidence_id: source-16
  kind: database
  reference: source:uniprot:Q03513-json
  locator: https://rest.uniprot.org/uniprotkb/Q03513.json
  accessed_at: '2026-12-10T15:00:47Z'
  support: context_only
  summary: Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM
    families and broad LpxA-like fold identity. Database identity is distinct from
    experimental function, stock sequencing and tagged constructs.; Original API JSON
  snapshot_sha256: b31d96bf1710a006fad2a56138062da65e40bd05fa6858638445f0c67c7170a8
- evidence_id: source-17
  kind: database
  reference: source:interpro:IPR046380-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR046380/
  accessed_at: '2026-12-10T15:01:39Z'
  support: context_only
  summary: Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM
    families and broad LpxA-like fold identity. Database identity is distinct from
    experimental function, stock sequencing and tagged constructs.; Original API JSON
  snapshot_sha256: 5ad221e32e1ba0ec07fd284057fe1af4c628ae535c22cd3f61abc21981005b18
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR017156-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017156/
  accessed_at: '2026-12-10T15:01:53Z'
  support: context_only
  summary: Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM
    families and broad LpxA-like fold identity. Database identity is distinct from
    experimental function, stock sequencing and tagged constructs.; Original API JSON
  snapshot_sha256: ea3f14cc1d7555cafbd1363e1a91700095692f7b28c10da94b99f9091cbd289a
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR011004-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011004/
  accessed_at: '2026-12-10T15:02:07Z'
  support: context_only
  summary: Current reviewed native Q03511/P46204/Q03513 references, full CcmK/CcmM
    families and broad LpxA-like fold identity. Database identity is distinct from
    experimental function, stock sequencing and tagged constructs.; Original API JSON
  snapshot_sha256: 8bf0bf663f9130201af0af12f521d0087ff09a9c891885a53e3f43e94eb5af55
assessments:
- assessment_id: coupling
  area: graph
  topic: CcmN-mediated cargo and shell coupling
  outcome: supported
  summary: carboxysome_co2_concentrating connects carboxysome_ccmn, carboxysome_ccmm
    and carboxysome_ccmk through carboxysome_cargo_shell_coupling. Native PCC7942
    deletion and terminal-peptide truncation distinguish irregular aggregates from
    normal organelles; full-length YFP complementation restores morphology. GST coexpression
    and isolation distinguish CcmM association from terminal-peptide-dependent CcmK2
    association. This is not an atomic contact map or binding-constant measurement.
    The expected carbonic-anhydrase band was not observed, and no CcmN activation
    of that enzyme is asserted.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: assembly
  area: graph
  topic: Organelle assembly and morphology
  outcome: supported
  summary: Cargo-shell coupling contributes to carboxysome_biogenesis, whose organelle
    output confers carboxysome_trait. carboxysome_shell remains a component/localization
    rather than the entire trait. Fully segregated mutants and restored TEM morphology
    support assembly in the represented organism. Fusion promoters differ from native
    ccmN, peptide-only expression was poor, and the data do not isolate peptide sufficiency
    or a unique assembly order. Homology models and predictions for other microcompartments
    do not establish universal mechanisms.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - source-4
  - source-6
  - source-7
- assessment_id: exchange
  area: graph
  topic: CcmK-dependent metabolite exchange as a bounded interpretation
  outcome: supported
  summary: carboxysome_ccmk enables carboxysomal_metabolite_exchange, which contributes
    to carbon_fixation. Faulkner combines a constrained pore simulation using a truncated
    PCC6803 structure with native PCC7942 S39A physiology. Growth impairment under
    the represented air/bicarbonate conditions and rescue with elevated carbon dioxide
    do not isolate flux from retention, assembly, enzyme abundance or other effects.
    Detergent permeabilizes cells before RuBP addition in the radiometric assay. Apparent
    kinetic constants are not direct binding affinities or native uptake rates. No
    absolute whole-shell permeability or gas-tight shell is inferred.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - source-1
  - source-9
- assessment_id: physiology
  area: scope
  topic: Conditional carbon assimilation and growth
  outcome: supported
  summary: The carbon_fixation to carboxysome_ambient_co2_growth edge is a physiological
    interpretation bounded by native PCC7942. Main Results reports high-carbon-dioxide
    requirement after CcmN or peptide deletion and rescue by full-length complementation.
    Original growth supplement S2 was not inspected, so the claim is attributed to
    the main text. Growth integrates cellular effects and does not quantify carbon
    flux, ecological competition or benefit in every lineage.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - source-4
  - source-1
- assessment_id: models
  area: evidence
  topic: Reporter and simulation evidence limits
  outcome: supported
  summary: Huang uses heterologous alpha-shells with pH reporters and optional CsoSCA,
    without Rubisco or cognate uptake. Chemical concentrations are inferred from reporter
    pH and equilibrium assumptions; Figure 4 and Methods have inconsistent time ranges/units,
    so no numerical permeability rate is adopted. Sarkar uses a minimal synthetic
    beta-shell and elevated metabolite concentrations. Its separate algal-Rubisco
    Brownian model counts active-site proximity rather than catalytic turnover. Interface
    gas routes challenge a universal gas-exclusion narrative, but neither paper directly
    measures native whole-shell flux or a universal pH gradient.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - source-2
  - source-3
  - source-10
  - source-11
  - source-12
  - source-13
- assessment_id: identities
  area: grounding
  topic: Whole-protein and full-family identities
  outcome: supported
  summary: Reviewed P46204 CcmN (entry 100/sequence 1), Q03513 CcmM (131/1) and Q03511
    CcmK2 (112/1) all identify PCC7942 taxon 1140 and proteome UP000889800. Kinney
    explicitly names these references; current entries do not independently sequence
    stocks or identify tags as native proteins. IPR046380 is the full CcmK family,
    broader than CcmK2 but narrower than all microcompartment shell proteins. IPR017156
    is the full CcmM family. IPR011004 is a broad LpxA-like fold, so CcmN retains
    justified reviewed label-only whole-protein identity. Database functional prose
    is not primary enzyme-activation evidence.
  target_ids:
  - traitmech:000072
  evidence_ids:
  - source-4
  - source-15
  - source-16
  - source-14
  - source-17
  - source-18
  - source-19
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- The representative beta-carboxysome mechanism is supported. Universal assembly order,
  alpha-carboxysome biogenesis, whole-shell permeability, exact intraluminal concentrations
  and ecological advantage require distinct evidence.
- Original main Methods, Results and Discussion of four papers and Sarkar Table 1
  were inspected. Nine original figures were visually inspected. Other supplements,
  coordinates, trajectories, raw data and experimental stocks were not independently
  analyzed. Kinney growth rescue is attributed to the main text; original supplement
  S2 was not inspected.
- Native genetic, heterologous reporter and simulation systems are distinguished.
  Reporter equilibrium inference and active-site proximity proxies are not direct
  native chemical flux or catalytic turnover measurements.
- 'Nineteen original objects have matching acquisition, library-object and receipt
  hashes: one shared through Drive and eighteen durably imported with publication
  pending. Original rights are preserved. Empty catalog lookups and opaque get failures
  do not prove global absence.'
- 'Cameron 2013 was an unacquired lead: a public publisher PDF resolved by the maintained
  access tool returned HTTP 403. It supports no new graph claim.'
- The first isolated canary flagged one short excerpt; a longer exact source excerpt
  resolved it. All twenty new excerpts pass. One unchanged old record-level review
  citation lacks an excerpt.
- No paid call, author contact or access-control bypass was used.
links:
- research/carboxysome-causal-curation-2026-12-10.md
- research/carboxysome-causal-sources-2026-12-10.json
- research/traits/morphology/carboxysome-deep-research-falcon.md
- history/records/carboxysome/2026-12-10T152710Z-codex-a30b32.yaml
tags:
- microbiology
- carboxysome
- carbon-assimilation
- causal-graphs
```
