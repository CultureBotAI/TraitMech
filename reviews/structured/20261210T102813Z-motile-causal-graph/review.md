# Representative bacterial motility graph review

- Review: 20261210T102813Z-motile-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T10:17:36Z
- Finished UTC: 2026-12-10T10:28:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised graph supports representative bacterial propulsion and distinguishes it from motor-direction control. Primary genetic, biochemical and imaging evidence replaces generic mechanism prose, with explicit strain, assay and inference boundaries.

## Scope And Provenance

The revised causal graph, refreshed protein examples, corrected canonical anchor and new scope discussion. The existing definition, mapping status and older species examples remain context rather than newly re-curated content.

Selection: Motility parent selected after completing the swimming child because its graph combined multiple mechanisms and reversed the motor-switch regulatory direction.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 121468d675eb09337249b09bdd9053a22f78105b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000702 | data/traits/morphology/motile.yaml | maintained | motile |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-graphs | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-graph-protein-taxa | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-predicate-domains | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-snippets | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-uniprot | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| ground-nodes | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| ground-predicates | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| audit-proposals | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| gen-pages | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| gen-priority-dashboard | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| gen-discussions-data | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| validate-history | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| validate-products | passed | True | METPO:1000702 | Native check or maintained regeneration completed successfully; corpus checks do not confer scientific review of other records. |
| After PilB grounding: audit-graphs | passed | True | METPO:1000702 | Affected report regenerated after the PilB family grounding correction. |
| After PilB grounding: audit-graph-protein-taxa | passed | True | METPO:1000702 | Affected report regenerated after the PilB family grounding correction. |
| Source evidence and isolated graph canary | passed | True | METPO:1000702 | All twenty graph/protein evidence items match the acquired text after normalization. The isolated schema, graph, domain, snippet and protein-coverage checks pass. Selected figures were inspected; raw movies were not reanalyzed. |
| Full repository QC | passed | True | METPO:1000702 | Full QC passed on the committed record, source metadata, history and generated products. |
| Biolink coverage regeneration | passed | True | METPO:1000702 | Initial full QC on 58fc1f7077 found this derived report stale. The maintained recipe regenerated it in the paired pilus/twitching curation, followed by successful full QC on the final committed state. |

## Scientific And Domain Assessments

### Energetic input, stator and propulsion

graph: supported. Targets: METPO:1000702.

MotA membership, PMF input, stator-dependent rotation and observed liquid propulsion retain the source boundaries established for the swimming child. PMF is a state using the existing proposal-backed mapping; no numerical stoichiometry or universal speed law is inherited.

### Propulsion versus direction control

graph: supported. Targets: METPO:1000702.

chey_response_regulator binds flagellar_c_ring and flagellar_c_ring regulates flagellar_rotation replace the reversed switch-to-upstream-signaling claim. Phosphorylation-dependent binding uses engineered constructs in RP3098; FliM variants in DFB228 distinguish smooth swimming from lost switching. CheY is not asserted to be necessary for the motile disposition.

### Extension, attachment, retraction and surface displacement

evidence: supported. Targets: METPO:1000702.

PilB genetic deletion/complementation and pilin assays support extension. PilT mutant imaging supports retraction. Attachment timing and displacement measurements connect attached retraction to twitching on glass. PilU effects depend on load, and the liquid surrounding a surface-attached cell is not a swimming assay.

### SprB movement, energization and mechanical coupling

evidence: supported. Targets: METPO:1000702.

UW101 SprB tracking, deletion/antiserum perturbations and CCCP washout support a bounded gliding branch. SprB movement also occurs in nontranslocating cells, so substrate coupling is explicitly required. Helical-track geometry remains model-based; this paper is not used to claim resolution of a particular Gld motor architecture.

### Native proteins, strain identity and process identity

grounding: supported. Targets: METPO:1000702.

Native PAO1 PilT is paired with its primary strain example. Native K-12 MotA and CheY remain distinct from complete complexes or engineered fusions. The canonical MG1655 anchor is independently documented rather than forced onto the CheY experimental strains. Live InterPro grounds the type IV-A PilB family to IPR013374. Live QuickGO verifies GO:0043107 as type IV pilus-dependent motility. Existing broader CheY receiver-family cross-references are not mislabeled as an exact CheY family.

### Cross-species and contextual evidence

scope: supported. Targets: METPO:1000702.

O’Hara surface-colony experiments and Thunes F. columnare experiments informed source triage but are not substituted for individual ATPase assays or UW101 SprB tracking. The graph is a cross-experiment synthesis, not a single organism containing every branch.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.cell.2010.01.018; https://www.cell.com/cell/fulltext/S0092-8674(10)00019-X | supports | Primary MotA perturbation, MG1655 liquid tracking and strain evidence; CBORG Tavily extracted Markdown wrapped in JSON; not original publisher HTML |
| source-2 | doi:10.1038/s41564-020-0788-8; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7610383/fullTextXML | supports | Primary stator architecture; distinct organisms and constructs; Europe PMC full-text manuscript XML |
| source-3 | doi:10.1073/pnas.1533395100; https://pmc.ncbi.nlm.nih.gov/articles/PMC166384/ | supports | Primary motor de-energization in KAF95; Original PMC HTML |
| source-4 | doi:10.1128/JB.01501-06; https://pmc.ncbi.nlm.nih.gov/articles/PMC1855780/ | supports | Primary AW405 flagellar rotation and liquid propulsion imaging; Original PMC HTML |
| source-5 | source:uniprot:P09348-json; https://rest.uniprot.org/uniprotkb/P09348.json | context_only | Protein identity and primary experimental reference linkage; Original public API JSON |
| source-6 | source:interpro:IPR022522-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/ipr022522/ | context_only | Proteobacterial MotA semantic family identity; Original public API JSON |
| source-7 | source:quickgo:swimming-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0120101,GO:0071973,GO:0009425,GO:0071977 | context_only | Live complex and swimming-process ontology identities; legacy stoichiometry not adopted; Original public API JSON |
| source-8 | source:uniprot:taxonomy-511145-json; https://rest.uniprot.org/taxonomy/511145.json | context_only | MG1655 identity and K-12 parent taxon; Original public API JSON |
| source-9 | source:cell:boehm2010-figure2-jpeg; https://www.cell.com/cms/10.1016/j.cell.2010.01.018/asset/29737b33-2ba6-4339-9f33-eb7055e7d09a/main.assets/gr2.jpg | supports | Original figure inspected for MotA variant and viscosity effects; Original source figure JPEG |
| source-10 | source:pmc:gabel2003-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ed43/166384/b8a1c0ced374/pq1533395002.jpg | supports | Original figure inspected for de-energization and rotation; Original source figure JPEG |
| source-11 | source:pmc:darnton2007-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4fef/1855780/bcf6d67f2303/zjb0050765560001.jpg | supports | Original figure inspected for rotating bundle in a swimming cell; Original source figure JPEG |
| source-12 | source:interpro:IPR013374-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013374/ | context_only | Live type IV-A PilB semantic family identity, distinct from GspE and organism-specific accessions; Original public API JSON |
| source-13 | source:uniprot:P24559-json; https://rest.uniprot.org/uniprotkb/P24559.json | context_only | Native PAO1 PilT identity and ATCC 15692 strain alias; not a mutant allele; Original public API JSON |
| source-14 | source:quickgo:motile-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043107,GO:0071972 | context_only | Verified motile twitching-process grounding; separate type-IV-pilus record carries an unrelated GO identifier requiring follow-up; Original public API JSON |
| source-15 | source:uniprot:P0AE67-json; https://rest.uniprot.org/uniprotkb/P0AE67.json | context_only | Native K-12 CheY identity and broader InterPro cross-references; not fusion sequence proof; Original public API JSON |
| source-16 | source:pmc:sarkar2010-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9381/2889077/ba838476bbcb/pnas.1000935107fig03.jpg | supports | Inspected binding and soft-agar panel; not an image of a direct liquid-swimming assay; Original source figure JPEG |
| source-17 | source:pmc:tala2019-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b84/6522360/945d37aa14d1/emss-81407-f003.jpg | supports | Inspected PilT/PilU mutant imaging, retraction and displacement distributions; Original source figure JPEG |
| source-18 | source:pmc:nakane2013-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2c5a/3704026/c8ed587ff3e4/pnas.1219753110fig02.jpg | supports | Inspected SprB imaging, kymograph and cell velocity distributions; Original source figure JPEG |
| source-19 | doi:10.1073/pnas.1000935107; https://pmc.ncbi.nlm.nih.gov/articles/PMC2889077/ | supports | Primary CheY/switch binding and motor-direction experiments; Original PMC HTML |
| source-20 | doi:10.1128/msphere.00390-24; https://pmc.ncbi.nlm.nih.gov/articles/PMC11423576/ | context_only | Context only: surface hydrophilicity/colony assays, not direct evidence for individual ATPase action; Original PMC HTML |
| source-21 | doi:10.1128/jb.00068-24; https://pmc.ncbi.nlm.nih.gov/articles/PMC11025331/ | context_only | Context only: distinct F. columnare perturbations; no substitution for F. johnsoniae SprB tracking; Original PMC HTML |
| source-22 | doi:10.1038/s41564-019-0378-9; https://pmc.ncbi.nlm.nih.gov/articles/PMC6522360/ | supports | Primary pilus imaging, attachment/retraction and load-dependent displacement; Original PMC HTML |
| source-23 | doi:10.1073/pnas.1219753110; https://pmc.ncbi.nlm.nih.gov/articles/PMC3704026/ | supports | Primary UW101 SprB/cell imaging and whole-cell energetic perturbation; Original PMC HTML |
| source-24 | doi:10.1128/JB.01390-09; https://pmc.ncbi.nlm.nih.gov/articles/PMC2812951/ | supports | Primary PAO1 extension mutants and endogenous-locus complementation; strain provenance; Original PMC HTML |

## Limits And Additional Notes

- Curator self-review only. Existing mapping status is preserved without implying new human approval.
- Representative bacterial branches, not exhaustive coverage of microbial motility. Sodium motors, archaella, other gliding systems and microbial eukaryotic propulsion remain open scope.
- The native CheY example does not certify a mutant/fusion sequence or exact strain equivalence; the independently supported MotA/MG1655 branch supplies the canonical anchor.
- Live-cell measurements, biochemical binding and whole-cell energetic perturbations have distinct evidentiary scope. Raw movies, measurements and physical models were not independently reanalyzed.
- Original and provider-derived representations remain distinguished in the source manifest; selected publication status varies by receipt and pending items are not claimed shared.
- Adjacent type-IV-pilus and twitching graph changes are assessed in a separate paired observation; this review covers the motile parent only.
- Earlier cohort-wide source-limited or upstream findings are not closed by this record-scoped observation.
- The selected accession audit initially failed on stale annotation versions in chemotaxis and twitching_motility. Those two records received guarded metadata-only refreshes and history, with unchanged sequence versions. Subsequent twitching graph curation is assessed separately; both scientific graphs remain outside this review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T102813Z-motile-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative bacterial motility graph review
started_at: '2026-12-10T10:17:36Z'
finished_at: '2026-12-10T10:28:13Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; no independent
    or human sign-off is implied.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised graph supports representative bacterial propulsion and distinguishes
  it from motor-direction control. Primary genetic, biochemical and imaging evidence
  replaces generic mechanism prose, with explicit strain, assay and inference boundaries.
source:
  git_revision: 121468d675eb09337249b09bdd9053a22f78105b
  state: git_commit
  inputs:
  - path: data/traits/morphology/motile.yaml
    sha256: c8e0f839346051742bb9c65be756506e14f046d8e4b7739842893c253098a0fa
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: history/records/motile/2026-12-10T094604Z-codex-a80636.yaml
    sha256: 115d736d77aa9e3d2a7db5621dc8217597f127693a6b1800b794e9516fac1132
    role: context
  - path: history/records/motile/2026-12-10T094909Z-codex-9e8049.yaml
    sha256: ffcf1fb93af99a9cb00372a2fe724082b385043dac8b23eb464c2f1186c23795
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
  - path: research/motile-causal-curation-2026-12-10.md
    sha256: 9e90ad17902760deaf25021423800af3a850162130ddd3a0a5d8f5cc3a8b4e56
    role: context
  - path: research/motile-causal-sources-2026-12-10.json
    sha256: 0dcc4ebd25ca2da7eabf10c6db502255e39bfeb6d1694560aa8e727dcc74d270
    role: context
  - path: research/swimming-causal-curation-2026-12-10.md
    sha256: f6d1e4a70d4c57c4ec5dfdeb0d5dd7abb91e178676e35d26886b76a5adaebeb1
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: The revised causal graph, refreshed protein examples, corrected canonical
    anchor and new scope discussion. The existing definition, mapping status and older
    species examples remain context rather than newly re-curated content.
  selection: Motility parent selected after completing the swimming child because
    its graph combined multiple mechanisms and reversed the motor-switch regulatory
    direction.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000702
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected by DO_NOT_WORK.md and untouched.
  - target: Other motility records and corpus records
    reason: Outside this observation; adjacent pilus/twitching graph changes are assessed
      separately.
targets:
- target_id: METPO:1000702
  path: data/traits/morphology/motile.yaml
  label: motile
  kind: maintained
  ownership_note: Broad microbial locomotion record; existing branches require independent
    evidence checks.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just validate-strict data/traits/morphology/motile.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just audit-uniprot --merge-existing --accession P09348 --accession P0AE67
    --accession P24559
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Native check or maintained regeneration completed successfully; corpus
    checks do not confer scientific review of other records.
  target_ids:
  - METPO:1000702
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: refresh-audit-graphs
  name: 'After PilB grounding: audit-graphs'
  status: passed
  required: true
  summary: Affected report regenerated after the PilB family grounding correction.
  target_ids:
  - METPO:1000702
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: refresh-audit-graph-protein-taxa
  name: 'After PilB grounding: audit-graph-protein-taxa'
  status: passed
  required: true
  summary: Affected report regenerated after the PilB family grounding correction.
  target_ids:
  - METPO:1000702
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: full-text-quotes
  name: Source evidence and isolated graph canary
  status: passed
  required: true
  summary: All twenty graph/protein evidence items match the acquired text after normalization.
    The isolated schema, graph, domain, snippet and protein-coverage checks pass.
    Selected figures were inspected; raw movies were not reanalyzed.
  target_ids:
  - METPO:1000702
  command: uv run python .temp/causal-20261210/check_motile_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed record, source metadata, history and generated
    products.
  target_ids:
  - METPO:1000702
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: refresh-biolink-coverage
  name: Biolink coverage regeneration
  status: passed
  required: true
  summary: Initial full QC on 58fc1f7077 found this derived report stale. The maintained
    recipe regenerated it in the paired pilus/twitching curation, followed by successful
    full QC on the final committed state.
  target_ids:
  - METPO:1000702
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.cell.2010.01.018
  locator: https://www.cell.com/cell/fulltext/S0092-8674(10)00019-X
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary MotA perturbation, MG1655 liquid tracking and strain evidence;
    CBORG Tavily extracted Markdown wrapped in JSON; not original publisher HTML
  snapshot_sha256: 64f4742f417999d1033ce81b65a83a12d4ab025e14b0d3d0e16979e8144d4e36
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41564-020-0788-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7610383/fullTextXML
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary stator architecture; distinct organisms and constructs; Europe
    PMC full-text manuscript XML
  snapshot_sha256: 2250b535735358b44b02046731afdf6ad1fac623468bfd82d7145248b1a6b072
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1533395100
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC166384/
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary motor de-energization in KAF95; Original PMC HTML
  snapshot_sha256: 050e6b6fcfb9505dc10f7a0edf92d259ce077f4c3646bc16b47f4c1212c91b97
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/JB.01501-06
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1855780/
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary AW405 flagellar rotation and liquid propulsion imaging; Original
    PMC HTML
  snapshot_sha256: 9f7fe627914684ce322b920c0265990c5b9d31c3b9e568ab626cd97eab462a2d
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P09348-json
  locator: https://rest.uniprot.org/uniprotkb/P09348.json
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Protein identity and primary experimental reference linkage; Original public
    API JSON
  snapshot_sha256: 57de3acc4c16c1ead53a455ed97053e025daa84cf36d3fa77b15c60941542279
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR022522-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/ipr022522/
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Proteobacterial MotA semantic family identity; Original public API JSON
  snapshot_sha256: f7a93fdb01b77a68d8d0e5c4a6cba78d58a92780a6740c4deff34183964e3353
- evidence_id: source-7
  kind: database
  reference: source:quickgo:swimming-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0120101,GO:0071973,GO:0009425,GO:0071977
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Live complex and swimming-process ontology identities; legacy stoichiometry
    not adopted; Original public API JSON
  snapshot_sha256: ce898b0fead1d8aa97fa57577b1a4ab56f1507caae35af8d9bd2958eb1ca34d2
- evidence_id: source-8
  kind: database
  reference: source:uniprot:taxonomy-511145-json
  locator: https://rest.uniprot.org/taxonomy/511145.json
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: MG1655 identity and K-12 parent taxon; Original public API JSON
  snapshot_sha256: 8c7240ff98ba3f1a09ede2ff2d6f6f3e61d4b7de276f8126112586f92685c931
- evidence_id: source-9
  kind: primary_source
  reference: source:cell:boehm2010-figure2-jpeg
  locator: https://www.cell.com/cms/10.1016/j.cell.2010.01.018/asset/29737b33-2ba6-4339-9f33-eb7055e7d09a/main.assets/gr2.jpg
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Original figure inspected for MotA variant and viscosity effects; Original
    source figure JPEG
  snapshot_sha256: eea1c093ba945e566d3a49259b447555d40d027065d4f31030adf99664557dd4
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:gabel2003-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ed43/166384/b8a1c0ced374/pq1533395002.jpg
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Original figure inspected for de-energization and rotation; Original source
    figure JPEG
  snapshot_sha256: ccecaa6dc15f5b2ec14d9d2f6b4af3f78225607157d09ab2a1d0d80c0a32afd4
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:darnton2007-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4fef/1855780/bcf6d67f2303/zjb0050765560001.jpg
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Original figure inspected for rotating bundle in a swimming cell; Original
    source figure JPEG
  snapshot_sha256: 107d8e37fe5992d4bbdead3194fa869508bc33c1a8e82aee1192be049577d8c6
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR013374-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013374/
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Live type IV-A PilB semantic family identity, distinct from GspE and organism-specific
    accessions; Original public API JSON
  snapshot_sha256: 07da94ef6948e3d83f34d6c6655e6c09bdbdcbdd1c8d0026fe9c5740edad5a69
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P24559-json
  locator: https://rest.uniprot.org/uniprotkb/P24559.json
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Native PAO1 PilT identity and ATCC 15692 strain alias; not a mutant allele;
    Original public API JSON
  snapshot_sha256: 085e98579b53ca3f5dc47bdae34597f4160b981fce3bd5b3e2df10d085e75f95
- evidence_id: source-14
  kind: database
  reference: source:quickgo:motile-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043107,GO:0071972
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Verified motile twitching-process grounding; separate type-IV-pilus record
    carries an unrelated GO identifier requiring follow-up; Original public API JSON
  snapshot_sha256: d1a3bb030ebad18ef5c8c8efc6f936cc2003d8df23a3d13ab583103a446543dc
- evidence_id: source-15
  kind: database
  reference: source:uniprot:P0AE67-json
  locator: https://rest.uniprot.org/uniprotkb/P0AE67.json
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: Native K-12 CheY identity and broader InterPro cross-references; not fusion
    sequence proof; Original public API JSON
  snapshot_sha256: 2b48a9904edb5015582131881d3f45f04b7f7d8debccb21d949b2e105a94d391
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:sarkar2010-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9381/2889077/ba838476bbcb/pnas.1000935107fig03.jpg
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Inspected binding and soft-agar panel; not an image of a direct liquid-swimming
    assay; Original source figure JPEG
  snapshot_sha256: f05331f690897794656803656c40860ae27c44b6c8cef7114e97866a989905fe
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:tala2019-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b84/6522360/945d37aa14d1/emss-81407-f003.jpg
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Inspected PilT/PilU mutant imaging, retraction and displacement distributions;
    Original source figure JPEG
  snapshot_sha256: e66d3e80710cf241827119f8c9e0e4e95295a451658d6c9b79e4c31ae70016ed
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:nakane2013-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2c5a/3704026/c8ed587ff3e4/pnas.1219753110fig02.jpg
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Inspected SprB imaging, kymograph and cell velocity distributions; Original
    source figure JPEG
  snapshot_sha256: 4a6509145d4b963543b11f641e118e69299daef6e1083f93cd1d586618924e61
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1073/pnas.1000935107
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2889077/
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary CheY/switch binding and motor-direction experiments; Original PMC
    HTML
  snapshot_sha256: 88ad417a967e15b350ebe342d7a59679bd3c3f655a88782a96cd9e9ed6e1483e
- evidence_id: source-20
  kind: primary_source
  reference: doi:10.1128/msphere.00390-24
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11423576/
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: 'Context only: surface hydrophilicity/colony assays, not direct evidence
    for individual ATPase action; Original PMC HTML'
  snapshot_sha256: 2922915c5400ab2d3f170e060456283057d728468ef836474512ffbadcce5599
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1128/jb.00068-24
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11025331/
  accessed_at: '2026-12-10T10:28:13Z'
  support: context_only
  summary: 'Context only: distinct F. columnare perturbations; no substitution for
    F. johnsoniae SprB tracking; Original PMC HTML'
  snapshot_sha256: d1a6c6d7d67f503031228e9ddb4ef5f4ac8496851ca2b0d02abf200a76934b36
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1038/s41564-019-0378-9
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6522360/
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary pilus imaging, attachment/retraction and load-dependent displacement;
    Original PMC HTML
  snapshot_sha256: 24e9d0c9f22fbfe70072a32367796ea46a34b961307125fd154e69cf343a5cb1
- evidence_id: source-23
  kind: primary_source
  reference: doi:10.1073/pnas.1219753110
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3704026/
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary UW101 SprB/cell imaging and whole-cell energetic perturbation;
    Original PMC HTML
  snapshot_sha256: 93af52f1c65c31a94bfff2b6618f1aa3584c6912dd4e429a4178c87549f91baf
- evidence_id: source-24
  kind: primary_source
  reference: doi:10.1128/JB.01390-09
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2812951/
  accessed_at: '2026-12-10T10:28:13Z'
  support: supports
  summary: Primary PAO1 extension mutants and endogenous-locus complementation; strain
    provenance; Original PMC HTML
  snapshot_sha256: 1dd7146d6f27d06d7339d187cb80fa6738d120eb33304907cc44f4b6a9b90709
assessments:
- assessment_id: flagellar-propulsion
  area: graph
  topic: Energetic input, stator and propulsion
  outcome: supported
  summary: MotA membership, PMF input, stator-dependent rotation and observed liquid
    propulsion retain the source boundaries established for the swimming child. PMF
    is a state using the existing proposal-backed mapping; no numerical stoichiometry
    or universal speed law is inherited.
  target_ids:
  - METPO:1000702
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
- assessment_id: switch-direction
  area: graph
  topic: Propulsion versus direction control
  outcome: supported
  summary: chey_response_regulator binds flagellar_c_ring and flagellar_c_ring regulates
    flagellar_rotation replace the reversed switch-to-upstream-signaling claim. Phosphorylation-dependent
    binding uses engineered constructs in RP3098; FliM variants in DFB228 distinguish
    smooth swimming from lost switching. CheY is not asserted to be necessary for
    the motile disposition.
  target_ids:
  - METPO:1000702
  evidence_ids:
  - source-19
  - source-16
  - source-15
- assessment_id: twitching
  area: evidence
  topic: Extension, attachment, retraction and surface displacement
  outcome: supported
  summary: PilB genetic deletion/complementation and pilin assays support extension.
    PilT mutant imaging supports retraction. Attachment timing and displacement measurements
    connect attached retraction to twitching on glass. PilU effects depend on load,
    and the liquid surrounding a surface-attached cell is not a swimming assay.
  target_ids:
  - METPO:1000702
  evidence_ids:
  - source-24
  - source-22
  - source-17
  - source-13
- assessment_id: gliding
  area: evidence
  topic: SprB movement, energization and mechanical coupling
  outcome: supported
  summary: UW101 SprB tracking, deletion/antiserum perturbations and CCCP washout
    support a bounded gliding branch. SprB movement also occurs in nontranslocating
    cells, so substrate coupling is explicitly required. Helical-track geometry remains
    model-based; this paper is not used to claim resolution of a particular Gld motor
    architecture.
  target_ids:
  - METPO:1000702
  evidence_ids:
  - source-23
  - source-18
- assessment_id: identities
  area: grounding
  topic: Native proteins, strain identity and process identity
  outcome: supported
  summary: Native PAO1 PilT is paired with its primary strain example. Native K-12
    MotA and CheY remain distinct from complete complexes or engineered fusions. The
    canonical MG1655 anchor is independently documented rather than forced onto the
    CheY experimental strains. Live InterPro grounds the type IV-A PilB family to
    IPR013374. Live QuickGO verifies GO:0043107 as type IV pilus-dependent motility.
    Existing broader CheY receiver-family cross-references are not mislabeled as an
    exact CheY family.
  target_ids:
  - METPO:1000702
  evidence_ids:
  - source-5
  - source-15
  - source-8
  - source-14
  - source-12
- assessment_id: context-boundaries
  area: scope
  topic: Cross-species and contextual evidence
  outcome: supported
  summary: O’Hara surface-colony experiments and Thunes F. columnare experiments informed
    source triage but are not substituted for individual ATPase assays or UW101 SprB
    tracking. The graph is a cross-experiment synthesis, not a single organism containing
    every branch.
  target_ids:
  - METPO:1000702
  evidence_ids:
  - source-20
  - source-21
findings: []
actions: []
limitations:
- Curator self-review only. Existing mapping status is preserved without implying
  new human approval.
- Representative bacterial branches, not exhaustive coverage of microbial motility.
  Sodium motors, archaella, other gliding systems and microbial eukaryotic propulsion
  remain open scope.
- The native CheY example does not certify a mutant/fusion sequence or exact strain
  equivalence; the independently supported MotA/MG1655 branch supplies the canonical
  anchor.
- Live-cell measurements, biochemical binding and whole-cell energetic perturbations
  have distinct evidentiary scope. Raw movies, measurements and physical models were
  not independently reanalyzed.
- Original and provider-derived representations remain distinguished in the source
  manifest; selected publication status varies by receipt and pending items are not
  claimed shared.
- Adjacent type-IV-pilus and twitching graph changes are assessed in a separate paired
  observation; this review covers the motile parent only.
- Earlier cohort-wide source-limited or upstream findings are not closed by this record-scoped
  observation.
- The selected accession audit initially failed on stale annotation versions in chemotaxis
  and twitching_motility. Those two records received guarded metadata-only refreshes
  and history, with unchanged sequence versions. Subsequent twitching graph curation
  is assessed separately; both scientific graphs remain outside this review.
links:
- research/motile-causal-curation-2026-12-10.md
- research/motile-causal-sources-2026-12-10.json
- research/swimming-causal-curation-2026-12-10.md
- reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
- history/records/motile/2026-12-10T094604Z-codex-a80636.yaml
- history/records/motile/2026-12-10T094909Z-codex-9e8049.yaml
tags:
- microbiology
- motility
- causal-graphs
```
