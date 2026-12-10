# Prosthecate polar cell-wall growth causal graph

- Review: 20261210T201720Z-prosthecate-polar-growth-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T19:44:59Z
- Finished UTC: 2026-12-10T20:17:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A representative NA1000/CB15N graph distinguishes MreB/RodZ contributions, culture induction, polar growth, physical stalk and prosthecate trait. A separate existing MreB example received only a version/date refresh.

## Scope And Provenance

All six nodes and five edges of prosthecate_polar_cell_wall_growth, its two protein references, added lineage exemplar and mechanism discussion.

Selection: Prosthecate had a disconnected review-derived sketch. A live audit exposed shared-accession version drift in tailed_shaped.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 171f221d15a46b80b458d596602b50332b59fe45.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000065 | data/traits/morphology/prosthecate.yaml | maintained | prosthecate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-graphs | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-graph-protein-taxa | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-predicate-domains | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-snippets | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-uniprot | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| ground-nodes | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| ground-predicates | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| audit-proposals | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| check-biolink-coverage | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| gen-pages | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| gen-priority-dashboard | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| gen-discussions-data | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| validate-history | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| validate-products | passed | True | traitmech:000065 | Maintained command passed. The initial live accession audit identified an old MreB entry version in tailed_shaped; its bounded metadata refresh passed the retry. Discussion generation used the repository-pinned shared-tool revision. Diagnostics do not certify scientific coverage. |
| Full repository QC | passed | True | traitmech:000065 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review inputs | passed | True | traitmech:000065 | All inspected inputs match committed blobs at the full-QC revision. Rosette research remains private and has not changed trait records. |
| Source and graph checks | passed | True | traitmech:000065 | Eight new excerpts match original articles. Isolated schema, graph, predicate, protein and grounding checks passed with no new snippet findings; one unchanged original record citation lacks a snippet. Applied record matches guarded preview. |

## Scientific And Domain Assessments

### Edges0–1: MreB and RodZ contributions

graph: supported. Targets: traitmech:000065.

Conditional depletion reduces stalk growth and polar HADA labeling. MreB depletion has wider cell-body effects, while the tested RodZ-depletion condition retains a near-wild-type body-length distribution. The MAB238 D226/G227 mCherry sandwich allele lacks stalks in both tested media but has mild general morphology defects. A22 delocalizes selected proteins, not BacA. These observations support bounded genetic contributions, without proving every physical contact or exclusive stalk specificity.

### Edges2–4: induction, physical output and morphology

graph: supported. Targets: traitmech:000065.

The phosphate-free M2G regimen promotes prolonged elongation and localized HADA incorporation. This is the tested regimen, not a resolved phosphate-sensor pathway or a universal requirement for ordinary cell-cycle stalk formation. HADA reports PG activity; long-pulse and chase data also show remodeling in pre-existing material. The growth process is distinct from its physical envelope-extension output. Connecting that process to the prosthecate trait interprets the observed morphology.

### Exact reference proteins and generic family identities

grounding: supported. Targets: traitmech:000065.

Native MreB A0A0H3C7V4 is reviewed entry44/sequence1, 347 residues, CCNA_01612. RodZ A0A0H3C4V7 is unreviewed entry34/sequence1, 354 residues, CCNA_00893. Both match taxon565050, proteomeUP000001364 and the NA1000/CB15N reference. These are reference proteins, not resequenced depletion or fusion constructs. Their exact InterPro families are IPR004753 and IPR050400. Broader domain matches and automated DNA-binding annotations are not mechanistic evidence. RodZ descriptive metadata is explicitly flagged unreviewed LLM prose and excluded.

### Accessory machinery and lineage boundaries

scope: supported. Targets: traitmech:000065.

Jacq2025 reports a BacA F134R variant retaining short stalks despite loss of extended in-vitro polymers. This limits an absolute polymerization requirement, without supplying a complete additional Asticcacaulis pathway. Its panels and strain table were not inspected. Candidate F4QQB0 has a discordant genome-submission title and is not used as an experimental example. Crossbands, nutrient benefit, upstream recruitment, accessory enzyme chemistry and other prosthecate lineages remain separate research questions.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pgen.1007897; https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1007897 | supports | All main scientific text, Methods and captions read. Conditional depletion, MreB sandwich allele, HADA localization and morphology support bounded contributions; raw measurements were not reanalyzed.; Original publisher article HTML; timestamp basis: HTTP retrieval completion |
| source-2 | doi:10.1371/journal.pgen.1011542; https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1011542 | supports | All main scientific text and captions read for published BacA counterexamples and scope limits; no image, supplementary strain-table or raw-data inspection.; Original publisher article HTML; timestamp basis: HTTP retrieval completion |
| source-3 | source:plos:billini2019-prosthecate-fig2-png; https://journals.plos.org/plosgenetics/article/figure/image?download&amp;size=large&amp;id=10.1371/journal.pgen.1007897.g002 | supports | Published figure visually inspected with caption and Methods; no raw measurements.; Original publisher large-PNG figure representation, not raw microscopy; timestamp basis: HTTP retrieval completion |
| source-4 | source:plos:billini2019-prosthecate-fig9-png; https://journals.plos.org/plosgenetics/article/figure/image?download&amp;size=large&amp;id=10.1371/journal.pgen.1007897.g009 | supports | Published figure visually inspected with caption and Methods; no raw measurements.; Original publisher large-PNG figure representation, not raw microscopy; timestamp basis: HTTP retrieval completion |
| source-5 | source:plos:billini2019-prosthecate-fig11-png; https://journals.plos.org/plosgenetics/article/figure/image?download&amp;size=large&amp;id=10.1371/journal.pgen.1007897.g011 | supports | Published figure visually inspected with caption and Methods; no raw measurements.; Original publisher large-PNG figure representation, not raw microscopy; timestamp basis: HTTP retrieval completion |
| source-6 | source:plos:billini2019-prosthecate-fig12-png; https://journals.plos.org/plosgenetics/article/figure/image?download&amp;size=large&amp;id=10.1371/journal.pgen.1007897.g012 | supports | Published figure visually inspected with caption and Methods; no raw measurements.; Original publisher large-PNG figure representation, not raw microscopy; timestamp basis: HTTP retrieval completion |
| source-7 | source:plos:billini2019-prosthecate-fig13-png; https://journals.plos.org/plosgenetics/article/figure/image?download&amp;size=large&amp;id=10.1371/journal.pgen.1007897.g013 | supports | Published figure visually inspected with caption and Methods; no raw measurements.; Original publisher large-PNG figure representation, not raw microscopy; timestamp basis: HTTP retrieval completion |
| source-8 | source:plos:billini2019-prosthecate-table2-pdf; https://journals.plos.org/plosgenetics/article/file?type=supplementary&amp;id=10.1371/journal.pgen.1007897.s013 | supports | Single PDF page rendered and visually inspected; full extracted table read.; Original publisher supplementary PDF; timestamp basis: HTTP retrieval completion |
| source-9 | source:plos:billini2019-prosthecate-table5-docx; https://journals.plos.org/plosgenetics/article/file?type=supplementary&amp;id=10.1371/journal.pgen.1007897.s016 | supports | All original DOCX table rows and references extracted from OOXML and read; no visual layout inspection. The second table heading says TableS6 continued within the TableS5 file.; Original publisher supplementary DOCX; timestamp basis: HTTP retrieval completion |
| source-10 | source:uniprot:prosthecate-mreb-rodz-baca-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AAbi_34180+OR+%28%28gene_exact%3AmreB+OR+gene_exact%3ArodZ%29+AND+organism_id%3A565050%29&amp;format=json&amp;size=100 | context_only | Native taxonomy, exact genes/loci, versions, proteomes, reference identity and annotation evidence tiers inspected. The C19 BacA reference is a candidate with a discordant genome-submission title; no experimental-stock identity assertion.; Original native provider JSON; timestamp basis: HTTP retrieval completion |
| source-11 | source:interpro:IPR004753-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004753/ | context_only | Native accession, family type, name, hierarchy and matching signatures inspected. MreB and RodZ entries are used for taxon-agnostic identity only. RodZ description is flagged LLM-generated and not reviewed; its prose is not mechanistic evidence.; Original native provider JSON; timestamp basis: HTTP retrieval completion |
| source-12 | source:interpro:IPR050400-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050400/ | context_only | Native accession, family type, name, hierarchy and matching signatures inspected. MreB and RodZ entries are used for taxon-agnostic identity only. RodZ description is flagged LLM-generated and not reviewed; its prose is not mechanistic evidence.; Original native provider JSON; timestamp basis: HTTP retrieval completion |

## Limits And Additional Notes

- Representative formation submechanism and author self-review; no independent sign-off or corpus-completion claim.
- Perturbation and localization evidence do not specify every enzyme reaction or interaction, and general morphology effects constrain specificity.
- Billini main text, selected Figures2/9/11/12/13 and TablesS2/S5 were inspected. DOCX rows were read from OOXML without layout inspection. Other panels, raw measurements and spreadsheets were not independently analyzed. Jacq main text and captions were read without image or supplementary inspection.
- The original missing record-level snippet is preserved. The broader definition, hierarchy, original species exemplar and REVIEWED mapping status were not re-adjudicated.
- All twelve selected originals have verified hashes and durable imports. The captured Jacq article receipt is shared; eleven other receipts are pending.
- Tailed-shape graph science remains pending; only native metadata was refreshed. The original prosthecate history inherited the scaffolder actor default; an append-only correction identifies codex as the actual actor.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T201720Z-prosthecate-polar-growth-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Prosthecate polar cell-wall growth causal graph
started_at: '2026-12-10T19:44:59Z'
finished_at: '2026-12-10T20:17:20Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review, without independent or human scientific
    sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A representative NA1000/CB15N graph distinguishes MreB/RodZ contributions,
  culture induction, polar growth, physical stalk and prosthecate trait. A separate
  existing MreB example received only a version/date refresh.
source:
  git_revision: 171f221d15a46b80b458d596602b50332b59fe45
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/prosthecate.yaml
    sha256: 1fc365a7ce09f7e2bac34f163fc3a67221f8a6e226b9a94a5e6dd72b1c93091a
    role: target
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b79be2d327bc00de87a66f9fbeb71333e517e98f5005949bdab8e6f69bc97e71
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
  - path: history/records/prosthecate/2026-12-10T200201Z-claude-code-a7957e.yaml
    sha256: 624a1a06a792d763cc3f50af40e624132f817faabcf015eccb990135a078eecf
    role: context
  - path: history/records/prosthecate/2026-12-10T200246Z-codex-2d628e.yaml
    sha256: 0c7f656b72fc79da5ae1cc0b82a49805a75e2a2e318a675dbf93b5305b759565
    role: context
  - path: history/records/tailed_shaped/2026-12-10T200504Z-codex-aaac89.yaml
    sha256: 8a1dfb323226321565f863bb5d8e582d54891b927f06b7727a6ea9988826ed6d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/traits/morphology/prosthecate.html
    sha256: d4c31bd2bd776ae9c358043b9706958f74cb40043c0534cf79654be2a05f2ab8
    role: context
  - path: pages/traits/morphology/tailed_shaped.html
    sha256: 0d87f0ad86f6c1c9c481f57405453be8bcb7343b023ab172de34e3c4c97cfa2f
    role: context
  - path: reports/graph_enrichment_backlog.md
    sha256: 6c179cf7eed4b7dba38f54975bec0b528d0286770dd3f4ce05fbe05e21035c1b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4d4f7b4e39fe9fee9821022739d9f3de05c3d35af5fb927990bdb50dcb023fbf
    role: context
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000065
  path: data/traits/morphology/prosthecate.yaml
  label: prosthecate
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/prosthecate.yaml
    role: authoritative trait record
scope:
  description: All six nodes and five edges of prosthecate_polar_cell_wall_growth,
    its two protein references, added lineage exemplar and mechanism discussion.
  selection: Prosthecate had a disconnected review-derived sketch. A live audit exposed
    shared-accession version drift in tailed_shaped.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000065
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Tailed-shape scientific graph and original prosthecate definition, hierarchy,
      species exemplar and record evidence
    reason: Not re-adjudicated; the tailed metadata change does not count as a completed
      causal-graph curation.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just audit-uniprot --merge-existing --accession A0A0H3C7V4 --accession
    A0A0H3C4V7
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. The initial live accession audit identified
    an old MreB entry version in tailed_shaped; its bounded metadata refresh passed
    the retry. Discussion generation used the repository-pinned shared-tool revision.
    Diagnostics do not certify scientific coverage.
  target_ids:
  - traitmech:000065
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
  - traitmech:000065
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: All inspected inputs match committed blobs at the full-QC revision. Rosette
    research remains private and has not changed trait records.
  target_ids:
  - traitmech:000065
  command: uv run python .temp/causal-20261210/inspect_prosthecate_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph checks
  status: passed
  required: true
  summary: Eight new excerpts match original articles. Isolated schema, graph, predicate,
    protein and grounding checks passed with no new snippet findings; one unchanged
    original record citation lacks a snippet. Applied record matches guarded preview.
  target_ids:
  - traitmech:000065
  command: uv run python .temp/causal-20261210/check_prosthecate_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1007897
  locator: https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1007897
  accessed_at: '2026-12-10T19:48:57Z'
  support: supports
  summary: 'All main scientific text, Methods and captions read. Conditional depletion,
    MreB sandwich allele, HADA localization and morphology support bounded contributions;
    raw measurements were not reanalyzed.; Original publisher article HTML; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: e07073842b5ea81a0f3281d26444f7716da203e8be4201ae2b92f7d9da3383c7
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1011542
  locator: https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1011542
  accessed_at: '2026-12-10T19:48:57Z'
  support: supports
  summary: 'All main scientific text and captions read for published BacA counterexamples
    and scope limits; no image, supplementary strain-table or raw-data inspection.;
    Original publisher article HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 66909a6e456a9e73f650890c114a57405678b4c780c3ada2147bf62f95e0d7b2
- evidence_id: source-3
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig2-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download&size=large&id=10.1371/journal.pgen.1007897.g002
  accessed_at: '2026-12-10T19:52:42Z'
  support: supports
  summary: 'Published figure visually inspected with caption and Methods; no raw measurements.;
    Original publisher large-PNG figure representation, not raw microscopy; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: fd679aa62a322a1eac2041e9419ca95a3843477a27fccc96c4feb4ebc1871d8c
- evidence_id: source-4
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig9-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download&size=large&id=10.1371/journal.pgen.1007897.g009
  accessed_at: '2026-12-10T19:52:43Z'
  support: supports
  summary: 'Published figure visually inspected with caption and Methods; no raw measurements.;
    Original publisher large-PNG figure representation, not raw microscopy; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: 5a0c156a92c81f1353e4974ff258ed9f5299e70db953705572608e37826259bc
- evidence_id: source-5
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig11-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download&size=large&id=10.1371/journal.pgen.1007897.g011
  accessed_at: '2026-12-10T19:52:44Z'
  support: supports
  summary: 'Published figure visually inspected with caption and Methods; no raw measurements.;
    Original publisher large-PNG figure representation, not raw microscopy; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: aa98807dea61233602f08339d3f30d25e0659ebbaa1ffcc3c501d3e4fa7c1652
- evidence_id: source-6
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig12-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download&size=large&id=10.1371/journal.pgen.1007897.g012
  accessed_at: '2026-12-10T19:52:45Z'
  support: supports
  summary: 'Published figure visually inspected with caption and Methods; no raw measurements.;
    Original publisher large-PNG figure representation, not raw microscopy; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: 8598db4580428e62669d1379891cf735a249ea412682b8dbd9f0915107000a48
- evidence_id: source-7
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-fig13-png
  locator: https://journals.plos.org/plosgenetics/article/figure/image?download&size=large&id=10.1371/journal.pgen.1007897.g013
  accessed_at: '2026-12-10T19:52:46Z'
  support: supports
  summary: 'Published figure visually inspected with caption and Methods; no raw measurements.;
    Original publisher large-PNG figure representation, not raw microscopy; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: f8023e9ccb87609d454a98f635155016e17b593913d57816d999f92ebf821876
- evidence_id: source-8
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-table2-pdf
  locator: https://journals.plos.org/plosgenetics/article/file?type=supplementary&id=10.1371/journal.pgen.1007897.s013
  accessed_at: '2026-12-10T19:52:47Z'
  support: supports
  summary: 'Single PDF page rendered and visually inspected; full extracted table
    read.; Original publisher supplementary PDF; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 1c508dc53c6fa6a7b306852dd179791c5535bb59c8fb53f0a9eb073043e573c2
- evidence_id: source-9
  kind: primary_source
  reference: source:plos:billini2019-prosthecate-table5-docx
  locator: https://journals.plos.org/plosgenetics/article/file?type=supplementary&id=10.1371/journal.pgen.1007897.s016
  accessed_at: '2026-12-10T19:52:47Z'
  support: supports
  summary: 'All original DOCX table rows and references extracted from OOXML and read;
    no visual layout inspection. The second table heading says TableS6 continued within
    the TableS5 file.; Original publisher supplementary DOCX; timestamp basis: HTTP
    retrieval completion'
  snapshot_sha256: ea8dce59df5650dcf860fe9f2b52aaa6f281e5d833484448d7350a7c9e6b2b87
- evidence_id: source-10
  kind: database
  reference: source:uniprot:prosthecate-mreb-rodz-baca-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AAbi_34180+OR+%28%28gene_exact%3AmreB+OR+gene_exact%3ArodZ%29+AND+organism_id%3A565050%29&format=json&size=100
  accessed_at: '2026-12-10T19:52:59Z'
  support: context_only
  summary: 'Native taxonomy, exact genes/loci, versions, proteomes, reference identity
    and annotation evidence tiers inspected. The C19 BacA reference is a candidate
    with a discordant genome-submission title; no experimental-stock identity assertion.;
    Original native provider JSON; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: cd7452cce74edce25f39b39b93e43e27f86c61106d7d2c0c294d912ad2f2a48c
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR004753-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004753/
  accessed_at: '2026-12-10T19:55:31Z'
  support: context_only
  summary: 'Native accession, family type, name, hierarchy and matching signatures
    inspected. MreB and RodZ entries are used for taxon-agnostic identity only. RodZ
    description is flagged LLM-generated and not reviewed; its prose is not mechanistic
    evidence.; Original native provider JSON; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 1d0af5aabc6e7827f73d96c64e57b00dd3084071e79d23b07a407bcc700540d7
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR050400-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050400/
  accessed_at: '2026-12-10T19:55:32Z'
  support: context_only
  summary: 'Native accession, family type, name, hierarchy and matching signatures
    inspected. MreB and RodZ entries are used for taxon-agnostic identity only. RodZ
    description is flagged LLM-generated and not reviewed; its prose is not mechanistic
    evidence.; Original native provider JSON; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 1203fa4b425ea0415a7e81e158110650f8ccd47530045779140144e678dc6362
assessments:
- assessment_id: protein-contributions
  area: graph
  topic: 'Edges0–1: MreB and RodZ contributions'
  outcome: supported
  summary: Conditional depletion reduces stalk growth and polar HADA labeling. MreB
    depletion has wider cell-body effects, while the tested RodZ-depletion condition
    retains a near-wild-type body-length distribution. The MAB238 D226/G227 mCherry
    sandwich allele lacks stalks in both tested media but has mild general morphology
    defects. A22 delocalizes selected proteins, not BacA. These observations support
    bounded genetic contributions, without proving every physical contact or exclusive
    stalk specificity.
  target_ids:
  - traitmech:000065
  evidence_ids:
  - source-1
  - source-4
  - source-5
  - source-6
  - source-7
  - source-9
- assessment_id: condition-growth-output
  area: graph
  topic: 'Edges2–4: induction, physical output and morphology'
  outcome: supported
  summary: The phosphate-free M2G regimen promotes prolonged elongation and localized
    HADA incorporation. This is the tested regimen, not a resolved phosphate-sensor
    pathway or a universal requirement for ordinary cell-cycle stalk formation. HADA
    reports PG activity; long-pulse and chase data also show remodeling in pre-existing
    material. The growth process is distinct from its physical envelope-extension
    output. Connecting that process to the prosthecate trait interprets the observed
    morphology.
  target_ids:
  - traitmech:000065
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-7
- assessment_id: native-identities
  area: grounding
  topic: Exact reference proteins and generic family identities
  outcome: supported
  summary: Native MreB A0A0H3C7V4 is reviewed entry44/sequence1, 347 residues, CCNA_01612.
    RodZ A0A0H3C4V7 is unreviewed entry34/sequence1, 354 residues, CCNA_00893. Both
    match taxon565050, proteomeUP000001364 and the NA1000/CB15N reference. These are
    reference proteins, not resequenced depletion or fusion constructs. Their exact
    InterPro families are IPR004753 and IPR050400. Broader domain matches and automated
    DNA-binding annotations are not mechanistic evidence. RodZ descriptive metadata
    is explicitly flagged unreviewed LLM prose and excluded.
  target_ids:
  - traitmech:000065
  evidence_ids:
  - source-1
  - source-9
  - source-10
  - source-11
  - source-12
- assessment_id: scope-counterexample
  area: scope
  topic: Accessory machinery and lineage boundaries
  outcome: supported
  summary: Jacq2025 reports a BacA F134R variant retaining short stalks despite loss
    of extended in-vitro polymers. This limits an absolute polymerization requirement,
    without supplying a complete additional Asticcacaulis pathway. Its panels and
    strain table were not inspected. Candidate F4QQB0 has a discordant genome-submission
    title and is not used as an experimental example. Crossbands, nutrient benefit,
    upstream recruitment, accessory enzyme chemistry and other prosthecate lineages
    remain separate research questions.
  target_ids:
  - traitmech:000065
  evidence_ids:
  - source-1
  - source-2
  - source-10
findings: []
actions: []
links:
- research/prosthecate-causal-curation-2026-12-10.md
- research/prosthecate-causal-sources-2026-12-10.json
- history/records/prosthecate/2026-12-10T200201Z-claude-code-a7957e.yaml
- history/records/prosthecate/2026-12-10T200246Z-codex-2d628e.yaml
- history/records/tailed_shaped/2026-12-10T200504Z-codex-aaac89.yaml
limitations:
- Representative formation submechanism and author self-review; no independent sign-off
  or corpus-completion claim.
- Perturbation and localization evidence do not specify every enzyme reaction or interaction,
  and general morphology effects constrain specificity.
- Billini main text, selected Figures2/9/11/12/13 and TablesS2/S5 were inspected.
  DOCX rows were read from OOXML without layout inspection. Other panels, raw measurements
  and spreadsheets were not independently analyzed. Jacq main text and captions were
  read without image or supplementary inspection.
- The original missing record-level snippet is preserved. The broader definition,
  hierarchy, original species exemplar and REVIEWED mapping status were not re-adjudicated.
- All twelve selected originals have verified hashes and durable imports. The captured
  Jacq article receipt is shared; eleven other receipts are pending.
- Tailed-shape graph science remains pending; only native metadata was refreshed.
  The original prosthecate history inherited the scaffolder actor default; an append-only
  correction identifies codex as the actual actor.
tags:
- microbiology
- prosthecate
- polar-growth
- causal-graphs
- metadata-maintenance
```
