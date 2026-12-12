# Methanogenesis: terminal MCR reaction and bounded source claims

- Review: 20261212T072647Z-methanogenesis-terminal-reaction-and-evidence
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T06:43:42Z
- Finished UTC: 2026-12-12T07:26:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Replace the broad composite with a directly supported terminal methane-forming reaction; correct the prior interpretation of a sulfite-reductase study as exact McrA preparation evidence.

## Scope And Provenance

All seven nodes and six edges of methanogenesis_c1_reduction, its one component reference and bounded canonical example, corrected record-level evidence, source provenance and generated products. The preserved definition is inspected for boundaries but is not fully reauthenticated.

Selection: Existing microbial methanogenesis parent and its terminal enzyme mechanism; checked retained sources, native identifiers and primary text representations.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2ada518003c24ef39ce45f49552c8cadeaf8e24a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000844 | data/traits/metabolism/methanogenesis.yaml | maintained | Methanogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000844 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000844 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000844 | All declared public inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | METPO:1000844 | Rendered graph and search entry match the record; unrelated protein-use metadata is preserved. |
| source-canary | passed | True | METPO:1000844 | Ten excerpts match retained representations with case-sensitive normalization; graph, predicate, snippet and discussion-anchor checks have no findings. |
| native-identities | passed | True | METPO:1000844 | Reference atoms and charge balance; complex, function, chemicals and component references have inspected native identities. Definition verification is explicitly partial. |
| focused-uniprot | passed | True | METPO:1000844 | One P11558 reference use passes with zero findings, without asserting exact historical sequence or isoform authentication. |

## Scientific And Domain Assessments

### Distinct enzyme and activity

graph: supported. Targets: METPO:1000844.

The GO:0044674 complex catalyzes GO:0050524 activity. P11558 is an alpha component, not the whole enzyme or exact historical assayed isoform. The primary enzyme study supports catalysis under its activation and assay conditions.

### Two chemically distinct substrates

graph: supported. Targets: METPO:1000844.

The activity has methyl-CoM and thiol-bearing CoB inputs, distinct from free CoM. Productive methyl-CoM-first and unproductive CoB-first binding are assay observations, not a complete universal mechanism.

### Measured methane and assigned heterodisulfide

graph: supported. Targets: METPO:1000844.

Methane is measured by GC separately from radiolabeled methyl-CoM disappearance. The paper assigns mixed disulfide as coproduct; independent recovery and full conversion are not inferred from endpoint-normalized methane percentages. The two output edges preserve that distinction.

### Contribution of the terminal reaction

graph: supported. Targets: METPO:1000844.

The activity contributes to the classical methane-producing metabolism without a measured complete upstream route or native ATP-conservation claim. Artificial activation/recycling and unresolved elementary chemistry remain outside the graph.

### Source-linked component and corrected prior interpretation

provenance: supported. Targets: METPO:1000844.

Johnson identifies Fsr/MJ0870 by proteomics and reports culture methane; provisional MCR/MRT bands do not authenticate the prior exact Q58256 preparation claim. Q58256 remains a valid current reference. P11558 supplies a bounded donor-linked example without exact sequence authentication.

### Preserved classical scope and unresolved broader mapping

identity: supported. Targets: METPO:1000844.

The Shima author abstract supports hydrogenotrophic/anoxic context. Native GO:0015948 describes methane formation more broadly. The definition and exact synonym/xref fields are preserved, with full-source reconciliation explicitly left OPEN rather than newly authenticated.

### Balanced reference forms

grounding: supported. Targets: METPO:1000844.

The chosen reactants and products balance C14H26NO10PS3 at charge minus four. This verifies reference identities, not measured assay speciation or yield. F430 compound identity is distinct from activation state; no exact catalytic metal-state node is introduced.

### Source access and exact-source validation

provenance: supported. Targets: METPO:1000844.

Thirteen selected originals, immutable records and local pending receipts have checked hashes. Ten excerpts match retained representations. Guarded writing, history, regeneration and exact-source QC are complete; successful Drive publication and independent review are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:ols:CHEBI58286-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58286 | context_only | Methyl-CoM monoanion identity for a terminal-reaction input, distinct from free CoM. |
| source-2 | source:ols:CHEBI58411-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58411 | context_only | Mixed CoM/CoB heterodisulfide tetraanion used as the assigned coproduct, not an independently quantified assay yield. |
| source-3 | source:ols:CHEBI58596-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58596 | context_only | Coenzyme-B trianion with retained thiol hydrogen and checked stereochemistry, used as the reference input. |
| source-4 | source:ols:CHEBI16183-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16183 | context_only | Neutral methane reference identity; primary GC evidence supplies the production claim. |
| source-5 | source:ols:GO0044674-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044674 | context_only | Active cellular-component identity of the complete MCR complex, distinct from one alpha component and catalytic function. |
| source-6 | source:web:wongnate2015-jbc-pdf-text-json; https://www.jbc.org/article/S0021925820444023/pdf | supports | Primary terminal MCR reaction, measured methane, binding order and activated-preparation limits. Publisher-derived main text/captions read; original PDF and figure pixels unavailable. |
| source-7 | source:web:johnson2005-jbc-selected-text-json; https://www.jbc.org/article/S0021925819377440/pdf | supports | Targeted primary culture-methane and Fsr-identification text corrects the prior exact-McrA-preparation claim; provisional MCR bands remain distinct from measured Fsr identification. |
| source-8 | source:uniprot:P11558-json; https://rest.uniprot.org/uniprotkb/P11558.json | context_only | Current source-linked M. marburgensis MCR I alpha reference component; not a complete complex or authenticated historical isoform/sequence. |
| source-9 | source:uniprot:Q58256-json; https://rest.uniprot.org/uniprotkb/Q58256.json | context_only | Valid current M. jannaschii alpha reference with similarity-based reaction annotation; context for removing the unsupported experimental-preparation claim. |
| source-10 | source:ols:GO0050524-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050524 | context_only | Active molecular-function identity and reaction definition, distinct from MCR complex and parent process. |
| source-11 | source:ols:GO0015948-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015948 | context_only | Existing parent cross-reference and synonym/definition scope context; no primary physiological inference. |
| source-12 | source:ols:CHEBI28265-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28265 | context_only | Existing F430 chemical identity and metal-state scope context for retiring the separate undifferentiated cofactor node. |
| source-13 | doi:10.1146/annurev-micro-011720-122807; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1146%2Fannurev-micro-011720-122807%22&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Complete native review author abstract supports hydrogenotrophic context only; full review and all broader definition claims are not newly verified. |

## Limits And Additional Notes

- The graph is a terminal enzyme-reaction example, not complete hydrogenotrophic, methyl-substrate or acetoclastic pathway coverage. Omitted biology is not asserted absent.
- The unchanged classical archaeal definition, exact synonyms and GO cross-reference require broader full-source reconciliation. The newly inspected Shima review author abstract verifies only hydrogenotrophic/anoxic context; full review text was not read.
- Wongnate2015 was read as publisher-PDF-derived text/captions, and Johnson2005 as targeted publisher-derived text. Original PDF files, figure pixels, raw measurements and supplements were unavailable. Bibliography entries are not independently verified sources.
- Measured methane, radiolabel-substrate disappearance and assigned heterodisulfide are separate claims. Endpoint-normalized percentages do not establish complete substrate conversion, coproduct recovery or native cellular yield.
- Artificial activation/recycling does not demonstrate native Hdr or ATP conservation. The paper does not resolve competing elementary mechanisms, and the graph encodes no exact enzyme-bound metal-state cycle.
- Current P11558 is a reference alpha component, not the complete complex, an authenticated historic sequence or an unambiguous assayed isoform. Q58256 remains a valid reference; its previous exact-preparation claim is corrected, not its biological existence denied.
- Reference chemical forms balance atoms and charge but do not establish assay protonation, native concentrations or a measured isotope balance. F430 database identity is distinct from a catalytic oxidation state.
- Thirteen selected objects retain verified local originals, immutable records and pending receipts. No successful Drive publication is claimed. Provider retrieval time remains unknown for web text, separate from response capture and library import.
- The record is reviewed by its author without independent or human scientific sign-off. No paid research or delegation was used; the protected spore-germination record and sibling traits remain outside this change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T072647Z-methanogenesis-terminal-reaction-and-evidence
kind: record
repository: culturebotai/TraitMech
title: 'Methanogenesis: terminal MCR reaction and bounded source claims'
started_at: '2026-12-12T06:43:42Z'
finished_at: '2026-12-12T07:26:47Z'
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
summary: Replace the broad composite with a directly supported terminal methane-forming
  reaction; correct the prior interpretation of a sulfite-reductase study as exact
  McrA preparation evidence.
source:
  git_revision: 2ada518003c24ef39ce45f49552c8cadeaf8e24a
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
    sha256: 9d27b52376a6b983fa02a4f38aeba5f59ed1a74fed5d4dbe51c9f161c5e1baa6
    role: context
  - path: app/dashboard/priority.json
    sha256: 31c42b352be157ad4ce82e0dd293f445981246cf53098c85a165663b2cceb0eb
    role: context
  - path: app/discussions/data.js
    sha256: b4c6a7125d219285b6d1fc80ecf404eccba8b56179dd13502638e83cd12ebbcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: e7fd45db3720209fac56f63f3e67a52c35b976bd50f1557e2016b2b748d82401
    role: context
  - path: data/traits/metabolism/methanogenesis.yaml
    sha256: 04b1ae36c4e95c4cc25281b4f72db71773c1782d1f169ef22464f383f0171a86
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/methanogenesis/2026-12-12T070044Z-codex-5dd0be.yaml
    sha256: d24944c87aaab1c62a82261f1de6d816199e72641911ea4d8757fb5c59f8243b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 7de34448db6aec5c2412fec0818a9a2bbf631dcffedef1a56f309baf8a918ac0
    role: context
  - path: pages/browse.html
    sha256: 176fb8a1e4f8633cfc18d17008c139cd6a0936abf39153537136eda4a2ede539
    role: context
  - path: pages/category/metabolism.html
    sha256: 9d8124dfa99117b1de268693dfd2dfb2921fd68f63aacf81b4cc81bc06b7c1a7
    role: context
  - path: pages/data/traits.json
    sha256: ef8813af6ea0a3df626e3f5323fa05408ddb6f7b10b4601f3ee3a33d0039109b
    role: context
  - path: pages/traits/metabolism/methanogenesis.html
    sha256: 83db0bbe77e6ec2c02b7d7de3253380740c48ac10c3c3f3265dd34dc1b0b03dd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 71c323fba6074e2d31477b56df4ce12a443c6b2aa7607af1427a199d7719df51
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: cbda1a8152126e168a12072b00125c9a6ddf75935b440e63b1ac0d486053537c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0213196cf5a29f4e0132bc69a19e302fb8182229ef58726530bdaa41547d5b80
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 62435222383e28c54f392b298bc685fac9d22e29c34c59cc991a9093d63f0c17
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 26e0a616b3c7a6b0272bb8ce3e626c107c3378417abe2ed955c1aee35a2c0a9a
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9695fd08903f64ad934d65580f9236bc6648fc616fa83c1888362a377e19ecc4
    role: context
  - path: research/methane-parent-causal-research-2026-12-12.md
    sha256: 33f9336c3094ffcef4ba647f92294bc3c1ed37a75b3e62afd82f68adda06d915
    role: context
  - path: research/methane-parent-causal-sources-2026-12-12.json
    sha256: 55ee1cf128e8029202b448e9f114f0b2bb0455a183a77ca426d4b00332ddd6e0
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: research/traits/metabolism/methanogenesis-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: dadd457f5e251af8e30432208ea6b4c875e600bd200aa8373ce2a18844cdb0b0
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: METPO:1000844
  path: data/traits/metabolism/methanogenesis.yaml
  label: Methanogenesis
  kind: maintained
  ownership_note: Authorized parent causal-graph curation through the maintained guarded
    writer; child records and upstream ontologies are separate owners.
scope:
  description: All seven nodes and six edges of methanogenesis_c1_reduction, its one
    component reference and bounded canonical example, corrected record-level evidence,
    source provenance and generated products. The preserved definition is inspected
    for boundaries but is not fully reauthenticated.
  selection: Existing microbial methanogenesis parent and its terminal enzyme mechanism;
    checked retained sources, native identifiers and primary text representations.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000844
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Full-source definition and GO mapping reconciliation
    reason: The unchanged classical definition has only partial newly inspected abstract
      support. The OPEN discussion retains this gap; this is a terminal-graph review.
  - target: Upstream pathways, native energy conservation and exact elementary mechanism
    reason: No complete pathway, Hdr/ATP yield, metal-state cycle or authenticated
      historical stock sequence is established by the bounded evidence.
  - target: Original PDFs, figure pixels, raw measurements and unavailable full review
      text
    reason: Only the explicitly recorded source representations were inspected.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000844
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000844
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public inputs match the exact committed regular-file blobs.
  target_ids:
  - METPO:1000844
  command: uv run --offline python .temp/causal-20261210/inspect_methane_parent_final_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry match the record; unrelated protein-use
    metadata is preserved.
  target_ids:
  - METPO:1000844
  command: uv run --offline python .temp/causal-20261210/verify_methane_parent_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Ten excerpts match retained representations with case-sensitive normalization;
    graph, predicate, snippet and discussion-anchor checks have no findings.
  target_ids:
  - METPO:1000844
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_methane_parent_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Reference atoms and charge balance; complex, function, chemicals and component
    references have inspected native identities. Definition verification is explicitly
    partial.
  target_ids:
  - METPO:1000844
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_methane_parent_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One P11558 reference use passes with zero findings, without asserting exact
    historical sequence or isoform authentication.
  target_ids:
  - METPO:1000844
  command: uv run --offline python .temp/causal-20261210/run_methane_parent_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:ols:CHEBI58286-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58286
  accessed_at: '2026-12-12T05:59:47.416080Z'
  support: context_only
  summary: Methyl-CoM monoanion identity for a terminal-reaction input, distinct from
    free CoM.
  snapshot_sha256: 22ee24f738b7f9a19550bffb853dcf0895b5554956661e76ff34966266b68ff4
- evidence_id: source-2
  kind: database
  reference: source:ols:CHEBI58411-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58411
  accessed_at: '2026-12-12T05:59:47.416080Z'
  support: context_only
  summary: Mixed CoM/CoB heterodisulfide tetraanion used as the assigned coproduct,
    not an independently quantified assay yield.
  snapshot_sha256: be3cd13619a676443a503dbdbee367da85f1ff9158c9adcafff1782fd0679520
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI58596-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58596
  accessed_at: '2026-12-12T05:59:47.416080Z'
  support: context_only
  summary: Coenzyme-B trianion with retained thiol hydrogen and checked stereochemistry,
    used as the reference input.
  snapshot_sha256: ed01771afe75f410de3c08d9308e2cecad4e4de403a92e11715434b8b42e351d
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI16183-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16183
  accessed_at: '2026-12-11T19:43:02.855652Z'
  support: context_only
  summary: Neutral methane reference identity; primary GC evidence supplies the production
    claim.
  snapshot_sha256: 16f58df6e8eb109e9797afd26ebeef8d6ea26086c593ea6163a51178da50f1ad
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0044674-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044674
  accessed_at: '2026-12-11T19:43:02.854502Z'
  support: context_only
  summary: Active cellular-component identity of the complete MCR complex, distinct
    from one alpha component and catalytic function.
  snapshot_sha256: 119fee86945f7b6375bea47cbc22445e10e65424a6212c76208df1f651c49321
- evidence_id: source-6
  kind: primary_source
  reference: source:web:wongnate2015-jbc-pdf-text-json
  locator: https://www.jbc.org/article/S0021925820444023/pdf
  accessed_at: '2026-12-12T05:56:31.686864Z'
  support: supports
  summary: Primary terminal MCR reaction, measured methane, binding order and activated-preparation
    limits. Publisher-derived main text/captions read; original PDF and figure pixels
    unavailable.
  snapshot_sha256: 2b84c9b82b7fa1aaca6945f1925f50c78a51e33514b36ec7b877a42b2482a14a
- evidence_id: source-7
  kind: primary_source
  reference: source:web:johnson2005-jbc-selected-text-json
  locator: https://www.jbc.org/article/S0021925819377440/pdf
  accessed_at: '2026-12-12T06:04:27.002899Z'
  support: supports
  summary: Targeted primary culture-methane and Fsr-identification text corrects the
    prior exact-McrA-preparation claim; provisional MCR bands remain distinct from
    measured Fsr identification.
  snapshot_sha256: b6b21a360d23f11b287e5fcf866eb2f8878496b5d9665081fdc23cd9a7e1bbab
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P11558-json
  locator: https://rest.uniprot.org/uniprotkb/P11558.json
  accessed_at: '2026-12-12T06:13:54.336556Z'
  support: context_only
  summary: Current source-linked M. marburgensis MCR I alpha reference component;
    not a complete complex or authenticated historical isoform/sequence.
  snapshot_sha256: d1881a8fd3070404a43ed4edae52f995f18763cef4cbd744bb0b32c28154827e
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q58256-json
  locator: https://rest.uniprot.org/uniprotkb/Q58256.json
  accessed_at: '2026-12-12T06:20:19.754382Z'
  support: context_only
  summary: Valid current M. jannaschii alpha reference with similarity-based reaction
    annotation; context for removing the unsupported experimental-preparation claim.
  snapshot_sha256: ba2c89f6d088badd4baff9e2b6701836800c9a8ba16cdef16b017d5ceecb0700
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0050524-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050524
  accessed_at: '2026-12-12T06:13:54.336556Z'
  support: context_only
  summary: Active molecular-function identity and reaction definition, distinct from
    MCR complex and parent process.
  snapshot_sha256: a2eb96ba9d6640343957583b3b1642baebd29e8d05176414a72d441811a54af3
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0015948-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015948
  accessed_at: '2026-12-12T06:30:04.379173Z'
  support: context_only
  summary: Existing parent cross-reference and synonym/definition scope context; no
    primary physiological inference.
  snapshot_sha256: a13c03123e914e544d8b5d514c78c53ec3d2cfbea4f33e0ca691b63817e23977
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI28265-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28265
  accessed_at: '2026-12-12T06:41:26.030875Z'
  support: context_only
  summary: Existing F430 chemical identity and metal-state scope context for retiring
    the separate undifferentiated cofactor node.
  snapshot_sha256: abe97c5a947bd75dc75f96acff4adee8430223d2d4662c9c4777d0ceb9afe2d1
- evidence_id: source-13
  kind: authority
  reference: doi:10.1146/annurev-micro-011720-122807
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1146%2Fannurev-micro-011720-122807%22&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T06:13:54.336556Z'
  support: context_only
  summary: Complete native review author abstract supports hydrogenotrophic context
    only; full review and all broader definition claims are not newly verified.
  snapshot_sha256: 388e610ef96967c7abc2a1afb03c578554499431f04b492ef9afc8a8b05eb429
assessments:
- assessment_id: complex-function
  area: graph
  topic: Distinct enzyme and activity
  outcome: supported
  summary: The GO:0044674 complex catalyzes GO:0050524 activity. P11558 is an alpha
    component, not the whole enzyme or exact historical assayed isoform. The primary
    enzyme study supports catalysis under its activation and assay conditions.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-6
  - source-5
  - source-10
  - source-8
- assessment_id: inputs
  area: graph
  topic: Two chemically distinct substrates
  outcome: supported
  summary: The activity has methyl-CoM and thiol-bearing CoB inputs, distinct from
    free CoM. Productive methyl-CoM-first and unproductive CoB-first binding are assay
    observations, not a complete universal mechanism.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-6
  - source-1
  - source-3
- assessment_id: outputs
  area: graph
  topic: Measured methane and assigned heterodisulfide
  outcome: supported
  summary: Methane is measured by GC separately from radiolabeled methyl-CoM disappearance.
    The paper assigns mixed disulfide as coproduct; independent recovery and full
    conversion are not inferred from endpoint-normalized methane percentages. The
    two output edges preserve that distinction.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-6
  - source-4
  - source-2
- assessment_id: reaction-scope
  area: graph
  topic: Contribution of the terminal reaction
  outcome: supported
  summary: The activity contributes to the classical methane-producing metabolism
    without a measured complete upstream route or native ATP-conservation claim. Artificial
    activation/recycling and unresolved elementary chemistry remain outside the graph.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-6
  - source-13
- assessment_id: protein-correction
  area: provenance
  topic: Source-linked component and corrected prior interpretation
  outcome: supported
  summary: Johnson identifies Fsr/MJ0870 by proteomics and reports culture methane;
    provisional MCR/MRT bands do not authenticate the prior exact Q58256 preparation
    claim. Q58256 remains a valid current reference. P11558 supplies a bounded donor-linked
    example without exact sequence authentication.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-7
  - source-6
  - source-9
  - source-8
- assessment_id: identity-boundaries
  area: identity
  topic: Preserved classical scope and unresolved broader mapping
  outcome: supported
  summary: The Shima author abstract supports hydrogenotrophic/anoxic context. Native
    GO:0015948 describes methane formation more broadly. The definition and exact
    synonym/xref fields are preserved, with full-source reconciliation explicitly
    left OPEN rather than newly authenticated.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-13
  - source-11
- assessment_id: reference-chemistry
  area: grounding
  topic: Balanced reference forms
  outcome: supported
  summary: The chosen reactants and products balance C14H26NO10PS3 at charge minus
    four. This verifies reference identities, not measured assay speciation or yield.
    F430 compound identity is distinct from activation state; no exact catalytic metal-state
    node is introduced.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-6
  - source-1
  - source-3
  - source-2
  - source-4
- assessment_id: provenance-products
  area: provenance
  topic: Source access and exact-source validation
  outcome: supported
  summary: Thirteen selected originals, immutable records and local pending receipts
    have checked hashes. Ten excerpts match retained representations. Guarded writing,
    history, regeneration and exact-source QC are complete; successful Drive publication
    and independent review are not claimed.
  target_ids:
  - METPO:1000844
  evidence_ids:
  - source-6
  - source-7
  - source-13
findings: []
actions: []
links:
- research/methane-parent-causal-research-2026-12-12.md
- research/methane-parent-causal-sources-2026-12-12.json
- history/records/methanogenesis/2026-12-12T070044Z-codex-5dd0be.yaml
limitations:
- The graph is a terminal enzyme-reaction example, not complete hydrogenotrophic,
  methyl-substrate or acetoclastic pathway coverage. Omitted biology is not asserted
  absent.
- The unchanged classical archaeal definition, exact synonyms and GO cross-reference
  require broader full-source reconciliation. The newly inspected Shima review author
  abstract verifies only hydrogenotrophic/anoxic context; full review text was not
  read.
- Wongnate2015 was read as publisher-PDF-derived text/captions, and Johnson2005 as
  targeted publisher-derived text. Original PDF files, figure pixels, raw measurements
  and supplements were unavailable. Bibliography entries are not independently verified
  sources.
- Measured methane, radiolabel-substrate disappearance and assigned heterodisulfide
  are separate claims. Endpoint-normalized percentages do not establish complete substrate
  conversion, coproduct recovery or native cellular yield.
- Artificial activation/recycling does not demonstrate native Hdr or ATP conservation.
  The paper does not resolve competing elementary mechanisms, and the graph encodes
  no exact enzyme-bound metal-state cycle.
- Current P11558 is a reference alpha component, not the complete complex, an authenticated
  historic sequence or an unambiguous assayed isoform. Q58256 remains a valid reference;
  its previous exact-preparation claim is corrected, not its biological existence
  denied.
- Reference chemical forms balance atoms and charge but do not establish assay protonation,
  native concentrations or a measured isotope balance. F430 database identity is distinct
  from a catalytic oxidation state.
- Thirteen selected objects retain verified local originals, immutable records and
  pending receipts. No successful Drive publication is claimed. Provider retrieval
  time remains unknown for web text, separate from response capture and library import.
- The record is reviewed by its author without independent or human scientific sign-off.
  No paid research or delegation was used; the protected spore-germination record
  and sibling traits remain outside this change.
tags:
- microbiology
- methanogenesis
- mcr
- primary-evidence
- terminal-reaction
```
