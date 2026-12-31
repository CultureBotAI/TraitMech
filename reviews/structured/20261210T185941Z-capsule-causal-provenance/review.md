# Capsule binding and cell-surface organization

- Review: 20261210T185941Z-capsule-causal-provenance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T18:41:51Z
- Finished UTC: 2026-12-10T18:59:41Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative Wzi mechanism separates direct binding, polymer organization, physical capsule and the morphology trait, with strain-dependent limits.

## Scope And Provenance

All seven nodes and eight edges in capsule_polysaccharide_protection, the exact Wzi reference and the new assembly-scope discussion.

Selection: The previous microbial capsule graph combined disconnected synthesis/export and protection claims.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 264bf4ba0de63f713eec969c8c5c8b9c9e3fe884.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000063 | data/traits/morphology/capsule.yaml | maintained | capsule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-graphs | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-graph-protein-taxa | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-predicate-domains | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-snippets | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-uniprot | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| ground-nodes | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| ground-predicates | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| audit-proposals | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| check-biolink-coverage | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| gen-pages | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| gen-priority-dashboard | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| gen-discussions-data | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| validate-history | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| validate-products | passed | True | traitmech:000063 | Maintained command passed; corpus diagnostics do not establish scientific coverage. |
| Full repository QC | passed | True | traitmech:000063 | Full QC passed on the exact committed source and regenerated products. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000063 | Eleven new excerpts match inspected originals. Graph, predicate, protein and unapplied-grounding checks pass. The sole snippet warning belongs to unchanged record evidence[1]; no new snippet finding is suppressed. |

## Scientific And Domain Assessments

### Purified Wzi binding and assembly contribution

graph: supported. Targets: traitmech:000063.

In capsule_polysaccharide_protection, edges 0–2 connect capsule_wzi to its binding activity, capsular_polysaccharide and capsule_surface_organization. SPR uses purified B44 Wzi and the 889/50 K20 polymer matching K30 in this comparison. Heterogeneous polymer makes the apparent affinity qualitative. Loop 3/6/7 variants lose both binding and cell-pelleting complementation, while loop 8 retains both. Low-expression helix variants do not isolate binding chemistry. The contribution predicate does not establish nucleation kinetics, continuous anchoring or covalent linkage; the input is not claimed to be consumed.

### Native localization and perturbation/rescue

graph: supported. Targets: traitmech:000063.

Edges 3–5 connect Wzi to surface organization and the outer membrane, and organization to capsule_surface_layer. Rahn B44 nonpolar disruption and rescue, E69 comparison, fractionation and ferritin microscopy support a contribution to coherent cell-associated polymer. Mutants still produce polymer; cell-associated and released fractions distinguish organization from synthesis. Quantitative rescue is partial under glucose conditions. The output represents organization of pre-existing polymer, not synthesis or export. Singh B5055 O1:K2 has a weaker Wzi than WaaL/O-antigen phenotype; no universal dominant-anchor claim is made.

### Chemical component, physical layer and trait

graph: supported. Targets: traitmech:000063.

Edges 6–7 distinguish the chemical polysaccharide from GO capsule and the morphology trait. Cell-associated K30 measurements and coherent surface coverage support the component and physical phenotype. The structure-to-trait edge is explicitly interpretive. CHEBI:3379 and GO:0042603 are not interchangeable identities. Wzi is not an export pore because it has a beta barrel. Host immune evasion, serum survival, adhesion strength and desiccation outcomes are not encoded.

### B44 sequence identity and experimental structure provenance

grounding: supported. Targets: traitmech:000063.

Q8GNN6 is unreviewed native entry 79/sequence 1, taxon 562, with B44 source comment and AAN52285.1/AF503612 cross-reference. Native evidence at protein level and X-ray PDB 2YNK link to the Bushell DOI/PMID. There is no proteome identifier. The source B44, TOP10/B834 hosts and 889/50 complementation background are distinct. Deposited chain 24–479 and paper ordered terminal L477 are reported separately. The entry is a reference sequence, not independent stock sequencing. Reviewed Q48449 is Chedid; A2V7T1 is excluded because it lacks the selected provenance route. Whole-family IPR026950 is distinct from a superfamily or predicted binding description.

### Independent retention and upstream pathways

scope: supported. Targets: traitmech:000063.

The new discussion preserves unresolved Wzi contact chemistry and proposes separate evidence-grounded upstream and alternative pathways. Dong Wza structure is deferred context, not demonstrated flux or gating. Singh supports additional O-antigen-dependent retention without proving direct capsule ligation or entanglement forces. Its Figure 4C plotted ratios and narrative growth description disagree, so no host-outcome inference is adopted. All four main scientific texts and captions were inspected, with six named figure images. Raw data, supplements and unlisted figures were not independently analyzed. The UniProt policy paragraph supports validation design only.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/j.str.2013.03.010; https://pmc.ncbi.nlm.nih.gov/articles/PMC3791409/ | supports | Main scientific text, Table1 and captions1–5 inspected for Wzi structure, purified-polymer binding and loop-mutant complementation. Supplements and raw data not independently analyzed; nucleation remains a model.; Original PMC publisher-article HTML; timing basis: HTTP retrieval completion |
| source-2 | doi:10.1128/jb.185.19.5882-5890.2003; https://pmc.ncbi.nlm.nih.gov/articles/PMC193962/ | supports | Main scientific text, tables and captions1–5 inspected for native B44/E69 localization, loss/rescue, ferritin microscopy and cell-associated versus released polymer. Quantitative rescue is incomplete under the reported expression conditions.; Original PMC publisher-article HTML; timing basis: HTTP retrieval completion |
| source-3 | doi:10.1038/nature05267; https://pmc.ncbi.nlm.nih.gov/articles/PMC3315050/ | context_only | Main scientific text, Methods and captions1–3 inspected as deferred Wza structural context. No graph export-flux or gating claim is based on this paper; supplements and raw data not inspected.; Original PMC author-manuscript HTML; timing basis: HTTP retrieval completion |
| source-4 | source:uniprot:Q8GNN6-json; https://rest.uniprot.org/uniprotkb/Q8GNN6.json | context_only | Relevant native identity, status, versions, source strain, experimental structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285; Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance route. Searches are bounded identity checks, not evidence of universal source absence; non-Wzi results were inspected only as excluded identity context.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-5 | source:interpro:IPR026950-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR026950/ | context_only | Identifier, active status where supplied, label and family/chemical/compartment semantics inspected. These native records ground identities, not causal experimental claims; InterPro descriptive predictions do not override primary structural evidence.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-6 | source:quickgo:GO-0042603-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0042603 | context_only | Identifier, active status where supplied, label and family/chemical/compartment semantics inspected. These native records ground identities, not causal experimental claims; InterPro descriptive predictions do not override primary structural evidence.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-7 | source:ols4:CHEBI-3379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_3379 | context_only | Identifier, active status where supplied, label and family/chemical/compartment semantics inspected. These native records ground identities, not causal experimental claims; InterPro descriptive predictions do not override primary structural evidence.; Original native ontology API JSON; timing basis: HTTP retrieval completion |
| source-8 | source:pmc:bushell2013-capsule-gr2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bbd/3791409/b9c4cab84484/gr2.jpg | supports | This exact figure visually inspected with its legend and Methods: Bushell2/3 binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4 retention and comparison. No raw-data reanalysis or visual review of unlisted figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-9 | source:pmc:bushell2013-capsule-gr3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bbd/3791409/6fcd8cc068fe/gr3.jpg | supports | This exact figure visually inspected with its legend and Methods: Bushell2/3 binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4 retention and comparison. No raw-data reanalysis or visual review of unlisted figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-10 | source:pmc:rahn2003-capsule-jb1930490004-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0710/193962/0617580679b6/jb1930490004.jpg | supports | This exact figure visually inspected with its legend and Methods: Bushell2/3 binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4 retention and comparison. No raw-data reanalysis or visual review of unlisted figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-11 | source:pmc:rahn2003-capsule-jb1930490005-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0710/193962/71bb8b7e07f4/jb1930490005.jpg | supports | This exact figure visually inspected with its legend and Methods: Bushell2/3 binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4 retention and comparison. No raw-data reanalysis or visual review of unlisted figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-12 | source:uniprot:Wzi-reviewed-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3Awzi+AND+reviewed%3Atrue&amp;format=json&amp;size=25 | context_only | Relevant native identity, status, versions, source strain, experimental structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285; Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance route. Searches are bounded identity checks, not evidence of universal source absence; non-Wzi results were inspected only as excluded identity context.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-13 | source:uniprot:Wzi-family-reviewed-json; https://rest.uniprot.org/uniprotkb/search?query=%28protein_name%3AWzi+OR+xref%3Ainterpro-IPR026950%29+AND+reviewed%3Atrue&amp;format=json&amp;size=25 | context_only | Relevant native identity, status, versions, source strain, experimental structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285; Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance route. Searches are bounded identity checks, not evidence of universal source absence; non-Wzi results were inspected only as excluded identity context.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-14 | source:uniprot:Wzi-BAF47011-json; https://rest.uniprot.org/uniprotkb/search?query=xref%3Aembl-BAF47011&amp;format=json&amp;size=25 | context_only | Relevant native identity, status, versions, source strain, experimental structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285; Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance route. Searches are bounded identity checks, not evidence of universal source absence; non-Wzi results were inspected only as excluded identity context.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-15 | source:uniprot:Wzi-B44-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A562+AND+strain%3AB44&amp;format=json&amp;size=25 | context_only | Relevant native identity, status, versions, source strain, experimental structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285; Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance route. Searches are bounded identity checks, not evidence of universal source absence; non-Wzi results were inspected only as excluded identity context.; Original native UniProt API JSON; timing basis: HTTP retrieval completion |
| source-16 | source:pmc:singh2022-capsule-spectrum-01517-21-f003-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe03/9431683/b1e5681bdb59/spectrum.01517-21-f003.jpg | supports | This exact figure visually inspected with its legend and Methods: Bushell2/3 binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4 retention and comparison. No raw-data reanalysis or visual review of unlisted figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-17 | source:pmc:singh2022-capsule-spectrum-01517-21-f004-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe03/9431683/5b8b62ff4f91/spectrum.01517-21-f004.jpg | supports | This exact figure visually inspected with its legend and Methods: Bushell2/3 binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4 retention and comparison. No raw-data reanalysis or visual review of unlisted figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion |
| source-18 | doi:10.1128/spectrum.01517-21; https://pmc.ncbi.nlm.nih.gov/articles/PMC9431683/ | supports | All main scientific text, Table1 and captions1–5 inspected for the B5055 O1:K2 retention comparison. The weaker Wzi phenotype bounds generalization. O-antigen interaction forces and direct capsule ligation remain unresolved. Supplements and raw data not inspected; host-outcome claims excluded.; Original PMC publisher-article HTML; timing basis: HTTP retrieval completion |
| source-19 | doi:10.1093/nar/gkae1010; https://pmc.ncbi.nlm.nih.gov/articles/PMC11701636/ | context_only | Only publication identity and the specific reference-proteome retention-policy paragraph inspected. The explicit functional-information/structure exception motivates the separately tested provenance route; this is not capsule-mechanism evidence or a whole-paper review.; Original PMC publisher-article HTML; timing basis: HTTP retrieval completion |
| source-20 | source:quickgo:GO-0009279-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0009279 | context_only | Reused inspected active outer-membrane identity with original acquisition time. Compartment identity does not independently establish Wzi localization.; Original native ontology API JSON; timing basis: HTTP retrieval completion |

## Limits And Additional Notes

- Curator self-review only. This is a representative mechanism, not all capsule classes, upstream biogenesis, host outcomes or whole-corpus completion.
- Nucleation, precise contacts, stoichiometry, covalent anchoring and continuing Wzi necessity remain unresolved. Strain and expression conditions limit transfer.
- Six selected figures and four main scientific texts/captions were inspected. No independent raw-data, supplement or unlisted-figure analysis. The additional UniProt paper was inspected only for identity and one policy paragraph.
- Twenty originals have verified hashes and receipts: two shared through Drive, eighteen durable imports with publication pending. Initial failed ChEBI provenance attempts remain preserved and are not counted as imports.
- The unchanged record-level Whitfield evidence lacks a snippet and remains a visible warning outside this mechanism review. Other unchanged record fields were preserved, not independently re-adjudicated.
- No paid research, author contact or access-control bypass. Passing validation does not establish scientific coverage of other records.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T185941Z-capsule-causal-provenance
kind: record
repository: culturebotai/TraitMech
title: Capsule binding and cell-surface organization
started_at: '2026-12-10T18:41:51Z'
finished_at: '2026-12-10T18:59:41Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author performed this review; it is not independent review
    or human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
source:
  git_revision: 264bf4ba0de63f713eec969c8c5c8b9c9e3fe884
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/traits/morphology/capsule.yaml
    sha256: 9097a712b9dfd4c3eec1b38c943ad6d2669a8847dd6dc1b6c887126013430651
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/infrastructure/protein-structure-evidence/2026-12-10T184455Z-codex-0ab5e3.yaml
    sha256: efe85d760d3844be56bba1a8ab2375c1877bf60187be07d14b09f2beed31da07
    role: context
  - path: history/records/capsule/2026-12-10T184452Z-codex-5341ad.yaml
    sha256: b55ea786cf556ea5e6bebb90f9a0a59ceb228b15894bbc66d76e710bbb098d9e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cbd24f4d8e9a9d1f0840ae483c032f6da31acec6a004d460aca55a59f702e7b6
    role: context
  - path: research/capsule-causal-curation-2026-12-10.md
    sha256: dd98377c99d1874ce78319036407ff09d7dd554524475b34279bb23d590290c0
    role: context
  - path: research/capsule-causal-sources-2026-12-10.json
    sha256: 00c781a5a2c1ac7500f9333e26cf5d60bab6e7a9d36bb0f0b7f186166c989ed7
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_protein_structure_provenance.py
    sha256: 17107687e2668a4ae2ee14ce61b5db128a961b154f74960223ab1652339d852f
    role: context
targets:
- target_id: traitmech:000063
  path: data/traits/morphology/capsule.yaml
  label: capsule
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/capsule.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just audit-uniprot --merge-existing --accession Q8GNN6
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not establish scientific
    coverage.
  target_ids:
  - traitmech:000063
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the exact committed source and regenerated products.
  target_ids:
  - traitmech:000063
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: Eleven new excerpts match inspected originals. Graph, predicate, protein
    and unapplied-grounding checks pass. The sole snippet warning belongs to unchanged
    record evidence[1]; no new snippet finding is suppressed.
  target_ids:
  - traitmech:000063
  command: uv run python .temp/causal-20261210/check_capsule_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/j.str.2013.03.010
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3791409/
  accessed_at: '2026-12-10T18:17:59Z'
  support: supports
  summary: 'Main scientific text, Table1 and captions1–5 inspected for Wzi structure,
    purified-polymer binding and loop-mutant complementation. Supplements and raw
    data not independently analyzed; nucleation remains a model.; Original PMC publisher-article
    HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 1944d2198a0be20c809d38b417dd7e661d0cab299df527b1c46eea4c905a7efc
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.185.19.5882-5890.2003
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC193962/
  accessed_at: '2026-12-10T18:19:19Z'
  support: supports
  summary: 'Main scientific text, tables and captions1–5 inspected for native B44/E69
    localization, loss/rescue, ferritin microscopy and cell-associated versus released
    polymer. Quantitative rescue is incomplete under the reported expression conditions.;
    Original PMC publisher-article HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: 7a7dc6992028629bf0b7ce7c6ee7a3730c5645129fbd27c8b2374d3a07d81b83
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/nature05267
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3315050/
  accessed_at: '2026-12-10T18:18:32Z'
  support: context_only
  summary: 'Main scientific text, Methods and captions1–3 inspected as deferred Wza
    structural context. No graph export-flux or gating claim is based on this paper;
    supplements and raw data not inspected.; Original PMC author-manuscript HTML;
    timing basis: HTTP retrieval completion'
  snapshot_sha256: 0ae4e9d6cf80ceedd236d5400123a2050cb19bafab8d102945b1212865a3581d
- evidence_id: source-4
  kind: database
  reference: source:uniprot:Q8GNN6-json
  locator: https://rest.uniprot.org/uniprotkb/Q8GNN6.json
  accessed_at: '2026-12-10T18:23:19Z'
  support: context_only
  summary: 'Relevant native identity, status, versions, source strain, experimental
    structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285;
    Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance
    route. Searches are bounded identity checks, not evidence of universal source
    absence; non-Wzi results were inspected only as excluded identity context.; Original
    native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: f6f09abc8bac8a7ec3f42c27b74c89aa4358f439940a6ab65f9e746c8b8d1cb1
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR026950-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR026950/
  accessed_at: '2026-12-10T18:23:19Z'
  support: context_only
  summary: 'Identifier, active status where supplied, label and family/chemical/compartment
    semantics inspected. These native records ground identities, not causal experimental
    claims; InterPro descriptive predictions do not override primary structural evidence.;
    Original native ontology API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 2ed50ff0aa22dd8e28100cfdbb1f9ccaa0b4268d4b18bda2fc5c5a9541bac651
- evidence_id: source-6
  kind: database
  reference: source:quickgo:GO-0042603-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0042603
  accessed_at: '2026-12-10T18:23:19Z'
  support: context_only
  summary: 'Identifier, active status where supplied, label and family/chemical/compartment
    semantics inspected. These native records ground identities, not causal experimental
    claims; InterPro descriptive predictions do not override primary structural evidence.;
    Original native ontology API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 730c58e3d490280ff0ac5f1ee560995f23ee6ed3019ddf0eee1a5c6817ced795
- evidence_id: source-7
  kind: database
  reference: source:ols4:CHEBI-3379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_3379
  accessed_at: '2026-12-10T18:23:41Z'
  support: context_only
  summary: 'Identifier, active status where supplied, label and family/chemical/compartment
    semantics inspected. These native records ground identities, not causal experimental
    claims; InterPro descriptive predictions do not override primary structural evidence.;
    Original native ontology API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 2f37315be570d66a2fe1f287f273fe5c7dd1deb57db798105e5d5f2ecd183d91
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:bushell2013-capsule-gr2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bbd/3791409/b9c4cab84484/gr2.jpg
  accessed_at: '2026-12-10T18:23:31Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods: Bushell2/3
    binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4
    retention and comparison. No raw-data reanalysis or visual review of unlisted
    figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 3460449404d9fe52101bd88c62a91a34246f15e013ffdd26dac28f87bd4f530c
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:bushell2013-capsule-gr3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bbd/3791409/6fcd8cc068fe/gr3.jpg
  accessed_at: '2026-12-10T18:23:31Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods: Bushell2/3
    binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4
    retention and comparison. No raw-data reanalysis or visual review of unlisted
    figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: ce4772b92ad3920a290f4f181139f838475d9f2227d933129fc0b434ffecd8cd
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:rahn2003-capsule-jb1930490004-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0710/193962/0617580679b6/jb1930490004.jpg
  accessed_at: '2026-12-10T18:23:50Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods: Bushell2/3
    binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4
    retention and comparison. No raw-data reanalysis or visual review of unlisted
    figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: fe0072388bf765a23557b73d17a8e1820ad0cb10dd079675f938a2b4c822471e
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:rahn2003-capsule-jb1930490005-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0710/193962/71bb8b7e07f4/jb1930490005.jpg
  accessed_at: '2026-12-10T18:23:50Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods: Bushell2/3
    binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4
    retention and comparison. No raw-data reanalysis or visual review of unlisted
    figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 9a4127318acd5870f2bea595d122e08d3f0a03b9c82553cd4249945332a749b2
- evidence_id: source-12
  kind: database
  reference: source:uniprot:Wzi-reviewed-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3Awzi+AND+reviewed%3Atrue&format=json&size=25
  accessed_at: '2026-12-10T18:29:27Z'
  support: context_only
  summary: 'Relevant native identity, status, versions, source strain, experimental
    structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285;
    Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance
    route. Searches are bounded identity checks, not evidence of universal source
    absence; non-Wzi results were inspected only as excluded identity context.; Original
    native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-13
  kind: database
  reference: source:uniprot:Wzi-family-reviewed-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28protein_name%3AWzi+OR+xref%3Ainterpro-IPR026950%29+AND+reviewed%3Atrue&format=json&size=25
  accessed_at: '2026-12-10T18:31:50Z'
  support: context_only
  summary: 'Relevant native identity, status, versions, source strain, experimental
    structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285;
    Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance
    route. Searches are bounded identity checks, not evidence of universal source
    absence; non-Wzi results were inspected only as excluded identity context.; Original
    native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 65f74050b5c585f96a1473ef08528ca0e188ce8222cbbd9422a12cdc9a7d65e3
- evidence_id: source-14
  kind: database
  reference: source:uniprot:Wzi-BAF47011-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=xref%3Aembl-BAF47011&format=json&size=25
  accessed_at: '2026-12-10T18:30:59Z'
  support: context_only
  summary: 'Relevant native identity, status, versions, source strain, experimental
    structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285;
    Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance
    route. Searches are bounded identity checks, not evidence of universal source
    absence; non-Wzi results were inspected only as excluded identity context.; Original
    native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 83fc7542c87728b2785e5b08958631426e800124f2d6b345e4fe589e73678237
- evidence_id: source-15
  kind: database
  reference: source:uniprot:Wzi-B44-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A562+AND+strain%3AB44&format=json&size=25
  accessed_at: '2026-12-10T18:30:59Z'
  support: context_only
  summary: 'Relevant native identity, status, versions, source strain, experimental
    structure/citation and proteome fields inspected. Q8GNN6 matches B44/AAN52285;
    Q48449 is a different Chedid strain reference and A2V7T1 lacks the required provenance
    route. Searches are bounded identity checks, not evidence of universal source
    absence; non-Wzi results were inspected only as excluded identity context.; Original
    native UniProt API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: f398a7cb70529aa001b7c0a8998511ed100f337d656d474ced51774069d1c373
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:singh2022-capsule-spectrum-01517-21-f003-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe03/9431683/b1e5681bdb59/spectrum.01517-21-f003.jpg
  accessed_at: '2026-12-10T18:40:06Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods: Bushell2/3
    binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4
    retention and comparison. No raw-data reanalysis or visual review of unlisted
    figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 928a9da1be8853b0f66d406388ad6193e181d9adc4b4f479611c32454f7da55f
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:singh2022-capsule-spectrum-01517-21-f004-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fe03/9431683/5b8b62ff4f91/spectrum.01517-21-f004.jpg
  accessed_at: '2026-12-10T18:40:06Z'
  support: supports
  summary: 'This exact figure visually inspected with its legend and Methods: Bushell2/3
    binding and mutant phenotype, Rahn4/5 microscopy and polymer partition, or Singh3/4
    retention and comparison. No raw-data reanalysis or visual review of unlisted
    figures.; Original PMC figure JPEG; timing basis: HTTP retrieval completion'
  snapshot_sha256: 369236c35f83f45f1738fcd3eec140205652d8c0f7d16081b40229a4bbdfded2
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.1128/spectrum.01517-21
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9431683/
  accessed_at: '2026-12-10T18:33:14Z'
  support: supports
  summary: 'All main scientific text, Table1 and captions1–5 inspected for the B5055
    O1:K2 retention comparison. The weaker Wzi phenotype bounds generalization. O-antigen
    interaction forces and direct capsule ligation remain unresolved. Supplements
    and raw data not inspected; host-outcome claims excluded.; Original PMC publisher-article
    HTML; timing basis: HTTP retrieval completion'
  snapshot_sha256: d1b0b9e8f255bcfa2182037d9d75ee0099b0b49bbaee0229fcd7edf3791c827b
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1093/nar/gkae1010
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11701636/
  accessed_at: '2026-12-10T18:34:39Z'
  support: context_only
  summary: 'Only publication identity and the specific reference-proteome retention-policy
    paragraph inspected. The explicit functional-information/structure exception motivates
    the separately tested provenance route; this is not capsule-mechanism evidence
    or a whole-paper review.; Original PMC publisher-article HTML; timing basis: HTTP
    retrieval completion'
  snapshot_sha256: 3dc1bf6111e574ef55aefd8e4b47203a10db8aa5c083b35fdbc68148bb51206b
- evidence_id: source-20
  kind: database
  reference: source:quickgo:GO-0009279-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0009279
  accessed_at: '2026-12-10T18:07:06Z'
  support: context_only
  summary: 'Reused inspected active outer-membrane identity with original acquisition
    time. Compartment identity does not independently establish Wzi localization.;
    Original native ontology API JSON; timing basis: HTTP retrieval completion'
  snapshot_sha256: 89d5944db9abfd27d0b3ee960a1a96c3bf83cfac5d86c7b491135b3ddcf69d19
assessments:
- assessment_id: binding
  area: graph
  topic: Purified Wzi binding and assembly contribution
  outcome: supported
  summary: In capsule_polysaccharide_protection, edges 0–2 connect capsule_wzi to
    its binding activity, capsular_polysaccharide and capsule_surface_organization.
    SPR uses purified B44 Wzi and the 889/50 K20 polymer matching K30 in this comparison.
    Heterogeneous polymer makes the apparent affinity qualitative. Loop 3/6/7 variants
    lose both binding and cell-pelleting complementation, while loop 8 retains both.
    Low-expression helix variants do not isolate binding chemistry. The contribution
    predicate does not establish nucleation kinetics, continuous anchoring or covalent
    linkage; the input is not claimed to be consumed.
  target_ids:
  - traitmech:000063
  evidence_ids:
  - source-1
  - source-8
  - source-9
- assessment_id: localization-and-organization
  area: graph
  topic: Native localization and perturbation/rescue
  outcome: supported
  summary: Edges 3–5 connect Wzi to surface organization and the outer membrane, and
    organization to capsule_surface_layer. Rahn B44 nonpolar disruption and rescue,
    E69 comparison, fractionation and ferritin microscopy support a contribution to
    coherent cell-associated polymer. Mutants still produce polymer; cell-associated
    and released fractions distinguish organization from synthesis. Quantitative rescue
    is partial under glucose conditions. The output represents organization of pre-existing
    polymer, not synthesis or export. Singh B5055 O1:K2 has a weaker Wzi than WaaL/O-antigen
    phenotype; no universal dominant-anchor claim is made.
  target_ids:
  - traitmech:000063
  evidence_ids:
  - source-2
  - source-18
  - source-10
  - source-11
  - source-16
  - source-17
- assessment_id: physical-layer
  area: graph
  topic: Chemical component, physical layer and trait
  outcome: supported
  summary: Edges 6–7 distinguish the chemical polysaccharide from GO capsule and the
    morphology trait. Cell-associated K30 measurements and coherent surface coverage
    support the component and physical phenotype. The structure-to-trait edge is explicitly
    interpretive. CHEBI:3379 and GO:0042603 are not interchangeable identities. Wzi
    is not an export pore because it has a beta barrel. Host immune evasion, serum
    survival, adhesion strength and desiccation outcomes are not encoded.
  target_ids:
  - traitmech:000063
  evidence_ids:
  - source-2
  - source-1
  - source-7
  - source-6
- assessment_id: exact-sequence
  area: grounding
  topic: B44 sequence identity and experimental structure provenance
  outcome: supported
  summary: Q8GNN6 is unreviewed native entry 79/sequence 1, taxon 562, with B44 source
    comment and AAN52285.1/AF503612 cross-reference. Native evidence at protein level
    and X-ray PDB 2YNK link to the Bushell DOI/PMID. There is no proteome identifier.
    The source B44, TOP10/B834 hosts and 889/50 complementation background are distinct.
    Deposited chain 24–479 and paper ordered terminal L477 are reported separately.
    The entry is a reference sequence, not independent stock sequencing. Reviewed
    Q48449 is Chedid; A2V7T1 is excluded because it lacks the selected provenance
    route. Whole-family IPR026950 is distinct from a superfamily or predicted binding
    description.
  target_ids:
  - traitmech:000063
  evidence_ids:
  - source-1
  - source-4
  - source-13
  - source-14
  - source-5
- assessment_id: remaining-scope
  area: scope
  topic: Independent retention and upstream pathways
  outcome: supported
  summary: The new discussion preserves unresolved Wzi contact chemistry and proposes
    separate evidence-grounded upstream and alternative pathways. Dong Wza structure
    is deferred context, not demonstrated flux or gating. Singh supports additional
    O-antigen-dependent retention without proving direct capsule ligation or entanglement
    forces. Its Figure 4C plotted ratios and narrative growth description disagree,
    so no host-outcome inference is adopted. All four main scientific texts and captions
    were inspected, with six named figure images. Raw data, supplements and unlisted
    figures were not independently analyzed. The UniProt policy paragraph supports
    validation design only.
  target_ids:
  - traitmech:000063
  evidence_ids:
  - source-1
  - source-2
  - source-18
  - source-3
  - source-19
findings: []
actions: []
links:
- research/capsule-causal-curation-2026-12-10.md
- research/capsule-causal-sources-2026-12-10.json
- history/infrastructure/protein-structure-evidence/2026-12-10T184455Z-codex-0ab5e3.yaml
- history/records/capsule/2026-12-10T184452Z-codex-5341ad.yaml
summary: A representative Wzi mechanism separates direct binding, polymer organization,
  physical capsule and the morphology trait, with strain-dependent limits.
scope:
  description: All seven nodes and eight edges in capsule_polysaccharide_protection,
    the exact Wzi reference and the new assembly-scope discussion.
  selection: The previous microbial capsule graph combined disconnected synthesis/export
    and protection claims.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000063
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other records and unchanged definition, hierarchy, canonical example and
      legacy record evidence
    reason: Outside the graph-focused scientific assessment.
limitations:
- Curator self-review only. This is a representative mechanism, not all capsule classes,
  upstream biogenesis, host outcomes or whole-corpus completion.
- Nucleation, precise contacts, stoichiometry, covalent anchoring and continuing Wzi
  necessity remain unresolved. Strain and expression conditions limit transfer.
- Six selected figures and four main scientific texts/captions were inspected. No
  independent raw-data, supplement or unlisted-figure analysis. The additional UniProt
  paper was inspected only for identity and one policy paragraph.
- 'Twenty originals have verified hashes and receipts: two shared through Drive, eighteen
  durable imports with publication pending. Initial failed ChEBI provenance attempts
  remain preserved and are not counted as imports.'
- The unchanged record-level Whitfield evidence lacks a snippet and remains a visible
  warning outside this mechanism review. Other unchanged record fields were preserved,
  not independently re-adjudicated.
- No paid research, author contact or access-control bypass. Passing validation does
  not establish scientific coverage of other records.
tags:
- microbiology
- capsule
- Wzi
- causal-graphs
```
