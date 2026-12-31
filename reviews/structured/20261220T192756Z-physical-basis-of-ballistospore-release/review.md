# Physical evidence for release of a mature ballistospore

- Review: 20261220T192756Z-physical-basis-of-ballistospore-release
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-20T19:22:12Z
- Finished UTC: 2026-12-20T19:27:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The fungal imaging and mechanical analysis support a physical graph of mature spore release. The developmental study does not establish a protein cause of release. The existing taxon and hierarchy are preserved.

## Scope And Provenance

Review the definition, species example, physical graph, evidence and discussion disposition.

Selection: The earlier source assessment established the physical interpretation while the record awaited an appropriate graph scope.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f0a8686dc679ac4b48a946a47f7de589d1b073.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000661 | data/traits/physiology/ballistospore_discharge.yaml | maintained | ballistospore discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| Check identifiers against local ontology files | passed | True | traitmech:000661 | The standard product recipe could not load four adapters offline during schema validation. The same validator ran in enforcement mode with explicit paths to three SQLite databases and the retained PATO and RO releases. Target columns, policies and exceptions were unchanged. |
| audit-writers | passed | True | traitmech:000661 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000661 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000661 | All five excerpts matched archived text. The 2017 model and supplement have a separate role. |
| candidate | passed | True | traitmech:000661 | The physical driver, taxon citation, directed path, excerpt checks and discussion anchors passed. |
| products | passed | True | traitmech:000661 | The rendered graph, discussion and sources agree with the record. The new graph is connected and has its own coverage status. |
| committed-inputs | passed | True | traitmech:000661 | All public inputs match the committed files. |
| Abstract comparison | passed | True | traitmech:000661 | Europe PMC matched two excerpts. The other three matched the original article XML. |
| dashboard | passed | True | traitmech:000661 | The regenerated dashboard reflects 938 records with graphs. |
| dashboard-tests | passed | True | traitmech:000661 | The README previously reported 170 physiology records with graphs. The live count is 171. All five tests passed after the table and totals were corrected. |

## Scientific And Domain Assessments

### Which event defines the trait?

identity: supported. Targets: traitmech:000661.

The record concerns departure of a mature spore. Production of a spore and later travel have separate evidence.

### What supports the yeast example?

evidence: supported. Targets: traitmech:000661.

The name and taxon match NCBI. The fungal study includes the species in its observations and measurements.

### What does the imaging show?

evidence: supported. Targets: traitmech:000661.

Figure 1c shows a recorded sequence in Armillaria tabescens. Table 1 gives measurements for the yeast example. The trajectories in Figure 3 are predictions.

### What explains the motion?

graph: supported. Targets: traitmech:000661.

In ballistospore_coalescence_and_motion, edge 0 links coalescence to momentum transfer using the first article. Edge 1 links that change to departure using the independent abstract. The images show movement. The causal account is the authors’ physical interpretation.

### Do the model observations extend the species evidence?

graph: supported. Targets: traitmech:000661.

The model and simulations provide physical interpretation. The supplemental descriptions belong to the same publication. The new graph makes no further species claim.

### Is a molecular mechanism for mature release established?

graph: supported. Targets: traitmech:000661.

The developmental delay cannot identify a protein responsible for departure. The record keeps evidence about formation separate.

### How are the nodes and taxon scoped?

grounding: supported. Targets: traitmech:000661.

The endpoint is the maintained trait. The physical driver and momentum remain descriptive. The existing yeast example supplies the taxon for the driver citation.

### How were the versions checked?

provenance: supported. Targets: traitmech:000661.

The indexed abstract supplies two excerpts. The two XML articles supply three. The model supplement and the image-bearing PDF remain distinct files in the source report.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| bullxml | doi:10.1371/journal.pone.0004163; https://pmc-oa-opendata.s3.amazonaws.com/PMC2612744.1/PMC2612744.1.xml — Introduction and Figure 1 | supports | The authors explain the physical event in terms of motion during coalescence and transfer of momentum. The driver edge cites this account. |
| bullpdf | doi:10.1371/journal.pone.0004163; https://pmc-oa-opendata.s3.amazonaws.com/PMC2612744.1/PMC2612744.1.pdf — Figure 1c, Table 1 and Figure 3 | supports | The recorded image sequence is from Armillaria tabescens. Table 1 includes measurements from Sporobolomyces salmonicolor. Figure 3 shows modeled trajectories. |
| phs1xml | doi:10.1371/journal.pone.0105147; https://pmc-oa-opendata.s3.amazonaws.com/PMC4141788.1/PMC4141788.1.xml — Developmental analysis | supports | The authors report impaired development. An observation of fewer discharged spores cannot identify a protein required for mature spore release. |
| noblin | doi:10.1242/jeb.029975; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19684219&amp;retmode=xml — Indexed abstract | supports | The authors link the momentum transfer to forward motion. The abstract supplies the second causal statement. |
| liupdf | doi:10.1098/rsif.2017.0083; https://uphyl.pratt.duke.edu/pubs/Liu_17_JRSI.pdf — Model and physical interpretation | supports | The model particles and simulations help explain the physical interpretation. They do not supply an independent observation on the canonical yeast. |
| liuextra | source:duke:liu-2017-jrsi-supplement-pdf; https://uphyl.pratt.duke.edu/pubs/Liu_17_JRSI_Suppl.pdf — Written supplement | supports | The supplement describes the model observations. Its captions and the main article count as one publication. The video files have not been scored. |
| taxonomy5005 | source:ncbi:taxonomy:5005:xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=5005&amp;retmode=xml — TaxId, ScientificName and Rank | supports | NCBI Taxonomy confirms the species name and identifier for the existing canonical example. This verifies taxon identity only. |

## Limits And Additional Notes

- The graph represents a physical explanation. It does not identify a molecular motor or establish a universal biological pathway.
- The review used the indexed abstract for Noblin and colleagues. The 2017 supplement contributed written descriptions only.
- The scope and hierarchy discussion remains open.
- The seven archived registration receipts showed pending publication. The review checked local files only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T192756Z-physical-basis-of-ballistospore-release
kind: record
repository: CultureBotAI/TraitMech
title: Physical evidence for release of a mature ballistospore
started_at: '2026-12-20T19:22:12Z'
finished_at: '2026-12-20T19:27:56Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared each causal statement with the archived
    source and checked the developmental and model studies separately.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The fungal imaging and mechanical analysis support a physical graph of mature
  spore release. The developmental study does not establish a protein cause of release.
  The existing taxon and hierarchy are preserved.
source:
  git_revision: 98f0a8686dc679ac4b48a946a47f7de589d1b073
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
  - path: README.md
    sha256: ca574044d4619c84b3776246125ea8d27d9e2db88545d594ff79e44a831032eb
    role: context
  - path: app/dashboard/priority.html
    sha256: 3abfcba9d2b3e25bf13e27849607b66b6ce12b5615fee54a3f38dbaba684ab1a
    role: context
  - path: app/dashboard/priority.json
    sha256: 41298b6c5807a52656419bce8f9a74ab5b13dd47d3a4e5ea2d8b7bea5793316f
    role: context
  - path: app/discussions/data.js
    sha256: e6d7ecc90e5df2be6cacf1f5f92dae883db484aae0fb7f5d8f32e291404289c2
    role: context
  - path: conf/discussions_config.yaml
    sha256: 5ee2b644a4d85c0d942fc6d4ece553f08f2bb4f6c5b3bcbb3e657c61b28e14a3
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/coverage.png
    sha256: ab59f2113fbf67b097da146a5ad9312b7a8c14776057e0eba9da5945e25cdb44
    role: context
  - path: dashboard/index.html
    sha256: 2874df5cc9462ffe74145febdb004b7a3fe1b3a2329d94040f1f1a5709877470
    role: context
  - path: data/traits/physiology/ballistospore_discharge.yaml
    sha256: 24d49b3e96b1e8a8a15aa244e59e211d0611b97fb76d7e6f102c1da357006e4f
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/ballistospore_discharge/2026-12-20T192225Z-codex-136d75.yaml
    sha256: bc91de2ffe0def40850b771acc6633620e7aeac1e8a016cc1eef1768bbe9dacb
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4d86034543b163cc9507f06a1eb89e17fd2e395e05cc142b5c7d29b3de145eae
    role: context
  - path: pages/category/physiology.html
    sha256: cc5ae1cf09faa3c5aed76ece870579450e92dd7a5f6a2ab50d0bcd516846737f
    role: context
  - path: pages/data/traits.json
    sha256: ebd791c1fc59ddc8e09477089ef2ef65fcaa0f674aee89ee42f4f8d0c96e9c3b
    role: context
  - path: pages/traits/physiology/ballistospore_discharge.html
    sha256: adc9b9d5cc18b92a3ebfd0e8f731470356db598bbe7db0d4ce178a0117341484
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 6a8b5cdb9e05af22247f7a3dbd44300bbc2dada8c498e12b81c5d991e574c024
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e71e2ed537562ed8c63a3b54e2dbfe2748a939eeb65efcb14cf856df3f4948c1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7c47851e543c154aa5eea24a41c79e63f756786ce8bf7aac730aead131e6876e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 834b7eb41aed73209d7a7004f580b139e838a03938028883d1574dfc4dc5815c
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 39fc667f3fff06d826cf7d83e402a7494d50e97587bbba932f5094ab769a5958
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: b6c9a8d8c78e03ce61a69e874ac7997e478576653cb02f983e89e7279815be7a
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 608a2145a94968afd4a8384bf67e651f225889113107896d4dca993f5e75ad56
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/ballistospore_discharge-causal-research-2026-12-20.md
    sha256: a6a23636a610a41c5796b70b6f9992fe1e84257ba283d902201cb75b58d1fa24
    role: context
  - path: research/ballistospore_discharge-causal-sources-2026-12-20.json
    sha256: 81b5c82a272fa803a8c15568f55328384ed477be8411b1f8257608b44df4af4c
    role: context
  - path: research/ballistospore_discharge-mechanism-assessment-2026-12-17.json
    sha256: 1314973417c7a10ebc0f2808dc13e8d03ac130fd25b57d6606f3403e01d5d290
    role: context
  - path: research/ballistospore_discharge-mechanism-assessment-2026-12-17.md
    sha256: 9e7ce4bd6c3979f9f69eef0b8eacb26340bb9aa4fcacf85423516f90026fca49
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_schema.py
    sha256: ea8eb5b6f5355a87f6270ec67793e0a05811b14a67828543dad90f2465c5ddb1
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/ballistospore_discharge.yaml
  target_id: traitmech:000661
  label: ballistospore discharge
  ownership_note: Check the physical explanation of mature spore release and the distinction
    from developmental evidence. Preserve the broader hierarchy question.
scope:
  description: Review the definition, species example, physical graph, evidence and
    discussion disposition.
  selection: The earlier source assessment established the physical interpretation
    while the record awaited an appropriate graph scope.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000661
  exclusions:
  - target: Dispersal hierarchy
    reason: The existing hierarchy question remains open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: Check identifiers against local ontology files
  status: passed
  required: true
  summary: The standard product recipe could not load four adapters offline during
    schema validation. The same validator ran in enforcement mode with explicit paths
    to three SQLite databases and the retained PATO and RO releases. Target columns,
    policies and exceptions were unchanged.
  target_ids:
  - traitmech:000661
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000661
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000661
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All five excerpts matched archived text. The 2017 model and supplement
    have a separate role.
  target_ids:
  - traitmech:000661
  command: .venv/bin/python .temp/causal-20261210/write_observedmotion_provenance_m5_v1624.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The physical driver, taxon citation, directed path, excerpt checks and
    discussion anchors passed.
  target_ids:
  - traitmech:000661
  command: .venv/bin/python .temp/causal-20261210/review_motion_sources_m5_v1624.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered graph, discussion and sources agree with the record. The new
    graph is connected and has its own coverage status.
  target_ids:
  - traitmech:000661
  command: .venv/bin/python .temp/causal-20261210/verify_maturemotion_products_m5_v1624.py
    maturemotion v3 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All public inputs match the committed files.
  target_ids:
  - traitmech:000661
  command: .venv/bin/python .temp/causal-20261210/inspect_maturemotion_final_m5_v1625.py
    maturemotion v3 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Europe PMC matched two excerpts. The other three matched the original article
    XML.
  target_ids:
  - traitmech:000661
  command: just verify-snippets --record .temp/causal-20261210/observedmotion-v1559-excerpt-selection.json
    --out .temp/causal-20261210/observedmotion-v1559-live-snippets.tsv --delay 18
  exit_code: 0
  expected_exit_code: 0
- check_id: dashboard
  name: dashboard
  status: passed
  required: true
  summary: The regenerated dashboard reflects 938 records with graphs.
  target_ids:
  - traitmech:000661
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: dashboard-tests
  name: dashboard-tests
  status: passed
  required: true
  summary: The README previously reported 170 physiology records with graphs. The
    live count is 171. All five tests passed after the table and totals were corrected.
  target_ids:
  - traitmech:000661
  command: uv run --offline pytest -q --tb=short -p no:cacheprovider tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: bullxml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0004163
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2612744.1/PMC2612744.1.xml
    — Introduction and Figure 1
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: The authors explain the physical event in terms of motion during coalescence
    and transfer of momentum. The driver edge cites this account.
  snapshot_sha256: dac06f17738a0323b0a1b13878d4d0adee3f2f40e5e442621d3bc3ee99d81728
- evidence_id: bullpdf
  kind: primary_source
  reference: doi:10.1371/journal.pone.0004163
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2612744.1/PMC2612744.1.pdf
    — Figure 1c, Table 1 and Figure 3
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: The recorded image sequence is from Armillaria tabescens. Table 1 includes
    measurements from Sporobolomyces salmonicolor. Figure 3 shows modeled trajectories.
  snapshot_sha256: 0ec9b596fe79b0f4b0e32b5d79cee269a1e9bade99b0dd8f6a203e2558846602
- evidence_id: phs1xml
  kind: primary_source
  reference: doi:10.1371/journal.pone.0105147
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4141788.1/PMC4141788.1.xml
    — Developmental analysis
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: The authors report impaired development. An observation of fewer discharged
    spores cannot identify a protein required for mature spore release.
  snapshot_sha256: 20c54733b0293a6107ce66550e3ebd8120cdf38bb13d211f40dce2723e3d925d
- evidence_id: noblin
  kind: primary_source
  reference: doi:10.1242/jeb.029975
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19684219&retmode=xml
    — Indexed abstract
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: The authors link the momentum transfer to forward motion. The abstract
    supplies the second causal statement.
  snapshot_sha256: 6581a4f4662431f15501e129dba7dd063de95f1cb1384fac9c53e1d37eb32474
- evidence_id: liupdf
  kind: primary_source
  reference: doi:10.1098/rsif.2017.0083
  locator: https://uphyl.pratt.duke.edu/pubs/Liu_17_JRSI.pdf — Model and physical
    interpretation
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: The model particles and simulations help explain the physical interpretation.
    They do not supply an independent observation on the canonical yeast.
  snapshot_sha256: 99e5a61bb36de28d3d2c9ebc6af10d852ddc6393422e7973be7e5610207276e7
- evidence_id: liuextra
  kind: primary_source
  reference: source:duke:liu-2017-jrsi-supplement-pdf
  locator: https://uphyl.pratt.duke.edu/pubs/Liu_17_JRSI_Suppl.pdf — Written supplement
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: The supplement describes the model observations. Its captions and the main
    article count as one publication. The video files have not been scored.
  snapshot_sha256: 9d9cbbbd67b80e870f9731153dc749a8ea5b01ae5187471c7a15b32c26bcc827
- evidence_id: taxonomy5005
  kind: database
  reference: source:ncbi:taxonomy:5005:xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=5005&retmode=xml
    — TaxId, ScientificName and Rank
  accessed_at: '2026-12-20T19:27:56Z'
  support: supports
  summary: NCBI Taxonomy confirms the species name and identifier for the existing
    canonical example. This verifies taxon identity only.
  snapshot_sha256: 50ed7a0b97af51d2747fe3d1c281f1a4af2073cff7a2fa61ddf8749901bf84bb
assessments:
- assessment_id: identity
  area: identity
  topic: Which event defines the trait?
  outcome: supported
  summary: The record concerns departure of a mature spore. Production of a spore
    and later travel have separate evidence.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - bullxml
  - phs1xml
- assessment_id: example
  area: evidence
  topic: What supports the yeast example?
  outcome: supported
  summary: The name and taxon match NCBI. The fungal study includes the species in
    its observations and measurements.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - bullpdf
  - taxonomy5005
- assessment_id: interpretation
  area: evidence
  topic: What does the imaging show?
  outcome: supported
  summary: Figure 1c shows a recorded sequence in Armillaria tabescens. Table 1 gives
    measurements for the yeast example. The trajectories in Figure 3 are predictions.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - bullpdf
  - bullxml
- assessment_id: driver
  area: graph
  topic: What explains the motion?
  outcome: supported
  summary: In ballistospore_coalescence_and_motion, edge 0 links coalescence to momentum
    transfer using the first article. Edge 1 links that change to departure using
    the independent abstract. The images show movement. The causal account is the
    authors’ physical interpretation.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - bullxml
  - noblin
- assessment_id: model
  area: graph
  topic: Do the model observations extend the species evidence?
  outcome: supported
  summary: The model and simulations provide physical interpretation. The supplemental
    descriptions belong to the same publication. The new graph makes no further species
    claim.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - liupdf
  - liuextra
- assessment_id: development
  area: graph
  topic: Is a molecular mechanism for mature release established?
  outcome: supported
  summary: The developmental delay cannot identify a protein responsible for departure.
    The record keeps evidence about formation separate.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - phs1xml
  - bullxml
- assessment_id: identity-links
  area: grounding
  topic: How are the nodes and taxon scoped?
  outcome: supported
  summary: The endpoint is the maintained trait. The physical driver and momentum
    remain descriptive. The existing yeast example supplies the taxon for the driver
    citation.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - taxonomy5005
  - bullxml
- assessment_id: sources
  area: provenance
  topic: How were the versions checked?
  outcome: supported
  summary: The indexed abstract supplies two excerpts. The two XML articles supply
    three. The model supplement and the image-bearing PDF remain distinct files in
    the source report.
  target_ids:
  - traitmech:000661
  evidence_ids:
  - bullxml
  - phs1xml
  - noblin
  - bullpdf
  - liuextra
findings: []
actions: []
links:
- research/ballistospore_discharge-causal-sources-2026-12-20.json
- research/ballistospore_discharge-causal-research-2026-12-20.md
- history/records/ballistospore_discharge/2026-12-20T192225Z-codex-136d75.yaml
- research/ballistospore_discharge-mechanism-assessment-2026-12-17.json
limitations:
- The graph represents a physical explanation. It does not identify a molecular motor
  or establish a universal biological pathway.
- The review used the indexed abstract for Noblin and colleagues. The 2017 supplement
  contributed written descriptions only.
- The scope and hierarchy discussion remains open.
- The seven archived registration receipts showed pending publication. The review
  checked local files only.
tags:
- microbiology
- fungi
- physical-mechanism
```
