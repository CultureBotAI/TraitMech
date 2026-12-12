# ABE fermentation: decarboxylation and bounded culture products

- Review: 20261212T031551Z-abe-reaction-and-culture-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T23:37:51Z
- Finished UTC: 2026-12-12T03:15:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate the Adc reaction and current partial sequence reference from culture-product evidence, preserving author-abstract access limits and incomplete pathway scope.

## Scope And Provenance

One graph with 10 nodes and 10 edges, one checked protein example, qualified primary evidence with explicit author-abstract scope, an OPEN discussion, both histories and affected products.

Selection: Existing microbial fermentation record with 13 verified source objects, including an author abstract, preservation scans and checked same-session chemical reuse. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7910adbfaa9c2bf544a663487dc1b73ab2ff9c0d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000180 | data/traits/metabolism/acetone_butanol_ethanol_fermentation.yaml | maintained | acetone-butanol-ethanol fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000180 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000180 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000180 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000180 | Rendered scientific fields and the search entry equal the record; other page changes are corpus timestamps only. |
| source-canary | passed | True | traitmech:000180 | 13 selected excerpt occurrences match native page scans or the authoritative author abstract after Unicode/whitespace normalization, within 25 quoted words per paper. The private graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | traitmech:000180 | Selected family, activity, complex where applicable, chemical and current reference identities were checked independently of primary experimental interpretation. |
| focused-uniprot | passed | True | traitmech:000180 | The current reference-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Native Adc and separate recombinant assays

graph: supported. Targets: traitmech:000180.

Complete Petersen scans support purified native-protein absorbance assays and distinct recombinant whole-cell gas measurements. They establish local acetoacetate decarboxylation without a clean native deletion or universal necessity for all solvent production.

### Balanced decarboxylation and formal hydron

grounding: supported. Targets: traitmech:000180.

Acetoacetate plus a formal hydron balances acetone plus carbon dioxide. The molecular function is separate from the protein; no membrane proton flux or ATP formation is inferred. The printed gas-assay activity-unit convention remains unchanged.

### Current Adc and partial primary sequence mapping

graph: supported. Targets: traitmech:000180.

P23670 is a reviewed ATCC 824 reference. Twenty N-terminal residues match the primary paper, without complete historical construct equality. The broad IPR010451 family includes functionally distinct clades and is not imposed as an exact functional identity.

### Author-abstract evidence for the three products

graph: supported. Targets: traitmech:000180.

The complete native Amador-Noguez author abstract supports reported culture production of acetone, butanol and ethanol. Separately read publisher-rendered Methods/Results do not become native full-text or figure-pixel evidence. Detailed flux and a fixed ratio remain outside the graph.

### Alcohol pathways and historical context

graph: supported. Targets: traitmech:000180.

Fontaine AdhE2 experiments concern separately bounded alcohologenic conditions. They are not substituted for complete ABE chemistry. The graph retains an OPEN discussion for alcohol-enzyme steps, regulation and complete pathway flux.

### Representative mechanism and remaining scope

graph: supported. Targets: traitmech:000180.

The graph provides a supported representative reaction and separate culture context while preserving explicit unresolved upstream, downstream, energetic and sequence boundaries. Prior resolved discussions and older organism context are not newly validated complete pathways.

### Source integrity and exact-source validation

provenance: supported. Targets: traitmech:000180.

All 13 selected source objects, immutable library metadata and pending publication receipts were verified. Complete native-paper reading, abstract-level evidence and separately rendered web context remain distinct. Both histories, maintained regeneration, focused accession checks and exact-source QC cover the change. Drive sharing and independent scientific sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pmc:PMC184997-page-scans; https://pmc.ncbi.nlm.nih.gov/articles/PMC184997/ | supports | Complete primary paper visually assessed from all eight original PMC page scans, printed3491-3498, with Methods, Results, Discussion, Figures1-6 and Tables1-2. Native ATCC824 purified-enzyme A270 assays and distinct recombinant E. coli whole-cell CO2 manometry support the selected decarboxylase role. Twenty N-terminal residues support only partial sequence mapping. No native knockout, fixed ABE ratio, ATP yield or complete solvent pathway is established. This ZIP is a locally compiled preservation artifact containing unchanged original PNG/HTML responses and their source manifest, not an original publisher PDF. Copyright1990ASM; no verified open license. |
| source-2 | doi:10.1128/JB.184.3.821-830.2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC139506/ | context_only | All91 main-body blocks, Table1 and seven figure captions assessed. Wild-type chemostat transcription, pSOL1-cured DG1 plasmid-expression/HPLC experiments and purified tagged recombinant AdhE2 activities are separate. Alcohologenesis differs from combined ABE solventogenesis; no current protein accession, complete construct alignment, raw-data reanalysis, figure-pixel reading or direct ATP balance is established. |
| source-3 | doi:10.1128/aem.05374-11; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A21948824%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | supports | Complete author abstract only for reported culture products; native full article unavailable. Web-rendered Methods/Results provide separately retained context, not the authority for these exact snippets. |
| source-4 | source:uniprot:P23670-json; https://rest.uniprot.org/uniprotkb/P23670.json | context_only | Reviewed P23670 entry148/sequence1 is the 244-residue ATCC824 adc/CA_P0165 reference in UP000000814, plasmid pSOL1. The native citation explicitly links Petersen1990 to protein residues1–20 and catalytic activity, and those20 residues match the previously visually inspected paper. This supports partial source-to-reference mapping, not a complete historical construct alignment. Native purified-protein A270 and recombinant E.coli whole-cell CO2 assays remain distinct. Other sequence, kinetic and structural papers listed by UniProt are not newly assessed. No native clean knockout, universal solvent ratio, ATP formation or complete butanol/ethanol chemistry follows from this reference. |
| source-5 | source:ols:GO0047602-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047602 | context_only | Active molecular function for acetoacetate plus a formal hydron yielding acetone and carbon dioxide. This function is distinct from the protein-family identity. The hydron balances reference chemical forms; it is not a measured membrane proton flux or an ATP-forming step. Native purified-protein absorbance and recombinant whole-cell gas assays remain separate experimental evidence. |
| source-6 | source:ols:CHEBI13705-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A13705 | context_only | Active acetoacetate identity, reference formula C4H5O3 and charge -1.0. Chemical identity does not establish culture concentration, intracellular speciation, transport, product ratios or enzyme specificity. The conjugate-base reference and a formal hydron represent the balanced reaction without asserting exact assay protonation. |
| source-7 | source:ols:CHEBI15347-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15347 | context_only | Active acetone identity, reference formula C3H6O and charge 0.0. Chemical identity does not establish culture concentration, intracellular speciation, transport, product ratios or enzyme specificity. Selected acetone product chemistry is assessed independently of whole-culture solvent production. |
| source-8 | source:ols:CHEBI28885-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28885 | context_only | Active butan-1-ol identity, reference formula C4H10O and charge 0.0. Chemical identity does not establish culture concentration, intracellular speciation, transport, product ratios or enzyme specificity. This is the primary alcohol butan-1-ol, not a generic butanol isomer; independent culture evidence is still required. |
| source-9 | source:interpro:IPR010451-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010451/ | context_only | Current broad acetoacetate-decarboxylase family, including a bacterial subgroup and a distinct MppR functional clade. It is not proof that every member performs the selected solventogenic reaction. The source-defined ATCC 824 Adc example and Petersen enzyme assays establish that reaction independently. The ontology/database prose is not adopted as evidence of a universal regulatory switch, complete solvent pathway, exact stock identity or family-wide catalytic specificity. No new child-family assignment is made from the unassessed child records. |
| source-10 | source:ols:CHEBI16236-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16236 | context_only | Active native ethanol identity, definition, formula and reference charge reread for the ABE reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-11 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Active native carbon dioxide identity, definition, formula and reference charge reread for the ABE reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-12 | source:ols:CHEBI17234-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17234 | context_only | Active native glucose identity, definition, formula and reference charge reread for the ABE reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |
| source-13 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Active native hydron identity, definition, formula and reference charge reread for the ABE reactions or culture substrates/products. This does not determine exact assay protonation, intracellular speciation, transport or pathway flux. |

## Limits And Additional Notes

- Petersen purified native protein, recombinant E. coli whole-cell gas assays and current P23670 reference metadata are separate evidence objects. Only 20 N-terminal residues are directly matched; complete historical construct equality is not established.
- The printed Petersen Table 2 unit convention is 14.5 micromoles of CO2 per minute averaged over 10 minutes. A previous private transcription was corrected against the native page; no conversion to a standard turnover unit is made.
- The Adc reaction is a local contribution to acetone production. Neither universal necessity for every solvent, complete butanol/ethanol chemistry, measured ATP production nor a fixed product ratio is inferred.
- IPR010451 contains functionally distinct clades and is retained as a boundary check rather than exact grounding for the selected functional protein. GO0047602 identifies the separate activity.
- Amador culture quotations come from the complete native author abstract. The saved web-tool response is a rendered text representation, not native publisher HTML. Direct full-text, image and PubMed HTML requests returned failures or challenges; no complete native article or figure-pixel assessment is claimed.
- Fontaine AdhE2 experiments concern separately bounded alcohologenic conditions. Expression changes, whole-plasmid loss and reported rescue do not establish the entire ABE mechanism.
- The glucose identity was inspected as a candidate culture input but is not adopted as a graph node. Chemical identities do not establish exact assay speciation, transport or quantitative culture yields.
- The prior definition, canonical model-based example and historical resolved discussions remain context. They are not newly authenticated complete enzyme mechanisms.
- Selected sources have durable local objects and pending publication receipts. No remote-catalog absence, successful Drive sharing, paid research or independent scientific sign-off is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T031551Z-abe-reaction-and-culture-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'ABE fermentation: decarboxylation and bounded culture products'
started_at: '2026-12-11T23:37:51Z'
finished_at: '2026-12-12T03:15:51Z'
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
summary: Separate the Adc reaction and current partial sequence reference from culture-product
  evidence, preserving author-abstract access limits and incomplete pathway scope.
source:
  git_revision: 7910adbfaa9c2bf544a663487dc1b73ab2ff9c0d
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: cee3642e1c660d08502fc4024f21538358f3df080f0f17387c463b3327b33076
    role: context
  - path: app/dashboard/priority.json
    sha256: 3fb7b02d96dc9c5632cfd312df65e497db7efeedbd282ea4203812659c65b527
    role: context
  - path: app/discussions/data.js
    sha256: 0f7ca92b439aee5b53717715c621c518ae67cff82e842fb6a42f05498d5a1ef6
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/acetone_butanol_ethanol_fermentation.yaml
    sha256: a66bae43053d197bc742d0fff4d4bee9671d77e14c8b606c4ca127faa6085fb9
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
  - path: history/records/acetone_butanol_ethanol_fermentation/2026-12-12T025902Z-codex-1ad2c9.yaml
    sha256: 8d784f5fbef9bf4c8744648fe3b3851e9a9e3afbf4e082ee7a54af3f978a8314
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: ecfc7d83934217b333b9c733d25b80fdaddb636b7d878f155e4f13419f3c8b6d
    role: context
  - path: pages/traits/metabolism/acetone_butanol_ethanol_fermentation.html
    sha256: 7ebdac1a9ef5289b79927100fb167eb5fe424ac6999c1cdefcf92a2daaee406e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3a6404e37689c2e7d73ede954cc1001f3ac80d594f4f21b2645ac589e47b30a8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: dc89c13a5bb269d3505eaf8277cf7ed32c5ba6b753c21890165710f43e85a8df
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3760faf3d492a72659cab41a5eb070124ed2bb1aacac0d294395d3aad64c8e71
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b3c73a28dde4487c6525eb8bee8fbd1dbbeb2e039fedfefbf275d3869a0aa769
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f1214c22ee768c58cb4823325fda0d014a22eca53fa92da9329db0f90aaa737e
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 71d186de23336aa0527007b7307bc91fc00f7f8094df8a0f70718fd19a0d0007
    role: context
  - path: research/abe-causal-research-2026-12-12.md
    sha256: c0840b2d383b5ed3d0997c8e673375f7fffaea6df7dd3d0fa711bfe934405dd1
    role: context
  - path: research/abe-causal-sources-2026-12-12.json
    sha256: f4ec6158123de61a9a5b11818ce397dc53c64756240723c4773c43fdbf71ec69
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000180
  path: data/traits/metabolism/acetone_butanol_ethanol_fermentation.yaml
  label: acetone-butanol-ethanol fermentation
  kind: maintained
  ownership_note: Read-only initial assessment; no maintained mutation authorized
    by the review itself.
scope:
  description: One graph with 10 nodes and 10 edges, one checked protein example,
    qualified primary evidence with explicit author-abstract scope, an OPEN discussion,
    both histories and affected products.
  selection: Existing microbial fermentation record with 13 verified source objects,
    including an author abstract, preservation scans and checked same-session chemical
    reuse. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000180
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, mapping status, older evidence, historical resolved
      discussions and earlier history
    reason: Preserved context rather than newly authenticated complete mechanisms.
  - target: Complete cellular energy balance, pathway exclusivity, additional taxa
      and unassessed raw/supplementary evidence
    reason: Source-specific limits and OPEN discussions remain explicit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-uniprot --merge-existing --accession P23670
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000180
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000180
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000180
  command: uv run --offline python .temp/causal-20261210/inspect_abe_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    page changes are corpus timestamps only.
  target_ids:
  - traitmech:000180
  command: uv run --offline python .temp/causal-20261210/verify_abe_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: 13 selected excerpt occurrences match native page scans or the authoritative
    author abstract after Unicode/whitespace normalization, within 25 quoted words
    per paper. The private graph, predicate, snippet and protein-coverage checks pass.
  target_ids:
  - traitmech:000180
  command: uv run --offline python .temp/causal-20261210/check_abe_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Selected family, activity, complex where applicable, chemical and current
    reference identities were checked independently of primary experimental interpretation.
  target_ids:
  - traitmech:000180
  command: uv run --offline python .temp/causal-20261210/check_abe_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current reference-accession audit passed with zero findings.
  target_ids:
  - traitmech:000180
  command: uv run --offline python .temp/causal-20261210/run_abe_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pmc:PMC184997-page-scans
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC184997/
  accessed_at: '2026-12-11T23:39:13.348974Z'
  support: supports
  summary: Complete primary paper visually assessed from all eight original PMC page
    scans, printed3491-3498, with Methods, Results, Discussion, Figures1-6 and Tables1-2.
    Native ATCC824 purified-enzyme A270 assays and distinct recombinant E. coli whole-cell
    CO2 manometry support the selected decarboxylase role. Twenty N-terminal residues
    support only partial sequence mapping. No native knockout, fixed ABE ratio, ATP
    yield or complete solvent pathway is established. This ZIP is a locally compiled
    preservation artifact containing unchanged original PNG/HTML responses and their
    source manifest, not an original publisher PDF. Copyright1990ASM; no verified
    open license.
  snapshot_sha256: f8f47c6e1ecbf7f7448cb75206e4e6d16ac134a1bcb75f6b43c04f7fe1809918
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/JB.184.3.821-830.2002
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC139506/
  accessed_at: '2026-12-12T01:14:28.008320Z'
  support: context_only
  summary: All91 main-body blocks, Table1 and seven figure captions assessed. Wild-type
    chemostat transcription, pSOL1-cured DG1 plasmid-expression/HPLC experiments and
    purified tagged recombinant AdhE2 activities are separate. Alcohologenesis differs
    from combined ABE solventogenesis; no current protein accession, complete construct
    alignment, raw-data reanalysis, figure-pixel reading or direct ATP balance is
    established.
  snapshot_sha256: 330390904f06ec471be46c24537e63336339617ddc1a7dda0f79dec714b0d31e
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.05374-11
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A21948824%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-12T02:29:40.002781Z'
  support: supports
  summary: Complete author abstract only for reported culture products; native full
    article unavailable. Web-rendered Methods/Results provide separately retained
    context, not the authority for these exact snippets.
  snapshot_sha256: 63e80e747321b1f4ae24932db8013641b367e09620a87a42106c10db233397b1
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P23670-json
  locator: https://rest.uniprot.org/uniprotkb/P23670.json
  accessed_at: '2026-12-12T00:28:59.310609Z'
  support: context_only
  summary: Reviewed P23670 entry148/sequence1 is the 244-residue ATCC824 adc/CA_P0165
    reference in UP000000814, plasmid pSOL1. The native citation explicitly links
    Petersen1990 to protein residues1–20 and catalytic activity, and those20 residues
    match the previously visually inspected paper. This supports partial source-to-reference
    mapping, not a complete historical construct alignment. Native purified-protein
    A270 and recombinant E.coli whole-cell CO2 assays remain distinct. Other sequence,
    kinetic and structural papers listed by UniProt are not newly assessed. No native
    clean knockout, universal solvent ratio, ATP formation or complete butanol/ethanol
    chemistry follows from this reference.
  snapshot_sha256: ba3459275360edb0ae720bf207f46f1907d53b62a94a6f71e43429e9482ada3d
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0047602-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047602
  accessed_at: '2026-12-12T01:42:18.760714Z'
  support: context_only
  summary: Active molecular function for acetoacetate plus a formal hydron yielding
    acetone and carbon dioxide. This function is distinct from the protein-family
    identity. The hydron balances reference chemical forms; it is not a measured membrane
    proton flux or an ATP-forming step. Native purified-protein absorbance and recombinant
    whole-cell gas assays remain separate experimental evidence.
  snapshot_sha256: 155d0cccada1c5d1e1bc65aac6ca6ad5aaa2cd177dd3b64ebd757dabe209a54b
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI13705-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A13705
  accessed_at: '2026-12-12T01:42:18.761612Z'
  support: context_only
  summary: Active acetoacetate identity, reference formula C4H5O3 and charge -1.0.
    Chemical identity does not establish culture concentration, intracellular speciation,
    transport, product ratios or enzyme specificity. The conjugate-base reference
    and a formal hydron represent the balanced reaction without asserting exact assay
    protonation.
  snapshot_sha256: fe0c6fbdfb0a2c8040f800bd20ca19b15e852cf7497692e5e16795d6858d3590
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI15347-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15347
  accessed_at: '2026-12-12T01:42:18.762151Z'
  support: context_only
  summary: Active acetone identity, reference formula C3H6O and charge 0.0. Chemical
    identity does not establish culture concentration, intracellular speciation, transport,
    product ratios or enzyme specificity. Selected acetone product chemistry is assessed
    independently of whole-culture solvent production.
  snapshot_sha256: 3fc8ff8b0f3c17a9f876d8f4097982bdf2438282cefee569beb6fee17f1029d6
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI28885-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28885
  accessed_at: '2026-12-12T01:42:18.762794Z'
  support: context_only
  summary: Active butan-1-ol identity, reference formula C4H10O and charge 0.0. Chemical
    identity does not establish culture concentration, intracellular speciation, transport,
    product ratios or enzyme specificity. This is the primary alcohol butan-1-ol,
    not a generic butanol isomer; independent culture evidence is still required.
  snapshot_sha256: 407d401a3174b0f9d3ef3be72710ae43b25a93f7e4fe10172ba53e6ca8607d8f
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR010451-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010451/
  accessed_at: '2026-12-12T01:42:18.763360Z'
  support: context_only
  summary: Current broad acetoacetate-decarboxylase family, including a bacterial
    subgroup and a distinct MppR functional clade. It is not proof that every member
    performs the selected solventogenic reaction. The source-defined ATCC 824 Adc
    example and Petersen enzyme assays establish that reaction independently. The
    ontology/database prose is not adopted as evidence of a universal regulatory switch,
    complete solvent pathway, exact stock identity or family-wide catalytic specificity.
    No new child-family assignment is made from the unassessed child records.
  snapshot_sha256: 08596ebfa6b11c09edb33856a2a1d78cad0ad98c5364a692460218f074fcc6cb
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI16236-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16236
  accessed_at: '2026-12-12T01:17:03.129516Z'
  support: context_only
  summary: Active native ethanol identity, definition, formula and reference charge
    reread for the ABE reactions or culture substrates/products. This does not determine
    exact assay protonation, intracellular speciation, transport or pathway flux.
  snapshot_sha256: 317a03ddbe5ccaa93aae3ceb23b35196df98d653da0e761aa290bd67ba7fe334
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-12T01:17:03.129516Z'
  support: context_only
  summary: Active native carbon dioxide identity, definition, formula and reference
    charge reread for the ABE reactions or culture substrates/products. This does
    not determine exact assay protonation, intracellular speciation, transport or
    pathway flux.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI17234-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17234
  accessed_at: '2026-12-12T01:17:03.129516Z'
  support: context_only
  summary: Active native glucose identity, definition, formula and reference charge
    reread for the ABE reactions or culture substrates/products. This does not determine
    exact assay protonation, intracellular speciation, transport or pathway flux.
  snapshot_sha256: 6c9b90fa57e962ef6c9c0bbaf6b4550d25ab2c6926477bd66652537dfe9b0ac1
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-12T01:17:03.129516Z'
  support: context_only
  summary: Active native hydron identity, definition, formula and reference charge
    reread for the ABE reactions or culture substrates/products. This does not determine
    exact assay protonation, intracellular speciation, transport or pathway flux.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
assessments:
- assessment_id: enzyme-reaction
  area: graph
  topic: Native Adc and separate recombinant assays
  outcome: supported
  summary: Complete Petersen scans support purified native-protein absorbance assays
    and distinct recombinant whole-cell gas measurements. They establish local acetoacetate
    decarboxylation without a clean native deletion or universal necessity for all
    solvent production.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-1
- assessment_id: reference-chemistry
  area: grounding
  topic: Balanced decarboxylation and formal hydron
  outcome: supported
  summary: Acetoacetate plus a formal hydron balances acetone plus carbon dioxide.
    The molecular function is separate from the protein; no membrane proton flux or
    ATP formation is inferred. The printed gas-assay activity-unit convention remains
    unchanged.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-1
  - source-5
- assessment_id: protein-reference
  area: graph
  topic: Current Adc and partial primary sequence mapping
  outcome: supported
  summary: P23670 is a reviewed ATCC 824 reference. Twenty N-terminal residues match
    the primary paper, without complete historical construct equality. The broad IPR010451
    family includes functionally distinct clades and is not imposed as an exact functional
    identity.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-1
  - source-4
  - source-9
- assessment_id: culture-evidence
  area: graph
  topic: Author-abstract evidence for the three products
  outcome: supported
  summary: The complete native Amador-Noguez author abstract supports reported culture
    production of acetone, butanol and ethanol. Separately read publisher-rendered
    Methods/Results do not become native full-text or figure-pixel evidence. Detailed
    flux and a fixed ratio remain outside the graph.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-3
- assessment_id: scope-boundaries
  area: graph
  topic: Alcohol pathways and historical context
  outcome: supported
  summary: Fontaine AdhE2 experiments concern separately bounded alcohologenic conditions.
    They are not substituted for complete ABE chemistry. The graph retains an OPEN
    discussion for alcohol-enzyme steps, regulation and complete pathway flux.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-2
  - source-1
- assessment_id: bounded-completeness
  area: graph
  topic: Representative mechanism and remaining scope
  outcome: supported
  summary: The graph provides a supported representative reaction and separate culture
    context while preserving explicit unresolved upstream, downstream, energetic and
    sequence boundaries. Prior resolved discussions and older organism context are
    not newly validated complete pathways.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-2
  - source-3
  - source-1
- assessment_id: provenance-products
  area: provenance
  topic: Source integrity and exact-source validation
  outcome: supported
  summary: All 13 selected source objects, immutable library metadata and pending
    publication receipts were verified. Complete native-paper reading, abstract-level
    evidence and separately rendered web context remain distinct. Both histories,
    maintained regeneration, focused accession checks and exact-source QC cover the
    change. Drive sharing and independent scientific sign-off are not claimed.
  target_ids:
  - traitmech:000180
  evidence_ids:
  - source-2
  - source-3
  - source-1
findings: []
actions: []
links:
- research/abe-causal-research-2026-12-12.md
- research/abe-causal-sources-2026-12-12.json
- history/records/acetone_butanol_ethanol_fermentation/2026-12-12T025902Z-codex-1ad2c9.yaml
limitations:
- Petersen purified native protein, recombinant E. coli whole-cell gas assays and
  current P23670 reference metadata are separate evidence objects. Only 20 N-terminal
  residues are directly matched; complete historical construct equality is not established.
- The printed Petersen Table 2 unit convention is 14.5 micromoles of CO2 per minute
  averaged over 10 minutes. A previous private transcription was corrected against
  the native page; no conversion to a standard turnover unit is made.
- The Adc reaction is a local contribution to acetone production. Neither universal
  necessity for every solvent, complete butanol/ethanol chemistry, measured ATP production
  nor a fixed product ratio is inferred.
- IPR010451 contains functionally distinct clades and is retained as a boundary check
  rather than exact grounding for the selected functional protein. GO0047602 identifies
  the separate activity.
- Amador culture quotations come from the complete native author abstract. The saved
  web-tool response is a rendered text representation, not native publisher HTML.
  Direct full-text, image and PubMed HTML requests returned failures or challenges;
  no complete native article or figure-pixel assessment is claimed.
- Fontaine AdhE2 experiments concern separately bounded alcohologenic conditions.
  Expression changes, whole-plasmid loss and reported rescue do not establish the
  entire ABE mechanism.
- The glucose identity was inspected as a candidate culture input but is not adopted
  as a graph node. Chemical identities do not establish exact assay speciation, transport
  or quantitative culture yields.
- The prior definition, canonical model-based example and historical resolved discussions
  remain context. They are not newly authenticated complete enzyme mechanisms.
- Selected sources have durable local objects and pending publication receipts. No
  remote-catalog absence, successful Drive sharing, paid research or independent scientific
  sign-off is claimed.
tags:
- microbiology
- fermentation
- abe
- primary-evidence
```
