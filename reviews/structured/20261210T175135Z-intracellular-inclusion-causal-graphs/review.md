# Representative PHB and gas-vesicle inclusion mechanisms

- Review: 20261210T175135Z-intracellular-inclusion-causal-graphs
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T16:34:27Z
- Finished UTC: 2026-12-10T17:51:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two representative branches distinguish PHB polymerization and physical storage bodies from cyanobacterial gas-shell reinforcement and conditional collapse.

## Scope And Provenance

All thirteen nodes and twelve edges of the two replacement graphs, three native protein examples, updated H16 and new cyanobacterial canonical examples and the explicit mechanism gap.

Selection: An upper microbial morphology record with a generic cross-subtype graph that conflated proteins, activity, chemistry and body organization.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 43e3419666edb387e32e6d1597ebebfebb5414cf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000066 | data/traits/morphology/intracellular_inclusion.yaml | maintained | intracellular inclusion |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-graphs | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-predicate-domains | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-snippets | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-uniprot | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| ground-nodes | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| ground-predicates | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| audit-proposals | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| check-biolink-coverage | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-pages | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-priority-dashboard | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| gen-discussions-data | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| validate-history | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| validate-products | passed | True | traitmech:000066 | Maintained command passed; corpus diagnostics do not establish scientific review of other records. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000066 | All eighteen new excerpts match inspected originals or native API fields. Graph, predicate, protein and unapplied-grounding checks pass. One unchanged record-level Kerfeld missing snippet remains explicit. |
| Full repository QC | passed | True | traitmech:000066 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Representative PHB synthesis and physical inclusion

graph: supported. Targets: traitmech:000066.

All six nodes and five edges of inclusion_phb_polymerization distinguish PhaC, activity, substrate, polymer, physical body and upper trait. Recombinant tagged H16 PhaC supports polymerization; enzyme/substrate omission controls and separate CoA-release and microscopy readouts bound the inference. Continuous DTNB exposure inhibits the enzyme. Racemic assay reagent does not establish incorporation of both stereoisomers. Native H16 microscopy and catalytic comparisons support the body identity. Polymer part-of inclusion and inclusion confers upper trait are explicit compositional and morphology interpretations. The parent branch does not make PhaM universally required or duplicate its detailed child-record pathway.

### Native cyanobacterial shell components and accessory reinforcement

graph: supported. Targets: traitmech:000066.

The two protein part-of shell edges and shell part-of organelle edge distinguish GvpA ribs, exterior GvpC and the physical gas vesicle. Native CCAP1403/13F cyanobacterial 2D images and stripping comparisons support this branch. The selected narrow B. megaterium GvpA2/GvpB reconstruction, produced by an operon in E. coli, is a different preparation and lacks GvpC. It neither proves GvpA-alone biogenesis nor makes GvpC universally required. Precise GvpC polarity and atomic contacts remain docking interpretations; mutant folding and binding constants were not independently established.

### Conditional collapse and realization of an inclusion trait

graph: supported. Targets: traitmech:000066.

The other four gas-branch edges connect GvpC and applied pressure to collapse, collapse to the intact organelle and the organelle to the upper inclusion trait. Re-addition and preparation-specific fitted OD500 curves support increased collapse resistance with bound wild-type GvpC. Optical scattering is a proxy; static collapsed-wall images are not a time-resolved pressure-failure sequence. Broad Biolink affects_likelihood_of and affects avoid process-only RO regulation semantics, while labels and evidence preserve direction. No universal threshold, permeability measurement, adaptive depth positioning or cellular survival effect is added. All seven gas-branch nodes have distinct component, organelle, condition, event or trait roles.

### Native sequence references and whole-protein family scope

grounding: supported. Targets: traitmech:000066.

P23608 is reviewed H16 PhaC entry139/sequence1, taxon381666, reference proteomeUP000008210. P10397 GvpA is reviewed entry88/sequence3 and P09413 GvpC entry83/sequence1, both taxon1166 without a supplied reference proteome. They are native references, not independent sequencing of experimental stocks, tags or mutants. IPR010963 and IPR047870 identify whole protein families. IPR002003 is a GvpC repeat; the whole GvpC node retains a justified reviewed label-only disposition rather than adopting partial-domain identity.

### Chemical, shell, body and pressure identity

grounding: supported. Targets: traitmech:000066.

CHEBI15452 represents the neutral R substrate parent and CHEBI131525 the R-PHB polymer. GO0070088 was inspected but declined for the represented H16 body because its definition adds an unsupported phospholipid monolayer. Native reporter results are detection-limited and do not prove absolute lipid absence. GO0033172 identifies the proteinaceous gas-vesicle shell and GO0031411 the non-membrane-bounded organelle. PATO0001025 supplies pressure identity, not biological-response evidence. Protein-specific grounding-disposition fields are not placed on nonprotein nodes.

### Representative branches and explicit remaining diversity

scope: supported. Targets: traitmech:000066.

The H16 canonical source is updated and a native cyanobacterial example is added with experimental context. Existing haloarchaeal and magnetosome examples are preserved outside this graph-focused review. The former generic cross-subtype sketch, including Ppk protein misgrounded to activity, is replaced with two separately supported branches and an open discussion for additional inclusion mechanisms. Existing definition, hierarchy, mapping status, synonyms and record-level evidence are preserved. This upper class does not imply a shared biosynthesis, nutrient trigger or boundary architecture across all inclusion types.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.cell.2023.01.041; https://pmc.ncbi.nlm.nih.gov/articles/PMC9994262/ | supports | Native cyanobacterial wall imaging, GvpC stripping/re-addition and conditional collapse measurements. Narrow recombinant B.megaterium 3D reconstruction is a separate preparation; docking contacts and assembly dynamics are not established for every species.; Original PMC article HTML; timing basis: HTTP retrieval completion |
| source-2 | doi:10.1038/srep26612; https://www.nature.com/articles/srep26612.pdf | supports | Reporter-based surface-composition boundaries; the represented H16 granule is not assigned an unsupported phospholipid-monolayer architecture. Detection limits do not prove absolute lipid absence.; Original publisher PDF; timing basis: local completion time of maintained fulltext_access file write |
| source-3 | doi:10.1128/AEM.00505-17; https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/ | supports | Native H16 PHB body morphology and catalytic comparison, distinguished from plasmid, tag and deletion contexts. The parent graph does not duplicate the complete PhaM inheritance pathway.; Original PMC article HTML; timing basis: local completion time of maintained fulltext_access file write |
| source-4 | doi:10.1128/AEM.02935-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/ | supports | Original enzyme assay, interference controls, polymerization and in-vitro granule formation; native H16 sequence versus recombinant tagged protein distinguished.; Original PMC article HTML; timing basis: HTTP retrieval completion |
| source-5 | source:biolink:affects-documentation-html; https://biolink.github.io/biolink-model/affects/ | context_only | Broad predicate semantics compared with the repository-pinned model. Biological direction and experimental limits remain in edge labels, descriptions and evidence.; Original official documentation HTML; timing basis: HTTP retrieval completion |
| source-6 | source:biolink:affects_likelihood_of-documentation-html; https://biolink.github.io/biolink-model/affects_likelihood_of/ | context_only | Broad predicate semantics compared with the repository-pinned model. Biological direction and experimental limits remain in edge labels, descriptions and evidence.; Original official documentation HTML; timing basis: HTTP retrieval completion |
| source-7 | source:interpro:IPR002003-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002003/ | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original API JSON; timing basis: HTTP retrieval completion |
| source-8 | source:interpro:IPR010963-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010963/ | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-9 | source:interpro:IPR047870-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR047870/ | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original API JSON; timing basis: HTTP retrieval completion |
| source-10 | source:ols4:CHEBI-131525-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_131525 | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-11 | source:ols4:CHEBI-15452-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_15452 | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-12 | source:ols4:PATO-0001025-json; https://www.ebi.ac.uk/ols4/api/ontologies/pato/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FPATO_0001025 | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original official ontology API response; timing basis: HTTP retrieval completion |
| source-13 | source:pmc:bresan2017-pha-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/b47ec1ba6626/zam9991178780001.jpg | supports | Original published figure visually inspected with its legend and main methods. Only this exact listed figure is included; no raw-data reanalysis is claimed.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-14 | source:pmc:huber2023-figs6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/04facf1143da/figs6.jpg | supports | Original published figure visually inspected with its legend and main methods. Only this exact listed figure is included; no raw-data reanalysis is claimed.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-15 | source:pmc:huber2023-gr2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/2239cd53e880/gr2.jpg | supports | Original published figure visually inspected with its legend and main methods. Only this exact listed figure is included; no raw-data reanalysis is claimed.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-16 | source:pmc:huber2023-gr6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/7ca824272eab/gr6.jpg | supports | Original published figure visually inspected with its legend and main methods. Only this exact listed figure is included; no raw-data reanalysis is claimed.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-17 | source:pmc:pfeiffer2014-pha-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bc4f/3911077/fe4ce50b1bac/zam9991050410004.jpg | supports | Original published figure visually inspected with its legend and main methods. Only this exact listed figure is included; no raw-data reanalysis is claimed.; Original PMC figure image; timing basis: HTTP retrieval completion |
| source-18 | source:quickgo:GO-0031411-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0031411 | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original official ontology API response; timing basis: HTTP retrieval completion |
| source-19 | source:quickgo:GO-0033172-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0033172 | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original official ontology API response; timing basis: HTTP retrieval completion |
| source-20 | source:quickgo:GO-0070088-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070088 | context_only | Exact identity and definition scope: protein family versus repeat; substrate/polymer versus physical body; protein shell versus lipid membrane; pressure quantity. GO0070088 is inspected but declined for the represented PHB body.; Original ontology API response; timing basis: HTTP retrieval completion |
| source-21 | source:uniprot-proteomes:UP000008210-json; https://rest.uniprot.org/proteomes/UP000008210.json | context_only | Native protein/reference-proteome identity, taxon and version metadata; not independent sequencing of experimental cultures or proof of experimental function.; Original UniProt API response; timing basis: HTTP retrieval completion |
| source-22 | source:uniprot:P09413-json; https://rest.uniprot.org/uniprotkb/P09413.json | context_only | Native protein/reference-proteome identity, taxon and version metadata; not independent sequencing of experimental cultures or proof of experimental function.; Original API JSON; timing basis: HTTP retrieval completion |
| source-23 | source:uniprot:P10397-json; https://rest.uniprot.org/uniprotkb/P10397.json | context_only | Native protein/reference-proteome identity, taxon and version metadata; not independent sequencing of experimental cultures or proof of experimental function.; Original API JSON; timing basis: HTTP retrieval completion |
| source-24 | source:uniprot:P23608-json; https://rest.uniprot.org/uniprotkb/P23608.json | context_only | Native protein/reference-proteome identity, taxon and version metadata; not independent sequencing of experimental cultures or proof of experimental function.; Original UniProt API response; timing basis: HTTP retrieval completion |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide completion is implied.
- Two representative mechanisms do not cover every inclusion subtype. Polyphosphate, cyanophycin, mineral-bearing organelles, sulfur bodies and bacterial microcompartments require their own source-specific extensions; the discussion retains this gap.
- The selected original scientific sources and exact listed figures were inspected during this session; this parent review reuses that evidence with preserved hashes and original acquisition times. No raw measurements were reanalyzed and no additional unlisted supplement or figure inspection is claimed.
- The PHB surface reporter result is detection-limited; the physical body therefore remains without the over-specific GO grounding. The gas-vesicle collapse result is preparation-specific and uses an optical proxy.
- Native UniProt references do not independently sequence the experimental stocks or modified constructs. GvpC repeat identity is not whole-protein grounding.
- Twenty-four selected original objects have verified hashes and receipts: 1 shared through Drive and 23 durable imports with publication pending. Two pressure-source import failures are retained; the corrected supported request descriptor preserves the original bytes and full acquisition URL.
- One unchanged Kerfeld record-level evidence item lacks a snippet. All eighteen new graph/protein excerpts are verified; unchanged legacy sources and canonical examples remain outside this mechanism review.
- No paid deep-research job, author contact or access-control bypass was used. Passing validators does not establish review of the unselected corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T175135Z-intracellular-inclusion-causal-graphs
kind: record
repository: culturebotai/TraitMech
title: Representative PHB and gas-vesicle inclusion mechanisms
started_at: '2026-12-10T16:34:27Z'
finished_at: '2026-12-10T17:51:35Z'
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
summary: Two representative branches distinguish PHB polymerization and physical storage
  bodies from cyanobacterial gas-shell reinforcement and conditional collapse.
source:
  git_revision: 43e3419666edb387e32e6d1597ebebfebb5414cf
  state: git_commit
  inputs:
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/gas_vesicle.yaml
    sha256: f91763f8e77591cfdb022ec71b2d17d03a5a9b7ef26037283602b7aa49c5a2ff
    role: context
  - path: data/traits/morphology/intracellular_inclusion.yaml
    sha256: a2cbb860b4cc6af28a56f9131fe7ee749a893b31bdca05bcadef2bf718664bbb
    role: target
  - path: data/traits/morphology/polyhydroxyalkanoate_granule.yaml
    sha256: 37407e0b847ff0d55bd312e00bcde63189c7428a9076ac7d28ea42b4ec852a16
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/intracellular_inclusion/2026-12-10T173511Z-codex-7607e0.yaml
    sha256: 76970a129af0a40dae285e1e4f79c2d108546574a77f225f69fd051b6c20beca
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
  - path: research/intracellular_inclusion-causal-curation-2026-12-10.md
    sha256: a1198041988ed3a50869062204c76834b927cf19ef0ce6c4661bfd93725ad5e8
    role: context
  - path: research/intracellular_inclusion-causal-sources-2026-12-10.json
    sha256: 58ec5b2ffe8320d363fcbe2522507ee9b23ffe9ec9724490f11d4c6e0c3d7795
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-curation-2026-12-10.md
    sha256: 88a58ce537a7c6243d3ef351e88e9b6de9df110da999a56c597119445555aea5
    role: context
  - path: research/polyhydroxyalkanoate_granule-causal-sources-2026-12-10.json
    sha256: 3872e871c241cc506777b45a20eba0d3903bbeecc8b870955e4c6c5653d88abc
    role: context
  - path: research/process-regulation-causal-curation-2026-12-10.md
    sha256: 38a7b7c56113a2476355c2fd275a1870bc746999a932a7e0c7f143a6cf45d841
    role: context
  - path: research/process-regulation-causal-decisions-2026-12-10.json
    sha256: 49bb621b758fd2d4c7dfc18de955cdb3e19e45cdd07eab874651fd2d4735b2ef
    role: context
  - path: research/process-regulation-causal-sources-2026-12-10.json
    sha256: cde199267bb153d047524cc30c77aa140949a5de12af59f6f272bebb540d81f1
    role: context
  - path: research/traits/morphology/intracellular_inclusion-deep-research-falcon.md
    sha256: 88d37a77f578d50ddb34a6aff55b62cb98861879d48f49b2f4a1c04cd883618f
    role: context
  - path: reviews/structured/20261210T173235Z-process-regulation-grounding-followup/review.yaml
    sha256: dfcd11654e8d12ad4d4e9bff90465b37977a0edd4509f5d26753ba278b491511
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All thirteen nodes and twelve edges of the two replacement graphs,
    three native protein examples, updated H16 and new cyanobacterial canonical examples
    and the explicit mechanism gap.
  selection: An upper microbial morphology record with a generic cross-subtype graph
    that conflated proteins, activity, chemistry and body organization.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000066
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other records and independent validation of unchanged definition, legacy
      canonical examples and record-level evidence
    reason: Outside this graph-focused observation.
targets:
- target_id: traitmech:000066
  path: data/traits/morphology/intracellular_inclusion.yaml
  label: intracellular inclusion
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/intracellular_inclusion.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
  command: just audit-uniprot --merge-existing --accession P23608 --accession P10397
    --accession P09413
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    review of other records.
  target_ids:
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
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
  - traitmech:000066
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: All eighteen new excerpts match inspected originals or native API fields.
    Graph, predicate, protein and unapplied-grounding checks pass. One unchanged record-level
    Kerfeld missing snippet remains explicit.
  target_ids:
  - traitmech:000066
  command: uv run python .temp/causal-20261210/check_inclusion_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000066
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.cell.2023.01.041
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9994262/
  accessed_at: '2026-12-10T14:18:21Z'
  support: supports
  summary: 'Native cyanobacterial wall imaging, GvpC stripping/re-addition and conditional
    collapse measurements. Narrow recombinant B.megaterium 3D reconstruction is a
    separate preparation; docking contacts and assembly dynamics are not established
    for every species.; Original PMC article HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 3c5c81f58d0c145d6d3745ebfcc1bf517c0245cab85cdfe91c0c4f351ff515f7
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/srep26612
  locator: https://www.nature.com/articles/srep26612.pdf
  accessed_at: '2026-12-10T16:17:16Z'
  support: supports
  summary: 'Reporter-based surface-composition boundaries; the represented H16 granule
    is not assigned an unsupported phospholipid-monolayer architecture. Detection
    limits do not prove absolute lipid absence.; Original publisher PDF; timing basis:
    local completion time of maintained fulltext_access file write'
  snapshot_sha256: f1e0198c8b8be1f77df3185d86426b12ddf7fce47aa5df26f7106b37035047a4
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/AEM.00505-17
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/
  accessed_at: '2026-12-10T16:16:54Z'
  support: supports
  summary: 'Native H16 PHB body morphology and catalytic comparison, distinguished
    from plasmid, tag and deletion contexts. The parent graph does not duplicate the
    complete PhaM inheritance pathway.; Original PMC article HTML; timing basis: local
    completion time of maintained fulltext_access file write'
  snapshot_sha256: b8e05998a23ee4ce85926f546d057df227fb151a91f4999b1dff99e54afe7394
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/AEM.02935-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/
  accessed_at: '2026-12-10T16:18:26Z'
  support: supports
  summary: 'Original enzyme assay, interference controls, polymerization and in-vitro
    granule formation; native H16 sequence versus recombinant tagged protein distinguished.;
    Original PMC article HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 5a1f91425a3fe805607d72cf5d5889fcf5cd0c087840b0b98b297575e70227c9
- evidence_id: source-5
  kind: database
  reference: source:biolink:affects-documentation-html
  locator: https://biolink.github.io/biolink-model/affects/
  accessed_at: '2026-12-10T16:51:21Z'
  support: context_only
  summary: 'Broad predicate semantics compared with the repository-pinned model. Biological
    direction and experimental limits remain in edge labels, descriptions and evidence.;
    Original official documentation HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 4d74310b0d2792b4cd50c1dda6175170bc163b8dd475e2fbfbcd1529760d15e2
- evidence_id: source-6
  kind: database
  reference: source:biolink:affects_likelihood_of-documentation-html
  locator: https://biolink.github.io/biolink-model/affects_likelihood_of/
  accessed_at: '2026-12-10T16:51:21Z'
  support: context_only
  summary: 'Broad predicate semantics compared with the repository-pinned model. Biological
    direction and experimental limits remain in edge labels, descriptions and evidence.;
    Original official documentation HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 58eee94a09db8b3106cc2950ab31f66dad390f70635c7150335f46b2d896e8da
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR002003-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002003/
  accessed_at: '2026-12-10T14:25:14Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original API
    JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: e931589b9182bd8fdbad956948b4292c8bad986cb1c30649e7932fe669c45da9
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR010963-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010963/
  accessed_at: '2026-12-10T16:24:09Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original ontology
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: b2e7d666a719f085a3b8765a199d47978bfde80db9ab5193a2bc7cf5287919f4
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR047870-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR047870/
  accessed_at: '2026-12-10T14:25:00Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original API
    JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 4add5ae4fb6706c0e6a4f483f74444e84b32eecb599f3ecf8b9d010a22e8bc59
- evidence_id: source-10
  kind: database
  reference: source:ols4:CHEBI-131525-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_131525
  accessed_at: '2026-12-10T16:24:26Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original ontology
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 087afa8be9b8c17185fadde907198b73f6b38f0651f33e74ef59fda7e18ce8cb
- evidence_id: source-11
  kind: database
  reference: source:ols4:CHEBI-15452-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_15452
  accessed_at: '2026-12-10T16:24:43Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original ontology
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: c8c76726723a98ec80be3cf65f03ae20a4c782dd254d28efe55721e598676eed
- evidence_id: source-12
  kind: database
  reference: source:ols4:PATO-0001025-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/pato/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FPATO_0001025
  accessed_at: '2026-12-10T17:12:06Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original official
    ontology API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: f0f1c0b0daf207e3b162d6428bb8d74492dd065b7aeea45c18cc1f754bef673e
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:bresan2017-pha-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9395/5452819/b47ec1ba6626/zam9991178780001.jpg
  accessed_at: '2026-12-10T16:23:41Z'
  support: supports
  summary: 'Original published figure visually inspected with its legend and main
    methods. Only this exact listed figure is included; no raw-data reanalysis is
    claimed.; Original PMC figure image; timing basis: HTTP retrieval completion'
  snapshot_sha256: 59ff76ceba6307ddf124308f906d0e137b8a8be6503b9a98c99c5e532b9084d7
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:huber2023-figs6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/04facf1143da/figs6.jpg
  accessed_at: '2026-12-10T14:23:41Z'
  support: supports
  summary: 'Original published figure visually inspected with its legend and main
    methods. Only this exact listed figure is included; no raw-data reanalysis is
    claimed.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 20ab9c09e202aba3ece60e7370a6c49a451c6195c7777bfc815dfc36d0792063
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:huber2023-gr2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/2239cd53e880/gr2.jpg
  accessed_at: '2026-12-10T14:23:17Z'
  support: supports
  summary: 'Original published figure visually inspected with its legend and main
    methods. Only this exact listed figure is included; no raw-data reanalysis is
    claimed.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 0992847d7b8fdb3d16520692d8bbff474129995055929b0d8dadef1c3b1432d5
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:huber2023-gr6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d6a5/9994262/7ca824272eab/gr6.jpg
  accessed_at: '2026-12-10T14:23:29Z'
  support: supports
  summary: 'Original published figure visually inspected with its legend and main
    methods. Only this exact listed figure is included; no raw-data reanalysis is
    claimed.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 6f04795cd6b48bef14d388bd5a7b16e6faee4ed3c21d3fb195e17015967fcee5
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:pfeiffer2014-pha-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bc4f/3911077/fe4ce50b1bac/zam9991050410004.jpg
  accessed_at: '2026-12-10T16:24:41Z'
  support: supports
  summary: 'Original published figure visually inspected with its legend and main
    methods. Only this exact listed figure is included; no raw-data reanalysis is
    claimed.; Original PMC figure image; timing basis: HTTP retrieval completion'
  snapshot_sha256: 99c70dfc2a9d896215bac62650d15f2c1556bca7c635965158ac11215d9d6bd4
- evidence_id: source-18
  kind: database
  reference: source:quickgo:GO-0031411-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0031411
  accessed_at: '2026-12-10T17:05:16Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original official
    ontology API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: a760db0109edc9db1b64e1fc24e126dbc37d842b31f36668164413a44a9bfe7a
- evidence_id: source-19
  kind: database
  reference: source:quickgo:GO-0033172-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0033172
  accessed_at: '2026-12-10T17:05:16Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original official
    ontology API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 995dbf7bd09465f06221131beada091e5e72238fd891ecd5fdfa15539ce2328c
- evidence_id: source-20
  kind: database
  reference: source:quickgo:GO-0070088-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0070088
  accessed_at: '2026-12-10T16:24:43Z'
  support: context_only
  summary: 'Exact identity and definition scope: protein family versus repeat; substrate/polymer
    versus physical body; protein shell versus lipid membrane; pressure quantity.
    GO0070088 is inspected but declined for the represented PHB body.; Original ontology
    API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: d5266da53f61997d69abfbe6da0d058b55fb5360de3d3899d9e5fc92c6e91a3f
- evidence_id: source-21
  kind: database
  reference: source:uniprot-proteomes:UP000008210-json
  locator: https://rest.uniprot.org/proteomes/UP000008210.json
  accessed_at: '2026-12-10T16:24:09Z'
  support: context_only
  summary: 'Native protein/reference-proteome identity, taxon and version metadata;
    not independent sequencing of experimental cultures or proof of experimental function.;
    Original UniProt API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 3c52e3697c5334e16d2aceeef737140e6851ef2a0882638acaea7b877328fb85
- evidence_id: source-22
  kind: database
  reference: source:uniprot:P09413-json
  locator: https://rest.uniprot.org/uniprotkb/P09413.json
  accessed_at: '2026-12-10T14:24:05Z'
  support: context_only
  summary: 'Native protein/reference-proteome identity, taxon and version metadata;
    not independent sequencing of experimental cultures or proof of experimental function.;
    Original API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 3b800a33cbd0772af63d84e081ed94bedb66c58daa1eea7d701ef6ca1007351b
- evidence_id: source-23
  kind: database
  reference: source:uniprot:P10397-json
  locator: https://rest.uniprot.org/uniprotkb/P10397.json
  accessed_at: '2026-12-10T14:23:53Z'
  support: context_only
  summary: 'Native protein/reference-proteome identity, taxon and version metadata;
    not independent sequencing of experimental cultures or proof of experimental function.;
    Original API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: e6688c3673c5cca47261f1869e6f02830fbc78fece49f5bab7c77659383dc03e
- evidence_id: source-24
  kind: database
  reference: source:uniprot:P23608-json
  locator: https://rest.uniprot.org/uniprotkb/P23608.json
  accessed_at: '2026-12-10T16:20:25Z'
  support: context_only
  summary: 'Native protein/reference-proteome identity, taxon and version metadata;
    not independent sequencing of experimental cultures or proof of experimental function.;
    Original UniProt API response; timing basis: HTTP retrieval completion'
  snapshot_sha256: 024b29a6418e1241d83a17b44db1b3ffff5a14f40369dec613be29756190eaf5
assessments:
- assessment_id: phb
  area: graph
  topic: Representative PHB synthesis and physical inclusion
  outcome: supported
  summary: All six nodes and five edges of inclusion_phb_polymerization distinguish
    PhaC, activity, substrate, polymer, physical body and upper trait. Recombinant
    tagged H16 PhaC supports polymerization; enzyme/substrate omission controls and
    separate CoA-release and microscopy readouts bound the inference. Continuous DTNB
    exposure inhibits the enzyme. Racemic assay reagent does not establish incorporation
    of both stereoisomers. Native H16 microscopy and catalytic comparisons support
    the body identity. Polymer part-of inclusion and inclusion confers upper trait
    are explicit compositional and morphology interpretations. The parent branch does
    not make PhaM universally required or duplicate its detailed child-record pathway.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - source-4
  - source-3
  - source-17
  - source-13
- assessment_id: shell
  area: graph
  topic: Native cyanobacterial shell components and accessory reinforcement
  outcome: supported
  summary: The two protein part-of shell edges and shell part-of organelle edge distinguish
    GvpA ribs, exterior GvpC and the physical gas vesicle. Native CCAP1403/13F cyanobacterial
    2D images and stripping comparisons support this branch. The selected narrow B.
    megaterium GvpA2/GvpB reconstruction, produced by an operon in E. coli, is a different
    preparation and lacks GvpC. It neither proves GvpA-alone biogenesis nor makes
    GvpC universally required. Precise GvpC polarity and atomic contacts remain docking
    interpretations; mutant folding and binding constants were not independently established.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - source-1
  - source-15
  - source-16
  - source-14
- assessment_id: collapse
  area: graph
  topic: Conditional collapse and realization of an inclusion trait
  outcome: supported
  summary: The other four gas-branch edges connect GvpC and applied pressure to collapse,
    collapse to the intact organelle and the organelle to the upper inclusion trait.
    Re-addition and preparation-specific fitted OD500 curves support increased collapse
    resistance with bound wild-type GvpC. Optical scattering is a proxy; static collapsed-wall
    images are not a time-resolved pressure-failure sequence. Broad Biolink affects_likelihood_of
    and affects avoid process-only RO regulation semantics, while labels and evidence
    preserve direction. No universal threshold, permeability measurement, adaptive
    depth positioning or cellular survival effect is added. All seven gas-branch nodes
    have distinct component, organelle, condition, event or trait roles.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - source-1
  - source-16
  - source-14
  - source-5
  - source-6
- assessment_id: protein-identity
  area: grounding
  topic: Native sequence references and whole-protein family scope
  outcome: supported
  summary: P23608 is reviewed H16 PhaC entry139/sequence1, taxon381666, reference
    proteomeUP000008210. P10397 GvpA is reviewed entry88/sequence3 and P09413 GvpC
    entry83/sequence1, both taxon1166 without a supplied reference proteome. They
    are native references, not independent sequencing of experimental stocks, tags
    or mutants. IPR010963 and IPR047870 identify whole protein families. IPR002003
    is a GvpC repeat; the whole GvpC node retains a justified reviewed label-only
    disposition rather than adopting partial-domain identity.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - source-24
  - source-23
  - source-22
  - source-21
  - source-8
  - source-9
  - source-7
  - source-1
  - source-4
- assessment_id: physical-grounding
  area: grounding
  topic: Chemical, shell, body and pressure identity
  outcome: supported
  summary: CHEBI15452 represents the neutral R substrate parent and CHEBI131525 the
    R-PHB polymer. GO0070088 was inspected but declined for the represented H16 body
    because its definition adds an unsupported phospholipid monolayer. Native reporter
    results are detection-limited and do not prove absolute lipid absence. GO0033172
    identifies the proteinaceous gas-vesicle shell and GO0031411 the non-membrane-bounded
    organelle. PATO0001025 supplies pressure identity, not biological-response evidence.
    Protein-specific grounding-disposition fields are not placed on nonprotein nodes.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - source-11
  - source-10
  - source-20
  - source-2
  - source-19
  - source-18
  - source-12
- assessment_id: scope
  area: scope
  topic: Representative branches and explicit remaining diversity
  outcome: supported
  summary: The H16 canonical source is updated and a native cyanobacterial example
    is added with experimental context. Existing haloarchaeal and magnetosome examples
    are preserved outside this graph-focused review. The former generic cross-subtype
    sketch, including Ppk protein misgrounded to activity, is replaced with two separately
    supported branches and an open discussion for additional inclusion mechanisms.
    Existing definition, hierarchy, mapping status, synonyms and record-level evidence
    are preserved. This upper class does not imply a shared biosynthesis, nutrient
    trigger or boundary architecture across all inclusion types.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - source-4
  - source-3
  - source-1
  - source-2
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide completion
  is implied.
- Two representative mechanisms do not cover every inclusion subtype. Polyphosphate,
  cyanophycin, mineral-bearing organelles, sulfur bodies and bacterial microcompartments
  require their own source-specific extensions; the discussion retains this gap.
- The selected original scientific sources and exact listed figures were inspected
  during this session; this parent review reuses that evidence with preserved hashes
  and original acquisition times. No raw measurements were reanalyzed and no additional
  unlisted supplement or figure inspection is claimed.
- The PHB surface reporter result is detection-limited; the physical body therefore
  remains without the over-specific GO grounding. The gas-vesicle collapse result
  is preparation-specific and uses an optical proxy.
- Native UniProt references do not independently sequence the experimental stocks
  or modified constructs. GvpC repeat identity is not whole-protein grounding.
- 'Twenty-four selected original objects have verified hashes and receipts: 1 shared
  through Drive and 23 durable imports with publication pending. Two pressure-source
  import failures are retained; the corrected supported request descriptor preserves
  the original bytes and full acquisition URL.'
- One unchanged Kerfeld record-level evidence item lacks a snippet. All eighteen new
  graph/protein excerpts are verified; unchanged legacy sources and canonical examples
  remain outside this mechanism review.
- No paid deep-research job, author contact or access-control bypass was used. Passing
  validators does not establish review of the unselected corpus.
links:
- research/intracellular_inclusion-causal-curation-2026-12-10.md
- research/intracellular_inclusion-causal-sources-2026-12-10.json
- history/records/intracellular_inclusion/2026-12-10T173511Z-codex-7607e0.yaml
tags:
- microbiology
- intracellular-inclusion
- PHB
- gas-vesicle
- causal-graphs
```
