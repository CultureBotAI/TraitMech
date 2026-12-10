# PHB polymerization and PhaM granule-organization review

- Review: 20261210T171752Z-pha-granule-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T16:12:16Z
- Finished UTC: 2026-12-10T17:17:52Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative H16 graph separates PHB polymerization from PhaM activation, nucleoid attachment and granule inheritance with exact native protein references and bounded experimental contexts.

## Scope And Provenance

All eleven nodes and twelve edges of pha_granule_carbon_energy_storage, both native protein examples, the updated strain-level canonical source and the explicit mechanism gaps. Existing definition, hierarchy, mapping status and record-level evidence are preserved.

Selection: A microbiological storage-inclusion record whose generic graph combined broad review claims and lacked distinctions among polymer, physical granule, activity and trait.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9a2716cf7eeca966f283b5b58e2fc1cbd51b2096.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000067 | data/traits/morphology/polyhydroxyalkanoate_granule.yaml | maintained | polyhydroxyalkanoate granule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| audit-graphs | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| audit-predicate-domains | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| audit-snippets | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| audit-uniprot | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| ground-nodes | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| ground-predicates | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| audit-proposals | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| check-biolink-coverage | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| gen-pages | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| gen-priority-dashboard | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| gen-discussions-data | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| validate-history | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| validate-products | passed | True | traitmech:000067 | Maintained command passed. Corpus diagnostics do not establish scientific review of other records. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000067 | All sixteen new excerpts match inspected original text or native API fields. Graph, predicate, protein and unapplied-grounding checks pass. One unchanged record-level missing snippet is explicitly retained and asserted identical to baseline. |
| Full repository QC | passed | True | traitmech:000067 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Native H16 synthase, activity, substrate and polymer

graph: supported. Targets: traitmech:000067.

pha_synthase_phac enables pha_phb_polymerization, whose input is pha_r3hb_coa and output is pha_phb_polymer. Tagged PhaC1 was expressed recombinantly from H16 DNA. CoA-release assays and granule microscopy support activity; omission of enzyme or substrate controls granule formation. The assay reagent is racemic, not evidence that both stereoisomers are incorporated. Continuous DTNB exposure inhibits PhaC, so sustained activity is assessed with the discontinuous assay. Native-background C319A comparisons separate catalysis from retained oligomerization and PhaM interaction.

### PhaM activation without universal necessity or stoichiometry

graph: supported. Targets: traitmech:000067.

pha_pham_protein enables pha_synthase_activation, which positively regulates polymerization as a process-to-process relation. PhaM shortens the lag and increases measured activity; BSA/PhaP5 do not reproduce this. Trypsin reduces activation whereas heat treatment does not abolish it. DNA is unnecessary in vitro. PhaC still polymerizes without PhaM. Cross-linking and size exclusion support complexes but do not determine a unique molecular stoichiometry. The in vivo overexpression experiment uses a delta-phaP1 background. C-terminal PhaM perturbation separates activation from DNA attachment.

### Physical granule, nucleoid attachment and daughter-cell distribution

graph: supported. Targets: traitmech:000067.

PHB is part of pha_phb_inclusion, which realizes the morphology trait. PhaM associates with granules and enables pha_nucleoid_attachment; the granule and nucleoid participate in this process. Attachment supports orderly daughter-cell partitioning. Native-locus fluorescent fusions, plasmid mutants and deletion backgrounds are distinguished. C-terminal and lysine perturbations affect DNA association without establishing sequence-specific DNA recognition. Fluorescent foci preceding optical granules do not prove absence of earlier polymer. PhaM-deficient cells retain granule synthesis; an initially granule-free daughter can later synthesize one while carbon remains available. Late fluorescence loss does not establish degradation or the cause of growth arrest. Conflicting legend residue wording is not encoded.

### Surface composition, regulation and mobilization remain bounded

scope: supported. Targets: traitmech:000067.

Bresan2016 reporter experiments and membrane/magnetosome controls do not support a detectable native granule membrane coat under tested conditions, but the PS-biased probe does not chemically exclude every lipid in every taxon. Engineered and isolated granules differ. Santolin2024 uses engineered Re2058/pCB113 extracts, predicted promoter probes and E. coli reporters. Enrichment, EMSA binding and reporter effects are distinct evidence; B1672 and other candidate results do not validate the entire native regulatory cycle. Generic nutrient triggers, PhaR/phasin regulation and all-PhaZ product claims are removed from the graph and retained as explicit research needs, not declared scientifically disproven.

### Exact H16 component references and family-versus-domain identity

grounding: supported. Targets: traitmech:000067.

P23608 is reviewed H16_A1437, entry139/sequence1; Q0KFC8 is unreviewed H16_A0141, entry86/sequence1. Both map to H16 taxon381666 and reference proteomeUP000008210. The exact PhaM entry equals the bounded-query object. Native references are not the tagged, fused or mutated constructs. PhaM automatic membrane-associated naming is not localization evidence. IPR010963 is a class I PhaC family; IPR050026 and its NF043076 member identify only PhaM N-terminal domain. The whole PhaM node therefore retains a justified label-only identity rather than substituting a partial domain.

### Polymer, substrate and cellular compartment distinctions

grounding: supported. Targets: traitmech:000067.

CHEBI15452 is the neutral R-3-hydroxybutanoyl-CoA representation, not every assay protonation state or the whole racemic reagent. CHEBI131525 identifies R-PHB polymer. GO0070088 was inspected but declined for the physical H16 granule because its definition adds an unsupported phospholipid-monolayer architecture. The granule remains ungrounded with its rationale recorded in the description; the organism-level trait has its own TraitMech identifier. GO0043590 identifies the bacterial nucleoid region. Its participation in attachment neither consumes it as substrate nor places PHB inside DNA. Activity and process nodes are separate from protein identities, and RO0002213 connects processes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/AEM.00505-17; https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/ | supports | Main methods, results and discussion inspected for native and plasmid construct contexts, DNA attachment, catalytic controls and daughter-cell distribution.; Original PMC article HTML; timing basis: local completion time of maintained fulltext_access file write |
| source-2 | doi:10.1038/srep26612; https://www.nature.com/articles/srep26612.pdf | supports | Main scientific text and rendered pages5–9, Figures2–8, inspected for native versus engineered contexts and limits of phospholipid-reporter evidence. Figure1, supplements and raw data were not independently examined.; Original publisher PDF; timing basis: local completion time of maintained fulltext_access file write |
| source-3 | doi:10.1128/AEM.02935-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/ | supports | Main methods, results and discussion inspected for tagged native H16 proteins, assay interference, activation controls, polymerization and granule formation.; Original PMC article HTML; timing basis: HTTP retrieval completion |
| source-4 | doi:10.1016/j.jbc.2024.107523; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332829/ | supports | Main methods, results and discussion inspected for engineered donor extracts, DNA pull-down, EMSA and heterologous reporter boundaries; its regulatory working model is not encoded as a demonstrated native H16 pathway.; Original PMC article HTML; timing basis: HTTP retrieval completion |
| source-5 | source:uniprot:P23608-json; https://rest.uniprot.org/uniprotkb/P23608.json | context_only | Active H16 accession, locus, taxon and reference proteome or bounded PhaM query verified. Exact Q0KFC8 entry matches the query result. Identity annotation is not independent functional evidence.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-6 | source:uniprot:H16-PhaM-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A381666+AND+%28gene_exact%3AphaM+OR+gene_exact%3AH16_A0141%29&amp;format=json&amp;size=25 | context_only | Active H16 accession, locus, taxon and reference proteome or bounded PhaM query verified. Exact Q0KFC8 entry matches the query result. Identity annotation is not independent functional evidence.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-7 | source:pmc:bresan2017-pha-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/b47ec1ba6626/zam9991178780001.jpg | supports | Published representative image visually inspected with its legend and main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-8 | source:pmc:bresan2017-pha-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/dab31eeaa860/zam9991178780004.jpg | supports | Published representative image visually inspected with its legend and main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-9 | source:pmc:bresan2017-pha-figure8-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/27cb6234f6d5/zam9991178780008.jpg | supports | Published representative image visually inspected with its legend and main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-10 | source:pmc:pfeiffer2014-pha-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bc4f/3911077/0407b9756fe4/zam9991050410001.jpg | supports | Published representative image visually inspected with its legend and main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-11 | source:pmc:pfeiffer2014-pha-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bc4f/3911077/fe4ce50b1bac/zam9991050410004.jpg | supports | Published representative image visually inspected with its legend and main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-12 | source:uniprot:Q0KFC8-json; https://rest.uniprot.org/uniprotkb/Q0KFC8.json | context_only | Active H16 accession, locus, taxon and reference proteome or bounded PhaM query verified. Exact Q0KFC8 entry matches the query result. Identity annotation is not independent functional evidence.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-13 | source:uniprot-proteomes:UP000008210-json; https://rest.uniprot.org/proteomes/UP000008210.json | context_only | Active H16 accession, locus, taxon and reference proteome or bounded PhaM query verified. Exact Q0KFC8 entry matches the query result. Identity annotation is not independent functional evidence.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-14 | source:interpro:IPR010963-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010963/ | context_only | Semantic identity inspected: class I PhaC family, partial PhaM N-terminal domain, stereospecific substrate/polymer or granule/nucleoid compartment. The GO granule term was inspected but declined because its monolayer definition is unsupported for the represented native H16 inclusion.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-15 | source:interpro:IPR050026-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050026/ | context_only | Semantic identity inspected: class I PhaC family, partial PhaM N-terminal domain, stereospecific substrate/polymer or granule/nucleoid compartment. The GO granule term was inspected but declined because its monolayer definition is unsupported for the represented native H16 inclusion.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-16 | source:ols4:CHEBI-131525-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_131525 | context_only | Semantic identity inspected: class I PhaC family, partial PhaM N-terminal domain, stereospecific substrate/polymer or granule/nucleoid compartment. The GO granule term was inspected but declined because its monolayer definition is unsupported for the represented native H16 inclusion.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-17 | source:ols4:CHEBI-15452-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_15452 | context_only | Semantic identity inspected: class I PhaC family, partial PhaM N-terminal domain, stereospecific substrate/polymer or granule/nucleoid compartment. The GO granule term was inspected but declined because its monolayer definition is unsupported for the represented native H16 inclusion.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-18 | source:quickgo:GO-0070088-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070088 | context_only | Semantic identity inspected: class I PhaC family, partial PhaM N-terminal domain, stereospecific substrate/polymer or granule/nucleoid compartment. The GO granule term was inspected but declined because its monolayer definition is unsupported for the represented native H16 inclusion.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-19 | source:quickgo:GO-0043590-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0043590 | context_only | Semantic identity inspected: class I PhaC family, partial PhaM N-terminal domain, stereospecific substrate/polymer or granule/nucleoid compartment. The GO granule term was inspected but declined because its monolayer definition is unsupported for the represented native H16 inclusion.; Original ontology API response; timing basis: HTTP retrieval completion |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide completion is implied.
- H16 PHB is a representative PHA branch, not a universal mechanism. Other synthase classes, native nutrient control, phasin/PhaR regulation, exact depolymerase reactions and fitness effects require further primary-source curation.
- All four main scientific texts were inspected. Bresan2017 Figures1/4/8 and Pfeiffer2014 Figures1/4 were visually inspected, as were Bresan2016 PDF pages5–9 containing Figures2–8. Supplements and raw measurements were not independently reanalyzed.
- PhaM is not required for every polymerization event. Its activation and DNA-binding roles are distinct; a unique activating stoichiometry and the cause/effect of late fluorescence loss remain unresolved.
- The native phospholipid-reporter result is detection-limited and does not establish absolute lipid absence. The GO granule term is declined because its definition adds architecture unsupported by the represented experiments.
- Nineteen original source objects have verified hashes and receipts: 3 are shared through Drive and 16 are durable imports with publication pending. Maintained-access file-write timing is distinguished from direct HTTP retrieval timing.
- One unchanged Greening/Lithgow record-level evidence item lacks a snippet and remains explicitly reported. All sixteen new graph/protein excerpts are verified; unchanged legacy definition and record-level references are outside the new mechanism review.
- No paid deep-research job, author contact or access-control bypass was used. Invalid challenge responses and an unverified static NCBIfam page are excluded from evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T171752Z-pha-granule-causal-graph
kind: record
repository: culturebotai/TraitMech
title: PHB polymerization and PhaM granule-organization review
started_at: '2026-12-10T16:12:16Z'
finished_at: '2026-12-10T17:17:52Z'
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
summary: The representative H16 graph separates PHB polymerization from PhaM activation,
  nucleoid attachment and granule inheritance with exact native protein references
  and bounded experimental contexts.
source:
  git_revision: 9a2716cf7eeca966f283b5b58e2fc1cbd51b2096
  state: git_commit
  inputs:
  - path: data/traits/morphology/polyhydroxyalkanoate_granule.yaml
    sha256: 37407e0b847ff0d55bd312e00bcde63189c7428a9076ac7d28ea42b4ec852a16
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
  - path: history/records/polyhydroxyalkanoate_granule/2026-12-10T165642Z-codex-b5ad59.yaml
    sha256: b22f22e864ad691b6cab6e479bf8659799971953ff3d79e25e4e37a0166df5da
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-curation-2026-12-10.md
    sha256: 88a58ce537a7c6243d3ef351e88e9b6de9df110da999a56c597119445555aea5
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-sources-2026-12-10.json
    sha256: 3872e871c241cc506777b45a20eba0d3903bbeecc8b870955e4c6c5653d88abc
    role: context
  - path: research/traits/morphology/polyhydroxyalkanoate_granule-deep-research-falcon.md
    sha256: b896a8c54882377a60a160b12f213b42fb728afb801eafbe4a27db54337f0d4e
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All eleven nodes and twelve edges of pha_granule_carbon_energy_storage,
    both native protein examples, the updated strain-level canonical source and the
    explicit mechanism gaps. Existing definition, hierarchy, mapping status and record-level
    evidence are preserved.
  selection: A microbiological storage-inclusion record whose generic graph combined
    broad review claims and lacked distinctions among polymer, physical granule, activity
    and trait.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000067
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other records and independent validation of unchanged definition/legacy
      record-level sources
    reason: Outside this graph-focused observation.
targets:
- target_id: traitmech:000067
  path: data/traits/morphology/polyhydroxyalkanoate_granule.yaml
  label: polyhydroxyalkanoate granule
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/polyhydroxyalkanoate_granule.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just audit-uniprot --merge-existing --accession P23608 --accession Q0KFC8
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000067
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: All sixteen new excerpts match inspected original text or native API fields.
    Graph, predicate, protein and unapplied-grounding checks pass. One unchanged record-level
    missing snippet is explicitly retained and asserted identical to baseline.
  target_ids:
  - traitmech:000067
  command: uv run python .temp/causal-20261210/check_pha_granule_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000067
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/AEM.00505-17
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/
  accessed_at: '2026-12-10T16:16:54Z'
  support: supports
  summary: 'Main methods, results and discussion inspected for native and plasmid
    construct contexts, DNA attachment, catalytic controls and daughter-cell distribution.;
    Original PMC article HTML; timing basis: local completion time of maintained fulltext_access
    file write'
  snapshot_sha256: b8e05998a23ee4ce85926f546d057df227fb151a91f4999b1dff99e54afe7394
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/srep26612
  locator: https://www.nature.com/articles/srep26612.pdf
  accessed_at: '2026-12-10T16:17:16Z'
  support: supports
  summary: 'Main scientific text and rendered pages5–9, Figures2–8, inspected for
    native versus engineered contexts and limits of phospholipid-reporter evidence.
    Figure1, supplements and raw data were not independently examined.; Original publisher
    PDF; timing basis: local completion time of maintained fulltext_access file write'
  snapshot_sha256: f1e0198c8b8be1f77df3185d86426b12ddf7fce47aa5df26f7106b37035047a4
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/AEM.02935-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/
  accessed_at: '2026-12-10T16:18:26Z'
  support: supports
  summary: 'Main methods, results and discussion inspected for tagged native H16 proteins,
    assay interference, activation controls, polymerization and granule formation.;
    Original PMC article HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 5a1f91425a3fe805607d72cf5d5889fcf5cd0c087840b0b98b297575e70227c9
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/j.jbc.2024.107523
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332829/
  accessed_at: '2026-12-10T16:18:26Z'
  support: supports
  summary: 'Main methods, results and discussion inspected for engineered donor extracts,
    DNA pull-down, EMSA and heterologous reporter boundaries; its regulatory working
    model is not encoded as a demonstrated native H16 pathway.; Original PMC article
    HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: b33165eb4c64bbeb6a10686465c89bf198cf6dd571cbba71f2bd3a2d6e088ae9
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P23608-json
  locator: https://rest.uniprot.org/uniprotkb/P23608.json
  accessed_at: '2026-12-10T16:20:25Z'
  support: context_only
  summary: 'Active H16 accession, locus, taxon and reference proteome or bounded PhaM
    query verified. Exact Q0KFC8 entry matches the query result. Identity annotation
    is not independent functional evidence.; Original UniProt API response; timing
    basis: HTTP retrieval completion'
  snapshot_sha256: 024b29a6418e1241d83a17b44db1b3ffff5a14f40369dec613be29756190eaf5
- evidence_id: source-6
  kind: database
  reference: source:uniprot:H16-PhaM-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A381666+AND+%28gene_exact%3AphaM+OR+gene_exact%3AH16_A0141%29&format=json&size=25
  accessed_at: '2026-12-10T16:20:25Z'
  support: context_only
  summary: 'Active H16 accession, locus, taxon and reference proteome or bounded PhaM
    query verified. Exact Q0KFC8 entry matches the query result. Identity annotation
    is not independent functional evidence.; Original UniProt API response; timing
    basis: HTTP retrieval completion'
  snapshot_sha256: ba6363a5048aba05194bec62060e4287ee99e599b91fed3481aadd4e0fdde039
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:bresan2017-pha-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/b47ec1ba6626/zam9991178780001.jpg
  accessed_at: '2026-12-10T16:23:41Z'
  support: supports
  summary: 'Published representative image visually inspected with its legend and
    main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative
    raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 59ff76ceba6307ddf124308f906d0e137b8a8be6503b9a98c99c5e532b9084d7
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:bresan2017-pha-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/dab31eeaa860/zam9991178780004.jpg
  accessed_at: '2026-12-10T16:23:53Z'
  support: supports
  summary: 'Published representative image visually inspected with its legend and
    main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative
    raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: efdc2ffbfef303b5058763ccf6542f5bad7eb392433f84be4e0efc743a160fb5
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:bresan2017-pha-figure8-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/27cb6234f6d5/zam9991178780008.jpg
  accessed_at: '2026-12-10T16:24:08Z'
  support: supports
  summary: 'Published representative image visually inspected with its legend and
    main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative
    raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 49f46a3a635255e543b611f617573a9bb5befae2b549517d737b788e4e8446e3
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:pfeiffer2014-pha-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bc4f/3911077/0407b9756fe4/zam9991050410001.jpg
  accessed_at: '2026-12-10T16:24:24Z'
  support: supports
  summary: 'Published representative image visually inspected with its legend and
    main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative
    raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 6d1071b8e4fa47d033598567d0058da9c95080624a0abb9c53200b84c82c375b
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:pfeiffer2014-pha-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bc4f/3911077/fe4ce50b1bac/zam9991050410004.jpg
  accessed_at: '2026-12-10T16:24:41Z'
  support: supports
  summary: 'Published representative image visually inspected with its legend and
    main methods: Bresan2017 Figures1/4/8 or Pfeiffer2014 Figures1/4. No quantitative
    raw-data reanalysis.; Original PMC figure image; timing basis: HTTP retrieval
    completion'
  snapshot_sha256: 99c70dfc2a9d896215bac62650d15f2c1556bca7c635965158ac11215d9d6bd4
- evidence_id: source-12
  kind: database
  reference: source:uniprot:Q0KFC8-json
  locator: https://rest.uniprot.org/uniprotkb/Q0KFC8.json
  accessed_at: '2026-12-10T16:24:09Z'
  support: context_only
  summary: 'Active H16 accession, locus, taxon and reference proteome or bounded PhaM
    query verified. Exact Q0KFC8 entry matches the query result. Identity annotation
    is not independent functional evidence.; Original UniProt API response; timing
    basis: HTTP retrieval completion'
  snapshot_sha256: efac02dae0b089ab73daa1e0ea0595adb0ebce8c418fb716a12059610be57981
- evidence_id: source-13
  kind: database
  reference: source:uniprot-proteomes:UP000008210-json
  locator: https://rest.uniprot.org/proteomes/UP000008210.json
  accessed_at: '2026-12-10T16:24:09Z'
  support: context_only
  summary: 'Active H16 accession, locus, taxon and reference proteome or bounded PhaM
    query verified. Exact Q0KFC8 entry matches the query result. Identity annotation
    is not independent functional evidence.; Original UniProt API response; timing
    basis: HTTP retrieval completion'
  snapshot_sha256: 3c52e3697c5334e16d2aceeef737140e6851ef2a0882638acaea7b877328fb85
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR010963-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010963/
  accessed_at: '2026-12-10T16:24:09Z'
  support: context_only
  summary: 'Semantic identity inspected: class I PhaC family, partial PhaM N-terminal
    domain, stereospecific substrate/polymer or granule/nucleoid compartment. The
    GO granule term was inspected but declined because its monolayer definition is
    unsupported for the represented native H16 inclusion.; Original ontology API response;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: b2e7d666a719f085a3b8765a199d47978bfde80db9ab5193a2bc7cf5287919f4
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR050026-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050026/
  accessed_at: '2026-12-10T16:25:17Z'
  support: context_only
  summary: 'Semantic identity inspected: class I PhaC family, partial PhaM N-terminal
    domain, stereospecific substrate/polymer or granule/nucleoid compartment. The
    GO granule term was inspected but declined because its monolayer definition is
    unsupported for the represented native H16 inclusion.; Original ontology API response;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: 06e1472d61b02f60f62c08d839eb634e15839e9b52c481c4b0b6575a90b52634
- evidence_id: source-16
  kind: database
  reference: source:ols4:CHEBI-131525-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_131525
  accessed_at: '2026-12-10T16:24:26Z'
  support: context_only
  summary: 'Semantic identity inspected: class I PhaC family, partial PhaM N-terminal
    domain, stereospecific substrate/polymer or granule/nucleoid compartment. The
    GO granule term was inspected but declined because its monolayer definition is
    unsupported for the represented native H16 inclusion.; Original ontology API response;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: 087afa8be9b8c17185fadde907198b73f6b38f0651f33e74ef59fda7e18ce8cb
- evidence_id: source-17
  kind: database
  reference: source:ols4:CHEBI-15452-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_15452
  accessed_at: '2026-12-10T16:24:43Z'
  support: context_only
  summary: 'Semantic identity inspected: class I PhaC family, partial PhaM N-terminal
    domain, stereospecific substrate/polymer or granule/nucleoid compartment. The
    GO granule term was inspected but declined because its monolayer definition is
    unsupported for the represented native H16 inclusion.; Original ontology API response;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: c8c76726723a98ec80be3cf65f03ae20a4c782dd254d28efe55721e598676eed
- evidence_id: source-18
  kind: database
  reference: source:quickgo:GO-0070088-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070088
  accessed_at: '2026-12-10T16:24:43Z'
  support: context_only
  summary: 'Semantic identity inspected: class I PhaC family, partial PhaM N-terminal
    domain, stereospecific substrate/polymer or granule/nucleoid compartment. The
    GO granule term was inspected but declined because its monolayer definition is
    unsupported for the represented native H16 inclusion.; Original ontology API response;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: d5266da53f61997d69abfbe6da0d058b55fb5360de3d3899d9e5fc92c6e91a3f
- evidence_id: source-19
  kind: database
  reference: source:quickgo:GO-0043590-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0043590
  accessed_at: '2026-12-10T16:24:57Z'
  support: context_only
  summary: 'Semantic identity inspected: class I PhaC family, partial PhaM N-terminal
    domain, stereospecific substrate/polymer or granule/nucleoid compartment. The
    GO granule term was inspected but declined because its monolayer definition is
    unsupported for the represented native H16 inclusion.; Original ontology API response;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: 3e5b8fa3a785367342aeab898108b9826293621401eff58943c3c7fabea5ec83
assessments:
- assessment_id: polymerization
  area: graph
  topic: Native H16 synthase, activity, substrate and polymer
  outcome: supported
  summary: pha_synthase_phac enables pha_phb_polymerization, whose input is pha_r3hb_coa
    and output is pha_phb_polymer. Tagged PhaC1 was expressed recombinantly from H16
    DNA. CoA-release assays and granule microscopy support activity; omission of enzyme
    or substrate controls granule formation. The assay reagent is racemic, not evidence
    that both stereoisomers are incorporated. Continuous DTNB exposure inhibits PhaC,
    so sustained activity is assessed with the discontinuous assay. Native-background
    C319A comparisons separate catalysis from retained oligomerization and PhaM interaction.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - source-3
  - source-1
  - source-10
  - source-11
  - source-5
- assessment_id: activation
  area: graph
  topic: PhaM activation without universal necessity or stoichiometry
  outcome: supported
  summary: pha_pham_protein enables pha_synthase_activation, which positively regulates
    polymerization as a process-to-process relation. PhaM shortens the lag and increases
    measured activity; BSA/PhaP5 do not reproduce this. Trypsin reduces activation
    whereas heat treatment does not abolish it. DNA is unnecessary in vitro. PhaC
    still polymerizes without PhaM. Cross-linking and size exclusion support complexes
    but do not determine a unique molecular stoichiometry. The in vivo overexpression
    experiment uses a delta-phaP1 background. C-terminal PhaM perturbation separates
    activation from DNA attachment.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - source-3
  - source-1
  - source-10
  - source-7
- assessment_id: organization
  area: graph
  topic: Physical granule, nucleoid attachment and daughter-cell distribution
  outcome: supported
  summary: PHB is part of pha_phb_inclusion, which realizes the morphology trait.
    PhaM associates with granules and enables pha_nucleoid_attachment; the granule
    and nucleoid participate in this process. Attachment supports orderly daughter-cell
    partitioning. Native-locus fluorescent fusions, plasmid mutants and deletion backgrounds
    are distinguished. C-terminal and lysine perturbations affect DNA association
    without establishing sequence-specific DNA recognition. Fluorescent foci preceding
    optical granules do not prove absence of earlier polymer. PhaM-deficient cells
    retain granule synthesis; an initially granule-free daughter can later synthesize
    one while carbon remains available. Late fluorescence loss does not establish
    degradation or the cause of growth arrest. Conflicting legend residue wording
    is not encoded.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - source-1
  - source-7
  - source-8
  - source-9
- assessment_id: boundaries
  area: scope
  topic: Surface composition, regulation and mobilization remain bounded
  outcome: supported
  summary: Bresan2016 reporter experiments and membrane/magnetosome controls do not
    support a detectable native granule membrane coat under tested conditions, but
    the PS-biased probe does not chemically exclude every lipid in every taxon. Engineered
    and isolated granules differ. Santolin2024 uses engineered Re2058/pCB113 extracts,
    predicted promoter probes and E. coli reporters. Enrichment, EMSA binding and
    reporter effects are distinct evidence; B1672 and other candidate results do not
    validate the entire native regulatory cycle. Generic nutrient triggers, PhaR/phasin
    regulation and all-PhaZ product claims are removed from the graph and retained
    as explicit research needs, not declared scientifically disproven.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - source-2
  - source-4
- assessment_id: identity
  area: grounding
  topic: Exact H16 component references and family-versus-domain identity
  outcome: supported
  summary: P23608 is reviewed H16_A1437, entry139/sequence1; Q0KFC8 is unreviewed
    H16_A0141, entry86/sequence1. Both map to H16 taxon381666 and reference proteomeUP000008210.
    The exact PhaM entry equals the bounded-query object. Native references are not
    the tagged, fused or mutated constructs. PhaM automatic membrane-associated naming
    is not localization evidence. IPR010963 is a class I PhaC family; IPR050026 and
    its NF043076 member identify only PhaM N-terminal domain. The whole PhaM node
    therefore retains a justified label-only identity rather than substituting a partial
    domain.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - source-5
  - source-12
  - source-6
  - source-13
  - source-14
  - source-15
  - source-1
- assessment_id: chemistry
  area: grounding
  topic: Polymer, substrate and cellular compartment distinctions
  outcome: supported
  summary: CHEBI15452 is the neutral R-3-hydroxybutanoyl-CoA representation, not every
    assay protonation state or the whole racemic reagent. CHEBI131525 identifies R-PHB
    polymer. GO0070088 was inspected but declined for the physical H16 granule because
    its definition adds an unsupported phospholipid-monolayer architecture. The granule
    remains ungrounded with its rationale recorded in the description; the organism-level
    trait has its own TraitMech identifier. GO0043590 identifies the bacterial nucleoid
    region. Its participation in attachment neither consumes it as substrate nor places
    PHB inside DNA. Activity and process nodes are separate from protein identities,
    and RO0002213 connects processes.
  target_ids:
  - traitmech:000067
  evidence_ids:
  - source-17
  - source-16
  - source-18
  - source-19
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide completion
  is implied.
- H16 PHB is a representative PHA branch, not a universal mechanism. Other synthase
  classes, native nutrient control, phasin/PhaR regulation, exact depolymerase reactions
  and fitness effects require further primary-source curation.
- All four main scientific texts were inspected. Bresan2017 Figures1/4/8 and Pfeiffer2014
  Figures1/4 were visually inspected, as were Bresan2016 PDF pages5–9 containing Figures2–8.
  Supplements and raw measurements were not independently reanalyzed.
- PhaM is not required for every polymerization event. Its activation and DNA-binding
  roles are distinct; a unique activating stoichiometry and the cause/effect of late
  fluorescence loss remain unresolved.
- The native phospholipid-reporter result is detection-limited and does not establish
  absolute lipid absence. The GO granule term is declined because its definition adds
  architecture unsupported by the represented experiments.
- 'Nineteen original source objects have verified hashes and receipts: 3 are shared
  through Drive and 16 are durable imports with publication pending. Maintained-access
  file-write timing is distinguished from direct HTTP retrieval timing.'
- One unchanged Greening/Lithgow record-level evidence item lacks a snippet and remains
  explicitly reported. All sixteen new graph/protein excerpts are verified; unchanged
  legacy definition and record-level references are outside the new mechanism review.
- No paid deep-research job, author contact or access-control bypass was used. Invalid
  challenge responses and an unverified static NCBIfam page are excluded from evidence.
links:
- research/polyhydroxyalkanoate_granule-causal-curation-2026-12-10.md
- research/polyhydroxyalkanoate_granule-causal-sources-2026-12-10.json
- history/records/polyhydroxyalkanoate_granule/2026-12-10T165642Z-codex-b5ad59.yaml
tags:
- microbiology
- polyhydroxyalkanoate
- PHB
- PhaM
- causal-graphs
```
