# Anaerobic respiration: membrane energy and terminal reduction

- Review: 20261212T005724Z-anaerobic-respiratory-energy-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T00:10:36Z
- Finished UTC: 2026-12-12T00:57:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate measured NADH-to-NO membrane energy conservation from terminal Nor-associated and NosZ-associated reductions, retaining explicit stock, assay and reference-sequence limits.

## Scope And Provenance

One graph with 14 nodes and 16 edges, one checked protein example, two new record-evidence entries, one OPEN discussion, both histories and affected products.

Selection: Existing broad microbial anaerobic-respiration record, using 13 verified same-session original-source reuses. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e48edabbe7ca6a276cf6f3cb32699d0c8856cdd0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000802 | data/traits/metabolism/anaerobic_respiration.yaml | maintained | Anaerobic respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000802 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000802 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000802 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | METPO:1000802 | Rendered graph scientific fields and the search entry equal the maintained record; other page changes are corpus timestamps only. |
| source-canary | passed | True | METPO:1000802 | All 19 selected excerpt occurrences match original text after Unicode/whitespace normalization, within 25 quoted words per paper. The first repeated-excerpt finding and repaired draft are retained; the final canary has no finding. |
| native-identities | passed | True | METPO:1000802 | Nine selected native identity objects support one activity, seven chemicals and the current species-level NosZ reference; identities are separate from physiological evidence. |
| focused-uniprot | passed | True | METPO:1000802 | The current Q51705 accession audit passed with zero findings. |

## Scientific And Domain Assessments

### NO input and N2O output

graph: supported. Targets: METPO:1000802.

NCIB8944 membrane vesicles reduce NO. Separate calibrated electrode and acetylene-sensitive consumption experiments identify N2O. The membrane preparation is distinct from purified cd1 and from cells used to consume the product.

### NADH, ADP and phosphate inputs with ATP output

graph: supported. Targets: METPO:1000802.

The newly inspected Table2 page supports ATP trapping during NADH-dependent NO reduction. Added yeast hexokinase and later dehydrogenase provide a coupled readout; they are not native respiratory machinery. Uncoupling eliminates detected ATP while allowing NO reduction. Representative runs from one preparation do not support universal yields, isolated Nor proton pumping or a complete stoichiometric pathway.

### Nor-associated and NosZ-associated reductions

graph: supported. Targets: METPO:1000802.

Cellular gas and insertion phenotypes support the separate terminal reductions and the nosZ insertion effect. DSM413 wild type, Pd1222-derived mutants and NCIB8944 vesicles remain distinct. Insertion polarity, complementation and complete pathway sufficiency are not established.

### Current NosZ example versus experimental stocks

graph: supported. Targets: METPO:1000802.

Q51705 remains a reviewed species-level reference. Native citations distinguish NL1B8944, Pd1222 and1657. The earlier PDB mature-reference comparison and two deposited-polymer differences remain explicit; no exact mutant-stock equality, new alignment or full structural-paper assessment is claimed. Both generic protein nodes use reviewed labels, separate from activity identities.

### Activity and chemical identities

grounding: supported. Targets: METPO:1000802.

The active GO function belongs on the terminal activity node. Its reverse-written reaction convention does not override observed biological direction. Seven native chemical forms identify selected inputs and outputs without specifying measured protonation, complete carrier balances or flux.

### Representative coverage and remaining mechanisms

graph: supported. Targets: METPO:1000802.

The energy-conserving branch supports the broad trait criterion without implying that every anaerobic respirer uses this chain. Other acceptors, donors, upstream reductases, regulation and complete energetic balances remain OPEN. Removal of generic prior edges is not absence evidence; historical canonical examples remain separate context.

### Source reuse and exact-source validation

provenance: supported. Targets: METPO:1000802.

All 13 originals, library metadata and current receipts were checked. Earlier full/partial source assessments remain distinct from new selected passages and Table2 visual inspection. Drive publication is pending. Both histories, maintained regeneration, focused accession checks and exact-source QC cover the change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1099/mic.0.054148-0; https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/ | supports | Complete main scientific text, Tables1–3 and Figures1–2 including pixels assessed. DSM413 wild-type differs from Pd1222-derived insertion-mutant backgrounds; complementation and insertion polarity are unassessed. Headspace gases support complete reduction and module-deficiency phenotypes under the stated oxygen-depletion assay. Growth rates are inferred from gas flux. FnrP/Nnr activity phenotypes do not establish direct promoter binding. Initial added-N2O quantities conflict internally; no exact dose adopted. Supplements unassessed. |
| source-2 | source:uniprot:Q51705-json; https://rest.uniprot.org/uniprotkb/Q51705.json | context_only | Reviewed PE1 NosZ reference,entry136/sequence1,taxon266,652aa precursor and mature58–652. Native citations distinguish stocks NL1B8944,Pd1222 and1657. PDB1FWX reference matches the current mature sequence; deposited polymer differs at precursor60G/A and358A/V. These differences are not labeled engineered mutations. Database identity is not stock authentication or direct assay evidence. |
| source-3 | source:ols:GO0050304-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304 | context_only | Native active nitrous-oxide reductase activity identity. The ontology writes a reversible reaction in the opposite orientation to denitrification; biological direction must come from experiments. This identifies a function, not NosZ protein sequence or taxon. |
| source-4 | source:ols:CHEBI17045-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17045 | context_only | Native active dinitrogen-oxide identity for the N2O intermediate; formula and ontology label checked. This chemical identity alone does not demonstrate reaction direction. |
| source-5 | source:pdb:1FWX-mmcif; https://files.rcsb.org/download/1FWX.cif | context_only | Native X-ray1.60A deposition; Q51705 mature reference matches, deposited polymer has two declared sequence differences. Native citation linkage to DOI10.1042/BJ20020782 checked despite apparent volume typo69 versus369. No full Haltia article, raw diffraction, independent refinement or cross-stock equivalence is claimed. |
| source-6 | source:traitmech:denitrification-main-assets-20261211; https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/ | context_only | Task-created ZIP of unchanged native Bergaust Figures1–2 and Olaya-Abril Figure6, all visually assessed. Distinct gas scales, mutant phenotypes and Nar methyl-viologen versus Nap/Nas nitrite readouts retained. Not a publisher supplement or raw-data archive. |
| source-7 | doi:10.1111/j.1432-1033.1989.tb14601.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1989.tb14601.x | supports | Complete10-page main paper text and Tables1–2 assessed; PDF4–7/printed686–689 pixels cover Figures1–6. NCIB8944 is grown with succinate/nitrate. Purified periplasmic cd1 with c550 and artificial reductants produces NO; separate membrane vesicles reduce NO to N2O within the printed15% stoichiometric tolerance, established by calibrated electrodes and acetylene-sensitive whole-cell consumption. NO-trapping controls support a freely diffusible intermediate in this system. Membrane nitrate activity also measures nitrite colorimetrically. Table2 uses one vesicle preparation; no isolated Nor proton-pump claim or complete stock authentication. Figure7–9 pixels and raw traces unassessed. Licensed Wiley original remains private. |
| source-8 | source:ols4:CHEBI-16480-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480 | context_only | Reused active native CHEBI:16480 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-9 | source:ols4:CHEBI-17997-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997 | context_only | Reused active native CHEBI:17997 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-10 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Active native ADP(3-) identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-11 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474 | context_only | Active native hydrogenphosphate identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-12 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-13 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Active native ATP(4-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |

## Limits And Additional Notes

- One vesicle preparation and representative runs do not support general ATP yields.
- The membrane pathway is not a stoichiometrically complete reaction and terminal Nor is not assigned its entire energy machinery.
- Different Paracoccus stocks, insertion genotypes and current NosZ reference sequence remain distinct.
- GO reverse reaction notation does not override primary biological direction.
- Historical canonical examples and overview evidence are preserved, not newly authenticated.
- The failed initial repeated-excerpt check is retained alongside its successful repair.
- All selected library receipts remain pending; no shared publication or independent scientific sign-off is claimed.
- Carr1989 full main text and Tables1–2 were previously assessed; Figures1–6 pixels were previously assessed. This pass additionally inspected the entire Table2 page visually. Figures7–9 pixels and raw traces remain unassessed.
- Bergaust2012 complete main text, Tables1–3 and Figures1–2 pixels were previously assessed; this pass reread selected strain and gas-phenotype passages. Supplements and complementation remain unassessed.
- PDB1FWX and Q51705 retain the earlier mature-reference comparison and two deposited-polymer differences; no new alignment, full Haltia article or raw diffraction assessment is claimed.
- Other acceptors, donors, upstream reductases, regulation and complete energy/redox balances remain OPEN.
- The reused native-asset archive also contains an Olaya-Abril figure, which is not evidence for this final graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T005724Z-anaerobic-respiratory-energy-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Anaerobic respiration: membrane energy and terminal reduction'
started_at: '2026-12-12T00:10:36Z'
finished_at: '2026-12-12T00:57:24Z'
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
summary: Separate measured NADH-to-NO membrane energy conservation from terminal Nor-associated
  and NosZ-associated reductions, retaining explicit stock, assay and reference-sequence
  limits.
source:
  git_revision: e48edabbe7ca6a276cf6f3cb32699d0c8856cdd0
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
    sha256: cfe5bdc96b3fc3a2936bf993120a970200e7df674d2c8740ba52c6b09476bda2
    role: context
  - path: app/dashboard/priority.json
    sha256: aad195b6b7fa3c8b6f4c4a1d1fb6f3da2e5601e91259e71d4e4999f5f7906fd5
    role: context
  - path: app/discussions/data.js
    sha256: 22c51364f43414b970c9e85d55b67dc4c6e97dff01d3d840009a24780b450303
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: 3c97929df4d9214ae89022e50bd7e7b3f8058c9bbce9994fa3ee42277e1e9dbb
    role: target
  - path: data/traits/metabolism/denitrification.yaml
    sha256: c1474bbacebb400b734b34a6fd3e9873880db1c225274342d23404d99e6ad82e
    role: context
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
  - path: history/records/anaerobic_respiration/2026-12-12T002856Z-codex-8490c9.yaml
    sha256: 564687274b9ab9a6e605b7b0579ad54aefb6a0e5f968f34e37b6da0c9086e42f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: pages/data/traits.json
    sha256: e8d6286335e75e7eb1a9356cde85939875fb4b1cb21fa01cf63025c291330115
    role: context
  - path: pages/traits/metabolism/anaerobic_respiration.html
    sha256: f5f54fffe1d37e02360bc98db6d64d3701b497e32a10a3b0cf8739c1a86ed8e4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3a6404e37689c2e7d73ede954cc1001f3ac80d594f4f21b2645ac589e47b30a8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: cb1a4310605e9e2262c0c40165a089e27115a610bc2bad87c3305f4d25f6f5ec
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d030662108c653f7c73ce27e45a78cc95133c426bda0ff27af7456fe3b5bfbb0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: cc16632c477bb34d6618ac3803e88d064475042cd91d3c3f1158cdc75db8c438
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f1214c22ee768c58cb4823325fda0d014a22eca53fa92da9329db0f90aaa737e
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cbda1feb10c6999a1934bc3b7223a8e890cccbdbc1f97d0e591a3b442d563731
    role: context
  - path: research/anaerobic-causal-research-2026-12-12.md
    sha256: 2dadb92cb4ed7e4be87d01cea27a43045cd119d206ac9e7591df64bc924e5b23
    role: context
  - path: research/anaerobic-causal-sources-2026-12-12.json
    sha256: 02f61cb90985fb6e623c5b9980185e78f5bb55f2872ed671c957ffd8f3099997
    role: context
  - path: research/denitrification-causal-research-2026-12-11.md
    sha256: 59850ea09b82314ffa27c55364670e08a6f1e9cd83383d161cb22a1906317b0c
    role: context
  - path: research/denitrification-causal-sources-2026-12-11.json
    sha256: 79b4b91160ce9f43f9ca0766b74f6e36e1c84f3504e3485eb49760b41e9c691a
    role: context
  - path: research/traits/metabolism/anaerobic_respiration-deep-research-falcon.md
    sha256: a1f2069cc3030fbede5354dbe4855ac6038394b57930cbc0bc1d4c9381611077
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
- target_id: METPO:1000802
  path: data/traits/metabolism/anaerobic_respiration.yaml
  label: Anaerobic respiration
  kind: maintained
  ownership_note: Scoped maintained trait change through the guarded writer, both
    history layers and generated products; no schema or ontology ownership is asserted.
scope:
  description: One graph with 14 nodes and 16 edges, one checked protein example,
    two new record-evidence entries, one OPEN discussion, both histories and affected
    products.
  selection: Existing broad microbial anaerobic-respiration record, using 13 verified
    same-session original-source reuses. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000802
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, canonical context, older overview evidence, REVIEWED
      status and earlier history
    reason: Preserved historical context; not newly authenticated by the two primary
      studies.
  - target: Other acceptors and donors, upstream reductases, regulation and complete
      energy/redox balances
    reason: Explicit OPEN boundaries beyond the selected Paracoccus preparations.
  - target: Unassessed Carr figure pixels, raw traces, Bergaust supplements and full
      Haltia structural article
    reason: Earlier source-specific assessment limits remain; no independent experimental
      reconstruction or new alignment is claimed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-uniprot --merge-existing --accession Q51705
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000802
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000802
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - METPO:1000802
  command: uv run --offline python .temp/causal-20261210/inspect_anaerobic_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph scientific fields and the search entry equal the maintained
    record; other page changes are corpus timestamps only.
  target_ids:
  - METPO:1000802
  command: uv run --offline python .temp/causal-20261210/verify_anaerobic_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 19 selected excerpt occurrences match original text after Unicode/whitespace
    normalization, within 25 quoted words per paper. The first repeated-excerpt finding
    and repaired draft are retained; the final canary has no finding.
  target_ids:
  - METPO:1000802
  command: uv run --offline python .temp/causal-20261210/check_anaerobic_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Nine selected native identity objects support one activity, seven chemicals
    and the current species-level NosZ reference; identities are separate from physiological
    evidence.
  target_ids:
  - METPO:1000802
  command: uv run --offline python .temp/causal-20261210/check_anaerobic_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current Q51705 accession audit passed with zero findings.
  target_ids:
  - METPO:1000802
  command: uv run --offline python .temp/causal-20261210/run_anaerobic_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1099/mic.0.054148-0
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  accessed_at: '2026-12-11T18:10:48.070417Z'
  support: supports
  summary: Complete main scientific text, Tables1–3 and Figures1–2 including pixels
    assessed. DSM413 wild-type differs from Pd1222-derived insertion-mutant backgrounds;
    complementation and insertion polarity are unassessed. Headspace gases support
    complete reduction and module-deficiency phenotypes under the stated oxygen-depletion
    assay. Growth rates are inferred from gas flux. FnrP/Nnr activity phenotypes do
    not establish direct promoter binding. Initial added-N2O quantities conflict internally;
    no exact dose adopted. Supplements unassessed.
  snapshot_sha256: f520cbe094f613b94356f05dabe328c8a9ce01b83be1f985cac616c9dc14d835
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q51705-json
  locator: https://rest.uniprot.org/uniprotkb/Q51705.json
  accessed_at: '2026-12-11T18:10:48.530793Z'
  support: context_only
  summary: Reviewed PE1 NosZ reference,entry136/sequence1,taxon266,652aa precursor
    and mature58–652. Native citations distinguish stocks NL1B8944,Pd1222 and1657.
    PDB1FWX reference matches the current mature sequence; deposited polymer differs
    at precursor60G/A and358A/V. These differences are not labeled engineered mutations.
    Database identity is not stock authentication or direct assay evidence.
  snapshot_sha256: 7411bce6c7132e43fe726010ef1f51c13555a266ff4cb7a579a3d69bc9a9c5e9
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0050304-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304
  accessed_at: '2026-12-11T18:10:48.532046Z'
  support: context_only
  summary: Native active nitrous-oxide reductase activity identity. The ontology writes
    a reversible reaction in the opposite orientation to denitrification; biological
    direction must come from experiments. This identifies a function, not NosZ protein
    sequence or taxon.
  snapshot_sha256: 144db55536287c43385ef05c20b6dc336340ca525197db98a2add09d59b34740
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI17045-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17045
  accessed_at: '2026-12-11T18:10:48.533017Z'
  support: context_only
  summary: Native active dinitrogen-oxide identity for the N2O intermediate; formula
    and ontology label checked. This chemical identity alone does not demonstrate
    reaction direction.
  snapshot_sha256: 6f7e6433e4430c9ce12dc8f082cd8f41ebb2ec380b568c7c35bd7ebac8fafba6
- evidence_id: source-5
  kind: database
  reference: source:pdb:1FWX-mmcif
  locator: https://files.rcsb.org/download/1FWX.cif
  accessed_at: '2026-12-11T18:10:48.542814Z'
  support: context_only
  summary: Native X-ray1.60A deposition; Q51705 mature reference matches, deposited
    polymer has two declared sequence differences. Native citation linkage to DOI10.1042/BJ20020782
    checked despite apparent volume typo69 versus369. No full Haltia article, raw
    diffraction, independent refinement or cross-stock equivalence is claimed.
  snapshot_sha256: 9fa0c0fab40ea401a5c70a7335b20145a8b80da993c1201674ff21e19419970e
- evidence_id: source-6
  kind: database
  reference: source:traitmech:denitrification-main-assets-20261211
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  accessed_at: '2026-12-11T18:10:48.544802Z'
  support: context_only
  summary: Task-created ZIP of unchanged native Bergaust Figures1–2 and Olaya-Abril
    Figure6, all visually assessed. Distinct gas scales, mutant phenotypes and Nar
    methyl-viologen versus Nap/Nas nitrite readouts retained. Not a publisher supplement
    or raw-data archive.
  snapshot_sha256: 796df251580dca43b0280fcc5ef125e96e2736c73573487680d964338faa0fa5
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1989.tb14601.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1989.tb14601.x
  accessed_at: '2026-12-11T18:09:38.435686Z'
  support: supports
  summary: Complete10-page main paper text and Tables1–2 assessed; PDF4–7/printed686–689
    pixels cover Figures1–6. NCIB8944 is grown with succinate/nitrate. Purified periplasmic
    cd1 with c550 and artificial reductants produces NO; separate membrane vesicles
    reduce NO to N2O within the printed15% stoichiometric tolerance, established by
    calibrated electrodes and acetylene-sensitive whole-cell consumption. NO-trapping
    controls support a freely diffusible intermediate in this system. Membrane nitrate
    activity also measures nitrite colorimetrically. Table2 uses one vesicle preparation;
    no isolated Nor proton-pump claim or complete stock authentication. Figure7–9
    pixels and raw traces unassessed. Licensed Wiley original remains private.
  snapshot_sha256: b0d2d655da59833bfcf7b1127f2b98fa4fc635e47bc22de226340fdc8e658de7
- evidence_id: source-8
  kind: database
  reference: source:ols4:CHEBI-16480-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480
  accessed_at: '2026-12-11T04:14:05Z'
  support: context_only
  summary: Reused active native CHEBI:16480 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 66e5c16b3913b158c4491b614b440c49515ef0f18c46b3a8d51570ebe4628493
- evidence_id: source-9
  kind: database
  reference: source:ols4:CHEBI-17997-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997
  accessed_at: '2026-12-11T04:12:42Z'
  support: context_only
  summary: Reused active native CHEBI:17997 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 304f204398920b4b6bdc0a5acf2005e27101c2061d35dedb700321b69743ea6a
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216
  accessed_at: '2026-12-11T21:30:10.938363Z'
  support: context_only
  summary: Active native ADP(3-) identity,definition and reference chemical form inspected.
    Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474
  accessed_at: '2026-12-11T21:30:10.939806Z'
  support: context_only
  summary: Active native hydrogenphosphate identity,definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T20:59:25.191964Z'
  support: context_only
  summary: Active native NADH(2-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-11T20:59:25.198482Z'
  support: context_only
  summary: Active native ATP(4-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
assessments:
- assessment_id: membrane-reduction
  area: graph
  topic: NO input and N2O output
  outcome: supported
  summary: NCIB8944 membrane vesicles reduce NO. Separate calibrated electrode and
    acetylene-sensitive consumption experiments identify N2O. The membrane preparation
    is distinct from purified cd1 and from cells used to consume the product.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-7
- assessment_id: energy-conservation
  area: graph
  topic: NADH, ADP and phosphate inputs with ATP output
  outcome: supported
  summary: The newly inspected Table2 page supports ATP trapping during NADH-dependent
    NO reduction. Added yeast hexokinase and later dehydrogenase provide a coupled
    readout; they are not native respiratory machinery. Uncoupling eliminates detected
    ATP while allowing NO reduction. Representative runs from one preparation do not
    support universal yields, isolated Nor proton pumping or a complete stoichiometric
    pathway.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-7
  - source-10
  - source-11
  - source-13
  - source-12
- assessment_id: terminal-activities
  area: graph
  topic: Nor-associated and NosZ-associated reductions
  outcome: supported
  summary: Cellular gas and insertion phenotypes support the separate terminal reductions
    and the nosZ insertion effect. DSM413 wild type, Pd1222-derived mutants and NCIB8944
    vesicles remain distinct. Insertion polarity, complementation and complete pathway
    sufficiency are not established.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-1
  - source-7
  - source-3
- assessment_id: protein-reference
  area: graph
  topic: Current NosZ example versus experimental stocks
  outcome: supported
  summary: Q51705 remains a reviewed species-level reference. Native citations distinguish
    NL1B8944, Pd1222 and1657. The earlier PDB mature-reference comparison and two
    deposited-polymer differences remain explicit; no exact mutant-stock equality,
    new alignment or full structural-paper assessment is claimed. Both generic protein
    nodes use reviewed labels, separate from activity identities.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-1
  - source-2
  - source-5
- assessment_id: grounding
  area: grounding
  topic: Activity and chemical identities
  outcome: supported
  summary: The active GO function belongs on the terminal activity node. Its reverse-written
    reaction convention does not override observed biological direction. Seven native
    chemical forms identify selected inputs and outputs without specifying measured
    protonation, complete carrier balances or flux.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-3
  - source-4
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
- assessment_id: bounded-completeness
  area: graph
  topic: Representative coverage and remaining mechanisms
  outcome: supported
  summary: The energy-conserving branch supports the broad trait criterion without
    implying that every anaerobic respirer uses this chain. Other acceptors, donors,
    upstream reductases, regulation and complete energetic balances remain OPEN. Removal
    of generic prior edges is not absence evidence; historical canonical examples
    remain separate context.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-7
  - source-1
- assessment_id: provenance-and-products
  area: provenance
  topic: Source reuse and exact-source validation
  outcome: supported
  summary: All 13 originals, library metadata and current receipts were checked. Earlier
    full/partial source assessments remain distinct from new selected passages and
    Table2 visual inspection. Drive publication is pending. Both histories, maintained
    regeneration, focused accession checks and exact-source QC cover the change.
  target_ids:
  - METPO:1000802
  evidence_ids:
  - source-7
  - source-1
  - source-2
findings: []
actions: []
links:
- research/anaerobic-causal-research-2026-12-12.md
- research/anaerobic-causal-sources-2026-12-12.json
- history/records/anaerobic_respiration/2026-12-12T002856Z-codex-8490c9.yaml
limitations:
- One vesicle preparation and representative runs do not support general ATP yields.
- The membrane pathway is not a stoichiometrically complete reaction and terminal
  Nor is not assigned its entire energy machinery.
- Different Paracoccus stocks, insertion genotypes and current NosZ reference sequence
  remain distinct.
- GO reverse reaction notation does not override primary biological direction.
- Historical canonical examples and overview evidence are preserved, not newly authenticated.
- The failed initial repeated-excerpt check is retained alongside its successful repair.
- All selected library receipts remain pending; no shared publication or independent
  scientific sign-off is claimed.
- Carr1989 full main text and Tables1–2 were previously assessed; Figures1–6 pixels
  were previously assessed. This pass additionally inspected the entire Table2 page
  visually. Figures7–9 pixels and raw traces remain unassessed.
- Bergaust2012 complete main text, Tables1–3 and Figures1–2 pixels were previously
  assessed; this pass reread selected strain and gas-phenotype passages. Supplements
  and complementation remain unassessed.
- PDB1FWX and Q51705 retain the earlier mature-reference comparison and two deposited-polymer
  differences; no new alignment, full Haltia article or raw diffraction assessment
  is claimed.
- Other acceptors, donors, upstream reductases, regulation and complete energy/redox
  balances remain OPEN.
- The reused native-asset archive also contains an Olaya-Abril figure, which is not
  evidence for this final graph.
tags:
- microbiology
- anaerobic-respiration
- energy-conservation
- primary-evidence
```
