# HglB contribution to akinete envelope-layer formation

- Review: 20261210T195716Z-akinete-envelope-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T19:27:01Z
- Finished UTC: 2026-12-10T19:57:16Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative ATCC29413 FD graph separates HglB genetic contribution, envelope-layer assembly, physical layers, culture induction and differentiation, retaining insertion polarity and uncharacterized chemistry as explicit limits.

## Scope And Provenance

All six nodes and five edges of akinete_envelope_glycolipid_formation, the exact Ava_2595 protein reference and updated mechanism discussion.

Selection: This microbiology record lacked a causal graph and deferred gene and envelope pathways pending primary evidence.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base beec44f536c5f85b302c45bc3dd5a04a08ffb329.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000185 | data/traits/morphology/akinete.yaml | maintained | akinete |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| audit-graphs | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| audit-graph-protein-taxa | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| audit-predicate-domains | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| audit-snippets | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| audit-uniprot | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| ground-nodes | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| ground-predicates | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| audit-proposals | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| check-biolink-coverage | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| gen-pages | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| gen-priority-dashboard | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| gen-discussions-data | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| validate-history | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| validate-products | passed | True | traitmech:000185 | Maintained command passed. Discussion generation used the shared-tool revision pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage. |
| Full repository QC | passed | True | traitmech:000185 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review input verification | passed | True | traitmech:000185 | All inspected inputs match committed blobs at the full-QC revision. Separate prosthecate acquisition remains private research without trait mutation. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000185 | Seven new excerpts match the original articles. Strict schema, graph, predicate, snippet, protein-coverage and grounding checks passed before guarded application; the final record equals that checked preview. |

## Scientific And Domain Assessments

### Edge0: HglB contributes to envelope-layer formation

graph: supported. Targets: traitmech:000185.

One PCR-segregated Ava_2595 insertion clone DR752 lacks the corresponding TLC band, outlined BODIPY envelope signal and two dark laminated TEM layers, while retaining the outer polysaccharide layer. This supports a bounded genetic contribution, not purified-enzyme chemistry. The C.K3 cassette contains a strong promoter and alters downstream hetN expression during heterocyst induction. No rescue is supplied in the inspected main text or complete supplement. HglB-specific differentiation timing and an indirect or polar contribution remain unresolved. The construct is not a clean unmarked deletion.

### Edges1–2: physical layer output and place within development

graph: supported. Targets: traitmech:000185.

The lipid-associated layer assembly process is distinct from its physical thin/thick laminated-layer output, and from the broader differentiation program. The biolink:part_of edge asserts process composition, not an initiating or timing signal. The 2022 developmental account provides context; its panels were not independently inspected. TLC mobility supports the authors' glycolipid assignment without new chemical structure elucidation, and TEM empty space is a dehydration artifact. Background BODIPY fluorescence is distinct from the defined envelope outline.

### Edges3–4: induction regimen and differentiated morphology

graph: supported. Targets: traitmech:000185.

The represented condition is the full low-light, nitrate-containing BG11 regimen with gentle shaking and the stated growth-phase transfer, not an isolated photoreceptor mechanism, universal threshold or nitrogen starvation. Figure3 documents enlargement and envelope-associated morphology over time. The differentiation-to-trait relation is an explicit interpretation of that observed morphology. DR752 eventually produces mature-looking cells and germinates under favorable conditions despite defective glycolipid layers; no universal germination requirement is added.

### Ava_2595 reference and generic HglB identity

grounding: supported. Targets: traitmech:000185.

Native UniProt returns Q3M9X6, unreviewed entry107/sequence1, 506 residues, taxon240292 and proteomeUP000002533, with Ava_2595 and EMBL ABA22210.1/CP000117. This is the ATCC29413/PCC7937 reference for the experimental FD lineage, not independent sequencing of the FD stock or the insertion allele. Automated thioester-reductase/EC/GO annotations and broad carrier/reductase domains do not establish HglB reaction chemistry or an exact whole-protein family grounding. The generic node remains REVIEWED_LABEL_ONLY and the accession is an example.

### Stress survival, communication and open mechanisms

scope: supported. Targets: traitmech:000185.

Figure5 spot assays support impaired tolerance of the mutant to selected freezing, desiccation, oxidative and lytic-enzyme treatments; the tested 4-degree cold treatment shows no corresponding difference. Chlorophyll-normalized spots are not new CFU counts or independent statistics. Water-efflux and mechanical-protection explanations remain proposals. The 2022 osmotic and calcein-transfer observations do not isolate envelope causality or equate immature attached cells with every mature dormant cell. AvaK expression alone is not regulatory proof. HepA, hopanoid and other developmental branches remain explicit research leads.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmicb.2021.645028; https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2021.645028/full | supports | All main scientific text, Methods and captions read. Genetic perturbation, envelope microscopy, TLC, differentiation and stress survival assessed; the insertion and neighboring-gene confound constrain causal interpretation.; Original publisher or PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-2 | doi:10.3390/life12030429; https://pmc.ncbi.nlm.nih.gov/articles/PMC8953462/ | supports | Main scientific text and captions read for developmental structural context. Panels, raw tomograms and supplementary archive were not independently inspected; osmotic stress and communication observations do not isolate envelope-layer causality.; Original publisher or PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-3 | source:frontiers:garg2021-akinete-fig3-webp; https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g003.webp | supports | All panels visually inspected with main caption and Methods; no independent measurement or raw-data quantification.; Original publisher figure WEBP; timestamp basis: HTTP retrieval completion |
| source-4 | source:frontiers:garg2021-akinete-fig4-webp; https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g004.webp | supports | All panels visually inspected with main caption and Methods; no independent measurement or raw-data quantification.; Original publisher figure WEBP; timestamp basis: HTTP retrieval completion |
| source-5 | source:frontiers:garg2021-akinete-fig5-webp; https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g005.webp | supports | All panels visually inspected with main caption and Methods; no independent measurement or raw-data quantification.; Original publisher figure WEBP; timestamp basis: HTTP retrieval completion |
| source-6 | source:pmc-cloud:PMC8064123-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC8064123.1/PMC8064123.1.json | context_only | Verified DOI, title, PMCID, CC-BY license, non-retracted flag and advertised supplementary object digest.; Original native provider JSON; timestamp basis: HTTP retrieval completion |
| source-7 | source:uniprot:akinete-hglb-locus-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AAva_2595&amp;format=json&amp;size=100 | context_only | One exact Ava_2595 result; all native taxonomy, sequence versions, proteome, references and annotations read. Domain and automated EC annotations do not establish HglB catalytic chemistry.; Original native provider JSON; timestamp basis: HTTP retrieval completion |
| source-8 | source:pmc:garg2021-akinete-supplement-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC8064123.1/Data_Sheet_1.pdf | supports | All three pages rendered and visually inspected; full extracted text read. TablesS1/S2 and FiguresS1/S2/S3 verify insertion construct, locus, PCR segregation and the hetN expression confound. No rescue experiment supplied in this supplement.; Original official PMC supplementary PDF; timestamp basis: HTTP retrieval completion |

## Limits And Additional Notes

- Author self-review of a representative submechanism; no independent scientific sign-off or corpus-completion claim.
- One uncomplemented cassette-insertion clone, neighboring-gene expression effects and unmatched differentiation kinetics limit HglB-specific causal attribution.
- Catalytic chemistry, synthesis versus export/deposition, upstream induction signaling and additional developmental branches remain unresolved.
- Main texts and captions, 2021 Figures3–5 and all three supplement pages were inspected. The 2022 image panels, supplementary archive and raw tomograms were not independently inspected; no new measurements or statistical analysis was performed.
- All eight originals have verified hashes and durable imports. The captured Figure4 receipt is shared; seven other captured publication receipts remain pending.
- Definition, hierarchy, canonical example, original record evidence and first ontology discussion were preserved rather than re-adjudicated. The trait remains PROPOSED.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T195716Z-akinete-envelope-causal-graph
kind: record
repository: culturebotai/TraitMech
title: HglB contribution to akinete envelope-layer formation
started_at: '2026-12-10T19:27:01Z'
finished_at: '2026-12-10T19:57:16Z'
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
summary: A representative ATCC29413 FD graph separates HglB genetic contribution,
  envelope-layer assembly, physical layers, culture induction and differentiation,
  retaining insertion polarity and uncharacterized chemistry as explicit limits.
source:
  git_revision: beec44f536c5f85b302c45bc3dd5a04a08ffb329
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/akinete.yaml
    sha256: 0c07548572094fc2da65ac9edbe7995347d498b582cf2711e6d6a312d4b540f5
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
  - path: history/records/akinete/2026-12-10T194344Z-codex-8e9eef.yaml
    sha256: 59c3a1989c843bc41585f856546d76bf0853d99026dca0bfe0ce838500679d85
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/traits/morphology/akinete.html
    sha256: bf8686887c8515b7ab7ae685024f5b144dcbcb895a95776777b2f5344882c1a1
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: e817b4d0b38ecb21437ec881253874b268de8e0c5bf6cbb10350d818b58d5fcf
    role: context
  - path: research/akinete-causal-curation-2026-12-10.md
    sha256: 499c0499635a2a9516bd5b446ccba1787731110f226c9c8e4be8b918b3d8d5fc
    role: context
  - path: research/akinete-causal-sources-2026-12-10.json
    sha256: 744a517f4e8850cb319316b3c59ce8800b7dc6fe1581e62124af7efca532843f
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000185
  path: data/traits/morphology/akinete.yaml
  label: akinete
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/akinete.yaml
    role: authoritative trait record
scope:
  description: All six nodes and five edges of akinete_envelope_glycolipid_formation,
    the exact Ava_2595 protein reference and updated mechanism discussion.
  selection: This microbiology record lacked a causal graph and deferred gene and
    envelope pathways pending primary evidence.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000185
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other traits and unchanged akinete definition, hierarchy, canonical example,
      original record evidence and ontology discussion
    reason: Outside this graph-focused assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just audit-uniprot --merge-existing --accession Q3M9X6
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Discussion generation used the shared-tool revision
    pinned by scripts/.vendored_canon_ref. Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000185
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
  - traitmech:000185
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review input verification
  status: passed
  required: true
  summary: All inspected inputs match committed blobs at the full-QC revision. Separate
    prosthecate acquisition remains private research without trait mutation.
  target_ids:
  - traitmech:000185
  command: uv run python .temp/causal-20261210/inspect_akinete_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: Seven new excerpts match the original articles. Strict schema, graph, predicate,
    snippet, protein-coverage and grounding checks passed before guarded application;
    the final record equals that checked preview.
  target_ids:
  - traitmech:000185
  command: uv run python .temp/causal-20261210/check_akinete_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.645028
  locator: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2021.645028/full
  accessed_at: '2026-12-10T19:32:55Z'
  support: supports
  summary: 'All main scientific text, Methods and captions read. Genetic perturbation,
    envelope microscopy, TLC, differentiation and stress survival assessed; the insertion
    and neighboring-gene confound constrain causal interpretation.; Original publisher
    or PMC article HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: c74639c32e756846443d524c9b35e2fc0c5af507d629e6b3a4fd7e034a8c0d01
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3390/life12030429
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8953462/
  accessed_at: '2026-12-10T19:32:55Z'
  support: supports
  summary: 'Main scientific text and captions read for developmental structural context.
    Panels, raw tomograms and supplementary archive were not independently inspected;
    osmotic stress and communication observations do not isolate envelope-layer causality.;
    Original publisher or PMC article HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 336350707c64606a3ba5bb296f88dcdace75a66036b84727c5fddee0c0798298
- evidence_id: source-3
  kind: primary_source
  reference: source:frontiers:garg2021-akinete-fig3-webp
  locator: https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g003.webp
  accessed_at: '2026-12-10T19:37:24Z'
  support: supports
  summary: 'All panels visually inspected with main caption and Methods; no independent
    measurement or raw-data quantification.; Original publisher figure WEBP; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: 6a2c43efa580a0392861431020726e62279d1b8a98cbac5316f49bf0038011cf
- evidence_id: source-4
  kind: primary_source
  reference: source:frontiers:garg2021-akinete-fig4-webp
  locator: https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g004.webp
  accessed_at: '2026-12-10T19:37:26Z'
  support: supports
  summary: 'All panels visually inspected with main caption and Methods; no independent
    measurement or raw-data quantification.; Original publisher figure WEBP; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: 5677b3c38b06a20e78d8f138298432fb860034bbfad44bde9c19b73e37173223
- evidence_id: source-5
  kind: primary_source
  reference: source:frontiers:garg2021-akinete-fig5-webp
  locator: https://www.frontiersin.org/files/Articles/645028/xml-images/fmicb-12-645028-g005.webp
  accessed_at: '2026-12-10T19:37:27Z'
  support: supports
  summary: 'All panels visually inspected with main caption and Methods; no independent
    measurement or raw-data quantification.; Original publisher figure WEBP; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: 5947685b4d5699d79765dffbf041556053c4cbb3e3600ef7b52f16815565039f
- evidence_id: source-6
  kind: database
  reference: source:pmc-cloud:PMC8064123-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8064123.1/PMC8064123.1.json
  accessed_at: '2026-12-10T19:37:28Z'
  support: context_only
  summary: 'Verified DOI, title, PMCID, CC-BY license, non-retracted flag and advertised
    supplementary object digest.; Original native provider JSON; timestamp basis:
    HTTP retrieval completion'
  snapshot_sha256: 010b555f66c4236876eff7ae805a46d063e2f8c9451d2989fa3dc6b490b745f5
- evidence_id: source-7
  kind: database
  reference: source:uniprot:akinete-hglb-locus-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AAva_2595&format=json&size=100
  accessed_at: '2026-12-10T19:37:29Z'
  support: context_only
  summary: 'One exact Ava_2595 result; all native taxonomy, sequence versions, proteome,
    references and annotations read. Domain and automated EC annotations do not establish
    HglB catalytic chemistry.; Original native provider JSON; timestamp basis: HTTP
    retrieval completion'
  snapshot_sha256: 71de24b8dd04c114bf0a00d0b9eba349555ee94410670c6ecd58e695d6d851e1
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:garg2021-akinete-supplement-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8064123.1/Data_Sheet_1.pdf
  accessed_at: '2026-12-10T19:38:37Z'
  support: supports
  summary: 'All three pages rendered and visually inspected; full extracted text read.
    TablesS1/S2 and FiguresS1/S2/S3 verify insertion construct, locus, PCR segregation
    and the hetN expression confound. No rescue experiment supplied in this supplement.;
    Original official PMC supplementary PDF; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 05eb2e1bafbb847d033945425a8dc1bc56353e3713eb4bcf82cc93d3e98b5e14
assessments:
- assessment_id: genetic-contribution
  area: graph
  topic: 'Edge0: HglB contributes to envelope-layer formation'
  outcome: supported
  summary: One PCR-segregated Ava_2595 insertion clone DR752 lacks the corresponding
    TLC band, outlined BODIPY envelope signal and two dark laminated TEM layers, while
    retaining the outer polysaccharide layer. This supports a bounded genetic contribution,
    not purified-enzyme chemistry. The C.K3 cassette contains a strong promoter and
    alters downstream hetN expression during heterocyst induction. No rescue is supplied
    in the inspected main text or complete supplement. HglB-specific differentiation
    timing and an indirect or polar contribution remain unresolved. The construct
    is not a clean unmarked deletion.
  target_ids:
  - traitmech:000185
  evidence_ids:
  - source-1
  - source-4
  - source-8
- assessment_id: layer-output-and-composition
  area: graph
  topic: 'Edges1–2: physical layer output and place within development'
  outcome: supported
  summary: The lipid-associated layer assembly process is distinct from its physical
    thin/thick laminated-layer output, and from the broader differentiation program.
    The biolink:part_of edge asserts process composition, not an initiating or timing
    signal. The 2022 developmental account provides context; its panels were not independently
    inspected. TLC mobility supports the authors' glycolipid assignment without new
    chemical structure elucidation, and TEM empty space is a dehydration artifact.
    Background BODIPY fluorescence is distinct from the defined envelope outline.
  target_ids:
  - traitmech:000185
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: culture-and-trait
  area: graph
  topic: 'Edges3–4: induction regimen and differentiated morphology'
  outcome: supported
  summary: The represented condition is the full low-light, nitrate-containing BG11
    regimen with gentle shaking and the stated growth-phase transfer, not an isolated
    photoreceptor mechanism, universal threshold or nitrogen starvation. Figure3 documents
    enlargement and envelope-associated morphology over time. The differentiation-to-trait
    relation is an explicit interpretation of that observed morphology. DR752 eventually
    produces mature-looking cells and germinates under favorable conditions despite
    defective glycolipid layers; no universal germination requirement is added.
  target_ids:
  - traitmech:000185
  evidence_ids:
  - source-1
  - source-3
  - source-8
- assessment_id: native-protein
  area: grounding
  topic: Ava_2595 reference and generic HglB identity
  outcome: supported
  summary: Native UniProt returns Q3M9X6, unreviewed entry107/sequence1, 506 residues,
    taxon240292 and proteomeUP000002533, with Ava_2595 and EMBL ABA22210.1/CP000117.
    This is the ATCC29413/PCC7937 reference for the experimental FD lineage, not independent
    sequencing of the FD stock or the insertion allele. Automated thioester-reductase/EC/GO
    annotations and broad carrier/reductase domains do not establish HglB reaction
    chemistry or an exact whole-protein family grounding. The generic node remains
    REVIEWED_LABEL_ONLY and the accession is an example.
  target_ids:
  - traitmech:000185
  evidence_ids:
  - source-1
  - source-8
  - source-7
- assessment_id: phenotype-boundaries
  area: scope
  topic: Stress survival, communication and open mechanisms
  outcome: supported
  summary: Figure5 spot assays support impaired tolerance of the mutant to selected
    freezing, desiccation, oxidative and lytic-enzyme treatments; the tested 4-degree
    cold treatment shows no corresponding difference. Chlorophyll-normalized spots
    are not new CFU counts or independent statistics. Water-efflux and mechanical-protection
    explanations remain proposals. The 2022 osmotic and calcein-transfer observations
    do not isolate envelope causality or equate immature attached cells with every
    mature dormant cell. AvaK expression alone is not regulatory proof. HepA, hopanoid
    and other developmental branches remain explicit research leads.
  target_ids:
  - traitmech:000185
  evidence_ids:
  - source-1
  - source-2
  - source-5
  - source-8
findings: []
actions: []
links:
- research/akinete-causal-curation-2026-12-10.md
- research/akinete-causal-sources-2026-12-10.json
- history/records/akinete/2026-12-10T194344Z-codex-8e9eef.yaml
limitations:
- Author self-review of a representative submechanism; no independent scientific sign-off
  or corpus-completion claim.
- One uncomplemented cassette-insertion clone, neighboring-gene expression effects
  and unmatched differentiation kinetics limit HglB-specific causal attribution.
- Catalytic chemistry, synthesis versus export/deposition, upstream induction signaling
  and additional developmental branches remain unresolved.
- Main texts and captions, 2021 Figures3–5 and all three supplement pages were inspected.
  The 2022 image panels, supplementary archive and raw tomograms were not independently
  inspected; no new measurements or statistical analysis was performed.
- All eight originals have verified hashes and durable imports. The captured Figure4
  receipt is shared; seven other captured publication receipts remain pending.
- Definition, hierarchy, canonical example, original record evidence and first ontology
  discussion were preserved rather than re-adjudicated. The trait remains PROPOSED.
tags:
- microbiology
- akinete
- envelope
- causal-graphs
```
