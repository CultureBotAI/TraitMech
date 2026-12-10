# Genetic control of representative fungal conidiation and late maturation

- Review: 20261210T205002Z-fungal-conidiation-developmental-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T20:23:44Z
- Finished UTC: 2026-12-10T20:50:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative Aspergillus mechanism separates developmental contributions, genetically supported transcript dependencies and late conidial maturation.

## Scope And Provenance

All six nodes and seven edges, three native protein examples, the added FGSC4 canonical stock and revised mechanism discussion.

Selection: The record lacked a graph and explicitly deferred organism-specific perturbation and protein-reference review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cb5467ff858cdea2ed6e7560147ddfe5d0048753.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000657 | data/traits/morphology/fungal_conidiation.yaml | maintained | fungal conidiation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-graphs | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-graph-protein-taxa | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-predicate-domains | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-snippets | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-uniprot | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| ground-nodes | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| ground-predicates | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-proposals | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| check-biolink-coverage | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| gen-pages | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| gen-priority-dashboard | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| gen-discussions-data | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| validate-history | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| validate-products | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| audit-writers | passed | True | traitmech:000657 | Maintained command passed. Discussion generation used the pinned shared-tool revision; structural checks do not establish scientific completeness. |
| Full repository QC | passed | True | traitmech:000657 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review inputs | passed | True | traitmech:000657 | Inspected input hashes match committed blobs. Separate pseudohyphal research remains private without target-record mutation. |
| Source and isolated graph checks | passed | True | traitmech:000657 | Twelve new excerpts were verified against inspected scanned pages or full text. OCR errors were not silently promoted to source text. Isolated schema, graph, predicate, snippet, protein and grounding checks passed; applied record matches the guarded preview. |

## Scientific And Domain Assessments

### Edges0-2: early development versus late maturation

graph: supported. Targets: traitmech:000657.

The brlA phenotype retains stalk initiation but disrupts subsequent differentiation. The abaA phenotype substitutes abnormal phialide proliferation for conidial budding. Complementation, targeted abaA/wetA disruption and temperature-sensitive allelism support locus identity. WetA contributes to late differentiation and survival of already initiated conidia, rather than universally enabling initial spore formation. The selected genetic evidence does not identify a direct biochemical reaction.

### Edges3-4: qualified genetic regulation

graph: supported. Targets: traitmech:000657.

The RNA blots support BrlA-dependent abaA expression and AbaA-dependent wetA expression. They do not measure direct promoter occupancy, protein interactions or equal protein stability. The inducible brlA study checks single-copy integration and RNA expression, while developmental arrest can mediate part of the abaA mutant transcript effect. Reciprocal transcript changes preclude interpreting the selected links as a complete feed-forward circuit. Entity-level biolink regulation records this bounded genetic dependence.

### Edges5-6: partonomy and phenotype interpretation

graph: supported. Targets: traitmech:000657.

The original time course and morphology distinguish immature from mature conidia. Maturation is modeled as part of the represented developmental program, with an explicit process-to-organismal-phenotype interpretation. These context relations are distinguished from perturbation evidence. Other conidial routes, pigmentation states, nuclear numbers and induction conditions remain within the broad trait.

### Three protein references and generic node identities

grounding: supported. Targets: traitmech:000657.

The inspected native records identify P10069/AN0973 at432 residues, entry146/sequence1; P20945/AN0422 at796 residues, entry147/sequence3; and P22022/AN1937 at555 residues, entry113/sequence2, all reviewed and associated with taxon227321 and UP000000560. Q12474 is a41-residue upstream ORF and is excluded. The paper calls one mutation Cys353, whereas the native reference contains Trp353 and annotates that experiment at Cys357; no residue-specific mutant mapping is asserted. BrlA/AbaA remain whole-protein label-only identities. The native InterPro entry is explicitly a WetA-related family, with function limited to the demonstrated example.

### Added FGSC4 example with bounded stock provenance

evidence: supported. Targets: traitmech:000657.

The primary Methods identify FGSC4 as the Glasgow wild type obtained from the Fungal Genetics Stock Center. Figure1 illustrates its conidiophores and conidia, and Figure3A stages its induced development. Native metadata identify the modern FGSC A4 reference and stock aliases. This supports a canonical stock example while distinguishing historic cultures, mutant strains and current sequence references; no independent stock resequencing or field-isolation history is claimed.

### Conditional BrlA response and unresolved molecular details

scope: supported. Targets: traitmech:000657.

The newer UrdA experiment does not restore normal conidiation by brlA overexpression in the tested deletion background; sparse conidia remain visible. It limits universal sufficiency without adding an uninspected molecular UrdA edge. Its Figure3B caption and plotted axis differ on the counted structure, so that wording is not used for a new quantitative claim. Genetic regulation, nucleic-acid binding and a specific environmental trigger remain distinct evidence tiers.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/mcb.7.9.3113-3118.1987; https://pmc.ncbi.nlm.nih.gov/articles/PMC367944/ | supports | Primary identity metadata and abstract inspected; full body and figures inspected through the separately preserved scanned pages.; Original PMC article HTML |
| source-2 | doi:10.1128/mcb.10.4.1815-1817.1990; https://pmc.ncbi.nlm.nih.gov/articles/PMC362292/ | supports | Primary identity metadata and abstract inspected; full body and figures inspected through the separately preserved scanned pages.; Original PMC article HTML |
| source-3 | doi:10.3390/genes9120570; https://pmc.ncbi.nlm.nih.gov/articles/PMC6316066/ | context_only | Entire main text, Methods, captions and embedded strain table read; original Figures3-4 inspected, other panels and supplementary files not inspected. Context only.; Original PMC article HTML |
| source-4 | source:pmc:molcellb00081-0097; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/3ee61186af9c/molcellb00081-0097.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-5 | source:pmc:molcellb00081-0098; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/8eba6cd170fa/molcellb00081-0098.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-6 | source:pmc:molcellb00081-0099; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/2489053df627/molcellb00081-0099.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-7 | source:pmc:molcellb00081-0100; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/8865ab31275d/molcellb00081-0100.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-8 | source:pmc:molcellb00081-0101; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/caa3f505ea3e/molcellb00081-0101.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-9 | source:pmc:molcellb00081-0102; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/fc5bf02b386a/molcellb00081-0102.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-10 | source:pmc:molcellb00040-0525; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/47ec/362292/f8253d4716b1/molcellb00040-0525.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-11 | source:pmc:molcellb00040-0526; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/47ec/362292/2226dc191274/molcellb00040-0526.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-12 | source:pmc:molcellb00040-0527; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/47ec/362292/8c707f82a303/molcellb00040-0527.png | supports | Entire page, including text and any figure panels, visually inspected; OCR retained only as a fallible derivative. No new image measurements.; Original PMC-hosted scanned article page |
| source-13 | source:uniprot:conidiation-brla-abaa-weta-species-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AbrlA+OR+gene_exact%3AabaA+OR+gene_exact%3AwetA%29+AND+organism_name%3A%22Aspergillus+nidulans%22&amp;format=json&amp;size=100 | context_only | Native accession, sequence, gene/locus, strain, proteome, versions and domain references inspected; reference identity, not independent perturbation evidence.; Original native provider JSON |
| source-14 | source:pmc:genes-09-00570-g003; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2990/6316066/3f0eb32cc206/genes-09-00570-g003.jpg | context_only | All panels of selected UrdA2018 Figure3 or Figure4 inspected with main text, caption and Methods; context limiting generalization of BrlA sufficiency.; Original PMC-hosted published figure JPEG |
| source-15 | source:pmc:genes-09-00570-g004; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2990/6316066/3d37e2f1d672/genes-09-00570-g004.jpg | context_only | All panels of selected UrdA2018 Figure3 or Figure4 inspected with main text, caption and Methods; context limiting generalization of BrlA sufficiency.; Original PMC-hosted published figure JPEG |
| source-16 | source:interpro:IPR040112-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040112/ | context_only | Family accession, type, label, description and member signature inspected; grounding context, not primary functional evidence.; Original native provider JSON |

## Limits And Additional Notes

- Representative mechanism and author self-review; no independent scientific sign-off or corpus-completion claim.
- All nine scanned primary-paper pages and their figures were visually inspected. OCR was a fallible derivative; compressed panels were not remeasured or subjected to densitometry.
- The UrdA2018 main text, Methods, captions, embedded strain table and Figures3-4 were inspected. Other panels and supplementary files were not inspected, and the paper is used for scope context.
- Native reference proteins are distinguished from historic mutant constructs. The BrlA second-site coordinate discrepancy remains unresolved; no exact mutant or whole-transcript-isoform equivalence is asserted.
- All sixteen selected originals have verified hashes and durable imports; every captured publication receipt is pending. Old ASM scans retain unknown rights and are not mislabeled Creative Commons.
- Original record identity, hierarchy, evidence, Cephalotrichum example and first discussion remain unchanged; mapping status remains PROPOSED.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T205002Z-fungal-conidiation-developmental-mechanism
kind: record
repository: culturebotai/TraitMech
title: Genetic control of representative fungal conidiation and late maturation
started_at: '2026-12-10T20:23:44Z'
finished_at: '2026-12-10T20:50:02Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A representative Aspergillus mechanism separates developmental contributions,
  genetically supported transcript dependencies and late conidial maturation.
source:
  git_revision: cb5467ff858cdea2ed6e7560147ddfe5d0048753
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 2b33acac652006e5a5538187576645cf97e77ab4046c184f502bc4acea34bd2c
    role: context
  - path: app/dashboard/priority.json
    sha256: faf0ee681036ef50a1e4a2f40d341ccc72d744d9c518a15ab9ac1ee16345f2cf
    role: context
  - path: app/discussions/data.js
    sha256: 4c1b10af12cb33a178d64792ab656ad8b27e0a6d443c17dedeff647838eef2bf
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/fungal_conidiation.yaml
    sha256: 8c1c2de7105434f4c284a1eb5caa553babde50fef433ba7f8c6bfe0e39d4f85a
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
  - path: history/records/fungal_conidiation/2026-12-10T203751Z-codex-45d5b2.yaml
    sha256: 444152087948a8b4168ffdec564fb51bc8554a30512d2957c8c1878fffd3d803
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 20a549de11560b6fc8cc54b966f0821710d4a951401d54ff8eab6beec4c83fd3
    role: context
  - path: pages/traits/morphology/fungal_conidiation.html
    sha256: cc67149bc499beff782c93d3070a663cfcc79d20a84a13fbe1940edb07174c14
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 14546bea2bdb8115140b51e8b242d3a8be800bbd318da8bbe90cf1605a0a41e6
    role: context
  - path: research/conidiation-causal-curation-2026-12-10.md
    sha256: 8375633eed739d6fa0b0626cde9a2b90e7b7c8e1282e11bed18a4e8c0e2c1414
    role: context
  - path: research/conidiation-causal-sources-2026-12-10.json
    sha256: 065e32cde799cb52445e043739f902b3bfe3ba6ccef368bff1309291c438744c
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000657
  path: data/traits/morphology/fungal_conidiation.yaml
  label: fungal conidiation
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/fungal_conidiation.yaml
    role: authoritative trait record
scope:
  description: All six nodes and seven edges, three native protein examples, the added
    FGSC4 canonical stock and revised mechanism discussion.
  selection: The record lacked a graph and explicitly deferred organism-specific perturbation
    and protein-reference review.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000657
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Original definition, hierarchy, record evidence, Cephalotrichum example
      and first discussion
    reason: Preserved rather than re-adjudicated.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-uniprot --merge-existing --accession P10069 --accession P20945
    --accession P22022
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the pinned shared-tool
    revision; structural checks do not establish scientific completeness.
  target_ids:
  - traitmech:000657
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the same committed source revision inspected for this
    review.
  target_ids:
  - traitmech:000657
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: Inspected input hashes match committed blobs. Separate pseudohyphal research
    remains private without target-record mutation.
  target_ids:
  - traitmech:000657
  command: uv run python .temp/causal-20261210/inspect_conidiation_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and isolated graph checks
  status: passed
  required: true
  summary: Twelve new excerpts were verified against inspected scanned pages or full
    text. OCR errors were not silently promoted to source text. Isolated schema, graph,
    predicate, snippet, protein and grounding checks passed; applied record matches
    the guarded preview.
  target_ids:
  - traitmech:000657
  command: uv run python .temp/causal-20261210/check_conidiation_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/mcb.7.9.3113-3118.1987
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC367944/
  accessed_at: '2026-12-10T20:24:11Z'
  support: supports
  summary: Primary identity metadata and abstract inspected; full body and figures
    inspected through the separately preserved scanned pages.; Original PMC article
    HTML
  snapshot_sha256: e8b269ffd68931f75814be6c809d4532d6843114dc38383f2a9562890a5674c4
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/mcb.10.4.1815-1817.1990
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC362292/
  accessed_at: '2026-12-10T20:24:12Z'
  support: supports
  summary: Primary identity metadata and abstract inspected; full body and figures
    inspected through the separately preserved scanned pages.; Original PMC article
    HTML
  snapshot_sha256: 6f845d212e84f5a66bee7b882011097cade74a1a3d9c46488dae5d14f905efd3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3390/genes9120570
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6316066/
  accessed_at: '2026-12-10T20:24:12Z'
  support: context_only
  summary: Entire main text, Methods, captions and embedded strain table read; original
    Figures3-4 inspected, other panels and supplementary files not inspected. Context
    only.; Original PMC article HTML
  snapshot_sha256: 4eb7777ed4c26c25d520d44f733d3454e7030de5fdbca69caeb4b92a58ea159f
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:molcellb00081-0097
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/3ee61186af9c/molcellb00081-0097.png
  accessed_at: '2026-12-10T20:29:50Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 3cc713c93b826e12bc050f9fae9f01a9e273dfec7977b9e0bb382f35b6df6cd2
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:molcellb00081-0098
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/8eba6cd170fa/molcellb00081-0098.png
  accessed_at: '2026-12-10T20:29:50Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 145d86abc28c78e900959ea22c332d5332d52f3481bb05217dc984e9968710fb
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:molcellb00081-0099
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/2489053df627/molcellb00081-0099.png
  accessed_at: '2026-12-10T20:29:51Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 0da35d61e25b403f30fe2652d27f24bb5a9dfd296a3024f3bb019bb6c61ce0cc
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:molcellb00081-0100
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/8865ab31275d/molcellb00081-0100.png
  accessed_at: '2026-12-10T20:29:51Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 21be82c9b174219644649c78cd5b1e26494e93a3ccb951f485e22f7e3d064965
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:molcellb00081-0101
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/caa3f505ea3e/molcellb00081-0101.png
  accessed_at: '2026-12-10T20:29:52Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 5187963989fa1f5864e234f44ab28e506b52325f2b909717774de51b2269b1c7
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:molcellb00081-0102
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/406f/367944/fc5bf02b386a/molcellb00081-0102.png
  accessed_at: '2026-12-10T20:29:52Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 2ba169d729c8bf278abf1c050e355328f504f52a1e161dc0c93f68f3e0dcb832
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:molcellb00040-0525
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/47ec/362292/f8253d4716b1/molcellb00040-0525.png
  accessed_at: '2026-12-10T20:29:52Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 32b6cbaeee4969c7d301c1905f4169e6ad93ac5f144442173934b52929a0c5ab
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:molcellb00040-0526
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/47ec/362292/2226dc191274/molcellb00040-0526.png
  accessed_at: '2026-12-10T20:29:53Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: baf94ab3c2b00ecfa08efe264f8d10fa6969378c049fc0820d9d44a7022856c9
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:molcellb00040-0527
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/47ec/362292/8c707f82a303/molcellb00040-0527.png
  accessed_at: '2026-12-10T20:29:53Z'
  support: supports
  summary: Entire page, including text and any figure panels, visually inspected;
    OCR retained only as a fallible derivative. No new image measurements.; Original
    PMC-hosted scanned article page
  snapshot_sha256: 87ff28fce36d9b0d27e0cd5bfa1a8626423d825db03a227e974bd8bc1dc5e243
- evidence_id: source-13
  kind: database
  reference: source:uniprot:conidiation-brla-abaa-weta-species-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AbrlA+OR+gene_exact%3AabaA+OR+gene_exact%3AwetA%29+AND+organism_name%3A%22Aspergillus+nidulans%22&format=json&size=100
  accessed_at: '2026-12-10T20:26:32Z'
  support: context_only
  summary: Native accession, sequence, gene/locus, strain, proteome, versions and
    domain references inspected; reference identity, not independent perturbation
    evidence.; Original native provider JSON
  snapshot_sha256: 8d408c1c26225071e3f4e6bd60ffcfb4b051582479ec5df1322c01dfa9a85bec
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:genes-09-00570-g003
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2990/6316066/3f0eb32cc206/genes-09-00570-g003.jpg
  accessed_at: '2026-12-10T20:33:34Z'
  support: context_only
  summary: All panels of selected UrdA2018 Figure3 or Figure4 inspected with main
    text, caption and Methods; context limiting generalization of BrlA sufficiency.;
    Original PMC-hosted published figure JPEG
  snapshot_sha256: 4feee4b02231ce043d5217284942e6f3b580839e4b88d1d22bb1547b29eb4f81
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:genes-09-00570-g004
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2990/6316066/3d37e2f1d672/genes-09-00570-g004.jpg
  accessed_at: '2026-12-10T20:33:34Z'
  support: context_only
  summary: All panels of selected UrdA2018 Figure3 or Figure4 inspected with main
    text, caption and Methods; context limiting generalization of BrlA sufficiency.;
    Original PMC-hosted published figure JPEG
  snapshot_sha256: 964aca195f0af5f23e498d7f8537c80e0ad671382f9e9fb7442a83ac96a83c72
- evidence_id: source-16
  kind: database
  reference: source:interpro:IPR040112-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040112/
  accessed_at: '2026-12-10T20:33:35Z'
  support: context_only
  summary: Family accession, type, label, description and member signature inspected;
    grounding context, not primary functional evidence.; Original native provider
    JSON
  snapshot_sha256: bdeab316ee38297afec7e7097f3bef4e34c6030a60219e77c28edeb3f773e68b
assessments:
- assessment_id: developmental-contributions
  area: graph
  topic: 'Edges0-2: early development versus late maturation'
  outcome: supported
  summary: The brlA phenotype retains stalk initiation but disrupts subsequent differentiation.
    The abaA phenotype substitutes abnormal phialide proliferation for conidial budding.
    Complementation, targeted abaA/wetA disruption and temperature-sensitive allelism
    support locus identity. WetA contributes to late differentiation and survival
    of already initiated conidia, rather than universally enabling initial spore formation.
    The selected genetic evidence does not identify a direct biochemical reaction.
  target_ids:
  - traitmech:000657
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-6
  - source-7
  - source-8
  - source-9
  - source-11
- assessment_id: transcript-dependencies
  area: graph
  topic: 'Edges3-4: qualified genetic regulation'
  outcome: supported
  summary: The RNA blots support BrlA-dependent abaA expression and AbaA-dependent
    wetA expression. They do not measure direct promoter occupancy, protein interactions
    or equal protein stability. The inducible brlA study checks single-copy integration
    and RNA expression, while developmental arrest can mediate part of the abaA mutant
    transcript effect. Reciprocal transcript changes preclude interpreting the selected
    links as a complete feed-forward circuit. Entity-level biolink regulation records
    this bounded genetic dependence.
  target_ids:
  - traitmech:000657
  evidence_ids:
  - source-1
  - source-2
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
- assessment_id: stages-and-trait
  area: graph
  topic: 'Edges5-6: partonomy and phenotype interpretation'
  outcome: supported
  summary: The original time course and morphology distinguish immature from mature
    conidia. Maturation is modeled as part of the represented developmental program,
    with an explicit process-to-organismal-phenotype interpretation. These context
    relations are distinguished from perturbation evidence. Other conidial routes,
    pigmentation states, nuclear numbers and induction conditions remain within the
    broad trait.
  target_ids:
  - traitmech:000657
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-7
- assessment_id: native-identity
  area: grounding
  topic: Three protein references and generic node identities
  outcome: supported
  summary: The inspected native records identify P10069/AN0973 at432 residues, entry146/sequence1;
    P20945/AN0422 at796 residues, entry147/sequence3; and P22022/AN1937 at555 residues,
    entry113/sequence2, all reviewed and associated with taxon227321 and UP000000560.
    Q12474 is a41-residue upstream ORF and is excluded. The paper calls one mutation
    Cys353, whereas the native reference contains Trp353 and annotates that experiment
    at Cys357; no residue-specific mutant mapping is asserted. BrlA/AbaA remain whole-protein
    label-only identities. The native InterPro entry is explicitly a WetA-related
    family, with function limited to the demonstrated example.
  target_ids:
  - traitmech:000657
  evidence_ids:
  - source-1
  - source-2
  - source-13
  - source-16
  - source-10
- assessment_id: canonical-stock
  area: evidence
  topic: Added FGSC4 example with bounded stock provenance
  outcome: supported
  summary: The primary Methods identify FGSC4 as the Glasgow wild type obtained from
    the Fungal Genetics Stock Center. Figure1 illustrates its conidiophores and conidia,
    and Figure3A stages its induced development. Native metadata identify the modern
    FGSC A4 reference and stock aliases. This supports a canonical stock example while
    distinguishing historic cultures, mutant strains and current sequence references;
    no independent stock resequencing or field-isolation history is claimed.
  target_ids:
  - traitmech:000657
  evidence_ids:
  - source-1
  - source-13
  - source-4
  - source-5
  - source-7
- assessment_id: limits-and-counterexample
  area: scope
  topic: Conditional BrlA response and unresolved molecular details
  outcome: supported
  summary: The newer UrdA experiment does not restore normal conidiation by brlA overexpression
    in the tested deletion background; sparse conidia remain visible. It limits universal
    sufficiency without adding an uninspected molecular UrdA edge. Its Figure3B caption
    and plotted axis differ on the counted structure, so that wording is not used
    for a new quantitative claim. Genetic regulation, nucleic-acid binding and a specific
    environmental trigger remain distinct evidence tiers.
  target_ids:
  - traitmech:000657
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-14
  - source-15
findings: []
actions: []
links:
- research/conidiation-causal-curation-2026-12-10.md
- research/conidiation-causal-sources-2026-12-10.json
- history/records/fungal_conidiation/2026-12-10T203751Z-codex-45d5b2.yaml
limitations:
- Representative mechanism and author self-review; no independent scientific sign-off
  or corpus-completion claim.
- All nine scanned primary-paper pages and their figures were visually inspected.
  OCR was a fallible derivative; compressed panels were not remeasured or subjected
  to densitometry.
- The UrdA2018 main text, Methods, captions, embedded strain table and Figures3-4
  were inspected. Other panels and supplementary files were not inspected, and the
  paper is used for scope context.
- Native reference proteins are distinguished from historic mutant constructs. The
  BrlA second-site coordinate discrepancy remains unresolved; no exact mutant or whole-transcript-isoform
  equivalence is asserted.
- All sixteen selected originals have verified hashes and durable imports; every captured
  publication receipt is pending. Old ASM scans retain unknown rights and are not
  mislabeled Creative Commons.
- Original record identity, hierarchy, evidence, Cephalotrichum example and first
  discussion remain unchanged; mapping status remains PROPOSED.
tags:
- microbiology
- fungal-conidiation
- development
- causal-graphs
```
