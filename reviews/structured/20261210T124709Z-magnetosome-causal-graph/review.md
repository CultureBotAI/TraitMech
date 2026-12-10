# Representative MSR-1 magnetosome biogenesis review

- Review: 20261210T124709Z-magnetosome-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T11:42:25Z
- Finished UTC: 2026-12-10T12:47:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative MamB graph separates membrane assembly from magnetite production and links their combined development to the organelle trait. It preserves limits on transport inference, gene-set sufficiency, experimental derivatives, chain organization and mineral diversity.

## Scope And Provenance

All six nodes and seven edges of the replacement graph, its native MamB example and new discussion. Existing record definition, mapping status, evidence and canonical example remain unchanged context.

Selection: Live inspection identified a broad partly review-led graph. Primary membrane, mineral and chain experiments were assessed to support a narrower molecular contribution graph and explicit extension boundaries.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 66090dc6636818a04feeb0012ca6ca0b3553e6f2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000071 | data/traits/morphology/magnetosome.yaml | maintained | magnetosome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000071 | Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome batch; corpus checks do not confer scientific review on other records. |
| Source and graph canary | passed | True | traitmech:000071 | Eight graph/protein excerpts match preserved primary text. Isolated graph, predicate and protein/taxon audits pass. The unchanged evidence[1] nrmicro842 missing-snippet warning is explicitly compared with the original record; it is not a new graph claim. The first assertion failed because it used incorrect audit field names; its receipt is retained. |
| Full repository QC | passed | True | traitmech:000071 | Full QC passed on the committed source and regenerated products for the coherent two-record batch. |

## Scientific And Domain Assessments

### Membrane assembly is separable from mineral production

graph: supported. Targets: traitmech:000071.

The MamB-to-membrane edge and membrane-to-aggregate contribution use deletion, D50A, marker localization and CET. DeltaA34 D50A retains empty wild-type-sized compartments; the deletion retains rare putative dense structures rather than normal chains. Raschdorf S1 reports isolated structures in 5 of 18 mamB-deletion cells, with 13 lacking visible vesicles. Empty compartments alone do not confer the mineral-containing trait. DMM maturation and membrane scission remain unproven.

### Genetic mineral phenotype versus inferred iron transport

evidence: supported. Targets: traitmech:000071.

The MamB-to-biomineralization edge and mineral-to-aggregate contribution use D50A loss of detectable magnetite and wild-type complementation. Native-operon substitution was obtained in DeltaA34 after wild-type replacement failed; this is distinct from mini-Tn5 complementation. Protein presence does not establish equal folding. Transport deficiency is inferred from homologous CDF chemistry, not directly measured full-length MamB iron flux. QH-2 isolated-domain experiments do not become a native MSR-1 transport reaction.

### Aggregate assembly, crystal output and containment

graph: supported. Targets: traitmech:000071.

The assembly-to-trait, mineralization-to-crystal and crystal-containment edges use original Figure 6 induction and CET. The aggregate process names combined development without inventing an extra molecular reaction or MamB-only sufficiency. Repressed controls, retained native machinery, liquid induction and separate CET/agar-pad assays bound causality. Early particle detection and later bulk Cmag are different measurements. Temporal sampling and missing-wedge effects prevent a universal claim about every intermediate or permanent membrane separation.

### Representative branch replaces unqualified contextual breadth

scope: supported. Targets: traitmech:000071.

The graph does not retain an unqualified minimal-operon sufficiency edge. Raschdorf seven-gene membrane restoration occurs with other MAI genes retained, yields irregular compartments and fails to restore normal magnetic mineralization. Greigite and habitat-dependent mineral selection require separate primary taxon-specific assessment. Narrowing the represented branch does not declare every former review-led claim false. Existing definition, status, record evidence and canonical example remain context outside this graph-focused reassessment.

### Chain organization versus existence of the organelle

scope: supported. Targets: traitmech:000071.

Awal main text, Figures 2–4 and selected supplements support bounded chain-organization and complementation context. Native versus heterologous Tn5 expression, synthesized ancestral proteins and purified Mad28 experiments remain distinct. Weak two-hybrid/co-purification is not direct native binding, some comparisons are nonsignificant, and residual chains preclude absolute absence statements. Cmag is not controlled-field swimming. Chain organization is assessed in the companion magnetotaxis record instead of being made necessary for every magnetosome.

### Native protein identity with experimental derivative limits

grounding: supported. Targets: traitmech:000071.

Individual UniProt V6F510 verifies reviewed MamB, 297aa, taxon431944/proteomeUP000018922, entry59/sequence1. It is a native reference, not an asserted exact R3/S1, DeltaA34, substituted/tagged construct or QH-2 domain sequence. Taxon-agnostic identity remains reviewed label-only because a broad CDF domain does not exactly denote the whole named protein. The existing MSR-1 canonical anchor is preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/mmi.13899; https://epub.uni-bayreuth.de/id/eprint/4319/1/MamB-QH-2%20MS%20molMicro_EPub.pdf | supports | Original author-repository accepted manuscript; DOI/title and Wiley noncommercial self-archive notice verified. Main biological Results/Discussion/Methods and Figures1/3–7 inspected; remaining biophysical Methods and supplements not yet fully inspected.; Original author-repository accepted-manuscript PDF |
| source-2 | source:europepmc:PMC4902198-fulltext-xml; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4902198/fullTextXML | supports | Original JATS main Results, Discussion and Methods inspected. Membrane assembly, synthetic-gene background, induction kinetics and sampling limitations assessed; figures and selected supplements separately retained.; Original Europe PMC JATS XML |
| source-3 | source:pmc:awal2023-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/777a/10653835/1e2b5bf4bbea/mbio.01649-23.f002.jpg | context_only | Original Figure 2 visually inspected with relevant Results and Methods; native/heterologous protein and construct scopes distinguished.; Original source figure JPEG |
| source-4 | source:pmc:awal2023-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/777a/10653835/7f549af4149f/mbio.01649-23.f003.jpg | context_only | Original Figure 3 visually inspected with relevant Results and Methods; native/heterologous protein and construct scopes distinguished.; Original source figure JPEG |
| source-5 | source:pmc:awal2023-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/777a/10653835/724543ee6fc9/mbio.01649-23.f004.jpg | context_only | Original Figure 4 visually inspected with relevant Results and Methods; native/heterologous protein and construct scopes distinguished.; Original source figure JPEG |
| source-6 | source:pmc:awal2023-supplement-s3-tiff; https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0003.tif | context_only | Original selected supplement with advertised MD5 verified. Visually inspected through lossless PNG reading copy; original retained.; Original supplementary TIFF |
| source-7 | source:pmc:awal2023-supplement-s4-tiff; https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0004.tif | context_only | Original selected supplement with advertised MD5 verified. Visually inspected through lossless PNG reading copy; original retained.; Original supplementary TIFF |
| source-8 | source:pmc:awal2023-supplement-s7-tiff; https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0007.tif | context_only | Original selected supplement with advertised MD5 verified. Visually inspected through lossless PNG reading copy; original retained.; Original supplementary TIFF |
| source-9 | source:pmc:awal2023-tables-s1-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0008.docx | context_only | Original selected supplement with advertised MD5 verified. Selected native MamK accession and MSR-1 strain rows inspected; remaining table rows not fully inspected.; Original supplementary DOCX |
| source-10 | source:pmc-cloud:PMC10653835-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/PMC10653835.1.json | context_only | Official DOI, title, license and advertised object digests checked for selected supplements.; Original source API or metadata JSON |
| source-11 | source:pmc:raschdorf2016-g002-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g002.jpg | supports | Original Figure 2 visually inspected alongside main Results and Methods.; Original source figure JPEG |
| source-12 | source:pmc:raschdorf2016-g003-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g003.jpg | supports | Original Figure 3 visually inspected alongside main Results and Methods.; Original source figure JPEG |
| source-13 | source:pmc:raschdorf2016-g005-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g005.jpg | supports | Original Figure 5 visually inspected alongside main Results and Methods.; Original source figure JPEG |
| source-14 | source:pmc:raschdorf2016-g006-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g006.jpg | supports | Original Figure 6 visually inspected alongside main Results and Methods.; Original source figure JPEG |
| source-15 | source:pmc:raschdorf2016-s003-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.s003.docx | supports | Supplemental construction, induction and periplasmic-diffusion methods read in full; engineered constructs distinguished from native proteins.; Original supplementary DOCX |
| source-16 | source:pmc:raschdorf2016-s025-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.s025.docx | supports | Complete cryo-electron tomography phenotype table inspected: 18 mamB-deletion cells, 5 with isolated putative dense membrane structures and 13 without vesicles.; Original supplementary DOCX |
| source-17 | source:pmc:raschdorf2016-s026-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.s026.docx | supports | Selected MSR-1 R3/S1, deletion, induction and fusion strain rows inspected; remaining plasmid rows not fully reviewed.; Original supplementary DOCX |
| source-18 | source:pmc-cloud:PMC4902198-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/PMC4902198.1.json | context_only | Official article identity, license and MD5 digests checked for seven selected original objects.; Original source API or metadata JSON |
| source-19 | source:uniprot:V6F510-json; https://rest.uniprot.org/uniprotkb/V6F510.json | context_only | Reviewed native MSR-1 MamB reference; taxon431944, proteomeUP000018922, 297aa, entry59/sequence1. Exact R3/S1, DeltaA34 and engineered allele identity is not established.; Original source API or metadata JSON |
| source-20 | source:uniprot:magnetosome-mamb-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Native MamB accession discovery in taxon431944; individual API response supplies exact identity verification. Request also used size=100; the public query and format are retained in structured provenance.; Original source API or metadata JSON |
| source-21 | doi:10.1128/mbio.01649-23; https://pmc.ncbi.nlm.nih.gov/articles/PMC10653835/ | context_only | Original main Results, Discussion and Methods inspected as context for the former MamK branch. Native and heterologous complementation, synthetic ancestry and purified Mad28 experiments remain distinct; no claim that chains are required for every magnetosome.; Original PMC article HTML |

## Limits And Additional Notes

- Curator self-review only; no independent review, human sign-off or corpus-wide scientific completion is implied.
- Representative MSR-1 magnetite biogenesis, not universal magnetosome formation, greigite synthesis or a sufficient minimal gene set. Neither represented contribution alone supplies a complete organelle.
- Direct MamB iron flux, native recruitment hierarchy, exact DMM maturation, complete membrane-scission mechanism and every intermediate remain unresolved.
- Uebe biological Results/Discussion/Methods and selected original figures were inspected. Remaining detailed biophysical Methods, Figure 2 and original supplementary payloads were not fully inspected; no edge depends on those detailed mechanisms.
- Raschdorf selected original figures and supplements were inspected. Awal selected supplements and strain/accession rows were inspected; not every supplementary row or experiment was reanalyzed.
- Experimental variants and backgrounds are not asserted identical to the native reference. Particle and vesicle counts are not independent biological replicate counts; imaging and spacing selection biases remain.
- Existing record-level nrmicro842 evidence lacks a snippet and remains unchanged context. The graph-focused pass does not certify all prior record-level citations or its canonical-example citation.
- Original rights and actual library receipts are retained; pending publication is not called shared. No paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T124709Z-magnetosome-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative MSR-1 magnetosome biogenesis review
started_at: '2026-12-10T11:42:25Z'
finished_at: '2026-12-10T12:47:09Z'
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
summary: The representative MamB graph separates membrane assembly from magnetite
  production and links their combined development to the organelle trait. It preserves
  limits on transport inference, gene-set sufficiency, experimental derivatives, chain
  organization and mineral diversity.
source:
  git_revision: 66090dc6636818a04feeb0012ca6ca0b3553e6f2
  state: git_commit
  inputs:
  - path: data/traits/morphology/magnetosome.yaml
    sha256: 9df5d57e0165004ff9b254d155512ad1265cca9fb82ebf297c0d096a7394535f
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
  - path: history/records/magnetosome/2026-12-10T122806Z-codex-a2a080.yaml
    sha256: 019ed7f105f2d88409aaf823d00c7b9e073bacc848113dce1c2d3c05dbd6cb1d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/magnetosome-causal-curation-2026-12-10.md
    sha256: a4a0c681f9c6665e97edb39975187f605417210c1b1017337bd8ae1036f48a57
    role: context
  - path: research/magnetosome-causal-sources-2026-12-10.json
    sha256: 1789ee93f4441b00591976cbb8b4b469ff29a00f08bb8b0e11f66b739951d81a
    role: context
  - path: research/traits/morphology/magnetosome-deep-research-falcon.md
    sha256: 27977d4a0e8b0b7182f1e29e4dd3537da17eae7481963fd022ccded14476af9e
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All six nodes and seven edges of the replacement graph, its native
    MamB example and new discussion. Existing record definition, mapping status, evidence
    and canonical example remain unchanged context.
  selection: Live inspection identified a broad partly review-led graph. Primary membrane,
    mineral and chain experiments were assessed to support a narrower molecular contribution
    graph and explicit extension boundaries.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000071
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Magnetotaxis and other corpus records
    reason: Separate scientific observations are required.
targets:
- target_id: traitmech:000071
  path: data/traits/morphology/magnetosome.yaml
  label: magnetosome
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/magnetosome.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just audit-uniprot --merge-existing --accession Q6NE59 --accession V6F519
    --accession V6F5F3 --accession V6F510
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the coherent magnetotaxis/magnetosome
    batch; corpus checks do not confer scientific review on other records.
  target_ids:
  - traitmech:000071
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Eight graph/protein excerpts match preserved primary text. Isolated graph,
    predicate and protein/taxon audits pass. The unchanged evidence[1] nrmicro842
    missing-snippet warning is explicitly compared with the original record; it is
    not a new graph claim. The first assertion failed because it used incorrect audit
    field names; its receipt is retained.
  target_ids:
  - traitmech:000071
  command: uv run python .temp/causal-20261210/check_magnetosome_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products for the
    coherent two-record batch.
  target_ids:
  - traitmech:000071
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/mmi.13899
  locator: https://epub.uni-bayreuth.de/id/eprint/4319/1/MamB-QH-2%20MS%20molMicro_EPub.pdf
  accessed_at: '2026-12-10T11:58:17.631183Z'
  support: supports
  summary: Original author-repository accepted manuscript; DOI/title and Wiley noncommercial
    self-archive notice verified. Main biological Results/Discussion/Methods and Figures1/3–7
    inspected; remaining biophysical Methods and supplements not yet fully inspected.;
    Original author-repository accepted-manuscript PDF
  snapshot_sha256: 1c75f94190ffd1ec79306a56997f0cfe40a318e9c137ad4b8e7eb09d0e5bb7af
- evidence_id: source-2
  kind: primary_source
  reference: source:europepmc:PMC4902198-fulltext-xml
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4902198/fullTextXML
  accessed_at: '2026-12-10T11:59:33.345648Z'
  support: supports
  summary: Original JATS main Results, Discussion and Methods inspected. Membrane
    assembly, synthetic-gene background, induction kinetics and sampling limitations
    assessed; figures and selected supplements separately retained.; Original Europe
    PMC JATS XML
  snapshot_sha256: e3a8c3f690122a240352b62a38b5581fd52b54d82f1b5f538cb10c2a21583730
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:awal2023-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/777a/10653835/1e2b5bf4bbea/mbio.01649-23.f002.jpg
  accessed_at: '2026-12-10T11:58:26.883215Z'
  support: context_only
  summary: Original Figure 2 visually inspected with relevant Results and Methods;
    native/heterologous protein and construct scopes distinguished.; Original source
    figure JPEG
  snapshot_sha256: 8c8f05dc2d962f53095ff2db9cdff617fdea0dd97e6510b29c0e860f512c74e0
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:awal2023-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/777a/10653835/7f549af4149f/mbio.01649-23.f003.jpg
  accessed_at: '2026-12-10T11:58:27.334782Z'
  support: context_only
  summary: Original Figure 3 visually inspected with relevant Results and Methods;
    native/heterologous protein and construct scopes distinguished.; Original source
    figure JPEG
  snapshot_sha256: 67ac393061303d4be35da0052de6ab679a6528b36be0e0cbdccf48fd1c9ca239
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:awal2023-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/777a/10653835/724543ee6fc9/mbio.01649-23.f004.jpg
  accessed_at: '2026-12-10T11:58:27.891518Z'
  support: context_only
  summary: Original Figure 4 visually inspected with relevant Results and Methods;
    native/heterologous protein and construct scopes distinguished.; Original source
    figure JPEG
  snapshot_sha256: c7ae75c7a2aec442f7e0566adf74bb4fe531e4124104c939f0a5e7076a96bf6f
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:awal2023-supplement-s3-tiff
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0003.tif
  accessed_at: '2026-12-10T11:59:20.189020Z'
  support: context_only
  summary: Original selected supplement with advertised MD5 verified. Visually inspected
    through lossless PNG reading copy; original retained.; Original supplementary
    TIFF
  snapshot_sha256: ab1dab372cb616369afb186d7fb109e45eab76a357939c60b27eaae84db4e2f5
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:awal2023-supplement-s4-tiff
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0004.tif
  accessed_at: '2026-12-10T11:59:22.392725Z'
  support: context_only
  summary: Original selected supplement with advertised MD5 verified. Visually inspected
    through lossless PNG reading copy; original retained.; Original supplementary
    TIFF
  snapshot_sha256: 6ff1c0e42e2b1f26e4003e0a19baa7764f1a51dcb7256a8c1747c5f4dc8d806e
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:awal2023-supplement-s7-tiff
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0007.tif
  accessed_at: '2026-12-10T11:59:23.560236Z'
  support: context_only
  summary: Original selected supplement with advertised MD5 verified. Visually inspected
    through lossless PNG reading copy; original retained.; Original supplementary
    TIFF
  snapshot_sha256: a5c933b4de0536eff6d834e5aa70732bef6b1871e7f3851a1f04f2b5bfcb9ad2
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:awal2023-tables-s1-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/mbio.01649-23-s0008.docx
  accessed_at: '2026-12-10T11:59:24.034102Z'
  support: context_only
  summary: Original selected supplement with advertised MD5 verified. Selected native
    MamK accession and MSR-1 strain rows inspected; remaining table rows not fully
    inspected.; Original supplementary DOCX
  snapshot_sha256: ef568c8d8e4e8f18725aca31c4fcf5eee0896412ffa2ebdf9725dec80598e234
- evidence_id: source-10
  kind: database
  reference: source:pmc-cloud:PMC10653835-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10653835.1/PMC10653835.1.json
  accessed_at: '2026-12-10T11:58:39.640607Z'
  support: context_only
  summary: Official DOI, title, license and advertised object digests checked for
    selected supplements.; Original source API or metadata JSON
  snapshot_sha256: fe63b2bfa43379e8bde472802c236087d464782ed1432df271ec1a5033a6c005
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:raschdorf2016-g002-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g002.jpg
  accessed_at: '2026-12-10T12:06:34.040004Z'
  support: supports
  summary: Original Figure 2 visually inspected alongside main Results and Methods.;
    Original source figure JPEG
  snapshot_sha256: 7451f89ef91633caed66972c15e68b48f83e687f67204959a81f068e1a49291c
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:raschdorf2016-g003-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g003.jpg
  accessed_at: '2026-12-10T12:06:34.560977Z'
  support: supports
  summary: Original Figure 3 visually inspected alongside main Results and Methods.;
    Original source figure JPEG
  snapshot_sha256: 1efbcb9c32ecab68ebc99300e3d2e39b61f33c74abd1fe6fe218851afb14e4b2
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:raschdorf2016-g005-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g005.jpg
  accessed_at: '2026-12-10T12:06:35.220124Z'
  support: supports
  summary: Original Figure 5 visually inspected alongside main Results and Methods.;
    Original source figure JPEG
  snapshot_sha256: 05602467b05e2bc55fe016e36638188d1c5ee64f885ad4e129dbcfcac14f09df
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:raschdorf2016-g006-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.g006.jpg
  accessed_at: '2026-12-10T12:06:35.866586Z'
  support: supports
  summary: Original Figure 6 visually inspected alongside main Results and Methods.;
    Original source figure JPEG
  snapshot_sha256: c74b98de9260423cdea0e0922df3029deabefc7fa2f96c72ea3c5ec1b95977bd
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:raschdorf2016-s003-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.s003.docx
  accessed_at: '2026-12-10T12:06:36.297148Z'
  support: supports
  summary: Supplemental construction, induction and periplasmic-diffusion methods
    read in full; engineered constructs distinguished from native proteins.; Original
    supplementary DOCX
  snapshot_sha256: 48b3b41b28ac0725f536fa6c7c2b4b13a313f10f6e5eae366d7cc0524bb288bf
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:raschdorf2016-s025-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.s025.docx
  accessed_at: '2026-12-10T12:06:36.702231Z'
  support: supports
  summary: 'Complete cryo-electron tomography phenotype table inspected: 18 mamB-deletion
    cells, 5 with isolated putative dense membrane structures and 13 without vesicles.;
    Original supplementary DOCX'
  snapshot_sha256: 543629cbfc6847e88b6a1cc8978f38fc5dd2e48d409762ccf0c7140c59d5e834
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:raschdorf2016-s026-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/pgen.1006101.s026.docx
  accessed_at: '2026-12-10T12:06:37.068899Z'
  support: supports
  summary: Selected MSR-1 R3/S1, deletion, induction and fusion strain rows inspected;
    remaining plasmid rows not fully reviewed.; Original supplementary DOCX
  snapshot_sha256: 0637afe7be7381420e73a4bccd057597ceeb0af55709f9be213d7b8ef31b22a2
- evidence_id: source-18
  kind: database
  reference: source:pmc-cloud:PMC4902198-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4902198.1/PMC4902198.1.json
  accessed_at: '2026-12-10T12:05:58.493038Z'
  support: context_only
  summary: Official article identity, license and MD5 digests checked for seven selected
    original objects.; Original source API or metadata JSON
  snapshot_sha256: 40bf0eb2ca91c1e5f030bb2570dd625aedf6adbd14ac6dbda7a9acdd3f8a4485
- evidence_id: source-19
  kind: database
  reference: source:uniprot:V6F510-json
  locator: https://rest.uniprot.org/uniprotkb/V6F510.json
  accessed_at: '2026-12-10T12:07:22.718900Z'
  support: context_only
  summary: Reviewed native MSR-1 MamB reference; taxon431944, proteomeUP000018922,
    297aa, entry59/sequence1. Exact R3/S1, DeltaA34 and engineered allele identity
    is not established.; Original source API or metadata JSON
  snapshot_sha256: 526814c66af4b8bbf66cd0f3399455f2537c025fe9045475737b4e5293e75212
- evidence_id: source-20
  kind: database
  reference: source:uniprot:magnetosome-mamb-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T12:06:36.591601Z'
  support: context_only
  summary: Native MamB accession discovery in taxon431944; individual API response
    supplies exact identity verification. Request also used size=100; the public query
    and format are retained in structured provenance.; Original source API or metadata
    JSON
  snapshot_sha256: 651f083d0b920d53c161e8e169c4e1addcc7e072282c9a63a9668d8e903040e5
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1128/mbio.01649-23
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10653835/
  accessed_at: '2026-12-10T11:46:27.261787Z'
  support: context_only
  summary: Original main Results, Discussion and Methods inspected as context for
    the former MamK branch. Native and heterologous complementation, synthetic ancestry
    and purified Mad28 experiments remain distinct; no claim that chains are required
    for every magnetosome.; Original PMC article HTML
  snapshot_sha256: f6f55ecd00ba0e521bf97e005e89319fc073cb4626a37770563fec220b77c629
assessments:
- assessment_id: mamb-membrane-contribution
  area: graph
  topic: Membrane assembly is separable from mineral production
  outcome: supported
  summary: The MamB-to-membrane edge and membrane-to-aggregate contribution use deletion,
    D50A, marker localization and CET. DeltaA34 D50A retains empty wild-type-sized
    compartments; the deletion retains rare putative dense structures rather than
    normal chains. Raschdorf S1 reports isolated structures in 5 of 18 mamB-deletion
    cells, with 13 lacking visible vesicles. Empty compartments alone do not confer
    the mineral-containing trait. DMM maturation and membrane scission remain unproven.
  target_ids:
  - traitmech:000071
  evidence_ids:
  - source-1
  - source-2
  - source-11
  - source-12
  - source-16
- assessment_id: mamb-mineral-contribution
  area: evidence
  topic: Genetic mineral phenotype versus inferred iron transport
  outcome: supported
  summary: The MamB-to-biomineralization edge and mineral-to-aggregate contribution
    use D50A loss of detectable magnetite and wild-type complementation. Native-operon
    substitution was obtained in DeltaA34 after wild-type replacement failed; this
    is distinct from mini-Tn5 complementation. Protein presence does not establish
    equal folding. Transport deficiency is inferred from homologous CDF chemistry,
    not directly measured full-length MamB iron flux. QH-2 isolated-domain experiments
    do not become a native MSR-1 transport reaction.
  target_ids:
  - traitmech:000071
  evidence_ids:
  - source-1
- assessment_id: organelle-output-and-anchor
  area: graph
  topic: Aggregate assembly, crystal output and containment
  outcome: supported
  summary: The assembly-to-trait, mineralization-to-crystal and crystal-containment
    edges use original Figure 6 induction and CET. The aggregate process names combined
    development without inventing an extra molecular reaction or MamB-only sufficiency.
    Repressed controls, retained native machinery, liquid induction and separate CET/agar-pad
    assays bound causality. Early particle detection and later bulk Cmag are different
    measurements. Temporal sampling and missing-wedge effects prevent a universal
    claim about every intermediate or permanent membrane separation.
  target_ids:
  - traitmech:000071
  evidence_ids:
  - source-2
  - source-14
  - source-15
  - source-17
- assessment_id: gene-set-and-mineral-scope
  area: scope
  topic: Representative branch replaces unqualified contextual breadth
  outcome: supported
  summary: The graph does not retain an unqualified minimal-operon sufficiency edge.
    Raschdorf seven-gene membrane restoration occurs with other MAI genes retained,
    yields irregular compartments and fails to restore normal magnetic mineralization.
    Greigite and habitat-dependent mineral selection require separate primary taxon-specific
    assessment. Narrowing the represented branch does not declare every former review-led
    claim false. Existing definition, status, record evidence and canonical example
    remain context outside this graph-focused reassessment.
  target_ids:
  - traitmech:000071
  evidence_ids:
  - source-2
  - source-13
  - source-15
- assessment_id: chain-branch-boundary
  area: scope
  topic: Chain organization versus existence of the organelle
  outcome: supported
  summary: Awal main text, Figures 2–4 and selected supplements support bounded chain-organization
    and complementation context. Native versus heterologous Tn5 expression, synthesized
    ancestral proteins and purified Mad28 experiments remain distinct. Weak two-hybrid/co-purification
    is not direct native binding, some comparisons are nonsignificant, and residual
    chains preclude absolute absence statements. Cmag is not controlled-field swimming.
    Chain organization is assessed in the companion magnetotaxis record instead of
    being made necessary for every magnetosome.
  target_ids:
  - traitmech:000071
  evidence_ids:
  - source-21
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
- assessment_id: native-mamb-reference
  area: grounding
  topic: Native protein identity with experimental derivative limits
  outcome: supported
  summary: Individual UniProt V6F510 verifies reviewed MamB, 297aa, taxon431944/proteomeUP000018922,
    entry59/sequence1. It is a native reference, not an asserted exact R3/S1, DeltaA34,
    substituted/tagged construct or QH-2 domain sequence. Taxon-agnostic identity
    remains reviewed label-only because a broad CDF domain does not exactly denote
    the whole named protein. The existing MSR-1 canonical anchor is preserved.
  target_ids:
  - traitmech:000071
  evidence_ids:
  - source-19
  - source-20
  - source-1
  - source-17
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human sign-off or corpus-wide scientific
  completion is implied.
- Representative MSR-1 magnetite biogenesis, not universal magnetosome formation,
  greigite synthesis or a sufficient minimal gene set. Neither represented contribution
  alone supplies a complete organelle.
- Direct MamB iron flux, native recruitment hierarchy, exact DMM maturation, complete
  membrane-scission mechanism and every intermediate remain unresolved.
- Uebe biological Results/Discussion/Methods and selected original figures were inspected.
  Remaining detailed biophysical Methods, Figure 2 and original supplementary payloads
  were not fully inspected; no edge depends on those detailed mechanisms.
- Raschdorf selected original figures and supplements were inspected. Awal selected
  supplements and strain/accession rows were inspected; not every supplementary row
  or experiment was reanalyzed.
- Experimental variants and backgrounds are not asserted identical to the native reference.
  Particle and vesicle counts are not independent biological replicate counts; imaging
  and spacing selection biases remain.
- Existing record-level nrmicro842 evidence lacks a snippet and remains unchanged
  context. The graph-focused pass does not certify all prior record-level citations
  or its canonical-example citation.
- Original rights and actual library receipts are retained; pending publication is
  not called shared. No paid call, author contact or access-control bypass was made.
links:
- research/magnetosome-causal-curation-2026-12-10.md
- research/magnetosome-causal-sources-2026-12-10.json
- history/records/magnetosome/2026-12-10T122806Z-codex-a2a080.yaml
tags:
- microbiology
- magnetosome
- causal-graphs
```
