# Selenate respiration: terminal reductase and cytochrome donor capability

- Review: 20261211T144555Z-selenate-terminal-reduction-donor-capability
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T13:44:06Z
- Finished UTC: 2026-12-11T14:45:55Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Native purified SerABC and cytochrome donor experiments support a bounded terminal selenate-reduction graph. Chemical/function identities and complete CDS comparisons resolve entity scope. The known c4 sequence is retained as an eligibility gap; membrane coupling, native necessity and energetic stoichiometry remain unresolved.

## Scope And Provenance

One graph with seven nodes, six edges and three reviewed protein references; qualified canonical/evidence notes, historical clarification, an OPEN gap, history and affected generated products.

Selection: One existing microbiology respiration sketch selected after chlorate. Primary2010 main Methods and all eight native main figures, older2000 abstract, and native protein/sequence/ontology records were assessed. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 53b9a18f3d270b6c2456323460f6666d2940deee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000202 | data/traits/metabolism/selenate_respiration.yaml | maintained | selenate respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000202 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000202 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000202 | Every declared public input matches its committed blob. |
| derived-products | passed | True | traitmech:000202 | Rendered scientific fields and search entry equal the curated record; other changed pages are timestamp-only. |
| source-identity-canary | passed | True | traitmech:000202 | Final private canary has no schema, graph, predicate, snippet or grounding findings. Nine excerpts, three eligible reviewed proteins and the ineligible c4 candidate were checked against native identity/sequence evidence. Two underspecified excerpts were refined and their failed canary preserved. |

## Scientific And Domain Assessments

### Edge0: organismal acceptor context

graph: supported. Targets: traitmech:000202.

Anaerobic acetate/selenate culture and growth curves support use of selenate as terminal acceptor in Thauera selenatis. They do not establish individual gene necessity or a measured ATP yield. The Methods nitrite versus expression-comparison nitrate discrepancy remains explicit.

### Edge1: SerA membership in SerABC

graph: supported. Targets: traitmech:000202.

The2000 primary abstract describes purified subunits and N-terminal/gene comparison. Native AJ007744 directly cites the PMID and its SerA CDS matches Q9S1H0. SerA membership is distinct from whole-enzyme activity; Tn5-assisted cloning is not represented as a clean deletion/complementation result.

### Edges2-4: SerABC activity and chemical scope

graph: supported. Targets: traitmech:000202.

The purified complete enzyme and selenate-dependent donor assay support terminal reductase activity. The assay monitors cytochrome oxidation and assigns selenite formation, without a new complete selenium mass balance or measured ionic speciation. GO0033797 supplies the separate function identity. Further elemental-selenium reduction is not encoded as respiration.

### Edge5: purified cytc-Ts4 capability

graph: supported. Targets: traitmech:000202.

Figure3 shows donor spectral oxidation with SerABC and selenate. Enzyme-only, selenate-only and selenite-only no-shift controls are reported without traces; the cytc-Ts7 donor-negative result is also data not shown. No native necessity, exclusivity, direct upstream contact or independent assay replication count is inferred. The complete deposited c4 sequence is linked separately from eligibility.

### SerABC references and c4 eligibility

grounding: supported. Targets: traitmech:000202.

Reviewed PE1 SerA/B/C native metadata and MD5s were checked, and complete AJ007744 CDS translations exactly match918/327/239-residue entries, including SerB sequence version4. Deposits lack strain qualifiers. Chain annotations, incomplete observed peptide coverage and stock identity remain distinct. GU570563 matches D4P4Y6, but its native unreviewed PE4 status and absent Proteomes/PDB links fail the maintained example route; no unrelated homolog or metadata is substituted.

### Exact chemicals, function and broader protein family

grounding: supported. Targets: traitmech:000202.

Active CHEBI15075 selenate and CHEBI18212 selenite2- replace generic role/conflated-product descriptions. Active GO0033797 identifies the activity. IPR017840 spans multiple type-II molybdopterin enzymes and is broader than specifically named SerA, while no whole-module identity follows from a subunit family. Reviewed label-only protein decisions remain explicit.

### Growth inhibition versus a proposed complete chain

graph: supported. Targets: traitmech:000202.

Figure6 supports pharmacological QCR involvement indirectly. Ten replicate wells do not establish ten independent culture preparations. The alternative QDH identity, HQNO-loss explanation, Figure7 branch and energetic accounting are proposed; Figure8 is homology modeling. None becomes an established directed graph step. No transfer of the mechanism to other taxa is assumed.

### Eleven verified sources, guarded history and exact products

provenance: supported. Targets: traitmech:000202.

Ten selected source imports and one reused InterPro object retain exact original hashes and pending local receipts. Processed primary text/abstracts and ten unchanged native main images are distinguished; the image ZIP is task-created packaging, not a publisher archive, and failed supplements are excluded. Local import is not verified Drive publication. Guarded curation/history and generated products passed checks at the declared source revision.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:ols:GO0033797-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0033797 | context_only | Active native selenate reductase molecular function; formal selenate-to-selenite reduction, separate from organismal energy conservation. |
| source-2 | source:ols:CHEBI18212-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18212 | context_only | Active native selenite(2-) identity, O3Se,charge-2. Formal reaction product, not a measured pH-dependent ionic speciation or complete product balance. |
| source-3 | source:ols:CHEBI15075-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15075 | context_only | Active native selenate identity, O4Se,charge-2. Replaces the generic terminal-electron-acceptor role as the chemical node. |
| source-4 | source:ols:selenate-search-json; https://www.ebi.ac.uk/ols4/api/search?q=selenate&amp;ontology=chebi&amp;exact=true&amp;rows=20 | context_only | Native exact-label OLS search identified CHEBI15075; full selected term metadata independently checked. Search result alone does not establish physiology. |
| source-5 | source:uniprot:selenate-serabc-cytochrome-reference-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A33058%29+AND+%28gene%3AserA+OR+gene%3AserB+OR+gene%3AserC+OR+protein_name%3Acytochrome%29&amp;format=json&amp;size=500 | context_only | Four native taxon33058 entries and sequence MD5s checked. Reviewed PE1 Q9S1H0/Q9S1G9/Q9S1G7 exactly match AJ007744 CDSs and cite PMID10826693/20388716. D4P4Y6 matches GU570563 but is unreviewed PE4 with no Proteomes or experimental PDB reference, so is not an eligible ProteinExample. Precursors and processed forms are distinct. No strain, proteome, stock identity or full experimentally observed peptide coverage invented. |
| source-6 | source:ncbi:AJ007744-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ007744&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native AJ007744.1 directly cites PMID10826693. Complete table11 CDS translations of serA918aa/serB327aa/serC239aa match CAB53372.1/CAB53373.1/CAB53375.1 and current reviewed UniProt entries, including SerB sequence version4. No strain qualifier. serD remains a proposed chaperone without a directly established assembly step. |
| source-7 | source:ncbi:GU570563-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=GU570563&amp;rettype=gbwithparts&amp;retmode=text | context_only | Native GU570563.1 directly cites PMID20388716. Complete cytc4 CDS translates to ADD80241.1 and exactly matches237-residue D4P4Y6. No strain qualifier; sequence identity does not override missing native eligibility metadata or prove native necessity. |
| source-8 | source:pmc:PMC2881769-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC2881769/ | supports | All eight original main figure images and both equation images visually assessed. Figure2 purified protein/heme bands, Figure3 donor-oxidation spectrum, Figures4/5 redox titration, Figure6 growth-inhibition curves with error bars. Figure7 is a proposed branched respiratory chain, Figure8 a homology model. No independent replicate count for donor spectra established. Linked supplement failedHTTP403; S1/S2 not assessed. Archive contains ten unchanged image responses plus task-created manifest, not a publisher ZIP. |
| source-9 | source:tavily:doi-10.1074-jbc.m110.115873-main-extraction; https://pmc.ncbi.nlm.nih.gov/articles/PMC2881769/ | supports | Processed primary main text: Introduction, Methods, Results, Discussion and all eight captions assessed; original figure images assessed separately. Donor oxidation with purified SerABC and selenate, explicitly reported but unshown negative controls, well-level growth inhibition, and a proposed QCR/QDH model are distinguished. Supplements unavailable. Methods nitrite versus expression-comparison nitrate discrepancy retained. No native gene-necessity, complete product balance or measured energy stoichiometry inferred. |
| source-10 | source:valency:PMID10826693-citation-abstract-json; https://pubmed.ncbi.nlm.nih.gov/10826693/ | supports | Primary citation and abstract only, identifying purified SerABC subunits and cloned genes by N-terminal comparison. Native AJ007744 deposit independently links PMID10826693. Tn5-based isolation does not establish a clean deletion/complementation result, and SerD chaperoning is proposed. Full Methods, figures and sampling unavailable; this source is used for subunit identity, not a complete genetic necessity claim. |
| source-11 | source:interpro:IPR017840-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017840/ | context_only | Native broad type-II molybdopterin subunit family spans selenate/chlorate reductases and other enzymes. It is broader than specifically named SerA and is not an exact whole-SerABC identity. |

## Limits And Additional Notes

- The graph represents native terminal SerABC chemistry and purified cytochrome donor capability, not a complete respiratory chain or universal taxonomic mechanism.
- The donor assay measures spectral oxidation and assigns selenite formation; no new complete selenium mass balance, isolated-subunit necessity or direct ATP/proton stoichiometry is established.
- No-shift negative controls and cytc-Ts7 donor-negative results are explicitly reported but their traces are data not shown. No independent donor-assay replicate count is established.
- Growth inhibition supports QCR involvement indirectly. Ten replicate wells are not proven independent culture preparations. The QDH branch, HQNO-loss explanation and energetic accounting are proposed; physical upstream contacts and bypass identity remain unresolved.
- All eight native main figure images and both equations were viewed; Figure7 is a model and Figure8 a homology structure. Supplements S1/S2 were unavailable, and processed main text is distinct from original HTML/PDF. Older2000 evidence is abstract-only.
- Complete gene-deposit CDSs match the current protein sequences. Native chain annotations do not certify complete experimentally observed peptide coverage, a strain qualifier or a full experimental stock/construct. The MZ1T mapping reference is not the assayed organism.
- D4P4Y6 identity is verified but the entry does not satisfy the maintained unreviewed ProteinExample route. Its missing eligibility metadata and native donor necessity remain explicit.
- Methods nitrite versus expression-comparison nitrate discrepancy is retained. SerD assembly and selenite-to-elemental-selenium respiration are not encoded as demonstrated steps.
- Library import and pending receipt status do not certify Drive publication. Definition, hierarchy, PROPOSED mapping status and other inherited organismal occurrence evidence remain outside comprehensive revalidation. This is author self-assessment, without independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T144555Z-selenate-terminal-reduction-donor-capability
kind: record
repository: culturebotai/TraitMech
title: 'Selenate respiration: terminal reductase and cytochrome donor capability'
started_at: '2026-12-11T13:44:06Z'
finished_at: '2026-12-11T14:45:55Z'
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
summary: Native purified SerABC and cytochrome donor experiments support a bounded
  terminal selenate-reduction graph. Chemical/function identities and complete CDS
  comparisons resolve entity scope. The known c4 sequence is retained as an eligibility
  gap; membrane coupling, native necessity and energetic stoichiometry remain unresolved.
source:
  git_revision: 53b9a18f3d270b6c2456323460f6666d2940deee
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: cd27cd64f546f96f1e3243c8664ffd2a141d19d712bb145b0d89e49ceea7bf48
    role: context
  - path: app/dashboard/priority.json
    sha256: 58bca458d199ef8484ca981b78dc88df58a6ea32a623b5a68d09eff73497b16e
    role: context
  - path: app/discussions/data.js
    sha256: 1cf6f99fb33ac7abf5a3412e46bb27ba23dfea6c20f4d067a96b11092ec5d0c5
    role: context
  - path: data/traits/metabolism/selenate_respiration.yaml
    sha256: 7cc9673d6f6eabe56b59772401ada1bbc7d531805a7d37c2588bbed14a48ab2b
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
  - path: history/records/selenate_respiration/2026-09-15T032239Z-codex-c7c6a9.yaml
    sha256: 3178333db85cea610bc96b47c077b73fc03d924bcb0d6341569d20c6b4494395
    role: context
  - path: history/records/selenate_respiration/2026-12-11T142328Z-codex-50e4b5.yaml
    sha256: 6f877683f8c7dbdc7e5e76701ecbcf795b973e8f1226c639fddd1784f4f9e759
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: a8631d1f132300ec56b87535ff05334269fe8c4d8f1433cb75d8f336cbebfc19
    role: context
  - path: pages/traits/metabolism/selenate_respiration.html
    sha256: 859e562c154de59ce013915af4fb43c05e91b0b48ede76c25566b06ef3ca354b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1fade563a3c25001c2bc10fa3a2c255ee3cc15b26360051b6efd235a66247bad
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b693e8f02e79f8bb69115f59f1b1ac36ec3c27c565a08bfa03f4a50ce4d626cb
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 022c553731e657f778757c4d096d592df3853d47fe1ca649b91c069211057520
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 859a442554e261a243ea3c8b88d37bcc4f720ed908b219a011e0088d1064b196
    role: context
  - path: research/selenate-causal-research-2026-12-11.md
    sha256: 7395b09606c2a2d107bdecbc6c6c0fd7bd84fc6ee108d25255f3da9caedcb1bb
    role: context
  - path: research/selenate-causal-sources-2026-12-11.json
    sha256: c6dc3697c2602d390ebfe8c82f7fb025d18b5725d1a27b62695717b3edeca29d
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_selenate_respiration_trait.py
    sha256: e34bf139883b8f763e4c429717fd2b62c84fd72a9dbef4d2c97043f1d28f48bf
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000202
  path: data/traits/metabolism/selenate_respiration.yaml
  label: selenate respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with seven nodes, six edges and three reviewed protein references;
    qualified canonical/evidence notes, historical clarification, an OPEN gap, history
    and affected generated products.
  selection: One existing microbiology respiration sketch selected after chlorate.
    Primary2010 main Methods and all eight native main figures, older2000 abstract,
    and native protein/sequence/ontology records were assessed. No paid research or
    delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000202
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, hierarchy, PROPOSED status and other organismal
      occurrence evidence
    reason: Preserved outside comprehensive revalidation.
  - target: Native donor necessity, identified QDH bypass, physical upstream membrane
      coupling, SerD assembly and directly measured ATP/proton yield
    reason: Not established by the selected experiments; an OPEN discussion remains.
  - target: Older full Methods/figures,2010 supplements, raw datasets, full experimental
      stock/constructs, image integrity and complete bibliographies
    reason: Unavailable or outside the bounded assessed evidence scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-uniprot --merge-existing --accession Q9S1G7 --accession Q9S1G9
    --accession Q9S1H0
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000202
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000202
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input matches its committed blob.
  target_ids:
  - traitmech:000202
  command: uv run --offline python .temp/causal-20261210/inspect_selenate_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and search entry equal the curated record; other
    changed pages are timestamp-only.
  target_ids:
  - traitmech:000202
  command: uv run --offline python .temp/causal-20261210/verify_selenate_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Final private canary has no schema, graph, predicate, snippet or grounding
    findings. Nine excerpts, three eligible reviewed proteins and the ineligible c4
    candidate were checked against native identity/sequence evidence. Two underspecified
    excerpts were refined and their failed canary preserved.
  target_ids:
  - traitmech:000202
  command: uv run --offline python .temp/causal-20261210/check_selenate_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:ols:GO0033797-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0033797
  accessed_at: '2026-12-11T13:51:41.613473Z'
  support: context_only
  summary: Active native selenate reductase molecular function; formal selenate-to-selenite
    reduction, separate from organismal energy conservation.
  snapshot_sha256: bac627933d56bae63dcd54c4c636ff0d58c11920d06cba40299ce2d654fda340
- evidence_id: source-2
  kind: database
  reference: source:ols:CHEBI18212-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18212
  accessed_at: '2026-12-11T13:59:35.335217Z'
  support: context_only
  summary: Active native selenite(2-) identity, O3Se,charge-2. Formal reaction product,
    not a measured pH-dependent ionic speciation or complete product balance.
  snapshot_sha256: 46c27f6447f97ae80e55f13f77c8ce77232deb5256a33251a835effa736ab8bc
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI15075-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15075
  accessed_at: '2026-12-11T14:15:20.347508Z'
  support: context_only
  summary: Active native selenate identity, O4Se,charge-2. Replaces the generic terminal-electron-acceptor
    role as the chemical node.
  snapshot_sha256: 171e29f39e87a69a10117cc25313900a0d4ebd9057982c4a8402b0d7fad05063
- evidence_id: source-4
  kind: database
  reference: source:ols:selenate-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=selenate&ontology=chebi&exact=true&rows=20
  accessed_at: '2026-12-11T14:08:59.298126Z'
  support: context_only
  summary: Native exact-label OLS search identified CHEBI15075; full selected term
    metadata independently checked. Search result alone does not establish physiology.
  snapshot_sha256: fde12f9279dd0a8d0787e3fad5f0fff35d5814273a9a2810585c9af9781c9502
- evidence_id: source-5
  kind: database
  reference: source:uniprot:selenate-serabc-cytochrome-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A33058%29+AND+%28gene%3AserA+OR+gene%3AserB+OR+gene%3AserC+OR+protein_name%3Acytochrome%29&format=json&size=500
  accessed_at: '2026-12-11T14:10:00.534513Z'
  support: context_only
  summary: Four native taxon33058 entries and sequence MD5s checked. Reviewed PE1
    Q9S1H0/Q9S1G9/Q9S1G7 exactly match AJ007744 CDSs and cite PMID10826693/20388716.
    D4P4Y6 matches GU570563 but is unreviewed PE4 with no Proteomes or experimental
    PDB reference, so is not an eligible ProteinExample. Precursors and processed
    forms are distinct. No strain, proteome, stock identity or full experimentally
    observed peptide coverage invented.
  snapshot_sha256: 04381a96b8994496553d081d9655d04ff3be2abd64d64f1374c7136b3b7c08fe
- evidence_id: source-6
  kind: database
  reference: source:ncbi:AJ007744-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AJ007744&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T14:15:19.689300Z'
  support: context_only
  summary: Native AJ007744.1 directly cites PMID10826693. Complete table11 CDS translations
    of serA918aa/serB327aa/serC239aa match CAB53372.1/CAB53373.1/CAB53375.1 and current
    reviewed UniProt entries, including SerB sequence version4. No strain qualifier.
    serD remains a proposed chaperone without a directly established assembly step.
  snapshot_sha256: 1e8de8c01b2da4dc97eab0d3b2761b435d28a3f360375f9f78f03521e30e5521
- evidence_id: source-7
  kind: database
  reference: source:ncbi:GU570563-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=GU570563&rettype=gbwithparts&retmode=text
  accessed_at: '2026-12-11T14:10:39.017687Z'
  support: context_only
  summary: Native GU570563.1 directly cites PMID20388716. Complete cytc4 CDS translates
    to ADD80241.1 and exactly matches237-residue D4P4Y6. No strain qualifier; sequence
    identity does not override missing native eligibility metadata or prove native
    necessity.
  snapshot_sha256: 8a523b833605b7444ab878c763c7b71945a8f58944d02c63791638d2bc0f42d0
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC2881769-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2881769/
  accessed_at: '2026-12-11T14:11:20.754665Z'
  support: supports
  summary: All eight original main figure images and both equation images visually
    assessed. Figure2 purified protein/heme bands, Figure3 donor-oxidation spectrum,
    Figures4/5 redox titration, Figure6 growth-inhibition curves with error bars.
    Figure7 is a proposed branched respiratory chain, Figure8 a homology model. No
    independent replicate count for donor spectra established. Linked supplement failedHTTP403;
    S1/S2 not assessed. Archive contains ten unchanged image responses plus task-created
    manifest, not a publisher ZIP.
  snapshot_sha256: bb595651538874220c4d1eae6520e7350da87d489a51e76173db1b7fdb37a88e
- evidence_id: source-9
  kind: primary_source
  reference: source:tavily:doi-10.1074-jbc.m110.115873-main-extraction
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2881769/
  accessed_at: '2026-12-11T13:47:48.650786Z'
  support: supports
  summary: 'Processed primary main text: Introduction, Methods, Results, Discussion
    and all eight captions assessed; original figure images assessed separately. Donor
    oxidation with purified SerABC and selenate, explicitly reported but unshown negative
    controls, well-level growth inhibition, and a proposed QCR/QDH model are distinguished.
    Supplements unavailable. Methods nitrite versus expression-comparison nitrate
    discrepancy retained. No native gene-necessity, complete product balance or measured
    energy stoichiometry inferred.'
  snapshot_sha256: 5f076d9091f3c393b6a4f14599a539e3d536306e1c4325569b6fe81fd0b49d3b
- evidence_id: source-10
  kind: primary_source
  reference: source:valency:PMID10826693-citation-abstract-json
  locator: https://pubmed.ncbi.nlm.nih.gov/10826693/
  accessed_at: '2026-12-11T13:46:56.104389Z'
  support: supports
  summary: Primary citation and abstract only, identifying purified SerABC subunits
    and cloned genes by N-terminal comparison. Native AJ007744 deposit independently
    links PMID10826693. Tn5-based isolation does not establish a clean deletion/complementation
    result, and SerD chaperoning is proposed. Full Methods, figures and sampling unavailable;
    this source is used for subunit identity, not a complete genetic necessity claim.
  snapshot_sha256: 04cb4cbf825f8264ea27ab60f39d8fabd4f2e5a3b48410cc928ff3774f08b0df
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR017840-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017840/
  accessed_at: '2026-12-11T11:52:43.560489Z'
  support: context_only
  summary: Native broad type-II molybdopterin subunit family spans selenate/chlorate
    reductases and other enzymes. It is broader than specifically named SerA and is
    not an exact whole-SerABC identity.
  snapshot_sha256: cc21bec046d9423d0ee16e8bd2f0949f5472be3098867b650fad9e2224097d3d
assessments:
- assessment_id: acceptor-context
  area: graph
  topic: 'Edge0: organismal acceptor context'
  outcome: supported
  summary: Anaerobic acetate/selenate culture and growth curves support use of selenate
    as terminal acceptor in Thauera selenatis. They do not establish individual gene
    necessity or a measured ATP yield. The Methods nitrite versus expression-comparison
    nitrate discrepancy remains explicit.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-9
  - source-8
- assessment_id: subunit-membership
  area: graph
  topic: 'Edge1: SerA membership in SerABC'
  outcome: supported
  summary: The2000 primary abstract describes purified subunits and N-terminal/gene
    comparison. Native AJ007744 directly cites the PMID and its SerA CDS matches Q9S1H0.
    SerA membership is distinct from whole-enzyme activity; Tn5-assisted cloning is
    not represented as a clean deletion/complementation result.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-10
  - source-6
  - source-5
- assessment_id: terminal-reaction
  area: graph
  topic: 'Edges2-4: SerABC activity and chemical scope'
  outcome: supported
  summary: The purified complete enzyme and selenate-dependent donor assay support
    terminal reductase activity. The assay monitors cytochrome oxidation and assigns
    selenite formation, without a new complete selenium mass balance or measured ionic
    speciation. GO0033797 supplies the separate function identity. Further elemental-selenium
    reduction is not encoded as respiration.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-9
  - source-8
  - source-1
- assessment_id: donor-capability
  area: graph
  topic: 'Edge5: purified cytc-Ts4 capability'
  outcome: supported
  summary: Figure3 shows donor spectral oxidation with SerABC and selenate. Enzyme-only,
    selenate-only and selenite-only no-shift controls are reported without traces;
    the cytc-Ts7 donor-negative result is also data not shown. No native necessity,
    exclusivity, direct upstream contact or independent assay replication count is
    inferred. The complete deposited c4 sequence is linked separately from eligibility.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-9
  - source-8
  - source-7
- assessment_id: protein-identity
  area: grounding
  topic: SerABC references and c4 eligibility
  outcome: supported
  summary: Reviewed PE1 SerA/B/C native metadata and MD5s were checked, and complete
    AJ007744 CDS translations exactly match918/327/239-residue entries, including
    SerB sequence version4. Deposits lack strain qualifiers. Chain annotations, incomplete
    observed peptide coverage and stock identity remain distinct. GU570563 matches
    D4P4Y6, but its native unreviewed PE4 status and absent Proteomes/PDB links fail
    the maintained example route; no unrelated homolog or metadata is substituted.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-10
  - source-9
  - source-5
  - source-6
  - source-7
- assessment_id: chemical-family-identity
  area: grounding
  topic: Exact chemicals, function and broader protein family
  outcome: supported
  summary: Active CHEBI15075 selenate and CHEBI18212 selenite2- replace generic role/conflated-product
    descriptions. Active GO0033797 identifies the activity. IPR017840 spans multiple
    type-II molybdopterin enzymes and is broader than specifically named SerA, while
    no whole-module identity follows from a subunit family. Reviewed label-only protein
    decisions remain explicit.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-3
  - source-2
  - source-1
  - source-11
- assessment_id: physiological-boundaries
  area: graph
  topic: Growth inhibition versus a proposed complete chain
  outcome: supported
  summary: Figure6 supports pharmacological QCR involvement indirectly. Ten replicate
    wells do not establish ten independent culture preparations. The alternative QDH
    identity, HQNO-loss explanation, Figure7 branch and energetic accounting are proposed;
    Figure8 is homology modeling. None becomes an established directed graph step.
    No transfer of the mechanism to other taxa is assumed.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-9
  - source-8
- assessment_id: provenance-products
  area: provenance
  topic: Eleven verified sources, guarded history and exact products
  outcome: supported
  summary: Ten selected source imports and one reused InterPro object retain exact
    original hashes and pending local receipts. Processed primary text/abstracts and
    ten unchanged native main images are distinguished; the image ZIP is task-created
    packaging, not a publisher archive, and failed supplements are excluded. Local
    import is not verified Drive publication. Guarded curation/history and generated
    products passed checks at the declared source revision.
  target_ids:
  - traitmech:000202
  evidence_ids:
  - source-9
  - source-10
  - source-8
  - source-5
  - source-6
  - source-7
findings: []
actions: []
links:
- research/selenate-causal-research-2026-12-11.md
- research/selenate-causal-sources-2026-12-11.json
- history/records/selenate_respiration/2026-12-11T142328Z-codex-50e4b5.yaml
limitations:
- The graph represents native terminal SerABC chemistry and purified cytochrome donor
  capability, not a complete respiratory chain or universal taxonomic mechanism.
- The donor assay measures spectral oxidation and assigns selenite formation; no new
  complete selenium mass balance, isolated-subunit necessity or direct ATP/proton
  stoichiometry is established.
- No-shift negative controls and cytc-Ts7 donor-negative results are explicitly reported
  but their traces are data not shown. No independent donor-assay replicate count
  is established.
- Growth inhibition supports QCR involvement indirectly. Ten replicate wells are not
  proven independent culture preparations. The QDH branch, HQNO-loss explanation and
  energetic accounting are proposed; physical upstream contacts and bypass identity
  remain unresolved.
- All eight native main figure images and both equations were viewed; Figure7 is a
  model and Figure8 a homology structure. Supplements S1/S2 were unavailable, and
  processed main text is distinct from original HTML/PDF. Older2000 evidence is abstract-only.
- Complete gene-deposit CDSs match the current protein sequences. Native chain annotations
  do not certify complete experimentally observed peptide coverage, a strain qualifier
  or a full experimental stock/construct. The MZ1T mapping reference is not the assayed
  organism.
- D4P4Y6 identity is verified but the entry does not satisfy the maintained unreviewed
  ProteinExample route. Its missing eligibility metadata and native donor necessity
  remain explicit.
- Methods nitrite versus expression-comparison nitrate discrepancy is retained. SerD
  assembly and selenite-to-elemental-selenium respiration are not encoded as demonstrated
  steps.
- Library import and pending receipt status do not certify Drive publication. Definition,
  hierarchy, PROPOSED mapping status and other inherited organismal occurrence evidence
  remain outside comprehensive revalidation. This is author self-assessment, without
  independent or human scientific approval.
tags:
- microbiology
- selenate
- respiration
- terminal-chemistry
- primary-evidence
```
