# Extracellular LipA hydrolysis graph review

- Review: 20261210T092353Z-lipolysis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T09:12:45Z
- Finished UTC: 2026-12-10T09:23:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The new LipA graph supports microbial triacylglycerol hydrolysis with explicitly bounded fatty-acid and partial-glyceride products. Native secretion, purified-enzyme assays and structural evidence remain distinct. Complete glycerol release and uptake are not asserted.

## Scope And Provenance

The causal graph, protein and canonical examples, revised definition and its source support, and updated mechanism-gap rationale. Unchanged ontology-equivalence discussions are outside this graph-focused review.

Selection: Graph-free lipolysis selected from the live microbiology priority queue after the nitrification cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2cccf87cf26f369acfc69faf1c84487734afa070.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000190 | data/traits/metabolism/lipolysis.yaml | maintained | lipolysis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000190 | The applied lipolysis record passed closed-schema validation. |
| audit-graphs | passed | True | traitmech:000190 | No new or blocking structural findings; pre-existing corpus baseline retained. |
| audit-graph-protein-taxa | passed | True | traitmech:000190 | The new mechanistic graph has an eligible strain-paired protein example; corpus coverage gate passed. |
| audit-predicate-domains | passed | True | traitmech:000190 | No predicate-domain findings. |
| audit-snippets | passed | True | traitmech:000190 | No new or blocking snippet findings; existing baseline retained. |
| audit-uniprot | passed | True | traitmech:000190 | P37957 and its new use verified live; unchanged clean rows preserved. This was not a new network audit of every corpus protein. |
| ground-nodes | passed | True | traitmech:000190 | Node residual report regenerated through its maintained recipe. |
| ground-predicates | passed | True | traitmech:000190 | Predicate residual report regenerated through its maintained recipe. |
| audit-proposals | passed | True | traitmech:000190 | Proposal citation gate passed with three distinct top-level references on lipolysis. |
| gen-pages | passed | True | traitmech:000190 | All affected pages regenerated through the maintained renderer. |
| gen-priority-dashboard | passed | True | traitmech:000190 | Priority dashboard regenerated from current records. |
| gen-discussions-data | passed | True | traitmech:000190 | Discussion data regenerated through the maintained CLAW recipe; unrelated index theme churn was restored separately. |
| validate-history | passed | True | traitmech:000190 | Append-only history including the new Codex-attributed lipolysis event validated. |
| validate-products | passed | True | traitmech:000190 | Ontology product ID-label gate passed. |
| Full-text graph evidence verification | passed | True | traitmech:000190 | All eight graph evidence items checked: seven normalized extracted-text matches and one visual PDF confirmation of an OCR-misread product name. Figure 7 and the strain/assay context were also inspected. |
| Full repository QC | passed | True | traitmech:000190 | Full QC completed on the committed lipolysis curation and regenerated artifacts. Existing corpus baselines were not changed. |

## Scientific And Domain Assessments

### Enzyme-driven ester cleavage and observed products

graph: supported. Targets: traitmech:000190.

lipolysis_extracellular_lipa_hydrolysis connects the lipase function to an aggregate hydrolysis process with triacylglycerol input and fatty-acid, diacylglycerol and monoacylglycerol outputs. Figure 7 supports partial products; the graph does not mistake that mixture for a balanced elementary reaction or complete glycerol release.

### Native secretion versus purified overproducer experiments

scope: supported. Targets: traitmech:000190.

The canonical example is B. subtilis 168, with native secretion supported by the 2001 study. Biochemical product identification used purified LipA from the BCL1051 overproducer in the 1993 study. Synthetic-ester activity alone is not presented as a whole-cell triacylglycerol uptake or growth assay.

### Exact protein example and generic function grounding

grounding: supported. Targets: traitmech:000190.

Reviewed UniProt P37957, taxon 224308, proteome UP000001570, entry version 161 and sequence version 2 matches the strain-168 LipA/EstA literature. GO:0004806 grounds the generic function, not an organism accession. Structural catalytic-residue numbering refers to the mature protein. ChEBI labels were verified live.

### Lipolysis includes partial acylglycerol hydrolysis

identity: supported. Targets: traitmech:000190.

The revised definition admits partial glycerides rather than requiring every lipase to remove all esterified acyl groups. Primary LipA product data establish the representative partial case; the inspected secondary review supplies broader contextual support for glycerol as another possible endpoint. Status remains PROPOSED.

### Explicit limits on downstream steps

completeness: supported. Targets: traitmech:000190.

The pre-existing mechanism discussion stays open for downstream completion and uptake evidence. No transport gene, monoacylglycerol-cleaving enzyme or growth phenotype was invented to fill that gap. The current extracellular branch is scientifically supported within its stated scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/j.1432-1033.1993.tb18127.x; Methods pp.155-156; Table 2, Figure 7 and associated Results on p.159; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1993.tb18127.x | supports | Primary source text and relevant results or figure checked for the graph claim, experimental strain and assay limits. |
| source-2 | doi:10.1016/S0014-5793(01)02665-5; Methods bacterial strains; Results 3.1 and Figure 1 on p.90; https://pure.rug.nl/ws/files/3075282/2001FEBSLettEggert.pdf | supports | Primary source text and relevant results or figure checked for the graph claim, experimental strain and assay limits. |
| source-3 | doi:10.1006/jmbi.2001.4659; Catalytic-triad section on p.217, including distinction between this structure and prior mutagenesis references; https://pure.rug.nl/ws/portalfiles/portal/3086276/2001JMolBiolvPouderoyen.pdf | supports | Primary source text and relevant results or figure checked for the graph claim, experimental strain and assay limits. |
| source-4 | source:uniprot:P37957-json; https://rest.uniprot.org/uniprotkb/P37957.json | context_only | Live protein or ontology identity metadata; not independent experimental mechanism evidence. |
| source-5 | source:quickgo:lipolysis-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0004806,GO%3A0019433 | context_only | Live protein or ontology identity metadata; not independent experimental mechanism evidence. |
| source-6 | source:ols4:CHEBI-17855-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_17855 | context_only | Live protein or ontology identity metadata; not independent experimental mechanism evidence. |
| source-7 | source:ols4:CHEBI-18035-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_18035 | context_only | Live protein or ontology identity metadata; not independent experimental mechanism evidence. |
| source-8 | source:ols4:CHEBI-17408-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_17408 | context_only | Live protein or ontology identity metadata; not independent experimental mechanism evidence. |
| source-9 | source:ols4:CHEBI-35366-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_35366 | context_only | Live protein or ontology identity metadata; not independent experimental mechanism evidence. |
| source-10 | doi:10.1186/s12934-020-01428-8; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7449042/fullTextXML | context_only | Secondary review context for the definition, not a primary LipA experiment. |

## Limits And Additional Notes

- Author self-review only; no independent reviewer or human REVIEWED sign-off.
- A representative extracellular bacterial branch, not a survey of every lipase lineage or intracellular lipid mobilization pathway.
- No supported monoacylglycerol-to-glycerol, uptake or growth edge was added; the original downstream evidence gap remains open.
- The graph uses aggregate product edges and is not a stoichiometric reaction network.
- Source figures and captions were inspected, but raw experimental measurements were not independently reanalyzed.
- Abstract-only verification checked 13 snippets: 7 verified and 6 NOT_IN_ABSTRACT. The latter are inconclusive for full-text quotations and were not treated as unsupported merely for missing the abstract.
- Selected sources were durably registered by the literature CLI, but Drive publication returned exit 2 and remains pending.
- The Cycle 11 corpus review carries cohort-level graph, example and upstream-identifier findings covering this record. This bounded observation records local progress and does not close those cohort-wide findings.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T092353Z-lipolysis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Extracellular LipA hydrolysis graph review
started_at: '2026-12-10T09:12:45Z'
finished_at: '2026-12-10T09:23:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author of the curation performed this source-based review;
    no independent or human sign-off is implied.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The new LipA graph supports microbial triacylglycerol hydrolysis with explicitly
  bounded fatty-acid and partial-glyceride products. Native secretion, purified-enzyme
  assays and structural evidence remain distinct. Complete glycerol release and uptake
  are not asserted.
source:
  git_revision: 2cccf87cf26f369acfc69faf1c84487734afa070
  state: git_commit
  inputs:
  - path: data/traits/metabolism/lipolysis.yaml
    sha256: 95b29b906a7ead9828848488826b68379a35ddde5149bf5f16335a9547afad59
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: history/records/lipolysis/2026-12-10T090438Z-codex-2d3bbe.yaml
    sha256: 405477264a84c3f41accb72bc16cc95c7020ca8e4cd3811f23a40f8a9e0706c9
    role: context
  - path: research/lipolysis-causal-curation-2026-12-10.md
    sha256: 31968e070013a578493f7d48e2511edec9b997168301c088301060b191bc7d18
    role: context
  - path: research/lipolysis-causal-sources-2026-12-10.json
    sha256: 771540f245292c32767f61081e99be8c63dc8dc5aba80ad6cd0242cd7ad5ab61
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: The causal graph, protein and canonical examples, revised definition
    and its source support, and updated mechanism-gap rationale. Unchanged ontology-equivalence
    discussions are outside this graph-focused review.
  selection: Graph-free lipolysis selected from the live microbiology priority queue
    after the nitrification cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000190
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected by DO_NOT_WORK.md and untouched.
  - target: Other trait records
    reason: Outside this source-based observation; corpus structural checks do not
      confer scientific review coverage.
targets:
- target_id: traitmech:000190
  path: data/traits/metabolism/lipolysis.yaml
  label: lipolysis
  kind: maintained
  ownership_note: Maintained microbial trait record; changes use guarded writer and
    both history layers.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The applied lipolysis record passed closed-schema validation.
  target_ids:
  - traitmech:000190
  command: just validate-strict data/traits/metabolism/lipolysis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: No new or blocking structural findings; pre-existing corpus baseline retained.
  target_ids:
  - traitmech:000190
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The new mechanistic graph has an eligible strain-paired protein example;
    corpus coverage gate passed.
  target_ids:
  - traitmech:000190
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: No predicate-domain findings.
  target_ids:
  - traitmech:000190
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: No new or blocking snippet findings; existing baseline retained.
  target_ids:
  - traitmech:000190
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: P37957 and its new use verified live; unchanged clean rows preserved. This
    was not a new network audit of every corpus protein.
  target_ids:
  - traitmech:000190
  command: just audit-uniprot --merge-existing --accession P37957
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Node residual report regenerated through its maintained recipe.
  target_ids:
  - traitmech:000190
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Predicate residual report regenerated through its maintained recipe.
  target_ids:
  - traitmech:000190
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Proposal citation gate passed with three distinct top-level references
    on lipolysis.
  target_ids:
  - traitmech:000190
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: All affected pages regenerated through the maintained renderer.
  target_ids:
  - traitmech:000190
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Priority dashboard regenerated from current records.
  target_ids:
  - traitmech:000190
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Discussion data regenerated through the maintained CLAW recipe; unrelated
    index theme churn was restored separately.
  target_ids:
  - traitmech:000190
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Append-only history including the new Codex-attributed lipolysis event
    validated.
  target_ids:
  - traitmech:000190
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Ontology product ID-label gate passed.
  target_ids:
  - traitmech:000190
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-text
  name: Full-text graph evidence verification
  status: passed
  required: true
  summary: 'All eight graph evidence items checked: seven normalized extracted-text
    matches and one visual PDF confirmation of an OCR-misread product name. Figure
    7 and the strain/assay context were also inspected.'
  target_ids:
  - traitmech:000190
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC completed on the committed lipolysis curation and regenerated artifacts.
    Existing corpus baselines were not changed.
  target_ids:
  - traitmech:000190
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1993.tb18127.x
  locator: Methods pp.155-156; Table 2, Figure 7 and associated Results on p.159;
    https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1993.tb18127.x
  accessed_at: '2026-12-10T08:50:14.963789Z'
  support: supports
  summary: Primary source text and relevant results or figure checked for the graph
    claim, experimental strain and assay limits.
  snapshot_sha256: 4b4787c25c6479d7b8eeae5ebe109b8f59baaba101017b69b27272a2150ce767
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/S0014-5793(01)02665-5
  locator: Methods bacterial strains; Results 3.1 and Figure 1 on p.90; https://pure.rug.nl/ws/files/3075282/2001FEBSLettEggert.pdf
  accessed_at: '2026-12-10T08:49:42.773439Z'
  support: supports
  summary: Primary source text and relevant results or figure checked for the graph
    claim, experimental strain and assay limits.
  snapshot_sha256: 48cb28770c8eb0510fb98e23ee19145a85b39307bd80717efe4ddc04535403a1
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1006/jmbi.2001.4659
  locator: Catalytic-triad section on p.217, including distinction between this structure
    and prior mutagenesis references; https://pure.rug.nl/ws/portalfiles/portal/3086276/2001JMolBiolvPouderoyen.pdf
  accessed_at: '2026-12-10T08:49:41.447896Z'
  support: supports
  summary: Primary source text and relevant results or figure checked for the graph
    claim, experimental strain and assay limits.
  snapshot_sha256: 7fa3c49416d0a57aaad2b9cf07f2d8d8e8acde056be4701811def0af461a7b6a
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P37957-json
  locator: https://rest.uniprot.org/uniprotkb/P37957.json
  accessed_at: '2026-12-10T08:45:09.696734Z'
  support: context_only
  summary: Live protein or ontology identity metadata; not independent experimental
    mechanism evidence.
  snapshot_sha256: e437b0937f65f10f86e2a0d524d0d03788f953101c49667f41974bc430728101
- evidence_id: source-5
  kind: database
  reference: source:quickgo:lipolysis-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0004806,GO%3A0019433
  accessed_at: '2026-12-10T08:52:00.039439Z'
  support: context_only
  summary: Live protein or ontology identity metadata; not independent experimental
    mechanism evidence.
  snapshot_sha256: a67acb58e5ff810f777f8f91c6e2ab20c86a0392f38c21a6c169c3763d1ff1ab
- evidence_id: source-6
  kind: database
  reference: source:ols4:CHEBI-17855-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_17855
  accessed_at: '2026-12-10T08:52:00.963653Z'
  support: context_only
  summary: Live protein or ontology identity metadata; not independent experimental
    mechanism evidence.
  snapshot_sha256: c9f207dac60046617dbad6d5363806a1594ee998717cbc7a13df7f806f4fa1e6
- evidence_id: source-7
  kind: database
  reference: source:ols4:CHEBI-18035-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_18035
  accessed_at: '2026-12-10T08:53:11.386815Z'
  support: context_only
  summary: Live protein or ontology identity metadata; not independent experimental
    mechanism evidence.
  snapshot_sha256: ecbdafbd75ecad80f9b4deaf2f343c0f9603b81bce93178204726fc01ad6622c
- evidence_id: source-8
  kind: database
  reference: source:ols4:CHEBI-17408-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_17408
  accessed_at: '2026-12-10T08:53:12.246075Z'
  support: context_only
  summary: Live protein or ontology identity metadata; not independent experimental
    mechanism evidence.
  snapshot_sha256: 23440f28304496581dc8cecccb0d8803dbc8e8126ba0118af891a9e23f1f5523
- evidence_id: source-9
  kind: database
  reference: source:ols4:CHEBI-35366-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_35366
  accessed_at: '2026-12-10T08:53:13.213645Z'
  support: context_only
  summary: Live protein or ontology identity metadata; not independent experimental
    mechanism evidence.
  snapshot_sha256: 0b5a43e33b419a65be2fbcbcabeb7c362a798f04e68843481d5a9dac8aca11fd
- evidence_id: source-10
  kind: authority
  reference: doi:10.1186/s12934-020-01428-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7449042/fullTextXML
  accessed_at: '2026-12-10T09:07:09.793750Z'
  support: context_only
  summary: Secondary review context for the definition, not a primary LipA experiment.
  snapshot_sha256: a48794cb6ab7bcb369a40ecd001ab67d1465a04ad28214a40cefefe805bdb679
assessments:
- assessment_id: lipase-products
  area: graph
  topic: Enzyme-driven ester cleavage and observed products
  outcome: supported
  summary: lipolysis_extracellular_lipa_hydrolysis connects the lipase function to
    an aggregate hydrolysis process with triacylglycerol input and fatty-acid, diacylglycerol
    and monoacylglycerol outputs. Figure 7 supports partial products; the graph does
    not mistake that mixture for a balanced elementary reaction or complete glycerol
    release.
  target_ids:
  - traitmech:000190
  evidence_ids:
  - source-1
- assessment_id: organism-context
  area: scope
  topic: Native secretion versus purified overproducer experiments
  outcome: supported
  summary: The canonical example is B. subtilis 168, with native secretion supported
    by the 2001 study. Biochemical product identification used purified LipA from
    the BCL1051 overproducer in the 1993 study. Synthetic-ester activity alone is
    not presented as a whole-cell triacylglycerol uptake or growth assay.
  target_ids:
  - traitmech:000190
  evidence_ids:
  - source-1
  - source-2
- assessment_id: protein-identity
  area: grounding
  topic: Exact protein example and generic function grounding
  outcome: supported
  summary: Reviewed UniProt P37957, taxon 224308, proteome UP000001570, entry version
    161 and sequence version 2 matches the strain-168 LipA/EstA literature. GO:0004806
    grounds the generic function, not an organism accession. Structural catalytic-residue
    numbering refers to the mature protein. ChEBI labels were verified live.
  target_ids:
  - traitmech:000190
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
- assessment_id: definition
  area: identity
  topic: Lipolysis includes partial acylglycerol hydrolysis
  outcome: supported
  summary: The revised definition admits partial glycerides rather than requiring
    every lipase to remove all esterified acyl groups. Primary LipA product data establish
    the representative partial case; the inspected secondary review supplies broader
    contextual support for glycerol as another possible endpoint. Status remains PROPOSED.
  target_ids:
  - traitmech:000190
  evidence_ids:
  - source-1
  - source-10
- assessment_id: remaining-scope
  area: completeness
  topic: Explicit limits on downstream steps
  outcome: supported
  summary: The pre-existing mechanism discussion stays open for downstream completion
    and uptake evidence. No transport gene, monoacylglycerol-cleaving enzyme or growth
    phenotype was invented to fill that gap. The current extracellular branch is scientifically
    supported within its stated scope.
  target_ids:
  - traitmech:000190
  evidence_ids:
  - source-1
  - source-2
findings: []
actions: []
limitations:
- Author self-review only; no independent reviewer or human REVIEWED sign-off.
- A representative extracellular bacterial branch, not a survey of every lipase lineage
  or intracellular lipid mobilization pathway.
- No supported monoacylglycerol-to-glycerol, uptake or growth edge was added; the
  original downstream evidence gap remains open.
- The graph uses aggregate product edges and is not a stoichiometric reaction network.
- Source figures and captions were inspected, but raw experimental measurements were
  not independently reanalyzed.
- 'Abstract-only verification checked 13 snippets: 7 verified and 6 NOT_IN_ABSTRACT.
  The latter are inconclusive for full-text quotations and were not treated as unsupported
  merely for missing the abstract.'
- Selected sources were durably registered by the literature CLI, but Drive publication
  returned exit 2 and remains pending.
- The Cycle 11 corpus review carries cohort-level graph, example and upstream-identifier
  findings covering this record. This bounded observation records local progress and
  does not close those cohort-wide findings.
links:
- research/lipolysis-causal-curation-2026-12-10.md
- research/lipolysis-causal-sources-2026-12-10.json
- history/records/lipolysis/2026-12-10T090438Z-codex-2d3bbe.yaml
- reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
tags:
- microbiology
- lipolysis
- lipase
- causal-graphs
```
