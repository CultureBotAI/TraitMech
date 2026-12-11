# NarGHI supports a bounded nitrate-reduction branch in three distinct traits

- Review: 20261211T031435Z-nitrate-narghi-three-trait-mechanisms
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T02:19:42Z
- Finished UTC: 2026-12-11T03:14:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Membrane NarGHI activity, whole-cell nitrite measurements and separate genotype-qualified growth comparisons support the representative graphs. Nitrate reduction, nitrate respiration and nitrogen respiration retain distinct scopes and open broader-pathway gaps.

## Scope And Provenance

All new graph nodes/edges, protein and canonical examples, changed discussions, and preserved concept boundaries of the three named records. Pre-existing definition/reference claims outside the new mechanism were not independently revalidated.

Selection: Three separately identified graphless microbiology records sharing a representative nitrate-reduction branch; no synonym lumping or corpus sampling.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base cf6ed82c2f4adad2f2e80d3f3cfa620d86e73e82.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000134 | data/traits/metabolism/nitrate_reduction.yaml | maintained | nitrate reduction |
| traitmech:000122 | data/traits/metabolism/nitrate_respiration.yaml | maintained | nitrate respiration |
| traitmech:000121 | data/traits/metabolism/nitrogen_respiration.yaml | maintained | nitrogen respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-graphs | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-graph-protein-taxa | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-predicate-domains | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-snippets | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-uniprot | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| ground-nodes | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| ground-predicates | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-proposals | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| check-biolink-coverage | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| gen-pages | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| gen-priority-dashboard | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| gen-discussions-data | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| validate-history | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| validate-products | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| audit-writers | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Maintained command passed; structural validity is separate from the source-based scientific assessment. |
| qc | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Public input hashes match exact committed blobs; private original source hashes are separately retained. |
| source-canary | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Seventeen excerpts match the retained original primary papers. Graph, predicate, snippet, protein-taxon and exact grounding canaries passed. |
| derived-products | passed | True | traitmech:000134, traitmech:000122, traitmech:000121 | Exactly three search entries changed and equal the records; rendered graph scientific fields match. Other changed pages contain timestamp changes only. |

## Scientific And Domain Assessments

### All graphs: node 0, node 1 and edge 0

graph: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

Fedor membrane preparations expressing NarGHI show activity with artificial plumbagin and benzyl viologen; the latter bypasses the quinol site. Table 1 supports activity of assembled material, with retained BV activity in the NarI K86A variant. Original Figure 3 is an EPR/inhibitor comparison, not a growth test. No isolated-subunit sufficiency, native quinone preference or complete proton-transfer mechanism is asserted.

### All graphs: nitrate/nitrite nodes and edges 1–2

graph: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

The 2014 assay supplies 4 mM nitrate and measures donor oxidation. Stewart whole-cell assays independently measure nitrite with sulfanilic acid/N-1-naphthylethylenediamine chemistry. These evidence layers establish the represented nitrate-to-nitrite step without confusing indirect dye turnover with direct product measurement or adding subsequent nitrite metabolism.

### All graphs: edge 3; respiratory graphs: edge 4

graph: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

Original Stewart Figure 2 shows Nar-positive growth on glycerol/nitrate with and without napA in a narZ-deleted background, slower Nar-negative Nap-positive growth, and approximately flat double-pathway-loss cultures. Matched fumarate growth supports a conditional respiratory contribution. The polar Nar operon lesion does not isolate NarG necessity, and the study supplies no cognate Nar complementation. Other machinery is required; neither enzyme-alone sufficiency nor exclusive Nar dependence is asserted.

### Three canonical examples and strain-qualified scope

scope: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

VJS5918 is an engineered K-12 background derived through VJS6737 from BW18812, with ΔnarUZ and ΔnapA5 while narG remains intact. Its 37 C MOPS/glycerol/casein/nitrate growth comparison is distinct from the VJS5433 activity lineage and LCB79/pVA700 expression material. No wild-type species-wide exemplar or fully sequenced experimental stock is inferred.

### Construct polarity, replication and unavailable methods

evidence: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

The nonpolar ΔnapA5 construction has a downstream napC-lacZ control and a polar-insertion comparison; a napF/napA codon inconsistency in the source prevents exact sequence certification from prose. Activity-assay replication is not transferred to growth curves. Fedor oxygenation/background changes do not isolate quinone identity, and its SI growth/construction details remain unavailable. Printed activity ratios and unreported growth error estimates are not graph quantities.

### Taxon-agnostic complex, molecular function and chemical nodes

grounding: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

Native OLS verifies active GO:0009325 cellular-component complex and GO:0008940 molecular function. Their reverse equation convention does not establish the experimental physiological direction. Reused native ChEBI originals identify nitrate and nitrite anions under neutral-to-alkaline conditions. A molecular-function identity is not used to ground a protein.

### NarI examples and native K-12 references

grounding: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

Reviewed P11350 is the NarI component at taxon 83333, entry 206/sequence 1, with G65/H66/K86 matching positions discussed in the primary study. It is explicitly not an accession for the entire complex. Native P09152/P11349 supply identity context only. Citation/PDB links identify reference proteins but do not certify LCB79 or VJS stock sequences; no exact 2014 citation match was found in the inspected native lists.

### Nitrate reduction, nitrate respiration and nitrogen respiration

scope: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

The three concepts are retained separately. The nitrate-reduction graph represents a respiratory example within a wider concept that includes assimilation. Nitrate respiration adds nitrate as electron acceptor. Nitrogen respiration is wider still, and its same nitrate branch does not establish every nitrogen-oxide pathway. OPEN discussions preserve these unrepresented mechanisms without conflating the records.

### Eleven originals, seventeen excerpts and guarded history

provenance: supported. Targets: traitmech:000134, traitmech:000122, traitmech:000121.

Two original PMC papers, two selected original figures and seven native identity records are hash-pinned. Invalid reCAPTCHA acquisition results and inaccessible 2003/2005 papers/SI are not source evidence. All eleven library imports have verified pending local receipts, which do not establish Drive publication. Guarded writes, three per-record events and three append-only Codex histories accompany the changes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1021/bi500121x; https://pmc.ncbi.nlm.nih.gov/articles/PMC4059744/ | supports | Original main scientific paragraphs, both tables and all four captions read; actual Figure 3 separately inspected. Membrane NarGHI activity with artificial donors, strain/oxygenation confounds and mutation limits retained. SI growth/construction details unavailable and excluded. |
| source-2 | doi:10.1128/JB.184.5.1314-1323.2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC134854/ | supports | Original main scientific paragraphs, both full tables and all six captions read; actual Figure 2 separately inspected. Direct nitrite assay, genotype-qualified anaerobic growth, polar operon lesions and nonpolar napA controls; no individual NarG necessity or direct proton-pumping inference. |
| source-3 | source:pmc:PMC4059744-fig3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5975/4059744/1f0f0e4832b6/nihms4403f3.jpg | supports | Original EPR/inhibitor figure visually inspected against its caption. Supports bounded NarI-site context, not growth or universal Q-site occupancy. |
| source-4 | source:pmc:PMC134854-fig2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/081f/134854/f9ac11ac6445/jb0521154002.jpg | supports | Original nitrate/fumarate growth figure visually inspected with its caption and strain table. Nar/Nap genotype comparisons are conditional, without unreported growth replication or quantitative doubling times. |
| source-5 | source:uniprot:P09152-json; https://rest.uniprot.org/uniprotkb/P09152.json | context_only | Native reviewed NarG identity context: taxon 83333, entry 229, sequence 4 and primary citation/PDB links. Not added as a protein example and not experimental-stock sequence certification. |
| source-6 | source:uniprot:P11349-json; https://rest.uniprot.org/uniprotkb/P11349.json | context_only | Native reviewed NarH identity context: taxon 83333, entry 217, sequence 3 and primary citation/PDB links. Not added as a protein example and not experimental-stock sequence certification. |
| source-7 | source:uniprot:P11350-json; https://rest.uniprot.org/uniprotkb/P11350.json | context_only | Native reviewed NarI component example: taxon 83333, entry 206, sequence 1, positions G65/H66/K86 and primary citation/PDB links. Not the whole complex or proof of exact LCB79/VJS stock sequences. |
| source-8 | source:ols:GO0009325-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0009325 | context_only | Native active GO cellular-component complex identity. Its nitrite-to-nitrate equation convention does not establish the physiological direction represented by experimental edges. |
| source-9 | source:ols:GO0008940-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008940 | context_only | Native active GO molecular-function identity. Experimental primary evidence, not its reverse equation convention, establishes nitrate-to-nitrite direction. |
| source-10 | source:ols4:CHEBI-17632-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native active anion identity and definition. Original retrieval time, hash and pending library receipt retained from earlier acquisition. |
| source-11 | source:ols4:CHEBI-16301-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native active anion identity and definition. Original retrieval time, hash and pending library receipt retained from earlier acquisition. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; mapping statuses unchanged.
- The complete native electron donor chain, transport, direct PMF/ATP measurements, assimilation and alternate respiratory branches remain outside the new graphs.
- The 2014 SI and 2003/2005 full texts remain uninspected; no claim depends on unseen details.
- Only Fedor Figure 3 and Stewart Figure 2 were visually inspected; all main captions/tables were read.
- Polar operon mutants and separate experimental lineages are not treated as clean single-gene perturbations or fully sequenced stocks.
- Pre-existing definition-level citations and older record evidence outside the new mechanism were preserved rather than independently revalidated.
- Pending library status means local durability with Drive publication unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T031435Z-nitrate-narghi-three-trait-mechanisms
kind: batch
repository: culturebotai/TraitMech
title: NarGHI supports a bounded nitrate-reduction branch in three distinct traits
started_at: '2026-12-11T02:19:42Z'
finished_at: '2026-12-11T03:14:35Z'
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
summary: Membrane NarGHI activity, whole-cell nitrite measurements and separate genotype-qualified
  growth comparisons support the representative graphs. Nitrate reduction, nitrate
  respiration and nitrogen respiration retain distinct scopes and open broader-pathway
  gaps.
source:
  git_revision: cf6ed82c2f4adad2f2e80d3f3cfa620d86e73e82
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 294d836f266a46a5e9171f7f12a847e79dd3fae453bd5bf855021b3a67b727c1
    role: context
  - path: app/dashboard/priority.json
    sha256: 180fc8f2d7385fcebeb0b3de0e083daa89706f04ce6dd40072304c85847a6c50
    role: context
  - path: app/discussions/data.js
    sha256: 6ded7fce6d1a22f0ab7e6b166bb47fd79ff1c14e9d63c6cd89f1c1a08c58ae6c
    role: context
  - path: conf/trait_priority.yaml
    sha256: ec041710b63331902ac2730fe2b0d8d2b2d28626933b56fe8441407b26b218d0
    role: context
  - path: data/traits/metabolism/nitrate_reduction.yaml
    sha256: a53f8c3c8bfd3073a133b5c2ab5dbd9a556bec77b0c87ff63be9d9916382c898
    role: target
  - path: data/traits/metabolism/nitrate_respiration.yaml
    sha256: d76c13acc0fb8a7552ba544d15bed44c80e4ff84458a44f14ed0cece55d9ce33
    role: target
  - path: data/traits/metabolism/nitrogen_respiration.yaml
    sha256: 8fea5bddafa520709818f5d7cb645516b553e002ea0bf95a39692651640ab173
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
  - path: history/records/nitrate_reduction/2026-12-11T025437Z-codex-ae8723.yaml
    sha256: cf816b6d4a1538a6ef4bfd961c6891b8f9f44a847f02e27a715ee377df7a55eb
    role: context
  - path: history/records/nitrate_respiration/2026-12-11T025439Z-codex-e5aa94.yaml
    sha256: 319bbd5a263c25070d6ed66a329e6589c4132056f9990f9b4ca573919c716ea2
    role: context
  - path: history/records/nitrogen_respiration/2026-12-11T025441Z-codex-5e3444.yaml
    sha256: 0999efebf3c402092c4198478f2eea65464ffbcce2b9f5a838d1e4a00b8de3e8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: e2d846478d90f6b166245b89b0aa253080a7568ebe8839ca784ec1166a96ba21
    role: context
  - path: pages/traits/metabolism/nitrate_reduction.html
    sha256: ffa3182803744e1f9abdbcb7601674716297339087f750b15af71432b41b65dc
    role: context
  - path: pages/traits/metabolism/nitrate_respiration.html
    sha256: c15e99d10796762055b396a8baedbd6114e66beb5730ab02a65927ca76c05a94
    role: context
  - path: pages/traits/metabolism/nitrogen_respiration.html
    sha256: 0b143114e8e57be4604e13a0005a4d596f5f263ed86257060a17f131f211cdc8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 8395a3dd0019566f5be2a0ee6db93fea7cd5e356bbfe07be26dbd3c25eadc210
    role: context
  - path: research/nitrate-narghi-causal-research-2026-12-11.md
    sha256: 3ac3f440342e57e498456635efe5184b25d131a1b75eeb6be0edf37bbbabd85e
    role: context
  - path: research/nitrate-narghi-causal-sources-2026-12-11.json
    sha256: cfb98acbe2e05a22ba1f7c15668aa3101870f64576e095f6ed7a4cac81a51402
    role: context
  - path: research/traits/metabolism/denitrification-deep-research-falcon.md
    sha256: d84320369a2ecbe0a972cfd28dc6cbfd3f7f7249af0c4aa7b5bc8cd3cdd0d2e9
    role: context
  - path: research/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium-deep-research-falcon.md
    sha256: 7c393531bf799b1840aaf7d14879008f9e5ce9c9467853245c831f7aa8cf1f2f
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000134
  label: nitrate reduction
  path: data/traits/metabolism/nitrate_reduction.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/nitrate_reduction.yaml
    role: authoritative trait record
- kind: maintained
  target_id: traitmech:000122
  label: nitrate respiration
  path: data/traits/metabolism/nitrate_respiration.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/nitrate_respiration.yaml
    role: authoritative trait record
- kind: maintained
  target_id: traitmech:000121
  label: nitrogen respiration
  path: data/traits/metabolism/nitrogen_respiration.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/nitrogen_respiration.yaml
    role: authoritative trait record
scope:
  description: All new graph nodes/edges, protein and canonical examples, changed
    discussions, and preserved concept boundaries of the three named records. Pre-existing
    definition/reference claims outside the new mechanism were not independently revalidated.
  selection: Three separately identified graphless microbiology records sharing a
    representative nitrate-reduction branch; no synonym lumping or corpus sampling.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Nitrite respiration and complete DNRA mechanisms
    reason: Separate records and future source-based work, not part of this three-record
      batch.
  - target: Assimilation, Nap/NarZ alternatives, other nitrogen acceptors, native
      donors and energy-coupling stoichiometry
    reason: Outside the representative NarGHI branch; retained OPEN discussions do
      not claim exhaustive pathway coverage.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-uniprot --merge-existing --accession P11350
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from the source-based
    scientific assessment.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match exact committed blobs; private original source
    hashes are separately retained.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: uv run python .temp/causal-20261210/inspect_nitrate_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Seventeen excerpts match the retained original primary papers. Graph, predicate,
    snippet, protein-taxon and exact grounding canaries passed.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: uv run --with beautifulsoup4 python .temp/causal-20261210/check_nitrate_drafts.py
    --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Exactly three search entries changed and equal the records; rendered graph
    scientific fields match. Other changed pages contain timestamp changes only.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  command: uv run python .temp/causal-20261210/verify_nitrate_products.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1021/bi500121x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4059744/
  accessed_at: '2026-12-11T02:30:45Z'
  support: supports
  summary: Original main scientific paragraphs, both tables and all four captions
    read; actual Figure 3 separately inspected. Membrane NarGHI activity with artificial
    donors, strain/oxygenation confounds and mutation limits retained. SI growth/construction
    details unavailable and excluded.
  snapshot_sha256: 1f510c59a5379c5c23ad9145653819cc7919a06c37bf20ac4e70bc1ef3c117c2
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/JB.184.5.1314-1323.2002
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC134854/
  accessed_at: '2026-12-11T02:32:59Z'
  support: supports
  summary: Original main scientific paragraphs, both full tables and all six captions
    read; actual Figure 2 separately inspected. Direct nitrite assay, genotype-qualified
    anaerobic growth, polar operon lesions and nonpolar napA controls; no individual
    NarG necessity or direct proton-pumping inference.
  snapshot_sha256: 162390db7b901f4152f33c64c3c9b25cf0d68b03c5d6911c4b8906511f058dae
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC4059744-fig3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5975/4059744/1f0f0e4832b6/nihms4403f3.jpg
  accessed_at: '2026-12-11T02:32:59Z'
  support: supports
  summary: Original EPR/inhibitor figure visually inspected against its caption. Supports
    bounded NarI-site context, not growth or universal Q-site occupancy.
  snapshot_sha256: 70a2f747590fae02b161578dc4a48d2e295efcb8e407f21a314d46a6b17698a0
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC134854-fig2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/081f/134854/f9ac11ac6445/jb0521154002.jpg
  accessed_at: '2026-12-11T02:37:02Z'
  support: supports
  summary: Original nitrate/fumarate growth figure visually inspected with its caption
    and strain table. Nar/Nap genotype comparisons are conditional, without unreported
    growth replication or quantitative doubling times.
  snapshot_sha256: 7cf47f3eb05526655305f011a9d55c36c75ba2bf67eb484cec04301e1f671a82
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P09152-json
  locator: https://rest.uniprot.org/uniprotkb/P09152.json
  accessed_at: '2026-12-11T02:37:59Z'
  support: context_only
  summary: 'Native reviewed NarG identity context: taxon 83333, entry 229, sequence
    4 and primary citation/PDB links. Not added as a protein example and not experimental-stock
    sequence certification.'
  snapshot_sha256: 8d325e775ffc0a1e12a63f2347eed43a277c1a3f1e0861eccc9b3797db18f695
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P11349-json
  locator: https://rest.uniprot.org/uniprotkb/P11349.json
  accessed_at: '2026-12-11T02:38:00Z'
  support: context_only
  summary: 'Native reviewed NarH identity context: taxon 83333, entry 217, sequence
    3 and primary citation/PDB links. Not added as a protein example and not experimental-stock
    sequence certification.'
  snapshot_sha256: 8e981cf183a849067b4af4f3ace2193352e95dd2d9b005792ee220419ccd0ccf
- evidence_id: source-7
  kind: database
  reference: source:uniprot:P11350-json
  locator: https://rest.uniprot.org/uniprotkb/P11350.json
  accessed_at: '2026-12-11T02:38:01Z'
  support: context_only
  summary: 'Native reviewed NarI component example: taxon 83333, entry 206, sequence
    1, positions G65/H66/K86 and primary citation/PDB links. Not the whole complex
    or proof of exact LCB79/VJS stock sequences.'
  snapshot_sha256: 27ae2a2850a1876c2c95086f695db400df66c4f404b7f1f69cc576e3eb83b364
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0009325-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0009325
  accessed_at: '2026-12-11T02:39:09Z'
  support: context_only
  summary: Native active GO cellular-component complex identity. Its nitrite-to-nitrate
    equation convention does not establish the physiological direction represented
    by experimental edges.
  snapshot_sha256: 42e4fbde106b37b8a6e5176f8a3b415ee3d55cc1372a8ee4ab1efef435442d9d
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0008940-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008940
  accessed_at: '2026-12-11T02:39:40Z'
  support: context_only
  summary: Native active GO molecular-function identity. Experimental primary evidence,
    not its reverse equation convention, establishes nitrate-to-nitrite direction.
  snapshot_sha256: 42df7d80bce26048f6e7fc5a4d09c0417e77a014dbf798ae02ec3e045432e139
- evidence_id: source-10
  kind: database
  reference: source:ols4:CHEBI-17632-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:25.995291Z'
  support: context_only
  summary: Reused native active anion identity and definition. Original retrieval
    time, hash and pending library receipt retained from earlier acquisition.
  snapshot_sha256: c95e89368f43bacc14a4b3d503bba7e0f0aa2d6a5cbbf12852f015a310bf7ca3
- evidence_id: source-11
  kind: database
  reference: source:ols4:CHEBI-16301-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:24.219056Z'
  support: context_only
  summary: Reused native active anion identity and definition. Original retrieval
    time, hash and pending library receipt retained from earlier acquisition.
  snapshot_sha256: 3cc7ffe6a1ff81afc8976e6f306cf49f6cf9a01d5577242a6465d8f35bd9b320
assessments:
- assessment_id: complex-activity
  area: graph
  topic: 'All graphs: node 0, node 1 and edge 0'
  outcome: supported
  summary: Fedor membrane preparations expressing NarGHI show activity with artificial
    plumbagin and benzyl viologen; the latter bypasses the quinol site. Table 1 supports
    activity of assembled material, with retained BV activity in the NarI K86A variant.
    Original Figure 3 is an EPR/inhibitor comparison, not a growth test. No isolated-subunit
    sufficiency, native quinone preference or complete proton-transfer mechanism is
    asserted.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-1
  - source-3
- assessment_id: reaction
  area: graph
  topic: 'All graphs: nitrate/nitrite nodes and edges 1–2'
  outcome: supported
  summary: The 2014 assay supplies 4 mM nitrate and measures donor oxidation. Stewart
    whole-cell assays independently measure nitrite with sulfanilic acid/N-1-naphthylethylenediamine
    chemistry. These evidence layers establish the represented nitrate-to-nitrite
    step without confusing indirect dye turnover with direct product measurement or
    adding subsequent nitrite metabolism.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-1
  - source-2
- assessment_id: phenotype
  area: graph
  topic: 'All graphs: edge 3; respiratory graphs: edge 4'
  outcome: supported
  summary: Original Stewart Figure 2 shows Nar-positive growth on glycerol/nitrate
    with and without napA in a narZ-deleted background, slower Nar-negative Nap-positive
    growth, and approximately flat double-pathway-loss cultures. Matched fumarate
    growth supports a conditional respiratory contribution. The polar Nar operon lesion
    does not isolate NarG necessity, and the study supplies no cognate Nar complementation.
    Other machinery is required; neither enzyme-alone sufficiency nor exclusive Nar
    dependence is asserted.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-2
  - source-4
- assessment_id: canonical-material
  area: scope
  topic: Three canonical examples and strain-qualified scope
  outcome: supported
  summary: VJS5918 is an engineered K-12 background derived through VJS6737 from BW18812,
    with ΔnarUZ and ΔnapA5 while narG remains intact. Its 37 C MOPS/glycerol/casein/nitrate
    growth comparison is distinct from the VJS5433 activity lineage and LCB79/pVA700
    expression material. No wild-type species-wide exemplar or fully sequenced experimental
    stock is inferred.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-2
  - source-1
- assessment_id: controls-limits
  area: evidence
  topic: Construct polarity, replication and unavailable methods
  outcome: supported
  summary: The nonpolar ΔnapA5 construction has a downstream napC-lacZ control and
    a polar-insertion comparison; a napF/napA codon inconsistency in the source prevents
    exact sequence certification from prose. Activity-assay replication is not transferred
    to growth curves. Fedor oxygenation/background changes do not isolate quinone
    identity, and its SI growth/construction details remain unavailable. Printed activity
    ratios and unreported growth error estimates are not graph quantities.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-2
  - source-1
- assessment_id: ontology-identities
  area: grounding
  topic: Taxon-agnostic complex, molecular function and chemical nodes
  outcome: supported
  summary: Native OLS verifies active GO:0009325 cellular-component complex and GO:0008940
    molecular function. Their reverse equation convention does not establish the experimental
    physiological direction. Reused native ChEBI originals identify nitrate and nitrite
    anions under neutral-to-alkaline conditions. A molecular-function identity is
    not used to ground a protein.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-11
- assessment_id: component-example
  area: grounding
  topic: NarI examples and native K-12 references
  outcome: supported
  summary: Reviewed P11350 is the NarI component at taxon 83333, entry 206/sequence
    1, with G65/H66/K86 matching positions discussed in the primary study. It is explicitly
    not an accession for the entire complex. Native P09152/P11349 supply identity
    context only. Citation/PDB links identify reference proteins but do not certify
    LCB79 or VJS stock sequences; no exact 2014 citation match was found in the inspected
    native lists.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - source-7
- assessment_id: concept-boundaries
  area: scope
  topic: Nitrate reduction, nitrate respiration and nitrogen respiration
  outcome: supported
  summary: The three concepts are retained separately. The nitrate-reduction graph
    represents a respiratory example within a wider concept that includes assimilation.
    Nitrate respiration adds nitrate as electron acceptor. Nitrogen respiration is
    wider still, and its same nitrate branch does not establish every nitrogen-oxide
    pathway. OPEN discussions preserve these unrepresented mechanisms without conflating
    the records.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-2
  - source-1
- assessment_id: provenance
  area: provenance
  topic: Eleven originals, seventeen excerpts and guarded history
  outcome: supported
  summary: Two original PMC papers, two selected original figures and seven native
    identity records are hash-pinned. Invalid reCAPTCHA acquisition results and inaccessible
    2003/2005 papers/SI are not source evidence. All eleven library imports have verified
    pending local receipts, which do not establish Drive publication. Guarded writes,
    three per-record events and three append-only Codex histories accompany the changes.
  target_ids:
  - traitmech:000134
  - traitmech:000122
  - traitmech:000121
  evidence_ids:
  - source-1
  - source-2
findings: []
actions: []
links:
- research/nitrate-narghi-causal-research-2026-12-11.md
- research/nitrate-narghi-causal-sources-2026-12-11.json
- history/records/nitrate_reduction/2026-12-11T025437Z-codex-ae8723.yaml
- history/records/nitrate_respiration/2026-12-11T025439Z-codex-e5aa94.yaml
- history/records/nitrogen_respiration/2026-12-11T025441Z-codex-5e3444.yaml
limitations:
- Author self-review without independent or human scientific sign-off; mapping statuses
  unchanged.
- The complete native electron donor chain, transport, direct PMF/ATP measurements,
  assimilation and alternate respiratory branches remain outside the new graphs.
- The 2014 SI and 2003/2005 full texts remain uninspected; no claim depends on unseen
  details.
- Only Fedor Figure 3 and Stewart Figure 2 were visually inspected; all main captions/tables
  were read.
- Polar operon mutants and separate experimental lineages are not treated as clean
  single-gene perturbations or fully sequenced stocks.
- Pre-existing definition-level citations and older record evidence outside the new
  mechanism were preserved rather than independently revalidated.
- Pending library status means local durability with Drive publication unverified.
tags:
- microbiology
- nitrate-reduction
- causal-graphs
- primary-evidence
```
