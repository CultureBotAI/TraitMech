# Citrate fermentation: complex cleavage and culture evidence

- Review: 20261212T014623Z-citrate-reaction-and-culture-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T22:59:47Z
- Finished UTC: 2026-12-12T01:46:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate CitE, the mature citrate lyase complex and its balanced cleavage reaction from independent culture-growth observations and regional perturbation.

## Scope And Provenance

One graph with 9 nodes and 9 edges, one checked protein example, qualified primary evidence and canonical note, an OPEN discussion, both histories and affected products.

Selection: Existing microbial fermentation record with 9 verified originals, including checked same-session chemical reuse. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a419ccbccb68ec6b378c198c3f09af0e5fd27c48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000182 | data/traits/metabolism/citrate_fermentation.yaml | maintained | citrate fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000182 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000182 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000182 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000182 | Rendered scientific fields and the search entry equal the record; other page changes are corpus timestamps only. |
| source-canary | passed | True | traitmech:000182 | 12 selected excerpt occurrences match original primary text after Unicode/whitespace normalization, within25 quoted words per paper. The private graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | traitmech:000182 | Selected family, activity, complex where applicable, chemical and current reference identities were checked independently of primary experimental interpretation. |
| focused-uniprot | passed | True | traitmech:000182 | The current reference-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Component, complex and balanced overall cleavage

graph: supported. Targets: traitmech:000182.

Bott1994 sequence and preparation evidence supports CitE as one beta component, separate from mature citrate lyase and overall citrate cleavage. Native extracts, recombinant preparations and commercial enzyme used for activation assays remain distinct.

### Coupled detection and maturation boundaries

graph: supported. Targets: traitmech:000182.

Malate-dehydrogenase/NADH detection follows oxaloacetate and does not make NADH a substrate of citrate cleavage. ATP-dependent activation is not ATP formation. The formal citrate-to-acetate/oxaloacetate reaction conserves atoms and charge without free CoA.

### Independent citrate-growth and regional-perturbation observations

graph: supported. Targets: traitmech:000182.

Chen2009 OD600 and citrate-omission comparisons support bounded culture growth. The regional perturbation affects transport and regulatory context, not an isolated CitE catalytic lesion. No product flux, ATP balance, population prevalence or host-infection mechanism is inferred.

### Source-linked CitE with unresolved historical sequence limits

graph: supported. Targets: traitmech:000182.

P17725 identifies a reviewed beta-subunit reference linked to ATCC13882 and X79817. Its current position216 annotation differs from the historical residue wording; no full construct equality or assigned proteome is claimed.

### Family, complex, activity and chemical separation

grounding: supported. Targets: traitmech:000182.

IPR006475 identifies bacterial CitE, GO0009346 the mature complex and GO0008815 the overall function. Three charged chemical reference forms balance the selected reaction without specifying actual assay protonation, transport or complete flux.

### Representative mechanism and remaining scope

graph: supported. Targets: traitmech:000182.

The graph provides a supported representative reaction and separate culture context while preserving explicit unresolved upstream, downstream, energetic and sequence boundaries. Prior resolved discussions and older organism context are not newly validated complete pathways.

### Source integrity and exact-source validation

provenance: supported. Targets: traitmech:000182.

All 9 originals, immutable library metadata and pending publication receipts were verified. Earlier source reading and selected excerpt checks remain distinct. Both histories, maintained regeneration, focused accession checks and exact-source QC cover the change. Drive sharing and independent scientific sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/j.1365-2958.1994.tb01295.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1365-2958.1994.tb01295.x | supports | All ten scientific pages and the final scan-disclaimer page were visually inspected, alongside extracted text, Figures1-7 and Tables1-2. Visual reading corrected OCR ambiguities in subunit letters, reagent/strain labels and sizes. Raw sequencing files, original earlier studies and unseen data remain unassessed. The licensed PDF stays private. |
| source-2 | doi:10.1186/1471-2180-9-168; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2735749/fullTextXML | supports | All46 main-text/abstract/table/caption blocks and structured table cells assessed. Four figure images and raw data are unassessed. |
| source-3 | source:uniprot:P17725-json; https://rest.uniprot.org/uniprotkb/P17725.json | context_only | Reviewed P17725 entry131/sequence2 is a 289-residue citE beta-subunit reference. Species-level taxon573 is retained; reference comments identify ATCC13882/NBRC13541/NCTC8172 and X79817/CAA56216.1 links Bott1994. CitE is a component of the mature CitDEF citrate-lyase complex, not the complete complex or a standalone citrate-cleaving enzyme. No proteome is assigned. Native metadata marks a position216 N/D conflict, whereas the inspected Bott paper describes a glutamine/glutamate difference; this discrepancy remains unresolved and complete historical sequence equality is not claimed. Conserved Mg-binding sites and broad activity annotations are not treated as new direct measurements. Coupled native/recombinant complex assays and maturation conditions are interpreted from the primary paper separately. |
| source-4 | source:ols:GO0008815-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008815 | context_only | Active molecular function for overall citrate cleavage to acetate and oxaloacetate. This is separate from the CitE beta-subunit identity and ATP-dependent citrate lyase. The overall reaction does not consume NADH or free CoA and does not directly produce ATP; assay NADH belongs to the coupled malate-dehydrogenase readout. |
| source-5 | source:ols:GO0009346-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009346 | context_only | Active cellular-component identity for the bacterial ATP-independent alpha/beta/ACP complex. The complex identity differs from catalytic function and from one subunit. ATP independence of citrate cleavage does not make biosynthetic maturation or ligase-mediated activation ATP-independent; no exact stoichiometry is newly established from this ontology description. |
| source-6 | source:ols:CHEBI16452-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16452 | context_only | Active oxaloacetate(2-) reference, formula C4H2O5 and charge-2. Product identity is consistent with the coupled enzyme assay but does not make NADH a citrate-lyase substrate or prove a complete fermentative carbon balance. |
| source-7 | source:ols:CHEBI16947-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16947 | context_only | Active citrate(3-) reference, formula C6H5O7 and charge-3. Formal identity identifies the selected substrate without claiming measured assay protonation, intracellular concentration, transport specificity or complete physiological flux. |
| source-8 | source:interpro:IPR006475-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006475/ | context_only | Native bacterial citrate-lyase beta-subunit family, narrower than IPR011206. This identifies CitE rather than the complete alpha/beta/ACP holoenzyme. The native description uses free citryl-CoA reaction notation; the selected Bott1994 enzyme system uses a covalently bound ACP prosthetic group. Family and database reaction annotations do not establish free CoA release, ATP formation, complete strain identity or autonomous citrate fermentation. |
| source-9 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active native acetate identity and reference charge/formula rechecked for the citrate reaction or supplied culture substrate. Formal chemical identity does not measure intracellular speciation, transport or complete cellular flux. |

## Limits And Additional Notes

- CitE is one subunit of the mature carrier/alpha/beta complex. Sequence mapping and subunit expression do not establish an autonomously active citrate-cleaving protein.
- Native Klebsiella extracts, recombinant preparations and commercial enzyme used for activation assays are distinct. The selected cleavage assay follows oxaloacetate through added malate dehydrogenase and NADH, not direct quantification of every product.
- The balanced overall cleavage reaction does not consume free CoA or directly produce ATP. Ligase-mediated activation and prosthetic-group maturation are separate, incompletely reconstructed mechanisms.
- P17725 retains species-level taxon573 and source-linked ATCC13882 strain comments, with no proteome assigned. The current position216 N/D conflict and historical residue wording are unresolved; no complete construct alignment is claimed.
- Chen2009 culture OD600, citrate omission and regional-genotype comparisons are separate from direct enzyme, substrate-consumption, product-flux and ATP measurements. The regional perturbation is not a CitE-specific lesion.
- Bott complete text, figures and tables were assessed; Chen main text, tables and captions were assessed, while its figure pixels, supplements and raw data remain unassessed. Earlier complete assessments and current selected-passage verification are distinct.
- No host-infection mechanism or population prevalence estimate is adopted; the Chen source has internally inconsistent cohort counts.
- Uptake, sodium coupling, oxaloacetate decarboxylation, downstream products, energy balance and exact trait ontology identity remain OPEN. Historical Meyer evidence and resolved discussions are preserved rather than newly authenticated.
- Nine originals have verified local objects, metadata and pending publication receipts. No successful Drive sharing is claimed.
- Author self-review is not independent scientific sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T014623Z-citrate-reaction-and-culture-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Citrate fermentation: complex cleavage and culture evidence'
started_at: '2026-12-11T22:59:47Z'
finished_at: '2026-12-12T01:46:23Z'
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
summary: Separate CitE, the mature citrate lyase complex and its balanced cleavage
  reaction from independent culture-growth observations and regional perturbation.
source:
  git_revision: a419ccbccb68ec6b378c198c3f09af0e5fd27c48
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
    sha256: e96f689ba690cc836d0765553b6b84f508fe163fd5987188dcd020efccc0086b
    role: context
  - path: app/dashboard/priority.json
    sha256: 7c4a477f0a92744851c437fada50e0027573a6dde0ec5a8e9fe02b306399cf07
    role: context
  - path: app/discussions/data.js
    sha256: cc5dc552588e49bff0e4375575be29bd693032615ad22831780444e12ab4be82
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/citrate_fermentation.yaml
    sha256: 9462d8a798fe0156ab8d98909d48fe0af5ec1778579c3f7a2d25f58f861ca8c1
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/citrate_fermentation/2026-12-12T012609Z-codex-795b65.yaml
    sha256: eb8b116578c72c71405fedb46bed47a4d4ddeace1740421df26738285d41d761
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: pages/data/traits.json
    sha256: e0d27026a6fb86f7aa9f60e47134cf3a89d44fc6a79eec251059b765f4a1b3bc
    role: context
  - path: pages/traits/metabolism/citrate_fermentation.html
    sha256: 3b6f14cd9957c81ee9ccc0bce9725ec834944b9d91f2ec18d080d04ecc5ed647
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3a6404e37689c2e7d73ede954cc1001f3ac80d594f4f21b2645ac589e47b30a8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6e95a0a618c0c4ad7520deb7ba16655be066a399ab326a2f32923b534668ab1a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: fb4a4b06d5d34a56fa01c351f0f5ea08691ebcf8b4b06f3cfa306cbc5b556043
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4313551567a2b95b3aa10ec57d7cdb97e62a65667156210cc16daabc6260bd42
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f1214c22ee768c58cb4823325fda0d014a22eca53fa92da9329db0f90aaa737e
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4e8e28913ba5bd879574997b2727a9d984b606dad55d00de4f37c8d20592d116
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cbda1feb10c6999a1934bc3b7223a8e890cccbdbc1f97d0e591a3b442d563731
    role: context
  - path: research/citrate-causal-research-2026-12-12.md
    sha256: d9b9c736acbc4523eea1bf84ed1c4ef604ea327fc8b6c14012970dbfd2f3aad4
    role: context
  - path: research/citrate-causal-sources-2026-12-12.json
    sha256: c1aff692d8452b063f8a4f75520ca510a7f92e7d6ce349270a5bdb3f730101d7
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
- target_id: traitmech:000182
  path: data/traits/metabolism/citrate_fermentation.yaml
  label: citrate fermentation
  kind: maintained
  ownership_note: Scoped maintained trait change through the guarded writer, both
    history layers and generated products; no schema or ontology ownership is asserted.
scope:
  description: One graph with 9 nodes and 9 edges, one checked protein example, qualified
    primary evidence and canonical note, an OPEN discussion, both histories and affected
    products.
  selection: Existing microbial fermentation record with 9 verified originals, including
    checked same-session chemical reuse. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000182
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
  - traitmech:000182
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-uniprot --merge-existing --accession P17725
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000182
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000182
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000182
  command: uv run --offline python .temp/causal-20261210/inspect_citrate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    page changes are corpus timestamps only.
  target_ids:
  - traitmech:000182
  command: uv run --offline python .temp/causal-20261210/verify_citrate_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: 12 selected excerpt occurrences match original primary text after Unicode/whitespace
    normalization, within25 quoted words per paper. The private graph, predicate,
    snippet and protein-coverage checks pass.
  target_ids:
  - traitmech:000182
  command: uv run --offline python .temp/causal-20261210/check_citrate_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Selected family, activity, complex where applicable, chemical and current
    reference identities were checked independently of primary experimental interpretation.
  target_ids:
  - traitmech:000182
  command: uv run --offline python .temp/causal-20261210/check_citrate_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current reference-accession audit passed with zero findings.
  target_ids:
  - traitmech:000182
  command: uv run --offline python .temp/causal-20261210/run_citrate_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.1994.tb01295.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1365-2958.1994.tb01295.x
  accessed_at: '2026-12-11T23:02:45.678342Z'
  support: supports
  summary: All ten scientific pages and the final scan-disclaimer page were visually
    inspected, alongside extracted text, Figures1-7 and Tables1-2. Visual reading
    corrected OCR ambiguities in subunit letters, reagent/strain labels and sizes.
    Raw sequencing files, original earlier studies and unseen data remain unassessed.
    The licensed PDF stays private.
  snapshot_sha256: ad42541db0f0a9ee12d8e5877441b4ceb11d886ae4411fa5a16e78d6780ecd52
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1186/1471-2180-9-168
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2735749/fullTextXML
  accessed_at: '2026-12-12T00:12:48.891822Z'
  support: supports
  summary: All46 main-text/abstract/table/caption blocks and structured table cells
    assessed. Four figure images and raw data are unassessed.
  snapshot_sha256: 2c42b9f60049225a13f5173656b9d1b2707bf35327bc96bd8b1ce87413a92cb5
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P17725-json
  locator: https://rest.uniprot.org/uniprotkb/P17725.json
  accessed_at: '2026-12-11T23:31:06.036239Z'
  support: context_only
  summary: Reviewed P17725 entry131/sequence2 is a 289-residue citE beta-subunit reference.
    Species-level taxon573 is retained; reference comments identify ATCC13882/NBRC13541/NCTC8172
    and X79817/CAA56216.1 links Bott1994. CitE is a component of the mature CitDEF
    citrate-lyase complex, not the complete complex or a standalone citrate-cleaving
    enzyme. No proteome is assigned. Native metadata marks a position216 N/D conflict,
    whereas the inspected Bott paper describes a glutamine/glutamate difference; this
    discrepancy remains unresolved and complete historical sequence equality is not
    claimed. Conserved Mg-binding sites and broad activity annotations are not treated
    as new direct measurements. Coupled native/recombinant complex assays and maturation
    conditions are interpreted from the primary paper separately.
  snapshot_sha256: cc548213f381fa050b12163c865c89d361846aafe3a7cad5819259e76a1b56ec
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0008815-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008815
  accessed_at: '2026-12-12T00:26:33.250737Z'
  support: context_only
  summary: Active molecular function for overall citrate cleavage to acetate and oxaloacetate.
    This is separate from the CitE beta-subunit identity and ATP-dependent citrate
    lyase. The overall reaction does not consume NADH or free CoA and does not directly
    produce ATP; assay NADH belongs to the coupled malate-dehydrogenase readout.
  snapshot_sha256: b225941bfa1e2832fd817b1ef628643b78484a711f33a5cb2c1bed6b8456d83f
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0009346-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009346
  accessed_at: '2026-12-12T00:26:33.252113Z'
  support: context_only
  summary: Active cellular-component identity for the bacterial ATP-independent alpha/beta/ACP
    complex. The complex identity differs from catalytic function and from one subunit.
    ATP independence of citrate cleavage does not make biosynthetic maturation or
    ligase-mediated activation ATP-independent; no exact stoichiometry is newly established
    from this ontology description.
  snapshot_sha256: acd6ce64103073d9b271ac2a2db34bee0063d1ce74e960590b348b2e389c6c47
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI16452-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16452
  accessed_at: '2026-12-12T00:26:33.252833Z'
  support: context_only
  summary: Active oxaloacetate(2-) reference, formula C4H2O5 and charge-2. Product
    identity is consistent with the coupled enzyme assay but does not make NADH a
    citrate-lyase substrate or prove a complete fermentative carbon balance.
  snapshot_sha256: 3dc8516ada5c6b10e66d1fd8b8220cf53e9edc2219c134a6549c376d308146b7
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI16947-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16947
  accessed_at: '2026-12-12T00:26:33.253736Z'
  support: context_only
  summary: Active citrate(3-) reference, formula C6H5O7 and charge-3. Formal identity
    identifies the selected substrate without claiming measured assay protonation,
    intracellular concentration, transport specificity or complete physiological flux.
  snapshot_sha256: 00a3da0b1ccaae9c6b9f3631b41b983b9bf6eb4fa486a50a42bfdb537c007e9d
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR006475-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR006475/
  accessed_at: '2026-12-12T00:26:33.254421Z'
  support: context_only
  summary: Native bacterial citrate-lyase beta-subunit family, narrower than IPR011206.
    This identifies CitE rather than the complete alpha/beta/ACP holoenzyme. The native
    description uses free citryl-CoA reaction notation; the selected Bott1994 enzyme
    system uses a covalently bound ACP prosthetic group. Family and database reaction
    annotations do not establish free CoA release, ATP formation, complete strain
    identity or autonomous citrate fermentation.
  snapshot_sha256: af99286d1fb1fb72188637e4d43a9fb69b3c298290820acc918c9cab5a59e8bb
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T23:19:57.926810Z'
  support: context_only
  summary: Active native acetate identity and reference charge/formula rechecked for
    the citrate reaction or supplied culture substrate. Formal chemical identity does
    not measure intracellular speciation, transport or complete cellular flux.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
assessments:
- assessment_id: complex-reaction
  area: graph
  topic: Component, complex and balanced overall cleavage
  outcome: supported
  summary: Bott1994 sequence and preparation evidence supports CitE as one beta component,
    separate from mature citrate lyase and overall citrate cleavage. Native extracts,
    recombinant preparations and commercial enzyme used for activation assays remain
    distinct.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-1
  - source-3
  - source-5
  - source-4
- assessment_id: assay-energy
  area: graph
  topic: Coupled detection and maturation boundaries
  outcome: supported
  summary: Malate-dehydrogenase/NADH detection follows oxaloacetate and does not make
    NADH a substrate of citrate cleavage. ATP-dependent activation is not ATP formation.
    The formal citrate-to-acetate/oxaloacetate reaction conserves atoms and charge
    without free CoA.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-1
  - source-4
- assessment_id: culture-evidence
  area: graph
  topic: Independent citrate-growth and regional-perturbation observations
  outcome: supported
  summary: Chen2009 OD600 and citrate-omission comparisons support bounded culture
    growth. The regional perturbation affects transport and regulatory context, not
    an isolated CitE catalytic lesion. No product flux, ATP balance, population prevalence
    or host-infection mechanism is inferred.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-2
- assessment_id: protein-reference
  area: graph
  topic: Source-linked CitE with unresolved historical sequence limits
  outcome: supported
  summary: P17725 identifies a reviewed beta-subunit reference linked to ATCC13882
    and X79817. Its current position216 annotation differs from the historical residue
    wording; no full construct equality or assigned proteome is claimed.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-1
  - source-3
- assessment_id: grounding
  area: grounding
  topic: Family, complex, activity and chemical separation
  outcome: supported
  summary: IPR006475 identifies bacterial CitE, GO0009346 the mature complex and GO0008815
    the overall function. Three charged chemical reference forms balance the selected
    reaction without specifying actual assay protonation, transport or complete flux.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
- assessment_id: bounded-completeness
  area: graph
  topic: Representative mechanism and remaining scope
  outcome: supported
  summary: The graph provides a supported representative reaction and separate culture
    context while preserving explicit unresolved upstream, downstream, energetic and
    sequence boundaries. Prior resolved discussions and older organism context are
    not newly validated complete pathways.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-1
  - source-2
- assessment_id: provenance-products
  area: provenance
  topic: Source integrity and exact-source validation
  outcome: supported
  summary: All 9 originals, immutable library metadata and pending publication receipts
    were verified. Earlier source reading and selected excerpt checks remain distinct.
    Both histories, maintained regeneration, focused accession checks and exact-source
    QC cover the change. Drive sharing and independent scientific sign-off are not
    claimed.
  target_ids:
  - traitmech:000182
  evidence_ids:
  - source-1
  - source-2
findings: []
actions: []
links:
- research/citrate-causal-research-2026-12-12.md
- research/citrate-causal-sources-2026-12-12.json
- history/records/citrate_fermentation/2026-12-12T012609Z-codex-795b65.yaml
limitations:
- CitE is one subunit of the mature carrier/alpha/beta complex. Sequence mapping and
  subunit expression do not establish an autonomously active citrate-cleaving protein.
- Native Klebsiella extracts, recombinant preparations and commercial enzyme used
  for activation assays are distinct. The selected cleavage assay follows oxaloacetate
  through added malate dehydrogenase and NADH, not direct quantification of every
  product.
- The balanced overall cleavage reaction does not consume free CoA or directly produce
  ATP. Ligase-mediated activation and prosthetic-group maturation are separate, incompletely
  reconstructed mechanisms.
- P17725 retains species-level taxon573 and source-linked ATCC13882 strain comments,
  with no proteome assigned. The current position216 N/D conflict and historical residue
  wording are unresolved; no complete construct alignment is claimed.
- Chen2009 culture OD600, citrate omission and regional-genotype comparisons are separate
  from direct enzyme, substrate-consumption, product-flux and ATP measurements. The
  regional perturbation is not a CitE-specific lesion.
- Bott complete text, figures and tables were assessed; Chen main text, tables and
  captions were assessed, while its figure pixels, supplements and raw data remain
  unassessed. Earlier complete assessments and current selected-passage verification
  are distinct.
- No host-infection mechanism or population prevalence estimate is adopted; the Chen
  source has internally inconsistent cohort counts.
- Uptake, sodium coupling, oxaloacetate decarboxylation, downstream products, energy
  balance and exact trait ontology identity remain OPEN. Historical Meyer evidence
  and resolved discussions are preserved rather than newly authenticated.
- Nine originals have verified local objects, metadata and pending publication receipts.
  No successful Drive sharing is claimed.
- Author self-review is not independent scientific sign-off.
tags:
- microbiology
- fermentation
- citrate
- primary-evidence
```
