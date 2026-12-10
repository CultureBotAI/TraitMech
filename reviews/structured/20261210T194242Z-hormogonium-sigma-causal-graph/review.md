# Sigma-factor control of hormogonium morphology and locomotion

- Review: 20261210T194242Z-hormogonium-sigma-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T19:07:32Z
- Finished UTC: 2026-12-10T19:42:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative N. punctiforme mechanism separates SigJ/SigC-dependent morphological differentiation, SigF-dependent locomotion and transcript dependence without claiming direct promoter recognition.

## Scope And Provenance

All six nodes and seven edges of hormogonium_sigma_development, the three exact protein references, induced wild-type canonical exemplar and updated mechanism discussion.

Selection: This microbiology record lacked a causal graph and deferred its strain/protein anchors pending primary panels and supplements.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 90b81ec320de99a78b2366be0306c3bf1b5de1d8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000651 | data/traits/morphology/hormogonium_formation.yaml | maintained | hormogonium formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| audit-graphs | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| audit-graph-protein-taxa | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| audit-predicate-domains | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| audit-snippets | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| audit-uniprot | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| ground-nodes | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| ground-predicates | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| audit-proposals | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| check-biolink-coverage | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| gen-pages | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| gen-priority-dashboard | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| gen-discussions-data | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| validate-history | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| validate-products | passed | True | traitmech:000651 | Maintained command passed; corpus diagnostics do not certify scientific coverage. |
| Full repository QC | passed | True | traitmech:000651 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review input verification | passed | True | traitmech:000651 | All inspected inputs match the committed blobs at the full-QC revision. Separate akinete acquisition is private research, without trait mutation. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000651 | Ten new excerpts match the main original or inspected strain-table PDF. Isolated graph, predicate, snippet, protein-coverage and grounding checks passed before guarded application; the final record equals that checked preview. |
| writer-audit | passed | True | traitmech:000651 | Maintained heuristic writer audit passed; legacy diagnostics are not a guarantee that every corpus writer satisfies policy. |
| pinned-discussions | passed | True | traitmech:000651 | Discussions were regenerated using the shared-tool revision pinned by scripts/.vendored_canon_ref. The generated shell matches the previous shell; only the target discussion payload changes. |

## Scientific And Domain Assessments

### Edges0–2: transcript dependence

graph: supported. Targets: traitmech:000651.

SigJ deletion prevents normal sigC and sigF induction; SigC deletion prevents the sigJ transcript rise. Many SigJ-dependent genes and sigF still respond in the sigC mutant, so the feedback edge concerns transcription rather than all SigJ activity. Five-time-point RNA-seq and RT-qPCR support dependence in the altered developmental state. The entity-level biolink:regulates relation permits indirect regulation. Motif occurrence, coexpression and protein-family annotation are not evidence of direct promoter binding or protein contact. Proposed posttranscriptional activation remains unresolved.

### Edges3–4/6: morphological differentiation

graph: supported. Targets: traitmech:000651.

Figure1B and FigureS1 show that deleting SigJ or SigC changes the normal cell-length and attached-heterocyst response after sucralose removal in nitrogen-free AA/4. SigJ cells still show some division; SigC has a pre-induction size phenotype and rare elongated cells. These limits preclude an exclusively stage-specific or absolute no-division claim. Three biological replicates with SD and between-strain tests are reported. The process-to-trait edge interprets the differentiated filament morphology; it does not require motility, gas vesicles, permanent heterocyst absence or symbiosis in all lineages.

### Edge5: separable SigF locomotion branch

graph: supported. Targets: traitmech:000651.

The sigF deletion differentiates morphologically but fails colony spreading. Trans-complementation restores movement below wild-type levels, supporting a genetic contribution. This assay does not separately quantify morphological rescue. The reported time-lapse movie was not independently inspected. Potential cotranscription of sigF with downstream hypothetical genes remains a limit; movement does not become a necessary edge into the morphology trait.

### Exact protein references and generic regulator identities

grounding: supported. Targets: traitmech:000651.

TableS1A/B maps SigC to Npun_F0996/B2IV51, SigJ to Npun_R1337/B2IYG2, and SigF to Npun_F4811/B2IZ53. Native UniProt confirms unreviewed entries, versions97/1,96/1,90/1, lengths416/261/269, taxon63737 and proteomeUP000001191. Broad sigma-factor/domain annotations do not identify exact taxon-agnostic developmental regulators, so the nodes remain REVIEWED_LABEL_ONLY with explicit reasons; accessions are examples. Automated FliA/WhiG labels are not flagellar-motility evidence. References are not deletion alleles or independently sequenced experimental stocks.

### Induced wild-type exemplar and unresolved construct naming

scope: supported. Targets: traitmech:000651.

TableS1A identifies wild-type ATCC29133 from ATCC, while morphology panels establish its induced hormogonium stage. Native culture aliases support PCC73102/taxon63737. UCD153 is a distinct reduced-motility derivative used for the initial transposon screen, not the targeted-deletion background. Main Methods name pKDDR413 for sigF deletion whereas TableS1A names pDDR422. The discrepancy is retained without guessing an exact plasmid identity; concordant locus and primer mappings support the protein reference. PROPOSED status and the ontology/hierarchy discussion remain unchanged.

### Primary inspection and open developmental branches

scope: supported. Targets: traitmech:000651.

All main scientific text and captions, two main figure images, two supplementary figures and all three strain-table pages were inspected. Direct recognition, upstream signal reception, specific division effectors, posttranscriptional activation and lineage transfer remain open. Later HrmX, Cappable-seq, septal-junction and cell-shape studies are discovery leads only. The graph is a representative mechanism, not a complete developmental pathway. The rendered graph and search payload match the curated record.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/msphere.00231-19; https://pmc.ncbi.nlm.nih.gov/articles/PMC6495340/ | supports | All main scientific text, Methods and main figure/supplement captions read. Genetic perturbations, morphology and transcript dependence assessed; movie and raw expression/motif datasets not independently inspected.; Original PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-2 | source:pmc:gonzalez2019-hormogonium-fig1-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/89bc/6495340/6bf8dc4e738f/mSphere.00231-19-f0001.jpg | supports | Figure1 phenotypic deletion/complementation, morphology and protein/HPS panels inspected. Main caption and Methods read; no independent raw-data quantitation. Original CDN bytes independently match the official cloud-object MD5.; Original PMC figure JPEG; timestamp basis: Original successful CDN download file-write timestamp; later independently matched official cloud-object MD5 |
| source-3 | source:pmc:gonzalez2019-hormogonium-fig3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/89bc/6495340/9b1bd4fc15a8/mSphere.00231-19-f0003.jpg | supports | Figure3 sigma-factor and regulon transcript heat maps inspected. Main caption and Methods read; no independent raw-data quantitation. Original CDN bytes independently match the official cloud-object MD5.; Original PMC figure JPEG; timestamp basis: Original successful CDN download file-write timestamp; later independently matched official cloud-object MD5 |
| source-4 | source:pmc:gonzalez2019-hormogonium-sf001-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/mSphere.00231-19-sf001.pdf | supports | FigureS1 single page rendered and visually inspected with the main caption: cell length, attached-heterocyst proportions and rare elongated sigC cells. Three biological replicates, SD and between-strain tests; no raw-data quantitation. Advertised object MD5 matched.; Original supplementary PDF from official PMC Cloud Service; timestamp basis: HTTP retrieval completion |
| source-5 | source:pmc:gonzalez2019-hormogonium-sf003-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/mSphere.00231-19-sf003.pdf | supports | FigureS3 single page rendered and visually inspected with the main caption: RNA-seq and RT-qPCR time courses compared for the sigma factors and selected genes. Transcript patterns are not direct promoter-binding evidence. Advertised object MD5 matched.; Original supplementary PDF from official PMC Cloud Service; timestamp basis: HTTP retrieval completion |
| source-6 | source:pmc:gonzalez2019-hormogonium-st001-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/mSphere.00231-19-st001.pdf | supports | All three TableS1 pages rendered and visually inspected, and extracted text read. Study strains, locus tags, plasmids and primer identities checked. The main/supplement sigF deletion-plasmid name discrepancy is retained; exact construct identity was not resolved. Advertised object MD5 matched.; Original supplementary PDF from official PMC Cloud Service; timestamp basis: HTTP retrieval completion |
| source-7 | source:pmc-cloud:PMC6495340-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/PMC6495340.1.json | context_only | DOI, PMCID, title, CC-BY license, non-retracted flag and advertised object paths/digests verified. Metadata is acquisition provenance, not independent scientific support.; Original official PMC Cloud metadata JSON; timestamp basis: HTTP retrieval completion |
| source-8 | source:uniprot:hormogonium-sigma-loci-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3ANpun_F0996+OR+gene_exact%3ANpun_R1337+OR+gene_exact%3ANpun_F4811%29&amp;format=json&amp;size=100 | context_only | All three exact locus matches, active primary accessions, native taxonomy/culture aliases, versions, proteome membership, sequence lengths and source references inspected. Release2026_04 reports exactly three results. Automated family names and genome-source citations do not establish the causal phenotype.; Original native UniProt search API JSON; timestamp basis: HTTP retrieval completion |

## Limits And Additional Notes

- Author self-review of one representative mechanism; no independent scientific sign-off or corpus-completion claim.
- Direct promoter recognition, posttranscriptional activation, upstream signals and downstream division effectors are unresolved by these experiments. Genetic expression dependence can be indirect.
- Complementation measures motility rather than quantified morphology rescue; mutant baseline effects and a sigF deletion-plasmid naming discrepancy remain explicit.
- The movie, raw expression/motif spreadsheets and unlisted figure images were not independently analyzed. No new measurements or statistical tests were performed.
- All eight originals have verified hashes and durable library imports. All eight captured publication receipts are pending; no verified shared copy is claimed.
- The unchanged definition, hierarchy, record-level evidence and first scope discussion were preserved rather than re-adjudicated. The trait remains PROPOSED.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T194242Z-hormogonium-sigma-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Sigma-factor control of hormogonium morphology and locomotion
started_at: '2026-12-10T19:07:32Z'
finished_at: '2026-12-10T19:42:42Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author performed this review; no independent or human scientific
    sign-off is implied.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A representative N. punctiforme mechanism separates SigJ/SigC-dependent morphological
  differentiation, SigF-dependent locomotion and transcript dependence without claiming
  direct promoter recognition.
source:
  git_revision: 90b81ec320de99a78b2366be0306c3bf1b5de1d8
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/hormogonium_formation.yaml
    sha256: 45f1b94daa01988842e774c5b660e0ea46a695de873d3b00765e69a8e9838892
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
  - path: history/records/hormogonium_formation/2026-12-10T192430Z-codex-9c0029.yaml
    sha256: 9dc20bcf27c199251ec7d922a3953280ec6146152366aba1a04644df380b54c7
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/traits/morphology/hormogonium_formation.html
    sha256: 2f7d2db46ae2cdd24887085765a81467631c04e16934e628f06a2ac788ceb79c
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c5dc54096da948974dda7f9459b468953b5a31757c48ca1454d1125d94789180
    role: context
  - path: research/hormogonium-causal-curation-2026-12-10.md
    sha256: 25ad595a14c20ce41929fefc00376ffaf0486b5ef84363409526dd62baa44d5f
    role: context
  - path: research/hormogonium-causal-sources-2026-12-10.json
    sha256: 05b17fab91e81a6997ae1ec5e0eaa523240b45a8e89071daf2310a62d6c71945
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000651
  path: data/traits/morphology/hormogonium_formation.yaml
  label: hormogonium formation
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/hormogonium_formation.yaml
    role: authoritative trait record
scope:
  description: All six nodes and seven edges of hormogonium_sigma_development, the
    three exact protein references, induced wild-type canonical exemplar and updated
    mechanism discussion.
  selection: This microbiology record lacked a causal graph and deferred its strain/protein
    anchors pending primary panels and supplements.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000651
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other traits and unchanged hormogonium definition, hierarchy, record-level
      evidence and scope discussion
    reason: Outside this graph-focused assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just audit-uniprot --merge-existing --accession B2IYG2,B2IV51,B2IZ53
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics do not certify scientific
    coverage.
  target_ids:
  - traitmech:000651
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the same committed source revision inspected for this
    review.
  target_ids:
  - traitmech:000651
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review input verification
  status: passed
  required: true
  summary: All inspected inputs match the committed blobs at the full-QC revision.
    Separate akinete acquisition is private research, without trait mutation.
  target_ids:
  - traitmech:000651
  command: uv run python .temp/causal-20261210/inspect_hormogonium_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: Ten new excerpts match the main original or inspected strain-table PDF.
    Isolated graph, predicate, snippet, protein-coverage and grounding checks passed
    before guarded application; the final record equals that checked preview.
  target_ids:
  - traitmech:000651
  command: uv run python .temp/causal-20261210/check_hormogonium_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: writer-audit
  name: writer-audit
  status: passed
  required: true
  summary: Maintained heuristic writer audit passed; legacy diagnostics are not a
    guarantee that every corpus writer satisfies policy.
  target_ids:
  - traitmech:000651
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: pinned-discussions
  name: pinned-discussions
  status: passed
  required: true
  summary: Discussions were regenerated using the shared-tool revision pinned by scripts/.vendored_canon_ref.
    The generated shell matches the previous shell; only the target discussion payload
    changes.
  target_ids:
  - traitmech:000651
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/msphere.00231-19
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6495340/
  accessed_at: '2026-12-10T19:09:23Z'
  support: supports
  summary: 'All main scientific text, Methods and main figure/supplement captions
    read. Genetic perturbations, morphology and transcript dependence assessed; movie
    and raw expression/motif datasets not independently inspected.; Original PMC article
    HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: b6190d75b21c5acd72f467453ee799f5b93b113af7117f9e864b8e4d7eccb67d
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:gonzalez2019-hormogonium-fig1-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/89bc/6495340/6bf8dc4e738f/mSphere.00231-19-f0001.jpg
  accessed_at: '2026-12-10T19:15:39Z'
  support: supports
  summary: 'Figure1 phenotypic deletion/complementation, morphology and protein/HPS
    panels inspected. Main caption and Methods read; no independent raw-data quantitation.
    Original CDN bytes independently match the official cloud-object MD5.; Original
    PMC figure JPEG; timestamp basis: Original successful CDN download file-write
    timestamp; later independently matched official cloud-object MD5'
  snapshot_sha256: 82d88dc3a0f478a36183bf566c82e1546cc8b7a2365507959ae5adeb4eadaefd
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:gonzalez2019-hormogonium-fig3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/89bc/6495340/9b1bd4fc15a8/mSphere.00231-19-f0003.jpg
  accessed_at: '2026-12-10T19:15:40Z'
  support: supports
  summary: 'Figure3 sigma-factor and regulon transcript heat maps inspected. Main
    caption and Methods read; no independent raw-data quantitation. Original CDN bytes
    independently match the official cloud-object MD5.; Original PMC figure JPEG;
    timestamp basis: Original successful CDN download file-write timestamp; later
    independently matched official cloud-object MD5'
  snapshot_sha256: 7d9c3ce989541521f8a2013c22c4a744d447ce568128f69ed9cc41530cbd2c9a
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:gonzalez2019-hormogonium-sf001-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/mSphere.00231-19-sf001.pdf
  accessed_at: '2026-12-10T19:17:46Z'
  support: supports
  summary: 'FigureS1 single page rendered and visually inspected with the main caption:
    cell length, attached-heterocyst proportions and rare elongated sigC cells. Three
    biological replicates, SD and between-strain tests; no raw-data quantitation.
    Advertised object MD5 matched.; Original supplementary PDF from official PMC Cloud
    Service; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: ab6fc9c08a60f9b0895f3590d60d3fbe4de9108e3dca87bc303bfa97a5180a41
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:gonzalez2019-hormogonium-sf003-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/mSphere.00231-19-sf003.pdf
  accessed_at: '2026-12-10T19:17:47Z'
  support: supports
  summary: 'FigureS3 single page rendered and visually inspected with the main caption:
    RNA-seq and RT-qPCR time courses compared for the sigma factors and selected genes.
    Transcript patterns are not direct promoter-binding evidence. Advertised object
    MD5 matched.; Original supplementary PDF from official PMC Cloud Service; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: daacb28d23ca72aa43c25b0b7edb58f8939fa5b73400da945a47cb4011ab963a
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:gonzalez2019-hormogonium-st001-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/mSphere.00231-19-st001.pdf
  accessed_at: '2026-12-10T19:17:48Z'
  support: supports
  summary: 'All three TableS1 pages rendered and visually inspected, and extracted
    text read. Study strains, locus tags, plasmids and primer identities checked.
    The main/supplement sigF deletion-plasmid name discrepancy is retained; exact
    construct identity was not resolved. Advertised object MD5 matched.; Original
    supplementary PDF from official PMC Cloud Service; timestamp basis: HTTP retrieval
    completion'
  snapshot_sha256: a42d2177699297b70ba0f533bdace14afacb15c065f585479cfed0aeedea31b9
- evidence_id: source-7
  kind: database
  reference: source:pmc-cloud:PMC6495340-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6495340.1/PMC6495340.1.json
  accessed_at: '2026-12-10T19:17:07Z'
  support: context_only
  summary: 'DOI, PMCID, title, CC-BY license, non-retracted flag and advertised object
    paths/digests verified. Metadata is acquisition provenance, not independent scientific
    support.; Original official PMC Cloud metadata JSON; timestamp basis: HTTP retrieval
    completion'
  snapshot_sha256: 931a08aa851bb471ad077a2b587d3cd88d24402cf6f1a1e21bd7f063f5870989
- evidence_id: source-8
  kind: database
  reference: source:uniprot:hormogonium-sigma-loci-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3ANpun_F0996+OR+gene_exact%3ANpun_R1337+OR+gene_exact%3ANpun_F4811%29&format=json&size=100
  accessed_at: '2026-12-10T19:18:55Z'
  support: context_only
  summary: 'All three exact locus matches, active primary accessions, native taxonomy/culture
    aliases, versions, proteome membership, sequence lengths and source references
    inspected. Release2026_04 reports exactly three results. Automated family names
    and genome-source citations do not establish the causal phenotype.; Original native
    UniProt search API JSON; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: d399d281813016a306d11e9ba4917fb0b3c6515a7abb73bd5cdc184dd446f152
assessments:
- assessment_id: expression
  area: graph
  topic: 'Edges0–2: transcript dependence'
  outcome: supported
  summary: SigJ deletion prevents normal sigC and sigF induction; SigC deletion prevents
    the sigJ transcript rise. Many SigJ-dependent genes and sigF still respond in
    the sigC mutant, so the feedback edge concerns transcription rather than all SigJ
    activity. Five-time-point RNA-seq and RT-qPCR support dependence in the altered
    developmental state. The entity-level biolink:regulates relation permits indirect
    regulation. Motif occurrence, coexpression and protein-family annotation are not
    evidence of direct promoter binding or protein contact. Proposed posttranscriptional
    activation remains unresolved.
  target_ids:
  - traitmech:000651
  evidence_ids:
  - source-1
  - source-3
  - source-5
- assessment_id: morphology
  area: graph
  topic: 'Edges3–4/6: morphological differentiation'
  outcome: supported
  summary: Figure1B and FigureS1 show that deleting SigJ or SigC changes the normal
    cell-length and attached-heterocyst response after sucralose removal in nitrogen-free
    AA/4. SigJ cells still show some division; SigC has a pre-induction size phenotype
    and rare elongated cells. These limits preclude an exclusively stage-specific
    or absolute no-division claim. Three biological replicates with SD and between-strain
    tests are reported. The process-to-trait edge interprets the differentiated filament
    morphology; it does not require motility, gas vesicles, permanent heterocyst absence
    or symbiosis in all lineages.
  target_ids:
  - traitmech:000651
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: motility
  area: graph
  topic: 'Edge5: separable SigF locomotion branch'
  outcome: supported
  summary: The sigF deletion differentiates morphologically but fails colony spreading.
    Trans-complementation restores movement below wild-type levels, supporting a genetic
    contribution. This assay does not separately quantify morphological rescue. The
    reported time-lapse movie was not independently inspected. Potential cotranscription
    of sigF with downstream hypothetical genes remains a limit; movement does not
    become a necessary edge into the morphology trait.
  target_ids:
  - traitmech:000651
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: protein-identity
  area: grounding
  topic: Exact protein references and generic regulator identities
  outcome: supported
  summary: TableS1A/B maps SigC to Npun_F0996/B2IV51, SigJ to Npun_R1337/B2IYG2, and
    SigF to Npun_F4811/B2IZ53. Native UniProt confirms unreviewed entries, versions97/1,96/1,90/1,
    lengths416/261/269, taxon63737 and proteomeUP000001191. Broad sigma-factor/domain
    annotations do not identify exact taxon-agnostic developmental regulators, so
    the nodes remain REVIEWED_LABEL_ONLY with explicit reasons; accessions are examples.
    Automated FliA/WhiG labels are not flagellar-motility evidence. References are
    not deletion alleles or independently sequenced experimental stocks.
  target_ids:
  - traitmech:000651
  evidence_ids:
  - source-1
  - source-6
  - source-8
- assessment_id: exemplar-and-construct
  area: scope
  topic: Induced wild-type exemplar and unresolved construct naming
  outcome: supported
  summary: TableS1A identifies wild-type ATCC29133 from ATCC, while morphology panels
    establish its induced hormogonium stage. Native culture aliases support PCC73102/taxon63737.
    UCD153 is a distinct reduced-motility derivative used for the initial transposon
    screen, not the targeted-deletion background. Main Methods name pKDDR413 for sigF
    deletion whereas TableS1A names pDDR422. The discrepancy is retained without guessing
    an exact plasmid identity; concordant locus and primer mappings support the protein
    reference. PROPOSED status and the ontology/hierarchy discussion remain unchanged.
  target_ids:
  - traitmech:000651
  evidence_ids:
  - source-1
  - source-6
  - source-2
  - source-4
  - source-8
- assessment_id: bounded-evidence
  area: scope
  topic: Primary inspection and open developmental branches
  outcome: supported
  summary: All main scientific text and captions, two main figure images, two supplementary
    figures and all three strain-table pages were inspected. Direct recognition, upstream
    signal reception, specific division effectors, posttranscriptional activation
    and lineage transfer remain open. Later HrmX, Cappable-seq, septal-junction and
    cell-shape studies are discovery leads only. The graph is a representative mechanism,
    not a complete developmental pathway. The rendered graph and search payload match
    the curated record.
  target_ids:
  - traitmech:000651
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
findings: []
actions: []
links:
- research/hormogonium-causal-curation-2026-12-10.md
- research/hormogonium-causal-sources-2026-12-10.json
- history/records/hormogonium_formation/2026-12-10T192430Z-codex-9c0029.yaml
limitations:
- Author self-review of one representative mechanism; no independent scientific sign-off
  or corpus-completion claim.
- Direct promoter recognition, posttranscriptional activation, upstream signals and
  downstream division effectors are unresolved by these experiments. Genetic expression
  dependence can be indirect.
- Complementation measures motility rather than quantified morphology rescue; mutant
  baseline effects and a sigF deletion-plasmid naming discrepancy remain explicit.
- The movie, raw expression/motif spreadsheets and unlisted figure images were not
  independently analyzed. No new measurements or statistical tests were performed.
- All eight originals have verified hashes and durable library imports. All eight
  captured publication receipts are pending; no verified shared copy is claimed.
- The unchanged definition, hierarchy, record-level evidence and first scope discussion
  were preserved rather than re-adjudicated. The trait remains PROPOSED.
tags:
- microbiology
- hormogonium
- sigma-factors
- causal-graphs
```
