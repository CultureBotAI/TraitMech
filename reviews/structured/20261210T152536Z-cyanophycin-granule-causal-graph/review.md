# Cyanophycin synthesis, granules and conditional nitrogen storage review

- Review: 20261210T152536Z-cyanophycin-granule-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T14:37:44Z
- Finished UTC: 2026-12-10T15:25:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative graph separates purified-enzyme elongation, a conditional primer-generating subtype, native granule accumulation and condition-dependent nitrogen storage.

## Scope And Provenance

All eleven nodes and twelve edges of cyanophycin_synthesis_and_storage, native protein example, added canonical context, new record evidence and discussion. Existing definition, hierarchy, mapping status and historical evidence remain unchanged.

Selection: A microbiological inclusion record selected after inspecting its existing graph and source claims. Purified-enzyme, heterologous and native-cell experiments are assessed separately.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e66fc35e2f8ea0d5ff27ae802184d0080222f6a5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000673 | data/traits/morphology/cyanophycin_granule.yaml | maintained | cyanophycin granule |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000673 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| Original excerpts and isolated graph checks | passed | True | traitmech:000673 | All fifteen new graph/protein/record excerpts match original article text or native API fields. Isolated graph, predicate, snippet, protein and unapplied-grounding checks pass. The native protein and canonical taxon examples belong to separately identified experimental systems. |
| Full repository QC | passed | True | traitmech:000673 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Purified synthesis and product identity

graph: supported. Targets: traitmech:000673.

cyanophycin_synthesis_and_storage links cyanophycin_synthetase_cpha to cyanophycin_synthesis and cyanophycin_macromolecule. PCC6308 enzyme expressed in TOP10 supports radiometric incorporation and separately measured ADP production. Substrate, ATP, magnesium and primer omissions reduce activity with residual signal rather than absolute inactivity. Apparent mass is not fixed oligomeric state, measured ATP cost is not forced to integer stoichiometry, and modified product incorporation does not establish native granule composition.

### Conditional N-domain endo-cleavage

graph: supported. Targets: traitmech:000673.

cyanophycin_primer_generating_cpha1 enables cyanophycin_primer_release; the macromolecule supplies substrate and release yields cyanophycin_oligomer_primers. SuCphA1 active-site perturbation, chimeras and in-trans assays support the represented subtype. Isolated N-domain expression needed solubilizing mutations. Defined-substrate mass spectra identify short products, while purified-polymer cleavage is slow. Structural metal assignment is tentative and the E82Q complex is not a catalytic trajectory. De novo seed synthesis, cis chain wrapping and granule protection remain models rather than graph facts.

### Primer effect and protein-family boundaries

graph: supported. Targets: traitmech:000673.

The cyanophycin_oligomer_primers promotes cyanophycin_synthesis edge preserves separate lag-time and rate effects. Assayed short substrates do not establish a universal minimum primer length. Primer-independent behavior and N-domain hydrolysis cannot be transferred to every CphA1, CphA2 or P56947. Heterologous yield combines soluble and insoluble polymer and uses wet biomass, so it is not a native-granule measurement. Two bounded native queries did not resolve the SuCphA1 accession; this is not proof of absence and does not justify inventing a protein example.

### Granule accumulation and localization limits

graph: supported. Targets: traitmech:000673.

cyanophycin_nitrate_resupply promotes cyanophycin_granule_biogenesis, which confers cyanophycin_granule_trait. In PCC6803, fusion foci precede opaque Sakaguchi-positive inclusions during nitrate resuscitation. The plasmid fusion is in wild type, not a deletion rescue, and population time courses do not resolve individual nucleation or fusion trajectories. The fully segregated cphA deletion is confirmed by PCR, but granule-loss confirmation is reported as data not shown and no complementation is claimed. Magnesium-sensitive lysate fractionation is not purified binding or a universal in-vivo requirement.

### Conditional nitrogen storage and recovery

scope: supported. Targets: traitmech:000673.

The cyanophycin_granule_trait, temporary_nitrogen_storage and cyanophycin_nitrogen_limited_recovery branch represents conditional polymer-pathway physiology. Dark nitrate preloading precedes light with residual nitrate, not nitrogen-free medium. Polymer accumulation and wild-type/deletion recovery support storage without isotope tracing or isolation of granule architecture. The deletion can recover faster under continuous nitrogen-rich light. Pigment, optical-density and colony endpoints remain distinct, and field advantage is not claimed.

### Native reference, taxonomy and chemical scope

grounding: supported. Targets: traitmech:000673.

P56947 is reviewed entry 91/sequence 2, Geminocystis herdmanii PCC6308 taxon 113355, with EMBL AF220099/AAF43647.2 and no reference proteome. IPR011810 identifies the full family; it does not define the separate active N-domain subtype. Current taxonomy 1147 includes UTEX2470 names, while 1148 identifies PCC6803 without a sequenced substrain assignment. ChEBI:65318 identifies the macromolecule separately from bulk polymer and a zwitterionic tautomer. The record does not infer exact intracellular protonation or treat polymer abundance as granule morphology.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/aem.01298-18; https://pmc.ncbi.nlm.nih.gov/articles/PMC6182900/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-2 | doi:10.1128/aem.67.5.2176-2182.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC92852/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-3 | doi:10.1038/s41467-022-31542-7; https://pmc.ncbi.nlm.nih.gov/articles/PMC9262961/ | supports | Original main Methods, Results and Discussion inspected. Native and heterologous organisms, genetic perturbations, physical assays and structural inference are distinguished. Only separately listed original figures were visually inspected.; Original PMC article HTML |
| source-4 | source:pmc:watzer2018-zam0201888070002-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea4c/6182900/e17f8ecc5cf2/zam0201888070002.jpg | supports | Original figure visually inspected with its legend and main-text methods. Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses, lysate fractionation, conditional recovery, mutations, structural interpretation and cleavage assays. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-5 | source:pmc:watzer2018-zam0201888070003-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea4c/6182900/1b59d9c8efd1/zam0201888070003.jpg | supports | Original figure visually inspected with its legend and main-text methods. Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses, lysate fractionation, conditional recovery, mutations, structural interpretation and cleavage assays. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-6 | source:pmc:watzer2018-zam0201888070008-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea4c/6182900/f390b95e4838/zam0201888070008.jpg | supports | Original figure visually inspected with its legend and main-text methods. Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses, lysate fractionation, conditional recovery, mutations, structural interpretation and cleavage assays. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-7 | source:pmc:sharon2022-41467_2022_31542_Fig2_HTML-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/115d/9262961/62f03a5f9d82/41467_2022_31542_Fig2_HTML.jpg | supports | Original figure visually inspected with its legend and main-text methods. Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses, lysate fractionation, conditional recovery, mutations, structural interpretation and cleavage assays. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-8 | source:pmc:sharon2022-41467_2022_31542_Fig3_HTML-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/115d/9262961/7f45b574e7a8/41467_2022_31542_Fig3_HTML.jpg | supports | Original figure visually inspected with its legend and main-text methods. Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses, lysate fractionation, conditional recovery, mutations, structural interpretation and cleavage assays. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-9 | source:pmc:sharon2022-41467_2022_31542_Fig4_HTML-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/115d/9262961/49ac47281321/41467_2022_31542_Fig4_HTML.jpg | supports | Original figure visually inspected with its legend and main-text methods. Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses, lysate fractionation, conditional recovery, mutations, structural interpretation and cleavage assays. No raw data or other supplementary originals were independently reanalyzed.; Original PMC figure JPEG |
| source-10 | source:uniprot:P56947-json; https://rest.uniprot.org/uniprotkb/P56947.json | context_only | Current P56947 native identity, full-family IPR011810 and taxonomy names are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches are bounded negative results, not global absence or a substituted accession. Taxonomy1147 retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced substrain.; Original API JSON |
| source-11 | source:interpro:IPR011810-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011810/ | context_only | Current P56947 native identity, full-family IPR011810 and taxonomy names are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches are bounded negative results, not global absence or a substituted accession. Taxonomy1147 retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced substrain.; Original API JSON |
| source-12 | source:chebi:65318-html; https://www.ebi.ac.uk/chebi/CHEBI:65318 | context_only | Current cyanophycin macromolecule identity and distinction from bulk polymer and zwitterionic tautomer; no exact intracellular protonation assigned.; Original ChEBI entity HTML |
| source-13 | source:uniprot:SuCphA1-RefSeq-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Current P56947 native identity, full-family IPR011810 and taxonomy names are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches are bounded negative results, not global absence or a substituted accession. Taxonomy1147 retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced substrain.; Original API JSON |
| source-14 | source:uniprot:PCC6714-cphA-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Current P56947 native identity, full-family IPR011810 and taxonomy names are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches are bounded negative results, not global absence or a substituted accession. Taxonomy1147 retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced substrain.; Original API JSON |
| source-15 | source:uniprot-taxonomy:1147-json; https://rest.uniprot.org/taxonomy/1147 | context_only | Current P56947 native identity, full-family IPR011810 and taxonomy names are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches are bounded negative results, not global absence or a substituted accession. Taxonomy1147 retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced substrain.; Original API JSON |
| source-16 | source:uniprot-taxonomy:1148-json; https://rest.uniprot.org/taxonomy/1148 | context_only | Current P56947 native identity, full-family IPR011810 and taxonomy names are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches are bounded negative results, not global absence or a substituted accession. Taxonomy1147 retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced substrain.; Original API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- A representative mechanism is supported; universal primer independence, native N-domain activity across the family, complete granule assembly and a specific catabolic enzyme branch are not established.
- Original main Methods, Results and Discussion were inspected, including Aboulmagd Tables 1–4, Watzer Tables 2–3 and Sharon Table 1. Six selected original figure images were inspected. Other supplements, raw data, maps and stocks were not independently analyzed.
- Native protein references and canonical organisms belong to distinct documented experiments. The old ATCC51142 evidence remains historical context rather than evidence for the added N-domain branch.
- All sixteen original objects are durable local library imports with Drive publication pending. Empty catalog lookups and opaque get failures do not prove global absence. A failed NCBI challenge-page download is excluded from the evidence manifest.
- The first isolated canary flagged reused short excerpts; distinct exact source excerpts resolved the warnings. All fifteen new excerpts and the final isolated checks pass.
- No paid call, author contact or access-control bypass was used. Original source rights are preserved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T152536Z-cyanophycin-granule-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Cyanophycin synthesis, granules and conditional nitrogen storage review
started_at: '2026-12-10T14:37:44Z'
finished_at: '2026-12-10T15:25:36Z'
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
summary: The representative graph separates purified-enzyme elongation, a conditional
  primer-generating subtype, native granule accumulation and condition-dependent nitrogen
  storage.
source:
  git_revision: e66fc35e2f8ea0d5ff27ae802184d0080222f6a5
  state: git_commit
  inputs:
  - path: data/traits/morphology/cyanophycin_granule.yaml
    sha256: 5dcf1278cb503c73e098e50480d5c52c0b3278bed6fac50f5afc0daff05900f9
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
  - path: history/records/cyanophycin_granule/2026-12-10T150824Z-codex-a4617f.yaml
    sha256: 9bcefb367904be78ffc9cf1080771aad59a6620e2e5ecf9dc31286cbb1201499
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/cyanophycin_granule-causal-curation-2026-12-10.md
    sha256: 5a2d8213b7a0a085e50c889bbe1b7640fba1b317078d3e55de8c096b375c3440
    role: context
  - path: research/cyanophycin_granule-causal-sources-2026-12-10.json
    sha256: a4b25137dcfcdf99ac08e6fb7123fac34e6767b46b3d1e179eab687de6ed7224
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All eleven nodes and twelve edges of cyanophycin_synthesis_and_storage,
    native protein example, added canonical context, new record evidence and discussion.
    Existing definition, hierarchy, mapping status and historical evidence remain
    unchanged.
  selection: A microbiological inclusion record selected after inspecting its existing
    graph and source claims. Purified-enzyme, heterologous and native-cell experiments
    are assessed separately.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000673
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this one-record scientific observation.
targets:
- target_id: traitmech:000673
  path: data/traits/morphology/cyanophycin_granule.yaml
  label: cyanophycin granule
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/cyanophycin_granule.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
  command: just audit-uniprot --merge-existing --accession P56947
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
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
  - traitmech:000673
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Original excerpts and isolated graph checks
  status: passed
  required: true
  summary: All fifteen new graph/protein/record excerpts match original article text
    or native API fields. Isolated graph, predicate, snippet, protein and unapplied-grounding
    checks pass. The native protein and canonical taxon examples belong to separately
    identified experimental systems.
  target_ids:
  - traitmech:000673
  command: uv run python .temp/causal-20261210/check_cyanophycin_granule_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000673
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/aem.01298-18
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6182900/
  accessed_at: '2026-12-10T14:39:01Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 6d1a37298b6cbc3e281d05ca850e8a7daed59e53346d1cccac7a32ca6ec3d654
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/aem.67.5.2176-2182.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC92852/
  accessed_at: '2026-12-10T14:39:03Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: 7cf7d866685cf34e6a81ae4b2d7d21b99a3fe521b1c14d9bf72362b5ae66a167
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/s41467-022-31542-7
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9262961/
  accessed_at: '2026-12-10T14:39:05Z'
  support: supports
  summary: Original main Methods, Results and Discussion inspected. Native and heterologous
    organisms, genetic perturbations, physical assays and structural inference are
    distinguished. Only separately listed original figures were visually inspected.;
    Original PMC article HTML
  snapshot_sha256: e32ded1303cac1722a5f466dc3781ffe49eb0ffac0288e82263f001058342378
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:watzer2018-zam0201888070002-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea4c/6182900/e17f8ecc5cf2/zam0201888070002.jpg
  accessed_at: '2026-12-10T14:41:20Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses,
    lysate fractionation, conditional recovery, mutations, structural interpretation
    and cleavage assays. No raw data or other supplementary originals were independently
    reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 1b537dca40d8693c6f89b54c53aa2a31fd1e5e8093cbb44062d6b92382564b89
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:watzer2018-zam0201888070003-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea4c/6182900/1b59d9c8efd1/zam0201888070003.jpg
  accessed_at: '2026-12-10T14:41:32Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses,
    lysate fractionation, conditional recovery, mutations, structural interpretation
    and cleavage assays. No raw data or other supplementary originals were independently
    reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 79b2e3add3e2173a297cfbf3d26af56271f94cd8a02cbf2daac180a86d26d6b7
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:watzer2018-zam0201888070008-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ea4c/6182900/f390b95e4838/zam0201888070008.jpg
  accessed_at: '2026-12-10T14:41:43Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses,
    lysate fractionation, conditional recovery, mutations, structural interpretation
    and cleavage assays. No raw data or other supplementary originals were independently
    reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 1d5cf480b1b8423d6f9415059350f8f8586865fa3570460c45fa02580d66d0bc
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:sharon2022-41467_2022_31542_Fig2_HTML-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/115d/9262961/62f03a5f9d82/41467_2022_31542_Fig2_HTML.jpg
  accessed_at: '2026-12-10T14:41:54Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses,
    lysate fractionation, conditional recovery, mutations, structural interpretation
    and cleavage assays. No raw data or other supplementary originals were independently
    reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 5f7fd4cef4fc350d340abf727c9c0ec540c002215bcc59049f993c28e4cb547a
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:sharon2022-41467_2022_31542_Fig3_HTML-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/115d/9262961/7f45b574e7a8/41467_2022_31542_Fig3_HTML.jpg
  accessed_at: '2026-12-10T14:42:05Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses,
    lysate fractionation, conditional recovery, mutations, structural interpretation
    and cleavage assays. No raw data or other supplementary originals were independently
    reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 0090f21712293bfd30b44e5366fb415bb976c0e6b1b92f61746df3b66cf2f22d
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:sharon2022-41467_2022_31542_Fig4_HTML-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/115d/9262961/49ac47281321/41467_2022_31542_Fig4_HTML.jpg
  accessed_at: '2026-12-10T14:42:16Z'
  support: supports
  summary: Original figure visually inspected with its legend and main-text methods.
    Watzer Figures 2/3/8 and Sharon Figures 2/3/4 distinguish population time courses,
    lysate fractionation, conditional recovery, mutations, structural interpretation
    and cleavage assays. No raw data or other supplementary originals were independently
    reanalyzed.; Original PMC figure JPEG
  snapshot_sha256: 7298d5ef0aab42685e32ebc4e13f5d1e80e2f5f3d601b6866dc46de4583b3096
- evidence_id: source-10
  kind: database
  reference: source:uniprot:P56947-json
  locator: https://rest.uniprot.org/uniprotkb/P56947.json
  accessed_at: '2026-12-10T14:42:28Z'
  support: context_only
  summary: Current P56947 native identity, full-family IPR011810 and taxonomy names
    are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches
    are bounded negative results, not global absence or a substituted accession. Taxonomy1147
    retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced
    substrain.; Original API JSON
  snapshot_sha256: 3de9a0745e0c95fdc4603e9758358b3eb06caffa82e95e4c1ccc3e2456ef28c7
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR011810-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011810/
  accessed_at: '2026-12-10T14:42:39Z'
  support: context_only
  summary: Current P56947 native identity, full-family IPR011810 and taxonomy names
    are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches
    are bounded negative results, not global absence or a substituted accession. Taxonomy1147
    retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced
    substrain.; Original API JSON
  snapshot_sha256: b5da07c087f5522facfffc07f9caee53789ad1c22f4602a083046eaa28785f66
- evidence_id: source-12
  kind: database
  reference: source:chebi:65318-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:65318
  accessed_at: '2026-12-10T14:43:44Z'
  support: context_only
  summary: Current cyanophycin macromolecule identity and distinction from bulk polymer
    and zwitterionic tautomer; no exact intracellular protonation assigned.; Original
    ChEBI entity HTML
  snapshot_sha256: 2cb61d9ede482e7308bafc28505051b3d2447e99212bb1d5d7c9073445de8ddc
- evidence_id: source-13
  kind: database
  reference: source:uniprot:SuCphA1-RefSeq-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T14:41:53Z'
  support: context_only
  summary: Current P56947 native identity, full-family IPR011810 and taxonomy names
    are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches
    are bounded negative results, not global absence or a substituted accession. Taxonomy1147
    retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced
    substrain.; Original API JSON
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-14
  kind: database
  reference: source:uniprot:PCC6714-cphA-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T14:44:01Z'
  support: context_only
  summary: Current P56947 native identity, full-family IPR011810 and taxonomy names
    are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches
    are bounded negative results, not global absence or a substituted accession. Taxonomy1147
    retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced
    substrain.; Original API JSON
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-15
  kind: database
  reference: source:uniprot-taxonomy:1147-json
  locator: https://rest.uniprot.org/taxonomy/1147
  accessed_at: '2026-12-10T14:45:21Z'
  support: context_only
  summary: Current P56947 native identity, full-family IPR011810 and taxonomy names
    are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches
    are bounded negative results, not global absence or a substituted accession. Taxonomy1147
    retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced
    substrain.; Original API JSON
  snapshot_sha256: abed9c148031d43686338758faa184014e7114e6b078db107822c29700ff5371
- evidence_id: source-16
  kind: database
  reference: source:uniprot-taxonomy:1148-json
  locator: https://rest.uniprot.org/taxonomy/1148
  accessed_at: '2026-12-10T14:45:32Z'
  support: context_only
  summary: Current P56947 native identity, full-family IPR011810 and taxonomy names
    are independent of experimental function. Empty SuCphA1/RefSeq and PCC6714 searches
    are bounded negative results, not global absence or a substituted accession. Taxonomy1147
    retains UTEX2470 among its names, while1148 identifies PCC6803 without a sequenced
    substrain.; Original API JSON
  snapshot_sha256: 720da49d716594f9a00b7b2df43832eee810668b5a3e79d519a0f4d0b6c7f63a
assessments:
- assessment_id: elongation
  area: graph
  topic: Purified synthesis and product identity
  outcome: supported
  summary: cyanophycin_synthesis_and_storage links cyanophycin_synthetase_cpha to
    cyanophycin_synthesis and cyanophycin_macromolecule. PCC6308 enzyme expressed
    in TOP10 supports radiometric incorporation and separately measured ADP production.
    Substrate, ATP, magnesium and primer omissions reduce activity with residual signal
    rather than absolute inactivity. Apparent mass is not fixed oligomeric state,
    measured ATP cost is not forced to integer stoichiometry, and modified product
    incorporation does not establish native granule composition.
  target_ids:
  - traitmech:000673
  evidence_ids:
  - source-2
  - source-10
- assessment_id: primer-generation
  area: graph
  topic: Conditional N-domain endo-cleavage
  outcome: supported
  summary: cyanophycin_primer_generating_cpha1 enables cyanophycin_primer_release;
    the macromolecule supplies substrate and release yields cyanophycin_oligomer_primers.
    SuCphA1 active-site perturbation, chimeras and in-trans assays support the represented
    subtype. Isolated N-domain expression needed solubilizing mutations. Defined-substrate
    mass spectra identify short products, while purified-polymer cleavage is slow.
    Structural metal assignment is tentative and the E82Q complex is not a catalytic
    trajectory. De novo seed synthesis, cis chain wrapping and granule protection
    remain models rather than graph facts.
  target_ids:
  - traitmech:000673
  evidence_ids:
  - source-3
  - source-7
  - source-8
  - source-9
- assessment_id: primer-effect
  area: graph
  topic: Primer effect and protein-family boundaries
  outcome: supported
  summary: The cyanophycin_oligomer_primers promotes cyanophycin_synthesis edge preserves
    separate lag-time and rate effects. Assayed short substrates do not establish
    a universal minimum primer length. Primer-independent behavior and N-domain hydrolysis
    cannot be transferred to every CphA1, CphA2 or P56947. Heterologous yield combines
    soluble and insoluble polymer and uses wet biomass, so it is not a native-granule
    measurement. Two bounded native queries did not resolve the SuCphA1 accession;
    this is not proof of absence and does not justify inventing a protein example.
  target_ids:
  - traitmech:000673
  evidence_ids:
  - source-3
  - source-13
  - source-14
- assessment_id: granules
  area: graph
  topic: Granule accumulation and localization limits
  outcome: supported
  summary: cyanophycin_nitrate_resupply promotes cyanophycin_granule_biogenesis, which
    confers cyanophycin_granule_trait. In PCC6803, fusion foci precede opaque Sakaguchi-positive
    inclusions during nitrate resuscitation. The plasmid fusion is in wild type, not
    a deletion rescue, and population time courses do not resolve individual nucleation
    or fusion trajectories. The fully segregated cphA deletion is confirmed by PCR,
    but granule-loss confirmation is reported as data not shown and no complementation
    is claimed. Magnesium-sensitive lysate fractionation is not purified binding or
    a universal in-vivo requirement.
  target_ids:
  - traitmech:000673
  evidence_ids:
  - source-1
  - source-4
  - source-5
- assessment_id: storage
  area: scope
  topic: Conditional nitrogen storage and recovery
  outcome: supported
  summary: The cyanophycin_granule_trait, temporary_nitrogen_storage and cyanophycin_nitrogen_limited_recovery
    branch represents conditional polymer-pathway physiology. Dark nitrate preloading
    precedes light with residual nitrate, not nitrogen-free medium. Polymer accumulation
    and wild-type/deletion recovery support storage without isotope tracing or isolation
    of granule architecture. The deletion can recover faster under continuous nitrogen-rich
    light. Pigment, optical-density and colony endpoints remain distinct, and field
    advantage is not claimed.
  target_ids:
  - traitmech:000673
  evidence_ids:
  - source-1
  - source-6
- assessment_id: identities
  area: grounding
  topic: Native reference, taxonomy and chemical scope
  outcome: supported
  summary: P56947 is reviewed entry 91/sequence 2, Geminocystis herdmanii PCC6308
    taxon 113355, with EMBL AF220099/AAF43647.2 and no reference proteome. IPR011810
    identifies the full family; it does not define the separate active N-domain subtype.
    Current taxonomy 1147 includes UTEX2470 names, while 1148 identifies PCC6803 without
    a sequenced substrain assignment. ChEBI:65318 identifies the macromolecule separately
    from bulk polymer and a zwitterionic tautomer. The record does not infer exact
    intracellular protonation or treat polymer abundance as granule morphology.
  target_ids:
  - traitmech:000673
  evidence_ids:
  - source-10
  - source-11
  - source-15
  - source-16
  - source-12
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- A representative mechanism is supported; universal primer independence, native N-domain
  activity across the family, complete granule assembly and a specific catabolic enzyme
  branch are not established.
- Original main Methods, Results and Discussion were inspected, including Aboulmagd
  Tables 1–4, Watzer Tables 2–3 and Sharon Table 1. Six selected original figure images
  were inspected. Other supplements, raw data, maps and stocks were not independently
  analyzed.
- Native protein references and canonical organisms belong to distinct documented
  experiments. The old ATCC51142 evidence remains historical context rather than evidence
  for the added N-domain branch.
- All sixteen original objects are durable local library imports with Drive publication
  pending. Empty catalog lookups and opaque get failures do not prove global absence.
  A failed NCBI challenge-page download is excluded from the evidence manifest.
- The first isolated canary flagged reused short excerpts; distinct exact source excerpts
  resolved the warnings. All fifteen new excerpts and the final isolated checks pass.
- No paid call, author contact or access-control bypass was used. Original source
  rights are preserved.
links:
- research/cyanophycin_granule-causal-curation-2026-12-10.md
- research/cyanophycin_granule-causal-sources-2026-12-10.json
- history/records/cyanophycin_granule/2026-12-10T150824Z-codex-a4617f.yaml
tags:
- microbiology
- cyanophycin
- nitrogen-storage
- causal-graphs
```
