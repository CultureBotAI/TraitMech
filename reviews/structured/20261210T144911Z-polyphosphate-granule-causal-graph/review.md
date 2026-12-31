# PA14 polyphosphate-granule mechanism review

- Review: 20261210T144911Z-polyphosphate-granule-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T13:56:16Z
- Finished UTC: 2026-12-10T14:49:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative PA14 mechanism replaces the generic sketch and overstated Microlunatus protein attribution. Polymer synthesis, particulate morphology and cell-cycle contribution have distinct evidence and limits.

## Scope And Provenance

All nine graph nodes and eight edges, two native protein examples and full-family groundings, qualified canonical context, added evidence and the explicit mechanism gap. Existing identity, definition, hierarchy, mapping status and historical evidence remain unchanged.

Selection: Live target inspection followed by original primary-source and identity review for the explicitly represented microbiological branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 933d4e746bd416f2968ca12b610367c264fcd4d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000068 | data/traits/morphology/polyphosphate_granule.yaml | maintained | polyphosphate granule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000068 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| Primary excerpts and isolated graph checks | passed | True | traitmech:000068 | 14 graph/protein excerpts verified against original article text or native API fields; isolated graph, predicate and protein/taxon checks pass. One unchanged pre-existing record-level missing-excerpt warning remains; no new snippet warning remains. Identity and assay limitations were assessed separately. |
| Full repository QC | passed | True | traitmech:000068 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Condition-specific particulate phenotype

graph: supported. Targets: traitmech:000068.

polyphosphate_granule_storage: polyphosphate_nitrogen_limitation promotes polyphosphate_biogenesis; polyphosphate_biogenesis confers polyphosphate_trait. The ammonium downshift, time-resolved cryotomography and unfixed-cell TEM establish de novo inclusions. PolyP/PHA pathway controls distinguish darker and lighter bodies. Reported EDS is supportive but not unique chemical speciation; its original supplementary image was not inspected. Nitrogen limitation is not nitrogen-free medium or a universal starvation response.

### Alternative kinase support and pathway interpretation

graph: supported. Targets: traitmech:000068.

polyphosphate_ppk1 and polyphosphate_ppk2a contribute to polyphosphate_synthesis. Main Table 1 distinguishes Ppk1-retaining, Ppk2A-retaining and four-kinase-deletion strains. The first supports wild-type-like exit; the second has a slight defect. Neither kinase is claimed individually necessary in the presence of the other. The separate exponential-phase overexpression assay is not generalized to every PPK2 or an unverified knockout background. Polymer output is a bounded biochemical interpretation supported by genetic and inclusion controls.

### Pathway contribution rather than isolated granule architecture

graph: supported. Targets: traitmech:000068.

polyphosphate_synthesis promotes polyphosphate_cell_cycle_exit, separately from polyphosphate_polymer participating in polyphosphate_biogenesis. Origin and SSB reporters, cell lengths and culturable-unit counts favor impaired post-initiation completion when polymer synthesis is lost. Alternative kinase-retaining strains support a polymer-pathway contribution. Increased granule volume during exit does not demonstrate stored-polymer energy release. Granule geometry, soluble polymer, flux and pleiotropic effects were not independently separated; no direct cell-cycle target or general stress-survival claim is asserted.

### Localization, consolidation and readout limits

evidence: supported. Targets: traitmech:000068.

polyphosphate_biogenesis occurs in polyphosphate_nucleoid_region. Fewer larger inclusions and dilution comparisons support consolidation without directly showing fusion or a liquid phase. Nucleoid-region localization and a spacing model do not establish direct DNA binding or a positioning motor. Origin reporters are displaced from the true origin. Biological experiments differ from individual cells. RelA/SpoT mutant granules and pleiotropic double-mutant effects preclude a universal stringent-response chain or a direct interaction; SOS expression is not direct chromosome-break counting.

### Current native references and full-family scope

grounding: supported. Targets: traitmech:000068.

Native PA14 Ppk1 A0A0H2ZJ53/PA14_69230 and Ppk2A A0A0H2ZKF2/PA14_01730 are active unreviewed entries at versions 50/1 and 40/1, taxon 208963 and proteome UP000000653. InterPro IPR003414 and IPR022486 are full families represented by these entries; the latter is a defined PPK2 clade whose other members need not share the PA14 reaction bias. Reference identity does not independently sequence laboratory stocks.

### Correction of genomic prediction presented as experiment

evidence: supported. Targets: traitmech:000068.

The original Microlunatus study sequenced and annotated the genome, explicitly leaving individual PPK synthetic/degradative activities unresolved. F5XF46 currently matches MLP_47700 and NM-1; its identity was valid, while the prior claimed experimental attribution was overstated. Canonical context is qualified. Generic reserve, PPX, cation and stress claims are not transferred into the new branch. One retained record-level review citation lacks an excerpt, unchanged from the inspected input; all newly introduced snippets are exact-verified.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.1615575114; https://pmc.ncbi.nlm.nih.gov/articles/PMC5373386/ | supports | Original main Methods, Results, Discussion and tables inspected. PA14 pathway perturbations, microscopy and cell-cycle readouts retain their distinct limits; the Microlunatus genome study supplies annotation rather than an individual PPK experiment. Supplementary originals and raw data were not independently inspected.; Original PMC article HTML |
| source-2 | doi:10.1093/dnares/dss020; https://pmc.ncbi.nlm.nih.gov/articles/PMC3473371/ | supports | Original main Methods, Results, Discussion and tables inspected. PA14 pathway perturbations, microscopy and cell-cycle readouts retain their distinct limits; the Microlunatus genome study supplies annotation rather than an individual PPK experiment. Supplementary originals and raw data were not independently inspected.; Original PMC article HTML |
| source-3 | source:pmc:racki2017-figure6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/0cf3941a3387/pnas.1615575114fig06.jpg | supports | Original Racki main figure visually inspected. Geometry, reporters, biological replicates, cell counts and mechanistic interpretation remain distinct.; Original PMC figure JPEG |
| source-4 | source:pmc:racki2017-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/16243ac5f9f8/pnas.1615575114fig04.jpg | supports | Original Racki main figure visually inspected. Geometry, reporters, biological replicates, cell counts and mechanistic interpretation remain distinct.; Original PMC figure JPEG |
| source-5 | source:pmc:racki2017-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/a124520832c8/pnas.1615575114fig05.jpg | supports | Original Racki main figure visually inspected. Geometry, reporters, biological replicates, cell counts and mechanistic interpretation remain distinct.; Original PMC figure JPEG |
| source-6 | source:pmc:racki2017-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/aaf0635e45c3/pnas.1615575114fig01.jpg | supports | Original Racki main figure visually inspected. Geometry, reporters, biological replicates, cell counts and mechanistic interpretation remain distinct.; Original PMC figure JPEG |
| source-7 | source:pmc:racki2017-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/acff3799bc01/pnas.1615575114fig02.jpg | supports | Original Racki main figure visually inspected. Geometry, reporters, biological replicates, cell counts and mechanistic interpretation remain distinct.; Original PMC figure JPEG |
| source-8 | source:pmc:racki2017-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/b6373c2395a0/pnas.1615575114fig03.jpg | supports | Original Racki main figure visually inspected. Geometry, reporters, biological replicates, cell counts and mechanistic interpretation remain distinct.; Original PMC figure JPEG |
| source-9 | source:uniprot:polyphosphate-ppk2a-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Bounded exact gene/organism search used for discovery, not proof that other entries do not exist.; Original API JSON |
| source-10 | source:uniprot:F5XF46-json; https://rest.uniprot.org/uniprotkb/F5XF46.json | context_only | Native protein or full-family identity independently verified. Database identity does not establish experimental function or sequence the laboratory stocks. F5XF46 identity is valid but its prior experimental attribution was overstated.; Original API JSON |
| source-11 | source:uniprot:polyphosphate-pa14-ppk1-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Bounded exact gene/organism search used for discovery, not proof that other entries do not exist.; Original API JSON |
| source-12 | source:uniprot:A0A0H2ZKF2-json; https://rest.uniprot.org/uniprotkb/A0A0H2ZKF2.json | context_only | Native protein or full-family identity independently verified. Database identity does not establish experimental function or sequence the laboratory stocks. F5XF46 identity is valid but its prior experimental attribution was overstated.; Original API JSON |
| source-13 | source:uniprot:A0A0H2ZJ53-json; https://rest.uniprot.org/uniprotkb/A0A0H2ZJ53.json | context_only | Native protein or full-family identity independently verified. Database identity does not establish experimental function or sequence the laboratory stocks. F5XF46 identity is valid but its prior experimental attribution was overstated.; Original API JSON |
| source-14 | source:interpro:IPR003414-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003414/ | context_only | Native protein or full-family identity independently verified. Database identity does not establish experimental function or sequence the laboratory stocks. F5XF46 identity is valid but its prior experimental attribution was overstated.; Original API JSON |
| source-15 | source:interpro:IPR022486-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR022486/ | context_only | Native protein or full-family identity independently verified. Database identity does not establish experimental function or sequence the laboratory stocks. F5XF46 identity is valid but its prior experimental attribution was overstated.; Original API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- One representative PA14 mechanism is evaluated; other taxa, nutrient regimes, mobilization and energy-transfer mechanisms need distinct evidence.
- The polymer-pathway perturbations do not isolate granule architecture, physical phase, direct DNA binding or a molecular cell-cycle target.
- Original main texts/tables and all six Racki main figures were inspected; supplementary originals, raw data and experimental stock sequences were not independently verified.
- The existing definition and earlier review evidence were preserved rather than re-curated. One pre-existing missing-excerpt warning remains in the Greening/Lithgow record-level citation; no new graph/protein excerpt gap remains.
- Original rights and actual library receipts are preserved. Pending Drive publication is not called shared; no paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T144911Z-polyphosphate-granule-causal-graph
kind: record
repository: culturebotai/TraitMech
title: PA14 polyphosphate-granule mechanism review
started_at: '2026-12-10T13:56:16Z'
finished_at: '2026-12-10T14:49:11Z'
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
summary: A representative PA14 mechanism replaces the generic sketch and overstated
  Microlunatus protein attribution. Polymer synthesis, particulate morphology and
  cell-cycle contribution have distinct evidence and limits.
source:
  git_revision: 933d4e746bd416f2968ca12b610367c264fcd4d4
  state: git_commit
  inputs:
  - path: data/traits/morphology/polyphosphate_granule.yaml
    sha256: 0f11128c8d7a109ddeb3b883f9211fb9396a5300ec409731fa8860c2b4748f23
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
  - path: history/records/polyphosphate_granule/2026-12-10T143223Z-codex-b98941.yaml
    sha256: a40da63d501634c5b069a03b68044a37e665c9b6983814bd529a03ba185b8e4d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/polyphosphate_granule-causal-curation-2026-12-10.md
    sha256: a0b03d9b2573a25ed7f2a8e7ca0c9d1b63903c9989e41430a83319d3d494fe8f
    role: context
  - path: research/polyphosphate_granule-causal-sources-2026-12-10.json
    sha256: 0a1d9446f6c62fd2accb30d89ef8cd15ea909c5b838a6af05aeac63837a033f5
    role: context
  - path: research/traits/morphology/polyphosphate_granule-deep-research-falcon.md
    sha256: 65aa95188edbc181aac1056c2df4dfb5a3e3e1f9adc72543154cc2897c918bf4
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nine graph nodes and eight edges, two native protein examples and
    full-family groundings, qualified canonical context, added evidence and the explicit
    mechanism gap. Existing identity, definition, hierarchy, mapping status and historical
    evidence remain unchanged.
  selection: Live target inspection followed by original primary-source and identity
    review for the explicitly represented microbiological branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000068
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000068
  path: data/traits/morphology/polyphosphate_granule.yaml
  label: polyphosphate granule
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/polyphosphate_granule.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just audit-uniprot --merge-existing --accession A0A0H2ZJ53 --accession
    A0A0H2ZKF2
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000068
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Primary excerpts and isolated graph checks
  status: passed
  required: true
  summary: 14 graph/protein excerpts verified against original article text or native
    API fields; isolated graph, predicate and protein/taxon checks pass. One unchanged
    pre-existing record-level missing-excerpt warning remains; no new snippet warning
    remains. Identity and assay limitations were assessed separately.
  target_ids:
  - traitmech:000068
  command: uv run python .temp/causal-20261210/check_polyphosphate_granule_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000068
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.1615575114
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5373386/
  accessed_at: '2026-12-10T13:57:21Z'
  support: supports
  summary: Original main Methods, Results, Discussion and tables inspected. PA14 pathway
    perturbations, microscopy and cell-cycle readouts retain their distinct limits;
    the Microlunatus genome study supplies annotation rather than an individual PPK
    experiment. Supplementary originals and raw data were not independently inspected.;
    Original PMC article HTML
  snapshot_sha256: 6e653d7877bc1d124ef009d2c0eb9f9097293486b88d3e70c0c14bad91e9b1f7
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1093/dnares/dss020
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3473371/
  accessed_at: '2026-12-10T13:59:02Z'
  support: supports
  summary: Original main Methods, Results, Discussion and tables inspected. PA14 pathway
    perturbations, microscopy and cell-cycle readouts retain their distinct limits;
    the Microlunatus genome study supplies annotation rather than an individual PPK
    experiment. Supplementary originals and raw data were not independently inspected.;
    Original PMC article HTML
  snapshot_sha256: b8a6e29bbdbba9b342954c4c41caf729ec68a2311a0db20c763e887239f6e185
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:racki2017-figure6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/0cf3941a3387/pnas.1615575114fig06.jpg
  accessed_at: '2026-12-10T13:59:16Z'
  support: supports
  summary: Original Racki main figure visually inspected. Geometry, reporters, biological
    replicates, cell counts and mechanistic interpretation remain distinct.; Original
    PMC figure JPEG
  snapshot_sha256: f02b9ea08957c4eaf73644dc9d0d8d4b07d585a16a1de4307098bfb33808e73b
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:racki2017-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/16243ac5f9f8/pnas.1615575114fig04.jpg
  accessed_at: '2026-12-10T13:59:27Z'
  support: supports
  summary: Original Racki main figure visually inspected. Geometry, reporters, biological
    replicates, cell counts and mechanistic interpretation remain distinct.; Original
    PMC figure JPEG
  snapshot_sha256: a98bceeaea33a5afcd82ef08d78d022f0e17ed41730a6ed308677879da825247
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:racki2017-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/a124520832c8/pnas.1615575114fig05.jpg
  accessed_at: '2026-12-10T13:59:39Z'
  support: supports
  summary: Original Racki main figure visually inspected. Geometry, reporters, biological
    replicates, cell counts and mechanistic interpretation remain distinct.; Original
    PMC figure JPEG
  snapshot_sha256: 3b9595051c03b462b3f1bbe026b858e7128b2925891133a7deaf0cd070217002
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:racki2017-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/aaf0635e45c3/pnas.1615575114fig01.jpg
  accessed_at: '2026-12-10T13:59:50Z'
  support: supports
  summary: Original Racki main figure visually inspected. Geometry, reporters, biological
    replicates, cell counts and mechanistic interpretation remain distinct.; Original
    PMC figure JPEG
  snapshot_sha256: d5ad7da16a239310576a15f8b969cded1e78b0ef9f36b936364fc2f52941aeba
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:racki2017-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/acff3799bc01/pnas.1615575114fig02.jpg
  accessed_at: '2026-12-10T14:00:01Z'
  support: supports
  summary: Original Racki main figure visually inspected. Geometry, reporters, biological
    replicates, cell counts and mechanistic interpretation remain distinct.; Original
    PMC figure JPEG
  snapshot_sha256: 8ac8c26a83009f6fdf7640ff7ab46b21c25b2f9edee50566135fbb99704ac4bc
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:racki2017-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bf85/5373386/b6373c2395a0/pnas.1615575114fig03.jpg
  accessed_at: '2026-12-10T14:00:11Z'
  support: supports
  summary: Original Racki main figure visually inspected. Geometry, reporters, biological
    replicates, cell counts and mechanistic interpretation remain distinct.; Original
    PMC figure JPEG
  snapshot_sha256: b1ebea33925541c2a2cf4f7338eb3bfd090f0e6f9d4d25ac8640440f7831fceb
- evidence_id: source-9
  kind: database
  reference: source:uniprot:polyphosphate-ppk2a-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T14:00:21Z'
  support: context_only
  summary: Bounded exact gene/organism search used for discovery, not proof that other
    entries do not exist.; Original API JSON
  snapshot_sha256: 2d202e0a9b2011b3a611009dbe13bdcb7768e0398bc46d0c1cf638fd6f17c4c4
- evidence_id: source-10
  kind: database
  reference: source:uniprot:F5XF46-json
  locator: https://rest.uniprot.org/uniprotkb/F5XF46.json
  accessed_at: '2026-12-10T14:00:32Z'
  support: context_only
  summary: Native protein or full-family identity independently verified. Database
    identity does not establish experimental function or sequence the laboratory stocks.
    F5XF46 identity is valid but its prior experimental attribution was overstated.;
    Original API JSON
  snapshot_sha256: bfee3d250014ba6d193680e5a30525800619062203245886f96ce72070a1db21
- evidence_id: source-11
  kind: database
  reference: source:uniprot:polyphosphate-pa14-ppk1-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T14:02:23Z'
  support: context_only
  summary: Bounded exact gene/organism search used for discovery, not proof that other
    entries do not exist.; Original API JSON
  snapshot_sha256: 276a66f66f28d764478ba0903e5aaacc12a98415833fc6b3583ffb92b3b5f708
- evidence_id: source-12
  kind: database
  reference: source:uniprot:A0A0H2ZKF2-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H2ZKF2.json
  accessed_at: '2026-12-10T14:02:35Z'
  support: context_only
  summary: Native protein or full-family identity independently verified. Database
    identity does not establish experimental function or sequence the laboratory stocks.
    F5XF46 identity is valid but its prior experimental attribution was overstated.;
    Original API JSON
  snapshot_sha256: 27b7a6bde3f6ba6ed2f9794b30423157c1c9c46ba6d6677399d5ac48d3945054
- evidence_id: source-13
  kind: database
  reference: source:uniprot:A0A0H2ZJ53-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H2ZJ53.json
  accessed_at: '2026-12-10T14:03:45Z'
  support: context_only
  summary: Native protein or full-family identity independently verified. Database
    identity does not establish experimental function or sequence the laboratory stocks.
    F5XF46 identity is valid but its prior experimental attribution was overstated.;
    Original API JSON
  snapshot_sha256: 1a4f55c45f5999d003bf25b4d18aa4c4d0b4dc3a9c2d36199508aabbeec50013
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR003414-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003414/
  accessed_at: '2026-12-10T14:03:57Z'
  support: context_only
  summary: Native protein or full-family identity independently verified. Database
    identity does not establish experimental function or sequence the laboratory stocks.
    F5XF46 identity is valid but its prior experimental attribution was overstated.;
    Original API JSON
  snapshot_sha256: 2255163d5141c2339b70b9c50eeccbed672b603814d663a7cb786edef53e507d
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR022486-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR022486/
  accessed_at: '2026-12-10T14:04:09Z'
  support: context_only
  summary: Native protein or full-family identity independently verified. Database
    identity does not establish experimental function or sequence the laboratory stocks.
    F5XF46 identity is valid but its prior experimental attribution was overstated.;
    Original API JSON
  snapshot_sha256: 8715ded206a34c91d334254d44351f904bc4afe41f6ff31c3980784f3a7aae5f
assessments:
- assessment_id: granule-identity
  area: graph
  topic: Condition-specific particulate phenotype
  outcome: supported
  summary: 'polyphosphate_granule_storage: polyphosphate_nitrogen_limitation promotes
    polyphosphate_biogenesis; polyphosphate_biogenesis confers polyphosphate_trait.
    The ammonium downshift, time-resolved cryotomography and unfixed-cell TEM establish
    de novo inclusions. PolyP/PHA pathway controls distinguish darker and lighter
    bodies. Reported EDS is supportive but not unique chemical speciation; its original
    supplementary image was not inspected. Nitrogen limitation is not nitrogen-free
    medium or a universal starvation response.'
  target_ids:
  - traitmech:000068
  evidence_ids:
  - source-1
  - source-6
  - source-8
- assessment_id: kinase-contributions
  area: graph
  topic: Alternative kinase support and pathway interpretation
  outcome: supported
  summary: polyphosphate_ppk1 and polyphosphate_ppk2a contribute to polyphosphate_synthesis.
    Main Table 1 distinguishes Ppk1-retaining, Ppk2A-retaining and four-kinase-deletion
    strains. The first supports wild-type-like exit; the second has a slight defect.
    Neither kinase is claimed individually necessary in the presence of the other.
    The separate exponential-phase overexpression assay is not generalized to every
    PPK2 or an unverified knockout background. Polymer output is a bounded biochemical
    interpretation supported by genetic and inclusion controls.
  target_ids:
  - traitmech:000068
  evidence_ids:
  - source-1
- assessment_id: polymer-and-exit
  area: graph
  topic: Pathway contribution rather than isolated granule architecture
  outcome: supported
  summary: polyphosphate_synthesis promotes polyphosphate_cell_cycle_exit, separately
    from polyphosphate_polymer participating in polyphosphate_biogenesis. Origin and
    SSB reporters, cell lengths and culturable-unit counts favor impaired post-initiation
    completion when polymer synthesis is lost. Alternative kinase-retaining strains
    support a polymer-pathway contribution. Increased granule volume during exit does
    not demonstrate stored-polymer energy release. Granule geometry, soluble polymer,
    flux and pleiotropic effects were not independently separated; no direct cell-cycle
    target or general stress-survival claim is asserted.
  target_ids:
  - traitmech:000068
  evidence_ids:
  - source-1
  - source-7
  - source-5
- assessment_id: spatial-and-epistasis
  area: evidence
  topic: Localization, consolidation and readout limits
  outcome: supported
  summary: polyphosphate_biogenesis occurs in polyphosphate_nucleoid_region. Fewer
    larger inclusions and dilution comparisons support consolidation without directly
    showing fusion or a liquid phase. Nucleoid-region localization and a spacing model
    do not establish direct DNA binding or a positioning motor. Origin reporters are
    displaced from the true origin. Biological experiments differ from individual
    cells. RelA/SpoT mutant granules and pleiotropic double-mutant effects preclude
    a universal stringent-response chain or a direct interaction; SOS expression is
    not direct chromosome-break counting.
  target_ids:
  - traitmech:000068
  evidence_ids:
  - source-1
  - source-8
  - source-4
  - source-3
- assessment_id: native-identities
  area: grounding
  topic: Current native references and full-family scope
  outcome: supported
  summary: Native PA14 Ppk1 A0A0H2ZJ53/PA14_69230 and Ppk2A A0A0H2ZKF2/PA14_01730
    are active unreviewed entries at versions 50/1 and 40/1, taxon 208963 and proteome
    UP000000653. InterPro IPR003414 and IPR022486 are full families represented by
    these entries; the latter is a defined PPK2 clade whose other members need not
    share the PA14 reaction bias. Reference identity does not independently sequence
    laboratory stocks.
  target_ids:
  - traitmech:000068
  evidence_ids:
  - source-13
  - source-12
  - source-14
  - source-15
- assessment_id: prior-attribution
  area: evidence
  topic: Correction of genomic prediction presented as experiment
  outcome: supported
  summary: The original Microlunatus study sequenced and annotated the genome, explicitly
    leaving individual PPK synthetic/degradative activities unresolved. F5XF46 currently
    matches MLP_47700 and NM-1; its identity was valid, while the prior claimed experimental
    attribution was overstated. Canonical context is qualified. Generic reserve, PPX,
    cation and stress claims are not transferred into the new branch. One retained
    record-level review citation lacks an excerpt, unchanged from the inspected input;
    all newly introduced snippets are exact-verified.
  target_ids:
  - traitmech:000068
  evidence_ids:
  - source-2
  - source-10
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- One representative PA14 mechanism is evaluated; other taxa, nutrient regimes, mobilization
  and energy-transfer mechanisms need distinct evidence.
- The polymer-pathway perturbations do not isolate granule architecture, physical
  phase, direct DNA binding or a molecular cell-cycle target.
- Original main texts/tables and all six Racki main figures were inspected; supplementary
  originals, raw data and experimental stock sequences were not independently verified.
- The existing definition and earlier review evidence were preserved rather than re-curated.
  One pre-existing missing-excerpt warning remains in the Greening/Lithgow record-level
  citation; no new graph/protein excerpt gap remains.
- Original rights and actual library receipts are preserved. Pending Drive publication
  is not called shared; no paid call, author contact or access-control bypass was
  made.
links:
- research/polyphosphate_granule-causal-curation-2026-12-10.md
- research/polyphosphate_granule-causal-sources-2026-12-10.json
- history/records/polyphosphate_granule/2026-12-10T143223Z-codex-b98941.yaml
tags:
- microbiology
- polyphosphate-granule
- causal-graphs
```
