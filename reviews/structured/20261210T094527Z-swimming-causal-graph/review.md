# Proton-driven bacterial swimming graph review

- Review: 20261210T094527Z-swimming-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T09:34:38Z
- Finished UTC: 2026-12-10T09:45:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative bacterial graph connects MotA-containing stators and proton motive force to rotation and observed liquid propulsion. Protein identity, experimental backgrounds and assay evidence tiers remain explicit; broader swimming mechanisms are not inferred.

## Scope And Provenance

The new graph, canonical and protein examples, added primary evidence and updated mechanism-gap rationale. The unchanged broad definition, historical source-scope correction, ontology identity and other discussion are context rather than newly re-curated content.

Selection: Graph-free microbial swimming record selected after lipolysis, with a bounded proton-driven bacterial branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 221617293536e573967e049a1f75ec4aafe71692.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000702 | data/traits/morphology/swimming_motility.yaml | maintained | swimming motility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000702 | The applied swimming record passed closed-schema validation. |
| audit-graphs | passed | True | traitmech:000702 | Corpus structural graph audit passed without new or blocking findings. |
| audit-graph-protein-taxa | passed | True | traitmech:000702 | Protein source and canonical organism are independently grounded. The K-12 accession taxon and MG1655 canonical taxon are intentionally distinct; their parent-child relation was verified separately. |
| audit-predicate-domains | passed | True | traitmech:000702 | No predicate-domain findings. |
| audit-snippets | passed | True | traitmech:000702 | No new or blocking snippet findings; existing baselines retained. |
| audit-uniprot | passed | True | traitmech:000702 | P09348 and its new use verified live; unchanged clean rows preserved. This was not a fresh network audit of every corpus accession. |
| ground-nodes | passed | True | traitmech:000702 | Node residual report regenerated through its maintained recipe. |
| ground-predicates | passed | True | traitmech:000702 | Predicate residual report regenerated through its maintained recipe. |
| audit-proposals | passed | True | traitmech:000702 | Proposal citation gate passed with the added primary bacterial example citation. |
| gen-pages | passed | True | traitmech:000702 | All affected pages regenerated through the maintained renderer. |
| gen-priority-dashboard | passed | True | traitmech:000702 | Priority dashboard regenerated from current records. |
| gen-discussions-data | passed | True | traitmech:000702 | Discussion data regenerated through the maintained CLAW recipe; unrelated generated theme changes were restored separately. |
| validate-history | passed | True | traitmech:000702 | Append-only Codex-attributed history and links validated. |
| validate-products | passed | True | traitmech:000702 | Ontology product ID-label gate passed. |
| Full-text graph evidence verification | passed | True | traitmech:000702 | All seven graph and protein evidence items match the acquired full text after whitespace/markup normalization. Relevant Boehm, Gabel and Darnton figures were inspected; original raw movies were not reanalyzed. |
| Full repository QC | passed | True | traitmech:000702 | Full QC completed on the committed swimming curation and regenerated artifacts. Structural checks do not imply scientific review of other records. |
| After PMF correction: ground-nodes | passed | True | traitmech:000702 | Reran the affected grounding or generated-product check after applying the existing PMF mapping. |
| After PMF correction: gen-pages | passed | True | traitmech:000702 | Reran the affected grounding or generated-product check after applying the existing PMF mapping. |

## Scientific And Domain Assessments

### Stator assembly and energetic dependence

graph: supported. Targets: traitmech:000702.

In swimming_motility_proton_driven_flagellar_propulsion, mota part-of stator_complex is supported by structural subunit membership. proton_motive_force powers stator_complex combines whole-motor de-energization with established stator-coupling context. stator_complex enables flagellar_rotation is supported by the MotA-deficient tethering experiment. The graph distinguishes these evidence tiers rather than calling them one isolated-stator assay.

### Active liquid displacement

evidence: supported. Targets: traitmech:000702.

flagellar_rotation causes flagellar_swimming uses directly observed AW405 bundle rotation and cell translation. flagellar_swimming confers swimming_trait uses MG1655-background liquid video tracking. Soft-agar spread, passive tether rotation and hydrodynamic torque estimates are not substituted for active liquid propulsion.

### Protein family, complex and organism identity

grounding: supported. Targets: traitmech:000702.

IPR022522 grounds the proteobacterial MotA family; GO:0120101 grounds the distinct stator complex. Native P09348 is an organism-specific protein example, not the complete complex or a mutant allele. The canonical MG1655 taxon 511145 is a verified child of the UniProt K-12 source taxon 83333. Exact taxon equality is not forced.

### Compatible experiments with distinct backgrounds

scope: supported. Targets: traitmech:000702.

The graph combines MG1655 genetic and liquid-tracking evidence, KAF95 de-energization, AW405 fluorescent imaging and structures from other named bacteria. This is a representative mechanistic synthesis, not a claim that all steps were measured in one strain. Neither a universal linear speed-PMF law nor a stator subunit count is encoded.

### Broader propulsion and optional regulation

completeness: supported. Targets: traitmech:000702.

The original mechanism gap remains open for other lineages and unresolved taxon anchors. Chemotaxis and YcgR regulation are not required components of swimming. The contextual Paul and Boehm YcgR studies use different interaction assays; this graph does not assert an exclusive YcgR target.

### Existing proposal-backed PMF mapping

grounding: supported. Targets: traitmech:000702.

The PMF STATE node reuses the reviewed repository mapping to proposed METPO:1007500. The source proposal and mapping are hashed inputs, and a second guarded event/history records the preflight correction.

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
| source-5 | doi:10.1016/j.molcel.2010.03.001; https://pmc.ncbi.nlm.nih.gov/articles/PMC2929022/ | context_only | Alternative YcgR interaction evidence, contextual boundary only; no new graph claim; CBORG Tavily extracted manuscript Markdown wrapped in JSON; not original HTML or XML |
| source-6 | source:uniprot:P09348-json; https://rest.uniprot.org/uniprotkb/P09348.json | context_only | Protein identity and primary experimental reference linkage; Original public API JSON |
| source-7 | source:interpro:IPR022522-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/ipr022522/ | context_only | Proteobacterial MotA semantic family identity; Original public API JSON |
| source-8 | source:quickgo:swimming-terms-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0120101,GO:0071973,GO:0009425,GO:0071977 | context_only | Live complex and swimming-process ontology identities; legacy stoichiometry not adopted; Original public API JSON |
| source-9 | source:uniprot:taxonomy-511145-json; https://rest.uniprot.org/taxonomy/511145.json | context_only | MG1655 identity and K-12 parent taxon; Original public API JSON |
| source-10 | source:cell:boehm2010-figure2-jpeg; https://www.cell.com/cms/10.1016/j.cell.2010.01.018/asset/29737b33-2ba6-4339-9f33-eb7055e7d09a/main.assets/gr2.jpg | supports | Original figure inspected for MotA variant and viscosity effects; Original source figure JPEG |
| source-11 | source:pmc:gabel2003-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ed43/166384/b8a1c0ced374/pq1533395002.jpg | supports | Original figure inspected for de-energization and rotation; Original source figure JPEG |
| source-12 | source:pmc:darnton2007-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4fef/1855780/bcf6d67f2303/zjb0050765560001.jpg | supports | Original figure inspected for rotating bundle in a swimming cell; Original source figure JPEG |
| pmf-mapping | mappings/node_grounding.tsv; proton motive force / STATE row; proposed METPO:1007500 in proposals/metpo_traitmech_v3 | context_only | Existing reviewed repository mapping, with proposal status retained; not a new upstream acceptance claim. |

## Limits And Additional Notes

- Author self-review only; no independent review or promotion to human REVIEWED status.
- One representative proton-driven bacterial branch; sodium-driven motors, archaeal archaella and microbial eukaryotic propulsion require separate evidence.
- Cross-experiment synthesis with explicit strain and assay boundaries; not a fully reconstructed pathway in one strain.
- The GO stator definition retains legacy A4B2 wording that differs from the inspected structural study. Only the complex-class identity is used; no stoichiometric assertion is inherited.
- Boehm full text is a provider-extracted publisher representation with some omitted leading inline text. Retained quotations, experimental context, source-linked protein identity and Figure 2 were checked; it is not labeled original HTML.
- Selected figures were inspected, but raw movies, experimental measurements and hydrodynamic models were not independently reanalyzed.
- Selected sources were durably registered with the literature CLI; Drive publication returned exit 2 and remains pending.
- The earlier swimming source-scope correction is preserved unchanged. This observation advances the optional graph/example gap and does not close the broader Cycle 11 cohort findings.
- The PMF node reuses proposed METPO:1007500 from an existing reviewed repository mapping; no new upstream identifier acceptance is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T094527Z-swimming-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Proton-driven bacterial swimming graph review
started_at: '2026-12-10T09:34:38Z'
finished_at: '2026-12-10T09:45:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; no independent
    or human scientific sign-off is implied.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The representative bacterial graph connects MotA-containing stators and proton
  motive force to rotation and observed liquid propulsion. Protein identity, experimental
  backgrounds and assay evidence tiers remain explicit; broader swimming mechanisms
  are not inferred.
source:
  git_revision: 221617293536e573967e049a1f75ec4aafe71692
  state: git_commit
  inputs:
  - path: data/traits/morphology/swimming_motility.yaml
    sha256: 9c18275bc484797071c332d273b5ca67f5691e0cf8b873f260bac51fc85cac50
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: history/records/swimming_motility/2026-12-10T092429Z-codex-696b2c.yaml
    sha256: b95f1550171ca914935af12059c047bde47abde0d6c4dccf1008ef7df4deb60f
    role: context
  - path: history/records/swimming_motility/2026-12-10T092906Z-codex-ab8242.yaml
    sha256: 5d7b7d566fbf50fcef518487de93b6bcd0b458d9b4f5163dc4c8097b63d8e6b5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: research/swimming-causal-curation-2026-12-10.md
    sha256: f6d1e4a70d4c57c4ec5dfdeb0d5dd7abb91e178676e35d26886b76a5adaebeb1
    role: context
  - path: research/swimming-causal-sources-2026-12-10.json
    sha256: 4a4cbbe825d919d2bb9b587283a11e4127d28e910c0dff1d11305f30f7532e67
    role: context
  - path: reviews/structured/20261011T185720Z-swimming-motility/review.yaml
    sha256: 929768c4bd99c8644f0431ad0aa0cb036ba3428096678d5ed74d041b285361dc
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: The new graph, canonical and protein examples, added primary evidence
    and updated mechanism-gap rationale. The unchanged broad definition, historical
    source-scope correction, ontology identity and other discussion are context rather
    than newly re-curated content.
  selection: Graph-free microbial swimming record selected after lipolysis, with a
    bounded proton-driven bacterial branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000702
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected by DO_NOT_WORK.md and untouched.
  - target: Other trait records
    reason: Outside this observation; successful corpus gates do not confer scientific
      coverage.
targets:
- target_id: traitmech:000702
  path: data/traits/morphology/swimming_motility.yaml
  label: swimming motility
  kind: maintained
  ownership_note: Microbial swimming trait; guarded curation with both history layers.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The applied swimming record passed closed-schema validation.
  target_ids:
  - traitmech:000702
  command: just validate-strict data/traits/morphology/swimming_motility.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Corpus structural graph audit passed without new or blocking findings.
  target_ids:
  - traitmech:000702
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Protein source and canonical organism are independently grounded. The K-12
    accession taxon and MG1655 canonical taxon are intentionally distinct; their parent-child
    relation was verified separately.
  target_ids:
  - traitmech:000702
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: No predicate-domain findings.
  target_ids:
  - traitmech:000702
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: No new or blocking snippet findings; existing baselines retained.
  target_ids:
  - traitmech:000702
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: P09348 and its new use verified live; unchanged clean rows preserved. This
    was not a fresh network audit of every corpus accession.
  target_ids:
  - traitmech:000702
  command: just audit-uniprot --merge-existing --accession P09348
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Node residual report regenerated through its maintained recipe.
  target_ids:
  - traitmech:000702
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Predicate residual report regenerated through its maintained recipe.
  target_ids:
  - traitmech:000702
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Proposal citation gate passed with the added primary bacterial example
    citation.
  target_ids:
  - traitmech:000702
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: All affected pages regenerated through the maintained renderer.
  target_ids:
  - traitmech:000702
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Priority dashboard regenerated from current records.
  target_ids:
  - traitmech:000702
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Discussion data regenerated through the maintained CLAW recipe; unrelated
    generated theme changes were restored separately.
  target_ids:
  - traitmech:000702
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Append-only Codex-attributed history and links validated.
  target_ids:
  - traitmech:000702
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Ontology product ID-label gate passed.
  target_ids:
  - traitmech:000702
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-quotes
  name: Full-text graph evidence verification
  status: passed
  required: true
  summary: All seven graph and protein evidence items match the acquired full text
    after whitespace/markup normalization. Relevant Boehm, Gabel and Darnton figures
    were inspected; original raw movies were not reanalyzed.
  target_ids:
  - traitmech:000702
  command: uv run python .temp/causal-20261210/check_swimming_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC completed on the committed swimming curation and regenerated artifacts.
    Structural checks do not imply scientific review of other records.
  target_ids:
  - traitmech:000702
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: refresh-ground-nodes
  name: 'After PMF correction: ground-nodes'
  status: passed
  required: true
  summary: Reran the affected grounding or generated-product check after applying
    the existing PMF mapping.
  target_ids:
  - traitmech:000702
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: refresh-gen-pages
  name: 'After PMF correction: gen-pages'
  status: passed
  required: true
  summary: Reran the affected grounding or generated-product check after applying
    the existing PMF mapping.
  target_ids:
  - traitmech:000702
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.cell.2010.01.018
  locator: https://www.cell.com/cell/fulltext/S0092-8674(10)00019-X
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Primary MotA perturbation, MG1655 liquid tracking and strain evidence;
    CBORG Tavily extracted Markdown wrapped in JSON; not original publisher HTML
  snapshot_sha256: 64f4742f417999d1033ce81b65a83a12d4ab025e14b0d3d0e16979e8144d4e36
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41564-020-0788-8
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7610383/fullTextXML
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Primary stator architecture; distinct organisms and constructs; Europe
    PMC full-text manuscript XML
  snapshot_sha256: 2250b535735358b44b02046731afdf6ad1fac623468bfd82d7145248b1a6b072
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1533395100
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC166384/
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Primary motor de-energization in KAF95; Original PMC HTML
  snapshot_sha256: 050e6b6fcfb9505dc10f7a0edf92d259ce077f4c3646bc16b47f4c1212c91b97
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/JB.01501-06
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1855780/
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Primary AW405 flagellar rotation and liquid propulsion imaging; Original
    PMC HTML
  snapshot_sha256: 9f7fe627914684ce322b920c0265990c5b9d31c3b9e568ab626cd97eab462a2d
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1016/j.molcel.2010.03.001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2929022/
  accessed_at: '2026-12-10T09:45:27Z'
  support: context_only
  summary: Alternative YcgR interaction evidence, contextual boundary only; no new
    graph claim; CBORG Tavily extracted manuscript Markdown wrapped in JSON; not original
    HTML or XML
  snapshot_sha256: fdeeb0e79ae803601cccd4aa361a60f20e93b5c7cdff193f3d55a14ead4d2d67
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P09348-json
  locator: https://rest.uniprot.org/uniprotkb/P09348.json
  accessed_at: '2026-12-10T09:45:27Z'
  support: context_only
  summary: Protein identity and primary experimental reference linkage; Original public
    API JSON
  snapshot_sha256: 57de3acc4c16c1ead53a455ed97053e025daa84cf36d3fa77b15c60941542279
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR022522-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/ipr022522/
  accessed_at: '2026-12-10T09:45:27Z'
  support: context_only
  summary: Proteobacterial MotA semantic family identity; Original public API JSON
  snapshot_sha256: f7a93fdb01b77a68d8d0e5c4a6cba78d58a92780a6740c4deff34183964e3353
- evidence_id: source-8
  kind: database
  reference: source:quickgo:swimming-terms-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0120101,GO:0071973,GO:0009425,GO:0071977
  accessed_at: '2026-12-10T09:45:27Z'
  support: context_only
  summary: Live complex and swimming-process ontology identities; legacy stoichiometry
    not adopted; Original public API JSON
  snapshot_sha256: ce898b0fead1d8aa97fa57577b1a4ab56f1507caae35af8d9bd2958eb1ca34d2
- evidence_id: source-9
  kind: database
  reference: source:uniprot:taxonomy-511145-json
  locator: https://rest.uniprot.org/taxonomy/511145.json
  accessed_at: '2026-12-10T09:45:27Z'
  support: context_only
  summary: MG1655 identity and K-12 parent taxon; Original public API JSON
  snapshot_sha256: 8c7240ff98ba3f1a09ede2ff2d6f6f3e61d4b7de276f8126112586f92685c931
- evidence_id: source-10
  kind: primary_source
  reference: source:cell:boehm2010-figure2-jpeg
  locator: https://www.cell.com/cms/10.1016/j.cell.2010.01.018/asset/29737b33-2ba6-4339-9f33-eb7055e7d09a/main.assets/gr2.jpg
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Original figure inspected for MotA variant and viscosity effects; Original
    source figure JPEG
  snapshot_sha256: eea1c093ba945e566d3a49259b447555d40d027065d4f31030adf99664557dd4
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:gabel2003-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ed43/166384/b8a1c0ced374/pq1533395002.jpg
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Original figure inspected for de-energization and rotation; Original source
    figure JPEG
  snapshot_sha256: ccecaa6dc15f5b2ec14d9d2f6b4af3f78225607157d09ab2a1d0d80c0a32afd4
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:darnton2007-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4fef/1855780/bcf6d67f2303/zjb0050765560001.jpg
  accessed_at: '2026-12-10T09:45:27Z'
  support: supports
  summary: Original figure inspected for rotating bundle in a swimming cell; Original
    source figure JPEG
  snapshot_sha256: 107d8e37fe5992d4bbdead3194fa869508bc33c1a8e82aee1192be049577d8c6
- evidence_id: pmf-mapping
  kind: authority
  reference: mappings/node_grounding.tsv
  locator: proton motive force / STATE row; proposed METPO:1007500 in proposals/metpo_traitmech_v3
  accessed_at: '2026-12-10T09:45:27Z'
  support: context_only
  summary: Existing reviewed repository mapping, with proposal status retained; not
    a new upstream acceptance claim.
  snapshot_sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
assessments:
- assessment_id: energy-and-rotation
  area: graph
  topic: Stator assembly and energetic dependence
  outcome: supported
  summary: In swimming_motility_proton_driven_flagellar_propulsion, mota part-of stator_complex
    is supported by structural subunit membership. proton_motive_force powers stator_complex
    combines whole-motor de-energization with established stator-coupling context.
    stator_complex enables flagellar_rotation is supported by the MotA-deficient tethering
    experiment. The graph distinguishes these evidence tiers rather than calling them
    one isolated-stator assay.
  target_ids:
  - traitmech:000702
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-10
  - source-11
- assessment_id: propulsion
  area: evidence
  topic: Active liquid displacement
  outcome: supported
  summary: flagellar_rotation causes flagellar_swimming uses directly observed AW405
    bundle rotation and cell translation. flagellar_swimming confers swimming_trait
    uses MG1655-background liquid video tracking. Soft-agar spread, passive tether
    rotation and hydrodynamic torque estimates are not substituted for active liquid
    propulsion.
  target_ids:
  - traitmech:000702
  evidence_ids:
  - source-1
  - source-4
  - source-10
  - source-12
- assessment_id: identity
  area: grounding
  topic: Protein family, complex and organism identity
  outcome: supported
  summary: IPR022522 grounds the proteobacterial MotA family; GO:0120101 grounds the
    distinct stator complex. Native P09348 is an organism-specific protein example,
    not the complete complex or a mutant allele. The canonical MG1655 taxon 511145
    is a verified child of the UniProt K-12 source taxon 83333. Exact taxon equality
    is not forced.
  target_ids:
  - traitmech:000702
  evidence_ids:
  - source-1
  - source-6
  - source-7
  - source-8
  - source-9
- assessment_id: scope
  area: scope
  topic: Compatible experiments with distinct backgrounds
  outcome: supported
  summary: The graph combines MG1655 genetic and liquid-tracking evidence, KAF95 de-energization,
    AW405 fluorescent imaging and structures from other named bacteria. This is a
    representative mechanistic synthesis, not a claim that all steps were measured
    in one strain. Neither a universal linear speed-PMF law nor a stator subunit count
    is encoded.
  target_ids:
  - traitmech:000702
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-8
- assessment_id: remaining-mechanisms
  area: completeness
  topic: Broader propulsion and optional regulation
  outcome: supported
  summary: The original mechanism gap remains open for other lineages and unresolved
    taxon anchors. Chemotaxis and YcgR regulation are not required components of swimming.
    The contextual Paul and Boehm YcgR studies use different interaction assays; this
    graph does not assert an exclusive YcgR target.
  target_ids:
  - traitmech:000702
  evidence_ids:
  - source-1
  - source-5
- assessment_id: pmf-identity
  area: grounding
  topic: Existing proposal-backed PMF mapping
  outcome: supported
  summary: The PMF STATE node reuses the reviewed repository mapping to proposed METPO:1007500.
    The source proposal and mapping are hashed inputs, and a second guarded event/history
    records the preflight correction.
  target_ids:
  - traitmech:000702
  evidence_ids:
  - pmf-mapping
findings: []
actions: []
limitations:
- Author self-review only; no independent review or promotion to human REVIEWED status.
- One representative proton-driven bacterial branch; sodium-driven motors, archaeal
  archaella and microbial eukaryotic propulsion require separate evidence.
- Cross-experiment synthesis with explicit strain and assay boundaries; not a fully
  reconstructed pathway in one strain.
- The GO stator definition retains legacy A4B2 wording that differs from the inspected
  structural study. Only the complex-class identity is used; no stoichiometric assertion
  is inherited.
- Boehm full text is a provider-extracted publisher representation with some omitted
  leading inline text. Retained quotations, experimental context, source-linked protein
  identity and Figure 2 were checked; it is not labeled original HTML.
- Selected figures were inspected, but raw movies, experimental measurements and hydrodynamic
  models were not independently reanalyzed.
- Selected sources were durably registered with the literature CLI; Drive publication
  returned exit 2 and remains pending.
- The earlier swimming source-scope correction is preserved unchanged. This observation
  advances the optional graph/example gap and does not close the broader Cycle 11
  cohort findings.
- The PMF node reuses proposed METPO:1007500 from an existing reviewed repository
  mapping; no new upstream identifier acceptance is asserted.
links:
- research/swimming-causal-curation-2026-12-10.md
- research/swimming-causal-sources-2026-12-10.json
- history/records/swimming_motility/2026-12-10T092429Z-codex-696b2c.yaml
- reviews/structured/20261011T185720Z-swimming-motility/review.yaml
- reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
- history/records/swimming_motility/2026-12-10T092906Z-codex-ab8242.yaml
tags:
- microbiology
- swimming-motility
- flagellar-motor
- causal-graphs
```
