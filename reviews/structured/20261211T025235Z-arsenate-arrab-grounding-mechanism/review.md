# ANA-3 ArrAB respiration has corrected identities and primary causal support

- Review: 20261211T025235Z-arsenate-arrab-grounding-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T01:50:01Z
- Finished UTC: 2026-12-11T02:52:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The bounded ArrAB reaction is supported by component biochemistry, nonpolar deletions with cognate rescue and whole-cell growth/speciation. Exact activity and subunit-family corrections repair semantic errors; this is not exhaustive coverage of respiratory electron transfer.

## Scope And Provenance

All six nodes, six edges, two protein examples, canonical example, record evidence and changed discussions in the applied ANA-3 mechanism.

Selection: Existing microbiology mechanism selected for source and identity correction, independently of its previous MECHANISTIC label.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b778b395e39cce43bf8b9cf7241493903ceb8785.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000195 | data/traits/metabolism/arsenate_respiration.yaml | maintained | arsenate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-graphs | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-graph-protein-taxa | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-predicate-domains | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-snippets | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-uniprot | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| ground-nodes | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| ground-predicates | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-proposals | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| check-biolink-coverage | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| gen-pages | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| gen-priority-dashboard | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| gen-discussions-data | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| validate-history | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| validate-products | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| audit-writers | passed | True | traitmech:000195 | Maintained command passed; source-based scientific assessment is separate from structural validity. |
| qc | passed | True | traitmech:000195 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000195 | Public input hashes match committed blobs; private originals remain separately hash-pinned. |
| source-canary | passed | True | traitmech:000195 | Thirteen excerpts match the original primary papers. Schema, graphs, predicates, snippet rules, protein coverage and grounding canaries passed. |
| derived-products | passed | True | traitmech:000195 | Search entry equals the applied record and rendered scientific graph fields agree. Other changed pages contain timestamp changes only. |

## Scientific And Domain Assessments

### Edges 0–1 and ArrA/ArrB nodes

graph: supported. Targets: traitmech:000195.

Coexpressed recombinant ArrAB has much greater arsenate-dependent dye turnover than separately expressed or subsequently mixed components. Partial mass spectrometry and purification identify both subunits. Actual 2008 Figures 4/6 were inspected; low positive individual-subunit bars contradict absolute no-activity wording, so neither an absolute-zero threshold nor isolated sufficiency is asserted. Deletion/rescue supplies complementary component evidence.

### Edges 2–3 and arsenic pools

graph: supported. Targets: traitmech:000195.

Whole-cell HPLC demonstrates As(V) loss and As(III) accumulation with anaerobic growth; purified-enzyme methyl-viologen oxidation is an indirect readout. The measured aqueous pools are not assigned single protonation states. The generic activity identity does not itself establish reduction direction, which comes from the primary experiments.

### Edges 4–5 and canonical example

graph: supported. Targets: traitmech:000195.

In-frame nonpolar arrA/arrB deletions lose growth with arsenate and regain growth with cognate genes; vector controls and retained other-acceptor phenotypes support conditional causal dependence. Actual genetic Figure 2 has differing rescue kinetics, not identical rescue. The canonical example is unmodified ANA-3 at 30 C with 20 mM lactate/10 mM arsenate; DAPI and HPLC accompany growth. Recombinant hosts and polar arsB/arsC mutants remain distinct.

### Constructs, controls and interpretation limits

scope: supported. Targets: traitmech:000195.

The 2008 C43 expression constructs distinguish ArrA lacking 41 native residues and full-length ArrB, with construct-dependent fusion-tag cleavage. Reported construct sequencing and mass-spectrometric coverage 32%/16% do not certify full experimental-stock sequences. Fractionation markers show imperfect purity. Triplicate assay samples do not establish biological replication; phenotype Figure 2 represents triplicate cultures. Original phenotype Figures 4/5 confirm the stated polar arsB/arsC control scope without turning it into a clean ArsC knockout.

### Two reviewed ANA-3 references

grounding: supported. Targets: traitmech:000195.

Native Q7WTU0 and Q7WTT9 identify the exact ANA-3 source proteins at taxon 94122, entry versions 149/142 and sequence version 1, with primary experimental citation links. They remain subunit references rather than whole-complex identifiers; expression hosts and mutant strains are not substituted for the source taxon.

### Molecular function and separate family identifiers

grounding: supported. Targets: traitmech:000195.

Native OLS confirms GO:0030631 is pyrrolysine incorporation and GO:0030611 is active arsenate reductase molecular function. InterPro IPR053686/053684 are distinct ArrA/ArrB subunit families. Unreviewed machine-generated family prose supplies no causal proof. The ChEBI candidates identify neutral arsenic acid and fully deprotonated arsenite rather than the measured pools. Historical resolution text is retained with an appended correction.

### Excluded kinetic and phenotype quantities

evidence: supported. Targets: traitmech:000195.

Bounded 2018 Tavily text revises older kinetic conditions and phosphate effects, so older constants and substrate exclusivity are not adopted. The 2018 actual figures/SI Methods were not inspected; no new edge relies solely on this extraction. The phenotype paper contains generation-time/cell-density wording conflicts, and no disputed numerical value becomes a graph claim.

### Selected originals, retained limits and history

provenance: supported. Targets: traitmech:000195.

Eighteen source hashes and thirteen exact excerpts are retained. Three original primary papers, all main tables/captions and six selected original figures supplied the inspected evidence. Tool-rendered 2018 text remains labelled, failed responses supply no evidence, and pending publication is not reported as shared. Guarded writer, per-record event and append-only Codex history accompany the change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.1834303100; https://pmc.ncbi.nlm.nih.gov/articles/PMC196913/ | supports | Original main text, Methods, Table1 and captions read; actual Figure2 separately inspected. Nonpolar deletion/cognate rescue with vector controls. Different rescue kinetics and assay-sample replication retained. |
| source-2 | doi:10.1128/JB.01110-07; https://pmc.ncbi.nlm.nih.gov/articles/PMC2223751/ | supports | Original main scientific text, tables and all captions read; actual Figures4/6 separately inspected. Native localization, recombinant constructs, partial mass-spectrometric coverage and coexpression activity; low positive individual-subunit bars retained despite no-activity prose. Other figures and supplementary alignment uninspected. |
| source-3 | doi:10.1128/AEM.69.5.2800-2809.2003; https://pmc.ncbi.nlm.nih.gov/articles/PMC154534/ | supports | Original main scientific text, tables and all captions read; actual Figures2/4/5 separately inspected. Wild-type growth/speciation, whole-cell lactate coupling and explicitly polar arsB/arsC controls. Quantitative wording conflicts not adopted. |
| source-4 | source:uniprot:Q7WTU0-json; https://rest.uniprot.org/uniprotkb/Q7WTU0.json | context_only | Native reviewed ANA-3 accession, taxon94122, entry/sequence versions, gene/protein labels and primary literature links checked. A source-protein reference, not proof of full experimental-stock sequence identity. |
| source-5 | source:uniprot:Q7WTT9-json; https://rest.uniprot.org/uniprotkb/Q7WTT9.json | context_only | Native reviewed ANA-3 accession, taxon94122, entry/sequence versions, gene/protein labels and primary literature links checked. A source-protein reference, not proof of full experimental-stock sequence identity. |
| source-6 | source:interpro:IPR053686-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053686/ | context_only | Native exact identity, taxon, entry/sequence versions and primary citation links checked. InterPro identifies ArrA subunit family rather than the entire complex; its unreviewed machine-generated description is excluded as mechanism evidence. |
| source-7 | source:interpro:IPR053684-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053684/ | context_only | Native family identity identifies the ArrB subunit; machine-generated descriptive prose is excluded. |
| source-8 | source:ols:GO0030631-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0030631 | context_only | Native active GO identity is pyrrolysine incorporation, demonstrating the former graph grounding mismatch. |
| source-9 | source:pmc:PMC196913-fig2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bd18/196913/79124c23951c/pq1834303002.jpg | supports | Original genetic Figure2 visually inspected with caption: deletion loss and cognate rescue, vector-only controls and differing rescue kinetics. |
| source-10 | source:pmc:PMC2223751-f4-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d3c9/2223751/14d4d33869dd/zjb0010874220004.jpg | supports | Original figure visually inspected with retained caption. No densitometry, raw-data reanalysis or unreported detection threshold; text/figure discrepancies remain explicit. |
| source-11 | source:pmc:PMC2223751-f6-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d3c9/2223751/181091a7989a/zjb0010874220006.jpg | supports | Original figure visually inspected with retained caption. No densitometry, raw-data reanalysis or unreported detection threshold; text/figure discrepancies remain explicit. |
| source-12 | source:pmc:PMC154534-f2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/175f/154534/e02bb391b94c/am0531851002.jpg | supports | Original figure visually inspected with retained caption. No densitometry, raw-data reanalysis or unreported detection threshold; text/figure discrepancies remain explicit. |
| source-13 | source:pmc:PMC154534-f4-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/175f/154534/1c9b40546071/am0531851004.jpg | supports | Original figure visually inspected with retained caption. No densitometry, raw-data reanalysis or unreported detection threshold; text/figure discrepancies remain explicit. |
| source-14 | source:pmc:PMC154534-f5-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/175f/154534/4739fc255907/am0531851005.jpg | supports | Original figure visually inspected with retained caption. No densitometry, raw-data reanalysis or unreported detection threshold; text/figure discrepancies remain explicit. |
| source-15 | source:ols:GO0030611-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0030611 | context_only | Native label/definition, molecular-function namespace and active status checked. GO equation convention does not establish physiological direction. |
| source-16 | source:tavily:PMC6140538-extract; https://pmc.ncbi.nlm.nih.gov/articles/PMC6140538/ | context_only | CBORG Tavily-rendered primary text, not original HTML. Main Results/Discussion, tables and captions read; actual figures and SI Methods uninspected. Context for revised kinetics and excluded speculative steps; no new edge rests solely on this extraction. |
| source-17 | source:chebi:CHEBI29866-html; https://www.ebi.ac.uk/chebi/CHEBI:29866 | context_only | Reused checked native identity: neutral arsenic acid or fully deprotonated arsenite, rejected as an exact grounding for measured aqueous oxidation-state pools. |
| source-18 | source:chebi:CHEBI18231-html; https://www.ebi.ac.uk/chebi/CHEBI:18231 | context_only | Reused checked native identity: neutral arsenic acid or fully deprotonated arsenite, rejected as an exact grounding for measured aqueous oxidation-state pools. |

## Limits And Additional Notes

- Author self-review, without independent sign-off or mapping-status promotion.
- Native electron donors, membrane contacts, transport, proton translocation and ATP yield remain unreviewed extensions.
- Actual 2018 figures and detailed SI Methods were unavailable; its tool-rendered text is context only.
- Other original 2008 figures, supplementary alignment and phenotype Figures 1/3 were not inspected.
- No full raw-data reanalysis, unreported detection threshold or complete experimental-stock sequence certification.
- Source text/figure and kinetic-condition discrepancies remain explicit; disputed quantities are excluded.
- Library pending/queued states do not establish completed Drive publication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T025235Z-arsenate-arrab-grounding-mechanism
kind: record
repository: culturebotai/TraitMech
title: ANA-3 ArrAB respiration has corrected identities and primary causal support
started_at: '2026-12-11T01:50:01Z'
finished_at: '2026-12-11T02:52:35Z'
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
summary: The bounded ArrAB reaction is supported by component biochemistry, nonpolar
  deletions with cognate rescue and whole-cell growth/speciation. Exact activity and
  subunit-family corrections repair semantic errors; this is not exhaustive coverage
  of respiratory electron transfer.
source:
  git_revision: b778b395e39cce43bf8b9cf7241493903ceb8785
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 444f2c3ca5a479655d019c86dfe356f0c2ae425a287f99a5a21a9f571a78d631
    role: context
  - path: app/dashboard/priority.json
    sha256: 8e8c80a1cb470d4a8ce4a8d4f0e2d27286a0f7e9829673a808994529b59046c7
    role: context
  - path: app/discussions/data.js
    sha256: 00c29f595a28e47ef9315fc9dcc6ef51d8dab38d4e42feedf3082c971b72d5d0
    role: context
  - path: conf/trait_priority.yaml
    sha256: ec041710b63331902ac2730fe2b0d8d2b2d28626933b56fe8441407b26b218d0
    role: context
  - path: data/traits/metabolism/arsenate_respiration.yaml
    sha256: 8e97c64047fb43e89071552b23187bde519a81af4b18342adc512a203f6f7ebe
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
  - path: history/records/arsenate_respiration/2026-12-11T022424Z-codex-28e63c.yaml
    sha256: a16ba0db3fc1aa667bf3a3f2273f1aba424a35a364927688c5b287bbabdf850a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 6b29c91d1008eefcc4d87fbf1eb3c9f290d308f813d5f7d14a5a3eaf97826d3e
    role: context
  - path: pages/traits/metabolism/arsenate_respiration.html
    sha256: c0d2a13b6524dcc56ed8e64063ad49a44eb83b4007d6cfacb5c6267328984562
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7f0907acf86728399c13caca4aa3b8ae38dbc71d6a3035b79b50c053293b8701
    role: context
  - path: research/arsenate-respiration-causal-research-2026-12-11.md
    sha256: 09596e407420dab16937017ef3d870468a23a4abec2faa4c7206557e62c0ada1
    role: context
  - path: research/arsenate-respiration-causal-sources-2026-12-11.json
    sha256: abacb2db9704914215a713080cc6eb2e31d0683a78241275a508147e47761927
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000195
  label: arsenate respiration
  path: data/traits/metabolism/arsenate_respiration.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/arsenate_respiration.yaml
    role: authoritative trait record
scope:
  description: All six nodes, six edges, two protein examples, canonical example,
    record evidence and changed discussions in the applied ANA-3 mechanism.
  selection: Existing microbiology mechanism selected for source and identity correction,
    independently of its previous MECHANISTIC label.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000195
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Physiological donor chain, transport, ATP yield, other organisms and ArsC
      detoxification mechanisms
    reason: Outside the bounded ArrAB graph; no exhaustive pathway coverage claimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-uniprot --merge-existing --accession Q7WTU0,Q7WTT9
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed; source-based scientific assessment is separate
    from structural validity.
  target_ids:
  - traitmech:000195
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000195
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match committed blobs; private originals remain separately
    hash-pinned.
  target_ids:
  - traitmech:000195
  command: uv run python .temp/causal-20261210/inspect_arsenate_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Thirteen excerpts match the original primary papers. Schema, graphs, predicates,
    snippet rules, protein coverage and grounding canaries passed.
  target_ids:
  - traitmech:000195
  command: uv run --with beautifulsoup4 python .temp/causal-20261210/check_arsenate_draft.py
    --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the applied record and rendered scientific graph fields
    agree. Other changed pages contain timestamp changes only.
  target_ids:
  - traitmech:000195
  command: uv run python .temp/causal-20261210/verify_arsenate_products.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.1834303100
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC196913/
  accessed_at: '2026-12-11T01:53:55Z'
  support: supports
  summary: Original main text, Methods, Table1 and captions read; actual Figure2 separately
    inspected. Nonpolar deletion/cognate rescue with vector controls. Different rescue
    kinetics and assay-sample replication retained.
  snapshot_sha256: e42d76cd51fd487a798b2fd7fc7d1553b8accb3594d0c04052ce2337b86ae565
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/JB.01110-07
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2223751/
  accessed_at: '2026-12-11T02:04:23Z'
  support: supports
  summary: Original main scientific text, tables and all captions read; actual Figures4/6
    separately inspected. Native localization, recombinant constructs, partial mass-spectrometric
    coverage and coexpression activity; low positive individual-subunit bars retained
    despite no-activity prose. Other figures and supplementary alignment uninspected.
  snapshot_sha256: e260fc3e2e65ba8da6a628178271460aab95c11a9c59f785f1eed316869598f3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/AEM.69.5.2800-2809.2003
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC154534/
  accessed_at: '2026-12-11T02:04:24Z'
  support: supports
  summary: Original main scientific text, tables and all captions read; actual Figures2/4/5
    separately inspected. Wild-type growth/speciation, whole-cell lactate coupling
    and explicitly polar arsB/arsC controls. Quantitative wording conflicts not adopted.
  snapshot_sha256: 73288771210ee63b0b17049a0f3927514b6a2920fc4cb00ceb20542a524eddc8
- evidence_id: source-4
  kind: database
  reference: source:uniprot:Q7WTU0-json
  locator: https://rest.uniprot.org/uniprotkb/Q7WTU0.json
  accessed_at: '2026-12-11T01:53:08Z'
  support: context_only
  summary: Native reviewed ANA-3 accession, taxon94122, entry/sequence versions, gene/protein
    labels and primary literature links checked. A source-protein reference, not proof
    of full experimental-stock sequence identity.
  snapshot_sha256: 635321ecab6d49b829e6d0b200ce0eb0388ec7fd0b56c1dd763530d9f3a2d978
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q7WTT9-json
  locator: https://rest.uniprot.org/uniprotkb/Q7WTT9.json
  accessed_at: '2026-12-11T01:53:54Z'
  support: context_only
  summary: Native reviewed ANA-3 accession, taxon94122, entry/sequence versions, gene/protein
    labels and primary literature links checked. A source-protein reference, not proof
    of full experimental-stock sequence identity.
  snapshot_sha256: 0602829e1a655d6ff6290c41c307953435344d1e20b8a2a5bad822b52abd50c9
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR053686-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053686/
  accessed_at: '2026-12-11T01:55:01Z'
  support: context_only
  summary: Native exact identity, taxon, entry/sequence versions and primary citation
    links checked. InterPro identifies ArrA subunit family rather than the entire
    complex; its unreviewed machine-generated description is excluded as mechanism
    evidence.
  snapshot_sha256: faf80d13cbbb93acb619539d9e7090f39b632006f33cf3eac295c45a5602e1f9
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR053684-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR053684/
  accessed_at: '2026-12-11T02:06:00Z'
  support: context_only
  summary: Native family identity identifies the ArrB subunit; machine-generated descriptive
    prose is excluded.
  snapshot_sha256: 7e3217f25af96f650d938d3696cb0dc5940a36030de6163a2fecf50b17fe1a4b
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0030631-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0030631
  accessed_at: '2026-12-11T02:06:00Z'
  support: context_only
  summary: Native active GO identity is pyrrolysine incorporation, demonstrating the
    former graph grounding mismatch.
  snapshot_sha256: 3a3b9a5ebe7fc1f3bdcec3a25157ba54f7cb86ff8bb827842e37d24cc415a759
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:PMC196913-fig2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/bd18/196913/79124c23951c/pq1834303002.jpg
  accessed_at: '2026-12-11T01:57:23Z'
  support: supports
  summary: 'Original genetic Figure2 visually inspected with caption: deletion loss
    and cognate rescue, vector-only controls and differing rescue kinetics.'
  snapshot_sha256: b1d9072353ac4096f28e9e166a6829c2bc18f96fedcad4767bcfd2f0344ff459
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC2223751-f4-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d3c9/2223751/14d4d33869dd/zjb0010874220004.jpg
  accessed_at: '2026-12-11T02:09:31Z'
  support: supports
  summary: Original figure visually inspected with retained caption. No densitometry,
    raw-data reanalysis or unreported detection threshold; text/figure discrepancies
    remain explicit.
  snapshot_sha256: 48098db7075bdd082860f51744cfb26c644f77b925f153506bdc2861f53f1526
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:PMC2223751-f6-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d3c9/2223751/181091a7989a/zjb0010874220006.jpg
  accessed_at: '2026-12-11T02:09:31Z'
  support: supports
  summary: Original figure visually inspected with retained caption. No densitometry,
    raw-data reanalysis or unreported detection threshold; text/figure discrepancies
    remain explicit.
  snapshot_sha256: e74283784de28ade194b033762a5d6b92b0c3b50ac9ec44b43568dde3ed55306
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:PMC154534-f2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/175f/154534/e02bb391b94c/am0531851002.jpg
  accessed_at: '2026-12-11T02:09:42Z'
  support: supports
  summary: Original figure visually inspected with retained caption. No densitometry,
    raw-data reanalysis or unreported detection threshold; text/figure discrepancies
    remain explicit.
  snapshot_sha256: e26ccbf0ad6a040d49c9a7855ef002ba046469fd33a9205358b16ce6f4155bbe
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC154534-f4-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/175f/154534/1c9b40546071/am0531851004.jpg
  accessed_at: '2026-12-11T02:09:42Z'
  support: supports
  summary: Original figure visually inspected with retained caption. No densitometry,
    raw-data reanalysis or unreported detection threshold; text/figure discrepancies
    remain explicit.
  snapshot_sha256: 11c5e8791a2bb6ee7333f855168cc14297f86c7fd33522fbccaf3031e4b388e4
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:PMC154534-f5-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/175f/154534/4739fc255907/am0531851005.jpg
  accessed_at: '2026-12-11T02:10:46Z'
  support: supports
  summary: Original figure visually inspected with retained caption. No densitometry,
    raw-data reanalysis or unreported detection threshold; text/figure discrepancies
    remain explicit.
  snapshot_sha256: e9ab553e4fca2c2b268da55694ba4438cca7df00974b343e3c589061d32d0eff
- evidence_id: source-15
  kind: database
  reference: source:ols:GO0030611-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0030611
  accessed_at: '2026-12-11T02:10:46Z'
  support: context_only
  summary: Native label/definition, molecular-function namespace and active status
    checked. GO equation convention does not establish physiological direction.
  snapshot_sha256: e8fc82807670556802466aff3143798fb9514f283ba6c28dd577de4339040ada
- evidence_id: source-16
  kind: primary_source
  reference: source:tavily:PMC6140538-extract
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6140538/
  accessed_at: '2026-12-11T02:03:12Z'
  support: context_only
  summary: CBORG Tavily-rendered primary text, not original HTML. Main Results/Discussion,
    tables and captions read; actual figures and SI Methods uninspected. Context for
    revised kinetics and excluded speculative steps; no new edge rests solely on this
    extraction.
  snapshot_sha256: 9c50bbb741a7596df52f033b2986897184639b8ab96167776189e8459beea9ce
- evidence_id: source-17
  kind: database
  reference: source:chebi:CHEBI29866-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:29866
  accessed_at: '2026-12-11T01:41:35Z'
  support: context_only
  summary: 'Reused checked native identity: neutral arsenic acid or fully deprotonated
    arsenite, rejected as an exact grounding for measured aqueous oxidation-state
    pools.'
  snapshot_sha256: 4f4f898cf5c5d34c7f0460821146f4abce9e4d3bf21b8e5a2d1872da05ee65b3
- evidence_id: source-18
  kind: database
  reference: source:chebi:CHEBI18231-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:18231
  accessed_at: '2026-12-11T01:41:37Z'
  support: context_only
  summary: 'Reused checked native identity: neutral arsenic acid or fully deprotonated
    arsenite, rejected as an exact grounding for measured aqueous oxidation-state
    pools.'
  snapshot_sha256: e31609e1c643d3bbb8bc8a52d3f1aef92f91b0814ada5d00f864544707c33992
assessments:
- assessment_id: components
  area: graph
  topic: Edges 0–1 and ArrA/ArrB nodes
  outcome: supported
  summary: Coexpressed recombinant ArrAB has much greater arsenate-dependent dye turnover
    than separately expressed or subsequently mixed components. Partial mass spectrometry
    and purification identify both subunits. Actual 2008 Figures 4/6 were inspected;
    low positive individual-subunit bars contradict absolute no-activity wording,
    so neither an absolute-zero threshold nor isolated sufficiency is asserted. Deletion/rescue
    supplies complementary component evidence.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-2
  - source-1
- assessment_id: reaction-direction
  area: graph
  topic: Edges 2–3 and arsenic pools
  outcome: supported
  summary: Whole-cell HPLC demonstrates As(V) loss and As(III) accumulation with anaerobic
    growth; purified-enzyme methyl-viologen oxidation is an indirect readout. The
    measured aqueous pools are not assigned single protonation states. The generic
    activity identity does not itself establish reduction direction, which comes from
    the primary experiments.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-2
  - source-3
- assessment_id: causal-phenotype
  area: graph
  topic: Edges 4–5 and canonical example
  outcome: supported
  summary: In-frame nonpolar arrA/arrB deletions lose growth with arsenate and regain
    growth with cognate genes; vector controls and retained other-acceptor phenotypes
    support conditional causal dependence. Actual genetic Figure 2 has differing rescue
    kinetics, not identical rescue. The canonical example is unmodified ANA-3 at 30
    C with 20 mM lactate/10 mM arsenate; DAPI and HPLC accompany growth. Recombinant
    hosts and polar arsB/arsC mutants remain distinct.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-1
  - source-3
- assessment_id: experimental-boundaries
  area: scope
  topic: Constructs, controls and interpretation limits
  outcome: supported
  summary: The 2008 C43 expression constructs distinguish ArrA lacking 41 native residues
    and full-length ArrB, with construct-dependent fusion-tag cleavage. Reported construct
    sequencing and mass-spectrometric coverage 32%/16% do not certify full experimental-stock
    sequences. Fractionation markers show imperfect purity. Triplicate assay samples
    do not establish biological replication; phenotype Figure 2 represents triplicate
    cultures. Original phenotype Figures 4/5 confirm the stated polar arsB/arsC control
    scope without turning it into a clean ArsC knockout.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-2
  - source-3
  - source-1
- assessment_id: protein-identity
  area: grounding
  topic: Two reviewed ANA-3 references
  outcome: supported
  summary: Native Q7WTU0 and Q7WTT9 identify the exact ANA-3 source proteins at taxon
    94122, entry versions 149/142 and sequence version 1, with primary experimental
    citation links. They remain subunit references rather than whole-complex identifiers;
    expression hosts and mutant strains are not substituted for the source taxon.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-4
  - source-5
  - source-2
- assessment_id: identity-corrections
  area: grounding
  topic: Molecular function and separate family identifiers
  outcome: supported
  summary: Native OLS confirms GO:0030631 is pyrrolysine incorporation and GO:0030611
    is active arsenate reductase molecular function. InterPro IPR053686/053684 are
    distinct ArrA/ArrB subunit families. Unreviewed machine-generated family prose
    supplies no causal proof. The ChEBI candidates identify neutral arsenic acid and
    fully deprotonated arsenite rather than the measured pools. Historical resolution
    text is retained with an appended correction.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-15
  - source-17
  - source-18
- assessment_id: conflicting-source-claims
  area: evidence
  topic: Excluded kinetic and phenotype quantities
  outcome: supported
  summary: Bounded 2018 Tavily text revises older kinetic conditions and phosphate
    effects, so older constants and substrate exclusivity are not adopted. The 2018
    actual figures/SI Methods were not inspected; no new edge relies solely on this
    extraction. The phenotype paper contains generation-time/cell-density wording
    conflicts, and no disputed numerical value becomes a graph claim.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-16
  - source-2
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Selected originals, retained limits and history
  outcome: supported
  summary: Eighteen source hashes and thirteen exact excerpts are retained. Three
    original primary papers, all main tables/captions and six selected original figures
    supplied the inspected evidence. Tool-rendered 2018 text remains labelled, failed
    responses supply no evidence, and pending publication is not reported as shared.
    Guarded writer, per-record event and append-only Codex history accompany the change.
  target_ids:
  - traitmech:000195
  evidence_ids:
  - source-2
  - source-3
  - source-1
  - source-16
findings: []
actions: []
links:
- research/arsenate-respiration-causal-research-2026-12-11.md
- research/arsenate-respiration-causal-sources-2026-12-11.json
- history/records/arsenate_respiration/2026-12-11T022424Z-codex-28e63c.yaml
limitations:
- Author self-review, without independent sign-off or mapping-status promotion.
- Native electron donors, membrane contacts, transport, proton translocation and ATP
  yield remain unreviewed extensions.
- Actual 2018 figures and detailed SI Methods were unavailable; its tool-rendered
  text is context only.
- Other original 2008 figures, supplementary alignment and phenotype Figures 1/3 were
  not inspected.
- No full raw-data reanalysis, unreported detection threshold or complete experimental-stock
  sequence certification.
- Source text/figure and kinetic-condition discrepancies remain explicit; disputed
  quantities are excluded.
- Library pending/queued states do not establish completed Drive publication.
tags:
- microbiology
- arsenate-respiration
- causal-graphs
- primary-evidence
```
