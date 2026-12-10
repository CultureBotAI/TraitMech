# PAO1 type IV pilus and twitching graph review

- Review: 20261210T102904Z-pilus-and-twitching-causal-graphs
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T10:29:04Z
- Finished UTC: 2026-12-10T10:29:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two related graphs now distinguish dynamic filament production from productive surface translocation, with primary PAO1 genetic, structural and imaging evidence. Incorrect process groundings were removed or corrected; native protein examples and inference limits are explicit.

## Scope And Provenance

Full coverage of the revised causal graphs, new native protein examples, corrected PAO1 canonical anchors and new scope discussions. Definitions, mapping statuses, older record-level citations and the older species example remain context.

Selection: Coupled adjacent records selected after the motile parent review exposed incorrect GO process identities and review-led mechanism claims. The same PAO1 primary experiments support distinct morphology and movement outcomes.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 121468d675eb09337249b09bdd9053a22f78105b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000175 | data/traits/morphology/type_iv_pilus.yaml | maintained | type IV pilus |
| traitmech:000061 | data/traits/morphology/twitching_motility.yaml | maintained | twitching motility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| audit-graphs | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| audit-predicate-domains | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| audit-snippets | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| audit-uniprot | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| ground-nodes | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| ground-predicates | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| audit-proposals | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| check-biolink-coverage | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| gen-pages | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| gen-priority-dashboard | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| gen-discussions-data | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| validate-history | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| validate-products | passed | True | traitmech:000175, traitmech:000061 | Native validation or maintained regeneration completed successfully. Corpus checks do not confer scientific review of other records. |
| pilus source and isolated graph checks | passed | True | traitmech:000175 | 9 graph/protein excerpts match acquired text; isolated schema, graph, predicate-domain and protein-coverage checks pass. No new snippet findings. |
| twitching source and isolated graph checks | passed | True | traitmech:000061 | 14 graph/protein excerpts match acquired text; isolated schema, graph, predicate-domain and protein-coverage checks pass. One unchanged record-level missing-snippet warning at evidence[1] is explicitly retained; no new graph/protein snippet defects. |
| Full repository QC | passed | True | traitmech:000175, traitmech:000061 | Full QC passed on the final committed records, provenance and generated products, including the Biolink coverage refresh required by the preceding motility-parent change. |

## Scientific And Domain Assessments

### Dynamic filaments versus motility and unrelated GO activity

grounding: supported. Targets: traitmech:000175.

type_iv_pilus_extension_retraction_sketch removes GO:0071972 from the former dynamics node. Live QuickGO identifies it as peptidoglycan L,D-transpeptidase activity. Extension/retraction remain named processes without substituting broader assembly or movement terms. The trait definition and PROPOSED status are preserved.

### PilA-dependent production and PilB/PilT dynamics

graph: supported. Targets: traitmech:000175.

pila contributes to pilus_extension, pilb enables pilus_extension, and pilt enables pilus_retraction are supported by PAO1 deletion/complementation, surface-versus-intracellular pilin assays and live imaging. The compositional cycle edges do not assert unconditioned extension-to-retraction causation. Pilus dynamics identify morphology without requiring successful cell displacement.

### Native PAO1 examples and taxon-agnostic machinery

grounding: supported. Targets: traitmech:000175, traitmech:000061.

P04739, P22608 and P24559 verify native PAO1 PilA, PilB and PilT, taxon 208964/proteome UP000002438, with current annotation and sequence versions. Pilin and type IV-A PilB use family InterPro identities. PilT and complete complexes retain explicit label-only scopes; no accession stands for a complete machine or mutant allele.

### Exposure, attachment, retraction and displacement

graph: supported. Targets: traitmech:000061.

twitching_type_iv_pilus_retraction places GO:0043107 on pilus_dependent_translocation rather than assembly. Exposed filaments contribute to attachment; attachment stimulates retraction in the imaging assay; attached retraction contributes to measured cell displacement. The former direct pilus-presence-to-trait shortcut is removed. PilU dependence remains load-specific.

### Observed architecture and fitted models

evidence: supported. Targets: traitmech:000061.

PilQ and PilMNOP are represented as parts of the protein machine, whose central channel provides the observed surface-exposure route. Guo et al. explicitly study PAO1. Figure 3 integrates cryo-ET with fitted models; exact contacts, probable motor identity, PilC stoichiometry and proposed PilY1 gate dynamics are not promoted to resolved observations.

### Primary evidence and retained contextual literature

scope: supported. Targets: traitmech:000175, traitmech:000061.

Roberge and Burrows is used as review context. The prior Falcon report is a discovery lead. Genetic piliation, static structures and colony growth are distinguished from live-cell motility. Native mapping statuses are unchanged; record-level annotations outside the graph scope are not newly certified.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:interpro:IPR013374-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013374/ | context_only | Live type IV-A PilB semantic family identity, distinct from GspE and organism-specific accessions; Original public API JSON |
| source-2 | source:uniprot:P24559-json; https://rest.uniprot.org/uniprotkb/P24559.json | context_only | Native PAO1 PilT identity and ATCC 15692 strain alias; not a mutant allele; Original public API JSON |
| source-3 | source:quickgo:motile-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043107,GO:0071972 | context_only | Live identities distinguish pilus-dependent motility from assembly and unrelated peptidoglycan enzyme activity; supports both grounding corrections; Original public API JSON |
| source-4 | source:pmc:tala2019-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b84/6522360/945d37aa14d1/emss-81407-f003.jpg | supports | Inspected PilT/PilU mutant imaging, retraction and displacement distributions; Original source figure JPEG |
| source-5 | doi:10.1038/s41564-019-0378-9; https://pmc.ncbi.nlm.nih.gov/articles/PMC6522360/ | supports | Primary pilus imaging, attachment/retraction and load-dependent displacement; Original PMC HTML |
| source-6 | doi:10.1128/JB.01390-09; https://pmc.ncbi.nlm.nih.gov/articles/PMC2812951/ | supports | Primary PAO1 extension mutants and endogenous-locus complementation; strain provenance; Original PMC HTML |
| source-7 | source:uniprot:PAO1-pilA-pilB-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Native PAO1 PilA and PilB sequence identity, taxon, proteome and annotation versions; Original public API JSON |
| source-8 | source:interpro:IPR001082-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/ipr001082/ | context_only | Type IV pilin family identity; no universal helical stoichiometry inferred; Original public API JSON |
| source-9 | source:quickgo:pilus-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0044096,GO:0009297 | context_only | Pilus component and assembly ontology context; neither is an exact term for extension-retraction dynamics; Original public API JSON |
| source-10 | source:pmc:tala2019-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b84/6522360/49d4701f76e4/emss-81407-f001.jpg | supports | Inspected PilA deletion/complementation and flagellar controls in label-free pilus imaging; Original source figure JPEG |
| source-11 | source:pmc:bertrand2010-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5bce/2812951/17d10145b2f0/zjb9990993450002.jpg | supports | Inspected surface versus whole-cell PilA immunoblots, extension mutants and chromosomal complementation; Original source figure JPEG |
| source-12 | doi:10.1128/jb.00359-24; https://pmc.ncbi.nlm.nih.gov/articles/PMC11656802/ | context_only | Context only: review of PilB cofactors and architecture; primary experiments support the curated core; Original PMC HTML |
| source-13 | source:pmc:guo2024-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15fd/11525922/1919a0ac79c4/41467_2024_53638_Fig3_HTML.jpg | supports | Inspected cryo-ET map and fitted models; distinguishes direct density from inferred component architecture; Original source figure JPEG |
| source-14 | doi:10.1038/s41467-024-53638-y; https://pmc.ncbi.nlm.nih.gov/articles/PMC11525922/ | supports | Primary PAO1 cryo-ET with integrative model fitting; architecture and structural exposure route, not proof of proposed gate dynamics; Original PMC HTML |

## Limits And Additional Notes

- Curator self-review only; no new human approval or corpus-wide scientific completion is implied.
- Representative bacterial PAO1 mechanisms, not exhaustive bacterial or archaeal pilus diversity. Complete ATPase coupling, directional signaling and other lineages remain open scope.
- Genetic complementation, live-cell imaging and integrated structural modeling have different evidentiary limits. Raw movies, cryo-ET maps and quantitative measurements were not independently reanalyzed.
- Twitching record-level evidence[1] (Harshey 2003, DOI:10.1146/annurev.micro.57.030502.091014) retains its pre-existing missing-snippet warning. Record-level evidence was unchanged and lies outside this graph assessment.
- The Chiang 2008 ATPase abstract was found, but verified full text was not obtained through the attempted library, access-ladder and publisher routes. No source-specific enzyme conditions or new edges were inferred from it.
- Original source payloads remain private, with hashes and actual publication receipts in the manifest. Pending Drive publication is not reported as shared.
- The first motile-parent QC failed because the committed Biolink coverage report was stale. The maintained regeneration in this batch and final full QC resolve that product issue without changing the parent graph.
- Earlier corpus or upstream findings are not closed by this bounded observation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T102904Z-pilus-and-twitching-causal-graphs
kind: batch
repository: culturebotai/TraitMech
title: PAO1 type IV pilus and twitching graph review
started_at: '2026-12-10T10:29:04Z'
finished_at: '2026-12-10T10:29:04Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed the source-based review; this is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two related graphs now distinguish dynamic filament production from productive
  surface translocation, with primary PAO1 genetic, structural and imaging evidence.
  Incorrect process groundings were removed or corrected; native protein examples
  and inference limits are explicit.
source:
  git_revision: 121468d675eb09337249b09bdd9053a22f78105b
  state: git_commit
  inputs:
  - path: data/traits/morphology/twitching_motility.yaml
    sha256: 2f05f72c1d5cf4456cd99d595b5174bfd96f29e53c636333c63a883dc369be65
    role: target
  - path: data/traits/morphology/type_iv_pilus.yaml
    sha256: 970bf5080cf804e0b3a47145d384d156967eec4fb07ad8930d3f402d3a782753
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: history/records/twitching_motility/2026-12-10T100928Z-codex-fa2cd8.yaml
    sha256: e7ba7bb9fc5143a7f0e28184f9394b74641c1dd0a669c1db0d7fabea55a9905f
    role: context
  - path: history/records/type_iv_pilus/2026-12-10T100851Z-codex-2c6410.yaml
    sha256: a2ba6137497be2f5fbca6f1aa52c383c1333df1eff06a7d9d619f3d511eb5f31
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/pilus-and-twitching-causal-sources-2026-12-10.json
    sha256: 73c1afd4cd0b17015790cf89ce27a59ff95dc4027d9b58c6f851f09ef53e7b12
    role: context
  - path: research/pilus-causal-curation-2026-12-10.md
    sha256: 9213aaad53fb055c40cb0140bdcbe7331878c714e5adf11bb7a38cd1f190f0ea
    role: context
  - path: research/traits/morphology/twitching_motility-deep-research-falcon.md
    sha256: 25d29c5cdcc3c4b48a0361d0b3d2f5d01e4ad3a778c2d5dff9b265eaab94942c
    role: context
  - path: research/twitching-causal-curation-2026-12-10.md
    sha256: c5145f056692b8a6c3761a2a1e34edcfc798c09604a3e0ccef2c794e6934812c
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: Full coverage of the revised causal graphs, new native protein examples,
    corrected PAO1 canonical anchors and new scope discussions. Definitions, mapping
    statuses, older record-level citations and the older species example remain context.
  selection: Coupled adjacent records selected after the motile parent review exposed
    incorrect GO process identities and review-led mechanism claims. The same PAO1
    primary experiments support distinct morphology and movement outcomes.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - traitmech:000175
  - traitmech:000061
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected by DO_NOT_WORK.md and untouched.
  - target: Other motility and corpus records
    reason: Outside the two-record scientific scope; the motile parent is reviewed
      separately.
targets:
- target_id: traitmech:000175
  path: data/traits/morphology/type_iv_pilus.yaml
  label: type IV pilus
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/type_iv_pilus.yaml
    role: authoritative trait record
- target_id: traitmech:000061
  path: data/traits/morphology/twitching_motility.yaml
  label: twitching motility
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/twitching_motility.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just validate-strict data/traits/morphology/type_iv_pilus.yaml data/traits/morphology/twitching_motility.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just audit-uniprot --merge-existing --accession P04739 --accession P22608
    --accession P24559
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Native validation or maintained regeneration completed successfully. Corpus
    checks do not confer scientific review of other records.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: pilus-source-canary
  name: pilus source and isolated graph checks
  status: passed
  required: true
  summary: 9 graph/protein excerpts match acquired text; isolated schema, graph, predicate-domain
    and protein-coverage checks pass. No new snippet findings.
  target_ids:
  - traitmech:000175
  command: uv run python .temp/causal-20261210/check_pilus_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: twitching-source-canary
  name: twitching source and isolated graph checks
  status: passed
  required: true
  summary: 14 graph/protein excerpts match acquired text; isolated schema, graph,
    predicate-domain and protein-coverage checks pass. One unchanged record-level
    missing-snippet warning at evidence[1] is explicitly retained; no new graph/protein
    snippet defects.
  target_ids:
  - traitmech:000061
  command: uv run python .temp/causal-20261210/check_twitching_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the final committed records, provenance and generated
    products, including the Biolink coverage refresh required by the preceding motility-parent
    change.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:interpro:IPR013374-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013374/
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: Live type IV-A PilB semantic family identity, distinct from GspE and organism-specific
    accessions; Original public API JSON
  snapshot_sha256: 07da94ef6948e3d83f34d6c6655e6c09bdbdcbdd1c8d0026fe9c5740edad5a69
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P24559-json
  locator: https://rest.uniprot.org/uniprotkb/P24559.json
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: Native PAO1 PilT identity and ATCC 15692 strain alias; not a mutant allele;
    Original public API JSON
  snapshot_sha256: 085e98579b53ca3f5dc47bdae34597f4160b981fce3bd5b3e2df10d085e75f95
- evidence_id: source-3
  kind: database
  reference: source:quickgo:motile-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043107,GO:0071972
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: Live identities distinguish pilus-dependent motility from assembly and
    unrelated peptidoglycan enzyme activity; supports both grounding corrections;
    Original public API JSON
  snapshot_sha256: d1a3bb030ebad18ef5c8c8efc6f936cc2003d8df23a3d13ab583103a446543dc
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:tala2019-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b84/6522360/945d37aa14d1/emss-81407-f003.jpg
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Inspected PilT/PilU mutant imaging, retraction and displacement distributions;
    Original source figure JPEG
  snapshot_sha256: e66d3e80710cf241827119f8c9e0e4e95295a451658d6c9b79e4c31ae70016ed
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1038/s41564-019-0378-9
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6522360/
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Primary pilus imaging, attachment/retraction and load-dependent displacement;
    Original PMC HTML
  snapshot_sha256: 24e9d0c9f22fbfe70072a32367796ea46a34b961307125fd154e69cf343a5cb1
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/JB.01390-09
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2812951/
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Primary PAO1 extension mutants and endogenous-locus complementation; strain
    provenance; Original PMC HTML
  snapshot_sha256: 1dd7146d6f27d06d7339d187cb80fa6738d120eb33304907cc44f4b6a9b90709
- evidence_id: source-7
  kind: database
  reference: source:uniprot:PAO1-pilA-pilB-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: Native PAO1 PilA and PilB sequence identity, taxon, proteome and annotation
    versions; Original public API JSON
  snapshot_sha256: 8b986949634e679f475d294183ee5da246ee95765dd411491aca007cfc211347
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR001082-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/ipr001082/
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: Type IV pilin family identity; no universal helical stoichiometry inferred;
    Original public API JSON
  snapshot_sha256: 59b76546ba60d0b101b97ba0e2a012bb830b49fa32efeef596c68f076084b82d
- evidence_id: source-9
  kind: database
  reference: source:quickgo:pilus-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0044096,GO:0009297
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: Pilus component and assembly ontology context; neither is an exact term
    for extension-retraction dynamics; Original public API JSON
  snapshot_sha256: 67e6856ef2921b0001a3b970ec2d79040c14ef3680c1fe72d3f75562cf967bdc
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:tala2019-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b84/6522360/49d4701f76e4/emss-81407-f001.jpg
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Inspected PilA deletion/complementation and flagellar controls in label-free
    pilus imaging; Original source figure JPEG
  snapshot_sha256: cfa0c256c9f6a2d3d4424166097329d6d6ff93c88f7a0506a579e935c006c595
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:bertrand2010-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5bce/2812951/17d10145b2f0/zjb9990993450002.jpg
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Inspected surface versus whole-cell PilA immunoblots, extension mutants
    and chromosomal complementation; Original source figure JPEG
  snapshot_sha256: 1390417ffff83c5e1e94aed597c146503540b1d99dbe72e8b86879f22ace07d0
- evidence_id: source-12
  kind: authority
  reference: doi:10.1128/jb.00359-24
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11656802/
  accessed_at: '2026-12-10T10:29:04Z'
  support: context_only
  summary: 'Context only: review of PilB cofactors and architecture; primary experiments
    support the curated core; Original PMC HTML'
  snapshot_sha256: 7c6c12fe1c6dc88e0a15a550e071bf3e6b16ef09781b37d4fe0095e874e9743d
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:guo2024-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15fd/11525922/1919a0ac79c4/41467_2024_53638_Fig3_HTML.jpg
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Inspected cryo-ET map and fitted models; distinguishes direct density from
    inferred component architecture; Original source figure JPEG
  snapshot_sha256: 7714677cefcb55e0d51b2079507119c1f327ecf395ff7f111efd0d04adcb7b9f
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1038/s41467-024-53638-y
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11525922/
  accessed_at: '2026-12-10T10:29:04Z'
  support: supports
  summary: Primary PAO1 cryo-ET with integrative model fitting; architecture and structural
    exposure route, not proof of proposed gate dynamics; Original PMC HTML
  snapshot_sha256: c82dd1c0dc76e8780fa26b7da7ee7f3bc6b52d2bed1973998e2c9c8271a27d8b
assessments:
- assessment_id: pilus-identity
  area: grounding
  topic: Dynamic filaments versus motility and unrelated GO activity
  outcome: supported
  summary: type_iv_pilus_extension_retraction_sketch removes GO:0071972 from the former
    dynamics node. Live QuickGO identifies it as peptidoglycan L,D-transpeptidase
    activity. Extension/retraction remain named processes without substituting broader
    assembly or movement terms. The trait definition and PROPOSED status are preserved.
  target_ids:
  - traitmech:000175
  evidence_ids:
  - source-3
  - source-9
  - source-5
- assessment_id: pilus-core
  area: graph
  topic: PilA-dependent production and PilB/PilT dynamics
  outcome: supported
  summary: pila contributes to pilus_extension, pilb enables pilus_extension, and
    pilt enables pilus_retraction are supported by PAO1 deletion/complementation,
    surface-versus-intracellular pilin assays and live imaging. The compositional
    cycle edges do not assert unconditioned extension-to-retraction causation. Pilus
    dynamics identify morphology without requiring successful cell displacement.
  target_ids:
  - traitmech:000175
  evidence_ids:
  - source-6
  - source-5
  - source-11
  - source-10
- assessment_id: protein-identities
  area: grounding
  topic: Native PAO1 examples and taxon-agnostic machinery
  outcome: supported
  summary: P04739, P22608 and P24559 verify native PAO1 PilA, PilB and PilT, taxon
    208964/proteome UP000002438, with current annotation and sequence versions. Pilin
    and type IV-A PilB use family InterPro identities. PilT and complete complexes
    retain explicit label-only scopes; no accession stands for a complete machine
    or mutant allele.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  evidence_ids:
  - source-7
  - source-2
  - source-8
  - source-1
  - source-6
- assessment_id: twitching-process
  area: graph
  topic: Exposure, attachment, retraction and displacement
  outcome: supported
  summary: twitching_type_iv_pilus_retraction places GO:0043107 on pilus_dependent_translocation
    rather than assembly. Exposed filaments contribute to attachment; attachment stimulates
    retraction in the imaging assay; attached retraction contributes to measured cell
    displacement. The former direct pilus-presence-to-trait shortcut is removed. PilU
    dependence remains load-specific.
  target_ids:
  - traitmech:000061
  evidence_ids:
  - source-5
  - source-4
  - source-3
- assessment_id: structural-route
  area: evidence
  topic: Observed architecture and fitted models
  outcome: supported
  summary: PilQ and PilMNOP are represented as parts of the protein machine, whose
    central channel provides the observed surface-exposure route. Guo et al. explicitly
    study PAO1. Figure 3 integrates cryo-ET with fitted models; exact contacts, probable
    motor identity, PilC stoichiometry and proposed PilY1 gate dynamics are not promoted
    to resolved observations.
  target_ids:
  - traitmech:000061
  evidence_ids:
  - source-14
  - source-13
- assessment_id: context
  area: scope
  topic: Primary evidence and retained contextual literature
  outcome: supported
  summary: Roberge and Burrows is used as review context. The prior Falcon report
    is a discovery lead. Genetic piliation, static structures and colony growth are
    distinguished from live-cell motility. Native mapping statuses are unchanged;
    record-level annotations outside the graph scope are not newly certified.
  target_ids:
  - traitmech:000175
  - traitmech:000061
  evidence_ids:
  - source-12
  - source-6
  - source-5
findings: []
actions: []
limitations:
- Curator self-review only; no new human approval or corpus-wide scientific completion
  is implied.
- Representative bacterial PAO1 mechanisms, not exhaustive bacterial or archaeal pilus
  diversity. Complete ATPase coupling, directional signaling and other lineages remain
  open scope.
- Genetic complementation, live-cell imaging and integrated structural modeling have
  different evidentiary limits. Raw movies, cryo-ET maps and quantitative measurements
  were not independently reanalyzed.
- Twitching record-level evidence[1] (Harshey 2003, DOI:10.1146/annurev.micro.57.030502.091014)
  retains its pre-existing missing-snippet warning. Record-level evidence was unchanged
  and lies outside this graph assessment.
- The Chiang 2008 ATPase abstract was found, but verified full text was not obtained
  through the attempted library, access-ladder and publisher routes. No source-specific
  enzyme conditions or new edges were inferred from it.
- Original source payloads remain private, with hashes and actual publication receipts
  in the manifest. Pending Drive publication is not reported as shared.
- The first motile-parent QC failed because the committed Biolink coverage report
  was stale. The maintained regeneration in this batch and final full QC resolve that
  product issue without changing the parent graph.
- Earlier corpus or upstream findings are not closed by this bounded observation.
links:
- research/pilus-causal-curation-2026-12-10.md
- research/twitching-causal-curation-2026-12-10.md
- research/pilus-and-twitching-causal-sources-2026-12-10.json
- research/traits/morphology/twitching_motility-deep-research-falcon.md
- history/records/twitching_motility/2026-12-10T100928Z-codex-fa2cd8.yaml
- history/records/type_iv_pilus/2026-12-10T100851Z-codex-2c6410.yaml
tags:
- microbiology
- type-iv-pilus
- twitching
- causal-graphs
```
