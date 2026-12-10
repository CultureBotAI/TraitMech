# Flo11 genetic contribution to representative yeast pseudohyphal development

- Review: 20261210T210940Z-pseudohyphal-flo11-causal-contribution
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T20:38:51Z
- Finished UTC: 2026-12-10T21:09:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two primary deletion comparisons support a conditional Flo11 contribution. The graph distinguishes strain-specific reference identity, genetic causation and phenotype interpretation from a complete molecular pathway.

## Scope And Provenance

All three nodes and two edges, the P08640 native example and revised mechanism discussion.

Selection: The record lacked a graph and explicitly deferred full perturbation and protein-identity review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5a3e1c4d9fb0e35628dc879a5659f87d2e41dc96.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000653 | data/traits/morphology/pseudohyphal_growth.yaml | maintained | pseudohyphal growth |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-graphs | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-graph-protein-taxa | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-predicate-domains | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-snippets | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-uniprot | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| ground-nodes | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| ground-predicates | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-proposals | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| check-biolink-coverage | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| gen-pages | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| gen-priority-dashboard | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| gen-discussions-data | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| validate-history | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| validate-products | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-writers | passed | True | traitmech:000653 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| Full repository QC | passed | True | traitmech:000653 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review inputs | passed | True | traitmech:000653 | Inspected input hashes match committed blobs; the next chlamydospore target remains unchanged. |
| Source and isolated graph checks | passed | True | traitmech:000653 | Five new excerpts match preserved source text. Original selected figures were visually checked. Schema, graph, predicate, snippet, native protein and grounding checks passed; applied record matches the guarded preview. |

## Scientific And Domain Assessments

### Edge0: Flo11 contributes to development

graph: supported. Targets: traitmech:000653.

Fichtner Figure1B supplies the homozygous deletion comparison in FLO8-restored S288c-derived diploids, with flo1 and flo10 comparisons. Methods and Table2 identify pHL11 and the BY-series background. Lo Figure2B-C supplies a separate Sigma1278b-derived pseudodiploid deletion comparison. Its claimed true-diploid confirmation is unpublished. These experiments support a conditional genetic contribution; agar-invasion rescue and epistasis are not relabeled pseudohyphal rescue, and a specific mother-daughter adhesion reaction is not asserted.

### Edge1: observed development realizes the trait

graph: supported. Targets: traitmech:000653.

Lo Figure2 contrasts branched filamentous controls with smooth mutant and haploid colonies. The process-to-phenotype relation is distinguished from the genetic perturbation. Branching, diploidy, SLAD, incubation duration and agar invasion are study contexts rather than universal defining conditions. No new cell-shape measurement is inferred from the published images.

### P08640 reference and domain-only annotation

grounding: supported. Targets: traitmech:000653.

The inspected native P08640 record is the reviewed 1367-residue S288c FLO11/MUC1/YIR019C reference, entry188/sequence2, taxon559292 and proteomeUP000002311. It matches the genetic background of the later experiment but is not independently resequenced from the mutant stock. E9P9G2/ABS87372.1 is a distinct Sigma1278b sequence. InterPro IPR018789 is explicitly a domain, so the whole-protein node remains reviewed label-only. Natural canonical examples and protein-reference taxa need not coincide under the maintained schema; the existing Candida example is preserved.

### Remaining molecular steps and source scope

scope: supported. Targets: traitmech:000653.

The graph captures a bounded genetic mechanism without claiming complete molecular causation. Adhesion-domain binding, flocculation, plastic adhesion and agar invasion are separate assays. Barua Figure3 and native records prevent substitution of S288c for the Sigma1278b allele; inconsistent shorthand sequence lengths and hydrophobicity wording are not propagated. The Lo1996 source is only metadata/abstract. Native database annotation is identity context, not independent perturbation evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1091/mbc.9.1.161; https://pmc.ncbi.nlm.nih.gov/articles/PMC25236/ | supports | Entire extracted main text, Methods, captions and embedded tables read; selected original figure inspected, other figures and supplements not inspected.; Original PMC article HTML |
| source-2 | doi:10.1128/jb.178.24.7144-7151.1996; https://pmc.ncbi.nlm.nih.gov/articles/PMC178626/ | context_only | Metadata and abstract only; scanned article body not acquired. Abstract-level lead, no new graph edge.; Original PMC article HTML |
| source-3 | doi:10.1111/j.1365-2958.2007.06014.x; https://pmc.ncbi.nlm.nih.gov/articles/PMC2780560/ | supports | Entire extracted main text, Methods, captions and embedded tables read; selected original figure inspected, other figures and supplements not inspected.; Original PMC article HTML |
| source-4 | doi:10.1128/msphere.00129-16; https://pmc.ncbi.nlm.nih.gov/articles/PMC4989245/ | context_only | Entire extracted main text, Methods, captions and embedded tables read; selected original figure inspected, other figures and supplements not inspected.; Original PMC article HTML |
| source-5 | source:uniprot:pseudohyphal-flo11-species-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AFLO11+AND+organism_name%3A%22Saccharomyces+cerevisiae%22&amp;format=json&amp;size=500 | context_only | Native accession, sequence, strain, proteome and versions inspected for selected exact-query entries; identity context, not perturbation evidence.; Original native provider JSON |
| source-6 | source:uniprot:pseudohyphal-flo11-broad-species-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AFLO11+OR+gene_exact%3AYIR019C+OR+protein_name%3AFlo11%29+AND+organism_name%3A%22Saccharomyces+cerevisiae%22&amp;format=json&amp;size=500 | context_only | Broad discovery-query response preserved; extra hits not individually adjudicated as Flo11 proteins. No exhaustive absence claim.; Original native provider JSON |
| source-7 | source:pmc:mk0180513002; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78ea/25236/37b753f2cbc6/mk0180513002.jpg | supports | All panels of selected Lo1998 Figure2, Fichtner2007 Figure1 or Barua2016 Figure3 visually inspected with main text, caption and Methods; other figures not inspected.; Original PMC-hosted published figure JPEG |
| source-8 | source:pmc:mmi0066-1276-f1; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0100/2780560/4a18b2a85460/mmi0066-1276-f1.jpg | supports | All panels of selected Lo1998 Figure2, Fichtner2007 Figure1 or Barua2016 Figure3 visually inspected with main text, caption and Methods; other figures not inspected.; Original PMC-hosted published figure JPEG |
| source-9 | source:pmc:sph0041621310003; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e89e/4989245/22fc89e30cdb/sph0041621310003.jpg | context_only | All panels of selected Lo1998 Figure2, Fichtner2007 Figure1 or Barua2016 Figure3 visually inspected with main text, caption and Methods; other figures not inspected.; Original PMC-hosted published figure JPEG |
| source-10 | source:interpro:IPR018789-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018789/ | context_only | Domain accession, type, label, description and member signatures inspected; not an exact whole-protein grounding.; Original native provider JSON |

## Limits And Additional Notes

- Representative genetic contribution and author self-review, not independent scientific sign-off or corpus completion.
- Lo1998, Fichtner2007 and Barua2016 main text, Methods, captions and embedded tables were read. Original Lo Figure2, Fichtner Figure1 and Barua Figure3 were visually inspected; other panels and supplements were not inspected.
- The graph does not resolve direct adhesion-to-morphogenesis chemistry, complete transcriptional regulation, budding polarity, cell elongation or Candida-specific mechanisms.
- No engineered strain is added as a natural canonical example. Original definition, hierarchy, evidence and Candida example remain unchanged; mapping status remains PROPOSED.
- Ten originals have verified content hashes and durable registrations. Publication status is the actual captured manifest receipt; pending does not mean shared. Lo1998 and Lo1996 rights remain unknown; the qualified Fichtner reuse notice is not mislabeled unrestricted CC BY4.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T210940Z-pseudohyphal-flo11-causal-contribution
kind: record
repository: culturebotai/TraitMech
title: Flo11 genetic contribution to representative yeast pseudohyphal development
started_at: '2026-12-10T20:38:51Z'
finished_at: '2026-12-10T21:09:40Z'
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
summary: Two primary deletion comparisons support a conditional Flo11 contribution.
  The graph distinguishes strain-specific reference identity, genetic causation and
  phenotype interpretation from a complete molecular pathway.
source:
  git_revision: 5a3e1c4d9fb0e35628dc879a5659f87d2e41dc96
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: ab34d871f48a692ecb3196f8408f67927d5a91dd5d6f6d7465490f218fa078bc
    role: context
  - path: app/dashboard/priority.json
    sha256: 07f19a28b16264a971d0651140e6bc28b3d2d632725acea7c46f152ef6130fdd
    role: context
  - path: app/discussions/data.js
    sha256: 1d9349988915a4060911be0e0e7505afe9c0b5bff911580f5477c9380782001f
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/pseudohyphal_growth.yaml
    sha256: 3cbcdd1e0c96da738af4355279f9ec96db0e87d01ea555ebbb509abaa6f01df5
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
  - path: history/records/pseudohyphal_growth/2026-12-10T205415Z-codex-0ce55e.yaml
    sha256: 29d6cfcfa319be989586bfe82696c5a19363974bae0fd44ca5e9720f20cb1f58
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 26f67957775463632ec13093fb51dedceb37c037a9b89283b8c78ef471945071
    role: context
  - path: pages/traits/morphology/pseudohyphal_growth.html
    sha256: 839feee841e9acc338fc3b0c9948173c51ef0bbfa9cf62f833f59fca09d58e35
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f2327d91bf31071ed2e3944e0d7b06f8ff71701f1b7150c89d02f37f8d147f56
    role: context
  - path: research/pseudohyphal-causal-curation-2026-12-10.md
    sha256: e8e30e5e0606e767a45efa10b301d8fe04e15d69275aad4f146f5a2a03b29dce
    role: context
  - path: research/pseudohyphal-causal-sources-2026-12-10.json
    sha256: a5b3dec0a5f3eff9ba4a605f8523572e4871e0dfffd097f77f64ca8f78b37a0b
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000653
  path: data/traits/morphology/pseudohyphal_growth.yaml
  label: pseudohyphal growth
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/pseudohyphal_growth.yaml
    role: authoritative trait record
scope:
  description: All three nodes and two edges, the P08640 native example and revised
    mechanism discussion.
  selection: The record lacked a graph and explicitly deferred full perturbation and
    protein-identity review.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000653
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Original definition, hierarchy, record evidence, Candida example and first
      discussion
    reason: Preserved rather than re-adjudicated.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-uniprot --merge-existing --accession P08640
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000653
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the same committed source revision inspected for this
    review.
  target_ids:
  - traitmech:000653
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: Inspected input hashes match committed blobs; the next chlamydospore target
    remains unchanged.
  target_ids:
  - traitmech:000653
  command: uv run python .temp/causal-20261210/inspect_pseudohyphal_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and isolated graph checks
  status: passed
  required: true
  summary: Five new excerpts match preserved source text. Original selected figures
    were visually checked. Schema, graph, predicate, snippet, native protein and grounding
    checks passed; applied record matches the guarded preview.
  target_ids:
  - traitmech:000653
  command: uv run python .temp/causal-20261210/check_pseudohyphal_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1091/mbc.9.1.161
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC25236/
  accessed_at: '2026-12-10T20:41:26Z'
  support: supports
  summary: Entire extracted main text, Methods, captions and embedded tables read;
    selected original figure inspected, other figures and supplements not inspected.;
    Original PMC article HTML
  snapshot_sha256: 3d4cf6de19d74e954f02cfb82d8eb218dd1138fde06495fe51b032dd28cd3b35
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.178.24.7144-7151.1996
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC178626/
  accessed_at: '2026-12-10T20:41:26Z'
  support: context_only
  summary: Metadata and abstract only; scanned article body not acquired. Abstract-level
    lead, no new graph edge.; Original PMC article HTML
  snapshot_sha256: 71a61ea00f5551db77c55ab9efa7f5134bde8ead804de58b4d96e68f10c1507d
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2007.06014.x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2780560/
  accessed_at: '2026-12-10T20:44:54Z'
  support: supports
  summary: Entire extracted main text, Methods, captions and embedded tables read;
    selected original figure inspected, other figures and supplements not inspected.;
    Original PMC article HTML
  snapshot_sha256: 62d3bc8c7929f493bdd6dc7d30613e09653d325883f949ceeaf85797b479d2e7
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/msphere.00129-16
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4989245/
  accessed_at: '2026-12-10T20:44:55Z'
  support: context_only
  summary: Entire extracted main text, Methods, captions and embedded tables read;
    selected original figure inspected, other figures and supplements not inspected.;
    Original PMC article HTML
  snapshot_sha256: c01c75d1d3e0bdea33c8e3601614b6b046430d0eef28783fa55686d3bb7ea501
- evidence_id: source-5
  kind: database
  reference: source:uniprot:pseudohyphal-flo11-species-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AFLO11+AND+organism_name%3A%22Saccharomyces+cerevisiae%22&format=json&size=500
  accessed_at: '2026-12-10T20:41:06Z'
  support: context_only
  summary: Native accession, sequence, strain, proteome and versions inspected for
    selected exact-query entries; identity context, not perturbation evidence.; Original
    native provider JSON
  snapshot_sha256: 0e162a1be4df5d7c5a3805360caadf032847ed6571e06deb12c6ad664fd81caf
- evidence_id: source-6
  kind: database
  reference: source:uniprot:pseudohyphal-flo11-broad-species-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3AFLO11+OR+gene_exact%3AYIR019C+OR+protein_name%3AFlo11%29+AND+organism_name%3A%22Saccharomyces+cerevisiae%22&format=json&size=500
  accessed_at: '2026-12-10T20:43:03Z'
  support: context_only
  summary: Broad discovery-query response preserved; extra hits not individually adjudicated
    as Flo11 proteins. No exhaustive absence claim.; Original native provider JSON
  snapshot_sha256: f96167357e0b672a577af1b9d9bb4cffe0f6aa20123815203debee05639b60fd
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:mk0180513002
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/78ea/25236/37b753f2cbc6/mk0180513002.jpg
  accessed_at: '2026-12-10T20:49:42Z'
  support: supports
  summary: All panels of selected Lo1998 Figure2, Fichtner2007 Figure1 or Barua2016
    Figure3 visually inspected with main text, caption and Methods; other figures
    not inspected.; Original PMC-hosted published figure JPEG
  snapshot_sha256: 6a1ebba9b1da492bc94b3e00f53890653c074412cfa7e386304fcb00f9ad602a
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:mmi0066-1276-f1
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0100/2780560/4a18b2a85460/mmi0066-1276-f1.jpg
  accessed_at: '2026-12-10T20:49:43Z'
  support: supports
  summary: All panels of selected Lo1998 Figure2, Fichtner2007 Figure1 or Barua2016
    Figure3 visually inspected with main text, caption and Methods; other figures
    not inspected.; Original PMC-hosted published figure JPEG
  snapshot_sha256: 7f102e07e8f3ed46935c657bb5da4131230951a5e1c75ef220435f32320e009b
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:sph0041621310003
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e89e/4989245/22fc89e30cdb/sph0041621310003.jpg
  accessed_at: '2026-12-10T20:49:43Z'
  support: context_only
  summary: All panels of selected Lo1998 Figure2, Fichtner2007 Figure1 or Barua2016
    Figure3 visually inspected with main text, caption and Methods; other figures
    not inspected.; Original PMC-hosted published figure JPEG
  snapshot_sha256: a3175921fe8b28fd97454e6f3087f73bb9cf5c594bfc716b7a12eb64ab24768b
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR018789-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018789/
  accessed_at: '2026-12-10T20:49:44Z'
  support: context_only
  summary: Domain accession, type, label, description and member signatures inspected;
    not an exact whole-protein grounding.; Original native provider JSON
  snapshot_sha256: 63f8a3cb76b2e9b8127f6e1d6599c79d0c0e7c026964bf92c7b3f53d62fa4dc0
assessments:
- assessment_id: conditional-contribution
  area: graph
  topic: 'Edge0: Flo11 contributes to development'
  outcome: supported
  summary: Fichtner Figure1B supplies the homozygous deletion comparison in FLO8-restored
    S288c-derived diploids, with flo1 and flo10 comparisons. Methods and Table2 identify
    pHL11 and the BY-series background. Lo Figure2B-C supplies a separate Sigma1278b-derived
    pseudodiploid deletion comparison. Its claimed true-diploid confirmation is unpublished.
    These experiments support a conditional genetic contribution; agar-invasion rescue
    and epistasis are not relabeled pseudohyphal rescue, and a specific mother-daughter
    adhesion reaction is not asserted.
  target_ids:
  - traitmech:000653
  evidence_ids:
  - source-3
  - source-1
  - source-8
  - source-7
- assessment_id: phenotype-interpretation
  area: graph
  topic: 'Edge1: observed development realizes the trait'
  outcome: supported
  summary: Lo Figure2 contrasts branched filamentous controls with smooth mutant and
    haploid colonies. The process-to-phenotype relation is distinguished from the
    genetic perturbation. Branching, diploidy, SLAD, incubation duration and agar
    invasion are study contexts rather than universal defining conditions. No new
    cell-shape measurement is inferred from the published images.
  target_ids:
  - traitmech:000653
  evidence_ids:
  - source-1
  - source-7
- assessment_id: reference-identity
  area: grounding
  topic: P08640 reference and domain-only annotation
  outcome: supported
  summary: The inspected native P08640 record is the reviewed 1367-residue S288c FLO11/MUC1/YIR019C
    reference, entry188/sequence2, taxon559292 and proteomeUP000002311. It matches
    the genetic background of the later experiment but is not independently resequenced
    from the mutant stock. E9P9G2/ABS87372.1 is a distinct Sigma1278b sequence. InterPro
    IPR018789 is explicitly a domain, so the whole-protein node remains reviewed label-only.
    Natural canonical examples and protein-reference taxa need not coincide under
    the maintained schema; the existing Candida example is preserved.
  target_ids:
  - traitmech:000653
  evidence_ids:
  - source-3
  - source-4
  - source-5
  - source-10
  - source-9
- assessment_id: assay-and-molecular-limits
  area: scope
  topic: Remaining molecular steps and source scope
  outcome: supported
  summary: The graph captures a bounded genetic mechanism without claiming complete
    molecular causation. Adhesion-domain binding, flocculation, plastic adhesion and
    agar invasion are separate assays. Barua Figure3 and native records prevent substitution
    of S288c for the Sigma1278b allele; inconsistent shorthand sequence lengths and
    hydrophobicity wording are not propagated. The Lo1996 source is only metadata/abstract.
    Native database annotation is identity context, not independent perturbation evidence.
  target_ids:
  - traitmech:000653
  evidence_ids:
  - source-3
  - source-1
  - source-4
  - source-5
  - source-9
findings: []
actions: []
links:
- research/pseudohyphal-causal-curation-2026-12-10.md
- research/pseudohyphal-causal-sources-2026-12-10.json
- history/records/pseudohyphal_growth/2026-12-10T205415Z-codex-0ce55e.yaml
limitations:
- Representative genetic contribution and author self-review, not independent scientific
  sign-off or corpus completion.
- Lo1998, Fichtner2007 and Barua2016 main text, Methods, captions and embedded tables
  were read. Original Lo Figure2, Fichtner Figure1 and Barua Figure3 were visually
  inspected; other panels and supplements were not inspected.
- The graph does not resolve direct adhesion-to-morphogenesis chemistry, complete
  transcriptional regulation, budding polarity, cell elongation or Candida-specific
  mechanisms.
- No engineered strain is added as a natural canonical example. Original definition,
  hierarchy, evidence and Candida example remain unchanged; mapping status remains
  PROPOSED.
- Ten originals have verified content hashes and durable registrations. Publication
  status is the actual captured manifest receipt; pending does not mean shared. Lo1998
  and Lo1996 rights remain unknown; the qualified Fichtner reuse notice is not mislabeled
  unrestricted CC BY4.
tags:
- microbiology
- pseudohyphal-growth
- causal-graphs
- strain-context
```
