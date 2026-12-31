# Enterobacterial chemotaxis phosphorylation and behavioral graph review

- Review: 20261210T110907Z-chemotaxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T10:25:33Z
- Finished UTC: 2026-12-10T11:09:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised E. coli graph connects coupled CheY phosphorylation, a distinct phosphorylation state, adaptation, motor switching and gradient-conditioned runs. Source strains and assay levels remain explicit; domain entries no longer stand for whole adaptation proteins.

## Scope And Provenance

Every node and edge of the revised chemotaxis graph, native CheY example scope, corrected K-12 behavioral anchor and the new discussion. Definition, mapping status and unchanged record-level review citations remain context, including their existing missing-excerpt limitation.

Selection: Adjacent physiology target after the parent motility review; primary biochemical, signaling, motor and trajectory experiments were checked against the review-led graph and prior provider leads.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base faeac85c487091288da3502c69415a6fa002b19a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000086 | data/traits/physiology/chemotaxis.yaml | maintained | chemotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| audit-graphs | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| audit-graph-protein-taxa | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| audit-predicate-domains | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| audit-snippets | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| audit-uniprot | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| ground-nodes | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| ground-predicates | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| audit-proposals | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| check-biolink-coverage | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| gen-pages | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| gen-priority-dashboard | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| gen-discussions-data | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| validate-history | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| validate-products | passed | True | traitmech:000086 | Maintained validation or regeneration passed; corpus validation is not a scientific review of every record. |
| Source and graph canary | passed | True | traitmech:000086 | Fifteen graph/protein excerpts verified; five were checked visually in original page scans. Isolated graph structure, predicate and protein/taxon checks pass. The unchanged record-level nrmicro2505 snippet finding is explicitly retained and matches the existing baseline; no new graph/protein snippet findings. |
| Full repository QC | passed | True | traitmech:000086 | Full QC passed on the final committed source and regenerated products. |

## Scientific And Domain Assessments

### Components, flux and phosphorylation state

graph: supported. Targets: traitmech:000086.

chemosensory_core -&gt; chey_phosphorylation, chey -&gt; chey_phosphorylation and chey_phosphorylation -&gt; chey_phosphorylation_state distinguish assembly, substrate, reaction and state. Original pages 1208-1212 provide component omission/titration and ATP/Mg dependence. Receptor-enhanced CheA autophosphorylation without CheY was not demonstrated by this paper, so the graph represents the coupled flux rather than asserting that stronger step.

### Ligand and phosphatase effects

evidence: supported. Targets: traitmech:000086.

attractant_increase inhibits coupled phosphorylation through wild-type Tar; chez lowers the phosphorylated pool. Aspartate inhibition differs in the tumble-receptor preparation. Receptor amounts, membrane normalization, glycerol and later product decline limit interpretation. The CheZ addition result is distinguished from inferring a clearance pathway solely from declining signal.

### Temporal signaling and adaptation

scope: supported. Targets: traitmech:000086.

adaptation_factors contributes to adaptation, which changes chey_phosphorylation_state. CheR/CheB deletion and time courses support these functional edges. Attached RP437/RP2893-derived fluorescent-complementation strains and FRET near-steady-state assumptions are explicit. Individual methylation/demethylation reactions and CheB phosphorylation are not inferred as new experimental findings from this assay.

### Phosphorylated signal, motor response and running

graph: supported. Targets: traitmech:000086.

chey_phosphorylation_state and motor_switch feed clockwise_switching, which modulates run_tumble_dynamics. Sarkar phosphorylation/fusion controls, full-length FliM mutants, tethered rotation and liquid behavior support the branch. RP3098 binding assays and DFB228 phenotypes remain distinct. A precise atomic switching sequence or simultaneous observation of all motors and a free trajectory is not claimed.

### Directional persistence versus steering

evidence: supported. Targets: traitmech:000086.

chemical_gradient conditionally contributes to experienced attractant increase and modulates run_tumble_dynamics. AW405 capillary-gradient tracking supports longer up-gradient runs, appropriate concentration controls and no demonstrated turn-angle steering. Run dynamics contribute to the chemotaxis process, which realizes the trait. Estimated drift depends on an assumed angular relation and is not mislabeled as directly measured net drift; the source is not used as molecular phosphorylation evidence.

### Domain, family, aggregate and native sequence boundaries

grounding: supported. Targets: traitmech:000086.

IPR000673/IPR000780 are domain entries and no longer ground whole adaptation proteins. IPR004090/IPR039315/IPR051315 are component families, not the Tar-CheW-CheA assembly; the CheA description is machine-generated and unchecked. CheZ retains family IPR007439. P0AE67 is the native reviewed K-12 reference, entry 162/sequence 2/proteome UP000000625, not any fluorescent or FliM fusion or every experimental derivative allele.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:P0AE67-json; https://rest.uniprot.org/uniprotkb/P0AE67.json | context_only | Native K-12 CheY identity and broader InterPro cross-references; not fusion sequence proof; Original public API JSON |
| source-2 | source:pmc:sarkar2010-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9381/2889077/ba838476bbcb/pnas.1000935107fig03.jpg | supports | Inspected binding and soft-agar panel; not an image of a direct liquid-swimming assay; Original source figure JPEG |
| source-3 | doi:10.1073/pnas.1000935107; https://pmc.ncbi.nlm.nih.gov/articles/PMC2889077/ | supports | Primary CheY/switch binding and motor-direction experiments; Original PMC HTML |
| source-4 | doi:10.1073/pnas.86.4.1208; https://pmc.ncbi.nlm.nih.gov/articles/PMC286655/ | context_only | Abstract and source identity only; primary Methods/results were inspected in the separate original page scans; Original PMC HTML containing abstract and scan links |
| source-5 | doi:10.1073/pnas.011589998; https://pmc.ncbi.nlm.nih.gov/articles/PMC117525/ | supports | Primary temporal MeAsp/NiCl2 responses and CheR/CheB-dependent adaptation, with FRET proxy and fusion-background limitations; Original PMC HTML |
| source-6 | source:pmc:sourjik2002-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e604/117525/cadb3ab9faf1/pq0125899001.jpg | supports | Inspected temporal response and adaptation comparison; attached cells are not gradient navigation; Original source figure JPEG |
| source-7 | doi:10.1038/239500a0; https://nvladimus.github.io/pdf/1972Berg-Brown.pdf | supports | Primary AW405 K-12 tracking in capillary gradients: directional run persistence, controls and model-dependent drift estimates; Original scanned publication PDF from public scholarly copy |
| source-8 | source:pmc:borkovich1989-page-1208-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/d4b85cbb6353/pnas00244-0112.png | supports | Original page 1208 visually inspected for reconstitution Methods, component controls, phosphorylation results and limitations; Original source page PNG |
| source-9 | source:pmc:borkovich1989-page-1209-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/be23ea484db0/pnas00244-0113.png | supports | Original page 1209 visually inspected for reconstitution Methods, component controls, phosphorylation results and limitations; Original source page PNG |
| source-10 | source:pmc:borkovich1989-page-1210-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/9e90f8c32c15/pnas00244-0114.png | supports | Original page 1210 visually inspected for reconstitution Methods, component controls, phosphorylation results and limitations; Original source page PNG |
| source-11 | source:pmc:borkovich1989-page-1211-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/51fe494ba80d/pnas00244-0115.png | supports | Original page 1211 visually inspected for reconstitution Methods, component controls, phosphorylation results and limitations; Original source page PNG |
| source-12 | source:pmc:borkovich1989-page-1212-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/77f0cda5b226/pnas00244-0116.png | supports | Original page 1212 visually inspected for reconstitution Methods, component controls, phosphorylation results and limitations; Original source page PNG |
| source-13 | source:interpro:IPR004090-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/ | context_only | Component identity only; no component identifier stands for an aggregate; Original public API JSON |
| source-14 | source:interpro:IPR051315-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051315/ | context_only | Component identity only; no component identifier stands for an aggregate; entry description is flagged machine-generated and unchecked; Original public API JSON |
| source-15 | source:interpro:IPR000673-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000673/ | context_only | Domain entry, not an exact whole-protein or two-protein aggregate identity; Original public API JSON |
| source-16 | source:interpro:IPR000780-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000780/ | context_only | Domain entry, not an exact whole-protein or two-protein aggregate identity; Original public API JSON |
| source-17 | source:interpro:IPR007439-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007439/ | context_only | CheZ family identity; not independent primary mechanism evidence; Original public API JSON |
| source-18 | source:interpro:IPR039315-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039315/ | context_only | Component identity only; no component identifier stands for an aggregate; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no new human approval or corpus-wide scientific completion is implied.
- Representative E. coli attractant mechanism, not exhaustive microbial chemotaxis. Alternative phosphatases, adaptation routes and receptor architectures remain open.
- Distinct KO607, RP437/RP2893-derived, RP3098/DFB228 and AW405 backgrounds are not a single matched experiment or asserted to be sequence-identical.
- FRET is a phosphorylation-dependent interaction proxy; capillary concentrations and drift estimates involve models. Raw measurements, movies and quantitative datasets were not independently reanalyzed.
- Definition, mapping status and old record-level review citations are unchanged context. The exact pre-existing missing-snippet finding at evidence[1] for DOI:10.1038/nrmicro2505 remains in the native baseline and is not closed by this graph-scoped review.
- Five short Borkovich excerpts were verified visually against original page scans; OCR is only a reading aid. The PMC landing HTML is an abstract representation, not the full experimental text.
- Source files retain their rights and actual library publication statuses. Pending Drive publication is not claimed shared. No author request or paid research call was made.
- No complete motor conformational trajectory, precise phosphorylation occupancy, universal CheZ requirement or direct proof of every adaptation chemical reaction is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T110907Z-chemotaxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Enterobacterial chemotaxis phosphorylation and behavioral graph review
started_at: '2026-12-10T10:25:33Z'
finished_at: '2026-12-10T11:09:07Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised E. coli graph connects coupled CheY phosphorylation, a distinct
  phosphorylation state, adaptation, motor switching and gradient-conditioned runs.
  Source strains and assay levels remain explicit; domain entries no longer stand
  for whole adaptation proteins.
source:
  git_revision: faeac85c487091288da3502c69415a6fa002b19a
  state: git_commit
  inputs:
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/chemotaxis.yaml
    sha256: 63c4a4a30927ff79948f955e2142a72686f65190a28e4b6568cbb19ea338f065
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/chemotaxis/2026-12-10T105006Z-codex-fb621b.yaml
    sha256: 5ecddac6b26b12b730e90a2c41df20145b14ed57de46a8e35e1558fb7a8f2736
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/chemotaxis-causal-curation-2026-12-10.md
    sha256: f9b948010bd71c785f3d322213ac3b1af6d673dbd77fd71574dd59f98c35ca1c
    role: context
  - path: research/chemotaxis-causal-sources-2026-12-10.json
    sha256: 3c54a613cc07caed1a55f497ce20d3f77b00f8ee4d5617c1ceeb1233286078f6
    role: context
  - path: research/traits/physiology/chemotaxis-deep-research-falcon.md
    sha256: 86b3b35bf2b7c2ddb22b643347fb86ade295421e67ca905be097a70b89c0981a
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: Every node and edge of the revised chemotaxis graph, native CheY example
    scope, corrected K-12 behavioral anchor and the new discussion. Definition, mapping
    status and unchanged record-level review citations remain context, including their
    existing missing-excerpt limitation.
  selection: Adjacent physiology target after the parent motility review; primary
    biochemical, signaling, motor and trajectory experiments were checked against
    the review-led graph and prior provider leads.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000086
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000086
  path: data/traits/physiology/chemotaxis.yaml
  label: chemotaxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/chemotaxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just validate-strict data/traits/physiology/chemotaxis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just audit-uniprot --merge-existing --accession P0AE67
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus validation is not
    a scientific review of every record.
  target_ids:
  - traitmech:000086
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Fifteen graph/protein excerpts verified; five were checked visually in
    original page scans. Isolated graph structure, predicate and protein/taxon checks
    pass. The unchanged record-level nrmicro2505 snippet finding is explicitly retained
    and matches the existing baseline; no new graph/protein snippet findings.
  target_ids:
  - traitmech:000086
  command: uv run python .temp/causal-20261210/check_chemotaxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the final committed source and regenerated products.
  target_ids:
  - traitmech:000086
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:P0AE67-json
  locator: https://rest.uniprot.org/uniprotkb/P0AE67.json
  accessed_at: '2026-12-10T09:35:33.075219Z'
  support: context_only
  summary: Native K-12 CheY identity and broader InterPro cross-references; not fusion
    sequence proof; Original public API JSON
  snapshot_sha256: 2b48a9904edb5015582131881d3f45f04b7f7d8debccb21d949b2e105a94d391
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:sarkar2010-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9381/2889077/ba838476bbcb/pnas.1000935107fig03.jpg
  accessed_at: '2026-12-10T09:36:09.484640Z'
  support: supports
  summary: Inspected binding and soft-agar panel; not an image of a direct liquid-swimming
    assay; Original source figure JPEG
  snapshot_sha256: f05331f690897794656803656c40860ae27c44b6c8cef7114e97866a989905fe
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1000935107
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2889077/
  accessed_at: '2026-12-10T09:22:26.630758Z'
  support: supports
  summary: Primary CheY/switch binding and motor-direction experiments; Original PMC
    HTML
  snapshot_sha256: 88ad417a967e15b350ebe342d7a59679bd3c3f655a88782a96cd9e9ed6e1483e
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.86.4.1208
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC286655/
  accessed_at: '2026-12-10T10:23:16.212723Z'
  support: context_only
  summary: Abstract and source identity only; primary Methods/results were inspected
    in the separate original page scans; Original PMC HTML containing abstract and
    scan links
  snapshot_sha256: 80bad7fa1f3955fd9cc5e15736c44c32c0c1185b2dcb1f35a1c710d88a06d2d7
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1073/pnas.011589998
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC117525/
  accessed_at: '2026-12-10T10:27:00.962461Z'
  support: supports
  summary: Primary temporal MeAsp/NiCl2 responses and CheR/CheB-dependent adaptation,
    with FRET proxy and fusion-background limitations; Original PMC HTML
  snapshot_sha256: bc62a299b77bf68e6f9b874efb7fa095e2aedabcb729a6da998f83b2ebb8a0b5
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:sourjik2002-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e604/117525/cadb3ab9faf1/pq0125899001.jpg
  accessed_at: '2026-12-10T10:30:46.364765Z'
  support: supports
  summary: Inspected temporal response and adaptation comparison; attached cells are
    not gradient navigation; Original source figure JPEG
  snapshot_sha256: da9be0df5defa9a9fa868816ff675af662b21f52058fdc175ce41af3468dd263
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1038/239500a0
  locator: https://nvladimus.github.io/pdf/1972Berg-Brown.pdf
  accessed_at: '2026-12-10T10:35:22.886647Z'
  support: supports
  summary: 'Primary AW405 K-12 tracking in capillary gradients: directional run persistence,
    controls and model-dependent drift estimates; Original scanned publication PDF
    from public scholarly copy'
  snapshot_sha256: 45bf0ecb8d342eaf368f2f6e35dfd6ceea2d114ce56f9341d8e38bff98d426d9
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:borkovich1989-page-1208-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/d4b85cbb6353/pnas00244-0112.png
  accessed_at: '2026-12-10T10:24:21.261817Z'
  support: supports
  summary: Original page 1208 visually inspected for reconstitution Methods, component
    controls, phosphorylation results and limitations; Original source page PNG
  snapshot_sha256: c1815c504f2e0f3d3887f8cdab182c356e6437be2438ef3d744d694491cef9fd
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:borkovich1989-page-1209-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/be23ea484db0/pnas00244-0113.png
  accessed_at: '2026-12-10T10:24:21.709768Z'
  support: supports
  summary: Original page 1209 visually inspected for reconstitution Methods, component
    controls, phosphorylation results and limitations; Original source page PNG
  snapshot_sha256: ab5359b151afeafcf006f934b3ce922829e4a6939df0e9782dc33ab722612b22
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:borkovich1989-page-1210-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/9e90f8c32c15/pnas00244-0114.png
  accessed_at: '2026-12-10T10:24:22.158414Z'
  support: supports
  summary: Original page 1210 visually inspected for reconstitution Methods, component
    controls, phosphorylation results and limitations; Original source page PNG
  snapshot_sha256: 8f6eb570b66bc4e20172af571bba9ceeb79cb9cc1fb1f177e011893fabbaf69b
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:borkovich1989-page-1211-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/51fe494ba80d/pnas00244-0115.png
  accessed_at: '2026-12-10T10:24:22.558769Z'
  support: supports
  summary: Original page 1211 visually inspected for reconstitution Methods, component
    controls, phosphorylation results and limitations; Original source page PNG
  snapshot_sha256: 5ffe58095fac369cb10b41762e530d40554330bae5dc7f288c3ad69a66243735
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:borkovich1989-page-1212-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6093/286655/77f0cda5b226/pnas00244-0116.png
  accessed_at: '2026-12-10T10:24:23.012888Z'
  support: supports
  summary: Original page 1212 visually inspected for reconstitution Methods, component
    controls, phosphorylation results and limitations; Original source page PNG
  snapshot_sha256: 03878e30c83a7bf9c48c5fa29ecd323845412aa18a2a2f3f88715d99cad20663
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR004090-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/
  accessed_at: '2026-12-10T10:37:57.038482Z'
  support: context_only
  summary: Component identity only; no component identifier stands for an aggregate;
    Original public API JSON
  snapshot_sha256: ee61ebc5b50e101956335581974e08e4ceebd4a29f558dc3b74f445581b3c957
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR051315-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051315/
  accessed_at: '2026-12-10T10:37:53.514228Z'
  support: context_only
  summary: Component identity only; no component identifier stands for an aggregate;
    entry description is flagged machine-generated and unchecked; Original public
    API JSON
  snapshot_sha256: 3a0d3c4af5ab1272fd0a7a1eba2a63c1431e9493a134483806a9f20a83aa832d
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR000673-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000673/
  accessed_at: '2026-12-10T10:37:53.831600Z'
  support: context_only
  summary: Domain entry, not an exact whole-protein or two-protein aggregate identity;
    Original public API JSON
  snapshot_sha256: 79b1eebe3517576c7e582b9705825de9a4cfe46d534284edcc999dc5476028a6
- evidence_id: source-16
  kind: database
  reference: source:interpro:IPR000780-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000780/
  accessed_at: '2026-12-10T10:37:56.835511Z'
  support: context_only
  summary: Domain entry, not an exact whole-protein or two-protein aggregate identity;
    Original public API JSON
  snapshot_sha256: 3b95e7065fad6ab0bb5a9a4f534bb94c15764e0a1884a5f6c132be97feb7abb2
- evidence_id: source-17
  kind: database
  reference: source:interpro:IPR007439-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007439/
  accessed_at: '2026-12-10T10:37:53.881855Z'
  support: context_only
  summary: CheZ family identity; not independent primary mechanism evidence; Original
    public API JSON
  snapshot_sha256: 5e17ed10866142f4325166c6c338fee0941e4c97e4fa097effa5248b9b4262a0
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR039315-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR039315/
  accessed_at: '2026-12-10T10:37:53.881718Z'
  support: context_only
  summary: Component identity only; no component identifier stands for an aggregate;
    Original public API JSON
  snapshot_sha256: 69c605b71bcce82d2a2ff54a3c3a7db39858b877732fce0ed6d13a84cd0b223a
assessments:
- assessment_id: coupled-phosphorylation
  area: graph
  topic: Components, flux and phosphorylation state
  outcome: supported
  summary: chemosensory_core -> chey_phosphorylation, chey -> chey_phosphorylation
    and chey_phosphorylation -> chey_phosphorylation_state distinguish assembly, substrate,
    reaction and state. Original pages 1208-1212 provide component omission/titration
    and ATP/Mg dependence. Receptor-enhanced CheA autophosphorylation without CheY
    was not demonstrated by this paper, so the graph represents the coupled flux rather
    than asserting that stronger step.
  target_ids:
  - traitmech:000086
  evidence_ids:
  - source-10
  - source-11
  - source-12
- assessment_id: signal-direction
  area: evidence
  topic: Ligand and phosphatase effects
  outcome: supported
  summary: attractant_increase inhibits coupled phosphorylation through wild-type
    Tar; chez lowers the phosphorylated pool. Aspartate inhibition differs in the
    tumble-receptor preparation. Receptor amounts, membrane normalization, glycerol
    and later product decline limit interpretation. The CheZ addition result is distinguished
    from inferring a clearance pathway solely from declining signal.
  target_ids:
  - traitmech:000086
  evidence_ids:
  - source-9
  - source-11
- assessment_id: adaptation-fret
  area: scope
  topic: Temporal signaling and adaptation
  outcome: supported
  summary: adaptation_factors contributes to adaptation, which changes chey_phosphorylation_state.
    CheR/CheB deletion and time courses support these functional edges. Attached RP437/RP2893-derived
    fluorescent-complementation strains and FRET near-steady-state assumptions are
    explicit. Individual methylation/demethylation reactions and CheB phosphorylation
    are not inferred as new experimental findings from this assay.
  target_ids:
  - traitmech:000086
  evidence_ids:
  - source-5
  - source-6
- assessment_id: switching-behavior
  area: graph
  topic: Phosphorylated signal, motor response and running
  outcome: supported
  summary: chey_phosphorylation_state and motor_switch feed clockwise_switching, which
    modulates run_tumble_dynamics. Sarkar phosphorylation/fusion controls, full-length
    FliM mutants, tethered rotation and liquid behavior support the branch. RP3098
    binding assays and DFB228 phenotypes remain distinct. A precise atomic switching
    sequence or simultaneous observation of all motors and a free trajectory is not
    claimed.
  target_ids:
  - traitmech:000086
  evidence_ids:
  - source-3
  - source-2
- assessment_id: gradient-navigation
  area: evidence
  topic: Directional persistence versus steering
  outcome: supported
  summary: chemical_gradient conditionally contributes to experienced attractant increase
    and modulates run_tumble_dynamics. AW405 capillary-gradient tracking supports
    longer up-gradient runs, appropriate concentration controls and no demonstrated
    turn-angle steering. Run dynamics contribute to the chemotaxis process, which
    realizes the trait. Estimated drift depends on an assumed angular relation and
    is not mislabeled as directly measured net drift; the source is not used as molecular
    phosphorylation evidence.
  target_ids:
  - traitmech:000086
  evidence_ids:
  - source-7
- assessment_id: protein-grounding
  area: grounding
  topic: Domain, family, aggregate and native sequence boundaries
  outcome: supported
  summary: IPR000673/IPR000780 are domain entries and no longer ground whole adaptation
    proteins. IPR004090/IPR039315/IPR051315 are component families, not the Tar-CheW-CheA
    assembly; the CheA description is machine-generated and unchecked. CheZ retains
    family IPR007439. P0AE67 is the native reviewed K-12 reference, entry 162/sequence
    2/proteome UP000000625, not any fluorescent or FliM fusion or every experimental
    derivative allele.
  target_ids:
  - traitmech:000086
  evidence_ids:
  - source-15
  - source-16
  - source-13
  - source-18
  - source-14
  - source-17
  - source-1
findings: []
actions: []
limitations:
- Curator self-review only; no new human approval or corpus-wide scientific completion
  is implied.
- Representative E. coli attractant mechanism, not exhaustive microbial chemotaxis.
  Alternative phosphatases, adaptation routes and receptor architectures remain open.
- Distinct KO607, RP437/RP2893-derived, RP3098/DFB228 and AW405 backgrounds are not
  a single matched experiment or asserted to be sequence-identical.
- FRET is a phosphorylation-dependent interaction proxy; capillary concentrations
  and drift estimates involve models. Raw measurements, movies and quantitative datasets
  were not independently reanalyzed.
- Definition, mapping status and old record-level review citations are unchanged context.
  The exact pre-existing missing-snippet finding at evidence[1] for DOI:10.1038/nrmicro2505
  remains in the native baseline and is not closed by this graph-scoped review.
- Five short Borkovich excerpts were verified visually against original page scans;
  OCR is only a reading aid. The PMC landing HTML is an abstract representation, not
  the full experimental text.
- Source files retain their rights and actual library publication statuses. Pending
  Drive publication is not claimed shared. No author request or paid research call
  was made.
- No complete motor conformational trajectory, precise phosphorylation occupancy,
  universal CheZ requirement or direct proof of every adaptation chemical reaction
  is asserted.
links:
- research/chemotaxis-causal-curation-2026-12-10.md
- research/chemotaxis-causal-sources-2026-12-10.json
- history/records/chemotaxis/2026-12-10T105006Z-codex-fb621b.yaml
tags:
- microbiology
- chemotaxis
- causal-graphs
```
