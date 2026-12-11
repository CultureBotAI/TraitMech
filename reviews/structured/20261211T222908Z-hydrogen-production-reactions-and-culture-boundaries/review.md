# Fermentative hydrogen production: reaction and culture boundaries

- Review: 20261211T222908Z-hydrogen-production-reactions-and-culture-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T21:09:23Z
- Finished UTC: 2026-12-11T22:29:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate HydABC and FHL activities connect native chemical participants, while NK3A20 culture evidence bounds the added-H2 response. Canonical notes no longer present pathway background as a newly measured culture yield.

## Scope And Provenance

One graph with 15 nodes, 16 edges, one refreshed protein example, four new primary record-evidence entries, two qualified canonical notes, one OPEN discussion, both histories and affected products.

Selection: Existing microbial hydrogen-production record selected after mixed-acid fermentation; four primary studies and twelve native identity responses, including two rejected cluster candidates. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 10100841aaddd1b37c536c57c872299e9ffdfca6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000109 | data/traits/metabolism/fermentative_hydrogen_production.yaml | maintained | fermentative hydrogen production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000109 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000109 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000109 | All declared public review inputs match their exact committed blobs. |
| derived-products | passed | True | traitmech:000109 | Rendered scientific fields and the search entry equal the record; other changed pages differ only by corpus timestamp. |
| source-canary | passed | True | traitmech:000109 | All 21 selected excerpt occurrences match native primary text case-sensitively after Unicode and whitespace normalization; each source contributes at most 25 quoted words. One unchanged inherited missing snippet matches the existing baseline, with no new findings or baseline edits. |
| native-identities | passed | True | traitmech:000109 | Current native responses distinguish the activity and generic carrier forms from isolated clusters. The current HydA component metadata and five reused chemical identities are separately verified. |
| focused-uniprot | passed | True | traitmech:000109 | The maintained current-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Edges 0-7: HydABC and carrier reaction

graph: supported. Targets: traitmech:000109.

Native purified hydrogenase, POR and ferredoxin plus NADH and added flavin support efficient coupled H2 formation. Direct POR donation and residual dithionite limit absolute carrier necessity. Assigned net stoichiometry uses one NADH and two ferredoxin equivalents; equal electron contribution is not a molecular 1:1 ratio. Gas is measured, while complete carrier/proton pools and internal electron routing are not independently resolved.

### Edges 8-12: FHL activity and gas products

graph: supported. Targets: traitmech:000109.

Purified MG1655-associated FHL preparations generate H2 after formate addition with variable component retention. Separate isotope/deletion cultures support formate-derived CO2 and conditional H2 production. No fixed intact stoichiometry, oxygen-insensitive purified complex, membrane pumping or ATP synthesis follows.

### Edges 13-15: NK3A20 phenotype and added-H2 response

graph: supported. Targets: traitmech:000109.

Pure-culture headspace analysis establishes hydrogen formation and reduced net production in the tested added-H2 atmosphere. Total pressure and gas composition also change. Coculture methane-derived equivalents combine H2 and formate and do not separately quantify gross H2 flux. Genome-predicted hydrogenase activity and ATP yields remain hypotheses.

### Qualified Thermotoga examples

graph: supported. Targets: traitmech:000109.

The primary study supplies enzyme assays and cites pathway-level four-H2-per-glucose background, without a new whole-culture yield experiment. DSM 3109 occurs among current native MSB8 reference aliases. Existing canonical taxon IDs and citations remain, with notes that avoid historical sequence or yield overstatement.

### Activity, carrier, chemical and component identities

grounding: supported. Targets: traitmech:000109.

GO:0102220 identifies a reversible activity, while graph edges show the H2-producing direction. CHEBI:17513 and CHEBI:17908 identify generic carrier redox forms. CHEBI:33737/33738 describe isolated Fe2S2 clusters and are not adopted as carriers. Reviewed O52683 entry 159/sequence 1 is a 645-residue alpha component; both complete complexes retain reviewed source-defined labels.

### Removed broad environmental claims and explicit gaps

graph: supported. Targets: traitmech:000109.

The old universal low-H2, high-H2 and generic pH edges are replaced by the assessed, bounded culture result. No direct isolated low-H2 mechanism is inferred from mixed H2/formate transfer. Exact carrier sequence, internal routing, other microbial lineages and physiological energy coupling remain explicit OPEN questions.

### Originals, library status and maintained checks

provenance: supported. Targets: traitmech:000109.

Sixteen selected original objects and their metadata/receipt hashes are verified, including seven same-session reuses. The purported Kaminsky PDF CAPTCHA is excluded as science. Empty local lookups and generic failed gets do not prove remote absence, and publication remains pending. Guarded mutation, both history layers, regeneration and exact-source QC preserve the completed change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/JB.01582-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2698477/ | supports | Complete native main article scientific prose, Methods, Results/Discussion, Table1 and figure captions1-4 read. Main figure pixels, supplementary FiguresS1/S2, raw data and cited older biochemical studies are unassessed. Protein identity is checked against current native UniProt; annotations are not independent experimental replication. |
| source-2 | source:uniprot:O52683-json; https://rest.uniprot.org/uniprotkb/O52683.json | context_only | Current reviewed HydA alpha component, entry159/sequence1,645residues,taxon243274. Native strain aliases include DSM3109/MSB8 and the Schut2009 reference maps to this entry. This is not the whole complex or independent evidence for electronically inferred ATP coupling. |
| source-3 | doi:10.1128/aem.00634-23; https://pmc.ncbi.nlm.nih.gov/articles/PMC10617493/ | supports | Main scientific prose, Methods, Results, Discussion, Tables 1-4 and figure captions 1-5 have been read. Figure pixels, supplementary Figures S1-S3/Tables S1-S5, raw data, native genome annotations and cited earlier studies remain unassessed. Exact graph claims are confined to the assessed culture evidence. |
| source-4 | source:ols:GO0102220-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0102220 | context_only | Active molecular-function identity for the reversible reaction. Its definition is written in the hydrogen-oxidizing direction; the primary paper and current UniProt physiological direction support the reverse hydrogen-producing edges. The activity is not the protein complex. |
| source-5 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Active general hydrogen-nucleus identity with charge +1. Used for the assigned net reaction, without claiming measured proton flux or membrane translocation. |
| source-6 | source:ols:CHEBI17513-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17513 | context_only | Active generic reduced ferredoxin identity. It does not assign an exact sequence, iron-sulfur cluster class or experimental-stock match. |
| source-7 | source:ols:CHEBI17908-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17908 | context_only | Active generic oxidized ferredoxin identity. The reaction product refers to the carrier redox form, not a free iron-sulfur cluster. |
| source-8 | source:ols:CHEBI33737-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33737 | context_only | Active Fe2S2 cluster with charge +2, referenced within the native Rhea representation. It is not the whole oxidized ferredoxin molecule; no exact cluster class is imposed on the experimental carrier. |
| source-9 | source:ols:CHEBI33738-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33738 | context_only | Active Fe2S2 cluster with charge +1. It is not the whole reduced ferredoxin molecule and is retained only to document the rejected grounding candidate. |
| source-10 | doi:10.1073/pnas.1407927111; https://pmc.ncbi.nlm.nih.gov/articles/PMC4183296/ | supports | Main primary text including Introduction, Results, Discussion, concluding remarks, Methods, Table1 and Figures1-7 captions assessed. Figure pixels, raw data and supplementary information not assessed. |
| source-11 | doi:10.1099/mic.0.001167; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9558352/fullTextXML | supports | Full Methods, Results, Discussion/conclusions and Figures1-7 captions assessed; introductory material consulted through public discovery. Figure pixels, supplementary information and raw time-series data unassessed. |
| source-12 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-13 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Active native NAD(1-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-14 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276 | context_only | Active native dihydrogen identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-15 | source:ols:CHEBI15740-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15740 | context_only | Active native formate identity,definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation,flux or whole-cell phenotype. |
| source-16 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Active native carbon dioxide identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |

## Limits And Additional Notes

- HydABC activity uses native T. maritima enzyme, POR and ferredoxin with added flavin. Direct POR donation and dithionite complicate absolute carrier necessity. Net stoichiometry is assigned from coupled assays rather than complete independent carrier-pool measurements.
- The Thermotoga canonical notes distinguish cited pathway background from newly measured glucose yield. Current native strain aliases support the component reference without exact historical sequence equality.
- FHL purified-complex gas measurements and separate isotope/deletion cultures are distinct preparations. Variable component retention and headspace oxygen do not establish intact stoichiometry, intracellular oxygen, ion pumping or ATP coupling.
- NK3A20 added-H2 atmosphere changes pressure and gas composition as well as hydrogen. Net formation differs from total final gas including the initial addition. Coculture methane combines hydrogen and formate electron equivalents. Predicted Ech/Rnf activity and calculated ATP yields are not direct measurements.
- Four full primary articles and twelve native identity responses are retained, including two rejected isolated-cluster candidates. Seven same-session objects are reused. All selected library objects, metadata hashes and pending receipts are verified before the guarded write; successful Drive sharing is not claimed.
- All 21 selected excerpt occurrences match native primary text case-sensitively after Unicode and whitespace normalization, with at most 25 quoted words per source. One unchanged inherited missing-snippet warning is retained through the maintained baseline comparison; the baseline is not edited.
- Main scientific text, tables and captions have the scopes stated in each assessment. Figure pixels, supplements, raw data, original genome annotations and inherited overview citations are not newly assessed in full. The initial Schut inspection helper failed after writing identity/extract files because its helper path was absolute; a retained relative-path retry froze the unchanged inputs before the assessment.
- Definition, hierarchy, canonical taxon identifiers and references, graph ID, REVIEWED status and earlier history remain unchanged. Two canonical notes are qualified. Exact carrier sequence, internal electron routing, environmental responses across other fermenters and physiological energy coupling remain OPEN. Scientific review is author self-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T222908Z-hydrogen-production-reactions-and-culture-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Fermentative hydrogen production: reaction and culture boundaries'
started_at: '2026-12-11T21:09:23Z'
finished_at: '2026-12-11T22:29:08Z'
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
summary: Separate HydABC and FHL activities connect native chemical participants,
  while NK3A20 culture evidence bounds the added-H2 response. Canonical notes no longer
  present pathway background as a newly measured culture yield.
source:
  git_revision: 10100841aaddd1b37c536c57c872299e9ffdfca6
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 80bf165be8ad669e0e7b437e0ba40c625864a6d33f1ee28dddc2d3e79dceacd3
    role: context
  - path: app/dashboard/priority.json
    sha256: ac98949f00a6c22acc36b1ad51fe2eff1425b5a0081daffc725defbb9a08a47d
    role: context
  - path: app/discussions/data.js
    sha256: dccd65d7df8f7870971a1da16f1e9be72714abaf3a567d9e6369f790d0ce1fb3
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 9cf0339d8854fac011b7c10de38a819cc88f1c4cf63ced68c7c34ffae4d294c2
    role: context
  - path: data/traits/metabolism/fermentative_hydrogen_production.yaml
    sha256: 3545988f5c6d942114e6a244ee04955959026966d876cef8aa75ee2657a28d73
    role: target
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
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
  - path: history/records/fermentative_hydrogen_production/2026-12-11T220530Z-codex-330ccf.yaml
    sha256: 7c297ad62b5b3f3451a139cbe2bb14432739a2214e643bd95f888640b1d964fe
    role: context
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: e8588547f6dcd25b532d3f1a26fe641a4f2f6bad385c631fff3f041fc2712780
    role: context
  - path: pages/traits/metabolism/fermentative_hydrogen_production.html
    sha256: 5f20b5862bf84a58760f21057c382a8085e49fdb1340f9bff4b56ff55e5b7962
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 1d3dd36a4e0ff2add7a7b68e9e075f59b15fd84e9e4331d7757c8cd3ccecc2a3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9fd07dca308675f8edf114e50427607ead7833566b7fd96e503608741dbe44a7
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b2c62c72982aa04a8587f43d1b06ca26ff509cdd625a1731d57820871e640fc1
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 757369c67c4f8150a923bcef26dbc3c587cf5a7303da804b53c37b0d440791b7
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 69727e833b2ca133b6a7f25fed7d9c65f91d5e188dce540bf3b992fa285a7b10
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: bab28d77f66ea1e32162df853c5a435ef7b640590e4c3b58bd10aecc0a700c15
    role: context
  - path: research/fh2-causal-research-2026-12-11.md
    sha256: b6c254304db57c895cf1f910df80e71f317e19aef9499b7af924fe4b3ac93051
    role: context
  - path: research/fh2-causal-sources-2026-12-11.json
    sha256: 992c6b546c395e58553b433ec0ea7bf33df2abdfbdeb966d334fdde189e20580
    role: context
  - path: research/traits/metabolism/fermentative_hydrogen_production-deep-research-falcon.md
    sha256: 0fac1dce681b81bd8f1e08235312375e8ed9b64ce89dc4daf8d2a10a72597cfc
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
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
- target_id: traitmech:000109
  path: data/traits/metabolism/fermentative_hydrogen_production.yaml
  label: fermentative hydrogen production
  kind: maintained
  ownership_note: Maintained TraitRecord; use guarded writer and both history layers.
scope:
  description: One graph with 15 nodes, 16 edges, one refreshed protein example, four
    new primary record-evidence entries, two qualified canonical notes, one OPEN discussion,
    both histories and affected products.
  selection: Existing microbial hydrogen-production record selected after mixed-acid
    fermentation; four primary studies and twelve native identity responses, including
    two rejected cluster candidates. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000109
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition, hierarchy, canonical taxon identifiers/references, REVIEWED
      status and earlier history
    reason: Preserved; inherited overview sources were not newly reviewed in full.
  - target: Exact ferredoxin sequence, HydABC internal electron routing, FHL energy
      coupling and other fermenters
    reason: Explicit OPEN questions; no universal or fully reconstructed physiological
      mechanism is claimed.
  - target: Figure pixels, supplements, raw data and original NK3A20 genome annotations
    reason: Unassessed; the source-specific scopes are restricted to native main text,
      tables and captions.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-uniprot --merge-existing --accession O52683
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000109
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000109
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public review inputs match their exact committed blobs.
  target_ids:
  - traitmech:000109
  command: uv run --offline python .temp/causal-20261210/inspect_fh2_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and the search entry equal the record; other
    changed pages differ only by corpus timestamp.
  target_ids:
  - traitmech:000109
  command: uv run --offline python .temp/causal-20261210/verify_fh2_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 21 selected excerpt occurrences match native primary text case-sensitively
    after Unicode and whitespace normalization; each source contributes at most 25
    quoted words. One unchanged inherited missing snippet matches the existing baseline,
    with no new findings or baseline edits.
  target_ids:
  - traitmech:000109
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_fh2_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Current native responses distinguish the activity and generic carrier forms
    from isolated clusters. The current HydA component metadata and five reused chemical
    identities are separately verified.
  target_ids:
  - traitmech:000109
  command: uv run --offline python .temp/causal-20261210/assess_fh2_native.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The maintained current-accession audit passed with zero findings.
  target_ids:
  - traitmech:000109
  command: uv run --offline python .temp/causal-20261210/run_fh2_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/JB.01582-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2698477/
  accessed_at: '2026-12-11T21:41:28.982384Z'
  support: supports
  summary: Complete native main article scientific prose, Methods, Results/Discussion,
    Table1 and figure captions1-4 read. Main figure pixels, supplementary FiguresS1/S2,
    raw data and cited older biochemical studies are unassessed. Protein identity
    is checked against current native UniProt; annotations are not independent experimental
    replication.
  snapshot_sha256: 03a97e3e64b6d8a3a0687560cc3fe24c4245e84afa34dd09746039e81c2f4bdc
- evidence_id: source-2
  kind: database
  reference: source:uniprot:O52683-json
  locator: https://rest.uniprot.org/uniprotkb/O52683.json
  accessed_at: '2026-12-11T21:42:08.730176Z'
  support: context_only
  summary: Current reviewed HydA alpha component, entry159/sequence1,645residues,taxon243274.
    Native strain aliases include DSM3109/MSB8 and the Schut2009 reference maps to
    this entry. This is not the whole complex or independent evidence for electronically
    inferred ATP coupling.
  snapshot_sha256: c9a50383f8827bc07fb956872de8bdbb57179a9c13e6788796291398efd6e9d1
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/aem.00634-23
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10617493/
  accessed_at: '2026-12-11T21:49:08.921408Z'
  support: supports
  summary: Main scientific prose, Methods, Results, Discussion, Tables 1-4 and figure
    captions 1-5 have been read. Figure pixels, supplementary Figures S1-S3/Tables
    S1-S5, raw data, native genome annotations and cited earlier studies remain unassessed.
    Exact graph claims are confined to the assessed culture evidence.
  snapshot_sha256: 0b2c6e35b6326aef945335eab73a4bb24eecfcb17f10f4f474ba4ef00cbb8923
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0102220-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0102220
  accessed_at: '2026-12-11T21:55:33.559272Z'
  support: context_only
  summary: Active molecular-function identity for the reversible reaction. Its definition
    is written in the hydrogen-oxidizing direction; the primary paper and current
    UniProt physiological direction support the reverse hydrogen-producing edges.
    The activity is not the protein complex.
  snapshot_sha256: a22c3a550d45e00716cf93919bde002932feeb572f8d8e05fc1954ffd2ed91cc
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-11T21:55:33.560181Z'
  support: context_only
  summary: Active general hydrogen-nucleus identity with charge +1. Used for the assigned
    net reaction, without claiming measured proton flux or membrane translocation.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-6
  kind: database
  reference: source:ols:CHEBI17513-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17513
  accessed_at: '2026-12-11T21:55:33.560772Z'
  support: context_only
  summary: Active generic reduced ferredoxin identity. It does not assign an exact
    sequence, iron-sulfur cluster class or experimental-stock match.
  snapshot_sha256: c9ae3f694b5ff67200210d85191823cc4455682cdf5b75a2853ea8588ae55306
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI17908-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17908
  accessed_at: '2026-12-11T21:55:33.561314Z'
  support: context_only
  summary: Active generic oxidized ferredoxin identity. The reaction product refers
    to the carrier redox form, not a free iron-sulfur cluster.
  snapshot_sha256: 8358f18a923d1dd65b14a75334495007158cca2107e3ad55bd28f2034ed31509
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI33737-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33737
  accessed_at: '2026-12-11T21:55:33.561900Z'
  support: context_only
  summary: Active Fe2S2 cluster with charge +2, referenced within the native Rhea
    representation. It is not the whole oxidized ferredoxin molecule; no exact cluster
    class is imposed on the experimental carrier.
  snapshot_sha256: ecca3d95c42e368e3c612d8010f0223345aaf62b8ae8a56deda5de15b68580ab
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI33738-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33738
  accessed_at: '2026-12-11T21:55:33.562463Z'
  support: context_only
  summary: Active Fe2S2 cluster with charge +1. It is not the whole reduced ferredoxin
    molecule and is retained only to document the rejected grounding candidate.
  snapshot_sha256: 6d14665ac88e70443b21c7b7a9b049ded6f9e64ab7cdc4f3220693b31c699a3c
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1073/pnas.1407927111
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4183296/
  accessed_at: '2026-12-11T21:22:05.969644Z'
  support: supports
  summary: Main primary text including Introduction, Results, Discussion, concluding
    remarks, Methods, Table1 and Figures1-7 captions assessed. Figure pixels, raw
    data and supplementary information not assessed.
  snapshot_sha256: e1bce930d53be3c7835716c0ac73a840e5bf84f1ec96b2dc35773cfcc5438569
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1099/mic.0.001167
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9558352/fullTextXML
  accessed_at: '2026-12-11T21:22:05.981119Z'
  support: supports
  summary: Full Methods, Results, Discussion/conclusions and Figures1-7 captions assessed;
    introductory material consulted through public discovery. Figure pixels, supplementary
    information and raw time-series data unassessed.
  snapshot_sha256: 451b499c86e439c096a2c0b10636f157805a068603497f060af84287f2c79432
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
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-11T20:59:25.193020Z'
  support: context_only
  summary: Active native NAD(1-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276
  accessed_at: '2026-12-11T20:59:25.196496Z'
  support: context_only
  summary: Active native dihydrogen identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI15740-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15740
  accessed_at: '2026-12-11T21:30:10.931394Z'
  support: context_only
  summary: Active native formate identity,definition and reference chemical form inspected.
    Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation,flux or whole-cell phenotype.
  snapshot_sha256: c96bd2d67b79b7bb418b3b019964c58f301aa9399000636a7b2bd5c941273703
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T20:59:25.188808Z'
  support: context_only
  summary: Active native carbon dioxide identity and definition re-inspected for the
    mixed-acid graph. Standard chemical forms and enzyme-class definitions do not
    establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
assessments:
- assessment_id: coupled-hydrogenase
  area: graph
  topic: 'Edges 0-7: HydABC and carrier reaction'
  outcome: supported
  summary: Native purified hydrogenase, POR and ferredoxin plus NADH and added flavin
    support efficient coupled H2 formation. Direct POR donation and residual dithionite
    limit absolute carrier necessity. Assigned net stoichiometry uses one NADH and
    two ferredoxin equivalents; equal electron contribution is not a molecular 1:1
    ratio. Gas is measured, while complete carrier/proton pools and internal electron
    routing are not independently resolved.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: formate-route
  area: graph
  topic: 'Edges 8-12: FHL activity and gas products'
  outcome: supported
  summary: Purified MG1655-associated FHL preparations generate H2 after formate addition
    with variable component retention. Separate isotope/deletion cultures support
    formate-derived CO2 and conditional H2 production. No fixed intact stoichiometry,
    oxygen-insensitive purified complex, membrane pumping or ATP synthesis follows.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-10
  - source-11
- assessment_id: culture-response
  area: graph
  topic: 'Edges 13-15: NK3A20 phenotype and added-H2 response'
  outcome: supported
  summary: Pure-culture headspace analysis establishes hydrogen formation and reduced
    net production in the tested added-H2 atmosphere. Total pressure and gas composition
    also change. Coculture methane-derived equivalents combine H2 and formate and
    do not separately quantify gross H2 flux. Genome-predicted hydrogenase activity
    and ATP yields remain hypotheses.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-3
- assessment_id: canonical-context
  area: graph
  topic: Qualified Thermotoga examples
  outcome: supported
  summary: The primary study supplies enzyme assays and cites pathway-level four-H2-per-glucose
    background, without a new whole-culture yield experiment. DSM 3109 occurs among
    current native MSB8 reference aliases. Existing canonical taxon IDs and citations
    remain, with notes that avoid historical sequence or yield overstatement.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-1
  - source-2
- assessment_id: native-grounding
  area: grounding
  topic: Activity, carrier, chemical and component identities
  outcome: supported
  summary: GO:0102220 identifies a reversible activity, while graph edges show the
    H2-producing direction. CHEBI:17513 and CHEBI:17908 identify generic carrier redox
    forms. CHEBI:33737/33738 describe isolated Fe2S2 clusters and are not adopted
    as carriers. Reviewed O52683 entry 159/sequence 1 is a 645-residue alpha component;
    both complete complexes retain reviewed source-defined labels.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-2
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
- assessment_id: bounded-completeness
  area: graph
  topic: Removed broad environmental claims and explicit gaps
  outcome: supported
  summary: The old universal low-H2, high-H2 and generic pH edges are replaced by
    the assessed, bounded culture result. No direct isolated low-H2 mechanism is inferred
    from mixed H2/formate transfer. Exact carrier sequence, internal routing, other
    microbial lineages and physiological energy coupling remain explicit OPEN questions.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-1
  - source-3
  - source-10
  - source-11
- assessment_id: provenance-and-products
  area: provenance
  topic: Originals, library status and maintained checks
  outcome: supported
  summary: Sixteen selected original objects and their metadata/receipt hashes are
    verified, including seven same-session reuses. The purported Kaminsky PDF CAPTCHA
    is excluded as science. Empty local lookups and generic failed gets do not prove
    remote absence, and publication remains pending. Guarded mutation, both history
    layers, regeneration and exact-source QC preserve the completed change.
  target_ids:
  - traitmech:000109
  evidence_ids:
  - source-1
  - source-3
  - source-10
  - source-11
findings: []
actions: []
links:
- research/fh2-causal-research-2026-12-11.md
- research/fh2-causal-sources-2026-12-11.json
- history/records/fermentative_hydrogen_production/2026-12-11T220530Z-codex-330ccf.yaml
limitations:
- HydABC activity uses native T. maritima enzyme, POR and ferredoxin with added flavin.
  Direct POR donation and dithionite complicate absolute carrier necessity. Net stoichiometry
  is assigned from coupled assays rather than complete independent carrier-pool measurements.
- The Thermotoga canonical notes distinguish cited pathway background from newly measured
  glucose yield. Current native strain aliases support the component reference without
  exact historical sequence equality.
- FHL purified-complex gas measurements and separate isotope/deletion cultures are
  distinct preparations. Variable component retention and headspace oxygen do not
  establish intact stoichiometry, intracellular oxygen, ion pumping or ATP coupling.
- NK3A20 added-H2 atmosphere changes pressure and gas composition as well as hydrogen.
  Net formation differs from total final gas including the initial addition. Coculture
  methane combines hydrogen and formate electron equivalents. Predicted Ech/Rnf activity
  and calculated ATP yields are not direct measurements.
- Four full primary articles and twelve native identity responses are retained, including
  two rejected isolated-cluster candidates. Seven same-session objects are reused.
  All selected library objects, metadata hashes and pending receipts are verified
  before the guarded write; successful Drive sharing is not claimed.
- All 21 selected excerpt occurrences match native primary text case-sensitively after
  Unicode and whitespace normalization, with at most 25 quoted words per source. One
  unchanged inherited missing-snippet warning is retained through the maintained baseline
  comparison; the baseline is not edited.
- Main scientific text, tables and captions have the scopes stated in each assessment.
  Figure pixels, supplements, raw data, original genome annotations and inherited
  overview citations are not newly assessed in full. The initial Schut inspection
  helper failed after writing identity/extract files because its helper path was absolute;
  a retained relative-path retry froze the unchanged inputs before the assessment.
- Definition, hierarchy, canonical taxon identifiers and references, graph ID, REVIEWED
  status and earlier history remain unchanged. Two canonical notes are qualified.
  Exact carrier sequence, internal electron routing, environmental responses across
  other fermenters and physiological energy coupling remain OPEN. Scientific review
  is author self-review.
tags:
- microbiology
- fermentation
- hydrogen
- primary-evidence
```
