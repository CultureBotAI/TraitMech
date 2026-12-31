# A bounded AM1 XoxF/XoxG methanol-oxidation mechanism

- Review: 20261211T053420Z-methanol-xoxf-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T04:54:31Z
- Finished UTC: 2026-12-11T05:34:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Complementary enzyme assays, structure and strain physiology support a bounded AM1 XoxF/XoxG methanol-oxidation branch. Physiological product inference, artificial acceptors, residual mutant growth and source-access limits are explicit. The incompatible GO exact-equivalence cross-reference is removed.

## Scope And Provenance

Every new graph node/edge, protein and canonical example, changed discussion and removed GO equivalent. Preserved definition-level and older review-level claims are outside comprehensive revalidation.

Selection: One graphless microbiology metabolism record selected after the anammox curation; target and selected source inputs were captured before mutation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base abd4aef97e1e7108913734fec07eba12e2dc8758.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000133 | data/traits/metabolism/methanol_oxidation.yaml | maintained | methanol oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-graphs | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-graph-protein-taxa | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-predicate-domains | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-snippets | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-uniprot | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| ground-nodes | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| ground-predicates | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-proposals | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| check-biolink-coverage | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| gen-pages | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| gen-priority-dashboard | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| gen-discussions-data | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| validate-history | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| validate-products | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| audit-writers | passed | True | traitmech:000133 | Maintained command passed. Structural validity does not itself certify scientific support or pre-existing corpus claims. |
| qc | passed | True | traitmech:000133 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000133 | Public input hashes match the exact committed blobs; selected private sources are hash-pinned in the manifest. |
| source-canary | passed | True | traitmech:000133 | The pre-mutation candidate passed graph, predicate, snippet, identity and protein-coverage checks. Ten excerpts match retained source text; maintained scientific fields equal that candidate. |
| derived-products | passed | True | traitmech:000133 | The changed search entry equals the record; rendered graph identities, descriptions, protein examples and edge evidence match it. Other page changes are corpus timestamps. |
| Separate Good2020 and Featherston2019 supplements | unavailable | False | traitmech:000133 | The main articles and main figures/tables were inspected. Separate supplements returned rejected HTML or access errors. Supplementary construct sequences, mass spectra and detailed crystallographic statistics are not certified. The Good2019 five-page supplement was inspected. |

## Scientific And Domain Assessments

### node xoxf and edges0–1

graph: supported. Targets: traitmech:000133.

Purified/enriched enzyme assays, substrate and heat controls, D320A comparison and complementation support XoxF activity. Artificial dyes, additional preparation bands, partial metal loading and retained alternative enzymes prevent claims of complete native flux or universal gene necessity. No numeric rate or metal ranking is inferred across unequal preparations.

### node formaldehyde, edge2 and canonical example

graph: supported. Targets: traitmech:000133.

Fae dependence, cellular formaldehyde measurements and enzyme results support a formaldehyde-producing physiological branch. This is convergent inference, not direct native product tracing. The succinate/methanol sensitivity experiment is distinct from sole-methanol growth; purified XoxF formaldehyde activity does not establish the predominant in vivo product. The original main figures and Good2019 supplement were inspected.

### node xoxg and edge3

graph: supported. Targets: traitmech:000133.

XoxG addition supports methanol-linked electron transfer in the XoxF/methanol/equine-cytochrome-c assay. The node is a participating acceptor, not a consumed protein. No XoxG knockout necessity, stable resolved XoxF-XoxG complex, native cH transfer or full respiratory chain is inferred. XoxJ activation and docking remain proposals.

### nodes lanthanum/pqq and edges4–5

graph: supported. Targets: traitmech:000133.

Inspected structures and mutagenesis support La and PQQ association with XoxF. Asp320 coordination is distinct from the proposed Asp318 catalytic role. PQQ-free enzyme remains dimeric; the graph does not infer cofactor assembly order, hydride mechanism or bound protonation from a chemical reference.

### edge6 and canonical_examples[0]

scope: supported. Targets: traitmech:000133.

The represented catalytic activity contributes to AM1 methanol oxidation. Residual mutant growth and other enzymes prevent a claim that this minimal graph suffices for all methylotrophic growth. Rifamycin-resistant experimental stocks and the separately purchased AM1 strain are not silently equated to a sequenced reference stock.

### Both protein_examples and rejected C5B121

grounding: supported. Targets: traitmech:000133.

C5B120 is a reviewed source-locus-matched XoxF1 reference, entry102/sequence1, taxon272630. P71510 uses the unreviewed experimental-structure route with native protein-level evidence, X-ray PDB6ONQ and the primary Featherston DOI/PMID; entry88/sequence1 and species taxon408 are preserved. Residue27 matches the reported N-terminus; the shorter C5B121 start and deposited versus resolved residues are distinguished. Supplementary construct sequences remain unverified.

### All activity/chemical identities, label-only decisions and removed xref

grounding: supported. Targets: traitmech:000133.

Native active GO0052933 is a broader alcohol activity restricted to methanol here; the ChEBI references distinguish neutral substrate/product, La3+ and the UniProt-linked PQQ trianion. GO0015946 defines methyl-Coenzyme M formation and is removed from exact equivalents. Inspected InterPro families are broader than the represented functional classes, so explicit reviewed label-only decisions are retained without claiming no exact identifier exists elsewhere.

### Manifest, guarded curation event and append-only history

provenance: supported. Targets: traitmech:000133.

Fifteen selected originals/identity responses have verified local library objects and truthful receipt states. Ten excerpts match retained source text. Pending publication is not reported as Drive sharing. Guarded mutation and append-only history preserve the PROPOSED status; remaining route and mapping gaps are explicit.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41598-019-41043-1; https://www.nature.com/articles/s41598-019-41043-1.pdf | supports | Published main article: complete text/Methods, all twelve rendered pages, figures and tables inspected. Physiological formaldehyde production is supported by convergent experiments, not direct native product flux. |
| source-2 | source:springer:41598_2019_41043_MOESM1_ESM; https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-019-41043-1/MediaObjects/41598_2019_41043_MOESM1_ESM.pdf | supports | Publisher-linked five-page supplementary PDF: all pages and S1-S4 inspected. The separate transcriptomic CSV was not selected for this mechanism. |
| source-3 | doi:10.1074/jbc.RA120.013227; https://www.osti.gov/servlets/purl/1637968 | supports | Published JBC article from DOE OSTI: complete main text and Methods, all five main figures and strain/plasmid table inspected. Separate supplement unavailable. Not the separately retained bioRxiv preprint; residual mutant growth and assay/metal-loading limitations preserved. |
| source-4 | doi:10.1002/cbic.201900184; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1002%2Fcbic.201900184 | supports | Licensed published article via configured Wiley TDM: complete main text/Methods, references, all six main figures and both tables inspected. Separate supplement unavailable. XoxG-linked assay uses equine cytochrome c; native downstream transfer and XoxJ activation remain proposed. |
| source-5 | source:uniprot:P71510-json; https://rest.uniprot.org/uniprotkb/P71510.json | context_only | Unreviewed XoxG reference with native protein-level evidence and direct X-ray 6ONQ/Featherston citation links; species taxon408 and precursor/mature distinctions retained. |
| source-6 | source:uniprot:methanol-META1p1740-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3AMETA1p1740&amp;format=json | context_only | Reviewed source-locus-matched XoxF1 reference C5B120, taxon272630, entry102/sequence1. Not exact experimental-stock or construct certification. |
| source-7 | source:ols:GO0052933-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0052933 | context_only | Active broader alcohol dehydrogenase cytochrome-c(L) molecular function; methanol/formaldehyde defines the represented narrower branch. |
| source-8 | source:ols:GO0015946-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015946 | context_only | Rejected exact-equivalence xref: the active native definition describes methanol-to-methyl-Coenzyme M conversion. |
| source-9 | source:ols:CHEBI17790-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17790 | context_only | Active neutral methanol identity. |
| source-10 | source:ols:CHEBI16842-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16842 | context_only | Active neutral formaldehyde identity. |
| source-11 | source:ols:CHEBI49701-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A49701 | context_only | Active La(III) ion identity. |
| source-12 | source:ols:CHEBI58442-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58442 | context_only | Active PQQ trianion identity, matching the native UniProt cofactor reference; bound protonation not experimentally certified. |
| source-13 | source:uniprot:methanol-META1p1741-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3AMETA1p1741&amp;format=json | context_only | Rejected exact experimental-reference candidate C5B121: shorter annotated start than the structure-linked P71510 precursor; retained as identity-decision provenance. |
| source-14 | source:interpro:IPR017512-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017512/ | context_only | Inspected broader methanol/ethanol dehydrogenase family; not forced onto the narrower XoxF node. |
| source-15 | source:interpro:IPR022411-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR022411/ | context_only | Inspected methanol-related four-cysteine cytochrome family; narrower XoxG functional-class equivalence is not asserted. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off; PROPOSED status preserved.
- Good2020 and Featherston2019 separate supplements unavailable. Original main figures and controls were inspected; no supplementary construct, mass-spectrum or detailed crystallographic-statistics certification.
- Good2019 product assignment is convergent physiological inference, not direct native product flux; no all-XoxF product rule.
- Native reference species/strain identities do not certify exact lab stocks. P71510 uses the experimental-structure route, with precursor and modeled-residue distinctions retained.
- No XoxG gene-necessity, stable XoxF-XoxG structural complex, full native respiration, XoxJ activation or complete methylotrophic-growth sufficiency claim.
- Explicit label-only protein classes avoid forcing broader sequence-family identities onto narrower functional classes.
- Some catalog/get attempts timed out; catalog absence was not inferred. Pending library receipts indicate local durability, not verified Drive publication.
- This assessment certifies the bounded new branch, not all known mechanisms or all pre-existing record claims.
- Green corpus checks do not certify pre-existing scientific or snippet baselines.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T053420Z-methanol-xoxf-mechanism
kind: record
repository: culturebotai/TraitMech
title: A bounded AM1 XoxF/XoxG methanol-oxidation mechanism
started_at: '2026-12-11T04:54:31Z'
finished_at: '2026-12-11T05:34:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Complementary enzyme assays, structure and strain physiology support a bounded
  AM1 XoxF/XoxG methanol-oxidation branch. Physiological product inference, artificial
  acceptors, residual mutant growth and source-access limits are explicit. The incompatible
  GO exact-equivalence cross-reference is removed.
source:
  git_revision: abd4aef97e1e7108913734fec07eba12e2dc8758
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 2ee9ff3720624dab0e2b4249fd9bbce48546a603d85d2e8b7abe82e0185cc80f
    role: context
  - path: app/dashboard/priority.json
    sha256: 2bf1e347f9125f8afbd21564951012a9fc4a71af7508f45ebc42229960b74f61
    role: context
  - path: app/discussions/data.js
    sha256: 18acf05e58ef68c9d1c4f2b9c590a9f466e8e30ceabfec5a5658f8344571a089
    role: context
  - path: data/traits/metabolism/methanol_oxidation.yaml
    sha256: 08c02a32e5dbef23afb4ac8648c3b42f54a937b8d458c858430e949be5ccd4a2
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
  - path: history/records/methanol_oxidation/2026-12-11T050341Z-codex-0da715.yaml
    sha256: 9053bb4181a7f85e1852d81c81f6e38965b8e65b3e9e4a7dec0338559350a02e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: fe91fa7193fdd44a99d37e00236a4924fdca5d15d0011afe1994b48a6a85946b
    role: context
  - path: pages/traits/metabolism/methanol_oxidation.html
    sha256: eecc0feeeae3d7a56a4005517a97a0dc8a5bad3d708f020c5d29e723528a86f0
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: edfa471e027c300ff500439020d74be31bd20845b01cd9585fa452022d2f4a43
    role: context
  - path: research/methanol-causal-research-2026-12-11.md
    sha256: ad149711c7afec6c6e91994cdc2240fbbcb456d9348cc19ce92a60f20cf1d628
    role: context
  - path: research/methanol-causal-sources-2026-12-11.json
    sha256: d90e1ae28d838f50f0989bef6838b6be0615d2dc16c937ec8da3c6950b2ef020
    role: context
  - path: research/traits/physiology/methylotrophic-deep-research-falcon.md
    sha256: f414682f212af2dd4734d557766726060dec61e91e85c03198ce2c4134fb806d
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000133
  label: methanol oxidation
  path: data/traits/metabolism/methanol_oxidation.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/methanol_oxidation.yaml
    role: authoritative trait record
scope:
  description: Every new graph node/edge, protein and canonical example, changed discussion
    and removed GO equivalent. Preserved definition-level and older review-level claims
    are outside comprehensive revalidation.
  selection: One graphless microbiology metabolism record selected after the anammox
    curation; target and selected source inputs were captured before mutation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000133
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Good2020 and Featherston2019 separate supplements
    reason: Unavailable; no supplementary-detail-dependent claim is certified.
  - target: Alternative dehydrogenases, complete methylotrophic growth, native downstream
      respiratory chain and XoxJ activation
    reason: Outside the bounded evidence-supported branch; OPEN follow-up retained.
  - target: Preserved definition-level source and older review citation
    reason: Not comprehensively revalidated by this new-graph assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-uniprot --merge-existing --accession C5B120 --accession P71510
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed. Structural validity does not itself certify
    scientific support or pre-existing corpus claims.
  target_ids:
  - traitmech:000133
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000133
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match the exact committed blobs; selected private sources
    are hash-pinned in the manifest.
  target_ids:
  - traitmech:000133
  command: uv run python .temp/causal-20261210/inspect_methanol_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: The pre-mutation candidate passed graph, predicate, snippet, identity and
    protein-coverage checks. Ten excerpts match retained source text; maintained scientific
    fields equal that candidate.
  target_ids:
  - traitmech:000133
  command: uv run python .temp/causal-20261210/check_methanol_draft.py
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The changed search entry equals the record; rendered graph identities,
    descriptions, protein examples and edge evidence match it. Other page changes
    are corpus timestamps.
  target_ids:
  - traitmech:000133
  command: uv run python .temp/causal-20261210/verify_methanol_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: unavailable-supplements
  name: Separate Good2020 and Featherston2019 supplements
  status: unavailable
  required: false
  target_ids:
  - traitmech:000133
  summary: The main articles and main figures/tables were inspected. Separate supplements
    returned rejected HTML or access errors. Supplementary construct sequences, mass
    spectra and detailed crystallographic statistics are not certified. The Good2019
    five-page supplement was inspected.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41598-019-41043-1
  locator: https://www.nature.com/articles/s41598-019-41043-1.pdf
  accessed_at: '2026-12-11T04:21:56Z'
  support: supports
  summary: 'Published main article: complete text/Methods, all twelve rendered pages,
    figures and tables inspected. Physiological formaldehyde production is supported
    by convergent experiments, not direct native product flux.'
  snapshot_sha256: 60077b2de3dde75c4760c84307927843e7931f1f223f63fc77bcb0393ff07adb
- evidence_id: source-2
  kind: primary_source
  reference: source:springer:41598_2019_41043_MOESM1_ESM
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-019-41043-1/MediaObjects/41598_2019_41043_MOESM1_ESM.pdf
  accessed_at: '2026-12-11T04:31:44Z'
  support: supports
  summary: 'Publisher-linked five-page supplementary PDF: all pages and S1-S4 inspected.
    The separate transcriptomic CSV was not selected for this mechanism.'
  snapshot_sha256: 2dc95274663435a8315ec48079e147fe103e3d0dd8410b836dfaf28c2ddb229d
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1074/jbc.RA120.013227
  locator: https://www.osti.gov/servlets/purl/1637968
  accessed_at: '2026-12-11T04:36:12Z'
  support: supports
  summary: 'Published JBC article from DOE OSTI: complete main text and Methods, all
    five main figures and strain/plasmid table inspected. Separate supplement unavailable.
    Not the separately retained bioRxiv preprint; residual mutant growth and assay/metal-loading
    limitations preserved.'
  snapshot_sha256: 03f0ec1bca75fe38dc2f5abf9b5e93f0dbc4eacfe2f03b77243e9ecb40871b3a
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1002/cbic.201900184
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1002%2Fcbic.201900184
  accessed_at: '2026-12-11T04:37:23Z'
  support: supports
  summary: 'Licensed published article via configured Wiley TDM: complete main text/Methods,
    references, all six main figures and both tables inspected. Separate supplement
    unavailable. XoxG-linked assay uses equine cytochrome c; native downstream transfer
    and XoxJ activation remain proposed.'
  snapshot_sha256: 1574b7a33c8b6c49c0a66b818086133b46fa176284ba1db910df5ad71bd1f41d
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P71510-json
  locator: https://rest.uniprot.org/uniprotkb/P71510.json
  accessed_at: '2026-12-11T04:50:37Z'
  support: context_only
  summary: Unreviewed XoxG reference with native protein-level evidence and direct
    X-ray 6ONQ/Featherston citation links; species taxon408 and precursor/mature distinctions
    retained.
  snapshot_sha256: 01261312ff7dc245107aac2c2622c4ad0fab79ba8c4578338cac5e9759698ad1
- evidence_id: source-6
  kind: database
  reference: source:uniprot:methanol-META1p1740-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3AMETA1p1740&format=json
  accessed_at: '2026-12-11T04:39:29Z'
  support: context_only
  summary: Reviewed source-locus-matched XoxF1 reference C5B120, taxon272630, entry102/sequence1.
    Not exact experimental-stock or construct certification.
  snapshot_sha256: add36c0f99c6e73e1d07a4ed72edba70927d11c117e1be1e13eb743f0ff643cc
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0052933-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0052933
  accessed_at: '2026-12-11T04:49:42Z'
  support: context_only
  summary: Active broader alcohol dehydrogenase cytochrome-c(L) molecular function;
    methanol/formaldehyde defines the represented narrower branch.
  snapshot_sha256: 01bd20799505f1e8914a66aeb40c7cde070bac6e42c6287fa2a7eb77a31c815d
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0015946-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015946
  accessed_at: '2026-12-11T04:51:41Z'
  support: context_only
  summary: 'Rejected exact-equivalence xref: the active native definition describes
    methanol-to-methyl-Coenzyme M conversion.'
  snapshot_sha256: 29020fe3f284ee158697dd01c84ba645abb762c0186017b969376aee6445a468
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI17790-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17790
  accessed_at: '2026-12-11T04:52:51Z'
  support: context_only
  summary: Active neutral methanol identity.
  snapshot_sha256: 3491493dc6d5bf336264dad362e643749413858dac1b10b47087f47613024b0c
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI16842-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16842
  accessed_at: '2026-12-11T04:53:18Z'
  support: context_only
  summary: Active neutral formaldehyde identity.
  snapshot_sha256: 4f0961d5f198528b8a8e3a446823548cbc202d279a718004aa68a9e1d504a7ac
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI49701-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A49701
  accessed_at: '2026-12-11T04:54:38Z'
  support: context_only
  summary: Active La(III) ion identity.
  snapshot_sha256: eaab4524739532933c91b62bb55217d5ba4012c03db6ab000dfc67dc2f6acc51
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI58442-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58442
  accessed_at: '2026-12-11T04:56:40Z'
  support: context_only
  summary: Active PQQ trianion identity, matching the native UniProt cofactor reference;
    bound protonation not experimentally certified.
  snapshot_sha256: 1eaa80ef5ca11f2df47f46402c9b26cc14f67467e813c5fe9687da9c988560f3
- evidence_id: source-13
  kind: database
  reference: source:uniprot:methanol-META1p1741-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3AMETA1p1741&format=json
  accessed_at: '2026-12-11T04:45:23Z'
  support: context_only
  summary: 'Rejected exact experimental-reference candidate C5B121: shorter annotated
    start than the structure-linked P71510 precursor; retained as identity-decision
    provenance.'
  snapshot_sha256: 833ddcdeb8b2699729db8dd392a69bdbac0a440eb45a4e10d82848c408335fb1
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR017512-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017512/
  accessed_at: '2026-12-11T04:57:40Z'
  support: context_only
  summary: Inspected broader methanol/ethanol dehydrogenase family; not forced onto
    the narrower XoxF node.
  snapshot_sha256: 388c85613a3cb384adacb17818b61c2094e2f976cd8a95ab6adf33148276ffed
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR022411-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR022411/
  accessed_at: '2026-12-11T04:59:08Z'
  support: context_only
  summary: Inspected methanol-related four-cysteine cytochrome family; narrower XoxG
    functional-class equivalence is not asserted.
  snapshot_sha256: a5f8dcce578bb3dadd48a2d91fb098419643711836a3863b2e5dcb96129e89b4
assessments:
- assessment_id: enzyme-activity
  area: graph
  topic: node xoxf and edges0–1
  outcome: supported
  summary: Purified/enriched enzyme assays, substrate and heat controls, D320A comparison
    and complementation support XoxF activity. Artificial dyes, additional preparation
    bands, partial metal loading and retained alternative enzymes prevent claims of
    complete native flux or universal gene necessity. No numeric rate or metal ranking
    is inferred across unequal preparations.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-1
  - source-3
- assessment_id: physiological-product
  area: graph
  topic: node formaldehyde, edge2 and canonical example
  outcome: supported
  summary: Fae dependence, cellular formaldehyde measurements and enzyme results support
    a formaldehyde-producing physiological branch. This is convergent inference, not
    direct native product tracing. The succinate/methanol sensitivity experiment is
    distinct from sole-methanol growth; purified XoxF formaldehyde activity does not
    establish the predominant in vivo product. The original main figures and Good2019
    supplement were inspected.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-1
- assessment_id: xoxg-acceptor
  area: graph
  topic: node xoxg and edge3
  outcome: supported
  summary: XoxG addition supports methanol-linked electron transfer in the XoxF/methanol/equine-cytochrome-c
    assay. The node is a participating acceptor, not a consumed protein. No XoxG knockout
    necessity, stable resolved XoxF-XoxG complex, native cH transfer or full respiratory
    chain is inferred. XoxJ activation and docking remain proposals.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-4
- assessment_id: cofactor-association
  area: graph
  topic: nodes lanthanum/pqq and edges4–5
  outcome: supported
  summary: Inspected structures and mutagenesis support La and PQQ association with
    XoxF. Asp320 coordination is distinct from the proposed Asp318 catalytic role.
    PQQ-free enzyme remains dimeric; the graph does not infer cofactor assembly order,
    hydride mechanism or bound protonation from a chemical reference.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-3
- assessment_id: trait-bridge
  area: scope
  topic: edge6 and canonical_examples[0]
  outcome: supported
  summary: The represented catalytic activity contributes to AM1 methanol oxidation.
    Residual mutant growth and other enzymes prevent a claim that this minimal graph
    suffices for all methylotrophic growth. Rifamycin-resistant experimental stocks
    and the separately purchased AM1 strain are not silently equated to a sequenced
    reference stock.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-1
  - source-3
  - source-4
- assessment_id: native-protein-identities
  area: grounding
  topic: Both protein_examples and rejected C5B121
  outcome: supported
  summary: C5B120 is a reviewed source-locus-matched XoxF1 reference, entry102/sequence1,
    taxon272630. P71510 uses the unreviewed experimental-structure route with native
    protein-level evidence, X-ray PDB6ONQ and the primary Featherston DOI/PMID; entry88/sequence1
    and species taxon408 are preserved. Residue27 matches the reported N-terminus;
    the shorter C5B121 start and deposited versus resolved residues are distinguished.
    Supplementary construct sequences remain unverified.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-6
  - source-13
- assessment_id: ontology-boundaries
  area: grounding
  topic: All activity/chemical identities, label-only decisions and removed xref
  outcome: supported
  summary: Native active GO0052933 is a broader alcohol activity restricted to methanol
    here; the ChEBI references distinguish neutral substrate/product, La3+ and the
    UniProt-linked PQQ trianion. GO0015946 defines methyl-Coenzyme M formation and
    is removed from exact equivalents. Inspected InterPro families are broader than
    the represented functional classes, so explicit reviewed label-only decisions
    are retained without claiming no exact identifier exists elsewhere.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-14
  - source-15
- assessment_id: provenance
  area: provenance
  topic: Manifest, guarded curation event and append-only history
  outcome: supported
  summary: Fifteen selected originals/identity responses have verified local library
    objects and truthful receipt states. Ten excerpts match retained source text.
    Pending publication is not reported as Drive sharing. Guarded mutation and append-only
    history preserve the PROPOSED status; remaining route and mapping gaps are explicit.
  target_ids:
  - traitmech:000133
  evidence_ids:
  - source-1
  - source-3
  - source-4
findings: []
actions: []
links:
- research/methanol-causal-research-2026-12-11.md
- research/methanol-causal-sources-2026-12-11.json
- history/records/methanol_oxidation/2026-12-11T050341Z-codex-0da715.yaml
limitations:
- Author self-review; no independent or human scientific sign-off; PROPOSED status
  preserved.
- Good2020 and Featherston2019 separate supplements unavailable. Original main figures
  and controls were inspected; no supplementary construct, mass-spectrum or detailed
  crystallographic-statistics certification.
- Good2019 product assignment is convergent physiological inference, not direct native
  product flux; no all-XoxF product rule.
- Native reference species/strain identities do not certify exact lab stocks. P71510
  uses the experimental-structure route, with precursor and modeled-residue distinctions
  retained.
- No XoxG gene-necessity, stable XoxF-XoxG structural complex, full native respiration,
  XoxJ activation or complete methylotrophic-growth sufficiency claim.
- Explicit label-only protein classes avoid forcing broader sequence-family identities
  onto narrower functional classes.
- Some catalog/get attempts timed out; catalog absence was not inferred. Pending library
  receipts indicate local durability, not verified Drive publication.
- This assessment certifies the bounded new branch, not all known mechanisms or all
  pre-existing record claims.
- Green corpus checks do not certify pre-existing scientific or snippet baselines.
tags:
- microbiology
- methanol-oxidation
- xoxf
- causal-graphs
- primary-evidence
```
