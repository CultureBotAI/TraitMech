# Representative Bacillus pH taxis receptor-contribution review

- Review: 20261210T133026Z-ph-taxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T12:37:01Z
- Finished UTC: 2026-12-10T13:30:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The added graph distinguishes receptor and CheB contributions to lower- and higher-pH migration, with explicit native-expression, assay, donor-protein and species-versus-strain boundaries.

## Scope And Provenance

All eleven nodes and eleven edges, five qualified native protein examples, one family grounding, the added species-level canonical example, updated Bacillus evidence note and new scope discussion. Existing definition, hierarchy, proposed status and Helicobacter abstract evidence remain context.

Selection: Live target inspection followed by original primary-source and identity review for the explicitly represented microbiological branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0fce28e72da868d985a0ae8788d5d7e76eb76306.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000591 | data/traits/physiology/ph_taxis.yaml | maintained | pH taxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000591 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| Primary excerpts and isolated graph checks | passed | True | traitmech:000591 | 16 graph/protein excerpts match preserved primary text; isolated graph, predicate, snippet and protein/taxon checks pass. Identity and assay limitations were assessed separately. |
| Full repository QC | passed | True | traitmech:000591 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Distinct acid- and base-directed receptor contributions

graph: supported. Targets: traitmech:000591.

Original capillary experiments support McpA and TlpA contributions to migration toward lower pH and McpB/TlpB contributions toward higher pH. TlpA deletion alone is nonsignificant; the McpA/TlpA double deletion supports the native contribution. Sole-receptor TlpA needs McpA-promoter overexpression to respond in both directions, so its overexpression-only base response is not encoded as a native branch. The quadruple deletion retains residual pH taxis, excluding a complete or universal receptor-set claim.

### Genetic adaptation contribution without an invented chemical chain

graph: supported. Targets: traitmech:000591.

CheB deletion suppresses both capillary responses. These are bounded genetic contributions, not direct evidence for pH-specific demethylation, CheB phosphorylation or complete separation from basal motility. CheR was not tested for taxis because its baseline tumbling impaired motility. CheC/CheV effects remain outside this selected subgraph.

### Capillary accumulation realizes the selected behavioral branch

scope: supported. Targets: traitmech:000591.

The assay measures CFU accumulation after one hour at 37 degrees C with no-gradient control and three daily biological replicates, distinct from technical triplicates. Lower- and higher-pH gradients modulate their respective migration branches; the two feed an aggregate pH-directed migration process and trait. These operational links do not establish a growth optimum, direct proton binding, single-cell run statistics or a neutral-pH preference across all organisms.

### Polarity perturbations versus modeled protonation

evidence: supported. Targets: traitmech:000591.

Chimeras and reciprocal residue swaps alter response polarity but can impair other ligand responses; identical folding and every confound are not ruled out. I-TASSER/dCache models and the Figure6 protonation/hydrogen-bond cartoon do not measure pKa, direct proton occupancy or CheA phosphorylation. No complete phosphorelay is inferred, and conservation is not a phenotype assay in other taxa. Original supplements were not inspected.

### Species behavioral lineage and strain168 sequence references

grounding: supported. Targets: traitmech:000591.

The behavioral lineage is OI1085 and engineered derivatives, while receptor cassettes were amplified from strain168. The added canonical uses NCBI species1423; the five reviewed reference proteins use strain224308/proteomeUP000001570 and individually verified names, loci, lengths and versions. No exact OI1085 allele equality or unmodified168 phenotype is asserted. The audit correctly reports zero exact canonical/protein taxon matches. Seven query hits included historical CheY/cheB and sporeTlp/tlpA aliases; explicit primary-name/locus selection rejects these rather than treating gene-symbol matches as identity.

### CheB family and named receptor label-only decisions

grounding: supported. Targets: traitmech:000591.

IPR008248 is an inspected whole CheB-type family with member-signature support. IPR000673 is a domain and IPR033479 a shared partial dCache region, not whole named receptors. Four receptor nodes remain reviewed label-only relative to inspected candidates. No exhaustive absence claim is made. The earlier registered domain original was reused after hash verification despite failed catalog retrieval attempts.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.00491-19; https://pmc.ncbi.nlm.nih.gov/articles/PMC6989800/ | supports | Main Results/Discussion/Methods and selected strain rows read; original Figures1/2/4/5/6 inspected separately. Capillary phenotype, native/donor strain distinction, deletion/overexpression and proposed sensing chemistry assessed; original supplements not inspected.; Original PMC article HTML |
| source-2 | source:pmc:tohidifar2020-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/37f35356e378/JB.00491-19-f0001.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-3 | source:pmc:tohidifar2020-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/023b22c7a2db/JB.00491-19-f0002.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-4 | source:pmc:tohidifar2020-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/4697d89693d3/JB.00491-19-f0004.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-5 | source:pmc:tohidifar2020-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/cdec9e03be65/JB.00491-19-f0005.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-6 | source:pmc:tohidifar2020-figure6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/bbe696c7e0f1/JB.00491-19-f0006.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-7 | source:uniprot:P39214-json; https://rest.uniprot.org/uniprotkb/P39214.json | context_only | Native strain168 mcpA reference, locusBSU31240, 661aa, entry153/sequence2, taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental derivative allele.; Original public API or metadata JSON |
| source-8 | source:uniprot:P39215-json; https://rest.uniprot.org/uniprotkb/P39215.json | context_only | Native strain168 mcpB reference, locusBSU31260, 662aa, entry155/sequence2, taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental derivative allele.; Original public API or metadata JSON |
| source-9 | source:uniprot:P39216-json; https://rest.uniprot.org/uniprotkb/P39216.json | context_only | Native strain168 tlpA reference, locusBSU31250, 662aa, entry156/sequence1, taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental derivative allele.; Original public API or metadata JSON |
| source-10 | source:uniprot:P39217-json; https://rest.uniprot.org/uniprotkb/P39217.json | context_only | Native strain168 tlpB reference, locusBSU31230, 662aa, entry158/sequence1, taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental derivative allele.; Original public API or metadata JSON |
| source-11 | source:uniprot:Q05522-json; https://rest.uniprot.org/uniprotkb/Q05522.json | context_only | Native strain168 cheB reference, locusBSU16420, 357aa, entry162/sequence2, taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental derivative allele.; Original public API or metadata JSON |
| source-12 | source:uniprot:ph-taxis-receptors-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Candidate discovery used size100. Seven hits include two historical-alias off-targets: CheY P24072 and spore Tlp Q45060. Recommended names and locus IDs select five intended references; search terms alone do not establish identity.; Original public API or metadata JSON |
| source-13 | source:ncbi-taxonomy:1423-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Official TaxId1423 resolves Bacillus subtilis at species rank. Public POST used db=taxonomy, retmode=xml and tool=traitmech-canonical-example-audit; source is authority identity, not phenotype evidence.; Original public XML source |
| source-14 | source:interpro:IPR033479-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033479/ | context_only | Inspected dCache_1 domain: shared partial extracellular sensing region, not an exact whole McpA/McpB/TlpA/TlpB family.; Original public API or metadata JSON |
| source-15 | source:interpro:IPR008248-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR008248/ | context_only | Inspected whole CheB-type methylesterase/glutaminase family, including type, description and member signatures; not the domain-only IPR000673. Identity grounding only, not primary pH mechanism evidence.; Original public API or metadata JSON |
| source-16 | source:interpro:IPR000673-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000673/ | context_only | Domain entry, not an exact whole-protein or two-protein aggregate identity; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative Bacillus branch, not all pH taxis or a complete receptor-to-motor reaction sequence. Residual responses and native-expression qualifications remain explicit.
- Species-level canonical identity and strain-level donor/reference proteins differ intentionally; exact OI1085 sequences and unmodified168 behavior are unverified.
- The inspected original main article and selected figures do not constitute raw-data reanalysis or inspection of all supplementary material.
- Existing Helicobacter abstract evidence, definition, hierarchy and old open discussions are preserved context; they are not newly certified as molecular mechanisms.
- Original rights and actual library receipts are preserved. Pending Drive publication is not called shared; no paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T133026Z-ph-taxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative Bacillus pH taxis receptor-contribution review
started_at: '2026-12-10T12:37:01Z'
finished_at: '2026-12-10T13:30:26Z'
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
summary: The added graph distinguishes receptor and CheB contributions to lower- and
  higher-pH migration, with explicit native-expression, assay, donor-protein and species-versus-strain
  boundaries.
source:
  git_revision: 0fce28e72da868d985a0ae8788d5d7e76eb76306
  state: git_commit
  inputs:
  - path: data/traits/physiology/ph_taxis.yaml
    sha256: 2cc3f6266a72b9f084295904a8c27299a6a633fedaf460e9ba3db2be564cb932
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
  - path: history/records/ph_taxis/2026-12-10T131109Z-codex-64f58f.yaml
    sha256: a74b78b8093290c18f969a97a5dc0d30f3ec2a659bc4d4bb0d7e1e0de8809d47
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/ph_taxis-causal-curation-2026-12-10.md
    sha256: 890e2bc14afa6318e698058f880d1226fc8612de9b0457f2543317f7fa25a8ba
    role: context
  - path: research/ph_taxis-causal-sources-2026-12-10.json
    sha256: 7c32313b5a584b0d7b7ab6aa50c1a0060df52178477af7d2357e63aaf213bfa1
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All eleven nodes and eleven edges, five qualified native protein examples,
    one family grounding, the added species-level canonical example, updated Bacillus
    evidence note and new scope discussion. Existing definition, hierarchy, proposed
    status and Helicobacter abstract evidence remain context.
  selection: Live target inspection followed by original primary-source and identity
    review for the explicitly represented microbiological branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000591
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000591
  path: data/traits/physiology/ph_taxis.yaml
  label: pH taxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/ph_taxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
  command: just audit-uniprot --merge-existing --accession P39214 --accession P39215
    --accession P39216 --accession P39217 --accession Q05522 --accession P07017 --accession
    P02942
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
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
  - traitmech:000591
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Primary excerpts and isolated graph checks
  status: passed
  required: true
  summary: 16 graph/protein excerpts match preserved primary text; isolated graph,
    predicate, snippet and protein/taxon checks pass. Identity and assay limitations
    were assessed separately.
  target_ids:
  - traitmech:000591
  command: uv run python .temp/causal-20261210/check_ph_taxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000591
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.00491-19
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6989800/
  accessed_at: '2026-12-10T12:38:56.341389Z'
  support: supports
  summary: Main Results/Discussion/Methods and selected strain rows read; original
    Figures1/2/4/5/6 inspected separately. Capillary phenotype, native/donor strain
    distinction, deletion/overexpression and proposed sensing chemistry assessed;
    original supplements not inspected.; Original PMC article HTML
  snapshot_sha256: 864ce2e105fa560f3ffe94aad2c72fc24d71e1cc7d61e0bd77d8d474e122741f
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:tohidifar2020-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/37f35356e378/JB.00491-19-f0001.jpg
  accessed_at: '2026-12-10T12:42:49.205468Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 6af4011daac927a531ff1b30c76d820dec5cb6208fd19760777832ad4ced7c4b
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:tohidifar2020-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/023b22c7a2db/JB.00491-19-f0002.jpg
  accessed_at: '2026-12-10T12:42:49.604686Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: bdbfb00a99e50dd6a579dfe5f31464887f30691dd508e596b5c617410799163c
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:tohidifar2020-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/4697d89693d3/JB.00491-19-f0004.jpg
  accessed_at: '2026-12-10T12:42:50.006613Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 676e51880b579e4997e1c98bd0ce96d72687fda1a380505acd5ec5b1b0162df8
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:tohidifar2020-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/cdec9e03be65/JB.00491-19-f0005.jpg
  accessed_at: '2026-12-10T12:42:50.536150Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 7cc5a39cd54952e65ce4c4a183d0564de4d45eb2ebfc846aa74133ca8b67fa5c
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:tohidifar2020-figure6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e69c/6989800/bbe696c7e0f1/JB.00491-19-f0006.jpg
  accessed_at: '2026-12-10T12:42:50.905965Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 415f8a7a83c98ba09ed2305e8fb40ca490c56216225f615cde02d1ad7d7aeef7
- evidence_id: source-7
  kind: database
  reference: source:uniprot:P39214-json
  locator: https://rest.uniprot.org/uniprotkb/P39214.json
  accessed_at: '2026-12-10T12:46:03.922827Z'
  support: context_only
  summary: Native strain168 mcpA reference, locusBSU31240, 661aa, entry153/sequence2,
    taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental
    derivative allele.; Original public API or metadata JSON
  snapshot_sha256: 27000319dfa7f8cbb7cb07e56ba77c481a7c611dfb05b914d12a611f72195616
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P39215-json
  locator: https://rest.uniprot.org/uniprotkb/P39215.json
  accessed_at: '2026-12-10T12:45:52.319929Z'
  support: context_only
  summary: Native strain168 mcpB reference, locusBSU31260, 662aa, entry155/sequence2,
    taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental
    derivative allele.; Original public API or metadata JSON
  snapshot_sha256: dfc5d0c5130ba23484455faa4812a9e892fc38cd6144bedde6c81dbb306c071d
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P39216-json
  locator: https://rest.uniprot.org/uniprotkb/P39216.json
  accessed_at: '2026-12-10T12:46:50.823747Z'
  support: context_only
  summary: Native strain168 tlpA reference, locusBSU31250, 662aa, entry156/sequence1,
    taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental
    derivative allele.; Original public API or metadata JSON
  snapshot_sha256: a8f49d6519cb7bc908f993d997d71e9da2431581a96456a5f5080209e5b217d3
- evidence_id: source-10
  kind: database
  reference: source:uniprot:P39217-json
  locator: https://rest.uniprot.org/uniprotkb/P39217.json
  accessed_at: '2026-12-10T12:46:39.056794Z'
  support: context_only
  summary: Native strain168 tlpB reference, locusBSU31230, 662aa, entry158/sequence1,
    taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental
    derivative allele.; Original public API or metadata JSON
  snapshot_sha256: 2c4b21041fce17a2c0679cc0089d514e2dea432a13631e35a35b4653d42a7b43
- evidence_id: source-11
  kind: database
  reference: source:uniprot:Q05522-json
  locator: https://rest.uniprot.org/uniprotkb/Q05522.json
  accessed_at: '2026-12-10T12:46:27.032494Z'
  support: context_only
  summary: Native strain168 cheB reference, locusBSU16420, 357aa, entry162/sequence2,
    taxon224308/proteomeUP000001570 verified. Not an asserted exact OI1085 or experimental
    derivative allele.; Original public API or metadata JSON
  snapshot_sha256: 99300430946fe3aa556f5eaef9721d865300d0b89b5bc7dc56ddca0253461342
- evidence_id: source-12
  kind: database
  reference: source:uniprot:ph-taxis-receptors-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T12:45:41.160367Z'
  support: context_only
  summary: 'Candidate discovery used size100. Seven hits include two historical-alias
    off-targets: CheY P24072 and spore Tlp Q45060. Recommended names and locus IDs
    select five intended references; search terms alone do not establish identity.;
    Original public API or metadata JSON'
  snapshot_sha256: 60892530b4ddeee2fff1af9ae2609156550f8cac9c1243503c29c0be348cc90b
- evidence_id: source-13
  kind: database
  reference: source:ncbi-taxonomy:1423-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-10T12:48:10.436367Z'
  support: context_only
  summary: Official TaxId1423 resolves Bacillus subtilis at species rank. Public POST
    used db=taxonomy, retmode=xml and tool=traitmech-canonical-example-audit; source
    is authority identity, not phenotype evidence.; Original public XML source
  snapshot_sha256: 3acf923cb755e3184466b4dba362a904c6ecc91f785e3c8b6a41cf2f9c4e4c4b
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR033479-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033479/
  accessed_at: '2026-12-10T12:50:08.262542Z'
  support: context_only
  summary: 'Inspected dCache_1 domain: shared partial extracellular sensing region,
    not an exact whole McpA/McpB/TlpA/TlpB family.; Original public API or metadata
    JSON'
  snapshot_sha256: 1daf32272c361386426f1e06ab9cd63a2b416655bdcea7a951fe5d083d709de7
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR008248-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR008248/
  accessed_at: '2026-12-10T12:50:19.906444Z'
  support: context_only
  summary: Inspected whole CheB-type methylesterase/glutaminase family, including
    type, description and member signatures; not the domain-only IPR000673. Identity
    grounding only, not primary pH mechanism evidence.; Original public API or metadata
    JSON
  snapshot_sha256: 3a8661ecbdbff5ce10cf57250c15830e40208e03a7da87b6dc0e4f630fc031f1
- evidence_id: source-16
  kind: database
  reference: source:interpro:IPR000673-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000673/
  accessed_at: '2026-12-10T10:37:53.831600Z'
  support: context_only
  summary: Domain entry, not an exact whole-protein or two-protein aggregate identity;
    Original public API JSON
  snapshot_sha256: 79b1eebe3517576c7e582b9705825de9a4cfe46d534284edcc999dc5476028a6
assessments:
- assessment_id: directional-receptors
  area: graph
  topic: Distinct acid- and base-directed receptor contributions
  outcome: supported
  summary: Original capillary experiments support McpA and TlpA contributions to migration
    toward lower pH and McpB/TlpB contributions toward higher pH. TlpA deletion alone
    is nonsignificant; the McpA/TlpA double deletion supports the native contribution.
    Sole-receptor TlpA needs McpA-promoter overexpression to respond in both directions,
    so its overexpression-only base response is not encoded as a native branch. The
    quadruple deletion retains residual pH taxis, excluding a complete or universal
    receptor-set claim.
  target_ids:
  - traitmech:000591
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: cheb-contribution
  area: graph
  topic: Genetic adaptation contribution without an invented chemical chain
  outcome: supported
  summary: CheB deletion suppresses both capillary responses. These are bounded genetic
    contributions, not direct evidence for pH-specific demethylation, CheB phosphorylation
    or complete separation from basal motility. CheR was not tested for taxis because
    its baseline tumbling impaired motility. CheC/CheV effects remain outside this
    selected subgraph.
  target_ids:
  - traitmech:000591
  evidence_ids:
  - source-1
  - source-2
- assessment_id: assay-and-trait
  area: scope
  topic: Capillary accumulation realizes the selected behavioral branch
  outcome: supported
  summary: The assay measures CFU accumulation after one hour at 37 degrees C with
    no-gradient control and three daily biological replicates, distinct from technical
    triplicates. Lower- and higher-pH gradients modulate their respective migration
    branches; the two feed an aggregate pH-directed migration process and trait. These
    operational links do not establish a growth optimum, direct proton binding, single-cell
    run statistics or a neutral-pH preference across all organisms.
  target_ids:
  - traitmech:000591
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: models-and-substitutions
  area: evidence
  topic: Polarity perturbations versus modeled protonation
  outcome: supported
  summary: Chimeras and reciprocal residue swaps alter response polarity but can impair
    other ligand responses; identical folding and every confound are not ruled out.
    I-TASSER/dCache models and the Figure6 protonation/hydrogen-bond cartoon do not
    measure pKa, direct proton occupancy or CheA phosphorylation. No complete phosphorelay
    is inferred, and conservation is not a phenotype assay in other taxa. Original
    supplements were not inspected.
  target_ids:
  - traitmech:000591
  evidence_ids:
  - source-1
  - source-5
  - source-6
- assessment_id: native-reference-identity
  area: grounding
  topic: Species behavioral lineage and strain168 sequence references
  outcome: supported
  summary: The behavioral lineage is OI1085 and engineered derivatives, while receptor
    cassettes were amplified from strain168. The added canonical uses NCBI species1423;
    the five reviewed reference proteins use strain224308/proteomeUP000001570 and
    individually verified names, loci, lengths and versions. No exact OI1085 allele
    equality or unmodified168 phenotype is asserted. The audit correctly reports zero
    exact canonical/protein taxon matches. Seven query hits included historical CheY/cheB
    and sporeTlp/tlpA aliases; explicit primary-name/locus selection rejects these
    rather than treating gene-symbol matches as identity.
  target_ids:
  - traitmech:000591
  evidence_ids:
  - source-1
  - source-13
  - source-12
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
- assessment_id: whole-protein-grounding
  area: grounding
  topic: CheB family and named receptor label-only decisions
  outcome: supported
  summary: IPR008248 is an inspected whole CheB-type family with member-signature
    support. IPR000673 is a domain and IPR033479 a shared partial dCache region, not
    whole named receptors. Four receptor nodes remain reviewed label-only relative
    to inspected candidates. No exhaustive absence claim is made. The earlier registered
    domain original was reused after hash verification despite failed catalog retrieval
    attempts.
  target_ids:
  - traitmech:000591
  evidence_ids:
  - source-15
  - source-16
  - source-14
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative Bacillus branch, not all pH taxis or a complete receptor-to-motor
  reaction sequence. Residual responses and native-expression qualifications remain
  explicit.
- Species-level canonical identity and strain-level donor/reference proteins differ
  intentionally; exact OI1085 sequences and unmodified168 behavior are unverified.
- The inspected original main article and selected figures do not constitute raw-data
  reanalysis or inspection of all supplementary material.
- Existing Helicobacter abstract evidence, definition, hierarchy and old open discussions
  are preserved context; they are not newly certified as molecular mechanisms.
- Original rights and actual library receipts are preserved. Pending Drive publication
  is not called shared; no paid call, author contact or access-control bypass was
  made.
links:
- research/ph_taxis-causal-curation-2026-12-10.md
- research/ph_taxis-causal-sources-2026-12-10.json
- history/records/ph_taxis/2026-12-10T131109Z-codex-64f58f.yaml
tags:
- microbiology
- ph-taxis
- causal-graphs
```
