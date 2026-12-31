# PA14 conditional swarming mechanism review

- Review: 20261210T114320Z-swarming-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T10:44:54Z
- Finished UTC: 2026-12-10T11:43:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised PA14 graph distinguishes HAA precursor chemistry and wetting from flagellar movement, extracellular-preparation inhibition and SadB-associated pattern responses. Strain, mixture and surface-condition boundaries replace universal surfactant/hyperflagellation assertions.

## Scope And Provenance

Every node and edge of the revised swarming graph, two native protein examples, added PA14 canonical example and new discussion. Definition, mapping status, prior Proteus example and old record-level citations remain unchanged context.

Selection: Adjacent motility record selected after live inspection found a generic nonmechanistic review-led graph. Primary enzyme, colony-perturbation and gel-comparison studies were inspected against prior provider leads.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f87ec5bf5d0f33a98f377e516fd716ba2a82d581.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000062 | data/traits/morphology/swarming_motility.yaml | maintained | swarming motility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000062 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| Source and graph canary | passed | True | traitmech:000062 | Sixteen graph/protein excerpts match the acquired sources. Isolated graph, predicate and protein/taxon checks pass. The exact unchanged record-level Harshey missing-excerpt baseline remains; no new graph/protein snippet findings are accepted. |
| Full repository QC | passed | True | traitmech:000062 | Full QC passed on the final committed source and regenerated products. |

## Scientific And Domain Assessments

### Protein, substrate, reaction and precursor

graph: supported. Targets: traitmech:000062.

rhla enables haa_synthesis, hydroxyacyl_acp contributes substrate and haa_synthesis produces haa. PA14-derived tagged RhlA, coupled substrate generation, component controls and chemical product characterization support the branch. ACP is distinguished from CoA and free fatty acid; C10 preference is not absolute specificity. Heterologous/purified biochemistry is not described as directly measured colony flux or export.

### Conditional surface activity and flagellar contribution

evidence: supported. Targets: traitmech:000062.

haa contributes to surface_wetting, which contributes to swarm_expansion. The rhlA versus rhlB/rhlC phenotypes and drop collapse support this conditional interpretation. Anthrone TLC does not detect HAAs, so chemical assignment combines genetics and separate biochemistry. flic contributes to expansion based on the PA14 deletion comparison; isolated flagellin and wetting are not sufficient mechanisms by themselves.

### Movement and pattern are distinct outcomes

graph: supported. Targets: traitmech:000062.

rhamnolipid_preparation modulates swarm_patterning and can inhibit swarm_expansion under the specified additions; patterning modulates spatial occupancy during expansion. WT/rhlC and rhlA/rhlB preparation comparisons support these relations. The chemical node represents mixtures, not a purified universal ligand; concentrations and preparation methods differ. Proposed spatial concentration gradients are not treated as measured.

### Functional response without a claimed direct receptor

scope: supported. Targets: traitmech:000062.

sadb and rhamnolipid_preparation contribute to the operational rhamnolipid_response, which modulates swarm_patterning. Mutant/complementation and zone/spent-medium/extract experiments support this branch. Retained production was reported with data not shown, and residual directional effects remain. Direct SadB binding, sensing chemistry and a complete signaling cascade are not established.

### Assay formulation and phenotype classification

evidence: supported. Targets: traitmech:000062.

surface_formulation modulates expansion; the PA14 agar phenotype supplies the swarming_trait anchor. Alternative gels permit rhlA spreading while fliC remains required, but gel concentrations are not matched and alternative phenotype classification is explicitly unresolved. Hyperflagellation, universal quorum dependence and Proteus mechanisms are not inferred from these PA14 experiments.

### Native sequence versus domain and construct

grounding: supported. Targets: traitmech:000062.

A0A0H2ZE72 and A0A0H2Z7X1 are unreviewed UCBPP-PA14 references, taxon208963/proteomeUP000000653, entry37/45 and sequence1. They are not the His-tagged enzyme or deletion alleles. The RhlA submission chain-A name does not supply catalytic evidence. IPR000073 and IPR001029 are domains, not exact whole-protein identities. All three protein nodes retain reviewed label-only scope; the PA14 canonical example matches the native examples.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/JB.187.21.7351-7361.2005; https://pmc.ncbi.nlm.nih.gov/articles/PMC1273001/ | supports | Primary PA14 mutant, wetting, pattern and extracellular-response experiments; original relevant Methods and Results inspected; Original PMC HTML |
| source-2 | doi:10.3390/biom11101468; https://pmc.ncbi.nlm.nih.gov/articles/PMC8533327/ | supports | Primary PA14 flagellin/surfactant mutant comparisons under distinct gel conditions; classification limitations retained; Original PMC HTML |
| source-3 | doi:10.1128/JB.00080-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2347404/ | supports | Primary PA14-derived RhlA biochemistry; purified tagged enzyme and heterologous product identity distinguished from colony physiology; Original PMC HTML |
| source-4 | source:pmc:caiazza2005-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a65/1273001/46f4093d55d1/zjb0210551940004.jpg | supports | Inspected pathway mutants, TLC, drop collapse and colony patterns; Original source figure JPEG |
| source-5 | source:pmc:caiazza2005-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a65/1273001/55bf3de1225c/zjb0210551940005.jpg | supports | Inspected SadB mutant and complementation colony responses; Original source figure JPEG |
| source-6 | source:pmc:morin2021-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/989b/8533327/2523fcfed3ae/biomolecules-11-01468-g002.jpg | supports | Inspected surfactant mutant spreading across distinct gel formulations; Original source figure JPEG |
| source-7 | source:pmc:morin2021-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/989b/8533327/9d6aff57dd9e/biomolecules-11-01468-g003.jpg | supports | Inspected flagellin and quorum mutant phenotypes; Original source figure JPEG |
| source-8 | source:pmc:zhu2008-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c62c/2347404/1a9011f39d89/zjb0090877680004.jpg | supports | Inspected RhlA reaction component controls and ACP chain-length preference; Original source figure JPEG |
| source-9 | source:uniprot:A0A0H2ZE72-json; https://rest.uniprot.org/uniprotkb/A0A0H2ZE72.json | context_only | Native unreviewed PA14 reference identity and sequence/entry versions, not an engineered construct or independent proof of mechanism; Original public API JSON |
| source-10 | source:uniprot:A0A0H2Z7X1-json; https://rest.uniprot.org/uniprotkb/A0A0H2Z7X1.json | context_only | Native unreviewed PA14 reference identity and sequence/entry versions, not an engineered construct or independent proof of mechanism; Original public API JSON |
| source-11 | source:uniprot:swarming-proteins-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Native protein candidate discovery; PA14, PAO1 and species-only entries distinguished; Original public API JSON |
| source-12 | source:interpro:IPR000073-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000073/ | context_only | Domain entry, not exact whole-protein identity; Original public API JSON |
| source-13 | source:interpro:IPR001029-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001029/ | context_only | Domain entry, not exact whole-protein identity; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no human approval, independent review or corpus-wide scientific completion is implied.
- Representative PA14 graph, not a universal bacterial swarming mechanism. RhlB/RhlC chemistry, export, other surfactants and Proteus hyperflagellation require separate primary curation.
- Purified tagged-enzyme, heterologous expression and native colony studies are distinct experiments. Raw datasets were not independently reanalyzed.
- Colony spreading and tendril morphology do not independently establish every physical force or canonical swarming classification. Alternative gels differ in concentration and physical properties.
- SadB direct binding, exact extracellular mixture composition and spatial concentration gradients remain unresolved. Some retained-production controls were reported without displayed data.
- Definition, mapping status, older Proteus example and record-level citations are unchanged context. The exact pre-existing Harshey missing-snippet finding at evidence[1] remains in the baseline.
- Original rights and actual library publication receipts are preserved. Pending Drive publication is not described as shared; no author request or paid research call was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T114320Z-swarming-causal-graph
kind: record
repository: culturebotai/TraitMech
title: PA14 conditional swarming mechanism review
started_at: '2026-12-10T10:44:54Z'
finished_at: '2026-12-10T11:43:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; this is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised PA14 graph distinguishes HAA precursor chemistry and wetting
  from flagellar movement, extracellular-preparation inhibition and SadB-associated
  pattern responses. Strain, mixture and surface-condition boundaries replace universal
  surfactant/hyperflagellation assertions.
source:
  git_revision: f87ec5bf5d0f33a98f377e516fd716ba2a82d581
  state: git_commit
  inputs:
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/morphology/swarming_motility.yaml
    sha256: 08cd00f81b5f225a02497f063bd557d8436ba2691bfb445251172a477c791b23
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
  - path: history/records/swarming_motility/2026-12-10T111033Z-codex-5e09db.yaml
    sha256: c78c7844a5ba1b0bfa47e04fde64348ab8eee5f45c0c8366e83b93cff578bd85
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/swarming-causal-curation-2026-12-10.md
    sha256: 36678710e0462538589aa5c12703141dc3cd1b0ad204ef955f890504af0d4089
    role: context
  - path: research/swarming-causal-sources-2026-12-10.json
    sha256: 205cac2c348ac5e9f3bd3d697a95139023d4e19772151f34ad4e658b29aad842
    role: context
  - path: research/traits/morphology/swarming_motility-deep-research-falcon.md
    sha256: 8685c9c5fb9d56eddccade9c7e14b977783cba8421430a362e39ca5f210fc700
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: Every node and edge of the revised swarming graph, two native protein
    examples, added PA14 canonical example and new discussion. Definition, mapping
    status, prior Proteus example and old record-level citations remain unchanged
    context.
  selection: Adjacent motility record selected after live inspection found a generic
    nonmechanistic review-led graph. Primary enzyme, colony-perturbation and gel-comparison
    studies were inspected against prior provider leads.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000062
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000062
  path: data/traits/morphology/swarming_motility.yaml
  label: swarming motility
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/swarming_motility.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just validate-strict data/traits/morphology/swarming_motility.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just audit-uniprot --merge-existing --accession A0A0H2ZE72 --accession
    A0A0H2Z7X1
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000062
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Sixteen graph/protein excerpts match the acquired sources. Isolated graph,
    predicate and protein/taxon checks pass. The exact unchanged record-level Harshey
    missing-excerpt baseline remains; no new graph/protein snippet findings are accepted.
  target_ids:
  - traitmech:000062
  command: uv run python .temp/causal-20261210/check_swarming_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the final committed source and regenerated products.
  target_ids:
  - traitmech:000062
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/JB.187.21.7351-7361.2005
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1273001/
  accessed_at: '2026-12-10T10:46:30.505395Z'
  support: supports
  summary: Primary PA14 mutant, wetting, pattern and extracellular-response experiments;
    original relevant Methods and Results inspected; Original PMC HTML
  snapshot_sha256: c1fc687e542c8be4afcec4c8b9c738a1afa7ebbe9931e8585ba48c5d60fd8d94
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3390/biom11101468
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8533327/
  accessed_at: '2026-12-10T10:46:30.622480Z'
  support: supports
  summary: Primary PA14 flagellin/surfactant mutant comparisons under distinct gel
    conditions; classification limitations retained; Original PMC HTML
  snapshot_sha256: 2a894f761010df494d2a3a9d94a45640c7fdbcb1848ed94dca02f47cbf39376c
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/JB.00080-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2347404/
  accessed_at: '2026-12-10T10:54:14.245191Z'
  support: supports
  summary: Primary PA14-derived RhlA biochemistry; purified tagged enzyme and heterologous
    product identity distinguished from colony physiology; Original PMC HTML
  snapshot_sha256: b188129bacc72cc95c3f3cd7096a440b07bc93410cf8745dc77a3134e10fb5aa
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:caiazza2005-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a65/1273001/46f4093d55d1/zjb0210551940004.jpg
  accessed_at: '2026-12-10T10:50:58.804460Z'
  support: supports
  summary: Inspected pathway mutants, TLC, drop collapse and colony patterns; Original
    source figure JPEG
  snapshot_sha256: ba31a40284f6d0b5214471fb78ede25e7a71856df9c8e8cff24c1dd3dafbc0dd
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:caiazza2005-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3a65/1273001/55bf3de1225c/zjb0210551940005.jpg
  accessed_at: '2026-12-10T10:50:58.633738Z'
  support: supports
  summary: Inspected SadB mutant and complementation colony responses; Original source
    figure JPEG
  snapshot_sha256: cbbad306194fcf3491d381059374f123cec314f6c407faabf14096b5eb47cf67
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:morin2021-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/989b/8533327/2523fcfed3ae/biomolecules-11-01468-g002.jpg
  accessed_at: '2026-12-10T10:50:59.072632Z'
  support: supports
  summary: Inspected surfactant mutant spreading across distinct gel formulations;
    Original source figure JPEG
  snapshot_sha256: c938365e04543269fdcaf15e3fc69bbca8a91a7a98a4b903d9de46d969123395
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:morin2021-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/989b/8533327/9d6aff57dd9e/biomolecules-11-01468-g003.jpg
  accessed_at: '2026-12-10T10:50:59.118735Z'
  support: supports
  summary: Inspected flagellin and quorum mutant phenotypes; Original source figure
    JPEG
  snapshot_sha256: de8e54f2b44b162053246d14ea8012e3481136c33a6879e47bc25e6401275685
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:zhu2008-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c62c/2347404/1a9011f39d89/zjb0090877680004.jpg
  accessed_at: '2026-12-10T10:55:16.620559Z'
  support: supports
  summary: Inspected RhlA reaction component controls and ACP chain-length preference;
    Original source figure JPEG
  snapshot_sha256: 281284e4334680253f3816770792f199832d9c34868d0a5978866196a94a8d2c
- evidence_id: source-9
  kind: database
  reference: source:uniprot:A0A0H2ZE72-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H2ZE72.json
  accessed_at: '2026-12-10T10:55:17.065499Z'
  support: context_only
  summary: Native unreviewed PA14 reference identity and sequence/entry versions,
    not an engineered construct or independent proof of mechanism; Original public
    API JSON
  snapshot_sha256: 3a2312843197122ecd510845f99709607401435491633d37621c55005e4a8e64
- evidence_id: source-10
  kind: database
  reference: source:uniprot:A0A0H2Z7X1-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H2Z7X1.json
  accessed_at: '2026-12-10T10:55:17.024364Z'
  support: context_only
  summary: Native unreviewed PA14 reference identity and sequence/entry versions,
    not an engineered construct or independent proof of mechanism; Original public
    API JSON
  snapshot_sha256: c1277f8f0fa5a83237ac4fe641572c1b1eb2f1c07318e6acc9aee52a06afb2d2
- evidence_id: source-11
  kind: database
  reference: source:uniprot:swarming-proteins-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T10:54:15.166836Z'
  support: context_only
  summary: Native protein candidate discovery; PA14, PAO1 and species-only entries
    distinguished; Original public API JSON
  snapshot_sha256: 80da4d9a2a04fcdc8e23f0a39ebb91bdd698fa7a5994c791fe32b836473bcf33
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR000073-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000073/
  accessed_at: '2026-12-10T10:54:58.415940Z'
  support: context_only
  summary: Domain entry, not exact whole-protein identity; Original public API JSON
  snapshot_sha256: 925ed4a8667b86e0d3468d572f0e3fb546ed3c6b99c82442e77ae8b85100d9ea
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR001029-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001029/
  accessed_at: '2026-12-10T10:56:07.636541Z'
  support: context_only
  summary: Domain entry, not exact whole-protein identity; Original public API JSON
  snapshot_sha256: 5eca7d9dbacf73f1a394b7f07859a5bac7bca6f706d7cf8f4ae4bfe3e8530927
assessments:
- assessment_id: precursor-chemistry
  area: graph
  topic: Protein, substrate, reaction and precursor
  outcome: supported
  summary: rhla enables haa_synthesis, hydroxyacyl_acp contributes substrate and haa_synthesis
    produces haa. PA14-derived tagged RhlA, coupled substrate generation, component
    controls and chemical product characterization support the branch. ACP is distinguished
    from CoA and free fatty acid; C10 preference is not absolute specificity. Heterologous/purified
    biochemistry is not described as directly measured colony flux or export.
  target_ids:
  - traitmech:000062
  evidence_ids:
  - source-3
  - source-8
- assessment_id: wetting-and-movement
  area: evidence
  topic: Conditional surface activity and flagellar contribution
  outcome: supported
  summary: haa contributes to surface_wetting, which contributes to swarm_expansion.
    The rhlA versus rhlB/rhlC phenotypes and drop collapse support this conditional
    interpretation. Anthrone TLC does not detect HAAs, so chemical assignment combines
    genetics and separate biochemistry. flic contributes to expansion based on the
    PA14 deletion comparison; isolated flagellin and wetting are not sufficient mechanisms
    by themselves.
  target_ids:
  - traitmech:000062
  evidence_ids:
  - source-1
  - source-4
  - source-2
  - source-7
- assessment_id: mixture-pattern-inhibition
  area: graph
  topic: Movement and pattern are distinct outcomes
  outcome: supported
  summary: rhamnolipid_preparation modulates swarm_patterning and can inhibit swarm_expansion
    under the specified additions; patterning modulates spatial occupancy during expansion.
    WT/rhlC and rhlA/rhlB preparation comparisons support these relations. The chemical
    node represents mixtures, not a purified universal ligand; concentrations and
    preparation methods differ. Proposed spatial concentration gradients are not treated
    as measured.
  target_ids:
  - traitmech:000062
  evidence_ids:
  - source-1
  - source-4
- assessment_id: sadb-response
  area: scope
  topic: Functional response without a claimed direct receptor
  outcome: supported
  summary: sadb and rhamnolipid_preparation contribute to the operational rhamnolipid_response,
    which modulates swarm_patterning. Mutant/complementation and zone/spent-medium/extract
    experiments support this branch. Retained production was reported with data not
    shown, and residual directional effects remain. Direct SadB binding, sensing chemistry
    and a complete signaling cascade are not established.
  target_ids:
  - traitmech:000062
  evidence_ids:
  - source-1
  - source-5
- assessment_id: surface-and-trait-scope
  area: evidence
  topic: Assay formulation and phenotype classification
  outcome: supported
  summary: surface_formulation modulates expansion; the PA14 agar phenotype supplies
    the swarming_trait anchor. Alternative gels permit rhlA spreading while fliC remains
    required, but gel concentrations are not matched and alternative phenotype classification
    is explicitly unresolved. Hyperflagellation, universal quorum dependence and Proteus
    mechanisms are not inferred from these PA14 experiments.
  target_ids:
  - traitmech:000062
  evidence_ids:
  - source-2
  - source-6
  - source-7
- assessment_id: native-protein-grounding
  area: grounding
  topic: Native sequence versus domain and construct
  outcome: supported
  summary: A0A0H2ZE72 and A0A0H2Z7X1 are unreviewed UCBPP-PA14 references, taxon208963/proteomeUP000000653,
    entry37/45 and sequence1. They are not the His-tagged enzyme or deletion alleles.
    The RhlA submission chain-A name does not supply catalytic evidence. IPR000073
    and IPR001029 are domains, not exact whole-protein identities. All three protein
    nodes retain reviewed label-only scope; the PA14 canonical example matches the
    native examples.
  target_ids:
  - traitmech:000062
  evidence_ids:
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
findings: []
actions: []
limitations:
- Curator self-review only; no human approval, independent review or corpus-wide scientific
  completion is implied.
- Representative PA14 graph, not a universal bacterial swarming mechanism. RhlB/RhlC
  chemistry, export, other surfactants and Proteus hyperflagellation require separate
  primary curation.
- Purified tagged-enzyme, heterologous expression and native colony studies are distinct
  experiments. Raw datasets were not independently reanalyzed.
- Colony spreading and tendril morphology do not independently establish every physical
  force or canonical swarming classification. Alternative gels differ in concentration
  and physical properties.
- SadB direct binding, exact extracellular mixture composition and spatial concentration
  gradients remain unresolved. Some retained-production controls were reported without
  displayed data.
- Definition, mapping status, older Proteus example and record-level citations are
  unchanged context. The exact pre-existing Harshey missing-snippet finding at evidence[1]
  remains in the baseline.
- Original rights and actual library publication receipts are preserved. Pending Drive
  publication is not described as shared; no author request or paid research call
  was made.
links:
- research/swarming-causal-curation-2026-12-10.md
- research/swarming-causal-sources-2026-12-10.json
- history/records/swarming_motility/2026-12-10T111033Z-codex-5e09db.yaml
tags:
- microbiology
- swarming
- causal-graphs
```
