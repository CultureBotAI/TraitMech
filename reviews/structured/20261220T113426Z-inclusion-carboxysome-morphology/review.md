# A carboxysome as a protein-bounded intracellular inclusion

- Review: 20261220T113426Z-inclusion-carboxysome-morphology
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T10:35:16Z
- Finished UTC: 2026-12-20T11:34:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The PCC 7942 example links CcmN to the formation of discrete beta-carboxysomes. It distinguishes an organized compartment from a concentration of protein in one region of the cell. Storage granules and gas vesicles retain their separately supported mechanisms.

## Scope And Provenance

Review the inclusion definition, the five canonical examples, the three causal graphs and their supporting protein and literature evidence.

Selection: The open discussion identifies protein-bounded microcompartments as a missing example. The carboxysome study provides a morphological comparison in one cyanobacterium.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ae0260204e160c9d63c695a4c92c20958a25c9cd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000066 | data/traits/morphology/intracellular_inclusion.yaml | maintained | intracellular inclusion |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000066 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000066 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000066 | All 26 excerpts matched the cited texts or the archived UniProt entries. Figures 1 and 5 were checked against the article. |
| candidate | passed | True | traitmech:000066 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000066 | The three graphs and four protein references agreed with the generated products. The two grounded nodes and three predicates of the new graph explain the five additional occurrences. |
| committed-inputs | passed | True | traitmech:000066 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000066 | Eleven of 22 publication excerpts matched indexed abstracts. Eleven were checked against article text. Four additional protein names matched the original registry entries. |
| Live UniProt comparison | passed | True | traitmech:000066 | All four entries matched their accessions, taxa, sequence versions and entry versions. |

## Scientific And Domain Assessments

### What is shared across the examples?

identity: supported. Targets: traitmech:000066.

The record describes a discrete intracellular body. Storage material, gas and an enzyme core are different contents. A protein boundary is appropriate for the carboxysome and gas vesicle examples, with different functions in each.

### How does the microscopy comparison support CcmN?

graph: supported. Targets: traitmech:000066.

The authors distinguish an atypical polar mass from organized carboxysomes. Typical bodies appear again with complementation. This supports a contribution to formation in PCC 7942. The evidence leaves the sufficiency of CcmN unresolved.

### What identifies the organelle in the section?

evidence: supported. Targets: traitmech:000066.

The identification depends on the reference comparison and the authors’ interpretation of the electron micrographs. A bright spot alone cannot establish enclosure, and three profiles in one section cannot give a whole-cell count.

### Which structural features are identified exactly?

grounding: supported. Targets: traitmech:000066.

The carboxysome is the organelle represented by GO:0031470. The parent trait records the presence of an inclusion. The matching PCC 7942 protein accession is sequence evidence for CcmN. A shared fold does not identify a specific whole protein.

### How does the PHB example differ?

graph: supported. Targets: traitmech:000066.

The retained branch gives the polymerization reaction and the physical storage body separate support. The presence of polymer alone cannot establish the organization of a granule.

### What does shell reinforcement establish?

graph: supported. Targets: traitmech:000066.

The retained gas vesicle branch describes mechanical stability in the cyanobacterial comparison. The haloarchaeal example identifies a different species and host. It cannot validate a taxon-specific mechanical effect in the cyanobacterium.

### Which organisms anchor the examples?

scope: supported. Targets: traitmech:000066.

The H16, cyanobacterial vesicle and PCC 7942 examples link the three graphs to their respective taxa. The haloarchaeal protein source and the MSR-1 magnetosome illustrate the breadth of the parent trait. They do not extend the CcmN claim.

### How was evidence reused?

provenance: supported. Targets: traitmech:000066.

The earlier inclusion study files and five files from the carboxysome assessment were compared with their archived hashes. Four further publication files cover the two definition citations and the two earlier taxonomic examples. The two new figure readings refer to one paper.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| huber | DOI:10.1016/j.cell.2023.01.041; https://pmc.ncbi.nlm.nih.gov/articles/PMC9994262/ — Archived gas vesicle study, passages on shell structure and collapse | supports | The reinforcement comparison concerns the cyanobacterial vesicles in the earlier review. It does not establish the same effect in every organism. |
| bresan17 | DOI:10.1128/AEM.00505-17; https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/ — Archived H16 study, passages on PHB granules | supports | The granule observations support the physical body in the storage branch. |
| pfeiffer | DOI:10.1128/AEM.02935-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/ — Archived PHB polymerization study, passages cited in the first graph | supports | The enzymatic evidence links PhaC to incorporation of substrate into polymer. The morphology of the granule requires a separate observation. |
| gvpc | source:uniprot:P09413-json; https://rest.uniprot.org/uniprotkb/P09413.json — UniProtKB P09413 | supports | The C protein reference is distinct from the A protein that forms shell ribs. |
| gvpa | source:uniprot:P10397-json; https://rest.uniprot.org/uniprotkb/P10397.json — UniProtKB P10397 | supports | The reference identifies the structural protein in the gas vesicle example. |
| phac | source:uniprot:P23608-json; https://rest.uniprot.org/uniprotkb/P23608.json — UniProtKB P23608 | supports | The retained polymerization example uses the H16 reference for PhaC. |
| kinney | DOI:10.1074/jbc.m112.355305; https://pmc.ncbi.nlm.nih.gov/articles/PMC3366800/ — Introduction, Results on carboxysome formation, Figures 1 and 5 | supports | The comparison links CcmN to the appearance of organized bodies in PCC 7942. The paper explicitly names the protein accession. |
| kinf1 | source:pmc:kinney2012-zbc0231209130001-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7604a4b8895e/zbc0231209130001.jpg — Figure 1A, inset and main panel, and Figure 1B | supports | The caption identifies three carboxysomes in the inset. The much larger polar mass in the main panel is a separate observation. The authors recognize typical bodies again in panel B. |
| kinf5 | source:pmc:kinney2012-zbc0231209130005-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7968c2f5ad50/zbc0231209130005.jpg — Figure 5A–D | supports | Sections and fluorescence images show different aspects of the cellular distribution. The appearance of fluorescent spots does not establish complete enclosure. |
| ccmn | source:uniprot:P46204-json; https://rest.uniprot.org/uniprotkb/P46204.json — UniProtKB P46204 | supports | The reference protein and the canonical example use the same PCC 7942 taxon. The tagged protein in the experiment and the deposited native sequence have different evidential roles. |
| ccmipr | source:interpro:IPR011004-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011004/ — InterPro IPR011004 | supports | This broad fold description cannot identify the full CcmN protein specifically. |
| greenpub | DOI:10.1038/s41579-020-0413-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=32710089&amp;retmode=xml — PubMed abstract, PMID 32710089 | supports | The review distinguishes different boundaries and names the carboxysome as an example of a protein-coated organelle. |
| kerfeldpub | DOI:10.1038/nrmicro.2018.10; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29503457&amp;retmode=xml — PubMed abstract, PMID 29503457 | supports | The authors describe the enzyme core and protein shell that define the microcompartment in this example. |
| ironreview | DOI:10.1111/mmi.15330; https://pmc-oa-opendata.s3.amazonaws.com/PMC11659020.1/PMC11659020.1.xml — Author manuscript, account of the MSR-1 magnetosome | supports | The review describes the membrane and the chain of magnetite crystals in MSR-1. It supports the earlier mineral inclusion example. |
| halopaper | DOI:10.3389/fmicb.2022.971917; https://pmc-oa-opendata.s3.amazonaws.com/PMC9372576.1/PMC9372576.1.xml — Title and introduction, source organism and experimental host | supports | The proteins are attributed to Halobacterium salinarum. The authors identify Haloferax volcanii as the host for the interaction study. |
| earlier | reviews/structured/20261210T175135Z-intracellular-inclusion-causal-graphs/review.yaml; The PHB and gas vesicle graphs | supports | The earlier review documents the storage and gas vesicle examples and identifies the limits of the original figure assessments. |

## Limits And Additional Notes

- A fluorescent spot does not establish enclosure. The electron micrographs are sections and do not give whole-cell counts or direct measurements of assembly time.
- The evidence for CcmN applies to beta-carboxysomes in the observed cyanobacterium. The three examples do not define a universal inclusion mechanism.
- The Greening and Kerfeld reviews were checked in indexed abstracts. For the earlier taxonomic examples, I read the relevant passages of the two archived articles. I did not reassess their full experimental results.
- The earlier PHB and gas vesicle assessments record the original figure readings. This visual review covers Kinney Figures 1 and 5.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T113426Z-inclusion-carboxysome-morphology
kind: record
repository: culturebotai/TraitMech
title: A carboxysome as a protein-bounded intracellular inclusion
started_at: '2026-12-20T10:35:16Z'
finished_at: '2026-12-20T11:34:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the earlier evidence with the archived
    publications, checked the two microscopy figures, and reviewed the four protein
    references.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The PCC 7942 example links CcmN to the formation of discrete beta-carboxysomes.
  It distinguishes an organized compartment from a concentration of protein in one
  region of the cell. Storage granules and gas vesicles retain their separately supported
  mechanisms.
source:
  git_revision: ae0260204e160c9d63c695a4c92c20958a25c9cd
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 1af2441e23e2a50a7c66a4ab0887b91fbd9129816c0b87c6c521f47070d66d7d
    role: context
  - path: app/dashboard/priority.json
    sha256: c4de486d955061a463a823187726ac4bd9bbeb8f0e579b0ccb6eaa9e3fd7133e
    role: context
  - path: app/discussions/data.js
    sha256: c75cf9b306bac07b1488a3a273b1146893ea208aa9aff1fea424c360f86849e9
    role: context
  - path: data/traits/morphology/intracellular_inclusion.yaml
    sha256: befc935528f6c198c84da2456ba04024fee0f85fe0204259a11c97a79c49fa00
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/intracellular_inclusion/2026-12-20T103556Z-codex-248b09.yaml
    sha256: 1787357850a077e73a13b654c604ad6dac6aae2f0e0c283fc428d41d9e697671
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: afd984ad44b11ed778aa30656fa3e22607b36c91f5c2e8e5b4c4c2462bb9a73b
    role: context
  - path: pages/category/morphology.html
    sha256: d84c3d3bb2525867e4f11a41046ad35e0c9edac0a8822de68578400f7f8252b0
    role: context
  - path: pages/data/traits.json
    sha256: a6339349d347a7e8cd9276dd98e6937296f5c6bcddf4ec3c5cb57a6ac65f0693
    role: context
  - path: pages/traits/morphology/intracellular_inclusion.html
    sha256: 578a4f0858943ef445a4ab9ade892aa29ccea2748294b1301e1637ddc66403d1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bfa55b8548baa6183bd09afe46edbaffc4c90a79f0cd15d81cb936d79f08ca76
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: be6bd7c28a952550291d3dc9f233a017d32a9bd0a5515028271ab76ea60b9ad1
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b9476ce8252e966820c5d48cc80d4d73a69a5cb1f13d6b071eb6941ba665fa99
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c553d215239936e1a1b45d5271a52d4fcdb1b92e5f8cca097975fdb5caed786c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: d15ae8d007ac2b1d9bfcbc0314714ea58ad9bbe4f37cf12195a3a8d95061c856
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: de76f13d701048c8976de2f80f5e0b6902b4d2543929a89f2fd735f89eeefe52
    role: context
  - path: research/carboxysome-causal-sources-2026-12-10.json
    sha256: 3ca2507acde5fde66253b9b4f0764695f1ade74ad9e1617ce6bb287678da1fe2
    role: context
  - path: research/intracellular_inclusion-causal-curation-2026-12-10.md
    sha256: a1198041988ed3a50869062204c76834b927cf19ef0ce6c4661bfd93725ad5e8
    role: context
  - path: research/intracellular_inclusion-causal-research-2026-12-20.md
    sha256: 6410b6515b4b0f7e23fa2ca85fdae53baac29b999790129680cdbf85ff0bd3e5
    role: context
  - path: research/intracellular_inclusion-causal-sources-2026-12-10.json
    sha256: 58ec5b2ffe8320d363fcbe2522507ee9b23ffe9ec9724490f11d4c6e0c3d7795
    role: context
  - path: research/intracellular_inclusion-causal-sources-2026-12-20.json
    sha256: de220d8fb7f9942ced675904138256ab5ecb6fa33eda8d331f917fbf553685fc
    role: context
  - path: reviews/structured/20261210T175135Z-intracellular-inclusion-causal-graphs/review.yaml
    sha256: 92220a8563a2b9cda06fc78d86823dbc1bbbfc054906ebcb35317667ef765ada
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/intracellular_inclusion.yaml
  target_id: traitmech:000066
  label: intracellular inclusion
  ownership_note: Check the carboxysome as a protein-bounded example of an intracellular
    inclusion alongside the PHB granule and the gas vesicle. Distinguish the morphology
    of organized bodies from localized signal.
scope:
  description: Review the inclusion definition, the five canonical examples, the three
    causal graphs and their supporting protein and literature evidence.
  selection: The open discussion identifies protein-bounded microcompartments as a
    missing example. The carboxysome study provides a morphological comparison in
    one cyanobacterium.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000066
  exclusions:
  - target: A shared pathway for all intracellular inclusions
    reason: The examples have different contents, boundaries and mechanisms of formation.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000066
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000066
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All 26 excerpts matched the cited texts or the archived UniProt entries.
    Figures 1 and 5 were checked against the article.
  target_ids:
  - traitmech:000066
  command: uv run --offline python .temp/causal-20261210/write_inclusionbody_provenance_v258.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000066
  command: uv run --offline python .temp/causal-20261210/check_boundedbody_candidates_v258.py
    boundedbody check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The three graphs and four protein references agreed with the generated
    products. The two grounded nodes and three predicates of the new graph explain
    the five additional occurrences.
  target_ids:
  - traitmech:000066
  command: uv run --offline python .temp/causal-20261210/verify_boundedbody_products_v1.py
    boundedbody v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000066
  command: uv run --offline python .temp/causal-20261210/inspect_boundedbody_final_v1.py
    boundedbody v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Eleven of 22 publication excerpts matched indexed abstracts. Eleven were
    checked against article text. Four additional protein names matched the original
    registry entries.
  target_ids:
  - traitmech:000066
  command: just verify-snippets --record .temp/causal-20261210/inclusionbody-record-draft.yaml
    --out .temp/causal-20261210/inclusionbody-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: All four entries matched their accessions, taxa, sequence versions and
    entry versions.
  target_ids:
  - traitmech:000066
  command: just audit-uniprot --traits-dir .temp/causal-20261210/boundedbody-joint-pilot258-candidates
    --out .temp/causal-20261210/inclusionbody-canary-uniprot.tsv --accession P23608,P10397,P09413,P46204
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: huber
  kind: primary_source
  reference: DOI:10.1016/j.cell.2023.01.041
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9994262/ — Archived gas vesicle
    study, passages on shell structure and collapse
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The reinforcement comparison concerns the cyanobacterial vesicles in the
    earlier review. It does not establish the same effect in every organism.
  snapshot_sha256: 3c5c81f58d0c145d6d3745ebfcc1bf517c0245cab85cdfe91c0c4f351ff515f7
- evidence_id: bresan17
  kind: primary_source
  reference: DOI:10.1128/AEM.00505-17
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5452819/ — Archived H16 study,
    passages on PHB granules
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The granule observations support the physical body in the storage branch.
  snapshot_sha256: b8e05998a23ee4ce85926f546d057df227fb151a91f4999b1dff99e54afe7394
- evidence_id: pfeiffer
  kind: primary_source
  reference: DOI:10.1128/AEM.02935-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3911077/ — Archived PHB polymerization
    study, passages cited in the first graph
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The enzymatic evidence links PhaC to incorporation of substrate into polymer.
    The morphology of the granule requires a separate observation.
  snapshot_sha256: 5a1f91425a3fe805607d72cf5d5889fcf5cd0c087840b0b98b297575e70227c9
- evidence_id: gvpc
  kind: database
  reference: source:uniprot:P09413-json
  locator: https://rest.uniprot.org/uniprotkb/P09413.json — UniProtKB P09413
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The C protein reference is distinct from the A protein that forms shell
    ribs.
  snapshot_sha256: 3b800a33cbd0772af63d84e081ed94bedb66c58daa1eea7d701ef6ca1007351b
- evidence_id: gvpa
  kind: database
  reference: source:uniprot:P10397-json
  locator: https://rest.uniprot.org/uniprotkb/P10397.json — UniProtKB P10397
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The reference identifies the structural protein in the gas vesicle example.
  snapshot_sha256: e6688c3673c5cca47261f1869e6f02830fbc78fece49f5bab7c77659383dc03e
- evidence_id: phac
  kind: database
  reference: source:uniprot:P23608-json
  locator: https://rest.uniprot.org/uniprotkb/P23608.json — UniProtKB P23608
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The retained polymerization example uses the H16 reference for PhaC.
  snapshot_sha256: 024b29a6418e1241d83a17b44db1b3ffff5a14f40369dec613be29756190eaf5
- evidence_id: kinney
  kind: primary_source
  reference: DOI:10.1074/jbc.m112.355305
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3366800/ — Introduction, Results
    on carboxysome formation, Figures 1 and 5
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The comparison links CcmN to the appearance of organized bodies in PCC
    7942. The paper explicitly names the protein accession.
  snapshot_sha256: a57e21052454c0d429e9ce2f1774eb0f2cea952d284587f40483e00e4df3b0b6
- evidence_id: kinf1
  kind: primary_source
  reference: source:pmc:kinney2012-zbc0231209130001-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7604a4b8895e/zbc0231209130001.jpg
    — Figure 1A, inset and main panel, and Figure 1B
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The caption identifies three carboxysomes in the inset. The much larger
    polar mass in the main panel is a separate observation. The authors recognize
    typical bodies again in panel B.
  snapshot_sha256: a124772be251dea8d12ad3794cb6bb07fe3ea2d7007cf81b26514c8662be4409
- evidence_id: kinf5
  kind: primary_source
  reference: source:pmc:kinney2012-zbc0231209130005-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3d03/3366800/7968c2f5ad50/zbc0231209130005.jpg
    — Figure 5A–D
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: Sections and fluorescence images show different aspects of the cellular
    distribution. The appearance of fluorescent spots does not establish complete
    enclosure.
  snapshot_sha256: 4eb362098a5706e38c8890ae535c78346cb5f426956f43a9be9f42aab6c8ece5
- evidence_id: ccmn
  kind: database
  reference: source:uniprot:P46204-json
  locator: https://rest.uniprot.org/uniprotkb/P46204.json — UniProtKB P46204
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The reference protein and the canonical example use the same PCC 7942 taxon.
    The tagged protein in the experiment and the deposited native sequence have different
    evidential roles.
  snapshot_sha256: d394cf59494a44497eca01276dad5c9a557e938fffbbf7e64f5aa034187d919c
- evidence_id: ccmipr
  kind: database
  reference: source:interpro:IPR011004-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011004/ — InterPro
    IPR011004
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: This broad fold description cannot identify the full CcmN protein specifically.
  snapshot_sha256: 8bf0bf663f9130201af0af12f521d0087ff09a9c891885a53e3f43e94eb5af55
- evidence_id: greenpub
  kind: database
  reference: DOI:10.1038/s41579-020-0413-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32710089&retmode=xml
    — PubMed abstract, PMID 32710089
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The review distinguishes different boundaries and names the carboxysome
    as an example of a protein-coated organelle.
  snapshot_sha256: 63911ae3c31a5acfc2fd657bc09b3736e4f1efa119ac820667fda1574c1af847
- evidence_id: kerfeldpub
  kind: database
  reference: DOI:10.1038/nrmicro.2018.10
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29503457&retmode=xml
    — PubMed abstract, PMID 29503457
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The authors describe the enzyme core and protein shell that define the
    microcompartment in this example.
  snapshot_sha256: 81841f4944658b60678847770d3f2b2c0d9d9cb915e349e55c3f9f3b6f2dd173
- evidence_id: ironreview
  kind: authority
  reference: DOI:10.1111/mmi.15330
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11659020.1/PMC11659020.1.xml
    — Author manuscript, account of the MSR-1 magnetosome
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The review describes the membrane and the chain of magnetite crystals in
    MSR-1. It supports the earlier mineral inclusion example.
  snapshot_sha256: cf4e77c87d2c47c2437c5219b21b55e7a325268d5f23824a67a7ed6d1b0d79f4
- evidence_id: halopaper
  kind: primary_source
  reference: DOI:10.3389/fmicb.2022.971917
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9372576.1/PMC9372576.1.xml
    — Title and introduction, source organism and experimental host
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The proteins are attributed to Halobacterium salinarum. The authors identify
    Haloferax volcanii as the host for the interaction study.
  snapshot_sha256: 1dd2996eb8e10e04224ee17950931cdf3b3d61d9f35bec5d92b27264dd8366b4
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261210T175135Z-intracellular-inclusion-causal-graphs/review.yaml
  locator: The PHB and gas vesicle graphs
  accessed_at: '2026-12-20T10:35:16Z'
  support: supports
  summary: The earlier review documents the storage and gas vesicle examples and identifies
    the limits of the original figure assessments.
  snapshot_sha256: 92220a8563a2b9cda06fc78d86823dbc1bbbfc054906ebcb35317667ef765ada
assessments:
- assessment_id: identity
  area: identity
  topic: What is shared across the examples?
  outcome: supported
  summary: The record describes a discrete intracellular body. Storage material, gas
    and an enzyme core are different contents. A protein boundary is appropriate for
    the carboxysome and gas vesicle examples, with different functions in each.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - greenpub
  - kerfeldpub
  - bresan17
  - huber
- assessment_id: formation
  area: graph
  topic: How does the microscopy comparison support CcmN?
  outcome: supported
  summary: The authors distinguish an atypical polar mass from organized carboxysomes.
    Typical bodies appear again with complementation. This supports a contribution
    to formation in PCC 7942. The evidence leaves the sufficiency of CcmN unresolved.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - kinney
  - kinf1
  - kinf5
- assessment_id: body
  area: evidence
  topic: What identifies the organelle in the section?
  outcome: supported
  summary: The identification depends on the reference comparison and the authors’
    interpretation of the electron micrographs. A bright spot alone cannot establish
    enclosure, and three profiles in one section cannot give a whole-cell count.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - kinf1
  - kinf5
  - greenpub
- assessment_id: identityccmn
  area: grounding
  topic: Which structural features are identified exactly?
  outcome: supported
  summary: The carboxysome is the organelle represented by GO:0031470. The parent
    trait records the presence of an inclusion. The matching PCC 7942 protein accession
    is sequence evidence for CcmN. A shared fold does not identify a specific whole
    protein.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - ccmn
  - ccmipr
  - kinney
- assessment_id: storage
  area: graph
  topic: How does the PHB example differ?
  outcome: supported
  summary: The retained branch gives the polymerization reaction and the physical
    storage body separate support. The presence of polymer alone cannot establish
    the organization of a granule.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - phac
  - pfeiffer
  - bresan17
  - earlier
- assessment_id: vesicle
  area: graph
  topic: What does shell reinforcement establish?
  outcome: supported
  summary: The retained gas vesicle branch describes mechanical stability in the cyanobacterial
    comparison. The haloarchaeal example identifies a different species and host.
    It cannot validate a taxon-specific mechanical effect in the cyanobacterium.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - huber
  - gvpa
  - gvpc
  - halopaper
  - earlier
- assessment_id: examples
  area: scope
  topic: Which organisms anchor the examples?
  outcome: supported
  summary: The H16, cyanobacterial vesicle and PCC 7942 examples link the three graphs
    to their respective taxa. The haloarchaeal protein source and the MSR-1 magnetosome
    illustrate the breadth of the parent trait. They do not extend the CcmN claim.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - bresan17
  - huber
  - kinney
  - ironreview
  - halopaper
- assessment_id: sourcefiles
  area: provenance
  topic: How was evidence reused?
  outcome: supported
  summary: The earlier inclusion study files and five files from the carboxysome assessment
    were compared with their archived hashes. Four further publication files cover
    the two definition citations and the two earlier taxonomic examples. The two new
    figure readings refer to one paper.
  target_ids:
  - traitmech:000066
  evidence_ids:
  - earlier
  - kinney
  - kinf1
  - kinf5
  - greenpub
  - kerfeldpub
  - ironreview
  - halopaper
findings: []
actions: []
links:
- research/intracellular_inclusion-causal-sources-2026-12-20.json
- research/intracellular_inclusion-causal-research-2026-12-20.md
- history/records/intracellular_inclusion/2026-12-20T103556Z-codex-248b09.yaml
- research/intracellular_inclusion-causal-sources-2026-12-10.json
- research/carboxysome-causal-sources-2026-12-10.json
- reviews/structured/20261210T175135Z-intracellular-inclusion-causal-graphs/review.yaml
limitations:
- A fluorescent spot does not establish enclosure. The electron micrographs are sections
  and do not give whole-cell counts or direct measurements of assembly time.
- The evidence for CcmN applies to beta-carboxysomes in the observed cyanobacterium.
  The three examples do not define a universal inclusion mechanism.
- The Greening and Kerfeld reviews were checked in indexed abstracts. For the earlier
  taxonomic examples, I read the relevant passages of the two archived articles. I
  did not reassess their full experimental results.
- The earlier PHB and gas vesicle assessments record the original figure readings.
  This visual review covers Kinney Figures 1 and 5.
tags:
- microbiology
- inclusions
- carboxysome
```
